"""Ma4, Area mellan kurvor, nivå 3. Tio uppgifter på träningsnivå 3 (2026-12-07).

Området hade många nivå 3-kort av samma slag (två parabler eller en parabel och en linje). Här: ett område under två
kurvor där den övre gränsen byter (roten ur x och en linje), en cyklists största försprång före en buss, området mellan en
parabel, dess tangent och y-axeln, \\(e^x\\) och \\(e^{-x}\\), \\(4/x\\) och en linje (logaritm i svaret), solcellernas
överskott en solig dag, vattnet i ett dike, parametern \\(a\\) när arean är given, \\(\\sin x\\) mot en linje genom origo och
ett felresonemang där integralen blir 0 fast arean inte är det.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, text
from .hjalp import M, Num, P, S, U, nara
from .ma4_areor_mellan_kurvor import med_skugga

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 4, ['2c'], 'areor_mellan_kurvor'
F = 'Area mellan kurvor med integral'
AREA = 'Area mellan kurvor: \\(A=\\displaystyle\\int_a^b\\big(f(x)-g(x)\\big)\\,dx\\) där \\(f(x)\\ge g(x)\\)'
GRA = '#4a5b6a'


def integral(f, a, b, n=40000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


# ------------------------------------------------------------------ kontroller
nara(integral(lambda x: min(x ** 0.5, 2 - x), 0, 2), 7 / 6, 1e-6)
nara(integral(lambda t: 6 - t * t / 6, 0, 6), 24, 1e-6)
assert all(6 - t * t / 6 < 0 for t in (6.5, 7, 8))  # efter t = 6 knappar bussen in
nara(integral(lambda x: x * x + 1 - 2 * x, 0, 1), 1 / 3, 1e-9)
EXP = math.e + 1 / math.e - 2
nara(integral(lambda x: math.exp(x) - math.exp(-x), 0, 1), EXP, 1e-8)
LN = 7.5 - 8 * math.log(2)
nara(integral(lambda x: 5 - x - 4 / x, 1, 4), LN, 1e-8)
assert all(5 - x - 4 / x > 0 for x in (1.5, 2, 3, 3.9))
nara(integral(lambda t: 5 - 0.2 * (t - 12) ** 2 - 3.2, 9, 15), 7.2, 1e-8)
nara(integral(lambda x: -1.5 - (x * x / 6 - 3), -3, 3) * 50, 300, 1e-6)
nara(integral(lambda x: 9 - x * x, -3, 3), 36, 1e-6)
SIN = 1 - math.pi / 4
nara(integral(lambda x: math.sin(x) - 2 * x / math.pi, 0, math.pi / 2), SIN, 1e-8)
nara(integral(lambda x: 4 * x - x * x, 0, 6), 0, 1e-6)
nara(integral(lambda x: abs(4 * x - x * x), 0, 6), 64 / 3, 1e-6)


# ------------------------------------------------------------------ figurer
def inom(f, lo, hi):
    return lambda x: (lambda y: y if lo <= y <= hi else None)(f(x))


def xmarken(X, Y, y0, varden):
    """x-värden under axeln med små streck, utan stödlinjer genom det skuggade området."""
    return ''.join(linje((X(v), Y(0) - 4), (X(v), Y(0) + 4), INK, 1.4) + text(X(v), Y(0) + 18, s, 13, 'middle', GRA)
                   for v, s in varden)


def fig_rot_linje():
    return med_skugga(400, 230, 0, 2.8, -0.3, 2.1,
                      [(lambda x: x ** 0.5 if x >= 0 else None, BLA), (lambda x: 2 - x if x <= 2.28 else None, ROD)],
                      [], [(1, '1')],
                      lambda x: min(x ** 0.5, 2 - x), lambda x: 0, 0, 2,
                      'Området mellan x-axeln och kurvorna y = roten ur x och y = 2 − x. Kurvorna skär varandra i '
                      'punkten (1, 1), och linjen når x-axeln vid x = 2.',
                      extra2=lambda X, Y: xmarken(X, Y, -0.3, [(1, '1'), (2, '2')])
                      + text(X(2.7), Y(1.75), 'y = √x', 14, 'end', BLA, True)
                      + text(X(1.55), Y(0.6), 'y = 2 − x', 14, 'start', ROD, True))


def fig_buss():
    return med_skugga(420, 240, 0, 8, 0, 10, [(lambda t: 6, BLA), (inom(lambda t: t * t / 6, 0, 10), ROD)],
                      [(2, '2'), (4, '4'), (6, '6')], [(2, '2'), (4, '4'), (6, '6'), (8, '8')],
                      lambda t: 6, lambda t: t * t / 6, 0, 6,
                      'Hastighetsgrafer. Cyklisten har den konstanta farten 6 meter per sekund. Bussens fart är t²/6 '
                      'och når 6 meter per sekund efter 6 sekunder.',
                      xnamn='t (s)', ynamn='v (m/s)',
                      extra2=lambda X, Y: text(X(0.3), Y(6) - 8, 'cyklist', 14, 'start', BLA, True)
                      + text(X(7.1), Y(9.2), 'buss', 14, 'end', ROD, True), marg=(48, 24, 22, 34))


def fig_tangent():
    return med_skugga(400, 240, -0.6, 2.4, -0.6, 4.6,
                      [(inom(lambda x: x * x + 1, -1, 4.6), BLA), (inom(lambda x: 2 * x, -0.6, 4.6), ROD)],
                      [], [(2, '2'), (3, '3'), (4, '4')],
                      lambda x: x * x + 1, lambda x: 2 * x, 0, 1,
                      'Parabeln y = x² + 1 och dess tangent i punkten där x = 1. Området mellan parabeln, tangenten och '
                      'y-axeln är skuggat.',
                      extra2=lambda X, Y: xmarken(X, Y, -0.6, [(1, '1'), (2, '2')])
                      + f'<circle cx="{X(1):.1f}" cy="{Y(2):.1f}" r="4.5" fill="{BLA}"/>'
                      + text(X(1.45), Y(3.5), 'y = x² + 1', 14, 'end', BLA, True)
                      + text(X(2.35), Y(3.2), 'tangent', 14, 'end', ROD, True))


def fig_exp():
    return med_skugga(400, 240, -1.6, 1.6, -0.3, 3.4,
                      [(inom(math.exp, -0.3, 3.4), BLA), (lambda x: math.exp(-x) if -1.22 <= x <= 1.45 else None, ROD)],
                      [], [(2, '2'), (3, '3')],
                      math.exp, lambda x: math.exp(-x), 0, 1,
                      'Kurvorna y = e upphöjt till x och y = e upphöjt till minus x. Området mellan dem från x = 0 till '
                      'x = 1 är skuggat.',
                      extra2=lambda X, Y: xmarken(X, Y, -0.3, [(-1, '−1'), (1, '1')])
                      + linje((X(1), Y(-0.15)), (X(1), Y(3.3)), INK, 1.6, '6 4')
                      + text(X(1) - 6, Y(3.2), 'x = 1', 14, 'end', INK, True)
                      + text(X(0.45), Y(2.6), 'y = eˣ', 14, 'end', BLA, True)
                      + text(X(-0.75), Y(2.55), 'y = e⁻ˣ', 14, 'start', ROD, True))


def fig_hyperbel():
    return med_skugga(400, 240, -0.3, 5.6, -0.3, 5.6,
                      [(lambda x: 4 / x if x > 0.7 else None, BLA), (inom(lambda x: 5 - x, -0.3, 5.6), ROD)],
                      [], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                      lambda x: 5 - x, lambda x: 4 / x, 1, 4,
                      'Kurvan y = 4/x och linjen y = 5 − x. De skär varandra i två punkter, och området mellan dem '
                      'är skuggat.',
                      extra2=lambda X, Y: xmarken(X, Y, -0.3, [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])
                      + text(X(5.5), Y(1.25), 'y = 4/x', 14, 'end', BLA, True)
                      + text(X(1.3), Y(4.6), 'y = 5 − x', 14, 'start', ROD, True))


def fig_solceller():
    return med_skugga(430, 250, 6, 19.6, 0, 6,
                      [(lambda t: (lambda p: p if p >= 0 else None)(5 - 0.2 * (t - 12) ** 2), GRON), (lambda t: 3.2, ROD)],
                      [], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      lambda t: 5 - 0.2 * (t - 12) ** 2, lambda t: 3.2, 9, 15,
                      'Solcellernas effekt som funktion av klockslaget och husets förbrukning 3,2 kilowatt. Området där '
                      'solcellerna ger mer än huset använder är skuggat.',
                      xnamn='t (h)', ynamn='P (kW)',
                      extra2=lambda X, Y: text(X(19.5), Y(3.2) + 24, 'huset 3,2 kW', 14, 'end', ROD, True)
                      + text(X(6.4), Y(4.55), 'solceller', 14, 'start', GRON, True)
                      + xmarken(X, Y, 0, [(8, '8'), (10, '10'), (12, '12'), (14, '14'), (16, '16')]), marg=(48, 24, 22, 34))


def fig_dike():
    def extra(X, Y):
        mark = linje((X(-6), Y(0)), (X(6), Y(0)), '#7a5a2f', 3)
        vatten = linje((X(-3), Y(-1.5)), (X(3), Y(-1.5)), '#2b6cb0', 2.4)
        return (mark + vatten + text(X(-6.3), Y(0) - 8, 'mark', 14, 'start', '#7a5a2f', True)
                + text(X(3.3), Y(-1.5) + 5, 'vattenyta', 14, 'start', '#2b6cb0', True)
                + text(X(2.0), Y(-2.75), 'dikets botten', 13, 'start', BLA, True)
                + xmarken(X, Y, -3.6, [(-3, '−3'), (3, '3')]))
    s = med_skugga(420, 230, -6.5, 6.5, -3.6, 0.9, [(inom(lambda x: x * x / 6 - 3, -3.6, 0), BLA)],
                   [], [(-1, '−1'), (-2, '−2')],
                   lambda x: -1.5, lambda x: x * x / 6 - 3, -3, 3,
                   'Dikets tvärsnitt. Botten följer kurvan y = x²/6 − 3, markytan är y = 0 och vattenytan är y = −1,5. '
                   'Vattnet är skuggat. Måtten är i meter.',
                   xnamn='x (m)', ynamn='y (m)', extra2=extra)
    return s


def fig_parameter():
    return med_skugga(380, 230, -4.5, 4.5, -1, 12, [(inom(lambda x: x * x, -1, 12), BLA), (lambda x: 9, ROD)],
                      [], [],
                      lambda x: 9, lambda x: x * x, -3, 3,
                      'Parabeln y = x² och en linje y = a som skär den i två punkter. Området mellan dem är skuggat.',
                      extra2=lambda X, Y: text(X(4.4), Y(9) - 8, 'y = a', 14, 'end', ROD, True)
                      + text(X(-3.6), Y(11.3), 'y = x²', 14, 'end', BLA, True))


def fig_sinus():
    p = math.pi
    return med_skugga(410, 240, 0, 3.4, -0.4, 1.4,
                      [(lambda x: math.sin(x) if x <= p + 0.02 else None, BLA), (inom(lambda x: 2 * x / p, -0.4, 1.4), ROD)],
                      [], [(1, '1')],
                      math.sin, lambda x: 2 * x / p, 0, p / 2,
                      'Kurvan y = sin x och linjen y = 2x/π. De skär varandra i origo och där x = π/2. Området mellan '
                      'dem är skuggat.',
                      extra2=lambda X, Y: xmarken(X, Y, -0.4, [(p / 2, 'π/2'), (p, 'π')])
                      + linje((X(p / 2), Y(0)), (X(p / 2), Y(1)), INK, 1.2, '4 4')
                      + text(X(2.4), Y(0.8), 'y = sin x', 14, 'start', BLA, True)
                      + text(X(2.3), Y(1.28), 'y = 2x/π', 14, 'start', ROD, True))


def fig_elsa():
    def skugg2(X, Y):
        pts = [f'{X(4 + 2 * i / 60):.1f},{Y((4 + 2 * i / 60) ** 2):.1f}' for i in range(61)]
        pts += [f'{X(4 + 2 * i / 60):.1f},{Y(4 * (4 + 2 * i / 60)):.1f}' for i in range(60, -1, -1)]
        return f'<polygon points="{" ".join(pts)}" fill="#f6d3cf" fill-opacity="0.9" stroke="none"/>'
    return med_skugga(400, 250, -0.4, 6.8, -2, 37, [(inom(lambda x: x * x, -2, 37), BLA), (inom(lambda x: 4 * x, -2, 37), ROD)],
                      [], [(8, '8'), (16, '16'), (24, '24'), (32, '32')],
                      lambda x: 4 * x, lambda x: x * x, 0, 4,
                      'Parabeln y = x² och linjen y = 4x för x från 0 till 6. De skär varandra där x = 4. Mellan 0 och 4 '
                      'ligger linjen överst och mellan 4 och 6 ligger parabeln överst. Båda delarna är skuggade.',
                      extra2=lambda X, Y: skugg2(X, Y) + xmarken(X, Y, -2, [(2, '2'), (4, '4'), (6, '6')])
                      + text(X(6.75), Y(18.5), 'y = 4x', 14, 'end', ROD, True)
                      + text(X(5.55), Y(34), 'y = x²', 14, 'end', BLA, True))


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('område under två kurvor där övre gränsen byter', F,
      '<p>Ett område begränsas av kurvan \\(y=\\sqrt x\\), linjen \\(y=2-x\\) och x-axeln.</p>{FIG}<p>Bestäm områdets area.</p>',
      Num('7/6', None, 0.005),
      [S('Skärningspunkter', P('Figuren visar att kurvan och linjen skär varandra där \\(x=1\\). Kontroll: \\(\\sqrt1=1\\) och \\(2-1=1\\).'),
         P('Linjen når x-axeln där \\(2-x=0\\), alltså vid \\(x=2\\).')),
       S('Den övre gränsen byter vid \\(x=1\\)',
         P('Från \\(x=0\\) till \\(x=1\\) är området under kurvan \\(y=\\sqrt x\\). Från \\(x=1\\) till \\(x=2\\) är det under linjen. Dela därför arean i två integraler.'),
         M('A=\\int_0^1\\sqrt x\\,dx+\\int_1^2\\big(2-x\\big)\\,dx')),
       S('Primitiv funktion till \\(\\sqrt x=x^{1/2}\\): \\(\\dfrac23x^{3/2}\\)', M('\\int_0^1\\sqrt x\\,dx=\\left[\\frac23x^{3/2}\\right]_0^1=\\frac23')),
       S('Primitiv funktion till \\(2-x\\): \\(2x-\\dfrac{x^2}{2}\\)',
         M('\\int_1^2\\big(2-x\\big)\\,dx=\\left[2x-\\frac{x^2}{2}\\right]_1^2'), M('=(4-2)-\\left(2-\\frac12\\right)=\\frac12'),
         P('Det är en triangel med basen 1 och höjden 1, så \\(\\frac{1\\cdot1}{2}=\\frac12\\) stämmer.')),
       S('Lägg ihop delarna', M('A=\\frac23+\\frac12=\\frac76\\approx1{,}17'))],
      'Arean är \\(\\dfrac76\\approx1{,}17\\) areaenheter.',
      'Vilken kurva är områdets övre gräns? Den byter någonstans, och där får du dela upp integralen.', 3,
      fig_rot_linje(), raknare=False, formaga=('procedur', 'problemlösning'), niva='C', poang='0/1/0'),
    U('cyklistens största försprång före en buss', F,
      '<p>En cyklist med den konstanta farten 6 m/s passerar en buss i samma ögonblick som bussen startar från en hållplats. '
      'Bussens fart är \\(v=\\dfrac{t^2}{6}\\) m/s, där \\(t\\) är tiden i sekunder efter starten.</p>{FIG}'
      '<p>Hur långt före bussen är cyklisten som mest?</p>',
      Num(24, 'm', 0.05),
      [S('Givet och sökt', P('Cyklisten: \\(v=6\\) m/s. Bussen: \\(v=\\dfrac{t^2}{6}\\) m/s. Båda startar vid samma plats när \\(t=0\\). Sökt: det största avståndet mellan dem.')),
       S('Försprånget växer så länge cyklisten är snabbast', P('Avståndet ökar när cyklisten kör fortare än bussen och minskar när bussen kör fortast. Det största försprånget är alltså när farterna är lika.'),
         M('\\frac{t^2}{6}=6\\ \\Rightarrow\\ t^2=36\\ \\Rightarrow\\ t=6\\ \\text{s}')),
       S('Skillnaden i sträcka är arean mellan hastighetsgraferna: \\(\\Delta s=\\displaystyle\\int_0^6\\big(v_{\\text{cykel}}-v_{\\text{buss}}\\big)\\,dt\\)',
         M('\\Delta s=\\int_0^6\\left(6-\\frac{t^2}{6}\\right)dt')),
       S('Primitiv funktion: \\(6t-\\dfrac{t^3}{18}\\)', M('\\Delta s=\\left[6t-\\frac{t^3}{18}\\right]_0^6=36-\\frac{216}{18}'), M('\\Delta s=36-12=24\\ \\text{m}'))],
      'Cyklisten är som mest 24 m före bussen.',
      'När slutar försprånget att växa? Jämför farterna.', 3,
      fig_buss(), raknare=True, formaga=('modellering', 'resonemang'), niva='C', poang='0/1/0'),
    U('parabeln, tangenten och y-axeln', F,
      '<p>Tangenten till kurvan \\(y=x^2+1\\) i punkten där \\(x=1\\), kurvan och y-axeln begränsar ett område.</p>{FIG}'
      '<p>Bestäm områdets area.</p>',
      Num('1/3', None, 0.005),
      [S('Tangentens lutning är derivatan: \\(f\'(x)=2x\\) med \\(f(x)=x^2+1\\)', M('k=f\'(1)=2\\cdot1=2'), P('Punkten på kurvan är \\((1,\\ 1^2+1)=(1,\\ 2)\\).')),
       S('Tangentens ekvation: \\(y=kx+m\\)', M('2=2\\cdot1+m\\ \\Rightarrow\\ m=0'), M('y=2x')),
       S(AREA, P('Parabeln ligger ovanför tangenten. Området går från y-axeln, \\(x=0\\), till tangeringspunkten, \\(x=1\\).'),
         M('A=\\int_0^1\\big(x^2+1-2x\\big)\\,dx')),
       S('Primitiv funktion: \\(\\dfrac{x^3}{3}-x^2+x\\)', M('A=\\left[\\frac{x^3}{3}-x^2+x\\right]_0^1=\\frac13-1+1=\\frac13'))],
      'Arean är \\(\\dfrac13\\) areaenhet.',
      'Ta först fram tangentens ekvation med derivatan. Vilken graf ligger sedan överst?', 3,
      fig_tangent(), raknare=False, formaga=('procedur', 'problemlösning'), niva='C', poang='0/1/0'),
    U('e upphöjt till x och e upphöjt till minus x', F,
      '<p>Kurvorna \\(y=e^x\\) och \\(y=e^{-x}\\) och linjen \\(x=1\\) begränsar ett område.</p>{FIG}<p>Bestäm områdets area.</p>',
      Num(round(EXP, 6), None, 0.005),
      [S('Skärningspunkt: \\(e^x=e^{-x}\\)', M('e^{2x}=1\\ \\Rightarrow\\ x=0'), P('Området går alltså från \\(x=0\\) till linjen \\(x=1\\).')),
       S(AREA, P('För \\(x&gt;0\\) är \\(e^x&gt;1&gt;e^{-x}\\), så \\(y=e^x\\) ligger överst.'), M('A=\\int_0^1\\big(e^x-e^{-x}\\big)\\,dx')),
       S('Primitiva funktioner: \\(e^x\\) och \\(-e^{-x}\\)', M('A=\\big[e^x+e^{-x}\\big]_0^1=\\left(e+\\frac1e\\right)-(1+1)')),
       S('Svar', M('A=e+\\frac{1}{e}-2\\approx1{,}086'))],
      'Arean är \\(e+\\dfrac{1}{e}-2\\approx1{,}09\\) areaenheter.',
      'Var skär kurvorna varandra? Tänk på att en primitiv funktion till \\(e^{-x}\\) har ett minustecken.', 3,
      fig_exp(), raknare=True, formaga=('procedur',), niva='C', poang='0/1/0'),
    U('kurvan 4/x och en linje', F,
      '<p>Kurvan \\(y=\\dfrac4x\\) och linjen \\(y=5-x\\) begränsar ett område.</p>{FIG}<p>Bestäm områdets area.</p>',
      Num('15/2-8*ln(2)', None, 0.005),
      [S('Skärningspunkter: \\(\\dfrac4x=5-x\\)', P('Multiplicera med \\(x\\) och skriv på normalform.'), M('4=5x-x^2\\ \\Rightarrow\\ x^2-5x+4=0'),
         P('Figuren visar skärningarna vid \\(x=1\\) och \\(x=4\\).')),
       S('Kontroll med pq-formeln: \\(x=-\\dfrac p2\\pm\\sqrt{\\left(\\dfrac p2\\right)^2-q}\\)',
         M('x=\\frac52\\pm\\sqrt{\\frac{25}{4}-4}=\\frac52\\pm\\frac32'), M('x_1=1,\\qquad x_2=4')),
       S(AREA, P('Linjen ligger överst, till exempel är \\(5-2=3&gt;\\frac42=2\\).'), M('A=\\int_1^4\\left(5-x-\\frac4x\\right)dx')),
       S('Primitiv funktion: \\(5x-\\dfrac{x^2}{2}-4\\ln x\\)',
         M('A=\\left(20-8-4\\ln4\\right)-\\left(5-\\frac12-0\\right)'), M('A=\\frac{15}{2}-4\\ln4=\\frac{15}{2}-8\\ln2\\approx1{,}95'))],
      'Arean är \\(\\dfrac{15}{2}-8\\ln2\\approx1{,}95\\) areaenheter.',
      'Börja med skärningspunkterna. Vilken primitiv funktion har \\(\\dfrac1x\\)?', 3,
      fig_hyperbel(), raknare=True, formaga=('procedur',), niva='C', poang='0/1/0'),
    U('solcellernas överskott en solig dag', F,
      '<p>En villa har solceller. En solig dag ger de effekten \\(P(t)=5-0{,}2(t-12)^2\\) kW, där \\(t\\) är klockslaget i timmar. '
      'Huset använder hela tiden 3,2 kW. När solcellerna ger mer än huset använder säljs överskottet.</p>{FIG}'
      '<p>Hur mycket energi säljs den dagen?</p>',
      Num(7.2, 'kWh', 0.05),
      [S('Givet och sökt', P('Solcellerna: \\(P(t)=5-0{,}2(t-12)^2\\) kW. Huset: 3,2 kW. Sökt: energin under den tid då solcellerna ger mer än 3,2 kW.')),
       S('När är \\(P(t)&gt;3{,}2\\)?', M('5-0{,}2(t-12)^2=3{,}2\\ \\Rightarrow\\ (t-12)^2=9'), M('t-12=\\pm3\\ \\Rightarrow\\ t=9\\ \\text{eller}\\ t=15'),
         P('Överskottet finns mellan klockan 9 och 15, som i figuren.')),
       S('Energi är arean under effektgrafen: \\(E=\\displaystyle\\int P\\,dt\\)', P('Det sålda är arean mellan solcellernas graf och husets linje.'),
         M('E=\\int_9^{15}\\big(5-0{,}2(t-12)^2-3{,}2\\big)\\,dt'), M('E=\\int_9^{15}\\big(1{,}8-0{,}2(t-12)^2\\big)\\,dt')),
       S('Primitiv funktion: \\(1{,}8t-\\dfrac{0{,}2(t-12)^3}{3}\\)',
         M('E=1{,}8\\cdot(15-9)-\\frac{0{,}2}{3}\\big(3^3-(-3)^3\\big)'), M('E=10{,}8-\\frac{0{,}2\\cdot54}{3}'), M('E=10{,}8-3{,}6=7{,}2\\ \\text{kWh}'))],
      'Det säljs 7,2 kWh.',
      'Mellan vilka klockslag ger solcellerna mer än 3,2 kW? Energin är arean under en effektgraf.', 3,
      fig_solceller(), raknare=True, formaga=('modellering', 'procedur'), niva='C', poang='0/1/0'),
    U('vattnet i ett dike', F,
      '<p>Ett dike är 50 m långt. I ett koordinatsystem med enheten meter följer dikets botten kurvan \\(y=\\dfrac{x^2}{6}-3\\), '
      'och markytan är \\(y=0\\). Vattenytan ligger vid \\(y=-1{,}5\\).</p>{FIG}<p>Hur många kubikmeter vatten finns i diket?</p>',
      Num(300, 'm³', 0.5),
      [S('Var möter vattenytan botten?', M('\\frac{x^2}{6}-3=-1{,}5\\ \\Rightarrow\\ x^2=9\\ \\Rightarrow\\ x=\\pm3')),
       S(AREA, P('Vattenytan ligger överst och botten underst.'),
         M('A=\\int_{-3}^{3}\\left(-1{,}5-\\Big(\\frac{x^2}{6}-3\\Big)\\right)dx'), M('A=\\int_{-3}^{3}\\left(1{,}5-\\frac{x^2}{6}\\right)dx')),
       S('Primitiv funktion: \\(1{,}5x-\\dfrac{x^3}{18}\\)', M('A=\\left(4{,}5-\\frac{27}{18}\\right)-\\left(-4{,}5+\\frac{27}{18}\\right)'), M('A=3+3=6\\ \\text{m}^2')),
       S('Volymen är tvärsnittsarean gånger längden: \\(V=A\\cdot l\\)', M('V=6\\cdot50=300\\ \\text{m}^3'))],
      'Det finns 300 m³ vatten i diket.',
      'Bestäm först arean av vattnets tvärsnitt. Var möter vattenytan botten?', 3,
      fig_dike(), raknare=True, formaga=('modellering', 'procedur'), niva='C', poang='0/1/0'),
    U('linjen y = a när arean är 36', F,
      '<p>Parabeln \\(y=x^2\\) och linjen \\(y=a\\), där \\(a&gt;0\\), begränsar ett område med arean 36 areaenheter.</p>{FIG}'
      '<p>Bestäm \\(a\\).</p>',
      Num(9),
      [S('Skärningspunkter: \\(x^2=a\\)', M('x=\\pm\\sqrt a')),
       S(AREA, P('Linjen ligger överst.'), M('A=\\int_{-\\sqrt a}^{\\sqrt a}\\big(a-x^2\\big)\\,dx')),
       S('Primitiv funktion: \\(ax-\\dfrac{x^3}{3}\\)',
         P('Området är symmetriskt kring y-axeln, så det räcker att räkna från 0 till \\(\\sqrt a\\) och ta dubbelt.'),
         M('A=2\\left(a\\sqrt a-\\frac{(\\sqrt a)^3}{3}\\right)'), M('A=2\\left(a\\sqrt a-\\frac{a\\sqrt a}{3}\\right)=\\frac43a\\sqrt a')),
       S('Sätt arean lika med 36', M('\\frac43a^{3/2}=36\\ \\Rightarrow\\ a^{3/2}=27'), M('a=27^{2/3}=\\big(\\sqrt[3]{27}\\big)^2=3^2=9')),
       S('Kontroll', M('\\frac43\\cdot9\\cdot\\sqrt9=\\frac43\\cdot27=36'))],
      '\\(a=9\\)',
      'Skärningspunkterna blir \\(\\pm\\sqrt a\\). Ställ upp arean som ett uttryck i \\(a\\) och sätt det lika med 36.', 3,
      fig_parameter(), raknare=False, formaga=('problemlösning', 'procedur'), niva='C', poang='0/1/0'),
    U('sinuskurvan och en linje genom origo', F,
      '<p>Kurvan \\(y=\\sin x\\) och linjen \\(y=\\dfrac{2x}{\\pi}\\) skär varandra i origo och i en punkt till där \\(x&gt;0\\). '
      'Mellan skärningspunkterna begränsar de ett område.</p>{FIG}<p>Bestäm områdets area.</p>',
      Num('1-pi/4', None, 0.005),
      [S('Den andra skärningspunkten', P('Figuren visar skärningen vid \\(x=\\dfrac\\pi2\\). Kontroll:'),
         M('\\sin\\frac\\pi2=1\\qquad\\text{och}\\qquad\\frac{2}{\\pi}\\cdot\\frac{\\pi}{2}=1')),
       S(AREA, P('Sinuskurvan ligger överst, till exempel är \\(\\sin\\frac\\pi6=0{,}5&gt;\\frac{2}{\\pi}\\cdot\\frac\\pi6=\\frac13\\).'),
         M('A=\\int_0^{\\pi/2}\\left(\\sin x-\\frac{2x}{\\pi}\\right)dx')),
       S('Primitiv funktion: \\(-\\cos x-\\dfrac{x^2}{\\pi}\\)',
         M('A=\\left(-\\cos\\frac\\pi2-\\frac{(\\pi/2)^2}{\\pi}\\right)-\\big(-\\cos0-0\\big)'), M('A=\\left(0-\\frac\\pi4\\right)+1')),
       S('Svar', M('A=1-\\frac\\pi4\\approx0{,}215'))],
      'Arean är \\(1-\\dfrac\\pi4\\approx0{,}21\\) areaenheter.',
      'Pröva \\(x=\\dfrac\\pi2\\) i båda funktionerna. Vilken graf ligger överst mellan skärningspunkterna?', 3,
      fig_sinus(), raknare=True, formaga=('procedur', 'resonemang'), niva='C', poang='0/1/0'),
    U('Elsas integral blir 0', F,
      '<p>Elsa ska bestämma arean mellan parabeln \\(y=x^2\\) och linjen \\(y=4x\\) för \\(0\\le x\\le6\\). Hon räknar</p>'
      '\\[\\int_0^6\\big(4x-x^2\\big)\\,dx=0\\]<p>och säger att arean är 0.</p>{FIG}'
      '<p>Förklara vad som är fel och bestäm arean.</p>',
      Num('64/3', None, 0.05),
      [S('Graferna byter plats vid skärningspunkten', M('x^2=4x\\ \\Rightarrow\\ x(x-4)=0'), M('x=0\\ \\text{eller}\\ x=4'),
         P('Mellan 0 och 4 ligger linjen överst, och mellan 4 och 6 ligger parabeln överst.')),
       S('Varför Elsa får 0', P('Mellan 4 och 6 är \\(4x-x^2\\) negativt. Där räknas arean med minustecken och tar ut den första delen. Integralen blir 0, men arean är inte 0.')),
       S(AREA + ' i varje del', M('A=\\int_0^4\\big(4x-x^2\\big)\\,dx+\\int_4^6\\big(x^2-4x\\big)\\,dx')),
       S('Primitiv funktion: \\(2x^2-\\dfrac{x^3}{3}\\)',
         M('\\int_0^4\\big(4x-x^2\\big)\\,dx=\\left[2x^2-\\frac{x^3}{3}\\right]_0^4'), M('=32-\\frac{64}{3}=\\frac{32}{3}'),
         M('\\int_4^6\\big(x^2-4x\\big)\\,dx=\\left[\\frac{x^3}{3}-2x^2\\right]_4^6'), M('=(72-72)-\\left(\\frac{64}{3}-32\\right)=\\frac{32}{3}')),
       S('Lägg ihop delarna', M('A=\\frac{32}{3}+\\frac{32}{3}=\\frac{64}{3}\\approx21{,}3'))],
      'Integralen är 0 eftersom delen där parabeln ligger överst räknas negativt. Arean är \\(\\dfrac{64}{3}\\approx21{,}3\\) areaenheter.',
      'Var skär graferna varandra? Vilken graf ligger överst på var sida om skärningspunkten?', 3,
      fig_elsa(), raknare=False, formaga=('resonemang', 'procedur'), niva='C', poang='0/1/0'),
]
