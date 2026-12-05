"""SVG -> PNG. Nutzt cairosvg (Mac mit `brew install cairo`), sonst resvg_py (läuft überall ohne Zusatz)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")


def svg_to_png(svg: str, out: str, width=None, height=None):
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode(), write_to=out, output_width=width, output_height=height)
        return
    except (ImportError, OSError):
        pass
    import resvg_py
    kw = dict(svg_string=svg, font_dirs=[FONTS])
    if width: kw["width"] = width
    if height: kw["height"] = height
    data = resvg_py.svg_to_bytes(**kw)
    with open(out, "wb") as f:
        f.write(bytes(data))
