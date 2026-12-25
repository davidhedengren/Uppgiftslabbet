r"""Kvalitetslyftet omgång 275: axeltal och etiketter som låg på en axel eller en pil.

Omgång 261 flyttade tal bort från kurvorna, men i en del figurer hamnade talet i stället på axeln. De står nu på den
fria sidan av axeln. Där ingen sida är fri får talet en vit kant och ritas sist. Raderna för de gamla lägena tas bort ur
figurtal-bredvid-linjen-2026-12-24.txt.

    python -X utf8 tools/etiketter-fria-fran-linjer-2026-12-25.py [--skriv]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

VIT = ' paint-order="stroke" stroke="#fff" stroke-width="4"'
# (text, gammalt x, gammalt y, nytt x, nytt y, vit kant)
FLYTT = {
    'fy1': {
        '4.220': [('4,0 cm', '114.375', '204', '166', '222', False)],
        '4.851': [('36 N', '140', '210.90169943749473', '118', '180', False)],
        '4.1323': [('F', '275.9', '127.9', '275.9', '119', False)],
    },
    'mato1': {
        '1.911': [('x (cm)', '356', '229.0', '356', '214.0', False)],
        '2.93': [('−1', '107.1', '263.8', '107.1', '249.5', False)],
        '2.103': [('−2', '32.7', '247.8', '32.7', '233.5', False)],
        '2.651': [('−1', '107.1', '166.1', '107.1', '151.5', False), ('−5', '180.9', '232.3', '195', '232.3', False)],
        '3.587': [('y = 0,7', '96.0', '74.8', '70.0', '74.8', False)],
        '3.1184': [('−4', '227.4', '342', '217', '342', True)],
        '3.1276': [('t (h)', '285', '145', '285', '136', False)],
        '4.11': [('210°', '152.8', '103.6', '142', '103.6', False)],
    },
    'mato2': {
        '2.614': [('0,5', '130.6', '104.7', '120', '104.7', True)],
        '2.620': [('180°', '237.7', '146.4', '237.7', '136', False)],
        '2.622': [('2', '321.3', '224.8', '318', '212.5', False)],
        '2.635': [('−0,5', '241.3', '204.3', '264', '204.3', False)],
        '4.598': [('−1', '149.3', '175.3', '148', '163', False)],
    },
}


def flytta(svg, rader):
    for text, x, y, nx, ny, vit in rader:
        m = re.search(rf'<text(?=[^>]* x="{re.escape(x)}")(?=[^>]* y="{re.escape(y)}")[^>]*>{re.escape(text)}(?:<tspan.*?</tspan>)?</text>', svg)
        if not m:
            continue
        ny_ = m[0].replace(f' x="{x}"', f' x="{nx}"', 1).replace(f' y="{y}"', f' y="{ny}"', 1)
        ruta = re.search(r'<rect x="([\d.]+)" y="([\d.]+)"([^>]*fill="#fff"[^>]*)/>$', svg[:m.start()])
        if ruta:  # den vita rutan bakom texten följer med
            rx, ry = float(ruta[1]) + float(nx) - float(x), float(ruta[2]) + float(ny) - float(y)
            ny_ = f'<rect x="{rx:g}" y="{ry:g}"{ruta[3]}/>' + ny_
            svg = svg[:ruta.start()] + svg[m.start():]
            m = re.search(re.escape(m[0]), svg)
        svg = svg.replace(m[0], '', 1)
        if vit:
            ny_ = ny_.replace('<text', '<text' + VIT, 1)
        svg = svg[:-len('</svg>')] + ny_ + '</svg>' if vit else svg[:m.start()] + ny_ + svg[m.start():]
    return svg


def varv(v, rader):
    if isinstance(v, str):
        return re.sub(r'<svg[\s\S]*?</svg>', lambda m: flytta(m[0], rader), v) if '<svg' in v else v
    if isinstance(v, list):
        return [varv(x, rader) for x in v]
    if isinstance(v, dict):
        return {k: varv(x, rader) for k, x in v.items()}
    return v


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in FLYTT.items():
        k = Kortbyte(kurs)
        for id_, rader in kort.items():
            q = varv(k.kopia(id_), rader)
            if q != k.Q[id_]:
                k.byt(q)
        k.spara(skriv)
    namn = os.path.join(HAR, 'figurtal-bredvid-linjen-2026-12-24.txt')
    with open(namn, encoding='utf-8', newline='') as f:
        rader = f.read().splitlines(keepends=True)
    bort = {f'{kurs} {id_} ' + '|'.join((x, y, t)) for kurs, kort in FLYTT.items() for id_, r in kort.items() for t, x, y, *_ in r}

    def nyckel(rad):
        m = re.match(r'(\w+ \S+) \S+ \S+ (\S+) (\S+) \| (.*?)\r?\n?$', rad)
        return m and f'{m[1]} {m[2]}|{m[3]}|{m[4]}'
    kvar = [r for r in rader if nyckel(r) not in bort]
    print('listrader bort:', len(rader) - len(kvar))
    if skriv and len(kvar) != len(rader):
        with open(namn, 'w', encoding='utf-8', newline='') as f:
            f.write(''.join(kvar))
