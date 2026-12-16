# Börsencockpit – Handelstag Dienstag, 15. Dezember 2026 (Ausblick auf Mittwoch, 16. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "15.12.2026"
HOOK = dict(top="DIENSTAG, 15. DEZEMBER 2026", title=["DOW: JAHRESPLUS WEG", "ORACLE +10 %"],
            sub="Das war am Dienstag an der Börse los")

US = [("S&P 500", -1.30), ("NASDAQ", -0.87), ("DOW JONES", -1.62)]
KI = [("Nasdaq", -0.87, "kein-logo"), ("Oracle", 9.9), ("Cloudflare", 10.3), ("Tesla", 1.0),
      ("AMD", 1.78), ("Broadcom", 0.53), ("Nvidia", -3.59)]
SMI = [("SMI", -0.55, "kein-logo"), ("SGS", 1.2, "kein-logo"), ("Amrize", 0.7, "kein-logo"),
       ("Holcim", -4.63, "kein-logo"), ("Logitech", -4.29), ("Partners Group", -4.23, "kein-logo"),
       ("Richemont", -2.81, "kein-logo"), ("Sika", -2.43, "kein-logo")]
DAX = [("DAX", -0.85, "kein-logo"), ("Rheinmetall", 4.11, "kein-logo"), ("BMW", 1.93, "si:bmw"), ("Bayer", 0.97),
       ("Heidelberg Materials", -7.12, "kein-logo"), ("Zalando", -3.95), ("Deutsche Bank", -3.46), ("adidas", -3.12)]
