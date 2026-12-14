"""Fy1, Ström (strom). Tio uppgifter, sex på träningsnivå 1 och fyra på nivå 2 (2026-12-08).

Området hade många kort av typen ”laddningen passerar på tiden … , beräkna strömmen”. Här finns andra
representationer och sammanhang: vad 2,0 A betyder (flerval), vilken apparat i en tabell som drar störst ström
(flerval), laddningen ur ett I–t-diagram vid svetsning, strömmen i en pannlampa ur batteriets mAh och drifttid,
hur länge ett hörapparatsbatteri räcker, strömmen i grenuttagets sladd, skillnaden i ström ur två linjer i ett
Q–t-diagram, räckvidden för en elsparkcykel, tiden för ett givet antal elektroner och hur mycket som är kvar i ett
mobilbatteri efter ett dygn.

Facit följer agent/FACITMALL.md: givet och sökt, formeln i en rubrik och en svarsrad.
"""
from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .fy1_multimeter import batteri_v, lampa, matare, trad
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'strom'
VARDESIFFROR = 2
GRA = '#4a5b6a'
KRETS = 'Ström och laddning i kretsar'
LADD = 'Ström och laddningsmängd'
STROM = 'Ström: \\(I=\\dfrac{Q}{t}\\)'
LADDNING = 'Laddning: \\(Q=I\\cdot t\\)'
GREN = 'Strömmen i en förgrening: \\(I=I_1+I_2+I_3\\)'


def givet(rader, sokt):
    return S('Givet och sökt', M('\\begin{aligned}' + '\\\\'.join('&' + r for r in rader) + '\\end{aligned}'), P('Sökt: ' + sokt))


def ljusare(s):
    return s.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


# ------------------------------------------------------------------ figurer
def fig_tva_ampere():
    yt, yb = 60, 190
    ut = (batteri_v(70, 125) + trad([(70, 119), (70, yt), (186, yt)]) + matare(200, yt, 'A') + trad([(214, yt), (330, yt), (330, 113)])
          + lampa(330, 125) + trad([(330, 137), (330, yb), (70, yb), (70, 131)]))
    return svg(400, 215, 'En krets med ett batteri, en amperemeter och en lampa.', ut)


def fig_svets():
    def extra(X, Y):
        return (f'<rect x="{X(0):.1f}" y="{Y(120):.1f}" width="{X(15) - X(0):.1f}" height="{Y(0) - Y(120):.1f}" fill="#dfe8f3" opacity="0.7"/>'
                + linje((X(0), Y(120)), (X(15), Y(120)), BLA, 2.6) + linje((X(15), Y(120)), (X(15), Y(0)), BLA, 2.6)
                + linje((X(15), Y(0)), (X(20), Y(0)), BLA, 2.6))
    return ljusare(graf(420, 250, 0, 23, 0, 150, [], [(v, str(v)) for v in (5, 10, 15, 20)], [(v, str(v)) for v in (30, 60, 90, 120)],
                        xnamn='t (s)', ynamn='I (A)', marg=(46, 30, 26, 36), extra=extra,
                        etikett='Strömmen genom svetselektroden som funktion av tiden. Strömmen är 120 ampere från 0 till 15 sekunder '
                                'och noll därefter.'))


def fig_batteri_etikett(rad1, rad2, bredd=150):
    x0 = 200 - bredd / 2
    return svg(400, 150, f'Ett batteri märkt {rad1} {rad2}.',
               f'<rect x="{x0}" y="35" width="{bredd}" height="80" rx="10" fill="#eef4fc" stroke="{INK}" stroke-width="2.2"/>'
               f'<rect x="{x0 + bredd}" y="60" width="12" height="30" rx="3" fill="{INK}"/>'
               + text(200, 70, rad1, 17, fill=INK, bold=True) + text(200, 96, rad2, 15, fill=BLA, bold=True))


