r"""Kvalitetslyftet omgång 216: faciten i fysik använder samma naturkonstanter.

Alla värden på g, c, e, h, G, R, massor och omräkningstal i faciten har jämförts. Fyra kort räknade med andra värden än resten,
och 4.1065 hoppade från newton till kilonewton i kommentarerna. Svaren är oförändrade.

    python -X utf8 tools/samma-konstanter-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    'fy1': {
        '9.819': [(r'2{,}5\cdot1{,}60\cdot10^{-19}', r'2{,}5\cdot1{,}602\cdot10^{-19}')],
        '9.823': [(r'2{,}3\cdot1{,}60\cdot10^{-19}\ \text{J}=3{,}68', r'2{,}3\cdot1{,}602\cdot10^{-19}\ \text{J}\approx3{,}68')],
        '2.29': [('<p>Med det avrundade tabellvärdet 1,60·10⁻¹⁹ J/eV blir svaret 0,800 J.</p>', ''),
                 ('0,801 J (0,800 J med det avrundade tabellvärdet).', '0,801 J.')],
        '4.1065': [('720 · 1,62 ≈ 1,2 kN', '720 · 1,62 ≈ 1 200 N'), ('720 · 9,82 ≈ 7,1 kN', '720 · 9,82 ≈ 7 100 N'),
                   ('720 · 3,71 ≈ 2,7 kN.', '720 · 3,71 ≈ 2 700 N, alltså 2,7 kN.')],
    },
    'fy2': {'4.456': [(r't&\approx1730-273\\&=1457', r't&\approx1730-273{,}15\\&\approx1457')]},
}

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            if uid == '2.29':
                andrad = False
                for x in [q, *q['spelDelar']]:
                    for g, n in par:
                        for g2 in (g, g.replace(' ', '\u00a0')):
                            if g2 in x['s']:
                                x['s'], andrad = x['s'].replace(g2, n), True
            else:
                andrad = ersatt(q, par)
            if andrad:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