FOKUS_UP = ["CLOUD & ORACLE", "CLOUDFLARE"]
FOKUS_DOWN = ["CHIPS", "BAUSTOFFE"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Guten Morgen! Der Dow Jones hat sein ganzes Jahresplus verloren."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Dienstag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der S&P 500 fiel um eins Komma drei Prozent.", show="S&P 500: −1,30 % auf 6'893,46",
         vis=dict(tickers=US[:1]), pose="thumb_down"),
    dict(say="Der Nasdaq verlor null Komma neun Prozent.", show="Nasdaq: −0,87 % auf 23'106,43",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones fiel um siebenhundertsechsundachtzig Punkte, minus eins Komma sechs Prozent.",
         show="Dow Jones: −786 Punkte, −1,62 % auf 47'713,51",
         vis=dict(tickers=US)),
    dict(say="Damit ist der Dow für das Jahr zweitausendsechsundzwanzig wieder im Minus.",
         vis=dict(icon="chart_down", head="JAHRESPLUS WEG", sub="Dow Jones 2026 im Minus", style="red"), pose="chart_down"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Der Grund: Die Preise der Produzenten steigen zu schnell.",
         vis=dict(icon="warning", head="INFLATION", sub="US-Erzeugerpreise November", style="red"), pose="magnifier"),
    dict(say="Ohne Energie und Lebensmittel stiegen sie um null Komma vier Prozent. Erwartet waren nur null Komma zwei.",
         show="Kern-Erzeugerpreise: +0,4 % (erwartet +0,2 %)",
         vis=dict(icon="chart_up", head="KERN-PPI +0,4 %", sub="ERWARTET: +0,2 %", style="red"), pose="paper"),
    dict(say="Jetzt wetten viele Anleger auf eine Zinserhöhung im Januar.",
         vis=dict(icon="bank", head="ZINSERHÖHUNG?", sub="Wetten auf Januar steigen", style="navy")),
  ]),
  dict(speaker="bulle", bg="chip", img="data center server room", particles="bits", lines=[
    dict(say="Stopp, Bär! Es gab auch Gewinner. Oracle sprang um fast zehn Prozent.",
         show="Oracle: +9,9 % auf 108,32 $",
         vis=dict(tickers=KI[:2]), pose="thumb_up"),
    dict(say="Der Grund: starke Zahlen. Das Cloud-Geschäft wuchs um achtzig Prozent.",
         show="Oracle: Cloud-Umsatz +80 %, Umsatz 22,1 Mrd. $",
         vis=dict(tickers=KI[:2]), pose="paper"),
    dict(say="Cloudflare stieg sogar um zehn Prozent, wegen eines KI-Deals über acht Komma sechs Milliarden Dollar.",
         show="Cloudflare +10,3 %: KI-Partnerschaft über 8,6 Mrd. $",
         vis=dict(tickers=KI[:3]), pose="money"),
    dict(say="Tesla plus ein Prozent. Und auch AMD und Broadcom lagen im Plus.",
         show="Tesla +1,0 %, AMD +1,78 %, Broadcom +0,53 %",
         vis=dict(tickers=KI[:6])),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Aber nicht Nvidia! Minus dreieinhalb Prozent, auf hundertneunzehn Dollar.",
         show="Nvidia −3,59 % auf 119,18 $",
         vis=dict(tickers=KI), pose="chip"),
    dict(say="Die Sorgen: der Streit um Chip-Exporte nach China und mehr Konkurrenz bei der KI.",
         vis=dict(logo="Nvidia", head="NVIDIA", sub="Export-Streit & Konkurrenz", pct=-3.59), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="coins", img="oil refinery", lines=[
    dict(say="Öl fiel um gut zwei Prozent, unter sechsundsiebzig Dollar.",
         show="Öl (WTI): ≈ −2,2 % auf ≈ 75,85 $",
         vis=dict(icon="oil", head="ÖL −2 %", sub="WTI unter 76 $", style="red"), pose="barrel"),
    dict(say="Und Bitcoin rutschte zeitweise unter vierundvierzigtausend Dollar.",
         show="Bitcoin: Tagestief ≈ 43'650 $",
         vis=dict(icon="bitcoin", head="BITCOIN", sub="zeitweise unter 44'000 $", arrow="down", style="red"), pose="coin"),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="Auch in Zürich ging es runter. Der SMI fiel um null Komma fünf fünf Prozent.",
         show="SMI: −0,55 % auf 14'753,22",
         vis=dict(tickers=SMI[:1]), pose="thumb_down"),
    dict(say="Holcim verlor fast fünf Prozent. Logitech und Partners Group je mehr als vier Prozent.",
         show="Holcim −4,63 %, Logitech −4,29 %, Partners Group −4,23 %",
         vis=dict(tickers=SMI[:1] + SMI[3:6])),
    dict(say="Dazu Richemont und Sika. Richemont litt unter schwachen Daten aus China.",
         show="Richemont −2,81 %, Sika −2,43 %",
         vis=dict(tickers=SMI[:1] + SMI[3:])),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Aber SGS stieg nach einer Kaufempfehlung von Barclays. Und Amrize legte auch zu.",
         show="SGS +1,2 % (Barclays-Kaufempfehlung), Amrize +0,7 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX fiel um null Komma acht fünf Prozent. Der ZEW-Index enttäuschte.",
         show="DAX: −0,85 % auf ≈ 25'142 · ZEW: 24,0 (erwartet ≈ 31)",
         vis=dict(tickers=DAX[:1]), pose="thumb_down"),
    dict(say="Heidelberg Materials stürzte um sieben Prozent ab. Die Firma äusserte sich vorsichtig.",
         show="Heidelberg Materials −7,12 %: vorsichtige Aussagen vor Analysten",
         vis=dict(tickers=DAX[:1] + DAX[4:5]), pose="magnifier"),
    dict(say="Auch Zalando, Deutsche Bank und adidas verloren mehr als drei Prozent.",
         show="Zalando −3,95 %, Deutsche Bank −3,46 %, adidas −3,12 %",
         vis=dict(tickers=DAX[:1] + DAX[4:])),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Oben standen Rheinmetall mit plus vier Prozent, BMW und Bayer.",
         show="Rheinmetall +4,11 %, BMW +1,93 %, Bayer +0,97 %",
         vis=dict(tickers=DAX), pose="thumb_up"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle dpa-AFX 15.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Jefferies bleibt bei Oracle auf Kaufen, mit Ziel zweihundertfünfundzwanzig Dollar. Die Cloud habe Schwung.",
         show="Jefferies: Oracle Buy, Ziel 225 $",
         vis=dict(logo="Oracle", head="ORACLE: KAUFEN", sub="JEFFERIES · ZIEL 225 $", style="green")),
    dict(say="Die UBS bleibt bei ASML auf Kaufen, senkt aber das Ziel auf tausendachthundert Euro.",
         show="UBS: ASML Buy, Ziel 1800 € (vorher 2400 €)",
         vis=dict(logo="ASML", head="ASML: KAUFEN", sub="UBS · ZIEL 1800 €", style="green")),
    dict(say="Und Barclays stuft Nordex auf Übergewichten hoch. Ziel achtundvierzig Euro.",
         show="Barclays: Nordex Overweight (vorher Equal Weight), Ziel 48 €",
         vis=dict(icon="chart_up", head="NORDEX: ÜBERGEWICHTEN", sub="BARCLAYS · ZIEL 48 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="Jetzt meine! Barclays stuft ABB auf Untergewichten ab. Ziel neunundfünfzig Franken.",
         show="Barclays: ABB Underweight (vorher Equal Weight), Ziel 59 CHF",
         vis=dict(logo="ABB", head="ABB: UNTERGEWICHTEN", sub="BARCLAYS · ZIEL 59 CHF", style="red")),
    dict(say="Laut Barclays würde ABB unter einem Abschwung bei KI-Rechenzentren leiden.",
         vis=dict(logo="ABB", head="ABB: UNTERGEWICHTEN", sub="BARCLAYS · ZIEL 59 CHF", style="red")),
    dict(say="Und RBC stuft Puma auf Underperform ab, also schwächer als der Markt. Das Ziel sinkt auf sechzehn Euro.",
         show="RBC: Puma Underperform (vorher Sector Perform), Ziel 16 €",
         vis=dict(logo="Puma", head="PUMA: UNDERPERFORM", sub="RBC · ZIEL 16 €", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Oracle und die Cloud-Werte könnten im Fokus bleiben. Jefferies sieht mehr Schwung im Cloud-Geschäft.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und Cloudflare: Der grosse KI-Deal könnte weiter Thema sein.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="stock market screen", lines=[
    dict(say="Die Risiken: In Asien fallen heute früh die Chipwerte. Die Chips könnten unter Druck bleiben.",
         show="Asien heute früh: Chipwerte schwach, Kospi deutlich im Minus",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und die Baustoffe: Nach der Warnung von Heidelberg Materials könnten Holcim und Co. im Fokus bleiben.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Heute um vierzehn Uhr dreissig kommen die US-Einzelhandelsumsätze.",
         show="Heute: 14:30 US-Einzelhandelsumsätze November",
         vis=dict(icon="calendar", head="HEUTE: US-EINZELHANDEL", sub="14:30"), pose="calendar"),
    dict(say="Am Donnerstag entscheiden die EZB und die Bank of England. Am Abend kommen Zahlen von Micron. Freitag: die Bank of Japan.",
         show="Do 17.12.: EZB, Bank of England, Micron-Zahlen · Fr 18.12.: Bank of Japan",
         vis=dict(icon="calendar", head="DO: EZB, BOE, MICRON", sub="Fr: Bank of Japan"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Oracle zeigt, die Cloud lebt!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Aber die Inflation lebt auch! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Aber die Inflation lebt auch! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
