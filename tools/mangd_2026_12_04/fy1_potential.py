"""Fy1, Elektrisk potential (potential). Tio uppgifter, sju på nivå 1 och tre på nivå 2 (2026-12-08).

Området hade 52 kort på nivå 1–2, men bara 19 på nivå 1, och de flesta räknade W = qU eller elektronvolt utan figur.
Potentialvandring i kretsar fanns nästan bara på nivå 2. Här finns kretsfigurer med en jordad punkt: potentialen
mitt emellan två lika resistorer, potentialen längs en ledning, punkten med lägst potential, tre resistorer och en
krets där pluspolen är jordad. Dessutom en potentialskala med två punkter, en tabell över potentialer, jordning
(flerval), ingen ström utan potentialskillnad (flerval) och ett diagram där potentialen följs ett varv runt kretsen.
"""
from .figurer import BLA, INK, ROD, linje, svg, text
from .fy1_multimeter import batteri_v, lampa, motstand_h, motstand_v, trad
from .fy2_langdkontraktion import givet
from .hjalp import Alt, M, Num, P, S, U

BANK, KAP, KURS, OMR = 'uppgifter.js', 8, None, 'potential'
VARDESIFFROR = 2
POT = 'Elektrisk potential och spänning'
VAND = 'Potentialvandring i kretsar'
GRA = '#4a5b6a'
NB = ' '

SPANN = 'Spänningen är potentialskillnaden: \\(U=V_A-V_B\\)'
OHM = 'Ohms lag: \\(U=RI\\)'


def tabell(rubriker, rader):
    h = ''.join(f'<th>{r}</th>' for r in rubriker)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


# ------------------------------------------------------------------ symboler
def jord_ned(x, y):
    """Jordsymbol under punkten (x, y)."""
    return (linje((x, y), (x, y + 14), INK, 2) + linje((x - 13, y + 14), (x + 13, y + 14), INK, 2.2)
            + linje((x - 8, y + 19), (x + 8, y + 19), INK, 2.2) + linje((x - 3, y + 24), (x + 3, y + 24), INK, 2.2)
            + text(x + 18, y + 22, '0 V', 13, 'start', GRA, True))


def jord_vanster(x, y):
    """Jordsymbol till vänster om punkten (x, y), via en kort ledning."""
    return (linje((x, y), (x - 50, y), INK, 2) + jord_ned(x - 50, y).replace(
        text(x - 50 + 18, y + 22, '0 V', 13, 'start', GRA, True), text(x - 50, y + 42, '0 V', 13, 'middle', GRA, True)))


def pkt(x, y, namn, dx=0, dy=-12, farg=ROD):
    return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{farg}"/>' + text(x + dx, y + dy, namn, 15, 'middle', farg, True)


# ------------------------------------------------------------------ figurer
def fig_mitt():
    ut = (batteri_v(70, 140, '12 V') + trad([(70, 134), (70, 80), (130, 80)]) + motstand_h(150, 80)
          + trad([(170, 80), (230, 80)]) + motstand_h(250, 80) + trad([(270, 80), (340, 80), (340, 200), (70, 200), (70, 146)])
          + text(150, 106, 'R', 14, fill=INK, bold=True) + text(250, 106, 'R', 14, fill=INK, bold=True)
          + pkt(200, 80, 'P') + jord_ned(70, 200))
    return svg(400, 240, 'Ett batteri på 12 volt med minuspolen jordad. Två lika stora resistorer R sitter i serie. Punkten P '
                         'ligger mellan resistorerna.', ut)


def fig_trad():
    ut = (batteri_v(70, 140, '9,0 V') + trad([(70, 134), (70, 80), (340, 80), (340, 128)]) + lampa(340, 140)
          + trad([(340, 152), (340, 200), (70, 200), (70, 146)])
          + pkt(120, 80, 'A') + pkt(300, 80, 'B') + jord_ned(70, 200))
    return svg(400, 240, 'Ett batteri på 9,0 volt med minuspolen jordad är kopplat till en lampa. Punkten A sitter på '
                         'ledningen nära batteriets pluspol och punkten B på samma ledning nära lampan.', ut)


