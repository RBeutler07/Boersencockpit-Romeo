# Börsencockpit – Handelstag Montag, 21. Dezember 2026 (Ausblick auf Dienstag, 22. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "21.12.2026"
HOOK = dict(top="MONTAG, 21. DEZEMBER 2026", title=["SANTA-RALLY", "ROLLT AN"],
            sub="Das war am Montag an der Börse los")

US = [("S&P 500", 0.66), ("NASDAQ", 0.52), ("DOW JONES", 0.45)]
TECH = [("Nasdaq 100", 0.26, "kein-logo"), ("Alphabet", 2.7), ("General Motors", 7.4), ("Ford", 5.4),
        ("Anthropic", -4.2)]
CHIPS = [("Nvidia", 0.2), ("Micron", -1.5), ("KLA", -3.8, "KLAC")]
DAX = [("DAX", 1.26, "kein-logo"), ("MTU", 7.0, "kein-logo"), ("Daimler Truck", 5.3, "kein-logo"),
       ("Traton", 3.5, "kein-logo"), ("Salzgitter", 8.1, "kein-logo"), ("Thyssenkrupp", 4.5, "kein-logo")]
SMI = [("SMI", 0.03, "kein-logo"), ("Novartis", -2.2), ("Nestlé", -0.3), ("Holcim", 1.9, "kein-logo"),
       ("Alcon", 1.7), ("Roche", 1.0, "kein-logo"), ("Sika", 1.0, "kein-logo")]
