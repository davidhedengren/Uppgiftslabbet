r"""Decimalkomma i formler skrivs {,} så att det inte blir ett mellanrum efter kommat (kvalitetslyftet fas 5, 2026-12-22).

Bara tal som följer på ett likhets-, olikhets- eller gångertecken ändras, och några få utpekade formler, så att
koordinater och uppräkningar står kvar. Idempotent.

  python -X utf8 tools/decimalkomma-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

KORT = {
    'fy2': '2.103 2.135 4.37 4.48', 'ma1': '4.174', 'matf1': '4.136', 'mato1': '1.568 1.572 2.01 3.470',
    'mato2': '1.343 1.516 1.306 2.279 2.281 2.282 2.184 3.100 3.05 3.19 3.445 3.254 3.39 3.41 3.255 3.103 3.110 3.128 3.131 2.729 4.628',
}
RX = re.compile(r'((?:=|<|>|&lt;|&gt;|\\lt|\\gt|\\le|\\ge|\\approx|\\cdot|P\(|\\cos\()\s*-?\d+),(?=\d+(?!\d*[,;]))')


def ratta(x):
    if isinstance(x, dict):
        return {n: ratta(v) if n in ('t', 's', 'ledtrad', 'spelIntro', 'spelDelar', 'fraga', 'kgInstruktion') else v for n, v in x.items()}
    if isinstance(x, list):
        return [ratta(v) for v in x]
    if isinstance(x, str):
        return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', lambda m: RX.sub(r'\1{,}', m[0]), x, flags=re.S)
    return x


for kurs, uids in KORT.items():
    k = Strangbyte(kurs)
    for uid in uids.split():
        k.byt(ratta(k.kopia(uid)))
    k.spara('--skriv' in sys.argv)
