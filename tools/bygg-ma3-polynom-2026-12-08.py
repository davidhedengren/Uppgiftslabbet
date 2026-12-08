"""Påfyllnad Ma3c/Ma3b polynom (8 december 2026), omgång 20 i den löpande Ma3c-påfyllnaden.

Området hade 50 kort, nästan alla i delmomentet ”Polynombegrepp, grad och värden” och bara sex om grafer. Nivå 3
dominerades av tolv likadana a)–c)-kort (”Beräkna p(2) … p(−1) … p(2) − 2p(−1)” och ”grad, konstantterm,
x²-koefficient”). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): grad i
oordnade polynom, p(0), funktionsvärden i sammanhang (vinst, kast), koefficienter, avläsning och ekvationer i
grafer, p(p(1)), p(x + 1), vilken formel som hör till en tredjegradsgraf, okända koefficienter, en låda av papper,
symmetri hos andragradsgrafer, differenser p(x + 1) − p(x) och koefficienter i (x² − x + 2)³.

  Polynombegrepp, grad och värden 20    Polynom och deras grafer 12

Kurs 1b och 1c. Räknare bara vid decimaltal i ett sammanhang. Alla svar räknas om här.
Logg: agent/MA3_POLYNOM_2026-12-08.md.

  python tools/bygg-ma3-polynom-2026-12-08.py [--skriv]
"""
import importlib.util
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
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, tt, ORA, BLA, GRON, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 polynom 2026-12-08'
OMR = 'polynom'
KURS = ['1b', '1c']
FB, FG = 'Polynombegrepp, grad och värden', 'Polynom och deras grafer'
GRAD = r'Graden är den högsta exponenten: \(a_nx^n+\ldots+a_1x+a_0\) har graden \(n\) om \(a_n\neq0\)'
KONST = r'Konstanttermen är \(p(0)\)'
NOLL = r'Nollställen ger faktorer: \(p(x)=a(x-x_1)(x-x_2)\cdots\)'
SYMM = r'Symmetrilinjen \(x=x_s\) ligger mitt mellan två \(x\) med samma funktionsvärde: \(x_s=\frac{x_1+x_2}{2}\)'


def utr(q, svar, kg=None):
    return PF.uttryck(q, svar, kg)


