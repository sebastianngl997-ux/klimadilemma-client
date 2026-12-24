#!/bin/sh
# Baut ein Update-Paket für das bereits entpackte Windows-Programm (ohne den 180-MB-Programmkern).
# Inhalt: nur die Spieldateien (resources/app). Entpacken in den Ordner, in dem "KommandoKontrolle" liegt,
# und "Dateien ersetzen" bestätigen. Spielstände und installierte Add-ons bleiben erhalten.
# Voraussetzung: vorher  python3 tools/build_dist.py
set -e
B=$(cd "$(dirname "$0")/.." && pwd); REPO=$(dirname "$B"); DIST="$REPO/dist"
VER=$(python3 -c "import json;print(json.load(open('$B/version.json'))['version'])")
ZIP="$DIST/KommandoKontrolle-Update-$VER.zip"; rm -f "$ZIP"
python3 - "$B" "$DIST" "$ZIP" "$VER" <<'PY'
import os,sys,zipfile
B,DIST,ZIP,VER=sys.argv[1:5];src=os.path.join(DIST,'KommandoKontrolle')
skip_dirs={'start'};skip_ext=('.bat','.sh','.txt');skip_files={'netlify.toml'}
z=zipfile.ZipFile(ZIP,'w',zipfile.ZIP_DEFLATED,compresslevel=9)
for f in ('main.js','package.json'):
    z.write(os.path.join(B,'tools','desktop',f),'KommandoKontrolle/resources/app/'+f)
n=0
for dp,ds,fs in os.walk(src):
    ds[:]=[d for d in ds if not (dp==src and d in skip_dirs)]
    for f in fs:
        if (f.endswith(skip_ext) and f!='LIZENZEN.txt') or f in skip_files:continue
        full=os.path.join(dp,f);z.write(full,'KommandoKontrolle/resources/app/spiel/'+os.path.relpath(full,src).replace(os.sep,'/'));n+=1
z.writestr('KommandoKontrolle/UPDATE-'+VER+'.txt',open(os.path.join(B,'tools','paket','UPDATE-ANLEITUNG.txt'),encoding='utf-8').read().replace('{VER}',VER))
z.close();print('Update',VER,':',n,'Dateien')
PY
echo "Fertig: $ZIP ($(du -h "$ZIP" | cut -f1))"
