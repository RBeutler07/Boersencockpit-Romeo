# Börsencockpit – Handelstag Freitag, 18. Dezember 2026 (Ausblick auf Montag, 21. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "18.12.2026"
HOOK = dict(top="FREITAG, 18. DEZEMBER 2026", title=["HEXENSABBAT", "ALLES IM PLUS"],
            sub="Das war am Freitag an der Börse los")

US = [("S&P 500", 1.46), ("NASDAQ", 1.92), ("DOW JONES", 1.23)]
TECH = [("Nasdaq 100", 1.53, "kein-logo"), ("Anthropic", 12.8), ("Micron", -6.2), ("Nike", -6.7)]
SMI = [("SMI", 0.97, "kein-logo"), ("Logitech", 3.9), ("Partners Group", 2.5, "kein-logo"),
       ("Richemont", 1.9, "kein-logo"), ("Swiss Re", 1.6, "kein-logo"), ("Roche", 1.2, "kein-logo"),
       ("Nestlé", 0.7), ("UBS", 0.4)]
DAX = [("DAX", 1.15, "kein-logo"), ("Aixtron", 4.7, "kein-logo"), ("Infineon", 4.3, "kein-logo"),
       ("adidas", 3.1), ("Puma", 0.9), ("MTU", -8.8, "kein-logo")]
