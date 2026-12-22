"""Kvalitetslyftet omgång 34: figurer som saknade beskrivning för skärmläsare får en (aria-label).

Beskrivningarna står i figurbeskrivningar-2026-12-22.txt, en rad per figur: kurs, kort, figurens nyckel | text.
Nyckeln räknas på figuren utan role och aria-label, så skriptet kan köras om. Samma figur i flera fält
(fråga, inledning, deluppgift, facit) får samma beskrivning. Bilden själv ändras inte.
Beskrivningen återger det som syns i bilden men aldrig det eleven ska rita eller räkna ut.

    python -X utf8 tools/figurbeskrivningar-2026-12-22.py [--skriv]
"""
import hashlib
import os
import re
import sys

HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVG = re.compile(r'<svg[\s\S]*?</svg>')


def nyckel(svg):
    svg = re.sub(r' role="img"', '', svg, count=1)
    svg = re.sub(r' aria-label="[^"]*"', '', svg, count=1)
    return hashlib.md5(svg.encode('utf-8')).hexdigest()[:10]


def las():
    ut = {}
    with open(os.path.join(HÄR, 'figurbeskrivningar-2026-12-22.txt'), encoding='utf-8') as f:
        for rad in f.read().splitlines():
            if not rad.strip():
                continue
            huvud, text = rad.split(' | ', 1)
            kurs, uid, n = huvud.split(' ')
            assert '"' not in text and '<' not in text, rad
            ut.setdefault(kurs, {}).setdefault(uid, {})[n] = text
    return ut


def beskriv(svg, texter, brukt):
    n = nyckel(svg)
    if n not in texter:
        return svg
    brukt.add(n)
    slut = svg.index('>')
    huvud = re.sub(r' (?:role="img"|aria-label="[^"]*")', '', svg[:slut])
    return f'{huvud} role="img" aria-label="{texter[n]}"{svg[slut:]}'


def ga(x, texter, brukt):
    if isinstance(x, str):
        return SVG.sub(lambda m: beskriv(m[0], texter, brukt), x) if '<svg' in x else x
    if isinstance(x, list):
        return [ga(v, texter, brukt) for v in x]
    if isinstance(x, dict):
        return {k: ga(v, texter, brukt) for k, v in x.items()}
    return x


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in las().items():
        k = Strangbyte(kurs)
        alla = {n: t for v in kort.values() for n, t in v.items()}
        brukt = set()
        for uid in k.Q:
            q = k.kopia(uid)
            ny = ga(q, alla, brukt)
            if ny != k.Q[uid]:
                k.byt(ny)
        saknas = set(alla) - brukt
        assert not saknas, (kurs, saknas)
        print(kurs, len(alla), 'figurer:', end=' ')
        k.spara(skriv)
