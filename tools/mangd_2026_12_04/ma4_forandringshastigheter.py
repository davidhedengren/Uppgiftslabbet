"""Ma4, Samband mellan förändringshastigheter. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod nästan bara av ballonger, cirklar, kuber och cylindrar på nivå 3. Här: vattennivån i en pool, temperaturen
utanför ett stigande flygplan, Celsius och Fahrenheit, en vas där dV/dh läses ur en graf, skuggans spets vid en gatlykta,
trycket i en cykelpump, en pizzadeg där diametern är given och effekten i ett motstånd.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, svg, text
from .hjalp import M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'forandringshastigheter'
F = 'Samband mellan förändringshastigheter'

# ------------------------------------------------------------------ kontroller
nara(0.8 / (10 * 4), 0.02)
nara(-0.0065 * 8, -0.052)
nara(1.8 * 4, 7.2)
nara((10 ** 2 / 2) * 0.4, 20)
nara((1 + 0.6) * 1.4, 2.24)
nara(-1200 / 4 ** 2 * (-0.5), 37.5)
nara(math.pi * 30 / 2 * 2, 30 * math.pi)
nara(2 * 10 / 20 * 0.5, 0.5)


# ------------------------------------------------------------------ figurer
def fig_pool():
    # Snett ovanifrån: framsida 10 m bred, djup 4 m inåt.
    x0, y0, b, d, dx, dy, h = 60, 150, 260, 1.0, 70, -45, 70
    f = [(x0, y0), (x0 + b, y0), (x0 + b + dx, y0 + dy), (x0 + dx, y0 + dy)]
    vy = 38
    yta = [(p[0], p[1] - vy) for p in f]
    inre = (f'<polygon points="{" ".join(f"{p[0]},{p[1]}" for p in f)}" fill="#dbe9f7" stroke="{INK}" stroke-width="1.5"/>'
            + f'<polygon points="{" ".join(f"{p[0]},{p[1]:.0f}" for p in yta)}" fill="#a9cdf0" fill-opacity="0.75" stroke="{BLA}" stroke-width="2"/>'
            + linje((x0, y0), (x0, y0 - h)) + linje((x0 + b, y0), (x0 + b, y0 - h)) + linje((x0 + b + dx, y0 + dy), (x0 + b + dx, y0 + dy - h))
            + linje((x0, y0 - h), (x0 + b, y0 - h), INK, 1.5, '5 4') + linje((x0 + b, y0 - h), (x0 + b + dx, y0 + dy - h), INK, 1.5, '5 4')
            + linje((x0, y0 - h), (x0 + dx, y0 + dy - h), INK, 1.5, '5 4') + linje((x0 + dx, y0 + dy - h), (x0 + b + dx, y0 + dy - h), INK, 1.5, '5 4')
            + text(x0 + b / 2, y0 + 24, '10 m', 15) + text(x0 + b + dx / 2 + 16, y0 + dy / 2 + 14, '4 m', 15, 'start')
            + linje((x0 - 22, y0), (x0 - 22, y0 - vy), ROD, 2) + text(x0 - 28, y0 - vy / 2 + 5, 'h', 17, 'end', ROD, True))
    del d
    return svg(420, 200, 'En pool med rektangulär botten, 10 meter lång och 4 meter bred. Vattendjupet h är markerat.', inre)


def fig_flyg():
    inre = (linje((40, 190), (390, 190), '#5b7a3a', 3)
            + linje((80, 175), (300, 60), BLA, 2, '6 5')
            + f'<g transform="translate(300 60) rotate(-28)"><path d="M-34 0 L20 -4 L30 0 L20 4 Z" fill="{INK}"/>'
            + f'<path d="M-6 0 L-18 -18 L-10 -18 L6 0 Z M-6 0 L-18 18 L-10 18 L6 0 Z M-30 0 L-38 -10 L-33 -10 L-26 0 Z" fill="{INK}"/></g>'
            + linje((340, 60), (340, 190), INK, 1.4) + linje((332, 60), (348, 60), INK, 1.4) + text(348, 128, 'h', 17, 'start', INK, True)
            + text(332, 150, 'ökar 8 m/s', 14, 'end', BLA, True)
            + text(210, 36, 'T = 15 − 0,0065h', 16, fill=ROD, bold=True))
    return svg(420, 210, 'Ett flygplan stiger så att höjden ökar med 8 meter per sekund. Temperaturen utanför är T = 15 − 0,0065h grader Celsius, '
               'där h är höjden i meter.', inre)


def fig_fahrenheit():
    return graf(400, 220, 0, 110, 0, 240, [(lambda c: 1.8 * c + 32, ROD)],
                [(20, '20'), (40, '40'), (60, '60'), (80, '80'), (100, '100')], [(50, '50'), (100, '100'), (150, '150'), (200, '200')],
                xnamn='C (°C)', ynamn='F (°F)', marg=(48, 26, 22, 34),
                etikett='Grafen till F = 1,8C + 32, som omvandlar grader Celsius till grader Fahrenheit.')


def fig_vas():
    V = lambda h: h ** 3 / 6  # noqa: E731
    tang = lambda h: V(10) + 50 * (h - 10) if 6.5 <= h <= 13.5 else None  # noqa: E731

    def extra(X, Y):
        return (f'<circle cx="{X(10):.1f}" cy="{Y(V(10)):.1f}" r="5" fill="{ROD}"/>'
                + linje((X(10), Y(V(10))), (X(10), Y(0)), INK, 1.2, '4 4')
                + text(X(12.6), Y(250), 'lutning 50', 14, 'start', ROD, True))
    return graf(420, 230, 0, 15, 0, 560, [(V, BLA), (tang, ROD)],
                [(5, '5'), (10, '10'), (15, '15')], [(100, '100'), (200, '200'), (300, '300'), (400, '400'), (500, '500')],
                xnamn='h (cm)', ynamn='V (cm³)', marg=(52, 22, 22, 34),
                etikett='Grafen visar vattnets volym V i en vas som funktion av vattennivån h. Tangenten i h = 10 cm har lutningen 50.',
                extra=extra)


def fig_skugga():
    mark = 190
    lx, lh = 60, 150
    px, ph = 200, 60
    sx = px + (px - lx) * ph / (lh - ph)
    inre = (linje((30, mark), (400, mark), '#5b7a3a', 3) + linje((lx, mark), (lx, mark - lh), INK, 4)
            + f'<circle cx="{lx + 8}" cy="{mark - lh}" r="8" fill="#f2c94c" stroke="{INK}"/>'
            + linje((lx + 8, mark - lh), (sx, mark), '#e0b000', 1.6, '6 4')
            + f'<circle cx="{px}" cy="{mark - ph + 7}" r="7" fill="{INK}"/>' + linje((px, mark - ph + 14), (px, mark - 18), INK, 4)
            + linje((px, mark - 18), (px - 7, mark), INK, 3) + linje((px, mark - 18), (px + 7, mark), INK, 3)
            + linje((px, mark), (sx, mark), '#555', 7)
            + linje((lx, mark + 18), (px, mark + 18), BLA, 1.6) + text((lx + px) / 2, mark + 14 + 22, 'x', 17, fill=BLA, bold=True)
            + linje((px, mark + 18), (sx, mark + 18), ROD, 1.6) + text((px + sx) / 2, mark + 14 + 22, 's', 17, fill=ROD, bold=True)
            + text(px + 30, mark - ph - 8, '1,4 m/s →', 14, 'start', INK))
    return svg(420, 240, 'En person går bort från en gatlykta. Avståndet från stolpen till personen är x och skuggans längd är s.', inre)


def fig_pump():
    def extra(X, Y):
        return (f'<circle cx="{X(4):.1f}" cy="{Y(300):.1f}" r="5" fill="{ROD}"/>'
                + text(X(4) + 10, Y(300) - 8, 'V = 4 L', 14, 'start', ROD, True))
    return graf(420, 220, 0, 13, 0, 700, [(lambda v: 1200 / v if v >= 1.75 else None, BLA)],
                [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10'), (12, '12')], [(200, '200'), (400, '400'), (600, '600')],
                xnamn='V (L)', ynamn='p (kPa)', marg=(52, 22, 22, 34),
                etikett='Grafen till p = 1200/V, trycket i kilopascal som funktion av volymen i liter. Punkten V = 4 liter är markerad.',
                extra=extra)


def fig_pizza():
    c, r = (210, 110), 80
    inre = (f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="#f3e2b8" stroke="#b58a3c" stroke-width="3"/>'
            + f'<circle cx="{c[0]}" cy="{c[1]}" r="{r + 16}" fill="none" stroke="#b58a3c" stroke-width="1.4" stroke-dasharray="5 5"/>'
            + linje((c[0] - r, c[1]), (c[0] + r, c[1]), ROD, 2) + text(c[0], c[1] - 10, 'd = 30 cm', 16, fill=ROD, bold=True)
            + f'<circle cx="{c[0] - r}" cy="{c[1]}" r="3" fill="{ROD}"/><circle cx="{c[0] + r}" cy="{c[1]}" r="3" fill="{ROD}"/>')
    return svg(420, 220, 'En rund pizzadeg med diametern 30 centimeter. En streckad cirkel visar att degen blir större.', inre)


def fig_krets():
    inre = (f'<rect x="90" y="40" width="240" height="130" fill="none" stroke="{INK}" stroke-width="2.5" rx="4"/>'
            + f'<circle cx="90" cy="105" r="22" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + text(90, 111, 'U', 17, bold=True)
            + f'<rect x="180" y="27" width="70" height="26" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            + text(215, 22, 'R = 20 Ω', 15, bold=True)
            )
    return svg(420, 195, 'En krets med en spänningskälla U och ett motstånd på 20 ohm.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('hur snabbt vattnet stiger i en pool', F,
      '<p>En pool har rektangulär botten som är 10 m lång och 4 m bred och raka väggar. Vatten fylls på med 0,8 m³/min.</p>{FIG}'
      '<p>Bestäm hur snabbt vattennivån \\(h\\) stiger.</p>',
      Num(0.02, 'm/min'),
      [S('Volymen som funktion av nivån: \\(V=10\\cdot4\\cdot h=40h\\)', M('\\frac{dV}{dh}=40\\ \\text{m}^2')),
       S('Kedjeregeln: \\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}\\cdot\\dfrac{dh}{dt}\\)', M('0{,}8=40\\cdot\\frac{dh}{dt}')),
       S('Lös ut \\(\\dfrac{dh}{dt}\\)', M('\\frac{dh}{dt}=\\frac{0{,}8}{40}=0{,}02\\ \\text{m/min}'),
         P('Det är 2 cm per minut.'))],
      'Vattennivån stiger med 0,02 m/min, det vill säga 2 cm/min.',
      'Skriv volymen som bottenarea gånger höjd. Hur hänger \\(dV/dt\\) ihop med \\(dh/dt\\)?', 1,
      fig_pool(), formaga=('procedur',), kg='Svara i m/min eller cm/min.'),
    U('temperaturen utanför ett flygplan', F,
      '<p>Upp till 11 km höjd kan temperaturen beskrivas med \\(T=15-0{,}0065h\\), där \\(T\\) är i °C och \\(h\\) är '
      'höjden i meter. Ett flygplan stiger så att höjden ökar med 8 m/s.</p>{FIG}<p>Bestäm hur snabbt temperaturen utanför flygplanet ändras.</p>',
      Num(-0.052, '°C/s'),
      [S('Temperaturen sjunker 0,0065 °C för varje meter uppåt', M('\\frac{dT}{dh}=-0{,}0065\\ \\text{°C/m}')),
       S('Kedjeregeln: \\(\\dfrac{dT}{dt}=\\dfrac{dT}{dh}\\cdot\\dfrac{dh}{dt}\\)', M('\\frac{dT}{dt}=-0{,}0065\\cdot8=-0{,}052\\ \\text{°C/s}'),
         P('Minustecknet betyder att det blir kallare, ungefär 3 °C per minut.'))],
      '\\(\\dfrac{dT}{dt}=-0{,}052\\) °C/s, det vill säga temperaturen sjunker med 0,052 °C per sekund.',
      'Hur mycket ändras temperaturen per meter? Hur många meter stiger planet per sekund?', 1,
      fig_flyg(), formaga=('procedur', 'begrepp'), kg='Svara i °C/s. Ange tecken: negativt om temperaturen sjunker.'),
    U('ugnens uppvärmning i Fahrenheit', F,
      '<p>Temperaturen i en ugn stiger med 4 °C per minut. Ugnens display kan också visa temperaturen i grader Fahrenheit, '
      'och sambandet är \\(F=1{,}8C+32\\).</p>{FIG}<p>Bestäm hur snabbt temperaturen stiger i °F per minut.</p>',
      Num(7.2, '°F/min'),
      [S('Derivatan av \\(F=1{,}8C+32\\) med avseende på \\(C\\)', M('\\frac{dF}{dC}=1{,}8'),
         P('Konstanten 32 flyttar bara grafen uppåt och påverkar inte lutningen.')),
       S('Kedjeregeln: \\(\\dfrac{dF}{dt}=\\dfrac{dF}{dC}\\cdot\\dfrac{dC}{dt}\\)', M('\\frac{dF}{dt}=1{,}8\\cdot4=7{,}2\\ \\text{°F/min}'))],
      'Temperaturen stiger med 7,2 °F per minut.',
      'Lutningen i grafen säger hur många °F en ändring på 1 °C motsvarar.', 1,
      fig_fahrenheit(), raknare=False, formaga=('procedur', 'begrepp'), kg='Svara i °F/min.'),
    U('volymökning i en vas ur en graf', F,
      '<p>Grafen visar hur volymen \\(V\\) cm³ av vattnet i en vas beror på vattennivån \\(h\\) cm. Den röda linjen är '
      'tangenten då \\(h=10\\) och har lutningen 50 cm³/cm.</p>{FIG}'
      '<p>Just när nivån är 10 cm stiger den med 0,4 cm/s. Bestäm hur snabbt vatten hälls i vasen då, det vill säga \\(\\dfrac{dV}{dt}\\).</p>',
      Num(20, 'cm³/s'),
      [S('Tangentens lutning är \\(\\dfrac{dV}{dh}\\) vid \\(h=10\\)', M('\\frac{dV}{dh}=50\\ \\text{cm}^3/\\text{cm}')),
       S('Kedjeregeln: \\(\\dfrac{dV}{dt}=\\dfrac{dV}{dh}\\cdot\\dfrac{dh}{dt}\\)', M('\\frac{dV}{dt}=50\\cdot0{,}4=20\\ \\text{cm}^3/\\text{s}'),
         P('Lutningen 50 betyder att en centimeter till av nivån rymmer ungefär 50 cm³ just där.'))],
      'Vatten hälls i med 20 cm³/s.',
      'Vad betyder tangentens lutning i den här grafen? Kombinera den med hur snabbt nivån stiger.', 1,
      fig_vas(), raknare=False, formaga=('begrepp', 'procedur'), kg='Svara i cm³/s.'),
    U('skuggans spets vid en gatlykta', F,
      '<p>En person går rakt bort från en gatlykta med farten 1,4 m/s. Med likformiga trianglar får man att skuggans längd är '
      '\\(s=0{,}6x\\), där \\(x\\) är personens avstånd till stolpen.</p>{FIG}'
      '<p>Bestäm hur snabbt skuggans spets rör sig bort från stolpen.</p>',
      Num(2.24, 'm/s'),
      [S('Spetsens avstånd till stolpen är \\(x+s\\)', M('y=x+s=x+0{,}6x=1{,}6x')),
       S('Kedjeregeln: \\(\\dfrac{dy}{dt}=\\dfrac{dy}{dx}\\cdot\\dfrac{dx}{dt}\\)', M('\\frac{dy}{dt}=1{,}6\\cdot1{,}4=2{,}24\\ \\text{m/s}'),
         P('Skuggan själv växer med \\(0{,}6\\cdot1{,}4=0{,}84\\) m/s, och den följer dessutom med personen.'))],
      'Skuggans spets rör sig med 2,24 m/s.',
      'Spetsen ligger längre bort än personen. Uttryck spetsens avstånd till stolpen med \\(x\\).', 2,
      fig_skugga(), raknare=False, formaga=('procedur', 'problemlösning'), kg='Svara i m/s.'),
    U('trycket i en cykelpump', F,
      '<p>I en cykelpump trycks luften ihop så långsamt att temperaturen inte ändras. Då gäller \\(p=\\dfrac{1200}{V}\\), där '
      '\\(p\\) är trycket i kPa och \\(V\\) är volymen i liter.</p>{FIG}'
      '<p>Volymen minskar med 0,5 liter per sekund. Bestäm hur snabbt trycket ökar när \\(V=4\\) liter.</p>',
      Num(37.5, 'kPa/s'),
      [S('Derivera \\(p=1200V^{-1}\\) med avseende på \\(V\\)', M('\\frac{dp}{dV}=-\\frac{1200}{V^2}=-\\frac{1200}{4^2}=-75\\ \\text{kPa/L}')),
       S('Volymen minskar, så \\(\\dfrac{dV}{dt}\\) är negativ', M('\\frac{dV}{dt}=-0{,}5\\ \\text{L/s}')),
       S('Kedjeregeln: \\(\\dfrac{dp}{dt}=\\dfrac{dp}{dV}\\cdot\\dfrac{dV}{dt}\\)', M('\\frac{dp}{dt}=(-75)\\cdot(-0{,}5)=37{,}5\\ \\text{kPa/s}'),
         P('Två negativa faktorer ger en positiv ökning av trycket, som väntat när luften trycks ihop.'))],
      'Trycket ökar med 37,5 kPa/s.',
      'Skriv \\(p=1200V^{-1}\\) och derivera. Vilket tecken har \\(dV/dt\\)?', 2,
      fig_pump(), formaga=('procedur',), kg='Svara i kPa/s.'),
    U('pizzadeg där diametern växer', F,
      '<p>En rund pizzadeg kavlas ut så att diametern ökar med 2 cm per minut.</p>{FIG}'
      '<p>Bestäm hur snabbt degens area ökar när diametern är 30 cm.</p>',
      Num(30 * math.pi, 'cm²/min', 0.05),
      [S('Arean uttryckt med diametern: \\(A=\\pi r^2=\\pi\\left(\\dfrac d2\\right)^2=\\dfrac{\\pi d^2}{4}\\)',
         M('\\frac{dA}{dd}=\\frac{2\\pi d}{4}=\\frac{\\pi d}{2}')),
       S('Kedjeregeln: \\(\\dfrac{dA}{dt}=\\dfrac{dA}{dd}\\cdot\\dfrac{dd}{dt}\\)', M('\\frac{dA}{dt}=\\frac{\\pi\\cdot30}{2}\\cdot2=30\\pi')),
       S('Värdet med räknare', M('30\\pi\\approx94{,}2\\ \\text{cm}^2/\\text{min}'),
         P('Samma svar fås med radien: \\(r=15\\) cm ökar med 1 cm/min, och \\(2\\pi r\\cdot1=30\\pi\\).'))],
      '\\(30\\pi\\approx94{,}2\\) cm²/min',
      'Skriv arean med diametern \\(d\\) i stället för radien, eller räkna om allt till radien först.', 2,
      fig_pizza(), formaga=('procedur',), kg='Svara i cm²/min. Avrunda till en decimal.'),
    U('effekten när spänningen ökar', F,
      '<p>Effekten i ett motstånd på 20 Ω är \\(P=\\dfrac{U^2}{20}\\), där \\(P\\) är i watt och \\(U\\) är spänningen i volt. '
      'Spänningen höjs med 0,5 V per sekund.</p>{FIG}<p>Bestäm hur snabbt effekten ökar när spänningen är 10 V.</p>',
      Num(0.5, 'W/s'),
      [S('Derivera \\(P=\\dfrac{U^2}{20}\\) med avseende på \\(U\\)', M('\\frac{dP}{dU}=\\frac{2U}{20}=\\frac{U}{10}=\\frac{10}{10}=1\\ \\text{W/V}')),
       S('Kedjeregeln: \\(\\dfrac{dP}{dt}=\\dfrac{dP}{dU}\\cdot\\dfrac{dU}{dt}\\)', M('\\frac{dP}{dt}=1\\cdot0{,}5=0{,}5\\ \\text{W/s}'),
         P('Vid högre spänning ökar effekten snabbare, eftersom \\(dP/dU\\) växer med \\(U\\).'))],
      'Effekten ökar med 0,5 W/s.',
      'Hur mycket ändras effekten per volt just vid 10 V? Multiplicera med hur snabbt spänningen ändras.', 2,
      fig_krets(), raknare=False, formaga=('procedur',), kg='Svara i W/s.'),
]
