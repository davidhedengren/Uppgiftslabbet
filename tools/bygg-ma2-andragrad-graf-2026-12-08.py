"""Påfyllnad Ma2 andragradsfunktion_graf (8 december 2026), omgång 3 i den löpande Ma2-påfyllnaden.

Området hade 37 kort men bara 4 på nivå 1, och många var samma fråga (”Bestäm nollställena och symmetrilinjen”). Här
läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2), nästan alla med en egen graf:
nollställen, f(0), minsta och största värde, avläsning av f(a), extrempunkt, symmetrilinje, tecknet på a, antal
lösningar till f(x) = k, tabell, växande och avtagande, f(x) = k och f(x) < 0 grafiskt, två grafer, symmetri när
bara halva grafen syns, formel ur graf (x² + bx + c, ax² + c, a(x − r)(x − s)) och problem där grafen kombineras med
en linje eller en triangel. Alla svar räknas om här. Logg: agent/MA2_ANDRAGRAD_GRAF_2026-12-08.md.

  python tools/bygg-ma2-andragrad-graf-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, polygon, BLA, ORA, ROD  # noqa: E402

G = Omgang('andragradsfunktion_graf', 2, K2ABC, 'ma2 andragrad graf 2026-12-08')
K = G.K
FA, FB = 'Avläsa egenskaper ur grafen', 'Bestämma formel från graf'
SYM = r'Symmetrilinjen ligger mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
NOLL = r'Nollställena är lösningarna till \(f(x)=0\), där grafen skär \(x\)-axeln'


def steg(a, b):
    s = 1 if b - a <= 12 else 2 if b - a <= 24 else 4
    return range(math.ceil(a / s) * s, math.floor(b / s) * s + 1, s)


def graf(f, x0, x1, y0, y1, label, a=None, b=None, extra=None, g=None, gfarg=ORA, etiketter=()):
    Pl = Plot(x0, x1, y0, y1, W=380, H=290).axlar(xt=steg(math.ceil(x0), math.floor(x1)), yt=steg(math.ceil(y0), math.floor(y1)))
    if extra:
        extra(Pl)
    Pl.kurva(f, a, b)
    if g:
        Pl.kurva(g, color=gfarg)
    for x, y, s, c in etiketter:
        Pl.text(x, y, s, c, 14, 'start')
    return Pl.svg(label)


def linje_y(k, x0, x1, text, xt):
    def rit(Pl):
        Pl.streck(x0, k, x1, k, ROD, 1.8, '7 5')
        Pl.text(xt, k + 0.45, text, ROD, 14, 'start')
    return rit


def bygg():
    # ================================================================== nivå 1
    f = lambda x: (x + 2) * (x - 4)  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -3.6, 5.6, -10, 6, 'Grafen till en andragradsfunktion som skär x-axeln där x = −2 och x = 4')
      + p('Bestäm funktionens nollställen.'),
      [li(NOLL, p(r'Grafen skär \(x\)-axeln där \(x=-2\) och \(x=4\).')),
       li('Kontrollera med symmetrin', p(r'Minimipunkten ligger mitt emellan, vid \(x=\frac{-2+4}{2}=1\), och det stämmer med figuren.'))],
      r'\(x=-2\) och \(x=4\).', r'Nollställena är de \(x\)-värden där grafen skär \(x\)-axeln.', [-2, 4], mangd='x', formaga=('begrepp',))

    f = lambda x: -x * x + 2 * x + 5  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -2.6, 4.6, -3, 7, 'Grafen till en nedåtvänd parabel som skär y-axeln där y = 5 och har sin högsta punkt i (1, 6)')
      + p(r'Bestäm \(f(0)\).'),
      [li(r'\(f(0)\) är funktionsvärdet där \(x=0\), det vill säga där grafen skär \(y\)-axeln',
          p(r'Grafen skär \(y\)-axeln i punkten \((0,\ 5)\).')),
       li('Svaret', mt('f(0)=5'))],
      r'\(f(0)=5\)', r'Leta upp punkten på grafen där \(x=0\). Den ligger på \(y\)-axeln.', 5, formaga=('begrepp',))

    f = lambda x: (x + 1) ** 2 - 4  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -4.6, 2.6, -5, 6, 'Grafen till en uppåtvänd parabel med minimipunkten (−1, −4)')
      + p('Bestäm funktionens minsta värde.'),
      [li(r'Minsta värdet är \(y\)-koordinaten i minimipunkten', p(r'Grafens lägsta punkt är \((-1,\ -4)\).')),
       li('Svaret', p(r'Det minsta värdet är \(-4\). Det antas när \(x=-1\).'))],
      r'Det minsta värdet är \(-4\).', r'Leta upp grafens lägsta punkt. Är det \(x\)- eller \(y\)-koordinaten som är funktionens värde?', -4,
      formaga=('begrepp',))

    f = lambda x: -x * x + 4 * x + 4  # noqa: E731
    assert f(3) == 7
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -0.8, 4.8, -2, 9, 'Grafen till en nedåtvänd parabel med maximipunkten (2, 8) som går genom (3, 7)')
      + p(r'Bestäm \(f(3)\) med hjälp av grafen.'),
      [li(r'Gå från \(x=3\) på \(x\)-axeln rakt upp till grafen', p(r'Grafen går genom punkten \((3,\ 7)\).')),
       li(r'Avläs funktionsvärdet: \(f(3)=7\)', p(r'Kontroll med symmetrin: \(f(1)\) har samma värde, eftersom 1 och 3 ligger lika långt från \(x=2\).'))],
      r'\(f(3)=7\)', r'Gå till \(x=3\) och läs av hur högt grafen ligger där.', 7, formaga=('begrepp',))

    f = lambda x: -(x + 2) ** 2 + 3  # noqa: E731
    q = K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
          + graf(f, -4.6, 1.6, -5, 5, 'Grafen till en nedåtvänd parabel med maximipunkten (−2, 3)')
          + p('Bestäm koordinaterna för grafens maximipunkt.'),
          [li(r'Maximipunkten är grafens högsta punkt, där den vänder', p(r'Den högsta punkten är \((-2,\ 3)\).')),
           li(r'Kontroll: grafen är symmetrisk kring \(x=-2\)', p(r'Till exempel är \(f(-3)=f(-1)=2\).'))],
          r'Maximipunkten är \((-2,\ 3)\).', 'Var vänder grafen? Läs av båda koordinaterna i den punkten.', None, formaga=('begrepp',))
    ordnad(q, [-2, 3], ['x', 'y'])

    f = lambda x: x * x - 8 * x + 12  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -0.6, 8.6, -5, 6, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = 2 och x = 6', 0.4, 7.6)
      + p('Bestäm grafens symmetrilinje.'),
      [li(r'Läs av nollställena', p(r'\(x=2\) och \(x=6\).')),
       li(SYM, mt(r'x=\frac{2+6}{2}=4'))],
      r'Symmetrilinjen är \(x=4\).', r'Symmetrilinjen ligger mitt emellan nollställena. Den går också genom grafens lägsta punkt.', 4,
      formaga=('begrepp',))

    f = lambda x: -0.5 * (x - 4) * (x + 2)  # noqa: E731
    r = r'\(a\lt 0\)'
    K(FA, 1, p(r'Figuren visar grafen till \(y=ax^2+bx+c\).')
      + graf(f, -3.6, 5.6, -4, 6, 'Grafen till en nedåtvänd parabel med maximipunkten (1, 4,5)')
      + p(r'Vad gäller för konstanten \(a\)?'),
      [li(r'Tecknet på \(a\) avgör hur parabeln vänder', p(r'Om \(a\gt0\) vänder parabeln uppåt (minimipunkt). Om \(a\lt0\) vänder den nedåt (maximipunkt).')),
       li('Läs av i figuren', p(r'Grafen har en maximipunkt, så \(a\lt0\).'))],
      r, r'Har grafen en högsta eller en lägsta punkt? Hur hänger det ihop med tecknet på \(a\)?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(a\gt 0\)', r'Med \(a\gt0\) vänder parabeln uppåt och har en lägsta punkt. Grafen i figuren har en högsta punkt.'),
           (r, None),
           (r'\(a=0\)', r'Om \(a=0\) försvinner \(x^2\)-termen, och grafen blir en rät linje.'),
           ('Det går inte att avgöra', r'Formen räcker: en parabel som vänder nedåt har alltid \(a\lt0\).')])

    f = lambda x: -(x + 1) ** 2 + 3  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till \(f\) och den streckade linjen \(y=3\).')
      + graf(f, -4.6, 2.6, -5, 5, 'Grafen till en nedåtvänd parabel med maximipunkten (−1, 3) och den streckade linjen y = 3, som nuddar grafen i maximipunkten',
             extra=linje_y(3, -4.6, 2.6, 'y = 3', 0.6))
      + p(r'Hur många lösningar har ekvationen \(f(x)=3\)?'),
      [li(r'Lösningarna till \(f(x)=3\) är \(x\)-värdena där grafen möter linjen \(y=3\)', p(r'Linjen nuddar grafen bara i maximipunkten \((-1,\ 3)\).')),
       li('Antal lösningar', p(r'En lösning, \(x=-1\).'))],
      'En lösning.', r'Räkna hur många gånger grafen och linjen \(y=3\) möts.', 1, formaga=('begrepp',))

    f = lambda x: (x + 1) ** 2 - 3  # noqa: E731
    xs = list(range(-4, 3))
    q = K(FA, 1, p(r'Tabellen visar några värden för andragradsfunktionen \(f\).')
          + tabell([r'\(x\)'] + [str(x).replace('-', '−') for x in xs], [[r'\(f(x)\)'] + [str(f(x)).replace('-', '−') for x in xs]])
          + p(r'Bestäm koordinaterna för grafens minimipunkt.'),
          [li('Leta efter lika funktionsvärden', p(r'\(f(-2)=f(0)=-2\) och \(f(-3)=f(1)=1\).')),
           li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{-2+0}{2}=-1\)', p(r'Där är \(f(-1)=-3\), det minsta värdet i tabellen.'))],
          r'Minimipunkten är \((-1,\ -3)\).', r'Vilka \(x\)-värden ger samma funktionsvärde? Minimipunkten ligger mitt emellan dem.', None,
          formaga=('begrepp',))
    ordnad(q, [-1, -3], ['x', 'y'])

    f = lambda x: -x * x + 3 * x + 4  # noqa: E731
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -2.6, 5.6, -6, 8, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −1 och x = 4')
      + p(r'Lös ekvationen \(f(x)=0\).'),
      [li(NOLL, p(r'Grafen skär \(x\)-axeln där \(x=-1\) och \(x=4\).')),
       li('Kontroll i formeln', p(r'Funktionen är \(f(x)=-x^2+3x+4\): \(f(4)=-16+12+4=0\) och \(f(-1)=-1-3+4=0\).'))],
      r'\(x=-1\) och \(x=4\).', r'\(f(x)=0\) betyder att grafen ligger på \(x\)-axeln. Var händer det?', [-1, 4], mangd='x',
      formaga=('begrepp',))

    f = lambda x: 0.5 * (x - 1) ** 2 - 2  # noqa: E731
    r = 'växande'
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -2.6, 4.6, -3, 5, 'Grafen till en uppåtvänd parabel med minimipunkten (1, −2)')
      + p(r'Är \(f\) växande eller avtagande när \(x\gt3\)?'),
      [li(r'Minimipunkten är \((1,\ -2)\)', p(r'Till höger om \(x=1\) stiger grafen.')),
       li(r'För \(x\gt3\) ligger vi till höger om minimipunkten', p(r'När \(x\) ökar blir \(f(x)\) större, så \(f\) är växande.'))],
      r'\(f\) är växande när \(x\gt3\).', r'Följ grafen åt höger från \(x=3\). Går den uppåt eller nedåt?', r, fmt='text',
      formaga=('begrepp',),
      alt=[('avtagande', r'Grafen går nedåt bara till vänster om minimipunkten, där \(x\lt1\).'),
           ('först avtagande och sedan växande', r'Grafen vänder vid \(x=1\), och det ligger utanför intervallet \(x\gt3\).'),
           (r, None),
           ('varken växande eller avtagande', r'När \(x\gt3\) stiger grafen hela tiden, så funktionen är växande.')])

    f = lambda x: 0.5 * x * x - 3  # noqa: E731
    assert f(-2) == -1
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -4.6, 4.6, -4, 6, 'Grafen till en uppåtvänd parabel med minimipunkten (0, −3) som går genom (−2, −1) och (2, −1)')
      + p(r'Bestäm \(f(-2)\).'),
      [li(r'Gå från \(x=-2\) rakt ner till grafen', p(r'Grafen går genom punkten \((-2,\ -1)\).')),
       li(r'Avläs: \(f(-2)=-1\)', p(r'Grafen är symmetrisk kring \(y\)-axeln, så \(f(2)\) är också \(-1\).'))],
      r'\(f(-2)=-1\)', r'Gå till \(x=-2\) och läs av funktionsvärdet där. Värdet kan vara negativt.', -1, formaga=('begrepp',))

    # ================================================================== nivå 2
    f = lambda x: x * x - 2 * x  # noqa: E731
    assert f(-1) == f(3) == 3
    K(FA, 2, p(r'Figuren visar grafen till \(f(x)=x^2-2x\) och den streckade linjen \(y=3\).')
      + graf(f, -2.6, 4.6, -2, 8, 'Grafen till f(x) = x² − 2x och den streckade linjen y = 3, som skär grafen i två punkter',
             extra=linje_y(3, -2.6, 4.6, 'y = 3', 1.6))
      + p(r'Lös ekvationen \(f(x)=3\) grafiskt.'),
      [li(r'Lösningarna är \(x\)-koordinaterna där grafen skär linjen \(y=3\)', p(r'Skärningspunkterna är \((-1,\ 3)\) och \((3,\ 3)\).')),
       li('Kontrollera genom insättning', al(r'f(-1)=1+2=3', r'f(3)=9-6=3'))],
      r'\(x=-1\) och \(x=3\).', r'Var skär grafen den streckade linjen? Läs av \(x\)-koordinaterna.', [-1, 3], mangd='x',
      formaga=('begrepp', 'procedur'))

    f = lambda x: x * x + x - 6  # noqa: E731
    q = K(FA, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
          + graf(f, -4.6, 3.6, -7, 7, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = −3 och x = 2')
          + p(r'För vilka \(x\) är \(f(x)\lt0\)?'),
          [li(r'\(f(x)\lt0\) där grafen ligger under \(x\)-axeln', p(r'Nollställena är \(x=-3\) och \(x=2\).')),
           li('Mellan nollställena ligger grafen under axeln', mt(r'-3\lt x\lt2'))],
          r'\(-3\lt x\lt2\)', r'Var ligger grafen under \(x\)-axeln? Börja med att läsa av nollställena.', None, formaga=('begrepp',))
    ordnad(q, [-3, 2], ['x större än', 'x mindre än'])

    f = lambda x: (x + 1) * (x - 2)  # noqa: E731
    q = K(FB, 2, p(r'Figuren visar grafen till \(f(x)=x^2+bx+c\).')
          + graf(f, -2.6, 3.6, -3, 5, 'Grafen till en uppåtvänd parabel som skär x-axeln där x = −1 och x = 2 och y-axeln där y = −2')
          + p(r'Bestäm \(b\) och \(c\).'),
          [li(r'Nollställena ger faktorerna: \(x=r\) ger \(x-r\)', p(r'Nollställena är \(x=-1\) och \(x=2\), så \(f(x)=(x+1)(x-2)\).')),
           li('Multiplicera ut', mt(r'(x+1)(x-2)=x^2-2x+x-2=x^2-x-2')),
           li(r'Kontroll med \(f(0)\)', p(r'\(c=f(0)=-2\) stämmer med var grafen skär \(y\)-axeln.'))],
          r'\(b=-1\) och \(c=-2\).', r'Läs av nollställena och skriv \(f(x)\) i faktorform. Multiplicera sedan ut.', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-1, -2], ['b', 'c'])

    f = lambda x: -2 * x * x + 8  # noqa: E731
    q = K(FB, 2, p(r'Figuren visar grafen till \(f(x)=ax^2+c\).')
          + graf(f, -3.6, 3.6, -4, 10, 'Grafen till en nedåtvänd parabel med maximipunkten (0, 8) som skär x-axeln där x = −2 och x = 2')
          + p(r'Bestäm \(a\) och \(c\).'),
          [li(r'\(c=f(0)\)', p(r'Grafen skär \(y\)-axeln där \(y=8\), så \(c=8\).')),
           li(r'Sätt in nollstället \(x=2\) i \(f(x)=ax^2+8\)', al(r'a\cdot2^2+8=0', r'4a=-8', r'a=-2'))],
          r'\(a=-2\) och \(c=8\).', r'Börja med \(c\): vad är \(f(0)\)? Använd sedan ett nollställe för att bestämma \(a\).', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [-2, 8], ['a', 'c'])

    f = lambda x: x * x - 2  # noqa: E731
    g = lambda x: -x * x + 6  # noqa: E731
    assert f(2) == g(2) == 2 and f(-2) == g(-2)
    K(FA, 2, p(r'Figuren visar graferna till \(f(x)=x^2-2\) och \(g(x)=-x^2+6\).')
      + graf(f, -3.6, 3.6, -3, 7, 'Graferna till f(x) = x² − 2 (uppåtvänd) och g(x) = −x² + 6 (nedåtvänd), som skär varandra i två punkter',
             g=g, etiketter=[(2.15, 6.2, 'f', BLA), (-3.4, -1.6, 'g', ORA)])
      + p(r'Lös ekvationen \(f(x)=g(x)\).'),
      [li(r'\(f(x)=g(x)\) där graferna skär varandra', p(r'Skärningspunkterna är \((-2,\ 2)\) och \((2,\ 2)\).')),
       li('Kontrollera algebraiskt', al(r'x^2-2=-x^2+6', r'2x^2=8', r'x^2=4', r'x=\pm2'))],
      r'\(x=-2\) och \(x=2\).', r'Var skär graferna varandra? Läs av \(x\)-koordinaterna.', [-2, 2], mangd='x', formaga=('begrepp', 'procedur'))

    f = lambda x: (x - 3) ** 2 - 1  # noqa: E731
    assert f(5) == f(1) == 3
    K(FA, 2, p(r'Figuren visar en del av grafen till andragradsfunktionen \(f\). Grafens minimipunkt är \((3,\ -1)\).')
      + graf(f, -0.6, 6.6, -2, 6, 'Vänstra halvan av en uppåtvänd parabel som slutar i minimipunkten (3, −1) och går genom (1, 3)', -0.6, 3.0)
      + p(r'Bestäm \(f(5)\).'),
      [li(r'Grafen är symmetrisk kring \(x=3\)', p(r'\(x=5\) ligger 2 steg till höger om symmetrilinjen. \(x=1\) ligger 2 steg till vänster.')),
       li(r'Därför är \(f(5)=f(1)\)', p(r'I figuren är \(f(1)=3\), så \(f(5)=3\).'))],
      r'\(f(5)=3\)', r'Grafen är symmetrisk kring linjen genom minimipunkten. Vilket \(x\) ligger lika långt från 3 som 5 gör?', 3,
      formaga=('begrepp', 'resonemang'))

    f = lambda x: -0.5 * (x - 1) ** 2 + 4.5  # noqa: E731
    q = K(FA, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
          + graf(f, -2.6, 4.6, -2, 6, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −2 och x = 4')
          + p('Bestäm funktionens största värde och för vilket \\(x\\) det antas.'),
          [li(SYM, p(r'Nollställena är \(x=-2\) och \(x=4\), så \(x=\frac{-2+4}{2}=1\).')),
           li(r'Största värdet är \(f(1)\)', p(r'Grafen ligger mitt emellan 4 och 5 när \(x=1\), det vill säga \(f(1)=4{,}5\).'))],
          r'Det största värdet är \(4{,}5\), och det antas när \(x=1\).',
          'Läs av nollställena. Maximipunkten ligger mitt emellan dem, och där kan du läsa av det största värdet.', None,
          formaga=('begrepp',))
    ordnad(q, [4.5, 1], ['största värde', 'x ='])

    f = lambda x: -2 * (x + 1) * (x - 3)  # noqa: E731
    assert f(0) == 6
    K(FB, 2, p(r'Figuren visar grafen till \(f(x)=a(x+1)(x-3)\).')
      + graf(f, -2.6, 4.6, -6, 10, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −1 och x = 3 och y-axeln där y = 6')
      + p(r'Bestäm \(a\).'),
      [li(r'Grafen skär \(y\)-axeln där \(y=6\), så \(f(0)=6\)', mt(r'f(0)=a(0+1)(0-3)=-3a')),
       li(r'Lös \(-3a=6\)', mt(r'a=-2')),
       li('Kontroll', p(r'\(a\lt0\) stämmer med att parabeln vänder nedåt.'))],
      r'\(a=-2\)', r'Använd punkten där grafen skär \(y\)-axeln. Sätt in \(x=0\) i formeln.', -2, formaga=('procedur', 'begrepp'))

    f = lambda x: 0.5 * (x - 2) ** 2 + 2  # noqa: E731
    K(FA, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -1.6, 5.6, -1, 8, 'Grafen till en uppåtvänd parabel med minimipunkten (2, 2). Grafen ligger helt ovanför x-axeln')
      + p('Hur många nollställen har funktionen?'),
      [li(NOLL, p(r'Grafens lägsta punkt är \((2,\ 2)\), som ligger ovanför \(x\)-axeln.')),
       li('Grafen når aldrig ner till x-axeln', p(r'Funktionen har inga nollställen: \(f(x)\ge2\) för alla \(x\).'))],
      'Inga nollställen.', r'Skär grafen \(x\)-axeln någonstans? Titta på grafens lägsta punkt.', 0, formaga=('begrepp',))

    f = lambda x: x * x + 2 * x - 5  # noqa: E731
    assert f(-3) == f(1) == -2
    K(FA, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(f, -4.6, 2.6, -7, 4, 'Grafen till en uppåtvänd parabel med minimipunkten (−1, −6) som går genom (−3, −2) och (1, −2)')
      + p(r'Lös ekvationen \(f(x)=-2\) med hjälp av grafen.'),
      [li(r'Tänk dig linjen \(y=-2\)', p(r'Den skär grafen i \((-3,\ -2)\) och \((1,\ -2)\).')),
       li(r'Lösningarna är \(x\)-koordinaterna', p(r'Kontroll med symmetrin: \(\frac{-3+1}{2}=-1\), som är minimipunktens \(x\)-koordinat.'))],
      r'\(x=-3\) och \(x=1\).', r'Följ linjen \(y=-2\) i rutnätet. Var möter den grafen?', [-3, 1], mangd='x', formaga=('begrepp',))

    # ================================================================== nivå 3
    f = lambda x: -2 * x * x + 8 * x  # noqa: E731
    q = K(FB, 3, p(r'Figuren visar grafen till \(f(x)=ax^2+bx+c\).')
          + graf(f, -0.8, 4.8, -3, 10, 'Grafen till en nedåtvänd parabel som går genom origo och (4, 0) och har maximipunkten (2, 8)')
          + p(r'Bestäm \(a\), \(b\) och \(c\).'),
          [li(r'Nollställena 0 och 4 ger \(f(x)=k\cdot x(x-4)\)', p('Faktorn \\(k\\) bestäms med maximipunkten \\((2,\\ 8)\\).')),
           li(r'Sätt in \(x=2\)', al(r'k\cdot2\cdot(2-4)=8', r'-4k=8', r'k=-2')),
           li('Multiplicera ut', mt(r'f(x)=-2x(x-4)=-2x^2+8x'))],
          r'\(a=-2\), \(b=8\) och \(c=0\).', r'Skriv först \(f(x)=k\,x(x-4)\) med hjälp av nollställena. Använd sedan maximipunkten.', None,
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [-2, 8, 0], ['a', 'b', 'c'])

    f = lambda x: -1.5 * (x + 3) * (x - 1)  # noqa: E731
    assert f(-1) == 6
    K(FB, 3, p(r'Figuren visar grafen till \(f(x)=a(x+3)(x-1)\).')
      + graf(f, -4.6, 2.6, -6, 8, 'Grafen till en nedåtvänd parabel som skär x-axeln där x = −3 och x = 1 och har maximipunkten (−1, 6)')
      + p(r'Bestäm \(a\).'),
      [li(SYM, p(r'\(x=\frac{-3+1}{2}=-1\). Maximipunkten är \((-1,\ 6)\).')),
       li(r'Sätt in \((-1,\ 6)\)', al(r'a(-1+3)(-1-1)=6', r'-4a=6', r'a=-1{,}5')),
       li('Kontroll', p(r'\(f(0)=-1{,}5\cdot3\cdot(-1)=4{,}5\), och grafen skär \(y\)-axeln mitt emellan 4 och 5.'))],
      r'\(a=-1{,}5\)', r'Använd en punkt på grafen som inte är ett nollställe, till exempel maximipunkten.', -1.5,
      formaga=('procedur', 'problemlösning'))

    f = lambda x: x * x - 1  # noqa: E731
    g = lambda x: x + 1  # noqa: E731
    assert f(-1) == g(-1) and f(2) == g(2)
    q = K(FA, 3, p(r'Figuren visar graferna till \(f(x)=x^2-1\) och \(g(x)=x+1\).')
          + graf(f, -2.6, 3.6, -2, 6, 'Graferna till f(x) = x² − 1, en parabel, och g(x) = x + 1, en rät linje, som skär varandra i (−1, 0) och (2, 3)',
                 g=g, etiketter=[(2.75, 4.9, 'f', BLA), (3.0, 3.3, 'g', ORA)])
          + p(r'För vilka \(x\) är \(f(x)\gt g(x)\)?'),
          [li(r'\(f(x)\gt g(x)\) där parabeln ligger ovanför linjen', p(r'Graferna skär varandra där \(x=-1\) och \(x=2\).')),
           li('Utanför skärningspunkterna ligger parabeln överst', p(r'Det gäller när \(x\lt-1\) eller \(x\gt2\).')),
           li('Kontroll algebraiskt', al(r'x^2-1=x+1', r'x^2-x-2=0', r'(x+1)(x-2)=0'))],
          r'\(x\lt-1\) eller \(x\gt2\).', r'Läs av skärningspunkterna. Ligger parabeln ovanför linjen mellan dem eller utanför dem?', None,
          formaga=('begrepp', 'resonemang'))
    ordnad(q, [-1, 2], ['x mindre än', 'eller x större än'])

    f = lambda x: 0.5 * x * x - 2  # noqa: E731
    q = K(FB, 3, p(r'Figuren visar grafen till \(f(x)=ax^2+c\). Grafen går genom punkterna \((0,\ -2)\) och \((2,\ 0)\).')
          + graf(f, -3.6, 3.6, -3, 4, 'Grafen till en uppåtvänd parabel med minimipunkten (0, −2) som skär x-axeln där x = −2 och x = 2')
          + p(r'Bestäm \(a\) och \(c\).'),
          [li(r'\(c=f(0)=-2\)', p(r'Punkten \((0,\ -2)\) ger \(c\) direkt.')),
           li(r'Sätt in \((2,\ 0)\) i \(f(x)=ax^2-2\)', al(r'a\cdot4-2=0', r'4a=2', r'a=0{,}5')),
           li('Kontroll', p(r'\(f(4)=0{,}5\cdot16-2=6\). Grafen är bredare än \(y=x^2\), som det ska vara när \(0\lt a\lt1\).'))],
          r'\(a=0{,}5\) och \(c=-2\).', r'Vad är \(f(0)\)? Sätt sedan in punkten \((2,\ 0)\) och lös ut \(a\).', None, formaga=('procedur',))
    ordnad(q, [0.5, -2], ['a', 'c'])

    f = lambda x: -x * x + 4 * x - 2  # noqa: E731
    r = r'\(a\lt 0\) och \(c\lt 0\)'
    K(FA, 3, p(r'Figuren visar grafen till \(y=ax^2+bx+c\).')
      + graf(f, -0.8, 4.8, -4, 4, 'Grafen till en nedåtvänd parabel med maximipunkten (2, 2) som skär y-axeln under x-axeln, där y = −2')
      + p(r'Vilket påstående om \(a\) och \(c\) stämmer?'),
      [li(r'Tecknet på \(a\) ur formen', p(r'Parabeln vänder nedåt, så \(a\lt0\).')),
       li(r'\(c=y(0)\) är där grafen skär \(y\)-axeln', p(r'Skärningen ligger under \(x\)-axeln, så \(c\lt0\).'))],
      r, r'Två saker att läsa av: vänder parabeln uppåt eller nedåt, och var skär den \(y\)-axeln?', r, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(a\lt 0\) och \(c\gt 0\)', r'\(c\) är \(y\)-värdet där \(x=0\), och där ligger grafen under \(x\)-axeln.'),
           (r'\(a\gt 0\) och \(c\lt 0\)', r'Med \(a\gt0\) skulle parabeln vända uppåt, men den har en högsta punkt.'),
           (r'\(a\gt 0\) och \(c\gt 0\)', 'Båda tecknen är fel: parabeln vänder nedåt och skär y-axeln under x-axeln.'),
           (r, None)])

    # ================================================================== nivå 4
    f = lambda x: 2 * (x - 1) ** 2 - 8  # noqa: E731
    assert f(3) == 0 and f(-1) == 0
    q = K(FB, 4, p(r'Figuren visar grafen till \(f(x)=ax^2+bx+c\). Grafen har minimipunkten \((1,\ -8)\) och nollstället \(x=3\).')
          + graf(f, -2.6, 4.6, -9, 6, 'Grafen till en uppåtvänd parabel med minimipunkten (1, −8) som skär x-axeln där x = −1 och x = 3')
          + p(r'Bestäm \(a\), \(b\) och \(c\).'),
          [li(r'Det andra nollstället ligger lika långt från symmetrilinjen \(x=1\)', p(r'\(3\) ligger 2 till höger, så det andra är \(x=-1\).')),
           li(r'Skriv \(f(x)=a(x+1)(x-3)\) och sätt in \((1,\ -8)\)', al(r'a\cdot2\cdot(-2)=-8', r'a=2')),
           li('Multiplicera ut', mt(r'f(x)=2(x+1)(x-3)=2(x^2-2x-3)=2x^2-4x-6'))],
          r'\(a=2\), \(b=-4\) och \(c=-6\).', r'Bestäm först det andra nollstället med symmetrin. Använd sedan minimipunkten för att få \(a\).', None,
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [2, -4, -6], ['a', 'b', 'c'])

    f = lambda x: x * x - 4 * x + 1  # noqa: E731
    assert f(5) == f(-1) == 6
    K(FA, 4, p(r'Figuren visar grafen till \(f(x)=x^2-4x+1\). En linje \(y=k\) skär grafen i två punkter som ligger 6 längdenheter '
               r'från varandra.')
      + graf(f, -1.6, 5.6, -4, 8, 'Grafen till f(x) = x² − 4x + 1, en uppåtvänd parabel med minimipunkten (2, −3)')
      + p(r'Bestäm \(k\).'),
      [li(r'Symmetrilinjen är \(x=2\) (minimipunkten är \((2,\ -3)\))', p('Skärningspunkterna ligger lika långt från symmetrilinjen, 3 längdenheter åt var sitt håll.')),
       li(r'Punkternas \(x\)-koordinater', mt(r'x=2-3=-1\quad\text{och}\quad x=2+3=5')),
       li(r'\(k\) är funktionsvärdet där', mt(r'k=f(5)=25-20+1=6'))],
      r'\(k=6\)', r'Skärningspunkterna ligger symmetriskt kring linjen genom minimipunkten. Hur långt från symmetrilinjen ligger var och en?', 6,
      formaga=('problemlösning', 'begrepp'))

    f = lambda x: 0.5 * (x + 2) * (x - 4)  # noqa: E731
    assert f(0) == -4 and f(1) == -4.5
    q = K(FB, 4, p(r'Figuren visar en del av grafen till andragradsfunktionen \(f\). Grafen skär \(x\)-axeln där \(x=-2\) och '
                   r'\(x=4\) och går genom \((0,\ -4)\). Minimipunkten syns inte i figuren.')
          + graf(f, -3.6, 0.6, -6, 4, 'Del av grafen till en uppåtvänd parabel som skär x-axeln där x = −2 och går genom (0, −4)', -3.6, 0.45)
          + p('Bestäm minimipunktens koordinater.'),
          [li(r'Nollställena ger \(f(x)=a(x+2)(x-4)\)', p(r'Sätt in \((0,\ -4)\): \(a\cdot2\cdot(-4)=-4\), så \(a=0{,}5\).')),
           li(SYM, mt(r'x=\frac{-2+4}{2}=1')),
           li(r'Minimivärdet är \(f(1)\)', mt(r'f(1)=0{,}5\cdot3\cdot(-3)=-4{,}5'))],
          r'Minimipunkten är \((1,\ -4{,}5)\).', r'Bestäm först formeln med nollställena och punkten \((0,\ -4)\). Var ligger symmetrilinjen?', None,
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [1, -4.5], ['x', 'y'])

    # ================================================================== nivå 5
    f = lambda x: -x * x + 4 * x  # noqa: E731

    def triangel(Pl):
        Pl.ut.append(polygon([(Pl.X(0), Pl.Y(0)), (Pl.X(1.4), Pl.Y(f(1.4))), (Pl.X(4), Pl.Y(0))], ORA, ORA, 2, 0.22))
        Pl.punkt(1.4, f(1.4), 'P', -6, -10, ORA, 'end')
        Pl.text(4.15, 0.55, 'A', ORA, 14, 'start')
    ar = [0.5 * 4 * f(x / 100) for x in range(1, 400)]
    assert abs(max(ar) - 8) < 1e-9
    K(FA, 5, p(r'Figuren visar grafen till \(f(x)=-x^2+4x\). Punkten \(P\) ligger på grafen mellan origo och \(A=(4,\ 0)\). '
               r'Tillsammans med origo och \(A\) bildar \(P\) en triangel.')
      + graf(f, -0.8, 4.8, -1, 5, 'Grafen till f(x) = −x² + 4x och en triangel med hörnen origo, A = (4, 0) och punkten P på grafen', extra=triangel)
      + p(r'Punkten \(P\) kan flyttas längs grafen. Bestäm den största area som triangeln kan få.'),
      [li(r'Triangelns area: \(\text{area}=\frac{\text{bas}\cdot\text{höjd}}{2}\)', p(r'Basen är sträckan från origo till \(A\), 4 längdenheter. Höjden är \(P\):s \(y\)-koordinat, \(f(x)\).')),
       li('Arean som funktion av x', mt(r'\text{area}=\frac{4\cdot f(x)}{2}=2f(x)')),
       li(r'Arean är störst när \(f(x)\) är störst', p(r'Symmetrilinjen är \(x=\frac{0+4}{2}=2\), och \(f(2)=-4+8=4\).')),
       li('Största arean', mt(r'2\cdot4=8'))],
      'Den största arean är 8 areaenheter.', r'Basen är alltid lika lång. Vilken höjd har triangeln, och när är den störst?', 8,
      formaga=('problemlösning', 'resonemang'))

    for c in (7, 11):
        assert abs(min((x / 100) ** 2 - 6 * x / 100 + c for x in range(-100, 1000)) - (c - 9)) < 1e-9
    K(FA, 5, p(r'Grafen till \(f(x)=x^2-6x+c\), där \(c\) är en konstant, har sin minimipunkt på avståndet 2 från \(x\)-axeln.')
      + p(r'Bestäm alla möjliga värden på \(c\).'),
      [li(r'Symmetrilinjen för \(x^2+px+q\) är \(x=-\frac p2\)',
          p(r'Här ger det \(x=3\), oberoende av \(c\).')),
       li('Minsta värdet', mt(r'f(3)=9-18+c=c-9')),
       li(r'Avståndet 2 från \(x\)-axeln: minimipunkten ligger på \(y=2\) eller \(y=-2\)', al(r'c-9=2\quad\Rightarrow\quad c=11', r'c-9=-2\quad\Rightarrow\quad c=7')),
       li('Kontroll', p(r'\(c=11\) ger minimipunkten \((3,\ 2)\) ovanför axeln och \(c=7\) ger \((3,\ -2)\) under.'))],
      r'\(c=7\) eller \(c=11\).', r'Symmetrilinjen beror inte på \(c\). Bestäm minsta värdet uttryckt i \(c\). Minimipunkten kan ligga över eller under \(x\)-axeln.',
      [7, 11], mangd='c', formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
