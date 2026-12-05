"""Gratis-Stimmen mit Qwen3-TTS (Open Source, Apache-2.0, läuft lokal).
Schritt 1 (einmalig):  Stimmen per Beschreibung designen -> stimmen/<name>.wav + .txt (Referenz)
   tts-env/Scripts/python qwen_stimmen.py design
Schritt 2 (Test):      Testsatz mit den designten Stimmen sprechen (Base-Modell klont die Referenz)
   tts-env/Scripts/python qwen_stimmen.py test
"""
import os, sys, time
import numpy as np
import soundfile as sf
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
STIMMEN = os.path.join(HERE, "stimmen")
PROBEN = os.path.join(HERE, "stimmproben", "qwen")
DEV = "cuda:0" if torch.cuda.is_available() else "cpu"
DT = torch.bfloat16 if DEV.startswith("cuda") else torch.float32

# Referenz-Satz: lebendig, mit Zahlen und englischen Begriffen – daraus lernt das Base-Modell Klang und Tempo
REF_TEXT = ("Guten Morgen! Hier sind die Börsennews von gestern: Die Wall Street hat sich wacker gehalten, "
            "aber Bitcoin ist richtig eingebrochen. Schauen wir uns das mal genauer an!")

# (Beschreibung, Ziel-Tonhöhe min–max in Hz). Englisch versteht das Modell am besten.
DESIGNS = {
    "bulle_1": ("Adult man, 28 years old, male tenor voice around 150 Hz, NOT female. Energetic German social media news narrator, "
                "fast punchy pacing, smiling, enthusiastic and confident, very expressive intonation, crisp articulation.", (125, 185)),
    "bulle_2": ("Male voice, man in his late twenties, clear mid-range masculine voice. Upbeat TikTok finance news presenter, "
                "speaks quickly with lively rhythm, playful, friendly, slightly cheeky, natural and not robotic.", (120, 185)),
    "baer_1":  ("Adult man, 35 years old, deep masculine baritone voice around 110 Hz, NOT female. Skeptical, cautious German "
                "finance commentator with dry sarcastic humor, still fast-paced and expressive, natural and conversational.", (85, 140)),
    "baer_2":  ("Male voice, man in his thirties, low warm baritone, calm but punchy delivery, slightly grumpy and ironic, "
                "social media finance commentator, quick pacing, natural.", (85, 140)),
}

TEST = ["Der S&P 500 schloss mit plus null Komma null sechs Prozent, der Nasdaq legte null Komma drei vier Prozent zu.",
        "Moment mal, Bulle! Bitcoin ist gestern um rund zwölf Prozent eingebrochen – auf unter einundfünfzigtausend Dollar.",
        "Wo Angst ist, gibt es Gewinner: Cybersecurity-Aktien wie Palo Alto Networks sind regelrecht explodiert."]


def load(model_id):
    from qwen_tts import Qwen3TTSModel
    t = time.time()
    from huggingface_hub import snapshot_download
    path = snapshot_download(model_id, local_files_only=True)
    m = Qwen3TTSModel.from_pretrained(path, device_map=DEV, dtype=DT)
    print(f"{model_id} geladen auf {DEV} in {time.time() - t:.0f}s", flush=True)
    return m


def design():
    os.makedirs(STIMMEN, exist_ok=True)
    m = load("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")
    print("Sprachen:", m.get_supported_languages() if hasattr(m, "get_supported_languages") else "?")
    for name, (instr, (lo, hi)) in DESIGNS.items():
        best = None
        for versuch in range(3):          # bis zu 3 Versuche, bis die Tonhöhe männlich passt
            t = time.time()
            wavs, sr = m.generate_voice_design(text=REF_TEXT, language="German", instruct=instr)
            f0 = pitch(wavs[0], sr)
            print(f"  {name} Versuch {versuch + 1}: {len(wavs[0]) / sr:.1f}s, Tonhöhe {f0:.0f} Hz, {time.time() - t:.0f}s", flush=True)
            d = 0 if lo <= f0 <= hi else min(abs(f0 - lo), abs(f0 - hi))
            if best is None or d < best[0]: best = (d, wavs[0], f0)
            if d == 0: break
        sf.write(os.path.join(STIMMEN, f"{name}.wav"), best[1], sr)
        open(os.path.join(STIMMEN, f"{name}.txt"), "w", encoding="utf-8").write(REF_TEXT)
        print(f"  -> {name}: {best[2]:.0f} Hz gespeichert", flush=True)


def pitch(x, sr):
    x = np.asarray(x, np.float32); hop = sr // 100; f0 = []
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - 2048, hop)])
    thr = np.percentile(e, 90) * 0.3
    for k, i in enumerate(range(0, len(x) - 2048, hop * 2)):
        if e[min(k * 2, len(e) - 1)] < thr: continue
        s_ = x[i:i + int(sr * 0.04)]; s_ = s_ - s_.mean(); ac = np.correlate(s_, s_, "full")[len(s_) - 1:]
        lo, hi = sr // 400, sr // 60; j = lo + np.argmax(ac[lo:hi])
        if ac[j] > 0.45 * ac[0]: f0.append(sr / j)
    return float(np.median(f0)) if f0 else 0.0


def test():
    os.makedirs(PROBEN, exist_ok=True)
    m = load("Qwen/Qwen3-TTS-12Hz-0.6B-Base")
    for f in sorted(os.listdir(STIMMEN)):
        if not f.endswith(".wav") or f[:-4] not in DESIGNS: continue
        name = f[:-4]
        ref = os.path.join(STIMMEN, f); ref_text = open(ref[:-4] + ".txt", encoding="utf-8").read()
        prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=ref_text)
        t = time.time(); out = []
        for s in TEST:
            wavs, sr = m.generate_voice_clone(text=s, language="German", voice_clone_prompt=prompt)
            out += [wavs[0], np.zeros(int(sr * 0.25), np.float32)]
        sf.write(os.path.join(PROBEN, f"{name}_test.wav"), np.concatenate(out), sr)
        print(f"  {name}: Testsätze in {time.time() - t:.0f}s", flush=True)


if __name__ == "__main__":
    {"design": design, "test": test}.get((sys.argv[1:] or ["?"])[0], lambda: print(__doc__))()
