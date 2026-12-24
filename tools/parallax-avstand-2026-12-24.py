# -*- coding: utf-8 -*-
r"""Omgång 195: avståndet till en stjärna heter d i alla parallaxkort i Fy2

Sju facit skrev \(r=\frac1p\) medan 30 andra kort, och figuren i 5.431, skriver d. 5.346 och 5.347 angav
1 pc = 3,26 ljusår i rubriken men räknade med 3,264.

Kör:  python -X utf8 tools/parallax-avstand-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

KORT = ['5.346', '5.347', '5.348', '5.354', '5.431', '5.432', '5.441']
BYT = [(r'\(r=\frac1p\)', r'\(d=\dfrac{1}{p}\)'), (r'\(r\)', r'\(d\)'), (r'\[r=', r'\[d='), (r'\frac1r', r'\frac{1}{d}'),
       (r'\lg r', r'\lg d'), ('3{,}264', '3{,}26'), (r'5{,}953', r'5{,}946'), ('5,953', '5,946'), (r'41{,}09', r'41{,}04'), ('41,09', '41,04')]
RATT = {'5.346': 3.26 / 0.54831, '5.347': 3.26 / 0.07943}

k = Kortbyte('fy2')
for uid in KORT:
    q = k.kopia(uid)
    fore = repr(q)
    for d in [q, *(q.get('spelDelar') or [])]:
        for a, b in BYT:
            if d.get('s'):
                d['s'] = d['s'].replace(a, b)
    if uid in RATT:
        q['rättSvar'] = RATT[uid]
    if repr(q) != fore:
        k.byt(q)
k.spara('--skriv' in sys.argv)
