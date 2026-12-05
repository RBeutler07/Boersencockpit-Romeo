"""Sucht in der öffentlichen ElevenLabs-Bibliothek deutsche Stimmen, die einer Referenz (z.B. einem TikTok-Video)
am ähnlichsten klingen: Tonhöhe, Klangfarbe (Mel-Spektrum), Lebendigkeit und Tempo.
Es werden nur die öffentlichen Hörproben der Bibliothek geladen (kostet keine Zeichen).

  python stimmen_eleven.py suchen REFERENZ.mov [REFERENZ2.mov ...]   -> stimmproben/eleven/*.mp3 + rangliste.txt
  python stimmen_eleven.py testen NR [NR ...]                         -> übernimmt Stimmen ins Konto, spricht Testsatz
"""
import json, os, subprocess, sys, tempfile, urllib.request, wave
import numpy as np
import elevenlabs as el

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "stimmproben", "eleven")
SR = 16000
TEST = ("Guten Morgen! Die Wall Street hat sich wacker gehalten: Der S&P 500 schloss mit plus null Komma null sechs Prozent. "
        "Und Bitcoin? Ist um zwölf Prozent eingebrochen – der tiefste Stand seit August zweitausendvierundzwanzig.")


def load(path, start=0, dur=None):
    f = tempfile.mktemp(suffix=".wav")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-i", path] + (["-t", str(dur)] if dur else []) + ["-vn", "-ac", "1", "-ar", str(SR), f]
    subprocess.run(cmd, check=True)
    with wave.open(f) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(f); return x


