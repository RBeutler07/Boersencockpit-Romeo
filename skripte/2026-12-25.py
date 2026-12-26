# Börsencockpit – WOCHENRÜCKBLICK 21.–24. Dezember 2026 (25.12. = Feiertag, alle Börsen zu; Ausblick auf die Woche ab 28.12.)
# Format siehe CLAUDE.md und skripte/2026-12-04.py. Prozente: Woche = Schluss 18.12. bis 23./24.12., einzelne Tage sind im Satz genannt.
DATE_LABEL = "25.12.2026"
HOOK = dict(top="WOCHENRÜCKBLICK 21.–24. DEZEMBER", title=["DAX +3,3 %", "IN DREI TAGEN"],
            sub="Das war die Weihnachtswoche an der Börse")

US = [("Dow Jones", 1.95, "kein-logo"), ("S&P 500", 1.78, "kein-logo"), ("Nasdaq", 1.2, "kein-logo")]
WOCHE_US = US[:1] + [("Coinbase", 8.59), ("General Motors", 7.72), ("Disney", 5.54), ("Nike", 4.85)]
DAX = [("DAX", 3.3, "kein-logo"), ("Daimler Truck", 9.08, "kein-logo"), ("MTU", 8.94, "kein-logo"),
       ("Mercedes", 7.91, "kein-logo"), ("BMW", 7.11, "si:bmw"), ("Volkswagen", 6.54),
       ("Rheinmetall", 6.17, "kein-logo"), ("Infineon", -1.56, "kein-logo")]
SMI = [("SMI", 1.89, "kein-logo"), ("Amrize", 5.42, "kein-logo")]
CHIPS = [("Nvidia", -4.6), ("AMD", -5.8), ("Marvell", -7.64), ("Intel", -3.93),
         ("Lam Research", -5.78), ("Applied Materials", -5.6)]
