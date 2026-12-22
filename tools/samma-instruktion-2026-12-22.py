"""Omgång 28: samma svarsinstruktion upprepas inte för varje del.

"a) Avrunda till en decimal. b) Avrunda till en decimal." blir "Avrunda till en decimal." när
alla delar har den, annars "a) och b) Avrunda ...". Delkorten har egna instruktioner och ändras inte.
Ma3c 3.272 får dessutom enheten på volymen.

    python -X utf8 tools/samma-instruktion-2026-12-22.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

skriv = '--skriv' in sys.argv
for kurs in ('matf1', 'mato2'):
    k = Kortbyte(kurs)
    for uid, q in k.Q.items():
        ki = q.get('kgInstruktion') or ''
        bitar = [(b[0], b[3:].strip()) for b in re.split(r'(?=\b[a-h]\) )', ki) if re.match(r'[a-h]\) ', b)]
        if len(bitar) < 2 or len({t for _, t in bitar}) == len(bitar) or not re.match(r'a\) ', ki):
            continue
        grupper = {}
        for e, t in bitar:
            grupper.setdefault(t, []).append(e + ')')
        antal = len(q.get('spelDelar') or [])
        if len(grupper) == 1 and len(bitar) == antal:
            ny = bitar[0][1]
        else:
            ny = ' '.join(' och '.join(e) + ' ' + t for t, e in grupper.items())
        print(kurs, uid, '|', ki, '->', ny)
        q = k.kopia(uid); q['kgInstruktion'] = ny; k.byt(q)
    k.spara(skriv)
k = Kortbyte('mato1')
q = k.kopia('3.272')
q['t'] = q['t'].replace('ett öppet förvaringsfack med volymen</p>', 'ett öppet förvaringsfack med volymen \\(V(x)\\) cm³, där</p>')
assert 'volymen \\(V(x)\\) cm³, där' in q['t']
k.byt(q)
k.spara(skriv)
