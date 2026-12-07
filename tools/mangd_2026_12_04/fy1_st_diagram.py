"""Fy1, s–t-diagram (st_diagram). Tio uppgifter, sex på nivå 1 och fyra på nivå 2 (2026-12-07).

Området hade 12 kort på nivå 1, och nästan alla gick ut på att läsa av en lutning eller ett läge i en enda graf. Här
finns andra frågeformer: välja det diagram som visar stillastående, välja diagrammet till en beskrivning, vem som är
snabbast, vad en kanot gör under en del av turen, startläget, farten ur en tabell, en buss i km och minuter, ett lopp
mellan två löpare, rätt v–t-diagram till ett s–t-diagram och varför en sekant inte ger hastigheten i en krökt graf.
"""
from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 3, None, 'st_diagram'
VARDESIFFROR = 2
HAST = 'Hastighet ur s-t-diagram'
TOLKA = 'Tolka och rita s-t-diagram'
LUTN = 'Lutning och area i rörelsediagram'
GRA = '#4a5b6a'
GRON = '#2f7d4a'

FART = 'Hastighet: \\(v=\\dfrac{\\Delta s}{\\Delta t}\\)'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def tal(v):
    return f'{v:g}'.replace('.', ',')


def stor_graf(x1, y1, kurvor, xt, yt, xn, yn, etikett, extra2=None, ml=52, h=290):
    def extra(X, Y):
        ut = text(X(x1), Y(0) + 38, xn, 14, 'end') + text(X(0) + 8, Y(y1) - 10, yn, 14, 'start')
        return ut + (extra2(X, Y) if extra2 else '')
    return morkt(graf(420, h, 0, x1, 0, y1, kurvor, [(v, tal(v)) for v in xt], [(v, tal(v)) for v in yt],
                      xnamn='', ynamn='', marg=(ml, 30, 40, 50), extra=extra, etikett=etikett))


def mini(x0, y0, bokst, punkter, yn='s', w=150, h=90, ymin=0.0, etik=()):
    """Litet diagram med axlar. punkter i [0,1]×[ymin,1] (y=0 vid t-axeln)."""
    X = lambda u: x0 + 12 + u * (w - 34)  # noqa: E731
    Y = lambda v: y0 + h - 12 - (v - ymin) / (1 - ymin) * (h - 24)  # noqa: E731
    ut = (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="#cfd8e3"/>'
          + linje((X(0), Y(ymin) + 4), (X(0), y0 + 6), INK, 1.4) + linje((X(0) - 4, Y(0)), (x0 + w - 6, Y(0)), INK, 1.4)
          + text(X(0) + 5, y0 + 16, yn, 12, 'start', GRA, True) + text(x0 + w - 8, Y(0) - 5, 't', 12, 'end', GRA, True)
          + text(x0 - 6, y0 + 16, bokst, 16, 'end', INK, True))
    for seg in punkter:
        ut += f'<polyline points="{" ".join(f"{X(u):.1f},{Y(v):.1f}" for u, v in seg)}" fill="none" stroke="{BLA}" stroke-width="2.6"/>'
    for u, v, s in etik:
        ut += text(X(u), Y(v) - 6, s, 12, 'middle', ROD, True)
    return ut


# ------------------------------------------------------------------ figurer
def fig_stilla():
    ut = (mini(30, 10, 'A', [[(0, 0.1), (1, 0.9)]]) + mini(240, 10, 'B', [[(0, 0.55), (1, 0.55)]])
          + mini(30, 120, 'C', [[(0, 0.9), (1, 0.1)]]) + mini(240, 120, 'D', [[(u / 20, 0.05 + 0.85 * (u / 20) ** 2) for u in range(21)]]))
    return svg(420, 220, 'Fyra s–t-diagram. A: en linje som stiger. B: en vågrät linje. C: en linje som sjunker. D: en kurva som blir allt brantare.', ut)


def fig_ella():
    ut = (mini(30, 10, 'A', [[(0, 0.1), (0.5, 0.1), (1, 0.9)]]) + mini(240, 10, 'B', [[(0, 0.1), (1, 0.9)]])
          + mini(30, 120, 'C', [[(0, 0.1), (0.5, 0.9), (1, 0.9)]]) + mini(240, 120, 'D', [[(0, 0.1), (0.5, 0.9), (1, 0.1)]]))
    return svg(420, 220, 'Fyra s–t-diagram. A: vågrät först och stiger sedan. B: stiger hela tiden. C: stiger först och är sedan vågrät. '
               'D: stiger först och sjunker sedan tillbaka.', ut)


