"""Rendert das Börsencockpit-Video im TikTok-Stil (1080x1920, 30 fps) aus build/timeline.json + build/voice.wav.
- Figur gross in der Mitte mit Kamera-Zooms, gesprochenes Wort gelb über dem Kopf
- Oben: Symbol + Schlagzeile / Kurs-Badges, die mit Soundeffekt reinploppen
- Skizzierte Hintergründe, fallende Münzen/Bits (keine Untertitel unten – nur das gelbe Wort)
- Ton: Stimme + Hintergrund-Beat (geduckt) + Soundeffekte, Stereo
Aufruf: python render.py build "videos/Boersencockpit 2026-12-03.mp4"
"""
import hashlib, json, re, math, os, subprocess, sys, wave
import numpy as np
import logos
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sfx, bilder

W, H = 1080, 1920
FPS = int(os.environ.get("FPS", 60))
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 232, 241)
LINE = (203, 196, 216)
# Tagesvarianten: Hintergrundfarbe, Linienfarbe, Hook-Verlauf (oben, unten), Strahlen
PALETTES = [
    dict(bg=(236, 232, 241), line=(203, 196, 216), hook=((255, 120, 30), (214, 30, 40)), ray=(255, 150, 60)),    # Lavendel / Orange-Rot
    dict(bg=(229, 236, 245), line=(192, 205, 224), hook=((40, 120, 255), (90, 30, 200)), ray=(90, 160, 255)),    # Himmelblau / Blau-Violett
    dict(bg=(231, 241, 236), line=(190, 214, 202), hook=((20, 170, 140), (10, 90, 130)), ray=(70, 200, 170)),    # Mint / Petrol
    dict(bg=(243, 238, 228), line=(218, 206, 186), hook=((255, 170, 20), (230, 80, 20)), ray=(255, 200, 80)),    # Sand / Gold-Orange
    dict(bg=(243, 232, 238), line=(220, 196, 210), hook=((240, 60, 140), (130, 30, 160)), ray=(255, 110, 180)),  # Rosé / Magenta
]
TRANSITIONS = ("fade", "push", "zoom", "whip")
INK = (27, 31, 59)
GREEN, RED, YELLOW = (22, 163, 74), (220, 38, 38), (255, 214, 10)
ANTON = os.path.join(HERE, "fonts/Anton-Regular.ttf")
INTER_XB = os.path.join(HERE, "fonts/Inter-ExtraBold.otf")
INTER_B = os.path.join(HERE, "fonts/Inter-Bold.otf")
_fc = {}


def F(path, size):
    k = (path, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))


def back_out(x):
    x = clamp(x); c1 = 2.2; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def smooth(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def fmt_pct(v):
    return ("+" if v >= 0 else "−") + f"{abs(v):.2f}".replace(".", ",") + " %"


# ======================= Hintergründe (skizziert, blass) =======================
PW, PH = W + 120, H + 80   # etwas grösser für langsames Schwenken


def _columns(d, x0, x1, y0, y1, n, c, w=4):
    d.polygon([(x0 - 40, y0), ((x0 + x1) / 2, y0 - 190), (x1 + 40, y0)], outline=c, width=w)
    d.line([(x0 - 40, y0 + 24), (x1 + 40, y0 + 24)], fill=c, width=w)
    for i in range(n):
        cx = x0 + 30 + i * (x1 - x0 - 60) / (n - 1)
        d.rectangle([cx - 30, y0 + 44, cx + 30, y1], outline=c, width=w)
        for k in (1, 2, 3):
            d.line([(cx - 30 + k * 15, y0 + 54), (cx - 30 + k * 15, y1 - 8)], fill=c, width=2)
    for k in range(5):
        d.line([(x0 - 70 - k * 34, y1 + 18 + k * 24), (x1 + 70 + k * 34, y1 + 18 + k * 24)], fill=c, width=w)


def make_scene(name):
    im = Image.new("RGB", (PW, PH), BG); d = ImageDraw.Draw(im); c = LINE
    rng = np.random.default_rng(sum(map(ord, name)))
    if name in ("boerse", "fed"):
        _columns(d, 150, PW - 150, 620, 1380, 8 if name == "boerse" else 6, c)
        if name == "fed":
            d.arc([PW / 2 - 170, 250, PW / 2 + 170, 590], 180, 360, fill=c, width=5)
            d.line([(PW / 2, 250), (PW / 2, 150)], fill=c, width=5); d.rectangle([PW / 2, 150, PW / 2 + 90, 200], outline=c, width=4)
        # Fluchtlinien-Boden
        for k in range(-6, 7):
            d.line([(PW / 2 + k * 30, 1500), (PW / 2 + k * 260, PH)], fill=(222, 216, 232), width=3)
    elif name == "city":
        x = 0
        while x < PW:
            bw = int(rng.integers(110, 230)); bh = int(rng.integers(500, 1150)); y0 = 1450 - bh
            d.rectangle([x, y0, x + bw, 1450], outline=c, width=4)
            for wy in range(y0 + 30, 1430, 46):
                for wx in range(x + 18, x + bw - 24, 36):
                    d.rectangle([wx, wy, wx + 16, wy + 24], outline=(218, 212, 228), width=2)
            x += bw + int(rng.integers(8, 30))
        d.line([(0, 1452), (PW, 1452)], fill=c, width=5)
    elif name == "coins":
        cx, cy, r = PW / 2, 760, 440
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c, width=6); c = (214, 208, 226)
        d.ellipse([cx - r + 50, cy - r + 50, cx + r - 50, cy + r - 50], outline=(220, 214, 230), width=5)
        f = F(ANTON, 520); tw = d.textlength("B", font=f)
        d.text((cx - tw / 2, cy - 400), "B", font=f, fill=None, stroke_width=6, stroke_fill=c)
        d.line([(cx - 40, cy - 330), (cx - 40, cy + 330)], fill=c, width=8); d.line([(cx + 40, cy - 330), (cx + 40, cy + 330)], fill=c, width=8)
    elif name == "chip":
        for _ in range(46):
            x, y = int(rng.integers(0, PW)), int(rng.integers(150, 1500))
            pts = [(x, y)]
            for _ in range(4):
                if rng.random() < 0.5: x += int(rng.integers(-220, 220))
                else: y += int(rng.integers(-220, 220))
                pts.append((x, y))
            d.line(pts, fill=c, width=4)
            d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=c, width=4)
        d.rounded_rectangle([PW / 2 - 260, 520, PW / 2 + 260, 1040], 30, outline=c, width=7)
    elif name == "alps":
        pts = [(0, 1250), (180, 800), (300, 980), (520, 520), (700, 900), (860, 700), (1000, 950), (PW, 650), (PW, 1250)]
        d.line(pts, fill=c, width=6)
        d.line([(440, 640), (520, 520), (600, 690)], fill=c, width=4)
        for k in range(4): d.line([(0, 1300 + k * 40), (PW, 1300 + k * 40)], fill=(222, 216, 232), width=3)
    elif name == "outro":
        pass
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    return im.convert("RGBA")


