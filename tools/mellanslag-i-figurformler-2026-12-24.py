r"""Kvalitetslyftet omgång 222: formler i figurerna skrivs ”y = x + 2” med mellanslag, som i de andra figurerna. I Ma4 3.177 och Ma3c 3.255, 3.270,
3.285 och 3.523 låg en etikett på kurvan.

    python -X utf8 tools/mellanslag-i-figurformler-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

KORT = {
    'ma1': ['2.233', '6.10'],
    'mato1': '2.223 3.247 3.255 3.259 3.270 3.280 3.285 3.464 3.523 3.740 3.776'.split(),
    'mato2': '1.90 3.80 3.100 3.21 3.58 3.177'.split(),
}
LAGEN = [
    ('<text x="345" y="222"', '<text x="412" y="226"'),
    ('<text x="285" y="70" font-size="13.13" fill="#2A5D9E"', '<text x="126" y="86" font-size="13.13" fill="#2A5D9E"'),
    ('<text x="303.2" y="97.3"', '<text x="334" y="104"'),
    ('<text x="370.7" y="41" text-anchor="end"', '<text x="318" y="41" text-anchor="end"'),
    ('>(a,18)<', '>(a, 18)<'),
]
ETIKETT = re.compile(r'(<text\b[^>]*>)([^<]*)(</text>)')


def formel(m):
    t = m[2]
    if '=' not in t:
        return m[0]
    t = re.sub(r'\s*=\s*', ' = ', t)
    t = re.sub(r'(?<=[\w²³₁₂)])\s*([+−])\s*(?=[\w√(])', r' \1 ', t)
    return m[1] + t + m[3]


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    filer = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya = dict(filer)
    for kurs, kort in KORT.items():
        k = Strangbyte(kurs)
        for uid in kort:
            def byt(svg):
                ut = ETIKETT.sub(formel, svg)
                for gammal, ny in LAGEN:
                    ut = ut.replace(gammal, ny)
                for f in nya:
                    nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    for f, t in nya.items():
        if t != filer[f]:
            print('  ', os.path.basename(f))
            if skriv:
                open(f, 'w', encoding='utf-8', newline='').write(t)
