r"""Kvalitetslyftet omgång 272: en svarsrad med ord slutar med punkt, och ett kort blandar inte.

"Svar: Cirka 200 kr" och "Svar: Alla reella tal" saknade punkt i Ma1, Ma3c och några kort till, medan fysiken och Matf1
nästan alltid har punkt. Svarsrader med bara tal, uttryck och enhet är orörda, utom i kort där någon annan svarsrad har
punkt. Delkorten följer sitt kort.

    python -X utf8 tools/svar-med-ord-slutar-med-punkt-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RAD = re.compile(r'(<p class="facit-svar"><strong>Svar:</strong>)(.*?)(\s*)(</p>)', re.S)


def slut(x):
    return x.rstrip().endswith(('.', '!', '?', '…'))


def ord_i(x):
    """Ord utanför formler: minst ett på tre bokstäver och ett till på två."""
    y = re.sub(r'<[^>]+>', ' ', re.sub(r'\\\(.*?\\\)', ' ', x, flags=re.S))
    return bool(re.search(r'[a-zåäöA-ZÅÄÖ]{3,} (?:.*[a-zåäö]{2,})', y, re.S))


def ratta(s, alla):
    def byt(m):
        if slut(m[2]) or not m[2].strip() or not (alla or ord_i(m[2])):
            return m[0]
        return m[1] + m[2] + '.' + m[3] + m[4]
    return RAD.sub(byt, s)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_ in list(k.Q):
            q = k.Q[id_]
            if q.get('historisk') or 'facit-svar' not in (q.get('s') or ''):
                continue
            rader = [m[2] for m in RAD.finditer(q['s'])]
            alla = any(slut(r) or ord_i(r) for r in rader)
            objekt = [q, *(q.get('spelDelar') or [])]
            if all(ratta(o.get('s') or '', alla) == (o.get('s') or '') for o in objekt):
                continue
            q = k.kopia(id_)
            for o in [q, *(q.get('spelDelar') or [])]:
                if o.get('s'):
                    o['s'] = ratta(o['s'], alla)
            k.byt(q)
        k.spara(skriv)
