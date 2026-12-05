"""Spricht viele Sätze mit Qwen3-TTS (Base 0.6B klont die designten Stimmen aus stimmen/*.wav).
Läuft in der eigenen Umgebung tts-env (wird von tts.py aufgerufen):
   tts-env/Scripts/python qwen_speak.py jobs.json
jobs.json: {"voices": {"bulle": "bulle_2", ...}, "jobs": [{"text": ..., "speaker": "bulle", "out": "...wav"}, ...]}
"""
import json, os, sys, time
import numpy as np
import soundfile as sf
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
STIMMEN = os.path.join(HERE, "stimmen")
BATCH = 6


def main(path):
    cfg = json.load(open(path, encoding="utf-8"))
    from qwen_tts import Qwen3TTSModel
    from huggingface_hub import snapshot_download
    dev = "cuda:0" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    dt = torch.bfloat16 if dev.startswith("cuda") else torch.float32
    mp = snapshot_download("Qwen/Qwen3-TTS-12Hz-0.6B-Base")
    m = Qwen3TTSModel.from_pretrained(mp, device_map=dev, dtype=dt)
    prompts = {}
    for sp, name in cfg["voices"].items():
        ref = os.path.join(STIMMEN, name + ".wav")
        prompts[sp] = m.create_voice_clone_prompt(ref_audio=ref, ref_text=open(ref[:-4] + ".txt", encoding="utf-8").read())
    t0 = time.time()
    for sp in prompts:
        jobs = [j for j in cfg["jobs"] if j["speaker"] == sp]
        for i in range(0, len(jobs), BATCH):
            chunk = [j for j in jobs[i:i + BATCH] if not os.path.exists(j["out"])]   # fertige Sätze überspringen (Neustart nach Speicher-Limit)
            if not chunk: continue
            wavs, sr = m.generate_voice_clone(text=[j["text"] for j in chunk], language=["German"] * len(chunk),
                                              voice_clone_prompt=prompts[sp])
            for j, w in zip(chunk, wavs):
                sf.write(j["out"], np.asarray(w, np.float32), sr)
            print(f"  {sp}: {min(i + BATCH, len(jobs))}/{len(jobs)} Sätze ({time.time() - t0:.0f}s)", flush=True)
            import resource   # Speicher wächst auf CPU: bei > 8 GB sauber beenden, tts.py startet neu
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6 > 8: sys.exit(75)


if __name__ == "__main__":
    main(sys.argv[1])
