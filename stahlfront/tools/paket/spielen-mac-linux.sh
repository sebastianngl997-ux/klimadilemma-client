#!/bin/sh
# Startet "Kommando & Kontrolle" mit einem kleinen lokalen Webserver (benötigt python3).
cd "$(dirname "$0")" || exit 1
PORT=8765
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 wurde nicht gefunden. Bitte die Online-Version nutzen oder python3 installieren."; exit 1
fi
python3 -m http.server "$PORT" --bind 127.0.0.1 >/dev/null 2>&1 &
PID=$!
sleep 1
URL="http://localhost:$PORT/index.html"
(command -v open >/dev/null && open "$URL") || (command -v xdg-open >/dev/null && xdg-open "$URL") || echo "Bitte im Browser öffnen: $URL"
echo "Kommando & Kontrolle läuft unter $URL. Zum Beenden Strg+C drücken."
trap 'kill $PID 2>/dev/null' INT TERM EXIT
wait $PID
