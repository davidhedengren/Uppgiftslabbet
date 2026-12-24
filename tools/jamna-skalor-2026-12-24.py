r"""Kvalitetslyftet omgång 218: axlarna i tio figurer får jämna tal.

I sex tangentfigurer i Matf1 stod till exempel 1,8, 2,925, 4,05 och 5,175 på y-axeln, och i två facit i Ma4 saknades 0.
Dagarna på t-axeln i Ma4 1.337 och 1.339 gick i steg om 73. I Ma4 2.264 och 2.267 ritas också asymptoterna, som är svaret i a).

    python -X utf8 tools/jamna-skalor-2026-12-24.py [--skriv]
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

# y-axelns ändar och de nya talen
TANGENT = {
    '3.26': (3.3, 4.7, (3.5, 4, 4.5)),
    '3.116': (-0.6, 0.4, (-0.6, -0.4, -0.2, 0, 0.2, 0.4)),
    '3.280': (-0.25, 0.25, (-0.2, -0.1, 0, 0.1, 0.2)),
    '3.281': (0.75, 1.25, (0.8, 0.9, 1, 1.1, 1.2)),
    '3.328': (1.8, 6.3, (2, 3, 4, 5, 6)),
    '3.329': (-0.15, 0.15, (-0.1, -0.05, 0, 0.05, 0.1)),
}
# (minsta x, största x, x-tal), (minsta y, största y, y-tal), lodrät asymptot, sned asymptot (k, m)
ASYMPTOT = {
    '2.264': ((-5, 5, range(-4, 5, 2)), (-15, 15, range(-15, 16, 5)), -1, (2, -1)),
    '2.267': ((-4, 6, range(-4, 7, 2)), (-6, 14, (-5, 0, 5, 10)), 2, (1, 2)),
}
DAGAR = ('1.337', '1.339')


def tal(v):
    return f'{v:g}'.replace('-', '−').replace('.', ',')


def tangent(uid, svg):
    lo, hi, steg = TANGENT[uid]
    svg, n = re.subn(r'(<path d="M [\d.]+ 58 V 230) M 58 [\d.]+ H 388"', r'\1"', svg)
    if not n:
        return svg
    svg = re.sub(r'<text x="48" y="[\d.]+" text-anchor="end">[^<]*</text>', '', svg)
    y = lambda v: 230 - (v - lo) / (hi - lo) * 172
    nya = ''.join(f'<path d="M 58 {y(v):.2f} H 388" fill="none" stroke="#d6dfe8"/>'
                  f'<text x="48" y="{y(v) + 5:.2f}" text-anchor="end">{tal(v)}</text>' for v in steg)
    return svg.replace('<path d="M 58 58 V 230 H 395"', nya + '<path d="M 58 58 V 230 H 395"')


def asymptoter(uid, svg):
    if 'stroke-dasharray' in svg:
        return svg
    (xa, xb, xs), (ya, yb, ys), lod, (k, m) = ASYMPTOT[uid]
    x = lambda v: 55 + (v - xa) / (xb - xa) * 330
    y = lambda v: 220 - (v - ya) / (yb - ya) * 180
    svg = re.sub(r'<path d="M[\d.]+ 40V220M55 [\d.]+H385" stroke="#d5dce3"/><text[^>]*>[^<]*</text><text[^>]*>[^<]*</text>', '', svg)
    ram = '<path d="M55 40H385V220H55Z" fill="none" stroke="#d5dce3"/>'
    xt = ''.join(f'<path d="M{x(v):.1f} 40V220" stroke="#d5dce3"/><text x="{x(v):.1f}" y="242" text-anchor="middle" '
                 f'fill="#172033" font-size="13">{tal(v)}</text>' for v in xs)
    yt = ''.join(f'<path d="M55 {y(v):.1f}H385" stroke="#d5dce3"/><text x="45" y="{y(v) + 4:.1f}" text-anchor="end" '
                 f'fill="#172033" font-size="13">{tal(v)}</text>' for v in ys)
    vit = '<rect x="1" y="1" width="428" height="268" fill="white"/>'
    assert vit in svg
    svg = svg.replace(vit, vit + ram + xt + yt)
    xv = xb if k * xb + m <= yb else (yb - m) / k
    xh = xa if k * xa + m >= ya else (ya - m) / k
    streck = (f'<path d="M{x(lod):.1f} 40V220M{x(xh):.1f} {y(k * xh + m):.1f}L{x(xv):.1f} {y(k * xv + m):.1f}" '
              'fill="none" stroke="#a44d25" stroke-width="1.6" stroke-dasharray="6 4"/>')
    i = svg.index('<polyline')
    return svg[:i] + streck + svg[i:]


def dagar(svg):
    if '>73</text>' not in svg:
        return svg
    svg = re.sub(r'<line x1="[\d.]+" y1="34" x2="[\d.]+" y2="250" stroke="#E4E3E6"/><text x="[\d.]+" y="267"[^>]*>\d+</text>', '', svg)
    x = lambda v: 48 + v / 365 * 302
    nya = ''.join(f'<line x1="{x(v):.1f}" y1="34" x2="{x(v):.1f}" y2="250" stroke="#E4E3E6"/><text x="{x(v):.1f}" y="267" '
                  f'text-anchor="middle" font-size="12" fill="#6B6670">{v}</text>' for v in range(0, 351, 50))
    i = svg.index('<line x1="48"')
    return svg[:i] + nya + svg[i:]


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    lista = open(cirklar.LISTA, encoding='utf-8', newline='').read()
    ny_lista = lista
    jobb = [('matf1', uid, lambda s, u=uid: tangent(u, s)) for uid in TANGENT]
    jobb += [('mato2', uid, lambda s, u=uid: asymptoter(u, s)) for uid in ASYMPTOT] + [('mato2', uid, dagar) for uid in DAGAR]
    for kurs in ('matf1', 'mato2'):
        k = Strangbyte(kurs)
        for _, uid, rita in (j for j in jobb if j[0] == kurs):
            def byt(svg):
                global ny_lista
                if uid in ASYMPTOT and 'Graf till funktionen i lösningen' not in svg and 'streckade asymptoter' not in svg:
                    return svg
                ut = rita(svg)
                if uid in ASYMPTOT:
                    ut = ut.replace('Graf till funktionen i lösningen', 'Grafen till f med streckade asymptoter')
                ny_lista = ny_lista.replace(f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |')
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    if ny_lista != lista and skriv:
        open(cirklar.LISTA, 'w', encoding='utf-8', newline='').write(ny_lista)
