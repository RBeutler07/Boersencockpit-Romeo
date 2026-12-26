# Börsencockpit – tägliches Börsen-Video mit Bulle & Bär

Hochkant-Video (1080x1920, 2–3 Min.) mit den wichtigsten Börsenereignissen des **letzten Handelstags**.
Zwei eigene Comicfiguren erzählen: der **Bulle** (grüne Themen) und der **Bär** (rote Themen).
Die Figur, die zum Gesamtmarkt passt, eröffnet. Die andere unterbricht mit einem kleinen Gag.

## Dateien
- `characters.py`: zeichnet die Figuren als SVG und erzeugt `poses/*.png` (einmalig: `python3 characters.py`)
  und `parts/*.png`: Figur in Teilen (Körper, Kopf mit Ausdruck cool/happy/surprised bzw. worried/…, Arm mit Geste
  oder Gegenstand). Der Kopf nickt/neigt sich beim Sprechen, Gesten wechseln weich.
- `figuren/<bulle|baer>_<pose>.png`: **Profi-Figuren** (vom Nutzer mit Bild-KI erstellt, mit `figuren_upscale.py`
  per Real-ESRGAN 4× hochskaliert). Posen: talk, idle, point, thumb_up, thumb_down, shock. Werden automatisch statt der
  alten SVG-Figuren genommen (`FIGUREN=alt` = alte Figuren). Die Pose kommt aus `pose=`/Stimmung der Zeile
  (thumb_up/thumb_down/point direkt, Schreck → shock, sonst talk; Sprechpause → idle). Gegenstände (`pose=coin` usw.)
  schweben als Symbol neben der freien Hand. Bär-Krawatte = rot, Bulle-Krawatte = grün. Ordner nie löschen.
  `<sp>_<pose>_m0.png` = gleiche Pose mit geschlossenem Mund (nur Mundpartie aus dem deckungsgleichen Gemini-Blatt
  übernommen) → Mund geht im Silbentakt auf/zu. Schreck-Pose bleibt offen.
- `icons.py`: eigene Comic-Symbole → `icons/*.png` (einmalig). Liste: `python3 icons.py`
- `skripte/JJJJ-MM-TT.py`: Tagesskript (Format siehe `skripte/2026-12-03.py`)
- `tts.py`: Sprachspur → `build/voice.wav` + `build/timeline.json`. Standard: **Qwen3-TTS** (gratis, lokal, GPU),
  Stimmen Bulle = `stimmen/bulle_2.wav`, Bär = `stimmen/baer_1.wav`. Fällt automatisch auf Edge-TTS zurück, falls Qwen ausfällt.
- `qwen_speak.py` / `qwen_stimmen.py`: laufen in der Umgebung `../tts-env` (PyTorch + qwen-tts). Neue Stimmen designen:
  `../tts-env/Scripts/python qwen_stimmen.py design` (Beschreibungen in `DESIGNS`). `stimmen/` nie löschen – das ist die Stimme.
- `elevenlabs.py` / `stimmen_eleven.py`: optional ElevenLabs (kostenpflichtig, Schlüssel in `.env`)
- `sfx.py`: selbst synthetisierte Soundeffekte (Pop, Ding, Bwomp, Whoosh, Münze, Boom) + Hintergrund-Beat
- `render.py`: rendert das Video im TikTok-Stil → `videos/…mp4` (Vorschau: `MAXSEC=30 python3 render.py build test.mp4`)
- `svgrender.py`: SVG→PNG (cairosvg oder resvg_py)
- `bilder.py`: holt frei lizenzierte Fotos (CC0/Public Domain/CC BY) über Openverse → `bilder/cache/`, macht daraus blasse
  Hintergründe. Keine Google-Bilder (Urheberrecht). Bildnachweise landen automatisch in `videos/…_bilder.md`.
- Jeden Tag anderer Look (aus dem Datum): Farbpalette, Hook-Verlauf, Fotos, Hintergrundstil (blass/Skizze),
  Reihenfolge der Übergänge (Blende, Schieben, Zoom, Wisch), Tempo des Beats. Figuren und gelbes Wort bleiben gleich (keine Untertitel unten).
  Render mit 60 fps (`FPS=30` für schnellere Vorschau, `FOTOS=0` ohne Fotos).
