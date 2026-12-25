r"""Kvalitetslyftet omgång 316: fem tillämpningar med orimliga tal.

- Fy1 5.574: k = 3,4 kg/m är tio gånger för stort för en cyklist. Med 12 m/s blir k = 0,286 kg/m, och effekten 139 W.
- Ma3c 3.72: ingen cyklist når 21 m/s på 5 s. Fordonet är en motorcykel.
- Ma4 3.26: samma sak med 22 m/s på 6 s. Fordonet är en bil.
- Ma4 3.526: raketen höll 3,6 km/s på 4 km höjd. Med 2,5°/s blir farten 0,36 km/s.
- Ma3c 3.226: 1,20 kr/cm² ger en liten ask för 97 kr. Priset är i öre.

    python -X utf8 tools/rimliga-cyklister-2026-12-25.py [--skriv]
"""
import math
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '5.574': [('håller den konstanta farten 3,5 m/s', 'håller den konstanta farten 12 m/s'),
                  (r'\(k=3{,}4\) kg/m', r'\(k=0{,}29\) kg/m'),
                  ('med den konstanta farten 2,0 m/s uppför', 'med den konstanta farten 5,0 m/s uppför'),
                  (r'\frac{41{,}12}{3{,}5^2}\approx3{,}36', r'\frac{41{,}12}{12^2}\approx0{,}286'),
                  ('</strong> 3,36 kg/m.', '</strong> 0,286 kg/m.'),
                  (r'F=3{,}4\cdot2{,}0^2+80\cdot9{,}82\sin1{,}5^\circ\approx13{,}6+20{,}56=34{,}16',
                   r'F=0{,}29\cdot5{,}0^2+80\cdot9{,}82\sin1{,}5^\circ\approx7{,}25+20{,}56=27{,}81'),
                  (r'P=34{,}16\cdot2{,}0\approx68{,}3', r'P=27{,}81\cdot5{,}0\approx139'),
                  ('</strong> 68,3 W.', '</strong> 139 W.'),
                  ('luftmotståndet vid 2,0 m/s?', 'luftmotståndet vid 5,0 m/s?')],
    },
    'mato1': {
        '3.72': [('En cyklists hastighet ges', 'En motorcykels hastighet ges'), ('Hur långt färdas cyklisten under', 'Hur långt kör motorcykeln under')],
        '3.226': [('kostar 1,20 kr/cm² medan', 'kostar 1,20 öre/cm² medan'), ('kostar 0,30 kr/cm².', 'kostar 0,30 öre/cm².'),
                  (r'\approx97\ \text{kr}', r'\approx97\ \text{öre}'), ('Cirka 97 kr.', 'Cirka 97 öre.')],
    },
    'mato2': {
        '3.26': [('En cyklists hastighet under', 'En bils hastighet under'), ('Hur långt färdas cyklisten under', 'Hur långt kör bilen under')],
        '3.526': [(r'vrids teleskopet med \(25^\circ\)/s.', r'vrids teleskopet med \(2{,}5^\circ\)/s.'),
                  (r'=25\cdot\frac{\pi}{180}\approx0{,}436', r'=2{,}5\cdot\frac{\pi}{180}\approx0{,}0436'),
                  (r'\cdot0{,}436\approx3{,}6\]', r'\cdot0{,}0436\approx0{,}36\]'), ('cirka 3,6 km/s.', 'cirka 0,36 km/s.')],
    },
}
G = 9.82
FALT = {
    ('fy1', '5.574'): {'rättSvar': [80 * G * math.sin(math.radians(3)) / 12 ** 2, (80 * G * math.sin(math.radians(1.5)) + 0.29 * 5 ** 2) * 5],
                       'tolerans': [0.0005, 0.5]},
    ('mato2', '3.526'): {'rättSvar': 0.361, 'tolerans': 0.006},
    ('mato1', '3.226'): {'svarEnhet': 'öre'},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            andrat = ersatt(q, par)
            for falt, nytt in FALT.get((kurs, id_), {}).items():
                if q[falt] != nytt:
                    q[falt] = nytt
                    andrat = True
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
