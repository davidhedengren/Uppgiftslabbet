r"""Kvalitetslyftet omgång 244: en exakt produkt skrivs med likhetstecken, även i ett överslag.

Fyra överslagskort i Ma1 skrev "4 · 2 ≈ 8 m²". Avrundningen görs när 3,8 blir 4, inte i multiplikationen. Facits
uträkning hade redan likhetstecken, men inte alternativen och svarsraden.

    python -X utf8 tools/overslaget-ar-lika-med-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RAKNING = re.compile(r'(?<![\d,])(\d[\d\s]*) ([·+]) (\d+) ≈ (\d[\d\s]*\d|\d)(?=\D)')
KORT = ('7.110', '7.175', '7.180', '7.182')


def tal(x):
    return int(re.sub(r'\s', '', x))


def exakt(text):
    """Byter ≈ mot = bara där räkningen går jämnt ut."""
    def byt(m):
        a, b = tal(m[1]), tal(m[3])
        return m[0].replace('≈', '=') if (a * b if m[2] == '·' else a + b) == tal(m[4]) else m[0]
    return RAKNING.sub(byt, text)


if __name__ == '__main__':
    k = Kortbyte('ma1')
    for id_ in KORT:
        q = k.kopia(id_)
        q['t'] = exakt(q['t'])
        q['s'] = exakt(q['s'])
        for a in q['alternativ']:
            a['txt'] = exakt(a['txt'])
        if id_ == '7.182':
            for o, f in [(q, 's')] + [(a, 'txt') for a in q['alternativ']]:
                o[f] = o[f].replace(', alltså ungefär en tiondel så mycket.', '.')
            for a in q['alternativ']:
                a['kommentar'] = a['kommentar'].replace('är tio gånger större än överslaget', 'är tio gånger så stort som överslaget')
            q['ledtrad'] = q['ledtrad'].replace('Hur många gånger större är kollegans svar?', 'Hur många gånger så stort är kollegans svar?')
        k.byt(q)
    k.spara('--skriv' in sys.argv)
