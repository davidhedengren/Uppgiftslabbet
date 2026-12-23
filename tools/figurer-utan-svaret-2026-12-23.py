#!/usr/bin/env python3
r"""Omgång 138: fyra frågefigurer ritade ut svaret.

Ma3c 4.47, 4.121 och 4.206 frågar hur många trianglar som är möjliga, men figuren visade båda.
Ma1 4.21 söker punkten C, men figuren hade båda lägena inritade i ett rutnät.
Frågan visar nu bara det som är givet. Den fullständiga figuren står i facit.
I 4.121 hör B₁ till den spetsiga vinkeln även i figuren, som i uträkningen.

Körs: python -X utf8 tools/figurer-utan-svaret-2026-12-23.py [--skriv]
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
SVG = re.compile(r'<svg[\s\S]*?</svg>')
# kurs, id: (frågefigurens namn, etiketter som tas bort, meningen före facitfiguren, facitfigurens namn)
KORT = {
    'mato1': {
        '4.47': ('Vinkeln A är 35° och sidan AC är 14 cm. En stråle går ut från A åt höger.',
                 {'B₁', 'B₂', 'a = 10 cm'},
                 'Båda vinklarna är möjliga.', 'Två trianglar med vinkeln 35° vid A och sidorna 14 cm och 10 cm. B₁ ligger längst bort från A.'),
        '4.121': ('Vinkeln A är 32° och sidan AC är 13 cm. En stråle går ut från A åt höger.',
                  {'B₁', 'B₂', 'a = 9 cm'},
                  'Båda C-vinklarna är positiva, så båda trianglarna finns.', 'Två trianglar med vinkeln 32° vid A och sidorna 13 cm och 9 cm. B₁ ligger längst bort från A.'),
        '4.206': ('Vinkeln A är 37° och sidan AB är 4,4 cm. En stråle går ut från A åt höger.',
                  {'C₁', 'C₂', '3,2 cm'},
                  None, 'Två trianglar med vinkeln 37° vid A och sidorna 4,4 cm och 3,2 cm. C₁ ligger längst bort från A.'),
    },
    'ma1': {
        '4.21': ('Koordinatsystem med punkten A i origo och punkten B där x är 8 och y är 0.',
                 {'C₁', 'C₂'}, None, 'Punkterna C₁ (4; 3) och C₂ (4; −3) ligger lika långt från A och B.'),
    },
}


def talen(tagg, *namn):
    return [float(re.search(rf'\b{n}="([^"]+)"', tagg).group(1)) for n in namn]


def rensa(svg, bort, namn):
    """Tar bort de sökta punkterna, deras etiketter och linjerna till dem."""
    svg = re.sub(r'aria-label="[^"]*"', f'aria-label="{namn}"', svg, count=1)
    texter = [(m.group(0), m.group(1)) for m in re.finditer(r'<text[^>]*>([^<]*)</text>', svg)]
    lagen = []
    for hel, ord_ in texter:
        if ord_ in bort:
            if re.search(r'[₁₂]', ord_):
                lagen.append(talen(hel, 'x', 'y'))
            svg = svg.replace(hel, '', 1)
    ringar = [(m.group(0), talen(m.group(0), 'cx', 'cy')) for m in re.finditer(r'<circle[^>]*?>', svg)]
    punkter = []
    for x, y in lagen:
        hel, p = min(ringar, key=lambda r: (r[1][0] - x) ** 2 + (r[1][1] - y) ** 2)
        punkter.append(p)
        svg = svg.replace(hel, '', 1)
    assert len(punkter) == 2, namn
    for m in list(re.finditer(r'<line[^>]*?>', svg)):
        x1, y1, x2, y2 = talen(m.group(0), 'x1', 'y1', 'x2', 'y2')
        if any(abs(a - px) + abs(b - py) < 0.4 for px, py in punkter for a, b in ((x1, y1), (x2, y2))):
            svg = svg.replace(m.group(0), '', 1)
    return svg


for kurs, kort in KORT.items():
    k = Kortbyte(kurs)
    andrade = []
    for uid, (namn, bort, mening, facitnamn) in kort.items():
        q = k.kopia(uid)
        if uid == '4.121' and 'x="113.2" y="165.9"' in q['t']:
            q['t'] = q['t'].replace('x="113.2" y="165.9"', 'x="103" y="165.9"')  # texten gick in i linjen AC
            q['s'] = q['s'].replace('x="113.2" y="165.9"', 'x="103" y="165.9"')
            k.byt(q)
            andrade.append(uid)
        fig = SVG.search(q['t']).group(0)
        if '₁' not in fig:
            continue
        full = re.sub(r'aria-label="[^"]*"', f'aria-label="{facitnamn}"', fig, count=1)
        if uid == '4.121':
            full = full.replace('>B₁<', '>B§<').replace('>B₂<', '>B₁<').replace('>B§<', '>B₂<')
        q['t'] = q['t'].replace(fig, rensa(fig, bort, namn))
        slut = '</li></ol><p class="facit-svar">'
        if uid == '4.206':
            slut = '</li><li><p class="facit-rubrik">Beräkna vinkeln \\(B\\) i varje fall</p>'
        if mening:
            assert f'<p>{mening}</p>{slut}' in q['s'], uid
        assert q['s'].count(slut) == 1, uid
        q['s'] = q['s'].replace(slut, f'<span class="fig">{full}</span>{slut}')
        k.byt(q)
        if uid not in andrade:
            andrade.append(uid)
    k.spara(SKRIV)
    print(kurs, len(andrade), ' '.join(andrade))
