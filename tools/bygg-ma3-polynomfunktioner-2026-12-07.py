"""Påfyllnad Ma3c polynomfunktioner (7 december 2026), omgång 1 i den löpande Ma3c-påfyllnaden.

Området hade bara 12 kort på nivå 1–2. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5,
nivå 4: 4). Uppgiftstyperna och språket följer NP Ma3c och lärarens prov (”Figuren visar grafen till
tredjegradspolynomet f. Bestäm f(x) algebraiskt.”, basketbollen, lådan och rastgårdarna): grafer, tabell, flerval,
tillämpningar och funktionsuttryck. Bara kapitel 1-metoder: nollställen, symmetrilinje och pq-formeln, ingen derivata.

  Andragradsfunktioner och extremvärden 16    Bestämma polynomfunktion från villkor 16

Alla svar räknas om här. Logg: agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md.

  python tools/bygg-ma3-polynomfunktioner-2026-12-07.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA, ROD, GRA, INK, tt, linje  # noqa: E402

TILLAGD = 'ma3 polynomfunktioner 2026-12-07'
OMR = 'polynomfunktioner'
K3 = ['1b', '1c']
FA, FB = 'Andragradsfunktioner och extremvärden', 'Bestämma polynomfunktion från villkor'
PQ = r'pq-formeln: \(x=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\)'


def graf(x0, x1, y0, y1, f, xt, yt, label, a=None, b=None, W=360, H_=280, pkt=(), linjer=()):
    """Graf där axelsiffrorna ritas ovanpå kurvan (vit kant), så att de alltid går att läsa."""
    P = Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xt, yt=yt, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2, dash)
    P.kurva(f, a, b)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xt:
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yt:
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, e, dx, dy, *anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc[0] if anc else 'start')
    return P.svg(label)


def hage(n, label):
    """Hage mot en vägg med n delar (n = 1 eller 2). Sidorna vinkelrätt mot väggen heter x."""
    W, Hh = 340, 190
    x0, x1, yv, yb = 50, 290, 40, 140
    s = [f'<rect x="{x0 - 20}" y="{yv - 18}" width="{x1 - x0 + 40}" height="18" fill="#c9d3da" stroke="{INK}" stroke-width="1.5"/>',
         tt((x0 + x1) / 2, yv - 4, 'vägg', 13)]
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    for x in xs:
        s.append(linje(x, yv, x, yb, BLA, 3))
    s.append(linje(x0, yb, x1, yb, BLA, 3))
    for i, x in enumerate(xs):
        s.append(tt(x + (12 if i < n else -12), (yv + yb) / 2 + 5, 'x', 15, 'start' if i < n else 'end', italic=True))
    s.append(tt((x0 + x1) / 2, yb + 24, 'staket' if n == 1 else 'stängsel', 13, fill=GRA))
    return H.svg(W, Hh, ''.join(s), label)


def ordnad(q, varden, etik):
    n = len(varden)
    q.update(svarstyp='flera_delar', rättSvar=list(varden), tolerans=[1e-9] * n, svarFormat=['numeriskt'] * n,
             svarsstruktur='ordnad', svarEtiketter=list(etik), självrättning=[True] * n, antalSvar=n)
    return q


def uttryck(q, svar, kg=None):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck')
    if kg:
        q['kgInstruktion'] = kg
    return q


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva=kw.get('niva4', 'C'), poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    f1 = lambda x: -(x - 2) ** 2 + 5
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(0, 4.6, -1, 6, f1, range(0, 5), range(-1, 7), 'Parabel som öppnar sig nedåt med högsta punkten i (2, 5)', 0, 4.4)
      + p('Vilket är funktionens största värde?'),
      [li('Största värdet är y-koordinaten för grafens högsta punkt', p(r'Grafens högsta punkt, maximipunkten, är \((2,\ 5)\).')),
       li(r'Funktionens största värde är \(f(2)=5\)', p('Inget annat x ger ett större funktionsvärde.'))],
      'Största värdet är 5.', 'Leta upp grafens högsta punkt. Vilken y-koordinat har den?', 5, formaga=('begrepp',))
    assert max(f1(x / 100) for x in range(0, 460)) == 5

    f2 = lambda x: (x - 1) * (x - 5)
    K(FA, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + graf(0, 6.4, -5, 4, f2, range(0, 7), range(-4, 4), 'Parabel som skär x-axeln i x = 1 och x = 5', 0.4, 5.6)
      + p('Bestäm symmetrilinjens ekvation.'),
      [li('Grafen skär x-axeln i två punkter', p(r'Nollställena är \(x=1\) och \(x=5\).')),
       li(r'Symmetrilinjen går mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{1+5}{2}=3')),
       li('Kontroll i figuren', p(r'Den lägsta punkten \((3,\ -4)\) ligger på linjen \(x=3\).'))],
      r'\(x=3\)', 'En parabel är symmetrisk. Var ligger mitten mellan de två skärningspunkterna med x-axeln?', 3,
      formaga=('begrepp',))
    assert f2(3) == -4

    K(FB, 1, p(r'För funktionen \(f\) gäller att \(f(x)=(x-4)(x+2)\).') + p('Bestäm funktionens nollställen.'),
      [li(r'Nollproduktmetoden: \(a\cdot b=0\) när \(a=0\) eller \(b=0\)', p(r'Sätt varje faktor lika med noll.')),
       li('Lös de två ekvationerna', al(r'x-4=0\quad\Rightarrow\quad x=4', r'x+2=0\quad\Rightarrow\quad x=-2'))],
      r'Nollställena är \(x=-2\) och \(x=4\).', 'En produkt är noll när någon av faktorerna är noll.', [-2, 4],
      mangd='x')

    K(FA, 1, p(r'En basketboll kastas mot korgen. En modell för bollens höjd \(h\) meter över marken efter \(t\) sekunder är')
      + mt(r'h(t)=2+8t-5t^2') + p('Från vilken höjd kastas bollen?'),
      [li(r'Bollen kastas när \(t=0\)', mt(r'h(0)=2+8\cdot0-5\cdot0^2=2')),
       li('Tolka värdet', p('Bollen lämnar handen 2 m över marken.'))],
      'Bollen kastas från höjden 2 m.', 'Vilket värde har t i samma ögonblick som bollen kastas?', 2, enhet='m',
      formaga=('modellering',))

    g6 = r'\(g(x)=-x^2+4x\)'
    K(FA, 1, p('Vilken av funktionerna nedan har en maximipunkt?'),
      [li(r'Tecknet på \(a\) i \(f(x)=ax^2+bx+c\) avgör formen', p('Är koefficienten framför x² negativ öppnar sig parabeln nedåt och har en maximipunkt. Är den positiv har parabeln en minimipunkt.')),
       li(r'Bara \(g\) har negativ koefficient framför \(x^2\)', p(r'Grafen till \(g(x)=-x^2+4x\) öppnar sig nedåt.'))],
      g6, 'Titta på tecknet framför x²-termen i varje funktion.', g6, formaga=('begrepp',),
      alt=[(r'\(f(x)=2x^2-3x\)', 'Koefficienten framför x² är 2, så grafen har en minimipunkt.'),
           (g6, None),
           (r'\(h(x)=x^2-9\)', 'Parabeln öppnar sig uppåt och har en minimipunkt i (0, −9).'),
           (r'\(k(x)=5+x^2\)', 'Termen x² står sist men har ändå koefficienten +1. Grafen har en minimipunkt i (0, 5).')])

    f7 = lambda x: 0.25 * x * (x + 2) * (x - 3)
    K(FB, 1, p(r'Figuren visar grafen till tredjegradsfunktionen \(f\).')
      + graf(-3, 4.4, -3, 3.6, f7, range(-3, 5), range(-3, 4), 'Tredjegradskurva som skär x-axeln i x = −2, x = 0 och x = 3', -2.8, 3.9)
      + p('Ange funktionens nollställen.'),
      [li(r'Nollställena är lösningarna till \(f(x)=0\)', p('Det är x-koordinaterna för punkterna där grafen skär x-axeln.')),
       li('Läs av i figuren', p(r'Grafen skär x-axeln där \(x=-2\), \(x=0\) och \(x=3\).'))],
      r'Nollställena är \(x=-2\), \(x=0\) och \(x=3\).', 'Var skär grafen x-axeln?', [-2, 0, 3], mangd='x',
      formaga=('begrepp',))
    assert f7(-2) == f7(0) == f7(3) == 0

    K(FB, 1, p(r'Grafen till \(f(x)=x^2+bx+3\) går genom punkten \((2,\ 3)\).') + p(r'Bestäm \(b\).'),
      [li(r'Punkten ligger på grafen, så \(f(2)=3\)', mt(r'2^2+b\cdot2+3=3')),
       li(r'Lös ut \(b\)', al(r'4+2b+3=3', r'2b=-4', r'b=-2'))],
      r'\(b=-2\)', 'Sätt in x = 2 och y = 3 i funktionsuttrycket.', -2)
    assert 4 + 2 * -2 + 3 == 3

    q = K(FB, 1, p(r'I vilken punkt skär grafen till \(f(x)=x^3-2x^2+5x-4\) \(y\)-axeln?'),
          [li(r'På \(y\)-axeln är \(x=0\)', mt(r'f(0)=0^3-2\cdot0^2+5\cdot0-4=-4')),
           li('Skärningspunkten', p(r'Grafen skär \(y\)-axeln i \((0,\ -4)\). Det är polynomets konstantterm.'))],
          r'\((0,\ -4)\)', 'Vilket x-värde har alla punkter på y-axeln?', 0, formaga=('begrepp',))
    ordnad(q, [0, -4], ['x', 'y'])

    q10 = 'Grafen går uppåt till vänster och nedåt till höger.'
    K(FB, 1, p(r'För funktionen \(f\) gäller att \(f(x)=-2x^3+x+1\).') + p('Vilket påstående om grafen är sant?'),
      [li(r'När \(x\) ligger långt från 0 bestämmer termen \(-2x^3\) tecknet', p('De andra termerna blir små i jämförelse.')),
       li(r'Tecknet på \(-2x^3\)', p(r'För stora positiva \(x\) är \(-2x^3\) negativ, så grafen går nedåt till höger. För stora negativa \(x\) är \(-2x^3\) positiv, så grafen går uppåt till vänster.'))],
      q10, 'Vad händer med −2x³ när x är ett stort positivt tal? Ett stort negativt tal?', q10, formaga=('begrepp',),
      alt=[('Grafen går nedåt till vänster och uppåt till höger.', 'Så ser grafen ut när koefficienten framför x³ är positiv. Här är den −2.'),
           ('Grafen går nedåt åt båda hållen.', 'Så kan en andragradsfunktion se ut. En tredjegradsgraf går åt olika håll till vänster och till höger.'),
           (q10, None),
           ('Grafen har en maximipunkt men ingen minimipunkt.', 'En tredjegradsfunktion har antingen två extrempunkter eller ingen. Den kan inte ha bara en.')])

    tab = O.tabell([r'\(x\)', '0', '1', '2', '3', '4', '5'], [[r'\(f(x)\)', '7', '2', '−1', '−2', '−1', '2']])
    K(FA, 1, p(r'Tabellen visar några värden för andragradsfunktionen \(f\).') + tab + p('Vilket är funktionens minsta värde? Motivera ditt svar.'),
      [li(r'Lika funktionsvärden ligger symmetriskt kring symmetrilinjen', p(r'\(f(2)=f(4)=-1\) och \(f(1)=f(5)=2\), så symmetrilinjen är \(x=3\).')),
       li(r'Minsta värdet ligger på symmetrilinjen: \(f(3)\)', p(r'\(f(3)=-2\) är mindre än alla andra värden i tabellen.'))],
      'Minsta värdet är −2.', 'Vilka x-värden ger samma funktionsvärde? Var ligger mitten?', -2, formaga=('begrepp',))
    assert [(x - 3) ** 2 - 2 for x in range(6)] == [7, 2, -1, -2, -1, 2]

    ja = r'Ja, eftersom \(p(1)=0\).'
    K(FB, 1, p(r'Undersök om \(x=1\) är ett nollställe till \(p(x)=x^3-2x^2-x+2\).'),
      [li(r'\(x=1\) är ett nollställe om \(p(1)=0\)', mt(r'p(1)=1^3-2\cdot1^2-1+2=1-2-1+2=0')),
       li('Slutsats', p(r'Eftersom \(p(1)=0\) är \(x=1\) ett nollställe.'))],
      ja, 'Sätt in x = 1 i polynomet. Vad måste du få för att det ska vara ett nollställe?', ja, formaga=('begrepp', 'procedur'),
      alt=[(r'Nej, eftersom \(p(1)=2\).', 'Räkna igen: 1 − 2 − 1 + 2 = 0.'),
           (ja, None),
           ('Nej, ett tredjegradspolynom har bara negativa nollställen.', 'Nollställen kan vara både positiva och negativa. Pröva genom att sätta in x = 1.'),
           ('Det går inte att avgöra utan en graf.', 'Du kan avgöra det genom att räkna ut p(1).')])
    assert 1 - 2 - 1 + 2 == 0

    K(FA, 1, p(r'Ett företag säljer \(x\) tusen exemplar av en produkt. Vinsten är då \(V(x)=-2x^2+40x-50\) tusen kronor.')
      + p(r'Beräkna \(V(5)\) och förklara vad värdet betyder i det här sammanhanget.'),
      [li(r'Sätt in \(x=5\) i \(V(x)=-2x^2+40x-50\)', mt(r'V(5)=-2\cdot25+40\cdot5-50=-50+200-50=100')),
       li('Tolka', p('När företaget säljer 5 000 exemplar blir vinsten 100 000 kr.'))],
      r'\(V(5)=100\), vinsten är 100 000 kr när företaget säljer 5 000 exemplar.',
      'Sätt in x = 5. Tänk på att både x och V(x) räknas i tusental.', 100, formaga=('modellering',))

    # ================================================================== nivå 2
    K(FA, 2, p(r'När Sara stöter kula följer kulan banan')
      + mt(r'y=-0{,}05x^2+0{,}6x+2') + p(r'där \(y\) är höjden över marken i meter och \(x\) är avståndet i meter längs marken från utkastet.')
      + p('Hur högt över marken är kulan som högst?'),
      [li(r'Kulan är på höjden 2 m när \(-0{,}05x^2+0{,}6x=0\)', al(r'x(-0{,}05x+0{,}6)=0', r'x=0\quad\text{eller}\quad x=12')),
       li(r'Högsta punkten ligger mitt emellan: \(x=\frac{0+12}{2}=6\)', mt(r'y(6)=-0{,}05\cdot36+0{,}6\cdot6+2=-1{,}8+3{,}6+2=3{,}8'))],
      'Kulan är som högst 3,8 m över marken.', 'Bryt ut x ur −0,05x² + 0,6x. Var är kulan på samma höjd som vid utkastet?',
      3.8, enhet='m', formaga=('modellering', 'procedur'))
    assert abs(-0.05 * 36 + 3.6 + 2 - 3.8) < 1e-12

    f15 = lambda x: -(x + 1) * (x - 5)
    q = K(FB, 2, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
          + graf(-2, 6, -3, 10, f15, range(-2, 7), range(-2, 11, 2), 'Parabel som skär x-axeln i x = −1 och x = 5 och y-axeln i (0, 5)',
                 -1.6, 5.6, H_=320, pkt=[(0, 5, '(0, 5)', 8, 18)])
          + p(r'Bestäm \(f(x)\).'),
          [li('Nollställena ger faktorerna', p(r'Grafen skär x-axeln där \(x=-1\) och \(x=5\), så') + mt(r'f(x)=k(x+1)(x-5)')),
           li(r'Grafen går genom \((0,\ 5)\), så \(f(0)=5\)', al(r'k(0+1)(0-5)=5', r'-5k=5', r'k=-1')),
           li('Funktionen och en kontroll', mt(r'f(x)=-(x+1)(x-5)') + p(r'Toppen ligger på \(x=2\): \(f(2)=-3\cdot(-3)=9\), som i figuren.'))],
          r'\(f(x)=-(x+1)(x-5)\)', 'Börja med f(x) = k(x + 1)(x − 5). Vilken punkt i figuren bestämmer k?', None,
          formaga=('begrepp', 'procedur'))
    uttryck(q, '-(x+1)(x-5)', 'Du kan svara i faktorform eller utan parenteser.')
    assert f15(0) == 5 and f15(2) == 9

    K(FA, 2, p('Linnea ska bygga en rektangulär hage längs en husvägg. Hon har 40 m staket till de tre andra sidorna.')
      + hage(1, 'Rektangulär hage mot en vägg. De två sidorna vinkelrätt mot väggen är x meter.')
      + p(r'Om sidorna vinkelrätt mot väggen är \(x\) m blir hagens area \(A(x)=x(40-2x)\) m².')
      + p('Bestäm den största area hagen kan få.'),
      [li(r'Nollställena: \(A(x)=0\) när \(x=0\) eller \(x=20\)', p('Det ger två ”hagar” utan area.')),
       li(r'Största arean finns på symmetrilinjen \(x=\frac{0+20}{2}=10\)', mt(r'A(10)=10\cdot(40-20)=200'))],
      'Den största arean är 200 m².', 'Var är arean noll? Den största arean ligger mitt emellan.', 200, enhet='m²',
      formaga=('modellering', 'problemlösning'))

    q = K(FB, 2, p(r'Bestäm \(a\) och \(b\) så att funktionen \(f(x)=x^2+ax+b\) får nollställena \(x=-3\) och \(x=4\).'),
          [li('Skriv funktionen i faktorform', mt(r'f(x)=(x+3)(x-4)')),
           li('Multiplicera ut parenteserna', mt(r'(x+3)(x-4)=x^2-4x+3x-12=x^2-x-12')),
           li(r'Jämför med \(x^2+ax+b\)', p(r'Koefficienterna ger \(a=-1\) och \(b=-12\).'))],
          r'\(a=-1\) och \(b=-12\)', 'Skriv f(x) med en faktor för varje nollställe och multiplicera ut.', 0)
    ordnad(q, [-1, -12], ['a', 'b'])

    K(FA, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-8x+c\). Funktionens minsta värde är 3.') + p(r'Bestäm \(c\).'),
      [li(r'Symmetrilinjen: \(x^2-8x=x(x-8)\) är noll för \(x=0\) och \(x=8\)', p(r'Grafen till \(f\) har samma symmetrilinje, mitt emellan: \(x=4\).')),
       li(r'Minsta värdet är \(f(4)\)', al(r'16-32+c=3', r'c=19')),
       li('Kontroll', mt(r'f(4)=16-32+19=3'))],
      r'\(c=19\)', 'Konstanten c flyttar bara grafen uppåt eller nedåt. Var ligger symmetrilinjen?', 19,
      formaga=('procedur', 'problemlösning'))

    f19 = lambda x: (x - 1) ** 2 * (x + 2)
    fig19 = lambda los: graf(-3, 3, -3, 6, f19, range(-3, 4), range(-3, 7), 'Tredjegradskurva med en topp i (−1, 4) och en dal i (1, 0)'
                             + (' och linjen y = 2' if los else ''), -2.6, 2.3,
                             linjer=[(-3, 2, 3, 2, ROD, '7 5')] if los else ())
    K(FB, 2, p(r'Figuren visar grafen till funktionen \(f\).') + fig19(False)
      + p(r'Hur många lösningar har ekvationen \(f(x)=2\)?'),
      [li(r'Lösningarna är x-koordinaterna där grafen skär linjen \(y=2\)', fig19(True)),
       li('Räkna skärningspunkterna', p(r'Linjen skär grafen till vänster om toppen \((-1,\ 4)\), mellan toppen och dalen \((1,\ 0)\) och till höger om dalen.'))],
      'Ekvationen har tre lösningar.', 'Rita linjen y = 2 i figuren. Hur många gånger skär den grafen?', 3,
      formaga=('begrepp',))
    assert f19(-1) == 4 and f19(1) == 0

    K(FA, 2, p(r'För andragradsfunktionen \(f\) gäller att \(f(1)=10\) och \(f(7)=10\).') + p('Ange symmetrilinjens ekvation.'),
      [li('Punkter med samma funktionsvärde ligger lika långt från symmetrilinjen', p(r'Punkterna \((1,\ 10)\) och \((7,\ 10)\) är spegelbilder av varandra.')),
       li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{1+7}{2}\)', mt(r'x=4'))],
      r'\(x=4\)', 'Grafen är symmetrisk. Var ligger mitten mellan två punkter på samma höjd?', 4, formaga=('begrepp',))

    K(FB, 2, p(r'Polynomet \(p(x)=x^3-7x+6\) har nollställena \(x=1\) och \(x=2\).') + p('Bestäm det tredje nollstället.'),
      [li(r'Faktorform med det okända nollstället \(r\)', mt(r'p(x)=(x-1)(x-2)(x-r)')),
       li(r'Konstanttermen: \((-1)\cdot(-2)\cdot(-r)=-2r\) ska vara 6', al(r'-2r=6', r'r=-3')),
       li('Kontroll', mt(r'p(-3)=-27+21+6=0'))],
      r'Det tredje nollstället är \(x=-3\).', 'Skriv p(x) i faktorform med en okänd faktor (x − r). Vad blir konstanttermen?',
      -3, formaga=('problemlösning', 'procedur'))
    assert -27 + 21 + 6 == 0

    K(FA, 2, p(r'En klubb säljer lotter. Om priset är \(x\) kronor per lott blir vinsten \(V(x)=-x^2+60x-500\) kronor.')
      + p('Vilket pris ger störst vinst?'),
      [li(r'Nollställena: \(V(x)=0\) ger \(x^2-60x+500=0\)', p(PQ.replace('pq-formeln: ', 'Med pq-formeln: ')) + mt(r'x=30\pm\sqrt{900-500}=30\pm20')),
       li(r'Nollställena är \(x=10\) och \(x=50\)', p(r'Störst vinst ger priset mitt emellan, på symmetrilinjen \(x=\frac{10+50}{2}=30\).'))],
      'Priset 30 kr ger störst vinst.', 'Var är vinsten noll? Den största vinsten ligger mitt emellan.', 30, enhet='kr',
      formaga=('modellering', 'procedur'))

    f23 = lambda x: (x + 1) * (x - 1) * (x - 3)
    r23 = r'\(f(x)=(x+1)(x-1)(x-3)\)'
    K(FB, 2, p(r'Figuren visar grafen till tredjegradsfunktionen \(f\).')
      + graf(-2, 4, -4, 5, f23, range(-2, 5), range(-4, 6), 'Tredjegradskurva som skär x-axeln i x = −1, 1 och 3 och y-axeln i (0, 3)', -1.6, 3.7)
      + p('Vilket funktionsuttryck hör till grafen?'),
      [li(r'Nollställena \(-1\), \(1\) och \(3\) ger faktorerna', mt(r'f(x)=k(x+1)(x-1)(x-3)')),
       li(r'Grafen skär \(y\)-axeln i \((0,\ 3)\)', al(r'f(0)=k\cdot1\cdot(-1)\cdot(-3)=3k', r'3k=3\quad\Rightarrow\quad k=1'))],
      r23, 'Läs av nollställena och var grafen skär y-axeln. Pröva varje alternativ.', r23, formaga=('begrepp',),
      alt=[(r'\(f(x)=(x-1)(x+1)(x+3)\)', 'Faktorn (x + 3) ger nollstället x = −3, men grafen skär x-axeln i x = 3.'),
           (r'\(f(x)=-(x+1)(x-1)(x-3)\)', 'Då blir f(0) = −3 och grafen går nedåt till höger. Figuren visar f(0) = 3.'),
           (r'\(f(x)=2(x+1)(x-1)(x-3)\)', 'Nollställena stämmer, men f(0) blir 6. Grafen skär y-axeln i (0, 3).'),
           (r23, None)])
    assert f23(0) == 3

    K(FA, 2, p(r'Grafen till \(f(x)=-x^2+6x-5\) och linjen \(y=3\) skär varandra i två punkter.')
      + p('Beräkna skärningspunkternas x-koordinater.'),
      [li(r'Sätt \(f(x)=3\) och skriv på normalform', al(r'-x^2+6x-5=3', r'x^2-6x+8=0')),
       li(PQ, mt(r'x=3\pm\sqrt{9-8}=3\pm1')),
       li('Kontroll', mt(r'f(2)=-4+12-5=3,\quad f(4)=-16+24-5=3'))],
      r'\(x=2\) och \(x=4\)', 'I skärningspunkterna har grafen och linjen samma y-värde.', [2, 4], mangd='x')

    # ================================================================== nivå 3
    f25 = lambda x: 0.5 * (x + 2) * (x - 1) * (x - 4)
    q = K(FB, 3, p(r'Figuren visar grafen till tredjegradspolynomet \(f\).')
          + graf(-3, 5, -6, 7, f25, range(-3, 6), range(-6, 8, 2), 'Tredjegradskurva som skär x-axeln i x = −2, 1 och 4 och går genom (0, 4)',
                 -2.6, 4.9, H_=320, pkt=[(0, 4, '(0, 4)', 8, -10)])
          + p(r'Bestäm \(f(x)\) algebraiskt.'),
          [li('Nollställena ger faktorerna', p(r'Grafen skär x-axeln där \(x=-2\), \(x=1\) och \(x=4\).') + mt(r'f(x)=k(x+2)(x-1)(x-4)')),
           li(r'Punkten \((0,\ 4)\) bestämmer \(k\)', al(r'k\cdot2\cdot(-1)\cdot(-4)=4', r'8k=4', r'k=0{,}5')),
           li('Sätt in k i faktorformen', mt(r'f(x)=0{,}5(x+2)(x-1)(x-4)'))],
          r'\(f(x)=0{,}5(x+2)(x-1)(x-4)\)', 'Skriv f(x) = k(x + 2)(x − 1)(x − 4). Använd punkten (0, 4) för att bestämma k.',
          None, formaga=('begrepp', 'procedur'))
    uttryck(q, '0.5(x+2)(x-1)(x-4)', 'Du kan svara i faktorform.')
    assert f25(0) == 4

    K(FA, 3, p('Maja ska bygga två lika stora rektangulära hagar bredvid varandra mot en ladugårdsvägg. Hon har 30 m stängsel. Se figur.')
      + hage(2, 'Två hagar bredvid varandra mot en vägg. De tre stängslen vinkelrätt mot väggen är x meter.')
      + p('Hur stor area kan de två hagarna få tillsammans som mest?'),
      [li('Teckna hagarnas area tillsammans', p('De tre stängslen vinkelrätt mot väggen är x m var. Resten, 30 − 3x m, blir sidan längs väggen.') + mt(r'A(x)=x(30-3x)')),
       li(r'Nollställena \(x=0\) och \(x=10\) ger symmetrilinjen \(x=\frac{0+10}{2}=5\)', p('Den största arean ligger på symmetrilinjen.')),
       li('Största arean', mt(r'A(5)=5\cdot(30-15)=75'))],
      'Hagarna kan tillsammans få arean 75 m² som mest.', 'Kalla stängslen vinkelrätt mot väggen x. Hur lång blir då sidan längs väggen?',
      75, enhet='m²', formaga=('modellering', 'problemlösning'))

    K(FB, 3, p(r'Bestäm \(k\) så att funktionen \(f(x)=x^2-4x+k\) har exakt ett nollställe.'),
      [li(r'Nollställena ges av \(x^2-4x+k=0\) och ' + PQ, mt(r'x=2\pm\sqrt{4-k}')),
       li('Exakt en lösning när rotuttrycket är noll', al(r'4-k=0', r'k=4')),
       li('Kontroll', p(r'\(f(x)=x^2-4x+4=(x-2)^2\) är noll bara för \(x=2\). Grafen tangerar x-axeln där.'))],
      r'\(k=4\)', 'Lös f(x) = 0 med pq-formeln. När finns det bara en lösning?', 4, formaga=('begrepp', 'problemlösning'))

    q = K(FA, 3, p(r'Andragradsfunktionen \(f\) har symmetrilinjen \(x=2\) och ett nollställe i \(x=-1\). Grafen skär \(y\)-axeln i \((0,\ 10)\).')
          + p(r'Bestäm \(f(x)\).'),
          [li('Det andra nollstället ligger lika långt från symmetrilinjen', p(r'\(-1\) ligger 3 steg till vänster om \(x=2\), så det andra nollstället är \(x=2+3=5\).')),
           li(r'Faktorform: \(f(x)=k(x+1)(x-5)\)', al(r'f(0)=k\cdot1\cdot(-5)=10', r'k=-2')),
           li('Sätt in k i faktorformen', mt(r'f(x)=-2(x+1)(x-5)'))],
          r'\(f(x)=-2(x+1)(x-5)\)', 'Var ligger det andra nollstället, om grafen är symmetrisk kring x = 2?', None,
          formaga=('problemlösning', 'begrepp'))
    uttryck(q, '-2(x+1)(x-5)', 'Du kan svara i faktorform eller utan parenteser.')

    K(FA, 3, p(r'En simhoppare hoppar från en trampolin. Hennes höjd över vattnet är \(h(t)=3+4t-5t^2\) meter, \(t\) sekunder efter avstampet.')
      + p('Under hur lång tid är hon högre än 3,6 m över vattnet?'),
      [li(r'Sätt \(h(t)=3{,}6\) och skriv på normalform', al(r'3+4t-5t^2=3{,}6', r'5t^2-4t+0{,}6=0', r't^2-0{,}8t+0{,}12=0')),
       li(PQ.replace('x=', 't='), mt(r't=0{,}4\pm\sqrt{0{,}16-0{,}12}=0{,}4\pm0{,}2') + p(r'Hon är på höjden 3,6 m när \(t=0{,}2\) och \(t=0{,}6\).')),
       li('Mellan tidpunkterna är hon högre än 3,6 m', mt(r'0{,}6-0{,}2=0{,}4'))],
      'Hon är högre än 3,6 m under 0,4 s.', 'När är hon exakt 3,6 m över vattnet? Hur lång tid går det mellan de tidpunkterna?',
      0.4, enhet='s', formaga=('modellering', 'problemlösning'))
    assert abs(3 + 4 * 0.2 - 5 * 0.04 - 3.6) < 1e-12 and abs(3 + 4 * 0.6 - 5 * 0.36 - 3.6) < 1e-12

    # ================================================================== nivå 4
    f30 = lambda x: 0.5 * (x + 1) ** 2 * (x - 3)
    q = K(FB, 4, p(r'Figuren visar grafen till tredjegradsfunktionen \(f\). Grafen tangerar x-axeln i en punkt.')
          + graf(-2, 4, -6, 4, f30, range(-2, 5), range(-6, 5, 2), 'Tredjegradskurva som tangerar x-axeln i x = −1, skär den i x = 3 och går genom (1, −4)',
                 -2, 3.75, pkt=[(1, -4, '(1, −4)', -8, 20, 'end')])
          + p(r'Bestäm \(f(x)\).'),
          [li(r'Tangering i \(x=-1\) ger en dubbelrot', p(r'Faktorn \((x+1)\) finns två gånger. Nollstället \(x=3\) ger faktorn \((x-3)\).') + mt(r'f(x)=k(x+1)^2(x-3)')),
           li(r'Punkten \((1,\ -4)\) bestämmer \(k\)', al(r'k\cdot2^2\cdot(-2)=-4', r'-8k=-4', r'k=0{,}5')),
           li('Sätt in k i faktorformen', mt(r'f(x)=0{,}5(x+1)^2(x-3)'))],
          r'\(f(x)=0{,}5(x+1)^2(x-3)\)', 'Där grafen bara nuddar x-axeln finns en dubbelrot. Hur många gånger ska faktorn då stå?',
          None, formaga=('begrepp', 'problemlösning'))
    uttryck(q, '0.5(x+1)^2(x-3)', 'Du kan svara i faktorform.')
    assert f30(1) == -4

    def fig31(los):
        P = Plot(0, 3.4, 0, 7, W=320, H=280).axlar(xt=range(0, 4), yt=range(0, 8), siffror=True)
        P.streck(0, 6, 3, 0, BLA, 2.6, None)
        x = 1.5 if los else 1.0
        P.ut.append(H.polygon([(P.X(0), P.Y(0)), (P.X(x), P.Y(0)), (P.X(x), P.Y(6 - 2 * x)), (P.X(0), P.Y(6 - 2 * x))],
                              fill='#b25c17', stroke=ORA, w=2, opacity=0.18))
        P.punkt(x, 6 - 2 * x, 'P', 8, -8).text(2.6, 3.2, 'y = 6 − 2x', BLA, 14)
        return P.svg('Rektangel med ett hörn i origo och motstående hörn P på linjen y = 6 − 2x')
    K(FA, 4, p(r'En rektangel har ett hörn i origo och två sidor längs axlarna. Det motstående hörnet \(P\) ligger på linjen \(y=6-2x\), där \(x>0\).')
      + fig31(False) + p('Bestäm rektangelns största möjliga area.'),
      [li('Teckna arean', p(r'Hörnet \(P\) har koordinaterna \((x,\ 6-2x)\), så sidorna är \(x\) och \(6-2x\).') + mt(r'A(x)=x(6-2x)')),
       li(r'Nollställena \(x=0\) och \(x=3\) ger symmetrilinjen \(x=1{,}5\)', mt(r'A(1{,}5)=1{,}5\cdot(6-3)=4{,}5') + fig31(True))],
      'Den största arean är 4,5 areaenheter.', 'Låt P = (x, 6 − 2x). Teckna arean och leta upp var den är noll.', 4.5,
      formaga=('problemlösning', 'modellering'))

    q = K(FB, 4, p(r'För tredjegradsfunktionen \(f\) gäller att \(f(x)=x^3+bx^2+cx\). Grafen skär x-axeln i \(x=-2\) och \(x=5\).')
          + p(r'Bestäm \(b\) och \(c\).'),
          [li(r'Konstanttermen saknas, så \(x=0\) är också ett nollställe', mt(r'f(x)=x(x^2+bx+c)') + p('Funktionen har därför tre nollställen: 0, −2 och 5.')),
           li('Faktorform och multiplikation', al(r'f(x)=x(x+2)(x-5)', r'=x(x^2-3x-10)', r'=x^3-3x^2-10x')),
           li(r'Jämför med \(x^3+bx^2+cx\)', p(r'\(b=-3\) och \(c=-10\).'))],
          r'\(b=-3\) och \(c=-10\)', 'Bryt ut x. Vilket nollställe ger den faktorn?', 0, formaga=('problemlösning', 'begrepp'))
    ordnad(q, [-3, -10], ['b', 'c'])

    q = K(FA, 4, p(r'Andragradsfunktionen \(f(x)=ax^2+bx+c\) har maximipunkten \((3,\ 8)\) och skär \(y\)-axeln i \((0,\ -10)\).')
          + p(r'Bestäm \(a\), \(b\) och \(c\).'),
          [li(r'Maximipunkten \((3,\ 8)\) ger formen \(f(x)=a(x-3)^2+8\)', p('Grafen har symmetrilinjen x = 3 och största värdet 8.')),
           li(r'Punkten \((0,\ -10)\) bestämmer \(a\)', al(r'a\cdot9+8=-10', r'a=-2')),
           li('Utveckla med kvadreringsregeln', al(r'f(x)=-2(x^2-6x+9)+8', r'=-2x^2+12x-10')),
           li('Kontroll', p(r'\(a=-2<0\), så punkten är en maximipunkt, och \(f(0)=-10\).'))],
          r'\(a=-2\), \(b=12\) och \(c=-10\)', 'Skriv f(x) = a(x − 3)² + 8 och sätt in punkten (0, −10).', 0,
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [-2, 12, -10], ['a', 'b', 'c'])
    q.update(niva='A', poang='0/1/2')
    assert -2 * 9 + 36 - 10 == 8
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['poang'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
