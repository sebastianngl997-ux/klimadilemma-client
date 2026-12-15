#!/usr/bin/env python3
"""Trägt alle vorhandenen assets/vo/*.mp3 in die Liste VOF in index.html ein, damit das Spiel sie abspielt."""
import os, re, json
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = sorted(f[:-4] for f in os.listdir(os.path.join(B, 'assets', 'vo')) if f.endswith('.mp3'))
P = os.path.join(B, 'index.html')
s = open(P, encoding='utf-8').read()
s, n = re.subn(r'/\*VO\*/.*?/\*/VO\*/', lambda m: '/*VO*/' + json.dumps(ids, ensure_ascii=False) + '/*/VO*/', s, count=1, flags=re.S)
assert n == 1, 'Markierung /*VO*/ nicht gefunden'
open(P, 'w', encoding='utf-8').write(s)
print(len(ids), 'Aufnahmen eingetragen')
