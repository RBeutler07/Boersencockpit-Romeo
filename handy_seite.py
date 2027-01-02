"""Baut die Handy-Seite für das neueste Video: handy/index.html + handy/video.mp4.
Die Seite wird als privates Claude-Artifact veröffentlicht (nur für den Nutzer sichtbar) und ist so
in der Claude-App auf dem Handy abspielbar. Die Artifact-Adresse steht in handy/artifact.json.
Aufruf: python handy_seite.py 2026-12-04
"""
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "handy")
WOCHENTAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def main(day):
    import datetime
    d = datetime.date.fromisoformat(day)
    src = os.path.join(HERE, "videos", f"Boersencockpit {day}_web.mp4")
    if not os.path.exists(src):
        sys.exit(f"Handy-Video fehlt: {src}")
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(src, os.path.join(OUT, "video.mp4"))
    # Titel aus dem Tagesskript (HOOK)
    title = "Börsencockpit"
    try:
        txt = open(os.path.join(HERE, "skripte", f"{day}.py"), encoding="utf-8").read()
        m = re.search(r'title=\[\s*"([^"]+)"\s*,\s*"([^"]+)"', txt)
        if m: title = f"{m.group(1)} {m.group(2)}"
    except OSError:
        pass
    label = f"{WOCHENTAGE[d.weekday()]}, {d.day}.{d.month}.{d.year}"
    page = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Börsencockpit</title>
<meta name="claude:search" content="Börsen-Video des letzten Handelstags oder der Woche mit den Comicfiguren Bulle und Bär. Die Seite zeigt Datum, Titel und einen Videoplayer im Hochformat. Auch: tägliche Börsennews, Marktrückblick.">
<style>
/* VOICE: kurz, wie ein TV-Teletext am Morgen. IDEA: ein Handy-Bildschirm, der nur das Video zeigt.
   PICTURE: das Video selbst. COLOUR: tiefes Navy, gelbes Akzent-Wort. TYPE: Anton + Inter. LAYOUT: eine Spalte. */
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;700&display=swap');
:root{{color-scheme:light dark;--bg:light-dark(#eef0f7,#0f1530);--ink:light-dark(#141a38,#f2f3fa);--muted:light-dark(#5a6080,#a9aecb);--acc:#ffd60a}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif}}
main{{max-width:480px;margin:0 auto;padding:18px 14px 28px}}
.top{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:10px}}
h1{{font:400 30px/1.05 Anton,Impact,sans-serif;margin:0;letter-spacing:.5px}}
h1 span{{color:var(--acc);-webkit-text-stroke:1px #141a38}}
.date{{color:var(--muted);font-size:14px;white-space:nowrap}}
video{{display:block;width:100%;aspect-ratio:9/16;border-radius:16px;background:#000;box-shadow:0 10px 30px rgba(0,0,0,.25)}}
h2{{font:400 22px/1.15 Anton,Impact,sans-serif;margin:16px 0 4px}}
p{{margin:4px 0;color:var(--muted);font-size:14px}}
</style></head><body><main>
<div class="top"><h1>BÖRSEN<span>COCKPIT</span></h1><div class="date">{html.escape(label)}</div></div>
<video src="video.mp4" controls playsinline preload="metadata"></video>
<h2>{html.escape(title)}</h2>
<p>Der letzte Handelstag in rund 2½ Minuten – mit Ausblick auf den neuen Tag.</p>
<p>Keine Anlageberatung.</p>
</main></body></html>
"""
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
    print("Handy-Seite bereit:", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
