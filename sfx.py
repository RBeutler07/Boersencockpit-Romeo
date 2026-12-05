"""Selbst synthetisierte Soundeffekte und Hintergrund-Beat (numpy, keine fremden Audiodateien)."""
import numpy as np

SR = 44100
rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=0.004, r=None):
    e = np.ones(n)
    na = max(1, int(SR * a)); e[:na] = np.linspace(0, 1, na)
    if r:
        e *= np.exp(-np.arange(n) / (SR * r))
    return e


def pop():
    t = _t(0.12); f = 1100 * np.exp(-t * 28) + 260
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.035)
    s[:200] += rng.normal(0, 0.4, 200) * np.linspace(1, 0, 200)
    return s * 0.9


def tick():
    t = _t(0.06); s = np.sin(2 * np.pi * 1800 * t) * env(len(t), 0.001, 0.012)
    return s * 0.6


def whoosh(d=0.38):
    n = int(SR * d); x = rng.normal(0, 1, n)
    out = np.zeros(n); y = 0.0
    for i in range(n):  # Tiefpass mit wanderndem Koeffizienten
        a = 0.02 + 0.25 * np.sin(np.pi * i / n) ** 2
        y += a * (x[i] - y); out[i] = y
    out *= np.sin(np.pi * np.arange(n) / n) ** 1.5
    return out / (np.abs(out).max() + 1e-9) * 0.55


def ding():
    t = _t(0.9); s = 0
    for f, a in ((1318.5, 1.0), (2637, 0.35), (3955, 0.15), (1975.5, 0.4)):
        s = s + a * np.sin(2 * np.pi * f * t)
    return s * env(len(t), 0.002, 0.22) * 0.32


def coin():
    a = np.sin(2 * np.pi * 1976 * _t(0.09)) * env(int(SR * 0.09), 0.001, 0.05)
    b = np.sin(2 * np.pi * 2637 * _t(0.5)) * env(int(SR * 0.5), 0.001, 0.12)
    return np.concatenate([a, b]) * 0.35


def bwomp():
    t = _t(0.55); f = 320 * np.exp(-t * 3.2) + 60
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * env(len(t), 0.005, 0.25)
    return s * 0.45


def riser(d=0.6):
    t = _t(d); f = 300 + 900 * (t / d) ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2 * 0.25
    return s + whoosh(d) * 0.4


def boom():
    t = _t(0.9); f = 90 * np.exp(-t * 4) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.3)
    s[:3000] += rng.normal(0, 0.5, 3000) * np.linspace(1, 0, 3000)
    return s * 0.8


SFX = dict(pop=pop, tick=tick, whoosh=whoosh, ding=ding, coin=coin, bwomp=bwomp, riser=riser, boom=boom)
_cache = {}


def get(name):
    if name not in _cache:
        _cache[name] = SFX[name]().astype(np.float32)
    return _cache[name]


# ---------- Hintergrund-Beat: lockerer News-/Lo-Fi-Groove, 100 BPM ----------
def music(dur, bpm=100):
    n = int(SR * dur); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    beat = 60 / bpm; bar = beat * 4
    # Akkorde (Am – F – C – G), weiches Pad
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0 * 1.3348, 329.63, 392.0), (196.0, 246.94, 293.66)]
    chords[2] = (261.63, 329.63, 392.0)
    bass = [110.0, 87.31, 130.81, 98.0]
    def add(sig, t0, pan=0.0):
        i = int(t0 * SR)
        if i >= n: return
        sig = sig[: n - i]
        L[i:i + len(sig)] += sig * (1 - pan) ; R[i:i + len(sig)] += sig * (1 + pan)
    tb = _t(bar)
    pad_env = np.minimum(1, tb / 0.25) * np.minimum(1, (bar - tb) / 0.3)
    kick_t = _t(0.35); kick = np.sin(2 * np.pi * np.cumsum(120 * np.exp(-kick_t * 18) + 45) / SR) * env(len(kick_t), 0.001, 0.12)
    hat_n = int(SR * 0.05); hat = rng.normal(0, 1, hat_n); hat = (hat - np.convolve(hat, np.ones(4) / 4, "same")) * env(hat_n, 0.001, 0.012)
    clap_n = int(SR * 0.18); clap = rng.normal(0, 1, clap_n) * env(clap_n, 0.002, 0.04)
    clap = np.convolve(clap, np.ones(6) / 6, "same")
    k = 0; t0 = 0.0
    while t0 < dur:
        ci = k % 4
        pad = sum(np.sin(2 * np.pi * f * tb) + 0.3 * np.sin(2 * np.pi * 2 * f * tb + 0.5) for f in chords[ci]) * pad_env * 0.05
        add(pad, t0)
        for b in range(4):
            tt = t0 + b * beat
            add(kick * 0.55, tt) if b in (0, 2) else add(clap * 0.18, tt)
            add(hat * 0.12, tt + beat / 2, 0.3); add(hat * 0.07, tt, -0.3)
            bt = _t(beat * 0.9); add(np.sin(2 * np.pi * bass[ci] * bt) * env(len(bt), 0.01, 0.25) * 0.22, tt)
            # kleine Pluck-Melodie
            if (k + b) % 3 == 0:
                f = chords[ci][(b + k) % 3] * 2
                pt = _t(0.35); add(np.sin(2 * np.pi * f * pt) * env(len(pt), 0.002, 0.08) * 0.07, tt + beat / 2, 0.4)
        k += 1; t0 += bar
    fade = int(SR * 1.5)
    for ch in (L, R):
        ch[-fade:] *= np.linspace(1, 0, fade)
    return np.stack([L, R], 1)
