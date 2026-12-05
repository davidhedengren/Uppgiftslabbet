"""Fy1 kapitel 3: nya varierade kort i s-t-diagram, a-t-diagram och acceleration (2026-12-05, omgång 14).

Användaren 2026-12-05: ”fortsätt”. st_diagram, at_diagram och acceleration hade 30, 38 och 36 kort på nivå 1–2.
Diagramkorten har egna SVG-figurer med rutnät i #A29EA8 (1,2) som de befintliga a-t-korten. Testet
fysik1-kapitel3 räknar om svaren (fall sist i varje lista, ”varierade kort 2026-12-05”). Hjälpfunktionerna kommer
från bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_K3_DIAGRAM_ACCELERATION_2026-12-05.md.
python tools/bygg-fy1-k3-diagram-acceleration-2026-12-05.py [--skriv]"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
facit, A, NY = NV.facit, NV.A, NV.NY
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']

HS = ('Hastighet ur s-t-diagram', 'st_diagram__lutning_och_area_i_rorelsediagram')
TS = ('Tolka och rita s-t-diagram', 'st_diagram__tolka_och_rita_rorelsediagram')
HA = ('Hastighetsändring ur a-t-diagram', None)
TA = ('Tolka a-t-diagram', 'at_diagram__tolka_och_rita_rorelsediagram')
MA = ('Medelacceleration', 'konstacc__konstant_acceleration')
HT = ('Hastighet och tid vid konstant acceleration', 'konstacc__konstant_acceleration')

LUT = r'Hastigheten är grafens lutning: \(v=\dfrac{\Delta s}{\Delta t}\)'
AREA = r'Hastighetsändringen är arean under grafen: \(\Delta v=a\cdot\Delta t\)'
MACC = r'Medelacceleration: \(a=\dfrac{\Delta v}{\Delta t}\)'
VAT = r'Hastighet vid konstant acceleration: \(v=v_0+at\)'
MV = r'Medelhastighet: \(v_m=\dfrac{\Delta s}{\Delta t}\)'
MF = r'Medelfart: \(\text{medelfart}=\dfrac{\text{sträcka}}{\text{tid}}\)'

X0, X1, Y0, Y1 = 60, 400, 40, 220
BLA, ROD = '#216d87', '#c0392b'

# Givet och sökt (agent/FACITMALL.md) först i facit för flerstegsuppgifterna; läggs in av kort().
GS = {
    '3.830': [r'v_0=0', r'a=2\ \mathrm{m/s^2}\ \text{från 0 till 5 s},\quad a=0\ \text{från 5 till 10 s}', r'\text{Sökt: sträckan }s'],
    '3.831': [r'v_0=0,\quad a=1{,}5\ \mathrm{m/s^2}\ \text{från 0 till 4 s}', r'v=0\ \text{vid }t=12\ \mathrm s', r'\text{Sökt: accelerationen }a\ \text{mellan 4 och 12 s}', r'\text{Bilens färdriktning räknas positiv.}'],
    '3.846': [r'v_0=0,\quad v=100\ \mathrm{km/h},\quad\Delta t=4{,}0\ \mathrm s', r'\text{Sökt: medelaccelerationen }a'],
    '3.849': [r'v_0=0,\quad v_1=9{,}0\ \mathrm{m/s}\ \text{vid }t_1=2{,}5\ \mathrm s', r'v_2=10{,}8\ \mathrm{m/s}', r'\text{Sökt: tiden }t_2'],
    '3.850': [r'v_0=54\ \mathrm{km/h},\quad a=2{,}0\ \mathrm{m/s^2},\quad t=5{,}0\ \mathrm s', r'\text{Sökt: farten }v\ \text{i km/h}'],
    '3.851': [r'v_0=0,\quad a_1=2{,}5\ \mathrm{m/s^2}\ \text{i }4{,}0\ \mathrm s', r'a_2=-2{,}0\ \mathrm{m/s^2}\ \text{tills }v=0', r'\text{Sökt: tiden från start till stopp}', r'\text{Bilens färdriktning räknas positiv.}'],
}


def tal(v):
    return (f'{v:g}').replace('.', ',').replace('-', '−')


def diagram(xmax, xsteg, ymin, ymax, ysteg, ylab, serier, aria, etiketter=(), punkter=(), xlab='t (s)', xetikett=1):
    """serier: [(punkter, färg, streckad)]; etiketter: [(x, y, text, färg)] i datakoordinater."""
    X = lambda x: X0 + (X1 - X0) * x / xmax
    Y = lambda y: Y1 - (Y1 - Y0) * (y - ymin) / (ymax - ymin)
    o = [f'<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" width="460" height="270" viewBox="0 0 460 270" role="img" aria-label="{aria}">'
         f'<title>{aria}</title><rect x="1" y="1" width="458" height="268" rx="10" fill="#fff" stroke="#dce4ed"/>']
    t = lambda x, y, s, anc='middle', bold=False: (f'<text font-size="14" x="{x:.1f}" y="{y:.1f}" font-family="Arial,sans-serif" text-anchor="{anc}" '
                                                   f'fill="#5b6773"{" font-weight=\"bold\"" if bold else ""}>{s}</text>')
    n = round(xmax / xsteg)
    for i in range(n + 1):
        x = X(i * xsteg)
        o.append(f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y1}" stroke="#A29EA8" stroke-width="1.2"/>')
        if i and i % xetikett == 0:
            o.append(t(x, Y1 + 18, tal(i * xsteg)))
    m = round((ymax - ymin) / ysteg)
    for j in range(m + 1):
        v = ymin + j * ysteg
        y = Y(v)
        o.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#A29EA8" stroke-width="1.2"/>')
        o.append(t(X0 - 7, y + 4, tal(round(v, 6)), 'end'))
    o.append(f'<line x1="{X0}" y1="{Y(0) if ymin < 0 else Y1:.1f}" x2="{X1 + 8}" y2="{Y(0) if ymin < 0 else Y1:.1f}" stroke="#34495e" stroke-width="1.8"/>')
    o.append(f'<line x1="{X0}" y1="{Y1}" x2="{X0}" y2="{Y0 - 8}" stroke="#34495e" stroke-width="1.8"/>')
    o.append(t(X0, Y0 - 14, ylab, bold=True))
    o.append(t(X1 + 14, (Y(0) if ymin < 0 else Y1) + 5, xlab, 'start', True))
    for pts, farg, streck in serier:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            if xa == xb:
                o.append(f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" y2="{Y(yb):.1f}" stroke="{farg}" stroke-width="1.4" stroke-dasharray="4 4"/>')
        if streck:
            o.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="none" stroke="{farg}" stroke-width="2" stroke-dasharray="7 5"/>')
        else:
            bit, akt = [], [pts[0]]
            for p in pts[1:]:
                if p[0] == akt[-1][0]:
                    bit.append(akt)
                    akt = [p]
                else:
                    akt.append(p)
            bit.append(akt)
            for b in bit:
                if len(b) > 1:
                    o.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in b)}" fill="none" stroke="{farg}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>')
    for x, y in punkter:
        o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{BLA}" stroke="#fff" stroke-width="1.5"/>')
    for x, y, s, farg in etiketter:
        b = len(s) * 9 + 8
        o.append(f'<rect x="{X(x) - b / 2:.1f}" y="{Y(y) - 15:.1f}" width="{b:.1f}" height="20" rx="4" fill="#fff" opacity="0.9"/>'
                 f'<text font-size="15" x="{X(x):.1f}" y="{Y(y):.1f}" font-family="Arial,sans-serif" text-anchor="middle" fill="{farg}" font-weight="bold">{s}</text>')
    o.append('</svg></span>')
    return ''.join(o)


def kort(id_, omr, fam, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None):
    if id_ in GS:
        rad = '\\\\'.join(GS[id_])
        s = s.replace('<ol class="facit-steglista" role="list">', '<ol class="facit-steglista" role="list"><li><p class="facit-rubrik">Givet och sökt</p>'
                      f'<div class="facit-matte">\\[\\begin{{gathered}}{rad}\\end{{gathered}}\\]</div></li>', 1)
    NV.kort(id_, omr, fam[0], fam[1], typ, tn, t, s, h, formaga, svar=svar, alt=alt, kg=kg)
    u = NY[-1]
    u['kap'] = 3
    if u['familjNyckel'] is None:
        del u['familjNyckel']


def p(s):
    return f'<p>{s}</p>'


# ======================== s-t-diagram ========================
kort('3.800', 'st_diagram', HS, 'snigelns fart', 1,
     p('En snigel kryper längs en planka. Figuren visar ett s-t-diagram för snigeln.') +
     diagram(8, 1, 0, 16, 2, 's (cm)', [([(0, 0), (8, 16)], BLA, False)], 's-t-diagram: rät linje från 0 cm vid 0 s till 16 cm vid 8 s.') +
     p('Vilken fart har snigeln?'),
     facit([('Läs av två punkter på linjen', r'$$(0\ \mathrm s;\ 0\ \mathrm{cm})\quad\text{och}\quad(8\ \mathrm s;\ 16\ \mathrm{cm})'),
            (LUT, r'$$v=\frac{16-0}{8-0}\ \mathrm{cm/s}=2\ \mathrm{cm/s}')], '2 cm/s.'),
     '<p>Hur långt kryper snigeln på 8 s?</p>', P, svar=(2, 'cm/s', 2))
kort('3.801', 'st_diagram', TS, 'kattens läge vid en viss tid', 1,
     p('En katt smyger längs en rak häck. Se diagrammet.') +
     diagram(10, 1, 0, 14, 2, 's (m)', [([(0, 2), (10, 12)], BLA, False)], 's-t-diagram: rät linje från 2 m vid 0 s till 12 m vid 10 s.') +
     p('Vilket läge har katten vid t = 6 s?'),
     facit([(r'Läs av grafen vid \(t=6\ \mathrm s\)', 'Gå rakt upp från 6 s på tidsaxeln till linjen och sedan rakt åt vänster till lägesaxeln.'),
            (r'Kontroll med lutningen: \(s=s_0+vt\)', r'$$s=2+1\cdot6=8\ \mathrm m')], '8 m.'),
     '<p>Gå rakt upp från 6 s till linjen.</p>', P, svar=(8, 'm', 2))
kort('3.802', 'st_diagram', TS, 'bussens sträcka före hållplatsen', 1,
     p('En buss kör längs en rak gata och stannar vid en hållplats. Diagrammet visar bussens läge.') +
     diagram(60, 10, 0, 500, 100, 's (m)', [([(0, 0), (40, 400), (60, 400)], BLA, False)],
             's-t-diagram: rät linje från 0 m vid 0 s till 400 m vid 40 s, sedan horisontell till 60 s.') +
     p('Hur långt kör bussen innan den stannar?'),
     facit([(r'Sträckan är ändringen i läge: \(\Delta s=s_{\text{slut}}-s_{\text{start}}\)', r'$$\Delta s=400-0=400\ \mathrm m'),
            ('Bussen står stilla där grafen är horisontell', 'Från 40 s ändras inte läget, så bussen står vid hållplatsen.')], '400 m.'),
     '<p>Var slutar läget att ändras?</p>', P, svar=(400, 'm', 2))
kort('3.803', 'st_diagram', HS, 'när hunden springer snabbast', 1,
     p('Diagrammet visar en hunds läge längs en rak stig. Färden har tre delar, A, B och C.') +
     diagram(12, 1, 0, 30, 5, 's (m)', [([(0, 0), (4, 8), (6, 20), (12, 26)], BLA, False)],
             's-t-diagram i tre delar: A från 0 till 8 m på 4 s, B från 8 till 20 m på 2 s, C från 20 till 26 m på 6 s.',
             etiketter=[(1.6, 7, 'A', ROD), (4.3, 16, 'B', ROD), (9, 27.5, 'C', ROD)]) +
     p('Under vilken del springer hunden snabbast?'),
     facit([(LUT, 'Brantast graf betyder störst hastighet.'),
            ('Jämför delarna', r'$$v_A=\frac{8}{4}=2\ \mathrm{m/s},\quad v_B=\frac{12}{2}=6\ \mathrm{m/s},\quad v_C=\frac{6}{6}=1\ \mathrm{m/s}')],
           'Under del B.'),
     '<p>Vilken del av grafen är brantast?</p>', B,
     alt=[A('Del A', False, 'Under A ökar läget 8 m på 4 s, alltså 2 m/s.'),
          A('Del B', True, 'Rätt. Grafen är brantast där, 6 m/s.'),
          A('Del C', False, 'Del C är den längsta delen i tid, men lutningen är minst, 1 m/s.')])
kort('3.804', 'st_diagram', TS, 'tid för 100 m med elsparkcykel', 1,
     p('En elsparkcykel kör på en rak cykelbana. I figuren visas dess läge.') +
     diagram(30, 5, 0, 120, 20, 's (m)', [([(0, 0), (25, 100), (30, 120)], BLA, False)],
             's-t-diagram: rät linje från 0 m vid 0 s till 120 m vid 30 s.') +
     p('Hur lång tid tar det för elsparkcykeln att köra de första 100 m?'),
     facit([(r'Läs av grafen vid \(s=100\ \mathrm m\)', 'Gå rakt åt höger från 100 m till linjen och sedan rakt ned till tidsaxeln.'),
            (r'Kontroll med lutningen: \(t=\dfrac{s}{v}\)', r'$$v=\frac{120}{30}=4\ \mathrm{m/s},\qquad t=\frac{100}{4}=25\ \mathrm s')], '25 s.'),
     '<p>Gå rakt åt höger från 100 m på lägesaxeln.</p>', P, svar=(25, 's', 2))
kort('3.814', 'st_diagram', TS, 'båtens startavstånd från bryggan', 1,
     p('En båt kör rakt bort från en brygga. Diagrammet visar båtens avstånd från bryggan.') +
     diagram(10, 1, 0, 70, 5, 's (m)', [([(0, 15), (10, 65)], BLA, False)], 's-t-diagram: rät linje från 15 m vid 0 s till 65 m vid 10 s.') +
     p('Hur långt från bryggan var båten när mätningen startade?'),
     facit([(r'Startläget är grafens värde vid \(t=0\): \(s_0=s(0)\)', 'Linjen skär lägesaxeln vid 15 m.')], '15 m.'),
     '<p>Var börjar grafen?</p>', P, svar=(15, 'm', 2))
kort('3.805', 'st_diagram', HS, 'hiss på väg nedåt', 2,
     p('En hiss åker nedåt. Diagrammet visar hissens höjd över marken.') +
     diagram(10, 1, 0, 30, 5, 'h (m)', [([(0, 30), (10, 0)], BLA, False)], 's-t-diagram: höjden minskar linjärt från 30 m vid 0 s till 0 m vid 10 s.') +
     p('Vilken hastighet har hissen?'),
     facit([('Läs av två punkter på linjen', r'$$(0\ \mathrm s;\ 30\ \mathrm m)\quad\text{och}\quad(10\ \mathrm s;\ 0\ \mathrm m)'),
            (r'Hastigheten är grafens lutning: \(v=\dfrac{\Delta h}{\Delta t}\)',
             [r'$$v=\frac{0-30}{10-0}\ \mathrm{m/s}=-3\ \mathrm{m/s}', 'Minustecknet visar att hissen åker nedåt.'])], '−3 m/s.'),
     '<p>Höjden minskar. Vilket tecken får hastigheten?</p>', P, svar=(-3, 'm/s', 2), kg='Hastighet uppåt räknas positiv.')
kort('3.806', 'st_diagram', HS, 'cyklistens medelhastighet', 2,
     p('En cyklist åker längs en rak väg enligt diagrammet.') +
     diagram(10, 1, 0, 40, 4, 's (m)', [([(0, 0), (4, 24), (10, 36)], BLA, False)], 's-t-diagram: från 0 m vid 0 s till 24 m vid 4 s och 36 m vid 10 s.') +
     p('Beräkna cyklistens medelhastighet under de tio sekunderna.'),
     facit([('Läs av start och slut', r'$$(0\ \mathrm s;\ 0\ \mathrm m)\quad\text{och}\quad(10\ \mathrm s;\ 36\ \mathrm m)'),
            (MV, [r'$$v_m=\frac{36-0}{10-0}\ \mathrm{m/s}=3{,}6\ \mathrm{m/s}', 'Hur snabbt cyklisten åkte i varje del spelar ingen roll, bara start och slut.'])],
           '3,6 m/s.'),
     '<p>Medelhastigheten beror bara på läget i början och i slutet.</p>', P, svar=(3.6, 'm/s', 2))
kort('3.807', 'st_diagram', HS, 'robotens hastighet i sista delen', 2,
     p('En robot kör längs en rak bana, stannar en stund och kör sedan vidare enligt diagrammet.') +
     diagram(12, 1, 0, 30, 5, 's (m)', [([(0, 0), (5, 10), (8, 10), (12, 30)], BLA, False)],
             's-t-diagram: 0 till 10 m på 5 s, stilla till 8 s, sedan till 30 m vid 12 s.') +
     p('Vilken hastighet har roboten under de sista fyra sekunderna?'),
     facit([('Läs av den sista delens början och slut', r'$$(8\ \mathrm s;\ 10\ \mathrm m)\quad\text{och}\quad(12\ \mathrm s;\ 30\ \mathrm m)'),
            (LUT, r'$$v=\frac{30-10}{12-8}\ \mathrm{m/s}=5\ \mathrm{m/s}')], '5 m/s.'),
     '<p>Använd bara den sista delen av grafen.</p>', P, svar=(5, 'm/s', 2))
kort('3.808', 'st_diagram', TS, 'var två robotdammsugare möts', 2,
     p('Två robotdammsugare, A och B, åker mot varandra längs en rak hall. Läget mäts från A:s laddstation.') +
     diagram(10, 1, 0, 50, 5, 's (m)', [([(0, 0), (10, 50)], BLA, False), ([(0, 40), (10, 10)], ROD, False)],
             's-t-diagram: A från 0 m till 50 m på 10 s, B från 40 m till 10 m på 10 s.',
             etiketter=[(8.8, 47, 'A', BLA), (8.8, 19, 'B', ROD)]) +
     p('Hur långt från laddstationen möts de?'),
     facit([('De möts där graferna skär varandra', 'Graferna skär varandra vid 5 s.'),
            (r'Läget vid mötet: \(s_A=v_At\)', r'$$v_A=\frac{50}{10}=5\ \mathrm{m/s},\qquad s=5\cdot5=25\ \mathrm m')], '25 m.'),
     '<p>Var korsar graferna varandra?</p>', P, svar=(25, 'm', 2))
kort('3.809', 'st_diagram', HS, 'hundens medelfart när den hämtar en pinne', 2,
     p('En hund springer ut och hämtar en pinne och springer sedan tillbaka till sin ägare. I diagrammet visas hundens läge.') +
     diagram(8, 1, 0, 24, 4, 's (m)', [([(0, 0), (4, 20), (8, 0)], BLA, False)], 's-t-diagram: från 0 m till 20 m på 4 s och tillbaka till 0 m vid 8 s.') +
     p('Vilken medelfart har hunden under de åtta sekunderna?'),
     facit([('Sträckan är vägen ut plus vägen tillbaka', r'$$20+20=40\ \mathrm m'),
            (MF, [r'$$\text{medelfart}=\frac{40}{8}\ \mathrm{m/s}=5\ \mathrm{m/s}', 'Medelhastigheten är däremot 0, eftersom hunden är tillbaka där den startade.'])],
           '5 m/s.'),
     '<p>Hur lång sträcka springer hunden totalt?</p>', P, svar=(5, 'm/s', 2))
kort('3.810', 'st_diagram', HS, 'motorcykelns hastighet ur en tangent', 2,
     p('En motorcykel startar vid ett rödljus. Diagrammet visar motorcykelns läge. Den streckade linjen är tangent till kurvan vid t = 4 s.') +
     diagram(6, 1, 0, 20, 4, 's (m)', [([(t / 4, 0.5 * (t / 4) ** 2) for t in range(25)], BLA, False), ([(2, 0), (6, 16)], ROD, True)],
             's-t-diagram: kurva som börjar i origo och blir allt brantare. Tangenten vid 4 s går genom (2 s, 0 m) och (6 s, 16 m).',
             punkter=[(4, 8)]) +
     p('Bestäm motorcykelns momentanhastighet vid t = 4 s.'),
     facit([('Läs av två punkter på tangenten', r'$$(2\ \mathrm s;\ 0\ \mathrm m)\quad\text{och}\quad(6\ \mathrm s;\ 16\ \mathrm m)'),
            (r'Momentanhastigheten är tangentens lutning: \(v=\dfrac{\Delta s}{\Delta t}\)', r'$$v=\frac{16-0}{6-2}\ \mathrm{m/s}=4\ \mathrm{m/s}')], '4 m/s.'),
     '<p>Använd tangenten, inte kurvan.</p>', P, svar=(4, 'm/s', 2))
kort('3.811', 'st_diagram', TS, 'när bollen rullar tillbaka', 2,
     p('En boll rullar uppför en ramp, vänder och rullar tillbaka. Läget mäts uppför rampen. Diagrammet visar bollens läge.') +
     diagram(8, 1, 0, 16, 4, 's (m)', [([(t / 4, 8 * t / 4 - (t / 4) ** 2) for t in range(33)], BLA, False)],
             's-t-diagram: kurva som stiger från 0 m till 16 m vid 4 s och sjunker till 0 m vid 8 s.') +
     p('Under vilket tidsintervall är bollens hastighet negativ?'),
     facit([(r'Hastighetens tecken syns på lutningen: \(v=\dfrac{\Delta s}{\Delta t}\)',
             'Mellan 0 och 4 s ökar läget, så hastigheten är positiv. Vid 4 s vänder bollen. Mellan 4 och 8 s minskar läget, så hastigheten är negativ.')],
           'Mellan 4 s och 8 s.'),
     '<p>När minskar läget?</p>', B,
     alt=[A('0–4 s', False, 'Då ökar läget, så hastigheten är positiv.'),
          A('4–8 s', True, 'Rätt. Läget minskar när bollen rullar tillbaka.'),
          A('Hela tiden', False, 'Under de första 4 s rör sig bollen uppför, och då är hastigheten positiv.'),
          A('Aldrig', False, 'Läget minskar efter 4 s, och då är hastigheten negativ.')])
kort('3.812', 'st_diagram', HS, 'medelhastighet ur en krökt graf', 3,
     p('En vagn rullar nedför en backe. Diagrammet visar vagnens läge. Två punkter på kurvan är utritade.') +
     diagram(8, 1, 0, 16, 4, 's (m)', [([(t / 4, (t / 4) ** 2 / 4) for t in range(33)], BLA, False)],
             's-t-diagram: kurva som går genom (4 s, 4 m) och (8 s, 16 m).', punkter=[(4, 4), (8, 16)]) +
     p('Beräkna vagnens medelhastighet mellan t = 4 s och t = 8 s.'),
     facit([('Läs av de utritade punkterna', r'$$(4\ \mathrm s;\ 4\ \mathrm m)\quad\text{och}\quad(8\ \mathrm s;\ 16\ \mathrm m)'),
            (MV, [r'$$v_m=\frac{16-4}{8-4}\ \mathrm{m/s}=3\ \mathrm{m/s}',
                  'Det är lutningen på den räta linje (sekant) som går genom punkterna. Vagnens hastighet ökar hela tiden, så vid 8 s är den större än 3 m/s.'])],
           '3 m/s.'),
     '<p>Medelhastigheten beror bara på läget vid de två tidpunkterna.</p>', PL, svar=(3, 'm/s', 2))
kort('3.813', 'st_diagram', TS, 'avståndet mellan två löpare', 3,
     p('Löparna A och B springer åt samma håll längs en rak bana. B har fått ett försprång. Diagrammet visar deras lägen.') +
     diagram(20, 2, 0, 120, 20, 's (m)', [([(0, 0), (20, 120)], BLA, False), ([(0, 40), (20, 80)], ROD, False)],
             's-t-diagram: A från 0 m till 120 m på 20 s, B från 40 m till 80 m på 20 s.',
             etiketter=[(17, 112, 'A', BLA), (17, 62, 'B', ROD)]) +
     p('Hur lång tid efter starten är avståndet mellan löparna 20 m för första gången?'),
     facit([(LUT, r'$$v_A=\frac{120}{20}=6\ \mathrm{m/s},\qquad v_B=\frac{80-40}{20}=2\ \mathrm{m/s}'),
            (r'Lägen: \(s=s_0+vt\)', r'$$s_A=6t,\qquad s_B=40+2t'),
            ('Avståndet är först B:s försprång minus det A har knappat in', r'$$\begin{gathered}40+2t-6t=20\\4t=20\\t=5\ \mathrm s\end{gathered}'),
            ('Kontroll i diagrammet', 'Vid 5 s är A vid 30 m och B vid 50 m. Senare, vid 15 s, är avståndet 20 m igen, men då leder A.')],
           '5 s.'),
     '<p>Bestäm löparnas hastigheter och skriv ett uttryck för avståndet mellan dem.</p>', PL, svar=(5, 's', 2))

# ======================== a-t-diagram ========================
kort('3.820', 'at_diagram', TA, 'tågets acceleration före stationen', 1,
     p('Figuren visar accelerationen för ett tåg som kör mellan två stationer.') +
     diagram(30, 5, -1, 1, 0.5, 'a (m/s²)', [([(0, 0.5), (10, 0.5), (10, 0), (20, 0), (20, -0.5), (30, -0.5)], BLA, False)],
             'a-t-diagram: 0,5 m/s² från 0 till 10 s, 0 från 10 till 20 s och −0,5 m/s² från 20 till 30 s.') +
     p('Vilken acceleration har tåget vid t = 25 s?'),
     facit([(r'Läs av grafen vid \(t=25\ \mathrm s\)', 'Mellan 20 och 30 s ligger grafen på −0,5 m/s². Accelerationen är negativ eftersom tåget bromsar.')],
           '−0,5 m/s².'),
     '<p>Gå rakt upp eller ned från 25 s på tidsaxeln.</p>', P, svar=(-0.5, 'm/s²', 2))
kort('3.821', 'at_diagram', HA, 'skateboardens fartökning', 1,
     p('En skateboardåkare tar fart på en rak väg. Figuren visar ett a-t-diagram för åkaren.') +
     diagram(8, 1, 0, 2, 0.5, 'a (m/s²)', [([(0, 1.5), (4, 1.5), (4, 0), (8, 0)], BLA, False)],
             'a-t-diagram: 1,5 m/s² från 0 till 4 s, sedan 0.') +
     p('Hur mycket ökar hastigheten under de första 4 sekunderna?'),
     facit([(AREA, r'$$\Delta v=1{,}5\cdot4\ \mathrm{m/s}=6\ \mathrm{m/s}')], '6 m/s.'),
     '<p>Beräkna arean under grafen mellan 0 och 4 s.</p>', P, svar=(6, 'm/s', 2))
kort('3.822', 'at_diagram', TA, 'när spårvagnens fart minskar', 1,
     p('En spårvagn kör hela tiden framåt. Diagrammet visar spårvagnens acceleration.') +
     diagram(20, 5, -1.5, 1.5, 0.5, 'a (m/s²)', [([(0, 1), (5, 1), (5, 0), (15, 0), (15, -1), (20, -1)], BLA, False)],
             'a-t-diagram: 1 m/s² från 0 till 5 s, 0 från 5 till 15 s och −1 m/s² från 15 till 20 s.') +
     p('Under vilket tidsintervall minskar spårvagnens fart?'),
     facit([(r'Tecknet på \(a\) visar om farten ökar eller minskar: \(\Delta v=a\cdot\Delta t\)',
             'Spårvagnen kör framåt. Positiv acceleration ökar farten, noll ger konstant fart och negativ acceleration minskar farten. Grafen är negativ mellan 15 och 20 s.')],
           'Mellan 15 s och 20 s.'),
     '<p>Var ligger grafen under t-axeln?</p>', B,
     alt=[A('0–5 s', False, 'Där är accelerationen positiv, så farten ökar.'),
          A('5–15 s', False, 'Där är accelerationen noll, så farten är konstant.'),
          A('15–20 s', True, 'Rätt. Negativ acceleration när spårvagnen kör framåt betyder att farten minskar.'),
          A('Hela tiden', False, 'Farten minskar bara där accelerationen är negativ.')])
kort('3.823', 'at_diagram', HA, 'kajakens fart efter acceleration', 1,
     p('En kajakpaddlare har farten 1,0 m/s vid t = 0. Diagrammet visar kajakens acceleration.') +
     diagram(10, 1, 0, 0.5, 0.25, 'a (m/s²)', [([(0, 0.25), (8, 0.25), (8, 0), (10, 0)], BLA, False)],
             'a-t-diagram: 0,25 m/s² från 0 till 8 s, sedan 0.') +
     p('Vilken fart har kajaken vid t = 8 s?'),
     facit([(AREA, r'$$\Delta v=0{,}25\cdot8\ \mathrm{m/s}=2{,}0\ \mathrm{m/s}'),
            (r'Ny fart: \(v=v_0+\Delta v\)', r'$$v=1{,}0+2{,}0=3{,}0\ \mathrm{m/s}')], '3,0 m/s.'),
     '<p>Kajaken hade redan en fart från början.</p>', P, svar=(3.0, 'm/s', 2))
kort('3.828', 'at_diagram', TA, 'a-t-graf längs t-axeln', 1,
     p('En vagns a-t-graf ligger på t-axeln under hela mätningen. Vad kan du säga om vagnens rörelse?'),
     facit([(r'Ingen acceleration ger ingen hastighetsändring: \(\Delta v=a\cdot\Delta t=0\)',
             'Hastigheten är densamma under hela mätningen. Vagnen kan stå still eller rulla med konstant hastighet. a-t-grafen säger inget om vilket.')],
           'Hastigheten är konstant (den kan också vara noll).'),
     '<p>Vad är arean under grafen?</p>', B,
     alt=[A('Vagnen står still', False, 'Det är möjligt, men vagnen kan lika gärna rulla med konstant hastighet.'),
          A('Hastigheten är konstant', True, 'Rätt. Den kan vara noll eller något annat värde.'),
          A('Hastigheten minskar', False, 'Då skulle accelerationen vara negativ.'),
          A('Vagnen är på väg tillbaka', False, 'Accelerationen säger inget om rörelseriktningen.')])
kort('3.824', 'at_diagram', HA, 'elbilens fart efter två accelerationer', 2,
     p('En elbil startar från vila och accelererar enligt diagrammet.') +
     diagram(9, 1, 0, 3, 1, 'a (m/s²)', [([(0, 2), (3, 2), (3, 1), (7, 1), (7, 0), (9, 0)], BLA, False)],
             'a-t-diagram: 2 m/s² från 0 till 3 s, 1 m/s² från 3 till 7 s, sedan 0.') +
     p('Vilken fart har elbilen vid t = 7 s?'),
     facit([(AREA, r'$$\begin{gathered}\Delta v_1=2\cdot3=6\ \mathrm{m/s}\\\Delta v_2=1\cdot4=4\ \mathrm{m/s}\end{gathered}'),
            ('Elbilen startar från stillastående', r'$$v=0+6+4=10\ \mathrm{m/s}')], '10 m/s.'),
     '<p>Dela arean i två rektanglar.</p>', P, svar=(10, 'm/s', 2))
kort('3.825', 'at_diagram', HA, 'när bollen vänder i backen', 2,
     p('En boll rullar uppför en backe med farten 10 m/s vid t = 0. I diagrammet visas bollens acceleration, där riktningen uppför backen räknas positiv.') +
     diagram(8, 1, -3, 1, 1, 'a (m/s²)', [([(0, -2), (8, -2)], BLA, False)], 'a-t-diagram: konstant −2 m/s² från 0 till 8 s.') +
     p('Vid vilken tidpunkt står bollen stilla för ett ögonblick?'),
     facit([(VAT, r'$$0=10+(-2)\cdot t'),
            ('Lös ut tiden', r'$$t=\frac{10}{2}\ \mathrm s=5\ \mathrm s'),
            ('Tolkning', 'Arean mellan 0 och 5 s är −10 m/s, så hastigheten har minskat från 10 m/s till 0. Därefter rullar bollen nedför.')],
           'Vid 5 s.'),
     '<p>Hur stor area under t-axeln behövs för att hastigheten ska minska med 10 m/s?</p>', P, svar=(5, 's', 2))
kort('3.826', 'at_diagram', HA, 'elbåtens fart när accelerationen ökar', 2,
     p('En elbåt startar från stillastående. Accelerationen ökar jämnt under de första 4 sekunderna enligt diagrammet.') +
     diagram(6, 1, 0, 5, 1, 'a (m/s²)', [([(0, 0), (4, 4), (4, 0), (6, 0)], BLA, False)],
             'a-t-diagram: accelerationen ökar från 0 vid 0 s till 4 m/s² vid 4 s, sedan 0.') +
     p('Vilken fart har elbåten vid t = 4 s?'),
     facit([(r'Hastighetsändringen är arean under grafen, här en triangel: \(\Delta v=\dfrac{b\cdot h}{2}\)', r'$$\Delta v=\frac{4\cdot4}{2}\ \mathrm{m/s}=8\ \mathrm{m/s}'),
            ('Elbåten startar från stillastående', r'$$v=0+8=8\ \mathrm{m/s}')], '8 m/s.'),
     '<p>Arean under grafen är en triangel.</p>', P, svar=(8, 'm/s', 2))
kort('3.827', 'at_diagram', HA, 'när bilen når 15 m/s', 2,
     p('En bil står vid ett rödljus och startar när det slår om till grönt. Figuren visar bilens acceleration.') +
     diagram(10, 1, 0, 3, 0.5, 'a (m/s²)', [([(0, 2.5), (10, 2.5)], BLA, False)], 'a-t-diagram: konstant 2,5 m/s² från 0 till 10 s.') +
     p('Hur lång tid tar det innan bilen har farten 15 m/s?'),
     facit([('Läs av accelerationen', r'$$a=2{,}5\ \mathrm{m/s^2}'),
            (VAT + r', lös ut \(t\)', r'$$t=\frac{v-v_0}{a}=\frac{15-0}{2{,}5}\ \mathrm s=6\ \mathrm s')], '6 s.'),
     '<p>Hur bred ska rektangeln under grafen vara för att arean ska bli 15 m/s?</p>', P, svar=(6, 's', 2))
kort('3.829', 'at_diagram', HA, 'vagnens fart efter gas och broms', 2,
     p('En vagn har farten 4 m/s vid t = 0 och rör sig hela tiden framåt. Diagrammet visar vagnens acceleration.') +
     diagram(9, 1, -2.5, 2, 0.5, 'a (m/s²)', [([(0, 1.5), (4, 1.5), (4, -2), (9, -2)], BLA, False)],
             'a-t-diagram: 1,5 m/s² från 0 till 4 s och −2 m/s² från 4 till 9 s.') +
     p('Vilken fart har vagnen vid t = 7 s?'),
     facit([(AREA, r'$$\begin{gathered}0\text{ till }4\ \mathrm s:\ \Delta v=1{,}5\cdot4=6\ \mathrm{m/s}\\4\text{ till }7\ \mathrm s:\ \Delta v=-2\cdot3=-6\ \mathrm{m/s}\end{gathered}'),
            (r'Ny fart: \(v=v_0+\Delta v_1+\Delta v_2\)', r'$$v=4+6-6=4\ \mathrm{m/s}')], '4 m/s.'),
     '<p>Arean under t-axeln räknas negativ.</p>', P, svar=(4, 'm/s', 2))
kort('3.833', 'at_diagram', HA, 'hiss som startar nedåt', 2,
     p('En hiss står stilla och startar sedan nedåt. Figuren visar hissens acceleration, där uppåt räknas positivt.') +
     diagram(5, 0.5, -1.5, 0.5, 0.5, 'a (m/s²)', [([(0, -1.0), (3, -1.0), (3, 0), (5, 0)], BLA, False)],
             'a-t-diagram: −1,0 m/s² från 0 till 3 s, sedan 0.', xetikett=2) +
     p('Vilken hastighet har hissen vid t = 4 s?'),
     facit([(AREA, r'$$\Delta v=-1{,}0\cdot3\ \mathrm{m/s}=-3{,}0\ \mathrm{m/s}'),
            ('Efter 3 s är accelerationen noll', 'Hastigheten ändras inte efter 3 s, så den är −3,0 m/s även vid 4 s. Minustecknet visar att hissen åker nedåt.')],
           '−3,0 m/s.'),
     '<p>Hissen startar från stillastående. Arean under t-axeln räknas negativ.</p>', P, svar=(-3.0, 'm/s', 2))
kort('3.830', 'at_diagram', HA, 'bilens sträcka ur ett a-t-diagram', 3,
     p('En bil startar från vila. I diagrammet visas bilens acceleration.') +
     diagram(10, 1, 0, 3, 1, 'a (m/s²)', [([(0, 2), (5, 2), (5, 0), (10, 0)], BLA, False)],
             'a-t-diagram: 2 m/s² från 0 till 5 s, sedan 0 till 10 s.') +
     p('Hur lång sträcka kör bilen under de tio sekunderna?'),
     facit([(AREA, r'$$v(5)=0+2\cdot5=10\ \mathrm{m/s}'),
            (r'Sträcka under accelerationen: \(s=\dfrac{v_0+v}{2}\cdot t\)', r'$$s_1=\frac{0+10}{2}\cdot5=25\ \mathrm m'),
            (r'Sträcka med konstant fart: \(s=vt\)', r'$$s_2=10\cdot5=50\ \mathrm m'),
            ('Lägg ihop', r'$$s=25+50=75\ \mathrm m')],
           '75 m.'),
     '<p>Bestäm först farten vid 5 s. Rita gärna ett v-t-diagram.</p>', PL, svar=(75, 'm', 2))
kort('3.831', 'at_diagram', HA, 'inbromsning som ska sluta i tid', 3,
     p('En bil startar från stillastående. Diagrammet visar bilens acceleration de första 4 sekunderna. Därefter bromsar bilen med konstant acceleration och står stilla vid t = 12 s.') +
     diagram(12, 1, -1, 2, 0.5, 'a (m/s²)', [([(0, 1.5), (4, 1.5), (4, 0)], BLA, False)],
             'a-t-diagram: 1,5 m/s² från 0 till 4 s. Grafen efter 4 s är inte ritad.', etiketter=[(8, 0.62, '?', ROD)]) +
     p('Vilken acceleration har bilen mellan 4 s och 12 s?'),
     facit([(AREA, r'$$v(4)=1{,}5\cdot4=6\ \mathrm{m/s}'),
            (MACC, r'$$a=\frac{0-6}{12-4}\ \mathrm{m/s^2}=-0{,}75\ \mathrm{m/s^2}'),
            ('Kontroll med areorna', r'Arean ovanför t-axeln, \(+6\) m/s, och arean under, \(-0{,}75\cdot8=-6\) m/s, tar ut varandra.')],
           '−0,75 m/s².'),
     '<p>Vilken fart har bilen vid 4 s? Arean efter 4 s måste ta bort den.</p>', PL, svar=(-0.75, 'm/s²', 2), kg='Bilens färdriktning räknas positiv.')

# ======================== Acceleration ========================
kort('3.840', 'acceleration', MA, 'flygplan på startbanan', 1,
     p('Ett flygplan på startbanan ökar farten från 0 till 75 m/s på 30 s. Hur stor är medelaccelerationen?'),
     facit([(MACC, r'$$a=\frac{75-0}{30}\ \mathrm{m/s^2}=2{,}5\ \mathrm{m/s^2}')], '2,5 m/s².'),
     '<p>Hur mycket ökar farten varje sekund?</p>', P, svar=(2.5, 'm/s²', 2))
kort('3.842', 'acceleration', MA, 'tåg som saktar in', 1,
     p('Ett tåg saktar in från 25 m/s till 15 m/s på 20 s. Hur stor är retardationen?'),
     facit([(MACC, [r'$$a=\frac{15-25}{20}\ \mathrm{m/s^2}=-0{,}50\ \mathrm{m/s^2}', 'Retardationen är accelerationens storlek när farten minskar.'])],
           '0,50 m/s².'),
     '<p>Retardation är hur snabbt farten minskar.</p>', P, svar=(0.5, 'm/s²', 2))
kort('3.843', 'acceleration', HT, 'tid för cyklistens fartökning', 1,
     p('En cyklist startar vid ett övergångsställe och har accelerationen 1,5 m/s². Hur lång tid tar det för henne att nå farten 6,0 m/s?'),
     facit([(VAT + r', lös ut \(t\)', r'$$t=\frac{v-v_0}{a}=\frac{6{,}0-0}{1{,}5}\ \mathrm s=4{,}0\ \mathrm s')], '4,0 s.'),
     '<p>Farten ökar med 1,5 m/s varje sekund.</p>', P, svar=(4.0, 's', 2))
kort('3.844', 'acceleration', HT, 'barn i en rutschkana', 1,
     p('Ett barn startar från vila i en rutschkana och har accelerationen 2,0 m/s². Vilken fart har barnet efter 1,5 s?'),
     facit([(VAT, r'$$v=0+2{,}0\cdot1{,}5\ \mathrm{m/s}=3{,}0\ \mathrm{m/s}')], '3,0 m/s.'),
     '<p>Barnet startar från vila.</p>', P, svar=(3.0, 'm/s', 2))
kort('3.845', 'acceleration', MA, 'vad accelerationen betyder', 1,
     p('En bil har accelerationen 3 m/s². Vad betyder det?'),
     facit([(r'Acceleration: \(a=\dfrac{\Delta v}{\Delta t}\)', r'Enheten m/s² kan läsas som (m/s) per sekund. Med \(a=3\ \mathrm{m/s^2}\) ökar farten med 3 m/s för varje sekund.')],
           'Bilens fart ökar med 3 m/s varje sekund.'),
     '<p>Läs enheten m/s² som (m/s) per sekund.</p>', B,
     alt=[A('Bilen kör 3 meter varje sekund', False, 'Det beskriver farten 3 m/s, inte accelerationen.'),
          A('Bilens fart ökar med 3 m/s varje sekund', True, 'Rätt. Accelerationen är hastighetsändringen per sekund.'),
          A('Bilen kör 3 meter längre varje sekund', False, 'Sträckan per sekund ökar, men inte med 3 m varje sekund.'),
          A('Bilen når farten 3 m/s', False, 'Accelerationen säger hur snabbt farten ändras, inte vilken fart bilen når.')])
kort('3.854', 'acceleration', MA, 'skidåkare som ökar farten jämnt', 1,
     p('En skidåkare åker nedför en backe. Farten ökar med 1,2 m/s varje sekund. Hur stor är accelerationen?'),
     facit([(MACC, r'$$a=\frac{1{,}2\ \mathrm{m/s}}{1\ \mathrm s}=1{,}2\ \mathrm{m/s^2}')], '1,2 m/s².'),
     '<p>Accelerationen är hastighetsändringen per sekund.</p>', B, svar=(1.2, 'm/s²', 2))
kort('3.846', 'acceleration', MA, 'elbil från 0 till 100 km/h', 2,
     p('En elbil ökar farten från 0 till 100 km/h på 4,0 s. Beräkna medelaccelerationen.'),
     facit([('Gör om farten till m/s', r'$$100\ \mathrm{km/h}=\frac{100}{3{,}6}\ \mathrm{m/s}\approx27{,}8\ \mathrm{m/s}'),
            (MACC, r'$$a=\frac{27{,}8-0}{4{,}0}\ \mathrm{m/s^2}\approx6{,}9\ \mathrm{m/s^2}')], '6,9 m/s².'),
     '<p>Gör om km/h till m/s först.</p>', P, svar=(100 / 3.6 / 4.0, 'm/s²', 2))
kort('3.847', 'acceleration', HT, 'flygplan som landar', 2,
     p('Ett flygplan landar med farten 70 m/s och bromsar sedan med retardationen 3,5 m/s². Hur lång tid tar det innan flygplanet står still?'),
     facit([('Givet och sökt', r'$$v_0=70\ \mathrm{m/s},\quad v=0,\quad a=-3{,}5\ \mathrm{m/s^2},\quad t=?'),
            (VAT + r', lös ut \(t\)', r'$$t=\frac{v-v_0}{a}=\frac{0-70}{-3{,}5}\ \mathrm s=20\ \mathrm s')], '20 s.'),
     '<p>Retardation betyder att accelerationen är negativ.</p>', P, svar=(20, 's', 2))
kort('3.848', 'acceleration', HT, 'boll som rullar uppför och tillbaka', 2,
     p('En boll rullar uppför en backe med hastigheten 6,0 m/s. Accelerationen är 1,5 m/s² riktad nedför backen. Vilken hastighet har bollen efter 6,0 s?'),
     facit([('Givet och sökt', [r'$$v_0=6{,}0\ \mathrm{m/s},\quad a=-1{,}5\ \mathrm{m/s^2},\quad t=6{,}0\ \mathrm s,\quad v=?', 'Riktningen uppför backen räknas positiv.']),
            (VAT, [r'$$v=6{,}0+(-1{,}5)\cdot6{,}0\ \mathrm{m/s}=-3{,}0\ \mathrm{m/s}',
                   'Bollen vände efter 4,0 s och rullar nu nedför backen.'])],
           '−3,0 m/s.'),
     '<p>Accelerationen är riktad nedför backen. Vilket tecken får den?</p>', PL, svar=(-3.0, 'm/s', 2), kg='Hastighet uppför backen räknas positiv.')
kort('3.849', 'acceleration', HT, 'sprinterns tid till en högre fart', 2,
     p('En sprinter har farten 9,0 m/s 2,5 s efter starten. Hur lång tid efter starten har hon farten 10,8 m/s? Räkna med konstant acceleration.'),
     facit([(MACC, r'$$a=\frac{9{,}0-0}{2{,}5}\ \mathrm{m/s^2}=3{,}6\ \mathrm{m/s^2}'),
            (VAT + r', lös ut \(t\)', r'$$t=\frac{10{,}8-0}{3{,}6}\ \mathrm s=3{,}0\ \mathrm s')], '3,0 s.'),
     '<p>Bestäm först accelerationen.</p>', P, svar=(10.8 / (9.0 / 2.5), 's', 2))
kort('3.850', 'acceleration', HT, 'bil som accelererar vid omkörning', 2,
     p('En bil kör i 54 km/h och accelererar sedan med 2,0 m/s² i 5,0 s. Vilken fart i km/h har bilen efter accelerationen?'),
     facit([('Gör om farten till m/s', r'$$54\ \mathrm{km/h}=\frac{54}{3{,}6}\ \mathrm{m/s}=15\ \mathrm{m/s}'),
            (VAT, r'$$v=15+2{,}0\cdot5{,}0=25\ \mathrm{m/s}'),
            ('Gör om till km/h', r'$$25\cdot3{,}6=90\ \mathrm{km/h}')], '90 km/h.'),
     '<p>Räkna i m/s och gör om svaret till km/h.</p>', P, svar=((54 / 3.6 + 2.0 * 5.0) * 3.6, 'km/h', 2))
kort('3.851', 'acceleration', HT, 'bil som gasar och sedan bromsar', 3,
     p('En bil startar från vila och accelererar med 2,5 m/s² i 4,0 s. Sedan bromsar den med retardationen 2,0 m/s² tills den står still. Hur lång tid efter starten står bilen still?'),
     facit([(VAT, r'$$v=0+2{,}5\cdot4{,}0=10\ \mathrm{m/s}'),
            ('Tid för inbromsningen, \\(t=\\dfrac{v-v_0}{a}\\)', r'$$t_2=\frac{0-10}{-2{,}0}\ \mathrm s=5{,}0\ \mathrm s'),
            ('Lägg ihop tiderna', r'$$t=4{,}0+5{,}0=9{,}0\ \mathrm s')], '9,0 s.'),
     '<p>Bestäm farten när inbromsningen börjar.</p>', PL, svar=(4.0 + (2.5 * 4.0) / 2.0, 's', 2))
kort('3.852', 'acceleration', MA, 'hiss som byter riktning', 3,
     p('En hiss åker uppåt med hastigheten 2,0 m/s. Den bromsar, stannar och åker sedan nedåt. 4,0 s efter att inbromsningen började åker den nedåt med farten 1,0 m/s. Beräkna hissens medelacceleration under de 4,0 sekunderna.'),
     facit([('Givet och sökt', [r'$$v_0=+2{,}0\ \mathrm{m/s},\quad v=-1{,}0\ \mathrm{m/s},\quad \Delta t=4{,}0\ \mathrm s', 'Uppåt räknas positivt.']),
            (MACC, [r'$$a=\frac{-1{,}0-2{,}0}{4{,}0}\ \mathrm{m/s^2}=-0{,}75\ \mathrm{m/s^2}',
                    'Hastighetsändringen är 3,0 m/s nedåt, eftersom hissen både stannar och får fart nedåt.'])],
           '−0,75 m/s².'),
     '<p>Hastigheten nedåt är negativ.</p>', PL, svar=((-1.0 - 2.0) / 4.0, 'm/s²', 2), kg='Hastighet uppåt räknas positiv.')

OMR = ('st_diagram', 'at_diagram', 'acceleration')


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in OMR:
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in OMR},
          'nivå:', {o: [sum(1 for u in NY if u['omr'] == o and u['traningsniva'] == t) for t in (1, 2, 3)] for o in OMR})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_K3_DIAGRAM_ACCELERATION_2026-12-05.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
