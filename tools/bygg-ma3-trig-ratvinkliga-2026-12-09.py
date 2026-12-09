"""Påfyllnad Ma3c trig_ratvinkliga (9 december 2026), omgång 39 i den löpande Ma3c-påfyllnaden.

Området hade 71 kort (17/29/15/9/1). Här läggs 32 handskrivna kort till (nivå 1: 8, nivå 2: 9, nivå 3: 9, nivå 4: 6):
sinus, cosinus och tangens ur figurer, vinkel ur tangensvärde, vilken kvot som är cosinus (flerval), exakta värden för
tan 30° och cos 45°, flaggstång, skidbacke, rulltrappa, backe i procent, flygplan och sjö, rektangelns diagonal, tak,
antenn på ett torn, likbent triangel, åttahörning, 30–60–90-trianglar exakt, kateter i förhållandet 1 : 2, väg,
skuggor, varför sin v < 1 (flerval), luftballong, sträcka exakt med 30° och 45°, rymddiagonal i en kub, femhörning,
hypotenusa ur omkretsen och båtar på var sin sida om en fyr. Ett kort är mängdträning med deluppgifter. Inga svar
upprepar ett befintligt svar i området.

Kurs 1c, kapitel 4. Alla svar räknas om här. Logg: agent/MA3_TRIG_RATVINKLIGA_2026-12-09.md.

  python tools/bygg-ma3-trig-ratvinkliga-2026-12-09.py [--skriv]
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
TR = _mod('tr1208', 'bygg-ma3-trig-ratvinkliga-2026-12-08.py')
PF = TR.PF
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, tt, linje, polygon, INK, ORA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 trig_ratvinkliga 2026-12-09'
OMR = 'trig_ratvinkliga'
KAP = 4
KURS = ['1c']
FR, FE = TR.FR, TR.FE
SOH, TAN, DEC = TR.SOH, TR.TAN, TR.DEC
S, C, T, AS, AC, AT = TR.S, TR.C, TR.T, TR.AS, TR.AC, TR.AT
tri, r1 = TR.tri, TR.r1


def adfig():
    A, Cc = (30, 200), (290, 200)
    B = (290, 200 - 260 * T(30))
    D = (290 - (200 - B[1]), 200)
    b = polygon([A, Cc, B], '#edf4f8', INK, 2) + linje(B[0], B[1], D[0], D[1], INK, 2)
    b += linje(278, 200, 278, 188, INK, 1.4) + linje(278, 188, 290, 188, INK, 1.4)
    b += O.vinkelbage(A[0], A[1], 42, 0, 30) + O.vinkelbage(D[0], D[1], 30, 0, 45)
    b += tt(A[0] + 50, A[1] - 7, '30°', 14, 'start') + tt(D[0] + 34, D[1] - 8, '45°', 14, 'start')
    b += tt(A[0] - 4, A[1] + 20, 'A', 15, bold=True) + tt(Cc[0] + 4, Cc[1] + 20, 'C', 15, bold=True)
    b += tt(B[0] + 8, B[1] + 2, 'B', 15, 'start', bold=True) + tt(D[0], D[1] + 20, 'D', 15, bold=True)
    b += tt(B[0] + 10, (B[1] + 200) / 2 + 5, '6 cm', 14, 'start')
    b += tt((A[0] + D[0]) / 2, 220, 'x', 15, italic=True)
    return H.svg(350, 232, b, 'Rätvinklig triangel ABC med rät vinkel i C. Vinkeln A är 30 grader och BC är 6 cm. Punkten D ligger på AC '
                 'så att vinkeln BDC är 45 grader. Sträckan AD är x.')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def UT(*a, svar, **kw):
        return PF.uttryck(K(*a, mr=False, **kw), svar)

    def DU(fam, intro, delar, led, mr=True, formaga=('procedur',)):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, mr, False, led, {}, kurs=KURS)
        q.pop('id')
        q.update(tillagd=TILLAGD, arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn, **kw):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0), **kw)

    # ================================================================== nivå 1
    K(FR, 1, p('I den rätvinkliga triangeln i figuren är sidorna 7 cm, 24 cm och 25 cm.')
      + tri('25 cm', '7 cm', '24 cm', 'v', 'Rätvinklig triangel med hypotenusan 25 cm, kateten 7 cm mitt emot vinkeln v och kateten 24 cm intill v', 0.29)
      + p(r'Vilket värde har \(\sin v\)?'),
      [li(SOH, p('Kateten 7 cm ligger mitt emot vinkeln v. Hypotenusan är 25 cm.')),
       li(r'\(\sin v=\frac{7}{25}\)', mt(r'\sin v=0{,}28'))],
      r'\(\sin v=0{,}28\)', 'Vilken katet ligger mitt emot vinkeln v? Vilken sida är hypotenusan?', 0.28, tol=0, mr=False,
      formaga=('begrepp', 'procedur'))

    K(FR, 1, p('Figuren visar en rätvinklig triangel.')
      + tri('12 cm', '', 'x', '25°', 'Rätvinklig triangel med hypotenusan 12 cm, vinkeln 25 grader och kateten x intill vinkeln', 0.47)
      + p(r'Bestäm kateten \(x\).'),
      [li(SOH, mt(r'\cos25^\circ=\frac{x}{12}')),
       li('Multiplicera båda leden med hypotenusan 12', mt(r'x=12\cos25^\circ\approx10{,}88'))],
      r'\(x\approx10{,}9\) cm', 'Kateten x ligger intill vinkeln. Vilken funktion kopplar den till hypotenusan?', r1(12 * C(25)),
      tol=0.05, kg=DEC, enhet='cm')

    K(FR, 1, p(r'För den spetsiga vinkeln \(v\) gäller att \(\tan v=1{,}5\).') + p(r'Hur stor är \(v\)?'),
      [li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}1{,}5\)', mt(r'v\approx56{,}31^\circ')),
       li(r'Rimlighet: \(\tan45^\circ=1\lt1{,}5\)', p('Tangens växer med vinkeln, så v ska vara större än 45°.'))],
      r'\(v\approx56{,}3^\circ\)', 'Använd tan⁻¹ på räknaren.', r1(AT(1.5)), fmt='grader', tol=0.05, kg=DEC, formaga=('procedur',))

    r4 = r'\(\dfrac{b}{c}\)'
    K(FR, 1, p('Figuren visar en rätvinklig triangel med sidorna \\(a\\), \\(b\\) och \\(c\\).')
      + tri('c', 'a', 'b', 'v', 'Rätvinklig triangel med hypotenusan c, kateten a mitt emot vinkeln v och kateten b intill v', 0.6)
      + p(r'Vilket uttryck är \(\cos v\)?'),
      [li(SOH, p(r'Kateten intill \(v\) är \(b\) och hypotenusan är \(c\).')),
       li(r'\(\cos v=\frac{b}{c}\)', p(r'De andra kvoterna är \(\sin v=\frac{a}{c}\) och \(\tan v=\frac{a}{b}\).'))],
      r'\(\cos v=\dfrac{b}{c}\)', 'Cosinus är närliggande katet delat med hypotenusan. Vilken sida är vilken?', r4, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=[(r'\(\dfrac{a}{c}\)', r'\(\frac{a}{c}\) är \(\sin v\). Sidan \(a\) ligger mitt emot vinkeln.'),
           (r4, None),
           (r'\(\dfrac{a}{b}\)', r'\(\frac{a}{b}\) är \(\tan v\), som använder de två kateterna.'),
           (r'\(\dfrac{c}{b}\)', r'Täljare och nämnare har bytt plats. Hypotenusan ska stå i nämnaren.')])

    UT(FE, 1, p(r'Vilket exakt värde har \(\tan30^\circ\)?'),
       [li(r'Exakta värden: \(\sin30^\circ=\frac12\) och \(\cos30^\circ=\frac{\sqrt3}{2}\)', p('De kommer från en liksidig triangel som delas mitt itu.')),
        li(r'\(\tan v=\frac{\sin v}{\cos v}\)', mt(r'\tan30^\circ=\frac{1/2}{\sqrt3/2}=\frac{1}{\sqrt3}=\frac{\sqrt3}{3}'))],
       r'\(\tan30^\circ=\dfrac{1}{\sqrt3}=\dfrac{\sqrt3}{3}\)', 'Dela sinusvärdet med cosinusvärdet för 30°.', 'sqrt(3)/3', svar='sqrt(3)/3',
       formaga=('begrepp',))

    UT(FE, 1, p(r'Skriv \(\cos45^\circ\) som ett exakt värde.'),
       [li(r'Likbent rätvinklig triangel med kateterna 1: hypotenusan \(\sqrt{1^2+1^2}=\sqrt2\)', p('Båda spetsiga vinklarna är 45°.')),
        li(SOH, mt(r'\cos45^\circ=\frac{1}{\sqrt2}=\frac{\sqrt2}{2}'))],
       r'\(\cos45^\circ=\dfrac{\sqrt2}{2}\)', 'Rita en likbent rätvinklig triangel med kateterna 1. Hur lång är hypotenusan?', 'sqrt(2)/2',
       svar='sqrt(2)/2', formaga=('begrepp',))

    K(FR, 1, p('En flaggstång är 8,0 m hög. Från en punkt på marken syns toppen under höjdvinkeln 40°.') + p('Hur långt från flaggstången står man?'),
      [li(TAN, mt(r'\tan40^\circ=\frac{8{,}0}{x}')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{8{,}0}{\tan40^\circ}\approx9{,}53'))],
      r'Avståndet är cirka \(9{,}5\) m.', 'Höjden ligger mitt emot vinkeln och avståndet intill den.', r1(8 / T(40)), tol=0.05, kg=DEC, enhet='m')

    K(FR, 1, p('En skidbacke är 450 m lång och lutar 22° mot horisontalplanet.') + p('Hur stor är höjdskillnaden mellan toppen och botten?'),
      [li(SOH, mt(r'\sin22^\circ=\frac{h}{450}')),
       li(r'Lös ut \(h\)', mt(r'h=450\sin22^\circ\approx168{,}6'))],
      r'Höjdskillnaden är cirka \(168{,}6\) m.', 'Backen är hypotenusan. Höjdskillnaden ligger mitt emot vinkeln.', r1(450 * S(22)), tol=0.05,
      kg=DEC, enhet='m')

    # ================================================================== nivå 2
    a9, b9 = 15 * S(28), 15 * C(28)
    DU(FR, p('Figuren visar en rätvinklig triangel med hypotenusan 15 cm och vinkeln 28°.')
       + tri('15 cm', 'a', 'b', '28°', 'Rätvinklig triangel med hypotenusan 15 cm, vinkeln 28 grader, kateten a mitt emot och kateten b intill vinkeln', 0.53),
       [D(r'Bestäm kateten \(a\).',
          [li(SOH, mt(r'\sin28^\circ=\frac{a}{15}')),
           li(r'Lös ut \(a\)', mt(r'a=15\sin28^\circ\approx7{,}04'))],
          r'\(a\approx7{,}0\) cm', 'Kateten a ligger mitt emot vinkeln.', r1(a9), 1, tol=0.05, enhet='cm'),
        D(r'Bestäm kateten \(b\).',
          [li(SOH, mt(r'\cos28^\circ=\frac{b}{15}')),
           li(r'Lös ut \(b\)', mt(r'b=15\cos28^\circ\approx13{,}24'))],
          r'\(b\approx13{,}2\) cm', 'Kateten b ligger intill vinkeln.', r1(b9), 1, tol=0.05, enhet='cm'),
        D('Bestäm triangelns area.',
          [li(r'Kateterna: \(a=15\sin28^\circ\) och \(b=15\cos28^\circ\)', al(r'a\approx7{,}042', r'b\approx13{,}244')),
           li(r'Triangelns area: \(A=\frac{a\cdot b}{2}\)', mt(r'A\approx\frac{7{,}042\cdot13{,}244}{2}\approx46{,}6'))],
          r'Arean är cirka \(46{,}6\) cm².', 'Kateterna är bas och höjd i en rätvinklig triangel.', r1(a9 * b9 / 2), 2, tol=0.05)],
       'Bestäm vilken sida som ligger mitt emot och vilken som ligger intill vinkeln 28°.')

    K(FR, 2, p('Figuren visar en rätvinklig triangel.')
      + tri('', '5 cm', '9 cm', 'v', 'Rätvinklig triangel med kateten 5 cm mitt emot vinkeln v och kateten 9 cm intill v', 0.56)
      + p(r'Hur stor är vinkeln \(v\)?'),
      [li(TAN, mt(r'\tan v=\frac{5}{9}')),
       li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}\frac{5}{9}\)', mt(r'v\approx29{,}05^\circ'))],
      r'\(v\approx29{,}1^\circ\)', 'Båda kateterna är kända. Vilken funktion använder bara kateterna?', r1(AT(5 / 9)), fmt='grader', tol=0.05, kg=DEC)

    UT(FE, 2, p('En likbent rätvinklig triangel har hypotenusan 8 cm.') + p('Bestäm kateternas längd exakt.'),
       [li(r'Båda spetsiga vinklarna är \(45^\circ\)', mt(r'\cos45^\circ=\frac{x}{8}')),
        li(r'Exakt värde: \(\cos45^\circ=\frac{\sqrt2}{2}\)', mt(r'x=8\cdot\frac{\sqrt2}{2}=4\sqrt2'))],
       r'Kateterna är \(4\sqrt2\) cm.', 'Vilka vinklar har en likbent rätvinklig triangel? Använd det exakta värdet av cos 45°.', '4*sqrt(2)',
       svar='4*sqrt(2)', formaga=('procedur', 'begrepp'))

    K(FR, 2, p('En rulltrappa är 24 m lång och övervinner en höjdskillnad på 8,5 m.') + p('Hur stor vinkel bildar rulltrappan med golvet?'),
      [li(SOH, mt(r'\sin v=\frac{8{,}5}{24}')),
       li(r'Vinkeln ur sinusvärdet: \(v=\sin^{-1}\frac{8{,}5}{24}\)', mt(r'v\approx20{,}74^\circ'))],
      r'Vinkeln är cirka \(20{,}7^\circ\).', 'Rulltrappan är hypotenusan och höjdskillnaden ligger mitt emot vinkeln.', r1(AS(8.5 / 24)), fmt='grader',
      tol=0.05, kg=DEC)

    K(FR, 2, p('En backe har lutningen 12 %. Det betyder att den stiger 12 m på 100 m räknat horisontellt.') + p('Hur stor är lutningsvinkeln?'),
      [li(TAN, mt(r'\tan v=\frac{12}{100}=0{,}12')),
       li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}0{,}12\)', mt(r'v\approx6{,}84^\circ'))],
      r'Lutningsvinkeln är cirka \(6{,}8^\circ\).', 'Höjden och den horisontella sträckan är kateter.', r1(AT(0.12)), fmt='grader', tol=0.05, kg=DEC,
      formaga=('procedur', 'modellering'))

    K(FR, 2, p('Från ett flygplan på 1 200 m höjd syns en sjö under sänkningsvinkeln 14°.')
      + p('Hur långt är det horisontellt från flygplanet till sjön, i km?'),
      [li('Sänkningsvinkeln är lika stor som vinkeln vid sjön', p('Siktlinjen, höjden och marken bildar en rätvinklig triangel.')),
       li(TAN, mt(r'\tan14^\circ=\frac{1\,200}{x}')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{1\,200}{\tan14^\circ}\approx4\,813\text{ m}\approx4{,}8\text{ km}'))],
      r'Avståndet är cirka \(4{,}8\) km.', 'Rita en figur. Var hamnar sänkningsvinkeln i den rätvinkliga triangeln?', r1(1.2 / T(14)), tol=0.05,
      kg=DEC, enhet='km', formaga=('procedur', 'modellering'))

    UT(FR, 2, p(r'För den spetsiga vinkeln \(v\) gäller att \(\sin v=\dfrac{5}{13}\).') + p(r'Bestäm \(\cos v\) exakt.'),
       [li(r'Rita en triangel med motstående katet 5 och hypotenusa 13', p('Den närliggande kateten får du med Pythagoras sats.')),
        li(r'Pythagoras sats: \(b=\sqrt{13^2-5^2}\)', mt(r'b=\sqrt{169-25}=\sqrt{144}=12')),
        li(SOH, mt(r'\cos v=\frac{12}{13}'))],
       r'\(\cos v=\dfrac{12}{13}\)', 'Rita en rätvinklig triangel där sin v = 5/13. Hur lång är den tredje sidan?', '12/13', svar='12/13',
       formaga=('procedur', 'begrepp'))

    K(FR, 2, p('En rektangel är 12 cm lång och 5 cm bred.') + p('Hur stor vinkel bildar diagonalen med den korta sidan?'),
      [li('Diagonalen delar rektangeln i två rätvinkliga trianglar', p('Vid den korta sidan är den långa sidan 12 cm motstående katet.')),
       li(TAN, mt(r'\tan v=\frac{12}{5}=2{,}4')),
       li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}2{,}4\)', mt(r'v\approx67{,}38^\circ'))],
      r'Vinkeln är cirka \(67{,}4^\circ\).', 'Vinkeln ligger vid den korta sidan. Vilken sida ligger då mitt emot vinkeln?', r1(AT(12 / 5)),
      fmt='grader', tol=0.05, kg=DEC)

    K(FR, 2, p('Figuren visar ett tak i genomskärning. Taksidan är 4,5 m lång och lutar 32°.')
      + tri('4,5 m', 'h', '', '32°', 'Rätvinklig triangel med hypotenusan 4,5 m, vinkeln 32 grader och höjden h mitt emot vinkeln', 0.62)
      + p(r'Bestäm takets höjd \(h\).'),
      [li(SOH, mt(r'\sin32^\circ=\frac{h}{4{,}5}')),
       li(r'Lös ut \(h\)', mt(r'h=4{,}5\sin32^\circ\approx2{,}38'))],
      r'Höjden är cirka \(2{,}4\) m.', 'Taksidan är hypotenusan. Ligger h mitt emot eller intill vinkeln?', r1(4.5 * S(32)), tol=0.05, kg=DEC,
      enhet='m')

    # ================================================================== nivå 3
    h18 = 50 * (T(38) - T(30))
    K(FR, 3, p('En antenn står på taket av ett torn. Från en punkt på marken 50 m från tornet syns antennens fot under höjdvinkeln 30° '
               'och antennens topp under höjdvinkeln 38°.') + p('Hur hög är antennen?'),
      [li(TAN, al(r'\text{Tornet: }50\tan30^\circ\approx28{,}87', r'\text{Toppen: }50\tan38^\circ\approx39{,}06')),
       li('Antennen är skillnaden mellan höjderna', mt(r'50\tan38^\circ-50\tan30^\circ\approx10{,}20'))],
      r'Antennen är cirka \(10{,}2\) m hög.', 'Räkna ut höjden till antennens fot och till dess topp var för sig.', r1(h18), tol=0.05, kg=DEC,
      enhet='m', formaga=('problemlösning', 'procedur'))

    A19 = 8 * C(25) * 8 * S(25)
    K(FR, 3, p('En likbent triangel har två sidor som är 8,0 cm och vinkeln 50° mellan dem.') + p('Bestäm triangelns area.'),
      [li('Höjden mot basen delar triangeln i två rätvinkliga trianglar', p('Varje del har hypotenusan 8,0 cm och vinkeln 25° vid toppen.')),
       li(SOH, al(r'h=8\cos25^\circ\approx7{,}25', r'\tfrac{b}{2}=8\sin25^\circ\approx3{,}381')),
       li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A\approx\frac{6{,}762\cdot7{,}250}{2}\approx24{,}5'))],
      r'Arean är cirka \(24{,}5\) cm².', 'Dra höjden från toppen. Vilken vinkel får du i varje halva?', r1(A19), tol=0.05, kg=DEC,
      formaga=('problemlösning', 'procedur'))

    s20 = 2 * 5 * S(22.5)
    K(FR, 3, p('En regelbunden åttahörning är inskriven i en cirkel med radien 5,0 cm.') + p('Hur lång är en sida i åttahörningen?'),
      [li(r'Medelpunktsvinkeln för en sida: \(\frac{360^\circ}{8}=45^\circ\)', p('Höjden från medelpunkten delar triangeln i två rätvinkliga trianglar med vinkeln 22,5°.')),
       li(SOH, mt(r'\tfrac{s}{2}=5\sin22{,}5^\circ\approx1{,}913')),
       li('Sidan är dubbelt så lång', mt(r's\approx3{,}83'))],
      r'Sidan är cirka \(3{,}8\) cm.', 'Dra radierna till två närliggande hörn. Hur stor är vinkeln mellan dem?', r1(s20), tol=0.05, kg=DEC,
      enhet='cm', formaga=('problemlösning',))

    UT(FE, 3, p('I en rätvinklig triangel är en vinkel 30° och den kortaste sidan 5 cm.') + p('Bestäm triangelns omkrets exakt.'),
       [li(r'Den kortaste sidan ligger mitt emot \(30^\circ\): \(\sin30^\circ=\frac{5}{c}\)', mt(r'c=\frac{5}{1/2}=10')),
        li(r'Den andra kateten: \(\cos30^\circ=\frac{b}{10}\)', mt(r'b=10\cdot\frac{\sqrt3}{2}=5\sqrt3')),
        li(r'Omkretsen: \(5+10+5\sqrt3\)', mt(r'5+10+5\sqrt3=15+5\sqrt3'))],
       r'Omkretsen är \(15+5\sqrt3\) cm.', 'Vilken sida ligger mitt emot 30°? Använd de exakta värdena för sin 30° och cos 30°.', '15+5*sqrt(3)',
       svar='15+5*sqrt(3)', formaga=('procedur', 'begrepp'))

    UT(FR, 3, p(r'För den spetsiga vinkeln \(v\) gäller att \(\tan v=\dfrac{2}{3}\).') + p(r'Bestäm \(\sin v\) exakt.'),
       [li(r'Rita en triangel med kateterna 2 (mitt emot \(v\)) och 3 (intill \(v\))', p('Hypotenusan får du med Pythagoras sats.')),
        li(r'Pythagoras sats: \(c=\sqrt{2^2+3^2}\)', mt(r'c=\sqrt{13}')),
        li(SOH, mt(r'\sin v=\frac{2}{\sqrt{13}}'))],
       r'\(\sin v=\dfrac{2}{\sqrt{13}}\)', 'Rita en rätvinklig triangel där tan v = 2/3. Hur lång är hypotenusan?', '2/sqrt(13)', svar='2/sqrt(13)',
       formaga=('procedur', 'begrepp'))

    K(FR, 3, p('I en rätvinklig triangel är den ena kateten dubbelt så lång som den andra.') + p('Hur stor är triangelns minsta vinkel?'),
      [li(r'Kalla kateterna \(x\) och \(2x\)', p('Den minsta vinkeln ligger mitt emot den kortaste sidan x.')),
       li(TAN, mt(r'\tan v=\frac{x}{2x}=\frac12')),
       li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}0{,}5\)', mt(r'v\approx26{,}57^\circ'))],
      r'Den minsta vinkeln är cirka \(26{,}6^\circ\).', 'Kalla kateterna x och 2x. Den minsta vinkeln ligger mitt emot den kortaste sidan.',
      r1(AT(0.5)), fmt='grader', tol=0.05, kg=DEC, formaga=('problemlösning', 'begrepp'))

    K(FR, 3, p('En väg stiger 120 m på en sträcka av 2,0 km längs vägen.') + p('Hur stor är vägens lutningsvinkel?'),
      [li('Vägen är hypotenusan, och höjden ligger mitt emot vinkeln', p('Båda längderna i meter: 120 m och 2 000 m.')),
       li(SOH, mt(r'\sin v=\frac{120}{2\,000}=0{,}06')),
       li(r'Vinkeln ur sinusvärdet: \(v=\sin^{-1}0{,}06\)', mt(r'v\approx3{,}44^\circ'))],
      r'Lutningsvinkeln är cirka \(3{,}4^\circ\).', 'Sträckan är mätt längs vägen. Är den en katet eller hypotenusan? Gör om till samma enhet.',
      r1(AS(0.06)), fmt='grader', tol=0.05, kg=DEC, formaga=('procedur', 'modellering'))

    d25 = 10 / T(30) - 10 / T(50)
    K(FR, 3, p('Ett 10 m högt träd kastar en skugga. På förmiddagen är solens höjdvinkel 30° och vid lunch 50°.')
      + p('Hur mycket kortare är skuggan vid lunch?'),
      [li(TAN, al(r'\text{Förmiddag: }\frac{10}{\tan30^\circ}\approx17{,}32', r'\text{Lunch: }\frac{10}{\tan50^\circ}\approx8{,}39')),
       li('Skillnaden mellan skuggorna', mt(r'17{,}32-8{,}39\approx8{,}93'))],
      r'Skuggan är cirka \(8{,}9\) m kortare.', 'Räkna ut skuggans längd vid båda tidpunkterna. Trädet är motstående katet.', r1(d25), tol=0.05, kg=DEC,
      enhet='m', formaga=('problemlösning', 'modellering'))

    r26 = 'Hypotenusan är alltid längre än kateterna.'
    K(FE, 3, p(r'Varför är \(\sin v\lt1\) för varje spetsig vinkel \(v\) i en rätvinklig triangel?'),
      [li(SOH, p('Sinus är en kvot där hypotenusan står i nämnaren.')),
       li(r'Hypotenusan är den längsta sidan: \(c^2=a^2+b^2\gt a^2\)', p(r'Därför är \(\frac{a}{c}\lt1\).'))],
      r26, 'Vilken sida står i nämnaren i sinuskvoten? Hur lång är den jämfört med de andra?', r26, fmt='text', mr=False,
      formaga=('begrepp', 'resonemang'),
      alt=[('Sinus är en kvot mellan de två kateterna.', 'Kvoten mellan kateterna är tangens. Sinus är motstående katet delat med hypotenusan.'),
           (r26, None),
           ('Vinkeln är mindre än 90°, och sinus är alltid mindre än vinkeln.', 'Vinkeln mäts i grader och sinus är en kvot. De kan inte jämföras så.'),
           ('Kateterna är alltid lika långa.', 'Kateterna kan ha olika längd. Det är bara i en likbent rätvinklig triangel som de är lika.')])

    # ================================================================== nivå 4
    h27 = 30 / (1 / T(28) - 1 / T(46))
    K(FR, 4, p('En luftballong står still. Från punkten A syns ballongen under höjdvinkeln 28°. Man går 30 m rakt mot ballongen till punkten B, '
               'där höjdvinkeln är 46°.') + p('På vilken höjd över marken är ballongen?'),
      [li(r'Kalla höjden \(h\) och avståndet från B till punkten under ballongen \(x\)', al(r'\tan46^\circ=\frac{h}{x}', r'\tan28^\circ=\frac{h}{x+30}')),
       li(r'Uttryck avstånden i \(h\)', mt(r'x+30=\frac{h}{\tan28^\circ},\qquad x=\frac{h}{\tan46^\circ}')),
       li('Subtrahera och lös ut h', mt(r'h\left(\frac{1}{\tan28^\circ}-\frac{1}{\tan46^\circ}\right)=30\;\Rightarrow\;h\approx32{,}8'))],
      r'Ballongen är på cirka \(32{,}8\) m höjd.', 'Ställ upp två tangensekvationer med samma höjd h. Skillnaden i avstånd är 30 m.', r1(h27), tol=0.05,
      kg=DEC, enhet='m', formaga=('problemlösning', 'modellering'))

    x28 = 6 / T(30) - 6
    UT(FE, 4, p('Figuren visar en rätvinklig triangel \\(ABC\\). Punkten \\(D\\) ligger på sidan \\(AC\\).') + adfig()
       + p(r'Bestäm sträckan \(x=AD\) exakt.'),
       [li(r'Triangeln \(BCD\) har vinkeln \(45^\circ\)', mt(r'DC=BC=6\text{ cm}')),
        li(r'Triangeln \(ABC\): \(\tan30^\circ=\frac{BC}{AC}\)', mt(r'AC=\frac{6}{\tan30^\circ}=\frac{6}{1/\sqrt3}=6\sqrt3')),
        li(r'\(AD=AC-DC\)', mt(r'x=6\sqrt3-6'))],
       r'\(x=6\sqrt3-6\) cm', 'Använd triangeln BCD för att få DC och triangeln ABC för att få AC.', '6*sqrt(3)-6', svar='6*sqrt(3)-6',
       formaga=('problemlösning', 'begrepp'))
    assert nara(x28, 6 * math.sqrt(3) - 6)

    v29 = AT(1 / math.sqrt(2))
    K(FR, 4, p('En kub har sidan \\(a\\). Rymddiagonalen går från ett hörn i bottenytan till det motsatta hörnet i toppytan.')
      + p('Hur stor vinkel bildar rymddiagonalen med bottenytan?'),
      [li(r'Bottenytans diagonal: \(\sqrt{a^2+a^2}=a\sqrt2\)', p('Rymddiagonalen, bottendiagonalen och en kant bildar en rätvinklig triangel.')),
       li(TAN, mt(r'\tan v=\frac{a}{a\sqrt2}=\frac{1}{\sqrt2}')),
       li(r'Vinkeln ur tangensvärdet: \(v=\tan^{-1}\frac{1}{\sqrt2}\)', mt(r'v\approx35{,}26^\circ'))],
      r'Vinkeln är cirka \(35{,}3^\circ\).', 'Vinkeln ligger i en triangel som består av rymddiagonalen, en kant och bottenytans diagonal.',
      r1(v29), fmt='grader', tol=0.05, kg=DEC, formaga=('problemlösning', 'begrepp'))

    A30 = 5 * 4 * (2 / T(36)) / 2
    K(FR, 4, p('En regelbunden femhörning har sidan 4,0 cm.') + p('Bestäm femhörningens area.'),
      [li(r'Dela femhörningen i fem likbenta trianglar från medelpunkten', p(r'Toppvinkeln i varje triangel är \(\frac{360^\circ}{5}=72^\circ\).')),
       li(TAN, mt(r'\tan36^\circ=\frac{2{,}0}{h}\;\Rightarrow\;h=\frac{2{,}0}{\tan36^\circ}\approx2{,}753')),
       li(r'Fem trianglar: \(A=5\cdot\frac{4{,}0\cdot h}{2}\)', mt(r'A\approx5\cdot\frac{4{,}0\cdot2{,}753}{2}\approx27{,}5'))],
      r'Arean är cirka \(27{,}5\) cm².', 'Dela femhörningen i trianglar med ett hörn i medelpunkten. Dra höjden i en av dem.', r1(A30), tol=0.05,
      kg=DEC, formaga=('problemlösning',))

    UT(FE, 4, p('En rätvinklig triangel har en vinkel på 30° och omkretsen 30 cm.') + p('Bestäm hypotenusan exakt.'),
       [li(r'Sidorna uttryckta i hypotenusan \(c\)', al(r'\text{mitt emot }30^\circ:\;c\sin30^\circ=\tfrac{c}{2}', r'\text{intill }30^\circ:\;c\cos30^\circ=\tfrac{\sqrt3}{2}c')),
        li(r'Omkretsen: \(c+\frac{c}{2}+\frac{\sqrt3}{2}c=30\)', mt(r'c+\frac{c}{2}+\frac{\sqrt3}{2}c=30\;\Rightarrow\;c\cdot\frac{3+\sqrt3}{2}=30')),
        li(r'Förläng med \(3-\sqrt3\)', mt(r'c=\frac{60}{3+\sqrt3}=\frac{60(3-\sqrt3)}{9-3}=10(3-\sqrt3)=30-10\sqrt3'))],
       r'Hypotenusan är \(30-10\sqrt3\) cm.', 'Skriv alla tre sidorna med hypotenusan c och de exakta värdena för 30°.', '30-10*sqrt(3)',
       svar='30-10*sqrt(3)', formaga=('problemlösning', 'procedur'))

    d32 = 30 / T(10) + 30 / T(15)
    K(FR, 4, p('Från toppen av en 30 m hög fyr syns två båtar på var sin sida om fyren. Sänkningsvinklarna är 10° och 15°.')
      + p('Hur långt är det mellan båtarna?'),
      [li('Sänkningsvinkeln är lika stor som vinkeln vid båten', p('Fyren delar sträckan mellan båtarna i två delar.')),
       li(TAN, al(r'x_1=\frac{30}{\tan10^\circ}\approx170{,}14', r'x_2=\frac{30}{\tan15^\circ}\approx111{,}96')),
       li(r'Båtarna är på var sin sida: \(x_1+x_2\)', mt(r'170{,}14+111{,}96\approx282{,}1'))],
      r'Avståndet är cirka \(282\) m.', 'Rita en figur. Båtarna ligger på var sin sida, så avstånden ska läggas ihop.', r1(d32), tol=0.05, kg=DEC,
      enhet='m', formaga=('problemlösning', 'modellering'))
    return U


def nara(a, b, e=1e-9):
    return abs(a - b) < e


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FR, FE} <= fam, fam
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
