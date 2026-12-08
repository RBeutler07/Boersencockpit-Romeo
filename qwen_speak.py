"""Spricht viele Sätze mit Qwen3-TTS (Base 0.6B klont die designten Stimmen aus stimmen/*.wav).
Läuft in der eigenen Umgebung tts-env (wird von tts.py aufgerufen):
   tts-env/Scripts/python qwen_speak.py jobs.json
jobs.json: {"voices": {"bulle": "bulle_2", ...}, "jobs": [{"text": ..., "speaker": "bulle", "out": "...wav"}, ...]}

Qualität (gleich auf PC und in der Cloud):
- ruhigere Einstellungen als Qwen-Standard (weniger Rauschen/Nuscheln)
- jeder Satz wird TAKES-mal gesprochen; genommen wird die sauberste Aufnahme
  (höchster Stimm-Klanganteil, passende Länge). QWEN_TAKES=1 schaltet das ab.
- schon fertige Sätze werden übersprungen (Neustart nach Abbruch geht schnell)
"""
import json, os, sys, time
import numpy as np
import soundfile as sf
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
STIMMEN = os.path.join(HERE, "stimmen")
BATCH = int(os.environ.get("QWEN_BATCH", 6 if torch.cuda.is_available() else 2))   # CPU: kleinere Pakete, sonst Speicher voll
TAKES = int(os.environ.get("QWEN_TAKES", 2))
GEN = dict(temperature=0.7, top_p=0.9, top_k=40, repetition_penalty=1.05,
           subtalker_temperature=0.55, subtalker_top_p=0.85, subtalker_top_k=30)


def clarity(w, sr, text):
    """Je höher, desto sauberer: mittlere Periodizität der stimmhaften Abschnitte, minus Strafe für falsche Länge."""
    x = np.asarray(w, np.float32)
    if len(x) < sr // 4: return -9.0
    n = int(sr * 0.04); hop = n // 2; lo, hi = sr // 400, sr // 70
    peaks = []
    for i in range(0, len(x) - n, hop):
        fr = x[i:i + n] - x[i:i + n].mean()
        e = float((fr ** 2).sum())
        if e < 1e-4 * n: continue
        ac = np.correlate(fr, fr, "full")[n - 1:]
        peaks.append(ac[lo:hi].max() / (ac[0] + 1e-9))
    if not peaks: return -9.0
    score = float(np.mean(sorted(peaks)[len(peaks) // 5:]))       # die schlechtesten 20 % ignorieren (Konsonanten)
    exp = max(0.8, len(text) / 14.0)                                # ca. 14 Zeichen pro Sekunde
    ratio = (len(x) / sr) / exp
    if ratio > 1.8 or ratio < 0.45: score -= 0.5                    # Gebrabbel / abgeschnitten
    return score


def main(path):
    cfg = json.load(open(path, encoding="utf-8"))
    from qwen_tts import Qwen3TTSModel
    from huggingface_hub import snapshot_download
    dev = "cuda:0" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    dt = torch.bfloat16 if dev.startswith("cuda") else torch.float32
    if dev == "cpu": torch.set_num_threads(os.cpu_count() or 4)
    mp = snapshot_download("Qwen/Qwen3-TTS-12Hz-0.6B-Base")
    m = Qwen3TTSModel.from_pretrained(mp, device_map=dev, dtype=dt)
    prompts = {}
    for sp, name in cfg["voices"].items():
        ref = os.path.join(STIMMEN, name + ".wav")
        prompts[sp] = m.create_voice_clone_prompt(ref_audio=ref, ref_text=open(ref[:-4] + ".txt", encoding="utf-8").read())
    t0 = time.time()
    for sp in prompts:
        jobs = [j for j in cfg["jobs"] if j["speaker"] == sp and not os.path.exists(j["out"])]
        for i in range(0, len(jobs), BATCH):
            chunk = jobs[i:i + BATCH]
            best = [(-99.0, None, None)] * len(chunk)
            for take in range(TAKES):
                # Obergrenze ~2x erwartete Länge (12 Token/s, ~14 Zeichen/s): verhindert endloses Weitersprechen auf der CPU
                cap = int(12 * max(len(j["text"]) for j in chunk) / 7) + 60
                wavs, sr = m.generate_voice_clone(text=[j["text"] for j in chunk], language=["German"] * len(chunk),
                                                  voice_clone_prompt=prompts[sp], max_new_tokens=cap, **GEN)
                for k, (j, w) in enumerate(zip(chunk, wavs)):
                    sc = clarity(w, sr, j["text"])
                    if sc > best[k][0]: best[k] = (sc, w, sr)
            for k, j in enumerate(chunk):   # Gebrabbel/abgeschnitten (Längenstrafe) → einzeln bis zu 3× neu
                for _ in range(3):
                    if best[k][0] > 0.25: break
                    cap1 = int(12 * len(j["text"]) / 7) + 60
                    w1, sr1 = m.generate_voice_clone(text=[j["text"]], language=["German"], voice_clone_prompt=prompts[sp],
                                                     max_new_tokens=cap1, **GEN)
                    sc = clarity(w1[0], sr1, j["text"])
                    if sc > best[k][0]: best[k] = (sc, w1[0], sr1)
            for j, (sc, w, r) in zip(chunk, best):
                sf.write(j["out"], np.asarray(w, np.float32), r)
            print(f"  {sp}: {min(i + BATCH, len(jobs))}/{len(jobs)} Sätze, Klarheit {np.mean([b[0] for b in best]):.2f} "
                  f"({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