def fig_knappcell():
    return svg(400, 160, 'Ett runt knappcellsbatteri till en hörapparat, märkt 180 milliamperetimmar.',
               f'<ellipse cx="200" cy="105" rx="70" ry="22" fill="#c9ccd1" stroke="{INK}" stroke-width="2"/>'
               f'<rect x="130" y="70" width="140" height="35" fill="#dfe2e6" stroke="none"/>'
               + linje((130, 70), (130, 105), INK, 2) + linje((270, 70), (270, 105), INK, 2)
               + f'<ellipse cx="200" cy="70" rx="70" ry="22" fill="#eef1f4" stroke="{INK}" stroke-width="2"/>'
               + text(286, 92, '180 mAh', 16, 'start', INK, True) + text(200, 140, 'hörapparatsbatteri', 13, fill=GRA))


def fig_grenuttag():
    yt, yb, xk = 55, 205, 96
    ym = (yt + yb) / 2
    ut = (f'<circle cx="{xk}" cy="{ym}" r="18" fill="#fff" stroke="{INK}" stroke-width="2"/>'
          + f'<path d="M{xk - 9} {ym} q 4.5 -8 9 0 t 9 0" fill="none" stroke="{INK}" stroke-width="2"/>'
          + text(xk - 24, ym + 5, '230 V', 13, 'end', INK, True)
          + trad([(xk, ym - 18), (xk, yt), (146, yt)]) + matare(160, yt, 'A') + text(160, yt - 22, '?', 15, 'middle', ROD, True)
          + trad([(174, yt), (450, yt)]) + trad([(xk, ym + 18), (xk, yb), (450, yb)]))
    for x, namn, strom in ((230, 'golvlampa', '0,26 A'), (340, 'laddare', '0,10 A'), (450, 'tv', '0,45 A')):
        ut += (trad([(x, yt), (x, ym - 20)]) + f'<rect x="{x - 34}" y="{ym - 20}" width="68" height="40" rx="6" fill="#dfe8f3" stroke="{INK}" stroke-width="2"/>'
               + trad([(x, ym + 20), (x, yb)]) + text(x, ym + 5, namn, 12, 'middle', INK, True)
               + text(x + 6, ym - 30, strom, 13, 'start', BLA, True))
    return svg(510, 230, 'En golvlampa som drar 0,26 ampere, en mobilladdare som drar 0,10 ampere och en tv som drar 0,45 ampere är '
               'parallellkopplade till elnätet på 230 volt via samma grenuttag. En amperemeter sitter i grenuttagets sladd och visar ett okänt värde.', ut)


def fig_qt_tva():
    def extra(X, Y):
        return (text(X(10) + 6, Y(30) - 8, 'A', 15, 'start', BLA, True) + text(X(10) + 6, Y(12) - 8, 'B', 15, 'start', GRON, True)
                + f'<circle cx="{X(10):.1f}" cy="{Y(30):.1f}" r="4" fill="{BLA}"/><circle cx="{X(10):.1f}" cy="{Y(12):.1f}" r="4" fill="{GRON}"/>')
    return ljusare(graf(420, 270, 0, 11.6, 0, 33, [(lambda t: 3 * t if t <= 10 else None, BLA), (lambda t: 1.2 * t if t <= 10 else None, GRON)],
                        [(v, str(v)) for v in (2, 4, 6, 8, 10)], [(v, str(v)) for v in (6, 12, 18, 24, 30)],
                        xnamn='t (s)', ynamn='Q (C)', marg=(44, 34, 26, 36), extra=extra,
                        etikett='Laddningen som har passerat två lampor A och B som funktion av tiden. Båda graferna är räta linjer genom origo. '
                                'Linje A når 30 coulomb vid 10 sekunder och linje B når 12 coulomb vid 10 sekunder.'))


def fig_sparkcykel():
    yt, yb = 60, 190
    ut = (batteri_v(80, 125, '36 V') + trad([(80, 119), (80, yt), (186, yt)]) + matare(200, yt, 'A') + trad([(214, yt), (330, yt), (330, 107)])
          + f'<circle cx="330" cy="125" r="18" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(330, 131, 'M', 16, fill=INK, bold=True)
          + trad([(330, 143), (330, yb), (80, yb), (80, 131)])
          + text(352, 130, 'motor', 13, 'start', GRA))
    return svg(420, 215, 'Elsparkcykelns krets: ett batteri märkt 36 volt, en amperemeter och motorn.', ut)


