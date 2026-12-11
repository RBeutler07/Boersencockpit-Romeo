# Börsencockpit – Handelstag Donnerstag, 10. Dezember 2026 (Ausblick auf Freitag, 11. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "10.12.2026"
HOOK = dict(top="DONNERSTAG, 10. DEZEMBER 2026", title=["DOW −1'587 PUNKTE", "KI & ZINSEN SCHOCKEN"],
            sub="Das war am Donnerstag an der Börse los")

KI = [("Nasdaq", -3.03, "kein-logo"), ("Nvidia", -5.46), ("Caterpillar", -7.12), ("Ciena", -11.63), ("Broadcom", 2.96)]
DAX = [("DAX", -1.43, "kein-logo"), ("SAP", -3.4), ("Rheinmetall", 3.1)]
SMI = [("SMI", -1.39, "kein-logo"), ("Logitech", -3.53), ("Roche", -2.93), ("Sika", -2.73),
       ("Swiss Life", -2.39), ("Partners Group", -2.33)]
FOKUS_UP = ["BROADCOM", "RÜSTUNG"]
FOKUS_DOWN = ["KI-INFRASTRUKTUR", "KRYPTO-AKTIEN"]

SEGMENTS = [
  dict(speaker="baer", bg="hook", lines=[
    dict(say="Guten Morgen! Der Dow Jones ist um fast sechzehnhundert Punkte abgestürzt.",
         show="Guten Morgen! Der Dow Jones ist um fast 1'600 Punkte abgestürzt."),
    dict(say="Hier ist der Bär mit dem Börsencockpit. Das war am Donnerstag los."),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der Dow Jones verlor drei Komma eins drei Prozent. Minus fünfzehnhundertsiebenundachtzig Punkte.",
         show="Dow Jones: −3,13 % (−1'587 Punkte)",
         vis=dict(tickers=[("DOW JONES", -3.13)]), pose="thumb_down"),
    dict(say="Der S&P 500 fiel um zwei Komma neun eins Prozent.", show="S&P 500: −2,91 %",
         vis=dict(tickers=[("DOW JONES", -3.13), ("S&P 500", -2.91)])),
    dict(say="Und der Nasdaq um drei Komma null drei Prozent.", show="Nasdaq: −3,03 %",
         vis=dict(tickers=[("DOW JONES", -3.13), ("S&P 500", -2.91), ("NASDAQ", -3.03)])),
    dict(say="Das Angstbarometer VIX sprang um mehr als siebenundzwanzig Prozent auf sechsundzwanzig.",
         show="VIX: über +27 % auf 26",
         vis=dict(icon="warning", head="VIX: 26", sub="Angstbarometer über +27 %", style="red"), pose="megaphone"),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Grund Nummer eins: die Zinsen. Die Fed hatte am Mittwoch erhöht und zwei weitere Schritte angedeutet.",
         vis=dict(icon="bank", head="FED: MEHR ZINSEN?", sub="Zwei weitere Erhöhungen angedeutet", style="red"), pose="magnifier"),
    dict(say="Dann kam die Inflation: drei Komma sieben Prozent im November.",
         show="US-Inflation November: 3,7 %",
         vis=dict(icon="percent", head="INFLATION 3,7 %", sub="USA, November", style="red")),
    dict(say="Die Kernrate stieg auf zwei Komma neun Prozent. Das gefällt der Fed gar nicht.",
         show="Kerninflation: 2,9 % (September: 2,6 %)",
         vis=dict(icon="chart_up", head="KERNRATE 2,9 %", sub="im September noch 2,6 %", style="red")),
  ]),
  dict(speaker="baer", bg="chip", img="data center server room", particles="bits", lines=[
    dict(say="Grund Nummer zwei: die KI. Nscale stoppt den Bau eines Rechenzentrums für Anthropic in West Virginia.",
         show="Nscale stoppt Bau eines Anthropic-Rechenzentrums in West Virginia",
         vis=dict(icon="warning", head="KI-BAUSTOPP", sub="Nscale · West Virginia", style="red")),
    dict(say="Die Finanzierung steht noch nicht. Weiter gehen soll es erst im Frühling.",
         show="Finanzierung fehlt noch – Fortsetzung erst im 1. Quartal 2027",
         vis=dict(icon="moneybag", head="GELD FEHLT", sub="Neustart erst Anfang 2027", style="red"), pose="money"),
    dict(say="Nvidia fiel um fünf Komma fünf Prozent. Im verspäteten Quartalsbericht warnt Nvidia vor möglichen Strafen wegen Exportregeln.",
         show="Nvidia −5,46 %: Bericht warnt vor möglichen Strafen (Exportkontrollen)",
         vis=dict(tickers=KI[:2]), pose="paper"),
    dict(say="Caterpillar minus sieben Prozent. Laut Barclays hängen dort Aufträge am gestoppten Rechenzentrum.",
         show="Caterpillar −7,12 %: Aufträge für das Rechenzentrum in Gefahr",
         vis=dict(tickers=KI[:3])),
    dict(say="Ciena brach nach schwachen Zahlen um fast zwölf Prozent ein.", show="Ciena −11,63 % nach Gewinnverfehlung",
         vis=dict(tickers=KI[:4])),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Moment, Bär! Einer hat gelacht: Broadcom!",
         vis=dict(icon="party", head="MOMENT, BÄR!", style="green")),
    dict(say="Plus drei Prozent nach starken Zahlen und einem besseren Ausblick. Der einzige Lichtblick im Nasdaq.",
         show="Broadcom +2,96 % nach starken Zahlen und Ausblick",
         vis=dict(tickers=KI), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="coins", img="bitcoin coins", particles="coins", lines=[
    dict(say="Lichtblick? Nicht bei Bitcoin. Minus sechs Prozent, auf rund siebenundvierzigtausenddreihundert Dollar.",
         show="Bitcoin: rund −6 % auf ≈ 47'300 $",
         vis=dict(icon="bitcoin", head="BITCOIN", pct=-6.0, sub="≈ 47'300 $"), pose="coin"),
    dict(say="Die Bitcoin-Firma Strategy verlor acht Prozent.", show="Strategy: −8,23 %",
         vis=dict(logo="Strategy", head="STRATEGY", pct=-8.23, arrow="down")),
    dict(say="Auch Gold fiel um mehr als zwei Prozent, auf rund dreitausendsiebenhundert Dollar.",
         show="Gold: über −2 % auf rund 3'700 $",
         vis=dict(icon="gold", head="GOLD", sub="über −2 % · ≈ 3'700 $", style="red"), pose="goldbar"),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Und Europa? Die Schweizerische Nationalbank lässt den Leitzins bei null Prozent.",
         vis=dict(icon="bank", head="SNB: 0 %", sub="Leitzins unverändert", style="navy"), pose="gavel"),
    dict(say="Der SMI fiel trotzdem um eins Komma drei neun Prozent, unter fünfzehntausend Punkte. Alle zwanzig Titel im Minus.",
         show="SMI: −1,39 % auf 14'918 – alle 20 Titel im Minus",
         vis=dict(tickers=SMI[:1]), pose="thumb_down"),
    dict(say="Logitech, Roche, Sika, Swiss Life und Partners Group waren am schwächsten.",
         show="Logitech −3,53 %, Roche −2,93 %, Sika −2,73 %, Swiss Life −2,39 %, Partners Group −2,33 %",
         vis=dict(tickers=SMI)),
    dict(say="Der DAX verlor eins Komma vier drei Prozent. SAP war Schlusslicht.",
         show="DAX: −1,43 % auf 25'605 – SAP −3,4 %",
         vis=dict(tickers=DAX[:2])),
    dict(say="Nur Rheinmetall hielt dagegen: plus drei Komma eins Prozent.", show="Rheinmetall: +3,1 %",
         vis=dict(tickers=DAX), pose="thumb_up"),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 10.12.2026) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Melius bleibt bei Broadcom auf Kaufen und hebt das Kursziel auf vierhundertzwanzig Dollar.",
         show="Melius: Broadcom Buy, Ziel 420 $ (bisher 400 $)",
         vis=dict(logo="Broadcom", head="BROADCOM: KAUFEN", sub="MELIUS · ZIEL 420 $", style="green")),
    dict(say="Morgan Stanley stuft Alcoa auf Übergewichten hoch. Kursziel fünfundvierzig Dollar.",
         show="Morgan Stanley: Alcoa Overweight, Ziel 45 $",
         vis=dict(logo="Alcoa", head="ALCOA: ÜBERGEWICHTEN", sub="MORGAN STANLEY · ZIEL 45 $", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="bank building", lines=[
    dict(say="Goldman Sachs stuft Target auf Verkaufen ab. Ziel hundertachtunddreissig Dollar.",
         show="Goldman Sachs: Target Sell, Ziel 138 $",
         vis=dict(logo="Target", head="TARGET: VERKAUFEN", sub="GOLDMAN · ZIEL 138 $", style="red")),
    dict(say="JPMorgan senkt UPS auf Untergewichten, mit Kursziel hundertzwei Dollar.",
         show="JPMorgan: UPS Underweight, Ziel 102 $",
         vis=dict(logo="UPS", head="UPS: UNTERGEWICHTEN", sub="JPMORGAN · ZIEL 102 $", style="red")),
    dict(say="Und BNP Paribas Exane stuft Roche auf Underperform ab. Ziel dreihundertfünfundsiebzig Franken.",
         show="BNP Paribas Exane: Roche Underperform, Ziel 375 CHF",
         vis=dict(head="ROCHE: UNDERPERFORM", sub="EXANE · ZIEL 375 CHF", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Broadcom könnte im Fokus bleiben. Die Firma hob ihre Prognose für KI-Chips an und stieg gegen den Markt.",
         show="Broadcom: KI-Prognose angehoben, gestern +2,96 % gegen den Markt",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Auch Rüstung könnte gefragt bleiben. Rheinmetall stieg gestern als einziger DAX-Wert deutlich.",
         show="Rüstung: Rheinmetall gestern +3,1 % gegen den Trend",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="stock market screen", lines=[
    dict(say="Die Risiken: Eine späte Indikation sah den DAX nach dem US-Absturz bei rund fünfundzwanzigtausendvierhundert Punkten.",
         show="Späte DAX-Indikation: ≈ 25'400 Punkte (Schluss: 25'605)",
         vis=dict(icon="chart_down", head="DAX ≈ 25'400?", sub="späte Indikation", style="red")),
    dict(say="KI-Infrastruktur könnte unter Druck bleiben, solange das Geld für neue Rechenzentren wackelt.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und wenn Bitcoin weiter fällt, könnten Krypto-Aktien wie Strategy erneut leiden.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Nachbörslich fiel Lululemon um fast sechs Prozent, wegen schwacher Umsätze. Costco übertraf die Erwartungen.",
         show="Nachbörslich: Lululemon −5,87 %, Costco über den Erwartungen",
         vis=dict(tickers=[("Lululemon", -5.87)])),
    dict(say="Die Termine: Heute um acht Uhr kommen Wirtschaftsdaten aus Grossbritannien. Und die EU-Finanzminister treffen sich in Brüssel.",
         show="Heute 08:00: BIP Grossbritannien · EU-Finanzminister in Brüssel",
         vis=dict(icon="calendar", head="HEUTE 08:00", sub="BIP Grossbritannien · EU-Finanzminister"), pose="calendar"),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Kopf hoch!", show="Das war das Börsencockpit. "),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Helm auf! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Helm auf! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
