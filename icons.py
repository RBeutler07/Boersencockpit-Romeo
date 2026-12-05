"""Eigene Comic-Symbole (dicke Kontur, flache Farben) -> icons/*.png (400x400).
Keine fremden Logos! Firmen nur als Text. Aufruf: python icons.py
"""
import os
from svgrender import svg_to_png

HERE = os.path.dirname(os.path.abspath(__file__))
K = "#1B1B2F"   # Kontur
SW = 9          # Strichstärke


def wrap(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 200 200">'
            f'<g stroke="{K}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>')


def txt(x, y, s, size, fill="#FFFFFF", anchor="middle"):
    return (f'<text x="{x}" y="{y}" font-family="Anton, Impact, Arial Black" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill}" stroke="none">{s}</text>')


ICONS = {
    "bitcoin": '<circle cx="100" cy="100" r="78" fill="#F7931A"/><circle cx="100" cy="100" r="60" fill="#FFA940" stroke="none"/>'
               '<g transform="rotate(14 100 100)"><path d="M88 52 V148 M108 52 V148" stroke="#FFFFFF" stroke-width="9"/>'
               + txt(100, 135, "B", 92) + '</g>',
    "coin": '<circle cx="100" cy="100" r="78" fill="#F4C430"/><circle cx="100" cy="100" r="58" fill="#FFD95A" stroke-width="5"/>'
            + txt(100, 133, "$", 90, "#B8860B"),
    "coins": '<ellipse cx="100" cy="150" rx="70" ry="22" fill="#F4C430"/><rect x="30" y="112" width="140" height="38" fill="#F4C430" stroke="none"/>'
             '<path d="M30 112 V150 M170 112 V150"/><ellipse cx="100" cy="112" rx="70" ry="22" fill="#FFD95A"/>'
             '<ellipse cx="100" cy="82" rx="70" ry="22" fill="#FFD95A"/><path d="M30 82 V112 M170 82 V112"/>'
             '<ellipse cx="100" cy="52" rx="70" ry="22" fill="#FFE27A"/><path d="M30 52 V82 M170 52 V82"/>',
    "chart_up": '<rect x="18" y="28" width="164" height="144" rx="14" fill="#FFFFFF"/>'
                '<path d="M38 140 L75 105 L102 120 L160 58" fill="none" stroke="#16A34A" stroke-width="12"/>'
                '<path d="M132 52 L166 50 L163 84 Z" fill="#16A34A" stroke="#16A34A" stroke-width="6"/>',
    "chart_down": '<rect x="18" y="28" width="164" height="144" rx="14" fill="#FFFFFF"/>'
                  '<path d="M38 60 L75 95 L102 80 L160 142" fill="none" stroke="#DC2626" stroke-width="12"/>'
                  '<path d="M132 148 L166 150 L163 116 Z" fill="#DC2626" stroke="#DC2626" stroke-width="6"/>',
    "arrow_up": '<path d="M100 18 L170 92 L128 92 L128 182 L72 182 L72 92 L30 92 Z" fill="#22C55E"/>',
    "arrow_down": '<path d="M100 182 L170 108 L128 108 L128 18 L72 18 L72 108 L30 108 Z" fill="#EF4444"/>',
    "lock": '<path d="M62 92 V64 A38 38 0 0 1 138 64 V92" fill="none" stroke-width="16"/><path d="M62 92 V64 A38 38 0 0 1 138 64 V92" fill="none" stroke="#9CA3AF" stroke-width="6"/>'
            '<rect x="38" y="88" width="124" height="96" rx="14" fill="#FACC15"/><circle cx="100" cy="128" r="12" fill="' + K + '"/><path d="M100 132 V158" stroke-width="10"/>',
    "lock_broken": '<path d="M62 92 V64 A38 38 0 0 1 138 50" fill="none" stroke-width="16"/><path d="M62 92 V64 A38 38 0 0 1 138 50" fill="none" stroke="#9CA3AF" stroke-width="6"/>'
                   '<rect x="38" y="88" width="124" height="96" rx="14" fill="#FACC15"/><path d="M104 88 L90 116 L112 132 L94 160 L104 184" fill="none" stroke-width="8"/>',
    "shield": '<path d="M100 16 L170 42 V96 C170 140 140 168 100 186 C60 168 30 140 30 96 V42 Z" fill="#2563EB"/>'
              '<path d="M64 100 L90 126 L140 72" fill="none" stroke="#FFFFFF" stroke-width="18"/>',
    "warning": '<path d="M100 20 L186 172 H14 Z" fill="#FACC15"/><path d="M100 70 V120" stroke-width="16"/><circle cx="100" cy="148" r="9" fill="' + K + '"/>',
    "trophy": '<path d="M58 30 H142 V80 A42 42 0 0 1 58 80 Z" fill="#FBBF24"/><path d="M58 44 H28 Q28 92 64 96 M142 44 H172 Q172 92 136 96" fill="none"/>'
              '<path d="M90 120 H110 V148 H90 Z" fill="#F59E0B"/><rect x="60" y="148" width="80" height="30" rx="6" fill="#92400E"/><path d="M78 46 V82" stroke="#FFF3B0" stroke-width="8"/>',
    "bulb": '<path d="M100 30 A52 52 0 0 1 132 124 V140 H68 V124 A52 52 0 0 1 100 30 Z" fill="#FDE047"/><rect x="70" y="140" width="60" height="16" fill="#9CA3AF"/><rect x="74" y="156" width="52" height="16" rx="5" fill="#6B7280"/>'
            '<path d="M100 8 V0 M38 30 L30 22 M162 30 L170 22 M22 84 H10 M178 84 H190" stroke="#FACC15" stroke-width="10"/>',
    "calendar": '<rect x="24" y="36" width="152" height="146" rx="14" fill="#FFFFFF"/><path d="M24 50 A14 14 0 0 1 38 36 H162 A14 14 0 0 1 176 50 V76 H24 Z" fill="#EF4444"/>'
                '<path d="M62 22 V50 M138 22 V50" stroke-width="12"/>'
                '<path d="M50 102 H150 M50 130 H150 M50 158 H150 M80 88 V172 M120 88 V172" stroke-width="6"/>',
    "megaphone": '<path d="M40 82 L130 36 V164 L40 118 Z" fill="#EF4444"/><rect x="20" y="78" width="28" height="44" rx="6" fill="#FFFFFF"/><path d="M60 122 L72 172 H96 L88 128" fill="#FFFFFF"/>'
                 '<path d="M152 72 L174 58 M156 100 H182 M152 128 L174 142" stroke="#FACC15" stroke-width="10"/>',
    "chip": '<rect x="44" y="44" width="112" height="112" rx="12" fill="#374151"/><rect x="66" y="66" width="68" height="68" rx="6" fill="#10B981"/>'
            '<path d="M70 44 V22 M100 44 V22 M130 44 V22 M70 156 V178 M100 156 V178 M130 156 V178 M44 70 H22 M44 100 H22 M44 130 H22 M156 70 H178 M156 100 H178 M156 130 H178" stroke-width="8"/>'
            + txt(100, 114, "AI", 34, "#FFFFFF"),
    "oil": '<rect x="46" y="40" width="108" height="144" rx="16" fill="#1F2937"/><path d="M46 78 H154 M46 146 H154" stroke="#9CA3AF" stroke-width="8"/>'
           '<path d="M100 90 C86 110 82 118 82 126 A18 18 0 0 0 118 126 C118 118 114 110 100 90 Z" fill="#111827" stroke="#FACC15" stroke-width="6"/>',
    "gold": '<path d="M30 168 L46 130 H96 L108 168 Z M92 168 L108 130 H158 L172 168 Z" fill="#FBBF24"/><path d="M60 128 L76 90 H126 L140 128 Z" fill="#FCD34D"/>'
            '<path d="M150 50 L156 64 L170 70 L156 76 L150 90 L144 76 L130 70 L144 64 Z" fill="#FFFFFF" stroke-width="5"/>',
    "bank": '<path d="M100 18 L184 64 H16 Z" fill="#E5E7EB"/><path d="M36 74 V150 M70 74 V150 M100 74 V150 M130 74 V150 M164 74 V150" stroke-width="14"/>'
            '<path d="M36 74 V150 M70 74 V150 M100 74 V150 M130 74 V150 M164 74 V150" stroke="#E5E7EB" stroke-width="5"/><rect x="16" y="152" width="168" height="26" rx="4" fill="#9CA3AF"/>',
    "fire": '<path d="M100 14 C120 56 160 76 160 124 A60 60 0 0 1 40 124 C40 96 56 82 66 64 C72 86 82 92 90 94 C84 62 92 36 100 14 Z" fill="#F97316"/>'
            '<path d="M100 92 C110 116 130 124 130 146 A30 30 0 0 1 70 146 C70 128 88 118 100 92 Z" fill="#FDE047" stroke-width="6"/>',
    "rocket": '<g transform="rotate(40 100 100)"><path d="M100 10 C134 40 140 90 132 140 H68 C60 90 66 40 100 10 Z" fill="#F3F4F6"/>'
              '<circle cx="100" cy="72" r="18" fill="#60A5FA"/><path d="M68 112 L42 150 L70 146 M132 112 L158 150 L130 146" fill="#EF4444"/>'
              '<path d="M80 144 Q100 196 120 144 Z" fill="#F97316"/></g>',
    "clock": '<circle cx="100" cy="110" r="72" fill="#FFFFFF"/><rect x="84" y="14" width="32" height="20" rx="4" fill="#EF4444"/><path d="M100 34 V40"/>'
             '<path d="M100 110 V66 M100 110 L132 126" stroke-width="10"/><circle cx="100" cy="110" r="7" fill="' + K + '"/>',
    "globe": '<circle cx="100" cy="100" r="80" fill="#60A5FA"/><path d="M56 50 C80 58 70 84 92 92 C112 100 98 126 76 132 C64 136 48 120 40 108 M120 34 C130 56 154 52 160 72 M128 120 C142 112 162 120 164 138 C150 160 134 162 124 150 Z" fill="#4ADE80" stroke-width="6"/>',
    "moneybag": '<path d="M76 40 L124 40 L112 64 C160 84 176 130 160 160 C150 180 50 180 40 160 C24 130 40 84 88 64 Z" fill="#22C55E"/>'
                '<path d="M80 30 Q100 50 120 30" fill="none"/>' + txt(100, 150, "$", 74, "#FFFFFF"),
    "news": '<rect x="22" y="34" width="156" height="136" rx="10" fill="#FFFFFF"/><rect x="38" y="52" width="124" height="22" fill="#1F2937" stroke-width="4"/>'
            '<path d="M38 94 H96 M38 114 H96 M38 134 H96 M38 154 H96" stroke-width="7"/><rect x="108" y="90" width="54" height="66" fill="#93C5FD" stroke-width="5"/>',
    "magnifier": '<circle cx="84" cy="84" r="56" fill="#BFDBFE"/><path d="M126 126 L176 176" stroke-width="22"/><path d="M58 70 A30 30 0 0 1 84 50" fill="none" stroke="#FFFFFF" stroke-width="8"/>',
    "dice": '<rect x="34" y="34" width="132" height="132" rx="22" fill="#FFFFFF" transform="rotate(-12 100 100)"/>'
            '<g fill="' + K + '" stroke="none" transform="rotate(-12 100 100)"><circle cx="66" cy="66" r="11"/><circle cx="134" cy="66" r="11"/><circle cx="100" cy="100" r="11"/><circle cx="66" cy="134" r="11"/><circle cx="134" cy="134" r="11"/></g>',
    "percent": '<circle cx="62" cy="62" r="26" fill="#3B82F6"/><circle cx="138" cy="138" r="26" fill="#3B82F6"/><path d="M150 40 L50 160" stroke-width="18"/><path d="M150 40 L50 160" stroke="#3B82F6" stroke-width="6"/>',
    "shock": '<circle cx="100" cy="100" r="80" fill="#FDE047"/><ellipse cx="72" cy="80" rx="16" ry="22" fill="#FFFFFF"/><ellipse cx="128" cy="80" rx="16" ry="22" fill="#FFFFFF"/>'
             '<circle cx="72" cy="82" r="7" fill="' + K + '"/><circle cx="128" cy="82" r="7" fill="' + K + '"/><rect x="62" y="118" width="76" height="36" rx="12" fill="#FFFFFF"/><path d="M62 136 H138 M81 118 V154 M100 118 V154 M119 118 V154" stroke-width="5"/>',
    "party": '<path d="M40 180 L80 70 L150 140 Z" fill="#A855F7"/><path d="M60 126 L104 152 M70 98 L126 130" stroke="#FDE047" stroke-width="8"/>'
             '<circle cx="140" cy="44" r="10" fill="#EF4444"/><circle cx="170" cy="86" r="8" fill="#22C55E"/><circle cx="108" cy="30" r="7" fill="#3B82F6"/><path d="M150 112 L178 104 M120 66 L130 40" stroke="#F97316" stroke-width="8"/>',
    "flag_ch": '<rect x="20" y="20" width="160" height="160" rx="14" fill="#DA291C"/><path d="M86 52 H114 V86 H148 V114 H114 V148 H86 V114 H52 V86 H86 Z" fill="#FFFFFF" stroke="none"/>',
    "flag_us": '<rect x="14" y="40" width="172" height="120" rx="10" fill="#FFFFFF"/>'
               '<g stroke="none" fill="#DC2626"><rect x="18" y="44" width="164" height="12"/><rect x="18" y="68" width="164" height="12"/><rect x="18" y="92" width="164" height="12"/><rect x="18" y="116" width="164" height="12"/><rect x="18" y="140" width="164" height="12"/></g>'
               '<rect x="18" y="44" width="76" height="64" fill="#1D4ED8" stroke="none"/><rect x="14" y="40" width="172" height="120" rx="10" fill="none"/>',
    "flag_de": '<rect x="14" y="40" width="172" height="40" fill="#111111" stroke="none"/><rect x="14" y="80" width="172" height="40" fill="#DD0000" stroke="none"/><rect x="14" y="120" width="172" height="40" fill="#FFCE00" stroke="none"/><rect x="14" y="40" width="172" height="120" rx="6" fill="none"/>',
    "flag_eu": '<rect x="14" y="40" width="172" height="120" rx="10" fill="#1E40AF"/>'
               + "".join(f'<circle cx="{100 + 40 * __import__("math").cos(i * 0.5236):.1f}" cy="{100 + 40 * __import__("math").sin(i * 0.5236):.1f}" r="6" fill="#FACC15" stroke="none"/>' for i in range(12)),
    "boom": '<path d="M100 8 L118 60 L172 34 L146 84 L196 104 L144 122 L168 176 L114 146 L94 196 L80 142 L24 164 L54 116 L6 92 L58 78 L36 26 L86 56 Z" fill="#FDE047"/>'
            '<path d="M100 44 L110 76 L142 62 L128 92 L158 104 L126 114 L140 146 L108 128 L96 158 L88 126 L56 138 L72 110 L44 96 L74 88 L62 58 L90 76 Z" fill="#F97316" stroke-width="5"/>',
    "check": '<circle cx="100" cy="100" r="78" fill="#22C55E"/><path d="M60 102 L88 130 L142 72" fill="none" stroke="#FFFFFF" stroke-width="20"/>',
    "cross": '<circle cx="100" cy="100" r="78" fill="#EF4444"/><path d="M66 66 L134 134 M134 66 L66 134" stroke="#FFFFFF" stroke-width="20"/>',
    "people": '<circle cx="66" cy="70" r="26" fill="#FBBF24"/><circle cx="134" cy="70" r="26" fill="#FBBF24"/><path d="M22 170 C22 120 110 120 110 170 Z" fill="#3B82F6"/><path d="M90 170 C90 120 178 120 178 170 Z" fill="#6366F1"/>',
    "factory": '<path d="M20 180 V90 L60 112 V90 L100 112 V90 L140 112 V40 H170 V180 Z" fill="#9CA3AF"/><rect x="40" y="134" width="22" height="22" fill="#FDE047" stroke-width="5"/><rect x="82" y="134" width="22" height="22" fill="#FDE047" stroke-width="5"/>'
               '<path d="M150 30 C150 16 170 16 170 4" fill="none" stroke="#D1D5DB" stroke-width="7"/>',
    "car": '<path d="M24 130 L40 90 Q48 72 70 72 H130 Q152 72 160 90 L176 130 V156 H24 Z" fill="#EF4444"/><path d="M58 96 L66 82 H134 L142 96 Z" fill="#BFDBFE" stroke-width="6"/>'
           '<circle cx="62" cy="158" r="18" fill="#374151"/><circle cx="138" cy="158" r="18" fill="#374151"/>',
    "phone": '<rect x="56" y="16" width="88" height="168" rx="18" fill="#374151"/><rect x="66" y="36" width="68" height="120" rx="6" fill="#93C5FD" stroke-width="5"/><circle cx="100" cy="168" r="6" fill="#FFFFFF" stroke="none"/>',
    "pill": '<g transform="rotate(-40 100 100)"><rect x="30" y="70" width="140" height="60" rx="30" fill="#FFFFFF"/><path d="M100 70 H140 A30 30 0 0 1 140 130 H100 Z" fill="#EF4444"/><rect x="30" y="70" width="140" height="60" rx="30" fill="none"/></g>',
    "plane": '<path d="M100 16 C110 16 112 30 112 46 V84 L180 120 V140 L112 120 V160 L134 176 V188 L100 180 L66 188 V176 L88 160 V120 L20 140 V120 L88 84 V46 C88 30 90 16 100 16 Z" fill="#E5E7EB"/>',
}


def render(outdir=os.path.join(HERE, "icons")):
    os.makedirs(outdir, exist_ok=True)
    for name, body in ICONS.items():
        svg_to_png(wrap(body), os.path.join(outdir, f"{name}.png"))


if __name__ == "__main__":
    render()
    print(f"{len(ICONS)} Symbole: " + ", ".join(ICONS))