def make_hook_bg(pal, photo=None):
    g = np.linspace(0, 1, PH)[:, None]
    top, bot = np.array(pal["hook"][0]), np.array(pal["hook"][1])
    arr = (top * (1 - g) + bot * g)[:, None, :].repeat(PW, 1).reshape(PH, PW, 3)
    im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
    # Sonnenstrahlen
    for k in range(18):
        a = k * math.pi / 9
        d.line([(PW / 2, 700), (PW / 2 + 1800 * math.cos(a), 700 + 1800 * math.sin(a))], fill=pal["ray"], width=40)
    im = im.filter(ImageFilter.GaussianBlur(2))
    if photo:   # Foto (z.B. Börsengebäude) in Graustufen in den Verlauf einblenden
        ph = bilder.cover(Image.open(photo).convert("L"), PW, PH)
        ph = np.asarray(ph.filter(ImageFilter.GaussianBlur(1.5)), np.float32)[..., None] / 255.0
        lo = ph[int(PH * 0.42):].mean()
        a = np.asarray(im, np.float32)
        mask = np.clip((np.linspace(0, 1, PH)[:, None, None] - 0.30) / 0.25, 0, 1)   # oben frei für den Titel
        a = a * (1 - mask * 0.75) + a * (0.25 + 1.1 * ph / max(lo * 2, 0.3)) * mask * 0.75
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    else:
        d = ImageDraw.Draw(im); _columns(d, 150, PW - 150, 900, 1600, 8, tuple(int(c * 0.55) for c in pal["hook"][1]), w=6)
    return im.convert("RGBA")