def fig_vt_val():
    def ruta(bokst, x0, y0, vals):
        X = lambda u: x0 + 12 + u * 116  # noqa: E731
        Y = lambda v: y0 + 50 - v * 9  # noqa: E731
        ut = (f'<rect x="{x0}" y="{y0}" width="150" height="100" rx="6" fill="#fff" stroke="#cfd8e3"/>'
              + linje((X(0), y0 + 94), (X(0), y0 + 6), INK, 1.4) + linje((X(0) - 4, Y(0)), (x0 + 144, Y(0)), INK, 1.4)
              + text(x0 + 3, y0 + 16, 'v', 12, 'start', GRA, True) + text(x0 + 145, Y(0) - 5, 't', 12, 'end', GRA, True)
              + text(x0 - 6, y0 + 16, bokst, 16, 'end', INK, True))
        for i, v in enumerate(vals):
            ut += linje((X(i / 3), Y(v)), (X((i + 1) / 3), Y(v)), BLA, 2.6)
            if v:
                ut += text(X(i / 3 + 1 / 6), Y(v) + (-6 if 0 < v < 4 else 16), tal(v).replace('-', '−'), 12, 'middle', ROD, True)
        return ut
    ut = (ruta('A', 30, 10, (2, 0, 3)) + ruta('B', 240, 10, (2, 0, -3))
          + ruta('C', 30, 125, (0, 2, -3)) + ruta('D', 240, 125, (4, 4, 1)))
    return svg(420, 235, 'Fyra v–t-diagram med tre lika långa delar. A: 2, 0 och 3 m/s. B: 2, 0 och −3 m/s. C: 0, 2 och −3 m/s. '
               'D: 4, 4 och 1 m/s.', ut)


def fig_st_for_vt():
    return stor_graf(8.6, 9.5, [(lambda t: 2 * t if t <= 4 else (8 if t <= 6 else (8 - 3 * (t - 6) if t <= 8 else None)), BLA)],
                     [1, 2, 3, 4, 5, 6, 7, 8], [2, 4, 6, 8], 't (s)', 's (m)',
                     's–t-diagram. Läget ökar från 0 till 8 m mellan 0 och 4 s, är 8 m mellan 4 och 6 s och minskar till 2 m mellan 6 och 8 s.')


def fig_snabbast():
    def ex(X, Y):
        return text(X(5) + 6, Y(30) + 20, 'A', 15, 'start', BLA, True) + text(X(10) - 4, Y(30) - 8, 'B', 15, 'end', ROD, True)
    return stor_graf(11, 35, [(lambda t: 6 * t if t <= 5 else None, BLA), (lambda t: 3 * t if t <= 10 else None, ROD)],
                     [2, 4, 6, 8, 10], [10, 20, 30], 't (s)', 's (m)',
                     's–t-diagram för två löpare. Linje A når 30 m efter 5 s. Linje B når 30 m efter 10 s.', ex)


def fig_kanot():
    return stor_graf(27, 48, [(lambda t: 4 * t if t <= 10 else (40 if t <= 15 else (40 - 4 * (t - 15) if t <= 25 else None)), BLA)],
                     [5, 10, 15, 20, 25], [10, 20, 30, 40], 't (s)', 'avstånd (m)',
                     'Kanotens avstånd från stranden. Avståndet ökar till 40 m vid 10 s, är 40 m fram till 15 s och minskar till 0 vid 25 s.')


def fig_skola():
    return stor_graf(4.6, 1700, [(lambda t: 300 + 300 * t if t <= 4 else None, BLA)], [1, 2, 3, 4], [500, 1000, 1500],
                     't (min)', 'avstånd (m)', 'Saras avstånd från skolan. Linjen börjar vid 300 m och når 1 500 m efter 4 minuter.', ml=58)


def fig_buss():
    return stor_graf(11.5, 7, [(lambda t: 0.6 * t if t <= 10 else None, BLA)], [2, 4, 6, 8, 10], [2, 4, 6],
                     't (min)', 's (km)', 's–t-diagram för en buss. Linjen går från 0 km till 6 km på 10 minuter.')


