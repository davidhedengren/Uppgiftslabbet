r"""Ma4: figurer till facit och omritade figurer (kvalitetslyftet fas 5, 2026-12-21).

FACIT: figurer som bara visas i lösningen. De hämtas av tools/ma4-rubriker-2026-12-21.py med raden [G <id>].
NYA:   figurer som byts ut i uppgiftstexten. De skrivs av det här skriptet.

  python -X utf8 tools/ma4-figurer-2026-12-21.py [--skriv]
"""
import importlib.util
import os
import re
import sys
from fractions import Fraction
from math import cos, exp, log, pi, sin
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3figurer', os.path.join(HÄR, 'ma3-figurer-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ram, ord_, BLÅ, RÖD, GRÅ = ma3.ram, ma3.ord_, ma3.BLÅ, ma3.RÖD, '#8E8993'


def pitext(q):
    """Bråkdelen q av π som text: 3/2 blir 3π/2."""
    q = Fraction(q)
    if q == 0:
        return '0'
    t = '' if abs(q.numerator) == 1 else str(abs(q.numerator))
    return ('−' if q < 0 else '') + t + 'π' + ('' if q.denominator == 1 else f'/{q.denominator}')


def pigraf(f, till, steg, yr, namn, etikett, streckad=None, medellinje=None):
    """Kurva för 0 ≤ x ≤ till·π med x-axeln graderad i steg·π. streckad: (funktion, etikett) för en jämförelsekurva."""
    V, H, O, N = 44, 350, 34, 34 + min(34 * (yr[1] - yr[0]), 216)

    def X(x):
        return round(V + x / (till * pi) * (H - V), 1)

    def Y(y):
        return round(N - (y - yr[0]) / (yr[1] - yr[0]) * (N - O), 1)

    def bana(g):
        return 'M ' + ' '.join(f'{X(till * pi * i / 240)} {Y(g(till * pi * i / 240))}' for i in range(241))
    ut = []
    q = Fraction(0)
    while q <= till:
        x = X(float(q) * pi)
        ut += [f'<line x1="{x}" y1="{O}" x2="{x}" y2="{N}" stroke="#E4E3E6"/>', ord_(x, N + 17, pitext(q), '#6B6670', storlek=12)]
        q += Fraction(steg)
    for y in range(yr[0], yr[1] + 1):
        ut += [f'<line x1="{V}" y1="{Y(y)}" x2="{H}" y2="{Y(y)}" stroke="#E4E3E6"/>',
               ord_(V - 7, Y(y) + 4, str(y).replace('-', '−'), '#6B6670', 'end', storlek=12)]
    ut += [f'<line x1="{V}" y1="{Y(0)}" x2="{H}" y2="{Y(0)}" stroke="#2B2527" stroke-width="1.5"/>',
           f'<line x1="{V}" y1="{O}" x2="{V}" y2="{N}" stroke="#2B2527" stroke-width="1.5"/>',
           ord_(H + 12, Y(0) + 4, 'x', kursiv=True), ord_(V, 22, 'y', kursiv=True)]
    if medellinje:
        ut += [f'<line x1="{V}" y1="{Y(medellinje)}" x2="{H}" y2="{Y(medellinje)}" stroke="{GRÅ}" stroke-width="1.5" stroke-dasharray="6 4"/>']
    if streckad:
        ut += [f'<path d="{bana(streckad[0])}" fill="none" stroke="{GRÅ}" stroke-width="2" stroke-dasharray="6 4"/>',
               ord_(V + 60, 22, 'streckad: ' + streckad[1], GRÅ, 'start')]
    ut += [f'<path d="{bana(f)}" fill="none" stroke="{BLÅ}" stroke-width="2.5"/>', ord_(H, 22, etikett, BLÅ, 'end')]
    return ram(380, N + 30, namn, *ut)



def modell(kurvor, niva, till, xsteg, yr, ysteg, namn):
    """Modeller som funktion av tiden 0 ≤ t ≤ till. kurvor: (funktion, etikett, plats), niva: (värde, etikett, plats) för en vågrät linje."""
    linjer = [(ma3.punkter(f, 0, till, 240), farg, e, p) for (f, e, p), farg in zip(kurvor, (RÖD, BLÅ))]
    if niva:
        linjer.append(([(0, niva[0]), (till, niva[0])], BLÅ, niva[1], niva[2]))
    return ma3.diagram(linjer, (0, till), yr, xsteg, ysteg, namn, 't', 'y')


def rotation(R, r, a, b, xsteg, ysteg, ettR, ettr=None, pisteg=None):
    """Området mellan R och r (r=None: ner till x-axeln) för a ≤ x ≤ b och kroppen när det roteras kring x-axeln.
    Etiketterna står bredvid kurvorna. pisteg: x-axeln graderas i den bråkdelen av π."""
    V, H, O, N = 48, 340, 34, 254
    xs = [a + (b - a) * i / 200 for i in range(201)]
    topp = max(R(x) for x in xs)
    n = int(topp / ysteg + 1.25)
    ym = n * ysteg
    x0, x1 = a - (0.18 if a == 0 else 0.35) * (b - a), b + 0.3 * (b - a)
    if a > 0:
        x0 = min(0, x0) if a <= 0.6 * (b - a) or a / (b - a) <= 1.2 else x0

    def X(x):
        return round(V + (x - x0) / (x1 - x0) * (H - V), 1)

    def Y(y):
        return round((O + N) / 2 - y / ym * (N - O) / 2, 1)

    def bana(p):
        return 'M ' + ' '.join(f'{X(x)} {Y(y)}' for x, y in p)

    def tal(v):
        return f'{v:g}'.replace('-', '−').replace('.', ',')

    def ellips(x, y, farg, stil):
        ry = round(abs(Y(y) - Y(0)), 1)
        return f'<ellipse cx="{X(x)}" cy="{Y(0)}" rx="{round(ry * 0.17, 1)}" ry="{ry}" fill="none" stroke="{farg}" {stil}/>' if ry > 1 else ''
    ut = []
    steg = pisteg * pi if pisteg else xsteg
    i = int(x0 / steg)
    while i * steg <= x1 + 1e-9:
        x = i * steg
        ut += [f'<line x1="{X(x)}" y1="{O}" x2="{X(x)}" y2="{N}" stroke="#E4E3E6"/>',
               ord_(X(x), N + 17, pitext(i * pisteg) if pisteg else tal(round(x, 6)), '#6B6670', storlek=12)]
        i += 1
    for j in range(-n, n + 1):
        y = j * ysteg
        ut += [f'<line x1="{V}" y1="{Y(y)}" x2="{H}" y2="{Y(y)}" stroke="#E4E3E6"/>',
               ord_(V - 7, Y(y) + 4, tal(round(y, 6)), '#6B6670', 'end', storlek=12)]
    inre = r or (lambda x: 0)
    for tecken, styrka in ((1, 0.22), (-1, 0.09)):
        ut.append(f'<path d="{bana([(x, tecken * R(x)) for x in xs] + [(x, tecken * inre(x)) for x in reversed(xs)])} Z" fill="#2D70B3" fill-opacity="{styrka}"/>')
    ut += [f'<line x1="{V}" y1="{Y(0)}" x2="{H}" y2="{Y(0)}" stroke="#2B2527" stroke-width="1.5"/>', ord_(H + 26, Y(0) + 4, 'x', kursiv=True),
           f'<path d="M {H + 13} {Y(0) - 11} a 5 11 0 1 0 5 15" fill="none" stroke="#6B6670" stroke-width="1.8"/>',
           f'<path d="M {H + 21} {Y(0) - 1} l -6.5 2 l 5 6 Z" fill="#6B6670"/>']
    if x0 <= 0:
        ut += [f'<line x1="{X(0)}" y1="{O}" x2="{X(0)}" y2="{N}" stroke="#2B2527" stroke-width="1.5"/>', ord_(X(0), 22, 'y', kursiv=True)]
    tunn = 'stroke-width="1" stroke-dasharray="3 3"'
    for d in (1 / 3, 2 / 3):
        ut.append(ellips(a + (b - a) * d, R(a + (b - a) * d), GRÅ, tunn))
    for f, farg in ((R, BLÅ), (r, RÖD)):
        if f:
            ut += [f'<path d="{bana([(x, -f(x)) for x in xs])}" fill="none" stroke="{farg}" stroke-width="1.5" stroke-dasharray="6 4"/>',
                   ellips(a, f(a), farg, 'stroke-width="1.6"'), ellips(b, f(b), farg, 'stroke-width="1.6"'),
                   f'<path d="{bana([(x, f(x)) for x in xs])}" fill="none" stroke="{farg}" stroke-width="2.5"/>']
    halo = 'paint-order="stroke" stroke="#fff" stroke-width="4" '
    m = a + (b - a) * 0.45
    ut.append(ord_(X(ettR[1]) if len(ettR) > 1 else X(m), Y(ettR[2]) if len(ettR) > 1 else Y(R(m)) - 12, ettR[0], BLÅ,
                   'end' if len(ettR) == 1 and R(b) > R(a) else 'start' if len(ettR) == 1 and R(b) < R(a) else 'middle').replace('<text ', '<text ' + halo, 1))
    if r:
        ut.append(ord_(X(ettr[1]), Y(ettr[2]), ettr[0], RÖD).replace('<text ', '<text ' + halo, 1))
    namn = f'Området {"mellan " + ettR[0] + " och " + ettr[0] if r else "under " + ettR[0]} och kroppen som bildas när det roteras kring x-axeln.'
    return ram(380, 284, namn, *[u for u in ut if u])


def yaxel(f, topp, xr, yr, xsteg, ysteg, etikett, plats):
    """Området mellan y-axeln, kurvan x = f(y) och linjen y = topp. Det ska roteras kring y-axeln."""
    p = [(f(topp * i / 200), topp * i / 200) for i in range(201)]
    t = f'{topp:g}'.replace('.', ',')
    return ma3.diagram([([(0, topp), (f(topp), topp)], BLÅ, f'y = {t}', (f(topp) * 0.5, topp + (yr[1] - yr[0]) * 0.03)), (p, RÖD, etikett, plats)],
                       xr, yr, xsteg, ysteg, f'Området i första kvadranten mellan y-axeln, kurvan {etikett} och linjen y = {t}.', 'x', 'y', fyll=[(0, 0)] + p + [(0, topp)])


def normal(mu, sigma, a, b, orter=()):
    """Normalfördelningskurva med arean mellan a och b skuggad (None = ända ut). orter: gränser som skrivs ut under axeln."""
    V, H, O, N = 24, 356, 24, 170
    lo, hi = mu - 3.5 * sigma, mu + 3.5 * sigma

    def X(x):
        return round(V + (x - lo) / (hi - lo) * (H - V), 1)

    def Y(x):
        return round(N - exp(-((x - mu) / sigma) ** 2 / 2) * (N - O), 1)

    def bana(u, v):
        return ' '.join(f'{X(u + (v - u) * i / 160)} {Y(u + (v - u) * i / 160)}' for i in range(161))

    def tal(v):
        return f'{v:g}'.replace('.', ',')
    u, v = lo if a is None else a, hi if b is None else b
    ut = [f'<path d="M {X(u)} {N} {bana(u, v)} {X(v)} {N} Z" fill="#2D70B3" fill-opacity="0.25"/>',
          f'<path d="M {bana(lo, hi)}" fill="none" stroke="{BLÅ}" stroke-width="2.5"/>',
          f'<line x1="{V}" y1="{N}" x2="{H}" y2="{N}" stroke="#2B2527" stroke-width="1.5"/>',
          f'<line x1="{X(mu)}" y1="{Y(mu)}" x2="{X(mu)}" y2="{N}" stroke="{GRÅ}" stroke-width="1.2" stroke-dasharray="4 4"/>']
    for x in (a, b):
        if x is not None:
            ut.append(f'<line x1="{X(x)}" y1="{Y(x)}" x2="{X(x)}" y2="{N}" stroke="{BLÅ}" stroke-width="1.5"/>')
    for x, t in orter or [(x, tal(x)) for x in sorted({y for y in (a, mu, b) if y is not None})]:
        ut += [f'<line x1="{X(x)}" y1="{N}" x2="{X(x)}" y2="{N + 5}" stroke="#2B2527"/>', ord_(X(x), N + 20, t, storlek=12)]
    gräns = f'mellan {tal(a)} och {tal(b)}' if a is not None and b is not None else f'över {tal(a)}' if b is None else f'under {tal(b)}'
    if any(isinstance(t, str) and not t.replace(',', '').isdigit() for _, t in orter):
        gräns = 'mellan ' + orter[0][1] + ' och ' + orter[-1][1] if a is not None and b is not None else 'under ' + orter[0][1]
    return ram(380, 204, f'Normalfördelningskurva med medelvärdet {tal(mu)}. Arean {gräns} är skuggad.', *ut)


