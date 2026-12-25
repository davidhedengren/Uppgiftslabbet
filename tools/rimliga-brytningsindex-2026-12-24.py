r"""Kvalitetslyftet omgång 245: okända vätskor har brytningsindex som finns i verkligheten.

Fy2 4.379 gav vätskan brytningsindex 1,89 och 4.393 gav 1,84. Genomskinliga vätskor ligger mellan ungefär 1,3 och 1,7.
Nu blir båda omkring 1,47, som matolja och glycerol.

    python -X utf8 tools/rimliga-brytningsindex-2026-12-24.py [--skriv]
"""
import os
import sys
from math import atan, radians, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    '4.379': [
        ('brytningsvinkeln 25,0°', 'brytningsvinkeln 33,0°'),
        (r'{\sin25{,}0^\circ}\approx1{,}894', r'{\sin33{,}0^\circ}\approx1{,}470'),
        (r'{1{,}894}\approx1{,}58\cdot10^8', r'{1{,}470}\approx2{,}04\cdot10^8'),
        ('1,58·10⁸', '2,04·10⁸'),
    ],
    '4.393': [
        ('16,0 cm högt och 8,0 cm i diameter', '8,0 cm högt och 10,0 cm i diameter'),
        (r'\(\tan\alpha_1=\dfrac{8{,}0}{16{,}0}\)', r'\(\tan\alpha_1=\dfrac{10{,}0}{8{,}0}\)'),
        ('bortre kant, 8,0 cm i sidled', 'bortre kant, 10,0 cm i sidled'),
        (r'\tan\alpha_1=\frac{8{,}0}{16{,}0}=0{,}50', r'\tan\alpha_1=\frac{10{,}0}{8{,}0}=1{,}25'),
        (r'\alpha_1\approx26{,}57^\circ', r'\alpha_1\approx51{,}34^\circ'),
        (r'\(\tan\alpha_2=\dfrac{4{,}0}{16{,}0}\)', r'\(\tan\alpha_2=\dfrac{5{,}0}{8{,}0}\)'),
        ('mitt på bottnen, 4,0 cm i sidled', 'mitt på bottnen, 5,0 cm i sidled'),
        (r'\tan\alpha_2=\frac{4{,}0}{16{,}0}=0{,}25', r'\tan\alpha_2=\frac{5{,}0}{8{,}0}=0{,}625'),
        (r'\alpha_2\approx14{,}04^\circ', r'\alpha_2\approx32{,}01^\circ'),
        (r'\sin26{,}57^\circ}{\sin14{,}04^\circ}\approx1{,}84', r'\sin51{,}34^\circ}{\sin32{,}01^\circ}\approx1{,}47'),
        ('brytningsindex är 1,8.', 'brytningsindex är 1,5.'),
    ],
}
SVAR = {
    '4.379': (3.00e8 * sin(radians(33.0)) / (1.33 * sin(radians(37.0))), 3.06e6),
    '4.393': (sin(atan(10.0 / 8.0)) / sin(atan(5.0 / 8.0)), 0.051),
}

if __name__ == '__main__':
    k = Kortbyte('fy2')
    for id_, par in BYTEN.items():
        q = k.kopia(id_)
        ersatt(q, par)
        q['rättSvar'], q['tolerans'] = SVAR[id_]
        k.byt(q)
    k.spara('--skriv' in sys.argv)
