r"""Kvalitetslyftet omgång 299: liter skrivs ut i facit, som i frågorna och vid svarsrutan ("l" liknar siffran 1).

Mikroliter (µl) och milliliter (ml) skrivs som förut.

    python -X utf8 tools/liter-utskrivet-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

MONSTER = [
    (re.compile(r'(?<!\\mu)\\mathrm l(?![a-zA-Z])'), r'\\mathrm{liter}'),
    (re.compile(r'(?<!\\mu)\\(mathrm|text)\{((?:kWh/)?)l((?:/[a-zåäö]+)?)\}'), r'\\\1{\2liter\3}'),
]


def liter(s):
    for m, ny in MONSTER:
        s = m.sub(ny, s)
    return s


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_, org in list(k.Q.items()):
            falt = [(o, f) for o in [org] + list(org.get('spelDelar') or []) for f in ('s', 'ledtrad') if o.get(f)]
            if org.get('historisk') or all(liter(o[f]) == o[f] for o, f in falt):
                continue
            q = k.kopia(id_)
            for o in [q] + list(q.get('spelDelar') or []):
                for f in ('s', 'ledtrad'):
                    if o.get(f):
                        o[f] = liter(o[f])
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
