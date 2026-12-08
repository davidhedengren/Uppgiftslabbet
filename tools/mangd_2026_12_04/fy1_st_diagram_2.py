"""Fy1, s–t-diagram (st_diagram), andra omgången. Nio uppgifter, sex på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 18 kort på nivå 1. Den här omgången har sammanhang som inte finns i första omgången (3.879–3.884): en
robotdammsugare, en simmare som vänder i bassängen, en hund som springer tillbaka till sin ägare, en vandrare som startar en
bit från parkeringen, två bilar där den ena kör om den andra, ett tåg som bromsar in (flerval om grafens form) och en
budcyklist med en paus. Delmomentet ”Lutning och area i rörelsediagram” hade bara åtta kort och får två kort där sträckan
är arean under en v–t-graf.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_st_diagram import GRON, HAST, LUTN, TOLKA, mini, stor_graf
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'st_diagram'
VARDESIFFROR = 2
NB = '\u00a0'
FART = 'Hastighet: \\(v=\\dfrac{\\Delta s}{\\Delta t}\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def prick(X, Y, t, s, farg=BLA):
    return f'<circle cx="{X(t):.1f}" cy="{Y(s):.1f}" r="4.5" fill="{farg}"/>'


# ------------------------------------------------------------------ figurer
def fig_robot():
    return stor_graf(8.8, 2.7, [(lambda t: 0.3 * t if t <= 8 else None, BLA)], [2, 4, 6, 8], [0.4, 0.8, 1.2, 1.6, 2.0, 2.4],
                     't (s)', 's (m)', 'Robotdammsugarens läge. Linjen går från 0 meter till 2,4 meter på 8 sekunder.',
                     lambda X, Y: prick(X, Y, 8, 2.4))


def fig_simmare():
    return stor_graf(98, 58, [(lambda t: 1.25 * t if t <= 40 else (50 - (t - 40) if t <= 90 else None), BLA)],
                     [10, 20, 30, 40, 50, 60, 70, 80, 90], [10, 20, 30, 40, 50], 't (s)', 'avstånd (m)',
                     'Simmarens avstånd från startväggen. Avståndet ökar till 50 meter vid 40 sekunder och minskar sedan till 0 vid 90 sekunder.',
                     lambda X, Y: prick(X, Y, 40, 50) + prick(X, Y, 90, 0))


def fig_hund():
    return stor_graf(4.6, 27, [(lambda t: 24 - 6 * t if t <= 4 else None, BLA)], [1, 2, 3, 4], [3, 6, 9, 12, 15, 18, 21, 24],
                     't (s)', 'avstånd (m)', 'Hundens avstånd från ägaren. Linjen börjar vid 24 meter och når 0 efter 4 sekunder.', ml=52, h=310)


def fig_vandrare():
    return stor_graf(2.2, 9.5, [(lambda t: 2 + 4 * t if t <= 1.5 else None, BLA)], [0.5, 1.0, 1.5, 2.0], [2, 4, 6, 8],
                     't (h)', 'avstånd (km)', 'Vandrarens avstånd från parkeringen. Linjen börjar vid 2 kilometer och når 8 kilometer efter 1,5 timmar.',
                     lambda X, Y: prick(X, Y, 0, 2) + prick(X, Y, 1.5, 8))


def fig_bilar():
    def ex(X, Y):
        return (text(X(18) + 6, Y(180) + 5, 'A', 15, 'start', BLA, True) + text(X(18) + 6, Y(150) + 16, 'B', 15, 'start', ROD, True))
    return stor_graf(20.5, 200, [(lambda t: 10 * t if t <= 18 else None, BLA), (lambda t: 60 + 5 * t if t <= 18 else None, ROD)],
                     [3, 6, 9, 12, 15, 18], [40, 80, 120, 160, 200], 't (s)', 's (m)',
                     's–t-diagram för två bilar. A börjar vid 0 meter och når 180 meter efter 18 sekunder. B börjar vid 60 meter och '
                     'når 150 meter efter 18 sekunder. Linjerna skär varandra vid 12 sekunder och 120 meter.', ex, ml=56)


def fig_tag():
    ut = (mini(30, 10, 'A', [[(0, 0.1), (1, 0.9)]])
          + mini(240, 10, 'B', [[(u / 20, 0.1 + 0.8 * (1 - (1 - u / 20) ** 2)) for u in range(21)]])
          + mini(30, 120, 'C', [[(u / 20, 0.1 + 0.8 * (u / 20) ** 2) for u in range(21)]])
          + mini(240, 120, 'D', [[(0, 0.9), (1, 0.1)]]))
    return svg(420, 220, 'Fyra s–t-diagram. A: en rät linje som stiger. B: en kurva som stiger allt långsammare och blir vågrät. '
               'C: en kurva som blir allt brantare. D: en rät linje som sjunker.', ut)


def fig_bud():
    return stor_graf(150, 560, [(lambda t: 5 * t if t <= 60 else (300 if t <= 100 else (300 + 5 * (t - 100) if t <= 140 else None)), BLA)],
                     [20, 40, 60, 80, 100, 120, 140], [100, 200, 300, 400, 500], 't (s)', 's (m)',
                     'Budcyklistens läge. Läget ökar till 300 meter vid 60 sekunder, är 300 meter fram till 100 sekunder och ökar sedan '
                     'till 500 meter vid 140 sekunder.', lambda X, Y: prick(X, Y, 140, 500), ml=56)


def fig_vt_konst():
    def ex(X, Y):
        return (f'<rect x="{X(0):.1f}" y="{Y(5):.1f}" width="{X(20) - X(0):.1f}" height="{Y(0) - Y(5):.1f}" fill="{GRON}" fill-opacity="0.18"/>')
    return stor_graf(23, 6.5, [(lambda t: 5 if t <= 20 else None, BLA)], [5, 10, 15, 20], [1, 2, 3, 4, 5, 6], 't (s)', 'v (m/s)',
                     'v–t-diagram för en cyklist. Farten är 5 meter per sekund hela tiden från 0 till 20 sekunder. Ytan under grafen är skuggad.', ex)


def fig_vt_triangel():
    def ex(X, Y):
        return (f'<polygon points="{X(0):.1f},{Y(0):.1f} {X(6):.1f},{Y(12):.1f} {X(6):.1f},{Y(0):.1f}" fill="{GRON}" fill-opacity="0.18"/>'
                + prick(X, Y, 6, 12))
    return stor_graf(7, 14, [(lambda t: 2 * t if t <= 6 else None, BLA)], [1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10, 12], 't (s)', 'v (m/s)',
                     'v–t-diagram för en bil som startar. Farten ökar jämnt från 0 till 12 meter per sekund på 6 sekunder. Ytan under grafen är skuggad.', ex)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('robotdammsugaren', HAST,
      '<p>En robotdammsugare kör rakt fram över ett golv. Diagrammet visar dess läge.</p>{FIG}<p>Hur stor fart har robotdammsugaren?</p>',
      Num(0.30, 'm/s', 1e-9),
      [givet(['\\Delta s=2{,}4\\ \\text{m}', '\\Delta t=8{,}0\\ \\text{s}'], 'farten \\(v\\).'),
       S(FART, P('Grafen är en rät linje, så farten är densamma hela tiden.'),
         M('v=\\dfrac{2{,}4\\ \\text{m}}{8{,}0\\ \\text{s}}=0{,}30\\ \\text{m/s}'))],
      'Robotdammsugaren har farten 0,30 m/s.', 'Läs av hur långt den kör och hur lång tid det tar.', 1,
      fig_robot(), formaga=('procedur',)),
    U('simmaren på väg tillbaka', HAST,
      '<p>En simmare simmar en längd i en 50-metersbassäng, vänder och simmar tillbaka. Diagrammet visar simmarens avstånd från startväggen.</p>'
      '{FIG}<p>Hur stor fart har simmaren på vägen tillbaka?</p>',
      Num(1.0, 'm/s', 1e-9),
      [givet(['\\text{vänder vid}\\ t=40\\ \\text{s}', '\\text{tillbaka vid}\\ t=90\\ \\text{s}', '\\Delta s=50\\ \\text{m}'],
             'farten \\(v\\) på vägen tillbaka.'),
       S(FART, M('\\Delta t=90\\ \\text{s}-40\\ \\text{s}=50\\ \\text{s}'), M('v=\\dfrac{50\\ \\text{m}}{50\\ \\text{s}}=1{,}0\\ \\text{m/s}'))],
      'Simmaren har farten 1,0 m/s på vägen tillbaka.', 'När vänder simmaren? När är simmaren tillbaka?', 1,
      fig_simmare(), formaga=('procedur',)),
    U('hunden som springer till sin ägare', TOLKA,
      '<p>Liam ropar på sin hund, och hunden springer tillbaka till Liam. Diagrammet visar hundens avstånd från Liam.</p>{FIG}'
      '<p>Hur långt från Liam är hunden efter 3,0 s?</p>',
      Num(6.0, 'm', 1e-9),
      [givet(['t=3{,}0\\ \\text{s}'], 'avståndet vid \\(t=3{,}0\\ \\text{s}\\).'),
       S('Läs av grafen vid \\(t=3{,}0\\ \\text{s}\\)', P('Gå upp från 3 på t-axeln till linjen och läs av på avståndsaxeln.'),
         M('s=6{,}0\\ \\text{m}')),
       S('Kontroll med farten: \\(v=\\dfrac{\\Delta s}{\\Delta t}\\)', P('Avståndet minskar med 24 m på 4,0 s, alltså 6,0 m varje sekund.'),
         M('24\\ \\text{m}-3\\cdot6{,}0\\ \\text{m}=6{,}0\\ \\text{m}'))],
      'Hunden är 6,0 m från Liam.', 'Avståndet minskar. Läs av grafen vid t = 3 s.', 1,
      fig_hund(), formaga=('procedur',)),
    U('vandraren som startar en bit från parkeringen', HAST,
      '<p>En vandrare går längs en led, bort från en parkering. Diagrammet visar vandrarens avstånd från parkeringen. '
      'Tidtagningen startar när vandraren redan har gått en bit.</p>{FIG}'
      '<p>Hur många kilometer i timmen går vandraren?</p>',
      Num(4.0, 'km/h', 1e-9),
      [givet(['s_0=2\\ \\text{km}\\ \\text{vid}\\ t=0', 's=8\\ \\text{km}\\ \\text{vid}\\ t=1{,}5\\ \\text{h}'], 'farten \\(v\\) i km/h.'),
       S(FART, P('Sträckan är skillnaden mellan läget i slutet och läget i början, inte 8 km.'),
         M('\\Delta s=8\\ \\text{km}-2\\ \\text{km}=6\\ \\text{km}'), M('v=\\dfrac{6\\ \\text{km}}{1{,}5\\ \\text{h}}=4{,}0\\ \\text{km/h}'))],
      'Vandraren går 4,0 km i timmen.', 'Hur långt går vandraren under de 1,5 timmarna?', 1,
      fig_vandrare(), formaga=('procedur',)),
    U('bilen som kör om', TOLKA,
      '<p>Två bilar, A och B, kör åt samma håll på en rak väg. Diagrammet visar bilarnas lägen.</p>{FIG}<p>Efter hur lång tid kör A om B?</p>',
      Num(12, 's', 1e-9),
      [givet(['A:\\ s=0\\ \\text{m}\\ \\text{vid}\\ t=0', 'B:\\ s=60\\ \\text{m}\\ \\text{vid}\\ t=0'], 'tiden när bilarna är på samma ställe.'),
       S('Samma läge \\(s\\) vid samma tid \\(t\\): linjerna skär varandra', P('Linjerna skär varandra vid \\(t=12\\ \\text{s}\\) och \\(s=120\\ \\text{m}\\).')),
       S('Kontroll: \\(s=s_0+vt\\)', P('Farterna är lutningarna: \\(v_A=\\dfrac{180\\ \\text{m}}{18\\ \\text{s}}=10\\ \\text{m/s}\\) och '
         '\\(v_B=\\dfrac{150\\ \\text{m}-60\\ \\text{m}}{18\\ \\text{s}}=5{,}0\\ \\text{m/s}\\).'), M('A:\\ 10\\ \\text{m/s}\\cdot12\\ \\text{s}=120\\ \\text{m}'),
         M('B:\\ 60\\ \\text{m}+5{,}0\\ \\text{m/s}\\cdot12\\ \\text{s}=120\\ \\text{m}'))],
      'A kör om B efter 12 s.', 'Var i diagrammet är bilarna på samma ställe?', 1,
      fig_bilar(), formaga=('begrepp', 'procedur')),
    U('tåget som bromsar in', TOLKA,
      '<p>Ett tåg bromsar in och stannar vid en station.</p>{FIG}<p>Vilket s–t-diagram visar tågets inbromsning?</p>',
      Alt([('Diagram A', False, 'En rät linje betyder att farten är densamma hela tiden.'),
           ('Diagram B', True, 'Lutningen blir mindre och mindre och till sist noll. Tåget saktar in och stannar.'),
           ('Diagram C', False, 'C blir brantare och brantare, alltså ökar farten.'),
           ('Diagram D', False, 'D visar att tåget kör tillbaka med samma fart hela tiden.')]),
      [S('Lutningen i ett s–t-diagram är hastigheten: \\(v=\\dfrac{\\Delta s}{\\Delta t}\\)',
         P('När tåget bromsar blir farten mindre, och grafen blir mindre och mindre brant.')),
       S('När tåget står still är \\(v=0\\)', P('Då är grafen vågrät. Det passar diagram B.'))],
      'Diagram B visar inbromsningen.', 'Hur ändras grafens lutning när farten minskar?', 2,
      fig_tag(), formaga=('begrepp',)),
    U('budcyklistens medelfart', HAST,
      '<p>En budcyklist cyklar längs en rak gata och stannar en stund för att lämna ett paket. Diagrammet visar cyklistens läge.</p>{FIG}'
      '<p>Vilken medelfart har cyklisten under hela turen, pausen inräknad?</p>',
      Num(500 / 140, 'm/s', 0.01),
      [givet(['\\Delta s=500\\ \\text{m}', '\\Delta t=140\\ \\text{s}'], 'medelfarten \\(v_m\\).'),
       S('Medelfart: \\(v_m=\\dfrac{\\Delta s}{\\Delta t}\\)', P('Pausen räknas med i tiden. Använd hela sträckan och hela tiden.'),
         M('v_m=\\dfrac{500\\ \\text{m}}{140\\ \\text{s}}\\approx3{,}6\\ \\text{m/s}'))],
      'Medelfarten är ungefär 3,6 m/s.', 'Hur långt cyklar cyklisten totalt, och hur lång tid tar hela turen?', 2,
      fig_bud(), formaga=('procedur',)),
    U('cyklistens sträcka ur en v–t-graf', LUTN,
      '<p>Diagrammet visar farten för en cyklist under 20 s.</p>{FIG}<p>Hur långt cyklar cyklisten under de 20 sekunderna?</p>',
      Num(100, 'm', 1e-9),
      [givet(['v=5{,}0\\ \\text{m/s}', 't=20\\ \\text{s}'], 'sträckan \\(s\\).'),
       S('Sträckan är arean under v–t-grafen: \\(s=v\\cdot t\\)', P('Ytan under grafen är en rektangel.'),
         M('s=5{,}0\\ \\text{m/s}\\cdot20\\ \\text{s}=100\\ \\text{m}'))],
      'Cyklisten cyklar 100 m.', 'Vad betyder ytan under grafen i ett v–t-diagram?', 1,
      fig_vt_konst(), formaga=('procedur',)),
    U('bilens sträcka när den startar', LUTN,
      '<p>En bil startar vid ett trafikljus. Diagrammet visar bilens fart de första sekunderna.</p>{FIG}'
      '<p>Hur långt har bilen kört efter 6,0 s?</p>',
      Num(36, 'm', 1e-9),
      [givet(['v=12\\ \\text{m/s}\\ \\text{vid}\\ t=6{,}0\\ \\text{s}', 'v_0=0'], 'sträckan \\(s\\) under de 6,0 sekunderna.'),
       S('Sträckan är arean under v–t-grafen: \\(s=\\dfrac{b\\cdot h}{2}\\)', P('Ytan under grafen är en triangel med basen 6,0 s och höjden 12 m/s.'),
         M('s=\\dfrac{6{,}0\\ \\text{s}\\cdot12\\ \\text{m/s}}{2}=36\\ \\text{m}'))],
      'Bilen har kört 36 m.', 'Vilken form har ytan under grafen?', 2,
      fig_vt_triangel(), formaga=('procedur',)),
]
