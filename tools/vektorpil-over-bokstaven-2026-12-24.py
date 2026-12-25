r"""Kvalitetslyftet omgång 222: vektorer har pil över bokstaven även i figuren, som \(\vec v\) i texten.

I Ma1 4.190 säger frågan vilken vektor som ska skrivas. I Ma3c 4.48 gick rampens vinkeletikett över linjen och vinkelbågen
slutade före den.

    python -X utf8 tools/vektorpil-over-bokstaven-2026-12-24.py [--skriv]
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
    'ma1': '4.87 4.91 4.99 4.100 4.101 4.125 4.130 4.139 4.155 4.158 4.187 4.190 4.196 4.770 4.773 4.779 4.780 4.821'.split(),
    'mato1': ['4.48'],
}
ETIKETT = re.compile(r'(<text\b([^>]*)>)([abcduvw])((?: = \([^<]*)?</text>)(?!<path d="M[\d.]+ [\d.]+ h[\d.]+ m-3 -3)')
RAMP = [
    ('<path d="M77 175 A22 22 0 0 0 76 167" fill="none" stroke="currentColor"/>',
     '<path d="M130 175 A75 75 0 0 0 125.5 149.4" fill="none" stroke="currentColor"/>'),
    ('<text x="82" y="162"', '<text x="137" y="169"'),
]


def attribut(a, namn, annars=''):
    m = re.search(rf'\b{namn}="([^"]*)"', a)
    return m[1] if m else annars


def pil(m):
    a = m[2]
    x, y, fs = (float(attribut(a, n)) for n in ('x', 'y', 'font-size'))
    bredd = fs * (0.6 if 'mono' in attribut(a, 'font-family').lower() else 0.56)
    x0 = x - bredd / 2 if attribut(a, 'text-anchor') == 'middle' else x
    hojd = 0.98 if m[3] in 'bd' else 0.8
    farg = attribut(a, 'fill', 'currentColor')
    return (f'{m[0]}<path d="M{x0 - 1:.1f} {y - hojd * fs:.1f} h{bredd + 2:.1f} m-3 -3 l3 3 l-3 3" '
            f'fill="none" stroke="{farg}" stroke-width="1.3"/>')


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    filer = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya = dict(filer)
    for kurs, kort in KORT.items():
        k = Strangbyte(kurs)
        for uid in kort:
            def byt(svg):
                ut = svg
                if kurs == 'ma1':
                    ut = ETIKETT.sub(pil, svg)
                else:
                    for gammal, ny in RAMP:
                        ut = ut.replace(gammal, ny)
                for f in nya:
                    nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if (kurs, uid) == ('ma1', '4.190'):
                q['t'] = q['t'].replace('Skriv vektorn.', r'Skriv vektorn \(\vec v\) i koordinatform.')
                q['s'] = q['s'].replace(r'<strong>Svar:</strong> \((5,\ 3)\)', r'<strong>Svar:</strong> \(\vec v=(5,\ 3)\)')
                q['s'] = q['s'].replace(r'\[\overrightarrow{AB}=(6-1', r'\[\vec v=\overrightarrow{AB}=(6-1')
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    for f, t in nya.items():
        if t != filer[f]:
            print('  ', os.path.basename(f))
            if skriv:
                open(f, 'w', encoding='utf-8', newline='').write(t)
