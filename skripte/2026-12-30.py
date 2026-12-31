# Börsencockpit – Handelstag Mittwoch, 30. Dezember 2026 (Ausblick auf Donnerstag, 31. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "30.12.2026"
HOOK = dict(top="MITTWOCH, 30. DEZEMBER 2026", title=["DOW UNTER", "50'000"],
            sub="Die Fed denkt an noch höhere Zinsen")

US = [("DOW JONES", -0.98), ("S&P 500", -0.84), ("NASDAQ", -0.8)]
CHIPS = [("Nasdaq 100", -0.72), ("Nvidia", -2.46), ("Arm", -2.44), ("Applied Materials", -2.32),
         ("Intel", -1.62), ("Broadcom", -1.08), ("AMD", -0.82)]
CYBER = [("BlackBerry", 11.57), ("Rubrik", 10.2, "kein-logo"), ("Okta", 4.8), ("CrowdStrike", 3.41), ("Fortinet", 3.27)]
DAX = [("DAX", 0.35, "kein-logo"), ("SAP", 1.21), ("Continental", 0.92, "kein-logo"), ("adidas", 0.82),
       ("Siemens", 0.79), ("Bayer", 0.65), ("Hochtief", -0.89, "kein-logo")]
SMI = [("SMI", -0.01, "kein-logo"), ("Givaudan", 0.45, "kein-logo"), ("Nestlé", 0.37), ("Roche", 0.17),
       ("Swiss Re", -0.62, "kein-logo"), ("Partners Group", -1.07, "kein-logo"), ("Amrize", -1.16, "kein-logo")]