def fig_lagst():
    ut = (batteri_v(70, 140) + trad([(70, 134), (70, 80), (198, 80)]) + lampa(210, 80)
          + trad([(222, 80), (340, 80), (340, 120)]) + motstand_v(340, 140) + trad([(340, 160), (340, 200), (70, 200), (70, 146)])
          + pkt(120, 80, 'A') + pkt(280, 80, 'B') + pkt(200, 200, 'C', 0, 24))
    return svg(400, 240, 'Ett batteri är kopplat till en lampa och en resistor i serie. Punkten A ligger mellan pluspolen och '
                         'lampan, B mellan lampan och resistorn och C mellan resistorn och minuspolen.', ut)


def fig_skala():
    def y(v):
        return 40 + (6 - v) * 18
    ut = linje((180, y(6) - 12), (180, y(-4) + 8), INK, 2)
    for v in range(-4, 7):
        ut += linje((174, y(v)), (186, y(v)), INK, 1.4) + text(168, y(v) + 5, str(v).replace('-', '−'), 13, 'end', GRA)
    ut += linje((186, y(0)), (290, y(0)), GRA, 1, '4 4')
    ut += text(180, 18, 'potential (V)', 13, 'middle', INK, True)
    ut += pkt(180, y(5), 'A', 18, 5) + pkt(180, y(-3), 'B', 18, 5, BLA)
    return svg(400, 250, 'En lodrät skala för potentialen från −4 till +6 volt. Punkten A ligger vid +5 volt och punkten B '
                         'vid −3 volt.', ut)


def fig_tre():
    ut = (batteri_v(70, 140, '12 V') + trad([(70, 134), (70, 80), (130, 80)]) + motstand_h(150, 80)
          + trad([(170, 80), (230, 80)]) + motstand_h(250, 80) + trad([(270, 80), (340, 80), (340, 120)])
          + motstand_v(340, 140) + trad([(340, 160), (340, 200), (70, 200), (70, 146)])
          + text(150, 106, f'2,0{NB}Ω', 13, fill=INK, bold=True) + text(250, 106, f'4,0{NB}Ω', 13, fill=INK, bold=True)
          + text(356, 145, f'6,0{NB}Ω', 13, 'start', INK, True) + pkt(305, 80, 'P') + jord_ned(70, 200))
    return svg(420, 240, 'Ett batteri på 12 volt med minuspolen jordad. Tre resistorer i serie: 2,0 ohm och 4,0 ohm på den '
                         'övre ledningen och 6,0 ohm på högra sidan. Punkten P ligger mellan 4,0-ohmsresistorn och '
                         '6,0-ohmsresistorn.', ut)


def fig_plusjord():
    ut = (batteri_v(120, 140, '9,0 V') + trad([(120, 134), (120, 80), (180, 80)]) + motstand_h(200, 80)
          + trad([(220, 80), (280, 80)]) + motstand_h(300, 80) + trad([(320, 80), (390, 80), (390, 200), (120, 200), (120, 146)])
          + text(200, 106, 'R', 14, fill=INK, bold=True) + text(300, 106, 'R', 14, fill=INK, bold=True)
          + pkt(250, 80, 'Q') + jord_vanster(120, 80))
    return svg(430, 230, 'Ett batteri på 9,0 volt där pluspolen är jordad. Två lika stora resistorer R sitter i serie. '
                         'Punkten Q ligger mellan resistorerna.', ut)


def fig_trappa():
    def X(s):
        return 70 + s * 34

    def Y(v):
        return 220 - v * 14
    ut = linje((X(0), Y(0)), (X(10.3), Y(0)), INK, 1.8) + linje((X(0), Y(0) + 4), (X(0), Y(13.5)), INK, 1.8)
    for v in (4, 8, 12):
        ut += linje((X(0), Y(v)), (X(10), Y(v)), '#A29EA8', 1, '4 4') + text(X(0) - 7, Y(v) + 5, str(v), 13, 'end', GRA)
    ut += text(X(0) - 7, Y(0) + 5, '0', 13, 'end', GRA)
    pts = [(0, 0), (1.5, 0), (1.5, 12), (4, 12), (5, 8), (7, 8), (8, 0), (10, 0)]
    ut += '<polyline points="' + ' '.join(f'{X(s):.1f},{Y(v):.1f}' for s, v in pts) + f'" fill="none" stroke="{BLA}" stroke-width="2.6"/>'
    for s, namn in ((1.5, 'batteriet'), (4.5, 'R₁'), (7.5, 'R₂')):
        ut += text(X(s), Y(0) + 20, namn, 14, 'middle', INK, True)
    ut += text(X(0) + 8, Y(13.5) - 6, 'potential (V)', 13, 'start', INK, True)
    ut += text(X(10.3), Y(0) + 40, 'vägen ett varv runt kretsen', 13, 'end', INK)
    return svg(440, 275, 'Potentialen ett varv runt en krets. Från minuspolen, 0 volt, stiger potentialen till 12 volt i '
                         'batteriet. Över R1 sjunker den från 12 till 8 volt och över R2 från 8 till 0 volt.', ut)


