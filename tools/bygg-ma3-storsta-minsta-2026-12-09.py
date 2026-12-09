"""Påfyllnad Ma3c storsta_minsta (9 december 2026), omgång 35 i den löpande Ma3c-påfyllnaden.

Området hade 66 kort (14/30/13/7/2), och nästan alla nivå 1-kort var parabler på vertexform. Här läggs 32 handskrivna
kort till (nivå 1: 10, nivå 2: 9, nivå 3: 8, nivå 4: 5) med andra representationer och sammanhang: grafer, teckentabeller,
värdetabeller, derivatans graf, monotona funktioner, ändpunktsfällor, värdemängder, exponentialfunktioner, parametrar och
sammanhang (vattentank, vinst, kylrum, solpaneler, bassäng, rektangel under en parabel, växthus och två båtar). Två kort
är mängdträning med deluppgifter. Inga svar upprepar ett befintligt svar i området.

Kurs 1b och 1c, kapitel 3. Alla svar räknas om här. Logg: agent/MA3_STORSTA_MINSTA_2026-12-09.md.

  python tools/bygg-ma3-storsta-minsta-2026-12-09.py [--skriv]
"""
import collections
import importlib.util
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _mod(namn, fil):
    s = importlib.util.spec_from_file_location(namn, HERE / fil)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


O = _mod('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA, GRA, INK, ROD, tt, linje, pil, cirkel  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 storsta_minsta 2026-12-09'
OMR = 'storsta_minsta'
KAP = 3
K3 = ['1b', '1c']
FI, FV = 'Största och minsta värde på ett intervall', 'Extremvärden och värdemängd'
DER = r'Derivera term för term: \(D(x^n)=nx^{n-1}\)'
SM = ['största värde', 'minsta värde']
MS = ['minsta värde', 'största värde']
E = math.e
LN2 = math.log(2)


def teck(xs, fp, fv, bredd=360):
    """Teckentabell: xs, fp och fv är listor med lika många celler (tom sträng = tom cell)."""
    th = r'<th scope="col">\(x\)</th>' + ''.join(f'<th scope="col">{x}</th>' for x in xs)
    rad = lambda namn, celler: f'<tr><td>{namn}</td>' + ''.join(f'<td>{c}</td>' for c in celler) + '</tr>'  # noqa: E731
    return (f'<table class="data" style="width:100%;max-width:{bredd}px"><thead><tr>{th}</tr></thead><tbody>'
            + rad(r"\(f\,'(x)\)", fp) + rad(r'\(f(x)\)', fv) + '</tbody></table>')


def graf(f, x0, x1, y0, y1, xt, yt, label, a, b, punkter=(), xl='x', yl='y', W=380, Hh=280):
    P = Plot(x0, x1, y0, y1, W=W, H=Hh)
    P.axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl)
    P.kurva(f, a, b)
    for x, y in punkter:
        P.punkt(x, y)
    return P.svg(label)


def rektangelfig():
    P = Plot(-4, 4, -1.5, 13.5, W=340, H=300)
    P.axlar(xt=range(-3, 4), yt=range(2, 13, 2))
    P.kurva(lambda x: 12 - x * x, -math.sqrt(12), math.sqrt(12))
    x = 1.6
    y = 12 - x * x
    P.ut.append(linje(P.X(-x), P.Y(0), P.X(-x), P.Y(y), ORA, 2.6) + linje(P.X(x), P.Y(0), P.X(x), P.Y(y), ORA, 2.6)
                + linje(P.X(-x), P.Y(y), P.X(x), P.Y(y), ORA, 2.6) + linje(P.X(-x), P.Y(0), P.X(x), P.Y(0), ORA, 2.6))
    P.ut.append(linje(P.X(0), P.Y(0.9), P.X(x), P.Y(0.9), INK, 1.4) + linje(P.X(0), P.Y(0.5), P.X(0), P.Y(1.3), INK, 1.4)
                + linje(P.X(x), P.Y(0.5), P.X(x), P.Y(1.3), INK, 1.4))
    P.ut.append(tt((P.X(0) + P.X(x)) / 2, P.Y(0.9) - 5, 'x', 14, italic=True, halo=True))
    P.text(1.0, 12.7, 'y = 12 − x²', BLA, 13, 'start')
    return P.svg('Parabeln y = 12 − x² och en rektangel med två hörn på x-axeln och två hörn på parabeln. '
                 'Det högra nedre hörnet ligger i x.')


