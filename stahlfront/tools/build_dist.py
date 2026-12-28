#!/usr/bin/env python3
"""Packt das Spiel zum Verschicken und für Netlify.

Ergebnis:  <repo>/dist/KommandoKontrolle/            (Ordner, z. B. für Netlify Drop)
           <repo>/dist/KommandoKontrolle-<ver>.zip    (zum Verschicken)
Enthalten sind nur Dateien, die das Spiel braucht (keine Referenzbilder, Skripte oder Rohaufnahmen).
"""
import json, os, re, shutil, sys, zipfile

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(B)
SITE = '--site' in sys.argv  # Netlify-Build: nur die Webseite nach stahlfront/_site, kein ZIP
OUT = os.path.join(B, '_site') if SITE else os.path.join(REPO, 'dist', 'KommandoKontrolle')
src = open(os.path.join(B, 'index.html'), encoding='utf-8').read()
VER = re.search(r"const GAME_VER='([^']+)'", src).group(1)

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

def cp(rel, dst=None):
    d = os.path.join(OUT, dst or rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy2(os.path.join(B, rel), d)

for f in ['index.html', 'version.json', 'LIZENZEN.txt', 'manifest.webmanifest', 'netlify.toml', 'icons/icon-192.png', 'icons/icon-512.png']:
    cp(f)
for f in os.listdir(os.path.join(B, 'addons')):
    cp('addons/' + f)
assets = []
import re
DIRX = re.compile(r'_(Norden|Nordosten|Osten|Südosten|Süden|Südwesten|Westen|Nordwesten)\.mp3$')  # stecken in <basis>_dirs.mp3
for sub, ext in [('assets/gen', ('.png', '.webp')), ('assets/cine', '.jpg'), ('assets/ui', ('.png', '.jpg')), ('assets/font', '.woff2'), ('assets/vo', '.mp3')]:
    for f in sorted(os.listdir(os.path.join(B, sub))):
        if f.endswith(ext) and not DIRX.search(f):
            cp(f'{sub}/{f}'); assets.append(f'{sub}/{f}')
sw = open(os.path.join(B, 'sw.js'), encoding='utf-8').read().replace("'kk-dev'", f"'kk-{VER}'")
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
json.dump(['icons/icon-192.png', 'icons/icon-512.png'] + [f'addons/{f}' for f in os.listdir(os.path.join(B, 'addons'))] + assets,
          open(os.path.join(OUT, 'precache.json'), 'w'), ensure_ascii=False)
if SITE:
    print(f'Netlify-Seite Version {VER}: {sum(len(fs) for _, _, fs in os.walk(OUT))} Dateien -> {OUT}')
    sys.exit(0)
P = os.path.join(B, 'tools', 'paket')
shutil.copy2(os.path.join(P, 'Spielen (Windows).bat'), OUT)
shutil.copy2(os.path.join(P, 'spielen-mac-linux.sh'), OUT)
shutil.copy2(os.path.join(P, 'LIESMICH.txt'), OUT)
shutil.copy2(os.path.join(P, 'NETLIFY-ANLEITUNG.txt'), OUT)
os.makedirs(os.path.join(OUT, 'start'))
shutil.copy2(os.path.join(P, 'server.ps1'), os.path.join(OUT, 'start'))
shutil.copy2(os.path.join(P, 'server.py'), os.path.join(OUT, 'start'))

Z = os.path.join(REPO, 'dist', f'KommandoKontrolle-{VER}.zip')
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for dp, _, fs in os.walk(OUT):
        for f in fs:
            full = os.path.join(dp, f)
            arc = os.path.join('KommandoKontrolle', os.path.relpath(full, OUT))
            zi = zipfile.ZipInfo.from_file(full, arc)
            if f.endswith('.sh'):
                zi.external_attr = 0o100755 << 16
            zi.compress_type = zipfile.ZIP_STORED if f.endswith(('.mp3', '.png', '.jpg', '.webp')) else zipfile.ZIP_DEFLATED
            with open(full, 'rb') as fh:
                z.writestr(zi, fh.read())
n = sum(len(fs) for _, _, fs in os.walk(OUT))
print(f'Version {VER}: {n} Dateien, ZIP {os.path.getsize(Z) / 1e6:.1f} MB -> {Z}')
