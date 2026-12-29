# Börsencockpit – Handelstag Montag, 28. Dezember 2026 (Ausblick auf Dienstag, 29. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "28.12.2026"
HOOK = dict(top="MONTAG, 28. DEZEMBER 2026", title=["US-ANGRIFF", "AUF KUBA"],
            sub="Und der DAX steigt trotzdem")

US = [("DOW JONES", -0.11), ("S&P 500", -0.16), ("NASDAQ", -0.38)]
TECH = [("Nasdaq 100", -0.28), ("Tesla", -2.0), ("Alphabet", -0.94), ("Microsoft", -0.62),
        ("Apple", -0.55), ("Amazon", -0.06)]
CHIPS = [("ASML", 4.28), ("Intel", 2.4), ("Applied Materials", 2.17), ("Broadcom", 1.44),
         ("Arm", 1.26), ("AMD", 0.63), ("Nvidia", 0.01)]
DAX = [("DAX", 0.57, "kein-logo"), ("Rheinmetall", 3.19, "kein-logo"), ("Commerzbank", 2.15),
       ("SAP", 1.01), ("Volkswagen", -1.12), ("BMW", -1.21)]
SMI = [("SMI", 0.5, "kein-logo"), ("Swiss Re", 0.89, "kein-logo"), ("UBS", 0.85), ("Novartis", 0.61), ("Nestlé", 0.39)]
FOKUS_UP = ["CHIP-AKTIEN", "DAX"]
FOKUS_DOWN = ["REISE-AKTIEN", "SELTENE ERDEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Die USA greifen Kuba an, und die Wall Street wird nervös!"),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Montag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="In New York ging es leicht nach unten. Der Dow Jones verlor null Komma eins, der S&P 500 null Komma zwei und der Nasdaq null Komma vier Prozent.",
         show="Dow Jones −0,11 % · S&P 500 −0,16 % · Nasdaq Composite −0,38 %",
         vis=dict(tickers=US), pose="thumb_down"),
    dict(say="Bei den Tech-Riesen war Tesla am schwächsten, mit minus zwei Prozent.",
         show="Tesla: −2 %",
         vis=dict(tickers=TECH), pose="chart_down"),
  ]),
  dict(speaker="baer", bg="city", img="cruise ship", lines=[
    dict(say="Laut Präsident Trump traf der Angriff das Drohnen- und Raketenprogramm von Kuba.",
         vis=dict(icon="news", head="US-ANGRIFF AUF KUBA", sub="Ziel laut Trump: Drohnen + Raketen", style="red"), pose="newspaper"),
    dict(say="Das traf vor allem Kreuzfahrt-Aktien. Norwegian Cruise Line verlor drei Prozent.",
         show="Norwegian Cruise Line: −3,0 %",
         vis=dict(logo="Norwegian Cruise Line", head="NORWEGIAN CRUISE LINE", pct=-3.0), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Moment, Bär! Der DAX blieb cool und stieg um null Komma sechs Prozent. Sechster Gewinntag in Folge!",
         show="DAX: +0,57 % auf 26'454,58",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Vorne lag Rheinmetall mit plus drei Komma zwei Prozent. Deutschland hat dieses Jahr so viele Rüstungsexporte genehmigt wie noch nie.",
         show="Rheinmetall +3,2 % · Rüstungsexporte 2026: über 20 Mrd. €",
         vis=dict(tickers=DAX[:4]), pose="paper"),
    dict(say="Nur die Autoaktien bremsten. BMW und Volkswagen verloren gut ein Prozent.",
         show="BMW −1,2 % · Volkswagen −1,1 %",
         vis=dict(tickers=DAX), pose="open"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Der SMI gewann null Komma fünf Prozent. Siebzehn von zwanzig Aktien stiegen, vorne UBS und Swiss Re.",
         show="SMI: +0,50 % auf 15'166,98",
         vis=dict(tickers=SMI), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="alps", img="textile factory", lines=[
    dict(say="Aber Rieter brach um fünfzehn Prozent ein! Der Hersteller von Textilmaschinen hatte vor Weihnachten eine Gewinnwarnung veröffentlicht.",
         show="Rieter: −15 %",
         vis=dict(icon="chart_down", head="RIETER STÜRZT AB", sub="Gewinnwarnung + Sanierung", pct=-15.0, style="red"), pose="chart_down"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Und das Chip-Gesetz gegen China? Trump unterschreibt nun doch nicht. Er stoppt es aber auch nicht. So wird es trotzdem Gesetz.",
         vis=dict(icon="chip", head="CHIP-GESETZ KOMMT", sub="Trump: keine Unterschrift, kein Veto", style="red"), pose="gavel"),
  ]),
  dict(speaker="bulle", bg="chip", img="microchip macro", particles="bits", lines=[
    dict(say="Und jetzt die Überraschung: Viele Chip-Aktien drehten ins Plus! ASML gewann vier Komma drei Prozent, Intel zwei Komma vier.",
         show="ASML +4,3 % · Intel +2,4 % (New York)",
         vis=dict(tickers=CHIPS), pose="chart_up"),
    dict(say="Nvidia lag am Anfang zwei Prozent hinten und schloss knapp über null.",
         show="Nvidia: früh −2,2 %, Schluss +0,01 %",
         vis=dict(tickers=CHIPS), pose="chip"),
  ]),
  dict(speaker="baer", bg="coins", img="gold coins", particles="coins", lines=[
    dict(say="Coinbase verlor drei Komma sechs Prozent. Dort wurde an Weihnachten Firmengeld gestohlen.",
         show="Coinbase: −3,6 % nach Hackerangriff",
         vis=dict(logo="Coinbase", head="COINBASE NACH HACK", pct=-3.6), pose="megaphone"),
    dict(say="Auch Gold fiel, um eins Komma drei Prozent auf rund dreitausendsechshundert Dollar. Öl der Sorte Brent kostet gut neunzig Dollar.",
         show="Gold: −1,3 % auf rund 3'593 $ · Brent: 90,15 $",
         vis=dict(icon="gold", head="GOLD: RUND 3'600 $", sub="Brent-Öl: gut 90 $", pct=-1.3, style="gold"), pose="goldbar"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 28.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Argus bleibt bei der Kosmetikkette Ulta Beauty auf Kaufen. Das Ziel steigt von sechshundert auf siebenhundertfünfzehn Dollar.",
         show="Argus: Ulta Beauty Buy, Ziel 715 $ (vorher 600 $)",
         vis=dict(logo="Ulta Beauty", head="ULTA BEAUTY: KAUFEN", sub="ARGUS · ZIEL 715 $", style="green")),
    dict(say="CLSA stuft die Teekette Chagee auf Outperform hoch, Ziel sechzehn Dollar.",
         show="CLSA: Chagee Outperform (vorher Hold), Ziel 16 $",
         vis=dict(icon="chart_up", head="CHAGEE: OUTPERFORM", sub="CLSA · ZIEL 16 $", style="green")),
    dict(say="StoneX sagt bei der Finanz-App Dave weiter Kaufen, senkt aber das Ziel von vierhundertfünfundsiebzig auf dreihundertachtzig Dollar.",
         show="StoneX: Dave Buy, Ziel 380 $ (vorher 475 $)",
         vis=dict(logo="Dave", head="DAVE: KAUFEN", sub="STONEX · ZIEL 380 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="office workers", lines=[
    dict(say="Jetzt ich! Die Bank of America bleibt beim Versicherungsmakler Goosehead auf Underperform. Ziel nur noch fünfunddreissig Dollar.",
         show="Bank of America: Goosehead Insurance Underperform, Ziel 35 $ (vorher 37 $)",
         vis=dict(logo="Goosehead Insurance", head="GOOSEHEAD: UNDERPERFORM", sub="BANK OF AMERICA · ZIEL 35 $", style="red")),
    dict(say="Und Freedom Broker sagt bei Coca-Cola Halten, Ziel siebenundneunzig Dollar.",
         show="Freedom Broker: Coca-Cola Hold, Ziel 97 $ (vorher 89 $)",
         vis=dict(logo="Coca-Cola", head="COCA-COLA: HALTEN", sub="FREEDOM BROKER · ZIEL 97 $", style="navy")),
  ]),
  # ---------- AUSBLICK (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="tokyo skyline", lines=[
    dict(say="Und was heisst das für heute? In Asien erholen sich die Chip-Aktien. Der Nikkei steigt um rund ein Prozent.",
         show="Nikkei 225: rund +1 % (Dienstag früh)",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[])), pose="point"),
    dict(say="Das könnte auch Chip-Aktien in Europa helfen. Und der DAX könnte laut CMC Markets bis zum Jahreswechsel weiter Richtung siebenundzwanzigtausend laufen.",
         show="CMC Markets (Andreas Lipkow): Chance Richtung 27'000 Punkte bleibt bestehen",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="container ship port", lines=[
    dict(say="Die Risiken: Eskaliert der Konflikt um Kuba, könnten Reise-Aktien weiter leiden.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und China erwägt laut einem Bericht, weniger seltene Erden zu liefern. Das könnte die Industrie treffen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="megaphone"),
    dict(say="Heute um sechzehn Uhr tagt der UN-Sicherheitsrat zu Kuba. Morgen um zwanzig Uhr kommt das Protokoll der Fed. Am Donnerstag sind Zürich und Frankfurt zu.",
         show="Heute 16:00: UN-Sicherheitsrat · Mi 20:00: Fed-Protokoll · Do: Zürich + Frankfurt zu",
         vis=dict(icon="calendar", head="MORGEN: FED-PROTOKOLL", sub="Heute 16:00: UN-Sicherheitsrat"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Sechs Tage plus, und das über Weihnachten!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Bei mir hat nur die Waage zugelegt! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Bei mir hat nur die Waage zugelegt! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
