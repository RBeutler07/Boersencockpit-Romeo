"""Sprachspur mit Wort-Timing -> build/voice.wav + build/timeline.json
Aufruf:  python tts.py skripte/2026-12-03.py

Stimmen (ENGINE):
- "qwen"   (Standard, gratis, lokal): Qwen3-TTS klont die selbst designten Stimmen aus stimmen/*.wav.
           Läuft in der Umgebung tts-env (siehe qwen_speak.py). Neue Stimmen designen: qwen_stimmen.py
- "eleven" (kostenpflichtig): ElevenLabs, Schlüssel in .env (siehe elevenlabs.py)
- "edge"   (gratis, Notlösung, klingt computerhaft): Microsoft Edge-TTS
Fällt Qwen aus (z.B. tts-env fehlt), wird automatisch Edge-TTS genommen.
Englische Namen im Original schreiben (S&P 500, Wall Street, Cybersecurity).
"""
import asyncio, json, os, re, subprocess, sys, importlib.util, wave
import numpy as np

ENGINE = "qwen"
VOICES = {
    "bulle": dict(qwen="bulle_2", eleven=None, eleven_settings=dict(speed=1.1),
                  voice="de-DE-FlorianMultilingualNeural", rate="+6%", pitch="+0Hz"),
    "baer":  dict(qwen="baer_1", eleven=None, eleven_settings=dict(speed=1.05, style=0.25),
                  voice="de-DE-FlorianMultilingualNeural", rate="+2%", pitch="-6Hz"),
}
SR = 44100
GAP_LINE = 0.15      # Pause zwischen Sätzen im selben Thema
GAP_SEG = 0.60       # Pause bei Themenwechsel
GAP_SPEAKER = 0.80   # Pause bei Wechsel Bulle <-> Bär
MAX_PAUSE = 0.22     # längste erlaubte Pause innerhalb eines Satzes (Qwen macht sonst bis 1 s)
HERE = os.path.dirname(os.path.abspath(__file__))


def load_lexicon():
    """aussprache.txt: 'Wort = Aussprache' -> Liste (Regex, Ersatz)"""
    p = os.path.join(HERE, "aussprache.txt"); lex = []
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.split("#", 1)[0].strip()
            if "=" not in line: continue
            a, b = (x.strip() for x in line.split("=", 1))
            if a: lex.append((re.compile(r"(?<![\w&])" + re.escape(a) + r"(?![\w&])"), b))
    lex.sort(key=lambda r: -len(r[0].pattern))   # längere Einträge zuerst
    return lex


def apply_lexicon(text, lex):
    for rx, rep in lex: text = rx.sub(rep, text)
    return text


def compress_pauses(x, max_pause=MAX_PAUSE):
    """Stille innerhalb eines Satzes auf max_pause kürzen, Anfang/Ende sauber abschneiden."""
    hop = SR // 100
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)])
    v = e > max(1e-4, np.percentile(e, 90) * 0.06)
    idx = np.where(v)[0]
    if not len(idx): return x
    keep = np.zeros(len(v), bool); keep[idx[0]:idx[-1] + 1] = True
    run_start = None; mp = int(max_pause * 100)
    for i in range(idx[0], idx[-1] + 1):
        if not v[i]:
            if run_start is None: run_start = i
        elif run_start is not None:
            if i - run_start > mp:
                a = run_start + mp // 2; b = i - (mp - mp // 2)
                keep[a:b] = False
            run_start = None
    keep[max(0, idx[0] - 2):idx[0]] = True; keep[idx[-1] + 1:idx[-1] + 4] = True
    parts = [x[i * hop:(i + 1) * hop] for i in np.where(keep)[0]]
    return np.concatenate(parts) if parts else x


