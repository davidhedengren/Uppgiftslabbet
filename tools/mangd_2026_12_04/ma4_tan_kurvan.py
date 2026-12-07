"""Ma4, tangenskurvan. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest ”Bestäm perioden för …” i grader och avläsningar i samma graf av \\(y=\\tan x\\). Här: perioden ur en
tabell, varför \\(\\tan90^\\circ\\) saknas (flerval), solens vinkel ur en skugga (figur), tangens som höjden på linjen
\\(x=1\\) vid enhetscirkeln (figur), asymptoter och period i radianer, alla lösningar till \\(\\tan x=3\\) på två varv (graf),
ljusfläcken från en fyr (graf, flerval), nollstället till \\(\\tan x+2\\) (graf) och vilken formel en graf har (flerval).
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text, vinkelbage
from .hjalp import Alt, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind
from .ma3c_trig_ekvationer import CX, CY, R, axlar
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 2, ['2c'], 'tan_kurvan'
IDPREFIX = 2
PER = 'Period och asymptoter för tangensfunktioner'
TOL = 'Tolka och använda tangenskurvan'
DEF = 'Tangens: \\(\\tan v=\\dfrac{\\sin v}{\\cos v}\\)'
PERIOD = 'Tangens har perioden \\(180^\\circ\\): \\(\\tan(x+180^\\circ)=\\tan x\\)'
GRA = '#94a3b8'


def tand(v):
    return math.tan(math.radians(v))


def klipp(f, lo, hi):
    """Kurva som bryts nära asymptoterna och inte går utanför grafen."""
    def g(x):
        y = f(x)
        return y if lo <= y <= hi else None
    return g


def asymptot(X, Y, x, y0, y1):
    return linje((X(x), Y(y1)), (X(x), Y(y0)), GRA, 1.4, '6 4')


def xetiketter(X, Y, y0, varden, enhet='°'):
    """Etiketter under grafen (inte på rutnätet) och små streck på x-axeln."""
    ut = ''
    for v in varden:
        s = f'{v}{enhet}'.replace('-', '−')
        ut += linje((X(v), Y(0) - 4), (X(v), Y(0) + 4), INK, 1.4) + text(X(v), Y(y0) + 18, s, 13, 'middle', '#4a5b6a')
    return ut


# ------------------------------------------------------------------ kontroller
TABV = [(20, '0{,}364'), (40, '0{,}839'), (70, '2{,}747')]
for v, s in TABV:
    nara(tand(v), float(s.replace('{,}', '.')), 0.0005)
nara(tand(220), tand(40))
nara(math.degrees(math.atan(6 / 8)), 36.87, 0.005)
nara(tand(35), 0.700, 0.0005)
nara(math.degrees(math.atan(3)), 71.57, 0.005)
L3 = [71.6, 251.6, 431.6, 611.6]
for x in L3:
    nara(tand(x), 3, 0.02)
nara(math.degrees(math.atan(-2)), -63.43, 0.005)
nara(tand(90 / 2), 1)  # tan(x/2) går genom (90°, 1)
assert abs(cosd(90)) < 1e-12 and sind(90) == 1
nara(200 * tand(45), 200)


# ------------------------------------------------------------------ figurer
TAB = ('<table class="data" style="width:100%;max-width:240px;text-align:center"><thead><tr><th scope="col">\\(x\\)</th>'
       '<th scope="col">\\(\\tan x\\)</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>\\({v}^\\circ\\)</td><td>\\({s}\\)</td></tr>' for v, s in TABV)
       + '</tbody></table>')


def fig_skugga():
    mark, fot, topp, spets = 170, (178, 170), (178, 74), (50, 170)
    sol = (250, 20)  # på strålens förlängning: lutningen är 0,75
    inre = (linje((20, mark), (340, mark), INK, 1.6)
            + linje(fot, topp, '#7c5a3a', 5)
            + f'<path d="M178 76 L204 85 L178 94 Z" fill="{ROD}"/>'
            + linje(spets, fot, '#475569', 7)
            + linje(spets, sol, '#d97706', 1.8, '7 5')
            + f'<circle cx="{sol[0]}" cy="{sol[1]}" r="13" fill="#fbbf24"/>'
            + vinkelbage(spets, 42, 0, 36.87, 'v', 58, ROD)
            + text(190, 132, '6 m', 14, 'start') + text(114, 194, '8 m', 14))
    return svg(360, 210, 'En flaggstång som är 6 m hög står på marken. Skuggan på marken är 8 m lång. En streckad solstråle går '
               'från skuggans spets till stångens topp och bildar vinkeln v med marken.', inre)


def fig_enhet():
    T = (CX + R, CY - R * tand(35))
    inre = (axlar()
            + linje((CX + R, CY + 60), (CX + R, CY - 110), INK, 1.8)
            + text(CX + R + 6, CY - 92, 'x = 1', 13, 'start', INK, True)
            + linje((CX, CY), T, ROD, 2)
            + f'<circle cx="{CX + R * cosd(35):.1f}" cy="{CY - R * sind(35):.1f}" r="4.5" fill="{BLA}"/>'
            + f'<circle cx="{T[0]:.1f}" cy="{T[1]:.1f}" r="5" fill="{ROD}"/>'
            + text(T[0] + 9, T[1] - 4, 'T', 14, 'start', ROD, True)
            + vinkelbage((CX, CY), 30, 0, 35, 'v', 44, ROD))
    return svg(420, 250, 'Enhetscirkeln och linjen x = 1 som tangerar cirkeln i punkten (1, 0). En röd stråle från origo '
               'med vinkeln v mot x-axeln går genom cirkeln och fortsätter till punkten T på linjen x = 1.', inre)


def fig_tan3():
    y0, y1 = -5, 5

    def extra(X, Y):
        return (''.join(asymptot(X, Y, a, y0, y1) for a in (90, 270, 450, 630))
                + xetiketter(X, Y, y0, (180, 360, 540, 720))
                + text(X(180), Y(3) - 8, 'y = 3', 13, 'middle', ROD, True))
    return graf(440, 250, 0, 740, y0, y1, [(klipp(lambda x: tand(x) if x <= 715 else 1e9, y0, y1), BLA)], [], [(3, '3'), (-3, '−3')],
                hlinjer=[(3, ROD, '')], marg=(40, 22, 22, 30), extra=extra,
                etikett='Grafen till y = tan x för x från 0° till 740°, med streckade asymptoter vid 90°, 270°, 450° och 630°, '
                        'och linjen y = 3. Linjen skär varje gren av kurvan en gång.')


def fig_fyr():
    y0, y1 = 0, 1400

    def extra(X, Y):
        return (asymptot(X, Y, 90, y0, y1) + text(X(89), Y(500), 'v = 90°', 13, 'end', '#475569', True)
                + xetiketter(X, Y, y0, (30, 60, 90)))
    return graf(380, 250, 0, 100, y0, y1, [(klipp(lambda v: 200 * tand(v) if v < 90 else 1e9, y0, y1), BLA)], [],
                [(400, '400'), (800, '800'), (1200, '1200')], xnamn='v', ynamn='s (m)', marg=(52, 22, 22, 30), extra=extra,
                etikett='Grafen till s = 200 tan v för v från 0° upp mot 90°. Kurvan börjar i origo och stiger allt brantare mot '
                        'den streckade linjen v = 90°.')


def fig_tanplus2():
    y0, y1 = -3.5, 6

    def extra(X, Y):
        return (asymptot(X, Y, -90, y0, y1) + asymptot(X, Y, 90, y0, y1)
                + xetiketter(X, Y, y0, (-90, -45, 45, 90))
                + text(X(-82), Y(5.1), 'y = tan x + 2', 13, 'start', BLA, True))
    return graf(360, 260, -100, 100, y0, y1, [(klipp(lambda x: tand(x) + 2, y0, y1), BLA)], [], [(-2, '−2'), (4, '4')],
                marg=(44, 22, 22, 30), extra=extra,
                etikett='Grafen till y = tan x + 2 mellan de streckade asymptoterna x = −90° och x = 90°. Kurvan skär y-axeln '
                        'i y = 2 och x-axeln en gång till vänster om y-axeln.')


def fig_halv():
    y0, y1 = -4, 4

    def extra(X, Y):
        return (asymptot(X, Y, -180, y0, y1) + asymptot(X, Y, 180, y0, y1)
                + xetiketter(X, Y, y0, (-360, -180, 90, 180, 360)))
    return graf(420, 250, -380, 380, y0, y1, [(klipp(lambda x: tand(x / 2) if abs(x) <= 360 else 1e9, y0, y1), BLA)], [], [(-2, '−2'), (1, '1'), (2, '2')],
                punkter=[(90, 1, True, INK)], marg=(44, 22, 22, 30), extra=extra,
                etikett='En tangenskurva med streckade asymptoter vid x = −180° och x = 180°. Den går genom origo och genom '
                        'punkten (90°, 1), och den skär x-axeln också vid −360° och 360°.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('perioden ur en tabell', PER,
      '<p>Tabellen visar \\(\\tan x\\) för några vinklar.</p>' + TAB
      + '<p>Bestäm \\(\\tan220^\\circ\\) med hjälp av tabellen.</p>',
      Num(0.839, None, 0.0005),
      [S(PERIOD, P('Grafen upprepar sig efter ett halvt varv, så vinklar som skiljer sig med \\(180^\\circ\\) har samma tangens.')),
       S('Skriv \\(220^\\circ\\) som en vinkel i tabellen plus \\(180^\\circ\\)', M('220^\\circ=40^\\circ+180^\\circ')),
       S('Läs av i tabellen', M('\\tan220^\\circ=\\tan40^\\circ\\approx0{,}839'))],
      '\\(\\tan220^\\circ\\approx0{,}839\\).', 'Hur många grader skiljer mellan \\(220^\\circ\\) och någon vinkel i tabellen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('flerval: varför tan 90° saknas', PER,
      '<p>Funktionen \\(y=\\tan x\\) har en asymptot vid \\(x=90^\\circ\\), eftersom \\(\\tan90^\\circ\\) inte är definierat.</p>'
      '<p>Varför är \\(\\tan90^\\circ\\) inte definierat?</p>',
      Alt([('\\(\\cos90^\\circ=0\\), och man kan inte dela med noll.', True,
            'Tangens är \\(\\dfrac{\\sin v}{\\cos v}\\), och nämnaren är noll vid \\(90^\\circ\\).'),
           ('\\(\\sin90^\\circ=0\\), och man kan inte dela med noll.', False, '\\(\\sin90^\\circ=1\\). Det är \\(\\cos90^\\circ\\) som är noll.'),
           ('Tangens har perioden \\(90^\\circ\\).', False, 'Perioden är \\(180^\\circ\\). Perioden säger inte heller var asymptoterna ligger.'),
           ('\\(\\sin90^\\circ\\) och \\(\\cos90^\\circ\\) är lika stora.', False,
            '\\(\\sin90^\\circ=1\\) och \\(\\cos90^\\circ=0\\). De är lika stora vid \\(45^\\circ\\), där \\(\\tan45^\\circ=1\\).')]),
      [S(DEF, P('Tangens är en kvot med \\(\\cos v\\) i nämnaren.')),
       S('Sätt in \\(v=90^\\circ\\)', M('\\tan90^\\circ=\\frac{\\sin90^\\circ}{\\cos90^\\circ}=\\frac{1}{0}')),
       S('Division med noll', P('Kvoten finns inte. Nära \\(90^\\circ\\) är nämnaren mycket liten, så \\(\\tan x\\) blir mycket stort '
                                'eller mycket negativt. Därför har grafen en asymptot där.'))],
      'Det beror på att \\(\\cos90^\\circ=0\\), och man kan inte dela med noll.', 'Skriv \\(\\tan v\\) med \\(\\sin v\\) och \\(\\cos v\\).', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('solens vinkel ur en skugga', TOL,
      '<p>En flaggstång är 6 m hög och kastar en 8 m lång skugga på marken.</p>{FIG}'
      '<p>Hur stor är vinkeln \\(v\\) mellan solstrålarna och marken?</p>',
      Grad(36.9, None, 0.05),
      [S('Tangens i en rätvinklig triangel: \\(\\tan v=\\dfrac{\\text{motstående katet}}{\\text{närliggande katet}}\\)',
         P('Stången är kateten mitt emot \\(v\\), och skuggan är kateten intill \\(v\\).'), M('\\tan v=\\frac{6}{8}=0{,}75')),
       S('Vinkeln med \\(\\tan^{-1}\\) på räknaren', M('v=\\tan^{-1}0{,}75\\approx36{,}9^\\circ'))],
      'Vinkeln är ungefär \\(36{,}9^\\circ\\).', 'Vilka två sidor i triangeln känner du, sett från vinkeln \\(v\\)?', 1,
      fig_skugga(), formaga=('procedur', 'modellering')),
    U('tangens som höjden på linjen x = 1', TOL,
      '<p>Figuren visar enhetscirkeln och linjen \\(x=1\\). En stråle från origo med vinkeln \\(v=35^\\circ\\) mot x-axeln '
      'fortsätter förbi cirkeln och träffar linjen i punkten T.</p>{FIG}'
      '<p>Vilken y-koordinat har T?</p>',
      Num(0.700, None, 0.005),
      [S('Strålens lutning är \\(\\dfrac{\\sin v}{\\cos v}=\\tan v\\)',
         P('Strålen går genom origo och punkten \\((\\cos v,\\ \\sin v)\\) på cirkeln. Lutningen är'),
         M('k=\\frac{\\sin v-0}{\\cos v-0}=\\tan v')),
       S('På linjen \\(x=1\\) är \\(y=k\\cdot1\\)', P('Strålen är \\(y=kx\\), så punkten T har y-koordinaten \\(\\tan v\\).'),
         M('y=\\tan35^\\circ\\approx0{,}70')),
       S('Därför heter funktionen tangens', P('Linjen \\(x=1\\) tangerar enhetscirkeln, och tangens för vinkeln är höjden '
                                              'där strålen träffar tangenten.'))],
      'T har y-koordinaten \\(\\tan35^\\circ\\approx0{,}70\\).', 'Strålen går genom origo. Vilken lutning har den?', 2,
      fig_enhet(), formaga=('begrepp', 'procedur')),
    U('asymptoter i radianer', PER,
      '<p>Var har \\(y=\\tan x\\) asymptoter i intervallet \\(0\\le x\\le2\\pi\\), där \\(x\\) är i radianer?</p>',
      Mangd([Expr('pi/2'), Expr('3*pi/2')], ['x', 'x']),
      [S(DEF, P('Asymptoterna ligger där \\(\\cos x=0\\), eftersom \\(\\tan x\\) inte är definierat där.')),
       S('\\(\\cos x=0\\) rakt upp och rakt ner på enhetscirkeln',
         M('x=\\frac{\\pi}{2}\\ (90^\\circ)\\quad\\text{och}\\quad x=\\frac{3\\pi}{2}\\ (270^\\circ)')),
       S('Avståndet mellan asymptoterna är perioden \\(\\pi\\)', M('\\frac{3\\pi}{2}-\\frac{\\pi}{2}=\\pi'))],
      'Asymptoterna är \\(x=\\dfrac\\pi2\\) och \\(x=\\dfrac{3\\pi}2\\).', 'Var är \\(\\cos x=0\\)? Hur många radianer är \\(90^\\circ\\)?', 1,
      None, raknare=False, formaga=('begrepp',), kg='Svara exakt i radianer. Skriv pi för π och en asymptot i varje fält.'),
    U('tan x = 3 på två varv', PER,
      '<p>Ekvationen \\(\\tan x=3\\) har lösningen \\(x\\approx71{,}6^\\circ\\). Figuren visar \\(y=\\tan x\\) och linjen \\(y=3\\).</p>{FIG}'
      '<p>Bestäm alla lösningar till \\(\\tan x=3\\) för \\({0^\\circ\\le x&lt;720^\\circ}\\).</p>',
      Mangd([Grad(x, None, 0.05) for x in L3], ['x'] * 4),
      [S(PERIOD, P('Lösningarna ligger ett halvt varv från varandra, en på varje gren av kurvan.'), M('x\\approx71{,}6^\\circ+n\\cdot180^\\circ')),
       S('Välj \\(n=0,\\ 1,\\ 2,\\ 3\\)', M('x\\approx71{,}6^\\circ,\\ 251{,}6^\\circ,\\ 431{,}6^\\circ,\\ 611{,}6^\\circ')),
       S('Kontroll i figuren', P('Linjen \\(y=3\\) skär fyra grenar i intervallet. Nästa lösning, '
                                 '\\(791{,}6^\\circ\\), ligger utanför intervallet.'))],
      'Lösningarna är ungefär \\(71{,}6^\\circ\\), \\(251{,}6^\\circ\\), \\(431{,}6^\\circ\\) och \\(611{,}6^\\circ\\).',
      'Hur många skärningspunkter ser du? Hur långt är det mellan två grenar?', 2,
      fig_tan3(), raknare=False, formaga=('procedur', 'begrepp')),
    U('flerval: fyrens ljusfläck', TOL,
      '<p>En fyr står 200 m från en rak strandvall. När ljusstrålen bildar vinkeln \\(v\\) med linjen rakt mot strandvallen, '
      'hamnar ljusfläcken \\(s=200\\tan v\\) meter från punkten mitt framför fyren. Figuren visar \\(s\\) som funktion av \\(v\\).</p>{FIG}'
      '<p>Vad händer med ljusfläcken när \\(v\\) närmar sig \\(90^\\circ\\)?</p>',
      Alt([('Den hamnar allt längre bort längs strandvallen, utan någon gräns.', True,
            'Grafen har en asymptot vid \\(v=90^\\circ\\). Då är strålen parallell med strandvallen och träffar den inte.'),
           ('Den stannar 200 m från punkten mitt framför fyren.', False, '\\(s=200\\) m när \\(v=45^\\circ\\). Sedan växer \\(s\\) vidare.'),
           ('Den vänder och går tillbaka mot punkten mitt framför fyren.', False,
            '\\(\\tan v\\) växer hela tiden mellan \\(0^\\circ\\) och \\(90^\\circ\\). Det är sinus som vänder vid \\(90^\\circ\\).'),
           ('Den hamnar \\(200\\cdot90=18\\,000\\) m bort.', False, 'Vinkeln multipliceras inte med 200. Det är \\(\\tan v\\) som gör det.')]),
      [S('Asymptoten: \\(\\tan v\\) saknas när \\(\\cos v=0\\), alltså vid \\(v=90^\\circ\\)',
         P('Nära \\(90^\\circ\\) blir \\(\\tan v\\) hur stort som helst, så kurvan går mot den streckade linjen utan att nå den.')),
       S('Några värden', M('s(45^\\circ)=200\\tan45^\\circ=200\\ \\text{m}'), M('s(80^\\circ)=200\\tan80^\\circ\\approx1134\\ \\text{m}')),
       S('Tolkning', P('Vid \\(v=90^\\circ\\) är strålen parallell med strandvallen och träffar den aldrig.'))],
      'Ljusfläcken hamnar allt längre bort, utan gräns. Vid \\(90^\\circ\\) träffar strålen inte strandvallen.',
      'Vad händer med grafen nära den streckade linjen?', 2,
      fig_fyr(), formaga=('begrepp', 'modellering')),
    U('nollstället till tan x + 2', TOL,
      '<p>Figuren visar grafen till \\(y=\\tan x+2\\) för \\({-90^\\circ&lt;x&lt;90^\\circ}\\).</p>{FIG}'
      '<p>I vilken punkt skär grafen x-axeln? Bestäm x-koordinaten.</p>',
      Grad(-63.4, None, 0.05),
      [S('På x-axeln är \\(y=0\\)', M('\\tan x+2=0\\ \\Leftrightarrow\\ \\tan x=-2')),
       S('Lösningen mellan asymptoterna med \\(\\tan^{-1}\\)', M('x=\\tan^{-1}(-2)\\approx-63{,}4^\\circ'),
         P('Mellan \\(-90^\\circ\\) och \\(90^\\circ\\) finns bara den här lösningen, eftersom kurvan hela tiden stiger där.')),
       S('Kontroll i figuren', P('Skärningen ligger till vänster om y-axeln, ungefär två tredjedelar av vägen mot \\(-90^\\circ\\).'))],
      'Grafen skär x-axeln vid \\(x\\approx-63{,}4^\\circ\\).', 'Sätt \\(y=0\\). Vilket värde ska \\(\\tan x\\) ha?', 2,
      fig_tanplus2(), formaga=('procedur',)),
    U('perioden för tan 2x i radianer', PER,
      '<p>Bestäm perioden för \\(y=\\tan2x\\), där \\(x\\) är i radianer.</p>',
      Expr('pi/2'),
      [S('Perioden för \\(y=\\tan bx\\): \\(T=\\dfrac{\\pi}{b}\\)', P('\\(y=\\tan x\\) har perioden \\(\\pi\\) radianer, alltså \\(180^\\circ\\).')),
       S('Sätt in \\(b=2\\)', M('T=\\frac{\\pi}{2}')),
       S('Kontroll', P('När \\(x\\) ökar med \\(\\frac\\pi2\\) ökar \\(2x\\) med \\(\\pi\\), som är en hel period för tangens.'))],
      'Perioden är \\(\\dfrac\\pi2\\).', 'Vilken period har \\(\\tan x\\) i radianer? Hur påverkar faktorn 2?', 1,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt. Skriv pi för π.'),
    U('flerval: vilken formel har grafen', PER,
      '<p>Figuren visar en tangenskurva med asymptoter vid \\(x=-180^\\circ\\) och \\(x=180^\\circ\\). Den går genom punkten '
      '\\((90^\\circ,\\ 1)\\).</p>{FIG}<p>Vilken funktion visar figuren?</p>',
      Alt([('\\(y=\\tan\\dfrac x2\\)', True, 'Perioden är \\(360^\\circ\\), och \\(\\tan\\dfrac{90^\\circ}{2}=\\tan45^\\circ=1\\).'),
           ('\\(y=\\tan x\\)', False, '\\(\\tan x\\) har asymptoter vid \\(\\pm90^\\circ\\), inte vid \\(\\pm180^\\circ\\).'),
           ('\\(y=\\tan2x\\)', False, '\\(\\tan2x\\) har perioden \\(90^\\circ\\) och en asymptot vid \\(45^\\circ\\).'),
           ('\\(y=2\\tan x\\)', False, 'Faktorn 2 framför sträcker kurvan på höjden men ändrar inte asymptoterna vid \\(\\pm90^\\circ\\).')]),
      [S('Perioden är avståndet mellan två asymptoter', M('T=180^\\circ-(-180^\\circ)=360^\\circ')),
       S('Perioden för \\(y=\\tan bx\\): \\(T=\\dfrac{180^\\circ}{b}\\)', M('\\frac{180^\\circ}{b}=360^\\circ\\ \\Rightarrow\\ b=\\frac12')),
       S('Kontroll med punkten \\((90^\\circ,\\ 1)\\)', M('\\tan\\frac{90^\\circ}{2}=\\tan45^\\circ=1'))],
      'Figuren visar \\(y=\\tan\\dfrac x2\\).', 'Hur lång är perioden i figuren? Vilken period har \\(\\tan x\\)?', 2,
      fig_halv(), raknare=False, formaga=('begrepp',)),
]