def fig_elektroner():
    y = 90
    ut = (f'<rect x="40" y="{y - 22}" width="280" height="44" rx="22" fill="#f1e3cf" stroke="{INK}" stroke-width="2"/>'
          + ''.join(f'<circle cx="{x}" cy="{y + dy}" r="6" fill="{BLA}"/>' + linje((x - 3, y + dy), (x + 3, y + dy), '#fff', 2)
                    for x, dy in ((80, -8), (125, 7), (170, -6), (215, 8), (260, -7), (295, 6)))
          + linje((300, y + 40), (110, y + 40), BLA, 2) + f'<path d="M100 {y + 40} L112 {y + 34} L112 {y + 46} Z" fill="{BLA}"/>'
          + text(205, y + 60, 'elektronerna', 13, fill=BLA, bold=True)
          + trad([(320, y), (346, y)]) + matare(360, y, 'A'))
    return svg(420, 170, 'En ledning i en USB-kabel med elektroner som rör sig åt vänster. En amperemeter sitter i ledningen.', ut)


def fig_mobil():
    def extra(X, Y):
        return (linje((X(0), Y(300)), (X(6), Y(300)), BLA, 2.6) + linje((X(6), Y(300)), (X(6), Y(20)), BLA, 2.6)
                + linje((X(6), Y(20)), (X(24), Y(20)), BLA, 2.6)
                + text(X(3), Y(300) + 20, 'skärmen på', 13, fill=GRA) + text(X(15), Y(20) - 26, 'vila', 13, fill=GRA))
    # Felrapport 2026-12-14 08:04: 20 mA utsatt på strömaxeln med en streckad stödlinje fram till kurvan.
    stod = ('<line x1="48.0" y1="212.4" x2="128.4" y2="212.4" stroke="#2f6fca" stroke-width="1.2" stroke-dasharray="4 3"/>'
            '<line x1="43.0" y1="212.4" x2="48.0" y2="212.4" stroke="#172b3a" stroke-width="1.6"/>'
            '<text x="42.0" y="216.4" font-family="Arial,sans-serif" font-size="13" text-anchor="end" fill="#2f6fca" '
            'font-weight="600">20</text></svg>')
    return ljusare(graf(440, 260, 0, 27, 0, 340, [], [(v, str(v)) for v in (6, 12, 18, 24)], [(v, str(v)) for v in (50, 100, 150, 200, 250, 300)],
                        xnamn='t (h)', ynamn='I (mA)', marg=(48, 30, 26, 36), extra=extra,
                        etikett='Strömmen från ett mobilbatteri under ett dygn. Strömmen är 300 milliampere de första 6 timmarna '
                                'och 20 milliampere de följande 18 timmarna.')).replace('</svg>', stod)


# ------------------------------------------------------------------ uppgifter
TABELL = ('<table class="data"><thead><tr><th>Apparat</th><th>Laddning</th><th>Tid</th></tr></thead><tbody>'
          '<tr><td>elvisp</td><td>120 C</td><td>60 s</td></tr>'
          '<tr><td>hårtork</td><td>1 600 C</td><td>200 s</td></tr>'
          '<tr><td>brödrost</td><td>900 C</td><td>300 s</td></tr>'
          '<tr><td>dammsugare</td><td>1 200 C</td><td>240 s</td></tr></tbody></table>')