FOKUS_UP = ["ANTHROPIC", "SPORTARTIKEL"]
FOKUS_DOWN = ["SPEICHERCHIPS", "AUTOWERTE"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Hexensabbat an der Börse, und trotzdem alles grün!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Freitag los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der S&P 500 stieg um eins Komma vier sechs Prozent.", show="S&P 500: +1,46 % auf 7'301,33",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der Nasdaq legte eins Komma neun zwei Prozent zu.", show="Nasdaq Composite: +1,92 % auf 24'888,18",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones plus eins Komma zwei drei Prozent.", show="Dow Jones: +1,23 % auf 49'574,63",
         vis=dict(tickers=US)),
    dict(say="Der Nasdaq 100 schafft damit fast sechs Prozent Wochenplus. Der dritte Gewinntag in Folge!",
         show="Nasdaq 100: +5,8 % in der Woche",
         vis=dict(icon="chart_up", head="NASDAQ 100: +5,8 % IN DER WOCHE", style="green"), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="chip", img="data center servers", particles="bits", lines=[
    dict(say="Der Star war Anthropic. Die Aktie stieg um fast dreizehn Prozent, das fünfte Rekordhoch in Folge.",
         show="Anthropic ≈ +12,8 % · 5. Rekordhoch in Folge",
         vis=dict(logo="Anthropic", head="ANTHROPIC: REKORD", pct=12.8), pose="thumb_up"),
    dict(say="Am Montag kommt Anthropic in den Nasdaq 100. Dann müssen Indexfonds die Aktie kaufen.",
         show="Aufnahme in den Nasdaq 100 am Montag, 21.12.",
         vis=dict(tickers=TECH[:2]), pose="calendar"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", lines=[
    dict(say="Moment, Bulle! Micron fiel um gut sechs Prozent. Die Prognose reichte vielen nicht.",
         show="Micron ≈ −6,2 % · Prognose enttäuscht Optimisten",
         vis=dict(tickers=TECH[:3]), pose="thumb_down"),
    dict(say="Und Nike fiel um sechs Komma sieben Prozent, auf den tiefsten Stand seit zweitausenddreizehn.",
         show="Nike −6,7 % · tiefster Stand seit 2013",
         vis=dict(tickers=TECH), pose="thumb_down"),
    dict(say="Der Umsatz schrumpfte um elf Prozent. In China sogar um zweiunddreissig Prozent.",
         show="Nike Q2: Umsatz −11 % auf 11,02 Mrd. $ · China −32 %",
         vis=dict(logo="Nike", head="NIKE: UMSATZ −11 %", sub="CHINA −32 %", pct=-6.7), pose="paper"),
  ]),
  dict(speaker="baer", bg="fed", img="tokyo skyline", lines=[
    dict(say="Die Bank of Japan hob den Leitzins auf eins Komma fünf Prozent. So hoch wie seit neunzehnhundertfünfundneunzig nicht mehr.",
         show="Bank of Japan: 1,25 % → 1,50 % · höchster Stand seit 1995",
         vis=dict(icon="bank", head="JAPAN: 1,50 %", sub="höchster Zins seit 1995", arrow="up", style="red"), pose="megaphone"),
  ]),
  dict(speaker="baer", bg="coins", img="oil tanker", lines=[
    dict(say="Öl blieb teuer. Brent kostete rund neunzig Dollar, sechs Prozent mehr als vor einer Woche.",
         show="Brent 90,02 $ · Woche +6,2 %",
         vis=dict(icon="oil", head="BRENT ≈ 90 $", sub="Woche +6,2 %", arrow="up", style="gold"), pose="barrel"),
    dict(say="Bitcoin pendelt um die fünfundvierzigtausend Dollar, Fonds verlieren weiter Geld.",
         show="Bitcoin ≈ 45'000 $ · ETF-Abflüsse",
         vis=dict(icon="bitcoin", head="BITCOIN ≈ 45'000 $", sub="Abflüsse aus ETFs", style="navy"), pose="coin"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="In Zürich stieg der SMI um null Komma neun sieben Prozent. Alle zwanzig Titel im Plus!",
         show="SMI: +0,97 % auf 14'810,32 · alle 20 Titel im Plus",
         vis=dict(tickers=SMI[:1]), pose="thumb_up"),
    dict(say="Logitech gewann knapp vier Prozent, Partners Group zweieinhalb, Richemont knapp zwei.",
         show="Logitech +3,9 % · Partners Group +2,5 % · Richemont +1,9 %",
         vis=dict(tickers=SMI[:4])),
    dict(say="Dazu Swiss Re, Roche, Nestlé und UBS.",
         show="Swiss Re +1,6 % · Roche +1,2 % · Nestlé +0,7 % · UBS +0,4 %",
         vis=dict(tickers=SMI)),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX stieg um eins Komma eins fünf Prozent. Auch hier ein kleines Wochenplus.",
         show="DAX: +1,15 % auf 25'464,88 · Woche +0,6 %",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Chipwerte waren gefragt: Aixtron plus vier Komma sieben, Infineon plus vier Komma drei Prozent.",
         show="Aixtron +4,7 % · Infineon +4,3 %",
         vis=dict(tickers=DAX[:3]), pose="chip"),
    dict(say="Und adidas und Puma legten zu, trotz der schwachen Zahlen von Nike.",
         show="adidas +3,1 % · Puma +0,9 %",
         vis=dict(tickers=DAX[:5])),
  ]),
  dict(speaker="baer", bg="city", img="aircraft engine", lines=[
    dict(say="Aber MTU stürzte um acht Komma acht Prozent ab. Grund: das Interesse am Rivalen Melrose.",
         show="MTU −8,8 % · Interesse an Melrose Industries bestätigt",
         vis=dict(tickers=DAX), pose="thumb_down"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle dpa-AFX Analyser 18.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="JPMorgan bleibt bei Micron auf Overweight, also Kaufen. Ziel gesenkt auf tausendfünfundsiebzig Dollar.",
         show="JPMorgan: Micron Overweight, Ziel 1075 $ (vorher 1540 $)",
         vis=dict(logo="Micron", head="MICRON: OVERWEIGHT", sub="JPMORGAN · ZIEL 1075 $", style="green")),
    dict(say="MPCM stuft TKMS auf Kaufen hoch. Ziel hundertacht Euro.",
         show="MPCM: TKMS Buy (vorher Hold), Ziel 108 € (vorher 82 €)",
         vis=dict(icon="chart_up", head="TKMS: KAUFEN", sub="MPCM · ZIEL 108 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="car factory", lines=[
    dict(say="Jetzt meine! RBC bleibt bei Nike auf Sector Perform, also neutral. Ziel vierzig Dollar. Die Trendwende dauere.",
         show="RBC: Nike Sector Perform, Ziel 40 $",
         vis=dict(logo="Nike", head="NIKE: SECTOR PERFORM", sub="RBC · ZIEL 40 $", style="navy")),
    dict(say="JPMorgan stuft Stellantis auf Underweight ab, also Verkaufen. Ziel nur noch zwei Euro.",
         show="JPMorgan: Stellantis Underweight (vorher Neutral), Ziel 2 € (vorher 6 €)",
         vis=dict(logo="Stellantis", head="STELLANTIS: UNDERWEIGHT", sub="JPMORGAN · ZIEL 2 €", style="red")),
    dict(say="Und Bernstein bleibt bei Mercedes-Benz auf Underperform. Ziel dreissig Euro. Grund ist die Konkurrenz aus China.",
         show="Bernstein: Mercedes-Benz Underperform, Ziel 30 €",
         vis=dict(icon="chart_down", head="MERCEDES: UNDERPERFORM", sub="BERNSTEIN · ZIEL 30 €", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für Montag? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das für Montag?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR MONTAG?")),
    dict(say="Anthropic könnte im Fokus bleiben: Indexfonds müssen Milliarden investieren.",
         show="JPMorgan schätzt die Index-Käufe auf über 12 Mrd. $",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und Sportartikel: Laut Citigroup könnten adidas und Puma Platz in den Läden gewinnen, wenn Nike sein Sortiment kürzt.",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="calendar", lines=[
    dict(say="Die Risiken: Speicherchips. Laut CMC Markets garantieren gute Zahlen keine Kursgewinne mehr.",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und Autowerte, nach den Abstufungen und wegen der Konkurrenz aus China.",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Am Mittwoch kommen die PCE-Preisdaten, das Lieblings-Inflationsmass der Fed.",
         show="Mittwoch, 23.12.: US-PCE-Preisindex",
         vis=dict(icon="calendar", head="MITTWOCH: PCE-INFLATION", sub="23. Dezember"), pose="calendar"),
    dict(say="An Heiligabend ist Frankfurt zu, New York schliesst früher. Dünner Handel kann Schwankungen verstärken.",
         show="Do 24.12.: Frankfurt geschlossen, New York verkürzt",
         vis=dict(icon="calendar", head="HEILIGABEND: KURZER HANDEL", sub="Frankfurt zu · New York verkürzt"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Drei grüne Tage, so darf Weihnachten kommen!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Hoffentlich bringt das Christkind keine Rute! Das ist keine Anlageberatung. Bis Montag früh.",
         show="Und der Bär sagt: Hoffentlich keine Rute! Keine Anlageberatung. Bis Montag früh."),
  ]),
]
