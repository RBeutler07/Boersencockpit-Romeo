# Börsencockpit – Handelstag Montag, 14. Dezember 2026 (Ausblick auf Dienstag, 15. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "14.12.2026"
HOOK = dict(top="MONTAG, 14. DEZEMBER 2026", title=["CHIPS −3 %", "S&P IN KORREKTUR"],
            sub="Das war am Montag an der Börse los")

US = [("S&P 500", -1.15), ("NASDAQ", -1.18), ("DOW JONES", -1.01)]
CHIPS = [("Chip-Index", -3.07, "kein-logo"), ("Nvidia", -3.1), ("Intel", -5.1), ("AMD", -2.8),
         ("Micron", -2.26), ("Broadcom", -0.76)]
DAX = [("DAX", 0.17, "kein-logo"), ("Bayer", 4.84), ("Volkswagen", 3.14), ("BMW", 2.68, "si:bmw"),
       ("Commerzbank", 2.52), ("MTU", -4.16, "kein-logo"), ("Heidelberg Materials", -2.93), ("Zalando", -2.23)]
SMI = [("SMI", -0.23, "kein-logo"), ("Sika", 3.1), ("Zurich", 1.0), ("Geberit", 1.0),
       ("Novartis", -1.6), ("Roche", -1.4), ("Holcim", -1.6), ("Kühne+Nagel", -3.5)]
