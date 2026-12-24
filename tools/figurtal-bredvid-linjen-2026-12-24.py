r"""Kvalitetslyftet omgång 261: siffror och etiketter i figurerna flyttas en liten bit så att ingen graf går rakt genom dem.

Tal på en axel flyttas vinkelrätt mot axeln. Där ingen plats är fri får texten en vit kant och ritas överst.

Listan har raderna `kurs id figurnyckel textnummer x y | text` (eller `vit kant` i stället för x och y). Figurnyckeln är figurens nyckel före ändringen, så skriptet gör ingenting andra gången.

    python -X utf8 tools/figurtal-bredvid-linjen-2026-12-24.py [--skriv]
"""
import collections
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

RAD = re.compile(r'(\S+) (\S+) (\w{10}) (\d+) (\S+) (\S+) \| (.*)')


KANT = ' stroke="#fff" stroke-width="3" stroke-linejoin="round" paint-order="stroke"'


def overst(svg, element):
    """Lägg texten sist i figuren, inne i samma <g>-taggar som förut."""
    fore = svg[:svg.index(element)]
    oppna = []
    for m in re.finditer(r'<g\b[^>]*(?<!/)>|</g>', fore):
        if m[0] == '</g>':
            oppna.pop()
        else:
            oppna.append(m[0])
    svg = svg.replace(element, '', 1)
    text = element if 'paint-order' in element else element.replace('<text', '<text' + KANT, 1)
    return svg[:svg.rindex('</svg>')] + ''.join(oppna) + text + '</g>' * len(oppna) + '</svg>'


def flytta(svg, byten):
    texter = [m[0] for m in re.finditer(r'<text\b[\s\S]*?</text>', svg)]
    delar = re.split(r'(<text\b[\s\S]*?</text>)', svg)
    kant = []
    for nr, (x, y) in byten.items():
        gammal = texter[nr]
        if x == 'vit':
            kant.append(gammal)
            continue
        ny = re.sub(r'(\sx=")[^"]*"', rf'\g<1>{x}"', gammal, count=1)
        delar[2 * nr + 1] = re.sub(r'(\sy=")[^"]*"', rf'\g<1>{y}"', ny, count=1)
    svg = ''.join(delar)
    for element in kant:
        svg = overst(svg, element)
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    plan = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(dict)))
    for rad in open(__file__[:-2] + 'txt', encoding='utf-8').read().splitlines():
        kurs, uid, nyckel, nr, x, y, _ = RAD.fullmatch(rad).groups()
        plan[kurs][uid][nyckel][int(nr)] = (x, y)
    listor = {f: open(f, encoding='utf-8', newline='').read() for f in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt'))}
    nya, antal = dict(listor), 0
    for kurs, kort in plan.items():
        k = cirklar.Strangbyte(kurs)
        for uid, figurer in kort.items():
            def byt(svg):
                gammal = cirklar.nyckel(svg)
                if gammal not in figurer:
                    return svg
                ny = flytta(svg, figurer[gammal])
                for f in nya:
                    nya[f] = nya[f].replace(f'{kurs} {uid} {gammal} |', f'{kurs} {uid} {cirklar.nyckel(ny)} |')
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
