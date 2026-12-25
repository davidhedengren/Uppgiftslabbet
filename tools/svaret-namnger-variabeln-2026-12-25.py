r"""Kvalitetslyftet omgång 285: svarsraden namnger variabeln som frågan gäller, till exempel \(x=4\) i stället för 4.

I Ma3c 4.552 visar cosinussatsen också sidorna 10 och 7 i stället för den färdiga produkten 140.

    python -X utf8 tools/svaret-namnger-variabeln-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

SVAR = {
    'ma1': {'0.993': ('25', r'\(y=25\)')},
    'mato1': {
        '1.492': ('4', r'\(x=4\)'), '1.510': ('5', r'\(x=5\)'), '2.723': ('2', r'\(x=2\)'), '3.821': ('3', r'\(x=3\)'),
        '4.432': ('4', r'\(Z=4\)'), '4.437': ('7', r'\(Z=7\)'), '4.444': ('10', r'\(Z=10\)'), '3.1173': (r'\(-2\)', r'\(x=-2\)'),
        '3.1170': ('2', r'\(x=2\)'), '3.1178': (r'\(1\)', r'\(x=1\)'), '1.853': ('1', r'\(x=1\)'),
        '1.867': ('8', 'Punkten B har \\(y\\)-koordinaten 8.'),
    },
    'mato2': {'4.658': ('3.', r'\(a=3\)')},
}
OVRIGT = {'mato1': {'4.552': [
    (r'-140\cdot\frac{19}{35}', r'-2\cdot10\cdot7\cdot\frac{19}{35}'),
    ('Bestäm cosinus för vinkeln vid A<', r'Bestäm cosinus för vinkeln \(A\)<'),
    ('AM är 7 cm. Använd samma vinkel i den mindre triangeln ACM.', r'\(AM\) är 7 cm. Använd samma vinkel i den mindre triangeln \(ACM\).'),
]}}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in SVAR:
        k = Kortbyte(kurs)
        rader = {i: [(f'<strong>Svar:</strong> {a}</p>', f'<strong>Svar:</strong> {b}</p>')] for i, (a, b) in SVAR[kurs].items()}
        rader.update(OVRIGT.get(kurs, {}))
        for id_, par in rader.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
