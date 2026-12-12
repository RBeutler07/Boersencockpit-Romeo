# Börsencockpit – Handelstag Freitag, 11. Dezember 2026 (Ausblick auf Montag, 14. Dezember)
# Format siehe CLAUDE.md und skripte/2026-12-04.py
DATE_LABEL = "11.12.2026"
HOOK = dict(top="FREITAG, 11. DEZEMBER 2026", title=["ÖL −6 %", "CHIPS ZURÜCK"],
            sub="Das war am Freitag an der Börse los")

CHIPS = [("Chip-Index", 4.24, "kein-logo"), ("Broadcom", 8.72), ("Micron", 6.62), ("AMD", 3.15),
         ("Nvidia", 1.56), ("Dell", -8.52)]
OEL = [("Brent", -6.0, "kein-logo"), ("ExxonMobil", -5.22), ("ConocoPhillips", -5.16),
       ("Occidental", -4.99), ("Chevron", -4.6)]
SMI = [("SMI", -0.33, "kein-logo"), ("Lindt", 2.6), ("Alcon", 1.8), ("Swisscom", 1.3),
       ("UBS", -1.2), ("Swiss Life", -3.0), ("Partners Group", -3.1)]
FOKUS_UP = ["AIRLINES", "CHIPS"]
FOKUS_DOWN = ["ÖLKONZERNE", "KRYPTO-AKTIEN"]

