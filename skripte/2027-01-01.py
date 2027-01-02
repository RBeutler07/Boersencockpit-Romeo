# Börsencockpit – WOCHENRÜCKBLICK 28. Dezember 2026 – 1. Januar 2027 (1.1. = Neujahr, alle Börsen zu; Ausblick auf die Woche ab 4.1.2027)
# Format siehe CLAUDE.md und skripte/2026-12-04.py. Prozente: Woche = Schluss 24.12. bis 31.12. (New York) bzw. 23.12. bis 30.12. (Zürich, Frankfurt).
# Einzelne Tage sind im Satz genannt.
DATE_LABEL = "01.01.2027"
HOOK = dict(top="WOCHENRÜCKBLICK ZUM JAHRESWECHSEL", title=["NEUE ANGRIFFE", "AUF DEN IRAN"],
            sub="Und die Wall Street verliert über 2 %")

US = [("S&P 500", -2.22, "kein-logo"), ("Nasdaq", -2.76, "kein-logo"), ("Dow Jones", -2.01, "kein-logo")]
CHIPS = [("Nasdaq", -2.76, "kein-logo"), ("Arm", -7.16), ("Nvidia", -4.93), ("AMD", -3.06), ("Broadcom", -2.9)]
DAX = [("DAX", 1.06, "kein-logo"), ("Rheinmetall", 4.69, "kein-logo"), ("SAP", 3.05), ("Commerzbank", 3.02),
       ("Deutsche Bank", 2.39), ("Siemens Energy", 2.28, "kein-logo"), ("Airbus", -1.14)]
