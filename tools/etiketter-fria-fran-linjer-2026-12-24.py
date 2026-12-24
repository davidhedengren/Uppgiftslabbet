r"""Kvalitetslyftet omgång 216: etiketter som låg över kurvor, föremål eller varandra i tjugotvå kort.

Alla figurer i de sex bankerna har ritats ut och textens plats jämförts med linjerna. Tjugotvå kort behövde ändras. I Fy2 1.29 låg
vinkelbågen för 45° under marklinjen, eftersom den stod utanför den grupp som flyttar resten av figuren.

    python -X utf8 tools/etiketter-fria-fran-linjer-2026-12-24.py [--skriv]
"""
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

HALO = ' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"'
TRAFFAR = set()
BYTEN = {
    'fy1': {
        '3.27': [('<text x="321.4" y="222.0" font-family="Arial,sans-serif" font-size="13" text-anchor="start"',
                  '<text x="308.0" y="222.0" font-family="Arial,sans-serif" font-size="13" text-anchor="end"')],
        '3.333': [('text-anchor="middle">4,0 m/s', 'text-anchor="middle"' + HALO + '>4,0 m/s')],
        '5.237': [('<text x="482" y="245" text-anchor="end"', '<text x="516" y="212" text-anchor="end"')],
    },
    'fy2': {'1.29': 'bage'},
    'matf1': {
        '3.10': [('<text x="300" y="181" font-size="12"', '<text x="331" y="185" font-size="12"')],
        '3.69': [('<text x="168" y="94" font-size="14">', '<text x="144" y="95" font-size="13">')],
    },
    'mato1': {
        '1.176': [('<text x="173.2" y="121.9"', '<text x="140.0" y="140.0"')],
        '1.244': [('<text x="85.8" y="142.0"', '<text x="87.0" y="124.0"'), ('<text x="291.3" y="142.0"', '<text x="293.0" y="124.0"'),
                  ('<text x="307.8" y="82.6"', '<text x="250.0" y="50.0"')],
        '1.245': [('<text x="68.9" y="142.0"', '<text x="69.0" y="124.0"'), ('<text x="309.1" y="142.0"', '<text x="307.0" y="124.0"'),
                  ('<text x="302.7" y="113.9"', '<text x="250.0" y="50.0"')],
        '1.255': [('<text x="85.7" y="148.9"', '<text x="85.7" y="168.0"'), ('<text x="230.4" y="172.9"', '<text x="246.0" y="171.0"'),
                  *((f'<text x="{x}" y="155.4"', f'<text x="{x}" y="130.0"') for x in ('34.0', '85.7', '137.3', '189.0'))],
        '2.39': [('x="256.00" y="126.44"', 'x="340.00" y="56.00"')],
        '2.651': [('<text x="326.8" y="150.3"', '<text x="326.8" y="137.0"')],
        '3.253': [('<text x="222.0" y="30"', '<text x="199.0" y="30"')],
        '3.442': [('<text x="230" y="197"', '<text x="218" y="203"')],
    },
    'mato2': {
        '1.04': [('<text x="172" y="103"', '<text x="143" y="103"'), ('<text x="153" y="205"', '<text x="172" y="215"')],
        '1.129': [('x="235.8" y="190.6"', 'x="212.0" y="217.0"'), ('x="438.6" y="190.5"', 'x="405.0" y="55.0"')],
        '3.10': [('<text x="415" y="225"', '<text x="415" y="212"')],
        '3.64': [('<text x="307.2" y="152.6"', '<text x="75.0" y="62.0"')],
        '3.66': [('<text x="363.3543911069815" y="192.12556645888714"', '<text x="305" y="190"')],
        '3.212': [('<text x="342.3" y="94.6"', '<text x="366" y="113"')],
        '3.218': [('x="350.6" y="87.7"', 'x="265.0" y="87.7"')],
        '4.664': [('<text x="370.0" y="198.0"', '<text x="392.0" y="198.0"')],
    },
}


def rita(uid, byten, svg):
    if byten == 'bage':
        m = re.search(r'</g><!-- vinkelbåge -->([\s\S]*?)</svg>$', svg)
        return svg[:m.start()] + '<!-- vinkelbåge -->' + m[1] + '</g></svg>' if m else svg
    for gammal, ny in byten:
        TRAFFAR.update({(uid, gammal)} if gammal in svg or ny in svg else ())
        svg = svg.replace(gammal, ny)
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    lista = open(cirklar.LISTA, encoding='utf-8', newline='').read()
    ny_lista = lista
    for kurs, kort in BYTEN.items():
        k = Strangbyte(kurs)
        for uid, byten in kort.items():
            def byt(svg):
                global ny_lista
                ut = rita(uid, byten, svg)
                ny_lista = ny_lista.replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = k.kopia(uid)
            q['t'] = cirklar.ga(q['t'], byt)
            for n in ('s', 'spelIntro', 'spelDelar'):
                if n in q:
                    q[n] = cirklar.ga(q[n], byt)
            if q != k.Q[uid]:
                k.byt(q)
            assert byten == 'bage' or all((uid, g) in TRAFFAR for g, _ in byten), uid
        k.spara(skriv)
    if ny_lista != lista and skriv:
        open(cirklar.LISTA, 'w', encoding='utf-8', newline='').write(ny_lista)
