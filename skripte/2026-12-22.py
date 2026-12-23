# Börsencockpit – Handelstag Dienstag, 22. Dezember 2026 (Ausblick auf Mittwoch, 23. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "22.12.2026"
HOOK = dict(top="DIENSTAG, 22. DEZEMBER 2026", title=["CHIP-SCHOCK", "AN DER BÖRSE"],
            sub="Das war am Dienstag an der Börse los")

US = [("S&P 500", -0.42), ("NASDAQ", -1.08), ("DOW JONES", -0.04)]
CHIPS = [("Nvidia", -4.6), ("AMD", -5.8), ("Marvell", -7.64), ("Intel", -3.93),
         ("Lam Research", -5.78), ("Applied Materials", -5.6), ("KLA", -5.88, "KLAC"), ("Micron", -3.26)]
GEWINNER = [("Xerox", 17.0), ("Gilead", 3.7), ("Chevron", 1.96), ("Strategy", 6.09)]
DAX = [("DAX", 0.59, "kein-logo"), ("Mercedes", 2.56, "kein-logo"), ("BMW", 2.17, "si:bmw"),
       ("Volkswagen", 1.8), ("Daimler Truck", 2.33, "kein-logo"), ("Commerzbank", 2.12),
       ("Infineon", -2.25, "kein-logo"), ("SAP", -1.41)]
SMI = [("SMI", 0.78, "kein-logo"), ("Amrize", 3.5, "kein-logo"), ("Novartis", 1.9), ("Sandoz", 1.9, "kein-logo"),
       ("Swiss Life", 1.5, "kein-logo"), ("Nestlé", 1.2), ("BKW", -11.1, "kein-logo")]
