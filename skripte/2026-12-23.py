# Börsencockpit – Handelstag Mittwoch, 23. Dezember 2026 (Ausblick auf Donnerstag, 24. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "23.12.2026"
HOOK = dict(top="MITTWOCH, 23. DEZEMBER 2026", title=["DOW ÜBER", "50'000 PUNKTEN"],
            sub="Das war am Mittwoch an der Börse los")

US = [("S&P 500", 0.82), ("NASDAQ", 1.14), ("DOW JONES", 0.65)]
KI = [("Nasdaq 100", 1.22), ("Nvidia", 4.36), ("Anthropic", 10.92), ("SpaceX", 3.03),
      ("Super Micro", 5.47), ("Coherent", 5.27), ("Western Digital", 3.16), ("Seagate", 2.91)]
DAX = [("DAX", 1.41, "kein-logo"), ("Rheinmetall", 3.56, "kein-logo"), ("Siemens Energy", 3.12, "kein-logo"),
       ("BMW", 2.28, "si:bmw"), ("Commerzbank", 2.01), ("Mercedes", 1.96, "kein-logo"),
       ("Volkswagen", 1.64), ("Zalando", -0.26)]
SMI = [("SMI", 1.07, "kein-logo"), ("Holcim", 1.75, "kein-logo"), ("Sandoz", 1.61, "kein-logo"),
       ("Zurich", 1.43, "kein-logo"), ("Roche", 1.41, "kein-logo"), ("Amrize", 1.39, "kein-logo"),
       ("Partners Group", -0.3, "kein-logo")]