def batfig():
    W, Hh = 380, 210
    bx, ax, y = 60, 320, 160
    b = linje(30, y, 360, y, GRA, 1.2, '5 4')
    b += cirkel(bx, y, 7, BLA) + cirkel(ax, y, 7, ORA)
    b += tt(bx, y + 26, 'B', 15, bold=True) + tt(ax, y + 26, 'A', 15, bold=True)
    b += pil(bx, y - 12, bx, 60, BLA, 3) + tt(bx + 10, 80, '3 km/h', 13, 'start', BLA)
    b += pil(ax - 12, y - 18, ax - 92, y - 18, ORA, 3) + tt(ax - 52, y - 30, '4 km/h', 13, 'middle', ORA)
    b += tt((bx + ax) / 2, y + 26, '25 km', 13, fill=GRA)
    b += tt(350, 24, 'N', 14, bold=True) + pil(350, 66, 350, 32, INK, 2, 9)
    return H.svg(W, Hh, b, 'Båt B och båt A på samma linje i öst–västlig riktning, 25 km från varandra. B kör norrut med 3 km/h '
                 'och A kör västerut mot B med 4 km/h.')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, ordnad=None, **kw):
        if ordnad:
            q = O.kort(OMR, KAP, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mangd='x', mr=kw.pop('mr', False), **kw)
            q.update(svarsstruktur='ordnad', svarEtiketter=list(ordnad))
        else:
            q = O.kort(OMR, KAP, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, formaga=('procedur',)):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, False, False, led, {}, kurs=K3)
        q.pop('id')
        q.update(tillagd=TILLAGD, arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0))

    # ================================================================== nivå 1
    f, g, h = (lambda x: x ** 3 + 2 * x), (lambda x: 5 - x ** 3), (lambda x: x * x + 4 * x)
    assert (f(2), g(2), h(3)) == (12, -3, 21) and f(0) < f(2) and g(-1) > g(2) and h(0) < h(3)
    DU(FI, p('Varje funktion är antingen växande eller avtagande i hela intervallet.'),
       [D(r'Bestäm det största värdet av \(f(x)=x^3+2x\) för \(0\le x\le2\).',
          [li(r"\(f'(x)=3x^2+2\gt0\): \(f\) är växande", p('Det största värdet finns i den högra ändpunkten.')),
           li(r'Sätt in \(x=2\)', mt(r'f(2)=2^3+2\cdot2=8+4=12'))],
          'Största värdet är 12.', 'Om funktionen hela tiden växer, var i intervallet är den störst?', 12, 1),
        D(r'Bestäm det minsta värdet av \(g(x)=5-x^3\) för \(-1\le x\le2\).',
          [li(r"\(g'(x)=-3x^2\le0\): \(g\) är avtagande", p('Det minsta värdet finns i den högra ändpunkten.')),
           li(r'Sätt in \(x=2\)', mt(r'g(2)=5-2^3=5-8=-3'))],
          r'Minsta värdet är \(-3\).', 'Om funktionen hela tiden avtar, var i intervallet är den minst?', -3, 1),
        D(r'Bestäm det största värdet av \(h(x)=x^2+4x\) för \(0\le x\le3\).',
          [li(DER, mt(r"h'(x)=2x+4")),
           li(r"\(h'(x)\gt0\) när \(x\ge0\): \(h\) är växande i intervallet", p('Det största värdet finns i den högra ändpunkten.')),
           li(r'Sätt in \(x=3\)', mt(r'h(3)=3^2+4\cdot3=9+12=21'))],
          'Största värdet är 21.', 'Undersök tecknet på derivatan när x ligger mellan 0 och 3.', 21, 1)],
       'Undersök först om funktionen växer eller avtar. Då ligger det sökta värdet i en av ändpunkterna.')

    f = lambda x: x * x - 2 * x - 1  # noqa: E731
    assert (f(-1), f(1), f(4)) == (2, -2, 7)
    K(FI, 1, p(r'Figuren visar grafen till funktionen \(f\) för \(-1\le x\le4\).')
      + graf(f, -1.6, 4.6, -3, 8, range(-1, 5), range(-2, 8), 'Grafen till en parabel mellan x = −1 och x = 4. Den lägsta punkten är '
             '(1, −2) och den högsta är den högra ändpunkten (4, 7).', -1, 4, [(-1, 2), (1, -2), (4, 7)])
      + p('Vilket är funktionens största och minsta värde i intervallet?'),
      [li(r'Största värdet är den högsta punkten på grafen: \((4,\,7)\)', p('Den ligger i den högra ändpunkten.')),
       li(r'Minsta värdet är den lägsta punkten på grafen: \((1,\,-2)\)', p('Det är grafens dal.'))],
      r'Största värdet är 7 och minsta värdet är \(-2\).', 'Leta upp grafens högsta och lägsta punkt. Glöm inte ändpunkterna.',
      [7, -2], ordnad=SM)

    K(FV, 1, p(r'Funktionen \(f\) är definierad för alla \(x\). Dess derivata har tecknen i tabellen.')
      + teck(['', r'\(-1\)', ''], [r'\(+\)', r'\(0\)', r'\(-\)'], ['↗', r'\(13\)', '↘'], 300)
      + p(r'Vilket är det största värde som \(f(x)\) kan anta?'),
      [li(r"Derivatan byter tecken från + till − där \(x=-1\): maximipunkt", p('Funktionen växer fram till x = −1 och avtar sedan.')),
       li(r'Läs av funktionsvärdet i tabellen: \(f(-1)\)', mt(r'f(-1)=13'))],
      'Största värdet är 13.', 'Var slutar funktionen att växa och börjar avta? Vilket värde står där i raden för f(x)?', 13,
      formaga=('begrepp', 'procedur'))

    K(FI, 1, p(r"Funktionen \(f\) är deriverbar, och \(f'(x)=0\) bara för \(x=1\). I tabellen visas några funktionsvärden.")
      + O.tabell([r'\(x\)', r'\(-2\)', r'\(1\)', r'\(3\)'], [[r'\(f(x)\)', r'\(4\)', r'\(-7\)', r'\(9\)']], 300)
      + p(r'Vilket är det minsta värdet av \(f(x)\) i intervallet \(-2\le x\le3\)?'),
      [li(r"Kandidater: ändpunkterna och nollstället till \(f'(x)\)", p(r'Det minsta värdet finns i \(x=-2\), \(x=1\) eller \(x=3\).')),
       li(r'Jämför \(f(-2)=4\), \(f(1)=-7\) och \(f(3)=9\)', p(r'Det minsta av dem är \(-7\).'))],
      r'Minsta värdet är \(-7\).', 'Var kan ett minsta värde finnas i ett intervall? Jämför värdena i tabellen.', -7)

    f = lambda x: (x - 2) ** 2 - 3  # noqa: E731
    rv = r'\(-3\le y\le6\)'
    K(FV, 1, p(r'Figuren visar grafen till \(f(x)=(x-2)^2-3\) för \(0\le x\le5\).')
      + graf(f, -0.6, 5.6, -4, 7, range(0, 6), range(-3, 7), 'Grafen till en parabel mellan x = 0 och x = 5 med lägsta punkten (2, −3). '
             'I ändpunkterna är y = 1 och y = 6.', 0, 5, [(0, 1), (2, -3), (5, 6)])
      + p('Vilken är funktionens värdemängd?'),
      [li(r'Minsta värdet är dalen: \(f(2)=-3\)', p('Grafen går inte lägre än så.')),
       li(r'Största värdet är i den högra ändpunkten: \(f(5)=(5-2)^2-3=6\)', p(r'Den vänstra ändpunkten ger bara \(f(0)=1\).'))],
      r'Värdemängden är \(-3\le y\le6\).', 'Värdemängden är alla y-värden som grafen antar. Var är grafen lägst och högst?', rv,
      fmt='text', formaga=('begrepp',),
      alt=[(r'\(1\le y\le6\)', r'Det är bara värdena i ändpunkterna. Grafen går längre ned, till \(-3\) där \(x=2\).'),
           (r'\(0\le y\le5\)', 'Det är definitionsmängden, det vill säga de x-värden som funktionen är ritad för.'),
           (rv, None),
           (r'\(-3\le y\le1\)', r'Grafen når \(y=6\) i den högra ändpunkten.')])

    N = lambda t: t ** 3 - 6 * t * t + 9 * t + 3  # noqa: E731
    assert (N(0), N(1), N(3), N(4)) == (3, 7, 3, 7)
    K(FI, 1, p(r'Vattennivån i en tank är \(N(t)=t^3-6t^2+9t+3\) dm, där \(t\) är tiden i timmar och \(0\le t\le4\). '
               r'Figuren visar grafen till \(N\).')
      + graf(N, -0.4, 4.4, -0.8, 8.6, range(0, 5), range(1, 9), 'Grafen till N(t) från t = 0 till t = 4. Den når 7 vid t = 1 och t = 4 '
             'och 3 vid t = 0 och t = 3.', 0, 4, [(0, 3), (1, 7), (3, 3), (4, 7)], xl='t (h)', yl='N (dm)')
      + p('Vilken är den högsta och den lägsta vattennivån?'),
      [li('Grafen når samma högsta nivå två gånger: vid toppen och i högra ändpunkten', p(r'\(N(1)=1-6+9+3=7\) och \(N(4)=64-96+36+3=7\).')),
       li(r'Lägsta nivån: i vänstra ändpunkten och i dalen, \(N(0)=N(3)=3\)', p(r'\(N(3)=27-54+27+3=3\).'))],
      'Högsta nivån är 7 dm och lägsta nivån är 3 dm.', 'Läs av den högsta och den lägsta punkten på grafen, även i ändpunkterna.',
      [7, 3], ordnad=['högsta nivå', 'lägsta nivå'], enhet='dm', formaga=('procedur', 'modellering'))

    K(FV, 1, p(r"För funktionen \(f\) gäller att \(f'(x)=x-4\) och att \(f(4)=-6\).") + p('Vilket är funktionens minsta värde?'),
      [li(r"Derivatan är noll där \(x-4=0\)", mt('x=4')),
       li(r"Derivatan byter tecken från − till +: \(f'(3)=-1\) och \(f'(5)=1\)", p('Funktionen avtar fram till x = 4 och växer sedan, så x = 4 ger minsta värdet.')),
       li(r'Funktionsvärdet där: \(f(4)\)', mt(r'f(4)=-6'))],
      r'Minsta värdet är \(-6\).', "Var är f′(x) = 0? Funktionsvärdet där står redan i uppgiften.", -6)

    f = lambda x: -(x - 1) ** 2 + 4  # noqa: E731
    assert (f(-2), f(1), f(3)) == (-5, 4, 0)
    K(FI, 1, p(r'Figuren visar grafen till funktionen \(f\) för \(-2\le x\le3\).')
      + graf(f, -2.6, 3.6, -6, 5, range(-2, 4), range(-5, 5), 'Grafen till en parabel mellan x = −2 och x = 3 med högsta punkten (1, 4). '
             'Den vänstra ändpunkten (−2, −5) ligger lägst.', -2, 3, [(-2, -5), (1, 4), (3, 0)])
      + p(r'Vid vilket x-värde antar \(f\) sitt minsta värde?'),
      [li(r'Den lägsta punkten på grafen är vänstra ändpunkten \((-2,\,-5)\)', p('Toppen vid x = 1 ger det största värdet, inte det minsta.')),
       li(r'Jämför med högra ändpunkten: \(f(3)=0\gt-5\)', p(r'Därför antas minsta värdet i \(x=-2\).'))],
      r'\(x=-2\)', 'Grafen har ingen dal. Jämför i stället grafens två ändpunkter.', -2, formaga=('begrepp', 'procedur'))

    r10 = 'Största värdet är 4 och minsta värdet är 0.'
    K(FI, 1, p(r'Vilket påstående stämmer för \(f(x)=x^2\) i intervallet \(-1\le x\le2\)?'),
      [li(r"Derivatan \(f'(x)=2x\) är noll för \(x=0\)", p('Nollstället ligger i intervallet och ger parabelns lägsta punkt.')),
       li(r'Jämför \(f(-1)=1\), \(f(0)=0\) och \(f(2)=4\)', p('Det största är 4 och det minsta är 0.'))],
      r10, 'Räkna ut f(x) i ändpunkterna och där parabeln vänder.', r10, fmt='text', formaga=('begrepp',),
      alt=[('Största värdet är 4 och minsta värdet är 1.', r'Det minsta värdet ligger inte i en ändpunkt: \(f(0)=0\) är mindre än \(f(-1)=1\).'),
           ('Största värdet är 1 och minsta värdet är 0.', r'\(f(2)=4\) är större än 1.'),
           (r10, None),
           ('Funktionen saknar minsta värde i intervallet.', r'En kontinuerlig funktion har alltid ett minsta värde i ett slutet intervall. Här är det \(f(0)=0\).')])

    K(FI, 1, p(r'Ett företags vinst är \(V(x)\) kr när det säljer \(x\) varor, där \(0\le x\le50\). Det är känt att \(V^{\prime}(x)=0\) bara för '
               r'\(x=30\), och att \(V(0)=-200\), \(V(30)=700\) och \(V(50)=300\).') + p('Hur stor är den största vinsten?'),
      [li(r"Största värdet finns i en ändpunkt eller där \(V\,'(x)=0\)", p(r'Kandidaterna är \(x=0\), \(x=30\) och \(x=50\).')),
       li(r'Jämför \(V(0)=-200\), \(V(30)=700\) och \(V(50)=300\)', p('Det största värdet är 700.'))],
      'Den största vinsten är 700 kr.', 'Jämför vinsten i intervallets ändpunkter och där derivatan är noll.', 700, enhet='kr',
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    f = lambda x: x ** 3 - 12 * x  # noqa: E731
    assert (f(-3), f(-2), f(0), f(2), f(3), f(-1), f(5)) == (9, 16, 0, -16, -9, 11, 65)
    STEG0 = li(DER, al(r"f'(x)=3x^2-12", r"3x^2-12=0\;\Rightarrow\;x=\pm2"))
    DU(FI, p(r'Funktionen \(f(x)=x^3-12x\) undersöks i olika intervall.'),
       [D(r'Bestäm det största värdet för \(-3\le x\le0\).',
          [STEG0, li(r'Bara \(x=-2\) ligger i intervallet. Jämför med ändpunkterna', al(r'f(-3)=-27+36=9', r'f(-2)=-8+24=16', r'f(0)=0'))],
          'Största värdet är 16.', 'Lös f′(x) = 0. Räkna ut f(x) där och i ändpunkterna.', 16, 2),
        D(r'Bestäm det minsta värdet för \(0\le x\le3\).',
          [STEG0, li(r'Bara \(x=2\) ligger i intervallet. Jämför med ändpunkterna', al(r'f(0)=0', r'f(2)=8-24=-16', r'f(3)=27-36=-9'))],
          r'Minsta värdet är \(-16\).', 'Lös f′(x) = 0. Vilka nollställen ligger mellan 0 och 3?', -16, 2),
        D(r'Bestäm det största värdet för \(-1\le x\le5\).',
          [STEG0, li(r'\(x=-2\) ligger utanför intervallet. Jämför \(x=2\) med ändpunkterna', al(r'f(-1)=-1+12=11', r'f(2)=8-24=-16', r'f(5)=125-60=65')),
           li('Största värdet finns i högra ändpunkten', p('Funktionen växer efter x = 2 och hinner bli större än i början av intervallet.'))],
          'Största värdet är 65.', 'Det största värdet behöver inte ligga i en maximipunkt. Pröva ändpunkterna.', 65, 2)],
       'Derivatan är noll i x = −2 och x = 2. Ta bara med de nollställen som ligger i intervallet, och glöm inte ändpunkterna.')

    K(FV, 2, p(r'Vilket är det minsta värde som \(f(x)=x^2+6x+20\) kan anta?'),
      [li(DER, mt("f'(x)=2x+6")),
       li(r"Lös \(f'(x)=0\)", al('2x+6=0', 'x=-3'), p('Parabeln öppnar sig uppåt, så x = −3 ger det minsta värdet.')),
       li(r'Sätt in \(x=-3\) i \(f(x)\)', mt(r'f(-3)=(-3)^2+6\cdot(-3)+20=9-18+20=11'))],
      'Minsta värdet är 11.', 'Derivera och lös f′(x) = 0. Sätt sedan in x-värdet i f(x).', 11)

    K(FI, 2, p(r'Vilket är det minsta värdet av \(f(x)=12-x^2\) i intervallet \(-1\le x\le4\)?'),
      [li(r"\(f'(x)=-2x\) är noll för \(x=0\)", p(r'Där har parabeln sin högsta punkt, \(f(0)=12\). Den ger inte det minsta värdet.')),
       li(r'Jämför ändpunkterna: \(f(-1)\) och \(f(4)\)', al(r'f(-1)=12-1=11', r'f(4)=12-16=-4'))],
      r'Minsta värdet är \(-4\).', 'Parabeln har en topp, inte en dal. Var i intervallet blir den lägst?', -4, formaga=('procedur', 'begrepp'))

    T = lambda t: t * t - 8 * t + 6  # noqa: E731
    assert (T(0), T(4), T(6)) == (6, -10, -6)
    K(FI, 2, p(r'Temperaturen i ett kylrum är \(T(t)=t^2-8t+6\) °C, där \(t\) är tiden i timmar efter att kylaggregatet startade och '
               r'\(0\le t\le6\).') + p('Vilken är den lägsta temperaturen?'),
      [li(r"Derivera: \(T\,'(t)=2t-8\)", al(r"T\,'(t)=0", 't=4')),
       li(r'Sätt in \(t=4\)', mt(r'T(4)=16-32+6=-10')),
       li(r'Jämför med ändpunkterna: \(T(0)=6\) och \(T(6)=36-48+6=-6\)', p(r'Båda är högre än \(-10\).'))],
      r'Den lägsta temperaturen är \(-10\) °C.', 'Derivera T(t) och lös T′(t) = 0. Jämför med temperaturen i ändpunkterna.', -10,
      enhet='°C', formaga=('procedur', 'modellering'))

    f = lambda x: 2 * x ** 3 - 3 * x * x - 12 * x  # noqa: E731
    assert (f(-2), f(-1), f(2), f(3)) == (-4, 7, -20, -9)
    K(FI, 2, p(r'Bestäm det största och det minsta värdet av \(f(x)=2x^3-3x^2-12x\) när \(-2\le x\le3\).'),
      [li(DER, mt("f'(x)=6x^2-6x-12")),
       li(r"Dela med 6 och lös \(x^2-x-2=0\) med pq-formeln", al(r'x=\frac12\pm\sqrt{\frac14+2}=\frac12\pm\frac32', r'x=-1\quad\text{eller}\quad x=2'),
          p('Båda ligger i intervallet.')),
       li(r'Jämför \(f(x)\) i nollställena och i ändpunkterna', al(r'f(-2)=-16-12+24=-4', r'f(-1)=-2-3+12=7', r'f(2)=16-12-24=-20', r'f(3)=54-27-36=-9'))],
      r'Största värdet är 7 och minsta värdet är \(-20\).', 'Lös f′(x) = 0 och räkna ut f(x) i fyra punkter: två nollställen och två ändpunkter.',
      [7, -20], ordnad=SM)

    f = lambda x: x ** 3 - 3 * x + 1  # noqa: E731
    assert (f(-2), f(-1), f(1), f(2)) == (-1, 3, -1, 3)
    K(FV, 2, p(r'Bestäm värdemängden till \(f(x)=x^3-3x+1\) när \(-2\le x\le2\).'),
      [li(DER, al(r"f'(x)=3x^2-3", r"3x^2-3=0\;\Rightarrow\;x=\pm1")),
       li(r'Jämför \(f(x)\) i \(x=\pm1\) och i ändpunkterna', al(r'f(-2)=-8+6+1=-1', r'f(-1)=-1+3+1=3', r'f(1)=1-3+1=-1', r'f(2)=8-6+1=3')),
       li('Värdemängden går från det minsta till det största värdet', mt(r'-1\le y\le3'))],
      r'Värdemängden är \(-1\le y\le3\).', 'Värdemängden går från funktionens minsta till dess största värde i intervallet.',
      [-1, 3], ordnad=MS, formaga=('procedur', 'begrepp'))

    P = lambda t: 0.4 * (12 * t - t * t)  # noqa: E731
    assert abs(P(6) - 14.4) < 1e-12
    K(FV, 2, p(r'Effekten från en solpanelpark är \(P(t)=0{,}4(12t-t^2)\) kW, där \(t\) är tiden i timmar efter klockan 06.00 och '
               r'\(0\le t\le12\).') + p('Hur stor är den största effekten?'),
      [li(r"Derivera: \(P\,'(t)=0{,}4(12-2t)\)", al(r"P\,'(t)=0", '12-2t=0', 't=6')),
       li(r'Sätt in \(t=6\)', mt(r'P(6)=0{,}4\cdot(72-36)=0{,}4\cdot36=14{,}4')),
       li(r'Kontroll: \(P(0)=P(12)=0\)', p('Effekten är noll i båda ändpunkterna, så t = 6 ger den största effekten.'))],
      r'Den största effekten är \(14{,}4\) kW.', 'Derivera P(t) och lös P′(t) = 0. Vilken tid på dagen blir det?', 14.4, enhet='kW',
      formaga=('procedur', 'modellering'))

    r17 = r'\(16\)'
    K(FI, 2, p(r'Elsa ska bestämma det största värdet av \(f(x)=x^3-3x^2\) i intervallet \(1\le x\le4\). Hon löser \(f^{\prime}(x)=0\), får '
               r'\(x=0\) och \(x=2\) och räknar ut \(f(0)=0\) och \(f(2)=-4\). Hon svarar att det största värdet är 0.')
      + p('Vilket är det rätta största värdet?'),
      [li(r'\(x=0\) ligger utanför intervallet \(1\le x\le4\)', p('Bara x = 2 ska vara med av derivatans nollställen.')),
       li(r'Jämför \(f(1)\), \(f(2)\) och \(f(4)\)', al(r'f(1)=1-3=-2', r'f(2)=8-12=-4', r'f(4)=64-48=16'))],
      'Det största värdet är 16.', 'Vilka av Elsas x-värden ligger i intervallet? Har hon glömt några punkter?', r17, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(0\)', r'\(x=0\) ligger utanför intervallet, så \(f(0)\) räknas inte.'),
           (r'\(-4\)', r'\(f(2)=-4\) är det minsta värdet, inte det största.'),
           (r17, None),
           (r'\(-2\)', r'\(f(1)=-2\) är värdet i vänstra ändpunkten. Den högra ändpunkten ger ett större värde.')])

    K(FI, 2, p(r'Funktionen \(f\) är definierad för \(0\le x\le6\). I tabellen visas tecknen för \(f^{\prime}(x)\) och några värden av \(f(x)\).')
      + teck([r'\(0\)', '', r'\(2\)', '', r'\(5\)', '', r'\(6\)'], ['', r'\(+\)', r'\(0\)', r'\(-\)', r'\(0\)', r'\(+\)', ''],
             [r'\(1\)', '↗', r'\(9\)', '↘', r'\(-3\)', '↗', r'\(4\)'], 380)
      + p('Vilket är funktionens största och minsta värde?'),
      [li(r'Kandidater för största värdet: maximipunkten \(x=2\) och ändpunkten \(x=6\)', p(r'\(f(2)=9\) är större än \(f(6)=4\).')),
       li(r'Kandidater för minsta värdet: minimipunkten \(x=5\) och ändpunkten \(x=0\)', p(r'\(f(5)=-3\) är mindre än \(f(0)=1\).'))],
      r'Största värdet är 9 och minsta värdet är \(-3\).', 'Jämför värdena i maximipunkten och minimipunkten med värdena i ändpunkterna.',
      [9, -3], ordnad=SM, formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 3
    f = lambda x: x ** 4 - 4 * x ** 3  # noqa: E731
    assert (f(-1), f(0), f(3), f(4)) == (5, 0, -27, 0)
    K(FI, 3, p(r'Bestäm det största och det minsta värdet av \(f(x)=x^4-4x^3\) i intervallet \(-1\le x\le4\).'),
      [li(DER, mt("f'(x)=4x^3-12x^2")),
       li(r"Bryt ut \(4x^2\) och lös \(f'(x)=0\)", al(r'4x^2(x-3)=0', r'x=0\quad\text{eller}\quad x=3')),
       li(r'Jämför \(f(x)\) i nollställena och i ändpunkterna', al(r'f(-1)=1+4=5', r'f(0)=0', r'f(3)=81-108=-27', r'f(4)=256-256=0'),
          p('I x = 0 byter derivatan inte tecken (terrasspunkt), men värdet ska ändå jämföras.'))],
      r'Största värdet är 5 och minsta värdet är \(-27\).', 'Faktorisera derivatan. Det största värdet kan ligga i en ändpunkt.',
      [5, -27], ordnad=SM)

    Vp = lambda t: 14 - 2 * t  # noqa: E731
    PL = Plot(-0.6, 10.6, -8, 16, W=380, H=280)
    PL.axlar(xt=range(1, 11), yt=range(-4, 16, 4), xlabel='t (h)', ylabel="V′(t)")
    PL.kurva(Vp, 0, 10)
    K(FV, 3, p(r"Vattenvolymen i en bassäng är \(V(t)\) m³, där \(t\) är tiden i timmar och \(0\le t\le10\). Figuren visar grafen "
               r"till derivatan \(V\,'(t)\).")
      + PL.svg("Grafen till derivatan V′(t) är en rät linje som börjar i 14 vid t = 0, skär t-axeln vid t = 7 och slutar i −6 vid t = 10.")
      + p('Vid vilken tidpunkt är vattenvolymen störst?'),
      [li(r"\(V\,'(t)\gt0\) för \(t\lt7\)", p('Derivatan är positiv, så volymen ökar fram till t = 7.')),
       li(r"\(V\,'(t)\lt0\) för \(t\gt7\)", p('Derivatan är negativ, så volymen minskar efter t = 7.')),
       li(r'Teckenbyte från + till − i \(t=7\): största volymen', p('Volymen är större vid t = 7 än i båda ändpunkterna.'))],
      r'Volymen är störst vid \(t=7\) h.', 'Figuren visar derivatan, inte volymen. När ökar volymen och när minskar den?', 7, enhet='h',
      formaga=('begrepp', 'procedur'))

    A = lambda x: 24 * x - 2 * x ** 3  # noqa: E731
    assert A(2) == 32 and A(2) == 2 * 2 * (12 - 4)
    K(FV, 3, p(r'En rektangel har två hörn på x-axeln och två hörn på parabeln \(y=12-x^2\), som i figuren. Rektangelns area är '
               r'\(A(x)=24x-2x^3\) areaenheter, där \(0\lt x\lt\sqrt{12}\).') + rektangelfig() + p('Hur stor är den största arean?'),
      [li(DER, mt("A'(x)=24-6x^2")),
       li(r"Lös \(A'(x)=0\)", al('6x^2=24', 'x^2=4', 'x=2'), p(r'Bara \(x=2\) ligger i intervallet.')),
       li(r"Teckenbyte: \(A'(1)=18\gt0\) och \(A'(3)=-30\lt0\)", p('Arean växer och minskar sedan, så x = 2 ger den största arean.')),
       li(r'Sätt in \(x=2\) i \(A(x)\)', mt(r'A(2)=24\cdot2-2\cdot2^3=48-16=32'))],
      'Den största arean är 32 areaenheter.', 'Derivera A(x) och lös A′(x) = 0. Kontrollera att det är ett maximum.', 32,
      formaga=('procedur', 'modellering'))

    f = lambda x: math.exp(x) - 2 * x  # noqa: E731
    r = [round(f(2), 2), round(f(LN2), 2)]
    assert r == [3.39, 0.61] and f(0) == 1
    K(FI, 3, p(r'Bestäm det största och det minsta värdet av \(f(x)=e^x-2x\) när \(0\le x\le2\).'),
      [li(r'Derivera: \(D(e^x)=e^x\)', mt("f'(x)=e^x-2")),
       li(r"Lös \(f'(x)=0\)", al('e^x=2', r'x=\ln2\approx0{,}69')),
       li(r'Jämför \(f(0)\), \(f(\ln2)\) och \(f(2)\)', al('f(0)=1-0=1', r'f(\ln2)=2-2\ln2\approx0{,}61', r'f(2)=e^2-4\approx3{,}39'))],
      r'Största värdet är \(e^2-4\approx3{,}39\) och minsta värdet är \(2-2\ln2\approx0{,}61\).',
      'Lös e^x = 2 med naturliga logaritmen. Jämför sedan tre funktionsvärden.', r, ordnad=SM, mr=True, tol=0.005,
      kg='Svara med två decimaler.')

    r22 = r'\(4\)'
    K(FI, 3, p(r"Funktionen \(f\) är deriverbar i intervallet \(-1\le x\le3\), och \(f\,'(x)\lt0\) för alla \(x\) i intervallet. "
               r'Det är känt att \(f(-1)=4\) och \(f(3)=-2\).') + p('Vilket är funktionens största värde i intervallet?'),
      [li(r"\(f\,'(x)\lt0\) i hela intervallet: \(f\) är avtagande", p('Funktionen blir mindre hela tiden när x ökar.')),
       li(r'Största värdet i vänstra ändpunkten: \(f(-1)=4\)', p(r'Det minsta värdet är \(f(3)=-2\).'))],
      'Det största värdet är 4.', 'Vad säger tecknet på derivatan om hur funktionen ändras i intervallet?', r22, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(-2\)', 'Funktionen är avtagande, så det värdet är det minsta. Det största finns i den vänstra ändpunkten.'),
           ('Det går inte att avgöra.', 'Derivatan är negativ i hela intervallet. Det räcker för att veta att funktionen avtar hela tiden.'),
           (r22, None),
           (r'\(1\)', r'1 är medelvärdet av \(f(-1)\) och \(f(3)\). Det säger inget om funktionens största värde.')])

    f = lambda x: -x ** 3 + 3 * x * x + 9 * x  # noqa: E731
    assert (f(-2), f(-1), f(3), f(4)) == (2, -5, 27, 20)
    K(FV, 3, p(r'Bestäm värdemängden till \(f(x)=-x^3+3x^2+9x\) när \(-2\le x\le4\).'),
      [li(DER, mt("f'(x)=-3x^2+6x+9")),
       li(r"Dela med \(-3\) och lös \(x^2-2x-3=0\) med pq-formeln", al(r'x=1\pm\sqrt{1+3}=1\pm2', r'x=-1\quad\text{eller}\quad x=3')),
       li(r'Jämför \(f(x)\) i nollställena och i ändpunkterna', al(r'f(-2)=8+12-18=2', r'f(-1)=1+3-9=-5', r'f(3)=-27+27+27=27', r'f(4)=-64+48+36=20')),
       li('Värdemängden går från det minsta till det största värdet', mt(r'-5\le y\le27'))],
      r'Värdemängden är \(-5\le y\le27\).', 'Bestäm funktionens minsta och största värde i intervallet. Pröva både nollställen och ändpunkter.',
      [-5, 27], ordnad=MS, formaga=('procedur', 'begrepp'))

    T = lambda t: 0.1 * t ** 3 - 1.8 * t * t + 8.1 * t + 12  # noqa: E731
    assert [round(T(t), 9) for t in (0, 3, 9, 12)] == [12, 22.8, 12, 22.8]
    K(FI, 3, p(r'Temperaturen i ett växthus är \(T(t)=0{,}1t^3-1{,}8t^2+8{,}1t+12\) °C, där \(t\) är tiden i timmar efter klockan 06.00 '
               r'och \(0\le t\le12\).') + p('Vilken är den högsta och den lägsta temperaturen?'),
      [li(r"Derivera: \(T\,'(t)=0{,}3t^2-3{,}6t+8{,}1\)", p(r"Dela med \(0{,}3\): \(t^2-12t+27=0\).")),
       li(r'Lös \(t^2-12t+27=0\) med pq-formeln', al(r't=6\pm\sqrt{36-27}=6\pm3', r't=3\quad\text{eller}\quad t=9')),
       li(r'Jämför \(T(t)\) i nollställena och i ändpunkterna', al(r'T(0)=12', r'T(3)=2{,}7-16{,}2+24{,}3+12=22{,}8',
                                                                 r'T(9)=72{,}9-145{,}8+72{,}9+12=12', r'T(12)=172{,}8-259{,}2+97{,}2+12=22{,}8'),
          p('Högsta temperaturen nås två gånger, klockan 09.00 och 18.00. Lägsta temperaturen är 12 °C.'))],
      r'Högsta temperaturen är \(22{,}8\) °C och lägsta temperaturen är 12 °C.', 'Lös T′(t) = 0. Jämför temperaturen där med ändpunkterna.',
      [22.8, 12], ordnad=['högsta temperatur', 'lägsta temperatur'], enhet='°C', mr=True, formaga=('procedur', 'modellering'))

    b = 14
    assert 50 - b * b / 4 == 1
    K(FV, 3, p(r'Funktionen \(f(x)=x^2+bx+50\), där \(b\gt0\), har det minsta värdet 1.') + p(r'Vilket värde har \(b\)?'),
      [li(r"Lös \(f'(x)=0\): \(f'(x)=2x+b\)", mt(r'x=-\frac{b}{2}')),
       li(r'Minsta värdet är \(f\!\left(-\frac{b}{2}\right)\)', mt(r'f\!\left(-\frac{b}{2}\right)=\frac{b^2}{4}-\frac{b^2}{2}+50=50-\frac{b^2}{4}')),
       li(r'Sätt minsta värdet lika med 1', al(r'50-\frac{b^2}{4}=1', r'b^2=196', r'b=14\quad(b\gt0)'))],
      r'\(b=14\)', 'Var har funktionen sitt minsta värde, uttryckt med b? Sätt funktionsvärdet där lika med 1.', 14,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    f = lambda x: x ** 3 - 8 * x * x  # noqa: E731
    assert f(8) == 0 and f(16 / 3) < 0 and f(8.1) > 0
    K(FI, 4, p(r'Funktionen \(f(x)=x^3-8x^2\) undersöks i intervallet \(0\le x\le b\), där \(b\gt0\).')
      + p(r'Vilket är det största värdet på \(b\) som gör att funktionens största värde i intervallet är 0?'),
      [li(DER, al(r"f'(x)=3x^2-16x=x(3x-16)", r'x=0\quad\text{eller}\quad x=\frac{16}{3}')),
       li(r'\(f(0)=0\), sedan avtar \(f\) till minimipunkten \(x=\frac{16}{3}\) och växer därefter', p('Funktionen är negativ en bit efter x = 0.')),
       li(r'När blir \(f(x)=0\) igen? Lös \(x^2(x-8)=0\)', mt(r'x=0\quad\text{eller}\quad x=8')),
       li(r'För \(b\le8\) är \(f(x)\le0\) i intervallet', p(r'För \(b\gt8\) är \(f(b)\gt0\), och då blir största värdet större än 0.'))],
      r'\(b=8\)', 'Funktionen börjar i 0 och sjunker. När kommer den tillbaka till 0?', 8, formaga=('problemlösning', 'begrepp'))

    f = lambda x: x ** 3 - 12 * x  # noqa: E731
    assert min((f(x / 100), x / 100) for x in range(0, 301))[1] == 2
    K(FI, 4, p(r'Funktionen \(f(x)=x^3+kx\) har sitt minsta värde i intervallet \(0\le x\le3\) där \(x=2\).') + p(r'Bestäm konstanten \(k\).'),
      [li(r"Minsta värdet inne i intervallet: \(f'(2)=0\)", p('x = 2 är ingen ändpunkt, så derivatan måste vara noll där.')),
       li(r"Derivera och sätt in: \(f'(x)=3x^2+k\)", al(r"f'(2)=12+k=0", 'k=-12')),
       li(r'Kontroll med \(f(x)=x^3-12x\)', al('f(0)=0', 'f(2)=8-24=-16', 'f(3)=27-36=-9'), p(r'\(f(2)\) är det minsta värdet.'))],
      r'\(k=-12\)', 'Vad gäller för derivatan i en minimipunkt som inte ligger i en ändpunkt?', -12, formaga=('problemlösning', 'begrepp'))

    g = lambda t: 25 * t * t - 200 * t + 625  # noqa: E731
    assert g(4) == 225 and g(0) == 625 and (25 - 4 * 4) ** 2 + (3 * 4) ** 2 == 225
    K(FV, 4, p(r'Klockan 12.00 är båt A 25 km öster om båt B. Båt A kör västerut med 4 km/h och båt B kör norrut med 3 km/h.')
      + batfig() + p('Hur nära varandra kommer båtarna som minst?'),
      [li(r'Pythagoras sats efter \(t\) timmar: \(d(t)^2=(25-4t)^2+(3t)^2\)', al(r'd(t)^2=625-200t+16t^2+9t^2', r'd(t)^2=25t^2-200t+625')),
       li(r'Avståndet är minst när \(g(t)=d(t)^2\) är minst', p('Ett positivt tal och dess kvadrat är minst samtidigt.')),
       li(r"Derivera: \(g'(t)=50t-200\)", al(r"g'(t)=0", 't=4')),
       li(r'Sätt in \(t=4\)', al(r'd(4)^2=25\cdot16-200\cdot4+625=225', r'd(4)=\sqrt{225}=15'))],
      'Som minst är båtarna 15 km från varandra.', 'Teckna kvadraten på avståndet efter t timmar med Pythagoras sats. Den är enklare att derivera.',
      15, enhet='km', formaga=('modellering', 'problemlösning'))

    c = -11
    f = lambda x: x ** 3 - 3 * x * x + c  # noqa: E731
    assert max(f(x) for x in (-1, 0, 2, 4)) == 5 == f(4)
    K(FI, 4, p(r'För funktionen \(f(x)=x^3-3x^2+c\) är det största värdet i intervallet \(-1\le x\le4\) lika med 5.') + p(r'Bestäm \(c\).'),
      [li(DER, al(r"f'(x)=3x^2-6x=3x(x-2)", r'x=0\quad\text{eller}\quad x=2')),
       li(r'Jämför \(f(x)\) i nollställena och i ändpunkterna', al('f(-1)=-1-3+c=c-4', 'f(0)=c', 'f(2)=8-12+c=c-4', 'f(4)=64-48+c=c+16')),
       li(r'Största värdet är \(f(4)=c+16\)', al('c+16=5', 'c=-11'))],
      r'\(c=-11\)', 'Räkna ut funktionsvärdena med c kvar. Vilket av dem är störst?', -11, formaga=('problemlösning', 'procedur'))

    f = lambda x: math.exp(2 * x) - 4 * math.exp(x)  # noqa: E731
    assert abs(f(LN2) + 4) < 1e-12 and f(0) == -3 and -4 < f(1) < -3
    K(FI, 4, p(r'Bestäm det största och det minsta värdet av \(f(x)=e^{2x}-4e^x\) när \(0\le x\le1\).'),
      [li(r'Derivera: \(D(e^{kx})=ke^{kx}\)', mt(r"f'(x)=2e^{2x}-4e^x")),
       li(r"Bryt ut \(2e^x\) och lös \(f'(x)=0\)", al(r'2e^x(e^x-2)=0', r'e^x=2', r'x=\ln2\approx0{,}69'), p(r'\(e^x\) är aldrig 0.')),
       li(r'Jämför \(f(0)\), \(f(\ln2)\) och \(f(1)\)', al(r'f(0)=1-4=-3', r'f(\ln2)=\left(e^{\ln2}\right)^2-4e^{\ln2}=4-8=-4', r'f(1)=e^2-4e\approx-3{,}48'))],
      r'Största värdet är \(-3\) och minsta värdet är \(-4\).', 'Bryt ut en gemensam faktor ur derivatan. Använd att e^(2x) = (e^x)².',
      [-3, -4], ordnad=SM, mr=True, formaga=('procedur', 'problemlösning'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FI, FV} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, KAP, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:34], q.get('tolerans'),
              q['miniräknare'])
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
