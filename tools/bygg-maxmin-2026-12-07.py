"""Max och min: mängdträning 7 december 2026 (Ma3, mato1 kap 3). Användaren vill ha mycket träning på max- och
minvärden och max- och minpunkter. Nivå 1 är tunn i de här områdena (storsta_minsta 11, fler_extremvarde 1,
extremvarde_modellering 2), och de befintliga nivå 1-korten i storsta_minsta är nästan bara vertexform.

  extrempunkter            6 kort  koordinater för max/min (graf, given derivata, polynom, terrassfälla)
  storsta_minsta           7 kort  graf på intervall, växande funktion, teckentabell, ändpunkter, värdemängd
  fler_extremvarde         5 kort  vinst, kast, temperatur, intäkt minus kostnad, koncentration på intervall
  extremvarde_modellering  6 kort  rektangel, inhägnad, låda, effekt, biljettpris, rektangel under en linje

Nivå 1/2/3 = 10/10/4. Alla svar räknas om här. Logg: agent/MAXMIN_2026-12-07.md.

  python tools/bygg-maxmin-2026-12-07.py [--skriv]
"""
import importlib.util
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA, ORA, GRA, INK, ROD  # noqa: E402

TILLAGD = 'max och min 2026-12-07'
K3B = ['1b', '1c']
DER = r'Derivera term för term: \(D(x^n)=nx^{n-1}\)'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def kort(omr, fam, tn, t, steg, svar, led, ratt, ordnad=None, **k):
    if ordnad:
        q = O.kort(omr, 3, K3B, fam, tn, t, steg, svar, led, ratt, mangd='x', **k)
        q.update(svarsstruktur='ordnad', svarEtiketter=list(ordnad))
    else:
        q = O.kort(omr, 3, K3B, fam, tn, t, steg, svar, led, ratt, **k)
    q['tillagd'] = TILLAGD
    return q


def graf(f, x0, x1, y0, y1, xt, yt, label, punkter=(), a=None, b=None, ylabel='y'):
    P = Plot(x0, x1, y0, y1, W=380, H=280)
    P.axlar(xt=xt, yt=yt, ylabel=ylabel)
    P.kurva(f, a, b)
    for x, y in punkter:
        P.punkt(x, y)
    return P, P.svg(label)


def ta(v):
    """Exakt tal i LaTeX med decimalkomma."""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f'{float(v):.10g}'.replace('.', '{,}')