def fig_lopp():
    def ex(X, Y):
        return (text(X(12.5) + 6, Y(100) + 18, 'A', 15, 'start', BLA, True) + text(X(12.5) + 6, Y(75) + 20, 'B', 15, 'start', ROD, True)
                + linje((X(0), Y(100)), (X(13.5), Y(100)), GRON, 1.4, '6 4') + text(X(1), Y(100) - 6, 'mål', 12, 'start', GRON, True))
    return stor_graf(14, 110, [(lambda t: 8 * t if t <= 12.5 else None, BLA), (lambda t: 6 * t if t <= 12.5 else None, ROD)],
                     [2.5, 5, 7.5, 10, 12.5], [20, 40, 60, 80, 100], 't (s)', 's (m)',
                     's–t-diagram för två löpare på 100 m. A når målet efter 12,5 s. B:s linje går genom 60 m vid 10 s.', ex, ml=50)


def fig_krokt():
    def ex(X, Y):
        return (linje((X(0), Y(0)), (X(4), Y(40)), ROD, 1.6, '6 4') + f'<circle cx="{X(4):.1f}" cy="{Y(40):.1f}" r="5" fill="{ROD}"/>')
    return stor_graf(4.6, 46, [(lambda t: 2.5 * t * t if t <= 4.2 else None, BLA)], [1, 2, 3, 4], [10, 20, 30, 40],
                     't (s)', 's (m)', 'En krökt s–t-graf som blir allt brantare och går genom 40 m vid 4 s. En streckad rät linje går från origo till samma punkt.', ex)


