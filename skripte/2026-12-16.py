# Börsencockpit – Handelstag Mittwoch, 16. Dezember 2026 (Ausblick auf Donnerstag, 17. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "16.12.2026"
HOOK = dict(top="MITTWOCH, 16. DEZEMBER 2026", title=["CHIPS FEUERN AN", "AMD +9 %"],
            sub="Das war am Mittwoch an der Börse los")

US = [("S&P 500", 1.17), ("NASDAQ", 1.48), ("DOW JONES", 0.43)]
CHIPS = [("Nasdaq 100", 2.04, "kein-logo"), ("AMD", 9.3), ("Micron", 7.87), ("Intel", 4.0), ("Broadcom", 3.0)]
SMI = [("SMI", -0.74, "kein-logo"), ("Swiss Re", 0.58, "kein-logo"), ("Zurich", 0.49, "kein-logo"),
       ("Nestlé", -1.54, "kein-logo"), ("Geberit", -1.93, "kein-logo"), ("Sandoz", -2.03, "kein-logo"),
       ("Galderma", -2.56, "kein-logo"), ("Richemont", -3.04, "kein-logo")]
DAX = [("DAX", -1.27, "kein-logo"), ("Infineon", 1.2, "kein-logo"), ("Beiersdorf", -2.4, "kein-logo"),
       ("Puma (MDax)", -3.6, "si:puma"), ("Rheinmetall", -5.2, "kein-logo")]
