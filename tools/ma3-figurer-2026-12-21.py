r"""Ma3c: nya grafer i 3.363 och 3.511 (kvalitetslyftet fas 5, 2026-12-21).

3.363: derivatagrafen slutade i nollstället x = 3, så det syntes inte att derivatan blir positiv efteråt.
3.511: den tredje extrempunkten, vid x ≈ 2,2, låg utanför bilden.
Rond 19: tolv figurer med saknade eller krockande namn, fel axlar eller fel form, och ordet mur i 3.567.

  python -X utf8 tools/ma3-figurer-2026-12-21.py [--skriv]
"""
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
    ut = []
    for i in range(round((xr[1] - xr[0]) / xsteg) + 1):
        x = xr[0] + i * xsteg
        ut += [f'<line x1="{X(x)}" y1="{O}" x2="{X(x)}" y2="{N}" stroke="#E4E3E6"/>',
               ord_(X(x), N + 17, str(x).replace('-', '−'), '#6B6670', storlek=12)]
    for i in range(round((yr[1] - yr[0]) / ysteg) + 1):
        y = yr[0] + i * ysteg
        ut += [f'<line x1="{V}" y1="{Y(y)}" x2="{H}" y2="{Y(y)}" stroke="#E4E3E6"/>',
               ord_(V - 7, Y(y) + 4, str(y).replace('-', '−'), '#6B6670', 'end', storlek=12)]
    if fyll:
        ut.append(f'<path d="{bana(fyll)} Z" fill="#2D70B3" fill-opacity="0.15"/>')
    ut += [f'<line x1="{V}" y1="{Y(max(0, yr[0]))}" x2="{H}" y2="{Y(max(0, yr[0]))}" stroke="#2B2527" stroke-width="1.5"/>',
           f'<line x1="{X(0)}" y1="{O}" x2="{X(0)}" y2="{N}" stroke="#2B2527" stroke-width="1.5"/>']
    en = len(xnamn) == 1
    ut.append(ord_(H + 10, Y(0) + 4, xnamn, kursiv=True) if en else ord_(H, N + 34, xnamn, ankare='end'))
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
TEXT = {'3.567': ('>vägg</text>', '>mur</text>')}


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
