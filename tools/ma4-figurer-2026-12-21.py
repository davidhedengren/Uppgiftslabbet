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
}
NYA = {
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
    '3.59': 'Vasens ytterkant och innerkant för 0 ≤ x ≤ 4.',
    '3.80': 'Triangeln mellan linjen y = 2 − x och koordinataxlarna.',
    '3.108': 'Parabeln y = x², linjen y = 4 och rotationsaxeln y = 5.',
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
    # Samma uppgift som 2.101
    '2.454': [(r'\(\sqrt{1+x^2}\) till \(1/(2\sqrt{1+x^2})\). Förklara exakt vilket', r'\((x^2+3)^5\) till \(5(x^2+3)^4\). Förklara vilket')],
    '2.417': [(r'f\prime(0)', "f'(0)")],
    '2.418': [(r'f\prime(0)', "f'(0)")],
    '2.419': [(r'f\prime(', "f'(")],
    '2.727': [('bestäm ungefär var grafen har tangentlutningen', 'bestäm var tangenten till grafen har lutningen')],
    '2.262': [(r'\(x=e\)', r'\(x=e^2\)')],
    '4.418': [('Bestäm z om', r'Bestäm alla komplexa tal \(z\) som uppfyller')],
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
        k.byt(q)
    k.spara('--skriv' in sys.argv)


if __name__ == '__main__':
    main()