def talplan(R, punkter=(), cirkel=None, ytter=None, polygon=False, steg=1, namn='Komplext talplan', former=(), text=()):
    """Komplext talplan med lika skala. punkter: (x, y, etikett, plats) med plats h, v, hn eller vn.
    former: ('cirkel', x, y, r), ('skiva', x, y, r, randen ingår), ('linje', punkt, riktning), ('stråle', punkt, riktning) och ('streck', p, q).
    text: (x, y, etikett, färg)."""
    M, Q = 165, 142
    ytter = ytter or R + 1

    def X(x):
        return round(M + x / ytter * Q, 1)

    def Y(y):
        return round(M + 6 - y / ytter * Q, 1)
    ut, siffror = [], []
    for i in range(-int(ytter / steg), int(ytter / steg) + 1):
        v = i * steg
        ut += [f'<line x1="{X(v)}" y1="{Y(-ytter)}" x2="{X(v)}" y2="{Y(ytter)}" stroke="#E2E6E7"/>', f'<line x1="{X(-ytter)}" y1="{Y(v)}" x2="{X(ytter)}" y2="{Y(v)}" stroke="#E2E6E7"/>']
    ut += [f'<line x1="{X(-ytter)}" y1="{Y(0)}" x2="{X(ytter) + 8}" y2="{Y(0)}" stroke="#2B2527" stroke-width="1.5"/>',
           f'<line x1="{X(0)}" y1="{Y(-ytter)}" x2="{X(0)}" y2="{Y(ytter) - 8}" stroke="#2B2527" stroke-width="1.5"/>',
           ord_(X(ytter) + 10, Y(0) - 8, 'Re', storlek=13), ord_(X(0) + 15, Y(ytter) - 2, 'Im', storlek=13)]
    for i in range(-int((ytter - .01) / steg), int((ytter - .01) / steg) + 1):
        if i:
            t = f'{i * steg:g}'.replace('-', '−')
            kant = bool(cirkel) and abs(i * steg) == R  # där cirkeln skär axeln flyttas siffran åt sidan
            siffror += [ord_(X(i * steg) - 9 * kant * (1 if i > 0 else -1), Y(0) + 15, t, storlek=12), ord_(X(0) - 11, Y(i * steg) + 4 + 11 * kant * (1 if i > 0 else -1), t, storlek=12)]
    if cirkel:
        ut.append(f'<circle cx="{X(0)}" cy="{Y(0)}" r="{round(R / ytter * Q, 1)}" fill="none" stroke="{GRÅ}" stroke-width="1.5"' + (' stroke-dasharray="5 4"' if cirkel == 'streckad' else '') + '/>')
    if polygon:
        ut.append('<polygon points="' + ' '.join(f'{X(p[0])},{Y(p[1])}' for p in punkter) + '" fill="#2D70B3" fill-opacity="0.12" stroke="#2D70B3" stroke-width="1.5"/>')
    for typ, *d in former:
        if typ in ('cirkel', 'skiva'):
            x, y, r = d[:3]
            fyll = f'fill="{BLÅ}" fill-opacity="0.15"' if typ == 'skiva' else 'fill="none"'
            ut.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{round(r / ytter * Q, 1)}" {fyll} stroke="{BLÅ}" stroke-width="2.5"' + (' stroke-dasharray="6 5"' if typ == 'skiva' and not d[3] else '') + '/>')
        elif typ == 'månghörning':
            hörn, farg = d
            ut.append('<polygon points="' + ' '.join(f'{X(a)},{Y(b)}' for a, b in hörn) + f'" fill="{farg}" fill-opacity="0.12" stroke="{farg}" stroke-width="2"/>')
        elif typ == 'streck':
            (x1, y1), (x2, y2) = d
            ut.append(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="{GRÅ}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        else:
            (x0, y0), (dx, dy) = d
            kvoter = [(s * ytter - o) / v for o, v in ((x0, dx), (y0, dy)) if v for s in (-1, 1)]
            fram, bak = min(k for k in kvoter if k > 0), 0 if typ == 'stråle' else max(k for k in kvoter if k < 0)
            ut.append(f'<line x1="{X(x0 + bak * dx)}" y1="{Y(y0 + bak * dy)}" x2="{X(x0 + fram * dx)}" y2="{Y(y0 + fram * dy)}" stroke="{BLÅ if len(former) == 1 or typ == "linje" and former[0][0] == "streck" else RÖD}" stroke-width="2.5"/>')
    ut += [s.replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="3" ') for s in siffror]  # vit kant där en linje korsar siffran
    for x, y, t, farg in text:
        ut.append(ord_(X(x), Y(y), t, storlek=13, farg=farg))
    for x, y, t, plats in punkter:
        ut.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="4.5" fill="{RÖD}"/>')
        if t:
            dx, dy = {'h': (22, -8), 'v': (-22, -8), 'hn': (22, 20), 'vn': (-22, 20)}[plats]
            ut.append(ord_(X(x) + dx, Y(y) + dy, t, storlek=13, farg=RÖD))
    return ram(336, 322, namn, *ut)


def grenar(f, xr, yr, xsteg, ysteg, namn, lod=(), linjer=(), punkter=(), fran=None):
    """Graf med streckade asymptoter. lod: x-värden, linjer: (k, m) eller (k, m, från, till). Kurvan klipps mot rutan
    och delas vid varje lodrät asymptot. fran: vänstra gränsen för definitionsmängden."""
    lo, hi = yr
    kurvor = [([(a, lo), (a, hi)], BLÅ, '', (0, 0)) for a in lod]
    for k, m, *g in linjer:
        a, b = g or xr
        if k:  # klipp linjen mot rutan
            x1, x2 = sorted(((lo - m) / k, (hi - m) / k))
            a, b = max(a, x1), min(b, x2)
        kurvor.append(([(a, k * a + m), (b, k * b + m)], BLÅ, '', (0, 0)))
    kanter = [xr[0] if fran is None else fran, *[a for a in lod if xr[0] < a < xr[1] and a != fran], xr[1]]
    for a, b in zip(kanter, kanter[1:]):
        bit, n = [], 1200
        for i in range(1, n):
            x = a + (b - a) * i / n
            y = f(x)
            if lo <= y <= hi:
                bit.append((x, y))
            elif bit:
                kurvor.append((bit[::6] + bit[-1:], RÖD, '', (0, 0)))
                bit = []
        if bit:
            kurvor.append((bit[::6] + bit[-1:], RÖD, '', (0, 0)))
    svg = ma3.diagram(kurvor, xr, yr, xsteg, ysteg, namn, 'x', 'y', extra=punkter)
    return svg.replace(f'stroke="{BLÅ}" stroke-width="2.5"', f'stroke="{BLÅ}" stroke-width="2" stroke-dasharray="6 5"').replace(
        '<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="3" ')  # vit kant där en linje korsar texten


def omrade(f, g, a, b, xr, yr, xsteg, ysteg, namn, till=None):
    """Området mellan graferna till f och g från a till b, skuggat. till: x-intervallet där graferna ritas."""
    u, v = till or xr
    kurvor = []
    for h, farg in ((f, RÖD), (g, BLÅ)):
        bit = [(x, y) for x, y in ma3.punkter(h, u, v, 400) if yr[0] <= y <= yr[1]]
        if h(0.3) != 0:  # x-axeln ritas redan av diagrammet
            kurvor.append((bit, farg, '', (0, 0)))
    yta = ma3.punkter(f, a, b, 200) + ma3.punkter(g, a, b, 200)[::-1]
    return ma3.diagram(kurvor, xr, yr, xsteg, ysteg, namn, 'x', 'y', fyll=yta)


def rotter(R, n, v0, etiketter=None, **k):
    """n rötter på cirkeln med radien R, den första med argumentet v0 grader"""
    p = []
    for i in range(n):
        v = pi * (v0 + 360 * i / n) / 180
        x, y = R * cos(v), R * sin(v)
        p.append((x, y, (etiketter or [''] * n)[i], ('h' if x > -.01 else 'v') + ('n' if y < -.01 else '')))
    return talplan(R, p, True, **k)


def uppstallning(T, N):
    """Polynomdivision, uppställd med kvoten överst och nämnaren till höger. T och N: koefficienter från högsta graden."""
    B, V = 58, 58
    n, m = len(T) - 1, len(N) - 1
    ex = {0: '', 1: 'x', 2: 'x²', 3: 'x³', 4: 'x⁴'}

    def X(g):
        return V + (n - g) * B

    def term(c, g, forst):
        tal = '' if abs(c) == 1 and g else f'{abs(c):g}'
        return ('−' if forst else '− ') * (c < 0) + ('' if forst or c < 0 else '+ ') + tal + ex[g]

    def rad(p, y, farg='#2B2527', noll=False, parentes=False):
        """p: {grad: koefficient}"""
        g = sorted((k for k in p if p[k] or noll), reverse=True)
        ut = [ord_(X(k), y, term(p[k], k, k == g[0]), storlek=16, farg=farg) for k in g]
        if parentes:
            ut += [ord_(X(g[0]) - 27, y, '−(', storlek=16), ord_(X(g[-1]) + 23, y, ')', storlek=16)]
        return ut
    kvot, rest, y = {}, list(T), 62
    ut = rad({n - i: c for i, c in enumerate(T)}, y, noll=True)
    xh = X(0) + 32
    ut += [f'<path d="M {V - 34} {y - 21} H {xh} V {y + 8} H {xh + 70}" fill="none" stroke="#2B2527" stroke-width="1.5"/>']
    ut.append(ord_(xh + 36, y, ' '.join(term(c, m - i, i == 0) for i, c in enumerate(N) if c), storlek=16))
    while len(rest) > m:
        g = len(rest) - 1
        q = rest[0] / N[0]
        kvot[g - m] = q
        y += 27
        ut += rad({g - i: q * c for i, c in enumerate(N)}, y, farg=RÖD, parentes=True)
        ut.append(f'<line x1="{X(g) - 34}" y1="{y + 8}" x2="{X(g - m) + 30}" y2="{y + 8}" stroke="{GRÅ}"/>')
        rest = [a - q * b for a, b in zip(rest, list(N) + [0] * (g - m))][1:]
        y += 27
        d = {g - 1 - i: c for i, c in enumerate(rest[:m + 1])}
        if len(rest) <= m:
            sista = {k: c for k, c in d.items() if c} or {0: 0}
            ut += rad(sista, y, noll=True)
        else:
            ut += rad(d, y, noll=True)
    ut += rad(kvot, 34, farg=BLÅ)
    namn = 'Uppställd polynomdivision: ' + ' '.join(term(c, n - i, i == 0) for i, c in enumerate(T) if c) + ' delat med ' + ' '.join(term(c, m - i, i == 0) for i, c in enumerate(N) if c)
    return ram(int(xh + 84), y + 20, namn, *ut)


F = Fraction
FACIT = {
    '1.161': pigraf(lambda x: sin(x / 2), 4, 1, (-1, 1), 'Graf till y = sin(x/2) med perioden 4π.', 'y = sin(x/2)'),
    '1.162': pigraf(lambda x: cos(2 * x), 2, F(1, 2), (-1, 1), 'Graf till y = cos 2x med perioden π.', 'y = cos 2x'),
    '1.163': pigraf(lambda x: sin(x - pi / 2), 2, F(1, 2), (-1, 1), 'Graf till y = sin(x − π/2) som börjar i (0, −1).', 'y = sin(x − π/2)'),
    '1.164': pigraf(lambda x: cos(x / 4), 8, 2, (-1, 1), 'Graf till y = cos(x/4) med perioden 8π.', 'y = cos(x/4)'),
    '1.165': pigraf(lambda x: 2 * sin(3 * x), 2, F(1, 3), (-2, 2), 'Graf till y = 2 sin 3x och, streckad, y = sin 3x.', 'y = 2 sin 3x', (lambda x: sin(3 * x), 'y = sin 3x')),
    '1.221': pigraf(lambda x: -2 * cos(x), 2, F(1, 2), (-2, 2), 'Graf till y = −2 cos x som börjar i (0, −2).', 'y = −2 cos x'),
    '1.222': pigraf(lambda x: 3 * cos(x) - 1, 2, F(1, 2), (-4, 2), 'Graf till y = 3 cos x − 1 med medellinjen y = −1.', 'y = 3 cos x − 1', medellinje=-1),
    '1.223': pigraf(lambda x: 2 * sin(2 * x), 2, F(1, 4), (-2, 2), 'Graf till y = 2 sin 2x med perioden π.', 'y = 2 sin 2x'),
    '1.224': pigraf(lambda x: 2 * cos(3 * x), 2, F(1, 3), (-2, 2), 'Graf till y = 2 cos 3x med perioden 2π/3.', 'y = 2 cos 3x'),
    '1.225': pigraf(lambda x: 1 - 2 * sin(x), 2, F(1, 2), (-1, 3), 'Graf till y = −2 sin x + 1 med medellinjen y = 1.', 'y = −2 sin x + 1', medellinje=1),
    '1.226': pigraf(lambda x: 2 - cos(2 * x), 2, F(1, 2), (0, 3), 'Graf till y = −cos 2x + 2 med medellinjen y = 2.', 'y = −cos 2x + 2', medellinje=2),
    '1.227': pigraf(lambda x: 3 * sin(x - pi / 2), 2, F(1, 2), (-3, 3), 'Graf till y = 3 sin(x − π/2) som börjar i (0, −3).', 'y = 3 sin(x − π/2)'),
    '1.228': pigraf(lambda x: 2 * cos(x + pi / 3) + 1, 2, F(1, 3), (-1, 3), 'Graf till y = 2 cos(x + π/3) + 1 med medellinjen y = 1.', 'y = 2 cos(x + π/3) + 1', medellinje=1),
    '1.229': pigraf(lambda x: sin(x / 2), 4, 1, (-1, 1), 'Graf till y = sin(x/2) med perioden 4π.', 'y = sin(x/2)'),
    '1.230': pigraf(lambda x: 1 + 2 * cos(2 * x - pi), 2, F(1, 2), (-1, 3), 'Graf till y = 1 + 2 cos(2x − π) med medellinjen y = 1.', 'y = 1 + 2 cos(2x − π)', medellinje=1),
    '1.231': pigraf(lambda x: 2 - 3 * sin(2 * x), 2, F(1, 4), (-1, 5), 'Graf till y = 2 − 3 sin 2x med medellinjen y = 2.', 'y = 2 − 3 sin 2x', medellinje=2),
    '1.232': pigraf(lambda x: -2 + 4 * cos(x / 2), 4, 1, (-6, 2), 'Graf till y = −2 + 4 cos(x/2) med medellinjen y = −2.', 'y = −2 + 4 cos(x/2)', medellinje=-2),
    '1.276': pigraf(lambda x: 2 * cos(2 * x) - 1, 2, F(1, 2), (-3, 1), 'Graf till y = 2 cos 2x − 1 med medellinjen y = −1.', 'y = 2 cos 2x − 1', medellinje=-1),
    '1.295': pigraf(lambda x: 2 * sin(x), 2, F(1, 2), (-2, 2), 'Graf till y = 2 sin x och, streckad, y = sin x.', 'y = 2 sin x', (sin, 'y = sin x')),
    '1.296': pigraf(lambda x: cos(2 * x), 2, F(1, 4), (-1, 1), 'Graf till y = cos 2x med perioden π.', 'y = cos 2x'),
    '1.336': modell([(lambda t: 2.8 + 1.1 * sin(pi / 6 * (t - 1.5)), 'd(t)', (9, 3.95))], (3.4, '3,4 m', (20, 3.5)), 24, 4, (1, 4.5), 0.5,
                    'Vattendjupet under ett dygn och linjen y = 3,4. Djupet är större än 3,4 m i två intervall.'),
    '1.337': modell([(lambda t: 12.4 + 5.2 * sin(2 * pi / 365 * (t - 80)), 'L(t)', (225, 17.6))], (16, '16 h', (20, 16.4)), 365, 73, (6, 20), 2,
                    'Antalet soltimmar under ett år och linjen y = 16. Grafen ligger över linjen mellan två dagar.'),
    '1.339': modell([(lambda t: 8 + 10 * sin(2 * pi / 365 * (t - 100)), 'T₁', (150, 17.5)), (lambda t: 5 + 13 * sin(2 * pi / 365 * (t - 115)), 'T₂', (250, 16.5))],
                    None, 365, 73, (-10, 20), 5, 'Temperaturerna T₁ och T₂ under ett år. Graferna skär varandra två gånger.'),
    '1.340': modell([(lambda t: 1.6 + 0.9 * sin(0.7 * t) + 0.3 * sin(1.4 * t), 'H(t)', (2.6, 2.6))], None, 9, 1, (0, 3), 0.5,
                    'Våghöjden under 9 sekunder. Den är som störst efter drygt 1,6 sekunder.'),
    '1.500': modell([(lambda t: sin(pi * t / 6), '12 h', (15, 1.12)), (lambda t: sin(pi * t / 9), '18 h', (22.5, 1.12))], None, 36, 6, (-1.5, 1.5), 0.5,
                    'Två sinuskurvor med samma medellinje och amplitud. Den ena har perioden 12 h och den andra 18 h.'),
    '2.722': modell([(lambda t: 18 + 7 * sin(pi * t / 12), 'T(t)', (9.5, 24.2))], (22, '22 °C', (18, 22.5)), 24, 4, (10, 26), 2,
                    'Temperaturen under ett dygn och linjen y = 22. Grafen ligger över linjen i ett intervall.'),
    '2.279': ma3.diagram([(ma3.punkter(lambda x: sin(x * x / 3 + 0.5 * x), 0, 4, 240), RÖD, 'y = h(x)', (1.5, 1.08)), ([(0, 0.6), (4, 0.6)], BLÅ, 'y = 0,6', (2.9, 0.67))],
                         (0, 4), (-1, 1.25), 0.5, 0.25, 'Grafen till h och linjen y = 0,6 för 0 ≤ x ≤ 4. De skär varandra tre gånger.', 'x', 'y'),
    '2.110': ma3.diagram([(ma3.punkter(lambda x: log(x) - x / 3, 0.3, 8, 300), RÖD, 'h(x) = ln x − x/3', (4.2, 0.32))], (0, 8), (-1.5, 0.5), 1, 0.5,
                         'Grafen till h(x) = ln x − x/3. Den skär x-axeln två gånger och har sitt största värde vid x = 3.', 'x', 'y'),
    '2.278': ma3.diagram([(ma3.punkter(lambda x: exp(-x / 2) * (2 * x - x * x / 2), 0, 5, 240), RÖD, 'y = f′(x)', (2.75, 0.8)), ([(0, 0.5), (5, 0.5)], BLÅ, 'y = 0,5', (4.2, 0.56))],
                         (0, 5), (-0.25, 1), 1, 0.25, 'Grafen till f′ och linjen y = 0,5. De skär varandra två gånger.', 'x', 'y'),
    # Hastigheter och nettoflöden där tecknet avgör
    '3.89': ma3.diagram([(ma3.punkter(lambda t: t * t - 6 * t + 8, 0, 5), RÖD, 'v(t)', (0.75, 6))], (0, 5), (-2, 8), 1, 2,
                        'Hastigheten v(t) för 0 ≤ t ≤ 5. Den är negativ mellan t = 2 och t = 4.', 't', 'v'),
    '3.184': ma3.diagram([(ma3.punkter(lambda t: 3 * t * t - 18 * t + 15, 0, 6), RÖD, 'v(t)', (0.75, 10))], (0, 6), (-15, 15), 1, 5,
                         'Hastigheten v(t) för 0 ≤ t ≤ 6. Den är negativ mellan t = 1 och t = 5.', 't', 'v'),
    '3.196': ma3.diagram([([(0, 3), (5, -2)], RÖD, 'v(t) = 3 − t', (1.9, 2.1))], (0, 5), (-3, 4), 1, 1,
                         'Hastigheten v(t) = 3 − t. Den byter tecken vid t = 3.', 't', 'v'),
    '3.248': ma3.diagram([(ma3.punkter(lambda t: -10 + 2 * t + 20 * sin(pi * t / 6), 0, 12, 240), RÖD, 'q(t)', (5.6, 13))], (0, 12), (-15, 20), 2, 5,
                         'Nettoflödet q(t) för 0 ≤ t ≤ 12. Det byter tecken tre gånger.', 't', 'q'),
    '3.428': ma3.diagram([(ma3.punkter(lambda t: 6 * t - t * t, 0, 8), RÖD, 'v(t)', (4.9, 9))], (0, 8), (-20, 15), 1, 5,
                         'Hastigheten v(t) för 0 ≤ t ≤ 8. Den är negativ efter t = 6.', 't', 'v'),
    # Rotation kring en linje ovanför området
    '3.122': ma3.diagram([([(0, 0), (2, 2)], BLÅ, 'y = x', (0.8, 1.15)), ([(2, 0), (2, 2)], BLÅ, '', (0, 0)), ([(0, 3), (3, 3)], GRÅ, 'rotationsaxel y = 3', (1.6, 3.12))],
                         (0, 3), (0, 4), 1, 1, 'Området under y = x för 0 ≤ x ≤ 2 och rotationsaxeln y = 3.', 'x', 'y', fyll=[(0, 0), (2, 2), (2, 0)]),
    '3.126': ma3.diagram([(ma3.punkter(lambda x: x ** 0.5, 0, 4, 200), BLÅ, 'y = √x', (1.7, 1.6)), ([(4, 0), (4, 2)], BLÅ, '', (0, 0)), ([(0, 3), (5, 3)], GRÅ, 'rotationsaxel y = 3', (2.5, 3.12))],
                         (0, 5), (0, 4), 1, 1, 'Området under y = √x för 0 ≤ x ≤ 4 och rotationsaxeln y = 3.', 'x', 'y', fyll=ma3.punkter(lambda x: x ** 0.5, 0, 4, 200) + [(4, 0)]),
    # Sannolikheter som areor
    '3.41': ma3.diagram([([(0, 0), (2, 1)], RÖD, 'f(x) = x/2', (0.85, 0.62)), ([(1.5, 0), (1.5, 0.75)], BLÅ, '', (0, 0)), ([(2, 0), (2, 1)], BLÅ, '', (0, 0))], (0, 2.5), (0, 1.25), 0.5, 0.25,
                        'Täthetsfunktionen f(x) = x/2. Arean mellan 1,5 och 2 är skuggad.', 'x', 'y', fyll=[(1.5, 0), (1.5, 0.75), (2, 1), (2, 0)]),
    '3.257': normal(72, 8, 65, 80),
    '3.160': normal(50, 4, 46, 58),
    '3.223': normal(50, 4, 42, 58),
    '4.541': normal(50, 10, 60, None),
    '4.543': normal(266, 16, 240, 280),
    '4.544': normal(800, 39, None, 750.02, [(750.02, 'X'), (800, '800')]),
    '4.545': normal(171, 7, 162.03, 179.97, [(162.03, '171 − a'), (171, '171'), (179.97, '171 + a')]),
    # Komplexa tal: rötterna till z^n = w
    '4.13': rotter(3, 4, 30, ['z₁', 'z₂', 'z₃', 'z₄'], polygon=True, namn='Fyra rötter på cirkeln med radien 3. Argumenten är 30, 120, 210 och 300 grader. De bildar en kvadrat.'),
    '4.19': rotter(2, 4, 0, ['2', '2i', '−2', '−2i'], namn='De fyra lösningarna 2, 2i, −2 och −2i på cirkeln med radien 2'),
    '4.32': rotter(2, 3, 0, ['z₁', 'z₂', 'z₃'], namn='De tre rötterna på cirkeln med radien 2. En ligger på den positiva reella axeln, de andra i andra och tredje kvadranten.'),
    '4.52': rotter(2, 4, 45, ['z₁', 'z₂', 'z₃', 'z₄'], namn='Fyra lösningar på cirkeln med radien 2, en mitt i varje kvadrant'),
    '4.106': rotter(2, 5, 0, ['z₀', 'z₁', 'z₂', 'z₃', 'z₄'], polygon=True, namn='Fem rötter på cirkeln med radien 2. De bildar en regelbunden femhörning.'),
    '4.109': rotter(2, 3, -30, ['√3 − i', '2i', '−√3 − i'], ytter=3.4, namn='De tre rötterna √3 − i, 2i och −√3 − i på cirkeln med radien 2'),
    # Polynomdivision
    '4.16': uppstallning([1, 2, -11, -12], [1, -3]),
    '4.30': uppstallning([2, -3, 0, 5, -4], [1, -2]),
    '4.141': uppstallning([2, -3, -11, 12, 9], [1, 0, -3]),
    '4.166': uppstallning([2, 3, -8, -12], [1, 2]),
    '4.172': uppstallning([1, 2, -5, 1], [1, -2]),
    '4.177': uppstallning([1, 0, -7, 6], [1, -1]),
    '4.182': uppstallning([6, 1, -10, 4], [2, -1]),
    '4.266': uppstallning([1, 0, 2, 5], [1, -1]),
    # Sinusformade modeller och ekvationer
    '2.563': grenar(lambda t: 2.2 + 1.6 * cos(2 * pi / 12.5 * (t - 4)), (0, 24), (0, 5), 2, 1, 'Vattennivån under ett dygn med högvatten kl. 4, lågvatten kl. 10.15 och nivån 2,69 m kl. 14.', punkter=[(4, 3.8, '', 0, 0), (10.25, .6, '', 0, 0), (14, 2.694, '2,69 m', 8, 4)]).replace('>x<', '>t<').replace('>y<', '>h<'),
    '2.577': grenar(lambda d: 12.35 + 6.25 * cos(2 * pi / 365 * (d - 172)), (0, 365), (0, 20), 50, 4, 'Dagens längd under ett år och linjen 12 timmar. De skär varandra första gången kring dag 78.', linjer=[(0, 12)], punkter=[(77.5, 12, '', 0, 0)]).replace('>x<', '>d<').replace('>y<', '>L<'),
    '2.603': grenar(lambda t: 18 + 6 * sin(15 * (t - 9) * pi / 180), (0, 24), (0, 28), 3, 4, 'Temperaturen under ett dygn med minimum 12 °C kl. 3, maximum 24 °C kl. 15 och 15 °C kl. 7.', punkter=[(3, 12, '', 0, 0), (15, 24, '', 0, 0), (7, 15, '15 °C', 8, 6)]).replace('>x<', '>t<').replace('>y<', '>T<'),
    '2.604': grenar(lambda x: 4 * sin(3 * x * pi / 180) + 3, (0, 120), (-2, 8), 10, 2, 'Grafen till y = 4 sin 3x + 3 med punkterna (0°, 3) och (10°, 5) markerade.', punkter=[(0, 3, '', 0, 0), (10, 5, '', 0, 0)]),
    '2.579': grenar(lambda x: 3 / x, (0, 5), (0, 5), 1, 1, 'Kurvan y = 3/x och tangenten i punkten (2; 1,5), som skär y-axeln i (0, 3).', linjer=[(-.75, 3)], punkter=[(2, 1.5, '', 0, 0), (0, 3, '', 0, 0)], fran=0),
    '1.516': grenar(lambda x: sin(x * pi / 180), (-540, 540), (-2, 2), 180, 1, 'Sinuskurvan från −540° till 540° och linjen y = 0,4, som skär kurvan sex gånger.', linjer=[(0, .4)]),
    '1.517': ma3.diagram([(ma3.punkter(lambda x: sin(x * pi / 180), 0, 360, 200), RÖD, '', (0, 0)), (ma3.punkter(lambda x: cos(2 * x * pi / 180), 0, 360, 200), BLÅ, '', (0, 0))], (0, 360), (-2, 2), 30, 1, 'Graferna till y = sin x och y = cos 2x. De möts för x = 30°, 150° och 270°.', 'x', 'y', extra=[(30, .5, '', 0, 0), (150, .5, '', 0, 0), (270, -1, '', 0, 0)]),
    # Trigonometriska kurvor i grader
    '1.641': grenar(lambda x: 4 * sin((x - 10) * pi / 180) + 3, (0, 360), (-2, 8), 60, 2, 'Grafen till f med maximum i (100°, 7) och minimum i (280°, −1).', punkter=[(100, 7, '(100°, 7)', 6, -6), (280, -1, '', 0, 0)]),
    '1.642': grenar(lambda x: 3 * sin((2 * x + 30) * pi / 180), (-60, 180), (-4, 4), 30, 1, 'Grafen till y = 3 sin(2x + 30°). Den växer när den skär y-axeln.', punkter=[(0, 1.5, '', 0, 0)]),
    '2.566': grenar(lambda x: 2 * sin((x - 40) * pi / 180) + 1, (0, 360), (-2, 4), 60, 1, 'Grafen till y = 2 sin(x − 40°) + 1 med största värdet 3 och minsta värdet −1.', punkter=[(130, 3, '(130°, 3)', 6, -6), (310, -1, '', 0, 0)]),
    '1.24': grenar(lambda x: 2 * cos(x * pi / 180) ** 2 - sin(x * pi / 180), (0, 360), (-2, 3), 90, 1, 'Grafen till y = 2cos²x − sin x och de vågräta linjerna y = 17/8, y = 1 och y = −1.', linjer=[(0, 17 / 8), (0, 1), (0, -1)]),
    '1.546': grenar(lambda x: sin(x * pi / 180), (0, 360), (-2, 2), 90, 1, 'Sinuskurvan och linjerna y = 1 och y = −1, som nuddar kurvan i var sin punkt.', linjer=[(0, 1), (0, -1)]),
    '1.404': grenar(lambda x: sin(x * pi / 180), (0, 360), (-1.5, 1.5), 90, .5, 'Sinuskurvan och linjerna y = 0,5 och y = −0,5. Varje linje skär kurvan två gånger.', linjer=[(0, .5), (0, -.5)]),
    '1.633': grenar(lambda x: sin(2 * x * pi / 180), (0, 180), (-2, 2), 30, 1, 'Grafen till y = sin 2x från 0° till 180° med tre nollställen.', punkter=[(0, 0, '', 0, 0), (90, 0, '', 0, 0), (180, 0, '', 0, 0)]),
    '1.343': grenar(lambda x: 2 * sin(x * pi / 180) + cos(2.3 * x * pi / 180), (0, 360), (-3, 3), 60, 1, 'Grafen till vänsterledet och linjen y = 0,7. De skär varandra en gång, strax före 180°.', linjer=[(0, .7)], punkter=[(178.314, .7, '', 0, 0)]),
    '1.616': grenar(lambda x: 5 * sin(6 * x * pi / 180) + 4, (0, 90), (-2, 10), 15, 2, 'Grafen till f med maximum i (15°, 9) och minimum i (45°, −1).', punkter=[(15, 9, '(15°, 9)', 6, -6), (45, -1, '', 0, 0)]),
    '1.617': grenar(lambda x: 6 * cos(3 * x * pi / 180) + 1, (0, 240), (-6, 8), 30, 2, 'Grafen till y = 6 cos 3x + 1 med punkterna (0°, 7) och (30°, 1) markerade.', punkter=[(0, 7, '', 0, 0), (30, 1, '', 0, 0)]),
    '1.628': grenar(lambda x: 2 * sin(x * pi / 180), (0, 360), (-3, 3), 90, 1, 'Grafen till y = 2 sin x från 0° till 360° med maximum 2 och minimum −2.', punkter=[(0, 0, '', 0, 0), (90, 2, 'max', 6, -6), (180, 0, '', 0, 0), (270, -2, 'min', 6, 18), (360, 0, '', 0, 0)]),
    '1.629': grenar(lambda x: cos(2 * x * pi / 180) - 1, (0, 360), (-3, 1), 45, 1, 'Grafen till y = cos 2x − 1 från 0° till 360°. Den svänger mellan 0 och −2.', linjer=[(0, -1)], punkter=[(90 * i, -2 * (i % 2), '', 0, 0) for i in range(5)]),
    '2.565': grenar(lambda x: 3 * sin(2 * x * pi / 180), (0, 360), (-4, 4), 45, 1, 'Grafen till y = 3 sin 2x och linjen y = 1,5 med fyra skärningspunkter.', linjer=[(0, 1.5)], punkter=[(a, 1.5, '', 0, 0) for a in (15, 75, 195, 255)]),
    '1.662': grenar(lambda x: sin(x * pi / 180) / cos(x * pi / 180), (0, 720), (-4, 4), 90, 1, 'Tangenskurvan från 0° till 720° och linjen y = √3, som skär kurvan fyra gånger.', lod=(90, 270, 450, 630), linjer=[(0, 3 ** .5)], punkter=[(60 + 180 * i, 3 ** .5, '', 0, 0) for i in range(4)]),
    # Komplexa tal som vektorer och grafiska metoder
    '4.294': talplan(5, [(4, 2, '4 + 2i', 'h')], former=[('månghörning', [(0, 0), (2, 0), (0, 2)], GRÅ), ('månghörning', [(2, 0), (4, 2), (0, 2)], BLÅ)], ytter=5, namn='Triangeln med hörnen 0, 2 och 2i i grått och dess bild med hörnen 2, 4 + 2i och 2i i blått.'),
    '4.507': talplan(9, [(1, 1, 'z₁', 'h'), (4, 5, 'z₂', 'h'), (0, 8, 'z₃', 'h'), (-3, 4, 'z₄', 'v')], former=[('månghörning', [(1, 1), (4, 5), (0, 8), (-3, 4)], BLÅ)], ytter=9, steg=2, namn='Kvadraten med hörnen 1 + i, 4 + 5i, 8i och −3 + 4i.'),
    '4.521': talplan(8, [(1, 2, 'z₁', 'hn'), (5, 3, 'z₂', 'hn'), (6, 7, 'z₃', 'h'), (2, 6, 'z₄', 'v'), (3.5, 4.5, '', 'h')], former=[('månghörning', [(1, 2), (5, 3), (6, 7), (2, 6)], BLÅ), ('streck', (1, 2), (6, 7)), ('streck', (5, 3), (2, 6))], ytter=8, steg=2, namn='Parallellogrammen med hörnen z₁, z₂, z₃ och z₄. Diagonalerna skär varandra i 3,5 + 4,5i.'),
    '3.462': omrade(lambda x: abs(x - 2), lambda x: 0, 0, 4, (-1, 5), (0, 3), 1, 1, 'Grafen till y = |x − 2| från 0 till 4 med de två trianglarna mot x-axeln skuggade.', (0, 4)),
    '3.463': omrade(lambda x: min(x + 1, 3), lambda x: 0, 0, 5, (0, 6), (0, 4), 1, 1, 'Grafen stiger från (0, 1) till (2, 3) och är sedan vågrät till (5, 3). Området ned till x-axeln är skuggat.', (0, 5)),
    '3.193': omrade(lambda x: 2 * x + 8, lambda x: x * x, -2, 4, (-4, 5), (0, 20), 1, 4, 'Området mellan linjen y = 2x + 8 och parabeln y = x² är skuggat.'),
    # Rötter med de Moivres formel, och trigonometriska funktioner i ett intervall
    '4.215': rotter(2, 3, 30, ['z₁', 'z₂', 'z₃'], polygon=True, namn='Tre rötter på cirkeln med radien 2. Argumenten är 30, 150 och 270 grader. De bildar en liksidig triangel.'),
    '4.216': rotter(2, 4, 45, ['z₁', 'z₂', 'z₃', 'z₄'], polygon=True, namn='Fyra rötter på cirkeln med radien 2, en mitt i varje kvadrant. De bildar en kvadrat.'),
    '4.218': rotter(2, 5, 0, ['z₁', 'z₂', 'z₃', 'z₄', 'z₅'], polygon=True, namn='Fem rötter på cirkeln med radien 2. De bildar en regelbunden femhörning.'),
    '2.104': grenar(lambda x: 2 * sin(x) + cos(2 * x), (0, 7), (-4, 2), 1, 1, 'Grafen till f med de fyra punkterna där derivatan är 0.', punkter=[(pi / 6, 1.5, '', 0, 0), (pi / 2, 1, '', 0, 0), (5 * pi / 6, 1.5, '', 0, 0), (3 * pi / 2, -3, '', 0, 0)]),
    '2.562': grenar(lambda x: sin(x) + cos(x), (0, 7), (-2, 2), 1, 1, 'Grafen till f har maximum för x = π/4 och minimum för x = 5π/4.', punkter=[(pi / 4, 2 ** .5, 'max', 6, -6), (5 * pi / 4, -2 ** .5, 'min', 6, 18)]),
    '2.723': grenar(lambda x: 2 * sin(x) + .15 * x, (0, 10), (-2, 4), 1, 1, 'Grafen till f i intervallet 0 till 10. Det största värdet finns i den andra maximipunkten och det minsta i minimipunkten.', punkter=[(1.6459, 2.2412, 'x₁', 6, -6), (4.6373, -1.2988, 'x₂', 6, 18), (7.9291, 3.1837, 'x₃', 6, -6)]),
    '2.724': grenar(lambda x: .2 * x + sin(x), (0, 8), (-1, 3), 1, 1, 'Grafen till f i intervallet 0 till 8. Det största värdet finns i den högra ändpunkten och det minsta i minimipunkten.', punkter=[(1.7722, 1.3342, 'x₁', 6, -6), (4.511, -.0776, 'x₂', 6, 18), (8, 2.5894, '', 0, 0)]),
    '2.725': grenar(lambda x: x * x + 3 * cos(x), (-4, 4), (0, 16), 1, 4, 'Grafen till f i intervallet −4 till 4. Det finns två minimipunkter, och de största värdena finns i ändpunkterna.', punkter=[(-1.4958, 2.4622, 'x₁', -4, 20), (1.4958, 2.4622, 'x₃', -4, 20), (-4, 14.0391, '', 0, 0), (4, 14.0391, '', 0, 0)]),
    '2.726': grenar(lambda x: .25 * x + 2 * sin(x), (0, 12), (-2, 5), 1, 1, 'Grafen till f i intervallet 0 till 12 med två maximipunkter och två minimipunkter.', punkter=[(1.6961, 2.4083, 'x₁', 6, -6), (4.5871, -.8375, 'x₂', 6, 18), (7.9793, 3.9791, 'x₃', 6, -6), (10.8702, .7332, 'x₄', 0, 18)]),
    # Sneda asymptoter, kvotregeln och olika grafer
    '2.461': grenar(lambda x: x + 1 + 4 / (x + 1), (-8, 6), (-12, 12), 2, 4, 'Kurvan och de streckade asymptoterna x = −1 och y = x + 1.', [-1], [(1, 1)]),
    '2.155': grenar(lambda x: 3 * x - 1 + 2 / (x + 1), (-5, 4), (-16, 12), 1, 4, 'Kurvan och de streckade asymptoterna x = −1 och y = 3x − 1.', [-1], [(3, -1)]),
    '2.496': grenar(lambda x: x + 1 + 3 / (x - 1), (-6, 8), (-8, 12), 2, 4, 'Kurvan och de streckade asymptoterna x = 1 och y = x + 1. Kurvan skär inte den sneda asymptoten.', [1], [(1, 1)]),
    '2.572': grenar(lambda x: x + 3 + 1 / (x + 2), (-7, 3), (-4, 6), 1, 2, 'Kurvan och de streckade asymptoterna x = −2 och y = x + 3. Kurvan skär inte den sneda asymptoten.', [-2], [(1, 3)]),
    '2.623': grenar(lambda x: x + 1 + 1 / (x - 2), (-4, 8), (-4, 10), 2, 2, 'Kurvan ligger över den sneda asymptoten y = x + 1 till höger om x = 2 och under den till vänster.', [2], [(1, 1)]),
    '2.625': grenar(lambda x: x + (x - 4) / (x * x + 1), (-4, 8), (-6, 8), 2, 2, 'Kurvan skär sin sneda asymptot y = x i punkten (4, 4).', [], [(1, 0)], [(4, 4, '(4, 4)', 8, 16)]),
    '2.103': grenar(log, (-1, 6), (-4, 3), 1, 1, 'Grafen till y = ln x går genom (1, 0) och närmar sig y-axeln.', punkter=[(1, 0, '(1, 0)', 6, 18)], fran=0),
    '2.487': grenar(lambda x: exp(-x * x), (-3, 3), (0, 1.2), 1, .2, 'Klockformad kurva med maximipunkten (0, 1).', punkter=[(0, 1, '(0, 1)', 8, -6)]),
    '2.488': grenar(lambda x: x * exp(-x), (0, 5), (0, .5), 1, .1, 'Grafen till f startar i origo, har maximum för x = 1 och går sedan mot 0.', punkter=[(1, exp(-1), '(1; 1/e)', 4, -8)], fran=0),
    '2.571': grenar(lambda x: x * log(x), (0, 2), (-.5, 1.5), .5, .5, 'Grafen till f har sin minimipunkt för x = 1/e.', punkter=[(exp(-1), -exp(-1), '(1/e; −1/e)', 6, 16)], fran=0),
    '2.582': grenar(lambda x: exp(x) / x, (0, 4), (0, 12), 1, 2, 'Grafen till f har sin minimipunkt för x = 1.', punkter=[(1, exp(1), '(1; e)', 0, 18)], fran=0),
    '2.569': grenar(lambda x: x / (x * x + 4), (-10, 10), (-.3, .3), 2, .15, 'Grafen till f har maximum för x = 2 och minimum för x = −2 och går mot 0 långt ut.', punkter=[(2, .25, '(2; 0,25)', 6, -6)]),
    '2.581': grenar(lambda x: (x * x - 3) / (x - 2), (-4, 8), (-6, 12), 2, 2, 'Grafen till f med asymptoterna x = 2 och y = x + 2, maximipunkten (1, 2) och minimipunkten (3, 6).', [2], [(1, 2)], [(1, 2, '(1, 2)', -34, 20), (3, 6, '(3, 6)', -4, -12)]),
    # Areor mellan grafer
    '3.01': omrade(lambda x: 3 ** .5 * cos(x), sin, 0, pi / 2, (0, 2), (0, 2), .5, .5, 'Kurvorna y = √3 cos x och y = sin x med områdena på var sida om skärningen vid x = π/3 skuggade.', (0, pi / 2)),
    '3.240': omrade(lambda x: exp(-x), lambda x: x / 4, 0, 1.2022, (0, 3), (0, 1), .5, .2, 'Området mellan y-axeln, kurvan y = e⁻ˣ och linjen y = 0,25x är skuggat.'),
    '3.163': omrade(lambda x: 4 - x * x, lambda x: x * x, -2 ** .5, 2 ** .5, (-3, 3), (-1, 5), 1, 1, 'Området mellan parablerna y = 4 − x² och y = x² är skuggat.'),
    '3.242': omrade(lambda x: 2 * cos(x), lambda x: x - 1, 0, 1.3798, (0, 3), (-2, 3), .5, 1, 'Området mellan y-axeln, kurvan y = 2 cos x och linjen y = x − 1 är skuggat.'),
    '3.206': omrade(lambda x: 2 * x, lambda x: x * x - 2 * x, 0, 4, (-1, 5), (-2, 10), 1, 2, 'Området mellan linjen y = 2x och parabeln y = x² − 2x är skuggat.'),
    '3.243': omrade(sin, lambda x: .3207, 0, pi, (0, 3.5), (0, 1), .5, .2, 'De tre områdena mellan y = sin x och linjen y = k är skuggade.', (0, pi)),
    '3.224': omrade(lambda x: 6 - x * x, lambda x: x + 2, (-1 - 17 ** .5) / 2, (17 ** .5 - 1) / 2, (-4, 4), (-2, 8), 1, 2, 'Området mellan parabeln y = 6 − x² och linjen y = x + 2 är skuggat.'),
    '3.232': omrade(lambda x: 6 * x - x * x, lambda x: x * x, 0, 3, (-1, 6), (-2, 10), 1, 2, 'Området mellan parablerna y = 6x − x² och y = x² är skuggat.'),
    '4.547': omrade(lambda x: 2 * x + 5, lambda x: x * x + 2, -1, 3, (-3, 4), (0, 14), 1, 2, 'Området mellan linjen g(x) = 2x + 5 och parabeln f(x) = x² + 2 är skuggat.'),
    '4.548': omrade(lambda x: x ** 3 - 10 * x, lambda x: 6 * x, -4, 4, (-5, 5), (-30, 30), 1, 10, 'De två lika stora områdena mellan f(x) = x³ − 10x och g(x) = 6x är skuggade.'),
    '4.550': omrade(lambda x: 1 - x * x, lambda x: x ** 3 - x, -1, 1, (-1.5, 1.5), (-1.5, 1.5), .5, .5, 'Området mellan y = 1 − x² och y = x(x² − 1) är skuggat.'),
    '4.553': omrade(lambda x: x - x * x, lambda x: .2063 * x, 0, .7937, (0, 1), (0, .3), .2, .1, 'Området mellan kurvan y = x(1 − x) och linjen y = kx är skuggat.'),
    '3.473': omrade(lambda x: 3 * x * x - 12, lambda x: 0, -3, 3, (-4, 4), (-15, 20), 1, 5, 'Grafen till f(x) = 3x² − 12 med de tre områdena mot x-axeln från −3 till 3 skuggade.'),
    '3.50': omrade(lambda x: x - 2, lambda x: 0, 0, 5, (0, 6), (-3, 4), 1, 1, 'Linjen y = x − 2 med en triangel under och en triangel över x-axeln.'),
    '3.474': omrade(lambda x: x * x - 2 * x, lambda x: 0, 0, 3, (-1, 4), (-2, 4), 1, 1, 'Grafen till f(x) = x(x − 2) med områdena mot x-axeln från 0 till 3 skuggade.'),
    # Kurvor och asymptoter
    '2.55': grenar(lambda x: x + 1 + 2 / (x - 1), (-6, 8), (-8, 12), 2, 4, 'Grafen till f med asymptoterna x = 1 och y = x + 1, en maximipunkt på vänster gren och en minimipunkt på höger gren.', [1], [(1, 1)], [(1 - 2 ** .5, 2 - 2 * 2 ** .5, 'max', -30, 18), (1 + 2 ** .5, 2 + 2 * 2 ** .5, 'min', 6, 18)]),
    '2.167': grenar(lambda x: -3 / (x + 2) + 2 * x - 1, (-6, 6), (-12, 12), 2, 4, 'Kurvan och de streckade asymptoterna x = −2 och y = 2x − 1.', [-2], [(2, -1)]),
    '2.168': grenar(lambda x: 4 / (x - 3) - x + 4, (-4, 8), (-8, 8), 2, 4, 'Kurvan och de streckade asymptoterna x = 3 och y = −x + 4.', [3], [(-1, 4)]),
    '2.166': grenar(lambda x: 2 / (x - 1) + x + 2, (-6, 6), (-8, 12), 2, 4, 'Kurvan och de streckade asymptoterna x = 1 och y = x + 2.', [1], [(1, 2)]),
    '2.170': grenar(lambda x: -2 / (x + 4) + x / 2 - 2, (-10, 6), (-8, 4), 2, 2, 'Kurvan och de streckade asymptoterna x = −4 och y = x/2 − 2.', [-4], [(.5, -2)]),
    '2.169': grenar(lambda x: 5 / (2 * x + 1) + 3, (-6, 6), (-4, 10), 2, 2, 'Kurvan och de streckade asymptoterna x = −1/2 och y = 3.', [-.5], [(0, 3)]),
    '2.464': grenar(lambda x: (2 * x + 1) / (x - 2), (-6, 10), (-6, 10), 2, 2, 'Grafen till f med asymptoterna x = 2 och y = 2. Den skär axlarna i −1/2.', [2], [(0, 2)], [(-.5, 0, '', 0, 0), (0, -.5, '', 0, 0)]),
    '2.465': grenar(lambda x: x + 1 + 3 / (x - 2), (-6, 10), (-8, 16), 2, 4, 'Grafen till f med asymptoterna x = 2 och y = x + 1. Vänster gren ligger under den sneda asymptoten och höger gren över.', [2], [(1, 1)]),
    '2.466': grenar(lambda x: log(x - 2), (0, 8), (-4, 3), 1, 1, 'Grafen till ln(x − 2) med asymptoten x = 2. Den går genom punkten (3, 0).', [2], [], [(3, 0, '(3, 0)', 6, 18)], fran=2),
    '2.467': grenar(lambda x: exp(-x) + 1, (-2, 5), (0, 8), 1, 2, 'Den avtagande grafen till f går genom (0, 2) och närmar sig linjen y = 1.', [], [(0, 1)], [(0, 2, '(0, 2)', 8, -6)]),
    '2.468': grenar(lambda x: 1 / (x * x - 4), (-5, 5), (-3, 3), 1, 1, 'Grafen till f har tre grenar och asymptoterna x = −2, x = 2 och y = 0.', [-2, 2], [(0, 0)]),
    '2.469': grenar(lambda x: x + (x * x + 1) ** .5, (-4, 4), (-1, 8), 1, 1, 'Grafen till f närmar sig linjen y = 2x åt höger och x-axeln åt vänster.', [], [(2, 0, 0, 4), (0, 0, -4, 0)]),
    '2.470': grenar(lambda x: x / (x * x + 1), (-5, 5), (-1, 1), 1, .5, 'Grafen till f med minimipunkt i (−1, −1/2) och maximipunkt i (1, 1/2). Den närmar sig x-axeln åt båda håll.', [], [(0, 0)], [(1, .5, 'max', -14, -10), (-1, -.5, 'min', -14, 20)]),
    '2.159': grenar(lambda x: x + 1 / (x - 1), (-4, 6), (-6, 8), 1, 2, 'Grafen till f med asymptoterna x = 1 och y = x, maximipunkten (0, −1) och minimipunkten (2, 3).', [1], [(1, 0)], [(0, -1, '(0, −1)', -50, -6), (2, 3, '(2, 3)', 0, 20)]),
    '2.203': grenar(lambda x: x - 1 + 4 / (x + 1), (-8, 6), (-12, 8), 2, 4, 'Grafen till f med asymptoterna x = −1 och y = x − 1, maximipunkten (−3, −6) och minimipunkten (1, 2).', [-1], [(1, -1)], [(-3, -6, '(−3, −6)', -24, 22), (1, 2, '(1, 2)', 2, -12)]),
    '2.241': grenar(lambda x: x - 2 + 4 / (x - 2), (-4, 8), (-8, 8), 2, 4, 'Grafen till f med asymptoterna x = 2 och y = x − 2, maximipunkten (0, −4) och minimipunkten (4, 4).', [2], [(1, -2)], [(0, -4, '(0, −4)', -52, -6), (4, 4, '(4, 4)', 2, 20)]),
    '2.471': grenar(lambda x: abs(x) / (x - 1), (-6, 8), (-6, 6), 2, 2, 'Grafen till f med asymptoterna x = 1, y = 1 åt höger och y = −1 åt vänster.', [1], [(0, 1, 0, 8), (0, -1, -6, 0)]),
    '2.472': grenar(lambda x: log(x) / x, (0, 8), (-2, 1), 1, .5, 'Grafen till f stiger till maximipunkten (e, 1/e) och närmar sig sedan x-axeln. y-axeln är asymptot.', [0], [(0, 0)], [(exp(1), exp(-1), '(e, 1/e)', -10, -12)], fran=0),
    '2.51': grenar(lambda x: 2 * x - 1 + 1 / (x - 2), (-2, 6), (-8, 12), 1, 4, 'Grafen till f med asymptoterna x = 2 och y = 2x − 1, en maximipunkt på vänster gren och en minimipunkt på höger gren.', [2], [(2, -1)], [(2 - .5 ** .5, 3 - 2 * 2 ** .5, 'max', -34, -6), (2 + .5 ** .5, 3 + 2 * 2 ** .5, 'min', 6, 18)]),
    '2.68': grenar(lambda x: log(x) - x / 2, (0, 8), (-4, 1), 1, 1, 'Grafen till f ligger under x-axeln. Maximipunkten är (2, ln 2 − 1) och y-axeln är asymptot.', [0], [], [(2, log(2) - 1, '(2, ln 2 − 1)', -30, 22)], fran=0),
    '2.99': grenar(lambda x: x + 4 / x, (0, 8), (0, 12), 1, 2, 'Grafen till f med minimipunkten (2, 4). Den närmar sig linjen y = x.', [0], [(1, 0)], [(2, 4, '(2, 4)', -8, -12)], fran=0),
    '2.213': grenar(lambda x: log(x) - x, (0, 6), (-6, 1), 1, 1, 'Grafen till f med maximipunkten (1, −1). y-axeln är asymptot.', [0], [], [(1, -1, '(1, −1)', -8, -12)], fran=0),
    '2.16': grenar(lambda x: x ** 3 - 3 * x, (-3, 3), (-4, 4), 1, 1, 'Grafen till f med maximipunkten (−1, 2) och minimipunkten (1, −2).', [], [], [(-1, 2, '(−1, 2)', -20, -12), (1, -2, '(1, −2)', -20, 22)]),
    # Trianglar före och efter multiplikation med ett komplext tal
    '4.31': talplan(5, former=[('månghörning', [(0, 0), (2, 0), (0, 2)], GRÅ), ('månghörning', [(-2, 0), (0, 2), (-4, 2)], BLÅ)], ytter=5, text=[(1.4, 1.4, 'före', GRÅ), (-2, 2.4, 'efter', BLÅ)],
                    namn='Triangeln med hörnen 0, 2 och 2i och den nya triangeln med hörnen −2, 2i och −4 + 2i'),
    '4.38': talplan(5, former=[('månghörning', [(0, 0), (2, 0), (0, 2)], GRÅ), ('månghörning', [(2, -1), (4, 1), (0, 1)], BLÅ)], ytter=5, text=[(.9, 2.2, 'före', GRÅ), (4, 1.4, 'efter', BLÅ)],
                    namn='Triangeln med hörnen 0, 2 och 2i och den nya triangeln med hörnen 2 − i, 4 + i och i'),
    '4.66': talplan(5, former=[('månghörning', [(1, 0), (3, 0), (1, 2)], GRÅ), ('månghörning', [(1, -1), (3, -3), (3, 1)], BLÅ)], ytter=5, text=[(1.7, 2.2, 'före', GRÅ), (3.6, -2, 'efter', BLÅ)],
                    namn='Triangeln med hörnen 1, 3 och 1 + 2i och den nya triangeln med hörnen 1 − i, 3 − 3i och 3 + i'),
    '4.67': talplan(5, former=[('månghörning', [(1, 1), (3, 1), (2, 3)], GRÅ), ('månghörning', [(-1, 1), (-1, 3), (-3, 2)], BLÅ)], ytter=5, text=[(1, .55, 'A', GRÅ), (3.3, .8, 'B', GRÅ), (2, 3.3, 'C', GRÅ), (-1, .45, 'A′', BLÅ), (-1, 3.3, 'B′', BLÅ), (-3.4, 1.9, 'C′', BLÅ)],
                    namn='Triangeln ABC och den vridna triangeln med hörnen −1 + i, −1 + 3i och −3 + 2i'),
    # Polynomekvationer
    '4.128': talplan(2, [(1, 3 ** .5, '1 + √3i', 'h'), (-1, 3 ** .5, '−1 + √3i', 'v'), (-1, -3 ** .5, '−1 − √3i', 'vn'), (1, -3 ** .5, '1 − √3i', 'hn')], True, ytter=3, namn='De fyra rötterna ligger på cirkeln med radien 2, symmetriskt kring båda axlarna.'),
    '4.446': rotter(2, 3, 0, ['2', '−1 + √3i', '−1 − √3i'], ytter=3, namn='De tre rötterna ligger på cirkeln med radien 2 med 120° mellan sig.'),
    '4.330': ma3.diagram([(ma3.punkter(lambda x: x ** 5 - 2 * x ** 4 - 5 * x ** 3 + 8 * x ** 2 + 4 * x - 6, -2.1, 2.85, 300), RÖD, 'y = P(x)', (-0.9, 5))], (-3, 3), (-12, 8), 1, 4, 'Grafen till P skär x-axeln i fem punkter.', 'x', 'y'),
    '4.331': ma3.diagram([(ma3.punkter(lambda x: x ** 5 - 4 * x ** 3 + x + 1, -2.15, 2.15, 300), RÖD, 'y = P(x)', (0.9, 5))], (-3, 3), (-8, 8), 1, 2, 'Grafen till P skär x-axeln i tre punkter.', 'x', 'y'),
    '4.332': ma3.diagram([(ma3.punkter(lambda x: x ** 4 - 2 * x ** 3 - 7 * x ** 2 + 8 * x + 12, -2.45, 3.45, 300), RÖD, 'y = P(x)', (1.9, 12))], (-3, 4), (-8, 16), 1, 4, 'Grafen till P ligger under x-axeln mellan −2 och −1 och mellan 2 och 3.', 'x', 'y'),
    # Mängder i det komplexa talplanet
    '4.06': talplan(5, [(1, -1, '1 − i', 'hn')], former=[('cirkel', 1, -1, 3)], ytter=5, namn='Cirkel med centrum i 1 − i och radien 3'),
    '4.10': talplan(6, [(2, 1, '2 + i', 'h'), (2 + 8 ** .5, 0, '', 'h'), (2 - 8 ** .5, 0, '', 'h')], former=[('cirkel', 2, 1, 3)], ytter=6, namn='Cirkel med centrum i 2 + i och radien 3. Den skär den reella axeln i två punkter.'),
    '4.18': talplan(6, [(1, -2, '1 − 2i', 'hn'), (1 + 5 ** .5, 0, '', 'h'), (1 - 5 ** .5, 0, '', 'h')], former=[('cirkel', 1, -2, 3)], ytter=6, namn='Cirkel med centrum i 1 − 2i och radien 3. Den skär den reella axeln i två punkter.'),
    '4.21': talplan(5, [(-1, 0, '', 'h'), (2, 0, '', 'h')], former=[('cirkel', -2, 0, 2)], ytter=5, namn='Cirkel med centrum i −2 och radien 2. Talen −1 och 2 är markerade.'),
    '4.92': talplan(5, [(2, 0, '', 'h'), (2, 4, '2 + 4i', 'h')], former=[('streck', (2, 0), (2, 4)), ('linje', (0, 2), (1, 0))], ytter=5, namn='Den vågräta linjen y = 2 går genom mittpunkten på sträckan mellan 2 och 2 + 4i.'),
    '4.100': talplan(4, [(-1, 0, '', 'h'), (1, 0, '', 'h')], former=[('cirkel', -5 / 3, 0, 4 / 3)], ytter=4, namn='Cirkel med centrum i −5/3 och radien 4/3. Talen −1 och 1 är markerade.'),
    '4.151': talplan(5, former=[('linje', (0, 2), (1, 1))], ytter=5, namn='Den räta linjen y = x + 2'),
    '4.152': talplan(5, former=[('linje', (0, -1), (1, 1))], ytter=5, namn='Den räta linjen y = x − 1'),
    '4.153': talplan(5, former=[('linje', (0, 2), (1, 1))], ytter=5, namn='Den räta linjen y = x + 2'),
    '4.154': talplan(4, [(1, 0, '', 'h')], former=[('cirkel', 1, 0, 2)], ytter=4, namn='Cirkel med centrum i 1 och radien 2'),
    '4.155': talplan(6, [(0, -2, '', 'h')], former=[('cirkel', 0, -2, 3)], ytter=6, namn='Cirkel med centrum i −2i och radien 3'),
    '4.164': talplan(4, [(1, 0, '', 'h'), (-3, 0, '', 'h')], former=[('linje', (-1, 0), (0, 1))], ytter=4, namn='Den lodräta linjen genom −1, mitt emellan −3 och 1'),
    '4.220': talplan(6, [(2, 0, '', 'h')], former=[('cirkel', 2, 0, 3)], ytter=6, namn='Cirkel med centrum i 2 och radien 3'),
    '4.272': talplan(5, [(1, 0, '', 'h'), (4, 0, '', 'h')], former=[('cirkel', 0, 0, 2)], ytter=5, namn='Cirkel med centrum i origo och radien 2. Talen 1 och 4 är markerade.'),
    '4.282': talplan(4, former=[('linje', (2, 0), (0, 1))], ytter=4, namn='Den lodräta linjen genom 2 på den reella axeln'),
    '4.283': talplan(6, [(-2, 1, '−2 + i', 'v')], former=[('skiva', -2, 1, 3, False)], ytter=6, namn='Skuggad cirkelskiva med centrum i −2 + i och radien 3. Randen är streckad.'),
    '4.299': talplan(4, [(2, 0, '', 'h'), (0, -2, '', 'h')], former=[('streck', (2, 0), (0, -2)), ('linje', (0, 0), (1, -1))], ytter=4, namn='Linjen y = −x går vinkelrätt genom mitten av sträckan mellan 2 och −2i.'),
    '4.426': talplan(6, [(-2, 0, '', 'h'), (0, 2, '2i', 'h')], former=[('skiva', -2, 0, 3, True)], ytter=6, namn='Skuggad cirkelskiva med centrum i −2 och radien 3. Punkten 2i ligger i området.'),
}

NYA = {
    # 2.128 hade svaret utskrivet i figuren. I 2.232 låg etiketterna över kurvan
    '2.128': grenar(lambda x: 2 * x + 3 + 6 / (x - 1), (-6, 6), (-12, 18), 2, 6, 'Graf till en rationell funktion med en lodrät och en sned asymptot', [1], [(2, 3)]),
    '2.232': grenar(lambda x: 2 * x + 1 + 3 / (x - 1), (-5, 5), (-10, 12), 1, 2, 'Funktionsgraf med en lodrät och en sned asymptot', [1], [(2, 1)]),
    # 4.31 och 4.38 visade den nya triangeln
    '4.31': talplan(5, former=[('månghörning', [(0, 0), (2, 0), (0, 2)], BLÅ)], ytter=5, namn='Triangel i det komplexa talplanet med hörnen 0, 2 och 2i'),
    '4.38': talplan(5, former=[('månghörning', [(0, 0), (2, 0), (0, 2)], BLÅ)], ytter=5, namn='Triangel i det komplexa talplanet med hörnen 0, 2 och 2i'),
    # 4.06 visade svaret. 4.289 var samma cirkel som i 4.97. 4.124 och 4.302 saknade skala
    '4.06': talplan(5, ytter=5, namn='Tomt komplext talplan'),
    '4.289': talplan(5, [(-1, -2, '', 'h')], former=[('cirkel', -1, -2, 2)], ytter=5, namn='Cirkel i det komplexa talplanet. Medelpunkten −1 − 2i är markerad och cirkeln går genom 1 − 2i.'),
    '4.124': talplan(5, former=[('cirkel', 0, 0, 10 ** .5), ('stråle', (1, 0), (1, 1))], ytter=5, text=[(-3.2, 3, '|z| = √10', BLÅ), (3.2, 4.3, 'arg(z − 1) = π/4', RÖD)], namn='Cirkeln med absolutbeloppet roten ur 10 och en stråle som börjar i 1 och går snett uppåt åt höger med lutningen 1'),
    '4.302': talplan(4, former=[('cirkel', 1, 0, 2), ('linje', (0, -1), (1, 1))], ytter=4, namn='Cirkel med centrum i 1 och radien 2 och linjen genom 1 och −i'),
    # Figuren visade lösningarna. Nu är det ett tomt talplan att markera i
    '4.19': talplan(2, cirkel='streckad', namn='Tomt komplext talplan med en streckad cirkel med radien 2'),
    '4.32': talplan(2, namn='Tomt komplext talplan'),
    '4.52': talplan(2, namn='Tomt komplext talplan'),
    # Y-axeln: 3.153 var avklippt före skärningen och kurvorna saknade namn och skala
    '3.151': yaxel(lambda y: y ** 0.5, 3, (0, 3), (0, 4), 1, 1, 'y = x²', (1.75, 1.6)),
    '3.152': yaxel(lambda y: y ** (1 / 3), 2, (0, 2), (0, 3), 0.5, 1, 'y = x³', (1.35, 1)),
    '3.153': yaxel(lambda y: y * y, 2, (0, 5), (0, 3), 1, 1, 'y = √x', (2.7, 1.25)),
    '3.154': yaxel(lambda y: 2 * y, 1.5, (0, 4), (0, 2), 1, 0.5, 'y = x/2', (2.3, 0.75)),
    '3.155': yaxel(lambda y: y ** 0.25, 2, (0, 2), (0, 3), 0.5, 1, 'y = x⁴', (1.4, 1)),
    # Andra rotationsaxlar: skuggning, skala och namn på linjerna
    '3.59': ma3.diagram([(ma3.punkter(lambda x: 2 + 0.2 * x * x, 0, 4), BLÅ, 'ytterkant', (2.3, 3.6)), (ma3.punkter(lambda x: 1.5 + 0.15 * x * x, 0, 4), RÖD, 'innerkant', (2.9, 2))],
                        (0, 5), (0, 6), 1, 1, 'Vasens ytterkant och innerkant för 0 ≤ x ≤ 4. Materialet är området mellan dem.', 'x', 'y',
                        fyll=ma3.punkter(lambda x: 2 + 0.2 * x * x, 0, 4) + ma3.punkter(lambda x: 1.5 + 0.15 * x * x, 0, 4)[::-1]),
    '3.101': ma3.diagram([(ma3.punkter(lambda x: x ** 0.5, 0, 4, 200), BLÅ, 'y = √x', (1.4, 1.55)), ([(0, 0), (4, 2)], RÖD, 'y = x/2', (2.9, 0.95)), ([(0, -1), (5, -1)], GRÅ, 'rotationsaxel y = −1', (3.4, -0.85))],
                         (0, 5), (-2, 3), 1, 1, 'Området mellan y = √x och y = x/2 för 0 ≤ x ≤ 4. Rotationsaxeln är linjen y = −1.', 'x', 'y', fyll=ma3.punkter(lambda x: x ** 0.5, 0, 4, 200)),
    '3.108': ma3.diagram([(ma3.punkter(lambda x: x * x, -2.3, 2.3), RÖD, 'y = x²', (1.95, 2.2)), ([(-3, 4), (3, 4)], BLÅ, 'y = 4', (-2.65, 3.45)), ([(-3, 5), (3, 5)], GRÅ, 'rotationsaxel y = 5', (1.1, 5.15))],
                         (-3, 3), (0, 6), 1, 1, 'Området mellan parabeln y = x² och linjen y = 4. Rotationsaxeln är linjen y = 5.', 'x', 'y', fyll=ma3.punkter(lambda x: x * x, -2, 2)),
    '3.113': ma3.diagram([(ma3.punkter(lambda x: x * x, 0, 3), BLÅ, 'y = x²', (2.2, 6.4)), ([(3, 0), (3, 9)], BLÅ, '', (0, 0))], (0, 4), (0, 10), 1, 2,
                         'Området under y = x² från x = 0 till x = 3.', 'x', 'y', fyll=ma3.punkter(lambda x: x * x, 0, 3) + [(3, 0)]),
    # Rotationskropparna: etiketterna låg på kurvorna. Nya tal i 3.180, 3.219, 3.228, 3.431, 3.434, 3.435, 3.436 och 3.440 (dubbletter)
    '3.28': rotation(lambda x: x, None, 0, 2, 0.5, 1, ('y = x',)),
    '3.429': rotation(lambda x: x, None, 0, 1, 0.5, 0.5, ('y = x',)),
    '3.46': rotation(lambda x: 1 + x ** 0.5, lambda x: 0.5 + x / 4, 0, 4, 1, 1, ('ytterkant',), ('innerkant', 2.2, 0.35)),
    '3.430': rotation(lambda x: 2 * x, None, 0, 1, 0.5, 1, ('y = 2x',)),
    '3.249': rotation(lambda x: exp(-x * x), None, 0, 1.5, 0.5, 0.5, ('y = e⁻ˣ²', 1.2, 0.62)),
    '3.431': rotation(lambda x: x / 3, None, 0, 3, 1, 0.5, ('y = x/3',)),
    '3.432': rotation(lambda x: 3 * x, None, 0, 1, 0.5, 1, ('y = 3x',)),
    '3.433': rotation(lambda x: 2 * x, None, 0, 2, 0.5, 1, ('y = 2x',)),
    '3.250': rotation(lambda x: log(x + 1), None, 0, 3, 1, 0.5, ('y = ln(x + 1)',)),
    '3.111': rotation(lambda x: x ** 0.5, None, 0, 4, 1, 1, ('y = √x',)),
    '3.434': rotation(lambda x: 3, lambda x: x, 0, 2, 0.5, 1, ('y = 3', 1, 3.35), ('y = x', 1.4, 0.55)),
    '3.435': rotation(lambda x: x ** 0.5, None, 1, 3, 1, 0.5, ('y = √x',)),
    '3.251': rotation(sin, lambda x: 0.3, 0.3047, pi - 0.3047, 1, 0.5, ('y = sin x', pi / 2, 1.08), ('y = 0,3', pi / 2, 0.08)),
    '3.436': rotation(lambda x: x * x + 1, None, 0, 1, 0.5, 1, ('y = x² + 1',)),
    '3.124': rotation(lambda x: 2 * x, lambda x: x, 0, 2, 0.5, 1, ('y = 2x',), ('y = x', 1.4, 0.45)),
    '3.437': rotation(lambda x: 3, lambda x: 1, 0, 5, 1, 1, ('y = 3', 2.5, 3.35), ('y = 1', 2.5, 0.35)),
    '3.438': rotation(sin, None, 0, pi, 1, 0.5, ('y = sin x', pi / 2, 1.08), pisteg=F(1, 2)),
    '3.252': rotation(lambda x: (1 + x * x) ** 0.5 - 1, None, 0, 2, 0.5, 0.5, ('y = √(1 + x²) − 1', 0.8, 0.9)),
    '3.180': rotation(lambda x: 2 * x ** 0.5, None, 0, 3, 1, 1, ('y = 2√x',)),
    '3.181': rotation(lambda x: 2, lambda x: x * x, 0, 2 ** 0.5, 0.5, 1, ('y = 2', 0.7, 2.25), ('y = x²', 1.1, 0.3)),
    '3.186': rotation(lambda x: 3 - x, None, 0, 3, 1, 1, ('y = 3 − x',)),
    '3.440': rotation(lambda x: 2 * x, lambda x: x * x, 0, 2, 0.5, 1, ('y = 2x',), ('y = x²', 1.4, 0.5)),
    '3.194': rotation(lambda x: x * x, None, 0, 1, 0.5, 0.5, ('y = x²',)),
    '3.197': rotation(lambda x: x, lambda x: x * x, 0, 1, 0.5, 0.5, ('y = x',), ('y = x²', 0.72, 0.12)),
    '3.203': rotation(lambda x: 2 - x, None, 0, 2, 0.5, 1, ('y = 2 − x',)),
    '3.253': rotation(lambda x: exp(-x), lambda x: x / 5, 0, 1.32672, 0.5, 0.5, ('y = e⁻ˣ',), ('y = 0,2x', 1.5, 0.38)),
    '3.207': rotation(lambda x: x * x, None, 0, 2, 0.5, 1, ('y = x²',)),
    '3.215': rotation(lambda x: x ** 0.5, lambda x: x / 2, 0, 4, 1, 1, ('y = √x',), ('y = x/2', 2.7, 0.45)),
    '3.219': rotation(lambda x: 4 - 2 * x, None, 0, 2, 0.5, 1, ('y = 4 − 2x',)),
    '3.220': rotation(lambda x: x, lambda x: x * x / 4, 0, 4, 1, 1, ('y = x',), ('y = x²/4', 2.8, 0.5)),
    '3.228': rotation(lambda x: x / 2 + 1, None, 0, 2, 0.5, 1, ('y = x/2 + 1',)),
    '3.511': rotation(lambda x: 1, None, 0, 3, 1, 1, ('y = 1', 1.5, 1.15)),
    '3.512': rotation(lambda x: 2, None, 0, 5, 1, 1, ('y = 2', 2.5, 2.25)),
    '3.513': rotation(lambda x: x, None, 0, 3, 1, 1, ('y = x',)),
    '3.514': rotation(lambda x: x ** 0.5, None, 0, 2, 0.5, 0.5, ('y = √x',)),
    '3.515': rotation(lambda x: 1 / x, None, 1, 2, 0.5, 0.5, ('y = 1/x',)),
    '3.516': rotation(lambda x: x / 2, None, 0, 6, 1, 1, ('y = x/2',)),
    '3.517': rotation(lambda x: (2 * x) ** 0.5, None, 0, 3, 1, 1, ('y = √(2x)',)),
    # 2.22 och 2.138 var samma uppgift
    '2.138': ma3.diagram([([(-3 ** 0.5, 0), (-3 ** 0.5, 6), (3 ** 0.5, 6), (3 ** 0.5, 0)], BLÅ, '(x, 9 − x²)', (2.75, 6.1)),
                          (ma3.punkter(lambda x: 9 - x * x, -3, 3), RÖD, 'y = 9 − x²', (1.7, 8.4))], (-4, 4), (0, 10), 1, 2,
                         'Rektangel under parabeln y = 9 − x² med basen på x-axeln och symmetrisk kring y-axeln.', 'x', 'y',
                         fyll=[(-3 ** 0.5, 0), (-3 ** 0.5, 6), (3 ** 0.5, 6), (3 ** 0.5, 0)]),
    '1.153': pigraf(lambda x: 2 * sin(x - pi / 3) + 1, 3, F(1, 3), (-1, 3), 'Sinuskurva med medellinjen y = 1 som passerar medellinjen uppåt vid x = π/3.', 'y = f(x)', medellinje=1),
    # A låg 0,3 till vänster om y-axeln
    '2.44': ma3.diagram([(ma3.punkter(lambda x: x * x, -2.4, 2.4), RÖD, 'y = x²', (-1.1, 5.2))], (-3, 3), (0, 6), 1, 1,
                        'Parabeln y = x² och punkten A = (0, 3) på y-axeln.', 'x', 'y', extra=[(0, 3, 'A', 9, 4)]),
    '3.49': ma3.diagram([(ma3.punkter(lambda x: x ** 0.5, 0, 1.2, 240), RÖD, 'y = √x', (0.3, 0.68)), (ma3.punkter(lambda x: x, 0, 1.2), BLÅ, 'y = x', (0.62, 0.45))],
                        (0, 1.25), (0, 1.25), 0.25, 0.25, 'Kurvorna y = √x och y = x möts i origo och i (1, 1). Området mellan dem är skuggat.', 'x', 'y',
                        fyll=ma3.punkter(lambda x: x ** 0.5, 0, 1, 240) + [(1, 1), (0, 0)]),
}
# Beskrivningar till figurer som saknade dem
ARIA = {
    '1.11': 'Höjden i meter under ett varv på 12 s. Den är 8 m i början, som högst 14 m efter 3 s och som lägst 2 m efter 9 s.',
    '1.53': 'Cosinuskurva för 0 ≤ x ≤ 4π med största värdet 5 och minsta värdet −1.',
    '1.117': 'Enhetscirkel med punkten P i andra kvadranten.',
    '1.125': 'Enhetscirkel med vinkeln 140° markerad.',
    '1.127': 'Vattennivåerna enligt modell A och modell B under 12 timmar.',
    '2.41': 'Grafen till f′. Den skär x-axeln vid x = −2 och x = 2 och ligger under axeln mellan dem.',
    '2.66': 'Plattformen P 4 km från kustpunkten A, punkten L på avståndet x från A och stationen B 10 km från A.',
    '2.77': 'Grafen till f′: en parabel som skär x-axeln vid x = −1 och x = 3.',
    '2.121': 'Papper på 30 cm × 20 cm med en kvadrat med sidan x markerad i varje hörn.',
    '3.10': 'Flödet i liter per minut: från 0 till 12 på 2 minuter, konstant till 6 minuter och sedan ner till 4 vid 10 minuter.',
    '3.21': 'Området mellan linjerna y = 2 och y = x för 0 ≤ x ≤ 2.',
    '3.80': 'Triangeln mellan linjen y = 2 − x och koordinataxlarna.',
    '3.139': 'Hastigheten v(t) för 0 ≤ t ≤ 4. Den är noll vid t = 1 och t = 3.',
    '4.29': 'Talen z₁ = −2 + 3i och z₂ = 3 − i i det komplexa talplanet.',
}
TEXT = {uid: [('role="img">', f'role="img" aria-label="{a}">')] for uid, a in ARIA.items()}
# Skissuppgifter som var dubbletter av 1.179 och 1.181
TEXT |= {
    '1.221': [(r'\(y=2\sin x\)', r'\(y=-2\cos x\)'), ('skissa y = 2 sin x', 'skissa y = −2 cos x')],
    '1.223': [(r'\(y=\sin(2x)\)', r'\(y=2\sin(2x)\)'), ('skissa y = sin 2x', 'skissa y = 2 sin 2x')],
    '1.296': [(r'\(y=\sin(2x)\)', r'\(y=\cos(2x)\)'), ('skissa y = sin 2x', 'skissa y = cos 2x')],
    # Samma uppgift som 3.67
    '3.222': [(r'\int_0^2(ax+1)dx=10.', r'\int_0^3(ax+1)\,dx=12.')],
    '4.627': [(r'e^{- 0{,}3 x} \sin{\left(x \right)}', r'e^{-0{,}3x}\sin x')],
    # Samma uppgift som 4.86
    '4.416': [(r'Bestäm alla z=a+bi som uppfyller \(z+\bar z=6\)', r'Bestäm alla \(z=a+bi\) som uppfyller \(z-\bar z=8i\)')],
    # Samma uppgift som 4.37
    '4.239': [(r'\frac{3+5i}{1+i}', r'\frac{7+i}{1+i}')],
    # Hade samma deluppgifter som 2.40, 2.113, 2.120 och 2.148
    '2.70': [(r'\ln(x^2+1)', r'\ln(x^3+1)'), (r'\ln(5-2x)', r'\ln(4-3x)'), ('e^{x^2}', 'e^{x^3}')],
    '2.147': [(r'\ln(x-3)', r'\ln(x+4)'), (r'\ln(x^2-4)', r'\ln(x^2-9)')],
    # Största värdet nås två gånger på 0 ≤ t ≤ 12
    '1.340': [('under 12 sekunder', 'under 9 sekunder'), (r'\le t\le12.', r'\le t\le9.')],
    # Lådan 30 cm × 20 cm fanns på fyra kort (2.121 har den kvar)
    '2.131': [('30 cm × 20 cm', '40 cm × 25 cm')],
    '2.457': [('30 cm × 20 cm', '24 cm × 15 cm'), ('med sidan x klipps', r'med sidan \(x\) klipps'), ('Bestäm x som', r'Bestäm det \(x\) som')],
    '2.205': [('30 cm × 20 cm', '16 cm × 10 cm')],
    # Samma uppgifter som 2.45, 2.22, 2.173, 2.97, 2.12 och 2.555
    '2.251': [('1,0 liter', '0,33 liter')],
    '2.138': [(r'\(y=12-x^2\)', r'\(y=9-x^2\)')],
    '2.139': [('omkretsen 40 cm', 'omkretsen 60 cm')],
    '2.242': [('12te^{-0{,}5t}', '12te^{-0{,}25t}')],
    '2.260': [(r'\(y=12-x^2\)', r'\(y=27-x^2\)')],
    '2.498': [(r'\(y=12-x^2\)', r'\(y=27-x^2\)')],
    '2.529': [('omkretsen 20 cm', 'omkretsen 36 cm')],
    # v(t)=t²−4t+3 för 0≤t≤4 fanns på fyra kort (3.139 har den kvar), 3.123 var nästan 3.55 och 3.84 var 3.69
    '3.89': [(r'v(t)=t^2-4t+3,\qquad0\le t\le4', r'v(t)=t^2-6t+8,\qquad0\le t\le5'), ('<p>Bestäm både förflyttningen', '<p>Hastigheten mäts i m/s. Bestäm både förflyttningen')],
    '3.184': [('v(t)=t^2-4t+3', 'v(t)=3t^2-18t+15'), (r'0\le t\le4', r'0\le t\le6')],
    '3.426': [('v(t)=t^2-4t+3', 'v(t)=3t^2-8t+2'), ('från t=0 till t=4', r'från \(t=0\) till \(t=4\)')],
    '3.123': [(r'v(t)=3t^2-12t+9,\qquad0\le t\le4', r'v(t)=6t^2-18t+12,\qquad0\le t\le3')],
    '3.84': [('en molnfri tolvtimmarsdag', 'en molnfri dag med tio soltimmar'), (r'600\sin\left(\frac{\pi t}{12}\right),\qquad 0\le t\le12', r'900\sin\left(\frac{\pi t}{10}\right),\qquad 0\le t\le10')],
    '3.428': [('0≤t≤8', r'\(0\le t\le8\)')],
    '3.471': [('producera x enheter', r'producera \(x\) enheter')],
    '3.472': [('där x mäts', r'där \(x\) mäts')],
    # Rotationsvolymer: y=x, y=2x, y=√x och y=x² med samma gränser fanns på två till fem kort var
    '3.74': [(r'\(y=x\) från', r'\(y=2x\) från')],
    '3.78': [(r'\(y=4\), för \(-2\le x\le2\), roteras kring linjen \(y=4\)', r'\(y=1\), för \(-1\le x\le1\), roteras kring linjen \(y=1\)')],
    '3.116': [(r'\(0\le x\le4\)', r'\(0\le x\le5\)')],
    '3.156': [(r'\(y=x\)<br>för \(0\le x\le2\)', r'\(y=x+2\)<br>för \(0\le x\le1\)'), (r'\(y=2x\)', r'\(y=3x^2\)'),
              (r'\(y=\sqrt{x}\)<br>för \(0\le x\le4\)', r'\(y=\sqrt{x+1}\)<br>för \(0\le x\le3\)')],
    '3.180': [(r'\(y=\sqrt{x}\) mellan \(x=0\) och \(x=4\)', r'\(y=2\sqrt{x}\) mellan \(x=0\) och \(x=3\)')],
    '3.219': [(r'\(y=2-x\)', r'\(y=4-2x\)')],
    '3.228': [(r'\(y=3x\) för \(0\le x\le1\)', r'\(y=\frac x2+1\) för \(0\le x\le2\)')],
    '3.431': [(r'\(y=x\) mellan x=0 och x=2', r'\(y=\frac x3\) mellan \(x=0\) och \(x=3\)')],
    '3.434': [(r'\(y=2\) och \(y=x\) för 0≤x≤2', r'\(y=3\) och \(y=x\) för \(0\le x\le2\)')],
    '3.435': [('0≤x≤4', r'\(1\le x\le3\)')],
    '3.436': [(r'\(y=x^2\) för 0≤x≤1', r'\(y=x^2+1\) för \(0\le x\le1\)')],
    '3.440': [(r'\(y=x\) och \(y=x^2\) för 0≤x≤1', r'\(y=2x\) och \(y=x^2\) för \(0\le x\le2\)')],
    # Matematik som stod som vanlig text
    '3.429': [('mellan x=0 och x=1', r'mellan \(x=0\) och \(x=1\)')],
    '3.430': [('mellan x=0 och x=1', r'mellan \(x=0\) och \(x=1\)')],
    '3.432': [('mellan x=0 och x=1', r'mellan \(x=0\) och \(x=1\)')],
    '3.433': [('mellan x=0 och x=2', r'mellan \(x=0\) och \(x=2\)')],
    '3.437': [('0≤x≤5', r'\(0\le x\le5\)')],
    '3.438': [('0≤x≤π', r'\(0\le x\le\pi\)')],
    '3.439': [('0≤x≤1', r'\(0\le x\le1\)'), ('volymen 12π. Bestäm k>0.', r'volymen \(12\pi\). Bestäm konstanten \(k\gt0\).')],
    '3.442': [('0≤x≤4', r'\(0\le x\le4\)'), ('Bestäm a>0 om volymen är 32π.', r'Bestäm konstanten \(a\gt0\) om volymen är \(32\pi\).')],
    '3.443': [('funktioner f och g uppfyller f(x)>g(x) på [a,b]', r'funktioner \(f\) och \(g\) uppfyller \(f(x)\gt g(x)\) för \(a\le x\le b\)'), (r'\int_a^b(f^2-g^2)dx', r'\int_a^b\left(f(x)^2-g(x)^2\right)dx')],
    # Täthetsfunktionerna kx och kx(2−x) för 0≤x≤2 och 2x för 0≤x≤1 fanns på tre till fem kort var
    '3.30': [(r'P(1\le X\le3)', r'P(X\le1)')],
    '3.93': [(r'f(x)=kx(2-x),\qquad 0\le x\le2', r'f(x)=kx(3-x),\qquad 0\le x\le3'), (r'P(0,5\le X\le1,5)', r'P(1\le X\le2)')],
    '3.99': [(r'0\le x\le2', r'0\le x\le5'), ('P(X&gt;1)', r'P(X\gt3)')],
    '3.102': [(r'f(x)=k x(2-x),\qquad 0\le x\le2', r'f(x)=kx^2(3-x),\qquad 0\le x\le3'), ('P(X&gt;1,5)', r'P(X\gt2)')],
    '3.129': [(r'\frac18', r'\frac14')],
    '3.131': [('f(x)=2x', 'f(x)=3x^2')],
    '3.158': [(r'0\le x\le2', r'0\le x\le6'), (r'P(1\le X\le2)', r'P(1\le X\le3)')],
    '3.406': [(r'0\le x\le2', r'0\le x\le4')],
    '3.454': [('En normalfördelning har μ=100 och σ=15. Ungefär hur många procent ligger mellan μ−σ och μ+σ?', r'En normalfördelning har medelvärdet \(\mu=100\) och standardavvikelsen \(\sigma=15\). Cirka hur många procent av värdena ligger mellan 70 och 130?')],
    '3.456': [(r'\(f(x)=c(1-x^2)\) för −1≤x≤1. Bestäm c.', r'Funktionen \(f(x)=c\left(1-x^2\right)\) för \(-1\le x\le1\), och \(f(x)=0\) annars, ska vara en täthetsfunktion. Bestäm \(c\).')],
    '3.453': [('X har tätheten', r'En slumpvariabel \(X\) har täthetsfunktionen'), ('på [0,1]. Bestäm medianen m numeriskt.', r'för \(0\le x\le1\). Bestäm medianen \(m\).')],
    '3.110': [('<p>X har', r'<p>En slumpvariabel \(X\) har')],
    '3.118': [('<p>X är', r'<p>En slumpvariabel \(X\) är')],
    # Komplexa tal: 1+i, −1+i, z⁴=16, z³=8 och z³=−8i fanns på fyra till nio kort var
    '4.48': [(r'\(1+i\)', r'\(3+3i\)'), (r'\(-1+i\)', r'\(-4+4i\)'), (r'\(-\sqrt3-i\)', r'\(-2\sqrt3-2i\)'), (r'\(2i\)', r'\(5i\)')],
    '4.75': [(r'\(z^3=8\)', r'\(z^3=27\)')],
    '4.81': [(r'\(z^4=16\)', r'\(z^4=81\)')],
    '4.82': [(r'z^6=64', r'z^8=256'), (r'har sex komplexa', r'har åtta komplexa'), (r'alla sex', r'alla åtta')],
    '4.85': [(r'\(z=-\sqrt3+i\)', r'\(z=2-2\sqrt3\,i\)')],
    '4.87': [(r'\(1+i\)', r'\(1-i\)'), (r'\(-1+i\)', r'\(-2+2\sqrt3\,i\)'), (r'\(-\sqrt3-i\)', r'\(3\sqrt3-3i\)'), (r'\(2i\)', r'\(-6\)')],
    '4.111': [(r'\(z^3=8\)', r'\(z^3=125\)'), (r'\(z^4=16\)', r'\(z^4=10\,000\)')],
    '4.114': [(r'\(1+i\)', r'\(5+5i\)'), (r'\(-\sqrt3+i\)', r'\(-3\sqrt3+3i\)'), (r'\(-2i\)', r'\(-7i\)')],
    '4.162': [(r'\(z=-1+i\sqrt3\)', r'\(z=4-4i\)')],
    '4.163': [(r'\(z^4=16\)', r'\(z^4=256\)')],
    '4.197': [(r'\(1+i\)', r'\(4+4i\)'), (r'\(-1+i\)', r'\(-5+5i\)')],
    '4.199': [(r'\(4(\cos\frac\pi3+i\sin\frac\pi3)\)', r'\(8(\cos\frac\pi6+i\sin\frac\pi6)\)'), (r'\(3(\cos\frac{3\pi}2+i\sin\frac{3\pi}2)\)', r'\(5(\cos\frac\pi2+i\sin\frac\pi2)\)')],
    '4.212': [(r'\(z^3=8\)', r'\(z^3=64\)')],
    '4.213': [(r'\(z^3=-8i\)', r'\(z^3=-64i\)')],
    '4.214': [(r'\(z^4=16\)', r'\(z^4=1\)')],
    '4.217': [(r'\(z^6=64\)', r'\(z^6=1\)')],
    '4.248': [(r'\(z=-1+i\)', r'\(z=-6+6i\)')],
    '4.249': [(r'\(z=-1-i\)', r'\(z=-4-4i\)')],
    '4.250': [(r'\(z=0+3i\)', r'\(z=8i\)')],
    '4.251': [(r'\(z=3+0i\)', r'\(z=3\)')],
    '4.259': [(r'\(z^3=8\)', r'\(z^3=216\)')],
    '4.260': [(r'\(z^4=16\)', r'\(z^5=243\)')],
    '4.262': [(r'\(z^4=-16\)', r'\(z^4=-81\)')],
    '4.275': [(r'\(z=-2i\)', r'\(z=-9i\)')],
    '4.278': [(r'\(8i\)', r'\(27i\)')],
    '4.285': [(r'\(z^4=16\)', r'\(z^4=81\)')],
    '4.288': [(r'\(1+i\)', r'\(3-3i\)'), (r'\(-\sqrt3+i\)', r'\(-4\sqrt3+4i\)'), (r'\(3i\)', r'\(-5\)')],
    '4.291': [(r'\[z^3=-8i.\]', r'\[z^3=-125i.\]')],
    '4.297': [(r'\(-16\)', r'\(-256\)')],
    '4.301': [(r'\(2+2i\)', r'\(1-i\)'), (r'\(-3i\)', r'\(6i\)'), (r'\(-1-\sqrt3i\)', r'\(-3-3\sqrt3\,i\)'), (r'\(4\)', r'\(-7\)')],
    '4.303': [(r'\(z^3=8\)', r'\(z^3=1\)')],
    '4.311': [(r'\(z^2=-9\)', r'\(z^2=-25\)')],
    '4.432': [(r'\(z^4=16\)', r'\(z^4=625\)')],
    '4.433': [(r'\(z^3=-8i\)', r'\(z^3=-27i\)')],
    '4.452': [(r'\(z=-3+3\sqrt3 i\)', r'\(z=5\sqrt3-5i\)')],
    # Polynomdivision: x³−8, 2x³+3x²−8x−12, x²+5x+6 och x³−2x²−5x+6 fanns på två till fyra kort var
    '4.16': [('x^3-2x^2-5x+6', 'x^3+2x^2-11x-12'), (r'\(x-1\)', r'\(x-3\)')],
    '4.84': [('2x^3+3x^2-8x-12', '3x^3-4x^2-17x+6')],
    '4.95': [(r'\frac{2x^3+3x^2-8x-12}{x+2}', r'\frac{4x^3-3x^2-13x+6}{x-2}')],
    '4.142': [('(x^2+5x+6)/(x+2)', '(x^2+7x+12)/(x+3)'), ('(x^3-8)/(x-2)', '(x^3+4x^2-7x-10)/(x-2)')],
    '4.165': [(r'\frac{x^2+5x+6}{x+2}', r'\frac{x^2+3x-10}{x+5}')],
    '4.174': [(r'\frac{x^3-7x+6}{x-1}', r'\frac{x^3-13x+12}{x-3}'), ('Utför divisionerna.', 'Utför divisionerna och ange kvot och rest.')],
    '4.183': [(r'\frac{2x^4-3x^3-11x^2+12x+9}{x^2-3}', r'\frac{3x^4+2x^3-5x^2+x-7}{x^2+1}')],
    '4.265': [('(2x^3+x^2-8x-4)/(x+2)', '(2x^3-7x^2-5x+4)/(x-4)')],
    '4.293': [('P(x)=x^3-4x^2+x+6', 'P(x)=x^3-3x^2-10x+24')],
    # Cirklarna |z−2|=3, |z−(2+i)|=3 och |z−(2−i)|=3 och tre andra villkor fanns på två till tre kort var
    '4.18': [('|z-(2+i)|=3', '|z-(1-2i)|=3')],
    '4.271': [('|z-(2-i)|=3', '|z+3-2i|=4')],
    '4.272': [('|z-2|=2|z+1|', '|z-4|=2|z-1|')],
    '4.306': [('Komplexa talet', 'Det komplexa talet'), ('|z|=2', '|z|=4'), ('|z+3|', '|z-3i|')],
    '4.423': [('|z-2|=3', '|z+4|=2')],
    '4.426': [(r'Beskriv området \(|z-1|≤2\) och avgör om punkten 2+2i tillhör', r'Beskriv området \(|z+2|\le3\) och avgör om punkten \(2i\) tillhör')],
    '4.427': [('|z|=5', '|z|=13'), (r'\operatorname{Re}z=3', r'\operatorname{Re}z=5')],
    '4.428': [('som har lika långt till 2 och 2i är', r'som ligger lika långt från \(4\) som från \(2i\) är')],
    # De sista områdena i Ma4: samma tal eller samma identitet på flera kort
    '1.42': [(r'\frac{1-\cos 2x}{\sin 2x}=\tan x', r'\frac{\cos2x}{\cos x-\sin x}=\cos x+\sin x')],
    '1.87': [(r'\frac{1-\cos 2x}{\sin 2x}=\tan x', r'\frac{2\tan x}{1+\tan^2x}=\sin2x')],
    '1.510': [(r'\(\frac{1-\cos2x}{\sin2x}=\tan x\) där båda leden är definierade', r'\((\sin x+\cos x)^2=1+\sin2x\)')],
    '1.251': [(r'\frac{1-\sin^2x}{\cos x}', r'\frac{1-\cos^2x}{\sin x}'), (r'förenklas till \(\cos x\)', r'förenklas till \(\sin x\)')],
    '1.256': [('gäller där båda leden är definierade:', r'gäller för alla \(x\) och \(y\):'), (r'\frac{\sin(x+y)+\sin(x-y)}{2}=\sin x\cos y', r'\frac{\sin(x+y)-\sin(x-y)}{2}=\cos x\sin y')],
    '1.257': [('gäller där båda leden är definierade:', r'gäller för alla \(x\) och \(y\):')],
    '1.516': [(r'x\le3180^\circ', r'x\le540^\circ')],
    '4.143': [('x^2-4x+13=0', 'x^2-8x+25=0')],
    '4.511': [('z^2+4z+13=0', 'z^2+10z+29=0')],
    '4.144': [('z^2-6z+13=0', 'z^2-2z+17=0')],
    '1.450': [('1{,}4', '2{,}3')],
    '1.459': [(r'\(7\pi/10\) rad', r'\(\frac{7\pi}{15}\) radianer')],
    '1.27': [(r'\(30^\circ\)', r'\(40^\circ\)'), (r'\(135^\circ\)', r'\(108^\circ\)')],
    '1.114': [(r'\(330^\circ\)', r'\(260^\circ\)'), (r'\(\frac{11\pi}{6}\)', r'\(\frac{4\pi}{9}\)')],
    '1.171': [(r'\frac{7\pi}{6}', r'\frac{4\pi}{5}')],
    '1.599': [('Ungefär hur många', 'Hur många')],
    '4.57': [('i^{2026}', 'i^{1002}')],
    '4.185': [('i^{17}', 'i^{53}'), ('i^{48}', 'i^{64}')],
    '4.134': [('2i^3-5i', '5i^3+2i')],
    '4.273': [('i^{23}', 'i^{-1}'), ('i^{40}', 'i^{-4}'), ('i^{57}', 'i^{-7}'), ('i^{102}', 'i^{-10}')],
    '4.295': [('i^{27}', r'i^5\cdot i^6'), ('i^{42}', r'\left(i^3\right)^6'), ('i^{103}', r'\frac{i^{30}}{i^7}'), ('i^{200}', '(-i)^4')],
    # Trigonometriska kurvor: samma tal på två kort
    '1.278': [(r'\sin x=a', r'3\cos x=a')],
    '1.94': [('B\\sin2x=5', 'B\\sin3x=5')],
    '1.608': [(r'y=\sin(2x)', r'y=\sin(5x)')],
    '2.611': [('höjden 10 m', 'höjden 12 m')],
    '2.578': [(r'\left(\frac\pi8,\ 2\right)', r'\left(\frac\pi8,\ 3\right)')],
    # Eulers formel och areor: samma tal på två kort
    '4.140': [(r'e^{i\pi/3}', r'e^{i3\pi/4}')],
    '4.514': [(r'<strong>a)</strong> \(e^{i\pi/3}+e^{-i\pi/3}\) &nbsp; <strong>b)</strong> ', r'a) \(e^{i\pi/3}+e^{-i\pi/3}\)<br><span aria-hidden="true" style="display:block;height:7px"></span>b) ')],
    '3.193': [('y=x+2', 'y=2x+8')],
    '3.177': [(r'\(10/3\)', r'\(\frac{10}{3}\)')],
    '4.419': [('Punkten z=−3+2i ligger', r'Punkten \(z=-3+2i\) ligger')],
    '4.420': [('när z=2−i speglas', r'när \(z=2-i\) speglas')],
    '4.421': [('Multiplicera z=1+2i med i och', r'Multiplicera \(z=1+2i\) med \(i\) och')],
    '4.422': [('mellan z1=1+i och z2=4+5i', r'mellan \(z_1=1+i\) och \(z_2=4+5i\)')],
    # De Moivre: (1 + i)⁸ stod på fyra kort, (1 + √3i)⁶ och (√3 + i)⁶ på tre
    '4.102': [('(1+i)^8', '(-1+i)^4')],
    '4.116': [(r'\sin(\pi/6)\right)]^3', r'\sin(\pi/6)\right)]^5')],
    '4.125': [(r'(1+i\sqrt3)^6', r'(1+i\sqrt3)^5')],
    '4.210': [('(1+i)^8', '(1+i)^5')],
    '4.263': [('(1+i)^8', '(1+i)^7')],
    '4.264': [(r'(\sqrt3+i)^6', r'(\sqrt3+i)^5')],
    '4.610': [(r'(\sqrt3+i)^6', r'(\sqrt3-i)^3')],
    # Faktorsatsen: x³ − 2x² − 5x + 6 stod på fyra kort och x³ + 2x² − 5x − 6 på fyra. På 4.101 var alla svar ja
    '4.58': [('x^3+2x^2-5x-6', 'x^3-x^2-10x-8')],
    '4.93': [('p(z)=z^3+az^2+bz-6', 'p(z)=z^3+az^2+bz+12')],
    '4.101': [('x^3-4x^2+x+6', 'x^3-4x^2+2x+6'), ('x^3+2x^2-5x-6', 'x^3+3x^2-x-3'), ('2x^3-3x^2-8x+12', '2x^3-3x^2-8x+10')],
    '4.121': [('x^3-2x^2-5x+6', 'x^3-3x^2-6x+8')],
    '4.267': [('x^3-2x^2-5x+6', 'x^3-4x^2-7x+10')],
    '4.268': [('x^3+ax^2-4x-4', 'x^3+ax^2-9x-9')],
    '4.435': [('att x=2 är', r'att \(x=2\) är'), ('x^3-3x^2-4x+12', 'x^3+4x^2-7x-10')],
    '4.455': [('x^3-2x^2-5x+6', 'x^3+6x^2+5x-12')],
    '4.461': [('x^3-4x^2+x+6', 'x^3-4x^2-11x+30')],
    # Derivatan av sin x och cos x
    '2.25': [(r'\(\tan x\)', r'\(x+\tan x\)')],
    '2.149': [(r'\(f(x)=\tan x\)', r'\(f(x)=x-\tan x\)')],
    '2.473': [(r'2\sin x-3\cos x', r'5\cos x-2\sin x')],
    '2.474': [(r"f'(\pi/4)", r"f'\left(\frac\pi3\right)"), (r'f(x)=\sin x+\cos x', r'f(x)=\sqrt3\sin x+\cos x')],
    '2.475': [(r'\frac{\sin x}{x}', r'\frac{\sin x}{x^2}')],
    '2.724': [(r'0,2 x + \sin{\left(x \right)}', r'0{,}2x+\sin x')],
    '2.725': [(r'x^{2} + 3 \cos{\left(x \right)}', r'x^2+3\cos x')],
    '2.726': [(r'0{,}25 x + 2 \sin{\left(x \right)}', r'0{,}25x+2\sin x')],
    '2.72': [(r'T(x)=15+5\sin(0,26x)', r'T(x)=15+5\sin(0{,}26x)')],
    # Kvotregeln och sneda asymptoter: samma funktion på två eller tre kort
    '2.155': [(r'\frac{2x^2+x+1}{x-1}', r'\frac{3x^2+2x+1}{x+1}')],
    '2.414': [(r'\frac{x^2+3x+5}{x+1}', r'\frac{x^2+7x+5}{x+3}')],
    '2.415': [(r'\frac{2x^2-x+4}{x-2}', r'\frac{3x^2-x+2}{x-2}')],
    '2.572': [(r'\dfrac{x^2+3x+1}{x+1}', r'\dfrac{x^2+5x+7}{x+2}')],
    '2.434': [(r'\frac{x^2+1}{x}', r'\frac{x^3+4}{x}')],
    '2.80': [(r'\dfrac{x^2+1}{x}', r'\dfrac{x^2+3}{x+1}')],
    '2.89': [(r'\frac{\sin x}{1+\cos x}', r'\frac{\cos x}{1+\sin x}')],
    '2.102': [(r'\frac{\sin x}{x}', r'\frac{\cos x}{x}'), (r'\frac{x^2}{e^x}', r'\frac{x^3}{e^x}'), (r'\frac{\ln x}{x}', r'\frac{\ln x}{x^2}')],
    '2.413': [('f(x)=(x^2+1)/(x+1)', r'f(x)=\frac{x^2+5}{x+1}'), ("f'(2)", "f'(1)")],
    # Bråk som stod med snedstreck
    '2.460': [('f(x)=(2x+1)/(x-3)', r'f(x)=\frac{2x+1}{x-3}')],
    '2.461': [('f(x)=(x^2+2x+5)/(x+1)', r'f(x)=\frac{x^2+2x+5}{x+1}')],
    '2.462': [('f(x)=(x^2-4)/(x-2)', r'f(x)=\frac{x^2-4}{x-2}'), ('asymptoten x=2', r'asymptoten \(x=2\)'), ('nära x=2.', r'nära \(x=2\).')],
    '2.463': [('f(x)=(x^2+ax+b)/(x-2)', r'f(x)=\frac{x^2+ax+b}{x-2}'), ('alla värden på a och b', r'alla värden på \(a\) och \(b\)')],
    # Areor: sin x på 0–π, x och x², x² och 4 − x², kx − x² med arean 9/2 med flera fanns på två till fyra kort var
    '3.01': [(r'\(y=\cos x\)', r'\(y=\sqrt3\cos x\)')],
    '3.56': [(r'\(y=4\) och \(y=x^2\)<br>för \(0\le x\le2\)', r'\(y=9\) och \(y=x^2\)<br>för \(0\le x\le3\)')],
    '3.92': [('y=x^2', 'y=x^3')],
    '3.493': [(r'\(y=x\)', r'\(y=5x\)')],
    '3.232': [('y=4x-x^2', 'y=6x-x^2')],
    '3.178': [('y=4-x^2', 'y=6-x^2')],
    '3.419': [(r'y=\sin x', r'y=\cos x'), ('0≤x≤π', r'\(-\frac\pi2\le x\le\frac\pi2\)')],
    '3.187': [(r'\(x=0\)', r'\(x=\frac\pi3\)')],
    '3.22': [(r'y=\sin x', r'y=\cos x')],
    '3.20': [('4{,}5', '36')],
    '3.466': [(r'Bestäm k om områdets area är \(9/2\)', r'Bestäm \(k\) så att områdets area är \(\frac43\)')],
    '3.216': [('är 9/2 areaenheter', r'är \(\frac{32}{3}\) areaenheter')],
    '3.198': [(r'\(32/3\)', r'\(4\sqrt3\)')],
    '3.73': [(r'\(32/3\)', r'\(\frac{32}{3}\)')],
    '3.179': [(r'\(9/2\)', r'\(\frac92\)')],
    '3.473': [('f(x)=x^2-1', 'f(x)=3x^2-12'), (r'-2\le x\le 2', r'-3\le x\le 3')],
    '3.475': [(r'y=\sin x', r'y=\cos x')],
    '3.491': [('y=4-x^2', 'y=9-x^2')],
    # Matematik som stod som vanlig text
    '3.415': [('0≤x≤6', r'\(0\le x\le6\)')],
    '3.416': [('0≤x≤1', r'\(0\le x\le1\)')],
    '3.420': [('−1≤x≤1', r'\(-1\le x\le1\)'), ('mellan graferna', 'mellan grafen till')],
    '3.421': [('Bestäm a>0', r'Bestäm \(a\gt0\)'), ('till a är', r'till \(a\) är')],
    '3.422': [(', k>0,', r', där \(k\gt0\),'), ('funktion av k.', r'funktion av \(k\).')],
    # Cirkelsektorer
    '1.118': [('från klockan 12 till klockan 4', 'från siffran 12 till siffran 4 på urtavlan')],
    '1.124': [('radien 6 cm', 'radien 9 cm')],
    '1.287': [('radien 9,0 cm', 'radien 8,0 cm'), ('båglängden 12,0 cm', 'båglängden 10,0 cm'),
              ('>12,0 cm<', '>10,0 cm<'), ('>9,0 cm<', '>8,0 cm<')],
    '1.306': [(r'\(r=12\), \(v=5\pi/6\)', r'\(r=9\), \(v=7\pi/6\)')],
    # x²e⁻ˣ, xe⁻ˣ, xeˣ, x²eˣ, x³ ln x, xe²ˣ och x² sin x fanns på två till tre kort var
    '2.15': [(r'x^3\ln x', r'x^4\ln x')],
    '2.46': [(r'x^2e^{-x}', r'(x-2)e^x'), ('där \\(x=2\\)', 'där \\(x=1\\)')],
    '2.73': [('f(x)=x^2e^x', 'f(x)=x^3e^x'), ("f'(x)=2xe^x", "f'(x)=3x^2e^x")],
    '2.94': [(r'x^2e^{-x}', r'x^3e^{-x}')],
    '2.140': [('g(x)=xe^x', 'g(x)=x^5e^x')],
    '2.246': [('xe^{2x}', '(x+1)e^{2x}')],
    '2.412': [(r'x^2\sin x', r'x^2\cos x'), (r"f'(\pi/2)", r"f'(\pi)")],
    '2.570': [('xe^{-x}', 'xe^{-x/2}')],
    # Svarsformen står i kgInstruktion
    '2.188': [('ökar,<br><span aria-hidden="true" style="display:block;height:7px"></span>b) Bestäm hur snabbt arean innanför vågfronten ökar.</p><p>Svara i m/s med två decimaler i a) och i m²/s i b).</p>',
               'ökar.<br><span aria-hidden="true" style="display:block;height:7px"></span>b) Bestäm hur snabbt arean innanför vågfronten ökar.</p>')],
    # Samma funktion på tre till fyra kort var: x³ + ax² + 3x, x³ − 3x, x + 4/x, (x² + 1)/(x − 1) och ln x − x/2
    '2.39': [('x^3+ax^2+3x', 'x^3+ax^2+12x')],
    '2.226': [('f(x)=x^3+ax^2+3x', 'f(x)=x^3+ax^2+x')],
    '2.651': [('x^3+ax^2+3x', 'x^3+ax^2+27x')],
    '2.202': [('x^3-3ax', 'x^3+3x^2+ax')],
    '2.199': [(r'x+\frac{4}{x}', r'2x+\frac{18}{x}')],
    '2.96': [('x^3-3x', 'x^3-12x')],
    '2.538': [('x^3-3x', 'x^3-27x')],
    '2.650': [(r'\ln x-\dfrac x2', r'\ln x-\dfrac x5')],
    '2.203': [(r'\frac{x^2+1}{x-1}', r'\frac{x^2+3}{x+1}')],
    '2.465': [(r'\frac{x^2+1}{x-1}', r'\frac{x^2-x+1}{x-2}')],
    '2.114': [(r'\frac{3}{x-2}+1', r'\frac{4}{x+3}-2'), (r'\frac{x^2+1}{x-1}', r'\frac{x^2-3}{x+2}')],
    '2.16': [('bestäm de punkterna där', 'bestäm punkterna där')],
    '2.42': [('om de punkterna där', 'om punkterna där')],
    '2.60': [('om de punkterna där', 'om punkterna där')],
    '2.106': [('om de punkterna där', 'om punkterna där')],
    '2.645': [('maximum 4 i origo', 'maximum 4 där x = 0')],
    # x⁴ − 5x² + 4 fanns på tre kort, x⁴ + 5x² + 4 och tre polynom med givna rötter på två kort var
    '4.44': [('x^4-5x^2+4=0', 'x^4-10x^2+9=0')],
    '4.270': [(r'nollställena \(2+i\) och \(-1\), där \(-1\) är', r'nollställena \(1+3i\) och \(2\), där \(2\) är')],
    '4.281': [(r'\(1+2i\) och \(-3\)', r'\(2+i\) och \(-1\)')],
    '4.334': [('x^5-4x^3+x+1', 'x^5-5x^3+2x+3'), (r'har de två komplexa rötterna som nollställen.', r'har de två icke-reella rötterna som nollställen.')],
    '4.404': [('x^4+5x^2+4', 'x^4+8x^2-9')],
    '4.447': [(r'\(1+i\) och \(2i\)', r'\(1+i\) och \(3i\)')],
    '4.604': [('x^4-5x^2+4', 'x^4-13x^2+36')],
    # Samma multiplikation med 1+i fanns på fyra kort och samma produkt eller kvot i polär form på tre till fyra kort
    '4.66': [('w=(1+i)z', 'w=(1-i)z')],
    '4.317': [('w=(1+i)z-2', 'w=(2+i)z-3')],
    '4.67': [('beskriv den hur figuren', 'beskriv hur figuren')],
    '4.200': [(r'2(\cos\frac\pi6+i\sin\frac\pi6)\cdot3(', r'2(\cos\frac\pi{12}+i\sin\frac\pi{12})\cdot3(')],
    '4.201': [(r'\frac{8(\cos\frac{5\pi}6+i\sin\frac{5\pi}6)}{2(\cos\frac\pi3+i\sin\frac\pi3)}', r'\frac{8(\cos\frac{3\pi}4+i\sin\frac{3\pi}4)}{2(\cos\frac\pi4+i\sin\frac\pi4)}')],
    '4.253': [(r'2(\cos\frac\pi6+i\sin\frac\pi6) \cdot 3(\cos\frac\pi4+i\sin\frac\pi4)', r'5\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)\cdot3\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)')],
    '4.254': [(r'4(\cos\frac{2\pi}3+i\sin\frac{2\pi}3) / 2(\cos\frac\pi6+i\sin\frac\pi6)', r'\frac{4\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)}{2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)}')],
    '4.256': [(r'8e^{i5\pi/6} / 2e^{i\pi/3}', r'\frac{12e^{i3\pi/4}}{4e^{i\pi/12}}')],
    '4.258': [(r'6e^{i7\pi/6} / 3e^{i\pi/6}', r'\frac{6e^{i7\pi/6}}{3e^{i\pi/6}}')],
    '4.296': [(r'\frac{8(\cos\frac{5\pi}{6}+i\sin\frac{5\pi}{6})}{2(\cos\frac\pi3+i\sin\frac\pi3)}', r'\frac{9(\cos\pi+i\sin\pi)}{3(\cos\frac\pi4+i\sin\frac\pi4)}')],
    # Samma uppgift som 2.101
    '2.454': [(r'\(\sqrt{1+x^2}\) till \(1/(2\sqrt{1+x^2})\). Förklara exakt vilket', r'\((x^2+3)^5\) till \(5(x^2+3)^4\). Förklara vilket')],
    '2.417': [(r'f\prime(0)', "f'(0)")],
    '2.418': [(r'f\prime(0)', "f'(0)")],
    '2.419': [(r'f\prime(', "f'(")],
    '2.727': [('bestäm ungefär var grafen har tangentlutningen', 'bestäm var tangenten till grafen har lutningen')],
    '2.262': [(r'\(x=e\)', r'\(x=e^2\)')],
    '4.418': [('Bestäm z om', r'Bestäm alla komplexa tal \(z\) som uppfyller')],
}


# Ändringar som bara gäller delkortens frågor i Kunskapsgymmet, där ett tidigare resultat är givet
UTAN_FIGUR = ['4.10', '4.13', '4.18', '4.21', '4.100', '4.106', '4.109', '4.128']  # figuren visade svaret och finns nu i lösningen

# Inledningar till delkorten som inte stämde med uppgiften
INTRO = {'1.44': r'<p>Ange den horisontella fasförskjutningen jämfört med grundfunktionen.</p>'}  # c) är en cosinusfunktion

DELTEXT = {
    '4.93': [(r'\(a=2\) och \(b=-5\), så \(p(z)=z^3+2z^2-5z-6\)', r'\(a=-7\) och \(b=4\), så \(p(z)=z^3-7z^2+4z+12\)')],
    '2.96': [(r"\(f'(x)=3x^2-3\)", r"\(f'(x)=3x^2-12\)"), (r"\(f'(x)=3(x-1)(x+1)\)", r"\(f'(x)=3(x-2)(x+2)\)"), (r'\(x=-1\) och \(x=1\)', r'\(x=-2\) och \(x=2\)')],
    '3.93': [(r'\(k=\frac34\), alltså \(f(x)=\frac34x(2-x)\) för \(0\le x\le2\)', r'\(k=\frac29\), alltså \(f(x)=\frac29x(3-x)\) för \(0\le x\le3\)')],
    '3.99': [(r'\(k=\frac12\), alltså \(f(x)=\frac12x\)', r'\(k=\frac{2}{25}\), alltså \(f(x)=\frac{2}{25}x\)'), ('P(X>1)', r'P(X\gt3)')],
    '3.102': [(r'\(k=\frac34\), alltså \(f(x)=\frac34x(2-x)\) för \(0\le x\le2\). Bestäm \(P(X>1,5)\)', r'\(k=\frac{4}{27}\), alltså \(f(x)=\frac{4}{27}x^2(3-x)\) för \(0\le x\le3\). Bestäm \(P(X\gt2)\)')],
    '3.129': [(r'\(a=3\)', r'\(a=2\)')],
    '3.158': [(r'\(k=\frac12\), alltså \(f(x)=\frac12x\)', r'\(k=\frac{1}{18}\), alltså \(f(x)=\frac{1}{18}x\)')],
}


def main():
    k = ma3.Strangbyte('mato2')
    for uid, svg in NYA.items():
        q = k.kopia(uid)
        q['t'], n = re.subn(r'<svg.*?</svg>', lambda _: svg, q['t'], count=1, flags=re.S)
        assert n == 1, uid
        k.byt(q)
    for uid, byten in TEXT.items():
        q = k.kopia(uid)
        for a, b in byten:
            assert (a in q['t']) != (b in q['t']), uid
            q['t'] = q['t'].replace(a, b)
            for d in q.get('spelDelar') or []:  # delkorten i Kunskapsgymmet har en egen kopia av frågan
                d['fraga'] = d['fraga'].replace(a, b)
            if q.get('spelIntro'):  # inledningen som visas före delkorten
                q['spelIntro'] = q['spelIntro'].replace(a, b)
        k.byt(q)
    for uid in UTAN_FIGUR:
        q = k.kopia(uid)
        q['t'] = re.sub(r'\s*<span class="fig">\s*<svg.*?</svg>\s*</span>', '', q['t'], count=1, flags=re.S)
        assert '<svg' not in q['t'], uid
        if q.get('spelIntro'):
            q['spelIntro'] = re.sub(r'\s*<span class="fig">\s*<svg.*?</svg>\s*</span>', '', q['spelIntro'], flags=re.S)
        k.byt(q)
    for uid, byten in DELTEXT.items():
        q = k.kopia(uid)
        for a, b in byten:
            hela = ' '.join(d['fraga'] for d in q['spelDelar'])
            assert (a in hela) != (b in hela), uid
            for d in q['spelDelar']:
                d['fraga'] = d['fraga'].replace(a, b)
        k.byt(q)
    for uid, text in INTRO.items():
        q = k.kopia(uid)
        q['spelIntro'] = text
        k.byt(q)
    # Inledningen till delkorten ska ha samma figur som uppgiften
    svg = re.compile(r'<svg.*?</svg>', re.S)
    for q in [k.kopia(uid) for uid in k.Q]:
        a, b = svg.findall(q.get('spelIntro') or ''), svg.findall(q['t'])
        if len(a) == len(b) == 1 and a != b:
            q['spelIntro'] = q['spelIntro'].replace(a[0], b[0])
            k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
