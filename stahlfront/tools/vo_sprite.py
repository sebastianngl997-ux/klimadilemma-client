#!/usr/bin/env python3
"""Packt die 8 Himmelsrichtungs-Varianten eines Funkspruchs in eine Datei
(<basis>_dirs.mp3) und schreibt die Sprungmarken als VOSP in index.html."""
import json, os, re, subprocess, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VO = os.path.join(ROOT, 'assets', 'vo')
DIRS = ['Norden', 'Nordosten', 'Osten', 'Südosten', 'Süden', 'Südwesten', 'Westen', 'Nordwesten']
GAP = 0.5
SR = 32000

def pcm(path):
    return subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'],
                          capture_output=True, check=True).stdout

def main():
    bases = sorted({f[:-len('_Norden.mp3')] for f in os.listdir(VO) if f.endswith('_Norden.mp3')})
    sp = {}
    for b in bases:
        buf, marks, t = b'', {}, 0.0
        gap = b'\0\0' * int(GAP * SR)
        for d in DIRS:
            f = os.path.join(VO, f'{b}_{d}.mp3')
            if not os.path.exists(f):
                continue
            a = pcm(f)
            buf += gap
            t += GAP
            dur = len(a) / 2 / SR
            marks[d] = [round(t, 3), round(dur, 3)]
            buf += a
            t += dur
        buf += gap
        with tempfile.NamedTemporaryFile(suffix='.raw', delete=False) as tf:
            tf.write(buf)
        out = os.path.join(VO, f'{b}_dirs.mp3')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-i', tf.name,
                        '-c:a', 'libmp3lame', '-b:a', '56k', out], check=True)
        os.unlink(tf.name)
        sp[b] = marks
    p = os.path.join(ROOT, 'index.html')
    s = open(p, encoding='utf-8').read()
    js = json.dumps(sp, ensure_ascii=False, separators=(',', ':'))
    s, n = re.subn(r'/\*VOSP\*/\{.*?\}\}(?=;)', lambda m: '/*VOSP*/' + js, s, flags=re.S)
    if not n:
        raise SystemExit('VOSP-Marke fehlt in index.html')
    open(p, 'w', encoding='utf-8').write(s)
    print(len(sp), 'Sprites')

if __name__ == '__main__':
    main()
