"""Påfyllnad Ma2 symmetrilinje_extrempunkt (8 december 2026), omgång 5 i den löpande Ma2-påfyllnaden.

Området hade 37 kort, nästan alla utan figur och flera med samma fråga (”nollställena 1 och 7, bestäm
symmetrilinjen” två gånger). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): symmetrilinje ur nollställen, graf, tabell och två punkter på samma höjd, extrempunkt ur toppform och ur
x² + px + q, största eller minsta värde (flerval), kast, vinst, rektangel med given omkrets, hage mot en vägg,
biljettpris, grafen som nuddar x-axeln, funktion ur minsta värde och två lika funktionsvärden, två tal med given
summa och en triangel under grafen. Alla svar räknas om här. Logg: agent/MA2_SYMMETRILINJE_2026-12-08.md.

  python tools/bygg-ma2-symmetrilinje-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, svg, rekt, tt, linje, ORA, ROD, GRA, INK  # noqa: E402

G = Omgang('symmetrilinje_extrempunkt', 2, K2ABC, 'ma2 symmetrilinje 2026-12-08')
K = G.K
FF, FN = 'Extrempunkt från funktionsformel', 'Extrempunkt från nollställen'
SYM = r'Symmetrilinjen ligger mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
PQ = r'Symmetrilinjen för \(x^2+px+q\) är \(x=-\frac p2\)'


def steg(a, b):
    s = 1 if b - a <= 12 else 2 if b - a <= 24 else 5 if b - a <= 60 else 10
    return range(math.ceil(a / s) * s, math.floor(b / s) * s + 1, s)


def graf(f, x0, x1, y0, y1, label, a=None, b=None, extra=None, punkter=(), xl='x', yl='y'):
    Pl = Plot(x0, x1, y0, y1, W=380, H=290).axlar(xt=steg(math.ceil(x0), math.floor(x1)), yt=steg(math.ceil(y0), math.floor(y1)),
                                                 xlabel=xl, ylabel=yl)
    if extra:
        extra(Pl)
    Pl.kurva(f, a, b)
    for x, y, s, dx, dy, anc in punkter:
        Pl.punkt(x, y, s, dx, dy, ORA, anc)
    return Pl.svg(label)


def ok(f, *par):
    for x, y in par:
        assert abs(f(x) - y) < 1e-9, (x, f(x), y)


def minpunkt(f, a, b, n=100000, storst=False):
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    x = (max if storst else min)(xs, key=f)
    return round(x, 3), round(f(x), 6)


def bygg():
    # ================================================================== nivå 1
    f = lambda x: 0.25 * (x + 8) * (x - 2)  # noqa: E731
    K(FN, 1, p(r'Figuren visar grafen till en andragradsfunktion.')
      + graf(f, -9.6, 3.6, -8, 4, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = −8 och x = 2')
      + p('Bestäm grafens symmetrilinje.'),
      [li('Läs av nollställena', p(r'Grafen skär \(x\)-axeln där \(x=-8\) och \(x=2\).')),
       li(SYM, mt(r'x=\frac{-8+2}{2}=\frac{-6}{2}=-3'))],
      r'Symmetrilinjen är \(x=-3\).', r'Var skär grafen \(x\)-axeln? Symmetrilinjen ligger lika långt från båda punkterna.', -3,
      formaga=('begrepp',))

    K(FF, 1, p(r'Bestäm koordinaterna för minimipunkten till \(g(x)=(x-5)^2+1\).'),
      [li(r'\((x-5)^2\ge0\), och kvadraten är 0 när \(x=5\)', p(r'Då är \(g(x)\) så litet som möjligt: \(g(5)=0+1=1\).')),
       li('Minimipunkten', p(r'\((5,\ 1)\)'))],
      r'Minimipunkten är \((5,\ 1)\).', r'För vilket \(x\) blir parentesen noll? Vad blir \(g(x)\) då?', None, formaga=('procedur',))
    ordnad(G.U[-1], [5, 1], ['x', 'y'])

    f = lambda x: 6 - (x + 1) ** 2  # noqa: E731
    q = K(FF, 1, p(r'Funktionen är \(f(x)=6-(x+1)^2\). Vilken punkt på grafen ligger högst?'),
          [li(r'Det som dras bort, \((x+1)^2\), är aldrig negativt', p(r'\(f(x)\) blir störst när \((x+1)^2=0\), det vill säga när \(x=-1\).')),
           li(r'Största värdet: \(f(-1)=6-0=6\)', p(r'Den högsta punkten är maximipunkten \((-1,\ 6)\).'))],
          r'Maximipunkten \((-1,\ 6)\).', r'Vilket \(x\) gör att det som dras bort från 6 blir så litet som möjligt?', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-1, 6], ['x', 'y'])

    K(FN, 1, p(r'För en andragradsfunktion gäller \(f(1)=f(9)\). Bestäm grafens symmetrilinje.'),
      [li(r'\(f(1)=f(9)\): två \(x\)-värden med samma funktionsvärde ligger symmetriskt kring symmetrilinjen', mt(r'x=\frac{1+9}{2}=5'))],
      r'Symmetrilinjen är \(x=5\).', r'Punkterna \((1,\ f(1))\) och \((9,\ f(9))\) ligger på samma höjd. Var ligger linjen mitt emellan dem?', 5,
      formaga=('begrepp',))

    K(FF, 1, p(r'Bestäm symmetrilinjen för \(f(x)=x^2+14x-1\).'),
      [li(PQ, p(r'Här är \(p=14\).')),
       li('Sätt in', mt(r'x=-\frac{14}{2}=-7'))],
      r'Symmetrilinjen är \(x=-7\).', r'Formen är \(x^2+px+q\). Symmetrilinjen är samma tal som står först i pq-formeln.', -7,
      formaga=('procedur',))

    r = 'Ett största värde, 5.'
    K(FF, 1, p(r'Funktionen är \(f(x)=5-2x^2\). Vilket påstående stämmer?'),
      [li(r'Koefficienten framför \(x^2\) är \(-2\lt0\)', p('Parabeln vänder nedåt, så funktionen har ett största värde.')),
       li(r'\(2x^2\ge0\), så \(f(x)\le5\)', p(r'Det största värdet är \(f(0)=5\).'))],
      r, r'Vänder parabeln uppåt eller nedåt? Vad blir \(f(x)\) när \(x=0\)?', r, fmt='text', formaga=('begrepp',),
      alt=[('Ett minsta värde, 5.', r'Med \(-2x^2\) vänder parabeln nedåt. Funktionen har ett största värde, inget minsta.'),
           ('Ett största värde, −2.', r'\(-2\) är koefficienten framför \(x^2\), inte ett funktionsvärde.'),
           (r, None),
           ('Ett minsta värde, −2.', r'Parabeln vänder nedåt, och \(-2\) är en koefficient, inte ett värde.')])

    f = lambda x: (x - 4) ** 2 - 2  # noqa: E731
    xs = list(range(1, 7))
    K(FN, 1, p(r'Tabellen visar några värden för andragradsfunktionen \(f\).')
      + tabell([r'\(x\)'] + [str(x) for x in xs], [[r'\(f(x)\)'] + [str(f(x)).replace('-', '−') for x in xs]])
      + p('Bestäm funktionens minsta värde.'),
      [li('Leta efter lika funktionsvärden', p(r'\(f(3)=f(5)=-1\) och \(f(2)=f(6)=2\).')),
       li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{3+5}{2}=4\)', p(r'Där är \(f(4)=-2\).'))],
      r'Det minsta värdet är \(-2\).', r'Var är tabellen symmetrisk? Det minsta värdet finns på symmetrilinjen.', -2,
      formaga=('begrepp',))

    f = lambda x: -0.25 * (x - 10) ** 2 + 12  # noqa: E731
    ok(f, (4, 3), (16, 3))
    K(FN, 1, p(r'Figuren visar grafen till en andragradsfunktion. Punkterna \(A\) och \(B\) ligger på grafen, på samma höjd.')
      + graf(f, -0.8, 19, -2, 14, 'En nedåtvänd parabel med punkterna A där x = 4 och B där x = 16 på samma höjd',
             extra=lambda Pl: (Pl.streck(4, 3, 16, 3, GRA), Pl.streck(4, 0, 4, 3, GRA), Pl.streck(16, 0, 16, 3, GRA)),
             punkter=[(4, 3, 'A', -8, -8, 'end'), (16, 3, 'B', 8, -8, 'start')])
      + p('Bestäm grafens symmetrilinje.'),
      [li(r'\(A\) och \(B\) har samma \(y\)-värde', p(r'De ligger symmetriskt kring symmetrilinjen. \(A\) har \(x=4\) och \(B\) har \(x=16\).')),
       li(r'Mittpunkten: \(x=\frac{4+16}{2}\)', mt(r'x=\frac{20}{2}=10'))],
      r'Symmetrilinjen är \(x=10\).', r'Läs av \(x\)-koordinaterna för \(A\) och \(B\). Symmetrilinjen ligger mitt emellan.', 10,
      formaga=('begrepp',))

    f = lambda t: 21 - 5 * (t - 2) ** 2  # noqa: E731
    K(FF, 1, p(r'En boll kastas uppåt. Höjden är \(h(t)=21-5(t-2)^2\) meter, där \(t\) är tiden i sekunder efter kastet. '
               'Hur högt når bollen?'),
      [li(r'\(5(t-2)^2\ge0\), så \(h(t)\le21\)', p(r'Höjden är störst när \((t-2)^2=0\), det vill säga när \(t=2\).')),
       li(r'Största höjden: \(h(2)=21-0\)', p('Bollen når 21 m.'))],
      'Bollen når 21 m.', r'Det som dras bort från 21 kan aldrig vara negativt. När dras ingenting bort?', 21, enhet='m',
      formaga=('procedur', 'begrepp'))

    q = K(FF, 1, p(r'Bestäm koordinaterna för minimipunkten till \(f(x)=(x+4)^2\).'),
          [li(r'\((x+4)^2\ge0\) och är 0 när \(x=-4\)', p(r'Minsta värdet är \(f(-4)=0\).')),
           li('Minimipunkten', p(r'\((-4,\ 0)\). Grafen nuddar \(x\)-axeln där.'))],
          r'Minimipunkten är \((-4,\ 0)\).', r'När blir \((x+4)^2\) noll? Glöm inte tecknet.', None, formaga=('procedur',))
    ordnad(q, [-4, 0], ['x', 'y'])

    r = r'\(y\)-axeln'
    K(FN, 1, p(r'En andragradsfunktion har nollställena \(-3\) och \(3\). Vilken linje är grafens symmetrilinje?'),
      [li(SYM, mt(r'x=\frac{-3+3}{2}=0')),
       li(r'Linjen \(x=0\) är \(y\)-axeln', p(r'Grafen är symmetrisk kring \(y\)-axeln.'))],
      r, r'Symmetrilinjen ligger mitt emellan nollställena. Vilken linje har ekvationen \(x=0\)?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x\)-axeln', r'Symmetrilinjen för en andragradsfunktion går parallellt med \(y\)-axeln, aldrig längs \(x\)-axeln.'),
           (r'Linjen \(x=3\)', r'\(x=3\) går genom ett av nollställena, inte mitt emellan dem.'),
           (r, None),
           (r'Linjen \(y=3\)', r'En linje \(y=\ldots\) går parallellt med \(x\)-axeln och kan inte vara symmetrilinje.')])

    f = lambda x: x * x + 4 * x  # noqa: E731
    q = K(FF, 1, p(r'Figuren visar grafen till \(f(x)=x^2+4x\).')
          + graf(f, -5.6, 1.6, -5, 5, 'Grafen till f(x) = x² + 4x, en uppåtvänd parabel som skär x-axeln där x = −4 och x = 0')
          + p('Bestäm koordinaterna för minimipunkten.'),
          [li(r'Nollställena: \(x(x+4)=0\) ger \(x=0\) och \(x=-4\)', p(r'Symmetrilinjen är \(x=\frac{-4+0}{2}=-2\).')),
           li('Minsta värdet', mt(r'f(-2)=(-2)^2+4\cdot(-2)=4-8=-4')),
           li('Kontroll i figuren', p(r'Grafens lägsta punkt är \((-2,\ -4)\).'))],
          r'Minimipunkten är \((-2,\ -4)\).', r'Läs av grafens lägsta punkt, eller räkna: symmetrilinjen ligger mitt emellan nollställena.', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-2, -4], ['x', 'y'])

    # ================================================================== nivå 2
    f = lambda x: x * x + 2 * x + 9  # noqa: E731
    K(FF, 2, p(r'Bestäm det minsta värdet för \(f(x)=x^2+2x+9\).'),
      [li(PQ, mt(r'x=-\frac22=-1')),
       li('Sätt in i funktionen', mt(r'f(-1)=(-1)^2+2\cdot(-1)+9=1-2+9=8'))],
      r'Det minsta värdet är 8.', r'Bestäm först symmetrilinjen. Det minsta värdet är funktionsvärdet där.', 8, formaga=('procedur',))

    f = lambda x: -x * x + 6 * x - 4  # noqa: E731
    q = K(FF, 2, p(r'Bestäm koordinaterna för maximipunkten till \(f(x)=-x^2+6x-4\).'),
          [li(r'Bryt ut \(-1\): \(f(x)=-(x^2-6x+4)\)', p(r'Parentesen har symmetrilinjen \(x=-\frac{-6}{2}=3\), och den gäller också för \(f\).')),
           li('Största värdet', mt(r'f(3)=-9+18-4=5')),
           li('Maximipunkten', p(r'\((3,\ 5)\)'))],
          r'Maximipunkten är \((3,\ 5)\).', r'Bryt ut \(-1\) så att uttrycket får formen \(x^2+px+q\). Var ligger symmetrilinjen?', None,
          formaga=('procedur',))
    ordnad(q, [3, 5], ['x', 'y'])

    f = lambda x: 2 * x * x - 8 * x + 1  # noqa: E731
    q = K(FF, 2, p(r'Bestäm koordinaterna för minimipunkten till \(f(x)=2x^2-8x+1\).'),
          [li(r'Bryt ut 2 ur \(x\)-termerna: \(f(x)=2(x^2-4x)+1\)', p(r'\(x^2-4x\) har symmetrilinjen \(x=-\frac{-4}{2}=2\).')),
           li('Minsta värdet', mt(r'f(2)=2\cdot4-16+1=-7')),
           li('Minimipunkten', p(r'\((2,\ -7)\)'))],
          r'Minimipunkten är \((2,\ -7)\).', r'Faktorn 2 framför \(x^2\) flyttar inte symmetrilinjen. Bryt ut den och bestäm symmetrilinjen.', None,
          formaga=('procedur',))
    ordnad(q, [2, -7], ['x', 'y'])

    f = lambda x: (x + 3) * (x - 5)  # noqa: E731
    K(FN, 2, p(r'Bestäm det minsta värdet för \(f(x)=(x+3)(x-5)\).'),
      [li(r'Nollställena är \(x=-3\) och \(x=5\)', p(r'Varje parentes blir noll för sitt \(x\)-värde.')),
       li(SYM, mt(r'x=\frac{-3+5}{2}=1')),
       li('Sätt in', mt(r'f(1)=(1+3)(1-5)=4\cdot(-4)=-16'))],
      r'Det minsta värdet är \(-16\).', r'Läs av nollställena direkt ur parenteserna. Det minsta värdet finns mitt emellan dem.', -16,
      formaga=('procedur',))

    f = lambda x: -2 * (x - 1) * (x - 7)  # noqa: E731
    K(FN, 2, p(r'Bestäm det största värdet för \(f(x)=-2(x-1)(x-7)\).'),
      [li(r'Nollställena är \(x=1\) och \(x=7\)', p('Faktorn \\(-2\\) gör att parabeln vänder nedåt.')),
       li(SYM, mt(r'x=\frac{1+7}{2}=4')),
       li('Sätt in', mt(r'f(4)=-2\cdot3\cdot(-3)=18'))],
      r'Det största värdet är 18.', r'Var ligger nollställena? Det största värdet finns på symmetrilinjen.', 18, formaga=('procedur',))

    def rektangel():
        b = rekt(70, 40, 220, 120, '#e8f1f8', INK, 2, 0)
        b += tt(180, 182, 'x', 16, italic=True) + tt(310, 105, '10 − x', 16, 'start')
        return svg(400, 200, b, 'En rektangel med sidorna x och 10 − x')
    K(FN, 2, p(r'En rektangel har omkretsen 20 cm. Sidorna är \(x\) cm och \((10-x)\) cm.')
      + rektangel()
      + p('Hur stor area kan rektangeln få som störst?'),
      [li(r'Arean som funktion av \(x\): \(A(x)=x(10-x)\)', p(r'Nollställena är \(x=0\) och \(x=10\).')),
       li(SYM, mt(r'x=\frac{0+10}{2}=5')),
       li('Största arean', mt(r'A(5)=5\cdot5=25')),
       li('Svaret', p('Den största arean är 25 cm². Rektangeln är då en kvadrat.'))],
      'Största arean är 25 cm².', r'Skriv arean som en funktion av \(x\). När är den noll? Största värdet ligger mitt emellan.', 25,
      enhet='cm²', formaga=('problemlösning', 'procedur'))

    f = lambda x: x * x - 10 * x + 16  # noqa: E731
    K(FF, 2, p(r'Figuren visar grafen till \(f(x)=x^2+bx+16\) och dess symmetrilinje.')
      + graf(f, -0.8, 10.6, -10, 8, 'Grafen till en uppåtvänd parabel med den streckade symmetrilinjen x = 5',
             extra=lambda Pl: (Pl.streck(5, -10, 5, 8, ROD, 1.8, '7 5'), Pl.text(5.3, 6.6, 'x = 5', ROD, 14, 'start')))
      + p(r'Bestäm \(b\).'),
      [li(PQ, p(r'Här är \(p=b\), så \(-\frac b2=5\).')),
       li(r'Lös ut \(b\)', mt(r'b=-10')),
       li('Kontroll', p(r'\(f(x)=x^2-10x+16=(x-2)(x-8)\) har nollställena 2 och 8, och mitt emellan ligger 5.'))],
      r'\(b=-10\)', r'Symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac b2\). Sätt den lika med 5.', -10, formaga=('procedur', 'begrepp'))

    f = lambda x: -2 * x * x + 40 * x - 160  # noqa: E731
    K(FF, 2, p(r'Ett företags vinst är \(V(x)=-2x^2+40x-160\) tusen kronor när det tillverkar \(x\) tusen enheter. '
               'Hur stor är den största vinsten?'),
      [li(r'Bryt ut \(-2\): \(V(x)=-2(x^2-20x)-160\)', p(r'Symmetrilinjen är \(x=-\frac{-20}{2}=10\).')),
       li('Största vinsten', mt(r'V(10)=-200+400-160=40')),
       li('Svaret', p('Den största vinsten är 40 tusen kronor, när företaget tillverkar 10 000 enheter.'))],
      'Den största vinsten är 40 tusen kronor.', r'Vinsten är störst på symmetrilinjen. Bryt ut \(-2\) för att hitta den.', 40,
      kg='Svara i tusen kronor.', formaga=('procedur', 'problemlösning'))

    q = K(FN, 2, p(r'För en andragradsfunktion gäller \(f(0)=f(6)=-3\). Funktionens minsta värde är \(-12\).')
          + p('Bestäm koordinaterna för minimipunkten.'),
          [li(r'Samma funktionsvärde i \(x=0\) och \(x=6\)', p(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{0+6}{2}=3\).')),
           li(r'Minimipunkten ligger på symmetrilinjen', p(r'Den har \(x=3\), och \(y\)-koordinaten är det minsta värdet, \(-12\).'))],
          r'Minimipunkten är \((3,\ -12)\).', r'Var ligger symmetrilinjen när \(f(0)=f(6)\)? Minimipunkten ligger på den.', None,
          formaga=('begrepp', 'procedur'))
    ordnad(q, [3, -12], ['x', 'y'])

    r = r'\(f(x)=x^2-4\)'
    K(FF, 2, p(r'Vilken av funktionerna har sin minimipunkt på \(y\)-axeln?'),
      [li(r'Minimipunkten ligger på \(y\)-axeln när symmetrilinjen är \(x=0\)', p(r'\(x^2-4\) är minst när \(x=0\): minimipunkten \((0,\ -4)\).')),
       li('De andra funktionerna', p(r'\((x-4)^2\) har minimipunkten \((4,\ 0)\), \(x^2-4x\) har \((2,\ -4)\) och \((x+4)^2\) har \((-4,\ 0)\).'))],
      r, r'Bestäm symmetrilinjen för varje funktion. Vilken har \(x=0\)?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=(x-4)^2\)', r'Minimipunkten är \((4,\ 0)\), som ligger på \(x\)-axeln.'),
           (r'\(f(x)=x^2-4x\)', r'Symmetrilinjen är \(x=2\), så minimipunkten ligger inte på \(y\)-axeln.'),
           (r, None),
           (r'\(f(x)=(x+4)^2\)', r'Minimipunkten är \((-4,\ 0)\), till vänster om \(y\)-axeln.')])

    # ================================================================== nivå 3
    f = lambda x: x * x - 8 * x + 7  # noqa: E731
    K(FF, 3, p(r'Funktionen \(f(x)=x^2+bx+7\) har sin minimipunkt där \(x=4\). Bestäm funktionens minsta värde.'),
      [li(PQ, al(r'-\frac b2=4', r'b=-8')),
       li('Minsta värdet', mt(r'f(4)=16-32+7=-9'))],
      r'Det minsta värdet är \(-9\).', r'Använd att symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac b2\). Bestäm \(b\) först.', -9,
      formaga=('procedur', 'problemlösning'))

    f = lambda x: -0.05 * x * (x - 40)  # noqa: E731

    def utan_hojdskala(f, extra):
        # Höjdaxeln saknar skala, annars kan svaret läsas av i figuren.
        Pl = Plot(-2, 46, -4, 25, W=380, H=290).axlar(xt=range(0, 46, 5), yt=(), xlabel='x (m)', ylabel='y (m)')
        extra(Pl)
        Pl.kurva(f, 0, 40)
        return Pl.svg('Bollens bana, en nedåtvänd parabel från origo till marken där x = 40. Höjdaxeln har ingen skala')

    def mark(Pl):
        Pl.streck(-2, 0, 46, 0, '#8a6d3b', 3, None)
    K(FN, 3, p(r'En fotboll sparkas från marken. Bollens bana följer \(y=-0{,}05x(x-40)\), där \(y\) m är höjden när bollen har '
               r'kommit \(x\) m i sidled.')
      + utan_hojdskala(f, mark)
      + p('Hur högt når bollen?'),
      [li(r'Nollställena är \(x=0\) och \(x=40\)', p('Där är bollen på marken.')),
       li(SYM, mt(r'x=\frac{0+40}{2}=20')),
       li('Största höjden', mt(r'y(20)=-0{,}05\cdot20\cdot(20-40)=-0{,}05\cdot20\cdot(-20)=20')),
       li('Svaret', p('Bollen når 20 m.'))],
      'Bollen når 20 m.', r'Var landar bollen? Den högsta punkten ligger mitt emellan start och landning.', 20, enhet='m',
      formaga=('procedur', 'problemlösning'))

    f = lambda x: 3 * (x + 1) * (x - 5)  # noqa: E731
    ok(f, (0, -15), (2, -27))
    K(FN, 3, p(r'En andragradsfunktion har nollställena \(-1\) och 5, och \(f(0)=-15\). Bestäm funktionens minsta värde.'),
      [li(r'Nollställena ger faktorformen', p(r'\(f(x)=a(x+1)(x-5)\)')),
       li(r'Sätt in \(f(0)=-15\)', al(r'a\cdot1\cdot(-5)=-15', r'a=3')),
       li(SYM, mt(r'x=\frac{-1+5}{2}=2')),
       li('Minsta värdet', mt(r'f(2)=3\cdot3\cdot(-3)=-27'))],
      r'Det minsta värdet är \(-27\).', r'Skriv faktorformen och bestäm \(a\) med \(f(0)\). Var ligger symmetrilinjen?', -27,
      formaga=('procedur', 'problemlösning'))

    K(FF, 3, p(r'Bestäm \(c\) så att \(f(x)=x^2-4x+c\) får det minsta värdet 3.'),
      [li(PQ, mt(r'x=-\frac{-4}{2}=2')),
       li(r'Minsta värdet uttryckt i \(c\)', mt(r'f(2)=4-8+c=c-4')),
       li('Sätt lika med 3', al(r'c-4=3', r'c=7'))],
      r'\(c=7\)', r'Symmetrilinjen beror inte på \(c\). Uttryck det minsta värdet med \(c\).', 7, formaga=('procedur', 'problemlösning'))

    def hage():
        b = linje(40, 30, 360, 30, INK, 6) + tt(200, 22, 'vägg', 14)
        b += rekt(100, 30, 200, 110, '#e7f3e1', '#4a7a2c', 2.5, 0)
        b += f'<rect x="98" y="27" width="204" height="6" fill="#fff"/>' + linje(40, 30, 360, 30, INK, 6)
        b += tt(88, 90, 'x', 16, 'end', italic=True) + tt(312, 90, 'x', 16, 'start', italic=True) + tt(200, 165, '40 − 2x', 16)
        return svg(400, 180, b, 'En rektangulär hage mot en vägg med två sidor x och en sida 40 − 2x')
    K(FN, 3, p('Lisa har 40 m staket. Hon ska hägna in en rektangulär hage mot en vägg, så staketet behövs bara på tre sidor.')
      + hage()
      + p('Hur stor area kan hagen få som störst?'),
      [li(r'Sidan mot väggen är \(40-2x\) m', p(r'Arean är \(A(x)=x(40-2x)\).')),
       li(r'Nollställena: \(x=0\) och \(40-2x=0\), det vill säga \(x=20\)', p(r'Symmetrilinjen är \(x=\frac{0+20}{2}=10\).')),
       li('Största arean', mt(r'A(10)=10\cdot(40-20)=200')),
       li('Svaret', p('Hagen kan som störst få arean 200 m², med måtten 10 m och 20 m.'))],
      'Största arean är 200 m².', r'Skriv arean som en funktion av \(x\). För vilka \(x\) är arean noll?', 200, enhet='m²',
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    K(FF, 4, p(r'Grafen till \(f(x)=x^2+8x+c\) nuddar \(x\)-axeln i en punkt. Bestäm \(c\).'),
      [li(r'Grafen nuddar \(x\)-axeln i minimipunkten, där \(f(x)=0\)', p('Funktionens minsta värde är 0.')),
       li(PQ, mt(r'x=-\frac82=-4')),
       li('Minsta värdet är noll', al(r'f(-4)=16-32+c=0', r'c=16')),
       li('Kontroll', p(r'\(f(x)=x^2+8x+16=(x+4)^2\) nuddar \(x\)-axeln där \(x=-4\).'))],
      r'\(c=16\)', r'Om grafen bara nuddar \(x\)-axeln är minimipunktens \(y\)-koordinat 0. Var ligger symmetrilinjen?', 16,
      formaga=('problemlösning', 'begrepp'))

    f = lambda x: (x - 2) ** 2 - 2  # noqa: E731
    ok(f, (-1, 7), (5, 7))
    q = K(FN, 4, p(r'En andragradsfunktion har det minsta värdet \(-2\), och \(f(-1)=f(5)=7\).') + p(r'Bestäm \(f(x)\).'),
          [li(r'Symmetrilinjen ligger mitt emellan \(-1\) och 5', mt(r'x=\frac{-1+5}{2}=2')),
           li(r'Minimipunkten är \((2,\ -2)\)', p(r'Då är \(f(x)=a(x-2)^2-2\).')),
           li(r'Sätt in \(f(5)=7\)', al(r'a\cdot3^2-2=7', r'9a=9', r'a=1')),
           li('Svaret', mt(r'f(x)=(x-2)^2-2'))],
          r'\(f(x)=(x-2)^2-2\)', r'Två lika funktionsvärden ger symmetrilinjen. Där ligger minimipunkten, och då kan du skriva toppformen.', None,
          formaga=('problemlösning', 'procedur'))
    q.update(svarstyp='uttryck', rättSvar='f(x)=(x-2)^2-2', tolerans=None, svarFormat='uttryck')

    R = lambda pr: pr * (600 - 4 * pr)  # noqa: E731
    assert minpunkt(R, 0, 150, storst=True) == (75, 22500)
    K(FN, 4, p(r'En teater säljer \(600-4p\) biljetter till en föreställning när biljettpriset är \(p\) kronor. '
               'Vilket biljettpris ger störst intäkt?'),
      [li(r'Intäkten är pris gånger antal: \(I(p)=p(600-4p)\)', p('Intäkten är noll när \\(p=0\\) och när \\(600-4p=0\\), det vill säga \\(p=150\\).')),
       li(SYM, mt(r'p=\frac{0+150}{2}=75')),
       li('Kontroll', p(r'\(I(75)=75\cdot300=22\,500\) kr, och till exempel \(I(70)=70\cdot320=22\,400\) kr är mindre.'))],
      'Biljettpriset 75 kr ger störst intäkt.', r'Skriv intäkten som en funktion av \(p\). Vid vilka priser blir intäkten noll?', 75,
      enhet='kr', formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    S = lambda x: x * x + (10 - x) ** 2  # noqa: E731
    assert minpunkt(S, 0, 10) == (5, 50)
    K(FF, 5, p('Två tal har summan 10. Bestäm det minsta värde som summan av talens kvadrater kan ha.'),
      [li(r'Kalla talen \(x\) och \(10-x\)', mt(r'S(x)=x^2+(10-x)^2=x^2+100-20x+x^2=2x^2-20x+100')),
       li(r'Bryt ut 2: \(S(x)=2(x^2-10x)+100\)', p(r'Symmetrilinjen är \(x=-\frac{-10}{2}=5\). Parabeln vänder uppåt, så det är ett minimum.')),
       li('Minsta värdet', mt(r'S(5)=25+25=50')),
       li('Svaret', p('Summan av kvadraterna är minst 50, när båda talen är 5.'))],
      'Det minsta värdet är 50.', r'Kalla det ena talet \(x\). Vad blir det andra talet? Skriv summan av kvadraterna som en funktion av \(x\).', 50,
      formaga=('problemlösning', 'resonemang'))

    b = -6
    assert 0.5 * (-b) * (b * b / 4) == 27
    K(FN, 5, p(r'Grafen till \(f(x)=x^2+bx\), där \(b\lt0\), skär \(x\)-axeln i två punkter. De två punkterna och grafens '
               'minimipunkt är hörn i en triangel med arean 27 areaenheter.')
      + p(r'Bestäm \(b\).'),
      [li(r'Nollställena: \(x(x+b)=0\) ger \(x=0\) och \(x=-b\)', p(r'Eftersom \(b\lt0\) ligger \(-b\) till höger om origo. Triangelns bas är \(-b\).')),
       li(SYM, mt(r'x=-\frac b2,\qquad f\!\left(-\tfrac b2\right)=\tfrac{b^2}{4}-\tfrac{b^2}{2}=-\tfrac{b^2}{4}')),
       li(r'Triangelns area: \(\frac{\text{bas}\cdot\text{höjd}}{2}\), där höjden är \(\frac{b^2}{4}\)',
          al(r'\frac{(-b)\cdot\frac{b^2}{4}}{2}=27', r'-b^3=216', r'b^3=-216', r'b=-6')),
       li('Kontroll', p(r'\(f(x)=x^2-6x\) har nollställena 0 och 6 och minimipunkten \((3,\ -9)\). Arean är \(\frac{6\cdot9}{2}=27\).'))],
      r'\(b=-6\)', r'Uttryck triangelns bas och höjd med \(b\). Basen är avståndet mellan nollställena och höjden kommer från minimipunkten.', -6,
      formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