FOKUS_UP = ["CYBERSECURITY"]
FOKUS_DOWN = ["TECH-AKTIEN", "CHIP-AKTIEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Der Dow Jones fällt unter fünfzigtausend Punkte! Schuld ist auch die Fed."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Mittwoch los."),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="Die Wall Street verliert den dritten Tag in Folge. Der Dow Jones gab ein Prozent nach, der S&P 500 und der Nasdaq je null Komma acht.",
         show="Dow Jones −0,98 % · S&P 500 −0,84 % · Nasdaq Composite −0,8 %",
         vis=dict(tickers=US), pose="thumb_down"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Am Abend kam das Protokoll der Fed. Fast alle Mitglieder halten weitere Zinserhöhungen für wahrscheinlich nötig.",
         vis=dict(icon="percent", head="FED: ZINSEN HOCH?", sub="Fast alle für weitere Erhöhungen", style="red"), pose="paper"),
    dict(say="Für Ende Januar sieht der Markt rund fünfundachtzig Prozent Chance darauf. Der Leitzins liegt schon bei vier bis vier Komma zwei fünf Prozent.",
         show="Chance auf Zinsschritt im Januar: rund 85 % · Leitzins: 4,00–4,25 %",
         vis=dict(icon="percent", head="JANUAR: 85 % CHANCE", sub="Leitzins jetzt 4,00–4,25 %", style="navy"), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Auch die Chips rutschten weiter. Nvidia verlor zwei Komma fünf Prozent, Arm zwei Komma vier und Intel eins Komma sechs. Die Sorge: Strengere Regeln für KI und für Exporte nach China.",
         show="Nvidia −2,5 % · Arm −2,4 % · Intel −1,6 %",
         vis=dict(tickers=CHIPS), pose="chart_down"),
  ]),
  dict(speaker="bulle", bg="city", img="cyber security lock", lines=[
    dict(say="Halt, Bär! Meine Schlosser feiern schon wieder! BlackBerry sprang um fast zwölf Prozent, Rubrik um zehn und Okta um knapp fünf.",
         show="BlackBerry +11,6 % · Rubrik +10,2 % · Okta +4,8 %",
         vis=dict(tickers=CYBER), pose="thumb_up"),
    dict(say="Nach dem Hack bei Google geht die Angst um, dass aus dem gestohlenen Code eine Cyberwaffe wird. Alphabet verlor nochmals eins Komma zwei Prozent.",
         show="Alphabet: −1,2 %",
         vis=dict(logo="Alphabet", head="ANGST VOR CYBERWAFFE", pct=-1.23), pose="magnifier"),
  ]),
  dict(speaker="bulle", bg="city", img="medical laboratory", lines=[
    dict(say="Und Abbott stieg um vier Komma zwei Prozent. Die US-Krankenkasse Medicare zahlt mehr für einen Darmkrebs-Test.",
         show="Abbott: +4,2 %",
         vis=dict(logo="Abbott", head="MEHR GELD FÜR TEST", pct=4.2), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX schafft zum Abschied den achten Gewinntag in Folge! Plus null Komma drei fünf Prozent, mit SAP an der Spitze. Im ganzen Jahr sind es gut achteinhalb Prozent.",
         show="DAX: +0,35 % auf 26'585,06 · Jahr 2026: gut +8,5 %",
         vis=dict(tickers=DAX), pose="thumb_up"),
  ]),
  dict(speaker="bulle", bg="alps", img="matterhorn", lines=[
    dict(say="Der SMI trat am Mittwoch auf der Stelle.",
         show="SMI: −0,01 % auf 15'105,53",
         vis=dict(tickers=SMI), pose="open"),
    dict(say="Aber im ganzen Jahr gewann er fast vierzehn Prozent und schlug den DAX klar. Bester Wert war Sandoz, mit plus vierundvierzig Prozent.",
         show="SMI 2026: +13,9 % · Sandoz 2026: +44 %",
         vis=dict(icon="trophy", head="SMI 2026: FAST +14 %", sub="Sandoz im Jahr: +44 %", style="green"), pose="chart_up"),
  ]),
  dict(speaker="baer", bg="coins", img="oil barrels", lines=[
    dict(say="Öl wurde billiger. Brent fiel um rund zweieinhalb Prozent auf etwa siebenundachtzig Dollar, weil die Lager in den USA voller sind. Gold kostet rund dreitausendfünfhundertzwanzig Dollar.",
         show="Brent: rund 87 $ (−2,6 %) · Gold: rund 3'520 $",
         vis=dict(icon="oil", head="BRENT: RUND 87 $", sub="Gold: rund 3'520 $", pct=-2.6), pose="barrel"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 30.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Die DZ Bank bleibt beim Rüstungskonzern Hensoldt auf Kaufen. Den fairen Wert hebt sie von neunzig auf hundertzehn Euro.",
         show="DZ Bank: Hensoldt Kaufen, fairer Wert 110 € (vorher 90 €)",
         vis=dict(logo="Hensoldt", head="HENSOLDT: KAUFEN", sub="DZ BANK · FAIRER WERT 110 €", style="green")),
    dict(say="Die Bank of America sagt beim Reiseportal MakeMyTrip weiter Kaufen. Das Ziel steigt von fünfundfünfzig auf fünfundsechzig Dollar.",
         show="Bank of America: MakeMyTrip Buy, Ziel 65 $ (vorher 55 $)",
         vis=dict(logo="MakeMyTrip", head="MAKEMYTRIP: KAUFEN", sub="BANK OF AMERICA · ZIEL 65 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="business people office", lines=[
    dict(say="Jetzt ich! StoneX stuft Palo Alto Networks von Kaufen auf Halten zurück. Die Aktie sei zu anspruchsvoll bewertet. Ein Kursziel gibt es nicht mehr.",
         show="StoneX: Palo Alto Networks Hold (vorher Buy), Ziel 400 $ gestrichen",
         vis=dict(logo="Palo Alto Networks", head="PALO ALTO: HALTEN", sub="STONEX · ZIEL GESTRICHEN", style="navy")),
    dict(say="Baird bleibt bei Tesla auf Neutral, Ziel dreihundertfünfundsiebzig Dollar.",
         show="Baird: Tesla Neutral, Ziel 375 $",
         vis=dict(logo="Tesla", head="TESLA: NEUTRAL", sub="BAIRD · ZIEL 375 $", style="navy")),
  ]),
  dict(speaker="baer", bg="city", img="supermarket shelf", lines=[
    dict(say="Und Bernstein sieht Nestlé weiter schwächer als den Markt. Das Urteil heisst Underperform, Ziel achtzig Franken.",
         show="Bernstein: Nestlé Underperform, Ziel 80 CHF",
         vis=dict(logo="Nestlé", head="NESTLÉ: UNDERPERFORM", sub="BERNSTEIN · ZIEL 80 CHF", style="red")),
  ]),
  # ---------- AUSBLICK (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="new york skyline", lines=[
    dict(say="Und was heisst das für heute? Aktien für Cybersicherheit könnten im Fokus bleiben. Sie steigen schon den zweiten Tag, und der Fall Google ist noch nicht vom Tisch.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[])), pose="point"),
  ]),
  dict(speaker="baer", bg="fed", img="treasury building washington", lines=[
    dict(say="Die Risiken: Zehnjährige US-Anleihen bringen gut fünf Prozent. Bleiben die Zinssorgen, könnte das Tech-Aktien weiter belasten.",
         show="US-Rendite 10 J: gut 5 %",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1])), pose="chart_down"),
    dict(say="Und falls China auf das Chip-Gesetz der USA antwortet, könnten die Chips unter Druck geraten.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="megaphone"),
    dict(say="Heute sind Zürich, Frankfurt und Tokio zu. New York handelt normal. Um vierzehn Uhr dreissig kommen dort die Anträge auf Arbeitslosenhilfe.",
         show="Heute: Zürich, Frankfurt, Tokio zu · New York offen · 14:30: US-Erstanträge",
         vis=dict(icon="calendar", head="14:30: US-ARBEITSMARKT", sub="Zürich + Frankfurt zu, New York offen"), pose="calendar"),
    dict(say="In Zürich und Frankfurt geht es am Montag, dem vierten Januar, weiter.",
         show="Fr 1.1.: Neujahr · Mo 4.1.: Zürich + Frankfurt wieder offen",
         vis=dict(icon="calendar", head="MONTAG, 4. JANUAR", sub="Zürich + Frankfurt wieder offen"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Acht Tage plus, jetzt knallen die Korken!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich nehme Honig statt Sekt. Guten Rutsch! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Ich nehme Honig statt Sekt. Guten Rutsch! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