FOKUS_UP = ["ORACLE & CLOUD", "SIKA"]
FOKUS_DOWN = ["CHIPS", "US-BANKEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Guten Morgen! Die Chips stürzen ab, und der S&P 500 ist wieder in der Korrektur."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Montag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange trading floor", lines=[
    dict(say="Der S&P 500 fiel um eins Komma eins fünf Prozent.", show="S&P 500: −1,15 % auf 6'984,58",
         vis=dict(tickers=US[:1]), pose="thumb_down"),
    dict(say="Der Nasdaq verlor eins Komma eins acht Prozent.", show="Nasdaq: −1,18 %",
         vis=dict(tickers=US[:2])),
    dict(say="Und der Dow Jones fiel um vierhundertvierundneunzig Punkte, minus eins Komma null eins Prozent.",
         show="Dow Jones: −494 Punkte, −1,01 %",
         vis=dict(tickers=US)),
    dict(say="Der S&P 500 liegt jetzt zehn Komma sieben Prozent unter seinem Rekord. Das ist eine Korrektur.",
         show="S&P 500: 10,7 % unter dem Rekord vom 6. Oktober",
         vis=dict(icon="chart_down", head="KORREKTUR", sub="S&P 500 · −10,7 % vom Rekord", style="red"), pose="chart_down"),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange trading floor", lines=[
    dict(say="Moment, Bär! Am Morgen ging es noch hoch.",
         vis=dict(icon="rocket", head="FRÜH NOCH IM PLUS", style="green")),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange trading floor", lines=[
    dict(say="Ja, Bulle. Und dann ist die Rakete umgekippt.", pose="open"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Am härtesten traf es die Chips. Der Chip-Index fiel um drei Prozent.",
         show="Philadelphia-Chip-Index: −3,07 %",
         vis=dict(tickers=CHIPS[:1]), pose="chip"),
    dict(say="Nvidia minus drei Komma eins Prozent. Das ist der tiefste Stand seit neunzehn Monaten.",
         show="Nvidia −3,1 % auf 123,60 $ · Börsenwert unter 3 Billionen $",
         vis=dict(tickers=CHIPS[:2])),
    dict(say="Intel fiel um fünf Prozent, AMD und Micron je mehr als zwei Prozent. Broadcom hielt sich besser.",
         show="Intel −5,1 %, AMD −2,8 %, Micron −2,26 %, Broadcom −0,76 %",
         vis=dict(tickers=CHIPS)),
    dict(say="Der Grund: Sorgen um die KI-Investitionen. Und Senatoren wollen Nvidias Exportlizenzen für China kippen.",
         show="Grund: Sorge um KI-Investitionen · Streit um Nvidia-Exportlizenzen",
         vis=dict(icon="warning", head="EXPORT-STREIT", sub="Senatoren gegen Nvidia-Lizenzen", style="red"), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="Auch die Banken fielen. JPMorgan verlor zwei Komma neun Prozent.",
         show="JPMorgan −2,9 % · Bank of America und Wells Fargo je rund −2 %",
         vis=dict(logo="JPMorgan", head="JPMORGAN", pct=-2.9), pose="thumb_down"),
    dict(say="Anleger fürchten, dass hohe Zinsen die Wirtschaft bremsen. Dazu kommen Sorgen um Cyberangriffe.",
         vis=dict(icon="lock_broken", head="ZINSEN & CYBER-ANGST", sub="Banken unter Druck", style="red")),
  ]),
  dict(speaker="bulle", bg="chip", img="data center server room", particles="bits", lines=[
    dict(say="Jetzt meine gute Nachricht! Oracle hat nach Börsenschluss starke Zahlen gezeigt.",
         vis=dict(logo="Oracle", head="ORACLE", sub="Zahlen über den Erwartungen", arrow="up", style="green"), pose="paper"),
    dict(say="Der Umsatz stieg um achtunddreissig Prozent, auf zweiundzwanzig Komma eins Milliarden Dollar.",
         show="Oracle: Umsatz +38 % auf 22,1 Mrd. $",
         vis=dict(icon="moneybag", head="UMSATZ +38 %", sub="22,1 Mrd. $", style="green"), pose="money"),
    dict(say="Das Cloud-Geschäft wuchs sogar um achtzig Prozent. Die Aktie stieg nachbörslich leicht.",
         show="Cloud-Umsatz +80 % auf 14,3 Mrd. $ · Aktie nachbörslich im Plus",
         vis=dict(icon="chart_up", head="CLOUD +80 %", sub="14,3 Mrd. $", style="green"), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="coins", img="bitcoin coins", particles="coins", lines=[
    dict(say="Bitcoin rutschte unter siebenundvierzigtausend Dollar.",
         show="Bitcoin: unter 47'000 $",
         vis=dict(icon="bitcoin", head="BITCOIN", sub="unter 47'000 $", arrow="down", style="red"), pose="coin"),
    dict(say="Und Gold verlor knapp zwei Prozent, auf rund dreitausendsechshundertsechzig Dollar.",
         show="Gold: −1,8 % auf ≈ 3'660 $",
         vis=dict(icon="gold", head="GOLD −1,8 %", sub="≈ 3'660 $", style="gold"), pose="goldbar"),
  ]),
  dict(speaker="bulle", bg="alps", img="frankfurt skyline", lines=[
    dict(say="In Frankfurt sah es besser aus. Der DAX stieg um null Komma eins sieben Prozent.",
         show="DAX: +0,17 % auf 25'358,32",
         vis=dict(tickers=[("DAX", 0.17, "kein-logo")]), pose="thumb_up"),
    dict(say="Bayer sprang fast fünf Prozent. Konkurrent Bristol Myers enttäuschte mit einem Schlaganfall-Mittel.",
         show="Bayer +4,84 %: Rivale Bristol Myers Squibb enttäuscht mit Schlaganfall-Medikament",
         vis=dict(tickers=DAX[:2]), pose="magnifier"),
    dict(say="Dazu Volkswagen plus drei Prozent, BMW plus zwei Komma sieben, und die Commerzbank.",
         show="VW +3,14 %, BMW +2,68 %, Commerzbank +2,52 %",
         vis=dict(tickers=DAX[:5])),
  ]),
  dict(speaker="baer", bg="alps", img="frankfurt skyline", lines=[
    dict(say="Hinten lagen MTU, Heidelberg Materials und Zalando.",
         show="MTU −4,16 %, Heidelberg Materials −2,93 %, Zalando −2,23 %",
         vis=dict(tickers=DAX), pose="thumb_down"),
    dict(say="Der SMI fiel um null Komma zwei drei Prozent. Novartis und Roche bremsten.",
         show="SMI: −0,23 % auf 14'834,26 · Novartis −1,6 %, Roche −1,4 %",
         vis=dict(tickers=[SMI[0], SMI[4], SMI[5]])),
    dict(say="Kühne plus Nagel sogar minus dreieinhalb Prozent.",
         show="Holcim −1,6 %, Kühne+Nagel −3,5 %",
         vis=dict(tickers=[SMI[0], SMI[4], SMI[5], SMI[6], SMI[7]])),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Aber Sika stieg um drei Prozent, auf ein Jahreshoch! Zurich und Geberit legten je ein Prozent zu.",
         show="Sika +3,1 % (Jahreshoch), Zurich +1,0 %, Geberit +1,0 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 14.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Die Bank of America stuft Marvell auf Kaufen hoch. Kursziel zweihundert Dollar.",
         show="BofA: Marvell Buy (vorher Neutral), Ziel 200 $",
         vis=dict(logo="Marvell", head="MARVELL: KAUFEN", sub="BOFA · ZIEL 200 $", style="green")),
    dict(say="Die UBS stuft die Zurich auf Kaufen hoch. Ziel siebenhundertfünfzig Franken.",
         show="UBS: Zurich Buy (vorher Neutral), Ziel 750 CHF",
         vis=dict(icon="shield", head="ZURICH: KAUFEN", sub="UBS · ZIEL 750 CHF", style="green")),
    dict(say="Die Deutsche Bank stuft Nestlé auf Kaufen hoch, mit Ziel dreiundneunzig Franken.",
         show="Deutsche Bank: Nestlé Buy (vorher Hold), Ziel 93 CHF",
         vis=dict(icon="chart_up", head="NESTLÉ: KAUFEN", sub="DEUTSCHE BANK · ZIEL 93 CHF", style="green")),
    dict(say="Und Sika ebenfalls auf Kaufen. Ziel zweihunderteinunddreissig Franken.",
         show="Deutsche Bank: Sika Buy (vorher Hold), Ziel 231 CHF",
         vis=dict(icon="factory", head="SIKA: KAUFEN", sub="DEUTSCHE BANK · ZIEL 231 CHF", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="cement plant", lines=[
    dict(say="Dafür stuft die Deutsche Bank Amrize ab, auf Halten. Ziel vierzig Franken. Der US-Markt sei gemischt.",
         show="Deutsche Bank: Amrize Hold (vorher Buy), Ziel 40 CHF",
         vis=dict(icon="factory", head="AMRIZE: HALTEN", sub="DEUTSCHE BANK · ZIEL 40 CHF", style="navy")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Oracle und die Cloud-Werte könnten im Fokus stehen. Die starken Zahlen könnten der KI-Stimmung helfen.",
         show="Oracle: Cloud +80 %, Gewinn über den Erwartungen",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und Sika: Die Deutsche Bank zählt sie zu ihren Top-Werten bei den Baustoffen.",
         show="Deutsche Bank: Sika und Holcim Top-Picks Baustoffe",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="stock market screen", lines=[
    dict(say="Die Risiken: Chips könnten unter Druck bleiben, solange der Streit um die Nvidia-Exporte läuft.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und die US-Banken: Acht der grössten Banken stecken schon im Bärenmarkt. Mein Revier!",
         show="Acht der grössten US-Banken im Bärenmarkt (über 20 % unter dem Hoch)",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Heute um elf Uhr der ZEW-Index, um vierzehn Uhr dreissig die US-Erzeugerpreise.",
         show="Heute: 11:00 ZEW · 14:30 US-Erzeugerpreise (PPI)",
         vis=dict(icon="calendar", head="HEUTE: ZEW & US-PPI", sub="11:00 · 14:30"), pose="calendar"),
    dict(say="Am Donnerstag entscheiden die EZB und die Bank of England. Am Abend kommen Zahlen von Micron. Freitag: die Bank of Japan.",
         show="Do 17.12.: EZB, Bank of England, Micron-Zahlen · Fr 18.12.: Bank of Japan",
         vis=dict(icon="calendar", head="DO: EZB, BOE, MICRON", sub="Fr: Bank of Japan"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Nach jeder Korrektur kommt ein Comeback!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Erst mal Winterschlaf! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Erst mal Winterschlaf! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