FOKUS_UP = ["CHIPS & MICRON", "VERSICHERER"]
FOKUS_DOWN = ["ZINSEN: EZB", "LUXUS & KONSUM"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Die Chips sind zurück. AMD sprang um mehr als neun Prozent!"),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Mittwoch los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der S&P 500 stieg um eins Komma eins sieben Prozent.", show="S&P 500: +1,17 % auf 6'974,08",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der Nasdaq legte eins Komma fünf Prozent zu.", show="Nasdaq: +1,48 % auf 23'448,50",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones gewann zweihundert Punkte, plus null Komma vier Prozent.",
         show="Dow Jones: +203 Punkte, +0,43 % auf 47'916,42",
         vis=dict(tickers=US)),
    dict(say="Zum ersten Mal seit dem dritten Dezember schlossen alle drei im Plus.",
         vis=dict(icon="chart_up", head="ALLE DREI IM PLUS", sub="erstmals seit 3. Dezember", style="green"), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Die Stars waren die Chips. Der Nasdaq 100 stieg um zwei Prozent.",
         show="Nasdaq 100: +2,04 %",
         vis=dict(tickers=CHIPS[:1]), pose="chip"),
    dict(say="AMD plus neun Komma drei Prozent. Micron fast acht Prozent.",
         show="AMD +9,3 % auf 454,45 $ · Micron +7,9 %",
         vis=dict(tickers=CHIPS[:3]), pose="thumb_up"),
    dict(say="Der Grund: Apple will bei Micron Speicherchips für rund acht Komma fünf Milliarden Dollar kaufen.",
         show="Micron & Apple: Speicher-Deal über ≈ 8,5 Mrd. $ (Werk in Virginia)",
         vis=dict(logo="Micron", head="MICRON × APPLE", sub="≈ 8,5 MRD. $ SPEICHER-DEAL", pct=7.87), pose="money"),
    dict(say="Dazu die Hoffnung, dass die USA wieder mehr Chips nach China liefern dürfen. Intel und Broadcom zogen mit.",
         show="Intel +4 %, Broadcom +3 %",
         vis=dict(tickers=CHIPS), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="chip", img="shopping mall", lines=[
    dict(say="Moment, Bulle! Die US-Kunden halten sich zurück. Die Einzelhandelsumsätze traten auf der Stelle.",
         show="US-Einzelhandel November: ±0,0 % (wie erwartet)",
         vis=dict(icon="calendar", head="US-EINZELHANDEL ±0 %", sub="NOVEMBER · WIE ERWARTET", style="navy"), pose="paper"),
    dict(say="Und die Sorge vor einer Zinserhöhung bleibt.",
         vis=dict(icon="bank", head="ZINSSORGEN", sub="Fed & EZB im Blick", style="red")),
  ]),
  dict(speaker="baer", bg="coins", img="oil tanker", lines=[
    dict(say="Öl wurde teurer, plus rund drei Prozent. Brent kostet etwa sechsundachtzig Dollar.",
         show="Brent ≈ 86 $ (≈ +3,5 %), WTI ≈ 78 $ (≈ +3 %)",
         vis=dict(icon="oil", head="ÖL +3 %", sub="Brent ≈ 86 $", arrow="up", style="gold"), pose="barrel"),
    dict(say="Der Grund: Angriffe auf Tanker im Golf und weniger Öl in den US-Lagern.",
         vis=dict(icon="warning", head="TANKER & LAGER", sub="US-Vorräte überraschend gesunken", style="red"), pose="magnifier"),
    dict(say="Und Bitcoin? Bleibt schwach, bei rund vierundvierzigtausend Dollar.",
         show="Bitcoin ≈ 44'000 $",
         vis=dict(icon="bitcoin", head="BITCOIN", sub="≈ 44'000 $", arrow="down", style="red"), pose="coin"),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="In Zürich ging es den fünften Tag in Folge runter. Der SMI fiel um null Komma sieben vier Prozent.",
         show="SMI: −0,74 % auf 14'643,61 (5. Verlusttag)",
         vis=dict(tickers=SMI[:1]), pose="thumb_down"),
    dict(say="Nestlé, Geberit und Sandoz lagen im Minus.",
         show="Nestlé −1,54 %, Geberit −1,93 %, Sandoz −2,03 %",
         vis=dict(tickers=SMI[:1] + SMI[3:6])),
    dict(say="Am stärksten traf es Richemont und Galderma. Die Anleger fürchten weniger Wachstum beim Konsum.",
         show="Richemont −3,04 %, Galderma −2,56 %",
         vis=dict(tickers=SMI[:1] + SMI[3:])),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Aber die Versicherer hielten dagegen: Swiss Re und Zurich im Plus, nach guten Analysten-Kommentaren.",
         show="Swiss Re +0,58 %, Zurich +0,49 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX fiel um eins Komma drei Prozent, unter fünfundzwanzigtausend Punkte.",
         show="DAX: −1,27 % auf 24'823,37",
         vis=dict(tickers=DAX[:1]), pose="thumb_down"),
    dict(say="Rheinmetall verlor über fünf Prozent. Die Aktie hat sich dieses Jahr halbiert.",
         show="Rheinmetall −5,2 % (2026 etwa halbiert)",
         vis=dict(tickers=DAX[:1] + DAX[4:]), pose="chart_down"),
    dict(say="Auch Beiersdorf und Puma gaben nach.",
         show="Beiersdorf −2,4 %, Puma −3,6 % (MDax)",
         vis=dict(tickers=DAX[:1] + DAX[2:])),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Lichtblick: Infineon stieg um eins Komma zwei Prozent, dank der Chip-Rally.",
         show="Infineon +1,2 %",
         vis=dict(tickers=DAX), pose="chip"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle dpa-AFX 16.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Barclays bleibt bei Givaudan auf Übergewichten und hebt das Ziel auf viertausendsiebenhundert Franken.",
         show="Barclays: Givaudan Overweight, Ziel 4700 CHF (vorher 4500)",
         vis=dict(icon="chart_up", head="GIVAUDAN: ÜBERGEWICHTEN", sub="BARCLAYS · ZIEL 4700 CHF", style="green")),
    dict(say="RBC bleibt bei Axa auf Outperform, also besser als der Markt. Ziel fünfundfünfzig Euro.",
         show="RBC: Axa Outperform, Ziel 55 € (vorher 52 €)",
         vis=dict(icon="chart_up", head="AXA: OUTPERFORM", sub="RBC · ZIEL 55 €", style="green")),
    dict(say="Und JPMorgan bleibt bei EssilorLuxottica auf Übergewichten, senkt das Ziel aber leicht auf zweihundertachtzig Euro.",
         show="JPMorgan: EssilorLuxottica Overweight, Ziel 280 € (vorher 285 €)",
         vis=dict(icon="chart_up", head="ESSILORLUXOTTICA: ÜBERGEWICHTEN", sub="JPMORGAN · ZIEL 280 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="Jetzt meine! Berenberg stuft Secunet auf Halten ab. Das Ziel von zweihundertsechzig Euro sei erreicht.",
         show="Berenberg: Secunet Hold (vorher Buy), Ziel 260 €",
         vis=dict(icon="chart_down", head="SECUNET: HALTEN", sub="BERENBERG · ZIEL 260 €", style="navy")),
    dict(say="Und Barclays bleibt bei Beiersdorf auf Untergewichten. Ziel siebenundsechzig Euro. Bei Eucerin sieht Barclays Risiken.",
         show="Barclays: Beiersdorf Underweight, Ziel 67 € (vorher 68 €)",
         vis=dict(icon="chart_down", head="BEIERSDORF: UNTERGEWICHTEN", sub="BARCLAYS · ZIEL 67 €", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Die Chips könnten im Fokus bleiben. Heute Abend legt Micron Zahlen vor. Die US-Futures lagen am Abend leicht im Plus.",
         show="US-Futures Mi-Abend: S&P 500 & Nasdaq 100 je ≈ +0,1 % · Micron-Zahlen nach US-Börsenschluss",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und die Versicherer: RBC sieht für die Branche weiter gute Trends.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="european central bank frankfurt", lines=[
    dict(say="Die Risiken: Heute entscheidet die EZB. Viele Beobachter erwarten eine Zinserhöhung. Das könnte auf die Aktien drücken.",
         show="EZB heute: Zinserhöhung um 0,25 Prozentpunkte erwartet",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und Luxus und Konsum: Nach Richemont und Galderma könnte die Branche unter Druck bleiben.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Um dreizehn Uhr die Bank of England, um vierzehn Uhr fünfzehn die EZB.",
         show="Heute: 13:00 Bank of England · 14:15 EZB",
         vis=dict(icon="calendar", head="HEUTE: BOE & EZB", sub="13:00 · 14:15"), pose="calendar"),
    dict(say="Nach dem US-Börsenschluss kommen die Zahlen von Micron. Und am Freitag entscheidet die Bank of Japan.",
         show="Heute nach US-Schluss: Micron-Zahlen · Fr 18.12.: Bank of Japan",
         vis=dict(icon="calendar", head="MICRON-ZAHLEN", sub="Fr: Bank of Japan"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Die Chips haben wieder Saft!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Mal sehen, was die EZB dazu sagt! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Mal sehen, was die EZB dazu sagt! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