FOKUS_UP = ["DAX", "AUTO-AKTIEN"]
FOKUS_DOWN = ["CHIP-AKTIEN", "KRYPTO-AKTIEN"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Weihnachtsrally! Der DAX steigt in nur drei Handelstagen um über drei Prozent!"),
    dict(say="Hier ist der Bulle. Gestern war Feiertag, darum kommt heute der Wochenrückblick."),
  ]),
  dict(speaker="bulle", bg="boerse", img="wall street new york", lines=[
    dict(say="Zuerst New York. Der Dow Jones gewann in der Woche knapp zwei Prozent und steht wieder über fünfzigtausend Punkten.",
         show="Dow Jones, Woche: +1,95 % auf 50'539,15",
         vis=dict(tickers=US[:1]), pose="thumb_up"),
    dict(say="Der S&P 500 stieg um eins Komma acht Prozent, der Nasdaq um eins Komma zwei.",
         show="Woche: S&P 500 +1,78 % · Nasdaq Composite +1,20 %",
         vis=dict(tickers=US)),
    dict(say="Stark waren Coinbase mit fast neun, General Motors mit fast acht und Disney mit fünfeinhalb Prozent.",
         show="Woche: Coinbase +8,6 % · General Motors +7,7 % · Disney +5,5 %",
         vis=dict(tickers=WOCHE_US), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der Star der Woche war aber der DAX: plus drei Komma drei Prozent!",
         show="DAX, Woche: +3,30 % auf 26'305,62",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Daimler Truck und MTU gewannen je rund neun Prozent. Mercedes fast acht, BMW gut sieben.",
         show="Woche: Daimler Truck +9,1 % · MTU +8,9 % · Mercedes +7,9 % · BMW +7,1 %",
         vis=dict(tickers=DAX), pose="chart_up"),
    dict(say="Nur vier von vierzig Aktien verloren. Die rote Laterne trägt Infineon.",
         show="Infineon, Woche: −1,6 %",
         vis=dict(tickers=DAX), pose="open"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Der SMI legte eins Komma neun Prozent zu. Wochensieger ist Amrize mit plus fünf Komma vier. Dort ist der Investor Elliott eingestiegen.",
         show="Woche: SMI +1,89 % auf 15'090,84 · Amrize +5,4 %",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="alps", img="matterhorn", lines=[
    dict(say="Moment, Bulle! BKW brach am Dienstag um elf Prozent ein. Der Energiekonzern senkte seine Gewinnprognose.",
         show="BKW am Dienstag: −11,1 %",
         vis=dict(icon="chart_down", head="BKW AM DIENSTAG", sub="Gewinnprognose gesenkt", pct=-11.1, style="red"), pose="chart_down"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Und das grösste Thema der Woche war das Chip-Gesetz. Der US-Kongress will starke KI-Chips von China fernhalten.",
         vis=dict(icon="chip", head="CHIP-GESETZ GEGEN CHINA", sub="Kongress stimmt einstimmig zu", style="red"), pose="gavel"),
    dict(say="Am Dienstag krachte es: Nvidia minus vier Komma sechs, AMD minus fünf Komma acht, Marvell minus sieben Komma sechs Prozent.",
         show="Nur Dienstag: Nvidia −4,6 % · AMD −5,8 % · Marvell −7,6 %",
         vis=dict(tickers=CHIPS), pose="thumb_down"),
    dict(say="Nvidia holte das am Mittwoch fast wieder auf. Applied Materials verlor aber in der ganzen Woche über neun Prozent.",
         show="Applied Materials, Woche: −9,4 %",
         vis=dict(logo="Applied Materials", head="GANZE WOCHE", pct=-9.36), pose="chip"),
    dict(say="Trump will das Gesetz unterschreiben. China droht mit Gegenmassnahmen.",
         vis=dict(icon="warning", head="CHINA DROHT", sub="Trump will unterschreiben", style="red"), pose="megaphone"),
  ]),
  dict(speaker="bulle", bg="city", img="tokyo skyline", lines=[
    dict(say="Rakete der Woche war Nissan in Tokio: plus dreiundzwanzig Prozent! Laut Medien erwägt Honda einen Zusammenschluss. Unterschrieben ist nichts.",
         show="Nissan, Woche: +23,1 %",
         vis=dict(logo="Nissan", head="NISSAN: RAKETE DER WOCHE", pct=23.11), pose="chart_up"),
  ]),
  dict(speaker="baer", bg="coins", img="gold coins", particles="coins", lines=[
    dict(say="Bitcoin stieg von Freitag zu Freitag um fast acht Prozent, auf gut neunundvierzigtausend Dollar.",
         show="Bitcoin, Woche: +7,7 % auf rund 49'300 $",
         vis=dict(icon="bitcoin", head="BITCOIN: 49'300 $", sub="Freitag zu Freitag", pct=7.7, style="gold"), pose="coin"),
    dict(say="Aber gestern meldete die Kryptobörse Coinbase einen Diebstahl! Medien schätzen rund achtzig Millionen Dollar. Kundengelder sind laut Firma nicht betroffen.",
         show="Coinbase: Firmengeld gestohlen, rund 80 Mio. $ laut Medien",
         vis=dict(logo="Coinbase", head="COINBASE BESTOHLEN", sub="Rund 80 Mio. $ laut Medien", style="red"), pose="megaphone"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Und die Inflation nach PCE stieg in den USA auf drei Komma acht Prozent. Zehnjährige US-Anleihen bringen jetzt über fünf Prozent.",
         show="US-PCE-Preisindex: +3,8 % · Rendite 10 Jahre: 5,03 %",
         vis=dict(icon="percent", head="US-INFLATION: 3,8 %", sub="Rendite 10 Jahre: 5,03 %", style="red"), pose="point"),
  ]),
  # ---------- WAS SAGTEN DIE BANKEN? (nur Zitate mit Quelle, 22. und 23.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagten die Banken diese Woche?", vis=dict(icon="magnifier", head="WAS SAGTEN DIE BANKEN?")),
    dict(say="Die Deutsche Bank bleibt bei SpaceX auf Kaufen, Ziel zweihundertfünfzig Dollar.",
         show="Deutsche Bank: SpaceX Buy, Ziel 250 $ (23.12.)",
         vis=dict(logo="SpaceX", head="SPACEX: KAUFEN", sub="DEUTSCHE BANK · ZIEL 250 $", style="green")),
    dict(say="Jefferies sagt bei Anthropic Kaufen, Ziel hundertfünfundsechzig Dollar.",
         show="Jefferies: Anthropic Buy, Ziel 165 $ (22.12.)",
         vis=dict(logo="Anthropic", head="ANTHROPIC: KAUFEN", sub="JEFFERIES · ZIEL 165 $", style="green")),
    dict(say="Und die DZ Bank sieht Oracle bei Kaufen, fairer Wert zweihundertvierunddreissig Dollar.",
         show="DZ Bank: Oracle Kaufen, fairer Wert 234 $ (22.12.)",
         vis=dict(logo="Oracle", head="ORACLE: KAUFEN", sub="DZ BANK · FAIRER WERT 234 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="microchip macro", lines=[
    dict(say="Jetzt meine! Die DZ Bank stufte Carl Zeiss Meditec auf Verkaufen ab. Fairer Wert siebenundzwanzig Euro, vorher sechsunddreissig.",
         show="DZ Bank: Carl Zeiss Meditec Verkaufen, fairer Wert 27 € (22.12.)",
         vis=dict(icon="chart_down", head="ZEISS MEDITEC: VERKAUFEN", sub="DZ BANK · FAIRER WERT 27 €", style="red")),
    dict(say="Und JPMorgan bleibt bei Tesla neutral, Ziel dreihundertfünfundachtzig Dollar.",
         show="JPMorgan: Tesla Neutral, Ziel 385 $ (22.12.)",
         vis=dict(logo="Tesla", head="TESLA: NEUTRAL", sub="JPMORGAN · ZIEL 385 $", style="navy")),
  ]),
  # ---------- AUSBLICK auf die nächste Woche (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="business people office", lines=[
    dict(say="Und was heisst das für die nächste Woche?", vis=dict(icon="magnifier", head="WAS HEISST DAS?", sub="Ausblick ab Montag")),
    dict(say="Laut dpa-AFX könnte der DAX im ruhigen Handel Richtung Rekordhoch laufen. Das liegt bei gut siebenundzwanzigtausend Punkten.",
         show="DAX-Rekord: gut 27'000 Punkte (November)",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Und hält der Schwung an, könnten auch die Autoaktien gefragt bleiben.",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="container ship port", lines=[
    dict(say="Die Risiken: Unterschreibt Trump und schlägt China zurück, könnten Chip-Aktien erneut leiden.",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und nach dem Diebstahl bei Coinbase könnten Krypto-Aktien nervös starten.",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Am Mittwoch um zwanzig Uhr kommt das Protokoll der Fed. An Silvester sind Zürich und Frankfurt zu, an Neujahr alle Börsen.",
         show="Mi 30.12., 20:00: Fed-Protokoll · Do: Zürich + Frankfurt zu · Fr: alle zu",
         vis=dict(icon="calendar", head="MITTWOCH: FED-PROTOKOLL", sub="Silvester: Zürich + Frankfurt zu"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war der Wochenrückblick. Der Bulle sagt: Drei Tage Arbeit, drei Prozent plus. So mag ich das!", show="Das war der Wochenrückblick."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich gehe jetzt in den Winterschlaf! Das ist keine Anlageberatung. Bis Montag früh.",
         show="Und der Bär sagt: Ich gehe jetzt in den Winterschlaf! Keine Anlageberatung. Bis Montag früh."),
  ]),
]
