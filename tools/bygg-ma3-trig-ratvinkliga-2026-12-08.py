"""Påfyllnad Ma3c trig_ratvinkliga (8 december 2026), omgång 9 i den löpande Ma3c-påfyllnaden.

Området hade bara 5 kort på nivå 1 och 18 på nivå 2, och nästan alla nivå 2-kort var torn, master och stegar med
höjdvinkel. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): sinus, cosinus och
tangens ur sidor i en figur, vilken funktion som ska användas, exakta värden för 30°, 45° och 60°, sänkningsvinkel,
linbana, takstol, lutning i procent, sexhörning, skuggor, balkong, stege som glider och kran.

  Trigonometri i rätvinkliga trianglar 22    Exakta trigonometriska värden 10

Alla svar räknas om här. Logg: agent/MA3_TRIG_RATVINKLIGA_2026-12-08.md.

  python tools/bygg-ma3-trig-ratvinkliga-2026-12-08.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
spec2 = importlib.util.spec_from_file_location('pf', HERE / 'bygg-ma3-polynomfunktioner-2026-12-07.py')
PF = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(PF)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, GRA, INK, tt, linje, polygon  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 trig_ratvinkliga 2026-12-08'
OMR = 'trig_ratvinkliga'
K1C = ['1c']
FR, FE = 'Trigonometri i rätvinkliga trianglar', 'Exakta trigonometriska värden'
SOH = r'Definitionerna: \(\sin v=\frac{\text{motstående katet}}{\text{hypotenusan}}\), \(\cos v=\frac{\text{närliggande katet}}{\text{hypotenusan}}\)'
TAN = r'Definitionen: \(\tan v=\frac{\text{motstående katet}}{\text{närliggande katet}}\)'
DEC = 'Svara med en decimal.'
EX = 'Svara exakt.'
S, C, T = (lambda v: math.sin(math.radians(v))), (lambda v: math.cos(math.radians(v))), (lambda v: math.tan(math.radians(v)))
AS, AC, AT = (lambda x: math.degrees(math.asin(x))), (lambda x: math.degrees(math.acos(x))), (lambda x: math.degrees(math.atan(x)))


def r1(x):
    return round(x + 1e-9, 1)


def tri(hyp, mot, nar, vin, label, hoj=0.55, ruta=True):
    """Rätvinklig triangel med vinkeln vid vänstra hörnet och den räta vinkeln nere till höger.
    hyp, mot och nar är texter på hypotenusan, den stående och den liggande kateten ('' = ingen text)."""
    W = 320
    y0 = round(20 + 230 * hoj)
    A, Cc = (40, y0), (270, y0)
    B = (270, y0 - (Cc[0] - A[0]) * hoj)
    b = polygon([A, Cc, B], '#edf4f8', INK, 2)
    if ruta:
        b += linje(258, y0, 258, y0 - 12, INK, 1.4) + linje(258, y0 - 12, 270, y0 - 12, INK, 1.4)
    vink = math.degrees(math.atan2(A[1] - B[1], B[0] - A[0]))
    b += O.vinkelbage(A[0], A[1], 40, 0, vink)
    b += tt(A[0] + 52, A[1] - 6, vin, 15, 'start', italic=len(vin) == 1)
    if hyp:
        b += tt((A[0] + B[0]) / 2 - 8, (A[1] + B[1]) / 2 - 10, hyp, 15, 'end', italic=len(hyp) == 1)
    if mot:
        b += tt(B[0] + 10, (B[1] + Cc[1]) / 2 + 5, mot, 15, 'start', italic=len(mot) == 1)
    if nar:
        b += tt((A[0] + Cc[0]) / 2, y0 + 22, nar, 15, italic=len(nar) == 1)
    return H.svg(W, y0 + 35, b, label)


def balkong():
    """Två hus med balkongen 12 m upp och siktlinjer till taket (20° uppåt) och foten (35° nedåt), 9 px per meter."""
    m = 9
    mark = 214
    d = 12 / T(35)
    hus2 = 12 + d * T(20)
    bx, by = 112, mark - 12 * m
    x2 = bx + d * m
    ty = mark - hus2 * m
    b = linje(10, mark, 330, mark, INK, 2)
    b += polygon([(56, mark), (56, by - 30), (bx, by - 30), (bx, mark)], '#f1ece4', INK, 1.6)
    b += linje(bx, by, bx + 14, by, INK, 3)
    b += polygon([(x2, mark), (x2, ty), (x2 + 58, ty), (x2 + 58, mark)], '#f1ece4', INK, 1.6)
    b += linje(bx, by, x2, by, GRA, 1.4, '6 4')
    b += linje(bx, by, x2, ty, ORA, 2.2) + linje(bx, by, x2, mark, BLA, 2.2)
    b += O.vinkelbage(bx, by, 44, 0, 20) + O.vinkelbage(bx, by, 34, -35, 0)
    b += tt(bx + 52, by - 6, '20°', 14, 'start')
    b += tt(bx + 42, by + 22, '35°', 14, 'start')
    b += linje(48, mark, 48, by, INK, 1.2) + tt(44, (mark + by) / 2 + 5, '12 m', 14, 'end')
    b += tt(x2 + 29, ty - 8, 'tak', 14)
    return H.svg(340, 226, b, 'Balkong 12 m över marken. Siktlinjen till taket på huset mittemot lutar 20 grader uppåt och siktlinjen till husets fot 35 grader nedåt')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 4, K1C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FR, 1, p(r'Figuren visar en rätvinklig triangel.')
      + tri('10 cm', '6 cm', '8 cm', 'v', 'Rätvinklig triangel med hypotenusan 10 cm, kateten 6 cm mitt emot vinkeln v och kateten 8 cm intill v', 0.75)
      + p(r'Bestäm \(\cos v\).'),
      [li(SOH, p('Kateten 8 cm ligger intill vinkeln v. Hypotenusan är 10 cm.')),
       li(r'\(\cos v=\frac{8}{10}\)', mt(r'\cos v=0{,}8'))],
      r'\(\cos v=0{,}8\)', 'Vilken katet ligger intill vinkeln v?', 0.8, tol=0, mr=False, formaga=('begrepp', 'procedur'))

    K(FR, 1, p(r'I en rätvinklig triangel är kateten mitt emot vinkeln \(v\) 4 cm och kateten intill \(v\) 10 cm.')
      + tri('', '4 cm', '10 cm', 'v', 'Rätvinklig triangel med kateten 4 cm mitt emot vinkeln v och kateten 10 cm intill v', 0.4)
      + p(r'Bestäm \(\tan v\).'),
      [li(TAN, mt(r'\tan v=\frac{4}{10}')),
       li('Fyra tiondelar skrivs som decimaltal', mt(r'\tan v=0{,}4'))],
      r'\(\tan v=0{,}4\)', 'Tangens använder bara de två kateterna.', 0.4, tol=0, mr=False, formaga=('begrepp', 'procedur'))

    K(FE, 1, p(r'I en rätvinklig triangel är \(\sin v=0{,}5\), där \(v\) är en spetsig vinkel.') + p(r'Hur stor är \(v\)?'),
      [li(r'Exakt värde: \(\sin30^\circ=\frac12\)', p('Det kan man se i en liksidig triangel som delas mitt itu: den korta kateten är halva hypotenusan.')),
       li(r'\(v\) är spetsig', mt(r'v=30^\circ'))],
      r'\(v=30^\circ\)', 'Vilken vinkel i tabellen över exakta värden har sinusvärdet en halv?', 30, fmt='grader', tol=0, mr=False,
      formaga=('begrepp',))

    K(FR, 1, p(r'I en rätvinklig triangel är hypotenusan 10 cm och den ena spetsiga vinkeln \(40^\circ\).')
      + tri('10 cm', 'x', '', '40°', 'Rätvinklig triangel med hypotenusan 10 cm, vinkeln 40 grader och kateten x mitt emot vinkeln', 0.84)
      + p(r'Bestäm kateten \(x\).'),
      [li(SOH, mt(r'\sin40^\circ=\frac{x}{10}')),
       li(r'Multiplicera båda leden med hypotenusan 10', mt(r'x=10\sin40^\circ\approx6{,}43'))],
      r'\(x\approx6{,}4\) cm', 'Kateten x ligger mitt emot vinkeln. Vilken funktion kopplar den till hypotenusan?', r1(10 * S(40)),
      tol=0.05, kg=DEC, enhet='cm')

    K(FR, 1, p(r'En drake flyger i en 30 m lång lina. Linan är spänd och bildar vinkeln \(50^\circ\) med marken.')
      + p('Hur högt över handen flyger draken?'),
      [li(r'Linan är hypotenusan och höjden är kateten mitt emot \(50^\circ\)', mt(r'\sin50^\circ=\frac{h}{30}')),
       li(r'Multiplicera med linans längd 30 m för att få \(h\)', mt(r'h=30\sin50^\circ\approx22{,}98'))],
      r'Draken flyger \(23{,}0\) m över handen.', 'Rita en rätvinklig triangel med linan som hypotenusa.', r1(30 * S(50)),
      tol=0.05, kg=DEC, enhet='m', formaga=('procedur', 'modellering'))

    K(FR, 1, p(r'I en rätvinklig triangel är hypotenusan 8 cm och kateten mitt emot vinkeln \(v\) 3 cm.')
      + tri('8 cm', '3 cm', '', 'v', 'Rätvinklig triangel med hypotenusan 8 cm och kateten 3 cm mitt emot vinkeln v', 0.4)
      + p(r'Bestäm vinkeln \(v\).'),
      [li(SOH, mt(r'\sin v=\frac38=0{,}375')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}375\)', mt(r'v\approx22{,}0^\circ'))],
      r'\(v\approx22{,}0^\circ\)', 'Bestäm sin v först. Använd sedan sin⁻¹ på räknaren.', r1(AS(0.375)), fmt='grader', tol=0.05, kg=DEC)

    K(FE, 1, p(r'Bestäm det exakta värdet av \(\tan45^\circ\).'),
      [li(r'En rätvinklig triangel med vinkeln \(45^\circ\) är likbent', p('Båda kateterna är lika långa.')),
       li(TAN, mt(r'\tan45^\circ=\frac{a}{a}=1'))],
      r'\(\tan45^\circ=1\)', 'Hur stora är de två spetsiga vinklarna om den ena är 45°? Vad betyder det för kateterna?', 1, tol=0, mr=False,
      formaga=('begrepp',))

    r8 = r'\(\dfrac{\sqrt3}{2}\)'
    K(FE, 1, p(r'Vilket är det exakta värdet av \(\sin60^\circ\)?'),
      [li(r'Halv liksidig triangel med sidan 2', p(r'Hypotenusan är 2, den korta kateten 1 och den långa kateten \(\sqrt{2^2-1^2}=\sqrt3\).')),
       li(r'Den långa kateten ligger mitt emot \(60^\circ\)', mt(r'\sin60^\circ=\frac{\sqrt3}{2}'))],
      r8, 'Rita en liksidig triangel med sidan 2 och dela den mitt itu.', r8, fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(\dfrac12\)', r'Det är \(\sin30^\circ\) och \(\cos60^\circ\).'), (r8, None),
           (r'\(\dfrac{\sqrt2}{2}\)', r'Det är \(\sin45^\circ\).'),
           (r'\(\sqrt3\)', r'Det är \(\tan60^\circ\). Sinus kan aldrig vara större än 1.')])

    r9 = 'Tangens'
    K(FR, 1, p(r'I triangeln är vinkeln \(35^\circ\) och kateten intill vinkeln 12 m. Kateten \(x\) mitt emot vinkeln söks.')
      + tri('', 'x', '12 m', '35°', 'Rätvinklig triangel med vinkeln 35 grader, kateten 12 m intill vinkeln och kateten x mitt emot', 0.7)
      + p('Vilken funktion ska användas?'),
      [li(TAN, p('Den kända sidan och den sökta sidan är båda kateter.')),
       li(r'Tangens ger \(x\) direkt ur kateten 12 m', mt(r'\tan35^\circ=\frac{x}{12}\quad\Rightarrow\quad x=12\tan35^\circ\approx8{,}4\text{ m}'))],
      'Tangens', 'Är hypotenusan med i det som är känt eller sökt?', r9, fmt='text', mr=False, formaga=('begrepp',),
      alt=[('Sinus', 'Sinus behövs när hypotenusan är känd eller söks. Här är båda sidorna kateter.'),
           ('Cosinus', 'Cosinus kopplar den närliggande kateten till hypotenusan, men hypotenusan är inte med här.'),
           (r9, None),
           ('Pythagoras sats', 'Pythagoras sats kräver två kända sidor. Här är bara en sida känd.')])

    K(FR, 1, p(r'En 4,0 m lång stege lutar mot en vägg och bildar vinkeln \(70^\circ\) med marken.')
      + p('Hur långt från väggen står stegens fot?'),
      [li(r'Stegen är hypotenusan, och avståndet till väggen är kateten intill \(70^\circ\)', mt(r'\cos70^\circ=\frac{a}{4{,}0}')),
       li(r'Multiplicera med stegens längd för att få \(a\)', mt(r'a=4{,}0\cos70^\circ\approx1{,}37'))],
      r'Foten står \(1{,}4\) m från väggen.', 'Avståndet längs marken ligger intill vinkeln vid marken.', r1(4 * C(70)),
      tol=0.05, kg=DEC, enhet='m', formaga=('procedur', 'modellering'))

    K(FE, 1, p(r'I en rätvinklig triangel är hypotenusan 6 cm och den ena spetsiga vinkeln \(30^\circ\).')
      + tri('6 cm', 'x', '', '30°', 'Rätvinklig triangel med hypotenusan 6 cm, vinkeln 30 grader och kateten x mitt emot vinkeln', 0.58)
      + p(r'Hur lång är kateten \(x\)?'),
      [li(r'Exakt värde: \(\sin30^\circ=\frac12\)', mt(r'x=6\sin30^\circ=6\cdot\frac12=3')),
       li('Triangeln är en halv liksidig triangel', p('Kateten mitt emot 30° är halva hypotenusan.'))],
      r'\(x=3\) cm', 'Vad är sin 30° exakt? Kateten mitt emot vinkeln är den sökta sidan.', 3, tol=0, mr=False, enhet='cm')

    h = 6 * S(4) * 100
    assert round(h) == 42
    K(FR, 1, p(r'En ramp för rullstolar är 6,0 m lång och lutar \(4{,}0^\circ\) mot marken.')
      + p('Hur många centimeter högre än marken är rampens övre ände?'),
      [li(r'Rampen är hypotenusan, och höjden är kateten mitt emot \(4{,}0^\circ\)', mt(r'h=6{,}0\sin4{,}0^\circ\approx0{,}4185\text{ m}')),
       li('Höjden i centimeter: 1 m = 100 cm', mt(r'0{,}4185\text{ m}\approx42\text{ cm}'))],
      r'Den övre änden är 42 cm högre än marken.', 'Räkna ut höjden i meter och byt sedan till centimeter.', 42,
      tol=0.5, kg='Svara i hela centimeter.', enhet='cm', formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    d = 25 / T(8)
    assert round(d) == 178
    K(FR, 2, p(r'Från toppen av en 25 m hög fyr ser man en båt under sänkningsvinkeln \(8^\circ\).') + p('Hur långt från fyren är båten?'),
      [li(r'Sänkningsvinkeln är lika stor som vinkeln vid båten', p('Siktlinjen rakt ut från toppen och marken är parallella.')),
       li(TAN, mt(r'\tan8^\circ=\frac{25}{d}\quad\Rightarrow\quad d=\frac{25}{\tan8^\circ}\approx178\text{ m}'))],
      r'Båten är 178 m från fyren.', 'Rita triangeln. Vilken vinkel vid båten är lika stor som sänkningsvinkeln?', 178,
      tol=0.5, kg='Svara i hela meter.', enhet='m', formaga=('procedur', 'modellering'))

    L = 18 / S(12)
    K(FR, 2, p(r'En linbana sluttar \(12^\circ\). Den startar 18 m högre än den slutar.') + p('Hur lång är linan?'),
      [li(r'Linan är hypotenusan och höjdskillnaden kateten mitt emot \(12^\circ\)', mt(r'\sin12^\circ=\frac{18}{L}')),
       li(r'Den sökta längden står i nämnaren, så byt plats på \(L\) och \(\sin12^\circ\)', mt(r'L=\frac{18}{\sin12^\circ}\approx86{,}6\text{ m}'))],
      r'Linan är \(86{,}6\) m lång.', 'Höjdskillnaden ligger mitt emot vinkeln. Den sökta sidan står i nämnaren.', r1(L),
      tol=0.05, kg=DEC, enhet='m', formaga=('procedur', 'modellering'))

    K(FR, 2, p(r'En 3,2 m lång planka lutas mot en kant som är 1,1 m upp.') + p('Vilken vinkel bildar plankan med marken?'),
      [li(SOH, mt(r'\sin v=\frac{1{,}1}{3{,}2}=0{,}34375')),
       li(r'Räknaren: \(v=\sin^{-1}0{,}34375\)', mt(r'v\approx20{,}1^\circ'))],
      r'Plankan bildar vinkeln \(20{,}1^\circ\) med marken.', 'Plankan är hypotenusan och höjden ligger mitt emot vinkeln.', r1(AS(1.1 / 3.2)),
      fmt='grader', tol=0.05, kg=DEC, formaga=('procedur', 'modellering'))

    K(FR, 2, p(r'En likbent triangel har basen 12 cm och de två lika långa sidorna 10 cm.') + p('Hur stora är basvinklarna?'),
      [li('Höjden delar triangeln i två rätvinkliga trianglar', p('Varje halva har hypotenusan 10 cm och kateten 6 cm längs basen.')),
       li(r'Cosinus: \(\cos v=\frac{6}{10}\)', mt(r'v=\cos^{-1}0{,}6\approx53{,}1^\circ'))],
      r'Basvinklarna är \(53{,}1^\circ\).', 'Dra höjden från toppen. Den delar basen mitt itu.', r1(AC(0.6)), fmt='grader', tol=0.05, kg=DEC)

    K(FR, 2, p(r'En takstol är 9,0 m bred och symmetrisk. Taket lutar \(27^\circ\).') + p('Hur hög är takstolen?'),
      [li('Halva bredden är kateten intill vinkeln', mt(r'\frac{9{,}0}{2}=4{,}5\text{ m}')),
       li(TAN, mt(r'h=4{,}5\tan27^\circ\approx2{,}29\text{ m}'))],
      r'Takstolen är \(2{,}3\) m hög.', 'Dela takstolen mitt itu. Vilka två sidor i halvan är med?', r1(4.5 * T(27)),
      tol=0.05, kg=DEC, enhet='m', formaga=('procedur', 'modellering'))

    q18 = K(FE, 2, p(r'I en rätvinklig triangel är den ena spetsiga vinkeln \(45^\circ\) och den ena kateten 5 cm.')
            + p('Bestäm hypotenusan exakt.'),
            [li(r'Exakt värde: \(\cos45^\circ=\frac{1}{\sqrt2}\)', mt(r'\cos45^\circ=\frac{5}{c}')),
             li(r'Hypotenusan står i nämnaren, så byt plats på \(c\) och \(\cos45^\circ\)', mt(r'c=\frac{5}{\cos45^\circ}=5\sqrt2')),
             li(r'Pythagoras sats ger samma hypotenusa: \(5^2+5^2=c^2\)', mt(r'c=\sqrt{50}=5\sqrt2'))],
            r'Hypotenusan är \(5\sqrt2\) cm.', 'Triangeln är likbent. Använd Pythagoras sats eller cos 45°.', '5*sqrt(2)', mr=False)
    PF.uttryck(q18, '5*sqrt(2)', EX)

    K(FE, 2, p(r'För den spetsiga vinkeln \(v\) gäller att \(\sin v=\dfrac{\sqrt3}{2}\).') + p(r'Bestäm \(\cos v\) exakt.'),
      [li(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', mt(r'v=60^\circ')),
       li(r'\(\cos60^\circ=\frac12\)', mt(r'\cos v=\frac12'))],
      r'\(\cos v=\dfrac12\)', 'Vilken vinkel har sinusvärdet √3/2?', 0.5, tol=0, mr=False, formaga=('begrepp',))

    q20 = K(FE, 2, p(r'Bestäm det exakta värdet av \(\tan60^\circ\).'),
            [li(r'Halv liksidig triangel med sidan 2', p(r'Kateten mitt emot \(60^\circ\) är \(\sqrt3\) och kateten intill är 1.')),
             li(TAN, mt(r'\tan60^\circ=\frac{\sqrt3}{1}=\sqrt3'))],
            r'\(\tan60^\circ=\sqrt3\)', 'Rita en liksidig triangel med sidan 2 och dela den mitt itu.', 'sqrt(3)', mr=False, formaga=('begrepp',))
    PF.uttryck(q20, 'sqrt(3)', EX)

    r21 = r'Sidan \(x\) ligger mitt emot vinkeln, så det ska vara \(x=8\sin35^\circ\).'
    K(FR, 2, p(r'I en rätvinklig triangel är hypotenusan 8 cm och den ena vinkeln \(35^\circ\). Kim ska bestämma kateten \(x\) mitt emot vinkeln och skriver \(x=8\cos35^\circ\).')
      + tri('8 cm', 'x', '', '35°', 'Rätvinklig triangel med hypotenusan 8 cm, vinkeln 35 grader och kateten x mitt emot vinkeln', 0.7)
      + p('Vad är fel?'),
      [li(SOH, p('Kateten mitt emot vinkeln hör ihop med sinus.')),
       li('Med sinus blir kateten kortare än hypotenusan, som den ska', mt(r'x=8\sin35^\circ\approx4{,}6\text{ cm}'))],
      r21, 'Ligger x intill vinkeln eller mitt emot den?', r21, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Det ska vara \(x=\dfrac{8}{\cos35^\circ}\).', 'Då blir x längre än hypotenusan, och en katet är alltid kortare.'),
           (r21, None),
           (r'Det ska vara \(x=8\tan35^\circ\).', 'Tangens används när båda sidorna är kateter. Här är 8 cm hypotenusan.'),
           ('Inget, uträkningen stämmer.', 'Cosinus ger kateten intill vinkeln, inte den mitt emot.')])

    K(FR, 2, p(r'En väg lutar \(6^\circ\).') + p('Hur många procent är lutningen?'),
      [li(r'Lutningen är höjdökningen delad med sträckan längs marken', mt(r'\text{lutning}=\tan6^\circ')),
       li(TAN, mt(r'\tan6^\circ\approx0{,}1051=10{,}5\,\%'))],
      r'Lutningen är \(10{,}5\) %.', 'En lutning på 10 % betyder att vägen stiger 10 m på 100 m. Vilken funktion ger höjd delat med längd?',
      r1(100 * T(6)), tol=0.05, kg=DEC, enhet='%', formaga=('procedur', 'modellering'))

    K(FR, 2, p(r'En rektangel är 7 cm lång och 4 cm bred.') + p('Hur stor vinkel bildar diagonalen med den långa sidan?'),
      [li('Diagonalen delar rektangeln i två rätvinkliga trianglar', p('Kateterna är 7 cm och 4 cm.')),
       li(TAN, mt(r'\tan v=\frac47\quad\Rightarrow\quad v=\tan^{-1}\frac47\approx29{,}7^\circ'))],
      r'Vinkeln är \(29{,}7^\circ\).', 'Vilken katet ligger mitt emot vinkeln vid den långa sidan?', r1(AT(4 / 7)), fmt='grader', tol=0.05, kg=DEC)

    # ================================================================== nivå 3
    f = 30 * T(34) - 12
    K(FR, 3, p(r'En 12 m hög byggnad har en flaggstång på taket. Från en punkt 30 m från byggnaden ses flaggstångens topp under höjdvinkeln \(34^\circ\).')
      + p('Hur lång är flaggstången?'),
      [li(r'Toppens höjd \(H\) över marken med tangens', mt(r'\tan34^\circ=\frac{H}{30}\quad\Rightarrow\quad H=30\tan34^\circ\approx20{,}24\text{ m}')),
       li('Flaggstången är det som sticker upp över byggnadens 12 m', mt(r'20{,}24-12\approx8{,}2\text{ m}'))],
      r'Flaggstången är \(8{,}2\) m lång.', 'Bestäm först hur högt flaggstångens topp är över marken.', r1(f),
      tol=0.05, kg=DEC, enhet='m', formaga=('problemlösning', 'modellering'))

    K(FR, 3, p(r'En regelbunden sexhörning har sidan 4 cm.') + p('Hur långt är det mellan två motstående sidor?'),
      [li(r'Sexhörningen består av sex liksidiga trianglar', p('Avståndet är två gånger höjden i en liksidig triangel med sidan 4 cm.')),
       li(r'Höjden: \(h=4\sin60^\circ\)', mt(r'h\approx3{,}464\text{ cm}')),
       li('Avståndet mellan motstående sidor är två sådana höjder', mt(r'2h\approx6{,}9\text{ cm}'))],
      r'Avståndet är \(6{,}9\) cm.', 'Dela sexhörningen i sex liksidiga trianglar från mittpunkten.', r1(8 * S(60)),
      tol=0.05, kg=DEC, enhet='cm', formaga=('problemlösning', 'procedur'))

    q26 = K(FE, 3, p(r'I en rätvinklig triangel är hypotenusan 10 cm och den ena spetsiga vinkeln \(60^\circ\).')
            + p('Bestäm triangelns area exakt.'),
            [li(r'Kateterna med exakta värden', al(r'a=10\cos60^\circ=10\cdot\frac12=5', r'b=10\sin60^\circ=10\cdot\frac{\sqrt3}{2}=5\sqrt3')),
             li(r'Arean: \(A=\frac{a\cdot b}{2}\)', mt(r'A=\frac{5\cdot5\sqrt3}{2}=\frac{25\sqrt3}{2}'))],
            r'Arean är \(\dfrac{25\sqrt3}{2}\) cm².', 'Bestäm båda kateterna med sin 60° och cos 60°.', '25*sqrt(3)/2', mr=False,
            formaga=('problemlösning', 'procedur'))
    PF.uttryck(q26, '25*sqrt(3)/2', EX)

    assert abs(15 / (1.8 / 2.4) - 20) < 1e-9
    K(FR, 3, p(r'En 1,8 m lång person kastar en 2,4 m lång skugga. Samtidigt står en 15 m hög mast i närheten.') + p('Hur lång skugga kastar masten?'),
      [li('Solens höjdvinkel är densamma för personen och masten', mt(r'\tan v=\frac{1{,}8}{2{,}4}=0{,}75')),
       li(r'Masten: \(\tan v=\frac{15}{s}\)', mt(r's=\frac{15}{0{,}75}=20\text{ m}'))],
      'Mastens skugga är 20 m.', 'Solens strålar kommer in med samma vinkel mot båda. Du behöver inte räkna ut vinkeln.', 20,
      tol=0, enhet='m', mr=False, formaga=('problemlösning', 'resonemang'))

    q28 = K(FE, 3, p(r'En liksidig triangel har sidan 6 cm.') + p('Bestäm triangelns höjd exakt.'),
            [li('Höjden delar triangeln i två rätvinkliga trianglar med vinklarna 30° och 60°', mt(r'h=6\sin60^\circ')),
             li(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', mt(r'h=6\cdot\frac{\sqrt3}{2}=3\sqrt3'))],
            r'Höjden är \(3\sqrt3\) cm.', 'Alla vinklar i en liksidig triangel är 60°.', '3*sqrt(3)', mr=False)
    PF.uttryck(q28, '3*sqrt(3)', EX)

    # ================================================================== nivå 4
    d = 12 / T(35)
    H_ = 12 + d * T(20)
    K(FR, 4, p(r'Från en balkong 12 m över marken ses taket på huset mittemot under höjdvinkeln \(20^\circ\) och husets fot under sänkningsvinkeln \(35^\circ\).')
      + balkong() + p('Hur högt är huset mittemot?'),
      [li(r'Avståndet mellan husen ur sänkningsvinkeln', mt(r'\tan35^\circ=\frac{12}{d}\quad\Rightarrow\quad d=\frac{12}{\tan35^\circ}\approx17{,}14\text{ m}')),
       li('Höjden över balkongen ur höjdvinkeln', mt(r'x=d\tan20^\circ\approx6{,}24\text{ m}')),
       li(r'Husets höjd är balkongens 12 m plus \(x\)', mt(r'12+6{,}24\approx18{,}2\text{ m}'))],
      r'Huset är \(18{,}2\) m högt.', 'Dela upp i två rätvinkliga trianglar, en ovanför och en nedanför balkongens nivå.', r1(H_),
      tol=0.05, kg=DEC, enhet='m', formaga=('problemlösning', 'modellering'))

    q30 = K(FE, 4, p(r'En likbent triangel har två sidor som är 6 cm och vinkeln \(120^\circ\) mellan dem.') + p('Bestäm den tredje sidan exakt.'),
            [li(r'Höjden från toppen delar triangeln i två rätvinkliga trianglar med vinkeln \(60^\circ\) vid toppen', mt(r'\frac{b}{2}=6\sin60^\circ')),
             li(r'Exakt värde: \(\sin60^\circ=\frac{\sqrt3}{2}\)', mt(r'\frac{b}{2}=3\sqrt3\quad\Rightarrow\quad b=6\sqrt3'))],
            r'Den tredje sidan är \(6\sqrt3\) cm.', 'Dra höjden från hörnet med 120°. Den delar vinkeln mitt itu.', '6*sqrt(3)', mr=False,
            formaga=('problemlösning', 'procedur'))
    PF.uttryck(q30, '6*sqrt(3)', EX)

    dv = AC(1.5 / 6) - AC(2.5 / 6)
    K(FR, 4, p(r'En 6,0 m lång stege lutar mot en vägg med foten 1,5 m från väggen. Foten glider ut till 2,5 m från väggen.')
      + p('Hur många grader minskar vinkeln mellan stegen och marken?'),
      [li(r'Före: \(\cos v_1=\frac{1{,}5}{6{,}0}\)', mt(r'v_1=\cos^{-1}0{,}25\approx75{,}52^\circ')),
       li(r'Efter: \(\cos v_2=\frac{2{,}5}{6{,}0}\)', mt(r'v_2\approx65{,}38^\circ')),
       li('Vinkeln minskar med skillnaden mellan före och efter', mt(r'75{,}52^\circ-65{,}38^\circ\approx10{,}1^\circ'))],
      r'Vinkeln minskar med \(10{,}1^\circ\).', 'Bestäm vinkeln före och efter. Avståndet till väggen ligger intill vinkeln.', r1(dv),
      fmt='grader', tol=0.05, kg=DEC, formaga=('problemlösning', 'modellering'))

    dh = 30 * (S(60) - S(25))
    K(FR, 4, p(r'En kran har en 30 m lång bom. Bommen vrids upp från vinkeln \(25^\circ\) till \(60^\circ\) mot marken.')
      + p('Hur mycket högre kommer bommens spets?'),
      [li(r'Spetsens höjd över bommens led: \(h=30\sin v\)', al(r'h_1=30\sin25^\circ\approx12{,}68\text{ m}', r'h_2=30\sin60^\circ\approx25{,}98\text{ m}')),
       li('Höjningen är skillnaden mellan de två höjderna', mt(r'25{,}98-12{,}68\approx13{,}3\text{ m}'))],
      r'Spetsen kommer \(13{,}3\) m högre.', 'Bestäm spetsens höjd i båda lägena. Bommen är hypotenusan.', r1(dh),
      tol=0.05, kg=DEC, enhet='m', formaga=('problemlösning', 'modellering'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('tolerans'), q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
