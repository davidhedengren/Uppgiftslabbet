"""Påfyllnad Ma2 fran_graf_till_formel (8 december 2026), omgång 4 i den löpande Ma2-påfyllnaden.

Området hade 37 kort, de flesta på nivå 2–3 och många med samma upplägg (nollställen + en punkt). Här läggs 32
handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): formel ur graf i faktorform, toppform
och x² + bx + c, tabeller, flerval med formler och grafer, y = ax² jämförd med y = x², förflyttad parabel, brobåge,
kast, tunnel, två punkter med samma y-värde, ekvationssystem för b och c och minimipunkt på en linje. Svar som är
formler rättas algebraiskt (format uttryck, faktoriserat eller kvadratkompletterat när formen efterfrågas). Alla svar
räknas om här. Logg: agent/MA2_GRAF_TILL_FORMEL_2026-12-08.md.

  python tools/bygg-ma2-graf-till-formel-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA, ROD, GRA  # noqa: E402

G = Omgang('fran_graf_till_formel', 2, K2ABC, 'ma2 graf till formel 2026-12-08')
K = G.K
FP, FK = 'Andragradsfunktion från graf och punkter', 'Avläsa koefficienter ur grafen'
NOLL = r'Ett nollställe \(x=r\) ger faktorn \((x-r)\)'
TOPP = r'Med extrempunkten \((h,\ k)\) kan funktionen skrivas \(f(x)=a(x-h)^2+k\)'


def steg(a, b):
    s = 1 if b - a <= 12 else 2 if b - a <= 24 else 4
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


def lika(f, g):
    for x in (-2.3, -0.4, 0.7, 1.9, 3.6):
        assert abs(f(x) - g(x)) < 1e-9, x


def uttr(q, svar, fmt='uttryck'):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat=fmt)
    return q


def bygg():
    # ================================================================== nivå 1
    f = lambda x: -x * x + 5  # noqa: E731
    K(FK, 1, p(r'Figuren visar grafen till \(f(x)=-x^2+c\).')
      + graf(f, -3.6, 3.6, -4, 7, 'Grafen till en nedåtvänd parabel med maximipunkten (0, 5) på y-axeln')
      + p(r'Bestäm \(c\).'),
      [li(r'Sätt in \(x=0\): \(f(0)=-0^2+c=c\)', p(r'Konstanten \(c\) är funktionsvärdet där grafen skär \(y\)-axeln.')),
       li('Läs av i figuren', p(r'Grafen skär \(y\)-axeln i \((0,\ 5)\), så \(c=5\).'))],
      r'\(c=5\)', r'Vad blir \(f(0)\) när du sätter in \(x=0\) i formeln? Var syns det värdet i figuren?', 5, formaga=('begrepp',))

    f = lambda x: -x * x + 4  # noqa: E731
    r = r'\(y=-x^2+4\)'
    K(FK, 1, p('Figuren visar en parabel.')
      + graf(f, -3.6, 3.6, -5, 6, 'En nedåtvänd parabel med maximipunkten (0, 4) som skär x-axeln där x = −2 och x = 2')
      + p('Vilken formel hör till grafen?'),
      [li(r'Parabeln vänder nedåt, så koefficienten framför \(x^2\) är negativ', p(r'Kvar blir \(y=-x^2+4\) och \(y=-x^2-4\).')),
       li(r'Konstanttermen är \(y\)-värdet där \(x=0\)', p(r'Grafen skär \(y\)-axeln i 4, så \(y=-x^2+4\).'))],
      r, r'Vänder parabeln uppåt eller nedåt? Var skär den \(y\)-axeln?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=x^2-4\)', r'Med \(+x^2\) vänder parabeln uppåt och har en lägsta punkt, men grafen har en högsta punkt.'),
           (r'\(y=x^2+4\)', r'Den här parabeln vänder uppåt och ligger helt ovanför \(x\)-axeln.'),
           (r, None),
           (r'\(y=-x^2-4\)', r'Formen stämmer, men den här grafen skär \(y\)-axeln i \(-4\), inte i 4.')])

    f = lambda x: -(x - 2) ** 2 + 3  # noqa: E731
    q = K(FP, 1, p(r'Grafen till andragradsfunktionen \(f\) har den maximipunkt som syns i figuren. Funktionen kan skrivas '
                   r'\(f(x)=-(x-h)^2+k\).')
          + graf(f, -0.8, 4.8, -3, 5, 'Grafen till en nedåtvänd parabel med maximipunkten (2, 3)', punkter=[(2, 3, '', 0, 0, 'start')])
          + p(r'Skriv \(f(x)\) med rätta värden på \(h\) och \(k\).'),
          [li(TOPP, p(r'Här är \(a=-1\), och \((h,\ k)\) är maximipunkten.')),
           li('Läs av maximipunkten', p(r'Den högsta punkten är \((2,\ 3)\), så \(h=2\) och \(k=3\).')),
           li('Sätt in', mt(r'f(x)=-(x-2)^2+3'))],
          r'\(f(x)=-(x-2)^2+3\)', r'Läs av koordinaterna för grafens högsta punkt. Vilken av dem är \(h\) och vilken är \(k\)?', None,
          formaga=('begrepp', 'procedur'))
    uttr(q, 'f(x)=-(x-2)^2+3', 'kvadratkompletterat')

    f = lambda x: (x + 3) ** 2  # noqa: E731
    K(FK, 1, p(r'Figuren visar grafen till \(f(x)=(x-h)^2\). Grafen nuddar \(x\)-axeln i en enda punkt.')
      + graf(f, -6.6, 0.6, -1, 8, 'Grafen till en uppåtvänd parabel som nuddar x-axeln där x = −3')
      + p(r'Bestäm \(h\).'),
      [li(r'\(f(x)=(x-h)^2\) har sin minimipunkt i \((h,\ 0)\)', p(r'Kvadraten är noll bara när \(x=h\).')),
       li('Läs av', p(r'Grafen nuddar \(x\)-axeln där \(x=-3\), så \(h=-3\).')),
       li('Kontroll', p(r'\(f(x)=(x-(-3))^2=(x+3)^2\) ger \(f(-3)=0\).'))],
      r'\(h=-3\)', r'Var nuddar grafen \(x\)-axeln? För vilket \(x\) är \((x-h)^2=0\)?', -3, formaga=('begrepp',))

    f = lambda x: x * x - 2 * x + 7  # noqa: E731
    xs = list(range(-1, 4))
    K(FK, 1, p(r'Tabellen visar några värden för \(f(x)=x^2+bx+c\).')
      + tabell([r'\(x\)'] + [str(x).replace('-', '−') for x in xs], [[r'\(f(x)\)'] + [str(f(x)) for x in xs]])
      + p(r'Bestäm \(c\).'),
      [li(r'Sätt in \(x=0\): \(f(0)=0+0+c=c\)', p(r'Termerna med \(x\) blir noll.')),
       li('Läs av i tabellen', p(r'\(f(0)=7\), så \(c=7\).'))],
      r'\(c=7\)', r'Vilket \(x\)-värde gör att termerna \(x^2\) och \(bx\) försvinner?', 7, formaga=('begrepp',))

    f = lambda x: -(x + 1) * (x - 3)  # noqa: E731
    q = K(FP, 1, p(r'Figuren visar grafen till en andragradsfunktion som kan skrivas \(f(x)=-(x-r)(x-s)\), där \(r\) och \(s\) är '
                   'nollställena.')
          + graf(f, -2.6, 4.6, -5, 5, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −1 och x = 3')
          + p(r'Skriv \(f(x)\) med hjälp av nollställena.'),
          [li('Läs av nollställena', p(r'Grafen skär \(x\)-axeln där \(x=-1\) och \(x=3\).')),
           li(NOLL, p(r'\(x=-1\) ger \((x+1)\) och \(x=3\) ger \((x-3)\).')),
           li('Svaret', mt(r'f(x)=-(x+1)(x-3)'))],
          r'\(f(x)=-(x+1)(x-3)\)', r'Var skär grafen \(x\)-axeln? Tänk på tecknet: nollstället \(-1\) ger faktorn \(x-(-1)\).', None,
          formaga=('begrepp', 'procedur'))
    uttr(q, 'f(x)=-(x+1)(x-3)', 'faktoriserat')

    f = lambda x: (x - 1) * (x - 4)  # noqa: E731
    r = r'\(y=(x-1)(x-4)\)'
    K(FK, 1, p('Figuren visar en parabel.')
      + graf(f, -0.6, 5.6, -3, 6, 'En uppåtvänd parabel som skär x-axeln där x = 1 och x = 4')
      + p('Vilken formel hör till grafen?'),
      [li('Läs av nollställena', p(r'\(x=1\) och \(x=4\).')),
       li(NOLL, p(r'Faktorerna blir \((x-1)\) och \((x-4)\). Parabeln vänder uppåt, så inget minustecken framför.'))],
      r, r'Vilka nollställen har grafen? Vilket \(x\) gör faktorn \((x-1)\) lika med noll?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=(x+1)(x+4)\)', r'Den här formeln har nollställena \(-1\) och \(-4\), som ligger till vänster om \(y\)-axeln.'),
           (r'\(y=-(x-1)(x-4)\)', r'Nollställena stämmer, men minustecknet gör att parabeln vänder nedåt.'),
           (r, None),
           (r'\(y=(x-1)(x+4)\)', r'Faktorn \((x+4)\) ger nollstället \(-4\), inte 4.')])

    f = lambda x: 0.5 * x * x  # noqa: E731
    K(FP, 1, p(r'Figuren visar grafen till \(y=ax^2\). Grafen går genom punkten \((2,\ 2)\).')
      + graf(f, -3.6, 3.6, -1, 6, 'Grafen till y = ax², en uppåtvänd parabel genom origo och punkten (2, 2)',
             punkter=[(2, 2, '(2, 2)', 9, 16, 'start')])
      + p(r'Bestäm \(a\).'),
      [li(r'Sätt in punkten \((2,\ 2)\) i \(y=ax^2\)', al(r'2=a\cdot2^2', r'4a=2', r'a=0{,}5')),
       li('Kontroll', p(r'\(y=0{,}5\cdot2^2=2\), och \(0\lt a\lt1\) stämmer med att grafen är bredare än \(y=x^2\).'))],
      r'\(a=0{,}5\)', r'Sätt in \(x=2\) och \(y=2\) i formeln och lös ut \(a\).', 0.5, formaga=('procedur',))

    f = lambda x: (x + 4) * (x - 1)  # noqa: E731
    xs = list(range(-4, 2))
    q = K(FP, 1, p(r'Tabellen visar några värden för \(f(x)=x^2+bx+c\).')
          + tabell([r'\(x\)'] + [str(x).replace('-', '−') for x in xs], [[r'\(f(x)\)'] + [str(f(x)).replace('-', '−') for x in xs]])
          + p(r'Skriv \(f(x)\) i faktorform.'),
          [li(r'Nollställena är de \(x\) där \(f(x)=0\)', p(r'Tabellen ger \(f(-4)=0\) och \(f(1)=0\).')),
           li(NOLL, mt(r'f(x)=(x+4)(x-1)')),
           li('Kontroll', p(r'\(f(0)=4\cdot(-1)=-4\), som i tabellen.'))],
          r'\(f(x)=(x+4)(x-1)\)', r'Leta efter nollorna i tabellen. Vilka faktorer blir noll för de \(x\)-värdena?', None,
          formaga=('begrepp', 'procedur'))
    uttr(q, 'f(x)=(x+4)(x-1)', 'faktoriserat')

    f = lambda x: 3 * x * x  # noqa: E731
    r = r'\(a\gt1\)'
    K(FK, 1, p(r'Figuren visar grafen till \(y=x^2\) (streckad) och grafen till \(y=ax^2\).')
      + graf(f, -2.6, 2.6, -1, 7, 'Grafen till y = x² streckad och en smalare uppåtvänd parabel y = ax² genom origo',
             extra=lambda Pl: (Pl.kurva(lambda x: x * x, color=GRA, dash='7 5'), Pl.text(2.5, 0.5, 'y = x²', GRA, 13, 'end')))
      + p(r'Vad gäller för \(a\)?'),
      [li(r'Jämför \(y\)-värdena när \(x=1\)', p(r'\(y=x^2\) ger 1. Den andra grafen ligger högre, vid 3, så \(a\cdot1^2\gt1\).')),
       li(r'En smalare uppåtvänd parabel har \(a\gt1\)', p(r'Här är \(a=3\).'))],
      r, r'Läs av båda graferna när \(x=1\). Vad blir \(y=ax^2\) där?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(0\lt a\lt1\)', r'Då skulle grafen ligga under \(y=x^2\) och vara bredare.'),
           (r'\(a\lt0\)', r'Med negativt \(a\) vänder parabeln nedåt.'),
           (r'\(a=1\)', r'Då skulle graferna sammanfalla.'),
           (r, None)])

    f = lambda x: x * x + 2  # noqa: E731
    q = K(FK, 1, p(r'Den streckade grafen är \(y=x^2\). Grafen till \(f\) har samma form, men den är flyttad rakt uppåt.')
          + graf(f, -2.6, 2.6, -1, 8, 'Grafen till y = x² streckad och samma parabel flyttad uppåt så att minimipunkten är (0, 2)',
                 extra=lambda Pl: (Pl.kurva(lambda x: x * x, color=GRA, dash='7 5'), Pl.text(2.5, 0.5, 'y = x²', GRA, 13, 'end')))
          + p(r'Bestäm \(f(x)\).'),
          [li(r'Minimipunkten har flyttats från \((0,\ 0)\) till \((0,\ 2)\)', p('Grafen är flyttad 2 steg rakt uppåt.')),
           li(r'Att flytta grafen 2 steg uppåt är att lägga till 2 till alla funktionsvärden', mt(r'f(x)=x^2+2'))],
          r'\(f(x)=x^2+2\)', r'Hur många steg uppåt har minimipunkten flyttats? Varje \(y\)-värde ökar lika mycket.', None,
          formaga=('begrepp',))
    uttr(q, 'f(x)=x^2+2')

    f = lambda x: x * x - 4 * x  # noqa: E731
    K(FK, 1, p(r'Figuren visar grafen till \(f(x)=x^2+bx\).')
      + graf(f, -1.6, 5.6, -5, 5, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = 0 och x = 4')
      + p(r'Bestäm \(b\).'),
      [li(r'Bryt ut \(x\): \(f(x)=x(x+b)\)', p(r'Nollställena är \(x=0\) och \(x=-b\).')),
       li('Läs av', p(r'Det andra nollstället är \(x=4\), så \(-b=4\) och \(b=-4\).')),
       li('Kontroll', mt(r'f(x)=x^2-4x=x(x-4)'))],
      r'\(b=-4\)', r'Grafen går genom origo och skär \(x\)-axeln en gång till. Skriv \(f(x)\) som \(x\) gånger en parentes.', -4,
      formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 2
    f = lambda x: 2 * (x + 3) * (x - 1)  # noqa: E731
    q = K(FP, 2, p(r'Grafen till \(f\) skär \(x\)-axeln i två punkter och \(y\)-axeln i en punkt, som figuren visar.')
          + graf(f, -4.6, 2.6, -9, 6, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = −3 och x = 1 och y-axeln där y = −6',
                 punkter=[(0, -6, '(0, −6)', 9, 6, 'start')])
          + p(r'Skriv \(f(x)\) på formen \(a(x-r)(x-s)\).'),
          [li(NOLL, p(r'Nollställena \(-3\) och \(1\) ger \(f(x)=a(x+3)(x-1)\).')),
           li(r'Sätt in \((0,\ -6)\)', al(r'a(0+3)(0-1)=-6', r'-3a=-6', r'a=2')),
           li('Svaret', mt(r'f(x)=2(x+3)(x-1)'))],
          r'\(f(x)=2(x+3)(x-1)\)', r'Skriv först faktorerna med nollställena. Punkten på \(y\)-axeln bestämmer \(a\).', None,
          formaga=('procedur',))
    uttr(q, 'f(x)=2(x+3)(x-1)', 'faktoriserat')

    f = lambda x: -(x + 1) ** 2 + 4  # noqa: E731
    q = K(FP, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
          + graf(f, -3.6, 1.6, -2, 5, 'Grafen till en nedåtvänd parabel med maximipunkten (−1, 4) som skär x-axeln där x = −3 och x = 1')
          + p(r'Bestäm \(f(x)\) med hjälp av maximipunkten och nollstället \(x=1\).'),
          [li(TOPP, p(r'Maximipunkten \((-1,\ 4)\) ger \(f(x)=a(x+1)^2+4\).')),
           li(r'Sätt in nollstället: \(f(1)=0\)', al(r'a(1+1)^2+4=0', r'4a=-4', r'a=-1')),
           li('Svaret', mt(r'f(x)=-(x+1)^2+4'))],
          r'\(f(x)=-(x+1)^2+4\)', r'Skriv \(f(x)=a(x-h)^2+k\) med maximipunkten. Sätt sedan in punkten \((1,\ 0)\) och lös ut \(a\).', None,
          formaga=('procedur',))
    uttr(q, 'f(x)=-(x+1)^2+4')

    f = lambda x: x * x - 4 * x + 3  # noqa: E731
    q = K(FK, 2, p(r'Figuren visar grafen till \(f(x)=x^2+bx+c\).')
          + graf(f, -0.8, 4.8, -2, 6, 'Grafen till en uppåtvänd parabel med minimipunkten (2, −1) som skär y-axeln där y = 3')
          + p(r'Bestäm \(b\) och \(c\) med hjälp av minimipunkten.'),
          [li(TOPP, p(r'Minimipunkten är \((2,\ -1)\) och \(a=1\), så \(f(x)=(x-2)^2-1\).')),
           li(r'Kvadreringsregeln: \((x-2)^2=x^2-4x+4\)', mt(r'f(x)=x^2-4x+4-1=x^2-4x+3')),
           li(r'Kontroll med \(f(0)\)', p(r'\(c=3\) stämmer med att grafen skär \(y\)-axeln i 3.'))],
          r'\(b=-4\) och \(c=3\).', r'Skriv \(f(x)\) med minimipunkten som \((x-h)^2+k\) och utveckla kvadraten.', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-4, 3], ['b', 'c'])

    f = lambda x: -2 * x * x + 6  # noqa: E731
    ok(f, (0, 6), (2, -2))
    q = K(FP, 2, p(r'Parabeln \(y=ax^2+c\) går genom punkterna \((0,\ 6)\) och \((2,\ -2)\).')
          + graf(f, -2.6, 2.6, -3, 7, 'En nedåtvänd parabel med maximipunkten (0, 6) som går genom punkten (2, −2)',
                 punkter=[(0, 6, '(0, 6)', 9, -2, 'start'), (2, -2, '(2, −2)', -9, 4, 'end')])
          + p(r'Bestäm \(a\) och \(c\) och skriv formeln.'),
          [li(r'\(x=0\) ger \(y=c\)', p(r'Punkten \((0,\ 6)\) ger \(c=6\).')),
           li(r'Sätt in \((2,\ -2)\) i \(y=ax^2+6\)', al(r'a\cdot2^2+6=-2', r'4a=-8', r'a=-2')),
           li('Svaret', mt(r'y=-2x^2+6'))],
          r'\(y=-2x^2+6\)', r'Vilken av punkterna ger \(c\) direkt? Sätt sedan in den andra punkten och lös ut \(a\).', None,
          formaga=('procedur',))
    uttr(q, 'y=-2x^2+6')

    f = lambda x: x * x - 2 * x - 3  # noqa: E731
    xs = list(range(-1, 4))
    q = K(FK, 2, p(r'Tabellen visar några värden för \(f(x)=x^2+bx+c\).')
          + tabell([r'\(x\)'] + [str(x).replace('-', '−') for x in xs], [[r'\(f(x)\)'] + [str(f(x)).replace('-', '−') for x in xs]])
          + p(r'Bestäm \(b\) och \(c\).'),
          [li(r'\(f(0)=c\)', p(r'Tabellen ger \(c=-3\).')),
           li(r'Nollställena \(x=-1\) och \(x=3\) ger faktorformen', mt(r'f(x)=(x+1)(x-3)=x^2-3x+x-3=x^2-2x-3')),
           li('Kontroll', p(r'\(f(1)=1-2-3=-4\), som i tabellen.'))],
          r'\(b=-2\) och \(c=-3\).', r'Börja med \(f(0)\). Leta sedan efter nollställena i tabellen och skriv faktorformen.', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-2, -3], ['b', 'c'])

    f = lambda x: 0.5 * (x + 2) ** 2  # noqa: E731
    q = K(FP, 2, p(r'Grafen till andragradsfunktionen \(f\) nuddar \(x\)-axeln där \(x=-2\) och skär \(y\)-axeln i \((0,\ 2)\).')
          + graf(f, -5.6, 1.6, -1, 6, 'Grafen till en uppåtvänd parabel som nuddar x-axeln där x = −2 och går genom (0, 2)',
                 punkter=[(0, 2, '(0, 2)', 9, 4, 'start')])
          + p(r'Bestäm \(f(x)\).'),
          [li(r'Grafen nuddar \(x\)-axeln i minimipunkten \((-2,\ 0)\)', p(r'Då är \(f(x)=a(x+2)^2\), en dubbelrot.')),
           li(r'Sätt in \((0,\ 2)\)', al(r'a(0+2)^2=2', r'4a=2', r'a=0{,}5')),
           li('Svaret', mt(r'f(x)=0{,}5(x+2)^2'))],
          r'\(f(x)=0{,}5(x+2)^2\)', r'Var ligger grafens lägsta punkt? Skriv \(f(x)=a(x-h)^2+k\) och använd punkten på \(y\)-axeln.', None,
          formaga=('procedur', 'begrepp'))
    uttr(q, 'f(x)=0.5(x+2)^2')

    f = lambda x: -(x - 1) ** 2 + 3  # noqa: E731
    r = r'\(y=-(x-1)^2+3\)'
    K(FK, 2, p('Figuren visar en parabel.')
      + graf(f, -1.6, 3.6, -3, 5, 'En nedåtvänd parabel med maximipunkten (1, 3)')
      + p('Vilken formel hör till grafen?'),
      [li(TOPP, p(r'Maximipunkten är \((1,\ 3)\), så \(h=1\) och \(k=3\).')),
       li(r'Parabeln vänder nedåt, så \(a\lt0\)', p(r'Formeln är \(y=-(x-1)^2+3\).'))],
      r, r'Läs av maximipunkten. Vilken formel har \((x-h)^2\) med rätt \(h\), och rätt tecken framför?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(y=-(x+1)^2+3\)', r'Med \((x+1)^2\) ligger maximipunkten vid \(x=-1\), till vänster om \(y\)-axeln.'),
           (r'\(y=(x-1)^2+3\)', r'Utan minustecken vänder parabeln uppåt och \((1,\ 3)\) blir en minimipunkt.'),
           (r, None),
           (r'\(y=-(x-3)^2+1\)', r'Här har \(h\) och \(k\) bytt plats: maximipunkten blir \((3,\ 1)\).')])

    f = lambda x: x * x - 4 * x + 5  # noqa: E731
    q = K(FP, 2, p(r'Figuren visar grafen till \(f(x)=x^2+bx+c\). Punkterna \((0,\ 5)\) och \((4,\ 5)\) ligger på grafen.')
          + graf(f, -0.8, 4.8, -1, 7, 'Grafen till en uppåtvänd parabel genom (0, 5) och (4, 5) med minimipunkten (2, 1)',
                 punkter=[(0, 5, '(0, 5)', 9, 4, 'start'), (4, 5, '(4, 5)', -9, 4, 'end')])
          + p(r'Bestäm \(f(x)\).'),
          [li(r'\(c=f(0)=5\)', p(r'Punkten \((0,\ 5)\) ligger på \(y\)-axeln.')),
           li(r'Punkterna har samma \(y\)-värde och ligger symmetriskt kring symmetrilinjen', mt(r'x=\frac{0+4}{2}=2')),
           li(r'Symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac b2\)', al(r'-\frac b2=2', r'b=-4')),
           li('Svaret', mt(r'f(x)=x^2-4x+5'))],
          r'\(f(x)=x^2-4x+5\)', r'Två punkter med samma \(y\)-värde ligger lika långt från symmetrilinjen. Var ligger den?', None,
          formaga=('procedur', 'begrepp'))
    uttr(q, 'f(x)=x^2-4x+5')

    f = lambda x: -0.25 * x * x + 4  # noqa: E731
    ok(f, (-4, 0), (4, 0), (0, 4))

    def vatten(Pl):
        Pl.streck(-5.6, 0, 5.6, 0, '#5b9bd5', 3.5, None)
    q = K(FP, 2, p(r'En bro har en båge som har formen av en parabel. Bågen är 8 m bred vid vattenytan och 4 m hög på mitten. '
                   r'Ett koordinatsystem läggs med origo vid vattenytan mitt under bågens högsta punkt, som figuren visar.')
          + graf(f, -5.6, 5.6, -1, 5, 'En parabelformad brobåge över vatten med fötterna i (−4, 0) och (4, 0) och högsta punkten (0, 4)',
                 -4, 4, extra=vatten, xl='x (m)', yl='y (m)')
          + p(r'Bestäm en formel för bågen, \(y(x)\).'),
          [li('Bågens fötter är nollställen', p(r'De ligger 4 m åt var sitt håll från origo: \(x=-4\) och \(x=4\). Det ger \(y=a(x+4)(x-4)\).')),
           li(r'Sätt in den högsta punkten \((0,\ 4)\)', al(r'a(0+4)(0-4)=4', r'-16a=4', r'a=-0{,}25')),
           li('Svaret', mt(r'y=-0{,}25(x+4)(x-4)=-0{,}25x^2+4'))],
          r'\(y=-0{,}25x^2+4\)', r'Var ligger bågens fötter i koordinatsystemet? Skriv faktorformen och använd den högsta punkten.', None,
          formaga=('procedur', 'problemlösning'))
    uttr(q, 'y=-0.25x^2+4')

    f = lambda x: x * x - 5 * x + 4  # noqa: E731
    K(FK, 2, p(r'Figuren visar grafen till \(f(x)=x^2+bx+c\). Grafen skär \(y\)-axeln i 4 och har ett nollställe där \(x=1\).')
      + graf(f, -0.8, 4.8, -3, 6, 'Grafen till en uppåtvänd parabel som skär y-axeln där y = 4 och x-axeln där x = 1 och x = 4',
             punkter=[(1, 0, '(1, 0)', -6, -9, 'end')])
      + p(r'Bestäm \(b\).'),
      [li(r'\(c=f(0)=4\)', p(r'Då är \(f(x)=x^2+bx+4\).')),
       li(r'Sätt in nollstället: \(f(1)=0\)', al(r'1^2+b\cdot1+4=0', r'b=-5')),
       li('Kontroll', p(r'\(f(x)=x^2-5x+4=(x-1)(x-4)\) har också nollstället 4, som i figuren.'))],
      r'\(b=-5\)', r'Bestäm först \(c\) med hjälp av \(y\)-axeln. Sätt sedan in punkten \((1,\ 0)\).', -5, formaga=('procedur',))

    # ================================================================== nivå 3
    f = lambda x: 2 * (x + 2) ** 2 - 3  # noqa: E731
    ok(f, (0, 5))
    q = K(FP, 3, p(r'Figuren visar grafen till andragradsfunktionen \(f\). Grafen har minimipunkten \((-2,\ -3)\) och skär '
                   r'\(y\)-axeln i \((0,\ 5)\).')
          + graf(f, -4.6, 1.6, -4, 7, 'Grafen till en uppåtvänd parabel med minimipunkten (−2, −3) som skär y-axeln där y = 5',
                 punkter=[(-2, -3, '', 0, 0, 'start'), (0, 5, '(0, 5)', 9, 4, 'start')])
          + p(r'Bestäm \(f(x)\).'),
          [li(TOPP, p(r'Minimipunkten ger \(f(x)=a(x+2)^2-3\).')),
           li(r'Sätt in \((0,\ 5)\)', al(r'a(0+2)^2-3=5', r'4a=8', r'a=2')),
           li('Svaret', mt(r'f(x)=2(x+2)^2-3')),
           li('Kontroll', p(r'\(f(-4)=2\cdot4-3=5=f(0)\), symmetriskt kring \(x=-2\).'))],
          r'\(f(x)=2(x+2)^2-3\)', r'Börja med \(f(x)=a(x-h)^2+k\) och minimipunkten. Vilken punkt kan du sätta in för att få \(a\)?', None,
          formaga=('procedur', 'problemlösning'))
    uttr(q, 'f(x)=2(x+2)^2-3')

    f = lambda x: -2 * (x - 1) * (x - 5)  # noqa: E731
    assert f(3) == 8
    q = K(FP, 3, p(r'En andragradsfunktion har nollställena 1 och 5. Funktionens största värde är 8.')
          + p(r'Bestäm funktionen.'),
          [li(NOLL, p(r'\(f(x)=a(x-1)(x-5)\)')),
           li(r'Största värdet antas på symmetrilinjen \(x=\frac{1+5}{2}=3\)', p(r'Det betyder att \(f(3)=8\).')),
           li(r'Sätt in \(x=3\)', al(r'a(3-1)(3-5)=8', r'-4a=8', r'a=-2')),
           li('Svaret', mt(r'f(x)=-2(x-1)(x-5)'))],
          r'\(f(x)=-2(x-1)(x-5)\)', r'Var antas det största värdet? Symmetrilinjen ligger mitt emellan nollställena.', None,
          formaga=('procedur', 'problemlösning'))
    uttr(q, 'f(x)=-2(x-1)(x-5)')

    f = lambda x: -0.5 * (x + 1) * (x - 4)  # noqa: E731
    lika(f, lambda x: -0.5 * x * x + 1.5 * x + 2)
    q = K(FK, 3, p(r'Figuren visar grafen till \(f(x)=ax^2+bx+c\).')
          + graf(f, -1.8, 4.8, -3, 5, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −1 och x = 4 och y-axeln där y = 2',
                 punkter=[(0, 2, '(0, 2)', 9, 18, 'start')])
          + p(r'Bestäm \(a\), \(b\) och \(c\).'),
          [li(NOLL, p(r'Nollställena \(-1\) och 4 ger \(f(x)=a(x+1)(x-4)\).')),
           li(r'Sätt in \((0,\ 2)\)', al(r'a\cdot1\cdot(-4)=2', r'a=-0{,}5')),
           li('Multiplicera ut', mt(r'f(x)=-0{,}5(x^2-3x-4)=-0{,}5x^2+1{,}5x+2'))],
          r'\(a=-0{,}5\), \(b=1{,}5\) och \(c=2\).', r'Läs av nollställena och skriv faktorformen. Bestäm \(a\) med punkten på \(y\)-axeln.', None,
          formaga=('procedur',))
    ordnad(q, [-0.5, 1.5, 2], ['a', 'b', 'c'])

    f = lambda x: -0.25 * (x - 4) ** 2 + 6  # noqa: E731
    ok(f, (0, 2), (4, 6))

    def mark(Pl):
        Pl.streck(-0.5, 0, 10.4, 0, '#8a6d3b', 3, None)
    q = K(FP, 3, p(r'En boll kastas snett uppåt. Figuren visar bollens bana: \(y\) m är höjden över marken när bollen har '
                   r'kommit \(x\) m från kastplatsen i sidled. Bollen lämnar handen 2 m över marken och når som högst 6 m, '
                   r'när den har kommit 4 m i sidled.')
          + graf(f, -0.6, 10.4, -1, 7, 'Bollens bana, en nedåtvänd parabel från (0, 2) via högsta punkten (4, 6) ner mot marken', 0, 8.9,
                 extra=mark, punkter=[(0, 2, '', 0, 0, 'start'), (4, 6, '', 0, 0, 'start')], xl='x (m)', yl='y (m)')
          + p(r'Bestäm en formel för banan, \(y(x)\).'),
          [li(TOPP, p(r'Den högsta punkten \((4,\ 6)\) ger \(y=a(x-4)^2+6\).')),
           li(r'Sätt in startpunkten \((0,\ 2)\)', al(r'a(0-4)^2+6=2', r'16a=-4', r'a=-0{,}25')),
           li('Svaret', mt(r'y=-0{,}25(x-4)^2+6'))],
          r'\(y=-0{,}25(x-4)^2+6\)', r'Vilken punkt i texten är parabelns högsta punkt? Använd den andra punkten för att bestämma \(a\).', None,
          formaga=('procedur', 'problemlösning'))
    uttr(q, 'y=-0.25(x-4)^2+6')

    f = lambda x: -0.5 * (x + 4) * (x - 2)  # noqa: E731
    assert f(0) == 4 and f(-1) == 4.5
    K(FP, 3, p(r'En andragradsfunktion har nollställena \(-4\) och 2. Grafen skär \(y\)-axeln i punkten \((0,\ 4)\).')
      + p('Bestäm funktionens största värde.'),
      [li(NOLL, p(r'\(f(x)=a(x+4)(x-2)\)')),
       li(r'Sätt in \((0,\ 4)\)', al(r'a\cdot4\cdot(-2)=4', r'a=-0{,}5')),
       li(r'Symmetrilinjen: \(x=\frac{-4+2}{2}=-1\)', mt(r'f(-1)=-0{,}5\cdot3\cdot(-3)=4{,}5')),
       li('Svaret', p(r'\(a\lt0\), så \(f(-1)\) är det största värdet: 4,5.'))],
      'Det största värdet är 4,5.', r'Bestäm först \(a\) med punkten \((0,\ 4)\). Det största värdet finns på symmetrilinjen.', 4.5,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    f = lambda x: 5 - 0.2 * x * x  # noqa: E731
    ok(f, (-5, 0), (5, 0), (1.5, 4.55))

    def tunnel(Pl):
        Pl.streck(-6.6, 0, 6.6, 0, '#8a6d3b', 3, None)
        Pl.ut.append(f'<rect x="{Pl.X(-1.5):.1f}" y="{Pl.Y(3.6):.1f}" width="{Pl.X(1.5) - Pl.X(-1.5):.1f}" height="{Pl.Y(0) - Pl.Y(3.6):.1f}" '
                     f'fill="{ORA}" fill-opacity="0.25" stroke="{ORA}" stroke-width="2"/>')
    K(FP, 4, p(r'En tunnelöppning har formen av en parabel. Öppningen är 10 m bred vid marken och 5 m hög på mitten. En lastbil '
               r'som är 3 m bred kör mitt i tunneln.')
      + graf(f, -6.6, 6.6, -1, 6, 'En parabelformad tunnelöppning, 10 m bred och 5 m hög, med en lastbil mitt i öppningen', -5, 5,
             extra=tunnel, xl='x (m)', yl='y (m)')
      + p('Hur hög får lastbilen vara för att få plats?'),
      [li('Lägg origo vid marken mitt i öppningen', p(r'Nollställena är \(x=-5\) och \(x=5\) och den högsta punkten är \((0,\ 5)\).')),
       li(r'Formel: \(y=a(x+5)(x-5)\) med \((0,\ 5)\)', al(r'a\cdot5\cdot(-5)=5', r'a=-0{,}2', r'y=-0{,}2x^2+5')),
       li('Lastbilens hörn ligger 1,5 m från mitten', mt(r'y(1{,}5)=-0{,}2\cdot1{,}5^2+5=-0{,}45+5=4{,}55')),
       li('Svaret', p('Lastbilen får vara högst 4,55 m hög.'))],
      'Högst 4,55 m.', r'Lägg in ett koordinatsystem och bestäm en formel för öppningen. Hur högt är taket 1,5 m från mitten?', 4.55,
      enhet='m', formaga=('problemlösning', 'procedur'))

    f = lambda x: x * x - 5 * x + 6  # noqa: E731
    ok(f, (1, 2), (3, 0))
    q = K(FK, 4, p(r'Grafen till \(f(x)=x^2+bx+c\) går genom punkterna \((1,\ 2)\) och \((3,\ 0)\).')
          + p(r'Bestäm \(b\) och \(c\).'),
          [li('Sätt in båda punkterna', al(r'1+b+c=2', r'9+3b+c=0')),
           li(r'Subtrahera den första ekvationen från den andra så att \(c\) försvinner', al(r'8+2b=-2', r'b=-5')),
           li(r'Sätt in \(b=-5\) i den första ekvationen', al(r'1-5+c=2', r'c=6')),
           li('Kontroll', p(r'\(f(x)=x^2-5x+6=(x-2)(x-3)\) ger \(f(1)=2\) och \(f(3)=0\).'))],
          r'\(b=-5\) och \(c=6\).', r'Varje punkt ger en ekvation med \(b\) och \(c\). Lös ekvationssystemet.', None,
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [-5, 6], ['b', 'c'])

    f = lambda x: x * x - 4 * x + 1  # noqa: E731
    ok(f, (0, 1), (1, -2))
    q = K(FP, 4, p(r'Grafen till \(f(x)=ax^2+bx+c\) har symmetrilinjen \(x=2\), skär \(y\)-axeln i 1 och går genom punkten '
                   r'\((1,\ -2)\).')
          + p(r'Bestäm \(f(x)\).'),
          [li(r'\(c=f(0)=1\)', p(r'Grafen skär \(y\)-axeln i 1.')),
           li(r'Symmetrin: \(f(4)=f(0)=1\)', p(r'0 och 4 ligger lika långt från \(x=2\). Därför är \(f(x)-1=ax(x-4)\), som är noll när \(x=0\) och \(x=4\).')),
           li(r'Sätt in \((1,\ -2)\) i \(f(x)=ax(x-4)+1\)', al(r'a\cdot1\cdot(-3)+1=-2', r'-3a=-3', r'a=1')),
           li('Svaret', mt(r'f(x)=x(x-4)+1=x^2-4x+1'))],
          r'\(f(x)=x^2-4x+1\)', r'Använd symmetrin: vilken annan punkt har samma \(y\)-värde som skärningen med \(y\)-axeln?', None,
          formaga=('problemlösning', 'procedur'))
    uttr(q, 'f(x)=x^2-4x+1')

    # ================================================================== nivå 5
    f = lambda x: 0.5 * (x - 2) * (x - 6)  # noqa: E731
    ok(f, (0, 6), (4, -2))
    q = K(FP, 5, p(r'En andragradsfunktion har nollställena \(r\) och \(r+4\). Funktionens minsta värde är \(-2\), och grafen '
                   r'skär \(y\)-axeln i \((0,\ 6)\). Symmetrilinjen ligger till höger om \(y\)-axeln.')
          + p('Bestäm funktionen.'),
          [li(NOLL, p(r'\(f(x)=a(x-r)(x-r-4)\). Symmetrilinjen är \(x=r+2\), mitt emellan nollställena.')),
           li('Minsta värdet ger a', al(r'f(r+2)=a\cdot2\cdot(-2)=-4a', r'-4a=-2', r'a=0{,}5')),
           li(r'Sätt in \((0,\ 6)\) och lös andragradsekvationen med pq-formeln',
              al(r'0{,}5\cdot(-r)(-r-4)=6', r'r^2+4r=12', r'r^2+4r-12=0', r'r=-2\pm\sqrt{4+12}=-2\pm4')),
           li(r'Välj den lösning som ger symmetrilinjen \(x=r+2\) till höger om \(y\)-axeln',
              p(r'\(r=2\) ger \(x=4\), men \(r=-6\) ger \(x=-4\). Då är \(r=2\) och nollställena 2 och 6.')),
           li('Svaret', mt(r'f(x)=0{,}5(x-2)(x-6)'))],
          r'\(f(x)=0{,}5(x-2)(x-6)\)', r'Skriv \(f(x)=a(x-r)(x-r-4)\). Det minsta värdet finns mitt emellan nollställena och ger \(a\).', None,
          formaga=('problemlösning', 'resonemang'))
    uttr(q, 'f(x)=0.5(x-2)(x-6)')

    for b in (-2, 4):
        xv = -b / 2
        assert abs(xv * xv + b * xv + 2 - xv) < 1e-9
    K(FK, 5, p(r'Grafen till \(f(x)=x^2+bx+2\) har sin minimipunkt på linjen \(y=x\).')
      + p(r'Bestäm alla möjliga värden på \(b\).'),
      [li(r'Symmetrilinjen för \(x^2+px+q\) är \(x=-\frac p2\)', p(r'Minimipunkten har \(x=-\frac b2\).')),
       li('Minsta värdet', mt(r'f\!\left(-\tfrac b2\right)=\tfrac{b^2}{4}-\tfrac{b^2}{2}+2=2-\tfrac{b^2}{4}')),
       li(r'Punkten ligger på \(y=x\): \(y\)-koordinaten är lika med \(x\)-koordinaten',
          al(r'2-\frac{b^2}{4}=-\frac b2', r'b^2-2b-8=0', r'b=1\pm\sqrt{1+8}=1\pm3')),
       li('Kontroll', p(r'\(b=4\) ger minimipunkten \((-2,\ -2)\) och \(b=-2\) ger \((1,\ 1)\). Båda ligger på \(y=x\).'))],
      r'\(b=-2\) eller \(b=4\).', r'Uttryck minimipunktens koordinater med \(b\). På linjen \(y=x\) är koordinaterna lika.', [-2, 4],
      mangd='b', formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
