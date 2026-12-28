#!/usr/bin/env python3
"""iPad-Fassung: dist/web als ZIP zum Hochladen (z. B. Netlify Drop), index.html liegt ganz oben.
Aufruf nach tools/build_dist.py und tools/build_web.py."""
import json, os, zipfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(B, '..', 'dist'); W = os.path.join(D, 'web')
VER = json.load(open(os.path.join(W, 'version.json'), encoding='utf-8'))['version']
HEAD = '/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n/sw.js\n  Cache-Control: no-cache\n'
Z = os.path.normpath(os.path.join(D, f'KommandoKontrolle-iPad-{VER}.zip'))
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as z:
    for dp, _, fs in os.walk(W):
        for f in sorted(fs):
            full = os.path.join(dp, f); rel = os.path.relpath(full, W)
            if rel != 'netlify.toml':  # gilt nur für den Weg über GitHub
                z.write(full, rel)
    z.writestr('_headers', HEAD)
    z.write(os.path.join(B, 'tools', 'paket', 'ANLEITUNG-IPAD.txt'), 'ANLEITUNG-IPAD.txt')
    n = len(z.namelist())
print(f'iPad-Fassung {VER}: {n} Dateien, {os.path.getsize(Z) / 1e6:.1f} MB -> {Z}')