- `logos.py` + `logos.txt`: **echte Firmenlogos** (Wunsch des Nutzers, wie im Eulen-Vorbild). US-Titel über den Ticker
  (github.com/davidepalazzo/ticker-logos), sonst Simple Icons (`si:<slug>`, simpleicons.org). Fertige Logos liegen in `logos/`.
  Neue Firma: Zeile unten in `logos.txt` ergänzen (`Rheinmetall = si:rheinmetall` nur wenn es den Slug gibt; Test: `python3 logos.py Name`).
  Gibt es kein Logo, zeigt das Video automatisch nur den Namen.
- `run_daily.sh`: kompletter Tagesablauf (Video + `_handy.mp4` < 30 MB + `_web.mp4` < 16 MB für Handy-Link und Artifact-Seite)
- `handy_seite.py`: baut `handy/index.html` + `handy/video.mp4`; das wird als private Claude-Artifact-Seite
  neu veröffentlicht (Slug/Version in `handy/artifact.json`), damit der Nutzer das Video am Handy anschauen kann.
- Automatik: geplante Aufgabe "Börsencockpit – Video am Morgen" läuft in der **Claude-Cloud** (PC darf aus sein),
  Di–Sa ab 02:00 Zürich, damit das Video vor 06:00 fertig ist – immer mit 60 fps.
- Stimme: `qwen_speak.py` spricht jeden Satz 2× mit ruhigen Einstellungen und nimmt die sauberere Aufnahme
  (`QWEN_TAKES=1` schaltet das ab). So klingt die Cloud-CPU-Version wie die PC-Version vom 4.12.

## Tagesablauf (wenn du mit "Mach das Börsencockpit für heute" gestartet wirst)
0. **Nichts aufrufen, was eine Freigabe braucht:** Im Nachtlauf schläft der Nutzer, jede Rückfrage hält den ganzen Lauf an.
   Darum keine Weckrufe mit `send_later`/`create_trigger` (Claude_Code_Remote) stellen: Am 26.12.2026 wartete der Lauf
   deswegen von 02:02 bis 11:10 auf einen Klick. Direkt mit `setup_cloud.sh` anfangen.
1. Bestimme den letzten Handelstag (Montag → Freitag davor). Datum im Format JJJJ-MM-TT.
   **Feiertag → Wochenrückblick (Wunsch des Nutzers vom 26.12.2026, geht der Aufgabe vor):** Waren am Vortag (Mo–Fr) New York,
   Frankfurt und Zürich alle geschlossen (z.B. 25.12., 1.1.), kein Tagesvideo wiederholen, sondern einen Wochenrückblick machen.
   DAY = Datum des Feiertags. Inhalt: Wochenbilanz der Indizes (Prozent über die Woche, belegt), die 3–5 grössten Themen der
   Woche mit Logo-Rastern, die wichtigsten Ratings der Woche (mit Datum), Ausblick auf die nächste Handelswoche mit Terminen.
   Bei jeder Zahl klar sagen, ob sie für die Woche oder einen einzelnen Tag gilt. War nur ein Teil der Börsen zu: normales Tagesvideo.
2. **Recherche im Web**, nur seriöse Quellen: cash.ch, finanzen.ch/.net, dpa-AFX, AWP, Reuters, AP, CNBC,
   Bloomberg, WSJ, Nasdaq.com, Zacks, Euronews, Fool.com. Sammle **Schlusskurse mit Prozent**:
   - USA: S&P 500, Nasdaq Composite, Dow Jones
   - Europa: SMI, DAX
   - Bitcoin, Öl (WTI oder Brent), Gold, Rendite 10J US-Staatsanleihen
   - Die 3–5 wichtigsten Themen des Tages mit den stärksten Einzelbewegungen und dem Grund dafür
   - Termine für heute und die nächsten Tage (Daten, Notenbanken, Quartalszahlen)
   - **Für den Ausblick (Stand 06:00 Zürich):** US-Futures (S&P 500, Nasdaq), DAX-/SMI-Vorbörse bzw. Indikation,
     Asien heute (Nikkei, Hang Seng), Bitcoin aktuell, wichtige Nachrichten über Nacht, Analysten-/Marktkommentare
     zu den Themen von gestern (z.B. Reuters, dpa-AFX, AWP, cash.ch, finanzen.net "Ausblick"/"Vorbörse").
   Jede Zahl braucht mindestens eine Quelle; bei Widersprüchen den offiziellen Schlusskurs nehmen.
   Nichts erfinden. Was du nicht belegen kannst, kommt nicht ins Video.
