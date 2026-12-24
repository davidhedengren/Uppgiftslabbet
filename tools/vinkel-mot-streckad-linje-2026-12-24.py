r"""Kvalitetslyftet omgång 222: en vinkelbåge går mellan två ritade linjer.

Skiftnyckelns 55° (Fy1 4.68) och vattenstrålarnas vinklar (Fy2 1.39, 1.61) räknas från en linje som inte var ritad; den är nu
streckad. I Ma1 4.45 stack bågen ut genom hypotenusan.

    python -X utf8 tools/vinkel-mot-streckad-linje-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)


def streck(x1, x2, y):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#9A959C" stroke-width="1.2" stroke-dasharray="5 4"/>'


BYTEN = {
    'fy1': {'4.68': [('<path d="M314.0,120.0 A34,34', streck(280, 330, 120) + '\n<path d="M314.0,120.0 A34,34')]},
    'fy2': {
        '1.39': [('<path d="M 104 168 A 32 32', streck(80, 132, 168) + '\n<path d="M 104 168 A 32 32')],
        '1.61': [('<path d="M 94.0 138.8 A 34 34', streck(72, 118, 138.8) + '\n<path d="M 94.0 138.8 A 34 34'),
                 ('x="102.577" y="120.633"', 'x="110" y="127"')],
    },
    'ma1': {'4.45': [('A40 40 0 0 0 102 160', 'A40 40 0 0 0 102 166'), ('<text x="126" y="176"', '<text x="118" y="180"')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    filer = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya = dict(filer)
    for kurs, kort in BYTEN.items():
        k = Strangbyte(kurs)
        for uid, par in kort.items():
            def byt(svg):
                ut = svg
                for gammal, ny in par:
                    if ny not in ut:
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
