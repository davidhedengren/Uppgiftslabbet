r"""Ma3c: nya grafer i 3.363 och 3.511 (kvalitetslyftet fas 5, 2026-12-21).

3.363: derivatagrafen slutade i nollstället x = 3, så det syntes inte att derivatan blir positiv efteråt.
3.511: den tredje extrempunkten, vid x ≈ 2,2, låg utanför bilden.
Rond 19–21: figurer med saknade eller krockande namn, fel axlar eller fel form. FACIT innehåller figurer som bara visas i lösningen.

  python -X utf8 tools/ma3-figurer-2026-12-21.py [--skriv]
"""
import math
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

VÄNSTER, HÖGER, ÖVRE, NEDRE = 48, 365, 24, 266


def graf(f, xr, yr, xsteg, ysteg, namn, etikett, etikett_vid, rutor_per_steg=2):
    """Rutnät med hjälplinjer, axlar, siffror och en kurva som klipps vid rutnätets kant."""
    def X(x):
        return VÄNSTER + (x - xr[0]) / (xr[1] - xr[0]) * (HÖGER - VÄNSTER)

    def Y(y):
        return NEDRE - (y - yr[0]) / (yr[1] - yr[0]) * (NEDRE - ÖVRE)

    def siffra(v):
        return str(v).replace('-', '−')
    ut = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 395 300" role="img" aria-label="{namn}" '
          'style="width:100%;max-width:395px;height:auto">'
          '<rect x="1" y="1" width="393" height="298" rx="10" fill="#fff" stroke="#E4E3E6"/>']
    n = round((xr[1] - xr[0]) / xsteg * rutor_per_steg)
    for i in range(n + 1):
        x = xr[0] + i * xsteg / rutor_per_steg
        ut.append(f'<line x1="{X(x):.1f}" y1="{ÖVRE}" x2="{X(x):.1f}" y2="{NEDRE}" stroke="#E4E3E6"/>')
        if i % rutor_per_steg == 0:
            ut.append(f'<text x="{X(x):.1f}" y="{NEDRE + 17}" text-anchor="middle" font-size="12" fill="#6B6670">{siffra(round(x))}</text>')
    for i in range(round((yr[1] - yr[0]) / ysteg) + 1):
        y = yr[0] + i * ysteg
        ut.append(f'<line x1="{VÄNSTER}" y1="{Y(y):.1f}" x2="{HÖGER}" y2="{Y(y):.1f}" stroke="#E4E3E6"/>')
        ut.append(f'<text x="{VÄNSTER - 7}" y="{Y(y) + 4:.1f}" text-anchor="end" font-size="12" fill="#6B6670">{siffra(y)}</text>')
    ut.append(f'<line x1="{VÄNSTER}" y1="{Y(0):.1f}" x2="{HÖGER}" y2="{Y(0):.1f}" stroke="#2B2527" stroke-width="1.5"/>'
              f'<line x1="{X(0):.1f}" y1="{ÖVRE}" x2="{X(0):.1f}" y2="{NEDRE}" stroke="#2B2527" stroke-width="1.5"/>'
              f'<text x="{HÖGER + 8}" y="{Y(0) + 4:.1f}" font-size="13" font-style="italic" fill="#2B2527">x</text>'
              f'<text x="{X(0):.1f}" y="16" text-anchor="middle" font-size="13" font-style="italic" fill="#2B2527">y</text>')
    punkter = [xr[0] + i * (xr[1] - xr[0]) / 400 for i in range(401)]
    d = ' '.join(f'{X(x):.1f} {Y(f(x)):.1f}' for x in punkter if yr[0] <= f(x) <= yr[1])
    ut.append(f'<path d="M {d}" fill="none" stroke="#2D70B3" stroke-width="2.5"/>'
              f'<text x="{X(etikett_vid[0]):.1f}" y="{Y(etikett_vid[1]):.1f}" font-size="13" fill="#2D70B3">{etikett}</text></svg>')
    return ''.join(ut)


NYA = {
    '3.363': graf(lambda x: (x + 1) * (x - 3), (-3, 5), (-6, 10), 1, 2,
                  'Graf till derivatan: en parabel som skär x-axeln vid x = −1 och x = 3 och ligger under axeln mellan dem.',
                  'y = f′(x)', (1.5, 6.4), 1),
    '3.511': graf(lambda x: x ** 2 * (x + 1) * (x - 3), (-2, 4), (-14, 10), 1, 2,
                  'Graf till f med två dalar och en topp mellan dem.', 'y = f(x)', (-1.05, 6.4)),
}


def ram(b, h, namn, *delar):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {b} {h}" role="img" aria-label="{namn}" '
            f'style="width:100%;max-width:{b}px;height:auto"><rect x="1" y="1" width="{b - 2}" height="{h - 2}" rx="10" '
            'fill="#fff" stroke="#E4E3E6"/>' + ''.join(delar) + '</svg>')


