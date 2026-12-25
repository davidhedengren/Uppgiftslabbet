r"""Kvalitetslyftet omgång 263: delkorten visar samma figur som hela kortet.

Kunskapsgymmet visar en deluppgift i taget med delens egen text. I ett sjuttiotal kort hade delen en gammal kopia av
figuren, skriven med attributen i en annan ordning. Rättningar av textstorlek, etiketter och beskrivningar hade
därför bara nått hela kortet. Delens kopia ersätts nu av hela kortets figur.

EGEN är kort där delens figur ska skilja sig, eftersom delen har andra värden än hela kortet.

    python -X utf8 tools/delkortens-figurer-2026-12-24.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

EGEN = {('fy1', u) for u in ('3.73', '3.93', '4.51', '4.245', '4.251', '8.84')}
SVG = re.compile(r'<svg.*?</svg>', re.S)
BIT = re.compile(r'<(/?)([\w-]+)((?:\s+[\w:-]+="[^"]*")*)\s*/?>|([^<]+)')
ATTR = re.compile(r'([\w:-]+)="([^"]*)"')


def delar(svg):
    """Figurens element och texter, oberoende av hur attributen är ordnade."""
    ut = set()
    for m in BIT.finditer(svg):
        if m[4]:
            if m[4].strip():
                ut.add(m[4].strip().replace('&#x27;', "'"))
        elif not m[1]:
            a = sorted(f'{n.lower()}={re.sub(r"url.[^)]*.", "url", v)}' for n, v in ATTR.findall(m[3]) if n not in ('id', 'xmlns', 'aria-label'))
            ut.add(m[2].lower() + '|'.join(a))
    return ut


def byt_figurer(text, kortets):
    """Byt varje figur i texten mot den figur på hela kortet som har minst hälften av elementen gemensamt."""
    def en(m):
        if m[0] in kortets:
            return m[0]
        d, bast = delar(m[0]), (0, None)
        for svg in kortets:
            h = delar(svg)
            lika = len(d & h) / max(len(d), len(h))
            if lika > bast[0]:
                bast = (lika, svg)
        return bast[1] if bast[0] > .5 else m[0]
    return SVG.sub(en, text)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k, andrade = cirklar.Strangbyte(kurs), []
        for uid, q in k.Q.items():
            if (kurs, uid) in EGEN or q.get('historisk') or not q.get('spelDelar') or '<svg' not in (q.get('t') or ''):
                continue
            kortets = SVG.findall(q['t'])
            ny = None
            for falt in ('t', 'spelIntro', 'fraga'):  # hela kortets intro och delarnas texter
                stallen = [(None, q)] if falt == 'spelIntro' else []
                stallen += list(enumerate(q['spelDelar']))
                for i, d in stallen:
                    text = d.get(falt)
                    if not isinstance(text, str) or '<svg' not in text:
                        continue
                    nytt = byt_figurer(text, kortets)
                    if nytt != text:
                        ny = ny or k.kopia(uid)
                        (ny if i is None else ny['spelDelar'][i])[falt] = nytt
            if ny:
                k.byt(ny)
                andrade.append(uid)
        print(kurs, len(andrade), 'kort', ' '.join(andrade), end=': ')
        k.spara(skriv)