FOKUS_UP = ["CHIP-AKTIEN", "DAX AB MONTAG"]
FOKUS_DOWN = ["ÖL + HORMUS", "ZINSSORGEN USA"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen und frohe Weihnachten! Der Dow Jones knackt die fünfzigtausend Punkte!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Mittwoch los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="wall street new york", lines=[
    dict(say="Der S&P 500 stieg um null Komma acht zwei Prozent, der Nasdaq um eins Komma eins vier.",
         show="S&P 500: +0,82 % auf 7'378,44 · Nasdaq Composite: +1,14 % auf 25'028,96",
         vis=dict(tickers=US[:2]), pose="thumb_up"),
    dict(say="Und der Dow gewann null Komma sechs fünf Prozent. Zum ersten Mal seit fast zwei Wochen steht er wieder über fünfzigtausend.",
         show="Dow Jones: +0,65 % auf 50'106,46",
         vis=dict(tickers=US)),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Der Motor: KI-Aktien. Nvidia plus vier Komma vier Prozent, Anthropic sogar plus zehn Komma neun.",
         show="Nvidia +4,4 % · Anthropic +10,9 %",
         vis=dict(tickers=KI), pose="chip"),
    dict(say="Laut New York Times will SpaceX nächstes Jahr Nvidia-Chips für rund zweihundertfünfzig Milliarden Dollar kaufen.",
         show="NYT: SpaceX plant Nvidia-Chips für rund 250 Mrd. $ (nicht bestätigt)",
         vis=dict(logo="SpaceX", head="250 MRD. $ FÜR CHIPS", sub="Bericht der New York Times", style="green"), pose="money"),
    dict(say="Und Donald Trump zweifelt am strengen Chip-Gesetz gegen China. Unterschrieben hat er noch nicht.",
         vis=dict(icon="chip", head="TRUMP ZÖGERT", sub="Chip-Gesetz noch nicht unterschrieben", style="navy"), pose="paper"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Moment, Bulle! Die Inflation nach PCE stieg in den USA auf drei Komma acht Prozent. Mehr als erwartet.",
         show="US-PCE-Preisindex November: +3,8 %",
         vis=dict(icon="percent", head="US-INFLATION: 3,8 %", sub="PCE-Index · höher als erwartet", style="red"), pose="magnifier"),
    dict(say="Die Märkte rechnen für Januar grösstenteils mit einer weiteren Zinserhöhung. Das ist kein Geschenk!",
         vis=dict(icon="bank", head="JANUAR: ZINSEN RAUF?", sub="Am Markt weitgehend eingepreist", style="red"), pose="point"),
  ]),
  dict(speaker="bulle", bg="coins", img="oil refinery", particles="coins", lines=[
    dict(say="Dafür wurde Öl billiger. Brent fiel um drei Prozent auf rund einundneunzig Dollar. Trump hat laut eigener Aussage keinen konkreten Plan für neue Angriffe auf den Iran.",
         show="Brent −3,0 % auf 91,04 $ (Mittwochnachmittag)",
         vis=dict(icon="oil", head="BRENT: 91 $", sub="Kein konkreter Angriffsplan auf Iran", arrow="down", style="green"), pose="barrel"),
  ]),
  dict(speaker="baer", bg="coins", img="gold coins", particles="coins", lines=[
    dict(say="Bitcoin steht heute früh bei knapp siebenundvierzigtausend Dollar. Seit Anfang Oktober hat er sich fast halbiert.",
         show="Bitcoin ≈ 46'900 $ (Donnerstag 02:00) · Anfang Oktober 87'000 $",
         vis=dict(icon="bitcoin", head="BITCOIN ≈ 46'900 $", sub="Anfang Oktober: 87'000 $", arrow="down", style="red"), pose="coin"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="In Frankfurt läuft die Weihnachtsrally: DAX plus eins Komma vier eins Prozent, der fünfte Gewinntag in Folge!",
         show="DAX: +1,41 % auf 26'305,62",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Rheinmetall gewann drei Komma sechs, Siemens Energy drei Komma eins und BMW zwei Komma drei Prozent.",
         show="Rheinmetall +3,6 % · Siemens Energy +3,1 % · BMW +2,3 %",
         vis=dict(tickers=DAX), pose="thumb_up"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Auch der SMI legte zu: plus eins Komma null sieben Prozent, über fünfzehntausend Punkte.",
         show="SMI: +1,07 % auf 15'090,84",
         vis=dict(tickers=SMI[:1]), pose="thumb_up"),
    dict(say="Tagessieger war Holcim mit eins Komma acht Prozent. Nur Partners Group verlor ein wenig.",
         show="Holcim +1,8 % · Partners Group −0,3 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
    dict(say="Und Klingelnberg sprang um einundzwanzig Prozent. Der Maschinenbauer soll übernommen werden.",
         show="Klingelnberg +21 % auf 12.40 Fr. · Angebot 12.50 Fr.",
         vis=dict(icon="factory", head="KLINGELNBERG", sub="Übernahmeangebot: 12.50 Fr. je Aktie", pct=21.0, style="green"), pose="chart_up"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, dpa-AFX Analyser 23.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Die Deutsche Bank bleibt bei SpaceX auf Kaufen, Ziel zweihundertfünfzig Dollar. Grund ist der gelungene Testflug des Starship.",
         show="Deutsche Bank: SpaceX Buy, Ziel 250 $",
         vis=dict(logo="SpaceX", head="SPACEX: KAUFEN", sub="DEUTSCHE BANK · ZIEL 250 $", style="green")),
    dict(say="Jefferies sieht Richemont bei Kaufen, Ziel zweihundert Franken.",
         show="Jefferies: Richemont Buy, Ziel 200 Fr.",
         vis=dict(icon="chart_up", head="RICHEMONT: KAUFEN", sub="JEFFERIES · ZIEL 200 FR.", style="green")),
    dict(say="Und auch Siemens Healthineers, mit Ziel fünfundfünfzig Euro.",
         show="Jefferies: Siemens Healthineers Buy, Ziel 55 €",
         vis=dict(icon="chart_up", head="HEALTHINEERS: KAUFEN", sub="JEFFERIES · ZIEL 55 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="running shoes", lines=[
    dict(say="Jetzt meine! Jefferies senkt das Ziel für Puma von dreiundzwanzig Euro fünfzig auf achtzehn Euro neunzig. Urteil: Halten.",
         show="Jefferies: Puma Hold, Ziel 18,90 € (vorher 23,50 €)",
         vis=dict(logo="Puma", head="PUMA: HALTEN", sub="JEFFERIES · ZIEL 18,90 €", style="navy")),
    dict(say="Und Berenberg sagt bei der Baumarktkette Hornbach auch nur Halten. Ziel sechsundneunzig Euro.",
         show="Berenberg: Hornbach Holding Hold, Ziel 96 €",
         vis=dict(icon="people", head="HORNBACH: HALTEN", sub="BERENBERG · ZIEL 96 €", style="navy")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="business people office", lines=[
    dict(say="Und was heisst das für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Die USA verlängern die Zollpause mit China um sechs Monate. Das könnte Chip-Aktien in New York stützen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und beim DAX sieht CMC Markets sogar Chancen auf ein neues Rekordhoch noch in diesem Jahr.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="oil tanker ship", lines=[
    dict(say="Die Risiken: Bei Hormus brennen laut Iran wieder Tanker. Wenn das eskaliert, könnte Öl schnell wieder teurer werden.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und die hohe Inflation könnte die Zinssorgen zurückbringen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Heute sind Zürich und Frankfurt zu, New York schliesst um neunzehn Uhr. Morgen ist auch dort Feiertag. Am Montag geht es weiter.",
         show="Do: Zürich + Frankfurt zu, New York bis 19:00 · Fr: Feiertag · Mo 28.12.: Handel",
         vis=dict(icon="calendar", head="HEILIGABEND: BÖRSE ZU", sub="Zürich + Frankfurt · New York bis 19 Uhr"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Mein Christbaum zeigt heute nur grüne Kerzen!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich nehme die roten Kugeln! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Ich nehme die roten Kugeln! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
