r"""Kvalitetslyftet omgång 215: varje led i facitens räkningar är lika med nästa.

Alla räkningar med bara tal har räknats om led för led. Svaren stämde, men på två ställen var skrivsättet fel:
- "40 000 · 0,60 = 24 kN" hoppar över att produkten blir 24 000 N. Nu står newton (watt, joule, sekund) före prefixet.
- "1,072 = 107 %" är avrundat och får tecknet för ungefär lika med.

    python -X utf8 tools/enheten-i-varje-led-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    'fy1': {
        '4.110': [(r'\cdot0{,}60=24\ \mathrm{kN}', r'\cdot0{,}60=24\,000\ \mathrm N=24\ \mathrm{kN}'),
                  (r'\cdot0{,}60=12\ \mathrm{kN}', r'\cdot0{,}60=12\,000\ \mathrm N=12\ \mathrm{kN}')],
        '4.140': [(r'75\cdot116\approx8{,}7\ \mathrm{kN}', r'75\cdot116=8\,700\ \mathrm N=8{,}7\ \mathrm{kN}'),
                  (r'75\cdot926\approx69\ \mathrm{kN}', r'75\cdot926=69\,450\ \mathrm N\approx69\ \mathrm{kN}')],
        '4.172': [(r'\approx1{,}84\ \mathrm{kN}', r'\approx1\,840\ \mathrm N=1{,}84\ \mathrm{kN}')],
        '4.501': [(r'\cdot0{,}50=40\ \mathrm{kN}', r'\cdot0{,}50=40\,000\ \mathrm N=40\ \mathrm{kN}'),
                  (r'\cdot0{,}50=20\ \mathrm{kN}', r'\cdot0{,}50=20\,000\ \mathrm N=20\ \mathrm{kN}')],
        '4.640': [(r'\approx50{,}9\ \mathrm{kN}', r'\approx50\,900\ \mathrm N=50{,}9\ \mathrm{kN}'),
                  (r'\approx44{,}4\ \mathrm{kN}', r'\approx44\,400\ \mathrm N=44{,}4\ \mathrm{kN}')],
        '4.641': [(r'\approx32{,}9\ \mathrm{kN}', r'\approx32\,900\ \mathrm N=32{,}9\ \mathrm{kN}')],
        '5.73': [(r'=-10{,}8\ \mathrm{kW}', r'=-10\,800\ \mathrm W=-10{,}8\ \mathrm{kW}')],
        '5.96': [(r'\approx20{,}4\ \mathrm{kW}', r'\approx20\,400\ \mathrm W=20{,}4\ \mathrm{kW}')],
        '5.120': [(r'\cdot15\approx161\ \mathrm{kW}', r'\cdot15=160\,800\ \mathrm W\approx161\ \mathrm{kW}'),
                  (r'\cdot2000\approx21{,}4\ \mathrm{MJ}', r'\cdot2000=21\,440\,000\ \mathrm J\approx21{,}4\ \mathrm{MJ}')],
        '5.127': [(r'\approx5{,}01\ \mathrm{kW}', r'\approx5\,010\ \mathrm W=5{,}01\ \mathrm{kW}')],
        '5.145': [(r'\approx2{,}266\ \mathrm{kW}', r'\approx2266\ \mathrm W=2{,}266\ \mathrm{kW}')],
        '5.148': [(r'\cdot5{,}0=15\ \mathrm{kW}', r'\cdot5{,}0=15\,000\ \mathrm W=15\ \mathrm{kW}'),
                  (r'\cdot15=45\ \mathrm{kW}', r'\cdot15=45\,000\ \mathrm W=45\ \mathrm{kW}'),
                  (r'\cdot25=75\ \mathrm{kW}', r'\cdot25=75\,000\ \mathrm W=75\ \mathrm{kW}'),
                  (r'{10}=37{,}5\ \mathrm{kW}', r'{10}=37\,500\ \mathrm W=37{,}5\ \mathrm{kW}')],
        '5.168': [(r'\approx23{,}6\ \mathrm{kW}', r'\approx23\,600\ \mathrm W=23{,}6\ \mathrm{kW}')],
        '5.171': [(r'\approx32{,}24\ \mathrm{kJ}', r'\approx32\,240\ \mathrm J=32{,}24\ \mathrm{kJ}'),
                  (r'\approx-7{,}09\ \mathrm{kJ}', r'\approx-7\,090\ \mathrm J=-7{,}09\ \mathrm{kJ}')],
        '5.176': [(r'\approx1{,}23\ \mathrm{kW}', r'\approx1\,230\ \mathrm W=1{,}23\ \mathrm{kW}')],
        '5.639': [(r'\approx283{,}6\ \mathrm{kJ}', r'\approx283\,600\ \mathrm J=283{,}6\ \mathrm{kJ}'),
                  (r'\approx94{,}6\ \mathrm{kJ}', r'\approx94\,600\ \mathrm J=94{,}6\ \mathrm{kJ}')],
        '5.640': [(r'E_p\approx188{,}2\ \mathrm{kJ}', r'E_p\approx188\,200\ \mathrm J=188{,}2\ \mathrm{kJ}'),
                  (r'\approx146{,}7\ \mathrm{kJ}', r'\approx146\,700\ \mathrm J=146{,}7\ \mathrm{kJ}')],
        '8.850': [(r'\approx-1{,}6\ \mathrm{nC}', r'\approx-1{,}6\cdot10^{-9}\ \mathrm C=-1{,}6\ \mathrm{nC}')],
    },
    'fy2': {
        '6.51': [(r'\approx50{,}28\ \mathrm{\mu s}', r'\approx5{,}028\cdot10^{-5}\ \mathrm s=50{,}28\ \mathrm{\mu s}')],
        '6.52': [(r'\approx-35{,}6\ \mathrm{ns}', r'\approx-3{,}56\cdot10^{-8}\ \mathrm s=-35{,}6\ \mathrm{ns}')],
        '6.56': [(r'\approx13{,}0\ \mathrm{ns}', r'\approx1{,}30\cdot10^{-8}\ \mathrm s=13{,}0\ \mathrm{ns}')],
    },
    'ma1': {
        '4.58': [(r'1{,}072=107\ \%', r'1{,}072\approx107\ \%')],
        '5.32': [(r'0{,}1413=14{,}1\,\%', r'0{,}1413\approx14{,}1\,\%')],
        '5.258': [(r'0{,}2262=22{,}6\,\%', r'0{,}2262\approx22{,}6\,\%')],
        '5.570': [(r'0{,}161=16\,\%', r'0{,}161\approx16\,\%')],
    },
    'mato1': {
        '3.36': [(r'e^{0{,}12\cdot24{,}09}=18', r'e^{0{,}12\cdot24{,}09}\approx18')],
        '4.720': [(r'0{,}1051=10{,}5\,\%', r'0{,}1051\approx10{,}5\,\%')],
    },
}

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            if ersatt(q, par):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
