"""Påfyllnad Ma3c derivata_polynom (9 december 2026), omgång 30 i den löpande Ma3c-påfyllnaden.

Området hade 59 kort, bara 10 på nivå 1 och 2 på nivå 5, och många var ”Bestäm a om f′(2) = …” med samma upplägg.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): horisontell tangent för andra-
och tredjegradsfunktioner, avläsning av derivatans nollställe i en graf till f eller f′, tecken på derivatan,
två derivator som är lika, tangent parallell med en linje, dubbelrot när lutningen är −3, parametrar ur två villkor,
linjen y = 2x + k som tangent, intervall där f avtar och derivata med exakt ett nollställe.

  Lösa ekvationer med derivata 13    Derivatans tecken 9    Parameterproblem med derivata 10

Kurs 1b och 1c. Alla svar räknas om här.
Logg: agent/MA3_DERIVATA_POLYNOM_2026-12-09.md.

  python tools/bygg-ma3-derivata-polynom-2026-12-09.py [--skriv]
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
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, ORA, BLA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivata_polynom 2026-12-09'
OMR = 'derivata_polynom'
KURS = ['1b', '1c']
FE, FT, FP = 'Lösa ekvationer med derivata', 'Derivatans tecken', 'Parameterproblem med derivata'
DR = r'Derivera med \(D(x^n)=nx^{n-1}\)'
HT = r'Horisontell tangent: \(f^{\prime}(x)=0\)'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def f_av(koef):
    """Polynom med koefficienterna i fallande grad som funktion."""
    return lambda x: sum(c * x ** (len(koef) - 1 - i) for i, c in enumerate(koef))


def d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-6x\).') + p(r'Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(DR, mt(r'f^{\prime}(x)=2x-6')),
       li(r'Sätt derivatan lika med noll', al('2x-6=0', 'x=3'))],
      r'\(x=3\)', r'Derivera först. Derivatan är en förstagradsfunktion, så ekvationen har en lösning.', 3, tol=0)
    assert d(f_av([1, -6, 0]), 3) == 0 or abs(d(f_av([1, -6, 0]), 3)) < 1e-6

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=3x^2+12x\).') + p('För vilket \\(x\\) har grafen en horisontell tangent?'),
      [li(HT, mt(r'f^{\prime}(x)=6x+12')),
       li(r'Sätt \(6x+12=0\) och lös ut \(x\)', al('6x+12=0', '6x=-12', 'x=-2'))],
      r'\(x=-2\)', r'En horisontell tangent har lutningen 0. Sätt \(f^{\prime}(x)=0\).', -2, tol=0)

    r3 = 'Avtagande'
    K(FT, 1, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=4x-8\).') + p(r'Är \(f\) växande eller avtagande där \(x=1\)?'),
      [li(r'Derivatans tecken avgör: \(f^{\prime}(x)\lt0\) ger avtagande', mt(r'f^{\prime}(1)=4\cdot1-8=-4')),
       li('\(f^{\prime}(1)=-4\lt0\): grafen lutar nedåt där \(x=1\)', p('Derivatan är negativ, så grafen lutar nedåt där. Funktionen är avtagande.'))],
      r'\(f\) är avtagande där \(x=1\).', r'Sätt in \(x=1\) i derivatan. Är värdet positivt eller negativt?', r3, fmt='text',
      formaga=('begrepp',),
      alt=[('Växande', r'\(f^{\prime}(1)=-4\) är negativ. En växande funktion har positiv derivata.'),
           (r3, None),
           ('Varken växande eller avtagande', r'Det gäller bara om \(f^{\prime}(1)=0\). Här är \(f^{\prime}(1)=-4\).'),
           ('Det går inte att avgöra utan \\(f(x)\\)', 'Derivatans tecken räcker. Den visar hur grafen lutar.')])

    K(FT, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-10x\).') + p(r'Bestäm \(f^{\prime}(2)\).'),
      [li(DR, mt(r'f^{\prime}(x)=2x-10')),
       li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=4-10=-6'))],
      r'\(f^{\prime}(2)=-6\)', r'Derivera termerna var för sig och sätt sedan in \(x=2\).', -6, tol=0)

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+bx\). Grafen har en horisontell tangent där \(x=2\).')
      + p(r'Bestäm \(b\).'),
      [li(DR, mt(r'f^{\prime}(x)=2x+b')),
       li(r'Horisontell tangent i \(x=2\): \(f^{\prime}(2)=0\)', al('4+b=0', 'b=-4'))],
      r'\(b=-4\)', r'Derivatan ska vara 0 där \(x=2\). Sätt in och lös ut \(b\).', -4, tol=0)

    P = H.Plot(-4, 2, -5, 3, 340, 300, 40, 18, 18, 40)
    P.axlar(range(-4, 3), range(-5, 4), 'x', 'y')
    P.kurva(lambda x: x * x + 2 * x - 3, -3.8, 1.8, BLA)
    P.text(-3.8, -4.6, 'y = f(x)', BLA, 14, 'start', True)
    K(FE, 1, p(r'Figuren visar grafen till andragradsfunktionen \(f\).')
      + P.svg('En parabel som öppnar sig uppåt med lägsta punkt i (−1, −4). Den skär x-axeln i x = −3 och x = 1')
      + p(r'För vilket \(x\) är \(f^{\prime}(x)=0\)?'),
      [li(r'\(f^{\prime}(x)=0\) där tangenten är horisontell',
          p(r'Det sker i parabelns lägsta punkt. Den ligger i \((-1,\,-4)\).')),
       li(r'Kontroll med \(f(x)=x^2+2x-3\)', mt(r'f^{\prime}(x)=2x+2=0\quad\Rightarrow\quad x=-1'))],
      r'\(x=-1\)', 'Var på grafen är tangenten horisontell? Läs av x-koordinaten där.', -1, tol=0, formaga=('begrepp',))

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-12x\).') + p(r'Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2-12')),
       li(r'Sätt \(3x^2-12=0\) och lös ut \(x^2\)', al('3x^2-12=0', 'x^2=4', r'x=\pm2'))],
      r'\(x=-2\) och \(x=2\)', r'Derivatan blir \(3x^2-12\). Glöm inte den negativa roten.', [-2, 2], tol=0, mangd='x')

    r8 = r'\(f(x)=x^2-4x\)'
    K(FP, 1, p(r'Vilken av funktionerna har derivatan \(f^{\prime}(x)=2x-4\)?'),
      [li(DR, mt(r'D(x^2-4x)=2x-4')),
       li('Jämför med de andra', p(r'Konstanttermer försvinner, och en term \(ax^2\) ger \(2ax\).'))],
      r8, r'Derivera varje alternativ och jämför med \(2x-4\).', r8, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=x^2-4\)', r'Derivatan av \(x^2-4\) är \(2x\). Konstanten \(-4\) försvinner.'),
           (r'\(f(x)=2x^2-4x\)', r'Derivatan av \(2x^2-4x\) är \(4x-4\).'),
           (r8, None),
           (r'\(f(x)=x^2+4x\)', r'Derivatan av \(x^2+4x\) är \(2x+4\). Tecknet blir fel.')])

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=5x^2-20x+3\).') + p('För vilket \\(x\\) har grafen en horisontell tangent?'),
      [li(HT, mt(r'f^{\prime}(x)=10x-20')),
       li(r'Sätt \(10x-20=0\) och lös ut \(x\)', al('10x-20=0', 'x=2'))],
      r'\(x=2\)', 'Konstanten 3 påverkar inte derivatan. Sätt derivatan lika med noll.', 2, tol=0)

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+kx\).') + p(r'Bestäm \(k\) om \(f^{\prime}(0)=5\).'),
      [li(DR, mt(r'f^{\prime}(x)=2x+k')),
       li(r'Sätt in \(x=0\)', al(r'f^{\prime}(0)=0+k=5', 'k=5'))],
      r'\(k=5\)', r'Vad blir \(2x\) när \(x=0\)? Då återstår bara \(k\).', 5, tol=0)

    K(FT, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+3x\).')
      + p(r'Bestäm lutningen hos tangenten i den punkt där \(x=-3\).'),
      [li(r'Tangentens lutning är \(f^{\prime}(-3)\)', mt(r'f^{\prime}(x)=2x+3')),
       li(r'Sätt in \(x=-3\)', mt(r'f^{\prime}(-3)=-6+3=-3'))],
      'Lutningen är −3.', r'Tangentens lutning är derivatans värde. Var noga med tecknet när du sätter in \(x=-3\).', -3, tol=0)

    r12 = r'Där \(x=1\)'
    K(FT, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3x\).')
      + p(r'I vilken av punkterna är grafen varken växande eller avtagande?'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2-3')),
       li('Pröva punkterna', al(r'f^{\prime}(0)=-3', r'f^{\prime}(1)=0', r'f^{\prime}(2)=9', r'f^{\prime}(-2)=9')),
       li(r'Där \(f^{\prime}(x)=0\) är tangenten horisontell', p(r'Det gäller där \(x=1\).'))],
      r'Där \(x=1\).', 'Derivera och sätt in x-värdena. Vilket ger derivatan 0?', r12, fmt='text', formaga=('begrepp',),
      alt=[(r'Där \(x=0\)', r'\(f^{\prime}(0)=-3\). Grafen är avtagande där.'),
           (r'Där \(x=2\)', r'\(f^{\prime}(2)=9\). Grafen är växande där.'),
           (r'Där \(x=-2\)', r'\(f^{\prime}(-2)=12-3=9\). Grafen är växande där.'),
           (r12, None)])

    # ================================================================== nivå 2
    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3x^2-24x\).') + p(r'Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2-6x-24')),
       li('Dela med 3 och använd pq-formeln', al('x^2-2x-8=0', r'x=1\pm\sqrt{1+8}=1\pm3')),
       li('Lösningarna', mt(r'x_1=-2,\qquad x_2=4'))],
      r'\(x=-2\) och \(x=4\)', 'Alla termer i derivatan är delbara med 3. Dela först, så blir ekvationen enklare.', [-2, 4], tol=0,
      mangd='x')

    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=2x^3+3x^2-36x\).')
      + p('Bestäm de \\(x\\)-värden där grafen har en horisontell tangent.'),
      [li(HT, mt(r'f^{\prime}(x)=6x^2+6x-36')),
       li('Dela med 6 och använd pq-formeln', al('x^2+x-6=0', r'x=-\tfrac12\pm\sqrt{\tfrac14+6}=-\tfrac12\pm\tfrac52')),
       li('Lösningarna', mt(r'x_1=-3,\qquad x_2=2'))],
      r'\(x=-3\) och \(x=2\)', 'Sätt derivatan lika med noll och dela med 6.', [-3, 2], tol=0, mangd='x')

    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^4-18x^2\).') + p(r'Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(DR, mt(r'f^{\prime}(x)=4x^3-36x')),
       li(r'Bryt ut \(4x\)', mt(r'4x(x^2-9)=0')),
       li('Nollproduktmetoden', mt(r'x=0\quad\text{eller}\quad x^2=9\;\Rightarrow\;x=\pm3'))],
      r'\(x=-3\), \(x=0\) och \(x=3\)', r'Derivatan saknar konstantterm. Bryt ut \(4x\) och använd nollproduktmetoden.', [-3, 0, 3],
      tol=0, mangd='x')

    r16 = r'\(-2\lt x\lt 2\)'
    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=x^2-4\).') + p(r'För vilka \(x\) är \(f\) avtagande?'),
      [li(r'Avtagande där \(f^{\prime}(x)\lt0\)', mt(r'x^2-4\lt0\quad\Leftrightarrow\quad x^2\lt4')),
       li('Parabeln \(y=x^2-4\) ligger under x-axeln mellan nollställena',
          p(r'\(y=x^2-4\) är en parabel med nollställena \(-2\) och \(2\). Den ligger under x-axeln mellan dem.'))],
      r'\(f\) är avtagande då \(-2\lt x\lt2\).', r'Var är \(x^2-4\) negativt? Tänk på parabeln \(y=x^2-4\).', r16, fmt='text',
      formaga=('begrepp', 'procedur'),
      alt=[(r'\(x\lt2\)', r'För \(x=-3\) är \(f^{\prime}(-3)=9-4=5\gt0\). Där är \(f\) växande.'),
           (r'\(x\lt-2\) eller \(x\gt2\)', 'Där är derivatan positiv. Där är funktionen växande.'),
           (r16, None),
           (r'\(x\lt-4\)', r'Gränserna är derivatans nollställen \(\pm2\), inte \(-4\).')])

    r17 = 'Avtagande'
    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=(x-1)(x-5)\).') + p(r'Är \(f\) växande eller avtagande där \(x=3\)?'),
      [li(r'Derivatans tecken: \(f^{\prime}(3)\)', mt(r'f^{\prime}(3)=(3-1)(3-5)=2\cdot(-2)=-4')),
       li('\(f^{\prime}(3)=-4\lt0\) ger avtagande', p(r'Derivatan är negativ, så \(f\) är avtagande där \(x=3\).'))],
      r'\(f\) är avtagande där \(x=3\).', r'Sätt in \(x=3\) i båda parenteserna. Vilket tecken får produkten?', r17, fmt='text',
      formaga=('begrepp',),
      alt=[('Växande', r'\(3-5\) är negativt, så produkten \(2\cdot(-2)\) är negativ.'),
           ('Varken växande eller avtagande', r'Derivatan är 0 bara där \(x=1\) och \(x=5\).'),
           (r17, None),
           ('Växande, eftersom \\(3\\) ligger mellan nollställena', 'Mellan nollställena är en sådan parabel negativ, inte positiv.')])

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+ax^2\). Grafen har en horisontell tangent där \(x=2\).')
      + p(r'Bestäm \(a\).'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2+2ax')),
       li(r'Horisontell tangent: \(f^{\prime}(2)=0\)', al('12+4a=0', 'a=-3'))],
      r'\(a=-3\)', r'Derivera med \(a\) som en konstant. Sätt sedan \(f^{\prime}(2)=0\).', -3, tol=0)

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^3+bx\) och \(f^{\prime}(x)=12x^2-5\).') + p(r'Bestäm \(a\) och \(b\).'),
      [li(DR, mt(r'f^{\prime}(x)=3ax^2+b')),
       li('Jämför koefficienterna', al('3a=12', 'a=4', 'b=-5'))],
      r'\(a=4\) och \(b=-5\)', r'Derivera \(ax^3+bx\) och jämför med \(12x^2-5\) term för term.', [4, -5])
    ordnad(U[-1], [4, -5], ['a', 'b'])

    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3x\).') + p('I vilka punkter har grafen lutningen 24? Ange \\(x\\)-värdena.'),
      [li(r'Lutningen är \(f^{\prime}(x)\)', mt(r'f^{\prime}(x)=3x^2-3')),
       li(r'Sätt \(3x^2-3=24\) och lös ut \(x^2\)', al('3x^2-3=24', '3x^2=27', 'x^2=9', r'x=\pm3'))],
      r'\(x=-3\) och \(x=3\)', 'Sätt derivatan lika med 24, inte lika med 0.', [-3, 3], tol=0, mangd='x')

    K(FE, 2, p(r'Funktionerna \(f(x)=x^2\) och \(g(x)=4x-x^2\) har samma lutning för ett visst \(x\).') + p('Bestäm detta \\(x\\).'),
      [li(DR, al(r'f^{\prime}(x)=2x', r'g^{\prime}(x)=4-2x')),
       li(r'Samma lutning: \(f^{\prime}(x)=g^{\prime}(x)\)', al('2x=4-2x', '4x=4', 'x=1'))],
      r'\(x=1\)', 'Samma lutning betyder att derivatorna är lika. Derivera båda funktionerna.', 1, tol=0, formaga=('begrepp', 'procedur'))

    P2 = H.Plot(-1, 6, -4, 4, 340, 300, 40, 18, 18, 40)
    P2.axlar(range(-1, 7), range(-4, 5), 'x', 'y')
    P2.kurva(lambda x: x - 3, -1, 6, ORA)
    P2.text(0.3, 3.3, "y = f′(x)", ORA, 14, 'start', True)
    r22 = r'\(x\gt3\)'
    K(FT, 2, p(r'Figuren visar grafen till derivatan \(f^{\prime}\), inte till \(f\).')
      + P2.svg('En rät linje genom (0, −3) och (3, 0). Den visar derivatan f′(x)')
      + p(r'För vilka \(x\) är \(f\) växande?'),
      [li(r'\(f\) är växande där \(f^{\prime}(x)\gt0\)', p('Det är där grafen till derivatan ligger ovanför x-axeln.')),
       li('Derivatans graf skär x-axeln i \(x=3\)', p(r'Linjen skär x-axeln i \(x=3\) och ligger ovanför den till höger om 3.'))],
      r'\(f\) är växande då \(x\gt3\).', 'Grafen visar derivatan. Var ligger den ovanför x-axeln?', r22, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x\lt3\)', 'Där ligger derivatans graf under x-axeln. Då är \\(f\\) avtagande.'),
           (r'\(x\gt0\)', r'För \(0\lt x\lt3\) är derivatan negativ, så \(f\) avtar där.'),
           (r22, None),
           (r'För alla \(x\)', 'Linjen visar derivatan. Att den stiger betyder inte att derivatan är positiv överallt.')])

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+bx+c\). Grafen går genom punkten \((0,\,2)\) och har en horisontell '
               r'tangent där \(x=3\).') + p(r'Bestäm \(b\) och \(c\).'),
      [li(r'Punkten \((0,\,2)\): \(f(0)=c\)', mt('c=2')),
       li(DR, mt(r'f^{\prime}(x)=2x+b')),
       li(r'Horisontell tangent: \(f^{\prime}(3)=0\)', al('6+b=0', 'b=-6'))],
      r'\(b=-6\) och \(c=2\)', r'Två villkor ger två ekvationer. Vad är \(f(0)\)?', [-6, 2])
    ordnad(U[-1], [-6, 2], ['b', 'c'])

    # ================================================================== nivå 3
    K(FP, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+ax^2+bx\). Grafen har horisontella tangenter där \(x=-1\) och där '
               r'\(x=2\).') + p(r'Bestäm \(a\) och \(b\).'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2+2ax+b')),
       li(r'Derivatan har nollställena \(-1\) och \(2\) och koefficienten 3 framför \(x^2\)',
          mt(r'f^{\prime}(x)=3(x+1)(x-2)=3x^2-3x-6')),
       li('Jämför koefficienterna', al('2a=-3', r'a=-1{,}5', 'b=-6'))],
      r'\(a=-1{,}5\) och \(b=-6\)', r'Derivatan är en andragradsfunktion med kända nollställen. Skriv den på faktorform.', [-1.5, -6],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [-1.5, -6], ['a', 'b'])

    K(FT, 3, p(r'För funktionen \(f\) gäller att \(f(x)=2x^3-9x^2+12x\). Funktionen är avtagande då \(a\le x\le b\).')
      + p(r'Bestäm \(a\) och \(b\).'),
      [li(DR, mt(r'f^{\prime}(x)=6x^2-18x+12=6(x^2-3x+2)')),
       li('Derivatans nollställen med pq-formeln', mt(r'x=\tfrac32\pm\sqrt{\tfrac94-2}=\tfrac32\pm\tfrac12')),
       li(r'Avtagande där \(f^{\prime}(x)\le0\)',
          p(r'Derivatan är en parabel som öppnar sig uppåt med nollställena 1 och 2. Den är negativ mellan dem.'))],
      r'\(a=1\) och \(b=2\)', 'Bestäm derivatans nollställen. Var är en uppåtöppen parabel negativ?', [1, 2],
      formaga=('procedur', 'begrepp'))
    ordnad(U[-1], [1, 2], ['a', 'b'])

    K(FE, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-6x^2+9x\).') + p('I vilken punkt har grafen lutningen \\(-3\\)? Ange \\(x\\)-värdet.'),
      [li(r'Lutningen är \(f^{\prime}(x)\)', mt(r'f^{\prime}(x)=3x^2-12x+9')),
       li(r'Sätt \(f^{\prime}(x)=-3\) och dela med 3', al('3x^2-12x+12=0', 'x^2-4x+4=0')),
       li('Kvadreringsregeln: \\((x-2)^2=x^2-4x+4\\)', mt(r'(x-2)^2=0\quad\Rightarrow\quad x=2'))],
      r'\(x=2\)', 'Sätt derivatan lika med −3. Ekvationen får bara en lösning.', 2, tol=0)

    K(FP, 3, p(r'För funktionen \(f\) gäller att \(f(x)=kx^3-3x\). Grafen har en horisontell tangent där \(x=2\).') + p(r'Bestäm \(k\).'),
      [li(DR, mt(r'f^{\prime}(x)=3kx^2-3')),
       li(r'Horisontell tangent: \(f^{\prime}(2)=0\)', al('12k-3=0', r'k=\tfrac{3}{12}=\tfrac14'))],
      r'\(k=\tfrac14\)', r'Sätt in \(x=2\) i derivatan och lös ut \(k\).', 0.25, tol=0, kg='Svara i bråkform eller decimalform.')

    K(FE, 3, p(r'Bestäm \(x\)-koordinaterna för de punkter på kurvan \(y=x^3-3x^2\) där tangenten är parallell med linjen '
               r'\(y=9x+1\).'),
      [li(r'Parallella linjer har samma lutning: \(y^{\prime}=9\)', mt(r'y^{\prime}=3x^2-6x=9')),
       li('Dela med 3 och använd pq-formeln', al('x^2-2x-3=0', r'x=1\pm\sqrt{1+3}=1\pm2')),
       li('Lösningarna', mt(r'x_1=-1,\qquad x_2=3'))],
      r'\(x=-1\) och \(x=3\)', 'Tangenten ska ha samma lutning som linjen. Vilken lutning har linjen?', [-1, 3], tol=0, mangd='x')

    # ================================================================== nivå 4
    K(FP, 4, p(r'Grafen till \(f(x)=ax^3+bx^2\) har en horisontell tangent i punkten \((2,\,-4)\).') + p(r'Bestäm \(a\) och \(b\).'),
      [li(r'Punkten ligger på grafen: \(f(2)=-4\)', mt(r'8a+4b=-4')),
       li(r'Horisontell tangent: \(f^{\prime}(2)=0\) med \(f^{\prime}(x)=3ax^2+2bx\)', mt(r'12a+4b=0')),
       li('Subtrahera den första ekvationen från den andra', al('4a=4', 'a=1', '4b=-12', 'b=-3'))],
      r'\(a=1\) och \(b=-3\)', 'Punkten ger ett villkor och den horisontella tangenten ett till.', [1, -3],
      formaga=('problemlösning', 'procedur'))
    ordnad(U[-1], [1, -3], ['a', 'b'])

    K(FE, 4, p(r'Linjen \(y=2x+k\) är en tangent till kurvan \(y=x^2+4x+3\).') + p(r'Bestäm \(k\).'),
      [li(r'Tangenten har lutningen 2: \(y^{\prime}=2\)', al(r'2x+4=2', 'x=-1')),
       li(r'Tangeringspunkten ligger på kurvan', mt(r'y(-1)=1-4+3=0')),
       li('Punkten \\((-1,\\,0)\\) ligger också på linjen', al(r'0=2\cdot(-1)+k', 'k=2'))],
      r'\(k=2\)', 'Hitta först punkten på kurvan där lutningen är 2. Den punkten ligger också på linjen.', 2, tol=0,
      formaga=('problemlösning', 'procedur'))

    K(FT, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3ax\), där \(a\gt0\). Funktionen är avtagande precis då '
               r'\(-3\le x\le3\).') + p(r'Bestäm \(a\).'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2-3a=3(x^2-a)')),
       li(r'Avtagande där \(f^{\prime}(x)\le0\)', mt(r'x^2\le a\quad\Leftrightarrow\quad -\sqrt a\le x\le\sqrt a')),
       li('Jämför med intervallet', al(r'\sqrt a=3', 'a=9'))],
      r'\(a=9\)', r'Derivatan är negativ mellan sina nollställen. Var ligger nollställena till \(3x^2-3a\)?', 9, tol=0,
      formaga=('problemlösning', 'begrepp'))

    K(FP, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-6x^2+kx\).')
      + p(r'Bestäm \(k\) så att ekvationen \(f^{\prime}(x)=0\) har exakt en lösning.'),
      [li(DR, mt(r'f^{\prime}(x)=3x^2-12x+k')),
       li('Dela med 3 och använd pq-formeln', mt(r'x^2-4x+\tfrac k3=0\quad\Rightarrow\quad x=2\pm\sqrt{4-\tfrac k3}')),
       li('Exakt en lösning när uttrycket under roten är noll', al(r'4-\tfrac k3=0', 'k=12'))],
      r'\(k=12\)', 'En andragradsekvation har exakt en lösning när uttrycket under roten i pq-formeln är noll.', 12, tol=0,
      formaga=('problemlösning', 'procedur'))

    # kontroller av alla svar
    f = f_av
    assert abs(d(f([1, -6, 0]), 3)) < 1e-6 and abs(d(f([3, 12, 0]), -2)) < 1e-6 and 4 * 1 - 8 < 0
    assert abs(d(f([1, -10, 0]), 2) + 6) < 1e-6 and abs(d(f([1, -4, 0]), 2)) < 1e-6 and abs(d(f([1, 2, -3]), -1)) < 1e-6
    assert all(abs(d(f([1, 0, -12, 0]), x)) < 1e-6 for x in (-2, 2)) and abs(d(f([5, -20, 3]), 2)) < 1e-6
    assert abs(d(f([1, 5, 0]), 0) - 5) < 1e-6 and abs(d(f([1, 3, 0]), -3) + 3) < 1e-6
    assert [round(d(f([1, 0, -3, 0]), x)) for x in (0, 1, 2, -2)] == [-3, 0, 9, 9]
    assert all(abs(d(f([1, -3, -24, 0]), x)) < 1e-6 for x in (-2, 4))
    assert all(abs(d(f([2, 3, -36, 0]), x)) < 1e-6 for x in (-3, 2))
    assert all(abs(d(f([1, 0, -18, 0, 0]), x)) < 1e-5 for x in (-3, 0, 3))
    assert (3 - 1) * (3 - 5) < 0 and abs(d(f([1, -3, 0, 0]), 2)) < 1e-6
    assert all(abs(d(f([1, 0, -3, 0]), x) - 24) < 1e-6 for x in (-3, 3)) and 2 * 1 == 4 - 2 * 1
    assert f([1, -6, 2])(0) == 2 and abs(d(f([1, -6, 2]), 3)) < 1e-6
    assert all(abs(d(f([1, -1.5, -6, 0]), x)) < 1e-6 for x in (-1, 2))
    assert all(abs(d(f([2, -9, 12, 0]), x)) < 1e-6 for x in (1, 2)) and d(f([2, -9, 12, 0]), 1.5) < 0
    assert abs(d(f([1, -6, 9, 0]), 2) + 3) < 1e-6 and all(d(f([1, -6, 9, 0]), x) > -3 for x in (1.9, 2.1, 0, 5))
    assert abs(d(f([0.25, 0, -3, 0]), 2)) < 1e-6
    assert all(abs(d(f([1, -3, 0, 0]), x) - 9) < 1e-6 for x in (-1, 3))
    assert f([1, -3, 0, 0])(2) == -4 and abs(d(f([1, -3, 0, 0]), 2)) < 1e-6
    assert abs(d(f([1, 4, 3]), -1) - 2) < 1e-6 and f([1, 4, 3])(-1) == 2 * -1 + 2
    assert all(d(f([1, 0, -27, 0]), x) <= 1e-6 for x in (-3, -1, 0, 2, 3)) and d(f([1, 0, -27, 0]), 3.1) > 0
    assert 144 - 4 * 3 * 12 == 0
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FE, FT, FP} <= fam, fam
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
