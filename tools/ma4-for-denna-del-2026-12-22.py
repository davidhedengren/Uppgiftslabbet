r"""”För denna del gäller …” i Ma4-delfrågor blir vanligt språk (kvalitetslyftet fas 5, 2026-12-22). Idempotent.

  python -X utf8 tools/ma4-for-denna-del-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

EGNA = {
    ('1.121', 'c'): ('För denna del gäller', 'Vinkeln har'),
    ('1.130', 'b'): ('För denna del gäller', 'Vinkeln har'),
    ('1.53', 'b'): ('För denna del gäller', 'Funktionen är'),
    ('1.325', 'b'): ('För denna del är sektorns radie 6 cm', 'Sektorns radie är 6 cm'),
    ('2.07', 'c'): ('För denna del gäller', 'Den sammansatta funktionen är'),
    ('2.144', 'derivata'): ('För denna del kan den inre funktionen tas som', 'Den inre funktionen är'),
    ('2.210', 'derivata'): (r'För denna del gäller \(g(x)=x^2+1\) och', r'Den inre funktionen är \(g(x)=x^2+1\) och den yttre är'),
    ('2.119', 'b'): ('För denna del är areafunktionen', 'Areafunktionen är'),
    ('4.93', 'b'): ('För denna del är', 'Konstanterna är'),
}


def enkel(s):
    s = re.sub(r"För denna del gäller (?=\\\(f'\(x\))", 'Derivatan är ', s)
    s = re.sub(r'För denna del (gäller|är) (?=\\\([ak](=|\\approx))', 'Konstanten är ', s)
    return s.replace(', dvs det tal', ', alltså det tal')


def main():
    k = Kortbyte('mato2')
    for (uid, e), (a, b) in EGNA.items():
        q = k.kopia(uid)
        d = next(d for d in q['spelDelar'] if d['etikett'] == e)
        assert a in d['fraga'] or b in d['fraga'], (uid, e)
        d['fraga'] = d['fraga'].replace(a, b)
        k.byt(q)
    for u in k.bank:
        q = k.kopia(u['id'])
        for d in q.get('spelDelar') or []:
            if isinstance(d.get('fraga'), str) and 'ör denna del' in d['fraga']:
                d['fraga'] = enkel(d['fraga'])
                k.byt(q)
    kvar = [u['id'] for u in k.bank for d in (k.nya.get(u['id'], u).get('spelDelar') or []) if 'ör denna del' in str(d.get('fraga'))]
    assert not kvar, kvar
    k.spara('--skriv' in sys.argv)
    return k


if __name__ == '__main__':
    main()
