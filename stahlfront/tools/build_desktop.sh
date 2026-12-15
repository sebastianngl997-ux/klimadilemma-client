#!/bin/sh
# Baut "Kommando & Kontrolle" als eigenständiges PC-Programm (Electron, ohne Installation, USB-tauglich).
# Voraussetzung: vorher  python3 tools/build_dist.py  (liefert dist/KommandoKontrolle mit allen Spieldateien).
# Aufruf:  sh tools/build_desktop.sh [win32|linux|darwin]   (Standard: win32)
set -e
PLAT=${1:-win32}
B=$(cd "$(dirname "$0")/.." && pwd); REPO=$(dirname "$B"); DIST="$REPO/dist"
WORK="$DIST/.desktop"; rm -rf "$WORK"; mkdir -p "$WORK/app/spiel"
cp "$B/tools/desktop/main.js" "$B/tools/desktop/package.json" "$WORK/app/"
(cd "$DIST/KommandoKontrolle" && tar cf - --exclude=start --exclude='*.bat' --exclude='*.sh' --exclude='*.txt' --exclude=netlify.toml .) | (cd "$WORK/app/spiel" && tar xf -)
cd "$WORK"
npx --yes @electron/packager@20 app KommandoKontrolle --platform="$PLAT" --arch=x64 --electron-version=45.7.0 --out=out --overwrite --no-asar --app-copyright=privat
OUT="$WORK/out/KommandoKontrolle-$PLAT-x64"
cp "$B/tools/paket/LIESMICH-PROGRAMM.txt" "$OUT/LIESMICH.txt"; cp "$B/tools/paket/NETLIFY-ANLEITUNG.txt" "$OUT/"
rm -rf "$DIST/KommandoKontrolle-Programm-$PLAT"; mv "$OUT" "$DIST/KommandoKontrolle-Programm-$PLAT"
VER=$(python3 -c "import json;print(json.load(open('$B/version.json'))['version'])" 2>/dev/null || echo 2.0)
ZIP="$DIST/KommandoKontrolle-$VER-$PLAT.zip"; rm -f "$ZIP"
(cd "$DIST" && python3 -c "
import os,sys,zipfile
src='KommandoKontrolle-Programm-$PLAT';z=zipfile.ZipFile('$ZIP','w',zipfile.ZIP_DEFLATED,compresslevel=9)
for dp,_,fs in os.walk(src):
  for f in fs:
    full=os.path.join(dp,f);arc=os.path.join('KommandoKontrolle',os.path.relpath(full,src));zi=zipfile.ZipInfo.from_file(full,arc)
    if os.access(full,os.X_OK) and not f.endswith(('.dll','.pak','.dat','.bin','.json','.html','.js','.png','.jpg','.mp3','.txt')):zi.external_attr=0o100755<<16
    zi.compress_type=zipfile.ZIP_DEFLATED
    with open(full,'rb') as fh:z.writestr(zi,fh.read())
z.close()")
rm -rf "$WORK"
echo "Fertig: $ZIP ($(du -h "$ZIP" | cut -f1))"
