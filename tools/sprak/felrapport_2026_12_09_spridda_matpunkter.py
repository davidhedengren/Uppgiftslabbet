"""Felrapport Fy1 2.8 (2026-12-09): mätpunkterna låg nästan exakt på den anpassade linjen.

Läraren vill att eleven måste välja punkter på linjen som inte är mätvärden. Gäller alla
diagram av typen ”mätpunkter + redan anpassad röd linje” i Fy1: 2.8, 2.39, 2.171, 2.172,
2.173 och 2.174. Punkterna flyttas så att de sprider sig synligt runt linjen, ligger mellan
rutnätslinjerna och inte i linjens avläsningspunkter. Linjen, facit och svaren är oförändrade;
skriptet kontrollerar att minsta kvadrat-anpassningen fortfarande ger linjens lutning.

Kör: python3 tools/sprak/felrapport_2026_12_09_spridda_matpunkter.py [--skriv]
"""
import json
import re
import sys

BANK = 'uppgifter.js'

# id: (lutning, skärning, linjen går genom origo?, nya mätpunkter (V, m))
NYA = {
    '2.8': (8.5, 0, [(3, 31), (7, 52), (10.5, 96), (14, 110), (17.5, 154)]),
    '2.39': (2.0, 0, [(4, 10.5), (9, 15.5), (13, 29), (17.5, 32), (23, 48.5), (27, 52)]),
    '2.171': (0.4, 0, [(40, 23), (110, 38), (170, 75), (230, 85), (290, 123), (370, 141)]),
    '2.172': (0.9, 0, [(30, 15), (80, 84), (120, 96), (170, 166), (230, 197)]),
    '2.173': (140, 50, [(0.6, 164), (1.5, 226), (2.3, 400), (3.3, 478), (4.4, 696)]),
    '2.174': (7.8, 0, [(12, 104), (21, 152), (36, 292), (45, 337), (55, 440)]),
}

PUNKT = re.compile(r'<g><circle cx="[\d.]+" cy="[\d.]+" r="4" class="matpunkt"/></g>')


def skala(svg):
    xt = [(float(a), float(c.replace(',', '.'))) for a, c in
          re.findall(r'<text[^>]*x="([\d.]+)" y="[\d.]+" text-anchor="middle">([\d,.]+)</text>', svg)]
    yt = [(float(a) - 4, float(c.replace(',', '.'))) for a, c in
          re.findall(r'<text[^>]*x="[\d.]+" y="([\d.]+)" text-anchor="end">([\d,.]+)</text>', svg)]
    (x0, v0), (x1, v1) = xt[0], xt[1]
    (y0, m0), (y1, m1) = yt[0], yt[1]
    assert v0 == 0 and m0 == 0
    return x0, (x1 - x0) / v1, y0, (y0 - y1) / m1


def anpassning(pkt, origo):
    n = len(pkt)
    if origo:
        return sum(v * m for v, m in pkt) / sum(v * v for v, _ in pkt), 0
    mv = sum(v for v, _ in pkt) / n
    mm = sum(m for _, m in pkt) / n
    k = sum((v - mv) * (m - mm) for v, m in pkt) / sum((v - mv) ** 2 for v, _ in pkt)
    return k, mm - k * mv


def ny_svg(svg, pkt):
    x0, kx, y0, ky = skala(svg)
    gamla = PUNKT.findall(svg)
    assert gamla, 'inga mätpunkter'
    nya = ''.join(f'<g><circle cx="{x0 + v * kx:.1f}" cy="{y0 - m * ky:.1f}" r="4" class="matpunkt"/></g>'
                  for v, m in pkt)
    i = svg.index(gamla[0])
    rest = PUNKT.sub('', svg[i:])
    return svg[:i] + nya + rest