def load_script(path):
    spec = importlib.util.spec_from_file_location("s", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def tts_env_python():
    for p in (os.path.join(HERE, "..", "tts-env", "Scripts", "python.exe"), os.path.join(HERE, "..", "tts-env", "bin", "python"),
              os.path.join(HERE, "tts-env", "Scripts", "python.exe"), os.path.join(HERE, "tts-env", "bin", "python")):
        if os.path.exists(p): return os.path.abspath(p)
    return None


def to_pcm(src):
    """beliebige Audiodatei -> float32 mono 44.1 kHz"""
    tmp = src + ".44k.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return x


def trim(x, words):
    a = np.abs(x); idx = np.where(a > 10 ** (-42 / 20))[0]
    s0 = max(0, idx[0] - int(SR * 0.015)) if len(idx) else 0
    s1 = min(len(x), idx[-1] + int(SR * 0.04)) if len(idx) else len(x)
    x = x[s0:s1]; x = x / (np.abs(x).max() + 1e-9) * 0.89
    off = s0 / SR
    return x, [(max(0, a_ - off), max(0, b_ - off), t) for a_, b_, t in words]


def syllables(w):
    w = w.lower()
    if re.fullmatch(r"[\d.,']+", w): return max(2, len(re.sub(r"\D", "", w)) * 2)
    if w.isupper() or "&" in w: return max(1, len(re.sub(r"\W", "", w)))
    return max(1, len(re.findall(r"[aeiouyäöü]+", w)))


def estimate_words(x, text):
    """Wort-Zeiten schätzen (Qwen liefert keine): Silben auf die gesprochenen Abschnitte verteilen,
    Satzzeichen an echte Pausen legen."""
    words = [w for w in text.split() if re.search(r"\w", w)]
    if not words: return []
    hop = SR // 100
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)])
    voiced = e > max(1e-4, np.percentile(e, 90) * 0.08)
    # Pausen (>= 120 ms) finden
    pauses, run = [], 0
    for i, v in enumerate(voiced):
        if not v: run += 1
        else:
            if run >= 12: pauses.append(((i - run) / 100, i / 100))
            run = 0
    # Wörter in Phrasen an Satzzeichen trennen
    phrases, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[,.!?:;–]$", w): phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    # Phrasengrenzen auf die grössten Pausen legen
    dur = len(x) / SR
    nb = min(len(phrases) - 1, len(pauses))
    cuts = sorted(sorted(pauses, key=lambda p: p[0] - p[1])[:nb])
    bounds = [0.0] + [(p[0] + p[1]) / 2 for p in cuts] + [dur]
    if nb < len(phrases) - 1:   # zu wenige Pausen -> Phrasen zusammenlegen
        merged = phrases[:nb] + [sum(phrases[nb:], [])]; phrases = merged
    out = []
    for ph, a, b in zip(phrases, bounds[:-1], bounds[1:]):
        # innerhalb der Phrase nur stimmhafte Zeit zählen
        fr = np.arange(int(a * 100), min(len(voiced), int(b * 100)))
        vf = fr[voiced[fr]] if len(fr) else fr
        if len(vf) == 0: vf = fr if len(fr) else np.array([int(a * 100)])
        weights = np.array([syllables(w) for w in ph], float); cum = np.concatenate([[0], np.cumsum(weights)]) / weights.sum()
        for k, w in enumerate(ph):
            i0 = vf[min(len(vf) - 1, int(cum[k] * (len(vf) - 1)))]; i1 = vf[min(len(vf) - 1, int(cum[k + 1] * (len(vf) - 1)))]
            out.append((i0 / 100, max(i0 + 5, i1) / 100, w.strip(",.!?:;")))
    return out


# ---------------- Engines ----------------
def run_qwen(items, outdir):
    py = tts_env_python()
    if not py: raise RuntimeError("tts-env nicht gefunden")
    lex = load_lexicon()
    jobs = [dict(text=apply_lexicon(t, lex), speaker=sp, out=os.path.abspath(f"{outdir}/q{i:03d}.wav")) for i, (t, sp) in enumerate(items)]
    cfg = dict(voices={sp: v["qwen"] for sp, v in VOICES.items()}, jobs=jobs)
    jp = os.path.abspath(f"{outdir}/qwen_jobs.json"); json.dump(cfg, open(jp, "w", encoding="utf-8"), ensure_ascii=False)
    env = dict(os.environ, HF_HUB_OFFLINE="1", PYTHONIOENCODING="utf-8")
    for _ in range(8):   # Neustart, wenn qwen_speak.py wegen Speicher beendet (Cloud: 16 GB, ohne GPU)
        r = subprocess.run([py, os.path.join(HERE, "qwen_speak.py"), jp], env=env)
        if r.returncode == 0: break
        if r.returncode != 75 and not any(not os.path.exists(j["out"]) for j in jobs): break
    else:
        raise RuntimeError("Qwen nicht fertig")
    if any(not os.path.exists(j["out"]) for j in jobs): raise RuntimeError("Qwen: Sätze fehlen")
    res = []
    for j, (t, sp) in zip(jobs, items):
        x = to_pcm(j["out"]); x = compress_pauses(x); x, _ = trim(x, [])
        res.append((x, estimate_words(x, t)))   # Wörter aus Originaltext -> gelbes Wort zeigt normale Schreibweise
    return res


async def edge_one(text, speaker, out, sem):
    import edge_tts
    v = VOICES[speaker]
    async with sem:
        for attempt in range(4):
            try:
                c = edge_tts.Communicate(text, v["voice"], rate=v["rate"], pitch=v["pitch"], boundary="WordBoundary")
                mp3, words = bytearray(), []
                async for ch in c.stream():
                    if ch["type"] == "audio": mp3 += ch["data"]
                    elif ch["type"] == "WordBoundary":
                        words.append((ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]))
                break
            except Exception:
                if attempt == 3: raise
                await asyncio.sleep(2 + attempt * 3)
    open(out + ".mp3", "wb").write(mp3)
    x = to_pcm(out + ".mp3"); os.remove(out + ".mp3")
    return trim(x, words)


