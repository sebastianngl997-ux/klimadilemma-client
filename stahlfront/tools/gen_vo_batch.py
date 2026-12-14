#!/usr/bin/env python3
"""Stapel-Vertonung: mehrere Zeilen eines Sprechers in EINER Anfrage, danach an den Pausen zerschnitten.

Hintergrund: Die kostenlose Gemini-Stufe erlaubt nur wenige Anfragen pro Tag und Modell. Statt einer Anfrage
pro Zeile werden hier bis zu --chunk Zeilen gebündelt. Die Aufnahme wird an den N-1 längsten Pausen geteilt,
und jedes Stück muss eine zum Text passende Länge haben; sonst wird der ganze Stapel verworfen.

Beispiele:
  python3 tools/gen_vo_batch.py --speaker ann --model gemini-3.8-flash-lite-tts --plain
  python3 tools/gen_vo_batch.py --speaker reker --only-radio
  python3 tools/gen_vo_batch.py m2_r1 m2_r2 ...
Danach: python3 tools/vo_sync.py
"""
import argparse, base64, json, os, subprocess, sys, time, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vo_fx
from gen_vo import API, KEY, VOICE, STYLE, RAW, VO

VOICE = dict(VOICE, ann='Erinome')
STYLE = dict(STYLE, ann='Say in a clear, calm, efficient female voice of a military computer announcer')
RATE = 24000

def req(url, body):
    r = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
    with urllib.request.urlopen(r, timeout=300) as f:
        return json.load(f)

def frames_db(pcm, fr):
    import array, math
    a = array.array('h', pcm)
    out = []
    for i in range(0, len(a) - fr, fr):
        s = 0
        for v in a[i:i + fr]: s += v * v
        out.append(10 * math.log10(s / fr + 1e-9) - 90.3)
    return out

def split(pcm, n):
    """Teilt PCM (16 bit mono) an den n-1 längsten Pausen; gibt Liste von PCM-Stücken zurück."""
    fr = RATE // 50  # 20-ms-Fenster
    db = frames_db(pcm, fr)
    peak = max(db)
    thr = peak - 38
    runs, st = [], None
    for i, v in enumerate(db + [peak]):
        if v < thr and st is None: st = i
        if v >= thr and st is not None:
            if st > 0 and i < len(db): runs.append((i - st, st, i))
            st = None
    runs = [r for r in runs if r[0] >= 8]  # mindestens 160 ms
    if len(runs) < n - 1: return None
    cuts = sorted(r for r in sorted(runs, reverse=True)[:n - 1])
    pts = [0] + [((a + b) // 2) * fr * 2 for _, a, b in sorted(cuts, key=lambda r: r[1])] + [len(pcm)]
    return [pcm[pts[k]:pts[k + 1]] for k in range(n)]

def plausible(seg_s, text):
    c = len(text)
    return c / 28 <= seg_s <= c / 5 + 2.5

def save(i, spk, pcm):
    raw = os.path.join(RAW, i + '.ogg')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(RATE), '-ac', '1', '-i', '-',
                    '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                    '-codec:a', 'libopus', '-b:a', '40k', raw], input=pcm, check=True)
    vo_fx.process(i, spk)

def run_batch(model, spk, items, plain):
    sep = '\n\n'
    text = sep.join(l['x'] for l in items)
    if not plain:
        text = STYLE[spk] + '. Pause for two full seconds between the paragraphs: ' + text
    body = {'contents': [{'parts': [{'text': text}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE[spk]}}}}}
    for attempt in range(4):
        try:
            r = req(f'{API}/models/{model}:generateContent', body); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()
            if e.code == 429 and 'PerDay' in msg:
                print('Tageslimit erreicht für', model); return 'quota'
            if e.code in (429, 500, 503):
                time.sleep(40 * (attempt + 1)); continue
            print('Fehler', e.code, msg[:300]); return 'error'
    else:
        return 'quota'
    c = r['candidates'][0]
    if 'content' not in c:
        print('leere Antwort', c.get('finishReason')); return 'error'
    pcm = base64.b64decode(c['content']['parts'][0]['inlineData']['data'])
    parts = split(pcm, len(items))
    if not parts:
        print('Konnte nicht in', len(items), 'Teile schneiden'); return 'split'
    bad = [(l['id'], round(len(p) / RATE / 2, 1)) for l, p in zip(items, parts) if not plausible(len(p) / RATE / 2, l['x'])]
    if bad:
        print('Schnitt unplausibel, Stapel verworfen:', bad); return 'split'
    for l, p in zip(items, parts):
        save(l['id'], spk, p)
        print('ok', l['id'], round(len(p) / RATE / 2, 1), 's', flush=True)
    return 'ok'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*')
    ap.add_argument('--speaker')
    ap.add_argument('--only-radio', action='store_true')
    ap.add_argument('--model', default=os.environ.get('TTS_MODEL', 'gemini-3.1-flash-tts-preview'))
    ap.add_argument('--plain', action='store_true', help='ohne Regieanweisung (für Modelle, die sie vorlesen)')
    ap.add_argument('--chunk', type=int, default=8)
    ap.add_argument('--max-requests', type=int, default=10)
    a = ap.parse_args()
    os.makedirs(RAW, exist_ok=True)
    lines = json.load(open(os.path.join(VO, 'lines.json'), encoding='utf-8'))
    todo = [l for l in lines if not os.path.exists(os.path.join(RAW, l['id'] + '.ogg'))
            and (not a.ids or l['id'] in a.ids) and (not a.speaker or l['s'] == a.speaker)
            and (not a.only_radio or '_r' in l['id'] or l['s'] == 'ann')]
    by = {}
    for l in todo: by.setdefault(l['s'], []).append(l)
    used = 0
    for spk, ls in by.items():
        k = 0
        while k < len(ls) and used < a.max_requests:
            chunk = ls[k:k + a.chunk]
            res = run_batch(a.model, spk, chunk, a.plain); used += 1
            if res == 'quota': print('Abbruch: Tageslimit.'); return 2
            if res == 'split' and len(chunk) > 2 and a.chunk > 2:
                a.chunk = max(2, a.chunk // 2); print('verkleinere Stapel auf', a.chunk); continue
            k += len(chunk)
    print('Anfragen verbraucht:', used)
    return 0

if __name__ == '__main__':
    sys.exit(main())
