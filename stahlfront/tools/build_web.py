# Online-Fassung (Artefakt, max. 512 Dateien): Kopie von dist/KommandoKontrolle,
# Sprachaufnahmen nach Präfix (m1_, a_, schattenfront_ ...) zu Paketen gebündelt.
# Aufruf nach tools/build_dist.py:  python3 tools/build_web.py
import os, shutil, json, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '..', 'dist', 'KommandoKontrolle')
DST = os.path.join(ROOT, '..', 'dist', 'web')
SKIP = re.compile(r'(^assets/ref/|BILD-PROMPTS\.md$|SPRECHERSKRIPT\.md$|lines\.json$|_Norden\.mp3$|^start/|\.bat$|\.sh$|NETLIFY|LIESMICH)')
if os.path.exists(DST): shutil.rmtree(DST)
packs, idx = {}, {}
for r, _, fs in os.walk(SRC):
    for f in fs:
        full = os.path.join(r, f); rel = os.path.relpath(full, SRC).replace(os.sep, '/')
        if SKIP.search(rel): continue
        if rel.startswith('assets/vo/') and rel.endswith('.mp3'):
            name = rel[len('assets/vo/'):-4]
            packs.setdefault(name.split('_')[0], []).append((name, full)); continue
        os.makedirs(os.path.dirname(os.path.join(DST, rel)), exist_ok=True)
        shutil.copy2(full, os.path.join(DST, rel))
os.makedirs(os.path.join(DST, 'assets', 'vopack'), exist_ok=True)
for pk, L in packs.items():
    off = 0
    with open(os.path.join(DST, 'assets', 'vopack', pk + '.bin'), 'wb') as o:
        for name, full in sorted(L):
            b = open(full, 'rb').read(); o.write(b); idx[name] = [pk, off, len(b)]; off += len(b)
json.dump(idx, open(os.path.join(DST, 'assets', 'vopack.json'), 'w'), separators=(',', ':'))
pc = os.path.join(DST, 'precache.json')
if os.path.exists(pc):
    L = [u for u in json.load(open(pc)) if not u.startswith('assets/vo/')]
    json.dump(L + ['assets/vopack.json'] + ['assets/vopack/%s.bin' % p for p in packs], open(pc, 'w'))
n = sum(len(fs) for _, _, fs in os.walk(DST))
print('Online-Fassung: %d Dateien, %d Sprachpakete -> %s' % (n, len(packs), os.path.normpath(DST)))
