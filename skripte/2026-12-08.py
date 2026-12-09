# Börsencockpit – Handelstag Dienstag, 8. Dezember 2026 (Ausblick auf Mittwoch, 9. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "08.12.2026"
HOOK = dict(top="DIENSTAG, 8. DEZEMBER 2026", title=["CYBER-RALLY", "& MICROSOFT +4 %"], sub="Das war am Dienstag an der Börse los")

CYBER = [("Nasdaq", 0.84), ("Microsoft", 3.99), ("Fortinet", 9.3), ("CrowdStrike", 4.8), ("Palo Alto", 3.5)]
CHIPS = [("S&P 500", 0.48), ("Nvidia", -0.88), ("AMD", -2.28), ("Micron", -1.93)]
SMI = [("SMI", -0.10), ("Swiss Re", 1.8), ("Givaudan", 1.04), ("Logitech", 0.56), ("Alcon", -1.78)]
FOKUS_UP = ["CYBERSECURITY", "RÜSTUNG"]
FOKUS_DOWN = ["CHIP-AKTIEN", "ZINSSENSIBLE WERTE"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Die Wall Street erholt sich – und Cybersecurity-Aktien heben ab.",
         show="Guten Morgen! Die Wall Street erholt sich – Cybersecurity hebt ab."),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Dienstag los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Nach dem roten Montag ging's wieder hoch.", vis=dict(icon="flag_us", head="WALL STREET", sub="Schluss am Dienstag", style="green")),
    dict(say="Der S&P 500 stieg um null Komma vier acht Prozent.", show="S&P 500: +0,48 %",
         vis=dict(tickers=[("S&P 500", 0.48)])),
    dict(say="Der Nasdaq um null Komma acht vier Prozent.", show="Nasdaq: +0,84 %",
         vis=dict(tickers=[("S&P 500", 0.48), ("NASDAQ", 0.84)])),
    dict(say="Und der Dow Jones um null Komma sechs drei Prozent.", show="Dow Jones: +0,63 %",
         vis=dict(tickers=[("S&P 500", 0.48), ("NASDAQ", 0.84), ("DOW JONES", 0.63)])),
  ]),
  dict(speaker="bulle", bg="chip", img="server room data center", particles="bits", lines=[
    dict(say="Star des Tages: Microsoft. Plus vier Prozent.", show="Star des Tages: Microsoft +3,99 %",
         vis=dict(logo="Microsoft", head="MICROSOFT", pct=3.99, arrow="up"), pose="thumb_up"),
    dict(say="Microsoft schlägt dem US-Kongress Regeln für sichere künstliche Intelligenz vor.",
         vis=dict(icon="shield", head="KI-SICHERHEIT", sub="Vorschlag an den US-Kongress", style="green")),
    dict(say="Das hat die ganze Cybersecurity-Branche angeschoben.",
         vis=dict(tickers=CYBER[:2])),
    dict(say="Fortinet sprang um über neun Prozent.", show="Fortinet: über +9 %",
         vis=dict(tickers=CYBER[:3])),
    dict(say="CrowdStrike plus vier Komma acht, Palo Alto rund dreieinhalb Prozent.",
         show="CrowdStrike +4,8 %, Palo Alto rund +3,5 %",
         vis=dict(tickers=CYBER)),
    dict(say="Die grossen Cyber-Fonds schlossen sogar auf Rekordhoch.",
         vis=dict(icon="trophy", head="CYBER-ETFS", sub="Schluss auf Rekordhoch", style="green")),
  ]),
  dict(speaker="baer", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Moment, Bulle! Bei den Chips ist die Party vorbei.", show="Moment, Bulle! Bei den Chips ist die Party vorbei.",
         vis=dict(icon="megaphone", head="MOMENT, BULLE!", style="red")),
    dict(say="Nvidia fiel noch einmal um null Komma acht acht Prozent.", show="Nvidia: −0,88 %",
         vis=dict(tickers=CHIPS[:2])),
    dict(say="Der Grund: Der Quartalsbericht an die Börsenaufsicht fehlt immer noch.",
         vis=dict(icon="clock", head="BERICHT FEHLT", sub="Schwächen bei internen Kontrollen", style="red"), pose="paper"),
    dict(say="AMD verlor zwei Komma zwei acht, Micron eins Komma neun drei Prozent.",
         show="AMD −2,28 %, Micron −1,93 %",
         vis=dict(tickers=CHIPS)),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="Und Europa? Zurückhaltung vor der Fed.", vis=dict(icon="flag_eu", head="EUROPA", sub="Warten auf die Fed", style="navy")),
    dict(say="Der DAX gab null Komma eins sechs Prozent nach, auf fünfundzwanzigtausendsiebenhundertneunundfünfzig Punkte.",
         show="DAX: −0,16 % auf 25'759 Punkte",
         vis=dict(icon="flag_de", head="DAX", pct=-0.16, sub="25'759 Punkte")),
    dict(say="Thyssenkrupp brach nach einem schwachen Ausblick um fast elf Prozent ein.",
         show="Thyssenkrupp: −10,9 % nach schwachem Ausblick",
         vis=dict(icon="factory", head="THYSSENKRUPP", pct=-10.9, arrow="down")),
    dict(say="Der SMI schloss knapp im Minus: null Komma eins null Prozent.",
         show="SMI: −0,10 %",
         vis=dict(tickers=SMI[:1])),
    dict(say="Swiss Re, Givaudan und Logitech legten zu. Alcon fiel nach zwei Abstufungen.",
         show="Swiss Re +1,8 %, Givaudan +1,04 %, Logitech +0,56 % – Alcon −1,78 %",
         vis=dict(tickers=SMI)),
  ]),
  dict(speaker="baer", bg="coins", img="gold bars", particles="coins", lines=[
    dict(say="Gold verlor null Komma sieben Prozent, auf rund dreitausendsiebenhundertsechzig Dollar.",
         show="Gold: −0,68 % auf rund 3'760 $",
         vis=dict(icon="gold", head="GOLD", pct=-0.68, sub="≈ 3'760 $ pro Unze")),
    dict(say="Die Rendite der zehnjährigen US-Staatsanleihen steigt wieder über fünf Prozent.",
         show="Rendite 10-jährige US-Anleihen: wieder über 5 %",
         vis=dict(icon="percent", head="5,02 %", style="gold", sub="Rendite 10-jährige US-Anleihen")),
    dict(say="Und Bitcoin? Heute früh rund siebenundvierzigtausend Dollar.",
         show="Bitcoin heute früh: rund 47'000 $",
         vis=dict(icon="bitcoin", head="≈ 47'000 $", sub="Mittwochmorgen", style="gold")),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="Argus bleibt bei Nvidia auf Kaufen, senkt das Kursziel aber auf hundertfünfundsiebzig Dollar.",
         show="Argus: Nvidia Kaufen, Ziel 175 $ (vorher 220 $)",
         vis=dict(logo="Nvidia", head="NVIDIA: KAUFEN", sub="ARGUS · ZIEL 175 $", style="green")),
    dict(say="Tigress Financial bleibt bei Microsoft auf Kaufen und hebt das Ziel auf siebenhundertzehn Dollar.",
         show="Tigress: Microsoft Kaufen, Ziel 710 $",
         vis=dict(logo="Microsoft", head="MICROSOFT: KAUFEN", sub="TIGRESS · ZIEL 710 $", style="green")),
  ]),
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="JPMorgan bleibt bei Nestlé auf Übergewichten, mit Kursziel hundert Franken.",
         show="JPMorgan: Nestlé Overweight, Ziel 100 CHF",
         vis=dict(head="NESTLÉ: ÜBERGEWICHTEN", sub="JPMORGAN · ZIEL 100 CHF", style="green")),
    dict(say="Bei Hensoldt hebt JPMorgan das Ziel auf hundertfünfzehn Euro, ebenfalls Übergewichten.",
         show="JPMorgan: Hensoldt Overweight, Ziel 115 €",
         vis=dict(head="HENSOLDT: ÜBERGEWICHTEN", sub="JPMORGAN · ZIEL 115 €", style="green")),
    dict(say="Und RBC steigt bei BASF neu ein: Outperform, Kursziel zweiundsechzig Euro.",
         show="RBC: BASF Outperform, Ziel 62 €",
         vis=dict(head="BASF: OUTPERFORM", sub="RBC · ZIEL 62 €", style="green")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="federal reserve building", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Cybersecurity bleibt im Fokus. Die Branche hat Schwung, und die Debatte über KI-Sicherheit geht weiter.",
         show="Cybersecurity im Fokus: Schwung und Debatte über KI-Sicherheit.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Auch Rüstung könnte gefragt sein. JPMorgan zählt Hensoldt zu den Favoriten für zweitausendsiebenundzwanzig.",
         show="Rüstung: JPMorgan zählt Hensoldt zu den Favoriten für 2027.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="federal reserve building", lines=[
    dict(say="Die Risiken: Chip-Aktien könnten weiter unter Druck stehen. In Tokio fiel Tokyo Electron heute früh um fast neun Prozent.",
         show="Chip-Aktien unter Druck: Tokyo Electron heute früh fast −9 %.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Heute läuft auch die Frist für den Nvidia-Bericht ab. Die US-Futures lagen in der Nacht leicht im Minus.",
         show="Heute läuft die Frist für den Nvidia-Bericht ab. US-Futures nachts leicht im Minus.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und wenn die Zinsen weiter steigen, könnten zinssensible Werte leiden.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Der grosse Termin: Heute um zwanzig Uhr entscheidet die Fed. Eine Zinserhöhung gilt als fast sicher.",
         show="Heute 20:00: Zinsentscheid der Fed – Zinserhöhung gilt als fast sicher.",
         vis=dict(icon="calendar", head="HEUTE 20:00", sub="Zinsentscheid der Fed")),
    dict(say="Und am Donnerstag um vierzehn Uhr dreissig kommen die US-Inflationsdaten.",
         show="Donnerstag 14:30: US-Inflation (CPI)",
         vis=dict(icon="calendar", head="DONNERSTAG 14:30", sub="US-Inflationsdaten")),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: rauf!", show="Das war das Börsencockpit. "),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Vorsicht! Das ist keine Anlageberatung. Bis morgen früh.",
         show="Und der Bär sagt: Vorsicht! Keine Anlageberatung. Bis morgen früh."),
  ]),
]