def mel_fb(n_fft=512, n=40, lo=80, hi=7600):
    m = lambda f: 2595 * np.log10(1 + f / 700); im = lambda m_: 700 * (10 ** (m_ / 2595) - 1)
    pts = im(np.linspace(m(lo), m(hi), n + 2)); bins = np.floor((n_fft + 1) * pts / SR).astype(int)
    fb = np.zeros((n, n_fft // 2 + 1))
    for i in range(n):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]
        fb[i, a:b] = (np.arange(a, b) - a) / max(1, b - a); fb[i, b:c] = (c - np.arange(b, c)) / max(1, c - b)
    return fb


FB = mel_fb()


def features(x):
    hop, win = 160, 512
    n = (len(x) - win) // hop
    fr = np.stack([x[i * hop:i * hop + win] for i in range(n)]) * np.hanning(win)
    e = np.sqrt((fr ** 2).mean(1)) + 1e-9; db = 20 * np.log10(e)
    voiced = db > np.percentile(db, 95) - 22
    spec = np.abs(np.fft.rfft(fr[voiced], 512)) ** 2
    mel = np.log(spec @ FB.T + 1e-10); mel = mel.mean(0); mel -= mel.mean()
    f0 = []
    for i in np.where(voiced)[0][::2]:
        s = x[i * hop:i * hop + 640]; s = s - s.mean(); ac = np.correlate(s, s, "full")[len(s) - 1:]
        lo, hi = SR // 350, SR // 60; k = lo + np.argmax(ac[lo:hi])
        if ac[k] > 0.45 * ac[0]: f0.append(SR / k)
    f0 = np.array(f0) if f0 else np.array([120.0])
    sm = np.convolve(e, np.ones(5) / 5, "same"); sdb = 20 * np.log10(sm)
    thr = np.percentile(db, 95) - 22
    peaks = sum(1 for i in range(8, n - 1) if sm[i] > sm[i - 1] and sm[i] >= sm[i + 1] and sdb[i] > thr + 6 and sdb[i] - sdb[i - 8:i].min() > 4)
    return dict(mel=mel, f0=float(np.median(f0)), f0_var=float(np.std(12 * np.log2(f0 / np.median(f0)))),
                rate=peaks / (voiced.sum() * hop / SR + 1e-9))


def distance(a, b):
    timbre = np.linalg.norm(a["mel"] - b["mel"]) / np.sqrt(len(a["mel"]))
    pitch = abs(12 * np.log2(a["f0"] / b["f0"])) / 3          # 3 Halbtöne = 1
    lively = abs(a["f0_var"] - b["f0_var"]) / 1.5
    return timbre * 1.0 + pitch * 1.2 + lively * 0.6


def suchen(refs):
    os.makedirs(OUT, exist_ok=True)
    ref_feats = [features(load(r, 2, 150)) for r in refs]
    ref = dict(mel=np.mean([f["mel"] for f in ref_feats], 0), f0=float(np.mean([f["f0"] for f in ref_feats])),
               f0_var=float(np.mean([f["f0_var"] for f in ref_feats])), rate=float(np.mean([f["rate"] for f in ref_feats])))
    print(f"Referenz: Tonhöhe {ref['f0']:.0f} Hz, Lebendigkeit {ref['f0_var']:.2f}, Tempo {ref['rate']:.1f} Silben/s")
    cands, seen = [], set()
    for extra in (dict(), dict(use_cases="social_media"), dict(use_cases="narrative_story"), dict(category="professional"),
                  dict(age="young"), dict(age="middle_aged")):
        try:
            for v in el.shared_voices(page_size=50, **extra):
                if v["voice_id"] not in seen and v.get("preview_url"):
                    seen.add(v["voice_id"]); cands.append(v)
        except RuntimeError as e:
            print("Hinweis:", e)
    print(f"{len(cands)} deutsche Männerstimmen gefunden, vergleiche Hörproben …")
    res = []
    for v in cands:
        try:
            p = os.path.join(OUT, f"_tmp_{v['voice_id']}.mp3")
            urllib.request.urlretrieve(v["preview_url"], p)
            f = features(load(p)); os.remove(p)
            res.append((distance(ref, f), v, f))
        except Exception as e:
            print("  übersprungen:", v.get("name"), e)
    res.sort(key=lambda r: r[0])
    lines = [f"Referenz: {', '.join(os.path.basename(r) for r in refs)} | Tonhöhe {ref['f0']:.0f} Hz | Lebendigkeit {ref['f0_var']:.2f}\n",
             "Nr  Abstand  Tonhöhe  Name (Akzent, Alter) – Beschreibung"]
    keep = []
    for i, (d, v, f) in enumerate(res[:10], 1):
        name = f"{i:02d}_{''.join(c for c in v['name'] if c.isalnum())[:24]}"
        urllib.request.urlretrieve(v["preview_url"], os.path.join(OUT, name + ".mp3"))
        lines.append(f"{i:2d}  {d:6.2f}  {f['f0']:5.0f} Hz  {v['name']} ({v.get('accent')}, {v.get('age')}) – {v.get('descriptive') or ''} {v.get('use_case') or ''}")
        keep.append(dict(nr=i, name=v["name"], voice_id=v["voice_id"], public_owner_id=v["public_owner_id"], distance=d))
    open(os.path.join(OUT, "rangliste.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    json.dump(keep, open(os.path.join(OUT, "kandidaten.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(lines))


def testen(nrs):
    keep = {k["nr"]: k for k in json.load(open(os.path.join(OUT, "kandidaten.json"), encoding="utf-8"))}
    mine = {v["name"]: v["voice_id"] for v in el.my_voices()}
    for nr in map(int, nrs):
        k = keep[nr]; nm = f"Cockpit {k['name']}"[:40]
        vid = mine.get(nm) or el.add_shared(k["public_owner_id"], k["voice_id"], nm)
        mp3, _ = el.speak(TEST, vid)
        p = os.path.join(OUT, f"test_{nr:02d}_{''.join(c for c in k['name'] if c.isalnum())[:24]}.mp3")
        open(p, "wb").write(mp3)
        print(f"Nr {nr}: {k['name']}  -> eigene Voice-ID {vid}  -> {p}")


if __name__ == "__main__":
    if not el.api_key(): sys.exit("Kein API-Schlüssel: Datei .env mit ELEVENLABS_API_KEY=... im Projektordner anlegen.")
    cmd, *args = sys.argv[1:] or ["?"]
    if cmd == "suchen": suchen(args)
    elif cmd == "testen": testen(args)
    else: print(__doc__)
