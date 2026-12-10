r"""Påfyllnad Ma3c derivata av polynom, andra omgången (11 december 2026), omgång 50 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): efter deriveringsreglerna kommer derivata av polynom. Området hade
91 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): f′(a) och
f′(x) = k för polynom, horisontella tangenter, derivatans tecken (två figurer med grafen till f′), parametrar,
rörelse, kostnad och vinst, tangenter med given lutning och tangenter genom en punkt utanför kurvan.
Inga svar upprepar ett annat kort i området. Logg: agent/MA3_DERIVATA_POLYNOM_2_2026-12-11.md.

  python tools/bygg-ma3-derivata-polynom-2-2026-12-11.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('derivata_polynom', 2, ['1b', '1c'], 'ma3 derivata polynom 2 2026-12-11', fil='uppgiftermato1.js')
K = G.K
FT, FP, FE = 'Derivatans tecken', 'Parameterproblem med derivata', 'Lösa ekvationer med derivata'
POT = r'Deriveringsregeln: \(D\,x^n=nx^{n-1}\)'
HOR = r'Horisontell tangent där \(f^{\prime}(x)=0\)'
TEC = r'Derivatans tecken: \(f^{\prime}(x)\gt0\) där \(f\) växer och \(f^{\prime}(x)\lt0\) där \(f\) avtar'
TL = r'Tangentens lutning: \(k=f^{\prime}(a)\)'
PQ = r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)'


def d(f, a, h=1e-6):
    return (f(a + h) - f(a - h)) / (2 * h)


def nara(a, b, e=1e-6):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    nara(d(lambda x: 4 * x * x + 2 * x, -0.25), 0)
    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=4x^2+2x\). Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(POT, mt(r'f^{\prime}(x)=8x+2')),
       li('Lös ekvationen', al(r'8x+2=0', r'x=-\frac28=-0{,}25'))],
      r'\(x=-0{,}25\)', 'Derivera först. Då får du en förstagradsekvation.', -0.25)

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-75x\). Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(POT, mt(r'f^{\prime}(x)=3x^2-75')),
       li('Lös ekvationen', al(r'3x^2=75', r'x^2=25', r'x=\pm5'))],
      r'\(x=-5\) eller \(x=5\)', 'Derivera och lös x² = något. Glöm inte den negativa lösningen.', [-5, 5], mangd='x')

    K(FT, 1, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=5-x\). Är \(f\) växande eller avtagande när \(x=2\)?'),
      [li(TEC, mt(r'f^{\prime}(2)=5-2=3\gt0')),
       li('Slutsats', p('Derivatan är positiv, så funktionen är växande när x = 2.'))],
      'Växande', 'Sätt in x = 2 i derivatan. Vilket tecken får du?', 'Växande',
      alt=[('Avtagande', 'Derivatan är 3, som är positivt, och då växer funktionen.'), ('Växande', None),
           ('Varken växande eller avtagande', 'Det gäller bara när derivatan är 0.')],
      formaga=('begrepp',))

    K(FE, 1, p(r'Bestäm lutningen för tangenten till \(f(x)=x^3+2x\) i punkten där \(x=-2\).'),
      [li(POT, mt(r'f^{\prime}(x)=3x^2+2')),
       li(TL, mt(r'f^{\prime}(-2)=3\cdot(-2)^2+2=12+2=14'))],
      'Lutningen är 14.', 'Derivera och sätt in x = −2. Tänk på att (−2)² är positivt.', 14)

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=0{,}5x^2-3x\). Var har grafen lutningen 7?'),
      [li(POT, mt(r'f^{\prime}(x)=x-3')),
       li('Sätt derivatan lika med 7', al(r'x-3=7', r'x=10'))],
      r'Där \(x=10\).', 'Lutningen är derivatans värde. Lös f′(x) = 7.', 10)

    s = gr([(lambda x: 0.5 * x + 1, BLA, -4, 4)], -4, 4, -2, 3, range(-4, 5), range(-2, 4),
           'Grafen till derivatan f′ är en rät linje som skär x-axeln i x = −2 och y-axeln i y = 1.',
           texter=[(1.2, 2.6, "y = f′(x)", BLA), (-1.82, -0.42, '−2', '#333')], W=340, H=240)
    K(FT, 1, p(r'Figuren visar grafen till derivatan \(f^{\prime}\), inte till \(f\).') + s + p(r'Inom vilket intervall är \(f\) växande?'),
      [li(TEC, p(r'Läs av var grafen till \(f^{\prime}\) ligger ovanför \(x\)-axeln.')),
       li('Avläsning', p(r'Linjen ligger ovanför \(x\)-axeln när \(x\gt-2\).'))],
      r'\(f\) är växande när \(x\gt-2\).', 'f växer där derivatan är positiv. Var ligger linjen ovanför x-axeln?', r'\(x\gt-2\)',
      alt=[(r'\(x\lt-2\)', 'Där ligger linjen under x-axeln, så derivatan är negativ.'), (r'\(x\gt-2\)', None),
           (r'\(x\gt0\)', 'Derivatan är positiv redan från x = −2.'),
           ('För alla x', 'Linjen stiger, men derivatan är negativ till vänster om x = −2.')],
      formaga=('begrepp',))

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+bx\) och \(f^{\prime}(-1)=5\). Bestäm \(b\).'),
      [li(POT, mt(r'f^{\prime}(x)=2x+b')),
       li(r'Sätt in \(x=-1\)', al(r'-2+b=5', r'b=7'))],
      r'\(b=7\)', 'Derivera med b kvar som en konstant. Sätt sedan in x = −1.', 7)

    K(FE, 1, p(r'Kostnaden för att tillverka \(x\) väskor är \(K(x)=200+15x+0{,}1x^2\) kronor. Bestäm \(K^{\prime}(50)\) och tolka svaret.'),
      [li(POT, mt(r'K^{\prime}(x)=15+0{,}2x')),
       li('Sätt in', mt(r'K^{\prime}(50)=15+10=25')),
       li('Tolkning', p('När 50 väskor tillverkas ökar kostnaden med cirka 25 kr per extra väska.'))],
      r'\(K^{\prime}(50)=25\) kr per väska', 'Derivatan av en konstant är 0.', 25, enhet='kr', formaga=('procedur', 'modellering'))

    K(FE, 1, p(r'Ett föremål rör sig så att sträckan efter \(t\) sekunder är \(s(t)=2t^3-t^2\) meter. Bestäm hastigheten när \(t=2\).'),
      [li(r'Hastigheten är derivatan: \(v(t)=s^{\prime}(t)\)', mt(r's^{\prime}(t)=6t^2-2t')),
       li('Sätt in', mt(r's^{\prime}(2)=24-4=20'))],
      'Hastigheten är 20 m/s.', 'Derivera s(t) term för term.', 20, enhet='m/s', formaga=('procedur', 'modellering'))

    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+5x\). Var har grafen en horisontell tangent?'),
      [li(HOR, mt(r'f^{\prime}(x)=2x+5')),
       li('Lös ekvationen', al(r'2x+5=0', r'x=-2{,}5'))],
      r'Där \(x=-2{,}5\).', 'Derivera och sätt derivatan lika med 0.', -2.5)

    K(FP, 1, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2+x\). Tangenten i punkten där \(x=1\) har lutningen 6. Bestäm \(a\).'),
      [li(POT, mt(r'f^{\prime}(x)=2ax+1')),
       li(TL, al(r'2a+1=6', r'a=2{,}5'))],
      r'\(a=2{,}5\)', 'Derivera och sätt in x = 1. Lutningen ska bli 6.', 2.5)

    nara(d(lambda x: 6 * x - x ** 3, math.sqrt(2)), 0)
    K(FE, 1, p(r'För funktionen \(f\) gäller att \(f(x)=6x-x^3\). Bestäm \(x\)-värdena där grafen har horisontell tangent.'),
      [li(HOR, mt(r'f^{\prime}(x)=6-3x^2')),
       li('Lös ekvationen', al(r'3x^2=6', r'x^2=2', r'x=\pm\sqrt2\approx\pm1{,}41'))],
      r'\(x=-\sqrt2\) eller \(x=\sqrt2\)', 'Lös 6 − 3x² = 0. Svaret är inte ett heltal.', [-math.sqrt(2), math.sqrt(2)], mangd='x', tol=0.005, mr=True)

    # ================================================================== nivå 2
    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-9x^2+5\). Lös ekvationen \(f^{\prime}(x)=0\).'),
      [li(POT, mt(r'f^{\prime}(x)=3x^2-18x')),
       li('Bryt ut 3x', al(r'3x(x-6)=0', r'x=0\ \text{eller}\ x=6'))],
      r'\(x=0\) eller \(x=6\)', 'Derivatan saknar konstantterm. Bryt ut x.', [0, 6], mangd='x')

    K(FE, 2, p(r'För funktionen \(f\) gäller att \(f(x)=2x^3-3x^2-12x\). Bestäm de \(x\)-värden där grafen har horisontell tangent.'),
      [li(HOR, mt(r'f^{\prime}(x)=6x^2-6x-12')),
       li('Dela med 6 och lös med pq-formeln', al(r'x^2-x-2=0', r'x=\frac12\pm\sqrt{\frac14+2}=\frac12\pm\frac32')),
       li('Lösningar', mt(r'x=-1\ \text{eller}\ x=2'))],
      r'\(x=-1\) eller \(x=2\)', 'Sätt f′(x) = 0 och dela med 6 innan du använder pq-formeln.', [-1, 2], mangd='x')

    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f^{\prime}(x)=x^2-2x-8\). För vilka \(x\) är \(f\) avtagande?'),
      [li(TEC, p(r'Sök var \(f^{\prime}(x)\lt0\).')),
       li('Nollställen med pq-formeln', al(r'x=1\pm\sqrt{1+8}=1\pm3', r'x=-2\ \text{eller}\ x=4')),
       li('Tecken', p(r'Grafen till \(f^{\prime}\) är en parabel med positiv \(x^2\)-term. Den ligger under \(x\)-axeln mellan nollställena.'))],
      r'\(f\) är avtagande när \(-2\lt x\lt4\).', 'Bestäm nollställena till derivatan. Var är derivatan negativ?', r'\(-2\lt x\lt4\)',
      alt=[(r'\(x\lt-2\) eller \(x\gt4\)', 'Där är derivatan positiv, så funktionen växer.'), (r'\(-2\lt x\lt4\)', None),
           (r'\(x\lt4\)', 'För x < −2 är derivatan positiv.'), (r'\(-4\lt x\lt2\)', 'Kontrollera tecknen i nollställena: x = −2 och x = 4.')],
      formaga=('procedur', 'begrepp'))

    K(FE, 2, p(r'Bestäm \(x\)-koordinaterna för de punkter på kurvan \(y=x^3\) där tangenten har lutningen 9.'),
      [li(POT, mt(r'y^{\prime}=3x^2')),
       li(TL, al(r'3x^2=9', r'x^2=3', r'x=\pm\sqrt3\approx\pm1{,}73'))],
      r'\(x=-\sqrt3\) eller \(x=\sqrt3\)', 'Sätt derivatan lika med 9. Hur många lösningar har x² = 3?', [-math.sqrt(3), math.sqrt(3)],
      mangd='x', tol=0.005, mr=True)

    K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+ax^2+2\). Grafen har en horisontell tangent där \(x=3\). Bestäm \(a\).'),
      [li(HOR, mt(r'f^{\prime}(x)=3x^2+2ax')),
       li(r'Sätt in \(x=3\)', al(r'27+6a=0', r'a=-4{,}5'))],
      r'\(a=-4{,}5\)', 'Derivatan ska vara 0 när x = 3.', -4.5)

    K(FE, 2, p(r'En boll kastas uppåt. Höjden är \(h(t)=1{,}5+14t-5t^2\) meter efter \(t\) sekunder. När är bollen högst upp?'),
      [li(r'Högst upp är hastigheten 0: \(h^{\prime}(t)=0\)', mt(r'h^{\prime}(t)=14-10t')),
       li('Lös ekvationen', al(r'14-10t=0', r't=1{,}4'))],
      r'Efter \(1{,}4\) s.', 'Vad är bollens hastighet i den högsta punkten?', 1.4, enhet='s', formaga=('procedur', 'modellering'))

    K(FE, 2, p(r'För vilka \(x\) har kurvorna \(y=x^3\) och \(y=48x\) samma lutning?'),
      [li(POT, al(r'D\,x^3=3x^2', r'D\,48x=48')),
       li('Sätt lutningarna lika', al(r'3x^2=48', r'x^2=16', r'x=\pm4'))],
      r'\(x=-4\) eller \(x=4\)', 'Derivera båda funktionerna och sätt derivatorna lika.', [-4, 4], mangd='x')

    fp20 = lambda x: 0.5 * (x + 3) * (x - 1)  # noqa: E731
    s = gr([(fp20, BLA, -5, 3)], -5, 3, -3, 6, range(-5, 4), range(-3, 7),
           'Grafen till derivatan f′ är en parabel som skär x-axeln i x = −3 och x = 1.',
           texter=[(1.6, 4.6, "y = f′(x)", BLA), (-3.38, -0.5, '−3', '#333'), (1.18, -0.5, '1', '#333')], W=340, H=300)
    K(FT, 2, p(r'Figuren visar grafen till derivatan \(f^{\prime}\), inte till \(f\).') + s
      + p(r'För vilka \(x\) har grafen till \(f\) horisontell tangent?'),
      [li(HOR, p(r'Läs av nollställena till \(f^{\prime}\), där grafen till \(f^{\prime}\) skär \(x\)-axeln.')),
       li('Avläsning', p(r'\(x=-3\) och \(x=1\).'))],
      r'\(x=-3\) och \(x=1\)', 'Horisontell tangent betyder att f′(x) = 0. Var är grafen i figuren noll?', [-3, 1], mangd='x',
      formaga=('begrepp',))

    ordnad(K(FP, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^3+bx\). Grafen har en horisontell tangent i punkten \((1,\,-4)\). Bestäm \(a\) och \(b\).'),
             [li(HOR, al(r'f^{\prime}(x)=3ax^2+b', r'f^{\prime}(1)=3a+b=0')),
              li('Punkten ligger på grafen', mt(r'f(1)=a+b=-4')),
              li('Lös ekvationssystemet', al(r'(3a+b)-(a+b)=0-(-4)', r'2a=4,\quad a=2', r'b=-4-2=-6'))],
             r'\(a=2\) och \(b=-6\)', 'Du får två ekvationer: en från f′(1) = 0 och en från f(1) = −4.', [2, -6],
             formaga=('procedur', 'problemlösning')), [2, -6], ['a', 'b'])

    ordnad(K(FE, 2, p(r'I vilken punkt på kurvan \(y=x^2-4x+1\) är tangenten parallell med linjen \(y=2x+5\)?'),
             [li('Parallella linjer har samma lutning', p('Tangenten ska ha lutningen 2.')),
              li(TL, al(r'y^{\prime}=2x-4=2', r'x=3')),
              li('y-koordinaten', mt(r'y=9-12+1=-2'))],
             r'I punkten \((3,\,-2)\).', 'Vilken lutning har linjen y = 2x + 5? Var har kurvan samma lutning?', [3, -2],
             formaga=('procedur', 'begrepp')), [3, -2], ['x', 'y'])

    # ================================================================== nivå 3
    ordnad(K(FT, 3, p(r'För vilka \(x\) är funktionen \(f(x)=x^3+3x^2-24x\) avtagande? Ange gränserna för intervallet.'),
             [li(TEC, mt(r'f^{\prime}(x)=3x^2+6x-24=3(x^2+2x-8)')),
              li('Nollställen med pq-formeln', al(r'x=-1\pm\sqrt{1+8}=-1\pm3', r'x=-4\ \text{eller}\ x=2')),
              li('Tecken', p(r'Derivatan är en parabel med positiv \(x^2\)-term och är negativ mellan nollställena.'))],
             r'\(f\) är avtagande när \(-4\le x\le2\).', 'Bestäm nollställena till derivatan. Var är den negativ?', [-4, 2],
             formaga=('procedur', 'begrepp')), [-4, 2], ['undre gräns', 'övre gräns'])

    K(FP, 3, p(r'Linjen \(y=14x+k\) är en tangent till kurvan \(y=x^3+2x\). Bestäm alla möjliga värden på \(k\).'),
      [li(TL + ', här 14', al(r'y^{\prime}=3x^2+2=14', r'x^2=4,\quad x=\pm2')),
       li(r'Tangeringspunkterna', al(r'x=2:\ y=8+4=12', r'x=-2:\ y=-8-4=-12')),
       li(r'Linjen går genom punkten', al(r'12=28+k\Rightarrow k=-16', r'-12=-28+k\Rightarrow k=16'))],
      r'\(k=-16\) eller \(k=16\)', 'Bestäm först var kurvan har lutningen 14. Linjen ska gå genom tangeringspunkten.', [-16, 16], mangd='k',
      formaga=('problemlösning', 'procedur'))

    K(FP, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-kx\). Funktionen är avtagande precis när \(-3\le x\le3\). Bestäm \(k\).'),
      [li(TEC, mt(r'f^{\prime}(x)=3x^2-k')),
       li(r'Derivatan är noll i gränserna \(x=\pm3\)', al(r'3\cdot9-k=0', r'k=27')),
       li('Kontroll', p(r'\(f^{\prime}(x)=3x^2-27=3(x-3)(x+3)\) är negativ mellan \(-3\) och \(3\).'))],
      r'\(k=27\)', 'I intervallets gränser byter derivatan tecken. Vad är derivatan där?', 27, formaga=('problemlösning', 'procedur'))

    K(FE, 3, p(r'Ett företag säljer \(x\) lampor i veckan. Vinsten är \(V(x)=-0{,}02x^2+12x-500\) kronor. Vid vilket antal sålda lampor slutar vinsten att öka?'),
      [li(r'Vinsten slutar öka där \(V^{\prime}(x)=0\)', mt(r'V^{\prime}(x)=-0{,}04x+12')),
       li('Lös ekvationen', al(r'-0{,}04x+12=0', r'x=\frac{12}{0{,}04}=300')),
       li('Tolkning', p('För x < 300 är derivatan positiv och vinsten ökar. Efter 300 lampor minskar vinsten.'))],
      'Vid 300 lampor.', 'Vinsten ökar så länge derivatan är positiv. När blir den 0?', 300, formaga=('procedur', 'modellering'))

    K(FE, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-3x\). Tangenten i punkten där \(x=a\), \(a\gt0\), har lutningen 24. Bestäm \(f(a)\).'),
      [li(TL, al(r'f^{\prime}(x)=3x^2-3', r'3a^2-3=24', r'a^2=9,\quad a=3\quad(a\gt0)')),
       li('Funktionsvärdet', mt(r'f(3)=27-9=18'))],
      r'\(f(a)=18\)', 'Bestäm först a ur lutningen. Sätt sedan in a i f(x), inte i f′(x).', 18, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    ordnad(K(FP, 4, p(r'Funktionen \(f(x)=x^3+ax^2+bx+c\) har horisontella tangenter där \(x=1\) och \(x=3\), och \(f(0)=2\). Bestäm \(a\), \(b\) och \(c\).'),
             [li(HOR + r' i \(x=1\) och \(x=3\)', p(r'Derivatan är en andragradsfunktion med nollställena 1 och 3, och \(x^2\)-termen är \(3x^2\).'),
                 mt(r'f^{\prime}(x)=3(x-1)(x-3)=3x^2-12x+9')),
              li(POT, mt(r'f^{\prime}(x)=3x^2+2ax+b')),
              li('Jämför koefficienterna', al(r'2a=-12,\quad a=-6', r'b=9')),
              li(r'\(f(0)=c\)', mt(r'c=2'))],
             r'\(a=-6\), \(b=9\) och \(c=2\)', 'Skriv derivatan med nollställena 1 och 3. Vilken koefficient måste x² ha?', [-6, 9, 2],
             formaga=('problemlösning', 'procedur')), [-6, 9, 2], ['a', 'b', 'c'])

    K(FP, 4, p(r'Två linjer genom origo tangerar kurvan \(y=x^2+9\). Bestäm linjernas lutningar.'),
      [li(r'Linjen \(y=kx\) och kurvan har exakt en gemensam punkt', mt(r'x^2+9=kx\iff x^2-kx+9=0')),
       li(PQ + ': en lösning när roten är 0', al(r'\left(\frac k2\right)^2-9=0', r'k^2=36,\quad k=\pm6')),
       li('Kontroll med derivatan', p(r'För \(k=6\) är tangeringspunkten \(x=3\), och \(y^{\prime}(3)=2\cdot3=6\).'))],
      r'\(k=-6\) eller \(k=6\)', 'Sätt x² + 9 = kx. När har ekvationen bara en lösning?', [-6, 6], mangd='k', formaga=('problemlösning',))

    K(FP, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+ax^2+12x\). Bestäm det största värdet på \(a\) som gör \(f\) växande för alla \(x\).'),
      [li(TEC, mt(r'f^{\prime}(x)=3x^2+2ax+12\ge0\ \text{för alla}\ x')),
       li('Derivatan får högst ha en dubbelrot', al(r'x^2+\frac{2a}{3}x+4=0', r'\left(\frac a3\right)^2-4\le0', r'a^2\le36')),
       li('Störst värde', mt(r'-6\le a\le6\quad\Rightarrow\quad a=6'))],
      r'\(a=6\)', 'f växer överallt om derivatan aldrig blir negativ. När har en andragradsfunktion högst ett nollställe?', 6,
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 5
    K(FP, 5, p(r'Två tangenter till kurvan \(y=x^2\) går genom punkten \((1,\,-3)\), som ligger under kurvan. Bestäm tangenternas lutningar.'),
      [li(r'En tangent i punkten \((a,\,a^2)\) har lutningen \(2a\)', mt(r'y=a^2+2a(x-a)')),
       li(r'Tangenten går genom \((1,\,-3)\)', al(r'-3=a^2+2a(1-a)', r'-3=2a-a^2', r'a^2-2a-3=0')),
       li('Lös med pq-formeln', al(r'a=1\pm\sqrt{1+3}=1\pm2', r'a=-1\ \text{eller}\ a=3')),
       li('Lutningarna', p(r'\(k=2a\), så \(k=-2\) eller \(k=6\).'))],
      r'Lutningarna är \(-2\) och \(6\).', 'Kalla tangeringspunkten (a, a²). Skriv tangentens ekvation och kräv att den går genom (1, −3).', [-2, 6],
      mangd='k', formaga=('problemlösning', 'resonemang'))

    ordnad(K(FP, 5, p(r'Ekvationen \(x^3-3x^2+k=0\) har tre olika reella lösningar precis när \(k\) ligger mellan två tal. Bestäm talen.'),
             [li(HOR, al(r'f(x)=x^3-3x^2+k', r'f^{\prime}(x)=3x^2-6x=3x(x-2)')),
              li('Grafens toppunkt och bottenpunkt', al(r'f(0)=k', r'f(2)=8-12+k=k-4')),
              li('Tre skärningar med x-axeln', p(r'Grafen måste ha toppunkten ovanför \(x\)-axeln och bottenpunkten under: \(k\gt0\) och \(k-4\lt0\).'),
                 mt(r'0\lt k\lt4'))],
             r'\(0\lt k\lt4\)', 'Grafen har en topp och en botten. Var måste de ligga för att grafen ska skära x-axeln tre gånger?', [0, 4],
             formaga=('problemlösning', 'resonemang')), [0, 4], ['undre gräns', 'övre gräns'])


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
