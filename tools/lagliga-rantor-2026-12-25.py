r"""Kvalitetslyftet omgång 315: låneräntor under räntetaket (referensräntan plus 20 procentenheter per år).

- Matf1 2.700: 15 % per månad blir 1,5 %. Skulden minskar då i stället för att växa.
- Ma1 6.09: månadsräntan 0,025 blir 0,015, och den första betalningen 1 560 kr.

    python -X utf8 tools/lagliga-rantor-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'ma1': {
        '6.09': [('månadsräntan 0,025 i C2', 'månadsräntan 0,015 i C2'),
                 (r'\cdot0{,}025=600\text', r'\cdot0{,}015=360\text'), (r'\[600+1\,200=1\,800\text', r'\[360+1\,200=1\,560\text'),
                 ('</strong> 1 800 kr', '</strong> 1 560 kr')],
    },
    'matf1': {
        '2.700': [('3 000 kr med 15 % ränta per månad', '3 000 kr med 1,5 % ränta per månad'),
                  (r'B_n=1{,}15B_{n-1}', r'B_n=1{,}015B_{n-1}'),
                  (r'B_1=1{,}15\cdot3\,000-200=3\,250\]', r'B_1=1{,}015\cdot3\,000-200=2\,845\]'),
                  (r'B_2=1{,}15\cdot3\,250-200=3\,537{,}50\]', r'B_2=1{,}015\cdot2\,845-200\approx2\,687{,}68\]'),
                  (r'B_3=1{,}15\cdot3\,537{,}50-200\approx3\,868\]', r'B_3=1{,}015\cdot2\,687{,}68-200\approx2\,528\]'),
                  ('Skulden växer eftersom räntan är större än betalningen.', 'Skulden minskar eftersom betalningen är större än räntan.'),
                  ('Cirka 3 868 kr.', 'Cirka 2 528 kr.')],
    },
}
SVAR = {('ma1', '6.09'): '1560', ('matf1', '2.700'): 2528}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            andrat = ersatt(q, par)
            ny = SVAR[kurs, id_]
            if q['rättSvar'][0] != ny:
                q['rättSvar'] = [ny] + q['rättSvar'][1:]
                andrat = True
            if andrat:
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
