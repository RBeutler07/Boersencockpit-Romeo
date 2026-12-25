# Börsencockpit – Handelstag Donnerstag, 24. Dezember 2026 (Heiligabend, New York verkürzt; Ausblick auf Montag, 28. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "24.12.2026"
HOOK = dict(top="DONNERSTAG, 24. DEZEMBER 2026", title=["DOW: ALLE 30", "IM PLUS"],
            sub="Das war an Heiligabend an der Börse los")

US = [("DOW JONES", 0.86), ("S&P 500", 0.71), ("NASDAQ", 0.63)]
DOW = [("Dow Jones", 0.86), ("Salesforce", 1.87), ("Cisco", 1.63), ("IBM", 1.59),
       ("Visa", 1.51), ("Microsoft", 1.4), ("American Express", 1.36), ("Nvidia", 0.72)]
KRYPTO = [("Bitcoin", 5.0), ("Strategy", 7.31), ("Coinbase", 3.55)]
CHIPS = [("Teradyne", -2.67), ("Marvell", -2.41), ("Intel", -1.6), ("Applied Materials", -1.52),
         ("ASML", -1.5), ("Arm", -1.5), ("AMD", -1.34), ("Broadcom", -0.32)]
FOKUS_UP = ["DAX AM MONTAG", "KRYPTO-AKTIEN"]
FOKUS_DOWN = ["CHIP-AKTIEN", "HOHE ZINSEN"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Frohe Weihnachten! Im Dow Jones liegen alle dreissig Aktien im Plus!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war an Heiligabend los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="wall street new york", lines=[
    dict(say="In New York wurde nur bis neunzehn Uhr gehandelt. Der Dow Jones stieg um null Komma acht sechs Prozent auf über fünfzigtausendfünfhundert Punkte.",
         show="Dow Jones: +0,86 % auf 50'539,15",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der S&P 500 gewann null Komma sieben eins Prozent, der Nasdaq null Komma sechs drei.",
         show="S&P 500: +0,71 % auf 7'430,93 · Nasdaq Composite: +0,63 % auf 25'187,15",
         vis=dict(tickers=US)),
    dict(say="Vorne lagen Salesforce mit plus eins Komma neun, Cisco und IBM mit je plus eins Komma sechs Prozent.",
         show="Salesforce +1,9 % · Cisco +1,6 % · IBM +1,6 %",
         vis=dict(tickers=DOW), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="coins", img="gold coins", particles="coins", lines=[
    dict(say="Bitcoin sprang um fünf Prozent und kratzte an der Marke von fünfzigtausend Dollar.",
         show="Bitcoin: +5 % auf 49'350 $ (Donnerstag)",
         vis=dict(tickers=KRYPTO[:1]), pose="coin"),
    dict(say="Das zog Strategy um sieben Komma drei Prozent hoch, Coinbase um drei Komma sechs.",
         show="Strategy +7,3 % · Coinbase +3,6 %",
         vis=dict(tickers=KRYPTO), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Moment, Bulle! Donald Trump will das strenge Chip-Gesetz gegen China nun doch unterzeichnen.",
         vis=dict(icon="chip", head="TRUMP WILL UNTERZEICHNEN", sub="Strengere Chip-Exporte nach China", style="red"), pose="paper"),
    dict(say="Er sagt selbst, das könne viele Probleme verursachen. Na bravo!",
         show="Trump laut NBC News: «kann viele Probleme verursachen»",
         vis=dict(icon="warning", head="«VIELE PROBLEME»", sub="Trump im Interview mit NBC News", style="red"), pose="megaphone"),
    dict(say="Chip-Aktien rutschten ab: Teradyne minus zwei Komma sieben, Marvell minus zwei Komma vier, Intel minus eins Komma sechs Prozent.",
         show="Teradyne −2,7 % · Marvell −2,4 % · Intel −1,6 %",
         vis=dict(tickers=CHIPS), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="city", img="tokyo skyline", lines=[
    dict(say="In Tokio schoss Nissan um fast dreizehn Prozent hoch. Laut Medien könnte Honda den Autobauer übernehmen.",
         show="Nissan: fast +13 % · Berichte von Financial Times und NHK",
         vis=dict(logo="Nissan", head="NISSAN: FAST +13 %", sub="Berichte: Honda erwägt Zusammenschluss", style="green"), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Zürich und Frankfurt waren zu. Der EuroStoxx stieg um null Komma zwei fünf Prozent.",
         show="SMI + DAX: Feiertag · EuroStoxx 50: +0,25 % auf 6'257,19",
         vis=dict(icon="flag_eu", head="EUROSTOXX 50", sub="Zürich + Frankfurt: Feiertag", pct=0.25, style="navy"), pose="open"),
  ]),
  dict(speaker="baer", bg="fed", img="oil refinery", lines=[
    dict(say="Öl der Sorte Brent kostet rund neunzig Komma fünf Dollar, kaum verändert.",
         show="Brent: 90,53 $ (−0,13 %)",
         vis=dict(icon="oil", head="BRENT: 90,53 $", sub="Donnerstag, kaum verändert", style="navy"), pose="barrel"),
    dict(say="Aber zehnjährige US-Staatsanleihen werfen über fünf Prozent ab. So hohe Zinsen sind Konkurrenz für Aktien!",
         show="Rendite 10-jährige US-Anleihen: 5,03 %",
         vis=dict(icon="percent", head="US-ZINSEN: 5,03 %", sub="Rendite 10-jährige Staatsanleihen", style="red"), pose="point"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle datiert auf den 24.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Yorkville Ives stuft Alphabet auf Outperform ein, Ziel vierhundert Dollar.",
         show="Yorkville Ives: Alphabet Outperform, Ziel 400 $",
         vis=dict(logo="Alphabet", head="ALPHABET: OUTPERFORM", sub="YORKVILLE IVES · ZIEL 400 $", style="green")),
    dict(say="Die UBS sagt beim Müllentsorger GFL Environmental Kaufen. Das Ziel steigt von zweiundfünfzig auf sechsundfünfzig Dollar.",
         show="UBS: GFL Environmental Buy, Ziel 56 $ (vorher 52 $)",
         vis=dict(logo="GFL Environmental", head="GFL: KAUFEN", sub="UBS · ZIEL 56 $", style="green")),
    dict(say="Und Needham bleibt bei Securitize auf Kaufen, senkt aber das Ziel von dreizehn auf zwölf Dollar.",
         show="Needham: Securitize Buy, Ziel 12 $ (vorher 13 $)",
         vis=dict(icon="chart_up", head="SECURITIZE: KAUFEN", sub="NEEDHAM · ZIEL 12 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="house construction", lines=[
    dict(say="Jetzt ich! Goldman Sachs senkt das Ziel für den Hausbauer KB Home von sechsundfünfzig auf achtundvierzig Dollar. Urteil: Neutral.",
         show="Goldman Sachs: KB Home Neutral, Ziel 48 $ (vorher 56 $)",
         vis=dict(logo="KB Home", head="KB HOME: NEUTRAL", sub="GOLDMAN SACHS · ZIEL 48 $", style="navy")),
    dict(say="Auch bei Republic Services bleibt die UBS neutral. Ziel zweihundertfünfundfünfzig Dollar.",
         show="UBS: Republic Services Neutral, Ziel 255 $ (vorher 235 $)",
         vis=dict(logo="Republic Services", head="REPUBLIC SERVICES: NEUTRAL", sub="UBS · ZIEL 255 $", style="navy")),
  ]),
  # ---------- AUSBLICK (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="business people office", lines=[
    dict(say="Und was heisst das für heute? Heute ist Feiertag, die nächste Chance kommt am Montag.",
         vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?", sub="Feiertag · weiter am Montag")),
    dict(say="Der DAX könnte dann die Gewinne aus New York nachholen.",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und wenn Bitcoin über fünfzigtausend Dollar steigt, könnten Krypto-Aktien weiter Rückenwind haben.",
         show="Bitcoin: rund 49'700 $ (Freitag 14:11)",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="container ship port", lines=[
    dict(say="Die Risiken: China droht heute erneut mit Gegenmassnahmen. Kommt das Gesetz, könnten Chip-Aktien unter Druck geraten.",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und bleiben die Zinsen so hoch, könnte das teure Aktien bremsen.",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Am Mittwoch um zwanzig Uhr kommt das Protokoll der Fed. An Silvester bleiben Zürich und Frankfurt zu.",
         show="Mi 30.12., 20:00: Fed-Protokoll · Do 31.12.: Zürich + Frankfurt zu, New York offen",
         vis=dict(icon="calendar", head="MITTWOCH: FED-PROTOKOLL", sub="20:00 Uhr · Silvester: Zürich + Frankfurt zu"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Dreissig grüne Päckchen unter dem Baum!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich habe nur Chips bekommen! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Ich habe nur Chips bekommen! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
