r"""Kvalitetslyftet omgång 236: två fysikkort får rimliga värden.

En kloss i en fjäder drogs ut 3 meter och fick farten 30 m/s, och en bil i en kurva påverkades av bara 130 N.

    python -X utf8 tools/rimliga-varden-fy2-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

KORT = {
    '1.101': (1.30 * (18 / 14) ** 2, 0.0322, 'kN', [
        ('en kraft på 130 N', 'en kraft på 1,30 kN'), (r'F_2=130\cdot', r'F_2=1{,}30\cdot'),
        (r'\approx215\ \mathrm N', r'\approx2{,}15\ \mathrm{kN}'), ('Kraften blir 215 N.', 'Kraften blir 2,15 kN.')]),
    '2.536': ((115 * 0.08) ** 0.5, 0.0455, 'm/s', [
        (r'\(x=3{,}00\) m', r'\(x=30{,}0\) cm'), (r'\(x=1{,}00\) m', r'\(x=10{,}0\) cm'),
        (r'A=3{,}00\ \mathrm m', r'A=0{,}300\ \mathrm m'), (r'x=1{,}00\ \mathrm m', r'x=0{,}100\ \mathrm m'),
        (r'115\cdot8{,}00', r'115\cdot0{,}0800'), (r'\approx30{,}3\ ', r'\approx3{,}03\ '),
        ('Farten är 30,3 m/s.', 'Farten är 3,03 m/s.')]),
}

if __name__ == '__main__':
    k = Kortbyte('fy2')
    for id_, (svar, tol, enhet, par) in KORT.items():
        q = k.kopia(id_)
        ersatt(q, par)
        q['rättSvar'], q['tolerans'], q['svarEnhet'] = svar, tol, enhet
        k.byt(q)
    k.spara('--skriv' in sys.argv)
