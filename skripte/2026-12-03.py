# Börsencockpit – Handelstag Donnerstag, 3. Dezember 2026
# Format siehe CLAUDE.md:
#   say  = was gesprochen wird. Englische Namen im Original (S&P 500, Wall Street, Cybersecurity) – die Stimme spricht sie englisch.
#   show = Untertitel (optional, sonst = say).  vis = was oben eingeblendet wird (Symbol + Schlagzeile), kommt mit Sound.
DATE_LABEL = "03.12.2026"
HOOK = dict(top="DONNERSTAG, 3. DEZEMBER 2026", title=["BITCOIN-CRASH", "& CYBER-RALLY"], sub="Das war gestern an der Börse los")

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Bitcoin crasht um zwölf Prozent – und Cybersecurity-Aktien explodieren.",
         show="Guten Morgen! Bitcoin crasht um 12 % – und Cybersecurity-Aktien explodieren."),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das ist gestern passiert.",
         show="Hier ist der Bulle mit dem Börsencockpit. Das ist gestern passiert."),
  ]),
  dict(speaker="bulle", bg="boerse", lines=[
    dict(say="Die Wall Street hat sich wacker gehalten.", vis=dict(icon="flag_us", head="WALL STREET", sub="Schluss am Donnerstag")),
    dict(say="Der S&P 500 schloss mit plus null Komma null sechs Prozent.", show="S&P 500: +0,06 %",
         vis=dict(tickers=[("S&P 500", 0.06)])),
    dict(say="Der Nasdaq legte null Komma drei vier Prozent zu.", show="Nasdaq: +0,34 %",
         vis=dict(tickers=[("S&P 500", 0.06), ("NASDAQ", 0.34)])),
    dict(say="Nur der Dow Jones fiel um null Komma zwei Prozent.", show="Nur der Dow Jones fiel um 0,2 %.",
         vis=dict(tickers=[("S&P 500", 0.06), ("NASDAQ", 0.34), ("DOW JONES", -0.20)])),
    dict(say="Damit ist seine Serie von sieben Gewinntagen vorbei.", show="Seine Serie von 7 Gewinntagen ist vorbei.",
         vis=dict(icon="cross", head="7 TAGE SERIE", sub="beendet", style="red")),
  ]),
  dict(speaker="baer", bg="coins", particles="coins", lines=[
    dict(say="Moment mal, Bulle! Jetzt bin ich dran.", vis=dict(icon="megaphone", head="MOMENT MAL!")),
    dict(say="Bitcoin ist gestern um rund zwölf Prozent eingebrochen.", show="Bitcoin ist um rund 12 % eingebrochen.",
         vis=dict(icon="bitcoin", head="BITCOIN", pct=-11.95, arrow="down")),
    dict(say="Auf unter einundfünfzigtausend Dollar.", show="Auf unter 51'000 Dollar.",
         vis=dict(icon="bitcoin", head="< 51'000 $", style="red", sub="Schlusskurs Donnerstag")),
    dict(say="Das ist der tiefste Stand seit August zweitausendvierundzwanzig.", show="Der tiefste Stand seit August 2024.",
         vis=dict(icon="chart_down", head="TIEFSTER STAND", sub="seit August 2024")),
  ]),
  dict(speaker="baer", bg="city", particles="bits", lines=[
    dict(say="Der Auslöser? Eine Warnung der NSA – zusammen mit zwei weiteren US-Behörden.",
         show="Der Auslöser? Eine Warnung der NSA – zusammen mit zwei weiteren US-Behörden.",
         vis=dict(icon="warning", head="NSA-WARNUNG", sub="+ zwei weitere US-Behörden")),
    dict(say="KI-Firmen hätten Schwachstellen in einem Teil der heutigen Verschlüsselung gefunden.",
         vis=dict(icon="lock_broken", head="VERSCHLÜSSELUNG", sub="KI findet Schwachstellen")),
    dict(say="Wichtige Systeme sollen so schnell wie möglich auf quantensichere Verschlüsselung umsteigen.",
         vis=dict(icon="shield", head="QUANTENSICHER", sub="so schnell wie möglich umsteigen")),
    dict(say="Eine akute Gefahr gebe es zwar nicht.", vis=dict(icon="check", head="KEINE AKUTE GEFAHR", style="green")),
    dict(say="Trotzdem verlor der Kryptomarkt rund hundertneunzig Milliarden Dollar an Wert.",
         show="Trotzdem verlor der Kryptomarkt rund 190 Milliarden Dollar.",
         vis=dict(icon="fire", head="−190 MRD. $", style="gold", sub="Krypto-Marktwert an einem Tag")),
  ]),
  dict(speaker="baer", bg="boerse", lines=[
    dict(say="Das traf auch Bitcoin-Aktien. Strategy, die Firma mit den meisten Bitcoin, verlor über fünfzehn Prozent.",
         show="Strategy, die Firma mit den meisten Bitcoin, verlor über 15 %.",
         vis=dict(icon="chart_down", head="STRATEGY", pct=-15.49, arrow="down")),
    dict(say="Im DAX war die Deutsche Börse mit minus drei Komma fünf Prozent das Schlusslicht.",
         show="Im DAX war die Deutsche Börse mit −3,5 % das Schlusslicht.",
         vis=dict(tickers=[("DEUTSCHE BÖRSE", -3.5), ("DEUTSCHE BANK", -2.5)])),
  ]),
  dict(speaker="bulle", bg="city", lines=[
    dict(say="Danke, Bär. Jetzt wieder gute Nachrichten!", vis=dict(icon="party", head="GUTE NEWS!", style="green")),
    dict(say="Wo Angst ist, gibt es Gewinner: Cybersecurity-Aktien sind regelrecht explodiert.",
         show="Wo Angst ist, gibt es Gewinner: Cybersecurity-Aktien sind explodiert.",
         vis=dict(icon="shield", head="CYBERSECURITY", style="green", sub="die Gewinner des Tages")),
    dict(say="Palo Alto Networks stieg um über vierzehn Prozent.", show="Palo Alto Networks: über +14 %",
         vis=dict(icon="rocket", head="PALO ALTO", pct=14.17, arrow="up")),
    dict(say="Und Secunet aus Deutschland sogar um fünfzehn Komma vier Prozent.", show="Secunet sogar +15,4 %",
         vis=dict(icon="trophy", head="SECUNET", pct=15.4, arrow="up")),
  ]),
  dict(speaker="bulle", bg="chip", lines=[
    dict(say="Auch Chip-Aktien waren gefragt. Der Halbleiter-Index stieg um drei Komma neun Prozent.",
         show="Chip-Aktien gefragt: Halbleiter-Index +3,9 %",
         vis=dict(icon="chip", head="CHIP-INDEX", pct=3.9, arrow="up")),
    dict(say="AMD sogar um sieben Komma zwei Prozent.", show="AMD sogar +7,2 %",
         vis=dict(tickers=[("CHIP-INDEX", 3.9), ("AMD", 7.2)])),
    dict(say="Nur Nvidia fiel um null Komma acht Prozent.", show="Nur Nvidia fiel um 0,8 %.",
         vis=dict(tickers=[("CHIP-INDEX", 3.9), ("AMD", 7.2), ("NVIDIA", -0.8)])),
    dict(say="Chef Jensen Huang musste vor dem US-Senat zu Exportkontrollen aussagen.",
         vis=dict(icon="bank", head="US-SENAT", sub="Anhörung zu Exportkontrollen")),
  ]),
  dict(speaker="bulle", bg="alps", lines=[
    dict(say="Und Europa? Der DAX blieb mit plus null Komma null vier Prozent fast unverändert.",
         show="Und Europa? Der DAX blieb mit +0,04 % fast unverändert.",
         vis=dict(icon="flag_de", head="DAX", pct=0.04, sub="25'812 Punkte")),
    dict(say="Der SMI schloss null Komma eins neun Prozent tiefer, bei fünfzehntausendeinhundertneunundzwanzig Punkten.",
         show="Der SMI schloss 0,19 % tiefer bei 15'129 Punkten.",
         vis=dict(icon="flag_ch", head="SMI", pct=-0.19, sub="15'129 Punkte")),
  ]),
  dict(speaker="bulle", bg="boerse", lines=[
    dict(say="Öl wurde deutlich billiger: WTI fiel um drei Komma sechs Prozent auf rund fünfundachtzig Dollar.",
         show="Öl wurde billiger: WTI fiel um 3,6 % auf rund 85 Dollar.",
         vis=dict(icon="oil", head="ÖL (WTI)", pct=-3.6, sub="≈ 85 $ pro Fass")),
    dict(say="Zehnjährige US-Staatsanleihen rentierten bei fünf Komma null acht Prozent.",
         show="Zehnjährige US-Staatsanleihen rentierten bei 5,08 %.",
         vis=dict(icon="percent", head="5,08 %", style="gold", sub="Rendite 10-jährige US-Anleihen")),
  ]),
  # ---------- AUSBLICK: Was heisst das für heute? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", lines=[
    dict(say="Und was heisst das jetzt für heute?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR HEUTE?")),
    dict(say="Nach der Rally könnten Cybersecurity-Aktien weiter im Fokus stehen. Auch Chip-Aktien hatten gestern Rückenwind.",
         show="Cybersecurity-Aktien könnten im Fokus bleiben. Auch Chip-Aktien hatten Rückenwind.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=["CYBERSECURITY", "CHIP-AKTIEN"], down=[]))),
  ]),
  dict(speaker="baer", bg="fed", lines=[
    dict(say="Und auf der anderen Seite: Stabilisiert sich Bitcoin nicht, könnten Krypto-Aktien wie Strategy weiter unter Druck bleiben.",
         show="Stabilisiert sich Bitcoin nicht, könnten Krypto-Aktien wie Strategy unter Druck bleiben.",
         vis=dict(head="HEUTE IM FOKUS", watch=dict(up=["CYBERSECURITY", "CHIP-AKTIEN"], down=["KRYPTO-AKTIEN", "STRATEGY"]))),
    dict(say="Der wichtigste Termin: Heute Nachmittag kommt der US-Arbeitsmarktbericht. Der kann alles nochmal drehen.",
         show="Wichtigster Termin: heute Nachmittag der US-Arbeitsmarktbericht. Der kann alles drehen.",
         vis=dict(icon="people", head="HEUTE 14:30", sub="US-Arbeitsmarktbericht")),
    dict(say="Und am achten und neunten Dezember tagt die US-Notenbank Fed. Der Markt rechnet mit einer Zinserhöhung.",
         show="Am 8./9. Dezember tagt die Fed. Der Markt rechnet mit einer Zinserhöhung.",
         vis=dict(icon="calendar", head="8./9. DEZEMBER", sub="Zinsentscheid der Fed")),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: rauf!",
         show="Das war das Börsencockpit. "),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Vorsicht! Das ist keine Anlageberatung. Bis morgen früh um sechs.",
         show="Und der Bär sagt: Vorsicht! Keine Anlageberatung. Bis morgen um 6."),
  ]),
]
