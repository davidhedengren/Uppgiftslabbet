r"""Omgång 129: samma enhet skrivs på samma sätt vid svarsrutan.

"l", "liter", "l/min", "liter/minut", "ml/timme" och "bakterier per timme" stod om vartannat bredvid svarsrutan.
Nu skrivs liter med ord ("l" läses lätt som en etta) och hastigheter med snedstreck och symbol: liter/min, ml/h,
bakterier/h. Bara svarEnhet ändras; svar med det gamla skrivsättet godtas fortfarande i Kunskapsgymmet.
I facit skrivs "gram/minut", "liter/minut" och "l/h" i löpande text ut på samma sätt.

Kör:  python -X utf8 tools/enheter-ett-skrivsatt-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
ENHET = {'gram/minut': 'g/min', 'liter/minut': 'liter/min', 'ml/timme': 'ml/h', 'liter/s': 'liter/s',
         'bakterier per timme': 'bakterier/h', 'procentenheter per timme': 'procentenheter/h', 'personer per timme': 'personer/h',
         'följare per vecka': 'följare/vecka', 'tkr per månad': 'tkr/månad', 'biljetter per dag': 'biljetter/dag', 'kr per hjälm': 'kr/hjälm'}
FACIT = [('</strong> 16 gram/minut', '</strong> 16 g/min'), ('</strong> 24 liter/minut<', '</strong> 24 liter/min<'),
         ('</strong> 15 liter/minut', '</strong> 15 liter/min'), (r'\ \text{liter/minut}', r'\ \text{liter/min}'),
         (r'</strong> \(-7\) l/h', r'</strong> \(-7\) liter/h'), (r'</strong> \(-5\) l/min', r'</strong> \(-5\) liter/min'),
         ('</strong> 5 l/min', '</strong> 5 liter/min'), ('</strong> 208 l<', '</strong> 208 liter<'), ('</strong> 20 l<', '</strong> 20 liter<'),
         ('och 5 l blir över', 'och 5 liter blir över')]


def ny(e):
    if isinstance(e, list):
        return [ny(x) for x in e]
    if not isinstance(e, str):
        return e
    return ENHET.get(e, re.sub(r'^l(?=$|/)', 'liter', e))


def main():
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            q0 = k.Q[uid]
            if not any('svarEnhet' in o for o in [q0, *(q0.get('spelDelar') or [])]):
                continue
            q = k.kopia(uid)
            for o in [q, *(q.get('spelDelar') or [])]:
                if 'svarEnhet' in o:
                    o['svarEnhet'] = ny(o['svarEnhet'])
                if isinstance(o.get('s'), str):
                    for a, b in FACIT:
                        o['s'] = o['s'].replace(a, b)
            if q != q0:
                k.byt(q)
        print(kurs, end=': ')
        print(*k.spara(SKRIV))


if __name__ == '__main__':
    main()
