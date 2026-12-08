"""Fy1, Elektromagnetisk strålning (em_stralning). Tio uppgifter, fem på nivå 1 och fem på nivå 2 (2026-12-08).

Området hade 43 kort på nivå 1–2. Nästan alla var ”Bestäm våglängden/frekvensen/energin” utan figur, och bara ett hade
figur. Här finns våglängden avläst i en figur, två vågor att jämföra, en tabell över spektrumet, radiosignaler från Mars,
fotonenergin avläst i en graf, mikrovågsugnens galler, chokladförsöket i mikrovågsugnen, Bluetooth jämfört med 5G,
lysdioder i ett stapeldiagram och ljusåret.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, svg, text
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 9, None, 'em_stralning'
VARDESIFFROR = 2
SPEKT = 'Det elektromagnetiska spektrumet'
FOTON = 'Fotonenergi'
GRA = '#4a5b6a'
GRON = '#2f9d4a'
GUL = '#e0b422'

C = 2.998e8
H = 6.626e-34
E_LADD = 1.602e-19
HC_EV_NM = H * C / E_LADD * 1e9   # ungefär 1 240 eV·nm
VAG = 'Vågekvationen: \\(c=f\\lambda\\)'
FOTONENERGI = 'Fotonens energi: \\(E=hf=\\dfrac{hc}{\\lambda}\\)'


def morkt(g):
    return g.replace('stroke="#e3e9f0" stroke-width="1"', 'stroke="#A29EA8" stroke-width="1.2"')


def tal(v):
    return f'{v:g}'.replace('.', ',')


def vag(x0, x1, y0, amp, perioder, farg=BLA, w=2.6):
    pts = []
    for i in range(241):
        u = i / 240
        pts.append(f'{x0 + u * (x1 - x0):.1f},{y0 - amp * math.sin(2 * math.pi * perioder * u):.1f}')
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{farg}" stroke-width="{w}"/>'


# ------------------------------------------------------------------ figurer
def fig_vaglangd():
    x0, x1 = 40, 380
    ut = vag(x0, x1, 100, 46, 3) + linje((x0, 100), (x1, 100), GRA, 1, '4 4')
    ut += linje((x0, 180), (x1, 180), INK, 1.4)
    for i in range(7):
        x = x0 + i * (x1 - x0) / 6
        ut += linje((x, 174), (x, 186), INK, 1.4) + text(x, 204, str(i), 13, 'middle', GRA, True)
    ut += text(x1 + 30, 204, 'm', 13, 'end', GRA, True)
    return svg(420, 220, 'En radiovåg ritad längs en sträcka från 0 till 6 meter. Vågen gör tre hela svängningar på de sex metrarna.', ut)


def fig_tva_vagor():
    ut = ''
    for i, (b, n, f) in enumerate((('A', 2, BLA), ('B', 4, ROD))):
        y = 62 + i * 110
        ut += (text(26, y + 6, b, 17, 'middle', INK, True) + linje((50, y), (390, y), GRA, 1, '4 4') + vag(50, 390, y, 30, n, f))
    ut += linje((50, 222), (390, 222), INK, 1.2) + text(220, 240, 'samma sträcka för båda vågorna', 12, 'middle', GRA, True)
    return svg(420, 252, 'Två vågor ritade över lika lång sträcka. Våg A gör två svängningar och våg B gör fyra svängningar.', ut)


TABELL = ('<table class="data"><tr><th>Strålning</th><th>Våglängd</th></tr>'
          '<tr><td>radiovågor</td><td>längre än 30 cm</td></tr>'
          '<tr><td>mikrovågor</td><td>1 mm – 30 cm</td></tr>'
          '<tr><td>infraröd strålning</td><td>700 nm – 1 mm</td></tr>'
          '<tr><td>synligt ljus</td><td>400 nm – 700 nm</td></tr>'
          '<tr><td>ultraviolett strålning</td><td>10 nm – 400 nm</td></tr>'
          '<tr><td>röntgenstrålning</td><td>kortare än 10 nm</td></tr></table>')


def fig_energi_graf():
    def extra(X, Y):
        return (text(X(800), Y(0) + 38, 'våglängd (nm)', 14, 'end') + text(X(300) + 8, Y(4.5) - 10, 'fotonens energi (eV)', 14, 'start'))
    return morkt(graf(420, 300, 300, 800, 0, 4.5, [(lambda l: HC_EV_NM / l, BLA)],
                      [(v, str(v)) for v in (300, 400, 500, 600, 700, 800)],
                      [(v, tal(v)) for v in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0)],
                      xnamn='', ynamn='', marg=(52, 24, 34, 50), extra=extra,
                      etikett='Fotonens energi i elektronvolt som funktion av våglängden från 300 till 800 nanometer. '
                              'Energin är ungefär 4,1 eV vid 300 nm, 2,5 eV vid 500 nm och 1,55 eV vid 800 nm.'))


def fig_choklad():
    ut = (f'<rect x="30" y="70" width="360" height="70" rx="6" fill="#7b4a2c" stroke="{INK}" stroke-width="1.6"/>')
    for i in range(1, 6):
        ut += linje((30 + i * 60, 70), (30 + i * 60, 140), '#5d3820', 1.2)
    xs = (80, 80 + 122, 80 + 244)
    for x in xs:
        ut += f'<ellipse cx="{x}" cy="105" rx="16" ry="12" fill="#c58a5c" stroke="#5d3820" stroke-width="1"/>'
    ut += text(210, 50, 'smälta fläckar', 13, 'middle', INK, True)
    for x in xs:
        ut += linje((x, 56), (x, 90), GRA, 1)
    y = 170
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        ut += (linje((a, y - 8), (a, y + 8), GRA, 1.2) + linje((b, y - 8), (b, y + 8), GRA, 1.2)
               + linje((a + 2, y), (b - 2, y), GRA, 1.4) + text((a + b) / 2, y + 22, '6,1 cm', 13, 'middle', INK, True))
    return svg(420, 210, 'En chokladkaka efter en stund i mikrovågsugnen utan snurrtallrik. Tre smälta fläckar ligger på rad, '
               'och avståndet mellan två grannfläckar är 6,1 cm.', ut)


LED = (('röd', 1.9, ROD), ('gul', 2.1, GUL), ('grön', 2.3, GRON), ('blå', 2.7, BLA))


def fig_lysdioder():
    def extra(X, Y):
        ut = text(X(4.6), Y(0) + 38, 'lysdiod', 14, 'end') + text(X(0) + 8, Y(3.0) - 10, 'fotonens energi (eV)', 14, 'start')
        for i, (namn, e, f) in enumerate(LED):
            xm = X(i + 0.9)
            ut += (f'<rect x="{xm - 22:.1f}" y="{Y(e):.1f}" width="44" height="{Y(0) - Y(e):.1f}" fill="{f}" stroke="{INK}" stroke-width="1"/>'
                   + text(xm, Y(0) + 18, namn, 13, 'middle', GRA, True))
        return ut
    return morkt(graf(420, 290, 0, 4.6, 0, 3.0, [], [], [(v, tal(v)) for v in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0)],
                      xnamn='', ynamn='', marg=(52, 24, 34, 50), extra=extra,
                      etikett='Stapeldiagram över fotonenergin hos fyra lysdioder: röd 1,9 eV, gul 2,1 eV, grön 2,3 eV och blå 2,7 eV.'))


# ------------------------------------------------------------------ uppgifter
F_CHOKLAD = C / (2 * 0.061)
LJUSAR = C * 365.25 * 24 * 3600

UPPG = [
    U('våglängden avläst i en figur', SPEKT,
      '<p>Figuren visar en radiovåg vid ett visst ögonblick. Skalan under vågen är i meter.</p>{FIG}<p>Hur lång är våglängden?</p>',
      Num(2.0, 'm', 0.02),
      [givet('Vågen gör tre hela svängningar på sträckan 6 m. Sökt: våglängden \\(\\lambda\\).'),
       S('Våglängden är längden av en hel svängning', P('En hel svängning är från en topp till nästa topp, eller från en dal till nästa dal.')),
       S('Dela sträckan med antalet svängningar', M('\\lambda=\\dfrac{6\\ \\text{m}}{3}=2{,}0\\ \\text{m}'))],
      'Våglängden är 2,0 m.', 'Hur många hela svängningar ser du? Hur lång sträcka tar de?', 1,
      fig_vaglangd(), raknare=False, formaga=('begrepp',)),
    U('vilken våg som har högst frekvens', SPEKT,
      '<p>Figuren visar två elektromagnetiska vågor i vakuum, ritade över lika lång sträcka.</p>{FIG}'
      '<p>Vilken våg har högst frekvens?</p>',
      Alt([('Våg A', False, 'A har längre våglängd. Med samma fart betyder det lägre frekvens.'),
           ('Våg B', True, 'B har halva våglängden och därför dubbla frekvensen.'),
           ('De har samma frekvens', False, 'Vågorna har olika våglängd men samma fart, så frekvenserna är olika.'),
           ('Det går inte att avgöra utan att veta amplituden', False, 'Frekvensen beror på våglängden och farten, inte på amplituden.')]),
      [S('Jämför våglängderna', P('Våg B gör fyra svängningar där A gör två. B:s våglängd är alltså hälften så lång som A:s.')),
       S(VAG, P('Alla elektromagnetiska vågor har samma fart \\(c\\) i vakuum. Då ger kortare våglängd högre frekvens, '
                'eftersom \\(f=\\dfrac{c}{\\lambda}\\). B har dubbelt så hög frekvens som A.'))],
      'Våg B har högst frekvens.', 'Vilken våg har kortast våglängd? Alla elektromagnetiska vågor har samma fart i vakuum.', 1,
      fig_tva_vagor(), raknare=False, formaga=('begrepp',)),
    U('strålning med våglängden 12 cm', SPEKT,
      '<p>Tabellen visar ungefär vilka våglängder de olika sorternas elektromagnetisk strålning har.</p>' + TABELL
      + '<p>En mikrovågsugn och ett wifi-nätverk använder strålning med våglängden ungefär 12 cm. Vilken sorts strålning är det?</p>',
      Alt([('Radiovågor', False, 'Radiovågor är längre än 30 cm. 12 cm är kortare.'),
           ('Mikrovågor', True, '12 cm ligger mellan 1 mm och 30 cm.'),
           ('Infraröd strålning', False, 'Infraröd strålning har våglängder kortare än 1 mm.'),
           ('Synligt ljus', False, 'Synligt ljus har våglängder runt 500 nm, ungefär en halv miljondel av 12 cm.')]),
      [S('Jämför med tabellens gränser', P('12 cm är kortare än 30 cm men längre än 1 mm = 0,1 cm.')),
       S('Läs av raden', P('Intervallet 1 mm – 30 cm är mikrovågor. Därför kallas ugnen mikrovågsugn.'))],
      'Det är mikrovågor.', 'Vilket intervall i tabellen innehåller 12 cm? Tänk på att 1 mm = 0,1 cm.', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('radiosignalen från Mars', SPEKT,
      '<p>En robotbil på Mars skickar mätdata till jorden med radiovågor. Just nu är avståndet mellan Mars och jorden '
      '\\(2{,}25\\cdot10^{11}\\) m.</p><p>Hur många minuter tar det innan mätdatan når jorden?</p>',
      Num(2.25e11 / C / 60, 'min', 0.13),
      [givet('\\(s=2{,}25\\cdot10^{11}\\) m. Radiovågor går med ljusets fart \\(c=3{,}00\\cdot10^{8}\\) m/s. Sökt: tiden \\(t\\) i minuter.'),
       S('Tid vid konstant fart: \\(t=\\dfrac{s}{v}\\)', M('t=\\dfrac{2{,}25\\cdot10^{11}\\ \\text{m}}{3{,}00\\cdot10^{8}\\ \\text{m/s}}=750\\ \\text{s}')),
       S('Räkna om till minuter', M('\\dfrac{750\\ \\text{s}}{60\\ \\text{s/min}}=12{,}5\\ \\text{min}'),
         P('Därför kan man inte styra robotbilen direkt från jorden. Varje kommando kommer fram först efter mer än tolv minuter.'))],
      'Det tar ungefär 12,5 minuter.', 'Med vilken fart går radiovågor?', 1,
      None, formaga=('procedur',)),
    U('fotonens energi avläst i en graf', FOTON,
      '<p>Grafen visar hur energin hos en foton beror på våglängden.</p>{FIG}'
      '<p>Vilken våglängd har en foton med energin 2,5 eV?</p>',
      Num(HC_EV_NM / 2.5, 'nm', 12),
      [givet('Fotonens energi 2,5 eV. Sökt: våglängden \\(\\lambda\\).'),
       S('Läs av i grafen', P('Gå vågrätt från 2,5 eV till kurvan och sedan lodrätt ned till våglängdsaxeln. Det ger ungefär 500 nm.')),
       S(FOTONENERGI + ' som kontroll', M('\\lambda=\\dfrac{hc}{E}=\\dfrac{6{,}63\\cdot10^{-34}\\cdot3{,}00\\cdot10^{8}}{2{,}5\\cdot1{,}60\\cdot10^{-19}}\\ \\text{m}'),
         M('\\lambda\\approx4{,}97\\cdot10^{-7}\\ \\text{m}\\approx500\\ \\text{nm}'))],
      'Våglängden är ungefär 500 nm.', 'Börja på energiaxeln vid 2,5 eV.', 1,
      fig_energi_graf(), formaga=('procedur', 'begrepp')),
    U('gallret i mikrovågsugnens lucka', SPEKT,
      '<p>Mikrovågsugnens lucka har ett metallgaller med små hål, ungefär 2 mm stora. Mikrovågorna i ugnen har våglängden 12 cm.</p>'
      '<p>Varför kan du se in i ugnen genom hålen, medan mikrovågorna stannar inne?</p>',
      Alt([('Hålen är mycket mindre än mikrovågornas våglängd men mycket större än ljusets', True,
            'Vågor med mycket längre våglängd än hålen kommer inte igenom. Ljuset har våglängden ungefär 0,0005 mm.'),
           ('Mikrovågor är långsammare än ljus och hinner inte ut', False, 'Alla elektromagnetiska vågor har samma fart i luft.'),
           ('Ljus har längre våglängd än mikrovågor', False, 'Det är tvärtom. Ljusets våglängd är ungefär 500 nm.'),
           ('Glaset i luckan stoppar mikrovågorna', False, 'Det är metallgallret som stoppar dem. Glas släpper igenom mikrovågor.')]),
      [S('Jämför hålen med våglängderna', P('Hålen är 2 mm. Mikrovågorna har våglängden 120 mm, alltså 60 gånger mer än hålen. '
                                            'Synligt ljus har våglängden ungefär 0,0005 mm, flera tusen gånger mindre än hålen.')),
       S('Långa vågor kommer inte igenom små hål', P('Ett metallgaller med hål som är mycket mindre än våglängden fungerar för vågen som en '
                                                     'hel metallvägg och reflekterar den. Ljus med mycket kort våglängd går rakt igenom hålen.'))],
      'Hålen är mycket mindre än mikrovågornas våglängd men mycket större än ljusets.',
      'Jämför storleken på hålen med mikrovågornas och ljusets våglängd.', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('chokladförsöket i mikrovågsugnen', SPEKT,
      '<p>Gustav tar ut snurrtallriken ur mikrovågsugnen och värmer en chokladkaka en kort stund. Chokladen smälter bara på vissa '
      'fläckar. Avståndet mellan två grannfläckar är halva våglängden för mikrovågorna.</p>{FIG}'
      '<p>Vilken frekvens har mikrovågorna?</p>',
      Num(F_CHOKLAD / 1e9, 'GHz', 0.03),
      [givet('Avståndet mellan grannfläckar 6,1 cm \\(=\\dfrac{\\lambda}{2}\\). Sökt: frekvensen \\(f\\).'),
       S('Våglängden', M('\\lambda=2\\cdot6{,}1\\ \\text{cm}=12{,}2\\ \\text{cm}=0{,}122\\ \\text{m}')),
       S(VAG + ', lös ut \\(f\\)', M('f=\\dfrac{c}{\\lambda}=\\dfrac{3{,}00\\cdot10^{8}\\ \\text{m/s}}{0{,}122\\ \\text{m}}\\approx2{,}46\\cdot10^{9}\\ \\text{Hz}')),
       S('Jämför med ugnen', P('Det är 2,46 GHz. På typskylten står oftast 2,45 GHz, så försöket stämmer bra.'))],
      'Mikrovågorna har frekvensen ungefär 2,46 GHz.', 'Räkna först ut hela våglängden.', 2,
      fig_choklad(), formaga=('procedur', 'modellering')),
    U('fotoner från Bluetooth och 5G', FOTON,
      '<p>Hörlurar med Bluetooth använder frekvensen 2,4 GHz. Ett 5G-nät använder frekvensen 3,5 GHz.</p>'
      '<p>Hur många gånger större energi har en foton från 5G-nätet än en foton från hörlurarna?</p>',
      Num(3.5 / 2.4, None, 0.015),
      [givet('\\(f_{\\text{5G}}=3{,}5\\) GHz, \\(f_{\\text{BT}}=2{,}4\\) GHz. Sökt: kvoten mellan fotonenergierna.'),
       S('Fotonens energi: \\(E=hf\\)', P('Energin är proportionell mot frekvensen. Plancks konstant tar ut sig i kvoten.'),
         M('\\dfrac{E_{\\text{5G}}}{E_{\\text{BT}}}=\\dfrac{h\\cdot3{,}5\\ \\text{GHz}}{h\\cdot2{,}4\\ \\text{GHz}}=\\dfrac{3{,}5}{2{,}4}\\approx1{,}46')),
       S('Fortfarande små energier', P('Båda fotonerna har energin ungefär \\(10^{-5}\\) eV, långt under de cirka 10 eV som behövs för att '
                                       'jonisera en atom.'))],
      'En 5G-foton har ungefär 1,46 gånger så stor energi.', 'Hur beror fotonens energi på frekvensen?', 2,
      None, formaga=('procedur',)),
    U('våglängden från en grön lysdiod', FOTON,
      '<p>Diagrammet visar energin hos fotonerna från fyra lysdioder.</p>{FIG}<p>Vilken våglängd har ljuset från den gröna lysdioden?</p>',
      Num(HC_EV_NM / 2.3, 'nm', 6),
      [givet('Ur diagrammet: den gröna lysdioden har fotonenergin \\(E=2{,}3\\) eV. Sökt: våglängden \\(\\lambda\\).'),
       S('Räkna om till joule', M('E=2{,}3\\cdot1{,}60\\cdot10^{-19}\\ \\text{J}=3{,}68\\cdot10^{-19}\\ \\text{J}')),
       S(FOTONENERGI + ', lös ut \\(\\lambda\\)', M('\\lambda=\\dfrac{hc}{E}=\\dfrac{6{,}63\\cdot10^{-34}\\cdot3{,}00\\cdot10^{8}}{3{,}68\\cdot10^{-19}}\\ \\text{m}'),
         M('\\lambda\\approx5{,}4\\cdot10^{-7}\\ \\text{m}=540\\ \\text{nm}'))],
      'Ljuset från den gröna lysdioden har våglängden ungefär 540 nm.', 'Läs av energin. Hur hänger fotonens energi ihop med våglängden?', 2,
      fig_lysdioder(), formaga=('procedur',)),
    U('avståndet till närmaste stjärnan i meter', SPEKT,
      '<p>Ett ljusår är den sträcka som ljuset går på ett år. Den närmaste stjärnan efter solen, Proxima Centauri, ligger 4,2 ljusår bort.</p>'
      '<p>Hur långt bort är stjärnan i meter?</p>',
      Num(4.2 * LJUSAR, 'm', 4.2 * LJUSAR * 0.01),
      [givet('4,2 ljusår. Ljusets fart \\(c=3{,}00\\cdot10^{8}\\) m/s. Ett år \\(=365\\cdot24\\cdot3\\,600\\ \\text{s}\\approx3{,}15\\cdot10^{7}\\) s. '
             'Sökt: avståndet \\(s\\).'),
       S('Ett ljusår: \\(s=c\\cdot t\\)', M('s=3{,}00\\cdot10^{8}\\ \\text{m/s}\\cdot3{,}15\\cdot10^{7}\\ \\text{s}'), M('s\\approx9{,}46\\cdot10^{15}\\ \\text{m}')),
       S('Gånger 4,2', M('4{,}2\\cdot9{,}46\\cdot10^{15}\\ \\text{m}\\approx4{,}0\\cdot10^{16}\\ \\text{m}'),
         P('Ljuset vi ser från stjärnan i dag lämnade den för 4,2 år sedan.'))],
      'Stjärnan är ungefär \\(4{,}0\\cdot10^{16}\\) m bort.', 'Räkna först ut hur långt ljuset går på ett år.', 2,
      None, formaga=('procedur', 'modellering')),
]
