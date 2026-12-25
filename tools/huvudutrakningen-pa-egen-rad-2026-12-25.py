# -*- coding: utf-8 -*-
"""Omgång 340 (2026-12-25): huvuduträkningen står på egen rad i facit (FACITMALL), inte mitt i en mening.

Raderna finns i .txt-filen med samma namn.
Körs: python -X utf8 tools/huvudutrakningen-pa-egen-rad-2026-12-25.py [--skriv]
"""
import os, re, sys
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte

def las():
    ut, kort, par = [], None, None
    for rad in open(os.path.join(HAR, 'huvudutrakningen-pa-egen-rad-2026-12-25.txt'), encoding='utf-8'):
        rad = rad.rstrip('\r\n')
        if rad.startswith('## '):
            kort = (*rad[3:].split(), []); ut.append(kort)
        elif rad.startswith('- '):
            par = [rad[2:], '']; kort[2].append(par)
        elif rad.startswith('+ '): par[1] += '<p>%s</p>' % rad[2:]
        elif rad.startswith('$ '): par[1] += r'<div class="facit-matte">\[%s\]</div>' % rad[2:]
    return ut

if __name__ == '__main__':
    banker = {}
    for kurs, i, par in las():
        k = banker.setdefault(kurs, [Kortbyte(kurs), 0])
        q = k[0].kopia(i); s = q['s']
        for borjan, ny in par:
            if ny in s: continue
            traff = [m for m in re.finditer(r'<p>((?:(?!</p>).)*)</p>', s, re.S) if m.group(1).replace('\u00a0', ' ').startswith(borjan)]
            assert len(traff) == 1, (kurs, i, borjan, len(traff))
            s = s[:traff[0].start()] + ny + s[traff[0].end():]
        if s != q['s']:
            q['s'] = s; k[0].byt(q); k[1] += 1
    for kurs, (k, n) in banker.items():
        print(kurs, '%d kort ändrade' % n if n else 'inga ändringar')
        k.spara('--skriv' in sys.argv)