TABELL = ('<table class="data"><tr><th>t (s)</th><td>0</td><td>2,0</td><td>4,0</td><td>6,0</td></tr>'
          '<tr><th>s (m)</th><td>0</td><td>12</td><td>24</td><td>36</td></tr></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vilket diagram visar stillastående', TOLKA,
      '<p>Figuren visar fyra s–t-diagram.</p>{FIG}<p>Vilket diagram visar ett föremål som står stilla?</p>',
      Alt([('Diagram A', False, 'Läget ökar hela tiden. Föremålet rör sig med konstant fart.'),
           ('Diagram C', False, 'Läget minskar. Föremålet rör sig tillbaka mot startpunkten.'),
           ('Diagram D', False, 'Läget ökar allt snabbare. Föremålet ökar farten.'),
           ('Diagram B', True, 'Läget ändras inte med tiden.')]),
      [S('Hastigheten är lutningen: \\(v=\\dfrac{\\Delta s}{\\Delta t}\\)', P('Står föremålet stilla är \\(\\Delta s=0\\), så lutningen är noll.')),
       S('En vågrät linje har lutningen noll', P('I diagram B är läget detsamma hela tiden.'))],
      'Diagram B visar ett föremål som står stilla.', 'Hur ändras läget om föremålet står still?', 1,
      fig_stilla(), formaga=('begrepp',)),
    U('skridskoåkaren i en tabell', HAST,
      '<p>Tabellen visar läget för en skridskoåkare som åker längs en rak bana.</p>' + TABELL + '<p>Vilken fart har skridskoåkaren?</p>',
      Num(6.0, 'm/s', 1e-6),
      [givet('Läget ökar med 12 m varannan sekund. Sökt: farten \\(v\\).'),
       S(FART, M('v=\\dfrac{36\\ \\text{m}-0\\ \\text{m}}{6{,}0\\ \\text{s}-0\\ \\text{s}}=6{,}0\\ \\text{m/s}'),
         P('Läget ökar lika mycket varje sekund, så farten är konstant.'))],
      'Skridskoåkaren har farten 6,0 m/s.', 'Hur långt åker skridskoåkaren på 2,0 s?', 1,
      None, formaga=('procedur',)),
    U('vem som springer fortast', HAST,
      '<p>Diagrammet visar läget för två löpare, A och B.</p>{FIG}<p>Vem springer fortast?</p>',
      Alt([('Löpare B, eftersom B springer längre tid', False, 'B behöver dubbelt så lång tid för samma sträcka.'),
           ('Löpare A', True, 'A:s linje är brantare.'),
           ('De springer lika fort, eftersom båda kommer till 30 m', False, 'De kommer till 30 m vid olika tider.'),
           ('Det går inte att avgöra utan att veta löparnas massa', False, 'Farten bestäms av sträckan och tiden, inte av massan.')]),
      [S(FART, P('A: \\(\\dfrac{30\\ \\text{m}}{5\\ \\text{s}}=6\\ \\text{m/s}\\). B: \\(\\dfrac{30\\ \\text{m}}{10\\ \\text{s}}=3\\ \\text{m/s}\\).')),
       S('Brantare linje betyder större fart', P('A:s linje lutar mest. A springer dubbelt så fort som B.'))],
      'Löpare A springer fortast.', 'Vem når 30 m först?', 1,
      fig_snabbast(), formaga=('begrepp',)),
    U('kanoten på väg tillbaka', TOLKA,
      '<p>Diagrammet visar en kanots avstånd från stranden.</p>{FIG}<p>Vad gör kanoten mellan 15 s och 25 s?</p>',
      Alt([('Den paddlar bort från stranden', False, 'Det gör den mellan 0 och 10 s, när avståndet ökar.'),
           ('Den ligger stilla', False, 'Det gör den mellan 10 och 15 s, när avståndet är konstant.'),
           ('Den paddlar tillbaka mot stranden', True, 'Avståndet minskar från 40 m till 0.'),
           ('Den paddlar allt fortare bort från stranden', False, 'Grafen är rak och avståndet minskar. Farten är konstant.')]),
      [S('Läs av avståndet vid 15 s och 25 s', P('Avståndet minskar från 40 m till 0 m.')),
       S('Minskande avstånd betyder rörelse mot stranden', P('Lutningen är negativ: \\(v=\\dfrac{0-40\\ \\text{m}}{10\\ \\text{s}}=-4\\ \\text{m/s}\\).'))],
      'Kanoten paddlar tillbaka mot stranden.', 'Ökar eller minskar avståndet under den tiden?', 1,
      fig_kanot(), formaga=('begrepp',)),
    U('diagrammet till Ellas promenad', TOLKA,
      '<p>Ella går med konstant fart i 4 s och står sedan stilla i 4 s.</p>{FIG}<p>Vilket s–t-diagram visar Ellas promenad?</p>',
      Alt([('Diagram A', False, 'A visar att Ella först står stilla och sedan går.'),
           ('Diagram B', False, 'B visar att Ella går hela tiden.'),
           ('Diagram C', True, 'Läget ökar först och är sedan konstant.'),
           ('Diagram D', False, 'D visar att Ella går tillbaka till starten.')]),
      [S('Konstant fart ger en rät, lutande linje: \\(s=vt\\)', P('Under de första 4 s ökar läget lika mycket varje sekund.')),
       S('Stillastående ger en vågrät linje', P('Under de sista 4 s ändras inte läget. Det passar diagram C.'))],
      'Diagram C visar Ellas promenad.', 'Hur ser grafen ut när Ella står stilla?', 1,
      fig_ella(), formaga=('begrepp',)),
    U('Saras startläge', TOLKA,
      '<p>Diagrammet visar Saras avstånd från skolan när hon cyklar hem.</p>{FIG}<p>Hur långt från skolan är Sara när hon börjar cykla?</p>',
      Num(300, 'm', 1e-6),
      [givet('Sökt: avståndet vid \\(t=0\\).'),
       S('Startläget \\(s_0\\) är värdet där grafen skär s-axeln', P('Grafen börjar vid 300 m.'), M('s_0=300\\ \\text{m}'))],
      'Sara är 300 m från skolan när hon börjar cykla.', 'Läs av grafen vid t = 0.', 1,
      fig_skola(), formaga=('procedur',)),
    U('bussen i km och minuter', HAST,
      '<p>Diagrammet visar en buss som kör längs en rak landsväg.</p>{FIG}<p>Hur många kilometer i timmen kör bussen?</p>',
      Num(36, 'km/h', 1e-6),
      [givet('Ur grafen: 6 km på 10 min. Sökt: farten \\(v\\) i km/h.'),
       S('Omvandla tiden till timmar', M('10\\ \\text{min}=\\dfrac{10}{60}\\ \\text{h}=\\dfrac{1}{6}\\ \\text{h}')),
       S(FART, M('v=\\dfrac{6\\ \\text{km}}{\\tfrac{1}{6}\\ \\text{h}}=36\\ \\text{km/h}'))],
      'Bussen kör i 36 km/h.', 'Hur stor del av en timme är 10 minuter?', 2,
      fig_buss(), formaga=('procedur',)),
    U('loppet mellan A och B', HAST,
      '<p>Två löpare, A och B, springer 100 m. Diagrammet visar deras lägen.</p>{FIG}<p>Hur långt efter A är B när A går i mål?</p>',
      Num(25, 'm', 1e-6),
      [givet('A går i mål efter 12,5 s. B:s linje går genom 60 m vid 10 s. Sökt: B:s avstånd till målet vid 12,5 s.'),
       S(FART + ' för B', M('v_B=\\dfrac{60\\ \\text{m}}{10\\ \\text{s}}=6{,}0\\ \\text{m/s}')),
       S('B:s läge när A går i mål: \\(s=v\\cdot t\\)', M('s_B=6{,}0\\ \\text{m/s}\\cdot12{,}5\\ \\text{s}=75\\ \\text{m}'),
         M('100\\ \\text{m}-75\\ \\text{m}=25\\ \\text{m}'))],
      'B är 25 m efter A när A går i mål.', 'Var är B vid t = 12,5 s?', 2,
      fig_lopp(), formaga=('procedur', 'problemlösning')),
    U('rätt v–t-diagram till ett s–t-diagram', LUTN,
      '<p>Diagrammet visar läget för en robot som kör fram och tillbaka längs en rak bana.</p>{FIG}'
      '<p>Vilket av v–t-diagrammen nedan hör till robotens rörelse?</p><span class="fig">' + fig_vt_val() + '</span>',
      Alt([('Diagram A', False, 'Hastigheten mellan 6 och 8 s ska vara negativ, eftersom läget minskar.'),
           ('Diagram B', True, 'Hastigheterna är 2, 0 och −3 m/s.'),
           ('Diagram C', False, 'Roboten står inte stilla i början. Läget ökar redan från start.'),
           ('Diagram D', False, 'D visar ungefär lägena, inte hastigheterna.')]),
      [S(FART + ' för varje del', M('0\\text{ till }4\\text{ s}:\\ v=\\dfrac{8\\ \\text{m}}{4\\ \\text{s}}=2\\ \\text{m/s}'),
         M('4\\text{ till }6\\text{ s}:\\ v=0'), M('6\\text{ till }8\\text{ s}:\\ v=\\dfrac{2\\ \\text{m}-8\\ \\text{m}}{2\\ \\text{s}}=-3\\ \\text{m/s}')),
       S('Jämför med diagrammen', P('Diagram B har just värdena 2, 0 och −3 m/s.'))],
      'Diagram B hör till robotens rörelse.', 'Bestäm lutningen i s–t-diagrammet för varje del.', 2,
      fig_st_for_vt(), formaga=('begrepp', 'procedur')),
    U('sekanten i en krökt graf', HAST,
      '<p>En vagn startar och ökar farten. Diagrammet visar vagnens läge.</p>{FIG}'
      '<p>Tim delar 40 m med 4,0 s och säger att vagnens hastighet vid \\(t=4{,}0\\) s är 10 m/s. Vad är fel?</p>',
      Alt([('Han borde dela 4,0 s med 40 m', False, 'Hastighet är sträcka delat med tid, alltså m/s.'),
           ('Hastigheten kan inte bestämmas ur ett s–t-diagram', False, 'Hastigheten är lutningen, och den kan bestämmas med en tangent.'),
           ('Han har räknat ut medelhastigheten. Grafen blir allt brantare, så hastigheten vid 4,0 s är större', True,
            'Den streckade linjen är en sekant. Tangenten vid 4,0 s är brantare.'),
           ('Inget, eftersom grafen går genom origo', False, 'Att grafen börjar i origo gör inte sekanten till en tangent.')]),
      [S('Sekantens lutning är medelhastigheten: \\(v_m=\\dfrac{\\Delta s}{\\Delta t}\\)', M('v_m=\\dfrac{40\\ \\text{m}}{4{,}0\\ \\text{s}}=10\\ \\text{m/s}')),
       S('Momentanhastigheten är tangentens lutning', P('Grafen blir brantare och brantare. Tangenten vid 4,0 s lutar mer än sekanten, '
                                                         'så hastigheten där är större än 10 m/s.'))],
      'Tim har räknat ut medelhastigheten. Hastigheten vid 4,0 s är större än 10 m/s.', 'Vad är skillnaden mellan en sekant och en tangent?', 2,
      fig_krokt(), formaga=('begrepp', 'resonemang')),
]
