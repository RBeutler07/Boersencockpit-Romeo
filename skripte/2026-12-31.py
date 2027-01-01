# Börsencockpit – Handelstag Donnerstag, 31. Dezember 2026 (Neujahr = alle Börsen zu; Ausblick auf Montag, 4. Januar 2027)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "31.12.2026"
HOOK = dict(top="DONNERSTAG, 31. DEZEMBER 2026", title=["ÖL SPRINGT", "AUF 90 DOLLAR"],
            sub="Trump erwägt neue Angriffe auf den Iran")

US = [("NASDAQ", -0.96), ("S&P 500", -0.9), ("DOW JONES", -0.88)]
REISE = [("Norwegian Cruise Line", -5.1), ("United Airlines", -4.2), ("Carnival", -4.0), ("Delta Air Lines", -3.3),
         ("Chevron", 1.29)]
TECH = [("Nasdaq 100", -1.06), ("Anthropic", -5.65), ("Arm", -2.19), ("Intel", -1.86), ("Broadcom", -1.74),
        ("AMD", -1.41), ("Nvidia", -1.33)]
KUPFER = [("Freeport-McMoRan", 12.5), ("Southern Copper", 4.5)]
FOKUS_UP = ["ÖL-AKTIEN", "US-KUPFER"]
FOKUS_DOWN = ["AIRLINES", "AUTO-AKTIEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Der Ölpreis springt auf neunzig Dollar! Und die Wall Street rutscht ins neue Jahr."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war an Silvester los."),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="New York verliert den vierten Tag in Folge. Der Nasdaq gab ein Prozent nach, der S&P 500 und der Dow Jones je null Komma neun.",
         show="Nasdaq Composite −0,96 % · S&P 500 −0,90 % · Dow Jones −0,88 %",
         vis=dict(tickers=US), pose="thumb_down"),
  ]),
  dict(speaker="baer", bg="coins", img="oil refinery", lines=[
    dict(say="Der Auslöser: Trump erwägt laut New York Times neue grosse Angriffe auf den Iran. Entschieden ist noch nichts.",
         vis=dict(icon="warning", head="NEUE ANGRIFFE AUF IRAN?", sub="Trump hat noch nicht entschieden", style="red"), pose="newspaper"),
    dict(say="US-Öl sprang um fast sechs Prozent auf einundachtzig Dollar. Die Sorte Brent kostet gut neunzig.",
         show="WTI: 80,87 $ (+5,9 %) · Brent: 90,33 $",
         vis=dict(icon="oil", head="US-ÖL: 81 $", sub="Brent: gut 90 $", pct=5.91), pose="barrel"),
  ]),
  dict(speaker="baer", bg="city", img="airplane airport", lines=[
    dict(say="Teures Öl heisst teurer Treibstoff. Darum sanken die Reise-Aktien. Norwegian Cruise Line verlor gut fünf Prozent, United Airlines und Carnival je rund vier. Der Ölkonzern Chevron gewann dafür eins Komma drei.",
         show="Norwegian Cruise Line −5,1 % · United Airlines −4,2 % · Carnival −4,0 % · Chevron +1,3 %",
         vis=dict(tickers=REISE), pose="chart_down"),
  ]),
  dict(speaker="bulle", bg="city", img="copper mine", lines=[
    dict(say="Halt, Bär! Ich habe glänzendes Metall gefunden. Die Kupfer-Aktie Freeport-McMoRan schoss um zwölfeinhalb Prozent hoch!",
         show="Freeport-McMoRan +12,5 % · Southern Copper +4,5 %",
         vis=dict(tickers=KUPFER), pose="thumb_up"),
    dict(say="Der Grund: Seit heute gilt in den USA ein Zoll von fünfzehn Prozent auf raffiniertes Kupfer aus dem Ausland. Das könnte den US-Produzenten helfen.",
         show="US-Zoll auf raffiniertes Kupfer: 15 % ab 1. Januar 2027",
         vis=dict(icon="factory", head="15 % ZOLL AUF KUPFER", sub="Gilt seit 1. Januar 2027", style="gold"), pose="magnifier"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Schön für dich. Bei Technik blieb es rot. Anthropic fiel um fast sechs Prozent, Arm um zwei Komma zwei und Nvidia um eins Komma drei.",
         show="Anthropic −5,7 % · Arm −2,2 % · Nvidia −1,3 %",
         vis=dict(tickers=TECH), pose="chart_down"),
    dict(say="Dazu drücken die Zinsen. Zehnjährige US-Anleihen bringen schon rund fünf Komma zwei Prozent.",
         show="US-Rendite 10 J: rund 5,2 %",
         vis=dict(icon="percent", head="US-ZINSEN: RUND 5,2 %", sub="Zehnjährige Staatsanleihen", style="red"), pose="paper"),
  ]),
  dict(speaker="bulle", bg="boerse", img="fireworks new year", lines=[
    dict(say="Aber das ganze Jahr war grün! Der S&P 500 gewann gut sechs Prozent, der DAX achteinhalb und der SMI sogar fast vierzehn.",
         show="Jahr 2026: S&P 500 +6,1 % · DAX +8,5 % · SMI +13,9 %",
         vis=dict(icon="trophy", head="JAHR 2026: SMI +13,9 %", sub="DAX +8,5 % · S&P 500 +6,1 %", style="green"), pose="chart_up"),
    dict(say="Star im Nasdaq 100 war Moderna: plus siebenhundertfünfundsechzig Prozent im Jahr, dank einer Impfstoff-Studie gegen Hautkrebs.",
         show="Moderna, ganzes Jahr 2026: +765 %",
         vis=dict(logo="Moderna", head="GANZES JAHR 2026", pct=765.0), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="coins", img="gold coins", particles="coins", lines=[
    dict(say="Verlierer waren Bitcoin-Fans. Die Aktie Strategy verlor im Jahr achtundfünfzig Prozent. Ein Bitcoin kostet noch rund neunundvierzigtausend Dollar.",
         show="Strategy, ganzes Jahr 2026: −58 % · Bitcoin: rund 49'000 $",
         vis=dict(logo="Strategy", head="GANZES JAHR 2026", pct=-58.0), pose="coin"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 31.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Freedom Broker startet beim Agrarhändler Bunge mit Kaufen. Das Ziel: hundertneunundzwanzig Dollar.",
         show="Freedom Broker: Bunge Buy (neu), Ziel 129 $",
         vis=dict(logo="Bunge", head="BUNGE: KAUFEN", sub="FREEDOM BROKER · ZIEL 129 $", style="green")),
    dict(say="BTIG bleibt beim Quantencomputer-Bauer Quantinuum auf Kaufen und hebt das Ziel von sechzig auf neunzig Dollar.",
         show="BTIG: Quantinuum Buy, Ziel 90 $ (vorher 60 $)",
         vis=dict(logo="Quantinuum", head="QUANTINUUM: KAUFEN", sub="BTIG · ZIEL 90 $", style="green")),
  ]),
  dict(speaker="bulle", bg="city", img="power lines", lines=[
    dict(say="Die Bank of America sagt beim Stromversorger Pinnacle West weiter Kaufen, Ziel hundertfünfzehn Dollar.",
         show="Bank of America: Pinnacle West Buy, Ziel 115 $ (vorher 113 $)",
         vis=dict(logo="Pinnacle West", head="PINNACLE WEST: KAUFEN", sub="BANK OF AMERICA · ZIEL 115 $", style="green")),
    dict(say="Und die chinesische Bank CICC bestätigt den Autobauer BYD mit Outperform, Ziel fünfundachtzig Hongkong-Dollar.",
         show="CICC: BYD Outperform, Ziel 85 HK$",
         vis=dict(icon="car", head="BYD: OUTPERFORM", sub="CICC · ZIEL 85 HK$", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="wheat field harvest", lines=[
    dict(say="So viel Grün? Ich bremse. Beim Agrarkonzern ADM startet Freedom Broker nur mit Halten, Ziel fünfundsechzig Dollar. Die Erholung stecke schon im Kurs.",
         show="Freedom Broker: ADM Hold (neu), Ziel 65 $",
         vis=dict(logo="ADM", head="ADM: HALTEN", sub="FREEDOM BROKER · ZIEL 65 $", style="navy")),
  ]),
  # ---------- AUSBLICK (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="new york skyline", lines=[
    dict(say="Was heisst das jetzt? Heute ist Neujahr, die Börsen sind zu. Am Montag könnten Öl-Aktien im Fokus stehen, falls sich die Lage am Golf zuspitzt. Auch US-Kupfer könnte vom neuen Zoll weiter Rückenwind haben.",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=[])), pose="point"),
  ]),
  dict(speaker="baer", bg="fed", img="car factory", lines=[
    dict(say="Die Risiken: Bleibt das Öl teuer, könnten Airlines weiter leiden.",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1])), pose="chart_down"),
    dict(say="Und über Nacht kam neuer Zollstreit: Die USA wollen Autos aus Kanada mit fünfunddreissig statt fünfundzwanzig Prozent belasten. Das könnte Auto-Aktien unter Druck setzen.",
         show="US-Zoll auf Autos aus Kanada: 35 % statt 25 %",
         vis=dict(head="AM MONTAG IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="megaphone"),
    dict(say="Die Termine: Am Dienstag um sechzehn Uhr kommt der US-Industrie-Index. Am Freitag um vierzehn Uhr dreissig folgt der grosse US-Arbeitsmarktbericht.",
         show="Di 5.1., 16:00: ISM-Industrie · Fr 8.1., 14:30: US-Arbeitsmarktbericht",
         vis=dict(icon="calendar", head="FR 14:30: US-JOBS", sub="Di 16:00: US-Industrie-Index"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Mein Vorsatz fürs neue Jahr? Mehr grüne Tage!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Meiner ist mehr Winterschlaf. Gutes neues Jahr! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Meiner ist mehr Winterschlaf. Gutes neues Jahr! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
