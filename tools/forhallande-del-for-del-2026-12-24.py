r"""Kvalitetslyftet omgång 266: facit om förhållanden visar de steg som används.

Fem Ma1-facit hade rubriken "helheten består av a+b lika stora delar", men räknade aldrig med helheten. Nu säger
rubrikerna vad en del är och hur många delar som söks, på samma sätt som i 0.970 och 0.971.

    python -X utf8 tools/forhallande-del-for-del-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

STEG = {
    '0.790': [('Sockret är 1 del', r'\text{1 del}=150\ \mathrm g'), ('Mjölet är 4 delar', r'4\cdot150=600\ \mathrm g')],
    '0.969': [('Saften är 1 del', r'\text{1 del}=2\ \mathrm{dl}'), ('Vattnet är 4 delar', r'4\cdot2=8\ \mathrm{dl}')],
    '0.974': [('Bredden är 16 delar', r'\text{1 del}=\frac{1{,}2}{16}=0{,}075\ \mathrm m'), ('Höjden är 9 delar', r'9\cdot0{,}075=0{,}675\ \mathrm m')],
    '0.1025': [('Mjölet är 5 delar', r'\text{1 del}=\frac{500}{5}=100\ \mathrm g'), ('Vattnet är 3 delar', r'3\cdot100=300\ \mathrm g')],
    '0.1222': [('Saften är 1 del', r'\text{1 del}=3\ \mathrm{dl}'), ('Vattnet är 5 delar', r'5\cdot3=15\ \mathrm{dl}')],
}

if __name__ == '__main__':
    k = Kortbyte('ma1')
    for id_, steg in STEG.items():
        q = k.kopia(id_)
        li = ''.join(f'<li><p class="facit-rubrik">{r}</p><div class="facit-matte">\\[{m}\\]</div></li>' for r, m in steg)
        ny, n = re.subn(r'(<ol class="facit-steglista"[^>]*>).*?(</ol>)', lambda m: m[1] + li + m[2], q['s'], count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'{id_}: hittar inte steglistan')
        q['s'] = ny
        k.byt(q)
    k.spara('--skriv' in sys.argv)
