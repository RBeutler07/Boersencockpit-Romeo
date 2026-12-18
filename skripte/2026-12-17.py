# Börsencockpit – Handelstag Donnerstag, 17. Dezember 2026 (Ausblick auf Freitag, 18. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "17.12.2026"
HOOK = dict(top="DONNERSTAG, 17. DEZEMBER 2026", title=["TECH-COMEBACK", "NVIDIA +12 %"],
            sub="Das war am Donnerstag an der Börse los")

US = [("S&P 500", 3.19), ("NASDAQ", 4.14), ("DOW JONES", 2.21)]
CHIPS = [("Nasdaq 100", 4.39, "kein-logo"), ("Nvidia", 11.8), ("AMD", 11.6), ("CoreWeave", 9.4, "kein-logo"),
         ("Micron", 7.2)]
SMI = [("SMI", 0.17, "kein-logo"), ("Logitech", 3.3), ("ABB", 2.9), ("UBS", 2.9), ("Roche", 1.6, "kein-logo"),
       ("Nestlé", -2.1), ("Sandoz", -3.3, "kein-logo"), ("Galderma", -4.7, "kein-logo")]
DAX = [("DAX", 1.42, "kein-logo"), ("Infineon", 6.1, "kein-logo"), ("Siemens Energy", 5.7, "kein-logo"),
       ("Siemens", 3.7), ("Deutsche Bank", 3.6), ("Deutsche Börse", -1.9, "kein-logo")]
