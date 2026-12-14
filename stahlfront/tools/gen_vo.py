#!/usr/bin/env python3
"""Vertont die Kampagne mit Gemini-TTS.

Liest assets/vo/lines.json, speichert die unbearbeitete Aufnahme als tools/vo_raw/<id>.ogg und mischt sie
mit tools/vo_fx.py zu assets/vo/<id>.mp3 ab. Vorhandene Rohaufnahmen werden übersprungen, deshalb kann
das Skript nach einem Abbruch (z. B. Tageslimit) einfach erneut gestartet werden.

Der API-Schlüssel wird nicht im Code gespeichert: In der Cloud-Umgebung setzt der Netzwerk-Proxy den
Header x-goog-api-key automatisch ein; lokal kann er über die Umgebungsvariable GEMINI_API_KEY kommen.
Aufruf:  python3 tools/gen_vo.py            (alle fehlenden Zeilen)
         python3 tools/gen_vo.py m1_b1 m1_b2 (nur diese IDs)
Danach:  python3 tools/vo_sync.py           (trägt die Aufnahmen im Spiel ein)
"""
import base64, json, os, subprocess, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo_fx

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = os.path.join(B, 'assets', 'vo')
RAW = os.path.join(B, 'tools', 'vo_raw')
API = 'https://generativelanguage.googleapis.com/v1beta'
KEY = os.environ.get('GEMINI_API_KEY', 'proxy-injected')
MODEL = os.environ.get('TTS_MODEL', 'gemini-3.1-flash-tts-preview')  # befolgt Regieanweisungen, ohne sie vorzulesen
VOICE = {'voss': 'Kore', 'reker': 'Orus', 'vael': 'Algenib', 'aura': 'Achernar', 'lind': 'Vindemiatrix',
         'aura_evil': 'Achernar', 'falk': 'Alnilam', 'oddrun': 'Pulcherrima'}
# Regieanweisung in der Form "Say in a ... voice: <Text>". Das Modell spricht nur den Text nach dem Doppelpunkt.
STYLE = {
    'voss': 'Say in a firm, authoritative voice of an experienced female general, urgent and decisive, with an audible undertone of worry for her soldiers',
    'reker': 'Say in the voice of a young male lieutenant on a field radio, concerned and tense but professional and in control',
    'vael': 'Say in a very deep, slow, menacing voice, like an ancient evil prophet whispering a curse, calm, sinister and mystical',
    'aura': 'Say in a crisp, brisk, confident and cool modern AI voice, precise and slightly detached, never sleepy',
    'lind': 'Say in a quiet, tense, frightened but controlled voice of a scientist who has just discovered something terrible',
    # AURA nach ihrem Verrat: dieselbe Stimme, aber kalt, seidig und genüsslich
    'aura_evil': 'Say in a cold, silky, amused AI voice that is quietly menacing, intimate and unhurried, as if smiling while saying something cruel',
    'falk': 'Say in the low, weathered, calm voice of an old submarine captain, speaking quietly so the enemy cannot hear, dry and steady under pressure',
    'oddrun': 'Say in a hard, clipped, determined voice of a battle-scarred female rebel officer, loyal but full of doubt, tired and fierce',
}

def evil(i):
    """AURA-Zeilen nach ihrem Verrat (Finale der Hauptkampagne und alle Erweiterungen, außer den Missionstiteln)."""
    return i in ('m8_d4', 'm8_d6', 'm8_d8', 'm8_d9') or (i.split('_')[0] in ('nachbeben', 'schattenfront', 'ascheundeid') and not i.endswith('_t'))

def voice_of(l):
    """Sprecher-Schlüssel für Stimme, Regie und Klangkette; trennt AURAs zwei Stimmfarben."""
    return 'aura_evil' if l['s'] == 'aura' and evil(l['id']) else l['s']

def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                               headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
    with urllib.request.urlopen(r, timeout=180) as f:
        return json.load(f)

def main():
    os.makedirs(RAW, exist_ok=True)
    lines = json.load(open(os.path.join(VO, 'lines.json'), encoding='utf-8'))
    only = set(sys.argv[1:])
    print('Modell:', MODEL)
    done = 0
    for l in lines:
        if only and l['id'] not in only:
            continue
        raw = os.path.join(RAW, l['id'] + '.ogg')
        if os.path.exists(raw):
            if not os.path.exists(os.path.join(VO, l['id'] + '.mp3')):
                vo_fx.process(l['id'], voice_of(l))
            continue
        body = {'contents': [{'parts': [{'text': STYLE[voice_of(l)] + ': ' + l['x']}]}],
                'generationConfig': {'responseModalities': ['AUDIO'],
                                     'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE[voice_of(l)]}}}}}
        r = None
        for attempt in range(10):
            try:
                r = req(f'{API}/models/{MODEL}:generateContent', body); break
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]
                if e.code in (429, 500, 503):
                    w = min(30 * (attempt + 1), 180); print('Limit/Serverfehler', e.code, '- warte', w, 's'); time.sleep(w); continue
                print('Fehler', e.code, msg); return 1
        if r is None:
            print('Abbruch wegen Limit. Später erneut starten, fertige Dateien bleiben erhalten.'); return 2
        if 'content' not in r['candidates'][0]:
            print('leere Antwort', l['id']); continue
        part = r['candidates'][0]['content']['parts'][0]['inlineData']
        pcm = base64.b64decode(part['data'])
        rate = 24000
        if 'rate=' in part.get('mimeType', ''):
            rate = int(part['mimeType'].split('rate=')[1].split(';')[0])
        dur = len(pcm) / (rate * 2)
        # Schutz gegen mitgelesene Regieanweisungen oder abgeschnittene Antworten
        if dur > len(l['x']) / 6 + 4 or dur < len(l['x']) / 30:
            print('Länge unplausibel, übersprungen:', l['id'], round(dur, 1), 's'); continue
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-',
                        '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
                               'silenceremove=start_periods=1:start_threshold=-50dB,areverse',
                        '-codec:a', 'libopus', '-b:a', '40k', raw], input=pcm, check=True)
        vo_fx.process(l['id'], voice_of(l))
        done += 1
        print('ok', l['id'], l['s'], round(dur, 1), 's', flush=True)
        time.sleep(float(os.environ.get('TTS_PAUSE', '8')))
    print('fertig, neu erzeugt:', done)
    return 0

if __name__ == '__main__':
    sys.exit(main())
