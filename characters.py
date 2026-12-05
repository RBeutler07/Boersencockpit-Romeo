"""Bär & Stier – eigene Comicfiguren als SVG, gerendert zu PNG-Posen."""
import os
from svgrender import svg_to_png

W, H = 600, 780

def suit(tie, badge):
    return f'''
  <!-- Anzug -->
  <path d="M80 780 Q90 560 210 520 L300 600 L390 520 Q510 560 520 780 Z" fill="#1F2A5A"/>
  <path d="M230 520 L300 640 L370 520 Z" fill="#FFFFFF"/>
  <path d="M300 560 L282 585 L300 700 L318 585 Z" fill="{tie}"/>
  <path d="M286 548 L314 548 L318 585 L282 585 Z" fill="{tie}"/>
  <path d="M210 520 L300 640 L262 760 L200 600 Z" fill="#162048"/>
  <path d="M390 520 L300 640 L338 760 L400 600 Z" fill="#162048"/>
  <rect x="345" y="630" width="92" height="34" rx="6" fill="#FFFFFF" stroke="#C9CCD8" stroke-width="2"/>
  <text x="391" y="654" font-family="Inter" font-weight="800" font-size="19" text-anchor="middle" fill="#1F2A5A">{badge}</text>
'''


def mic(paw):
    return f'''
  <path d="M110 780 Q100 650 160 600 Q195 575 215 600 Q225 625 195 650 Q170 690 180 780 Z" fill="#1F2A5A"/>
  <rect x="168" y="470" width="24" height="125" rx="9" fill="#2B2B2B" transform="rotate(14 180 530)"/>
  <rect x="160" y="512" width="44" height="16" rx="5" fill="#C8102E" transform="rotate(14 182 520)"/>
  <circle cx="195" cy="470" r="38" fill="#3A3A3A" stroke="#1A1A1A" stroke-width="4"/>
  <circle cx="195" cy="470" r="38" fill="url(#grill)"/>
  <ellipse cx="178" cy="585" rx="34" ry="28" fill="{paw}" stroke="#2A1608" stroke-width="4"/>
'''

def defs():
    return '''<defs>
  <pattern id="grill" width="8" height="8" patternUnits="userSpaceOnUse">
    <circle cx="4" cy="4" r="1.6" fill="#6A6A6A"/></pattern>
</defs>'''

def eyes(blink, mood, cy=280):
    out = ''
    for cx in (235, 365):
        if blink:
            out += f'<path d="M{cx-30} {cy} Q{cx} {cy+12} {cx+30} {cy}" stroke="#1A1A1A" stroke-width="7" fill="none" stroke-linecap="round"/>'
        else:
            out += f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="40" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="4"/>'
            out += f'<circle cx="{cx+4}" cy="{cy+6}" r="17" fill="#1A1A1A"/><circle cx="{cx+10}" cy="{cy-2}" r="6" fill="#FFFFFF"/>'
    # Augenbrauen
    if mood == 'happy':
        out += f'<path d="M200 {cy-58} Q235 {cy-78} 268 {cy-60}" stroke="#2A1608" stroke-width="10" fill="none" stroke-linecap="round"/>'
        out += f'<path d="M332 {cy-60} Q365 {cy-78} 400 {cy-58}" stroke="#2A1608" stroke-width="10" fill="none" stroke-linecap="round"/>'
    else:  # besorgt
        out += f'<path d="M200 {cy-52} L268 {cy-68}" stroke="#2A1608" stroke-width="10" stroke-linecap="round"/>'
        out += f'<path d="M332 {cy-68} L400 {cy-52}" stroke="#2A1608" stroke-width="10" stroke-linecap="round"/>'
    return out

