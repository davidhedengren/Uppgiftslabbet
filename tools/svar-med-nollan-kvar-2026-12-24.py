# -*- coding: utf-8 -*-
r"""Omgång 212: nollan i "6,0 Ns" följer med till svaret

Räkningen slutade i 6,0 Ns men svarsraden sa 6 Ns. På korten nedan blev svaret en enda siffra fast räkningen hade två. Nu står
samma tal på båda ställena. Rättningen är orörd: 6, 6,0 och 6,0 Ns godtas som förut.

Kör:  python -X utf8 tools/svar-med-nollan-kvar-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

SVAR = '</strong> '
BYT = {
    'fy1': {
        '3.169': [('4 m/s².', '4,0 m/s².'), ('5 s.', '5,0 s.')], '4.325': [('4 cm.', '4,0 cm.')], '4.326': [('7 N.', '7,0 N.')], '4.692': [('0,02 N.', '0,020 N.')],
        '5.313': [('3 kg.', '3,0 kg.')], '5.283': [('1 kg·m/s.', '1,0 kg·m/s.')], '5.314': [('6 Ns.', '6,0 Ns.')], '5.317': [('6 Ns.', '6,0 Ns.')], '5.319': [('5 m/s.', '5,0 m/s.')],
        '5.320': [('−1 m/s.', '−1,0 m/s.')], '5.321': [('2 kg·m/s.', '2,0 kg·m/s.')], '3.387': [('0,5 m/s².', '0,50 m/s².'), ('0,4 m/s².', '0,40 m/s².')], '3.390': [('0,4 m/s².', '0,40 m/s².')],
        '3.397': [('1 m.', '1,0 m.')], '4.460': [('0,4 N.', '0,40 N.')], '5.601': [('6 Ns.', '6,0 Ns.')], '5.602': [('6 Ns.', '6,0 Ns.')], '5.604': [('4 Ns.', '4,0 Ns.')],
        '5.607': [('3 m/s.', '3,0 m/s.')], '3.440': [('2 m/s².', '2,0 m/s².')], '8.576': [(r'\(6\) C.', '6,0 C.')], '4.860': [('3 N.', '3,0 N.')],
        '4.861': [('Friktionstalet är 0,2.', 'Friktionstalet är 0,20.')], '4.867': [('5 m/s².', '5,0 m/s².')], '4.875': [('2 m.', '2,0 m.')],
        '8.286': [(r'\(-5\cdot10^{-4}', r'\(-5{,}0\cdot10^{-4}')], '8.289': [(r'\(-4\cdot10^{-4}', r'\(-4{,}0\cdot10^{-4}')], '8.292': [(r'\(-7\cdot10^{-4}', r'\(-7{,}0\cdot10^{-4}')],
    },
    'fy2': {'4.486': [('Bakterien får farten 0,04 m/s.', 'Bakterien får farten 0,040 m/s.')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, byten in kort.items():
            q = k.kopia(uid)
            if ersatt(q, [(SVAR + a, SVAR + b) for a, b in byten]):
                k.byt(q)
        k.spara(skriv)
