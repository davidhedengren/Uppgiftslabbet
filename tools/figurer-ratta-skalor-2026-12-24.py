r"""Kvalitetslyftet omgång 259: figurer i Ma3c och Matf1 med ojämn skala, dold text eller ord som inte hör dit.

- 3.247, 3.327, 3.328 och 3.356: talen på axeln låg inte på lika avstånd.
- 3.299 och 3.457: marginalerna ritades inte i rätt proportion.
- 3.48, 3.53, 3.262, 4.215, 4.629, 4.631, 2.767, 2.768, 2.773, 3.1032: texten låg på en linje.
- 3.53 fick tal på axlarna, 3.301 en ritad radie, 4.412 och 4.422 en vinkelbåge.
- Matf1 1.147, 1.171 och 3.111: texten låg på cirkeln.
- Hela koordinater skrivs "(0, 8)" även i 18 äldre figurer.

    python -X utf8 tools/figurer-ratta-skalor-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)


def kubisk():
    f = lambda x: x ** 3 / 3 - x * x / 2 - 2 * x + 0.8
    p = [(195 + 45 * x, 130 - 24 * f(x)) for x in (i / 20 for i in range(-46, 66))]
    return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in p)


def etikett(x, y, nx, ny):
    return [(f'x="{x}" y="{y}" text-anchor="start" dominant-baseline', f'x="{nx}" y="{ny}" text-anchor="start" dominant-baseline')]


TAL = ''.join(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="12.8" fill="#2B2527">{t}</text>' for x, y, a, t in [
    (158, 149, 'middle', '1'), (258.3, 149, 'middle', '2'), (362, 149, 'middle', '3'), (38, 91, 'end', '1'), (38, 45, 'end', '2'),
    (38, 137, 'end', '0'), (38, 183, 'end', '−1'), (376, 131, 'middle', 'x'), (55, 26, 'middle', 'y')])

BYT = {
    '3.247': [('48,205 48,145 330,55', '48,205 48,155 330,55'), ('x1="48" y1="145" x2="330"', 'x1="48" y1="155" x2="330"'), ('x="42" y="149"', 'x="42" y="159"')],
    '3.327': [('M70 160 L175 70', 'M70 150 L175 70'), ('x="45" y="165"', 'x="45" y="155"')],
    '3.328': [('L310 175', 'L310 155'), ('x="45" y="180"', 'x="45" y="160"'), ('x="305" y="145"', 'x="306" y="117"')],
    '3.356': [('M60 175 C105 175,110 55,145 55 C190 55,205 180,255 180 C300 180,315 85,338 68', kubisk()),
              ('x1="145" y1="125" x2="145"', 'x1="150" y1="125" x2="150"'), ('x="141" y="151"', 'x="143" y="151"'),
              ('x1="255" y1="125" x2="255"', 'x1="285" y1="125" x2="285"'), ('x="251" y="151"', 'x="281" y="122"'),
              ('x="326" y="63"', 'x="347" y="100"')],
    '3.299': [('x="105" y="66" width="180" height="104"', 'x="95" y="68" width="200" height="100"'), ('x2="105" y2="220"', 'x2="95" y2="220"'),
              ('x="90" y="235"', 'x="85" y="235"'), ('x2="326" y2="66"', 'x2="326" y2="68"'), ('x="336" y="50"', 'x="336" y="52"')],
    '3.457': [('x="105" y="64" width="180"', 'x="99" y="64" width="192"'), ('x2="105" y2="220"', 'x2="99" y2="220"'), ('x="90" y="237"', 'x="87" y="237"')],
    '3.48': [('x="288" y="122"', 'x="318" y="110"')],
    '3.53': [('x="82.3" y="153.7"', 'x="92" y="180"'), ('positiv del</text></svg>', 'positiv del</text>' + TAL + '</svg>')],
    '3.262': [('x="88" y="157"', 'x="79" y="157"')],
    '3.301': [('<text x="284" y="123" font-size="13">r</text>',
               '<line x1="265" y1="120" x2="323" y2="120" stroke="#2B2527" stroke-width="1.5"/><text x="294" y="113" text-anchor="middle" font-size="13">r</text>')],
    '3.787': [('>30−x<', '>30 − x<')],
    '4.215': [('x="105" y="73" text-anchor="start"', 'x="88" y="76" text-anchor="end"')],
    '4.629': [('x="121.6" y="142.5"', 'x="68" y="165"')],
    '4.631': [('x="152.6" y="154.4"', 'x="205" y="152"')],
    '4.562': [('AC = 14 cm    BD = 10 cm', 'AC = 14 cm, BD = 10 cm')],
    '1.911': [('Hörnen klipps bort; kanterna viks upp.', 'Hörnen klipps bort och kanterna viks upp.')],
    '2.767': etikett(275, 106, 275, 136),
    '2.768': etikett(275, '111.769', 275, '141.769'),
    '2.773': etikett(242, '164.636', 242, '194.636'),
    '3.1032': etikett(275, 101, 275, 131),
}
for uid in ('4.179', '4.229'):
    BYT[uid] = [(r'<text x="25" y="224" font-size="12">Horisontell placering skiljer studsar åt.</text>', '')]
MATF = {
    '1.171': [(f'x="{x}" y="{y}" font-size="15" fill="{f}" text-anchor="middle"', f'x="{nx}" y="{ny}" font-size="15" fill="{f}" text-anchor="middle"')
              for x, nx, f in [(118, 55, '#2C62A8'), (308, 372, '#2E7D52')] for y, ny in [(82, 136), (99, 153)]],
    '1.147': [('x="210" y="260"', 'x="210" y="243"')],
    '3.111': [('x="153" y="47"', 'x="146" y="33"')],
}
BYT.update(MATF)  # inga av id:na finns i Ma3c-listan
HELA = ['4.142', '4.145', '4.148', '4.154', '4.190', '4.199', '4.217', '4.218', '4.219', '4.220', *(f'1.{n}' for n in range(1056, 1064))]
CIRKEL = {'4.412': (225, 118), '4.422': (50, 25)}


def ny_figur(uid, svg):
    if uid in CIRKEL:
        cirklar.VINKEL[uid] = CIRKEL[uid]
        return cirklar.cirkel(uid) if '225°' in svg or '50°' in svg else svg
    if uid in HELA:
        return re.sub(r'>(\([−-]?\d+); ([−-]?\d+\))<', r'>\1, \2<', svg)
    for gammalt, nytt in BYT[uid]:
        if not (nytt and nytt in svg):
            svg = svg.replace(gammalt, nytt)
    if uid in ('4.179', '4.229'):
        svg = svg.replace('height="240" viewBox="0 0 430 240"', 'height="210" viewBox="0 0 430 210"')
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    for kurs, kort in (('mato1', [*(u for u in BYT if u not in MATF), *HELA, *CIRKEL]), ('matf1', [*MATF])):
        k = cirklar.Strangbyte(kurs)
        for uid in kort:
            def byt(svg):
                ny = ny_figur(uid, svg)
                if ny != svg:
                    for f in nya:
                        nya[f] = nya[f].replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
                return ny
            q = k.kopia(uid)
            ny = cirklar.ga(q, byt)
            if ny != q:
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
