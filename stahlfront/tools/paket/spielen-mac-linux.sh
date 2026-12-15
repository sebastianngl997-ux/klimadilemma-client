#!/bin/sh
# Startet "Kommando & Kontrolle" mit einem kleinen Webserver (benötigt python3, auf dem Mac meist vorhanden).
# Der Server ist auch im Heimnetz erreichbar, damit andere Rechner im Mehrspieler beitreten können.
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 wurde nicht gefunden. Bitte python3 installieren oder die Online-Version nutzen."; exit 1
fi
exec python3 start/server.py
