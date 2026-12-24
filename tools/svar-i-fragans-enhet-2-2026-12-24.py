# -*- coding: utf-8 -*-
r"""Omgång 198: sträckor som mäts i cm eller mm i frågan besvaras inte som "0,011 m"

18 svar i Fy1 och Fy2. Enhet, rätt svar, tolerans, facit och svarsrad byts tillsammans. Kort som redan skriver båda
enheterna ("0,0583 V, alltså 58,3 mV") är oförändrade.

Kör:  python -X utf8 tools/svar-i-fragans-enhet-2-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

M = r'\ \mathrm{m}'
# kurs -> (kort, plats i svarslistan eller None, ny enhet, faktor, [(gammalt, nytt)])
BYT = {
    'fy1': [
        ('4.732', 1, 'cm', 100, [(r'=0{,}03\ \mathrm m\]', r'=0{,}0300\ \mathrm m=3{,}00\ \mathrm{cm}\]'), ('</strong> 0,03 m.', '</strong> 3,00 cm.')]),
        ('5.490', None, 'cm', 100, [(r'\approx4{,}5\ \mathrm{cm}=0{,}045\ \mathrm m', r'\approx4{,}5\ \mathrm{cm}'), ('</strong> 0,045 m.', '</strong> 4,5 cm.')]),
        ('6.433', None, 'cm', 100, [(r'\approx0{,}0508' + M, r'\approx0{,}0508' + M + r'\approx5{,}1\ \mathrm{cm}'), ('</strong> 0,051 m.', '</strong> 5,1 cm.')]),
        ('6.539', 1, 'mm', 1000, [('</strong> 0,00210 m.', '</strong> 2,10 mm.')]),
    ],
    'fy2': [
        ('2.510', 0, 'cm', 100, [(r'\sin(-1{,}90)\approx-0{,}049\]', r'\sin(-1{,}90)\approx-0{,}049' + M + r'=-4{,}9\ \mathrm{cm}\]'),
                                 ('Elongationen är −0,049 m.', 'Elongationen är −4,9 cm.')]),
        ('2.535', 0, 'cm', 100, [(r'\approx0{,}055' + M, r'\approx0{,}055' + M + r'=5{,}5\ \mathrm{cm}'), ('cirka 0,055 m.', 'cirka 5,5 cm.')]),
        ('2.122', 0, 'cm', 100, [(r'=0{,}090' + M, r'=0{,}090' + M + r'=9{,}0\ \mathrm{cm}'), ('Våglängden är 0,090 m och', 'Våglängden är 9,0 cm och')]),
        ('3.336', 2, 'mm', 1000, [(r'\approx2{,}8\cdot10^{-3}' + M, r'\approx2{,}8\cdot10^{-3}' + M + r'=2{,}8\ \mathrm{mm}'), ('avlänkats 0,0028 m.', 'avlänkats 2,8 mm.')]),
        ('3.338', 0, 'mm', 1000, [(r'\approx9{,}9\cdot10^{-3}' + M, r'\approx9{,}9\cdot10^{-3}' + M + r'=9{,}9\ \mathrm{mm}'), ('avlänkats 0,0099 m.', 'avlänkats 9,9 mm.')]),
        ('3.339', 0, 'mm', 1000, [(r'\approx1{,}2\cdot10^{-3}' + M, r'\approx1{,}2\cdot10^{-3}' + M + r'=1{,}2\ \mathrm{mm}'), ('avlänkats 0,0012 m.', 'avlänkats 1,2 mm.')]),
        ('3.341', None, 'cm', 100, [(r'\approx0{,}011' + M, r'\approx0{,}011' + M + r'=1{,}1\ \mathrm{cm}'), ('förflyttats 0,011 m åt', 'förflyttats 1,1 cm åt')]),
        ('3.344', 2, 'cm', 100, [(r'\approx0{,}011' + M, r'\approx0{,}011' + M + r'=1{,}1\ \mathrm{cm}'), ('hunnit 0,011 m.', 'hunnit 1,1 cm.')]),
        ('2.443', 1, 'cm', 100, [('förlängningen är 0,100 m.', 'förlängningen är 10,0 cm.')]),
        ('2.443', 3, 'cm', 100, [('Förlängningen är 0,0250 m.', 'Förlängningen är 2,50 cm.')]),
        ('2.446', 1, 'cm', 100, [('trycks ihop 0,015 m till.', 'trycks ihop 1,5 cm till.')]),
        ('3.350', None, 'mm', 1000, [(r'=0{,}50\,\mathrm{mm}=0{,}00050\,\mathrm m', r'=0{,}50\,\mathrm{mm}'), ('minskas med 0,00050 m.', 'minskas med 0,50 mm.')]),
        ('2.385', 1, 'cm', 100, [(r'=0{,}0425' + M, r'=0{,}0425' + M + r'=4{,}25\ \mathrm{cm}'), ('ska vara 0,0425 m.', 'ska vara 4,25 cm.')]),
        ('3.396', 1, 'cm', 100, [(r'=0{,}0720' + M, r'=0{,}0720' + M + r'=7{,}20\ \mathrm{cm}'), ('ska vara 0,0720 m.', 'ska vara 7,20 cm.')]),
    ],
}


def rund(x):
    return float(f'{x:.15g}')


for kurs, lista in BYT.items():
    k = Kortbyte(kurs)
    for uid, nr, enhet, faktor, par in lista:
        q = k.kopia(uid)
        nu = q['svarEnhet'] if nr is None else q['svarEnhet'][nr]
        if nu == enhet:
            continue
        assert nu == 'm', (kurs, uid, nu)
        for f in ('rättSvar', 'tolerans', 'rättSvar273'):
            if q.get(f) is None:
                continue
            if nr is None:
                q[f] = rund(q[f] * faktor)
            else:
                q[f][nr] = rund(q[f][nr] * faktor)
        assert not q.get('svarTabell'), uid
        if nr is None:
            q['svarEnhet'] = enhet
        else:
            q['svarEnhet'][nr] = enhet
        delar = [q] + ([q['spelDelar'][nr]] if nr is not None and q.get('spelDelar') else [])
        for d in delar:
            for a, b in par:
                platt = d['s'].replace('\u00a0', ' ')
                n = platt.count(a)
                assert n == 1 or (n > 1 and d is q), (kurs, uid, a, n)
                i = platt.index(a) if n == 1 else platt.rindex(a)
                d['s'] = d['s'][:i] + b + d['s'][i + len(a):]
        k.byt(q)
    k.spara('--skriv' in sys.argv)