FOKUS_UP = ["KI & CHIPS", "ÖLWERTE"]
FOKUS_DOWN = ["MICRON", "LUXUS & SPORT"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Was für ein Comeback! Nvidia sprang um fast zwölf Prozent!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Donnerstag los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der S&P 500 stieg um drei Komma eins neun Prozent.", show="S&P 500: +3,19 % auf 7'196,60",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der Nasdaq hob ab: plus vier Komma eins vier Prozent.", show="Nasdaq: +4,14 % auf 24'420",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones gewann über tausend Punkte, plus zwei Komma zwei Prozent.",
         show="Dow Jones: +1'057 Punkte, +2,21 % auf 48'973,79",
         vis=dict(tickers=US)),
    dict(say="Damit liegt der Dow für dieses Jahr wieder knapp im Plus.",
         vis=dict(icon="chart_up", head="DOW 2026 WIEDER IM PLUS", style="green"), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Die Stars waren die KI-Aktien. Der Nasdaq 100 stieg um vier Komma vier Prozent.",
         show="Nasdaq 100: +4,39 %",
         vis=dict(tickers=CHIPS[:1]), pose="chip"),
    dict(say="Nvidia plus elf Komma acht Prozent, AMD plus elf Komma sechs.",
         show="Nvidia +11,8 % · AMD +11,6 %",
         vis=dict(tickers=CHIPS[:3]), pose="thumb_up"),
    dict(say="CoreWeave plus neun Komma vier, Micron plus sieben Komma zwei Prozent. Arm sogar fast dreizehn Prozent.",
         show="CoreWeave +9,4 % · Micron +7,2 % · Arm fast +13 %",
         vis=dict(tickers=CHIPS)),
    dict(say="Der Grund: Anthropic will laut Bloomberg Kredite über siebzehn Milliarden Dollar für Nvidia-Chips.",
         show="Anthropic: ≈ 17 Mrd. $ Kredite für Nvidia-Chips (Bloomberg)",
         vis=dict(logo="Nvidia", head="ANTHROPIC KAUFT CHIPS", sub="≈ 17 MRD. $ (BLOOMBERG)", pct=11.8), pose="money"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", lines=[
    dict(say="Moment, Bulle! Micron meldete am Abend knapp vierundsechzig Milliarden Dollar Umsatz. Besser als erwartet.",
         show="Micron Q1: Umsatz 63,61 Mrd. $ (erwartet 62,28) · Gewinn/Aktie 39,93 $ (erwartet 38,50)",
         vis=dict(logo="Micron", head="MICRON-ZAHLEN", sub="UMSATZ 63,6 MRD. $"), pose="paper"),
    dict(say="Trotzdem fiel die Aktie nachbörslich um viereinhalb Prozent.",
         show="Micron nachbörslich zeitweise −4,5 %",
         vis=dict(logo="Micron", head="MICRON NACHBÖRSLICH", pct=-4.5), pose="thumb_down"),
  ]),
  dict(speaker="baer", bg="fed", img="european central bank frankfurt", lines=[
    dict(say="Und die EZB hob den Leitzins zum dritten Mal in diesem Jahr an, auf zwei Komma sieben fünf Prozent.",
         show="EZB: Einlagenzins 2,50 % → 2,75 %",
         vis=dict(icon="bank", head="EZB: 2,75 %", sub="dritte Zinserhöhung 2026", arrow="up", style="red"), pose="megaphone"),
    dict(say="Für nächstes Jahr erwartet sie jetzt drei Komma eins Prozent Inflation.",
         show="EZB-Inflationsprognose 2027: 3,1 % (vorher 2,5 %)",
         vis=dict(icon="warning", head="INFLATION 2027: 3,1 %", sub="vorher 2,5 %", style="red")),
  ]),
  dict(speaker="baer", bg="coins", img="oil tanker", lines=[
    dict(say="Öl wurde wieder teurer. Brent kostete am Abend rund neunundachtzig Dollar, plus dreieinhalb Prozent.",
         show="Brent ≈ 89,4 $ (≈ +3,7 %) · WTI ≈ 81,5 $",
         vis=dict(icon="oil", head="ÖL +3,7 %", sub="Brent ≈ 89 $", arrow="up", style="gold"), pose="barrel"),
    dict(say="Der Grund: neue Angriffe auf Tanker in der Strasse von Hormus.",
         vis=dict(icon="warning", head="TANKER-ANGRIFFE", sub="Strasse von Hormus", style="red"), pose="magnifier"),
    dict(say="Bitcoin erholte sich um vier Prozent, auf rund fünfundvierzigtausendsiebenhundert Dollar.",
         show="Bitcoin ≈ 45'700 $ (≈ +4,1 %)",
         vis=dict(icon="bitcoin", head="BITCOIN +4 %", sub="≈ 45'700 $", arrow="up", style="green"), pose="coin"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="In Zürich endete die Verlustserie. Der SMI schaffte erst ganz am Schluss ein Plus von null Komma eins sieben Prozent.",
         show="SMI: +0,17 % auf 14'667,93",
         vis=dict(tickers=SMI[:1]), pose="thumb_up"),
    dict(say="Tech war gefragt: Logitech, ABB und UBS gewannen rund drei Prozent. Roche zog im Endspurt an.",
         show="Logitech +3,3 % · ABB +2,9 % · UBS +2,9 % · Roche +1,6 %",
         vis=dict(tickers=SMI[:5])),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="Aber Nestlé, Sandoz und Galderma fielen deutlich. Galderma minus vier Komma sieben Prozent.",
         show="Nestlé −2,1 % · Sandoz −3,3 % · Galderma −4,7 %",
         vis=dict(tickers=SMI), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX stieg um eins Komma vier zwei Prozent, zurück über fünfundzwanzigtausend Punkte.",
         show="DAX: +1,42 % auf 25'175,51",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Infineon und Siemens Energy gewannen fast sechs Prozent. Siemens und Deutsche Bank rund dreieinhalb.",
         show="Infineon +6,1 % · Siemens Energy +5,7 % · Siemens +3,7 % · Deutsche Bank +3,6 %",
         vis=dict(tickers=DAX[:5]), pose="chip"),
  ]),
  dict(speaker="baer", bg="city", img="frankfurt skyline", lines=[
    dict(say="Die Deutsche Börse fiel um knapp zwei Prozent, wegen eines Rechtsstreits um Iran-Gelder.",
         show="Deutsche Börse −1,9 % · Clearstream: ≥ 1,98 Mrd. $ auf US-Treuhandkonto",
         vis=dict(tickers=DAX), pose="gavel"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle dpa-AFX Analyser 17.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Die UBS bleibt bei Siemens auf Kaufen, senkt das Ziel aber leicht auf dreihundertfünfundzwanzig Euro.",
         show="UBS: Siemens Buy, Ziel 325 € (vorher 330 €)",
         vis=dict(logo="Siemens", head="SIEMENS: KAUFEN", sub="UBS · ZIEL 325 €", style="green")),
    dict(say="RBC bleibt bei BASF auf Outperform, also besser als der Markt. Ziel zweiundsechzig Euro.",
         show="RBC: BASF Outperform, Ziel 62 €",
         vis=dict(icon="chart_up", head="BASF: OUTPERFORM", sub="RBC · ZIEL 62 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="Jetzt meine! Bernstein stuft LVMH auf Market-Perform ab, also neutral. Ziel dreihundertneunzig Euro.",
         show="Bernstein: LVMH Market-Perform (vorher Outperform), Ziel 390 € (vorher 480 €)",
         vis=dict(icon="chart_down", head="LVMH: MARKET-PERFORM", sub="BERNSTEIN · ZIEL 390 €", style="navy")),
    dict(say="Auch Hermès stuft Bernstein ab, Ziel tausendzweihundertfünfunddreissig Euro. Die Mittelschicht stehe unter Druck.",
         show="Bernstein: Hermès Market-Perform (vorher Outperform), Ziel 1235 € (vorher 1325 €)",
         vis=dict(logo="Hermès", head="HERMÈS: MARKET-PERFORM", sub="BERNSTEIN · ZIEL 1235 €", style="navy")),
    dict(say="Und MPCM stuft Aumovio auf Verkaufen ab. Ziel nur noch zweiundzwanzig Euro.",
         show="MPCM: Aumovio Sell (vorher Hold), Ziel 22 € (vorher 36 €)",
         vis=dict(icon="chart_down", head="AUMOVIO: VERKAUFEN", sub="MPCM · ZIEL 22 €", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="tokyo stock exchange", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="KI und Chips könnten im Fokus bleiben. In Tokio steigt der Nikkei heute früh um eins Komma sieben Prozent, über sechzigtausend Punkte.",
         show="Nikkei 225 Fr-Morgen: ≈ +1,7 % auf ≈ 60'800",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und Ölwerte, falls die Angriffe am Golf weitergehen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="stock market screen", lines=[
    dict(say="Die Risiken: Micron fiel nachbörslich. Das könnte die Chip-Rally bremsen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und Luxus und Sport: Bernstein stuft die Luxus-Riesen ab, und Nike meldete elf Prozent weniger Umsatz.",
         show="Nike Q2: Umsatz −11 % auf 11,02 Mrd. $",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Heute früh entscheidet die Bank of Japan. Erwartet wird eine Zinserhöhung auf eins Komma fünf Prozent.",
         show="Heute: Bank of Japan – erwartet +0,25 Pp. auf 1,50 %",
         vis=dict(icon="calendar", head="HEUTE: BANK OF JAPAN", sub="erwartet: 1,50 %"), pose="calendar"),
    dict(say="Und an den Terminbörsen ist grosser Verfall. Das kann für Schwankungen sorgen.",
         show="Heute: grosser Verfall an den Terminbörsen",
         vis=dict(icon="calendar", head="GROSSER VERFALL", sub="Freitag, 18. Dezember"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Die Tech-Party ist zurück!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Partys enden mit Kopfweh! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Partys enden mit Kopfweh! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