CYBER = [("BlackBerry", 11.57), ("Rubrik", 10.2, "kein-logo"), ("CrowdStrike", 3.41), ("Fortinet", 3.27)]
FOKUS_UP = ["ÖL-AKTIEN", "RÜSTUNG"]
FOKUS_DOWN = ["AIRLINES", "CHIP-AKTIEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", img="oil refinery", lines=[
    dict(say="Die USA und Israel greifen den Iran wieder an! Das wird ein nervöser Börsenstart ins neue Jahr."),
    dict(say="Hier ist der Bär. Gestern war Neujahr, darum kommt heute der Wochenrückblick."),
  ]),
  dict(speaker="baer", bg="coins", img="oil refinery", lines=[
    dict(say="Das Neueste zuerst: In der Nacht bestätigten beide Länder Angriffe mit Raketen und Drohnen. Der Iran meldet Gegenschläge.",
         vis=dict(icon="warning", head="USA UND ISRAEL: ANGRIFFE", sub="Iran meldet Gegenschläge", style="red"), pose="newspaper"),
    dict(say="Schon am Donnerstag sprang US-Öl aus Angst davor um fast sechs Prozent. Die Sorte Brent kostet gut neunzig Dollar. Der Ölhandel öffnet erst in der Nacht auf Montag wieder.",
         show="Nur Donnerstag: WTI +5,9 % auf 80,87 $ · Brent: 90,33 $",
         vis=dict(icon="oil", head="US-ÖL AM DONNERSTAG", sub="Brent: gut 90 $", pct=5.91), pose="barrel"),
    dict(say="Bitcoin wird auch am Wochenende gehandelt. Er fiel heute Nacht unter siebenundvierzigtausend Dollar.",
         show="Bitcoin: rund 46'800 $ (Samstag, 01:51)",
         vis=dict(icon="bitcoin", head="BITCOIN: UNTER 47'000 $", sub="Samstag früh", style="red"), pose="coin"),
  ]),
  dict(speaker="baer", bg="boerse", img="wall street new york", lines=[
    dict(say="Jetzt die Wochenbilanz. New York verlor an allen vier Handelstagen. Der S&P 500 gab in der Woche zwei Komma zwei Prozent nach, der Nasdaq zwei Komma acht und der Dow Jones zwei.",
         show="Woche: S&P 500 −2,22 % · Nasdaq Composite −2,76 % · Dow Jones −2,01 %",
         vis=dict(tickers=US), pose="thumb_down"),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Am schwächsten waren wieder Chip-Aktien. Arm verlor in der Woche gut sieben Prozent, Nvidia fast fünf und AMD gut drei.",
         show="Woche: Arm −7,2 % · Nvidia −4,9 % · AMD −3,1 % · Broadcom −2,9 %",
         vis=dict(tickers=CHIPS), pose="chart_down"),
    dict(say="Der Grund: Das US-Gesetz gegen Chip-Exporte nach China tritt in Kraft. Peking kündigte an Neujahr Gegenmassnahmen an.",
         vis=dict(icon="chip", head="CHIP-GESETZ GILT", sub="China kündigt Gegenmassnahmen an", style="red"), pose="gavel"),
  ]),
  dict(speaker="bulle", bg="city", img="frankfurt skyline", lines=[
    dict(say="Halt, Bär! In Frankfurt war die Woche grün. Der DAX gewann in drei Handelstagen eins Komma eins Prozent.",
         show="DAX, Woche: +1,06 % auf 26'585,06",
         vis=dict(tickers=DAX[:1]), pose="thumb_up"),
    dict(say="Vorne lag Rheinmetall mit plus vier Komma sieben. SAP und die Commerzbank stiegen um je drei Prozent.",
         show="Woche: Rheinmetall +4,7 % · SAP +3,1 % · Commerzbank +3,0 %",
         vis=dict(tickers=DAX), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Der SMI trat auf der Stelle, mit plus null Komma eins Prozent. Aber im ganzen Jahr gewann er fast vierzehn!",
         show="SMI: Woche +0,10 % auf 15'105,53 · Jahr 2026: +13,9 %",
         vis=dict(icon="flag_ch", head="SMI: WOCHE +0,1 %", sub="Ganzes Jahr 2026: +13,9 %", style="green"), pose="thumb_up"),
  ]),
  dict(speaker="bulle", bg="chip", img="server room", particles="bits", lines=[
    dict(say="Das zweite grosse Thema: Hacker stahlen bei Google Programmcode der KI Gemini. Das trieb am Mittwoch Firmen für Cybersicherheit an. BlackBerry plus elfeinhalb Prozent, Rubrik plus zehn!",
         show="Nur Mittwoch: BlackBerry +11,6 % · Rubrik +10,2 % · CrowdStrike +3,4 % · Fortinet +3,3 %",
         vis=dict(tickers=CYBER), pose="chart_up"),
  ]),
  dict(speaker="bulle", bg="city", img="copper mine", lines=[
    dict(say="Und am Donnerstag schoss Freeport-McMoRan um zwölfeinhalb Prozent hoch. Der Grund ist der neue US-Zoll auf Kupfer.",
         show="Nur Donnerstag: Freeport-McMoRan +12,5 %",
         vis=dict(logo="Freeport-McMoRan", head="NUR DONNERSTAG", pct=12.5), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Freu dich nicht zu früh. Laut Protokoll der Fed sind fast alle Mitglieder für weitere Zinserhöhungen. Die nächste Sitzung ist Ende Januar.",
         show="Fed-Protokoll vom Mittwoch · nächste Sitzung: 26./27. Januar",
         vis=dict(icon="percent", head="FED: HÖHERE ZINSEN?", sub="Nächste Sitzung: 26./27. Januar", style="red"), pose="paper"),
  ]),
  # ---------- WAS SAGTEN DIE BANKEN? (nur Zitate mit Quelle, 29. bis 31.12.2026) ----------
  dict(speaker="bulle", bg="city", img="stock exchange building", lines=[
    dict(say="Und was sagten die Banken diese Woche?", vis=dict(icon="magnifier", head="WAS SAGTEN DIE BANKEN?")),
    dict(say="Die DZ Bank bleibt beim Rüstungskonzern Hensoldt auf Kaufen. Der faire Wert steigt von neunzig auf hundertzehn Euro.",
         show="DZ Bank: Hensoldt Kaufen, fairer Wert 110 € (30.12.)",
         vis=dict(icon="shield", head="HENSOLDT: KAUFEN", sub="DZ BANK · FAIRER WERT 110 €", style="green")),
    dict(say="BTIG sagt beim Quantencomputer-Bauer Quantinuum Kaufen, Ziel neunzig Dollar.",
         show="BTIG: Quantinuum Buy, Ziel 90 $ (31.12.)",
         vis=dict(logo="Quantinuum", head="QUANTINUUM: KAUFEN", sub="BTIG · ZIEL 90 $", style="green")),
    dict(say="Auch Coinbase bleibt dort auf Kaufen. Das Ziel sinkt aber von zweihundertvierzig auf hundertsiebzig Dollar.",
         show="BTIG: Coinbase Buy, Ziel 170 $ (29.12.)",
         vis=dict(logo="Coinbase", head="COINBASE: KAUFEN", sub="BTIG · ZIEL 170 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="chocolate", lines=[
    dict(say="Jetzt meine! Bernstein bewertet Nestlé mit Underperform, also schwächer als der Markt. Das Ziel: achtzig Franken.",
         show="Bernstein: Nestlé Underperform, Ziel 80 CHF (30.12.)",
         vis=dict(icon="chart_down", head="NESTLÉ: UNDERPERFORM", sub="BERNSTEIN · ZIEL 80 CHF", style="red")),
    dict(say="Und Baird bleibt bei Tesla neutral, Ziel dreihundertfünfundsiebzig Dollar.",
         show="Baird: Tesla Neutral, Ziel 375 $ (30.12.)",
         vis=dict(logo="Tesla", head="TESLA: NEUTRAL", sub="BAIRD · ZIEL 375 $", style="navy")),
  ]),
  # ---------- AUSBLICK auf die nächste Woche (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="new york skyline", lines=[
    dict(say="Was heisst das für die nächste Woche? Steigt der Ölpreis nach den Angriffen weiter, könnten Öl-Aktien gefragt sein. Auch Rüstungswerte könnten im Fokus bleiben.",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP, down=[])), pose="point"),
  ]),
  dict(speaker="baer", bg="fed", img="airplane airport", lines=[
    dict(say="Die Risiken: Teures Kerosin könnte Airlines belasten. Schlägt China im Chipstreit zurück, könnten Chip-Aktien weiter leiden.",
         vis=dict(head="NÄCHSTE WOCHE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN)), pose="chart_down"),
    dict(say="Die Termine: Am Montag öffnen die Börsen wieder. Am Dienstag um sechzehn Uhr kommt der US-Industrie-Index, am Freitag um vierzehn Uhr dreissig der US-Arbeitsmarktbericht.",
         show="Di 5.1., 16:00: ISM-Industrie · Fr 8.1., 14:30: US-Arbeitsmarktbericht",
         vis=dict(icon="calendar", head="FR 14:30: US-JOBS", sub="Di 16:00: US-Industrie-Index"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war der Wochenrückblick. Der Bulle sagt: Am Montag zählt es wieder. Ich bin ausgeschlafen!", show="Das war der Wochenrückblick."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Ich stelle den Wecker lieber noch nicht. Das ist keine Anlageberatung. Bis Montag früh.",
         show="Und der Bär sagt: Ich stelle den Wecker lieber noch nicht. Keine Anlageberatung. Bis Montag früh."),
  ]),
]