def espeak_one(text, speaker, out):
    """Letzte Notlösung ohne Internet: espeak-ng (Linux). Klingt roboterhaft."""
    vo = {"bulle": ["-v", "de+m3", "-s", "175", "-p", "55"], "baer": ["-v", "de+m7", "-s", "160", "-p", "25"]}[speaker]
    subprocess.run(["espeak-ng", *vo, "-w", out + ".wav", text], check=True)
    x = to_pcm(out + ".wav"); os.remove(out + ".wav")
    x = compress_pauses(x); x, _ = trim(x, [])
    return x, estimate_words(x, text)


def eleven_one(text, speaker, out, prev, nxt):
    import elevenlabs, time
    v = VOICES[speaker]
    for attempt in range(4):
        try:
            mp3, words = elevenlabs.speak(text, v["eleven"], v.get("eleven_settings"), prev, nxt); break
        except Exception:
            if attempt == 3: raise
            time.sleep(2 + attempt * 4)
    open(out + ".mp3", "wb").write(mp3)
    x = to_pcm(out + ".mp3"); os.remove(out + ".mp3")
    return trim(x, words)


async def synth_all(s, outdir):
    items, ctx = [], []
    for si, seg in enumerate(s.SEGMENTS):
        ls = seg["lines"]
        for li, ln in enumerate(ls):
            items.append((ln["say"], seg["speaker"]))
            ctx.append((f"{outdir}/l{si:02d}_{li}", ls[li - 1]["say"] if li else None, ls[li + 1]["say"] if li + 1 < len(ls) else None))
    engine = ENGINE
    if engine == "qwen":
        try:
            return run_qwen(items, outdir)
        except Exception as e:
            print(f"!! Qwen fehlgeschlagen ({e}) – nehme Edge-TTS", flush=True); engine = "edge"
    if engine == "eleven":
        import elevenlabs
        if elevenlabs.api_key() and all(v.get("eleven") for v in VOICES.values()):
            return [await asyncio.to_thread(eleven_one, t, sp, c[0], c[1], c[2]) for (t, sp), c in zip(items, ctx)]
        print("!! ElevenLabs nicht eingerichtet – nehme Edge-TTS"); engine = "edge"
    sem = asyncio.Semaphore(5); lex = load_lexicon()
    try:
        return await asyncio.gather(*[edge_one(apply_lexicon(t, lex), sp, c[0], sem) for (t, sp), c in zip(items, ctx)])
    except Exception as e:
        print(f"!! Edge-TTS fehlgeschlagen ({type(e).__name__}) – nehme espeak-ng", flush=True)
    return [espeak_one(apply_lexicon(t, lex), sp, c[0]) for (t, sp), c in zip(items, ctx)]


async def main(script_path, outdir=os.path.join(HERE, "build")):
    os.makedirs(outdir, exist_ok=True)
    s = load_script(script_path)
    results = iter(await synth_all(s, outdir))
    audio, t, timeline = [np.zeros(int(SR * 0.25), np.float32)], 0.25, []
    prev_sp = None
    for si, seg in enumerate(s.SEGMENTS):
        if prev_sp and prev_sp != seg["speaker"]:
            audio.append(np.zeros(int(SR * (GAP_SPEAKER - GAP_SEG)), np.float32)); t += GAP_SPEAKER - GAP_SEG
        prev_sp = seg["speaker"]
        seg_start, lines = t, []
        for li, ln in enumerate(seg["lines"]):
            pcm, words = next(results)
            d = len(pcm) / SR
            lines.append(dict(start=t, end=t + d, show=ln.get("show", ln["say"]), say=ln["say"], pose=ln.get("pose"), vis=ln.get("vis"),
                              cam=ln.get("cam"), words=[(t + a, t + b, w) for a, b, w in words]))
            last = li == len(seg["lines"]) - 1
            gap = GAP_SEG if last else GAP_LINE
            audio += [pcm, np.zeros(int(SR * gap), np.float32)]; t += d + gap
        timeline.append(dict(speaker=seg["speaker"], bg=seg.get("bg", "boerse"), particles=seg.get("particles"), img=seg.get("img"),
                             start=seg_start, end=t, lines=lines))
    audio.append(np.zeros(int(SR * 1.8), np.float32)); t += 1.8
    pcm = (np.clip(np.concatenate(audio), -1, 1) * 32767).astype(np.int16)
    with wave.open(f"{outdir}/voice.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    json.dump(dict(date=s.DATE_LABEL, hook=getattr(s, "HOOK", None), duration=t, segments=timeline),
              open(f"{outdir}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Dauer: {t:.1f} s")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
