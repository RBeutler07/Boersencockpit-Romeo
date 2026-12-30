# Börsencockpit – Handelstag Dienstag, 29. Dezember 2026 (Ausblick auf Mittwoch, 30. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "29.12.2026"
HOOK = dict(top="DIENSTAG, 29. DEZEMBER 2026", title=["HACKER", "BEI GOOGLE"],
            sub="KI-Code gestohlen – Alphabet fällt")

US = [("DOW JONES", -0.05), ("S&P 500", -0.34), ("NASDAQ", -0.61)]
CHIPS = [("Nasdaq 100", -0.6), ("Micron", -4.54), ("Arm", -3.92), ("Applied Materials", -1.96),
         ("ASML", -1.91), ("Broadcom", -1.52), ("AMD", -1.48), ("Nvidia", -1.23)]
CYBER = [("Secunet", 6.8, "kein-logo"), ("Fortinet", 2.57), ("Cisco", 2.08), ("CrowdStrike", 1.48)]
DAX = [("DAX", 0.15, "kein-logo"), ("Siemens Energy", 1.84, "kein-logo"), ("Volkswagen", 1.34),
       ("Rheinmetall", 1.33, "kein-logo"), ("BMW", 1.19), ("SAP", 0.79)]
SMI = [("SMI", -0.4, "kein-logo"), ("Galderma", -1.71, "kein-logo"), ("Sandoz", -1.26, "kein-logo"),
       ("Roche", -0.95), ("Novartis", -0.64), ("Nestlé", -0.59), ("UBS", 0.6)]