def ord_(x, y, text, farg='#2B2527', ankare='middle', kursiv=False, storlek=13):
    return (f'<text x="{x}" y="{y}" text-anchor="{ankare}" font-size="{storlek}"' + (' font-style="italic"' if kursiv else '')
            + f' fill="{farg}">{text}</text>')


def diagram(kurvor, xr, yr, xsteg, ysteg, namn, xnamn, ynamn, fyll=None, extra=()):
    """Diagram med siffror i kanterna. kurvor: (punkter, färg, etikett, etikettens plats). fyll: punkter för en skuggad yta."""
    V, H, O, N = 48, 350, 34, 250

    def X(x):
        return round(V + (x - xr[0]) / (xr[1] - xr[0]) * (H - V), 1)

    def Y(y):
        return round(N - (y - yr[0]) / (yr[1] - yr[0]) * (N - O), 1)

    def bana(p):
        return 'M ' + ' '.join(f'{X(x)} {Y(y)}' for x, y in p)

    def siffra(v):
        return f'{v:g}'.replace('-', '−').replace('.', ',')
    ut = []
    for i in range(round((xr[1] - xr[0]) / xsteg) + 1 if xsteg else 0):
        x = xr[0] + i * xsteg
        ut += [f'<line x1="{X(x)}" y1="{O}" x2="{X(x)}" y2="{N}" stroke="#E4E3E6"/>',
               ord_(X(x), N + 17, siffra(x), '#6B6670', storlek=12)]
    for i in range(round((yr[1] - yr[0]) / ysteg) + 1 if ysteg else 0):
        y = yr[0] + i * ysteg
        ut += [f'<line x1="{V}" y1="{Y(y)}" x2="{H}" y2="{Y(y)}" stroke="#E4E3E6"/>',
               ord_(V - 7, Y(y) + 4, siffra(y), '#6B6670', 'end', storlek=12)]
    if fyll:
        ut.append(f'<path d="{bana(fyll)} Z" fill="#2D70B3" fill-opacity="0.15"/>')
    ut += [f'<line x1="{V}" y1="{Y(max(0, yr[0]))}" x2="{H}" y2="{Y(max(0, yr[0]))}" stroke="#2B2527" stroke-width="1.5"/>',
           f'<line x1="{X(0)}" y1="{O}" x2="{X(0)}" y2="{N}" stroke="#2B2527" stroke-width="1.5"/>']
    en = len(xnamn) == 1
    ut.append(ord_(H + 10, Y(max(0, yr[0])) + 4, xnamn, kursiv=True) if en else ord_(H, N + 34, xnamn, ankare='end'))
    ut.append(ord_(X(0), 22, ynamn, kursiv=len(ynamn) < 6, ankare='middle' if len(ynamn) < 6 else 'start'))
    for p, farg, etikett, (ex, ey) in kurvor:
        ut.append(f'<path d="{bana(p)}" fill="none" stroke="{farg}" stroke-width="2.5"/>')
        if etikett:
            ut.append(ord_(X(ex), Y(ey), etikett, farg))
    for x, y, namnet, dx, dy in extra:
        ut += [f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="#C74440"/>', ord_(X(x) + dx, Y(y) + dy, namnet, '#C74440', 'start')]
    return ram(380, 292 if not en else 276, namn, *ut)


def punkter(f, a, b, n=120):
    return [(a + i * (b - a) / n, f(a + i * (b - a) / n)) for i in range(n + 1)]


BLÅ, RÖD, BRUN = '#2D70B3', '#C74440', '#8C6A43'


def lada(namn, lock):
    """Låda med kvadratisk botten. Utan lock syns insidan och den öppna kanten."""
    ovan = '#E7D4BA' if lock else '#fff'
    inne = '' if lock else ('<polygon points="105,58 235,58 235,96 155,96" fill="#EFE3CF"/><polygon points="235,58 285,96 235,96" fill="#CFAE80"/>'
                            '<polygon points="105,58 235,58 285,96 155,96" fill="none" stroke="#2B2527" stroke-width="2"/><line x1="235" y1="58" x2="235" y2="96" stroke="#2B2527"/>')
    return ram(390, 260, namn,
               f'<polygon points="105,58 235,58 285,96 155,96" fill="{ovan}" stroke="#2B2527" stroke-width="2"/>', inne,
               '<polygon points="155,96 285,96 285,212 155,212" fill="#D9BD96" stroke="#2B2527" stroke-width="2"/>'
               '<polygon points="105,58 155,96 155,212 105,174" fill="#CFAE80" stroke="#2B2527" stroke-width="2"/>',
               ord_(220, 232, 'x', kursiv=True, storlek=15), ord_(300, 158, 'h', kursiv=True, storlek=15),
               ord_(120, 208, 'x', kursiv=True, storlek=15))


FLODE = [(0, 0.8), (1, 1.4), (2, 2.2), (3, 3.6), (4, 3.0), (5, 2.5), (6, 1.8), (7, 1.2), (8, 0.7)]
NYA |= {
    '3.250': ram(390, 260, 'L-formad rabatt med bredden x runt ett hushörn. Den fria ytterkanten är röd.',
                 '<rect x="125" y="30" width="200" height="130" fill="#ECEBEE"/>',
                 '<path d="M80 30 H125 V160 H325 V205 H80 Z" fill="#E3F0DE"/>',
                 '<path d="M125 30 V160 H325" fill="none" stroke="#6B6670" stroke-width="4"/>',
                 f'<path d="M125 30 H80 V205 H325 V160" fill="none" stroke="{RÖD}" stroke-width="2.5"/>',
                 ord_(102, 24, 'x', kursiv=True, storlek=15), ord_(339, 187, 'x', kursiv=True, storlek=15),
                 ord_(225, 100, 'hus', '#6B6670'), ord_(202, 187, 'rabatt', '#4F7A43'), ord_(202, 230, 'fri ytterkant, 8 m', RÖD)),
    '3.254': ram(390, 240, 'Likbent triangel med basen b, två sidor s och höjden h.',
                 '<path d="M95 190 L195 45 L295 190 Z" fill="#F6F8FB" stroke="#2B2527" stroke-width="2"/>',
                 f'<line x1="195" y1="45" x2="195" y2="190" stroke="{BLÅ}" stroke-width="1.5" stroke-dasharray="5 4"/>',
                 '<path d="M195 180 H205 V190" fill="none" stroke="#2B2527"/>',
                 ord_(131, 115, 's', kursiv=True, storlek=15), ord_(259, 115, 's', kursiv=True, storlek=15),
                 ord_(208, 135, 'h', BLÅ, kursiv=True, storlek=15), ord_(195, 213, 'b', kursiv=True, storlek=15)),
    '3.300': ram(390, 250, 'Kartong där kvadrater med sidan x klipps bort i hörnen.',
                 f'<rect x="85" y="35" width="240" height="160" fill="#F8E9C8" stroke="{BRUN}" stroke-width="2"/>',
                 *[f'<rect x="{x}" y="{y}" width="34" height="34" fill="#fff" stroke="{RÖD}" stroke-dasharray="4 3"/>'
                   for x in (85, 291) for y in (35, 161)],
                 ord_(102, 57, 'x', RÖD, kursiv=True, storlek=15), ord_(205, 218, '30 cm'), ord_(75, 120, '20 cm', ankare='end')),
    '3.304': diagram([(punkter(lambda x: x * x + 1, -2.6, 2.6), BLÅ, 'y = x² + 1', (-1.35, 6.4))], (-3, 3), (0, 8), 1, 1,
                     'Parabeln y = x² + 1 och punkten (0, 3).', 'x', 'y', extra=[(0, 3, '(0, 3)', 8, 4)]),
    '3.396': ram(390, 215, 'Rektangulärt område som två inre stängsel delar i tre lika stora delar.',
                 f'<rect x="75" y="35" width="240" height="120" fill="#EEF3F8" stroke="{BLÅ}" stroke-width="2"/>',
                 *[f'<line x1="{x}" y1="35" x2="{x}" y2="155" stroke="{BLÅ}" stroke-width="2"/>' for x in (155, 235)],
                 ord_(60, 100, 'x', kursiv=True, storlek=15), ord_(195, 178, 'y', kursiv=True, storlek=15)),
    '3.402': diagram([(punkter(lambda x: x * x, -2.8, 2.8), BLÅ, 'y = x²', (-1.55, 6.4))], (-3, 3), (0, 8), 1, 1,
                     'Parabeln y = x² och punkten (0, 3).', 'x', 'y', extra=[(0, 3, '(0, 3)', 8, 4)]),
    '3.404': lada('Låda med lock och kvadratisk botten. Bottenkanten är x och höjden h.', True),
    '3.407': lada('Öppen låda med kvadratisk botten. Bottenkanten är x och höjden h.', False),
    '3.524': ram(390, 250, 'Rektangel med hörnen på ellipsen. Origo ligger i mitten.',
                 '<rect x="105" y="66" width="180" height="118" fill="#E7F0FA"/>',
                 '<line x1="35" y1="125" x2="355" y2="125" stroke="#2B2527"/><line x1="195" y1="25" x2="195" y2="225" stroke="#2B2527"/>',
                 f'<ellipse cx="195" cy="125" rx="120" ry="90" fill="none" stroke="{RÖD}" stroke-width="2.5"/>',
                 f'<rect x="105" y="65.5" width="180" height="119" fill="none" stroke="{BLÅ}" stroke-width="2"/>',
                 ord_(366, 129, 'x', kursiv=True), ord_(195, 18, 'y', kursiv=True), ord_(325, 142, '4'), ord_(204, 31, '3', ankare='start'),
                 f'<circle cx="285" cy="65.5" r="4" fill="{BLÅ}"/>', ord_(293, 60, '(x, y)', BLÅ, 'start', True)),
    '1.269': diagram([(punkter(lambda x: 0.5 * x + 2, 0, 8), RÖD, 'f', (3, 4.1)), (punkter(lambda x: 0.08 * x * x + 1, 0, 8), BLÅ, 'g', (4.5, 1.8))],
                     (0, 8), (0, 8), 1, 1, 'Graferna till modellerna f och g.', 'x', 'y'),
    '3.160': diagram([(FLODE, BLÅ, 'q(t)', (4.2, 3.35))], (0, 8), (0, 4), 1, 1, 'Vattenflödet q(t). Området under grafen mellan t = 2 och t = 7 är skuggat.',
                     't', 'q', fyll=[(2, 0)] + FLODE[2:8] + [(7, 0)]),
    '3.647': diagram([(punkter(lambda t: 4 - t, 0, 6, 1), BLÅ, 'q(t)', (2.6, 2.1))], (0, 7), (-3, 5), 1, 1, 'Nettoflödet q(t) i liter per minut.',
                     't', 'q'),
}
# 3.506 har två figurer. Den första saknade namnet på y-axeln
FORSTA = {'3.506': diagram([(punkter(lambda s: 2 * s, 0, 3, 1), BLÅ, '', (0, 0))], (0, 3), (0, 7), 1, 1, 'Kraft som funktion av sträcka.',
                           'sträcka (m)', 'kraft (N)')}
TEXT = {'3.567': ('>vägg</text>', '>mur</text>'),
        '3.445': ('två positiva tal är 10.', 'två positiva tal är 12.')}  # samma uppgift som 3.246 förut


def omrade(horn, xr, yr, xsteg, ysteg, namn, visa_horn, linjer=()):
    """Tillåtet område. I facit står hörnens koordinater, i uppgiften inte."""
    return diagram([(horn + horn[:1], BLÅ, '', (0, 0))] + [(p, '#6B6670', namnet, plats) for p, namnet, plats in linjer], xr, yr, xsteg, ysteg,
                   namn, 'x', 'y', fyll=horn, extra=[(x, y, n, 8, -6) for x, y, n in visa_horn])


NYA |= {
    '4.99': omrade([(0, 0), (0, 4), (4, 2), (5, 0)], (0, 6), (0, 5), 1, 1, 'Tillåtet område med fyra hörn i första kvadranten.', ()),
    '4.172': omrade([(0, 0), (0, 8), (4, 4), (6, 0)], (0, 7), (0, 9), 1, 1, 'Tillåtet område med fyra hörn i första kvadranten.', ()),
    '3.351': diagram([(punkter(lambda x: x * x / 4 + 3, -3, 3), RÖD, 'F₁', (3.3, 5.1)), (punkter(lambda x: x * x / 4, -3, 3), BLÅ, 'F₂', (3.3, 2.1)),
                      (punkter(lambda x: x * x / 4 - 2, -3, 3), '#1B7F5C', 'F₃', (3.3, 0.35))], (-4, 4), (-3, 6), 1, 1,
                     'Tre likadana grafer på olika höjd.', 'x', 'y'),
    '3.560': diagram([(punkter(lambda t: -5 * t * t + 30 * t + 2, 0, 6), BLÅ, 'f(t)', (4.9, 41))], (0, 6), (0, 50), 1, 10,
                     'Raketens höjd i meter som funktion av tiden i sekunder.', 'tid (s)', 'höjd (m)'),
    '3.564': diagram([(punkter(lambda t: t ** 3 - 12 * t * t + 36 * t + 500, 0, 10), BLÅ, 'f(t)', (8.1, 600))], (0, 10), (450, 700), 1, 50,
                     'Populationen som funktion av tiden i år.', 'tid (år)', 'antal individer'),
    '3.744': diagram([(punkter(lambda x: 1 / x, 0.25, 4), BLÅ, 'y = 1/x', (0.95, 3.4)), ([(0, 4 / 3), (3, 0)], RÖD, '', (0, 0))], (0, 4), (0, 4), 1, 1,
                     'Kurvan y = 1/x med tangenten i punkten (a, 1/a). Triangeln mellan tangenten och axlarna är skuggad.', 'x', 'y',
                     fyll=[(0, 0), (0, 4 / 3), (3, 0)], extra=[(1.5, 2 / 3, '(a, 1/a)', 8, -8)]),
}
# Figurer som bara hör hemma i facit. Raden [G id] i ma3-rubriker-<område>-2026-12-21.txt hämtar dem
FACIT = {
    '4.253': omrade([(0, 0), (0, 24), (21.6, 16.8), (30, 0)], (0, 40), (0, 30), 10, 5, 'Det tillåtna området med hörnpunkterna utsatta.',
                    [(0, 24, '(0, 24)'), (21.6, 16.8, '(21,6; 16,8)'), (30, 0, '(30, 0)'), (0, 0, '(0, 0)')]),
    '4.254': omrade([(0, 0), (0, 40), (10, 30), (30, 0)], (0, 40), (0, 50), 10, 10, 'Det tillåtna området med hörnpunkterna utsatta.',
                    [(0, 40, '(0, 40)'), (10, 30, '(10, 30)'), (30, 0, '(30, 0)'), (0, 0, '(0, 0)')]),
    '3.232': diagram([(punkter(lambda x: x ** 3 / 3 - x * x / 2 - 2 * x + 3, -2.8, 3.6), RÖD, 'F₁', (-2.1, 5.4)),
                      (punkter(lambda x: x ** 3 / 3 - x * x / 2 - 2 * x, -2.7, 3.8), BLÅ, 'F₂', (4.25, 3.1))], (-4, 5), (-5, 7), 1, 1,
                     'Två grafer med samma form på olika höjd. Båda har maximipunkt vid x = −1 och minimipunkt vid x = 2.', 'x', 'y'),
    '1.253': diagram([(punkter(lambda x: x ** 3 - 4 * x, -2.4, 2.5), BLÅ, 'y = f(x)', (0.75, -4)), ([(-3, 3), (3, 3)], RÖD, 'y = 3', (0.6, 3.4))],
                     (-3, 3), (-5, 6), 1, 1, 'Grafen till f och linjen y = 3 skär varandra i tre punkter.', 'x', 'y',
                     extra=[(-1.303, 3, '', 0, 0), (-1, 3, '', 0, 0), (2.303, 3, '', 0, 0)]),
    '1.576': diagram([(punkter(lambda x: x * x - 4 * x, -0.7, 4.7), BLÅ, 'y = f(x)', (3.2, 1.6)), ([(2, -5), (2, 4)], '#6B6670', 'x = 2', (2.45, 3.2))],
                     (-1, 5), (-5, 4), 1, 1, 'Parabeln med symmetrilinjen x = 2 och de två punkterna på samma höjd.', 'x', 'y',
                     extra=[(1.5, -3.75, '', 0, 0), (2.5, -3.75, '', 0, 0)]),
}
def geometri(horn, namn, streck, vinklar=(), ord_vid=(), b=330, h=240, marg=42, prickar=(), extra=''):
    """Trianglar i egna mått. horn: namn → (x, y, etikettens dx, dy). streck: (från, till, färg, text, dx, dy, streckad).
    vinklar: (vid, mot, mot, radie, text)."""
    xs, ys = [p[0] for p in horn.values()], [p[1] for p in horn.values()]
    skala = min((b - 2 * marg) / (max(xs) - min(xs)), (h - 2 * marg) / (max(ys) - min(ys)))
    mx, my = (b - skala * (max(xs) - min(xs))) / 2, (h - skala * (max(ys) - min(ys))) / 2

    def P(n):
        x, y = horn[n][:2] if isinstance(n, str) else n
        return mx + (x - min(xs)) * skala, h - my - (y - min(ys)) * skala
    ut = []
    for f, t, farg, text, dx, dy, streckad in streck:
        (x1, y1), (x2, y2) = P(f), P(t)
        ut.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{farg}" stroke-width="{1.5 if streckad else 2.2}"'
                  + (' stroke-dasharray="5 4"' if streckad else '') + '/>')
        if text:
            ut.append(ord_(round((x1 + x2) / 2 + dx, 1), round((y1 + y2) / 2 + dy, 1), text, farg))
    for vid, m1, m2, r, text in vinklar:
        x, y = P(vid)
        v1, v2 = (math.atan2(y - P(m)[1], P(m)[0] - x) for m in (m1, m2))
        if (v2 - v1) % (2 * math.pi) > math.pi:
            v1, v2 = v2, v1
        bred = (v2 - v1) % (2 * math.pi)
        if text == 'rät':
            c = [(x + 11 * math.cos(v), y - 11 * math.sin(v)) for v in (v1, v2)]
            ut.append(f'<path d="M {c[0][0]:.1f} {c[0][1]:.1f} L {c[0][0] + c[1][0] - x:.1f} {c[0][1] + c[1][1] - y:.1f} L {c[1][0]:.1f} {c[1][1]:.1f}" '
                      'fill="none" stroke="#2B2527" stroke-width="1.2"/>')
            continue
        ut.append(f'<path d="M {x + r * math.cos(v1):.1f} {y - r * math.sin(v1):.1f} A {r} {r} 0 0 0 {x + r * math.cos(v2):.1f} {y - r * math.sin(v2):.1f}" '
                  'fill="none" stroke="#2B2527" stroke-width="1.2"/>')
        m, d = v1 + bred / 2, r + 15
        ut.append(ord_(round(x + d * math.cos(m), 1), round(y - d * math.sin(m) + 4, 1), text, storlek=12))
    for n, v in horn.items():
        if len(v) == 4:
            x, y = P(n)
            if n in prickar:
                ut.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#2B2527"/>')
            ut.append(ord_(round(x + v[2], 1), round(y + v[3], 1), n))
    return ram(b, h, namn, *ut)


