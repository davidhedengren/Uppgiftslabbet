r"""Kvalitetslyftet omgång 265: Ma4-figurer där cirkeln låg fel och där en vit textkant bröt av kurvan.

- 4.571, 4.577, 4.584, 4.586, 4.590, 4.593, 4.596, 4.598, 4.599: cirkeln följer rutnätet, så att punkterna ligger på den.
  Rutorna är 2 procent högre än breda. I de fyra sista låg dessutom medelpunkten 3 px under origo.
- 18 figurer: den vita kanten bakom en etikett låg kvar där etiketten stod förut och gjorde ett hål i kurvan.
- 3.42: radien är ritad. 1.86: vinkeln får plats inne i sektorn. 2.124: måttet 2 cm står utanför pappret.
- 2.640: var 60:e grad på x-axeln i stället för var 30:e, så att talen får plats.
- Fy1 3.333: pilarna är ritade i skala, så texten "skiss, ej skalenlig" är borttagen.

    python -X utf8 tools/cirklar-och-vita-kanter-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import math
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

CIRKEL = ('4.571', '4.577', '4.584', '4.586', '4.590', '4.593', '4.596', '4.598', '4.599')
KANT = ('1.66', '1.162', '1.163', '1.37', '1.161', '1.164', '1.116', '1.165', '2.02', '2.60', '2.86', '3.31', '4.97', '4.112')
TILL_KANTEN = ('4.112',)  # här står kanten rätt, bredvid cirkeln, och siffran ska dit
OVRIGA = ('3.42', '1.86', '2.124', '2.640')
SKISS = ('3.333',)


def tal(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def attr(tagg, namn):
    m = re.search(rf'(?<![\w-]){namn}="([^"]*)"', tagg)
    return m[1] if m else None


def cirkel(uid, svg):
    lin = [{n: float(attr(m, n)) for n in ('x1', 'y1', 'x2', 'y2')} for m in re.findall(r'<line\b[^>]*stroke="#e3e9f0"[^>]*>', svg)]
    if not lin:
        return svg
    xs = sorted({r['x1'] for r in lin if r['x1'] == r['x2']})
    ys = sorted({r['y1'] for r in lin if r['y1'] == r['y2']})
    kvot = ((ys[-1] - ys[0]) / (len(ys) - 1)) / ((xs[-1] - xs[0]) / (len(xs) - 1))

    def byt(m):
        r = float(attr(m[0], 'r'))
        if r < 30:
            return m[0]
        ny = re.sub(r'(?<![\w-])r="[^"]*"', f'rx="{tal(r)}" ry="{tal(r * kvot)}"', m[0]).replace('<circle', '<ellipse')
        return ny.replace('cy="173.0"', 'cy="170.0"')
    return re.sub(r'<circle\b[^>]*>', byt, svg)


def kant(uid, svg):
    delar = re.split(r'(<text\b[^>]*>[^<]*</text>)', svg)
    texter = [i for i, d in enumerate(delar) if d.startswith('<text')]

    def lage(i):
        return float(attr(delar[i], 'x')), float(attr(delar[i], 'y'))

    def satt(i, x, y):
        delar[i] = re.sub(r'(?<![\w-])y="[^"]*"', f'y="{y}"', re.sub(r'(?<![\w-])x="[^"]*"', f'x="{x}"', delar[i], count=1), count=1)
    vita = [i for i in texter if (attr(delar[i], 'fill') or '').lower() == '#fff']
    for i in vita:
        ord_ = re.sub(r'<[^>]*>', '', delar[i])
        tvilling = [j for j in texter if j not in vita and re.sub(r'<[^>]*>', '', delar[j]) == ord_]
        if not tvilling:
            continue
        j = min(tvilling, key=lambda t: math.dist(lage(i), lage(t)))
        if 0.6 <= math.dist(lage(i), lage(j)) < 45:
            fran, till = (i, j) if uid in TILL_KANTEN else (j, i)
            satt(till, attr(delar[fran], 'x'), attr(delar[fran], 'y'))
            if attr(delar[i], 'text-anchor') != attr(delar[j], 'text-anchor'):
                raise SystemExit(f'{uid}: olika text-anchor på {ord_}')
    return ''.join(delar)


def ovriga(uid, svg):
    if uid == '3.42' and 'x2="118"' not in svg:
        svg = re.sub(r'(<text x=")192(" y=")120(" text-anchor=")end(" font-family="sans-serif" font-size=")14\.77("[^>]*>R = 5,0 cm)',
                     r'\g<1>160\g<2>121\g<3>middle\g<4>13\g<5>', svg)
        svg = svg.replace('</svg>', '<line x1="200" y1="130" x2="118" y2="130" stroke="#5C575E" stroke-width="1.6"/>'
                                    '<circle cx="200" cy="130" r="3" fill="#2B2527"/></svg>')
    if uid == '1.86':
        svg = svg.replace('M200 142 A35 35 0 0 0 177.7 109.4', 'M189 142 A24 24 0 0 0 173.7 119.6')
        svg = svg.replace('<text x="202" y="124"', '<text x="193" y="127"')
    if uid == '2.124':
        svg = re.sub(r'<text x="105" y="238" text-anchor="middle"([^>]*>2 cm)', r'<text x="84" y="252" text-anchor="end"\1', svg)
    if uid == '2.640':
        svg = re.sub(r'<text\b[^>]*>(?:30|90|150|210|270|330)°</text>', '', svg)
    return svg


def skiss(uid, svg):
    return re.sub(r'<text\b[^>]*>skiss, ej skalenlig</text>', '', svg)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    for kurs, plan in (('mato2', ((CIRKEL, cirkel), (KANT, kant), (OVRIGA, ovriga))), ('fy1', ((SKISS, skiss),))):
        k = cirklar.Strangbyte(kurs)
        for idn, gor in plan:
            for uid in idn:
                def byt(svg):
                    ny = gor(uid, svg)
                    if ny != svg:
                        for f in nya:
                            nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
                    return ny
                q = k.kopia(uid)
                ny = cirklar.ga(q, byt)
                if ny != k.Q[uid]:
                    q.clear()
                    q.update(ny)
                    k.byt(q)
                    antal += 1
        k.spara(skriv)
    if skriv:
        for f, text in nya.items():
            if text != listor[f]:
                open(f, 'w', encoding='utf-8', newline='').write(text)
    print('klart:' if skriv else 'förhandsvisning:', antal, 'kort')
