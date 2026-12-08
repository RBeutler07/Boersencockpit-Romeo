#!/bin/bash
# Einrichtung in der Cloud (Linux, ohne Grafikkarte). Einmal pro Lauf: bash setup_cloud.sh
set -e
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { (sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg) || (apt-get update -qq && apt-get install -y -qq ffmpeg); }
python3 -m pip install -q -r requirements.txt soundfile
command -v npm >/dev/null && [ ! -d node_modules/simple-icons ] && npm i --silent --no-save simple-icons || true   # Marken-Logos (logos.py)
if [ ! -x tts-env/bin/python ]; then
  python3 -m venv tts-env
  tts-env/bin/pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu \
    || tts-env/bin/pip install -q torch==2.6.0 torchaudio==2.6.0   # pytorch.org gesperrt → PyPI
  tts-env/bin/pip install -q qwen-tts==0.1.1 transformers==4.57.3 accelerate==1.12.0 librosa soundfile huggingface_hub
fi
# Sprachmodell vorab laden (~1,5 GB)
tts-env/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen3-TTS-12Hz-0.6B-Base')"
echo "Cloud-Setup fertig"
