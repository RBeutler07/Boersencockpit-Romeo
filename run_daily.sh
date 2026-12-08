#!/bin/bash
# Erzeugt das Video aus einem fertigen Tagesskript.  Aufruf: ./run_daily.sh 2026-12-03
set -e
cd "$(dirname "$0")"
[ -f env.sh ] && . ./env.sh   # Python/ffmpeg-Pfade auf dem Windows-PC
DAY="${1:?Datum fehlt, z.B. 2026-12-03}"
PY=python3; "$PY" --version >/dev/null 2>&1 || PY=python
[ -d poses ] && [ -d parts ] || "$PY" characters.py
[ -d icons ] || "$PY" icons.py
rm -rf build
"$PY" tts.py "skripte/$DAY.py"
"$PY" render.py build "videos/Boersencockpit $DAY.mp4"
# Handy-Version (< 30 MB, für die Claude-App auf dem Handy)
ffmpeg -v error -y -i "videos/Boersencockpit $DAY.mp4" -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -c:a copy   -movflags +faststart "videos/Boersencockpit ${DAY}_handy.mp4"
# Web-Version (< 19 MB) für den Handy-Link über jsDelivr (öffnet in jedem Handy-Browser)
ffmpeg -v error -y -i "videos/Boersencockpit $DAY.mp4" -vf scale=720:1280 -c:v libx264 -preset medium -b:v 780k -maxrate 1000k \
  -bufsize 2000k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "videos/Boersencockpit ${DAY}_web.mp4"
echo "Fertig: videos/Boersencockpit $DAY.mp4"