def mouth(state, cx, cy, mood):
    if state == 0:
        if mood == 'happy':
            return f'<path d="M{cx-38} {cy} Q{cx} {cy+28} {cx+38} {cy}" stroke="#3A120A" stroke-width="7" fill="none" stroke-linecap="round"/>'
        return f'<path d="M{cx-34} {cy+10} Q{cx} {cy-6} {cx+34} {cy+10}" stroke="#3A120A" stroke-width="7" fill="none" stroke-linecap="round"/>'
    ry = 14 if state == 1 else 26
    return (f'<ellipse cx="{cx}" cy="{cy+ry*0.6}" rx="36" ry="{ry}" fill="#5A1010" stroke="#3A120A" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy+ry*1.1}" rx="20" ry="{max(5, ry*0.4)}" fill="#E5747A"/>')

def bull_mouth(state):
    if state == 0:  # selbstbewusstes Grinsen mit Zähnen
        return ('<path d="M250 448 Q300 486 350 448 Q300 468 250 448 Z" fill="#FFFFFF" stroke="#3A120A" stroke-width="6" stroke-linejoin="round"/>'
                '<path d="M244 444 Q250 438 258 446" stroke="#3A120A" stroke-width="5" fill="none" stroke-linecap="round"/>'
                '<path d="M356 444 Q350 438 342 446" stroke="#3A120A" stroke-width="5" fill="none" stroke-linecap="round"/>')
    ry = 16 if state == 1 else 28
    return (f'<path d="M252 448 Q300 {448+ry*2.2} 348 448 Q300 458 252 448 Z" fill="#5A1010" stroke="#3A120A" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M262 450 Q300 462 338 450 L334 458 Q300 468 266 458 Z" fill="#FFFFFF"/>'
            f'<ellipse cx="300" cy="{448+ry*1.4}" rx="22" ry="{max(5, ry*0.35)}" fill="#E5747A"/>')