SEGMENTS = [
  dict(speaker="bulle", bg="hook", lines=[
    dict(say="Guten Morgen! Der Ölpreis stürzt um sechs Prozent ab, und die Chips sind zurück."),
    dict(say="Hier ist der Bulle mit dem Börsencockpit. Das war am Freitag los."),
  ]),
  dict(speaker="bulle", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Der Nasdaq stieg um eins Komma null neun Prozent.", show="Nasdaq: +1,09 %",
         vis=dict(tickers=[("NASDAQ", 1.09)]), pose="thumb_up"),
    dict(say="Der S&P 500 legte null Komma zwei acht Prozent zu.", show="S&P 500: +0,28 %",
         vis=dict(tickers=[("NASDAQ", 1.09), ("S&P 500", 0.28)])),
    dict(say="Nur der Dow Jones fiel um null Komma drei eins Prozent.", show="Dow Jones: −0,31 %",
         vis=dict(tickers=[("NASDAQ", 1.09), ("S&P 500", 0.28), ("DOW JONES", -0.31)])),
  ]),
  dict(speaker="baer", bg="boerse", img="new york stock exchange facade", lines=[
    dict(say="Schön, Bulle. Aber die Woche? Der S&P 500 verlor drei Komma eins sechs Prozent.",
         show="Wochenbilanz: S&P 500 −3,16 %, Dow −3,48 %, Nasdaq −2,48 %",
         vis=dict(icon="chart_down", head="WOCHE: −3,16 %", sub="S&P 500 · Dow −3,48 %", style="red"), pose="chart_down"),
  ]),
  dict(speaker="bulle", bg="chip", img="computer chip", particles="bits", lines=[
    dict(say="Die Chips haben sich erholt. Der Chip-Index stieg um mehr als vier Prozent.",
         show="Philadelphia-Chip-Index: +4,24 %",
         vis=dict(tickers=CHIPS[:1]), pose="chip"),
    dict(say="Broadcom sprang um fast neun Prozent. Der starke Ausblick für KI-Chips überzeugt die Anleger.",
         show="Broadcom +8,72 %: starker Ausblick für KI-Chips",
         vis=dict(tickers=CHIPS[:2])),
    dict(say="Micron plus sechs Komma sechs Prozent, AMD plus drei Prozent.", show="Micron +6,62 %, AMD +3,15 %",
         vis=dict(tickers=CHIPS[:4])),
    dict(say="Nvidia stieg nur um eins Komma sechs Prozent.", show="Nvidia +1,56 %",
         vis=dict(tickers=CHIPS[:5])),
  ]),
  dict(speaker="baer", bg="chip", img="data center server room", particles="bits", lines=[
    dict(say="Und Dell? Minus achteinhalb Prozent! Sorgen um KI-Server.",
         show="Dell −8,52 %: Sorgen um KI-Server",
         vis=dict(tickers=CHIPS), pose="thumb_down"),
    dict(say="GameStop brach zweistellig ein. Die Firma will bis zu sechshundert Millionen neue Aktien verkaufen.",
         show="GameStop: zweistelliges Minus – bis zu 600 Mio. neue Aktien",
         vis=dict(logo="GameStop", head="GAMESTOP", sub="bis zu 600 Mio. neue Aktien", arrow="down", style="red")),
  ]),
  dict(speaker="baer", bg="coins", img="oil refinery", lines=[
    dict(say="Die grosse Nachricht: der Ölpreis. Brent fiel um sechs Prozent, auf vierundachtzig Dollar siebenundsiebzig.",
         show="Brent: −6,0 % auf 84,77 $ · WTI: −5,75 % auf 77,20 $",
         vis=dict(icon="oil", head="ÖL −6 %", sub="Brent 84,77 $ · tiefster Stand seit August", style="red"), pose="barrel"),
    dict(say="Der Grund: Hoffnung auf ein Ende des Iran-Kriegs. Dazu kommt ein Regierungswechsel in Israel.",
         show="Iran-Abstimmung im US-Repräsentantenhaus · Regierungswechsel in Israel",
         vis=dict(icon="bank", head="HOFFNUNG AUF FRIEDEN", sub="Iran-Abstimmung · Regierungswechsel in Israel", style="navy"), pose="magnifier"),
    dict(say="Das tat den Ölkonzernen weh. ExxonMobil, ConocoPhillips, Occidental und Chevron fielen um rund fünf Prozent.",
         show="ExxonMobil −5,22 %, ConocoPhillips −5,16 %, Occidental −4,99 %, Chevron −4,6 %",
         vis=dict(tickers=OEL), pose="thumb_down"),
  ]),
  dict(speaker="bulle", bg="city", img="airplane airport", lines=[
    dict(say="Schlecht fürs Öl, gut für die Flieger! Weniger Kerosin-Kosten.",
         vis=dict(icon="plane", head="AIRLINES HEBEN AB", style="green"), pose="thumb_up"),
    dict(say="American Airlines stieg um neun Komma drei Prozent. United legte rund elf Prozent zu.",
         show="American Airlines +9,31 % · United Airlines rund +11 %",
         vis=dict(tickers=[("American Airlines", 9.31), ("United Airlines", 11.0)])),
  ]),
  dict(speaker="baer", bg="coins", img="bitcoin coins", particles="coins", lines=[
    dict(say="Bitcoin bleibt schwach. Er notiert unter siebenundvierzigtausend Dollar.",
         show="Bitcoin: unter 47'000 $",
         vis=dict(icon="bitcoin", head="BITCOIN", sub="unter 47'000 $", arrow="down", style="red"), pose="coin"),
    dict(say="Gold kaum verändert, bei rund dreitausendsiebenhundertvierzig Dollar.",
         show="Gold (Februar-Kontrakt): ≈ 3'741 $, kaum verändert",
         vis=dict(icon="gold", head="GOLD ≈ 3'741 $", sub="kaum verändert", style="gold"), pose="goldbar"),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="In Europa ging es abwärts. Der DAX verlor eins Komma eins drei Prozent.",
         show="DAX: −1,13 % auf 25'315,60",
         vis=dict(tickers=[("DAX", -1.13, "kein-logo")]), pose="thumb_down"),
    dict(say="Schlusslicht war die Deutsche Börse mit minus zwei Komma acht Prozent, nach einer gestrichenen Kaufempfehlung.",
         show="Deutsche Börse: −2,8 % (Kepler streicht Kaufempfehlung)",
         vis=dict(tickers=[("DAX", -1.13, "kein-logo"), ("Deutsche Börse", -2.8)])),
    dict(say="Der SMI fiel um null Komma drei drei Prozent, auf vierzehntausendachthundertneunundsechzig Punkte.",
         show="SMI: −0,33 % auf 14'868,78",
         vis=dict(tickers=SMI[:1])),
  ]),
  dict(speaker="bulle", bg="alps", img="zurich", lines=[
    dict(say="Aber die Schokolade hat gehalten! Lindt plus zwei Komma sechs, Alcon und Swisscom im Plus.",
         show="Lindt +2,6 %, Alcon +1,8 %, Swisscom +1,3 %",
         vis=dict(tickers=SMI[:4]), pose="thumb_up"),
  ]),
  dict(speaker="baer", bg="alps", img="zurich", lines=[
    dict(say="Dafür fielen UBS, Swiss Life und Partners Group. Partners Group minus drei Prozent.",
         show="UBS −1,2 %, Swiss Life −3,0 %, Partners Group −3,1 %",
         vis=dict(tickers=SMI)),
  ]),
  # ---------- WAS SAGEN DIE BANKEN? (nur Zitate mit Quelle, alle vom 11.12.2026, dpa-AFX Analyser via finanzen.net) ----------
  dict(speaker="bulle", bg="city", img="bank building", lines=[
    dict(say="Und was sagen die Banken?", vis=dict(icon="magnifier", head="WAS SAGEN DIE BANKEN?")),
    dict(say="JPMorgan bleibt bei Amazon auf Overweight. Kursziel dreihundertfünfundsechzig Dollar.",
         show="JPMorgan: Amazon Overweight, Ziel 365 $",
         vis=dict(logo="Amazon", head="AMAZON: OVERWEIGHT", sub="JPMORGAN · ZIEL 365 $", style="green")),
    dict(say="Auch Meta bleibt laut JPMorgan auf Overweight, mit Ziel siebenhundertfünfundsiebzig Dollar.",
         show="JPMorgan: Meta Overweight, Ziel 775 $",
         vis=dict(logo="Meta", head="META: OVERWEIGHT", sub="JPMORGAN · ZIEL 775 $", style="green")),
    dict(say="Die Deutsche Bank sagt Kaufen bei Siemens Energy. Ziel zweihundertzehn Euro.",
         show="Deutsche Bank: Siemens Energy Buy, Ziel 210 €",
         vis=dict(icon="chart_up", head="SIEMENS ENERGY: KAUFEN", sub="DEUTSCHE BANK · ZIEL 210 €", style="green")),
    dict(say="Und Goldman Sachs bleibt bei Nordex auf Kaufen. Ziel dreiundfünfzig Euro fünfzig.",
         show="Goldman Sachs: Nordex Buy, Ziel 53,50 €",
         vis=dict(icon="chart_up", head="NORDEX: KAUFEN", sub="GOLDMAN · ZIEL 53,50 €", style="green")),
  ]),
  dict(speaker="baer", bg="city", img="chemical plant", lines=[
    dict(say="Jefferies dagegen bleibt bei BASF auf Underperform. Ziel vierundvierzig Euro.",
         show="Jefferies: BASF Underperform, Ziel 44 €",
         vis=dict(icon="factory", head="BASF: UNDERPERFORM", sub="JEFFERIES · ZIEL 44 €", style="red")),
    dict(say="Und K+S ebenfalls Underperform, mit Ziel zehn Euro. Kaum Erholung für die Chemie, sagt Jefferies.",
         show="Jefferies: K+S Underperform, Ziel 10 €",
         vis=dict(icon="factory", head="K+S: UNDERPERFORM", sub="JEFFERIES · ZIEL 10 €", style="red")),
  ]),
  # ---------- AUSBLICK: Was heisst das für Montag? (Szenarien, keine Empfehlung) ----------
  dict(speaker="bulle", bg="fed", img="stock market screen", lines=[
    dict(say="Und was heisst das jetzt für Montag?", vis=dict(icon="magnifier", head="WAS HEISST DAS FÜR MONTAG?")),
    dict(say="Airlines könnten im Fokus bleiben, wenn der Ölpreis tief bleibt.",
         show="Airlines: Öl auf tiefstem Stand seit August",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP[:1], down=[]))),
    dict(say="Auch Chips könnten Rückenwind haben. Broadcom hat mit seinem KI-Ausblick die ganze Branche angeschoben.",
         show="Chips: Chip-Index +4,24 % nach Broadcom-Ausblick",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=[]))),
  ]),
  dict(speaker="baer", bg="fed", img="stock market screen", lines=[
    dict(say="Die Risiken: Ölkonzerne könnten unter Druck bleiben, wenn die Friedenshoffnung weiter wächst.",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN[:1]))),
    dict(say="Und bei Krypto-Aktien ist die Stimmung mies. Der Angst-Index für Krypto steht auf extremer Angst.",
         show="Krypto Fear & Greed Index: „Extreme Fear“",
         vis=dict(head="IM FOKUS", watch=dict(up=FOKUS_UP, down=FOKUS_DOWN))),
    dict(say="Die Termine: Am Donnerstag entscheiden die EZB und die Bank of England über die Zinsen. Am Freitag die Bank of Japan.",
         show="Do 17.12.: EZB (14:15) & Bank of England · Fr 18.12.: Bank of Japan",
         vis=dict(icon="calendar", head="DO: EZB & BOE", sub="Fr: Bank of Japan · grosser Verfall"), pose="calendar"),
    dict(say="Laut einer Reuters-Umfrage erwarten Ökonomen von der EZB eine Erhöhung auf zwei Komma sieben fünf Prozent.",
         show="Reuters-Umfrage: EZB-Einlagesatz 2,50 % → 2,75 % erwartet",
         vis=dict(icon="bank", head="EZB: 2,75 %?", sub="Reuters-Umfrage", style="navy")),
  ]),
  dict(speaker="bulle", bg="outro", lines=[
    dict(say="Das war das Börsencockpit. Der Bulle sagt: Anschnallen, wir heben ab!", show="Das war das Börsencockpit."),
  ]),
  dict(speaker="baer", bg="outro", lines=[
    dict(say="Und der Bär sagt: Erst mal landen! Das ist keine Anlageberatung. Schönes Wochenende und bis Montag früh.",
         show="Und der Bär sagt: Erst mal landen! Keine Anlageberatung. Bis Montag früh."),
  ]),
]
