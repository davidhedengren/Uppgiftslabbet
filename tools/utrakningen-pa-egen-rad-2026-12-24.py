r"""Kvalitetslyftet omgång 223: uträkningen står på egen rad i facit, inte inne i en mening.

”Insättning ger konstanten 2” visar inte hur man räknade. I listan står kort, rubrikens början och stegets nya innehåll;
¶ skiljer styckena och \[…\] blir en beräkning på egen rad.

    python -X utf8 tools/utrakningen-pa-egen-rad-2026-12-24.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

STEG = re.compile(r'(<li><p class="facit-rubrik">)((?:(?!</p>).)*)(</p>)((?:(?!</li>)[\s\S])*)(</li>)')


def stycke(d):
    return f'<div class="facit-matte">{d}</div>' if d.startswith(r'\[') else f'<p>{d}</p>'


def las():
    ut, kurs = {}, None
    with open(__file__.replace('.py', '.txt'), encoding='utf-8') as f:
        for rad in f.read().splitlines():
            if rad.startswith('# '):
                kurs = rad[2:]
            elif rad:
                uid, rubrik, kropp = rad.split(' | ', 2)
                ut.setdefault(kurs, {}).setdefault(uid, []).append((rubrik, ''.join(map(stycke, kropp.split(' ¶ ')))))
    return ut


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in las().items():
        k = Kortbyte(kurs)
        for uid, rader in kort.items():
            q = k.kopia(uid)
            texter = [q] + [d for d in q.get('spelDelar') or [] if d.get('s')]
            for rubrik, kropp in rader:
                antal = 0

                def byt(m):
                    global antal
                    if m[2].startswith(rubrik):
                        antal += 1
                        return m[1] + m[2] + m[3] + kropp + m[5]
                    return m[0]
                for d in texter:
                    d['s'] = STEG.sub(byt, d['s'])
                assert antal, (kurs, uid, rubrik)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
