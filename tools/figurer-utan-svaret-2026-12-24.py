"""Kvalitetslyftet omgång 213: tre figurer ritades precis i det läge som eleven ska räkna fram.

Ma3c 3.558 och Ma4 2.138: rektangeln under y = 9 − x² hade höjden 6, som gick att läsa av på axeln och är höjden när
arean är störst. 3.558 visar nu rektangeln som frågan beskriver (bredd 2), 2.138 en rektangel med hörnet i x = 2,4.
Ma3c 3.728: tangenten till y = x³ ritades i x = √3, som är svaret. Den ritas nu i x = 1,5 och triangeln är skuggad.
Dessutom två fysikkort: 3.226 talade om motorcyklar men figuren visar bilar, och i 3.140 accelererade en "vagn"
med 12 m/s² till 60 m/s (nu en raketsläde).

    python -X utf8 tools/figurer-utan-svaret-2026-12-24.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVG = re.compile(r'<svg[\s\S]*?</svg>')


def ett(svg, monster, nytt):
    ut, n = re.subn(monster, lambda m: nytt, svg)
    assert n == 1, (n, monster)
    return ut


def fig3558(s):
    s = ett(s, r'<rect x="125\.0" y="86\.7" width="170\.1" height="103\.1"', '<rect x="160.9" y="52.4" width="98.2" height="137.4"')
    s = ett(s, r'font-size="14\.08" x="301\.0" y="138\.3">9 − x²', 'font-size="14.08" x="265.0" y="128.0">9 − x²')
    return ett(s, r'aria-label="[^"]*"', 'aria-label="Koordinatsystem med x från −3 till 3 och y från 0 till 10. En rektangel står på x-axeln under parabeln y = 9 − x², med de övre hörnen på parabeln. Bredden är märkt 2x och höjden 9 − x²."')


def fig2138(s):
    s = s.replace('M 133.6 250.0 133.6 120.4 264.4 120.4 264.4 250.0', 'M 108.4 250.0 108.4 180.0 289.6 180.0 289.6 250.0')
    s = ett(s, r'<text x="302\.8" y="118\.2"', '<text x="327.0" y="176.0"')
    return ett(s, r'aria-label="[^"]*"', 'aria-label="Koordinatsystem med x från −4 till 4 och y från 0 till 10. En rektangel har basen på x-axeln och de övre hörnen på parabeln y = 9 − x². Det övre högra hörnet är märkt (x, 9 − x²)."')


def fig3728(s):
    X, Y = lambda x: 48 + 147.27 * x, lambda y: 172.6 - 17.18 * y
    p = lambda x, y: f'{X(x):.1f} {Y(y):.1f}'
    # tangenten i x = 1,5: y = 6,75(x − 1); triangeln (1; 0), (1,5; 0), (1,5; 3,375)
    triangel = f'<path d="M {p(1, 0)} L {p(1.5, 0)} L {p(1.5, 3.375)} Z" fill="#C74440" fill-opacity="0.18"/>'
    lodrat = f'<line x1="{X(1.5):.1f}" y1="{Y(0):.1f}" x2="{X(1.5):.1f}" y2="{Y(3.375):.1f}" stroke="#C74440" stroke-width="2"/>'
    tangent = f'<path d="M {p(0.75, -1.6875)} L {p(2.2, 8.1)}" fill="none" stroke="#C74440" stroke-width="2.6" stroke-dasharray="5 4"/>'
    marke = f'<text font-size="14.08" x="{X(1.5):.1f}" y="{Y(0) + 16:.1f}" text-anchor="middle" fill="#2B2527" stroke="#fff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">a</text>'
    s = ett(s, r'<path d="M 48\.0 351\.2[^"]*" fill="none" stroke="#C74440" stroke-width="2\.6" stroke-dasharray="5 4"/>', triangel + tangent + lodrat + marke)
    return ett(s, r'aria-label="[^"]*"', 'aria-label="Grafen till y = x³ med en tangent i punkten där x = a. Tangenten, x-axeln och den vertikala linjen x = a bildar en skuggad triangel."')


FIGURER = {'mato1': {'3.558': fig3558, '3.728': fig3728}, 'mato2': {'2.138': fig2138}}
KLART = {'3.558': 'x="160.9" y="52.4"', '3.728': 'bildar en skuggad triangel', '2.138': 'x="327.0"'}
ORD = {'3.226': [('Två motorcyklar kör österut', 'Två bilar kör österut')],
       '3.140': [('Diagrammet visar en vagns nettoacceleration längs en rak bana. Vagnen startar från stillastående.',
                  'Diagrammet visar en raketslädes acceleration längs en rak bana. Släden startar från stillastående.')]}


def ga(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [ga(v, f) for v in x]
    if isinstance(x, dict):
        return {k: ga(v, f) for k, v in x.items()}
    return x


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in FIGURER.items():
        k = Strangbyte(kurs)
        for uid, rita in kort.items():
            q = k.kopia(uid)
            ny = ga(q, lambda t: SVG.sub(lambda m: m[0] if KLART[uid] in m[0] else rita(m[0]), t) if '<svg' in t else t)
            if ny != k.Q[uid]:
                k.byt(ny)
        k.spara(skriv)
    k = Strangbyte('fy1')
    for uid, byten in ORD.items():
        def f(t):
            for a, b in byten:
                t = t.replace(a, b)
            return t
        ny = ga(k.kopia(uid), f)
        assert byten[0][1] in ny['t'], uid
        if ny != k.Q[uid]:
            k.byt(ny)
    k.spara(skriv)
