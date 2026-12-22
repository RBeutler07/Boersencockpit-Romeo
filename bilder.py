"""Hintergrundbilder für das Börsencockpit.
Holt frei lizenzierte Fotos (CC0, Public Domain, CC BY, CC BY-SA) über die Openverse-Suche (Wikimedia, Flickr, …),
speichert sie in bilder/cache/ und macht daraus blasse Hintergründe wie in den Referenzvideos.
Google-Bilder sind meist urheberrechtlich geschützt – deshalb nur freie Bilder mit Lizenzangabe.
Die Quellen/Lizenzen jedes Videos landen in videos/JJJJ-MM-TT_bilder.md (CC BY verlangt Namensnennung).

Im Tagesskript pro Segment optional:  img="computer chip"  (eigene Suche); sonst Thema aus bg.
"""
import hashlib, json, os, re, urllib.parse, urllib.request
import numpy as np
from PIL import Image, ImageFilter, ImageOps, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "bilder", "cache")
UA = {"User-Agent": "boersencockpit-video/1.0"}
LICENSES = ("cc0", "pdm", "by", "by-sa")

# Suchbegriffe pro Hintergrund-Thema (englisch, Openverse findet so mehr). Täglich wird gewechselt.
THEMES = {
    "boerse": ["new york stock exchange", "wall street new york", "stock exchange building", "frankfurt stock exchange",
               "stock exchange trading floor"],
    "city": ["manhattan skyline", "skyscrapers financial district", "frankfurt skyline", "office buildings glass",
             "canary wharf"],
    "coins": ["gold coins", "pile of coins", "gold bars", "bitcoin coin", "silver coins"],
    "chip": ["computer chip", "circuit board", "semiconductor wafer", "data center servers", "microchip macro"],
    "alps": ["zurich", "swiss alps", "matterhorn", "lake geneva", "bern switzerland"],
    "fed": ["federal reserve building", "capitol washington", "eccles building", "european central bank", "treasury building washington"],
    "oil": ["oil rig", "oil refinery", "pump jack", "oil tanker"],
    "outro": [],
    "hook": ["new york stock exchange", "wall street new york", "stock exchange building"],
}


def slug(s): return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:50]


def search(query, n=8):
    """Lädt bis zu n passende Bilder in den Cache (einmalig) und gibt die Liste (pfad, meta) zurück."""
    d = os.path.join(CACHE, slug(query)); os.makedirs(d, exist_ok=True)
    mf = os.path.join(d, "meta.json")
    if os.path.exists(mf):
        meta = json.load(open(mf, encoding="utf-8"))
    else:
        meta = []
        try:
            q = urllib.parse.urlencode(dict(q=query, license=",".join(LICENSES), page_size=20, mature="false",
                                            size="large", category="photograph"))
            res = json.load(urllib.request.urlopen(urllib.request.Request(
                "https://api.openverse.org/v1/images/?" + q, headers=UA), timeout=30))["results"]
        except Exception as e:
            print("  Bildsuche fehlgeschlagen:", query, e); return []   # Fehler (z.B. 429) nicht als "keine Bilder" merken
        for r in res:
            if len(meta) >= n: break
            if (r.get("width") or 0) < 900 or r.get("license") not in LICENSES: continue
            fn = os.path.join(d, hashlib.md5(r["url"].encode()).hexdigest()[:12] + ".jpg")
            try:
                data = urllib.request.urlopen(urllib.request.Request(r["url"], headers=UA), timeout=30).read()
                with open(fn, "wb") as f: f.write(data)
                Image.open(fn).convert("RGB").save(fn, quality=92)   # prüft + normalisiert
            except Exception:
                if os.path.exists(fn): os.remove(fn)
                continue
            meta.append(dict(file=os.path.basename(fn), title=r.get("title"), creator=r.get("creator"),
                             license=r.get("license"), license_version=r.get("license_version"),
                             source=r.get("source"), landing=r.get("foreign_landing_url")))
        json.dump(meta, open(mf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return [(os.path.join(d, m["file"]), m) for m in meta if os.path.exists(os.path.join(d, m["file"]))]


def pick(query_or_theme, seed, used=()):
    """Wählt ein Bild (je nach Datum anders). -> (pfad, meta) oder None."""
    queries = THEMES.get(query_or_theme, [query_or_theme])
    if not queries: return None
    rng = np.random.default_rng(seed)
    for q in rng.permutation(queries):
        imgs = [x for x in search(str(q)) if x[0] not in used]
        if imgs: return imgs[int(rng.integers(len(imgs)))]
    return None


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def washed(path, w, h, bg, style="wash"):
    """Blasser Hintergrund im Stil der Referenzvideos.
    wash = entsättigt + stark aufgehellt, sketch = Bleistift-Skizze, tint = Duoton in Tagesfarbe."""
    im = cover(Image.open(path).convert("RGB"), w, h)
    bgc = np.array(bg, np.float32)
    if style == "sketch":
        g = ImageOps.grayscale(im)
        inv = ImageOps.invert(g).filter(ImageFilter.GaussianBlur(14))
        a, b = np.asarray(g, np.float32), np.asarray(inv, np.float32)
        sk = np.clip(a * 255 / (255 - b + 1), 0, 255) / 255.0       # Color-Dodge = Bleistift-Look
        sk = sk ** 2.2
        out = bgc * sk[..., None] + (bgc * 0.55) * (1 - sk[..., None])
        out = bgc + (out - bgc) * 0.75
    else:
        im = ImageEnhance.Color(im).enhance(0.35 if style == "wash" else 0.0)
        a = np.asarray(im.filter(ImageFilter.GaussianBlur(3.0)), np.float32)
        if style == "tint":                                          # Graustufen in Tagesfarbe
            l = a.mean(2, keepdims=True) / 255.0
            out = bgc * (0.80 + 0.20 * l)
        else:
            out = a * 0.24 + bgc * 0.76                               # stark aufgehellt
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def credits_md(used, date):
    lines = [f"# Bildnachweise – Börsencockpit {date}", "",
             "Frei lizenzierte Fotos über Openverse (bearbeitet: zugeschnitten, entsättigt, aufgehellt).", ""]
    for p, m in used:
        lic = (m.get("license") or "").upper().replace("PDM", "Public Domain").replace("CC0", "CC0")
        if m.get("license") in ("by", "by-sa"): lic = f"CC {m['license'].upper()} {m.get('license_version') or ''}".strip()
        lines.append(f"- „{m.get('title') or 'Foto'}“ von {m.get('creator') or 'unbekannt'} – {lic} – {m.get('landing')}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":   # Test: python bilder.py chip
    import sys
    r = pick(sys.argv[1] if len(sys.argv) > 1 else "boerse", 1)
    print(r)
