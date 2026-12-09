"""Fy1, Fission (fission), tredje omgången. Åtta uppgifter, fem på träningsnivå 1 och tre på nivå 2 (2026-12-09).

Efter två omgångar (fy1_fission.py, fy1_fission_2.py) räknade de flesta korten energi per klyvning, antal
klyvningar eller energiflöden i kraftverk. Här finns vad fission och fusion har gemensamt (flerval), hur mycket
moderatorn bromsar en neutron, mängden uran-235 i en bränslekuts, energin ur massminskningen när ett gram klyvs, hur
mycket av energin som blir fragmentens rörelseenergi, energin i en hel bränslestav, effekten ur antalet klyvningar
per sekund och hur många generationer en kedjereaktion behöver för att nå över tusen neutroner.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, GRON, INK, ROD, linje, svg, text
from .hjalp import Alt, Antal, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'fission'
VARDESIFFROR = 2
FAM = 'Fission och energiutvinning'
GRA = '#4a5b6a'
GUL = '#f2c14e'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def pil(p, q, farg=INK, w=2.6):
    import math
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    b = (q[0] - 11 * ux, q[1] - 11 * uy)
    return linje(p, b, farg, w) + (f'<path d="M{q[0]:.1f} {q[1]:.1f} L{b[0] - 5 * uy:.1f} {b[1] + 5 * ux:.1f} '
                                   f'L{b[0] + 5 * uy:.1f} {b[1] - 5 * ux:.1f} Z" fill="{farg}"/>')


def neutron(x, y, r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#dfe2e6" stroke="{INK}" stroke-width="1.6"/>'


def karna(x, y, r=16, fyll='#f6d6c8'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fyll}" stroke="{INK}" stroke-width="1.8"/>'


# ------------------------------------------------------------------ figurer
def fig_moderator():
    ut = (f'<rect x="130" y="40" width="160" height="110" rx="10" fill="#dceaf7" stroke="{BLA}" stroke-width="2"/>'
          + text(210, 170, 'moderator (vatten)', 13, fill=BLA, bold=True)
          + neutron(40, 95) + pil((50, 95), (124, 95), ROD, 3) + text(80, 76, '2 MeV', 14, fill=ROD, bold=True)
          + text(80, 122, 'snabb', 12, fill=GRA, bold=True)
          + ''.join(f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 3" fill="none"/>'
                    for a, b, c, d in ((130, 95, 170, 70), (170, 70, 205, 115), (205, 115, 245, 80), (245, 80, 290, 100)))
          + neutron(330, 100) + pil((340, 100), (380, 100), BLA, 2) + text(345, 80, '0,025 eV', 14, fill=BLA, bold=True)
          + text(345, 128, 'långsam', 12, fill=GRA, bold=True))
    return svg(400, 190, 'En snabb neutron med rörelseenergin 2 MeV går in i en moderator av vatten, studsar mot kärnor och kommer ut '
               'som en långsam neutron med rörelseenergin 0,025 eV.', ut)


def fig_kuts():
    ut = (f'<ellipse cx="200" cy="140" rx="50" ry="14" fill="#8f949a" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="150" y="55" width="100" height="85" fill="#a7acb2" stroke="none"/>'
          + linje((150, 55), (150, 140), INK, 2) + linje((250, 55), (250, 140), INK, 2)
          + f'<ellipse cx="200" cy="55" rx="50" ry="14" fill="#c4c8cd" stroke="{INK}" stroke-width="2"/>'
          + text(270, 92, 'massa 5,0 g', 14, 'start', INK, True) + text(270, 114, '4,0 % uran-235', 14, 'start', BLA, True)
          + text(200, 178, 'bränslekuts av uran', 13, fill=GRA, bold=True))
    return svg(420, 195, 'En bränslekuts av uran med massan 5,0 gram. 4,0 procent av massan är uran-235.', ut)


def fig_massa():
    def vag(x, etikett, under):
        return (f'<rect x="{x - 60}" y="120" width="120" height="16" rx="4" fill="#dfe2e6" stroke="{INK}" stroke-width="2"/>'
                + f'<rect x="{x - 44}" y="86" width="88" height="34" rx="6" fill="#f6d6c8" stroke="{INK}" stroke-width="2"/>'
                + text(x, 108, etikett, 13, fill=INK, bold=True) + text(x, 160, under, 13, fill=GRA, bold=True))
    return svg(420, 185, 'Före klyvningen är massan 0,13 gram uran-235. Efter klyvningen är den samlade massan av alla produkter 0,12 milligram mindre.',
               vag(100, '0,13 g', 'före klyvningen') + pil((180, 103), (240, 103), ROD, 3) + text(210, 86, 'klyvs', 13, fill=ROD, bold=True)
               + vag(320, '0,13 g − 0,12 mg', 'efter klyvningen').replace('font-size="13" text-anchor="middle" fill="#172b3a" font-weight="bold">0,13 g − 0,12 mg', 'font-size="11" text-anchor="middle" fill="#172b3a" font-weight="bold">0,13 g − 0,12 mg'))


def fig_fordelning():
    x0, w = 30, 360
    ut = (f'<rect x="{x0}" y="60" width="{w * 0.85}" height="40" fill="#f6d6c8" stroke="{INK}" stroke-width="2"/>'
          + f'<rect x="{x0 + w * 0.85}" y="60" width="{w * 0.15}" height="40" fill="#dfe8f3" stroke="{INK}" stroke-width="2"/>'
          + text(x0 + w * 0.425, 85, '85 %', 15, fill=INK, bold=True) + text(x0 + w * 0.925, 85, '15 %', 13, fill=INK, bold=True)
          + text(x0 + w * 0.425, 125, 'fragmentens rörelseenergi', 13, fill=INK, bold=True)
          + text(x0 + w * 0.925, 125, 'övrigt', 13, fill=GRA, bold=True)
          + text(x0 + w / 2, 40, 'energi per klyvning: 200 MeV', 14, fill=ROD, bold=True))
    return svg(420, 150, 'En stapel som visar hur energin 200 MeV från en klyvning fördelas: 85 procent blir de två fragmentens rörelseenergi '
               'och 15 procent blir annan energi.', ut)


def fig_stav():
    ut = (f'<rect x="30" y="60" width="360" height="40" rx="18" fill="#c4c8cd" stroke="{INK}" stroke-width="2"/>'
          + ''.join(linje((x, 64), (x, 96), '#8f949a', 1.4) for x in range(70, 360, 30))
          + text(210, 40, 'bränslestav', 14, fill=INK, bold=True)
          + text(210, 130, '2,0 kg uran, varav 3,5 % uran-235', 14, fill=BLA, bold=True))
    return svg(420, 150, 'En bränslestav fylld med urankutsar. Den innehåller 2,0 kilogram uran, och 3,5 procent av massan är uran-235.', ut)


def fig_reaktor():
    ut = (f'<rect x="120" y="30" width="180" height="130" rx="18" fill="#eef1f4" stroke="{INK}" stroke-width="2.2"/>'
          + ''.join(f'<rect x="{x}" y="60" width="10" height="80" fill="#a7acb2" stroke="{INK}" stroke-width="1"/>' for x in range(150, 280, 25))
          + text(210, 52, 'reaktorhärd', 13, fill=INK, bold=True)
          + text(210, 185, '3,0·10¹⁶ klyvningar per sekund', 14, fill=ROD, bold=True)
          + text(210, 205, '200 MeV per klyvning', 14, fill=BLA, bold=True))
    return svg(420, 220, 'En reaktorhärd i en forskningsreaktor. Där sker 3,0 gånger tio upphöjt till 16 klyvningar per sekund, och varje '
               'klyvning frigör 200 MeV.', ut)


def fig_kedja():
    ut = ''
    nivaer = [[210], [130, 290], [90, 170, 250, 330], [70, 110, 150, 190, 230, 270, 310, 350]]
    ys = [40, 95, 150, 205]
    for g, (xs, y) in enumerate(zip(nivaer, ys)):
        for x in xs:
            ut += karna(x, y, 11 if g == 3 else 14)
            if g < 3:
                for nx in nivaer[g + 1][xs.index(x) * 2: xs.index(x) * 2 + 2]:
                    ut += linje((x, y + 14), (nx, ys[g + 1] - 14), GRA, 1.4)
        ut += text(18, y + 5, f'{g + 1}', 14, 'start', INK, True)
    ut += text(400, 228, '…', 18, 'end', INK, True) + text(18, 20, 'generation', 12, 'start', GRA, True)
    return svg(420, 240, 'En kedjereaktion där varje klyvning ger två neutroner som var och en klyver en ny kärna. Generation 1 har en klyvning, '
               'generation 2 har två, generation 3 har fyra och generation 4 har åtta.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    MeV = 1.602e-13
    assert abs(2e6 / 0.025 - 8.0e7) < 1 and abs(5.0 * 0.040 - 0.20) < 1e-12 and abs(0.15 * 200 - 30) < 1e-9
    assert all(8.15e10 <= 0.91e-6 * c ** 2 < 8.25e10 for c in (2.998e8, 3.00e8))
    assert abs(2000 * 0.035 * 8.2e10 / 3.6e6 - 1.594e6) < 1e3
    assert all(0.955e6 <= 3.0e16 * 200e6 * e < 0.965e6 for e in (1.6e-19, 1.602e-19))
    assert 2 ** 9 < 1000 < 2 ** 10 and MeV
    return [
    U('vad fission och fusion har gemensamt', FAM,
      '<p>Både fission och fusion används, eller kan användas, för att utvinna energi.</p>'
      '<p>Vilket påstående gäller för både fission och fusion?</p>',
      Alt([('Massan minskar totalt, och skillnaden frigörs som energi.', True,
            'I båda fallen är produkternas massa mindre än massan före. Massminskningen motsvarar den frigjorda energin, \\(E=mc^2\\).'),
           ('En tung kärna delas i två lättare kärnor.', False, 'Det gäller bara fission. Vid fusion slås lätta kärnor ihop.'),
           ('Två lätta kärnor slås ihop till en tyngre kärna.', False, 'Det gäller bara fusion. Vid fission delas en tung kärna.'),
           ('Det krävs en temperatur på flera miljoner grader.', False, 'Det gäller fusion. Fission startas av en neutron, även vid vanlig temperatur.')]),
      [S('Energin kommer från massminskningen: \\(E=mc^2\\)', P('Vid både fission och fusion väger produkterna tillsammans mindre än det man började med. '
                                                                 'Den förlorade massan har blivit energi.')),
       S('Det som skiljer dem', P('Fission: en tung kärna (till exempel uran-235) delas. Fusion: lätta kärnor (till exempel väte) slås ihop.'))],
      'Massan minskar totalt, och skillnaden frigörs som energi.', 'Var kommer energin ifrån i båda processerna?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('hur mycket moderatorn bromsar en neutron', FAM,
      '<p>En neutron från en klyvning har rörelseenergin 2 MeV. I moderatorn bromsas den till rörelseenergin 0,025 eV.</p>{FIG}'
      '<p>Hur många gånger mindre är neutronens rörelseenergi efter moderatorn?</p>',
      Num(8.0e7, None, 1e-6),
      [givet(['E_{\\text{före}}=2\\ \\text{MeV}=2\\cdot10^6\\ \\text{eV}', 'E_{\\text{efter}}=0{,}025\\ \\text{eV}'], 'kvoten mellan energierna.'),
       S('Gör om till samma enhet: \\(1\\ \\text{MeV}=10^6\\ \\text{eV}\\)', M('2\\ \\text{MeV}=2\\cdot10^6\\ \\text{eV}')),
       S('Kvoten: \\(\\dfrac{E_{\\text{före}}}{E_{\\text{efter}}}\\)', M('\\dfrac{2\\cdot10^6\\ \\text{eV}}{0{,}025\\ \\text{eV}}=8{,}0\\cdot10^7'))],
      '\\(8{,}0\\cdot10^7\\) gånger mindre.', 'Gör om MeV till eV och dela energierna.', 1,
      fig_moderator(), formaga=('procedur',)),
    U('mängden uran-235 i en bränslekuts', FAM,
      '<p>En bränslekuts till en kärnreaktor väger 5,0 g. Av massan är 4,0 % uran-235, och resten är uran-238.</p>{FIG}'
      '<p>Hur många gram uran-235 innehåller kutsen?</p>',
      Num(0.20, 'g', 1e-6),
      [givet(['m=5{,}0\\ \\text{g}', '\\text{andel uran-235: }4{,}0\\ \\%=0{,}040'], 'massan uran-235.'),
       S('Delen = andelen · det hela: \\(m_{235}=p\\cdot m\\)', M('m_{235}=0{,}040\\cdot5{,}0\\ \\text{g}=0{,}20\\ \\text{g}'))],
      '0,20 g.', 'Hur mycket är 4,0 % av 5,0 g?', 1,
      fig_kuts(), formaga=('procedur',)),
    U('energin ur massminskningen när uran-235 klyvs', FAM,
      '<p>En provbit med 0,13 g uran-235 klyvs helt. Efteråt väger produkterna tillsammans 0,12 mg mindre än provbiten före klyvningen.</p>{FIG}'
      '<p>Hur mycket energi frigörs?</p>',
      Num(0.12e-6 * 2.998e8 ** 2, 'J', 1e-6),
      [givet(['\\Delta m=0{,}12\\ \\text{mg}=0{,}12\\cdot10^{-6}\\ \\text{kg}', 'c=2{,}998\\cdot10^8\\ \\text{m/s}\\ \\text{(formelsamlingen)}'], 'energin \\(E\\).'),
       S('Massa och energi: \\(E=mc^2\\)', P('Massminskningen \\(\\Delta m\\) motsvarar den frigjorda energin.'),
         M('E=0{,}12\\cdot10^{-6}\\ \\text{kg}\\cdot(2{,}998\\cdot10^8\\ \\text{m/s})^2'), M('E\\approx1{,}08\\cdot10^{10}\\ \\text{J}'))],
      '\\(1{,}08\\cdot10^{10}\\) J.', 'Gör om mg till kg. Vilken formel kopplar massa och energi?', 1,
      fig_massa(), formaga=('procedur',)),
    U('energin som inte blir fragmentens rörelseenergi', FAM,
      '<p>En klyvning av uran-235 frigör 200 MeV. Diagrammet visar hur energin fördelas.</p>{FIG}'
      '<p>Hur mycket av energin blir något annat än fragmentens rörelseenergi?</p>',
      Num(30, 'MeV', 1e-6),
      [givet(['E=200\\ \\text{MeV}', '\\text{andel till annat: }15\\ \\%=0{,}15'], 'energin som inte blir fragmentens rörelseenergi.'),
       S('Delen = andelen · det hela: \\(E_{\\text{annat}}=p\\cdot E\\)', M('E_{\\text{annat}}=0{,}15\\cdot200\\ \\text{MeV}=30\\ \\text{MeV}'),
         P('Resten, 170 MeV, blir fragmentens rörelseenergi. De 30 MeV fördelas på neutronerna, gammastrålningen och fragmentens senare sönderfall, där en del försvinner med neutrinerna.'))],
      '30 MeV.', 'Hur stor andel av energin går till annat än fragmentens rörelseenergi?', 1,
      fig_fordelning(), formaga=('procedur', 'begrepp')),
    U('energin i en hel bränslestav', FAM,
      '<p>En bränslestav innehåller 2,0 kg uran, varav 3,5 % är uran-235. Ett gram uran-235 ger \\(8{,}2\\cdot10^{10}\\) J när alla kärnor klyvs.</p>{FIG}'
      '<p>Hur många kWh frigörs om allt uran-235 i staven klyvs?</p>',
      Num(2000 * 0.035 * 8.2e10 / 3.6e6, 'kWh', 1e-6),
      [givet(['m=2{,}0\\ \\text{kg}=2\\,000\\ \\text{g}', '\\text{andel uran-235: }3{,}5\\ \\%', '8{,}2\\cdot10^{10}\\ \\text{J per gram uran-235}'],
             'energin i kWh.'),
       S('Massan uran-235: delen = andelen · det hela', M('m_{235}=0{,}035\\cdot2\\,000\\ \\text{g}=70\\ \\text{g}')),
       S('Energin: \\(E=m_{235}\\cdot8{,}2\\cdot10^{10}\\ \\text{J/g}\\)', M('E=70\\ \\text{g}\\cdot8{,}2\\cdot10^{10}\\ \\text{J/g}=5{,}74\\cdot10^{12}\\ \\text{J}')),
       S('Gör om till kWh: \\(1\\ \\text{kWh}=3{,}6\\cdot10^6\\ \\text{J}\\)', M('E=\\dfrac{5{,}74\\cdot10^{12}\\ \\text{J}}{3{,}6\\cdot10^6\\ \\text{J/kWh}}\\approx1{,}6\\cdot10^6\\ \\text{kWh}'))],
      '\\(1{,}6\\cdot10^6\\) kWh.', 'Räkna först ut hur många gram uran-235 staven innehåller.', 2,
      fig_stav(), formaga=('procedur',)),
    U('effekten ur antalet klyvningar per sekund', FAM,
      '<p>I en forskningsreaktor sker \\(3{,}0\\cdot10^{16}\\) klyvningar per sekund. Varje klyvning frigör 200 MeV.</p>{FIG}'
      '<p>Hur stor effekt utvecklar reaktorn?</p>',
      Num(0.96, 'MW', 1e-6),
      [givet(['3{,}0\\cdot10^{16}\\ \\text{klyvningar per sekund}', 'E=200\\ \\text{MeV per klyvning}', 'e=1{,}602\\cdot10^{-19}\\ \\text{C}\\ \\text{(formelsamlingen)}'],
             'effekten \\(P\\).'),
       S('Gör om till joule: \\(1\\ \\text{eV}=1{,}602\\cdot10^{-19}\\ \\text{J}\\)', M('E=200\\cdot10^6\\cdot1{,}602\\cdot10^{-19}\\ \\text{J}'),
         M('E=3{,}204\\cdot10^{-11}\\ \\text{J}')),
       S('Effekt är energi per sekund: \\(P=\\dfrac{E}{t}\\)', P('Varje sekund frigörs energin från \\(3{,}0\\cdot10^{16}\\) klyvningar.'),
         M('P=3{,}0\\cdot10^{16}\\ \\text{s}^{-1}\\cdot3{,}204\\cdot10^{-11}\\ \\text{J}'), M('P\\approx9{,}6\\cdot10^5\\ \\text{W}=0{,}96\\ \\text{MW}'))],
      '0,96 MW.', 'Hur mycket energi frigörs varje sekund? Gör om MeV till J.', 2,
      fig_reaktor(), formaga=('procedur',)),
    U('generationer tills en kedjereaktion har över tusen klyvningar', FAM,
      '<p>I en kedjereaktion ger varje klyvning två neutroner, och båda klyver en ny kärna. Generation 1 är en enda klyvning.</p>{FIG}'
      '<p>I vilken generation är antalet klyvningar för första gången fler än 1 000?</p>',
      Antal(11),
      [S('Antalet fördubblas varje generation: \\(N=2^{g-1}\\)', P('Generation 1, 2, 3 och 4 har 1, 2, 4 och 8 klyvningar.')),
       S('Pröva när \\(2^{g-1}\\) blir större än 1 000', M('2^9=512\\qquad 2^{10}=1\\,024'),
         P('\\(2^{10}\\) är den första potensen över 1 000, och den hör till generation \\(g-1=10\\), alltså \\(g=11\\).'))],
      'Generation 11.', 'Skriv upp antalet klyvningar generation för generation. Hur ändras det?', 2,
      fig_kedja(), raknare=False, formaga=('procedur', 'begrepp')),
    ]


UPPG = uppgifter()
