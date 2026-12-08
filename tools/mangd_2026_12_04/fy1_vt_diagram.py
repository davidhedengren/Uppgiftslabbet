"""Fy1, v–t-diagram (vt_diagram), tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 51 kort på nivå 1–2 men bara 15 på nivå 1. Alla kort har figur. Sammanhangen är nya: ett rullband på en
flygplats, en drönare, en kundvagn, en häst, två löpare, en tunnelbana, en sprinter och ett flygplan som taxar. Två
flerval visar fyra eller tre små diagram, där eleven känner igen konstant fart och en beskriven rörelse.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'vt_diagram'
VARDESIFFROR = 2
STR = 'Sträcka och förflyttning ur v-t-diagram'
ACC = 'Acceleration ur v-t-diagram'
TOLKA = 'Tolka och rita v-t-diagram'
GRA = '#4a5b6a'
GRON = '#2f7d4a'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def linjar(pts):
    """Styckvis linjär funktion genom punkterna [(t, v)]."""
    def f(t):
        if t < pts[0][0] - 1e-9 or t > pts[-1][0] + 1e-9:
            return None
        for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
            if t0 - 1e-9 <= t <= t1 + 1e-9:
                return v0 + (v1 - v0) * (t - t0) / (t1 - t0) if t1 > t0 else v1
        return None
    return f


def vt(w, h, tmax, vmax, kurvor, xt, yt, etikett, tnamn='t (s)', vnamn='v (m/s)', extra_ut=None):
    def extra(X, Y):
        ut = text(X(tmax), Y(0) + 38, tnamn, 14, 'end') + text(X(0) + 8, Y(vmax) - 10, vnamn, 14, 'start')
        return ut + (extra_ut(X, Y) if extra_ut else '')
    return morkt(graf(w, h, 0, tmax, 0, vmax, kurvor, [(v, str(v)) for v in xt], [(v, str(v).replace('.', ',')) for v in yt],
                      xnamn='', ynamn='', marg=(44, 30, 40, 50), extra=extra, etikett=etikett))


def mini(x0, y0, namn, pts, w=150, h=96):
    """Litet v–t-diagram utan skala. pts i enheter 0–1."""
    ut = linje((x0, y0 + h), (x0 + w, y0 + h), INK, 1.4) + linje((x0, y0 + h), (x0, y0), INK, 1.4)
    ut += text(x0 + w, y0 + h + 16, 't', 13, 'end', INK) + text(x0 + 6, y0 + 4, 'v', 13, 'start', INK)
    p = ' '.join(f'{x0 + 8 + a * (w - 16):.1f},{y0 + h - b * (h - 12):.1f}' for a, b in pts)
    ut += f'<polyline points="{p}" fill="none" stroke="{BLA}" stroke-width="2.6" stroke-linejoin="round"/>'
    return ut + text(x0 - 12, y0 + 10, namn, 16, 'middle', ROD, True)


# ------------------------------------------------------------------ figurer
def fig_fyra():
    ut = (mini(40, 20, 'A', [(0, 0.1), (1, 0.9)]) + mini(260, 20, 'B', [(0, 0.6), (1, 0.6)])
          + mini(40, 160, 'C', [(0, 0.9), (1, 0.1)]) + mini(260, 160, 'D', [(0, 0), (0.5, 0.7), (1, 0.7)]))
    return svg(440, 290, 'Fyra v–t-diagram. A: farten ökar jämnt. B: vågrät linje, farten är konstant och inte noll. '
                         'C: farten minskar jämnt. D: farten ökar och är sedan konstant.', ut)


def fig_tre_tag():
    ut = (mini(40, 20, 'A', [(0, 0), (0.3, 0), (0.6, 0.8), (1, 0.8)]) + mini(260, 20, 'B', [(0, 0.8), (0.4, 0.8), (0.7, 0), (1, 0)])
          + mini(150, 160, 'C', [(0, 0), (0.5, 0.8), (1, 0)]))
    return svg(440, 290, 'Tre v–t-diagram. A: farten är noll en stund, ökar sedan och blir konstant. B: farten är konstant, '
                         'minskar sedan till noll och förblir noll. C: farten ökar och minskar sedan till noll.', ut)


def fig_rullband():
    return vt(420, 260, 50, 1.0, [(linjar([(0, 0.75), (40, 0.75)]), BLA)], (10, 20, 30, 40, 50), (0.25, 0.5, 0.75, 1.0),
              'Farten för en resväska på ett rullband: konstant 0,75 m/s från 0 till 40 s.')


def fig_dronare():
    return vt(420, 260, 5, 8, [(linjar([(0, 0), (3, 6), (5, 6)]), BLA)], (1, 2, 3, 4, 5), (2, 4, 6, 8),
              'Drönarens fart uppåt: ökar jämnt från 0 till 6 m/s under de första 3 s och är sedan konstant 6 m/s.')


def fig_kundvagn():
    return vt(420, 260, 4, 1.6, [(linjar([(0, 1.2), (3, 0), (4, 0)]), BLA)], (1, 2, 3, 4), (0.4, 0.8, 1.2, 1.6),
              'Kundvagnens fart: minskar jämnt från 1,2 m/s vid 0 s till 0 vid 3 s och är sedan 0.')


def fig_hast():
    return vt(420, 260, 60, 16, [(linjar([(0, 0), (10, 4), (20, 4), (30, 14), (50, 14), (60, 4)]), BLA)],
              (10, 20, 30, 40, 50, 60), (4, 8, 12, 16),
              'Hästens fart: ökar till 4 m/s vid 10 s, konstant till 20 s, ökar till 14 m/s vid 30 s, konstant till 50 s '
              'och minskar till 4 m/s vid 60 s.')


def fig_loparna():
    def extra(X, Y):
        return text(X(1.6), Y(8.4), 'A', 15, 'middle', ROD, True) + text(X(3.5), Y(4.9), 'B', 15, 'middle', GRON, True)
    return vt(420, 260, 6, 10, [(linjar([(0, 0), (2, 8), (6, 8)]), ROD), (linjar([(0, 0), (4, 8), (6, 8)]), GRON)],
              (1, 2, 3, 4, 5, 6), (2, 4, 6, 8, 10),
              'Två löpare. A når 8 m/s efter 2 s och B når 8 m/s efter 4 s. Sedan har båda den konstanta farten 8 m/s.',
              extra_ut=extra)


def fig_tunnelbana():
    return vt(420, 260, 60, 20, [(linjar([(0, 0), (10, 15), (40, 15), (55, 0)]), BLA)], (10, 20, 30, 40, 50, 60),
              (5, 10, 15, 20),
              'Tunnelbanetågets fart: ökar jämnt till 15 m/s på 10 s, är konstant till 40 s och minskar jämnt till 0 vid 55 s.')


def fig_sprinter():
    return vt(420, 260, 12, 12, [(linjar([(0, 0), (4, 10), (12, 10)]), BLA)], (2, 4, 6, 8, 10, 12), (2, 4, 6, 8, 10, 12),
              'Sprinterns fart: ökar jämnt från 0 till 10 m/s under de första 4 s och är sedan konstant 10 m/s fram till 12 s.')


def fig_flygplan():
    return vt(420, 260, 25, 48, [(linjar([(0, 0), (20, 36), (25, 36)]), BLA)], (5, 10, 15, 20, 25), (12, 24, 36, 48),
              'Flygplanets fart i km/h: ökar jämnt från 0 till 36 km/h på 20 s och är sedan konstant.', vnamn='v (km/h)')


def uppgifter():
    return [
    U('vilket diagram visar konstant fart', TOLKA,
      '<p>Figuren visar fyra v–t-diagram.</p>{FIG}<p>Vilket diagram visar en rörelse med konstant fart hela tiden?</p>',
      Alt([('B', True, 'Linjen är vågrät, så farten ändras inte.'),
           ('A', False, 'Linjen lutar uppåt, så farten ökar.'),
           ('C', False, 'Linjen lutar nedåt, så farten minskar.'),
           ('D', False, 'Farten ökar i början och är konstant först efter en stund.')]),
      [S('Konstant fart i ett v–t-diagram', P('Farten ändras inte, så grafen är en vågrät linje.')),
       S('Jämför diagrammen', P('Bara B är vågrätt hela tiden. A ökar, C minskar och D ökar först.'))],
      'Diagram B visar konstant fart.', 'Hur ser grafen ut när farten inte ändras?', 1,
      fig_fyra(), raknare=False, formaga=('begrepp',)),
    U('tåget som startar', TOLKA,
      '<p>Ett tåg står stilla vid en perrong. Sedan startar det, ökar farten och kör till slut med konstant fart.</p>{FIG}'
      '<p>Vilket diagram passar till beskrivningen?</p>',
      Alt([('A', True, 'Farten är först noll, ökar och blir sedan konstant.'),
           ('B', False, 'B beskriver ett tåg som bromsar in och stannar.'),
           ('C', False, 'I C bromsar tåget till slut och stannar.'),
           ('Inget av dem', False, 'A stämmer med alla tre delarna av beskrivningen.')]),
      [S('Dela upp beskrivningen', P('Står stilla: \\(v=0\\). Startar: farten ökar. Konstant fart: vågrät linje över noll.')),
       S('Hitta diagrammet', P('A börjar på noll, lutar sedan uppåt och blir till slut vågrätt.'))],
      'Diagram A passar.', 'Vilken fart har tåget medan det står stilla?', 1,
      fig_tre_tag(), raknare=False, formaga=('begrepp',)),
    U('resväskan på rullbandet', STR,
      '<p>En resväska ligger på ett rullband på en flygplats. Diagrammet visar väskans fart.</p>{FIG}'
      '<p>Hur långt förflyttas väskan på 40 s?</p>',
      Num(30, 'm', 0.3),
      [S('Sträckan är arean under grafen', P('Arean är en rektangel med bredden 40 s och höjden 0,75 m/s.')),
       S('Konstant fart: \\(s=vt\\)', M('s=0{,}75\\ \\text{m/s}\\cdot40\\ \\text{s}=30\\ \\text{m}'))],
      'Väskan förflyttas 30 m.', 'Vilken form har ytan under grafen?', 1,
      fig_rullband(), formaga=('procedur',)),
    U('drönaren stiger', ACC,
      '<p>En drönare lyfter rakt uppåt från marken. Diagrammet visar dess fart.</p>{FIG}'
      '<p>Hur stor är drönarens acceleration under de första 3 s?</p>',
      Num(2.0, 'm/s²', 0.02),
      [S('Accelerationen är grafens lutning: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('Farten ökar från 0 till 6 m/s på 3 s.')),
       S('Räkna', M('a=\\dfrac{6\\ \\text{m/s}-0}{3\\ \\text{s}}=2{,}0\\ \\text{m/s}^2'))],
      'Accelerationen är 2,0 m/s².', 'Hur mycket ökar farten, och på hur lång tid?', 1,
      fig_dronare(), raknare=False, formaga=('procedur',)),
    U('kundvagnen rullar och stannar', STR,
      '<p>Du släpper en kundvagn, och den rullar och stannar. Diagrammet visar kundvagnens fart.</p>{FIG}'
      '<p>Hur långt rullar kundvagnen innan den stannar?</p>',
      Num(1.8, 'm', 0.02),
      [S('Sträckan är arean under grafen', P('Ytan är en triangel med basen 3 s och höjden 1,2 m/s.')),
       S('Triangelns area: \\(s=\\dfrac{bh}{2}\\)', M('s=\\dfrac{3\\ \\text{s}\\cdot1{,}2\\ \\text{m/s}}{2}=1{,}8\\ \\text{m}'))],
      'Kundvagnen rullar 1,8 m.', 'Vilken form har ytan under grafen?', 1,
      fig_kundvagn(), raknare=False, formaga=('procedur',)),
    U('hästens högsta fart', TOLKA,
      '<p>En ryttare rider ut på en sandbana. Diagrammet visar hästens fart.</p>{FIG}'
      '<p>Under hur lång tid håller hästen sin högsta fart?</p>',
      Num(20, 's', 0.2),
      [S('Den högsta farten', P('Grafen ligger högst, på 14 m/s, mellan 30 s och 50 s.')),
       S('Tiden', M('50\\ \\text{s}-30\\ \\text{s}=20\\ \\text{s}'))],
      'Hästen håller sin högsta fart i 20 s.', 'Var ligger grafen högst?', 1,
      fig_hast(), raknare=False, formaga=('procedur',)),
    U('vem accelererar mest', ACC,
      '<p>Två löpare, A och B, startar samtidigt. Diagrammet visar deras fart.</p>{FIG}'
      '<p>Vilken löpare har störst acceleration i början?</p>',
      Alt([('A', True, 'A:s graf är brantast i början. A når 8 m/s på 2 s, B behöver 4 s.'),
           ('B', False, 'B når samma fart men behöver dubbelt så lång tid.'),
           ('Lika stor', False, 'De når samma fart, men på olika lång tid.'),
           ('Det går inte att avgöra', False, 'Lutningen i diagrammet visar accelerationen.')]),
      [S('Accelerationen är lutningen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', P('En brantare graf betyder större acceleration.')),
       S('Jämför', M('a_A=\\dfrac{8\\ \\text{m/s}}{2\\ \\text{s}}=4\\ \\text{m/s}^2'), M('a_B=\\dfrac{8\\ \\text{m/s}}{4\\ \\text{s}}=2\\ \\text{m/s}^2'))],
      'Löpare A har störst acceleration i början.', 'Vilken graf är brantast?', 1,
      fig_loparna(), raknare=False, formaga=('begrepp', 'procedur')),
    U('tunnelbanan mellan två stationer', STR,
      '<p>Diagrammet visar ett tunnelbanetågs fart från en station till nästa.</p>{FIG}'
      '<p>Hur långt är det mellan stationerna?</p>',
      Num(637.5, 'm', 6.4),
      [S('Sträckan är arean under grafen', P('Dela ytan i tre delar: en triangel, en rektangel och en triangel.')),
       S('Räkna delarna', M('s_1=\\dfrac{10\\ \\text{s}\\cdot15\\ \\text{m/s}}{2}=75\\ \\text{m}'),
         M('s_2=30\\ \\text{s}\\cdot15\\ \\text{m/s}=450\\ \\text{m}'),
         M('s_3=\\dfrac{15\\ \\text{s}\\cdot15\\ \\text{m/s}}{2}=112{,}5\\ \\text{m}')),
       S('Lägg ihop', M('s=75+450+112{,}5\\ \\text{m}\\approx640\\ \\text{m}'))],
      'Det är ungefär 640 m mellan stationerna.', 'Dela upp ytan under grafen i enkla figurer.', 2,
      fig_tunnelbana(), formaga=('procedur',)),
    U('sprinterns medelfart', STR,
      '<p>Diagrammet visar farten för en sprinter under ett lopp.</p>{FIG}<p>Hur stor är sprinterns medelfart under de 12 s '
      'som loppet varar?</p>',
      Num(100 / 12, 'm/s', 100 / 12 * 0.01),
      [S('Sträckan är arean under grafen', M('s_1=\\dfrac{4\\ \\text{s}\\cdot10\\ \\text{m/s}}{2}=20\\ \\text{m}'),
         M('s_2=8\\ \\text{s}\\cdot10\\ \\text{m/s}=80\\ \\text{m}'), P('Hela sträckan är \\(20+80=100\\) m.')),
       S('Medelfart: \\(v_m=\\dfrac{s}{t}\\)', M('v_m=\\dfrac{100\\ \\text{m}}{12\\ \\text{s}}\\approx8{,}3\\ \\text{m/s}'))],
      'Medelfarten är ungefär 8,3 m/s.', 'Hur långt springer sprintern?', 2,
      fig_sprinter(), formaga=('procedur',)),
    U('flygplanet som taxar', ACC,
      '<p>Ett flygplan taxar ut mot startbanan. Diagrammet visar farten i km/h.</p>{FIG}'
      '<p>Hur stor är flygplanets acceleration under de första 20 s?</p>',
      Num(0.5, 'm/s²', 0.005),
      [S('Omvandla farten till m/s', M('36\\ \\text{km/h}=\\dfrac{36}{3{,}6}\\ \\text{m/s}=10\\ \\text{m/s}')),
       S('Accelerationen: \\(a=\\dfrac{\\Delta v}{\\Delta t}\\)', M('a=\\dfrac{10\\ \\text{m/s}}{20\\ \\text{s}}=0{,}50\\ \\text{m/s}^2'))],
      'Accelerationen är 0,50 m/s².', 'Vilken enhet har farten på axeln?', 2,
      fig_flygplan(), formaga=('procedur',)),
    ]


UPPG = uppgifter()