def tva_trianglar(vinkel, langd, mot, namn, topp, bas, text_langd, text_mot):
    """Tvåfallet: hörnet A med given vinkel, sidan langd upp till topp och sidan mot ner till baslinjen på två ställen."""
    v = math.radians(vinkel)
    x, y = langd * math.cos(v), langd * math.sin(v)
    d = math.sqrt(mot ** 2 - y ** 2)
    return geometri({'A': (0, 0, -12, 14), topp: (x, y, 0, -9), bas + '₁': (x + d, 0, 6, 18), bas + '₂': (x - d, 0, 0, 18), 'ände': (x + d + langd * .12, 0)}, namn,
                    [('A', 'ände', '#2B2527', '', 0, 0, False), ('A', topp, '#2B2527', text_langd, -30, -6, False),
                     (topp, bas + '₁', RÖD, text_mot, 32, -4, False), (topp, bas + '₂', BLÅ, '', 0, 0, False)],
                    [('A', bas + '₁', topp, 24, f'{vinkel}°')], prickar=('A', topp, bas + '₁', bas + '₂'), h=220)


def enhetscirkel(punkt, namn, *extra):
    """Enhetscirkel med radier. punkt: (vinkel, etikett, dx, dy). Vinkelbågarna ritas för sig."""
    X, Y, R = 165, 140, 100
    ut = [f'<circle cx="{X}" cy="{Y}" r="{R}" fill="none" stroke="#6B6670" stroke-width="1.6"/>',
          f'<line x1="{X - 125}" y1="{Y}" x2="{X + 125}" y2="{Y}" stroke="#2B2527" stroke-width="1.4"/>',
          f'<line x1="{X}" y1="{Y + 120}" x2="{X}" y2="{Y - 120}" stroke="#2B2527" stroke-width="1.4"/>',
          ord_(X + 134, Y + 4, 'x', kursiv=True), ord_(X, Y - 124, 'y', kursiv=True)]
    for v, text, dx, dy, farg, bage, bagtext in punkt:
        w = math.radians(v)
        x, y = X + R * math.cos(w), Y - R * math.sin(w)
        ut += [f'<line x1="{X}" y1="{Y}" x2="{x:.1f}" y2="{y:.1f}" stroke="{farg}" stroke-width="2.2"/>',
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{farg}"/>', ord_(round(x + dx, 1), round(y + dy, 1), text, farg)]
        if bage:
            m = math.radians(v / 2)
            ut += [f'<path d="M {X + bage} {Y} A {bage} {bage} 0 0 0 {X + bage * math.cos(w):.1f} {Y - bage * math.sin(w):.1f}" fill="none" stroke="{farg}" stroke-width="1.3"/>',
                   ord_(round(X + (bage + 14) * math.cos(m), 1), round(Y - (bage + 14) * math.sin(m) + 4, 1), bagtext, farg, storlek=12)]
    return ram(330, 280, namn, *ut, *extra)


MÖRK = '#2B2527'
_r = math.sqrt(10) - 1
NYA |= {
    '3.234': diagram([(punkter(lambda x: 4 - x * x, -2.25, 2.25), RÖD, 'y = a − bx²', (3.02, 2.2)), ([(-2, 0), (-2, 4), (2, 4), (2, 0)], BLÅ, '', (0, 0))],
                     (-3.4, 3.4), (-1.2, 5), None, None, 'Parabel och omslutande rektangel. Rektangelns övre sida går genom parabelns maximipunkt.', 'x', 'y',
                     fyll=punkter(lambda x: 4 - x * x, -2, 2)),
    '3.419': diagram([(punkter(lambda x: -(x + 1) * (x - 2), -2, 3), BLÅ, 'y = f(x)', (1.95, 2.0))], (-4, 5), (-4, 3), 1, 1,
                     'Graf till f. Den skär x-axeln vid x = −1 och x = 2 och ligger över axeln mellan dem.', 'x', 'y'),
    '3.536': diagram([(punkter(lambda x: math.exp(-x), 0, 3), BLÅ, 'y = e<tspan dy="-5" font-size="10">−x</tspan>', (0.9, 0.6)), ([(0, .2), (3, .2)], RÖD, 'y = 0,2', (2.6, 0.24))], (0, 3), (0, 1.2), 1, 0.2,
                     'Exponentialkurva och horisontell linje. Området mellan dem och y-axeln är skuggat.', 'x', 'y',
                     fyll=punkter(lambda x: math.exp(-x), 0, math.log(5)) + [(0, .2)]),
    '3.539': diagram([(punkter(lambda x: math.exp(.3 * x), 0, 13), BLÅ, 'y = e<tspan dy="-5" font-size="10">0,3x</tspan>', (11.2, 14)), ([(0, 0), (14, 42)], RÖD, 'y = 3x', (6.2, 24))], (0, 14), (0, 50), 2, 10,
                     'Exponentialkurva och linje med två positiva skärningar. Området mellan dem är skuggat.', 'x', 'y',
                     fyll=punkter(lambda x: math.exp(.3 * x), 0.373, 11.924)),
    '3.540': diagram([(punkter(lambda x: math.log(x + 1), 0, 3.4), BLÅ, 'y = ln(x + 1)', (0.95, 1.05)), ([(0, 0), (3.4, 1.7)], RÖD, 'y = 0,5x', (1.95, 0.7))], (0, 4), (0, 2), 1, 0.5,
                     'Logaritmkurva och linje. Området mellan dem är skuggat.', 'x', 'y', fyll=punkter(lambda x: math.log(x + 1), 0, 2.513)),
    '3.725': diagram([(punkter(lambda x: 4 - x * x, -2.4, 2.4), BLÅ, 'y = 4 − x²', (-2.1, 3.3)), ([(-3, -1), (3, 5)], RÖD, 'y = x + 2', (2.2, 3.2))], (-3, 3), (-2, 5), 1, 1,
                     'Området mellan parabeln y = 4 − x² och linjen y = x + 2 är skuggat.', 'x', 'y', fyll=punkter(lambda x: 4 - x * x, -2, 1)),
    '3.778': diagram([(punkter(lambda x: x * x + 3, 0, 3.2), BLÅ, 'y = x² + 3', (3.5, 10.4)), ([(0, 12), (4, 4)], RÖD, 'y = 12 − 2x', (1.35, 11))], (0, 4), (0, 14), 1, 2,
                     'Området mellan y-axeln, linjen y = 12 − 2x och kurvan y = x² + 3 är skuggat.', 'x', 'y',
                     fyll=punkter(lambda x: x * x + 3, 0, _r) + [(0, 12)]),
    '3.784': diagram([(punkter(lambda x: 4 - x * x, -2.25, 2.25), BLÅ, 'y = 4 − x²', (2.2, 2.7)), ([(-3, 1.48), (3, 1.48)], RÖD, 'y = k', (2.7, 1.62))], (-3, 3), (-1, 5), None, None,
                     'Området mellan parabeln y = 4 − x² och den horisontella linjen y = k är skuggat.', 'x', 'y', fyll=punkter(lambda x: 4 - x * x, -math.sqrt(2.52), math.sqrt(2.52))),
    '3.576': diagram([(punkter(lambda x: x * x + 2, -2.8, 2.8), BLÅ, 'y = x² + 2', (1.3, 8.2))], (-3, 3), (0, 10), 1, 2,
                     'Parabeln y = x² + 2 och punkten (0, 6).', 'x', 'y', extra=[(0, 6, '(0, 6)', 10, 4)]),
    '3.403': diagram([(punkter(lambda t: t ** 3 - 9 * t * t + 24 * t, 0, 6), BLÅ, 's₁', (5.72, 20)), ([(0, 0), (6, 48)], RÖD, 's₂', (4.6, 41))], (0, 6), (0, 50), 1, 10,
                     'Två cyklisters sträcka i kilometer som funktion av tiden i timmar.', 'tid (h)', 'sträcka (km)'),
    '4.248': geometri({'A': (0, 0, -12, 14), 'B': (120, 0, 12, 14), 'T': (81.56, 90.57, 0, -9)}, 'Triangel med tornet T och de två mätpunkterna A och B.',
                      [('A', 'B', MÖRK, '120 m', 0, 18, False), ('A', 'T', MÖRK, '', 0, 0, False), ('B', 'T', MÖRK, '', 0, 0, False)],
                      [('A', 'B', 'T', 24, '48°'), ('B', 'A', 'T', 22, '67°')], prickar=('A', 'B', 'T'), h=250),
    '4.250': geometri({'fot': (35, 0), 'topp': (35, 56), 'öga': (0, 0)}, 'Mast och höjdvinkel. Punkten på marken ligger 35 m från mastens fot.',
                      [('öga', 'fot', MÖRK, '35 m', 0, 20, False), ('fot', 'topp', BLÅ, 'h', 14, 4, False), ('öga', 'topp', MÖRK, '', 0, 0, True)],
                      [('öga', 'fot', 'topp', 24, '58°'), ('fot', 'öga', 'topp', 0, 'rät')], h=270),
    '4.47': tva_trianglar(35, 14, 10, 'Två möjliga trianglar med vinkeln 35° och sidorna 14 cm och 10 cm.', 'C', 'B', 'b = 14 cm', 'a = 10 cm'),
    '4.206': tva_trianglar(37, 4.4, 3.2, 'Två möjliga trianglar med samma givna vinkel och två sidor.', 'B', 'C', '4,4 cm', '3,2 cm'),
    '4.28': geometri({'C': (0, 0, -12, 14), 'B': (9, 0, 12, 14), 'A': (4, 6, 0, -9), 'D': (4, 0)}, 'Triangel med vinkeln C, sidorna a och b samt höjden h mot sidan a.',
                     [('C', 'B', MÖRK, 'a', 0, 20, False), ('C', 'A', MÖRK, 'b', -12, -4, False), ('B', 'A', MÖRK, 'c', 12, -4, False), ('A', 'D', BLÅ, 'h', 10, 4, True)],
                     [('C', 'B', 'A', 24, 'C'), ('D', 'B', 'A', 0, 'rät')]),
    '4.62': geometri({'C': (0, 0, -12, 14), 'A': (9, 0, 12, 14), 'B': (4, 6, 0, -9), 'D': (4, 0)}, 'Triangel ABC med höjden från B mot sidan AC.',
                     [('C', 'A', MÖRK, 'b', 0, 20, False), ('C', 'B', MÖRK, 'a', -12, -4, False), ('A', 'B', MÖRK, 'c', 12, -4, False), ('B', 'D', BLÅ, '', 0, 0, True)],
                     [('C', 'A', 'B', 24, 'C'), ('D', 'A', 'B', 0, 'rät')]),
    '4.186': enhetscirkel([(40, 'P', 13, -4, BLÅ, 42, 'v'), (140, 'Q', -13, -4, RÖD, 24, '')], 'Enhetscirkel med punkten P för vinkeln v och punkten Q för vinkeln 180° − v.',
                          ord_(199, 90, '180° − v', RÖD, storlek=12)),
    '4.195': enhetscirkel([(112.62, 'P', -8, -9, BLÅ, 28, 'v'), (292.62, 'Q', 8, 17, RÖD, 0, '')],
                          'Enhetscirkel med punkten P i andra kvadranten för vinkeln v och den diametralt motsatta punkten Q.'),
}
FACIT |= {
    '4.140': geometri({'C': (0, 0, 0, 18), 'B': (7, 0, 12, 14), 'A': (-3, 5, 0, -9), 'D': (-3, 0)}, 'Trubbvinklig triangel där höjden från A mot förlängningen av sidan a ligger utanför triangeln.',
                      [('C', 'B', MÖRK, 'a', 0, 20, False), ('C', 'A', MÖRK, 'b', 12, 0, False), ('B', 'A', MÖRK, 'c', 8, -8, False),
                       ('A', 'D', BLÅ, 'h', -11, 4, True), ('D', 'C', '#6B6670', '', 0, 0, True)],
                      [('C', 'B', 'A', 18, 'C'), ('D', 'C', 'A', 0, 'rät')]),
}
# Uppgifter där eleven själv ska rita området: figuren flyttas till facit
UTAN = ('4.253', '4.254')


def main():
    k = Strangbyte('mato1')
    for uid, svg in NYA.items():
        q = k.kopia(uid)
        assert len(re.findall(r'<svg', q['t'])) == 1, uid
        q['t'] = re.sub(r'<svg.*?</svg>', lambda _: svg, q['t'], flags=re.S)
        k.byt(q)
    for uid, svg in FORSTA.items():
        q = k.kopia(uid)
        q['t'] = re.sub(r'<svg.*?</svg>', lambda _: svg, q['t'], count=1, flags=re.S)
        for d in q.get('spelDelar') or []:
            if 'sträcka (m)' in d.get('t', ''):
                d['t'] = re.sub(r'<svg.*?</svg>', lambda _: svg, d['t'], count=1, flags=re.S)
        k.byt(q)
    for uid, (a, b) in TEXT.items():
        q = k.kopia(uid)
        assert a in q['t'] or b in q['t'], uid
        q['t'] = q['t'].replace(a, b)
        k.byt(q)
    for uid in UTAN:
        q = k.kopia(uid)
        q['t'] = re.sub(r'<span class="fig[^"]*">\s*<svg.*?</svg>\s*</span>', '', q['t'], flags=re.S)
        assert '<svg' not in q['t'], uid
        k.byt(q)
    for uid in ('2.175', '2.180'):
        q = k.kopia(uid)
        q['t'] = q['t'].replace('>y=f</text>', '>y = f(x)</text>')
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