def fig(s):
    return f'<span class="fig">{s}</span>'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def graf(x0, x1, y0, y1, kurvor, label, rut=True, xn=None, yn=None, linjer=(), texter=(), pkt=(), W=360, H_=300):
    """Graf med heltalsrutnät (rut=True) eller bara axlar. kurvor = [(f, färg, dash)], pkt = [(x, y, text, dx, dy, anchor)]."""
    xs = [v for v in range(int(x0), int(x1) + 1)]
    ys = [v for v in range(int(y0), int(y1) + 1)]
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xs if rut else (), yt=ys if rut else (), siffror=False, rut=rut)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2, dash)
    for f, col, dash in kurvor:
        P.kurva(f, color=col, dash=dash)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in (xs if xn is None else xn):
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in (ys if yn is None else yn):
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, s, col, anc) in texter:
        P.ut.append(tt(P.X(x), P.Y(y), s, 14, anc, col, bold=True, halo=True))
    for (x, y, e, dx, dy, anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc)
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FB, 1, p(r'Vilken grad har polynomet \(7-3x+x^2-2x^5\)?'),
      [li(GRAD, p(r'Termerna står inte i ordning. Den högsta exponenten finns i termen \(-2x^5\).')),
       li('Graden är 5', p(r'Minustecknet framför \(2x^5\) påverkar inte graden.'))],
      r'Graden är 5.', 'Leta efter den högsta exponenten, var den än står i uttrycket.', 5, formaga=('begrepp',))

    K(FB, 1, p(r'För polynomet \(p\) gäller att \(p(x)=x^4-5x^2+8\).') + p(r'Bestäm \(p(0)\).'),
      [li(r'Sätt in \(x=0\)', mt(r'p(0)=0^4-5\cdot0^2+8=8')),
       li(KONST, p(r'Alla termer med \(x\) blir 0, så bara konstanttermen 8 blir kvar.'))],
      r'\(p(0)=8\)', 'Vilka termer blir noll när x = 0?', 8)

    K(FB, 1, p(r'Beräkna \(p(3)\) då \(p(x)=x^2-4x+1\).'),
      [li(r'Sätt in \(x=3\) i varje term', mt(r'p(3)=3^2-4\cdot3+1')),
       li('Beräkna potensen först, sedan produkten', mt(r'p(3)=9-12+1=-2'))],
      r'\(p(3)=-2\)', r'Byt varje \(x\) mot 3. Räkna potensen före multiplikationen.', -2)

    K(FB, 1, p(r'Vilken koefficient har \(x\)-termen i polynomet \(p(x)=4x^3-x^2-x+9\)?'),
      [li(r'\(x\)-termen är \(-x\)', mt(r'-x=-1\cdot x')),
       li('Koefficienten är talet framför x, med tecken', p('När det inte står något tal framför x är koefficienten 1 eller −1.'))],
      r'Koefficienten är \(-1\).', r'Vilket tal står framför \(x\) om man skriver ut det?', -1, formaga=('begrepp',))

    K(FG, 1, p(r'Figuren visar grafen till polynomet \(p(x)=x^2-2x-3\).')
      + fig(graf(-3, 5, -5, 7, [(lambda x: x * x - 2 * x - 3, BLA, None)],
                 'Grafen till p(x) = x i kvadrat minus 2x minus 3 för x mellan −3 och 5, med heltalsrutnät', yn=(-4, -2, 2, 4, 6)))
      + p(r'Använd grafen för att bestämma \(p(-2)\).'),
      [li(r'\(p(-2)\) är grafens \(y\)-värde där \(x=-2\)', p(r'Grafen går genom punkten \((-2,\,5)\).')),
       li(r'Kontroll med formeln: \(p(-2)=(-2)^2-2(-2)-3\)', mt(r'p(-2)=4+4-3=5'))],
      r'\(p(-2)=5\)', r'Gå upp från \(x=-2\) till grafen och läs av \(y\)-värdet.', 5)

    K(FG, 1, p(r'Figuren visar grafen till ett polynom \(p\).')
      + fig(graf(-4, 4, -2, 5, [(lambda x: 0.5 * x + 2, BLA, None)], 'Grafen till polynomet p, en rät linje genom (0, 2) och (2, 3)',
                 yn=(-1, 1, 2, 3, 4)))
      + p(r'Vilket gradtal har \(p\)?'),
      [li('Grafen är en rät linje', p(r'Räta linjer som lutar har formen \(p(x)=kx+m\) med \(k\neq0\).')),
       li(GRAD, mt(r'p(x)=0{,}5x+2\quad\Rightarrow\quad\text{grad }1'))],
      'Gradtalet är 1.', 'Vilken typ av graf har ett polynom av grad 1? Och av grad 2?', 1, formaga=('begrepp',))

    q = K(FB, 1, p(r'För polynomen \(p\) och \(q\) gäller att \(p(x)=2x^2+3x\) och \(q(x)=x^2-5x+4\).')
          + p(r'Bestäm \(p(x)+q(x)\).'),
          [li('Samla termer med samma exponent', mt(r'(2x^2+x^2)+(3x-5x)+4')),
           li(r'Addera koefficienterna: \(ax^n+bx^n=(a+b)x^n\)', mt(r'p(x)+q(x)=3x^2-2x+4'))],
          r'\(p(x)+q(x)=3x^2-2x+4\)', r'Lägg ihop \(x^2\)-termerna för sig och \(x\)-termerna för sig.', '3x^2-2x+4')
    utr(q, '3x^2-2x+4', 'Skriv polynomet utan parenteser.')

    K(FB, 1, p(r'Ett företags vinst i kronor när det säljer \(x\) varor är \(V(x)=-2x^2+120x-500\).')
      + p('Hur stor är vinsten när företaget säljer 10 varor?'),
      [li(r'Beräkna \(V(10)\)', mt(r'V(10)=-2\cdot10^2+120\cdot10-500')),
       li('Kvadrera först, sedan multiplikationerna', mt(r'V(10)=-200+1200-500=500'))],
      'Vinsten är 500 kr.', r'Sätt in \(x=10\). Tänk på att \(-2\cdot10^2=-200\).', 500, enhet='kr', formaga=('procedur', 'modellering'))

    K(FG, 1, p(r'Figuren visar grafen till \(p(x)=x^2-6x+c\). Grafen skär \(y\)-axeln i punkten \((0,\,5)\).')
      + fig(graf(-1, 7, -5, 7, [(lambda x: x * x - 6 * x + 5, BLA, None)],
                 'Grafen till p(x) = x i kvadrat minus 6x plus c med punkten (0, 5) markerad på y-axeln',
                 yn=(-4, -2, 2, 4, 6), pkt=((0, 5, '(0, 5)', 10, -6, 'start'),)))
      + p(r'Bestäm \(c\).'),
      [li(r'Grafen skär \(y\)-axeln där \(x=0\)', mt(r'p(0)=0-0+c=c')),
       li(r'Punkten \((0,\,5)\) ger \(p(0)=5\)', mt(r'c=5'))],
      r'\(c=5\)', r'Vad blir \(p(0)\) för det här polynomet?', 5, formaga=('begrepp',))

    K(FB, 1, p(r'Vilken grad har polynomet \(p(x)=(x+1)(x-3)\)?'),
      [li(r'Multiplicera ut: \(x\cdot x=x^2\) ger den högsta potensen', mt(r'p(x)=x^2-3x+x-3=x^2-2x-3')),
       li(GRAD, p('Den högsta exponenten är 2.'))],
      'Graden är 2.', r'Vilken term med högst exponent får du när du multiplicerar parenteserna?', 2, formaga=('begrepp',))

    K(FG, 1, p(r'Figuren visar grafen till polynomet \(p\).')
      + fig(graf(-1, 5, -5, 5, [(lambda x: (x - 2) ** 2 - 4, BLA, None)],
                 'Grafen till andragradspolynomet p med lägsta punkten (2, −4), heltalsrutnät', yn=(-4, -2, 2, 4)))
      + p(r'För vilket värde på \(x\) är \(p(x)=-4\)?'),
      [li(r'Leta upp \(y=-4\) på grafen', p(r'Grafen når \(y=-4\) bara i sin lägsta punkt \((2,\,-4)\).')),
       li('Läs av x-koordinaten', mt(r'x=2'))],
      r'\(x=2\)', r'Var på grafen är \(y\)-värdet \(-4\)?', 2)

    K(FB, 1, p(r'En kvadrat har sidan \((x+3)\) cm. Arean skrivs som ett polynom.')
      + p(r'Vilken koefficient har \(x\)-termen?'),
      [li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(x+3)^2=x^2+2\cdot3x+9=x^2+6x+9')),
       li(r'\(x\)-termen är \(6x\)', p('Koefficienten är 6.'))],
      r'Koefficienten är 6.', r'Använd kvadreringsregeln på \((x+3)^2\).', 6)

    # ================================================================== nivå 2
    utr(K(FB, 2, p(r'För polynomet \(p\) gäller att \(p(x)=x^2-3x\).') + p(r'Bestäm \(p(x+1)\) och förenkla.'),
          [li(r'Byt varje \(x\) mot \((x+1)\)', mt(r'p(x+1)=(x+1)^2-3(x+1)')),
           li(r'Kvadreringsregeln: \((x+1)^2=x^2+2x+1\)', mt(r'p(x+1)=x^2+2x+1-3x-3')),
           li('Samla termerna', mt(r'p(x+1)=x^2-x-2'))],
          r'\(p(x+1)=x^2-x-2\)', r'Sätt in hela uttrycket \((x+1)\) där det står \(x\). Glöm inte parenteserna.', 'x^2-x-2'),
        'x^2-x-2', 'Skriv polynomet utan parenteser.')

    K(FB, 2, p(r'För polynomet \(p\) gäller att \(p(x)=x^2+bx+3\) och \(p(2)=1\).') + p(r'Bestäm \(b\).'),
      [li(r'Sätt in \(x=2\) och använd \(p(2)=1\)', mt(r'2^2+2b+3=1')),
       li(r'Lös ut \(b\)', mt(r'2b=1-7=-6\quad\Rightarrow\quad b=-3'))],
      r'\(b=-3\)', r'Skriv upp \(p(2)\) med \(b\) kvar och sätt det lika med 1.', -3)

    K(FG, 2, p(r'Figuren visar grafen till \(y=p(x)\) och den streckade linjen \(y=3\).')
      + fig(graf(-2, 6, -2, 8, [(lambda x: x * x - 4 * x + 3, BLA, None)],
                 'Grafen till andragradspolynomet p och den streckade linjen y = 3, heltalsrutnät',
                 yn=(2, 4, 6, 8), linjer=((-2, 3, 6, 3, ORA, '7 5'),), texter=((5.9, 3.35, 'y = 3', ORA, 'end'),)))
      + p(r'Lös ekvationen \(p(x)=3\) med hjälp av grafen.'),
      [li(r'Lösningarna är \(x\)-värdena där grafen skär linjen \(y=3\)', p('Grafen skär linjen i två punkter.')),
       li('Avläsning', mt(r'x=0\quad\text{och}\quad x=4')),
       li(r'Kontroll med \(p(x)=x^2-4x+3\)', mt(r'p(0)=3\qquad p(4)=16-16+3=3'))],
      r'\(x=0\) eller \(x=4\)', 'Var skär grafen den streckade linjen?', [0, 4], mangd='x',
      kg='Skriv en lösning i varje svarsfält. Ordningen spelar ingen roll.')

    K(FG, 2, p(r'Figuren visar graferna till polynomen \(p\) och \(q\).')
      + fig(graf(-3, 4, -2, 7, [(lambda x: x * x - 1, BLA, None), (lambda x: 3 - x, GRON, None)],
                 'Graferna till andragradspolynomet p och förstagradspolynomet q, heltalsrutnät',
                 yn=(2, 4, 6), texter=((2.55, 6.6, 'y = p(x)', BLA, 'end'), (3.95, 2.1, 'y = q(x)', GRON, 'end'))))
      + p(r'Bestäm \(p(2)+q(2)\).'),
      [li(r'Läs av båda graferna där \(x=2\)', mt(r'p(2)=3\qquad q(2)=1')),
       li(r'Addera: \(p(2)+q(2)\)', mt(r'3+1=4'))],
      r'\(p(2)+q(2)=4\)', r'Läs av varje graf för sig där \(x=2\).', 4)

    K(FB, 2, p(r'Bestäm koefficienten framför \(x^2\) när \((x+2)^3\) skrivs som ett polynom.'),
      [li(r'Kvadreringsregeln först: \((x+2)^2=x^2+4x+4\)', mt(r'(x+2)^3=(x+2)(x^2+4x+4)')),
       li(r'Multiplicera \(x\) och 2 med varje term i \(x^2+4x+4\)', mt(r'x^3+4x^2+4x+2x^2+8x+8=x^3+6x^2+12x+8')),
       li(r'\(x^2\)-termen är \(6x^2\)', p('Koefficienten är 6.'))],
      'Koefficienten är 6.', r'Skriv \((x+2)^3\) som \((x+2)(x+2)^2\).', 6)

    K(FB, 2, p(r'För polynomet \(p\) gäller att \(p(x)=x^3-2x^2+ax\) och \(p(-1)=-7\).') + p(r'Bestäm \(a\).'),
      [li(r'Sätt in \(x=-1\): \((-1)^3=-1\) och \((-1)^2=1\)', mt(r'p(-1)=-1-2-a')),
       li(r'Sätt \(p(-1)=-7\)', mt(r'-3-a=-7\quad\Rightarrow\quad a=4'))],
      r'\(a=4\)', r'Var noga med tecknen när du sätter in \(-1\) i varje term.', 4)

    K(FB, 2, p(r'En kula kastas snett uppåt. Höjden över marken är \(h(t)=1{,}8+12t-4{,}9t^2\) meter, där \(t\) är tiden i sekunder.')
      + p('Hur högt över marken är kulan efter 2 sekunder?'),
      [li(r'Beräkna \(h(2)\)', mt(r'h(2)=1{,}8+12\cdot2-4{,}9\cdot2^2')),
       li('Potensen först', mt(r'h(2)=1{,}8+24-19{,}6=6{,}2'))],
      'Kulan är 6,2 m över marken.', r'Sätt in \(t=2\). Vad blir \(4{,}9\cdot2^2\)?', 6.2, tol=0.05, enhet='m', mr=True,
      formaga=('procedur', 'modellering'))

    r20 = r'\(p(x)=(x+2)(x-1)(x-3)\)'
    K(FG, 2, p(r'Figuren visar grafen till ett tredjegradspolynom \(p\).')
      + fig(graf(-3, 4, -9, 10, [(lambda x: (x + 2) * (x - 1) * (x - 3), BLA, None)],
                 'Grafen till ett tredjegradspolynom som skär x-axeln i x = −2, x = 1 och x = 3 och y-axeln i y = 6',
                 yn=(-8, -4, 4, 8)))
      + p('Vilken formel hör till grafen?'),
      [li(r'Grafen skär \(x\)-axeln i \(x=-2\), \(x=1\) och \(x=3\)', p('Varje nollställe ger en faktor.')),
       li(NOLL, mt(r'p(x)=a(x+2)(x-1)(x-3)')),
       li(r'Kontroll med \(p(0)=6\)', mt(r'a\cdot2\cdot(-1)\cdot(-3)=6a=6\quad\Rightarrow\quad a=1'))],
      r20, r'Var skär grafen \(x\)-axeln? Nollstället \(x=-2\) ger faktorn \((x+2)\).', r20,
      alt=[(r'\(p(x)=(x-2)(x+1)(x+3)\)', r'Den här formeln har nollställena 2, −1 och −3. Tecknen är omvända.'),
           (r'\(p(x)=(x+2)(x+1)(x+3)\)', r'Grafen skär \(x\)-axeln i \(x=1\) och \(x=3\), inte i \(-1\) och \(-3\).'),
           (r20, None),
           (r'\(p(x)=-(x+2)(x-1)(x-3)\)', r'Minustecknet ger \(p(0)=-6\), men grafen skär \(y\)-axeln i 6.')], formaga=('begrepp',))

    utr(K(FB, 2, p(r'För polynomen \(p\) och \(q\) gäller att \(p(x)=3x^3-x+4\) och \(q(x)=x^3+2x^2-x-1\).')
          + p(r'Bestäm \(p(x)-q(x)\).'),
          [li(r'Minustecknet byter tecken på alla termer i \(q(x)\)', mt(r'3x^3-x+4-x^3-2x^2+x+1')),
           li(r'Samla termer: \(ax^n-bx^n=(a-b)x^n\)', mt(r'p(x)-q(x)=2x^3-2x^2+5'))],
          r'\(p(x)-q(x)=2x^3-2x^2+5\)', r'Sätt \(q(x)\) inom parentes. Vad händer med tecknen när parentesen tas bort?', '2x^3-2x^2+5'),
        '2x^3-2x^2+5', 'Skriv polynomet utan parenteser.')

    K(FG, 2, p(r'Figuren visar grafen till polynomet \(p\).')
      + fig(graf(-2, 4, -3, 4, [(lambda x: -(x - 1) ** 2 + 3, BLA, None)],
                 'Grafen till andragradspolynomet p med högsta punkten (1, 3), heltalsrutnät', yn=(-2, -1, 1, 2, 3)))
      + p(r'Bestäm \(p(p(1))\).'),
      [li(r'Börja inifrån: läs av \(p(1)\)', mt(r'p(1)=3')),
       li(r'Läs sedan av \(p(3)\)', mt(r'p(p(1))=p(3)=-1'))],
      r'\(p(p(1))=-1\)', r'Bestäm först \(p(1)\). Använd sedan det svaret som nytt \(x\)-värde.', -1)

    ordnad(K(FB, 2, p(r'Bestäm \(a\) och \(b\) så att \((x+a)(x-2)=x^2+bx-6\) för alla \(x\).'),
             [li('Multiplicera ut vänsterledet', mt(r'(x+a)(x-2)=x^2+(a-2)x-2a')),
              li('Jämför konstanttermerna', mt(r'-2a=-6\quad\Rightarrow\quad a=3')),
              li(r'Jämför \(x\)-termerna', mt(r'b=a-2=1'))],
             r'\(a=3\) och \(b=1\)', 'Multiplicera ut vänsterledet och jämför termerna med samma exponent.', [3, 1]),
           [3, 1], ['a', 'b'])

    # ================================================================== nivå 3
    K(FB, 3, p(r'För polynomet \(p\) gäller att \(p(x)=(k^2-9)x^4+(k+3)x^3+x\), där \(k\) är en konstant.')
      + p(r'För vilket värde på \(k\) har \(p\) graden 3?'),
      [li(r'\(x^4\)-termen måste försvinna', mt(r'k^2-9=0\quad\Rightarrow\quad k=3\;\text{eller}\;k=-3')),
       li(r'\(x^3\)-termen måste finnas kvar', mt(r'k+3\neq0\quad\Rightarrow\quad k\neq-3')),
       li(r'Bara \(k=3\) fungerar', mt(r'p(x)=6x^3+x'))],
      r'\(k=3\)', r'Vilken koefficient ska bli 0 och vilken får inte bli 0?', 3, formaga=('begrepp', 'resonemang'))

    K(FG, 3, p(r'Andragradspolynomet \(p\) har nollställena \(x=1\) och \(x=5\). Det gäller också att \(p(0)=10\).')
      + p(r'Bestäm \(p(3)\).'),
      [li(NOLL, mt(r'p(x)=a(x-1)(x-5)')),
       li(r'Bestäm \(a\) med \(p(0)=10\)', mt(r'a\cdot(-1)\cdot(-5)=5a=10\quad\Rightarrow\quad a=2')),
       li(r'Beräkna \(p(3)\)', mt(r'p(3)=2\cdot2\cdot(-2)=-8'))],
      r'\(p(3)=-8\)', 'Skriv polynomet med hjälp av nollställena. En konstant är okänd.', -8)

    K(FG, 3, p(r'Figuren visar grafen till ett tredjegradspolynom \(p\). Grafen skär \(x\)-axeln i \(x=-1\), \(x=2\) och \(x=3\) och \(y\)-axeln i \((0,\,12)\).')
      + fig(graf(-2, 4, -14, 16, [(lambda x: 2 * (x + 1) * (x - 2) * (x - 3), BLA, None)],
                 'Skiss av grafen till ett tredjegradspolynom med nollställena −1, 2 och 3 och skärningen (0, 12) med y-axeln',
                 rut=False, xn=(), yn=(), pkt=((-1, 0, '−1', -8, -10, 'end'), (2, 0, '2', -6, 18, 'end'), (3, 0, '3', 8, 18, 'start'),
                                               (0, 12, '(0, 12)', 10, -6, 'start'))))
      + p(r'Bestäm \(p(1)\).'),
      [li(NOLL, mt(r'p(x)=a(x+1)(x-2)(x-3)')),
       li(r'Bestäm \(a\) med \(p(0)=12\)', mt(r'a\cdot1\cdot(-2)\cdot(-3)=6a=12\quad\Rightarrow\quad a=2')),
       li(r'Beräkna \(p(1)\)', mt(r'p(1)=2\cdot2\cdot(-1)\cdot(-2)=8'))],
      r'\(p(1)=8\)', 'Skriv polynomet som en konstant gånger tre faktorer. Bestäm konstanten med punkten på y-axeln.', 8,
      formaga=('procedur', 'problemlösning'))

    K(FB, 3, p('Av ett rektangulärt papper som är 20 cm × 30 cm görs en låda utan lock. I varje hörn klipps en kvadrat med sidan '
               r'\(x\) cm bort, och kanterna viks upp.')
      + p(r'Lådans volym \(V(x)\) är ett polynom. Bestäm koefficienten framför \(x^2\).'),
      [li('Lådans mått', p(r'Höjden är \(x\), bredden \(20-2x\) och längden \(30-2x\).')),
       li(r'Volym: \(V=\text{längd}\cdot\text{bredd}\cdot\text{höjd}\)', mt(r'V(x)=x(20-2x)(30-2x)')),
       li(r'Multiplicera först ut \((20-2x)(30-2x)\) och sedan med \(x\)', mt(r'(20-2x)(30-2x)=600-100x+4x^2\quad\Rightarrow\quad V(x)=4x^3-100x^2+600x')),
       li(r'\(x^2\)-termen är \(-100x^2\)', p(r'Koefficienten är \(-100\).'))],
      r'Koefficienten är \(-100\).', 'Hur långa blir lådans sidor när två hörnbitar tas bort från varje kant?', -100,
      formaga=('modellering', 'procedur'))

    K(FG, 3, p(r'Figuren visar en del av grafen till andragradspolynomet \(p\). Grafens symmetrilinje är \(x=2\).')
      + fig(graf(-1, 5, -4, 6, [(lambda x: (x - 2) ** 2 - 3, BLA, None)],
                 'Del av grafen till andragradspolynomet p med den streckade symmetrilinjen x = 2',
                 yn=(-2, 2, 4), linjer=((2, -4, 2, 6, ORA, '7 5'),), texter=((2.15, 5.4, 'x = 2', ORA, 'start'),)))
      + p(r'Det gäller att \(p(7)=22\). Bestäm ett annat värde på \(x\) där \(p(x)=22\).'),
      [li(SYMM, p(r'Punkterna med samma \(y\)-värde ligger lika långt från \(x=2\) på var sin sida.')),
       li(r'\(x=7\) ligger 5 steg till höger om \(x=2\)', mt(r'2-5=-3')),
       li('Kontroll', mt(r'\frac{-3+7}{2}=2'))],
      r'\(x=-3\)', r'Hur långt från symmetrilinjen ligger \(x=7\)? Gå lika långt åt andra hållet.', -3,
      formaga=('begrepp', 'resonemang'))

    # ================================================================== nivå 4
    K(FB, 4, p(r'För polynomet \(p\) gäller att \(p(x)=x^2+bx+c\), \(p(1)=2\) och \(p(3)=10\).') + p(r'Bestäm \(p(5)\).'),
      [li('Två villkor ger två ekvationer', mt(r'1+b+c=2\qquad9+3b+c=10')),
       li(r'Subtrahera den första från den andra så att \(c\) försvinner', mt(r'8+2b=8\quad\Rightarrow\quad b=0')),
       li(r'Bestäm \(c\)', mt(r'1+0+c=2\quad\Rightarrow\quad c=1')),
       li(r'Beräkna \(p(5)\) med \(p(x)=x^2+1\)', mt(r'p(5)=25+1=26'))],
      r'\(p(5)=26\)', r'Sätt in \(x=1\) och \(x=3\). Du får två ekvationer med \(b\) och \(c\).', 26,
      formaga=('procedur', 'problemlösning'))

    K(FG, 4, p(r'Andragradspolynomet \(p\) har sitt minsta värde \(-2\). Det gäller att \(p(-1)=p(5)=7\).') + p(r'Bestäm \(p(0)\).'),
      [li(SYMM, mt(r'x_s=\frac{-1+5}{2}=2')),
       li(r'Lägsta punkten är \((2,\,-2)\), så \(p(x)=a(x-2)^2-2\)', mt(r'p(5)=a\cdot3^2-2=7\quad\Rightarrow\quad a=1')),
       li(r'Beräkna \(p(0)\)', mt(r'p(0)=(0-2)^2-2=2'))],
      r'\(p(0)=2\)', r'Var ligger symmetrilinjen när \(p(-1)=p(5)\)? Där finns också grafens lägsta punkt.', 2,
      formaga=('problemlösning', 'resonemang'))

    K(FB, 4, p(r'Andragradspolynomet \(p\) uppfyller \(p(x+1)-p(x)=2x+3\) för alla \(x\), och \(p(0)=1\).') + p(r'Bestäm \(p(2)\).'),
      [li(r'Sätt \(x=0\): \(p(1)-p(0)=2\cdot0+3\)', mt(r'p(1)=1+3=4')),
       li(r'Sätt \(x=1\): \(p(2)-p(1)=2\cdot1+3\)', mt(r'p(2)=4+5=9')),
       li(r'Kontroll med \(p(x)=(x+1)^2\)', mt(r'p(x+1)-p(x)=(x+2)^2-(x+1)^2=2x+3\qquad p(2)=9'))],
      r'\(p(2)=9\)', r'Vad säger sambandet när \(x=0\)? Och när \(x=1\)?', 9, formaga=('problemlösning', 'resonemang'))

    K(FB, 4, p(r'Polynomet \(p(x)=(x^2-x+2)^3\) skrivs utan parenteser.') + p(r'Bestäm koefficienten framför \(x\).'),
      [li(r'\(p(x)=(x^2-x+2)(x^2-x+2)(x^2-x+2)\)', p(r'En \(x\)-term får man bara om man tar \(-x\) ur en parentes och 2 ur de två andra.')),
       li(r'Tre sätt att välja parentesen med \(-x\)', mt(r'3\cdot(-x)\cdot2\cdot2=-12x')),
       li(r'Kontroll: konstanttermen är \(2^3=8\)', p(r'Termer med \(x^2\) kan aldrig ge en ren \(x\)-term.'))],
      r'Koefficienten är \(-12\).', r'Vilka termer ur de tre parenteserna kan ge just \(x^1\) när de multipliceras?', -12,
      formaga=('problemlösning', 'resonemang'))

    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