# ======================= Grafik-Bausteine =======================
def text_img(txt, font, fill, stroke=0, sfill=None, shadow=False):
    """Text als RGBA-Bild. fill='gold' = Goldverlauf."""
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    x0, y0, x1, y1 = tmp.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    pad = 16; w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (w, h), 0); ImageDraw.Draw(sh).text((pad - x0 + 4, pad - y0 + 7), txt, font=font, fill=110, stroke_width=stroke)
        sh = sh.filter(ImageFilter.GaussianBlur(5)); im.paste((40, 20, 60, 255), (0, 0), sh)
    if fill == "gold":
        mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).text((pad - x0, pad - y0), txt, font=font, fill=255)
        g = np.linspace(0, 1, h)[:, None]
        grad = (np.array([255, 232, 110]) * (1 - g) + np.array([246, 150, 20]) * g)[:, None, :].repeat(w, 1).reshape(h, w, 3)
        gi = Image.fromarray(grad.astype(np.uint8)).convert("RGBA")
        if stroke:
            ImageDraw.Draw(im).text((pad - x0, pad - y0), txt, font=font, fill=sfill, stroke_width=stroke, stroke_fill=sfill)
        im.paste(gi, (0, 0), mask)
    else:
        ImageDraw.Draw(im).text((pad - x0, pad - y0), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return im


def fit_font(txt, path, size, maxw):
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    while d.textlength(txt, font=F(path, size)) > maxw and size > 20: size -= 4
    return F(path, size)


def badge(v, size=56):
    col = GREEN if v >= 0 else RED
    t = text_img(fmt_pct(v), F(ANTON, size), "white")
    w, h = t.size[0] + 20, int(size * 1.35)
    b = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle([0, 0, w - 1, h - 1], 10, fill=col)
    b.alpha_composite(t, ((w - t.size[0]) // 2, (h - t.size[1]) // 2 + 2))
    return b


_icons = {}


def icon(name, size):
    k = (name, size)
    if k not in _icons:
        _icons[k] = Image.open(os.path.join(HERE, "icons", f"{name}.png")).convert("RGBA").resize((size, size), Image.LANCZOS)
    return _icons[k]


NUMWORD = re.compile(r"(null|komma|und|ein|eins|eine|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|zwanzig|dreissig|"
                     r"vierzig|fünfzig|sechzig|siebzig|achtzig|neunzig|hundert|tausend|zehntausend|zig|zehn)+")
FILLER = set("""der die das den dem des ein eine einen einem einer eines und oder aber ist sind war waren hat haben hatte
zu zur zum im in ins am an auf aus mit von vom vor für bei bis es er sie wir ich man so auch noch nur um als wie ob dass doch wird
werden wurde nicht kein keine sich sein seine ihre ihr uns da dann denn schon mal prozent punkte punkten""".split())
HEAD_COL = dict(navy=INK, red=RED, green=GREEN, gold="gold")


def build_vis(v, prev):
    """-> Liste von Elementen (img, cx, cy, delay, sfx). cx/cy = Mittelpunkt im Bild."""
    els = []
    if v.get("watch"):   # Ausblick: zwei Spalten CHANCEN / RISIKEN (ohne Zahlen)
        w = v["watch"]; prevw = (prev or {}).get("watch") or {}
        y = 175
        if v.get("head"):
            hi = text_img(v["head"], fit_font(v["head"], ANTON, 100, 980), INK)
            els.append(dict(img=hi, cx=W / 2, cy=y + hi.size[1] / 2, delay=0 if not prevw else -9, sfx="pop" if not prevw else None))
            y += hi.size[1] + 10
        k = 0
        for col, key, label, ic in ((0, "up", "CHANCEN", "arrow_up"), (1, "down", "RISIKEN", "arrow_down")):
            cx = W / 2 + (-250 if col == 0 else 250); colr = GREEN if key == "up" else RED
            hdr = Image.new("RGBA", (440, 86), (0, 0, 0, 0)); hd = ImageDraw.Draw(hdr)
            hd.rounded_rectangle([0, 0, 439, 85], 18, fill=colr)
            hdr.alpha_composite(icon(ic, 64), (22, 11))
            lt = text_img(label, F(ANTON, 56), "white"); hdr.alpha_composite(lt, (100, (86 - lt.size[1]) // 2))
            had = bool(prevw)
            els.append(dict(img=hdr, cx=cx, cy=y + 43, delay=-9 if had else 0.1 + 0.1 * col, sfx=None))
            yy = y + 106
            for name in w.get(key, [])[:4]:
                card = Image.new("RGBA", (440, 84), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
                cd.rounded_rectangle([3, 5, 439, 83], 16, fill=(60, 40, 90, 40))
                cd.rounded_rectangle([0, 0, 434, 78], 16, fill="white", outline=colr, width=4)
                nt = text_img(name, fit_font(name, ANTON, 52, 330), INK); card.alpha_composite(nt, (22, (78 - nt.size[1]) // 2))
                card.alpha_composite(icon(ic, 46), (370, 16))
                new = name not in prevw.get(key, [])
                els.append(dict(img=card, cx=cx, cy=yy + 42, delay=(0.35 + 0.18 * k) if new else -9,
                                sfx=("ding" if key == "up" else "bwomp") if new else None))
                if new: k += 1
                yy += 96
        return els
    if v.get("tickers"):
        prev_names = [t[0] for t in (prev or {}).get("tickers", [])] if prev else []
        items = []
        n_items = len(v["tickers"])
        lgs = [logos.get(t[2] if len(t) > 2 else t[0], 104) for t in v["tickers"]]
        grid = n_items > 3 or any(l is not None for l in lgs)
        for t, lg in zip(v["tickers"], lgs):
            name, val = t[0], t[1]
            if grid:   # einheitliche Kacheln wie im Vorbild: Logo (oder Indexname gross), Name, Prozent
                cw, chh = 236, 252
                it = Image.new("RGBA", (cw, chh), (0, 0, 0, 0)); idr = ImageDraw.Draw(it)
                idr.rounded_rectangle([4, 8, cw - 1, chh - 1], 22, fill=(60, 40, 90, 40))
                idr.rounded_rectangle([0, 0, cw - 5, chh - 9], 22, fill="white")
                if lg is not None:
                    it.alpha_composite(lg, ((cw - 4 - lg.size[0]) // 2, 12))
                    nm = text_img(name, fit_font(name, INTER_XB, 30, cw - 30), INK)
                else:
                    big = text_img(name, fit_font(name, ANTON, 64, cw - 28), INK)
                    it.alpha_composite(big, ((cw - 4 - big.size[0]) // 2, 12 + (104 - big.size[1]) // 2))
                    nm = None
                if nm is not None: it.alpha_composite(nm, ((cw - 4 - nm.size[0]) // 2, 120))
                bd = badge(val, 44)
                it.alpha_composite(bd, ((cw - 4 - bd.size[0]) // 2, chh - 9 - bd.size[1] - 8))
            else:
                nm = text_img(name, fit_font(name, ANTON, 92, 460), INK)
                bd = badge(val, 60)
                w = max(nm.size[0], bd.size[0]); h = nm.size[1] + bd.size[1] - 6
                it = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                it.alpha_composite(nm, ((w - nm.size[0]) // 2, 0)); it.alpha_composite(bd, ((w - bd.size[0]) // 2, nm.size[1] - 6))
            items.append((it, name, val))
        # Reihen à max. 1000 px
        gap = 18 if grid else 40
        rows, row, rw = [], [], 0
        for it in items:
            if row and (rw + it[0].size[0] + gap > 1040 or (grid and len(row) == 4)): rows.append(row); row, rw = [], 0
            row.append(it); rw += it[0].size[0] + gap
        rows.append(row)
        y = (360 if len(rows) == 1 else 250) if not grid else (300 if len(rows) == 1 else 175)
        k = 0
        for r in rows:
            tw = sum(i[0].size[0] for i in r) + gap * (len(r) - 1); x = (W - tw) / 2
            rh = max(i[0].size[1] for i in r)
            for it, name, val in r:
                new = name not in prev_names
                els.append(dict(img=it, cx=x + it.size[0] / 2, cy=y + rh / 2, delay=(0.12 * k) if new else -9,
                                sfx=("ding" if val >= 0 else "bwomp") if new else None))
                if new: k += 1
                x += it.size[0] + gap
            y += rh + (16 if grid else 50)
        return els
    y = 190
    lg = logos.get(v["logo"], 230) if v.get("logo") else None
    if lg is not None:
        els.append(dict(img=lg, cx=W / 2, cy=y + 120, delay=0, sfx="pop", float=True)); y += 252
    elif v.get("icon"):
        ic = icon(v["icon"], 240)
        s = "coin" if v["icon"] in ("bitcoin", "coin", "coins", "moneybag", "gold") else "pop"
        els.append(dict(img=ic, cx=W / 2, cy=y + 120, delay=0, sfx=s, float=True)); y += 252
    else:
        y += 140
    if v.get("head"):
        style = v.get("style") or ("red" if (v.get("pct") or 0) < 0 and v.get("icon") is None else "navy")
        col = HEAD_COL.get(style, INK)
        size = 140 if style == "gold" else 112
        f = fit_font(v["head"], ANTON, size, 960)
        hi = text_img(v["head"], f, col, shadow=(style == "gold"))
        els.append(dict(img=hi, cx=W / 2, cy=y + hi.size[1] / 2 - 10, delay=0.08, sfx=None if v.get("icon") else "pop"))
        if v.get("arrow"):
            a = icon("arrow_down" if v["arrow"] == "down" else "arrow_up", 120)
            a = a.rotate(35 if v["arrow"] == "down" else -35, expand=True, resample=Image.BICUBIC)
            els.append(dict(img=a, cx=min(W - 90, W / 2 + hi.size[0] / 2 + 70), cy=y + hi.size[1] / 2 - 30, delay=0.35,
                            sfx="whoosh"))
        y += hi.size[1] - 6
    if v.get("sub"):
        si = text_img(v["sub"].upper(), fit_font(v["sub"].upper(), INTER_XB, 34, 900), (70, 70, 95))
        els.append(dict(img=si, cx=W / 2, cy=y + si.size[1] / 2 - 8, delay=0.16, sfx=None)); y += si.size[1]
    if v.get("pct") is not None:
        b = badge(v["pct"], 58)
        els.append(dict(img=b, cx=W / 2, cy=y + b.size[1] / 2 + 6, delay=0.22, sfx="bwomp" if v["pct"] < 0 else "ding"))
    return els


# ---------- Untertitel (TikTok-Stil, unten links) ----------
_sub_cache = {}


def sub_img(text):
    if text in _sub_cache: return _sub_cache[text]
    f = F(INTER_B, 40); d = ImageDraw.Draw(Image.new("L", (1, 1)))
    words, lines = [x for x in text.split(" ") if x], [""]
    for w_ in words:
        t = (lines[-1] + " " + w_).strip()
        if d.textlength(t, font=f) <= 700: lines[-1] = t
        else: lines.append(w_)
    tw = max(d.textlength(l, font=f) for l in lines)
    w, h = int(tw + 36), 22 + 50 * len(lines)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=(70, 68, 80, 185))
    for i, l in enumerate(lines): dd.text((18, 10 + i * 50), l, font=f, fill="white")
    _sub_cache[text] = im
    return im


def chunks(text, n=7):
    text = text.replace(" %", " %").replace(" –", " –")
    w = text.split(" "); out = []
    while w: out.append(" ".join(w[:n])); w = w[n:]
    if len(out) > 1 and len(out[-1].split()) <= 2: out[-2] += " " + out[-1]; out.pop()
    return out


# ---------- Partikel ----------
def coin_sprite():
    s = Image.new("RGBA", (90, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.ellipse([4, 4, 86, 86], fill=(250, 250, 252), outline=(170, 165, 185), width=5)
    d.ellipse([16, 16, 74, 74], outline=(195, 190, 210), width=3)
    f = F(ANTON, 46); tw = d.textlength("B", font=f); d.text((45 - tw / 2, 14), "B", font=f, fill=(175, 170, 190))
    return s


class Particles:
    def __init__(self, kind, seed=1):
        r = np.random.default_rng(seed); self.kind = kind; n = 16 if kind == "coins" else 26
        self.x = r.uniform(0, W, n); self.y0 = r.uniform(-300, H, n); self.v = r.uniform(120, 260, n)
        self.ph = r.uniform(0, 6.28, n); self.s = r.uniform(0.45, 1.0, n); self.ch = r.integers(0, 2, n)
        self.coin = coin_sprite()

    def draw(self, fr, t, alpha=1.0):
        d = ImageDraw.Draw(fr)
        for i in range(len(self.x)):
            y = (self.y0[i] + self.v[i] * t) % (H + 300) - 150
            if self.kind == "coins":
                sx = abs(math.cos(t * 2.5 + self.ph[i])); sz = int(90 * self.s[i])
                if sx < 0.12 or alpha < 0.05: continue
                im = self.coin.resize((max(2, int(sz * sx)), sz))
                if alpha < 1: im.putalpha(im.getchannel("A").point(lambda p: int(p * alpha)))
                fr.alpha_composite(im, (int(self.x[i] - im.size[0] / 2), int(y)))
            else:
                c = int(255 - 60 * alpha)
                d.text((self.x[i], y), "01"[self.ch[i]], font=F(INTER_XB, int(60 * self.s[i])), fill=(c - 20, c - 25, c - 5))


# ---------- Übergänge ----------
def hblur(im, r):
    """horizontale Bewegungsunschärfe (Wisch-Effekt)."""
    if r < 2: return im
    a = np.asarray(im, np.float32); c = np.cumsum(np.pad(a, ((0, 0), (r + 1, r), (0, 0)), mode="edge"), axis=1)
    return Image.fromarray(((c[:, 2 * r + 1:] - c[:, :-2 * r - 1]) / (2 * r + 1)).astype(np.uint8))


def transition(kind, a, b, k):
    """a = altes Bild, b = neues Bild, k = 0..1"""
    if kind == "fade":
        return Image.blend(a, b, k)
    if kind == "push":   # neues Bild schiebt das alte nach links raus
        out = Image.new("RGBA", (W, H)); x = int(W * k)
        out.paste(a, (-x, 0)); out.paste(b, (W - x, 0)); return out
    if kind == "zoom":   # altes Bild zoomt auf die Kamera zu und verblasst
        s = 1 + 0.45 * k; az = a.resize((int(W * s), int(H * s)), Image.BILINEAR)
        az = az.crop(((az.size[0] - W) // 2, (az.size[1] - H) // 2, (az.size[0] - W) // 2 + W, (az.size[1] - H) // 2 + H))
        return Image.blend(az, b, smooth(k * 1.15))
    if kind == "whip":   # schneller Wisch mit Unschärfe
        x = int(W * k); out = Image.new("RGBA", (W, H)); out.paste(a, (-x, 0)); out.paste(b, (W - x, 0))
        r = int(70 * math.sin(math.pi * k))
        return hblur(out.convert("RGB"), r).convert("RGBA")
    return b


# ---------- Figur aus Teilen (Körper, Kopf, Arm) ----------
S0 = 1.6   # Teile werden einmal auf die grösste Kamera-Stufe skaliert, dann pro Bild nur noch verkleinert
DEFAULT_MOOD = dict(bulle="cool", baer="worried")


class Sprites:
    """Profi-Figuren aus figuren/<sp>_<pose>.png (Bild-KI, hochskaliert). Posen: talk, idle, point, thumb_up, thumb_down, shock.
    Sprechen = leichtes Wippen/Strecken im Takt der Stimme; Posen blenden weich über. FIGUREN=alt nimmt die alten Figuren."""
    POSES = ("talk", "idle", "point", "thumb_up", "thumb_down", "shock")
    PROP_ICON = dict(coin="bitcoin", chip="chip", goldbar="gold", barrel="oil", money="moneybag", phone="phone", megaphone="megaphone",
                     magnifier="magnifier", calendar="calendar", newspaper="news", paper="news", gavel="bank", chart_up="chart_up",
                     chart_down="chart_down", camera="people", chain="lock")
    def __init__(self):
        self.dir = os.path.join(HERE, "figuren")
        self.ok = os.environ.get("FIGUREN") != "alt" and all(
            os.path.exists(os.path.join(self.dir, f"{sp}_{p}.png")) for sp in ("bulle", "baer") for p in self.POSES)
        self.raw = {}; self.cache = {}
        if self.ok:
            for sp in ("bulle", "baer"):
                for p in self.POSES:
                    self.raw[(sp, p)] = Image.open(os.path.join(self.dir, f"{sp}_{p}.png")).convert("RGBA")
                    m0 = os.path.join(self.dir, f"{sp}_{p}_m0.png")      # gleiche Pose mit geschlossenem Mund (Mundbewegung)
                    if os.path.exists(m0): self.raw[(sp, p + "_m0")] = Image.open(m0).convert("RGBA")
            self.ref = self.raw[("bulle", "talk")].size[1]

    @staticmethod
    def pose_for(gest, mood, shock, speaking):
        if shock or mood == "surprised" and gest in ("point",): return "shock"
        if gest in ("thumb_up", "thumb_down", "point"): return gest
        return "talk" if speaking else "idle"

    def img(self, sp, p, h, sy=1.0, ang=0.0):
        """Pose in Höhe h (Talk-Pose als Referenz), vertikal gestreckt um sy, gedreht um ang Grad (um die Füsse)"""
        q = (sp, p, round(h), round(sy, 3), 0.0)
        if q in self.cache: return self.cache[q]
        im = self.raw[(sp, p)]; k = q[2] / im.size[1] * (0.96 if p.startswith("shock") else 1.0)   # alle Posen gleich gross
        w, hh = max(1, int(im.size[0] * k / (sy ** 0.5))), max(1, int(im.size[1] * k * sy))
        im = im.resize((w, hh), Image.BILINEAR)
        if abs(q[4]) > 0.01:
            im = im.rotate(q[4], resample=Image.BILINEAR, expand=True, center=(w / 2, hh))
        if len(self.cache) > 400: self.cache.clear()
        self.cache[q] = im
        return im


class Figure:
    """Figur aus Teilen. Teile werden pro Kamera-Stufe einmal skaliert; gedrehte Köpfe werden zwischengespeichert."""
    def __init__(self):
        from collections import OrderedDict
        self.dir = os.path.join(HERE, "parts"); self.cache = {}; self.rot = OrderedDict()
        self.ok = os.path.exists(os.path.join(self.dir, "bulle_body.png"))

    def part(self, name, S, head=False):
        k = (name, S, head)
        if k not in self.cache:
            fw, fh = int(600 * S), int(780 * S)
            im = Image.open(os.path.join(self.dir, name + ".png")).convert("RGBA").resize((fw, fh), Image.LANCZOS)
            if head:
                pad, hh = int(40 * S), int(545 * S)
                c = Image.new("RGBA", (fw + 2 * pad, hh + pad), (0, 0, 0, 0))
                c.alpha_composite(im.crop((0, 0, fw, hh)), (pad, pad)); im = c
            self.cache[k] = im
            if len(self.cache) > 260: self.cache.clear()
        return self.cache[k]

    def head(self, name, S, angle):
        q = round(angle / 0.35) * 0.35
        k = (name, S, q)
        if k in self.rot:
            self.rot.move_to_end(k); return self.rot[k]
        hd = self.part(name, S, head=True); pad = int(40 * S)
        if abs(q) > 0.01:
            hd = hd.rotate(q, resample=Image.BILINEAR, center=(pad + 300 * S, pad + 500 * S))
        self.rot[k] = hd
        if len(self.rot) > 48: self.rot.popitem(last=False)
        return hd

    def draw(self, dst, x, y, S, sp, mood, m, blink, gest, gest_old, gk, angle, head_dy, body_dx, body_dy):
        """zeichnet die Figur direkt ins Bild; (x, y) = linke obere Ecke der 600x780-Leinwand in Skalierung S"""
        bx, by = int(x + body_dx * S), int(y + body_dy * S)
        dst.alpha_composite(self.part(f"{sp}_body", S), (bx, by))
        pad = int(40 * S)
        hd = self.head(f"{sp}_head_{mood}_m{m}_b{blink}", S, angle)
        dst.alpha_composite(hd, (int(x + body_dx * 1.3 * S) - pad, int(y + (body_dy + head_dy) * S) - pad))
        fr_new = self.part(f"{sp}_front_{gest}", S)
        if gest_old and gest_old != gest and gk < 1:
            fr_new = Image.blend(self.part(f"{sp}_front_{gest_old}", S), fr_new, smooth(gk))
        dst.alpha_composite(fr_new, (bx, by))


# Gegenstand in der Hand, bildlich zum Gesagten (Stichwort im Satz -> Gegenstand). Reihenfolge = Vorrang.
PROP_WORDS = [
    (r"blockchain|kette|krypto-netz", "chain"),
    (r"anhörung|senat|gericht|klage|richter|ausschuss|aussagen", "gavel"),
    (r"interview|kamera|fernseh|\btv\b|live", "camera"),
    (r"zeitung|journal|times|bloomberg|reuters|meldete|medienbericht", "newspaper"),
    (r"quartalsbericht|bericht|studie|zahlen vorgelegt|bilanz|gewinnziel|prognose", "paper"),
    (r"bitcoin|krypto|ether|münze", "coin"),
    (r"chip|halbleiter|prozessor|nvidia|grafikkarte", "chip"),
    (r"\bgold", "goldbar"),
    (r"\böl\b|\böl-|ölpreis|wti|brent|opec", "barrel"),
    (r"umsatz|milliarden|millionen dollar|geld|gewinn", "money"),
    (r"iphone|smartphone|handy|\bapp\b", "phone"),
    (r"warnung|warnt|achtung", "megaphone"),
    (r"termin|kalender|nächste woche|(montag|dienstag|mittwoch|donnerstag|freitag) (um|\d)", "calendar"),
    (r"prüf|untersuch|genauer hin|auslöser|grund", "magnifier"),
]
ICON_PROP = dict(chip="chip", oil="barrel", gold="goldbar", bitcoin="coin", coin="coin", coins="coin", news="newspaper",
                 calendar="calendar", megaphone="megaphone", magnifier="magnifier", phone="phone", moneybag="money",
                 bank="gavel", chart_up="chart_up", chart_down="chart_down")


def pick_style(sp, v, idx, shock, text="", pose=None):
    """Geste/Gegenstand + Gesichtsausdruck passend zur Zeile."""
    import re
    mood = DEFAULT_MOOD[sp]
    calm = ("open", "rest", "open", "point")[idx % 4]
    if v and (shock or v.get("icon") in ("warning", "megaphone", "shock", "boom")): mood = "surprised"
    if v and ((v.get("pct") or 0) > 0 or v.get("arrow") == "up" or v.get("icon") in ("check", "party", "trophy", "rocket")): mood = "happy"
    if pose: return pose, mood                                   # im Skript fest vorgegeben
    low = text.lower()
    for pat, pr in PROP_WORDS:
        if re.search(pat, low): return pr, mood
    if v and v.get("icon") in ICON_PROP: return ICON_PROP[v["icon"]], mood
    if not v: return calm, mood
    ic = v.get("icon"); pct = v.get("pct"); arrow = v.get("arrow")
    if v.get("tickers"): pct = v["tickers"][-1][1]
    if shock or ic in ("warning", "megaphone", "shock", "boom"): return "point", "surprised"
    if v.get("watch"): return "open", mood
    if pct is not None or arrow:
        up = (pct or 0) > 0 if pct is not None else arrow == "up"
        return ("thumb_up", "happy") if up else ("thumb_down", "surprised" if sp == "bulle" else mood)
    if ic in ("check", "party", "trophy", "rocket"): return "thumb_up", "happy"
    if ic in ("news", "calendar", "clock", "factory", "people", "bank", "percent"): return "paper", mood
    if ic in ("magnifier", "bulb"): return "point", mood
    return calm, mood


# ======================= Hauptprogramm =======================
def main(build=os.path.join(HERE, "build"), out=os.path.join(HERE, "videos/boersencockpit.mp4")):
    tl = json.load(open(f"{build}/timeline.json", encoding="utf-8"))
    with wave.open(f"{build}/voice.wav") as w:
        sr = w.getframerate(); voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    dur = len(voice) / sr; nfr = int(dur * FPS); hop = sr // FPS
    if os.environ.get("MAXSEC"): voice = voice[: int(float(os.environ["MAXSEC"]) * sr)]; dur = len(voice) / sr; nfr = int(dur * FPS)  # Vorschau
    rms = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(nfr)])
    rms = np.convolve(rms, [0.25, 0.5, 0.25], "same")
    # Silben-Hüllkurve relativ zum Sprechpegel der letzten ~0,6 s (für Mund auf/zu)
    from scipy.ndimage import maximum_filter1d
    ref = np.maximum(maximum_filter1d(rms, size=max(3, int(FPS * 0.4))), 1e-4)
    syl = rms / ref
    segs = tl["segments"]

    # ---- Tagesstil: jeden Tag andere Farben, Bilder, Übergänge, Beat ----
    seed = int(hashlib.md5(tl["date"].encode()).hexdigest()[:8], 16)
    rng = np.random.default_rng(seed)
    global BG, LINE
    pal = PALETTES[seed % len(PALETTES)]; BG, LINE = pal["bg"], pal["line"]
    bg_style = ("wash", "wash", "sketch")[int(rng.integers(3))]
    trans_order = list(rng.permutation(TRANSITIONS))
    print(f"Tagesstil: Palette {seed % len(PALETTES)}, Hintergrund {bg_style}, Übergänge {trans_order}")

    # ---- Szenen (pro Thema/Bildsuche ein Foto), Visuals, Kamera vorbereiten ----
    scenes, used = {}, []
    use_photos = os.environ.get("FOTOS", "1") != "0"

    def scene_key(s): return (s["bg"], s.get("img"))
    for i, s in enumerate(segs):
        k = scene_key(s)
        if k in scenes: continue
        r = None
        if use_photos and s["bg"] != "outro":
            r = bilder.pick(s.get("img") or s["bg"], seed + i, used=[u[0] for u in used])
        if r: used.append(r)
        if s["bg"] == "hook": scenes[k] = make_hook_bg(pal, r[0] if r else None)
        elif r: scenes[k] = bilder.washed(r[0], PW, PH, BG, bg_style)
        else: scenes[k] = make_scene(s["bg"])
    if used:
        with open(os.path.splitext(out)[0] + "_bilder.md", "w", encoding="utf-8") as f: f.write(bilder.credits_md(used, tl["date"]))
    poses_raw = {(n, m, b): Image.open(f"{HERE}/poses/{n}_m{m}_b{b}.png").convert("RGBA")
                 for n in ("bulle", "baer") for m in (0, 1, 2) for b in (0, 1)}
    RS = poses_raw[("bulle", 0, 0)].size[0] / 600   # Posen sind in doppelter Auflösung gezeichnet
    CAM = dict(wide=(1.18, 1030), close=(1.6, 905))   # (Skalierung, y-Oberkante der Figur)
    pose_cache = {}

    def pose(sp, m, b, sc):
        k = (sp, m, b, round(sc, 2))
        if k not in pose_cache:
            im = poses_raw[(sp, m, b)]; pose_cache[k] = im.resize((int(600 * sc), int(780 * sc)), Image.LANCZOS)
            if len(pose_cache) > 200: pose_cache.clear()
        return pose_cache[k]

    lines, events = [], []   # flache Liste aller Zeilen
    prev_vis = None
    gi = 0
    for si, s in enumerate(segs):
        prev_vis = prev_vis if (si and prev_vis and prev_vis.get("watch")) else None   # Ausblick-Liste über Sprecherwechsel weiterführen
        for li, ln in enumerate(s["lines"]):
            cam = ln.get("cam") or ("close" if gi % 3 == 1 else "wide")
            if s["bg"] in ("hook", "outro"): cam = "wide"
            v = ln.get("vis")
            els = build_vis(v, prev_vis) if v else None
            if v:
                for e in els:
                    if e["delay"] >= 0 and e["sfx"]: events.append((ln["start"] + e["delay"], e["sfx"], 0.8))
                prev_vis = v
            lines.append(dict(seg=si, start=ln["start"], end=ln["end"], cam=cam, els=els, words=ln["words"], show=ln["show"], vis=v,
                              say=ln.get("say", ln["show"]), pose=ln.get("pose"),
                              shock=bool(v and ((v.get("pct") or 0) <= -5 or v.get("icon") in ("warning", "megaphone", "boom")))))
            gi += 1
        if si > 0 and scene_key(s) != scene_key(segs[si - 1]): events.append((max(0, s["start"] - 0.2), "whoosh", 0.7))
    for i_, L_ in enumerate(lines):
        L_["gest"], L_["mood"] = pick_style(segs[L_["seg"]]["speaker"], L_["vis"], i_, L_["shock"], L_["show"] + " " + L_["say"], L_.get("pose"))
    # Visual bleibt stehen, bis ein neues kommt (innerhalb Segment)
    last = None
    for L in lines:
        if L["els"] is None and last and last["seg"] == L["seg"]: L["els"], L["els_static"] = last["els"], True
        if L["els"] is not None and not L.get("els_static"):
            # altes Visual schrumpft/verblasst kurz, statt hart zu verschwinden (nicht bei erweiterten Listen)
            if last and last["seg"] == L["seg"] and not any(e["delay"] < 0 for e in L["els"]): L["old_els"] = last["els"]
            last = L
    # Untertitel-Stücke
    subs = []
    for L in lines:
        cs = chunks(L["show"]); tot = sum(len(c) for c in cs); t = L["start"]
        for c in cs:
            dd = (L["end"] - L["start"]) * len(c) / tot; subs.append((t, t + dd + 0.06, c)); t += dd
    hook = tl.get("hook")
    hook_els = []
    if hook:
        y = 230
        top = text_img(hook["top"], F(ANTON, 54), YELLOW, stroke=4, sfill=(120, 20, 10))
        hook_els.append((top, y, 0.0)); y += top.size[1] + 10
        for i, ttl in enumerate(hook["title"]):
            f = fit_font(ttl, ANTON, 170, 980)
            ti = text_img(ttl, f, (255, 225, 60), stroke=9, sfill=(110, 15, 10), shadow=True)
            ti = ti.transform(ti.size, Image.AFFINE, (1, 0.18, -0.09 * ti.size[1], 0, 1, 0), Image.BICUBIC)  # kursiv
            hook_els.append((ti, y, 0.15 + i * 0.2)); y += ti.size[1] - 20
        sb = text_img(hook["sub"].upper(), F(INTER_XB, 40), "white", stroke=3, sfill=(120, 20, 10))
        hook_els.append((sb, y + 10, 0.6))
        events += [(0.2, "boom", 0.9), (0.55, "pop", 0.7), (0.85, "whoosh", 0.6)]
    outro_t = next((s["start"] for s in segs if s["bg"] == "outro"), None)
    if outro_t is not None: events += [(outro_t + 0.4, "pop", 0.8)]
    parts = {k: Particles(k, i + 3) for i, k in enumerate(("coins", "bits"))}
    header = text_img(f"BÖRSENCOCKPIT  {tl['date']}", F(INTER_XB, 30), (60, 60, 85))
    header_hook = text_img(f"BÖRSENCOCKPIT  {tl['date']}", F(INTER_XB, 30), (255, 240, 220))

    # ---- Audio mischen: Stimme + Beat (geduckt) + Effekte ----
    n = len(voice)
    mus = sfx.music(dur + 0.1, bpm=int(rng.integers(94, 108)))[:n]
    if len(mus) < n: mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
    venv = np.convolve(np.abs(voice), np.ones(4410) / 4410, "same")
    duck = np.where(venv > 0.01, 0.13, 0.30).astype(np.float32)
    duck = np.convolve(duck, np.ones(8820) / 8820, "same")
    mix = np.stack([voice, voice], 1) * 1.0 + mus * duck[:, None]
    for t0, name, g in events:
        x = sfx.get(name) * g; i = int(t0 * sr)
        if i >= n: continue
        x = x[: n - i]; mix[i:i + len(x), 0] += x * 0.5; mix[i:i + len(x), 1] += x * 0.5
    mix = mix / max(1.0, np.abs(mix).max() / 0.97)
    with wave.open(f"{build}/mix.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{build}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-ar", "44100", "-shortest", "-movflags", "+faststart", out],
                          stdin=subprocess.PIPE)
    word_font = F(ANTON, 72)
    cur_seg, last_fr, trans, n_trans, TD = None, None, None, 0, 0.38
    fig = Figure()
    spr = Sprites()
    spr_state = dict(p=None, old=None, t0=0.0, quiet=0.0)
    lvl_s, mstate, m_since = 0.0, 0, 99
    g_cur, g_old, g_t0, g_sp = None, None, -9.0, None
    tilt_from, tilt_to, tilt_t0, tilt_li = 0.0, 0.0, 0.0, -1
    trng = np.random.default_rng(seed + 7)
    li = 0; cur_word, word_t0 = "", 0.0; prev_cam_sc, cam_t0, cam_from, cam_li = CAM["wide"][0], 0.0, CAM["wide"][0], -1
    for fi in range(nfr):
        t = fi / FPS
        while li + 1 < len(lines) and lines[li + 1]["start"] - 0.03 <= t: li += 1
        L = lines[li]; s = segs[L["seg"]]; sp = s["speaker"]; lt = t - L["start"]
        seg_t = t - s["start"]
        # Hintergrund mit langsamem Schwenk
        sc_img = scenes[scene_key(s)]
        ox = int(60 + 50 * math.sin(t * 0.12)); oy = int(40 + 30 * math.sin(t * 0.09 + 1))
        fr = sc_img.crop((ox, oy, ox + W, oy + H))
        # Partikel
        pk = s.get("particles") or ("coins" if s["bg"] == "outro" else None)
        if pk: parts[pk].draw(fr, t, alpha=smooth(seg_t / 0.5))
        fr.alpha_composite(header_hook if s["bg"] == "hook" else header, (W - header.size[0] - 30, 40))
        # ---- Hook-Titel ----
        if s["bg"] == "hook":
            for im, y, dl in hook_els:
                k = back_out((t - 0.15 - dl) / 0.35)
                if k <= 0.02: continue
                im2 = im if k > 0.995 else im.resize((max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k))))
                fr.alpha_composite(im2, (int(W / 2 - im2.size[0] / 2), int(y + im.size[1] / 2 - im2.size[1] / 2)))
        # ---- Outro ----
        if s["bg"] == "outro":
            ot = t - outro_t
            k = back_out(ot / 0.4)
            ka = text_img("KEINE ANLAGEBERATUNG", F(ANTON, 96), INK)
            if k > 0.02:
                ka2 = ka.resize((max(1, int(ka.size[0] * k)), max(1, int(ka.size[1] * k))))
                fr.alpha_composite(ka2, (int(W / 2 - ka2.size[0] / 2), 230))
                # Avatar beider Figuren + Folgen-Knopf
                for j, nm in enumerate(("bulle", "baer")):
                    av = poses_raw[(nm, 0, 0)].crop((int(90 * RS), int(30 * RS), int(510 * RS), int(450 * RS))).resize((190, 190), Image.LANCZOS)
                    m = Image.new("L", (190, 190), 0); ImageDraw.Draw(m).ellipse([0, 0, 189, 189], fill=255)
                    circ = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); ImageDraw.Draw(circ).ellipse([0, 0, 199, 199], fill="white")
                    circ.paste(av, (5, 5), m)
                    fr.alpha_composite(circ, (int(W / 2 - 215 + j * 230), 400))
                d = ImageDraw.Draw(fr)
                nm_t = "börsencockpit"; f = F(INTER_XB, 54); tw = d.textlength(nm_t, font=f)
                d.text((W / 2 - tw / 2, 620), nm_t, font=f, fill=INK)
        # ---- Oberer Bereich: Symbol / Schlagzeile / Badges ----
        if L.get("old_els") and 0 <= lt < 0.16:
            k = smooth(lt / 0.16)
            for e in L["old_els"]:
                im = e["img"]; sc_ = 1 - 0.25 * k
                im = im.resize((max(1, int(im.size[0] * sc_)), max(1, int(im.size[1] * sc_))))
                a = im.getchannel("A").point(lambda p_, f_=1 - k: int(p_ * f_)); im.putalpha(a)
                fr.alpha_composite(im, (int(e["cx"] - im.size[0] / 2), int(e["cy"] - im.size[1] / 2 - 30 * k)))
        if L["els"]:
            static = L.get("els_static")
            for e in L["els"]:
                k = 1.0 if (static or e["delay"] < 0) else back_out((lt - e["delay"]) / 0.32)
                if k <= 0.02: continue
                im = e["img"]; cy = e["cy"]
                if e.get("float"): cy += 8 * math.sin(t * 3)
                if k < 0.995:
                    im = im.resize((max(1, int(im.size[0] * k)), max(1, int(im.size[1] * k))))
                fr.alpha_composite(im, (int(e["cx"] - im.size[0] / 2), int(cy - im.size[1] / 2)))
        # ---- Figur mit Kamera ----
        target = CAM[L["cam"]]
        if li != cam_li: cam_li, cam_from, cam_t0 = li, prev_cam_sc, t
        kz = smooth((t - cam_t0) / 0.42)
        sc = cam_from + (target[0] - cam_from) * kz
        top = CAM["wide"][1] + (target[1] - CAM["wide"][1]) * ((sc - CAM["wide"][0]) / (CAM["close"][0] - CAM["wide"][0]))
        prev_cam_sc = sc
        lvl = rms[fi] if fi < len(rms) else 0
        lvl_s += (lvl - lvl_s) * (0.55 if lvl > lvl_s else 0.22)          # weich nachgeführt
        sv = syl[fi] if fi < len(syl) else 0
        want = 0 if (lvl < 0.012 or sv < 0.62) else (1 if sv < 0.8 else 2)
        m_since += 1
        if want != mstate and m_since >= max(2, FPS // 20): mstate, m_since = want, 0   # Mund flackert nicht
        m = mstate
        blink = 1 if (t % 3.3) < 0.12 else 0
        changed = L["seg"] == 0 or segs[L["seg"] - 1]["speaker"] != sp
        slide = (1 - back_out(seg_t / 0.45)) * 800 if changed and seg_t < 0.5 else 0
        squash = 1 + 0.03 * math.sin(math.pi * clamp(lt / 0.22)) if lt >= 0 else 1   # kleiner Hüpfer bei neuem Satz
        if spr.ok:
            speaking = lvl_s >= 0.02
            spr_state["quiet"] = 0.0 if speaking else spr_state["quiet"] + 1 / FPS
            mood = L["mood"] if lt < (L["end"] - L["start"]) + 0.3 else DEFAULT_MOOD[sp]
            pname = Sprites.pose_for(L["gest"], mood, L["shock"] and 0 <= lt < 1.6, spr_state["quiet"] < 0.7)
            if spr_state.get("sp") != sp: spr_state.update(sp=sp, p=pname, old=None, t0=t)
            elif pname != spr_state["p"]: spr_state.update(old=spr_state["p"], p=pname, t0=t)
            hfig = 860 * sc / CAM["wide"][0]                         # Höhe der Talk-Pose in Pixel
            talk = clamp(lvl_s / 0.09)
            sy = 1 + 0.006 * math.sin(t * 1.8)                       # ruhiges Atmen, kein Zittern
            if li != tilt_li:
                tilt_from = tilt_from + (tilt_to - tilt_from) * smooth((t - tilt_t0) / 0.35)
                tilt_to, tilt_t0, tilt_li = 0.0, t, li
            ang = 0.0                                                 # nicht drehen (wirkt wie Zittern)
            hop = 8 * math.sin(math.pi * clamp(lt / 0.35)) if lt >= 0 else 0   # sanfter Hüpfer nur am Satzanfang
            sx = slide if sp == "bulle" else -slide
            foot_y = top + hfig - hop
            def put(pn, alpha=1.0):
                if m == 0 and (sp, pn + "_m0") in spr.raw: pn = pn + "_m0"     # Mund zu (Sprechpause zwischen Silben)
                im = spr.img(sp, pn, hfig, sy, ang)
                if alpha < 0.999:
                    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
                fr.alpha_composite(im, (int(W / 2 - im.size[0] / 2 + sx), int(foot_y - im.size[1])))
                return im
            kf = smooth((t - spr_state["t0"]) / 0.14)
            if spr_state["old"] and kf < 1: put(spr_state["old"], 1 - kf)
            cur = put(spr_state["p"], kf if spr_state["old"] and kf < 1 else 1.0)
            # Gegenstand zum Thema schwebt neben der Figur
            ic = Sprites.PROP_ICON.get(L["gest"])
            if ic and lt >= 0 and not slide and segs[L["seg"]]["bg"] not in ("hook", "outro"):
                ki = back_out(clamp(lt / 0.35)); sz = int(170 * sc / CAM["wide"][0] * max(0.05, ki))
                if sz > 8:
                    side = 1   # freie Hand (Mikrofon ist links im Bild)
                    fr.alpha_composite(icon(ic, sz), (int(W / 2 + side * (cur.size[0] * 0.48 + 40) - sz / 2 + sx),
                                                      int(foot_y - hfig * 0.62 + 10 * math.sin(t * 3) - sz / 2)))
            d = ImageDraw.Draw(fr)
            head_y = foot_y - hfig * 1.0 + 10
        elif fig.ok:
            hop = 14 * math.sin(math.pi * clamp(lt / 0.24)) if lt >= 0 else 0
            bob = math.sin(t * 2.2) * 5
            # Geste wechselt weich (Überblendung), Kopf neigt sich pro Satz leicht anders und nickt beim Sprechen
            if g_sp != sp: g_cur, g_old, g_t0, g_sp = L["gest"], None, t, sp
            elif L["gest"] != g_cur: g_old, g_cur, g_t0 = g_cur, L["gest"], t
            if li != tilt_li:
                tilt_from = tilt_from + (tilt_to - tilt_from) * smooth((t - tilt_t0) / 0.35)
                tilt_to, tilt_t0, tilt_li = float(trng.uniform(-5, 5)), t, li
            tilt = tilt_from + (tilt_to - tilt_from) * smooth((t - tilt_t0) / 0.35)
            angle = tilt + 2.0 * math.sin(t * 1.3) + 5 * lvl_s * math.sin(t * 7.0)
            head_dy = lvl_s * 40 + 3 * math.sin(t * 2.6 + 1)
            body_dx = 7 * math.sin(t * 0.9); body_dy = 3 * math.sin(t * 2.2 + 0.5)
            mood = L["mood"] if lt < (L["end"] - L["start"]) + 0.3 else DEFAULT_MOOD[sp]
            args = (sp, mood, m, blink, g_cur, g_old, (t - g_t0) / 0.2, angle, head_dy, body_dx, body_dy)
            sx = slide if sp == "bulle" else -slide
            fx = W / 2 - 300 * sc + sx; fy = top - bob - hop
            near = min(CAM.values(), key=lambda c: abs(c[0] - sc))[0]
            if abs(sc - near) < 0.003:          # schneller Weg: direkt in Endgrösse zeichnen
                fig.draw(fr, int(fx), int(fy), near, *args)
            else:                                # während Kamerafahrt: in S0 zeichnen, dann verkleinern
                cv = Image.new("RGBA", (int(600 * S0), int(780 * S0)), (0, 0, 0, 0))
                fig.draw(cv, 0, 0, S0, *args)
                cv = cv.resize((int(600 * sc), int(780 * sc)), Image.BILINEAR)
                fr.alpha_composite(cv, (int(fx), int(fy)))
            d = ImageDraw.Draw(fr)
            head_y = fy + 40 * sc + head_dy * sc
        else:
            bob = math.sin(t * 2.6) * 7 + lvl * 50
            P = pose(sp, m, blink, round(sc * squash, 2))
            px = int(W / 2 - P.size[0] / 2 + (slide if sp == "bulle" else -slide))
            py = int(top - bob - (P.size[1] - 780 * sc))
            fr.alpha_composite(P, (px, py))
            d = ImageDraw.Draw(fr)
            head_y = py + 40 * sc
        # Schreck-Striche über dem Kopf
        if L["shock"] and 0 <= lt < 0.9 and not slide:
            cx = W / 2
            for a in (-0.5, 0, 0.5):
                x0 = cx + math.sin(a) * 190 * sc; y0 = head_y - 10 - math.cos(a) * 60 * sc
                d.line([(x0, y0), (x0 + math.sin(a) * 50, y0 - 55)], fill=(25, 25, 35), width=9)
        # ---- Gesprochenes Wort gelb über dem Kopf ----
        wnow = None
        for a, b, wd in L["words"]:
            if a > t: break
            lw = wd.strip(".,!?:;–-\"'„“").lower()
            if not (NUMWORD.fullmatch(lw) or lw in FILLER): wnow = (a, wd)   # Zahlen-/Füllwörter: altes Wort bleiben lassen
        if wnow and t <= L["end"] + 0.05:
            if wnow[1] != cur_word or abs(wnow[0] - word_t0) > 1e-6: cur_word, word_t0 = wnow[1], wnow[0]
            txt = cur_word.strip(".,!?:;–-\"'„“").upper()
            if txt:
                k = 1 + 0.25 * max(0, 1 - (t - word_t0) / 0.09)
                f = F(ANTON, int(72 * k))
                if d.textlength(txt, font=f) > W - 80: f = fit_font(txt, ANTON, int(72 * k), W - 80)
                tw = d.textlength(txt, font=f)
                wy = max(130, head_y - 120 - (f.size - 72) / 2)
                if L["shock"] and lt < 0.9: wy -= 40
                d.text((W / 2 - tw / 2, wy), txt, font=f, fill=YELLOW, stroke_width=7, stroke_fill=(20, 20, 30))
        # ---- Untertitel unten links: abgeschaltet (Wunsch: nur das gelbe Wort über dem Kopf). UNTERTITEL=1 schaltet ein ----
        for a, b, c in (subs if os.environ.get("UNTERTITEL") == "1" else ()):
            if a <= t < b:
                si = sub_img(c); fr.alpha_composite(si, (36, 1690 - si.size[1]))
                break
        # ---- Szenenwechsel: weicher Übergang vom letzten Bild der alten Szene ----
        if L["seg"] != cur_seg:
            if cur_seg is not None and scene_key(segs[cur_seg]) != scene_key(s) and last_fr is not None:
                trans = (trans_order[n_trans % len(trans_order)], last_fr, t); n_trans += 1
            cur_seg = L["seg"]
        if trans and t - trans[2] < TD:
            fr = transition(trans[0], trans[1], fr, smooth((t - trans[2]) / TD))
        else:
            trans = None
        last_fr = fr
        ff.stdin.write(fr.convert("RGB").tobytes())
        if fi % 300 == 0: print(f"{t:.0f}/{dur:.0f}s", flush=True)
    ff.stdin.close(); ff.wait()
    print("Fertig:", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