FOKUS_UP = ["CYBERSECURITY", "RÜSTUNG"]
FOKUS_DOWN = ["CHIP-AKTIEN", "ZINS-SORGEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Hacker klauen bei Google den Code von zwei KI-Modellen!"),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Dienstag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="An der Wall Street geht der Jahresendrally die Luft aus. Der Dow Jones hielt sich fast, der S&P 500 verlor null Komma drei und der Nasdaq null Komma sechs Prozent.",
         show="Dow Jones −0,05 % · S&P 500 −0,34 % · Nasdaq Composite −0,61 %",
         vis=dict(tickers=US), pose="thumb_down"),
  ]),
  dict(speaker="baer", bg="city", img="microchip macro", lines=[
    dict(say="Alphabet war das Schlusslicht im Dow, mit minus eins Komma sechs Prozent.",
         show="Alphabet: −1,6 %",
         vis=dict(logo="Alphabet", head="ALPHABET NACH HACK", pct=-1.59), pose="chart_down"),
    dict(say="Der Angriff war an Weihnachten. Betroffen sind zwei Modelle von Gemini vier. Google hat keine Hinweise, dass Nutzerdaten betroffen sind.",
         vis=dict(icon="news", head="CODE VON GEMINI 4 WEG", sub="Google: keine Hinweise auf Nutzerdaten", style="red"), pose="newspaper"),
  ]),
  dict(speaker="bulle", bg="city", img="microchip macro", lines=[
    dict(say="Moment, Bär! Wo Hacker sind, braucht es Schlösser. Secunet sprang um sechs Komma acht Prozent. Fortinet, Cisco und CrowdStrike stiegen auch.",
         show="Secunet +6,8 % · Fortinet +2,6 % · Cisco +2,1 % · CrowdStrike +1,5 %",
         vis=dict(tickers=CYBER), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Dafür haben die Chips wieder geblutet! Micron verlor vier Komma fünf Prozent, Arm drei Komma neun und Nvidia eins Komma zwei.",
         show="Micron −4,5 % · Arm −3,9 % · Nvidia −1,2 %",
         vis=dict(tickers=CHIPS), pose="chart_down"),
    dict(say="Der Grund: Die Angst, dass China auf das neue Chip-Gesetz der USA reagiert.",
         vis=dict(icon="chip", head="ANGST VOR CHINAS ANTWORT", sub="US-Gesetz bremst KI-Chips", style="red"), pose="magnifier"),
  ]),
  dict(speaker="bulle", bg="city", img="office workers", lines=[
    dict(say="Aber Moderna jubelt! Plus sechs Komma neun Prozent. Ein Gericht hat eine Haftung von eins Komma drei Milliarden Dollar im Patentstreit gekippt.",
         show="Moderna: +6,9 % · Haftung von 1,3 Mrd. $ gekippt",
         vis=dict(logo="Moderna", head="MODERNA GEWINNT", sub="1,3 Mrd. $ Haftung gekippt", pct=6.9), pose="gavel"),
    dict(say="Und IonQ gewann acht Komma vier Prozent. Die Quanten-Firma kommt am vierten Januar in den Index S&P MidCap 400.",
         show="IonQ: +8,4 % · ab 4. Januar im S&P MidCap 400",
         vis=dict(logo="IonQ", head="IONQ STEIGT AUF", sub="Neu im S&P MidCap 400", pct=8.4), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Der DAX schafft den siebten Gewinntag in Folge! Plus null Komma eins fünf Prozent. Vorne lagen Siemens Energy, Volkswagen und Rheinmetall.",
         show="DAX: +0,15 % auf 26'493,64",
         vis=dict(tickers=DAX), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="alps", img="matterhorn", lines=[
    dict(say="In Zürich ging es runter. Der SMI verlor null Komma vier Prozent, weil Roche, Novartis und Nestlé bremsten.",
         show="SMI: −0,40 % auf 15'106,60",
         vis=dict(tickers=SMI), pose="thumb_down"),
    dict(say="Ein Händler sagte: Es ist wirklich tote Hose!",
         show="Händler laut AWP: «Es ist wirklich tote Hose.»",
         vis=dict(icon="news", head="«TOTE HOSE»", sub="Händler laut AWP", style="navy"), pose="open"),
  ]),
  dict(speaker="baer", bg="coins", img="gold bars", particles="coins", lines=[
    dict(say="Die Zinsen in den USA steigen. Zehnjährige Anleihen bringen fünf Komma null sechs Prozent. Gold fiel auf rund dreitausendfünfhundertvierzig Dollar. Öl der Sorte Brent kostet gut neunundachtzig.",
         show="US-Rendite 10 J: 5,06 % · Gold: rund 3'540 $ · Brent: 89,37 $",
         vis=dict(icon="gold", head="GOLD: RUND 3'540 $", sub="US-Zinsen 10 J: 5,06 %", pct=-1.5, style="gold"), pose="goldbar"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 29.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Goldman Sachs bleibt beim Geldtransporteur Brinks auf Kaufen. Das Ziel steigt von hundertfünfunddreissig auf hundertneunundvierzig Dollar.",
         show="Goldman Sachs: Brink's Buy, Ziel 149 $ (vorher 135 $)",
         vis=dict(logo="Brink's", head="BRINK'S: KAUFEN", sub="GOLDMAN SACHS · ZIEL 149 $", style="green")),
    dict(say="Die Bank TD Cowen bleibt beim Öl-Ausrüster TechnipFMC auf Kaufen. Das Ziel sinkt um einen Dollar, auf vierundachtzig.",
         show="TD Cowen: TechnipFMC Buy, Ziel 84 $ (vorher 85 $)",
         vis=dict(logo="TechnipFMC", head="TECHNIPFMC: KAUFEN", sub="TD COWEN · ZIEL 84 $", style="green")),
  ]),
  dict(speaker="bulle", bg="city", img="business people office", lines=[
    dict(say="BTIG bleibt bei Coinbase auf Kaufen, senkt aber das Ziel von zweihundertvierzig auf hundertsiebzig Dollar.",
         show="BTIG: Coinbase Buy, Ziel 170 $ (vorher 240 $)",
         vis=dict(logo="Coinbase", head="COINBASE: KAUFEN", sub="BTIG · ZIEL 170 $", style="green")),
    dict(say="Auch die Citigroup sagt bei der Biotech-Firma Ionis weiter Kaufen. Das Ziel fällt von hundert auf fünfundsechzig Dollar.",
         show="Citigroup: Ionis Buy, Ziel 65 $ (vorher 100 $)",
         vis=dict(logo="Ionis", head="IONIS: KAUFEN", sub="CITIGROUP · ZIEL 65 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="wall street sign", lines=[
    dict(say="Kaufen sagen und das Ziel kürzen? Das nenne ich Mut! Jefferies bleibt bei der Bank JPMorgan auf Halten, Ziel dreihundertfünfzehn Dollar.",
         show="Jefferies: JPMorgan Hold, Ziel 315 $",
         vis=dict(logo="JPMorgan", head="JPMORGAN: HALTEN", sub="JEFFERIES · ZIEL 315 $", style="navy")),
  ]),
  # ---------- AUSBLICK (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="computer chip", lines=[
    dict(say="Und was heisst das für heute? Nach dem Angriff auf Google könnten Aktien für Cybersicherheit im Fokus bleiben.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[])), pose="point"),
    dict(say="Auch Rüstungsaktien haben sich zuletzt erholt. Hält das an, könnte der DAX am letzten Handelstag des Jahres den achten Gewinn schaffen.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="treasury building washington", lines=[
    dict(say="Die Risiken: In Südkorea fiel der Kospi heute früh um fast zwei Prozent. Das könnte auch Chip-Aktien in Europa drücken. Die US-Futures treten auf der Stelle.",
         show="Kospi: rund −1,8 % (früh) · US-Futures kaum verändert",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1])), pose="chart_down"),
    dict(say="Und um zwanzig Uhr kommt das Protokoll der Fed. Klingt es nach höheren Zinsen, könnte das Tech-Aktien belasten.",
         show="Heute 20:00: Fed-Protokoll",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="megaphone"),
    dict(say="Um neun Uhr kommt das KOF-Barometer aus der Schweiz. Morgen sind Zürich und Frankfurt zu, New York ist offen.",
         show="Heute 9:00: KOF-Barometer · Do: Zürich + Frankfurt zu, New York offen",
         vis=dict(icon="calendar", head="20:00: FED-PROTOKOLL", sub="9:00: KOF-Barometer"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Sieben Tage plus, ich brauche bald Ferien!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich ändere jetzt mein Passwort. Honig eins zwei drei! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Ich ändere jetzt mein Passwort. Honig123! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
