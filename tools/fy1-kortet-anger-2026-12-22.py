r"""”Kortet anger …” i Fy1-facit blir vanligt läroboksspråk (kvalitetslyftet fas 5, omgång 21, 2026-12-22). Idempotent.

  python -X utf8 tools/fy1-kortet-anger-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BYTEN = [
    (r'med kortets givna värde', 'med det givna värdet'),
    (r'Kortet anger 203(\s)W som elektrisk effekt\.', r'Den elektriska effekten är 203\1W.'),
    (r'Utgå från kortets givna ström (0,05455\sA)', r'Strömmen är \1'),
    (r'Kortet anger lyftarbetet ', 'Lyftarbetet är '),
    (r'Kortet anger strömmen ', 'Strömmen är '),
    (r'Kortet anger redan strömmen genom resistorn och dess resistans\.', 'Både strömmen genom resistorn och resistansen är givna.'),
    (r'Kortet anger strömmarna (.*?)\. Använd dessa värden\.', r'Strömmarna är \1.'),
    (r'Kortet anger den inre resistansen ', 'Den inre resistansen är '),
    (r'Använd kortets givna ström (1,72\sA) och det inre spänningsfallet\.', r'Strömmen är \1.'),
    (r'Kortet anger den ursprungliga strömmen ', 'Den ursprungliga strömmen är '),
    (r'Använd kortets givna resistans (10,9\sΩ)', r'Den ena resistansen är \1'),
    (r'Kortet anger energin ', 'Energin är '),
    (r'Kortet anger värmen ', 'Batteriet tar upp värmen '),
    (r'Kortet anger (18,5\sW)', r'Effekten är \1'),
    (r'Kortet anger dosen (14\sGy)\. Använd detta givna värde\.', r'Dosen är \1.'),
]


def main():
    k = Kortbyte('fy1')
    for u in k.bank:
        q = k.kopia(u['id'])
        for d in [q] + (q.get('spelDelar') or []):
            s = d.get('s')
            if not isinstance(s, str) or 'ortet' not in s:
                continue
            for a, b in BYTEN:
                s = re.sub(a, b, s)
            if s != d['s']:
                d['s'] = s
                k.byt(q)
    kvar = [u['id'] for u in k.bank for d in [k.nya.get(u['id'], u)] + (k.nya.get(u['id'], u).get('spelDelar') or []) if re.search('[Kk]ortet anger|[Kk]ortets givna', str(d.get('s')))]
    assert not kvar, kvar
    k.spara('--skriv' in sys.argv)
    return k


if __name__ == '__main__':
    main()