3. Schreibe `skripte/JJJJ-MM-TT.py` im gleichen Format wie das Beispiel (Stil wie TikTok-Börsennews: schnell, kurze Sätze):
   - `DATE_LABEL` ("03.12.2026") und `HOOK` (Titelbild: `top`, `title` = 2 knackige Zeilen, `sub`).
   - Segmente: `speaker` ("bulle"/"baer"), `bg` (Hintergrund: hook, boerse, city, coins, chip, alps, fed, outro),
     optional `particles` ("coins" oder "bits").
     Optional `img="computer chip"`: englischer Suchbegriff für das Hintergrundfoto des Segments (passend zum Thema,
     z.B. "new york stock exchange facade", "oil refinery", "gold bars", "zurich", "federal reserve building").
     Neues `img` = neue Szene mit weichem Übergang. Keine Firmenlogos/Markenbilder suchen. Erstes Segment immer `bg="hook"`, die letzten zwei `bg="outro"`.
   - Pro Zeile:
     - `say`: so, wie es gesprochen wird. Prozent-Zahlen ausschreiben ("null Komma drei vier Prozent"),
       grosse Zahlen ausschreiben. **Möglichst alles auf Deutsch sagen.** Nur englische Fachbegriffe und Firmennamen
       bleiben englisch – im Original schreiben (S&P 500, Wall Street, Nvidia). Die Aussprache kommt automatisch aus
       `aussprache.txt` (Wort = Lautschrift). Kommt ein neuer englischer Name/Begriff vor, der dort fehlt:
       unten in `aussprache.txt` ergänzen (deutsche Lautschrift, z.B. `Palo Alto Networks = Palo Alto Nettwörks`).
     - `show`: optional (Schreibweise mit Ziffern, z.B. "+0,34 %"). Untertitel unten werden **nicht** mehr eingeblendet –
       der Nutzer will nur das gelbe Wort über dem Kopf.
     - `vis` (fast jede Zeile, damit oben dauernd etwas reinploppt – jedes Element kommt mit Soundeffekt):
       `icon` (Symbol aus icons.py), `head` (Schlagzeile, kurz, GROSS), `style` (navy/red/green/gold),
       `sub` (Zusatzzeile), `pct` (Prozent-Badge, rot/grün), `arrow` ("up"/"down"),
       oder `tickers=[("S&P 500", 0.06), ("NASDAQ", 0.34)]` (Kurs-Badges; nachfolgende Zeilen mit derselben
       Liste + neuem Eintrag lassen nur den neuen reinploppen). Ohne `vis` bleibt das letzte Visual stehen.
     - **Logo-Raster wie im Vorbild:** Firmen in `tickers` bekommen automatisch Logo-Kacheln (Logo, Name, Prozent).
       Nutze das oft: z.B. Index + 4–7 Einzelaktien einer Branche, alle mit Prozent vom Handelstag
       (`tickers=[("Nasdaq 100", -2.0), ("Nvidia", -8.11), ("AMD", -8.15), ("Micron", -7.67)]`), max. 8 Einträge.
       Für eine einzelne Firma: `vis=dict(logo="Tesla", head="TESLA", pct=-10.4)` (Logo statt Symbol).
       Optional dritter Wert = Logo-Schlüssel: `("Siemens", 0.8, "si:siemens")`.
   - Das gerade gesprochene Wort erscheint automatisch gelb über dem Kopf der Figur.
   - Die Figur hält automatisch passende Gegenstände (aus Stichwörtern im Satz bzw. dem Symbol): Bericht → Blatt,
     Zeitung/Journal → Zeitung, Blockchain → Kette, Anhörung/Senat → Richterhammer, Interview/TV → Kamera,
     Bitcoin → Münze, Chip → Chip, Gold → Goldbarren, Öl → Fass, Umsatz/Milliarden → Geldbündel, Termin → Kalender,
     Warnung → Megafon, Grund/Auslöser → Lupe; Kurs ± → Daumen hoch/runter. Fest vorgeben pro Zeile mit
     `pose=` (rest, point, open, thumb_up, thumb_down, paper, newspaper, chain, coin, gavel, camera, chip, goldbar,
     barrel, money, phone, magnifier, calendar, megaphone, chart_up, chart_down).
   - **Ausblick-Block vor dem Outro (Pflicht, ca. 60–90 Wörter):** "Was heisst das für heute?"
     - Was die Ereignisse von gestern für den heutigen Handelstag bedeuten **könnten**: welche Aktien/Branchen
       Rückenwind haben könnten (CHANCEN) und welche unter Druck geraten könnten (RISIKEN), je 1–3 Stück.
     - Jede Einschätzung muss begründet sein: mit gestrigen Fakten, Vorbörse/Futures/Asien von heute früh oder
       einer zitierbaren Analysten-/Marktstimme. Nichts erfinden, keine eigenen Kursziele oder Prozent-Prognosen.
     - Immer als Szenario formulieren ("könnte", "im Fokus", "wenn … dann …"), nie "kaufen"/"verkaufen"/"sicher".
     - Visual: `vis=dict(head="HEUTE IM FOKUS", watch=dict(up=["CYBERSECURITY"], down=["KRYPTO-AKTIEN"]))`
       (Namen GROSS, kurz; Folgezeilen mit erweiterter Liste lassen nur Neues reinploppen).
     - Danach die wichtigsten Termine von heute (Uhrzeit Zürich) und der nächsten Tage.
     - Bulle spricht die Chancen, Bär die Risiken.
   - **Analysten-Block „Was sagen die Banken?“ (Pflicht, vor dem Ausblick, ca. 50–80 Wörter):** 2–4 wichtige
     Hoch-/Herabstufungen bzw. Ratings des Tages, immer als Zitat mit Bank und Quelle: „Goldman Sachs stuft Nvidia
     auf Kaufen hoch, Kursziel 250 Dollar.“ Wenn belegbar auch der Analysten-Konsens (z.B. „von 40 Analysten raten
     32 zum Kauf“). Visual: `vis=dict(head="NVIDIA: KAUFEN", sub="GOLDMAN · ZIEL 250 $", style="green")`
     (Kaufen/Buy/Outperform = green, Verkaufen/Sell/Underperform = red, Halten/Neutral = navy).
     Das Urteil ist immer das der Bank („laut Goldman“, „die UBS sieht …“), nie ein eigenes. Nichts erfinden:
     jedes Rating und Kursziel braucht eine Quelle (z.B. finanzen.net Analysen, cash.ch, dpa-AFX Analyser, Reuters, MarketBeat).
   - Gesamtlänge ca. 330–400 Wörter (≈ 2–2,5 Min.). Locker, kurze Sätze, kleine Gags zwischen Bulle & Bär.
   - Am Schluss immer "Keine Anlageberatung" (gesprochen + steckt im Outro-Bild).
4. Starte `./run_daily.sh JJJJ-MM-TT` (dauert ca. 15 Min., davon ~10 Min. Sprachausgabe).
5. Prüfe das Video: Extrahiere 6 Einzelbilder mit ffmpeg und schau sie an (Text überlappt? Zahlen korrekt?).
   Prüfe, ob eine Tonspur da ist (ffprobe).
6. `python handy_seite.py JJJJ-MM-TT`, dann die Artifact-Seite aus `handy/artifact.json` neu veröffentlichen.
7. Lege eine kurze Quellenliste nach `videos/JJJJ-MM-TT_quellen.md` (auch für jede Aussage im Ausblick).

## Regeln
- Firmenlogos nur über `logos.py` (echte Logos zur Kennzeichnung der Firma in der Nachricht). Keine fremden
  Markenfiguren/Maskottchen, keine Logos selbst nachzeichnen.
- Keine eigenen Kauf- oder Verkaufsempfehlungen. Ratings und Kursziele nur als Zitat einer Bank mit Quelle.
  Der Ausblick zeigt Szenarien; "Keine Anlageberatung" bleibt am Schluss.
