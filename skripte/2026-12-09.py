# Börsencockpit – Handelstag Mittwoch, 9. Dezember 2026 (Ausblick auf Donnerstag, 10. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "09.12.2026"
HOOK = dict(top="MITTWOCH, 9. DEZEMBER 2026", title=["FED ERHÖHT ZINS", "& MICRON +11 %"], sub="Das war am Mittwoch an der Börse los")

CHIPS = [("Halbleiter-Index", 3.29), ("Micron", 11.13), ("Nvidia", 2.28), ("SK Hynix", 4.73)]
MOVERS = [("S&P 500", 0.01), ("AeroVironment", 33.84), ("Chewy", 28.25), ("Petco", -24.26), ("Microsoft", -3.98)]
DAX = [("DAX", 0.84, "kein-logo"), ("MTU", 4.3, "kein-logo"), ("Airbus", 2.3), ("Rheinmetall", 2.4), ("Symrise", -1.83)]
SMI = [("SMI", 0.0, "kein-logo"), ("Sika", 1.58), ("Amrize", 1.56), ("UBS", 1.27), ("Nestlé", -0.8)]
FOKUS_UP = ["CHIP-AKTIEN", "RÜSTUNG"]
FOKUS_DOWN = ["SOFTWARE", "ZINSSENSIBLE WERTE"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Guten Morgen! Die Fed hat die Zinsen erhöht – und will noch mehr.",
         show="Guten Morgen! Die Fed hat die Zinsen erhöht – und will noch mehr."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Mittwoch los."),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Die US-Notenbank hebt den Leitzins um einen Viertelprozentpunkt an.",
         vis=dict(icon="bank", head="FED: +0,25", sub="Leitzins jetzt 4,00 bis 4,25 %", style="red"), pose="gavel"),
    dict(say="Neu liegt er bei vier bis vier Komma zwei fünf Prozent.", show="Leitzins: 4,00–4,25 %",
         vis=dict(icon="percent", head="4,00–4,25 %", sub="Leitzins der Fed", style="red")),
    dict(say="Und für zweitausendsiebenundzwanzig zeichnet die Fed zwei weitere Erhöhungen.",
         vis=dict(icon="chart_up", head="2027: ZWEI MEHR?", sub="Prognose der Fed", style="red")),
    dict(say="Fed-Chef Warsh sagt: Die Börse sei ihm dabei nicht so wichtig.",
         vis=dict(icon="megaphone", head="WARSH", sub="«Nicht stark auf die Börse fokussiert»", style="navy")),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der S&P 500 rutschte zeitweise um eins Komma vier Prozent ab.",
         vis=dict(icon="chart_down", head="ZEITWEISE −1,4 %", sub="S&P 500 nach der Fed", style="red"), pose="thumb_down"),
    dict(say="Am Ende: plus null Komma null eins Prozent. Fast genau unverändert.", show="S&P 500: +0,01 %",
         vis=dict(tickers=[("S&P 500", 0.01)])),
    dict(say="Der Nasdaq stieg um null Komma eins sechs Prozent.", show="Nasdaq: +0,16 %",
         vis=dict(tickers=[("S&P 500", 0.01), ("NASDAQ", 0.16)])),
    dict(say="Der Dow Jones schloss mit minus null Komma null eins Prozent.", show="Dow Jones: −0,01 %",
         vis=dict(tickers=[("S&P 500", 0.01), ("NASDAQ", 0.16), ("DOW JONES", -0.01)])),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Moment, Bär! Bei den Chips war richtig Party!",
         vis=dict(icon="party", head="MOMENT, BÄR!", style="green")),
    dict(say="Micron sprang um elf Prozent.", show="Micron: +11,13 %",
         vis=dict(logo="Micron", head="MICRON", pct=11.13, arrow="up"), pose="thumb_up"),
    dict(say="Der Grund: Eine Sperre für Aktienrückkäufe ist abgelaufen. Jetzt darf Micron für fünfunddreissig Milliarden Dollar eigene Aktien kaufen.",
         show="Rückkauf-Sperre abgelaufen: bis zu 35 Mrd. $ für eigene Aktien",
         vis=dict(icon="moneybag", head="35 MRD. $", sub="Aktienrückkauf frei", style="green"), pose="money"),
    dict(say="Der Halbleiter-Index legte drei Komma drei Prozent zu.", show="Halbleiter-Index: +3,29 %",
         vis=dict(tickers=CHIPS[:2])),
    dict(say="Nvidia plus zwei Komma drei, SK Hynix plus vier Komma sieben Prozent.",
         show="Nvidia +2,28 %, SK Hynix +4,73 %",
         vis=dict(tickers=CHIPS)),
  ]),
  dict(speaker="bulle", bg="city", img="shopping street", lines=[
    dict(say="Noch mehr Raketen: Der Drohnen-Hersteller AeroVironment schoss nach Zahlen um vierunddreissig Prozent hoch.",
         show="AeroVironment: +33,84 % nach starken Zahlen",
         vis=dict(tickers=MOVERS[:2])),
    dict(say="Chewy, der Online-Tierbedarf, plus achtundzwanzig Prozent. Der beste Tag seiner Geschichte.",
         show="Chewy: +28,25 % – bester Tag überhaupt",
         vis=dict(tickers=MOVERS[:3])),
  ]),
  dict(speaker="baer", bg="city", img="shopping street", lines=[
    dict(say="Und Petco? Minus vierundzwanzig Prozent nach einem gesenkten Ausblick. Tierisch unterschiedlich!",
         show="Petco: −24,26 % nach gesenktem Ausblick",
         vis=dict(tickers=MOVERS[:4]), pose="thumb_down"),
    dict(say="Microsoft verlor vier Prozent. Die EU stuft die Cloud Azure als Gatekeeper ein. Das heisst: strengere Regeln.",
         show="Microsoft −3,98 %: EU stuft Azure als Gatekeeper ein",
         vis=dict(tickers=MOVERS)),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Europa war vor der Fed gut gelaunt.", vis=dict(icon="flag_eu", head="EUROPA", sub="Vor der Fed", style="green")),
    dict(say="Der DAX stieg um null Komma acht vier Prozent und knackte zeitweise sechsundzwanzigtausend Punkte.",
         show="DAX: +0,84 % auf 25'975 – zeitweise über 26'000",
         vis=dict(tickers=DAX[:1])),
    dict(say="Luftfahrt und Rüstung vorne: MTU, Airbus und Rheinmetall. Symrise am Schluss.",
         show="MTU +4,3 %, Airbus +2,3 %, Rheinmetall +2,4 % – Symrise −1,8 %",
         vis=dict(tickers=DAX)),
    dict(say="Der SMI schloss praktisch unverändert. Sika, Amrize und UBS legten zu, Nestlé bremste.",
         show="SMI: ±0,00 % – Sika +1,58 %, Amrize +1,56 %, UBS +1,27 %, Nestlé −0,8 %",
         vis=dict(tickers=SMI)),
  ]),
  dict(speaker="baer", bg="coins", img="gold bars", particles="coins", lines=[
    dict(say="Gold legte leicht zu, auf rund dreitausendsiebenhundertachtzig Dollar.",
         show="Gold: +0,13 % auf rund 3'776 $",
         vis=dict(icon="gold", head="GOLD", pct=0.13, sub="≈ 3'776 $ pro Unze")),
    dict(say="Die Rendite der zehnjährigen US-Anleihen fiel auf vier Komma neun vier Prozent.",
         show="Rendite 10-jährige US-Anleihen: 4,94 %",
         vis=dict(icon="percent", head="4,94 %", style="gold", sub="Rendite 10-jährige US-Anleihen")),
    dict(say="Und Bitcoin? Nach der Fed rund fünfzigtausend Dollar.",
         show="Bitcoin nach der Fed: rund 50'000 $",
         vis=dict(icon="bitcoin", head="≈ 50'000 $", sub="nach dem Fed-Entscheid", style="gold")),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 9.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Barclays startet Sika mit Übergewichten. Kursziel zweihundertzwölf Franken.",
         show="Barclays: Sika Overweight, Ziel 212 CHF",
         vis=dict(head="SIKA: ÜBERGEWICHTEN", sub="BARCLAYS · ZIEL 212 CHF", style="green")),
    dict(say="Auch Holcim sieht Barclays bei Übergewichten, mit Ziel einundneunzig Franken.",
         show="Barclays: Holcim Overweight, Ziel 91 CHF",
         vis=dict(head="HOLCIM: ÜBERGEWICHTEN", sub="BARCLAYS · ZIEL 91 CHF", style="green")),
    dict(say="Die Deutsche Bank stuft BNP Paribas auf Kaufen hoch, Ziel hundertsiebzehn Euro.",
         show="Deutsche Bank: BNP Paribas Buy, Ziel 117 €",
         vis=dict(head="BNP PARIBAS: KAUFEN", sub="DEUTSCHE BANK · ZIEL 117 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="JPMorgan stuft California Resources von Übergewichten auf Untergewichten ab. Ziel fünfzig Dollar.",
         show="JPMorgan: California Resources Underweight, Ziel 50 $",
         vis=dict(head="CALIFORNIA RES.: UNTERGEWICHTEN", sub="JPMORGAN · ZIEL 50 $", style="red")),
    dict(say="Und Arete Research senkt Lyft auf Verkaufen, mit Kursziel sieben Dollar.",
         show="Arete Research: Lyft Sell, Ziel 7 $",
         vis=dict(logo="Lyft", head="LYFT: VERKAUFEN", sub="ARETE · ZIEL 7 $", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="federal reserve building", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Chip-Aktien könnten Rückenwind haben. Broadcom hat nach Börsenschluss starke Zahlen gemeldet und stieg nachbörslich um rund vier Prozent.",
         show="Chips: Broadcom nachbörslich rund +4 % nach starken Zahlen",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Auch Rüstung bleibt im Fokus. Rheinmetall war gestern wegen des Verteidigungshaushalts gefragt.",
         show="Rüstung im Fokus: Rheinmetall gefragt wegen Verteidigungshaushalt",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Die Risiken: Software könnte unter Druck bleiben. Adobe fiel nachbörslich um rund sechs Prozent, wegen eines schwachen Ausblicks.",
         show="Software: Adobe nachbörslich rund −6 % nach schwachem Ausblick",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Das und das Minus bei Microsoft könnten auch SAP einen schwierigen Start bescheren.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und wenn die Fed nächstes Jahr wirklich weiter erhöht, könnten zinssensible Werte leiden.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Heute um neun Uhr dreissig entscheidet die Schweizerische Nationalbank.",
         show="Heute 09:30: Zinsentscheid der SNB",
         vis=dict(icon="calendar", head="HEUTE 09:30", sub="Zinsentscheid der SNB")),
    dict(say="Und um vierzehn Uhr dreissig kommen die US-Inflationsdaten.",
         show="Heute 14:30: US-Inflation (CPI)",
         vis=dict(icon="calendar", head="HEUTE 14:30", sub="US-Inflationsdaten")),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: rauf!", show="Das war das Börsencockpit. "),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Vorsicht! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Vorsicht! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