def bygg():
    U = []
    A = U.append
    # =========================================================================== extrempunkter
    E, FB, FTP = 'extrempunkter', 'Bestämma extrempunkter', 'Terrasspunkter'

    f = lambda x: x ** 3 - 3 * x + 1
    assert f(-1) == 3 and f(1) == -1
    _, svg = graf(f, -3, 3, -3, 5, range(-3, 4), range(-3, 6), 'Grafen till en tredjegradsfunktion med en topp och en dal',
                  punkter=[(-1, 3), (1, -1)])
    A(kort(E, FB, 1, p(r'Figuren visar grafen till \(f(x)=x^3-3x+1\).') + svg
           + p('Vilka koordinater har grafens maximipunkt?'),
           [li('Maximipunkten är toppen på grafen, där grafen slutar stiga och börjar sjunka',
               p(r'Toppen ligger där \(x=-1\) och \(y=3\).')),
            li(r'Kontrollera med funktionen: \(f(-1)=(-1)^3-3\cdot(-1)+1\)', mt(r'f(-1)=-1+3+1=3'))],
           r'Maximipunkten är \((-1,\,3)\).',
           'Leta upp den högsta punkten i närheten där grafen vänder. Läs av x-värdet först och sedan y-värdet.',
           [-1, 3], ordnad=['x', 'y'], mr=False))

    A(kort(E, FB, 1, p(r"För en funktion gäller att \(f'(x)=2x-6\) och att \(f(3)=-4\).")
           + p('Grafen har en minimipunkt. Vilka koordinater har den?'),
           [li(r"I en minimipunkt är derivatan noll: \(f'(x)=0\)", al('2x-6=0', 'x=3')),
            li(r'y-koordinaten är funktionsvärdet där: \(f(3)\)', mt('f(3)=-4'))],
           r'Minimipunkten är \((3,\,-4)\).',
           'Lös 2x − 6 = 0. Funktionsvärdet i den punkten står redan i uppgiften.', [3, -4], ordnad=['x', 'y'], mr=False))

    f = lambda x: x * x - 4 * x + 7
    assert f(2) == 3
    A(kort(E, FB, 1, p(r'Funktionen \(f(x)=x^2-4x+7\) har en minimipunkt.') + p('Vilka koordinater har minimipunkten?'),
           [li(DER, mt("f'(x)=2x-4")),
            li(r"Minimipunkten ligger där \(f'(x)=0\)", al('2x-4=0', 'x=2')),
            li(r'Sätt in \(x=2\) i \(f(x)\)', mt(r'f(2)=2^2-4\cdot2+7=4-8+7=3'))],
           r'Minimipunkten är \((2,\,3)\).', 'Derivera och lös f′(x) = 0. Sätt sedan in x-värdet i f(x), inte i derivatan.',
           [2, 3], ordnad=['x', 'y'], mr=False))

    f = lambda x: x ** 3 - 12 * x
    assert f(-2) == 16 and f(2) == -16
    A(kort(E, FB, 2, p(r'Vilka koordinater har maximipunkten till \(f(x)=x^3-12x\)?'),
           [li(DER, mt("f'(x)=3x^2-12")),
            li(r"Lös \(f'(x)=0\)", al('3x^2=12', 'x^2=4', r'x=\pm2')),
            li(r'Teckenbyte från + till − ger maximipunkt: pröva \(x=-3\), \(x=0\) och \(x=3\)',
               al(r"f'(-3)=15\gt 0", r"f'(0)=-12\lt 0", r"f'(3)=15\gt 0"),
               p(r'Derivatan byter från + till − där \(x=-2\). Där ligger maximipunkten.')),
            li(r'Sätt in \(x=-2\) i \(f(x)\)', mt(r'f(-2)=(-2)^3-12\cdot(-2)=-8+24=16'))],
           r'Maximipunkten är \((-2,\,16)\).',
           'Derivatan har två nollställen. Gör en teckentabell för att se vilket av dem som ger maximipunkten.',
           [-2, 16], ordnad=['x', 'y'], mr=False))

    f = lambda x: -x ** 3 + 3 * x * x + 2
    assert f(0) == 2 and f(2) == 6
    A(kort(E, FB, 2, p(r'Vilka koordinater har minimipunkten till \(f(x)=-x^3+3x^2+2\)?'),
           [li(DER, mt("f'(x)=-3x^2+6x")),
            li(r"Bryt ut \(-3x\) och lös \(f'(x)=0\)", al('-3x(x-2)=0', r'x=0\quad\text{eller}\quad x=2')),
            li(r'Teckenbyte från − till + ger minimipunkt: pröva \(x=-1\), \(x=1\) och \(x=3\)',
               al(r"f'(-1)=-9\lt 0", r"f'(1)=3\gt 0", r"f'(3)=-9\lt 0"),
               p(r'Derivatan byter från − till + där \(x=0\). Där ligger minimipunkten.')),
            li(r'Sätt in \(x=0\) i \(f(x)\)', mt(r'f(0)=0+0+2=2'))],
           r'Minimipunkten är \((0,\,2)\).',
           'Tänk på minustecknet framför x³. Vid vilket av derivatans nollställen går grafen från att sjunka till att stiga?',
           [0, 2], ordnad=['x', 'y'], mr=False))

    f = lambda x: Fr(x) ** 4 - 2 * Fr(x) ** 3
    assert f(Fr(3, 2)) == Fr(-27, 16)
    A(kort(E, FTP, 3, p(r'Funktionen \(f(x)=x^4-2x^3\) har en extrempunkt och en terrasspunkt.')
           + p('Vilka koordinater har extrempunkten?'),
           [li(DER, mt("f'(x)=4x^3-6x^2")),
            li(r"Bryt ut \(2x^2\) och lös \(f'(x)=0\)", al('2x^2(2x-3)=0', r'x=0\quad\text{eller}\quad x=1{,}5')),
            li(r'Faktorn \(2x^2\) byter inte tecken: pröva \(x=-1\), \(x=1\) och \(x=2\)',
               al(r"f'(-1)=-10\lt 0", r"f'(1)=-2\lt 0", r"f'(2)=8\gt 0"),
               p(r'Där \(x=0\) är derivatan negativ på båda sidor, så det är terrasspunkten. Där \(x=1{,}5\) byter '
                 r'derivatan från − till +, så det är en minimipunkt.')),
            li(r'Sätt in \(x=1{,}5\) i \(f(x)\)', mt(r'f(1{,}5)=1{,}5^4-2\cdot1{,}5^3=5{,}0625-6{,}75=-1{,}6875'))],
           r'Extrempunkten är minimipunkten \((1{,}5;\,-1{,}6875)\).',
           'Derivatan har två nollställen. Ta reda på vilket som är terrasspunkten genom att se om derivatan byter tecken.',
           [1.5, -1.6875], ordnad=['x', 'y'], mr=True, tol=1e-9, formaga=('procedur', 'begrepp')))

    # =========================================================================== storsta_minsta
    S, FI, FV = 'storsta_minsta', 'Största och minsta värde på ett intervall', 'Extremvärden och värdemängd'

    f = lambda x: x * x - 4 * x + 3
    assert (f(0), f(2), f(5)) == (3, -1, 8)
    _, svg = graf(f, -1, 6, -2, 9, range(-1, 7), range(-2, 10), 'Grafen till en parabel ritad bara mellan x = 0 och x = 5',
                  punkter=[(0, 3), (5, 8)], a=0, b=5)
    A(kort(S, FI, 1, p(r'Figuren visar grafen till \(f(x)\) när \(0\le x\le5\).') + svg
           + p('Vilket är funktionens största och minsta värde i intervallet?'),
           [li(r'Största värdet är den högsta punkten på grafen: \(f(5)=8\)',
               p(r'Grafen är högst i ändpunkten där \(x=5\). Där är \(y=8\).')),
            li('Minsta värdet är den lägsta punkten, här parabelns dal',
               p(r'Dalen ligger där \(x=2\). Där är \(y=-1\).'))],
           r'Största värdet är 8 och minsta värdet är \(-1\).',
           'Titta på hela den ritade grafen, även ändpunkterna. Funktionsvärdet är y-värdet, inte x-värdet.',
           [8, -1], ordnad=['största värde', 'minsta värde'], mr=False))

    f = lambda x: x ** 3 + x
    assert f(4) == 68
    A(kort(S, FI, 1, p(r'Funktionen \(f(x)=x^3+x\) är växande för alla \(x\).')
           + p(r'Vilket är funktionens största värde i intervallet \(1\le x\le4\)?'),
           [li('En växande funktion får större värden ju större x är',
               p(r'Därför är funktionsvärdet störst i intervallets högra ändpunkt \(x=4\).')),
            li(r'Sätt in \(x=4\): \(f(4)=4^3+4\)', mt('f(4)=64+4=68'))],
           'Största värdet är 68.', 'När funktionen bara växer finns det ingen topp inne i intervallet. Var blir värdet störst då?',
           68, mr=False))

    tab = ('<table class="data" style="width:100%;max-width:320px"><thead><tr><th scope="col">\\(x\\)</th><th></th>'
           '<th scope="col">\\(2\\)</th><th></th></tr></thead><tbody>'
           '<tr><td>\\(f\\,\'(x)\\)</td><td>\\(-\\)</td><td>\\(0\\)</td><td>\\(+\\)</td></tr>'
           '<tr><td>\\(f(x)\\)</td><td>↘</td><td>\\(-5\\)</td><td>↗</td></tr></tbody></table>')
    A(kort(S, FV, 1, p(r'Teckentabellen gäller en funktion \(f\) som är definierad för alla \(x\).') + tab
           + p('Vilket är funktionens minsta värde?'),
           [li(r'Derivatan byter från − till + där \(x=2\): minimipunkt',
               p(r'Funktionen avtar fram till \(x=2\) och växer sedan. Inget annat värde blir lägre.')),
            li(r'Läs av funktionsvärdet i tabellen: \(f(2)\)', mt('f(2)=-5'))],
           r'Minsta värdet är \(-5\).', 'Läs av var funktionen slutar avta och börjar växa. Vilket värde står där i raden för f(x)?',
           -5, mr=False))

    f = lambda x: x ** 3 - 3 * x * x
    assert (f(-1), f(0), f(2), f(4)) == (-4, 0, -4, 16)
    A(kort(S, FI, 2, p(r'Vilket är det största och det minsta värdet av \(f(x)=x^3-3x^2\) i intervallet \(-1\le x\le4\)?'),
           [li(DER, mt("f'(x)=3x^2-6x")),
            li(r"Bryt ut \(3x\) och lös \(f'(x)=0\)", al('3x(x-2)=0', r'x=0\quad\text{eller}\quad x=2'),
               p('Båda ligger i intervallet.')),
            li('Jämför funktionsvärdena i nollställena och i ändpunkterna',
               al(r'f(-1)=-1-3=-4', 'f(0)=0', 'f(2)=8-12=-4', 'f(4)=64-48=16'))],
           r'Största värdet är 16 och minsta värdet är \(-4\).',
           'Räkna ut f(x) både där derivatan är noll och i intervallets två ändpunkter. Jämför sedan alla värdena.',
           [16, -4], ordnad=['största värde', 'minsta värde'], mr=False))

    f = lambda x: 12 * x - x ** 3
    assert (f(0), f(2), f(3)) == (0, 16, 9)
    A(kort(S, FI, 2, p(r'Vilket är det största och det minsta värdet av \(f(x)=12x-x^3\) när \(0\le x\le3\)?'),
           [li(DER, mt("f'(x)=12-3x^2")),
            li(r"Lös \(f'(x)=0\)", al('3x^2=12', r'x=\pm2'), p(r'Bara \(x=2\) ligger i intervallet.')),
            li('Jämför med ändpunkterna', al('f(0)=0', 'f(2)=24-8=16', 'f(3)=36-27=9'))],
           'Största värdet är 16 och minsta värdet är 0.',
           'Derivatans negativa nollställe ligger utanför intervallet. Glöm inte ändpunkterna 0 och 3.',
           [16, 0], ordnad=['största värde', 'minsta värde'], mr=False))

    f = lambda x: x * x + 2 * x - 3
    assert (f(-3), f(-1), f(2)) == (0, -4, 5)
    A(kort(S, FV, 2, p(r'Funktionen \(f(x)=x^2+2x-3\) är definierad för \(-3\le x\le2\).')
           + p('Vilken värdemängd har funktionen? Ange minsta och största värde.'),
           [li(DER, mt("f'(x)=2x+2")),
            li(r"Lös \(f'(x)=0\)", al('2x+2=0', 'x=-1')),
            li('Jämför med ändpunkterna', al('f(-3)=9-6-3=0', 'f(-1)=1-2-3=-4', 'f(2)=4+4-3=5')),
            li(r'Värdemängden går från minsta till största värde: \(-4\le f(x)\le5\)',
               p('Funktionen är kontinuerlig, så den antar alla värden däremellan.'))],
           r'Värdemängden är \(-4\le f(x)\le5\).',
           'Värdemängden är alla y-värden funktionen får. Hitta det minsta och det största på intervallet.',
           [-4, 5], ordnad=['minsta värde', 'största värde'], mr=False))

    f = lambda x: x ** 4 - 8 * x * x + 3
    assert (f(-1), f(0), f(2), f(3)) == (-4, 3, -13, 12)
    A(kort(S, FI, 3, p(r'Vilket är det största och det minsta värdet av \(f(x)=x^4-8x^2+3\) i intervallet \(-1\le x\le3\)?'),
           [li(DER, mt("f'(x)=4x^3-16x")),
            li(r"Bryt ut \(4x\) och lös \(f'(x)=0\)", al('4x(x^2-4)=0', r'x=0\quad\text{eller}\quad x=\pm2'),
               p(r'\(x=-2\) ligger utanför intervallet.')),
            li('Jämför funktionsvärdena i nollställena och i ändpunkterna',
               al('f(-1)=1-8+3=-4', 'f(0)=3', 'f(2)=16-32+3=-13', 'f(3)=81-72+3=12'))],
           r'Största värdet är 12 och minsta värdet är \(-13\).',
           'Ett av derivatans tre nollställen ligger utanför intervallet. Det lokala maximumet är inte nödvändigtvis det största värdet.',
           [12, -13], ordnad=['största värde', 'minsta värde'], mr=False, formaga=('procedur', 'begrepp')))

    # =========================================================================== fler_extremvarde
    F, FE, FM = 'fler_extremvarde', 'Ekonomisk optimering', 'Optimering i givna modeller'

    V = lambda x: -2 * x * x + 80 * x - 300
    assert max(range(0, 41), key=V) == 20
    A(kort(F, FE, 1, p(r'En butik får vinsten \(V(x)=-2x^2+80x-300\) kr när den säljer \(x\) varor. Derivatan är '
                       r"\(V'(x)=-4x+80\).") + p('Hur många varor ska butiken sälja för att vinsten ska bli så stor som möjligt?'),
           [li(r"Vinsten är störst där \(V'(x)=0\)", al('-4x+80=0', '4x=80', 'x=20')),
            li(r'Grafen till \(V\) är en parabel med negativ \(x^2\)-term', p('Den har en topp, så x = 20 ger största vinsten.'))],
           '20 varor.', 'Sätt derivatan lika med noll och lös ut x.', 20, enhet='varor', mr=False))

    h = lambda t: 20 * t - 5 * t * t
    assert h(2) == 20
    A(kort(F, FM, 1, p(r'En boll kastas uppåt. Höjden efter \(t\) sekunder är \(h(t)=20t-5t^2\) meter.')
           + p('Efter hur många sekunder är bollen som högst?'),
           [li(DER, mt("h'(t)=20-10t")),
            li(r"Bollen är högst när den slutar stiga: \(h'(t)=0\)", al('20-10t=0', 't=2'))],
           'Efter 2 s.', 'I toppen rör sig bollen varken uppåt eller nedåt. Vad är derivatan där?', 2, enhet='s', mr=False))

    T = lambda t: Fr(-1, 2) * t * t + 6 * t + 4
    assert T(6) == 22
    A(kort(F, FM, 2, p(r'Temperaturen en vårdag är \(T(t)=-0{,}5t^2+6t+4\) °C, där \(t\) är tiden i timmar efter kl. 6.')
           + p('Vilken är dagens högsta temperatur?'),
           [li(DER, mt("T'(t)=-t+6")),
            li(r"Lös \(T'(t)=0\)", al('-t+6=0', 't=6'), p('Det är kl. 12.')),
            li(r'Sätt in \(t=6\) i \(T(t)\)', mt(r'T(6)=-0{,}5\cdot36+36+4=-18+40=22'))],
           'Högsta temperaturen är 22 °C.', 'Hitta först tiden då temperaturen slutar stiga. Sätt sedan in den tiden i T(t).',
           22, enhet='°C', mr=False))

    vinst = lambda x: (200 * x - Fr(1, 2) * x * x) - (40 * x + 3000)
    assert vinst(160) == 9800
    A(kort(F, FE, 2, p(r'Ett företag får intäkten \(I(x)=200x-0{,}5x^2\) kr och har kostnaden \(K(x)=40x+3\,000\) kr '
                       r'när det tillverkar \(x\) enheter.') + p('Hur stor kan vinsten högst bli?'),
           [li(r'Vinst är intäkt minus kostnad: \(V(x)=I(x)-K(x)\)',
               mt(r'V(x)=200x-0{,}5x^2-40x-3\,000=-0{,}5x^2+160x-3\,000')),
            li(r"Lös \(V'(x)=0\)", al("V'(x)=-x+160=0", 'x=160')),
            li(r'Sätt in \(x=160\) i \(V(x)\)', mt(r'V(160)=-0{,}5\cdot25\,600+25\,600-3\,000=9\,800'))],
           'Den största vinsten är 9 800 kr.', 'Skriv först vinstfunktionen som intäkt minus kostnad. Var noga med minustecknet framför hela kostnaden.',
           9800, enhet='kr', mr=True, formaga=('procedur', 'modellering')))

    C = lambda t: t ** 3 - 12 * t * t + 36 * t
    assert (C(0), C(2), C(6), C(7)) == (0, 32, 0, 7)
    A(kort(F, FM, 3, p(r'Koncentrationen av ett läkemedel i blodet är \(C(t)=t^3-12t^2+36t\) mg/l, där \(t\) är tiden i '
                       r'timmar och \(0\le t\le7\).') + p('Vilken är den högsta koncentrationen under de sju timmarna?'),
           [li(DER, mt("C'(t)=3t^2-24t+36")),
            li('Dela med 3 och lös med ' + PQ, al('t^2-8t+12=0', r't=4\pm\sqrt{16-12}=4\pm2', r't_1=2,\quad t_2=6')),
            li('Jämför med intervallets ändpunkter', al('C(0)=0', 'C(2)=8-48+72=32', 'C(6)=216-432+216=0', 'C(7)=343-588+252=7'))],
           'Den högsta koncentrationen är 32 mg/l.',
           'Derivatan har två nollställen i intervallet. Jämför C(t) där och i ändpunkterna t = 0 och t = 7.',
           32, enhet='mg/l', mr=True, formaga=('procedur', 'modellering')))

    # =========================================================================== extremvarde_modellering
    M = 'extremvarde_modellering'
    FR, FL, FS, FEN, FK = ('Rektanglar och trianglar i figurer', 'Lådor, burkar och volymer', 'Stängsel och inhägnader',
                           'Energi och produktion', 'Kostnad, intäkt och vinst')

    rek = H.svg(300, 170, H.polygon([(60, 30), (250, 30), (250, 130), (60, 130)], fill='#eef4fa', stroke=INK, w=2)
                + H.tt(155, 152, 'x', 16, italic=True) + H.tt(272, 85, '10 − x', 15, 'middle'),
                'Rektangel med sidorna x och 10 minus x')
    A(kort(M, FR, 1, p(r'En rektangel har omkretsen 20 cm. Arean är \(A(x)=x(10-x)\) cm², där \(x\) är ena sidan.') + rek
           + p(r"Derivatan är \(A'(x)=10-2x\). För vilket värde på \(x\) blir arean störst?"),
           [li(r"Arean är störst där \(A'(x)=0\)", al('10-2x=0', 'x=5')),
            li('Kontroll: rektangeln blir en kvadrat', p(r'Sidorna blir \(5\) och \(10-5=5\) cm.'))],
           r'\(x=5\) cm.', 'Sätt derivatan lika med noll. Vilket x-värde får du?', 5, enhet='cm', mr=False))

    vagg = H.svg(320, 180, H.linje(30, 30, 290, 30, INK, 5) + H.tt(160, 22, 'vägg', 14)
                 + H.polygon([(80, 30), (80, 140), (240, 140), (240, 30)], stroke=ORA, w=3) + H.tt(66, 90, 'x', 16, italic=True)
                 + H.tt(254, 90, 'x', 16, italic=True) + H.tt(160, 162, '60 − 2x', 15),
                 'Inhägnad mot en vägg med två sidor x och en sida 60 minus 2x')
    A(kort(M, FS, 1, p(r'En hage byggs mot en vägg med 60 m stängsel. Arean är \(A(x)=x(60-2x)\) m².') + vagg
           + p(r'För vilket värde på \(x\) blir arean störst?'),
           [li(r'Multiplicera in och derivera: \(A(x)=60x-2x^2\)', mt("A'(x)=60-4x")),
            li(r"Arean är störst där \(A'(x)=0\)", al('60-4x=0', 'x=15'))],
           r'\(x=15\) m.', 'Multiplicera först in x i parentesen så att du kan derivera term för term.', 15, enhet='m', mr=False))

    Vl = lambda x: x * (12 - 2 * x) ** 2
    assert max(range(0, 7), key=Vl) == 2 and Vl(2) == 128
    A(kort(M, FL, 2, p(r'Från en kvadratisk plåt med sidan 12 cm klipps lika stora kvadrater med sidan \(x\) cm bort i hörnen. '
                       r'Kanterna viks upp till en öppen låda med volymen \(V(x)=x(12-2x)^2\) cm³.')
           + p(r"Derivatan är \(V'(x)=12x^2-96x+144\). För vilket \(x\) blir volymen störst?"),
           [li(r"Dela \(V'(x)=0\) med 12 och lös med " + PQ,
               al('x^2-8x+12=0', r'x=4\pm\sqrt{16-12}=4\pm2', r'x_1=2,\quad x_2=6')),
            li(r'Välj den lösning som ger en låda: \(0\lt x\lt 6\)',
               p(r'När \(x=6\) är botten \(12-2\cdot6=0\) cm bred, så volymen är 0.'),
               mt(r'V(2)=2\cdot8^2=128\text{ cm}^3'))],
           r'\(x=2\) cm.', 'Dela derivatan med 12 innan du använder pq-formeln. Kan båda lösningarna ge en låda?',
           2, enhet='cm', mr=False, formaga=('procedur', 'modellering')))

    P_ = lambda I: 12 * I - 2 * I * I
    assert P_(3) == 18
    A(kort(M, FEN, 2, p(r'Ett batteri ger effekten \(P(I)=12I-2I^2\) W när strömmen är \(I\) A.')
           + p('Hur stor är den största effekten batteriet kan ge?'),
           [li(DER, mt("P'(I)=12-4I")),
            li(r"Lös \(P'(I)=0\)", al('12-4I=0', 'I=3')),
            li(r'Sätt in \(I=3\) i \(P(I)\)', mt(r'P(3)=12\cdot3-2\cdot3^2=36-18=18'))],
           'Den största effekten är 18 W.', 'Variabeln heter I i stället för x. Derivera med avseende på I och sätt in svaret i P(I).',
           18, enhet='W', mr=False))

    Ib = lambda q: q * (600 - 4 * q)
    assert max(range(0, 151), key=Ib) == 75
    A(kort(M, FK, 2, p(r'En teater säljer \(600-4p\) biljetter när priset är \(p\) kr per biljett.')
           + p('Vilket biljettpris ger störst intäkt?'),
           [li(r'Intäkt är pris gånger antal: \(I(p)=p(600-4p)\)', mt(r'I(p)=600p-4p^2')),
            li(r"Lös \(I'(p)=0\)", al("I'(p)=600-8p=0", 'p=75'))],
           'Priset 75 kr ger störst intäkt.', 'Ställ upp intäkten som pris gånger antal sålda biljetter. Derivera sedan med avseende på p.',
           75, enhet='kr', mr=False, formaga=('procedur', 'modellering')))

    Pl = Plot(-0.5, 3.6, -0.6, 6.8, W=300, H=260)
    Pl.axlar(xt=range(0, 4), yt=range(0, 7))
    Pl.kurva(lambda x: 6 - 2 * x, 0, 3, color=BLA)
    Pl.ut.append(H.polygon([(Pl.X(0), Pl.Y(0)), (Pl.X(1), Pl.Y(0)), (Pl.X(1), Pl.Y(4)), (Pl.X(0), Pl.Y(4))],
                           fill='#fdebd3', stroke=ORA, w=2.4))
    Pl.punkt(1, 4)
    Pl.text(2.4, 3.2, 'y = 6 − 2x', color=BLA)
    Pl.text(0.5, -0.45, 'x', size=15)
    svg = Pl.svg('Rektangel med ett hörn i origo och motsatt hörn på linjen y = 6 minus 2x')
    Ar = lambda x: Fr(x) * (6 - 2 * Fr(x))
    assert Ar(Fr(3, 2)) == Fr(9, 2)
    A(kort(M, FR, 3, p(r'En rektangel har två sidor längs koordinataxlarna och ett hörn på linjen \(y=6-2x\) i första kvadranten.')
           + svg + p('Hur stor kan rektangelns area högst bli?'),
           [li(r'Hörnet på linjen är \((x,\,6-2x)\), så arean är bas gånger höjd: \(A(x)=x(6-2x)\)', mt(r'A(x)=6x-2x^2')),
            li(r"Lös \(A'(x)=0\)", al("A'(x)=6-4x=0", r'x=1{,}5')),
            li(r'Sätt in \(x=1{,}5\)', mt(r'A(1{,}5)=1{,}5\cdot(6-3)=4{,}5'))],
           'Den största arean är 4,5 areaenheter.',
           'Rektangelns bredd är x. Höjden är y-värdet på linjen där: 6 − 2x.', 4.5, mr=False,
           formaga=('modellering', 'problemlösning')))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        assert '#d7e0e7' not in json.dumps(q), q['id']
    print(json.dumps([[q['id'], q['omr'], q['traningsniva'], q['rättSvar']] for q in nya], ensure_ascii=False))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
