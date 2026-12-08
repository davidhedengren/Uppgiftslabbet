"""Fy1, Gravitation (gravitation). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 15 kort på nivå 1, nästan alla av typen ”bestäm gravitationskraften mellan …”. Här finns Newtons tredje lag
(stenen drar i jorden), en tabell där avståndet ändras, en graf över tyngdaccelerationen på olika höjd, massa och tyngd
på månen, fyra klotpar att jämföra, ett berg som drar i en vandrare, en komet i en ellipsbana, två satelliter på olika
avstånd, höjden där g är en fjärdedel och en satellits avstånd ur kraften.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 4, None, 'gravitation'
VARDESIFFROR = 2
LAG = 'Gravitationslagen'
TYNGD = 'Tyngdacceleration på olika höjd och himlakroppar'
GRA = '#4a5b6a'
GRON = '#2f7d4a'
GLAG = 'Gravitationslagen: \\(F=G\\dfrac{m_1m_2}{r^2}\\)'
GH = 'Tyngdacceleration: \\(g=\\dfrac{GM}{r^2}\\)'
GK, MJ, RJ = 6.67e-11, 5.97e24, 6.371e6
JORD = 'Jordens massa är 5,97·10²⁴ kg och jordens radie är 6 371 km.'


def pil(p, q, farg=INK, w=2.6, spets=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bas = (q[0] - spets * ux, q[1] - spets * uy)
    v1 = (bas[0] - 0.5 * spets * uy, bas[1] + 0.5 * spets * ux)
    v2 = (bas[0] + 0.5 * spets * uy, bas[1] - 0.5 * spets * ux)
    return (linje(p, bas, farg, w)
            + f'<path d="M{q[0]:.1f} {q[1]:.1f} L{v1[0]:.1f} {v1[1]:.1f} L{v2[0]:.1f} {v2[1]:.1f} Z" fill="{farg}"/>')


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ figurer
def fig_sten():
    ut = (f'<path d="M20 250 Q210 150 400 250 Z" fill="#cfe3c8" stroke="{GRON}" stroke-width="2"/>'
          + text(210, 236, 'jorden', 15, 'middle', GRON, True)
          + f'<circle cx="210" cy="62" r="14" fill="#9aa3ad" stroke="{INK}" stroke-width="1.6"/>'
          + text(234, 52, 'sten', 14, 'start', INK, True)
          + pil((210, 80), (210, 140), ROD, 2.8)
          + text(222, 120, 'jorden drar i stenen: 15 N', 13, 'start', ROD, True)
          + pil((160, 218), (160, 162), BLA, 2.8)
          + text(150, 172, 'stenen drar', 13, 'end', BLA, True) + text(150, 189, 'i jorden: ?', 13, 'end', BLA, True))
    return svg(420, 252, 'En sten ovanför jordytan. En röd pil från stenen nedåt är märkt: jorden drar i stenen, 15 N. '
               'En blå pil från jorden uppåt är märkt: stenen drar i jorden, frågetecken.', ut)


def fig_g_hojd():
    f = lambda h: 9.82 * (6.371 / (6.371 + h)) ** 2  # noqa: E731
    g = graf(420, 270, 0, 12, 0, 11, kurvor=[(f, BLA)],
             xtick=[(i, str(i) if i % 2 == 0 else '') for i in range(0, 13)],
             ytick=[(i, str(i) if i % 2 == 0 else '') for i in range(0, 11)],
             xnamn='', ynamn='', marg=(44, 26, 34, 52),
             extra=text(240, 262, 'höjd h över jordytan (1 000 km)', 13, 'middle', INK, True)
             + text(10, 18, 'g (m/s²)', 13, 'start', INK, True),
             etikett='Graf över tyngdaccelerationen g i m/s² som funktion av höjden h över jordytan i tusental km, från 0 '
                     'till 12. Kurvan börjar vid 9,82 och sjunker allt långsammare.')
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def fig_komet():
    cx, cy, rx, ry = 220, 128, 170, 100
    fx = cx - math.sqrt(rx * rx - ry * ry)
    ut = (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{GRA}" stroke-width="1.6" stroke-dasharray="6 5"/>'
          + f'<circle cx="{fx:.1f}" cy="{cy}" r="12" fill="#f6c343" stroke="#c98a00" stroke-width="2"/>'
          + text(fx, cy + 32, 'solen', 14, 'middle', INK, True))
    for namn, (x, y), (dx, dy) in (('A', (cx - rx, cy), (-16, 5)), ('B', (cx, cy - ry), (0, -12)),
                                    ('C', (cx + rx, cy), (16, 5)), ('D', (cx, cy + ry), (0, 24))):
        ut += (f'<circle cx="{x}" cy="{y}" r="6" fill="{BLA}" stroke="{INK}" stroke-width="1.2"/>'
               + text(x + dx, y + dy, namn, 16, 'middle', INK, True))
    return svg(420, 262, 'En komet går i en avlång ellipsbana runt solen. Solen ligger nära bananas vänstra ände. Punkt A är '
               'banans vänstra ände nära solen, B är överst, C är högra änden längst från solen och D är nederst.', ut)


def fig_satelliter():
    x0, y0, R = 66, 100, 44
    ut = (f'<circle cx="{x0}" cy="{y0}" r="{R}" fill="#cfe0f3" stroke="{BLA}" stroke-width="2"/>'
          + text(x0, y0 - 10, 'jorden', 14, 'middle', INK, True)
          + f'<circle cx="{x0}" cy="{y0}" r="3" fill="{INK}"/>')
    for namn, k, m in (('A', 2, '500 kg'), ('B', 4, '1 000 kg')):
        x = x0 + k * 77
        ut += (f'<rect x="{x - 9}" y="{y0 - 7}" width="18" height="14" rx="2" fill="#9aa3ad" stroke="{INK}" stroke-width="1.4"/>'
               + linje((x - 22, y0), (x - 10, y0), INK, 1.4) + linje((x + 10, y0), (x + 22, y0), INK, 1.4)
               + text(x, y0 - 18, f'{namn}: {m}', 14, 'middle', INK, True))
    yA, yB = 168, 196
    xa, xb = x0 + 2 * 77, x0 + 4 * 77
    ut += (linje((x0, y0), (x0, yB + 6), GRA, 1.2, '4 4')
           + linje((xa, y0 + 12), (xa, yA + 6), GRA, 1.2, '4 4') + linje((xb, y0 + 12), (xb, yB + 6), GRA, 1.2, '4 4')
           + linje((x0, yA), (xa, yA), INK, 1.6) + text((x0 + xa) / 2, yA - 7, '2R', 15, 'middle', INK, True)
           + linje((x0, yB), (xb, yB), INK, 1.6) + text((x0 + xb) / 2, yB - 7, '4R', 15, 'middle', INK, True)
           + text(x0, yB + 22, 'jordens mitt', 12, 'middle', GRA, True))
    return svg(420, 226, 'Jorden med radien R. Satellit A med massan 500 kg är på avståndet 2R från jordens mitt och satellit B '
               'med massan 1 000 kg på avståndet 4R.', ut)


def fig_berg():
    ut = (linje((10, 196), (410, 196), GRA, 1.6)
          + f'<path d="M180 196 L280 56 L330 110 L360 92 L410 196 Z" fill="#c9c2b6" stroke="{INK}" stroke-width="1.6"/>'
          + f'<circle cx="300" cy="150" r="5" fill="{INK}"/>' + text(300, 172, 'bergets tyngdpunkt', 12, 'middle', INK, True)
          + f'<circle cx="60" cy="140" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>'
          + linje((60, 148), (60, 172), INK, 2.4) + linje((60, 172), (52, 195), INK, 2.4) + linje((60, 172), (68, 195), INK, 2.4)
          + linje((60, 156), (48, 168), INK, 2.4) + linje((60, 156), (72, 168), INK, 2.4)
          + linje((60, 216), (300, 216), INK, 1.4) + linje((60, 210), (60, 222), INK, 1.4) + linje((300, 210), (300, 222), INK, 1.4)
          + text(180, 236, '2,0 km', 14, 'middle', INK, True))
    return svg(420, 244, 'En vandrare står bredvid ett berg. Avståndet från vandraren till bergets tyngdpunkt är 2,0 km.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    gA = 500 / 2 ** 2
    gB = 1000 / 4 ** 2
    r_sat = math.sqrt(GK * MJ * 800 / 2.0e3)
    return [
    U('stenen drar i jorden', LAG,
      '<p>Jorden drar i en sten med kraften 15 N.</p>{FIG}<p>Hur stor kraft drar stenen i jorden med?</p>',
      Num(15, 'N', 0.15),
      [S('Newtons tredje lag: kraft och motkraft är lika stora', P('Jorden drar i stenen och stenen drar i jorden. Det är '
         'samma växelverkan, så krafterna är lika stora och motsatt riktade.')),
       S('Varför märks bara stenens rörelse?', P('Kraften 15 N ger stenen en stor acceleration, men jordens massa är så '
         'enorm att jordens acceleration blir omärkligt liten.'))],
      'Stenen drar i jorden med kraften 15 N.', 'Tänk på Newtons tredje lag.', 1,
      fig_sten(), raknare=False, formaga=('begrepp',)),
    U('tabell där avståndet ändras', LAG,
      '<p>Två klot drar varandra med en gravitationskraft. Tabellen visar kraften för olika avstånd mellan klotens '
      'mittpunkter. Massorna är hela tiden desamma.</p>'
      + tabell(['Avstånd (m)', 'Kraft (nN)'], [['1,0', '36'], ['2,0', '9,0'], ['3,0', '?']])
      + '<p>Vilken kraft ska stå i den tomma rutan?</p>',
      Num(4.0, 'nN', 0.04),
      [S(GLAG, P('Massorna ändras inte, så kraften är omvänt proportionell mot kvadraten på avståndet.')),
       S('Avståndet tredubblas', M('F=\\dfrac{36\\ \\text{nN}}{3^2}=\\dfrac{36\\ \\text{nN}}{9}=4{,}0\\ \\text{nN}')),
       S('Kontroll med den andra raden', P('Dubbla avståndet ger \\(36/2^2=9{,}0\\) nN, precis som i tabellen.'))],
      'Kraften är 4,0 nN.', 'Hur ändrades kraften när avståndet fördubblades?', 1,
      None, formaga=('procedur', 'begrepp')),
    U('graf över g på olika höjd', TYNGD,
      '<p>Grafen visar hur tyngdaccelerationen \\(g\\) beror på höjden \\(h\\) över jordytan.</p>{FIG}'
      '<p>Ungefär på vilken höjd är tyngdaccelerationen hälften så stor som vid jordytan?</p>',
      Num(2600, 'km', 300),
      [S('Läs av \\(g\\) vid ytan', P('Vid \\(h=0\\) är \\(g=9{,}82\\) m/s². Hälften är ungefär 4,9 m/s².')),
       S('Läs av höjden där kurvan har \\(g=4{,}9\\) m/s²', P('Kurvan passerar 4,9 m/s² vid ungefär 2,6 tusen km.')),
       S('Kontroll med formeln \\(g=\\dfrac{GM}{r^2}\\)', P('\\(g\\) halveras när \\(r^2\\) fördubblas, alltså när \\(r=\\sqrt2\\,R\\).'),
         M('h=(\\sqrt2-1)R\\approx0{,}41\\cdot6\\,371\\ \\text{km}'), M('h\\approx2\\,600\\ \\text{km}'))],
      'Ungefär 2 600 km över jordytan.', 'Hur stor är \\(g\\) vid \\(h=0\\)? Vad är hälften av det?', 1,
      fig_g_hojd(), formaga=('procedur', 'begrepp')),
    U('massa och tyngd på månen', TYNGD,
      '<p>Astronauten Sara har massan 80 kg på jorden. Hon reser till månen, där tyngdaccelerationen är mindre än på '
      'jorden.</p><p>Vad gäller för Saras massa och tyngd på månen?</p>',
      Alt([('Massan är 80 kg, men tyngden är mindre än på jorden', True,
            'Massan är mängden materia och ändras inte. Tyngden \\(mg\\) blir mindre när \\(g\\) är mindre.'),
           ('Både massan och tyngden är mindre än på jorden', False, 'Massan beror inte på var man är.'),
           ('Både massan och tyngden är desamma som på jorden', False, 'Tyngden är \\(mg\\), och \\(g\\) är mindre på månen.'),
           ('Massan är mindre, men tyngden är densamma', False, 'Det är tvärtom. Massan är densamma och tyngden mindre.')]),
      [S('Massan beror inte på platsen', P('Massan anger hur mycket materia Sara består av. Den är 80 kg både på jorden och på månen.')),
       S('Tyngdkraft: \\(F_g=mg\\)', P('Tyngden beror på tyngdaccelerationen. När \\(g\\) är mindre blir tyngden mindre.'))],
      'Massan är 80 kg, men tyngden är mindre än på jorden.', 'Vilken av storheterna beror på \\(g\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('fyra klotpar att jämföra', LAG,
      '<p>Tabellen visar fyra par av klot och avståndet mellan klotens mittpunkter.</p>'
      + tabell(['Par', 'Massor', 'Avstånd'], [['1', '2,0 kg och 3,0 kg', '1,0 m'], ['2', '5,0 kg och 5,0 kg', '2,0 m'],
                                             ['3', '1,0 kg och 2,0 kg', '0,50 m'], ['4', '10 kg och 10 kg', '4,0 m']])
      + '<p>Vilket par drar varandra med störst gravitationskraft?</p>',
      Alt([('Par 1', False, 'Par 1 ger \\(\\dfrac{2{,}0\\cdot3{,}0}{1{,}0^2}=6{,}0\\), mindre än par 3.'),
           ('Par 2', False, 'Par 2 ger \\(\\dfrac{5{,}0\\cdot5{,}0}{2{,}0^2}\\approx6{,}3\\), mindre än par 3.'),
           ('Par 3', True, 'Par 3 har minst massor men kortast avstånd: \\(\\dfrac{1{,}0\\cdot2{,}0}{0{,}50^2}=8{,}0\\).'),
           ('Par 4', False, 'Par 4 har störst massor men fyra meters avstånd: \\(\\dfrac{10\\cdot10}{4{,}0^2}\\approx6{,}3\\).')]),
      [S(GLAG, P('\\(G\\) är densamma för alla par, så det räcker att jämföra \\(\\dfrac{m_1m_2}{r^2}\\).')),
       S('Räkna ut \\(\\dfrac{m_1m_2}{r^2}\\) för varje par',
         M('\\text{par 1: }\\dfrac{2{,}0\\cdot3{,}0}{1{,}0^2}=6{,}0'), M('\\text{par 2: }\\dfrac{5{,}0\\cdot5{,}0}{2{,}0^2}\\approx6{,}3'),
         M('\\text{par 3: }\\dfrac{1{,}0\\cdot2{,}0}{0{,}50^2}=8{,}0'), M('\\text{par 4: }\\dfrac{10\\cdot10}{4{,}0^2}\\approx6{,}3')),
       S('Jämför', P('Par 3 har störst kraft. Avståndet i kvadrat väger tungt, så det korta avståndet vinner över de små massorna.'))],
      'Par 3 drar varandra med störst kraft.', 'Vad händer med kraften när avståndet halveras? När det fyrdubblas?', 1,
      None, formaga=('procedur', 'begrepp')),
    U('berget som drar i vandraren', LAG,
      '<p>Du har massan 70 kg och står bredvid ett berg med massan \\(1{,}0\\cdot10^{12}\\) kg. Räkna med att bergets massa '
      'är samlad i dess tyngdpunkt.</p>{FIG}<p>Hur stor är gravitationskraften från berget på dig?</p>',
      Num(GK * 70 * 1.0e12 / 2.0e3 ** 2, 'N', 1.2e-5),
      [givet('\\(m_1=70\\) kg, \\(m_2=1{,}0\\cdot10^{12}\\) kg, \\(r=2{,}0\\ \\text{km}=2{,}0\\cdot10^3\\) m. Sökt: kraften \\(F\\).'),
       S(GLAG, M('F=6{,}67\\cdot10^{-11}\\cdot\\dfrac{70\\cdot1{,}0\\cdot10^{12}}{(2{,}0\\cdot10^3)^2}\\ \\text{N}'),
         M('F\\approx1{,}2\\cdot10^{-3}\\ \\text{N}')),
       S('Jämför med tyngden', P('Din tyngd är ungefär \\(70\\cdot9{,}82\\approx690\\) N. Bergets dragning är ungefär '
         '600 000 gånger mindre, så den märks inte.'))],
      'Kraften är ungefär \\(1{,}2\\cdot10^{-3}\\) N.', 'Gör om avståndet till meter innan du sätter in.', 1,
      fig_berg(), formaga=('procedur',)),
    U('kometen i ellipsbanan', LAG,
      '<p>En komet rör sig i en avlång bana runt solen.</p>{FIG}'
      '<p>I vilken punkt är gravitationskraften från solen på kometen störst?</p>',
      Alt([('I punkt A', True, 'A ligger närmast solen, och kraften är störst där avståndet är minst.'),
           ('I punkt B', False, 'B ligger längre från solen än A.'),
           ('I punkt C', False, 'C ligger längst från solen, så där är kraften minst.'),
           ('Kraften är lika stor i alla punkter', False, 'Kraften beror på avståndet, och avståndet ändras längs banan.')]),
      [S(GLAG, P('Kometens och solens massor är desamma i hela banan. Kraften beror bara på avståndet \\(r\\).')),
       S('Kortast avstånd ger störst kraft', P('Punkt A ligger närmast solen. Där är \\(r\\) minst och kraften störst. B och D '
         'ligger lika långt från solen, och C ligger längst bort.'))],
      'Kraften är störst i punkt A.', 'Vilken storhet i gravitationslagen ändras när kometen rör sig?', 1,
      fig_komet(), raknare=False, formaga=('begrepp',)),
    U('två satelliter på olika avstånd', LAG,
      '<p>Två satelliter går i bana runt jorden. Satellit A har massan 500 kg och satellit B massan 1 000 kg.</p>{FIG}'
      '<p>Hur många gånger större är gravitationskraften från jorden på A än på B?</p>',
      Num(gA / gB, None, 0.02),
      [S(GLAG, P('Jordens massa \\(M\\) och \\(G\\) är desamma för båda satelliterna. Jämför \\(\\dfrac{m}{r^2}\\).')),
       S('Sätt in för båda', M('F_A\\propto\\dfrac{500}{(2R)^2}=\\dfrac{125}{R^2}'), M('F_B\\propto\\dfrac{1\\,000}{(4R)^2}=\\dfrac{62{,}5}{R^2}')),
       S('Kvoten', M('\\dfrac{F_A}{F_B}=\\dfrac{125}{62{,}5}=2{,}0'),
         P('B har dubbelt så stor massa, men det dubbla avståndet gör kraften fyra gånger mindre.'))],
      'Kraften på A är 2,0 gånger så stor som på B.', 'Vad händer med kraften när massan fördubblas? När avståndet fördubblas?', 2,
      fig_satelliter(), formaga=('procedur', 'begrepp')),
    U('höjden där g är en fjärdedel', TYNGD,
      '<p>På vilken höjd över jordytan är tyngdaccelerationen en fjärdedel av den vid jordytan?</p>',
      Num(6371, 'km', 64),
      [givet('\\(g=\\tfrac14 g_0\\), jordens radie \\(R=6\\,371\\) km. Sökt: höjden \\(h\\) över ytan.'),
       S(GH, P('\\(g\\) är omvänt proportionell mot \\(r^2\\). En fjärdedel så stor \\(g\\) kräver att \\(r^2\\) blir fyra gånger '
         'så stort, alltså att \\(r\\) fördubblas.'), M('r=2R')),
       S('Höjden över ytan', M('h=r-R=2R-R=R'), M('h=6\\,371\\ \\text{km}\\approx6\\,400\\ \\text{km}'))],
      'Ungefär 6 400 km över jordytan, alltså en jordradie.', 'Hur mycket större måste avståndet till jordens mitt vara?', 2,
      None, formaga=('procedur', 'begrepp'), kg='Jordens radie är 6 371 km.'),
    U('satellitens avstånd ur kraften', LAG,
      '<p>En satellit med massan 800 kg påverkas av gravitationskraften 2,0 kN från jorden.</p>'
      '<p>Hur långt från jordens mitt är satelliten?</p>',
      Num(r_sat, 'm', r_sat * 0.01),
      [givet('\\(m=800\\) kg, \\(F=2{,}0\\cdot10^3\\) N, \\(M=5{,}97\\cdot10^{24}\\) kg. Sökt: avståndet \\(r\\).'),
       S(GLAG + ', lös ut \\(r\\)', M('r=\\sqrt{\\dfrac{GMm}{F}}')),
       S('Sätt in', M('r=\\sqrt{\\dfrac{6{,}67\\cdot10^{-11}\\cdot5{,}97\\cdot10^{24}\\cdot800}{2{,}0\\cdot10^3}}\\ \\text{m}'),
         M('r\\approx1{,}3\\cdot10^{7}\\ \\text{m}')),
       S('Rimligt?', P('Det är ungefär två jordradier, alltså drygt 6 000 km över jordytan.'))],
      'Satelliten är ungefär \\(1{,}3\\cdot10^{7}\\) m från jordens mitt.', 'Lös ut \\(r^2\\) ur gravitationslagen först.', 2,
      None, formaga=('procedur',), kg=JORD),
    ]


UPPG = uppgifter()
