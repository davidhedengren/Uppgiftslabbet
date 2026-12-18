"""Ma2: åtta svarsrader saknade </p> (2026-12-18).

I 4.308, 4.312, 4.314, 4.318 och 4.320 stod ”Svar:” i ett stycke som aldrig stängdes. Raden fick klassen facit-svar
i Ma2-rundan (tools/ma2-svarsrader-2026-12-18.py), men stycket var fortfarande öppet. Här stängs det.

  python -X utf8 tools/ma2-svarsrad-stangning-2026-12-18.py [--skriv]
"""
import os
import re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

OPPEN = re.compile(r'(<p class="facit-svar">(?:(?!</p>).)*?)(?=</div>)', re.S)


def stang(s):
    return OPPEN.sub(lambda m: m.group(1) + '</p>', s) if s else s


k = Strangbyte('ma2')
for q0 in k.bank:
    q = k.kopia(q0['id'])
    q['s'] = stang(q.get('s'))
    for e in q.get('spelDelar') or []:
        e['s'] = stang(e.get('s'))
    k.byt(q)
k.spara('--skriv' in sys.argv)
