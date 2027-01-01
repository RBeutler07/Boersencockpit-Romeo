"""Echte Firmenlogos für die Kurs-Raster und Schlagzeilen.

Quellen (beide über GitHub/npm erreichbar, auch in der Cloud):
- Ticker-Logos (US-Börsen, ~5800 Titel): github.com/davidepalazzo/ticker-logos  → Schlüssel = Ticker, z.B. "NVDA"
- Simple Icons (Marken-SVGs in Markenfarbe, viele europäische Firmen): npm simple-icons → Schlüssel "si:siemens"
Zuordnung Name → Logo in logos.txt (z.B. "Nvidia = NVDA", "Siemens = si:siemens"). Fertige Logos liegen in logos/.

Im Tagesskript:  tickers=[("Nvidia", -1.2), ("Siemens", 0.8, "si:siemens")]  oder  vis=dict(logo="NVDA", head=...)
Test:  python3 logos.py NVDA si:siemens Tesla
"""
import io, os, re, subprocess, sys, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "logos")
MAP_FILE = os.path.join(HERE, "logos.txt")
TICKER_REPO = "https://github.com/davidepalazzo/ticker-logos"
INK = (27, 31, 59)
_map = None
_mem = {}


def load_map():
    global _map
    if _map is None:
        _map = {}
        if os.path.exists(MAP_FILE):
            for ln in open(MAP_FILE, encoding="utf-8"):
                ln = ln.split("#")[0].strip()
                if "=" in ln:
                    k, v = [x.strip() for x in ln.split("=", 1)]
                    _map[k.lower()] = v
    return _map


def resolve(name_or_key):
    """Name aus dem Skript → Logo-Schlüssel (oder None)."""
    if not name_or_key: return None
    s = name_or_key.strip()
    if s == "BYD": return None   # US-Ticker BYD = Boyd Gaming, nicht der Autobauer BYD
    if s.startswith("si:") or re.fullmatch(r"[A-Z0-9.\-]{1,6}", s): return s
    return load_map().get(s.lower())


def _fname(key): return os.path.join(CACHE, key.replace(":", "_").replace("/", "_") + ".png")


def _fetch_ticker(ticker):
    tmp = os.path.join(tempfile.gettempdir(), "ticker-logos")
    try:
        if not os.path.isdir(os.path.join(tmp, ".git")):
            subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", TICKER_REPO, tmp],
                           check=True, timeout=300, capture_output=True)
        r = subprocess.run(["git", "-C", tmp, "checkout", "HEAD", "--", f"ticker_icons/{ticker}.png"], timeout=300, capture_output=True)
        if r.returncode: return None   # Ticker nicht in der Sammlung
        p = os.path.join(tmp, "ticker_icons", f"{ticker}.png")
        return Image.open(p).convert("RGBA") if os.path.exists(p) else None
    except Exception as e:
        print(f"   Logo {ticker} nicht geladen: {e}", flush=True)
        return None


def _fetch_si(slug):
    for base in (HERE, tempfile.gettempdir()):
        p = os.path.join(base, "node_modules", "simple-icons", "icons", f"{slug}.svg")
        if os.path.exists(p): break
    else:
        try:
            subprocess.run(["npm", "i", "--silent", "--prefix", tempfile.gettempdir(), "simple-icons"], check=True, timeout=300,
                           capture_output=True)
        except Exception as e:
            print(f"   simple-icons nicht installierbar: {e}", flush=True); return None
        p = os.path.join(tempfile.gettempdir(), "node_modules", "simple-icons", "icons", f"{slug}.svg")
        if not os.path.exists(p): return None
    svg = open(p, encoding="utf-8").read()
    col = None
    try:  # Markenfarbe aus dem Paket
        import json
        data = json.load(open(os.path.join(os.path.dirname(os.path.dirname(p)), "data", "simple-icons.json"), encoding="utf-8"))
        data = data.get("icons", data) if isinstance(data, dict) else data
        for it in data:
            if it.get("slug") == slug or re.sub(r"[^a-z0-9]", "", it.get("title", "").lower()) == slug:
                col = "#" + it["hex"]; break
    except Exception:
        pass
    svg = svg.replace("<svg ", f'<svg fill="{col or "#1B1F3B"}" width="512" height="512" ', 1)
    from svgrender import svg_to_png
    out = os.path.join(tempfile.gettempdir(), f"si_{slug}.png"); svg_to_png(svg, out, 512, 512)
    return Image.open(out).convert("RGBA")


def _clean(im):
    """Weisse Logos (für dunkle Apps gemacht) dunkel färben, Rand abschneiden, quadratisch."""
    px = im.load(); w, h = im.size; light = total = 0
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b, a = px[x, y]
            if a > 128:
                total += 1
                if min(r, g, b) > 200: light += 1
    if total and light / total > 0.12:
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a > 0 and min(r, g, b) > 170 and max(r, g, b) - min(r, g, b) < 40:
                    px[x, y] = INK + (a,)
    bb = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    if bb: im = im.crop(bb)
    s = max(im.size); sq = Image.new("RGBA", (s, s), (0, 0, 0, 0)); sq.alpha_composite(im, ((s - im.size[0]) // 2, (s - im.size[1]) // 2))
    return sq.resize((400, 400), Image.LANCZOS)


def get(name_or_key, size):
    """-> RGBA-Bild size×size oder None (dann zeigt das Video nur den Namen)."""
    key = resolve(name_or_key)
    if not key: return None
    k = (key, size)
    if k in _mem: return _mem[k]
    f = _fname(key)
    if not os.path.exists(f):
        im = _fetch_si(key[3:]) if key.startswith("si:") else _fetch_ticker(key)
        if im is None:
            _mem[k] = None; return None
        os.makedirs(CACHE, exist_ok=True); _clean(im).save(f)
    _mem[k] = Image.open(f).convert("RGBA").resize((size, size), Image.LANCZOS)
    return _mem[k]


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(a, "→", resolve(a), "ok" if get(a, 200) is not None else "FEHLT")
