r"""”Samtliga” blir ”alla” i frågorna (kvalitetslyftet fas 5, 2026-12-22). Idempotent.

  python -X utf8 tools/samtliga-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402


def enkel(s):
    return re.sub(r'\bsamtliga\b', 'alla', re.sub(r'\bSamtliga\b', 'Alla', s))


for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
    k = Strangbyte(kurs)
    for u in k.bank:
        q = k.kopia(u['id'])
        for d in [q] + [d for d in q.get('spelDelar') or [] if isinstance(d, dict)]:
            for falt in ('t', 'fraga', 'spelIntro'):
                if isinstance(d.get(falt), str):
                    d[falt] = enkel(d[falt])
        if q != u:
            k.byt(q)
            print(kurs, q['id'])
    k.spara('--skriv' in sys.argv)
