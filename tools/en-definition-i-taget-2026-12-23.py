#!/usr/bin/env python3
r"""Omgång 149: rubriken ger den definition som steget använder.

I arton kort om rätvinkliga trianglar i Ma3c stod både sinus och cosinus i rubriken fast steget bara använde den ena.
4.973 använder båda och är oförändrat.

Körs: python -X utf8 tools/en-definition-i-taget-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
SIN = r'\(\sin v=\frac{\text{motstående katet}}{\text{hypotenusan}}\)'
COS = r'\(\cos v=\frac{\text{närliggande katet}}{\text{hypotenusan}}\)'
BADA = f'Definitionerna: {SIN}, {COS}'


def ny(s, uid):
    delar = re.split(r'(?=<li>)', s)
    for i, d in enumerate(delar):
        if BADA not in d:
            continue
        rest = d.split(BADA, 1)[1]
        har = {f for f in ('sin', 'cos') if '\\' + f in rest}
        if len(har) == 2:
            continue
        if har:
            val = har.pop()
        else:
            val = 'cos' if 'intill' in rest else 'sin'
            assert val == 'cos' or re.search('mitt emot|Sinus', rest), uid
        delar[i] = d.replace(BADA, 'Definitionen: ' + (SIN if val == 'sin' else COS))
    return ''.join(delar)


k = Kortbyte('mato1')
n = []
for uid in list(k.Q):
    q0 = k.Q[uid]
    if not any(BADA in (o.get('s') or '') for o in [q0, *(q0.get('spelDelar') or [])]):
        continue
    q = k.kopia(uid)
    for o in [q, *(q.get('spelDelar') or [])]:
        if o.get('s'):
            o['s'] = ny(o['s'], uid)
    if q != q0:
        k.byt(q)
        n.append(uid)
k.spara(SKRIV)
print('mato1', len(n), ' '.join(n))