FOKUS_UP = ["DAX", "LKW-HERSTELLER"]
FOKUS_DOWN = ["CHIP-AUSRÜSTER", "KRYPTO-AKTIEN"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Die Santa-Rally rollt an, der S&P 500 steigt den vierten Tag in Folge!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Montag los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange christmas tree", lines=[
    dict(say="Der S&P 500 stieg um null Komma sechs sechs Prozent.", show="S&P 500: +0,66 % auf 7'349,16",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der Nasdaq legte null Komma fünf zwei Prozent zu.", show="Nasdaq Composite: +0,52 % auf 25'017,28",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones plus null Komma vier fünf Prozent.", show="Dow Jones: +0,45 % auf 49'799,83",
         vis=dict(tickers=US)),
  ]),
  dict(speaker="bulle", bg="chip", img="data center servers", particles="bits", lines=[
    dict(say="Alphabet gewann zwei Komma sieben Prozent. Das neue KI-Modell Gemini Helium bekam gute Kritiken.",
         show="Alphabet A +2,7 % · KI-Modell Gemini Helium",
         vis=dict(tickers=TECH[:2]), pose="thumb_up"),
    dict(say="General Motors ist neu im Nasdaq 100 und sprang um sieben Komma vier Prozent. Ford plus fünf Komma vier.",
         show="General Motors +7,4 % · Ford +5,4 %",
         vis=dict(tickers=TECH[:4])),
  ]),
  dict(speaker="baer", bg="chip", img="data center servers", lines=[
    dict(say="Moment, Bulle! Anthropic kam auch neu in den Index und fiel um vier Komma zwei Prozent.",
         show="Anthropic −4,2 % am Tag der Aufnahme in den Nasdaq 100",
         vis=dict(tickers=TECH), pose="thumb_down"),
    dict(say="Nach fünf Rekorden nahmen Anleger Gewinne mit. Dazu kam Kritik, weil die Firma den Zugang für Forscher einschränkt.",
         vis=dict(logo="Anthropic", head="ANTHROPIC: GEWINNMITNAHMEN", pct=-4.2), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="fed", img="united states capitol", lines=[
    dict(say="Und Washington macht Ernst: Der Kongress will starke KI-Chips von China fernhalten. Dreihunderteinunddreissig zu null Stimmen!",
         show="US-Repräsentantenhaus: 331 zu 0 für Chip-Exportgesetze",
         vis=dict(icon="chip", head="CHIP-GESETZE: 331 ZU 0", sub="Es fehlt Trumps Unterschrift", style="red"), pose="gavel"),
    dict(say="Nvidia blieb stabil. Aber Micron verlor eineinhalb Prozent und der Ausrüster KLA fast vier Prozent.",
         show="Nvidia +0,2 % · Micron −1,5 % · KLA −3,8 %",
         vis=dict(tickers=CHIPS), pose="chip"),
  ]),
  dict(speaker="baer", bg="coins", img="bitcoin coins", particles="coins", lines=[
    dict(say="Die Rendite der zehnjährigen US-Anleihen stieg auf fünf Komma null eins Prozent. Öl kostet gut neunzig Dollar.",
         show="US-Anleihen 10 J.: 5,01 % · Brent gut 90 $",
         vis=dict(icon="percent", head="US-ZINS 10 JAHRE: 5,01 %", sub="BRENT GUT 90 $", arrow="up", style="gold"), pose="barrel"),
    dict(say="Und Bitcoin rutschte um knapp drei Prozent auf rund fünfundvierzigtausend Dollar.",
         show="Bitcoin ≈ 45'000 $ · knapp −3 % in 24 Stunden",
         vis=dict(icon="bitcoin", head="BITCOIN ≈ 45'000 $", sub="knapp −3 % in 24 Stunden", arrow="down", style="red"), pose="coin"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Jetzt wieder gute Laune! Der DAX stieg um eins Komma zwei sechs Prozent.",
         show="DAX: +1,26 % auf 25'786,97",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="MTU erholte sich um sieben Prozent. Daimler Truck gewann fünf Komma drei, Traton dreieinhalb Prozent.",
         show="MTU +7 % · Daimler Truck +5,3 % · Traton +3,5 %",
         vis=dict(tickers=DAX[:4])),
    dict(say="Auch Stahl war gefragt: Salzgitter plus acht, Thyssenkrupp plus viereinhalb Prozent.",
         show="Salzgitter +8,1 % · Thyssenkrupp +4,5 %",
         vis=dict(tickers=DAX)),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="In Zürich trat der SMI auf der Stelle: plus null Komma null drei Prozent.",
         show="SMI: +0,03 % auf 14'815,49",
         vis=dict(tickers=SMI[:1]), pose="open"),
    dict(say="Schuld war Novartis, minus zwei Komma zwei Prozent. Ein Wirkstoff verfehlte sein Studienziel.",
         show="Novartis −2,2 % · Ianalumab verfehlt Ziel in Phase-III-Studie",
         vis=dict(tickers=SMI[:3]), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Aber sechzehn von zwanzig Titeln stiegen! Vorne Holcim und Alcon, dann Roche und Sika.",
         show="Holcim +1,9 % · Alcon +1,7 % · Roche +1,0 % · Sika +1,0 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle dpa-AFX Analyser 21.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Jefferies bleibt bei Siemens Energy auf Kaufen. Ziel zweihundertzehn Euro. Die Auftragslage sei stark.",
         show="Jefferies: Siemens Energy Buy, Ziel 210 €",
         vis=dict(icon="chart_up", head="SIEMENS ENERGY: KAUFEN", sub="JEFFERIES · ZIEL 210 €", style="green")),
    dict(say="Jefferies sagt auch bei Daimler Truck Kaufen, Ziel vierundfünfzig Euro.",
         show="Jefferies: Daimler Truck Buy, Ziel 54 €",
         vis=dict(icon="chart_up", head="DAIMLER TRUCK: KAUFEN", sub="JEFFERIES · ZIEL 54 €", style="green")),
    dict(say="Und Goldman Sachs bestätigt Knorr-Bremse mit Kaufen. Ziel neu hundertzwanzig Euro.",
         show="Goldman Sachs: Knorr-Bremse Buy, Ziel 120 € (vorher 117 €)",
         vis=dict(icon="chart_up", head="KNORR-BREMSE: KAUFEN", sub="GOLDMAN · ZIEL 120 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="semiconductor wafer", lines=[
    dict(say="Jetzt meine! Die DZ Bank bleibt bei Suss Microtec auf Verkaufen. Fairer Wert neununddreissig Euro fünfzig, vorher zweiundsiebzig.",
         show="DZ Bank: Suss Microtec Verkaufen, fairer Wert 39,50 € (vorher 72 €)",
         vis=dict(icon="chart_down", head="SUSS MICROTEC: VERKAUFEN", sub="DZ BANK · FAIRER WERT 39,50 €", style="red")),
    dict(say="Und Jefferies sagt bei JPMorgan Halten. Ziel gesenkt auf dreihundertfünfzehn Dollar.",
         show="Jefferies: JPMorgan Hold, Ziel 315 $ (vorher 360 $)",
         vis=dict(logo="JPMorgan", head="JPMORGAN: HALTEN", sub="JEFFERIES · ZIEL 315 $", style="navy")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Laut CMC Markets könnte es eine kleine Weihnachtsrally geben. Der DAX bleibt damit im Fokus.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Auch Lkw-Hersteller könnten gefragt bleiben, wegen der neuen Abgasregeln in den USA.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="calendar", lines=[
    dict(say="In Asien ging es heute früh gemischt los, der Nikkei gab leicht nach.",
         show="Asien Dienstag früh: Nikkei −0,2 %, Kospi −0,6 %",
         vis=dict(icon="globe", head="ASIEN: GEMISCHTER START", sub="Dienstag früh", style="navy"), pose="open"),
    dict(say="Die Risiken: Chip-Ausrüster wie ASML. Das Gesetz könnte Lieferungen und sogar die Wartung in China treffen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und Krypto-Aktien, wenn Bitcoin weiter nachgibt.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Heute ist es ruhig. Morgen um vierzehn Uhr dreissig kommt die US-Inflation nach PCE.",
         show="Mittwoch, 23.12., 14:30: US-PCE-Preisindex",
         vis=dict(icon="calendar", head="MITTWOCH 14:30: PCE-INFLATION", sub="23. Dezember"), pose="calendar"),
    dict(say="Am Donnerstag sind Zürich und Frankfurt zu, New York schliesst um neunzehn Uhr.",
         show="Do 24.12.: Zürich und Frankfurt geschlossen, New York bis 19:00",
         vis=dict(icon="calendar", head="HEILIGABEND: BÖRSE ZU", sub="Zürich + Frankfurt · New York bis 19 Uhr"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Vier grüne Tage, mein Schlitten ist startklar!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Schnall dich an, Rudolf! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Schnall dich an, Rudolf! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