def strangar(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strangar(v)
    elif isinstance(o, list):
        for v in o:
            yield from strangar(v)


def main():
    skriv = '--skriv' in sys.argv
    txt = open(BANK, encoding='utf-8', newline='').read()
    a, b = txt.index('['), txt.rindex(']') + 1
    bank = json.loads(txt[a:b])
    per_id = {u['id']: u for u in bank if u['id'] in NYA}
    for uid, (k, m0, pkt) in NYA.items():
        u = per_id[uid]
        origo = m0 == 0
        kk, mm = anpassning(pkt, origo)
        rest = [m - (k * v + m0) for v, m in pkt]
        print(uid, f'anpassning k={kk:.3f} (linje {k}), m={mm:.1f} (linje {m0}), avvikelser',
              [round(r, 1) for r in rest])
        assert abs(kk - k) / k < 0.015 and abs(mm - m0) < 0.05 * max(abs(m0), 1) + 6
        assert min(abs(r) for r in rest) >= 2
        svgs = {s for s in strangar(u) for s in re.findall(r'<svg.*?</svg>', s, flags=re.S)
                if 'matpunkt' in s}
        assert len(svgs) == 1, (uid, len(svgs))
        gammal = svgs.pop()
        ny = ny_svg(gammal, pkt)
        # Byt i den råa filtexten (svg:n är JSON-kodad där).
        g_enc = json.dumps(gammal, ensure_ascii=False)[1:-1]
        n_enc = json.dumps(ny, ensure_ascii=False)[1:-1]
        antal = txt.count(g_enc)
        assert antal >= 1, uid
        txt = txt.replace(g_enc, n_enc)
        print('  ersatt', antal, 'gånger')
    json.loads(txt[txt.index('['):txt.rindex(']') + 1])
    if skriv:
        open(BANK, 'w', encoding='utf-8', newline='').write(txt)
        print('skrivet')


if __name__ == '__main__' and '--fy2' not in sys.argv:
    main()


# Fy2 5.464 (Hubblediagram) är samma diagramtyp: punkterna låg på linjen och P sammanföll med
# en galax. Galaxerna sprids runt linjen v = 68d; P står ensam på linjen.
FY2 = [(35, 2900), (75, 4400), (115, 8500), (160, 10200), (200, 14300), (235, 15200), (285, 20000)]


def fy2(skriv):
    fil = 'uppgifter2.js'
    txt = open(fil, encoding='utf-8', newline='').read()
    k = sum(d * v for d, v in FY2) / sum(d * d for d, _ in FY2)
    print('5.464 anpassning', round(k, 2), 'avvikelser', [v - 68 * d for d, v in FY2])
    assert abs(k - 68) < 1
    gamla = re.findall(r'<circle cx=\\"[\d.]+\\" cy=\\"[\d.]+\\" r=\\"5\\" fill=\\"#216d87\\"/>', txt)
    assert len(gamla) == 7, len(gamla)
    start = txt.index(gamla[0])
    slut = txt.index(gamla[-1]) + len(gamla[-1])
    nya = ''.join(f'<circle cx=\\"{72 + d * 1.24:.1f}\\" cy=\\"{264 - v * 230 / 21000:.1f}\\" r=\\"5\\" fill=\\"#216d87\\"/>'
                  for d, v in FY2)
    txt = txt[:start] + nya + txt[slut:]
    p_ring = '<circle cx=\\"382.0\\" cy=\\"77.8\\" r=\\"7\\" fill=\\"none\\" stroke=\\"#c2410c\\" stroke-width=\\"2.4\\"/>'
    assert txt.count(p_ring) == 1
    txt = txt.replace(p_ring, '<circle cx=\\"382.0\\" cy=\\"77.8\\" r=\\"3\\" fill=\\"#c2410c\\"/>' + p_ring)
    gammal = 'sju galaxer med avstånd från 40 till 290 Mpc och farter från 2 900 till 19 300 km/s'
    assert txt.count(gammal) == 2
    txt = txt.replace(gammal, 'sju galaxer med avstånd från 35 till 285 Mpc och farter från 2 900 till 20 000 km/s')
    json.loads(txt[txt.index('['):txt.rindex(']') + 1])
    if skriv:
        open(fil, 'w', encoding='utf-8', newline='').write(txt)


if __name__ == '__main__' and '--fy2' in sys.argv:
    fy2('--skriv' in sys.argv)