FOKUS_UP = ["DAX", "ÖL-AKTIEN"]
FOKUS_DOWN = ["CHIP-AKTIEN", "US-TECH BEI PCE"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Guten Morgen! Chip-Schock an der Wall Street: Nvidia verliert fast fünf Prozent!"),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Dienstag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="Der S&P 500 fiel um null Komma vier zwei Prozent. Nach vier Gewinntagen ist die Serie vorbei.",
         show="S&P 500: −0,42 % auf 7'318,07",
         vis=dict(tickers=US[:1]), pose="thumb_down"),
    dict(say="Der Nasdaq verlor eins Komma null acht Prozent.", show="Nasdaq Composite: −1,08 % auf 24'745,98",
         vis=dict(tickers=US[:2])),
    dict(say="Der Dow Jones blieb fast stabil: minus null Komma null vier.", show="Dow Jones: −0,04 % auf 49'781,23",
         vis=dict(tickers=US), pose="open"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Der Auslöser: Der US-Kongress will starke KI-Chips von China fernhalten. Es fehlt nur noch Trumps Unterschrift.",
         vis=dict(icon="chip", head="CHIP-GESETZ GEGEN CHINA", sub="Es fehlt Trumps Unterschrift", style="red"), pose="gavel"),
    dict(say="Nvidia minus vier Komma sechs, AMD minus fünf Komma acht, Marvell sogar minus sieben Komma sechs Prozent.",
         show="Nvidia −4,6 % · AMD −5,8 % · Marvell −7,6 %",
         vis=dict(tickers=CHIPS[:4]), pose="chip"),
    dict(say="Die Ausrüster Lam Research, Applied Materials und KLA verloren je fast sechs Prozent.",
         show="Lam Research −5,8 % · Applied Materials −5,6 % · KLA −5,9 %",
         vis=dict(tickers=CHIPS), pose="thumb_down"),
    dict(say="Dazu senkte die Ratingagentur S&P die Kreditnote von Nvidia. Und China droht mit Gegenmassnahmen.",
         show="S&P: Nvidia von AA auf AA−, Ausblick negativ",
         vis=dict(logo="Nvidia", head="NVIDIA: NOTE GESENKT", sub="S&P · VON AA AUF AA−", style="red"), pose="magnifier"),
    dict(say="Auch Anthropic verlor mehr als sieben Prozent, am zweiten Tag im Nasdaq 100.",
         show="Anthropic: mehr als −7 %, −11 % in zwei Tagen",
         vis=dict(logo="Anthropic", head="ANTHROPIC: ÜBER 7 % MINUS", sub="−11 % in zwei Tagen", style="red"), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="city", img="office workers", lines=[
    dict(say="Stopp, Bär! Es gab auch Gewinner. Xerox sprang um siebzehn Prozent!",
         show="Xerox +17 %",
         vis=dict(tickers=GEWINNER[:1]), pose="thumb_up"),
    dict(say="Firmen drucken aus Angst vor KI-Hackern wieder wichtige Unterlagen aus. Papier ist das neue Passwort!",
         vis=dict(logo="Xerox", head="ZURÜCK ZUM PAPIER", sub="Angst vor KI-Hackern", style="green"), pose="paper"),
    dict(say="Gilead gewann drei Komma sieben Prozent. Die USA haben seine neue Krebstherapie zugelassen.",
         show="Gilead +3,7 % · FDA-Zulassung für Zelltherapie",
         vis=dict(tickers=GEWINNER[:2]), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="coins", img="oil refinery", particles="coins", lines=[
    dict(say="Öl wurde deutlich teurer. Brent stieg um gut drei Prozent auf über dreiundneunzig Dollar, wegen Angriffen auf Tanker bei Hormus.",
         show="Brent +3,2 % auf 93,44 $ · fünfter Anstieg in Folge",
         vis=dict(icon="oil", head="BRENT: 93,44 $", sub="Angriffe auf Tanker bei Hormus", arrow="up", style="red"), pose="barrel"),
    dict(say="Die Rendite der zehnjährigen US-Anleihen lag bei fünf Komma null zwei Prozent, Gold bei rund dreitausendsechshundert Dollar.",
         show="US-Anleihen 10 J.: 5,02 % · Gold ≈ 3'600 $",
         vis=dict(icon="percent", head="US-ZINS: 5,02 %", sub="10 JAHRE · GOLD RUND 3'600 $", style="gold"), pose="goldbar"),
  ]),
  dict(speaker="bulle", bg="coins", img="gold bars", particles="coins", lines=[
    dict(say="Und Bitcoin erholt sich! Heute früh rund siebenundvierzigtausendfünfhundert Dollar, nach etwa fünfundvierzigtausend am Montag.",
         show="Bitcoin ≈ 47'500 $ (Mittwoch 02:01)",
         vis=dict(icon="bitcoin", head="BITCOIN ≈ 47'500 $", sub="Mittwoch früh · Montag etwa 45'000 $", arrow="up", style="green"), pose="coin"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="In Frankfurt läuft die Weihnachtsrally weiter: DAX plus null Komma fünf neun Prozent.",
         show="DAX: +0,59 % auf 25'939,93",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Gefragt waren die Verlierer des Jahres, die Autos. Mercedes plus zwei Komma sechs, BMW plus zwei Komma zwei Prozent.",
         show="Mercedes +2,6 % · BMW +2,2 % · Volkswagen +1,8 %",
         vis=dict(tickers=DAX[:6])),
    dict(say="Nur die Technik bremste: Infineon und SAP im Minus.",
         show="Infineon −2,3 % · SAP −1,4 %",
         vis=dict(tickers=DAX), pose="open"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="In Zürich stieg der SMI um null Komma sieben acht Prozent. Vierter Gewinntag in Folge!",
         show="SMI: +0,78 % auf 14'931,54",
         vis=dict(tickers=SMI[:1]), pose="thumb_up"),
    dict(say="Amrize gewann dreieinhalb Prozent, weil der aktivistische Investor Paul Singer eingestiegen ist. Novartis plus eins Komma neun.",
         show="Amrize +3,5 % · Novartis +1,9 % · Sandoz +1,9 %",
         vis=dict(tickers=SMI[:6])),
  ]),
  dict(speaker="baer", bg="alps", img="matterhorn", lines=[
    dict(say="Aber BKW brach um elf Prozent ein. Der Energiekonzern senkte seine Gewinnprognose deutlich.",
         show="BKW −11,1 % · EBIT-Prognose gesenkt",
         vis=dict(tickers=SMI), pose="chart_down"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, dpa-AFX Analyser 22.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Die DZ Bank bleibt bei Oracle auf Kaufen. Fairer Wert neu zweihundertvierunddreissig Dollar.",
         show="DZ Bank: Oracle Kaufen, fairer Wert 234 $ (vorher 225 $)",
         vis=dict(logo="Oracle", head="ORACLE: KAUFEN", sub="DZ BANK · FAIRER WERT 234 $", style="green")),
    dict(say="Auch Munich Re sieht die DZ Bank bei Kaufen, fairer Wert sechshundertvierzig Euro.",
         show="DZ Bank: Munich Re Kaufen, fairer Wert 640 €",
         vis=dict(icon="chart_up", head="MUNICH RE: KAUFEN", sub="DZ BANK · FAIRER WERT 640 €", style="green")),
    dict(say="Und Jefferies bleibt trotz Kursrutsch bei Anthropic auf Kaufen, Ziel hundertfünfundsechzig Dollar.",
         show="Jefferies: Anthropic Buy, Ziel 165 $",
         vis=dict(logo="Anthropic", head="ANTHROPIC: KAUFEN", sub="JEFFERIES · ZIEL 165 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="microchip macro", lines=[
    dict(say="Jetzt meine! Die DZ Bank stuft Carl Zeiss Meditec auf Verkaufen ab. Fairer Wert siebenundzwanzig Euro, vorher sechsunddreissig.",
         show="DZ Bank: Carl Zeiss Meditec Verkaufen, fairer Wert 27 € (vorher 36 €)",
         vis=dict(icon="chart_down", head="ZEISS MEDITEC: VERKAUFEN", sub="DZ BANK · FAIRER WERT 27 €", style="red")),
    dict(say="Und JPMorgan sagt bei Tesla Neutral. Ziel dreihundertfünfundachtzig Dollar.",
         show="JPMorgan: Tesla Neutral, Ziel 385 $ (vorher 380 $)",
         vis=dict(logo="Tesla", head="TESLA: NEUTRAL", sub="JPMORGAN · ZIEL 385 $", style="navy")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="business people office", lines=[
    dict(say="Und was heisst das für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Der DAX könnte weiter Rückenwind haben. Laut IG spricht die Statistik zum Jahresende für ihn.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Bleibt die Lage bei Hormus angespannt, könnten auch Öl-Aktien im Fokus stehen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="treasury building washington", lines=[
    dict(say="Die Risiken: Wenn China auf das Gesetz antwortet, könnten Chip-Aktien weiter unter Druck geraten.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und um vierzehn Uhr dreissig kommt die US-Inflation nach PCE. Fällt sie hoch aus, könnte das Tech-Aktien belasten.",
         show="Heute 14:30: US-PCE-Preisindex",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="calendar"),
    dict(say="Heute früh: Nikkei leicht im Minus, die US-Futures leicht im Plus.",
         show="Nikkei −0,46 % · S&P-Future +0,2 % · Nasdaq-Future +0,4 %",
         vis=dict(icon="globe", head="HEUTE FRÜH: GEMISCHT", sub="NIKKEI −0,5 % · S&P-FUTURE +0,2 %", style="navy"), pose="open"),
    dict(say="Morgen, an Heiligabend, sind Zürich und Frankfurt zu. New York schliesst um neunzehn Uhr.",
         show="Do 24.12.: Zürich und Frankfurt geschlossen, New York bis 19:00",
         vis=dict(icon="calendar", head="HEILIGABEND: BÖRSE ZU", sub="Zürich + Frankfurt · New York bis 19 Uhr"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Ich drucke meinen Wunschzettel dieses Jahr auf Papier!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Chips gibt es bei mir nur noch aus Kartoffeln! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Chips nur noch aus Kartoffeln! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