# ------------------------------------------------------------------ uppgifter
def uppgifter():
    return [
    U('potentialen mellan två lika resistorer', VAND,
      '<p>Två lika stora resistorer är seriekopplade till ett batteri på 12 V. Batteriets minuspol är jordad.</p>{FIG}'
      '<p>Vilken potential har punkten P?</p>',
      Num(6.0, 'V', 0.06),
      [givet('Minuspolen har potentialen 0 V och pluspolen 12 V. Resistorerna är lika stora. Sökt: potentialen i P.'),
       S('Lika stora resistorer får lika stor spänning', P('Samma ström går genom båda, så enligt \\(U=RI\\) blir '
         'spänningen lika stor över dem.'), M('U_R=\\dfrac{12\\ \\text{V}}{2}=6{,}0\\ \\text{V}')),
       S('Gå från pluspolen till P', P('Potentialen sjunker med 6,0 V i den första resistorn.'),
         M('V_P=12\\ \\text{V}-6{,}0\\ \\text{V}=6{,}0\\ \\text{V}'))],
      'Punkten P har potentialen 6,0 V.', 'Hur delar sig batteriets 12 V mellan två lika stora resistorer?', 1,
      fig_mitt(), raknare=False, formaga=('procedur',)),
    U('potentialen längs en ledning', VAND,
      '<p>En lampa är kopplad till ett batteri på 9,0 V. Batteriets minuspol är jordad. Bortse från ledningarnas '
      'resistans.</p>{FIG}<p>Vilken potential har punkten B?</p>',
      Num(9.0, 'V', 0.09),
      [S('Potentialen i A', P('A sitter på ledningen direkt från pluspolen. Minuspolen har 0 V, så A har potentialen '
         '9,0 V.')),
       S('Ingen spänning över en ledning utan resistans', P('Enligt \\(U=RI\\) blir spänningen 0 V när \\(R=0\\). '
         'Potentialen ändras inte längs ledningen från A till B.'), M('V_B=V_A=9{,}0\\ \\text{V}'))],
      'Punkten B har potentialen 9,0 V.', 'Finns det någon komponent mellan A och B?', 1,
      fig_trad(), raknare=False, formaga=('begrepp',)),
    U('punkten med lägst potential', VAND,
      '<p>En lampa och en resistor är seriekopplade till ett batteri.</p>{FIG}<p>I vilken av punkterna är potentialen lägst?</p>',
      Alt([('Punkten C', True, 'C är kopplad direkt till minuspolen, som har lägst potential i kretsen.'),
           ('Punkten A', False, 'A är kopplad direkt till pluspolen och har högst potential.'),
           ('Punkten B', False, 'Potentialen sjunker i lampan, men den sjunker ännu mer i resistorn efter B.'),
           ('Potentialen är lika i alla tre punkterna', False, 'Potentialen sjunker i varje komponent som strömmen går igenom.')]),
      [S('Potentialen sjunker i varje komponent', P('Utanför batteriet går strömmen från pluspolen till minuspolen. '
         'Potentialen sjunker i lampan och i resistorn.')),
       S('Jämför punkterna', P('A har samma potential som pluspolen. Mellan A och B sjunker potentialen i lampan, och '
         'mellan B och C sjunker den i resistorn. C har samma potential som minuspolen.'),
         M('V_A>V_B>V_C'))],
      'Potentialen är lägst i punkten C.', 'Vilken av batteriets poler har lägst potential?', 1,
      fig_lagst(), raknare=False, formaga=('begrepp',)),
    U('spänningen mellan två potentialer', POT,
      '<p>Skalan visar potentialen i två punkter, A och B.</p>{FIG}<p>Hur stor är spänningen mellan A och B?</p>',
      Num(8.0, 'V', 0.08),
      [givet('\\(V_A=+5\\) V och \\(V_B=-3\\) V. Sökt: spänningen \\(U\\) mellan punkterna.'),
       S(SPANN, M('U=5\\ \\text{V}-(-3\\ \\text{V})=8\\ \\text{V}'),
         P('På skalan är det 8 steg från −3 till +5.'))],
      'Spänningen mellan A och B är 8,0 V.', 'Räkna stegen på skalan från B upp till A.', 1,
      fig_skala(), raknare=False, formaga=('procedur', 'begrepp')),
    U('vad jordning betyder', POT,
      '<p>På en kopplingsritning är en punkt i kretsen jordad.</p><p>Vad betyder det?</p>',
      Alt([('Punkten har valts som nollnivå, så att dess potential är 0 V', True,
            'Potentialerna i resten av kretsen räknas från den punkten.'),
           ('Det går ingen ström i den delen av kretsen', False, 'Strömmen påverkas inte av vilken punkt man väljer som 0 V.'),
           ('Spänningen över batteriet blir 0 V', False, 'Batteriets spänning är densamma oavsett vilken punkt som är jordad.'),
           ('Punkten har högst potential i kretsen', False, 'Den jordade punkten har 0 V. Andra punkter kan ha både högre och '
            'lägre potential.')]),
      [S('Potentialen behöver en nollnivå', P('Potential mäts alltid i förhållande till en punkt som man väljer. Den '
         'jordade punkten är nollnivån.')),
       S('Spänningar ändras inte', P('Om man väljer en annan punkt som nollnivå ändras potentialerna, men inte '
         'skillnaderna mellan dem. Spänningar och strömmar blir desamma.'))],
      'Den jordade punkten har valts som nollnivå och har potentialen 0 V.', 'Varifrån räknas potentialen?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('ingen potentialskillnad, ingen ström', POT,
      '<p>En resistor sitter mellan punkterna A och B. Båda punkterna har potentialen 3,0 V.</p>'
      '<p>Går det någon ström genom resistorn?</p>',
      Alt([('Nej, spänningen över resistorn är 0 V', True, 'Utan potentialskillnad finns inget som driver strömmen.'),
           ('Ja, eftersom båda punkterna har positiv potential', False,
            'Det är skillnaden i potential som driver strömmen, inte själva potentialen.'),
           ('Ja, spänningen över resistorn är 6,0 V', False, 'Spänningen är skillnaden mellan potentialerna, 3,0 V − 3,0 V = 0 V.'),
           ('Det beror på hur stor resistansen är', False, 'Med spänningen 0 V blir strömmen 0 A oavsett resistans.')]),
      [S(SPANN, M('U=3{,}0\\ \\text{V}-3{,}0\\ \\text{V}=0\\ \\text{V}')),
       S('Ohms lag: \\(I=\\dfrac{U}{R}\\)', P('När spänningen är 0 V blir strömmen 0 A, hur stor resistansen än är.'))],
      'Nej, ingen ström går genom resistorn, eftersom spänningen över den är 0 V.', 'Vad är spänningen mellan A och B?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('tabell över potentialer i en krets', VAND,
      '<p>Tre resistorer är seriekopplade till ett batteri. Punkterna A, B, C och D ligger i tur och ordning längs kretsen, '
      'med en resistor mellan varje par av punkter. Tabellen visar potentialen i punkterna.</p>'
      + tabell(['Punkt', 'Potential (V)'], [['A', '12'], ['B', '9,0'], ['C', '4,0'], ['D', '0']])
      + '<p>Över vilken resistor är spänningen störst?</p>',
      Alt([('Resistorn mellan B och C', True, 'Spänningen är 9,0 V − 4,0 V = 5,0 V, störst av de tre.'),
           ('Resistorn mellan A och B', False, 'Spänningen är 12 V − 9,0 V = 3,0 V.'),
           ('Resistorn mellan C och D', False, 'Spänningen är 4,0 V − 0 V = 4,0 V.'),
           ('Spänningen är lika stor över alla tre', False, 'Potentialen sjunker olika mycket i de tre resistorerna.')]),
      [S(SPANN, P('Räkna ut hur mycket potentialen sjunker i varje resistor.'),
         M('U_{AB}=12-9{,}0=3{,}0\\ \\text{V}'), M('U_{BC}=9{,}0-4{,}0=5{,}0\\ \\text{V}'), M('U_{CD}=4{,}0-0=4{,}0\\ \\text{V}')),
       S('Jämför', P('Störst spänning, 5,0 V, ligger över resistorn mellan B och C. Eftersom strömmen är densamma i en '
         'seriekoppling är det också den resistorn som har störst resistans.'))],
      'Spänningen är störst över resistorn mellan B och C, 5,0 V.', 'Hur mycket sjunker potentialen mellan varje par av punkter?', 1,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('potentialen efter två av tre resistorer', VAND,
      '<p>Tre resistorer är seriekopplade till ett batteri på 12 V. Batteriets minuspol är jordad.</p>{FIG}'
      '<p>Vilken potential har punkten P?</p>',
      Num(6.0, 'V', 0.06),
      [givet('\\(U=12\\) V, resistorerna 2,0 Ω, 4,0 Ω och 6,0 Ω i serie, minuspolen har 0 V. Sökt: potentialen i P.'),
       S(OHM, P('Total resistans och ström i kretsen:'), M('R=2{,}0+4{,}0+6{,}0=12\\ \\Omega'),
         M('I=\\dfrac{12\\ \\text{V}}{12\\ \\Omega}=1{,}0\\ \\text{A}')),
       S('Spänningen över 6,0-ohmsresistorn', P('Mellan P och minuspolen sitter bara resistorn på 6,0 Ω.'),
         M('U_6=6{,}0\\ \\Omega\\cdot1{,}0\\ \\text{A}=6{,}0\\ \\text{V}'),
         M('V_P=0\\ \\text{V}+6{,}0\\ \\text{V}=6{,}0\\ \\text{V}')),
       S('Kontroll från pluspolen', M('V_P=12\\ \\text{V}-2{,}0\\ \\text{V}-4{,}0\\ \\text{V}=6{,}0\\ \\text{V}'))],
      'Punkten P har potentialen 6,0 V.', 'Hur stor ström går i kretsen?', 2,
      fig_tre(), raknare=False, formaga=('procedur',)),
    U('när pluspolen är jordad', VAND,
      '<p>Två lika stora resistorer är seriekopplade till ett batteri på 9,0 V. Den här gången är batteriets pluspol '
      'jordad.</p>{FIG}<p>Vilken potential har punkten Q?</p>',
      Num(-4.5, 'V', 0.045),
      [givet('Pluspolen har potentialen 0 V, så minuspolen har \\(-9{,}0\\) V. Resistorerna är lika stora. Sökt: potentialen i Q.'),
       S('Lika stora resistorer får lika stor spänning', M('U_R=\\dfrac{9{,}0\\ \\text{V}}{2}=4{,}5\\ \\text{V}')),
       S('Gå från pluspolen till Q', P('Potentialen sjunker med 4,5 V i den första resistorn.'),
         M('V_Q=0\\ \\text{V}-4{,}5\\ \\text{V}=-4{,}5\\ \\text{V}'))],
      'Punkten Q har potentialen −4,5 V.', f'Vilken potential har minuspolen när pluspolen har 0{NB}V?', 2,
      fig_plusjord(), raknare=False, formaga=('procedur', 'begrepp')),
    U('resistansen ur ett potentialdiagram', VAND,
      f'<p>Diagrammet visar potentialen när man går ett varv runt en krets: från batteriets minuspol, genom batteriet, '
      f'genom resistorerna R₁ och R₂ och tillbaka till minuspolen. R₁ är 20{NB}Ω.</p>{{FIG}}'
      '<p>Hur stor är resistansen R₂?</p>',
      Num(40, 'Ω', 0.4),
      [givet('Ur diagrammet: spänningen över R₁ är \\(12-8=4\\) V och över R₂ är \\(8-0=8\\) V. \\(R_1=20\\ \\Omega\\). '
             'Sökt: \\(R_2\\).'),
       S(OHM, P('Strömmen genom R₁:'), M('I=\\dfrac{U_1}{R_1}=\\dfrac{4\\ \\text{V}}{20\\ \\Omega}=0{,}20\\ \\text{A}')),
       S('Samma ström går genom R₂', M('R_2=\\dfrac{U_2}{I}=\\dfrac{8\\ \\text{V}}{0{,}20\\ \\text{A}}=40\\ \\Omega'))],
      'Resistansen R₂ är 40 Ω.', 'Hur stor är spänningen över R₁, och vilken ström ger det?', 2,
      fig_trappa(), formaga=('procedur', 'modellering')),
    ]


UPPG = uppgifter()
