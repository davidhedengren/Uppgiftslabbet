r"""Kvalitetslyftet omgång 216: gradtalet skymdes av linjerna i fyra enhetscirklar i Ma3c.

4.411, 4.415 och 4.423 hade gradtalet tryckt över cirkeln och varken vinkelbåge eller axelnamn. De ritas nu som de andra
enhetscirklarna i området (4.144 m.fl.). I 4.141 flyttas "150°" från y-axeln.

    python -X utf8 tools/enhetscirklar-med-vinkelbage-2026-12-24.py [--skriv]
"""
import hashlib
import math
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

SVG = re.compile(r'<svg[\s\S]*?</svg>')
VINKEL = {'4.411': (150, 62), '4.415': (315, 150), '4.423': (230, 120)}  # vinkel, riktning till gradtalet
LISTA = os.path.join(HAR, 'figurbeskrivningar-2-2026-12-24.txt')


def nyckel(svg):
    return hashlib.md5(re.sub(r' aria-label="[^"]*"', '', svg).replace(' role="img"', '').encode()).hexdigest()[:10]


def cirkel(uid):
    v, plats = VINKEL[uid]
    ox, oy, r, b = 165, 145, 92, 31
    p = lambda grad, l: (ox + l * math.cos(math.radians(grad)), oy - l * math.sin(math.radians(grad)))
    x, y = p(v, r)
    bage = ' L '.join(f'{a:.1f} {c:.1f}' for a, c in (p(v * i / 40, b) for i in range(41)))
    tx, ty = p(plats, b + 20)
    m = 'uc' + uid.replace('.', '')
    axel = f'stroke="#2B2527" stroke-width="1.8" marker-end="url(#{m}arr)"'
    text = 'font-family="Arial,sans-serif" fill="#2B2527"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="300" viewBox="0 0 360 300" role="img" '
            f'aria-label="Enhetscirkel med en markerad punkt vid vinkeln {v}°."><rect x="0" y="0" width="360" height="300" fill="#fff" />'
            f'<defs><marker id="{m}arr" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#2B2527" /></marker></defs>'
            f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="#2B2527" stroke-width="1.9" />'
            f'<line x1="38" y1="{oy}" x2="309" y2="{oy}" {axel} /><line x1="{ox}" y1="266" x2="{ox}" y2="24" {axel} />'
            f'<text x="314" y="161" {text} font-size="15" font-style="italic">x</text><text x="151" y="24" {text} font-size="15" font-style="italic">y</text>'
            f'<text x="262" y="162" {text} font-size="13">1</text>'
            f'<circle cx="{ox}" cy="{oy}" r="3.7" fill="#2B2527" /><line x1="{ox}" y1="{oy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#5C575E" stroke-width="1.7" />'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.3" fill="#2B2527" />'
            f'<path d="M {bage}" fill="none" stroke="#2B2527" stroke-width="1.45" stroke-linecap="round" />'
            f'<text x="{tx:.1f}" y="{ty + 5:.1f}" text-anchor="middle" {text} font-size="14">{v}°</text></svg>')


def flytta(svg):
    return re.sub(r'<text x="[\d.]+" y="[\d.]+"( text-anchor="middle"[^>]*>150°)', r'<text x="194" y="106"\1', svg)


def ga(x, f):
    if isinstance(x, str):
        return SVG.sub(lambda m: f(m[0]), x) if '<svg' in x else x
    if isinstance(x, list):
        return [ga(v, f) for v in x]
    if isinstance(x, dict):
        return {k: ga(v, f) for k, v in x.items()}
    return x


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    k = Strangbyte('mato1')
    lista = open(LISTA, encoding='utf-8', newline='').read()
    ny_lista = lista
    for uid in [*VINKEL, '4.141']:
        def byt(svg):
            global ny_lista
            ut = cirkel(uid) if uid in VINKEL else flytta(svg)
            ny_lista = ny_lista.replace(f'mato1 {uid} {nyckel(svg)} |', f'mato1 {uid} {nyckel(ut)} |')
            return ut
        q = k.kopia(uid)
        assert len(SVG.findall(q['t'])) == 1, uid
        q['t'] = ga(q['t'], byt)
        if q != k.Q[uid]:
            k.byt(q)
    k.spara(skriv)
    if ny_lista != lista and skriv:
        open(LISTA, 'w', encoding='utf-8', newline='').write(ny_lista)
