#!/usr/bin/env python3
"""Vertont die Kampagne mit ElevenLabs (Eleven v4, eigene Stimmen aus Voice Design).

Pro Zeile: Regieanweisung aus tools/vo_regie.json + Text -> Rohaufnahme tools/vo_raw/<id>.ogg
-> Funkklang über tools/vo_fx.py -> assets/vo/<id>.mp3.
Bereits mit ElevenLabs erzeugte IDs stehen in tools/vo_raw/elevenlabs.json und werden übersprungen,
ältere Gemini-Aufnahmen dagegen ersetzt. So kostet ein Neustart nach einem Abbruch keine Credits doppelt.

Der API-Schlüssel steht nicht im Code: In der Cloud-Umgebung setzt der Netzwerk-Proxy den Header
xi-api-key ein; lokal kommt er aus der Umgebungsvariable ELEVEN_API_KEY.

Aufruf:  python3 tools/gen_vo_el.py m1            (alle Zeilen, deren ID mit m1_ beginnt)
         python3 tools/gen_vo_el.py m1_b1 m1_b2   (genau diese IDs)
         python3 tools/gen_vo_el.py --dry m1      (nur zählen, was es kosten würde)
         python3 tools/gen_vo_el.py --neu m1_b1   (auch bereits erzeugte Zeilen neu aufnehmen)
         python3 tools/gen_vo_el.py ansagen       (alle Gefechtsansagen wie „Basis wird angegriffen“)
Danach:  python3 tools/vo_sync.py
"""
import json, os, subprocess, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo_fx
from gen_vo import voice_of

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = os.path.join(B, 'assets', 'vo')
RAW = os.path.join(B, 'tools', 'vo_raw')
DONE = os.path.join(RAW, 'elevenlabs.json')
KEY = os.environ.get('ELEVEN_API_KEY', 'proxy-injected')
MODEL = os.environ.get('EL_MODEL', 'eleven_v4')
# Stimmen aus dem Stimmcasting (Voice Design v3, im Konto gespeichert)
VOICE = {'voss': 'jutj2ETedFmOc8if2Wj0', 'oddrun': 'fqQYNKYETHDZi21JDi2G', 'reker': 'o6vXyWWsbwNipdz7ZHUF',
         'aura': 'lQd3btL6Nxb4J1Hc82tz', 'aura_evil': 'lQd3btL6Nxb4J1Hc82tz', 'lind': 'evHll0U1ThQqGbXvM4bW',
         'vael': 'RO5iwA17l3yATcQv7adK', 'falk': 'Acdt6WVTNoJvoE0WIw9M',
         'ann': os.environ.get('EL_ANN_VOICE', 'lQd3btL6Nxb4J1Hc82tz')}  # Gefechtsansagen: AURAs Stimme
DIRS = ('Osten', 'Westen', 'Norden', 'Süden', 'Nordosten', 'Nordwesten', 'Südosten', 'Südwesten')

def base_id(i):
    for d in DIRS:
        if i.endswith('_' + d):
            return i[:-len(d) - 1]
    return i

def ansagen():
    """Gefechtsansagen aus dem Spiel, mit derselben Dateikennung wie ANNID() in index.html.
    Gefunden werden alle Texte in say(...)-Aufrufen sowie die Angriffsmeldungen, die schon eine Aufnahme haben."""
    import re
    src = open(os.path.join(B, 'index.html'), encoding='utf-8').read()
    def aid(t):
        t = t.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
        return 'a_' + re.sub(r'[^a-z0-9]+', '_', t).strip('_')
    have = {f[:-4] for f in os.listdir(VO) if f.startswith('a_')}
    calls = ' '.join(re.findall(r"say\('\w+',[^)]*\)", src))
    T = set(re.findall(r"'([A-ZÄÖÜ][^']+)'", calls))
    T |= {t for t in re.findall(r"'([A-ZÄÖÜ][a-zäöüß][^'\n]{2,60})'", src) if aid(t) in have}
    return [{'m': 'Ansagen', 'id': aid(t), 's': 'ann', 'x': t if t.endswith('.') else t + '.'} for t in sorted(T)]

def tts(vid, text, prev):
    body = {'text': text, 'model_id': MODEL, 'language_code': 'de',
            'voice_settings': {'stability': 0.0, 'similarity_boost': 0.75}}
    if prev:
        body['previous_text'] = prev
    r = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128',
                               json.dumps(body).encode(), {'xi-api-key': KEY, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=180) as f:
        return f.read()

def main():
    args = sys.argv[1:]
    dry, neu = '--dry' in args, '--neu' in args
    sel = [a for a in args if not a.startswith('--')]
    lines = json.load(open(os.path.join(VO, 'lines.json'), encoding='utf-8'))
    if 'ansagen' in sel:
        lines, sel = ansagen(), []
        regie_ann = ''  # Ansagestimme ist schon sachlich; Tags kosten hier nur Zeichen
    regie = json.load(open(os.path.join(B, 'tools', 'vo_regie.json'), encoding='utf-8'))
    done = set(json.load(open(DONE))) if os.path.exists(DONE) else set()
    pick = [l for l in lines if any(l['id'] == s or l['id'].startswith(s + '_') for s in sel)] if sel else lines
    regie_ann = locals().get('regie_ann', '')
    todo = [l for l in pick if neu or l['id'] not in done]
    cost = sum(len(regie_ann or regie.get(base_id(l['id']), '')) + 1 + len(l['x']) for l in todo)
    print(f'{len(todo)} Zeilen, ca. {cost} Zeichen/Credits, Modell {MODEL}')
    if dry:
        return 0
    os.makedirs(RAW, exist_ok=True)
    prev = {}
    for l in lines:  # vorheriger Satz derselben Szene für einen natürlichen Anschluss
        prev[l['id']] = prev.get('_last') if prev.get('_m') == l['m'] else None
        prev['_last'], prev['_m'] = l['x'], l['m']
    for l in todo:
        v = voice_of(l)
        tag = '' if v == 'ann' else regie.get(base_id(l['id']), '')
        text = (tag + ' ' + l['x']).strip()
        for attempt in range(5):
            try:
                mp3 = tts(VOICE[v], text, prev.get(l['id'])); break
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]
                if e.code in (429, 500, 503):
                    time.sleep(20 * (attempt + 1)); continue
                print('Fehler', l['id'], e.code, msg); return 1
        else:
            print('Abbruch nach Wiederholungen:', l['id']); return 2
        raw = os.path.join(RAW, l['id'] + '.ogg')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '-',
                        '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
                               'silenceremove=start_periods=1:start_threshold=-50dB,areverse',
                        '-codec:a', 'libopus', '-b:a', '48k', raw], input=mp3, check=True)
        vo_fx.process(l['id'], v)
        done.add(l['id'])
        json.dump(sorted(done), open(DONE, 'w'), indent=0)
        print('ok', l['id'], v, flush=True)
    return 0

if __name__ == '__main__':
    sys.exit(main())