def bull(m, blink):
    eye = ''
    for cx in (238, 362):
        if blink:
            eye += f'<path d="M{cx-30} 285 Q{cx} 297 {cx+30} 285" stroke="#1A1A1A" stroke-width="7" fill="none" stroke-linecap="round"/>'
        else:
            eye += (f'<ellipse cx="{cx}" cy="282" rx="32" ry="36" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="4"/>'
                    f'<circle cx="{cx+3}" cy="288" r="16" fill="#1A1A1A"/><circle cx="{cx+9}" cy="281" r="5.5" fill="#FFFFFF"/>'
                    f'<path d="M{cx-33} 272 Q{cx} 246 {cx+33} 272 L{cx+33} 262 Q{cx} 236 {cx-33} 262 Z" fill="#7A3E20"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}
  <defs>
    <linearGradient id="horn" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E9D8B0"/><stop offset="1" stop-color="#FFF8E6"/></linearGradient>
    <radialGradient id="head" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#9C5631"/><stop offset="1" stop-color="#74391C"/></radialGradient>
  </defs>
  <!-- Hörner, kräftig geschwungen -->
  <path d="M175 185 Q95 175 62 95 Q55 70 75 52 Q88 120 150 135 Q185 140 205 135 Z" fill="url(#horn)" stroke="#9C8458" stroke-width="5" stroke-linejoin="round"/>
  <path d="M425 185 Q505 175 538 95 Q545 70 525 52 Q512 120 450 135 Q415 140 395 135 Z" fill="url(#horn)" stroke="#9C8458" stroke-width="5" stroke-linejoin="round"/>
  <path d="M110 150 Q120 160 135 158 M92 128 Q100 140 114 142" stroke="#C9B48A" stroke-width="4" fill="none"/>
  <path d="M490 150 Q480 160 465 158 M508 128 Q500 140 486 142" stroke="#C9B48A" stroke-width="4" fill="none"/>
  <!-- Ohren -->
  <path d="M168 235 Q100 215 70 255 Q110 285 175 270 Z" fill="#7A3E20" stroke="#4A230F" stroke-width="5"/>
  <path d="M160 245 Q115 238 98 256 Q125 270 162 262 Z" fill="#E9A2A0"/>
  <path d="M432 235 Q500 215 530 255 Q490 285 425 270 Z" fill="#7A3E20" stroke="#4A230F" stroke-width="5"/>
  <path d="M440 245 Q485 238 502 256 Q475 270 438 262 Z" fill="#E9A2A0"/>
  {suit('#1E9E5A', 'BULLE')}
  <!-- Kopf: breiter, kantiger Schädel -->
  <path d="M155 215 Q150 120 300 112 Q450 120 445 215 Q448 300 432 370 Q415 505 300 512 Q185 505 168 370 Q152 300 155 215 Z" fill="url(#head)" stroke="#4A230F" stroke-width="5"/>
  <!-- Stirnlocke -->
  <path d="M240 130 Q248 85 285 105 Q300 70 318 104 Q352 85 360 130 Q330 118 300 140 Q270 118 240 130 Z" fill="#4A230F"/>
  <!-- Blesse -->
  <path d="M285 150 Q300 140 315 150 L308 320 Q300 330 292 320 Z" fill="#F0D9C2" opacity="0.9"/>
  {eye}
  <!-- Schnauze -->
  <ellipse cx="300" cy="418" rx="132" ry="86" fill="#EBC0A2" stroke="#4A230F" stroke-width="5"/>
  <ellipse cx="270" cy="385" rx="55" ry="22" fill="#FFFFFF" opacity="0.25"/>
  <ellipse cx="250" cy="398" rx="17" ry="23" fill="#4A230F" transform="rotate(-12 250 398)"/>
  <ellipse cx="350" cy="398" rx="17" ry="23" fill="#4A230F" transform="rotate(12 350 398)"/>
  <!-- Nasenring -->
  <path d="M282 410 Q282 440 300 440 Q318 440 318 410" stroke="#E2B13C" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M286 414 Q287 434 300 434" stroke="#FFE08A" stroke-width="2.5" fill="none"/>
  {bull_mouth(m)}
  {mic('#7A3E20')}
</svg>'''

def bear(m, blink):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}
  <!-- Ohren -->
  <circle cx="160" cy="140" r="62" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  <circle cx="160" cy="140" r="34" fill="#D9A877"/>
  <circle cx="440" cy="140" r="62" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  <circle cx="440" cy="140" r="34" fill="#D9A877"/>
  {suit('#C8102E', 'BÄR')}
  <!-- Kopf -->
  <ellipse cx="300" cy="320" rx="175" ry="190" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  {eyes(blink, 'worried')}
  <!-- Schnauze -->
  <ellipse cx="300" cy="420" rx="108" ry="78" fill="#D9A877" stroke="#3E230F" stroke-width="5"/>
  <path d="M262 368 Q300 350 338 368 Q330 400 300 408 Q270 400 262 368 Z" fill="#1A1A1A"/>
  <ellipse cx="288" cy="368" rx="9" ry="5" fill="#666"/>
  {mouth(m, 300, 440, 'worried')}
  {mic('#6B4226')}
</svg>'''

# ======================= Teile für flüssige Animation =======================
# Jede Figur besteht aus 3 Ebenen auf derselben 600x780-Leinwand:
#   body  = Anzug (hinten)         head = Kopf mit Ausdruck + Mund (dreht/nickt)
#   front = Mikrofon-Arm + Gesten-Arm (vorne)
SLEEVE, SLEEVE_D = "#1F2A5A", "#101838"
GESTURES = ("rest", "point", "open", "thumb_up", "thumb_down", "paper")
# Gegenstände in der Hand (bildlich zum Thema): Name -> SVG, gezeichnet um die Hand bei (522, 585)
O = 'stroke="#2A1608" stroke-width="5" stroke-linejoin="round"'
PROPS = {
    "newspaper": f'''<g transform="rotate(-8 520 470)">
      <rect x="430" y="380" width="180" height="200" rx="6" fill="#F5F1E6" {O}/>
      <rect x="442" y="392" width="156" height="34" fill="#1F2A5A"/>
      <text x="520" y="418" font-family="Inter" font-weight="800" font-size="26" text-anchor="middle" fill="#FFFFFF">NEWS</text>
      <rect x="446" y="440" width="66" height="50" fill="#C9CCD8"/>
      {"".join(f'<path d="M524 {y} L594 {y}" stroke="#7A8098" stroke-width="6" stroke-linecap="round"/>' for y in (446, 464, 482))}
      {"".join(f'<path d="M446 {y} L594 {y}" stroke="#7A8098" stroke-width="6" stroke-linecap="round"/>' for y in (508, 526, 544, 562))}
    </g>''',
    "chain": "".join(
        f'<g transform="rotate({a} {x} {y})"><rect x="{x - 34}" y="{y - 20}" width="68" height="40" rx="20" fill="none" stroke="#7A5A0A" stroke-width="20"/>'
        f'<rect x="{x - 34}" y="{y - 20}" width="68" height="40" rx="20" fill="none" stroke="#E9B930" stroke-width="13"/>'
        f'<rect x="{x - 30}" y="{y - 17}" width="60" height="16" rx="8" fill="none" stroke="#FFF0A8" stroke-width="3"/></g>'
        for x, y, a in ((506, 548, -60), (530, 494, 30), (554, 440, -60), (578, 386, 30))),
    "coin": f'''<circle cx="522" cy="470" r="78" fill="#F7B731" {O}/>
      <circle cx="522" cy="470" r="60" fill="none" stroke="#C98A12" stroke-width="6"/>
      <text x="522" y="502" font-family="Inter" font-weight="800" font-size="92" text-anchor="middle" fill="#C98A12">B</text>
      <path d="M508 412 L508 528 M536 412 L536 528" stroke="#C98A12" stroke-width="7"/>
      <path d="M478 430 Q495 412 515 410" stroke="#FFF3C4" stroke-width="7" fill="none" stroke-linecap="round"/>''',
    "gavel": f'''<g transform="rotate(-35 522 500)">
      <rect x="508" y="440" width="28" height="170" rx="10" fill="#A0652E" {O}/>
      <rect x="452" y="372" width="140" height="70" rx="14" fill="#7A4520" {O}/>
      <rect x="440" y="380" width="22" height="54" rx="6" fill="#C9A060" {O}/>
      <rect x="582" y="380" width="22" height="54" rx="6" fill="#C9A060" {O}/>
      <path d="M470 388 L570 388" stroke="#A86A38" stroke-width="6" stroke-linecap="round"/></g>''',
    "camera": f'''<rect x="420" y="420" width="190" height="120" rx="16" fill="#3A3F4A" {O}/>
      <rect x="468" y="384" width="90" height="40" rx="8" fill="#2B2F38" {O}/>
      <circle cx="430" cy="480" r="46" fill="#2B2F38" {O}/><circle cx="430" cy="480" r="28" fill="#5A7CC8"/>
      <circle cx="420" cy="470" r="9" fill="#C8D8FF"/>
      <circle cx="588" cy="442" r="9" fill="#E53935"/>
      <rect x="520" y="456" width="70" height="40" rx="6" fill="#20232A"/>''',
    "chip": f'''<rect x="450" y="400" width="144" height="144" rx="14" fill="#2B2B3A" {O}/>
      {"".join(f'<path d="M{x} 384 L{x} 400 M{x} 544 L{x} 560" stroke="#B8BCC8" stroke-width="8" stroke-linecap="round"/>' for x in (478, 506, 534, 562))}
      {"".join(f'<path d="M434 {y} L450 {y} M594 {y} L610 {y}" stroke="#B8BCC8" stroke-width="8" stroke-linecap="round"/>' for y in (428, 456, 484, 512))}
      <rect x="482" y="432" width="80" height="80" rx="8" fill="#3BB273"/>
      <path d="M496 446 L548 446 L548 498 L496 498 Z" fill="none" stroke="#1E7A4A" stroke-width="5"/>''',
    "goldbar": f'''<path d="M440 520 L470 430 L590 430 L620 520 Z" fill="#F2B526" {O}/>
      <path d="M470 430 L590 430 L578 470 L482 470 Z" fill="#FFD95A"/>
      <path d="M486 448 L540 448" stroke="#FFF3C4" stroke-width="7" stroke-linecap="round"/>''',
    "barrel": f'''<rect x="452" y="380" width="140" height="190" rx="18" fill="#2F3B52" {O}/>
      <path d="M452 430 L592 430 M452 520 L592 520" stroke="#1A2233" stroke-width="8"/>
      <path d="M522 448 Q500 478 500 492 A22 22 0 0 0 544 492 Q544 478 522 448 Z" fill="#F5C542"/>''',
    "money": "".join(
        f'<g transform="rotate({a} 522 480)"><rect x="430" y="{y}" width="184" height="96" rx="10" fill="#6CC07A" {O}/>'
        f'<circle cx="522" cy="{y + 48}" r="28" fill="#A8E0B0" stroke="#2E7D3A" stroke-width="4"/>'
        f'<text x="522" y="{y + 64}" font-family="Inter" font-weight="800" font-size="44" text-anchor="middle" fill="#2E7D3A">$</text></g>'
        for y, a in ((430, -14), (420, -4), (410, 8))),
    "phone": f'''<rect x="470" y="360" width="104" height="196" rx="18" fill="#22252E" {O}/>
      <rect x="480" y="378" width="84" height="150" rx="6" fill="#DCEBFF"/>
      <path d="M488 500 L508 474 L526 488 L556 440" stroke="#16A34A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>''',
    "magnifier": f'''<path d="M560 520 L620 600" stroke="#2A1608" stroke-width="30" stroke-linecap="round"/>
      <path d="M560 520 L620 600" stroke="#7A4A20" stroke-width="20" stroke-linecap="round"/>
      <circle cx="520" cy="460" r="76" fill="#DDEFFF" fill-opacity="0.75" stroke="#3A3F5A" stroke-width="16"/>
      <path d="M480 430 Q495 410 518 404" stroke="#FFFFFF" stroke-width="9" fill="none" stroke-linecap="round"/>''',
    "calendar": f'''<rect x="440" y="390" width="164" height="160" rx="12" fill="#FFFFFF" {O}/>
      <rect x="440" y="390" width="164" height="44" rx="12" fill="#E53935"/><rect x="440" y="420" width="164" height="14" fill="#E53935"/>
      <path d="M476 378 L476 404 M568 378 L568 404" stroke="#3A3F5A" stroke-width="10" stroke-linecap="round"/>
      {"".join(f'<rect x="{x}" y="{y}" width="26" height="22" rx="4" fill="#C9CCD8"/>' for x in (458, 496, 534, 572) for y in (450, 484, 516) if x < 590)}
      <rect x="534" y="484" width="26" height="22" rx="4" fill="#E53935"/>''',
    "megaphone": f'''<path d="M470 470 L590 400 L590 560 Z" fill="#F7B731" {O}/>
      <rect x="440" y="452" width="40" height="40" rx="8" fill="#E53935" {O}/>
      <path d="M612 440 Q632 480 612 520 M630 420 Q660 480 630 540" stroke="#2A1608" stroke-width="6" fill="none" stroke-linecap="round"/>''',
    "chart_up": f'''<rect x="430" y="380" width="180" height="150" rx="10" fill="#FFFFFF" {O}/>
      <path d="M452 500 L496 462 L528 482 L586 412" stroke="#16A34A" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M560 408 L592 406 L590 438" stroke="#16A34A" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>''',
    "chart_down": f'''<rect x="430" y="380" width="180" height="150" rx="10" fill="#FFFFFF" {O}/>
      <path d="M452 410 L496 446 L528 428 L586 500" stroke="#DC2626" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M558 502 L590 504 L590 472" stroke="#DC2626" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>''',
}


def prop_arm(prop, paw):
    """Arm hält einen Gegenstand vor der Brust."""
    # Gegenstand etwas kleiner und nach innen, damit er nicht am Bildrand abgeschnitten wird
    return ('<g transform="translate(-34 0) translate(522 585) scale(0.84) translate(-522 -585)">' +
            _sleeve("M472 760 Q526 700 524 612") + PROPS[prop] +
            f'<ellipse cx="522" cy="585" rx="42" ry="36" fill="{paw}" stroke="#2A1608" stroke-width="5"/>'
            f'<path d="M496 572 Q522 562 548 572" stroke="#2A1608" stroke-width="4" fill="none"/></g>')
MOODS = {"bulle": ("cool", "happy", "surprised"), "baer": ("worried", "happy", "surprised")}


def _svg(inner, extra_defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}{extra_defs}{inner}</svg>'


def _sleeve(d):
    return (f'<path d="{d}" stroke="{SLEEVE_D}" stroke-width="78" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{SLEEVE}" stroke-width="66" fill="none" stroke-linecap="round"/>')


def gesture_arm(g, paw):
    o = 'stroke="#2A1608" stroke-width="5"'
    if g == "rest":
        return '<path d="M446 566 Q506 596 506 780 L446 780 Q452 668 436 610 Z" fill="#1F2A5A"/>'
    if g == "point":   # Zeigefinger nach oben ("Achtung!")
        return (_sleeve("M472 720 Q520 610 512 430") +
                f'<rect x="498" y="300" width="30" height="86" rx="15" fill="{paw}" {o}/>'
                f'<ellipse cx="512" cy="410" rx="40" ry="36" fill="{paw}" {o}/>'
                f'<path d="M490 400 Q512 392 534 400" stroke="#2A1608" stroke-width="4" fill="none"/>')
    if g == "open":    # offene Hand, erklärend
        fingers = "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="22" fill="{paw}" {o} transform="rotate({r} {x} {y})"/>'
                          for x, y, r in ((500, 470, -20), (524, 462, -5), (548, 466, 10), (568, 480, 25)))
        return (_sleeve("M472 720 Q500 640 522 548") + fingers +
                f'<ellipse cx="532" cy="515" rx="44" ry="38" fill="{paw}" {o}/>')
    if g == "thumb_up":
        return (_sleeve("M472 720 Q505 645 516 545") +
                f'<rect x="500" y="420" width="30" height="80" rx="15" fill="{paw}" {o}/>'
                f'<rect x="478" y="478" width="76" height="70" rx="26" fill="{paw}" {o}/>'
                f'<path d="M482 500 L552 500 M482 522 L552 522" stroke="#2A1608" stroke-width="4"/>')
    if g == "thumb_down":
        return (_sleeve("M472 720 Q505 640 516 520") +
                f'<rect x="500" y="548" width="30" height="80" rx="15" fill="{paw}" {o}/>'
                f'<rect x="478" y="486" width="76" height="70" rx="26" fill="{paw}" {o}/>'
                f'<path d="M482 508 L552 508 M482 530 L552 530" stroke="#2A1608" stroke-width="4"/>')
    if g == "paper":   # hält ein Blatt (Bericht, Zahlen)
        lines = "".join(f'<path d="M{455} {y} L{548} {y - 14}" stroke="#9AA0B8" stroke-width="6" stroke-linecap="round"/>'
                        for y in range(492, 600, 22))
        return (_sleeve("M472 720 Q470 640 478 590") +
                '<path d="M432 470 L560 450 L582 610 L454 632 Z" fill="#FFFFFF" stroke="#3A3F5A" stroke-width="5" stroke-linejoin="round"/>' +
                lines + f'<ellipse cx="470" cy="600" rx="34" ry="30" fill="{paw}" {o}/>')
    return ""


