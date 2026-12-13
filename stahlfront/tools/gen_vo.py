#!/usr/bin/env python3
"""Vertont die Kampagnenzeilen mit Gemini-TTS.
Liest assets/vo/lines.json, schreibt assets/vo/<id>.mp3 und überspringt vorhandene Dateien.
Der API-Schlüssel wird vom Netzwerk-Proxy als Header x-goog-api-key eingesetzt (oder per Umgebungsvariable GEMINI_API_KEY)."""
import json, os, sys, time, base64, subprocess, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = os.path.join(ROOT, 'assets', 'vo')
API = 'https://generativelanguage.googleapis.com/v1beta'
KEY = os.environ.get('GEMINI_API_KEY', 'proxy-injected')
VOICE = {'voss': 'Gacrux', 'reker': 'Puck', 'vael': 'Charon', 'aura': 'Achernar', 'lind': 'Vindemiatrix'}
STYLE = {
 'voss': 'Sprich auf Deutsch als erfahrene Generalin Mitte fünfzig über Funk: ruhig, trocken, leicht sarkastisch, mit unterdrückter Sorge. Lies genau diesen Text:',
 'reker': 'Sprich auf Deutsch als junger Leutnant über ein Feldfunkgerät: schnell, nervös, mit Galgenhumor. Lies genau diesen Text:',
 'vael': 'Sprich auf Deutsch als ehemaliger Wissenschaftler, der zum Propheten wurde: tief, langsam, leise, müde und eindringlich, wie jemand, der als Einziger die Wahrheit kennt, mit Pausen. Lies genau diesen Text:',
 'aura': 'Sprich auf Deutsch als künstliche Intelligenz: freundlich, gleichmäßig, präzise, mit einem kaum hörbaren, unheimlichen Unterton. Lies genau diesen Text:',
 'lind': 'Sprich auf Deutsch als Wissenschaftlerin Anfang vierzig in einem Labor: präzise, schnell, angespannt, mit wachsender Angst, die sie zu beherrschen versucht. Lies genau diesen Text:'}
def req(url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
    with urllib.request.urlopen(r, timeout=180) as f: return json.load(f)
def pick_model():
    if os.environ.get('TTS_MODEL'): return os.environ['TTS_MODEL']
    ms = [m['name'] for m in req(API + '/models?pageSize=200').get('models', []) if 'tts' in m['name']]
    print('TTS-Modelle:', ms)
    ms.sort(key=lambda n: ('lite' in n, 'pro' in n, n), reverse=False)
    fl = [m for m in ms if 'flash' in m and 'lite' not in m]
    return (sorted(fl)[-1] if fl else ms[-1]).split('/')[-1]
def main():
    lines = json.load(open(os.path.join(VO, 'lines.json'), encoding='utf-8'))
    only = set(sys.argv[1:])
    model = pick_model(); print('Modell:', model)
    done = 0
    for l in lines:
        out = os.path.join(VO, l['id'] + '.mp3')
        if only and l['id'] not in only: continue
        if os.path.exists(out): continue
        # Das TTS-Modell spricht Regieanweisungen mit; deshalb nur der reine Text. STYLE dient als Notiz für menschliche Sprecher.
        body = {'contents': [{'parts': [{'text': l['x']}]}],
                'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE[l['s']]}}}}}
        for attempt in range(8):
            try:
                r = req(f'{API}/models/{model}:generateContent', body); break
            except urllib.error.HTTPError as e:
                msg = e.read().decode()[:300]
                if e.code == 429:
                    w = 25 * (attempt + 1); print('Limit erreicht, warte', w, 's:', msg[:120]); time.sleep(w); continue
                print('Fehler', e.code, msg); return 1
        else:
            print('Abbruch wegen Limit. Später erneut starten, fertige Dateien bleiben erhalten.'); return 2
        if 'content' not in r['candidates'][0]: print('leere Antwort', l['id']); continue
        part = r['candidates'][0]['content']['parts'][0]['inlineData']
        pcm = base64.b64decode(part['data'])
        rate = 24000
        if 'rate=' in part.get('mimeType', ''): rate = int(part['mimeType'].split('rate=')[1].split(';')[0])
        dur = len(pcm) / (rate * 2)
        if dur > len(l['x']) / 7 + 4 or dur < len(l['x']) / 30:
            print('Länge unplausibel, übersprungen:', l['id'], round(dur, 1), 's'); continue
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-',
                        '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',
                        '-codec:a', 'libmp3lame', '-q:a', '4', out], input=pcm, check=True)
        done += 1; print('ok', l['id'], l['s'], len(pcm) // (rate * 2), 's')
        time.sleep(float(os.environ.get('TTS_PAUSE', '4')))
    print('fertig, neu erzeugt:', done); return 0
if __name__ == '__main__': sys.exit(main())
