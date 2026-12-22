"""3.424 i Ma3c: \\(x\\le1\\) och \\(x\\lt1\\) ska båda godtas när frågan är var funktionen växer. Facit har ändpunkterna med, som i övriga områden.

  python -X utf8 tools/ma3-3424-monotoni-2026-12-22.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

k = Kortbyte('mato1')
q = k.kopia('3.424')
q['svarFormat'] = ['intervall_monotoni', 'intervall_monotoni']
for gammal, ny in ((r'F växer för \(x\lt1\) och \(x\gt3\), och avtar för \(1\lt x\lt3\).', r'\(F\) är växande för \(x\le1\) och \(x\ge3\) och avtagande för \(1\le x\le3\).'),
                   (r'a) \(x\lt1\) eller \(x\gt3\), b) \(1\lt x\lt3\)</p>', r'a) \(x\le1\) eller \(x\ge3\). b) \(1\le x\le3\).</p>')):
    assert (gammal in q['s']) != (ny in q['s']), gammal
    q['s'] = q['s'].replace(gammal, ny)
k.byt(q)
k.spara('--skriv' in sys.argv)