def _brows(mood, l=(200, 268), r=(332, 400), cy=280, col="#2A1608"):
    if mood == "happy":
        return (f'<path d="M{l[0]} {cy-58} Q{sum(l)/2} {cy-80} {l[1]} {cy-60}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M{r[0]} {cy-60} Q{sum(r)/2} {cy-80} {r[1]} {cy-58}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if mood == "surprised":
        return (f'<path d="M{l[0]} {cy-72} Q{sum(l)/2} {cy-98} {l[1]} {cy-76}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<path d="M{r[0]} {cy-76} Q{sum(r)/2} {cy-98} {r[1]} {cy-72}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    if mood == "worried":
        return (f'<path d="M{l[0]} {cy-52} L{l[1]} {cy-68}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M{r[0]} {cy-68} L{r[1]} {cy-52}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')
    return ""


def _eyes(blink, mood, xs, cy, rx, ry, lids=None):
    out = ""
    big = mood == "surprised"
    for cx in xs:
        if blink:
            out += f'<path d="M{cx-30} {cy} Q{cx} {cy+12} {cx+30} {cy}" stroke="#1A1A1A" stroke-width="7" fill="none" stroke-linecap="round"/>'
            continue
        out += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + (4 if big else 0)}" ry="{ry + (6 if big else 0)}" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="4"/>'
        pr = 12 if big else 17
        out += f'<circle cx="{cx+4}" cy="{cy+4}" r="{pr}" fill="#1A1A1A"/><circle cx="{cx+9}" cy="{cy-3}" r="5.5" fill="#FFFFFF"/>'
        if lids and mood == "cool":   # Bulle: halb geschlossene, selbstbewusste Lider
            out += f'<path d="M{cx-33} {cy-10} Q{cx} {cy-36} {cx+33} {cy-10} L{cx+33} {cy-20} Q{cx} {cy-46} {cx-33} {cy-20} Z" fill="{lids}"/>'
    return out


def bull_head(m, blink, mood):
    mouth_ = bull_mouth(m) if not (m == 0 and mood == "surprised") else \
        '<ellipse cx="300" cy="462" rx="22" ry="18" fill="#5A1010" stroke="#3A120A" stroke-width="5"/>'
    return _svg(f'''
  <path d="M175 185 Q95 175 62 95 Q55 70 75 52 Q88 120 150 135 Q185 140 205 135 Z" fill="url(#horn)" stroke="#9C8458" stroke-width="5" stroke-linejoin="round"/>
  <path d="M425 185 Q505 175 538 95 Q545 70 525 52 Q512 120 450 135 Q415 140 395 135 Z" fill="url(#horn)" stroke="#9C8458" stroke-width="5" stroke-linejoin="round"/>
  <path d="M110 150 Q120 160 135 158 M92 128 Q100 140 114 142" stroke="#C9B48A" stroke-width="4" fill="none"/>
  <path d="M490 150 Q480 160 465 158 M508 128 Q500 140 486 142" stroke="#C9B48A" stroke-width="4" fill="none"/>
  <path d="M168 235 Q100 215 70 255 Q110 285 175 270 Z" fill="#7A3E20" stroke="#4A230F" stroke-width="5"/>
  <path d="M160 245 Q115 238 98 256 Q125 270 162 262 Z" fill="#E9A2A0"/>
  <path d="M432 235 Q500 215 530 255 Q490 285 425 270 Z" fill="#7A3E20" stroke="#4A230F" stroke-width="5"/>
  <path d="M440 245 Q485 238 502 256 Q475 270 438 262 Z" fill="#E9A2A0"/>
  <path d="M155 215 Q150 120 300 112 Q450 120 445 215 Q448 300 432 370 Q415 505 300 512 Q185 505 168 370 Q152 300 155 215 Z" fill="url(#head)" stroke="#4A230F" stroke-width="5"/>
  <path d="M240 130 Q248 85 285 105 Q300 70 318 104 Q352 85 360 130 Q330 118 300 140 Q270 118 240 130 Z" fill="#4A230F"/>
  <path d="M285 150 Q300 140 315 150 L308 320 Q300 330 292 320 Z" fill="#F0D9C2" opacity="0.9"/>
  {_eyes(blink, mood, (238, 362), 282, 32, 36, lids="#7A3E20")}
  {_brows(mood, (206, 270), (330, 394), 282, "#4A230F") if mood != "cool" else ""}
  <ellipse cx="300" cy="418" rx="132" ry="86" fill="#EBC0A2" stroke="#4A230F" stroke-width="5"/>
  <ellipse cx="270" cy="385" rx="55" ry="22" fill="#FFFFFF" opacity="0.25"/>
  <ellipse cx="250" cy="398" rx="17" ry="23" fill="#4A230F" transform="rotate(-12 250 398)"/>
  <ellipse cx="350" cy="398" rx="17" ry="23" fill="#4A230F" transform="rotate(12 350 398)"/>
  <path d="M282 410 Q282 440 300 440 Q318 440 318 410" stroke="#E2B13C" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M286 414 Q287 434 300 434" stroke="#FFE08A" stroke-width="2.5" fill="none"/>
  {mouth_}''', '''<defs>
    <linearGradient id="horn" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E9D8B0"/><stop offset="1" stop-color="#FFF8E6"/></linearGradient>
    <radialGradient id="head" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#9C5631"/><stop offset="1" stop-color="#74391C"/></radialGradient>
  </defs>''')


def bear_head(m, blink, mood):
    if m == 0 and mood == "happy":
        mouth_ = mouth(0, 300, 440, "happy")
    elif m == 0 and mood == "surprised":
        mouth_ = '<ellipse cx="300" cy="458" rx="18" ry="16" fill="#5A1010" stroke="#3A120A" stroke-width="5"/>'
    else:
        mouth_ = mouth(m, 300, 440, "worried")
    return _svg(f'''
  <circle cx="160" cy="140" r="62" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  <circle cx="160" cy="140" r="34" fill="#D9A877"/>
  <circle cx="440" cy="140" r="62" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  <circle cx="440" cy="140" r="34" fill="#D9A877"/>
  <ellipse cx="300" cy="320" rx="175" ry="190" fill="#6B4226" stroke="#3E230F" stroke-width="5"/>
  {_eyes(blink, mood, (235, 365), 280, 34, 40)}
  {_brows(mood)}
  <ellipse cx="300" cy="420" rx="108" ry="78" fill="#D9A877" stroke="#3E230F" stroke-width="5"/>
  <path d="M262 368 Q300 350 338 368 Q330 400 300 408 Q270 400 262 368 Z" fill="#1A1A1A"/>
  <ellipse cx="288" cy="368" rx="9" ry="5" fill="#666"/>
  {mouth_}''')


def render_parts(outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts')):
    """-> parts/{name}_body.png, {name}_front_{gesture}.png, {name}_head_{mood}_m{0-2}_b{0,1}.png (doppelte Auflösung)"""
    os.makedirs(outdir, exist_ok=True)
    kw = dict(width=W * 2, height=H * 2)
    for name, tie, badge, paw, head in (("bulle", "#1E9E5A", "BULLE", "#7A3E20", bull_head),
                                        ("baer", "#C8102E", "BÄR", "#6B4226", bear_head)):
        svg_to_png(_svg(suit(tie, badge)), f"{outdir}/{name}_body.png", **kw)
        for g in GESTURES:
            svg_to_png(_svg(gesture_arm(g, paw) + mic(paw)), f"{outdir}/{name}_front_{g}.png", **kw)
        for pr in PROPS:
            svg_to_png(_svg(prop_arm(pr, paw) + mic(paw)), f"{outdir}/{name}_front_{pr}.png", **kw)
        for mood in MOODS[name]:
            for m in (0, 1, 2):
                for b in (0, 1):
                    svg_to_png(head(m, b, mood), f"{outdir}/{name}_head_{mood}_m{m}_b{b}.png", **kw)


def render(outdir=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'poses')):
    os.makedirs(outdir, exist_ok=True)
    for name, fn in (('bulle', bull), ('baer', bear)):
        for m in (0, 1, 2):
            for b in (0, 1):
                svg_to_png(fn(m, b), f'{outdir}/{name}_m{m}_b{b}.png', width=W * 2, height=H * 2)  # doppelte Auflösung = scharf

if __name__ == '__main__':
    render()
    render_parts()
