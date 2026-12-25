r"""Kvalitetslyftet omgång 221: koordinater i figurerna skrivs ”(7, 0)” med mellanslag, som i texten, inte ”(7,0)”.

I Ma3c 4.307 är området obegränsat; figuren hade två påhittade hörn, (10,0) och (10,8), som är borttagna. I 3.555 låg
punktens etikett på kurvan.

    python -X utf8 tools/koordinater-i-figurer-2026-12-24.py [--skriv]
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

EGNA = {
    '3.555': [('x="249.4" y="121.2"', 'x="200" y="110"')],
    '4.307': [
        ('<polygon points="48.0,40.9 104.0,132.4 216.0,224.0 328.0,224.0 328.0,40.9" fill="currentColor" opacity=".10" stroke="currentColor" stroke-width="2"/>',
         '<polygon points="48,18 48,40.9 104,132.4 216,224 356,224 356,18" fill="currentColor" opacity=".10"/>'
         '<polyline points="48,40.9 104,132.4 216,224" fill="none" stroke="currentColor" stroke-width="1.5"/>'),
        ('<circle cx="328.0" cy="224.0" r="3.5" fill="currentColor"/>', ''), ('<circle cx="328.0" cy="40.9" r="3.5" fill="currentColor"/>', ''),
        ('<text x="334.0" y="218.0" font-size="12.47" fill="currentColor">(10, 0)</text>', ''),
        ('<text x="334.0" y="34.9" font-size="12.47" fill="currentColor">(10, 8)</text>', ''),
    ],
}
ETIKETT = re.compile(r'(<text\b[^>]*>)([^<]*)')


def text(t):
    t = re.sub(r'\(([-−]?\d+),([-−]?\d+)\)', r'(\1, \2)', t)
    t = re.sub(r'^([uv])=\(', r'\1 = (', t)
    return re.sub(r'(?<![\w)])-(?=\d)', '−', t).replace('(a+b)^n', '(a + b)ⁿ')


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    filer = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya = dict(filer)
    for kurs, kort in {'ma1': ['3.188', '4.87', '4.139'], 'matf1': ['1.144'], 'mato2': ['3.44'],
                       'mato1': ['3.555', '4.04', '4.09', *(f'4.{n}' for n in range(300, 308)), '4.407', '4.408', '3.775']}.items():
        k = Strangbyte(kurs)
        for uid in kort:
            def byt(svg):
                ut = ETIKETT.sub(lambda m: m[1] + text(m[2]), svg)
                for gammal, ny in EGNA.get(uid, ()) if kurs == 'mato1' else ():
                    ut = ut.replace(gammal, ny)
                for f in nya:
                    nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    for f, t in nya.items():
        if t != filer[f] and skriv:
            open(f, 'w', encoding='utf-8', newline='').write(t)