def uppgifter():
    assert abs(2.6 / 13 - 0.20) < 1e-12 and abs(180 / 1.5 - 120) < 1e-9 and abs(0.26 + 0.10 + 0.45 - 0.81) < 1e-12
    assert abs(30 / 10 - 12 / 10 - 1.8) < 1e-12 and 10 / 5.0 * 20 == 40
    assert all(5.25 <= 1.0e20 * e / 3.0 < 5.35 for e in (1.6e-19, 1.602e-19))
    assert (4000 - (300 * 6 + 20 * 18)) / 4000 * 100 == 46
    assert [q / t for q, t in ((120, 60), (1600, 200), (900, 300), (1200, 240))] == [2, 8, 3, 5]
    return [
    U('vad 2,0 A betyder', LADD,
      '<p>En amperemeter i en krets visar 2,0 A.</p>{FIG}<p>Vad betyder det att strömmen är 2,0 A?</p>',
      Alt([('Laddningen 2,0 C passerar amperemetern varje sekund.', True, '1 A betyder 1 C per sekund, så 2,0 A är 2,0 C per sekund.'),
           ('2,0 elektroner passerar amperemetern varje sekund.', False, 'En elektron har en mycket liten laddning. Det behövs väldigt många elektroner för att få 1 C.'),
           ('Varje coulomb laddning får energin 2,0 J.', False, 'Energi per laddning är spänning, som mäts i volt.'),
           ('Laddningen 2,0 C finns lagrad i lampan.', False, 'Laddningen passerar genom lampan och lagras inte där. Strömmen säger hur mycket som passerar per sekund.')]),
      [S(STROM, P('Strömmen är laddningen som passerar en punkt i kretsen per tidsenhet. Enheten är ampere: 1 A = 1 C/s.')),
       S('Sätt in 2,0 A', M('2{,}0\\ \\text{A}=2{,}0\\ \\text{C/s}'), P('Varje sekund passerar laddningen 2,0 C amperemetern.'))],
      'Laddningen 2,0 C passerar amperemetern varje sekund.', 'Ström är laddning per tid. Vilken enhet har laddning, och vilken har tid?', 1,
      fig_tva_ampere(), raknare=False, formaga=('begrepp',)),
    U('apparaten som drar störst ström ur en tabell', KRETS,
      '<p>Tabellen visar hur stor laddning som passerade genom fyra köksapparater och hur lång tid det tog.</p>' + TABELL +
      '<p>Vilken apparat drar störst ström?</p>',
      Alt([('Elvisp', False, 'Elvispen har minst laddning, men också kortast tid. Strömmen blir 120 C / 60 s = 2 A.'),
           ('Hårtork', True, 'Strömmen blir 1 600 C / 200 s = 8 A, vilket är störst.'),
           ('Brödrost', False, 'Strömmen blir 900 C / 300 s = 3 A.'),
           ('Dammsugare', False, 'Dammsugaren har inte störst laddning per sekund. Strömmen blir 1 200 C / 240 s = 5 A.')]),
      [S(STROM, P('Strömmen är laddningen per sekund. Räkna ut den för varje apparat.')),
       S('Dela laddningen med tiden', M('\\begin{aligned}&\\text{elvisp: }\\dfrac{120\\ \\text{C}}{60\\ \\text{s}}=2\\ \\text{A}\\\\'
                                       '&\\text{hårtork: }\\dfrac{1\\,600\\ \\text{C}}{200\\ \\text{s}}=8\\ \\text{A}\\\\'
                                       '&\\text{brödrost: }\\dfrac{900\\ \\text{C}}{300\\ \\text{s}}=3\\ \\text{A}\\\\'
                                       '&\\text{dammsugare: }\\dfrac{1\\,200\\ \\text{C}}{240\\ \\text{s}}=5\\ \\text{A}\\end{aligned}'),
         P('Hårtorken drar störst ström.'))],
      'Hårtorken.', 'Störst laddning betyder inte störst ström. Vad ska laddningen delas med?', 1,
      None, formaga=('procedur', 'begrepp')),
    U('laddningen ur ett I–t-diagram vid svetsning', LADD,
      '<p>Vid svetsning går en stor ström genom svetselektroden. Diagrammet visar strömmen under en svets.</p>{FIG}'
      '<p>Hur stor laddning passerar genom elektroden under svetsen?</p>',
      Num(1800, 'C', 1e-6),
      [givet(['I=120\\ \\text{A}\\ \\text{(avläst)}', 't=15\\ \\text{s}\\ \\text{(avläst)}'], 'laddningen \\(Q\\).'),
       S(LADDNING, P('Strömmen är konstant, så laddningen är arean under grafen: en rektangel med höjden 120 A och bredden 15 s.'),
         M('Q=120\\ \\text{A}\\cdot15\\ \\text{s}=1\\,800\\ \\text{C}'))],
      '1 800 C.', 'Hur länge är strömmen på, och hur stor är den? Laddningen är arean under grafen.', 1,
      fig_svets(), formaga=('procedur',)),
    U('strömmen i en pannlampa ur batteriets mAh', LADD,
      '<p>Figuren visar märkningen på batteriet i en pannlampa. På högsta läget räcker ett fulladdat batteri i 13 timmar.</p>{FIG}'
      '<p>Hur stor ström drar pannlampan på högsta läget?</p>',
      Num(0.20, 'A', 1e-6),
      [givet(['Q=2\\,600\\ \\text{mAh}', 't=13\\ \\text{h}'], 'strömmen \\(I\\).'),
       S(STROM, P('Med laddningen i mAh och tiden i timmar blir strömmen i mA.'),
         M('I=\\dfrac{2\\,600\\ \\text{mAh}}{13\\ \\text{h}}=200\\ \\text{mA}=0{,}20\\ \\text{A}'))],
      '0,20 A (200 mA).', 'mAh betyder milliampere gånger timmar. Dela med tiden i timmar.', 1,
      fig_batteri_etikett('2 600 mAh', 'pannlampa'), formaga=('procedur',)),
    U('hur länge ett hörapparatsbatteri räcker', LADD,
      '<p>Figuren visar märkningen på batteriet till en hörapparat. Hörapparaten drar strömmen 1,5 mA.</p>{FIG}'
      '<p>Hur många timmar räcker batteriet?</p>',
      Num(120, 'h', 1e-6),
      [givet(['Q=180\\ \\text{mAh}', 'I=1{,}5\\ \\text{mA}'], 'tiden \\(t\\) i timmar.'),
       S(STROM + ', lös ut \\(t=\\dfrac{Q}{I}\\)', P('Laddningen i mAh delat med strömmen i mA ger tiden i timmar.'),
         M('t=\\dfrac{180\\ \\text{mAh}}{1{,}5\\ \\text{mA}}=120\\ \\text{h}'))],
      '120 h.', 'Batteriet innehåller 180 mAh. Hur många timmar räcker det om strömmen är 1,5 mA?', 1,
      fig_knappcell(), formaga=('procedur',)),
    U('strömmen i sladden till ett grenuttag', KRETS,
      '<p>En golvlampa, en mobilladdare och en tv sitter i samma grenuttag. De är parallellkopplade, och all ström till dem '
      'går genom grenuttagets sladd.</p>{FIG}<p>Hur stor ström går i grenuttagets sladd?</p>',
      Num(0.81, 'A', 1e-6),
      [givet(['I_1=0{,}26\\ \\text{A}\\ \\text{(golvlampan)}', 'I_2=0{,}10\\ \\text{A}\\ \\text{(laddaren)}', 'I_3=0{,}45\\ \\text{A}\\ \\text{(tv:n)}'],
             'strömmen \\(I\\) i sladden.'),
       S(GREN, P('Strömmen i sladden delar sig till de tre apparaterna, så den är summan av deras strömmar.'),
         M('I=0{,}26\\ \\text{A}+0{,}10\\ \\text{A}+0{,}45\\ \\text{A}=0{,}81\\ \\text{A}'))],
      '0,81 A.', 'All ström till apparaterna går först genom sladden. Hur hänger strömmarna ihop?', 1,
      fig_grenuttag(), formaga=('procedur', 'begrepp')),
    U('skillnaden i ström ur två linjer i ett Q–t-diagram', KRETS,
      '<p>Diagrammet visar hur stor laddning som har passerat genom två lampor A och B.</p>{FIG}'
      '<p>Hur mycket större är strömmen genom lampa A än genom lampa B?</p>',
      Num(1.8, 'A', 1e-6),
      [givet(['\\text{A: }Q=30\\ \\text{C vid }t=10\\ \\text{s}', '\\text{B: }Q=12\\ \\text{C vid }t=10\\ \\text{s}'],
             'skillnaden mellan strömmarna.'),
       S(STROM + ': lutningen i Q–t-diagrammet', M('I_A=\\dfrac{30\\ \\text{C}}{10\\ \\text{s}}=3{,}0\\ \\text{A}'),
         M('I_B=\\dfrac{12\\ \\text{C}}{10\\ \\text{s}}=1{,}2\\ \\text{A}')),
       S('Skillnaden: \\(I_A-I_B\\)', M('3{,}0\\ \\text{A}-1{,}2\\ \\text{A}=1{,}8\\ \\text{A}'))],
      '1,8 A.', 'Läs av laddningen för båda lamporna vid samma tid. Strömmen är laddning per sekund.', 2,
      fig_qt_tva(), formaga=('procedur', 'begrepp')),
    U('räckvidden för en elsparkcykel', LADD,
      '<p>En elsparkcykel har ett batteri märkt 10 Ah. När den kör i 20 km/h drar motorn strömmen 5,0 A.</p>{FIG}'
      '<p>Hur långt kan man köra i 20 km/h på ett fulladdat batteri?</p>',
      Num(40, 'km', 1e-6),
      [givet(['Q=10\\ \\text{Ah}', 'I=5{,}0\\ \\text{A}', 'v=20\\ \\text{km/h}'], 'sträckan \\(s\\).'),
       S(STROM + ', lös ut \\(t=\\dfrac{Q}{I}\\)', M('t=\\dfrac{10\\ \\text{Ah}}{5{,}0\\ \\text{A}}=2{,}0\\ \\text{h}')),
       S('Sträckan vid konstant fart: \\(s=v\\cdot t\\)', M('s=20\\ \\text{km/h}\\cdot2{,}0\\ \\text{h}=40\\ \\text{km}'))],
      '40 km.', 'Räkna först ut hur många timmar batteriet räcker.', 2,
      fig_sparkcykel(), formaga=('procedur', 'modellering')),
    U('tiden för ett visst antal elektroner i en USB-kabel', LADD,
      '<p>En USB-kabel laddar en mobil med strömmen 3,0 A.</p>{FIG}'
      '<p>Hur lång tid tar det för \\(1{,}0\\cdot10^{20}\\) elektroner att passera ett tvärsnitt av ledningen?</p>',
      Num(5.3, 's', 1e-6),
      [givet(['I=3{,}0\\ \\text{A}', 'N=1{,}0\\cdot10^{20}', 'e=1{,}602\\cdot10^{-19}\\ \\text{C}\\ \\text{(formelsamlingen)}'], 'tiden \\(t\\).'),
       S('Laddningen hos \\(N\\) elektroner: \\(Q=N\\cdot e\\)', M('Q=1{,}0\\cdot10^{20}\\cdot1{,}602\\cdot10^{-19}\\ \\text{C}=16{,}02\\ \\text{C}')),
       S(STROM + ', lös ut \\(t=\\dfrac{Q}{I}\\)', M('t=\\dfrac{16{,}02\\ \\text{C}}{3{,}0\\ \\text{A}}\\approx5{,}3\\ \\text{s}'))],
      '5,3 s.', 'Räkna först ut hur stor laddning elektronerna har tillsammans.', 2,
      fig_elektroner(), formaga=('procedur',)),
    U('hur mycket som är kvar i ett mobilbatteri efter ett dygn', LADD,
      '<p>Ett fulladdat mobilbatteri har kapaciteten 4 000 mAh. Diagrammet visar strömmen från batteriet under ett dygn.</p>{FIG}'
      '<p>Hur många procent av batteriets laddning finns kvar efter dygnet?</p>',
      Num(46, '%', 1e-6),
      [givet(['300\\ \\text{mA i }6\\ \\text{h}\\ \\text{(avläst)}', '20\\ \\text{mA i }18\\ \\text{h}\\ \\text{(avläst)}', 'Q_{\\text{full}}=4\\,000\\ \\text{mAh}'],
             'andelen laddning som är kvar.'),
       S(LADDNING + ' för varje del av dygnet', M('Q_1=300\\ \\text{mA}\\cdot6\\ \\text{h}=1\\,800\\ \\text{mAh}'),
         M('Q_2=20\\ \\text{mA}\\cdot18\\ \\text{h}=360\\ \\text{mAh}'), P('Det är arean under grafen i de två delarna.')),
       S('Laddningen som är kvar', M('Q_1+Q_2=2\\,160\\ \\text{mAh}'), M('4\\,000\\ \\text{mAh}-2\\,160\\ \\text{mAh}=1\\,840\\ \\text{mAh}')),
       S('Andelen: \\(\\dfrac{\\text{delen}}{\\text{det hela}}\\)', M('\\dfrac{1\\,840\\ \\text{mAh}}{4\\,000\\ \\text{mAh}}=0{,}46=46\\ \\%'))],
      '46 %.', 'Arean under grafen är laddningen som batteriet har gett. Räkna den för skärmtiden och vilan var för sig.', 2,
      fig_mobil(), formaga=('procedur', 'modellering')),
    ]


UPPG = uppgifter()
