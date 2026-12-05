#!/bin/bash
# Erzeugt das Video aus einem fertigen Tagesskript.  Aufruf: ./run_daily.sh 2026-12-03
set -e
cd "$(dirname "$0")"
[ -f env.sh ] && . ./env.sh   # Python/ffmpeg-Pfade auf dem Windows-PC
DAY="${1:?Datum fehlt, z.B. 2026-12-03}"
PY=python3; "$PY" --version >/dev/null 2>&1 || PY=python
[ -d poses ] && [ -d parts ] || "$PY" characters.py
[ -d icons ] || "$PY" icons.py
[ -n "$KEEP_BUILD" ] || rm -rf build
"$PY" tts.py "skripte/$DAY.py"
"$PY" render.py build "videos/Boersencockpit $DAY.mp4"
# Handy-Version (< 30 MB, für die Claude-App auf dem Handy)
ffmpeg -v error -y -i "videos/Boersencockpit $DAY.mp4" -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -c:a copy   -movflags +faststart "videos/Boersencockpit ${DAY}_handy.mp4"
echo "Fertig: videos/Boersencockpit $DAY.mp4"
