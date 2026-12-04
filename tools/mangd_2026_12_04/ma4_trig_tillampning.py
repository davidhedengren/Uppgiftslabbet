"""Ma4, Tillämpningar och problemlösning – trigonometri och formler. Tio uppgifter på träningsnivå 1–2 (2026-12-04).

Variation: dubbla vinkeln utan sammanhang, rullstolsramp, gavelröste med två möjliga takvinklar, rektangel i en
halvcirkel, två växelspänningar som är lika stora, den andra kastvinkeln, vindkraftverk, tidvatten under ett dygn,
ändpunkter i intervallet och ett flerval om sin x = k på en halv period.
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, mitt_etikett, punkt, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Grad, M, Mangd, Num, P, S, U, asind, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'trig_problemlosning_1'
TF = 'Tillämpningar med trigonometriska formler'
PA = 'Parameterproblem med antal trigonometriska lösningar'

# ------------------------------------------------------------------ kontroller
nara(1 - 2 * 0.3 ** 2, 0.82)
nara(math.sqrt(1 - 0.28 ** 2), 0.96)
nara(2.5 * 0.96, 2.4)
nara(12.5 * sind(asind(0.8)), 10)
V1, V2 = asind(0.8), 180 - asind(0.8)
assert round(V1, 1) == 53.1 and round(V2, 1) == 126.9
nara(32 * sind(15) * cosd(15), 8)
nara(32 * sind(75) * cosd(75), 8)
T1 = math.degrees(math.atan(2))
assert round(T1, 1) == 63.4 and round(T1 + 180, 1) == 243.4
nara(sind(T1), 2 * cosd(T1))
nara(sind(2 * 20), sind(2 * 70))
assert sum(1 for i in range(36000) if (12 + 8 * sind(i / 100 + 0.003) - 16) * (12 + 8 * sind((i + 1) / 100 + 0.003) - 16) < 0) == 2
TID = [i / 1000 for i in range(24000)]
assert sum(1 for t in TID if (4 + 1.5 * sind(30 * t) - 5) * (4 + 1.5 * sind(30 * (t + 0.001)) - 5) <= 0) == 4


# ------------------------------------------------------------------ figurer
def fig_ramp():
    k = 130
    a0 = (50, 150)
    b = (a0[0] + 2.4 * k, a0[1])
    c = (b[0], a0[1] - 0.7 * k)
    v = math.degrees(math.atan2(0.7, 2.4))
    inre = (f'<polygon points="{a0[0]},{a0[1]} {b[0]:.1f},{b[1]} {c[0]:.1f},{c[1]:.1f}" fill="#eef4fc"/>'
            + linje(a0, c, BLA, 4) + linje(a0, b, INK, 2) + linje(b, c, INK, 1.6, '5 4') + ratvinkel(b, 180, 90)
            + vinkelbage(a0, 46, 0, v, 'v', 62) + mitt_etikett(a0, c, '2,5 m', -1, 14, BLA)
            + text((a0[0] + b[0]) / 2, a0[1] + 24, '?', 18, fill=ROD, bold=True))
    return svg(410, 190, 'En rullstolsramp som är 2,5 meter lång lutar vinkeln v mot marken. Sträckan längs marken är okänd.', inre)


def fig_gavel():
    k = 30
    top = (205, 40)
    halv = 5 * sind(53.13 / 2) * k
    hojd = 5 * cosd(53.13 / 2) * k
    v1, v2 = (top[0] - halv, top[1] + hojd), (top[0] + halv, top[1] + hojd)
    inre = (f'<polygon points="{top[0]},{top[1]} {v1[0]:.1f},{v1[1]:.1f} {v2[0]:.1f},{v2[1]:.1f}" fill="#f6efe4" stroke="#8a6a3c" stroke-width="1.5"/>'
            + linje(top, v1, '#8a6a3c', 5) + linje(top, v2, '#8a6a3c', 5) + linje((v1[0] - 30, v1[1]), (v2[0] + 30, v2[1]), INK, 2)
            + vinkelbage(top, 30, 270 - 53.13 / 2, 270 + 53.13 / 2, 'v', 44)
            + mitt_etikett(top, v1, '5,0 m', -1, 14) + mitt_etikett(top, v2, '5,0 m', 1, 14)
            + text(top[0], top[1] + hojd * 0.86, 'T = 10 m²', 15, fill=INK, bold=True))
    return svg(410, 200, 'Ett gavelröste är en likbent triangel där två takbjälkar på 5,0 meter möts i toppen med vinkeln v. '
               'Arean är 10 kvadratmeter.', inre)


def fig_halvcirkel():
    k = 42
    o = (205, 205)
    r = 4 * k
    v = 32
    hx, hy = r * cosd(v), r * sind(v)
    p = (o[0] + hx, o[1] - hy)
    q = (o[0] - hx, o[1] - hy)
    inre = (f'<path d="M{o[0] - r} {o[1]} A{r} {r} 0 0 1 {o[0] + r} {o[1]} Z" fill="#f4f7fb" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="{q[0]:.1f}" y="{p[1]:.1f}" width="{2 * hx:.1f}" height="{hy:.1f}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.5"/>'
            + linje(o, p, ROD, 2) + vinkelbage(o, 34, 0, v, 'v', 50, ROD) + mitt_etikett(o, p, '4 cm', 1, 12, ROD)
            + f'<circle cx="{o[0]}" cy="{o[1]}" r="3" fill="{INK}"/>')
    return svg(410, 225, 'En halvcirkel med radien 4 centimeter. En rektangel har ena sidan längs diametern och två hörn på bågen. '
               'Radien till ett av hörnen bildar vinkeln v med diametern.', inre)


def fig_spanningar():
    def extra(X, Y):
        s = ''
        for t in (T1, T1 + 180):
            s += f'<circle cx="{X(t):.1f}" cy="{Y(sind(t)):.1f}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        s += text(X(150), Y(1.25), 'u₁ = sin t', 14, fill=BLA, bold=True) + text(X(300), Y(2.15), 'u₂ = 2 cos t', 14, fill=ROD, bold=True)
        return s
    return graf(420, 230, 0, 360, -2.3, 2.3, [(sind, BLA), (lambda t: 2 * cosd(t), ROD)],
                [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')],
                xnamn='t', ynamn='u (V)', etikett='Graferna till u1 = sin t och u2 = 2 cos t för t mellan 0 och 360 grader. '
                'De skär varandra i två punkter.', extra=extra)


def fig_kast():
    def bana(th, R):
        return lambda x: x * math.tan(math.radians(th)) * (1 - x / R) if x <= R else None

    def extra(X, Y):
        return (text(X(6), Y(3.2), '20°', 14, fill=BLA, bold=True) + text(X(4.2), Y(13), '?', 18, fill=ROD, bold=True)
                + f'<circle cx="{X(25):.1f}" cy="{Y(0):.1f}" r="4.5" fill="{INK}"/>')
    return graf(420, 210, 0, 27, 0, 20, [(bana(20, 25), BLA), (bana(70, 25), ROD)],
                [(5, '5'), (10, '10'), (15, '15'), (20, '20'), (25, '25')], [(5, '5'), (10, '10'), (15, '15'), (20, '20')],
                xnamn='x (m)', ynamn='y (m)', etikett='Två kastbanor från samma punkt som landar 25 meter bort. '
                'Den flacka har kastvinkeln 20 grader och den branta har okänd vinkel.', extra=extra)


def fig_vindkraft():
    k = 9
    mark = 205
    nav = (170, mark - 12 * k)
    r = 8 * k
    inre = (linje((40, mark), (380, mark), '#5b7a3a', 3)
            + f'<polygon points="{nav[0] - 7},{mark} {nav[0] + 7},{mark} {nav[0] + 3},{nav[1]} {nav[0] - 3},{nav[1]}" fill="#c9d3dc"/>'
            + f'<circle cx="{nav[0]}" cy="{nav[1]}" r="{r}" fill="none" stroke="#9aa9b6" stroke-width="1.5" stroke-dasharray="4 5"/>')
    for vinkel in (20, 140, 260):
        spets = (nav[0] + r * cosd(vinkel), nav[1] - r * sind(vinkel))
        inre += linje(nav, spets, INK, 4)
    inre += (f'<circle cx="{nav[0]}" cy="{nav[1]}" r="5" fill="{INK}"/>'
             + linje((40, mark - 16 * k), (380, mark - 16 * k), ROD, 2, '7 5') + text(378, mark - 16 * k - 8, '16 m', 15, 'end', ROD, True)
             + linje((300, mark), (300, nav[1]), INK, 1.4) + linje((292, nav[1]), (308, nav[1]), INK, 1.4)
             + text(306, (mark + nav[1]) / 2 + 5, '12 m', 14, 'start')
             + mitt_etikett(nav, (nav[0] + r * cosd(20), nav[1] - r * sind(20)), '8 m', 1, 10))
    return svg(410, 225, 'Ett vindkraftverk med navet 12 meter över marken och 8 meter långa blad. En streckad linje visar '
               'höjden 16 meter.', inre)


def fig_tidvatten():
    return graf(420, 220, 0, 12, 0, 6.2, [(lambda t: 4 + 1.5 * sind(30 * t), BLA)],
                [(3, '3'), (6, '6'), (9, '9'), (12, '12')], [(2, '2'), (4, '4'), (5, '5'), (6, '6')],
                hlinjer=[(5, ROD, '5,0 m')], xnamn='t (h)', ynamn='d (m)',
                etikett='Vattendjupet d i meter som funktion av tiden t i timmar under de första tolv timmarna. '
                'En streckad linje visar djupet 5,0 meter.')


def fig_2cos():
    return graf(420, 220, 0, 380, -2.5, 2.5, [(lambda x: 2 * cosd(x) if x <= 360 else float('nan'), BLA)],
                [(90, '90°'), (180, '180°'), (270, '270°'), (360, '360°')], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')],
                punkter=[(0, 2, True, BLA), (360, 2, False, BLA)], ynamn='y',
                etikett='Grafen till y = 2 cos x för x från 0 till 360 grader. Punkten vid x = 0 är ifylld och punkten vid '
                'x = 360 grader är ofylld.')


def fig_sin_halv():
    return graf(400, 190, 0, 200, -0.3, 1.25, [(lambda x: sind(x) if x <= 180 else float('nan'), BLA)],
                [(45, '45°'), (90, '90°'), (135, '135°'), (180, '180°')], [(0.5, '0,5'), (1, '1')],
                punkter=[(0, 0, True, BLA), (180, 0, True, BLA)], ynamn='y',
                etikett='Grafen till y = sin x för x från 0 till och med 180 grader. Båda ändpunkterna är ifyllda.')


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('cos 2v ur sin v', TF,
      '<p>För vinkeln \\(v\\) gäller \\(\\sin v=0{,}3\\).</p><p>Bestäm \\(\\cos 2v\\).</p>',
      Num(0.82),
      [S('Formeln för dubbla vinkeln: \\(\\cos2v=1-2\\sin^2v\\)',
         P('Den här formen behöver bara \\(\\sin v\\), så vi behöver inte veta \\(\\cos v\\) eller vilken kvadrant \\(v\\) ligger i.')),
       S('Sätt in \\(\\sin v=0{,}3\\)', M('\\cos2v=1-2\\cdot0{,}3^2=1-2\\cdot0{,}09=0{,}82'))],
      '\\(\\cos2v=0{,}82\\)', 'Det finns en form av formeln för \\(\\cos2v\\) där bara \\(\\sin v\\) ingår.', 1,
      raknare=False, formaga=('procedur',)),
    U('rampens längd längs marken', TF,
      '<p>En rullstolsramp är 2,5 m lång och lutar vinkeln \\(v\\) mot marken, där \\(\\sin v=0{,}28\\).</p>{FIG}'
      '<p>Bestäm hur långt rampen sträcker sig längs marken.</p>',
      Num(2.4, 'm', 0.005),
      [S('Trigonometriska ettan: \\(\\sin^2v+\\cos^2v=1\\)',
         P('Vinkeln \\(v\\) är spetsig, så \\(\\cos v\\) är positiv.'),
         M('\\cos v=\\sqrt{1-0{,}28^2}=\\sqrt{0{,}9216}=0{,}96')),
       S('Sträckan längs marken är närliggande katet: \\(\\cos v=\\dfrac{x}{2{,}5}\\)', M('x=2{,}5\\cdot0{,}96=2{,}4\\ \\text{m}'))],
      'Rampen sträcker sig 2,4 m längs marken.',
      'Sträckan längs marken hör ihop med \\(\\cos v\\). Hur får du \\(\\cos v\\) när du vet \\(\\sin v\\)?', 2,
      fig_ramp(), formaga=('procedur', 'begrepp'), kg='Svara i meter.'),
    U('två möjliga takvinklar', TF,
      '<p>Ett gavelröste har formen av en likbent triangel. Takbjälkarna är 5,0 m långa och möts i toppen med vinkeln '
      '\\(v\\). Gavelröstets area är 10 m².</p>{FIG}<p>Bestäm alla möjliga värden på \\(v\\).</p>',
      Mangd([Grad(53.1, tol=0.1), Grad(126.9, tol=0.1)], ['v', 'v']),
      [S('Areasatsen: \\(T=\\dfrac{ab\\sin C}{2}\\)', M('\\frac{5{,}0\\cdot5{,}0\\cdot\\sin v}{2}=10')),
       S('Lös ut \\(\\sin v\\)', M('12{,}5\\sin v=10\\quad\\Rightarrow\\quad\\sin v=0{,}8')),
       S('\\(\\sin v=0{,}8\\) har en spetsig och en trubbig lösning: \\(v\\) och \\(180^\\circ-v\\)',
         M('v\\approx53{,}1^\\circ'), M('v\\approx180^\\circ-53{,}1^\\circ=126{,}9^\\circ'),
         P('Båda vinklarna ger en triangel: en brant gavel med \\(53{,}1^\\circ\\) och en flack med \\(126{,}9^\\circ\\).'))],
      '\\(v\\approx53{,}1^\\circ\\) eller \\(v\\approx126{,}9^\\circ\\)',
      'Använd areasatsen. Tänk på att två vinklar mellan \\(0^\\circ\\) och \\(180^\\circ\\) har samma sinusvärde.', 2,
      fig_gavel(), formaga=('procedur', 'begrepp'), kg='Svara i grader. Avrunda till en decimal.'),
    U('vinkeln som ger en viss rektangelarea', TF,
      '<p>Ur en halvcirkelformad skiva med radien 4 cm ska en rektangel sågas ut. Rektangelns ena sida ligger längs '
      'diametern och två hörn ligger på bågen.</p>{FIG}<p>Rektangeln har bredden \\(8\\cos v\\) och höjden \\(4\\sin v\\), '
      'så arean är \\(A=32\\sin v\\cos v\\) cm², där \\(0^\\circ&lt;v&lt;90^\\circ\\).</p>'
      '<p>Bestäm \\(v\\) så att rektangelns area blir 8 cm².</p>',
      Mangd([Grad(15), Grad(75)], ['v', 'v']),
      [S('Formeln för dubbla vinkeln: \\(\\sin2v=2\\sin v\\cos v\\)', M('A=32\\sin v\\cos v=16\\cdot2\\sin v\\cos v'), M('A=16\\sin2v')),
       S('Sätt arean till 8 cm²', M('16\\sin2v=8\\quad\\Rightarrow\\quad\\sin2v=0{,}5')),
       S('\\(2v\\) ligger mellan \\(0^\\circ\\) och \\(180^\\circ\\), så det finns två lösningar',
         M('2v=30^\\circ\\quad\\text{eller}\\quad2v=180^\\circ-30^\\circ=150^\\circ'),
         M('v=15^\\circ\\quad\\text{eller}\\quad v=75^\\circ'),
         P('Med \\(v=15^\\circ\\) blir rektangeln lång och låg, med \\(v=75^\\circ\\) smal och hög.'))],
      '\\(v=15^\\circ\\) eller \\(v=75^\\circ\\)',
      'Skriv om \\(32\\sin v\\cos v\\) med formeln för \\(\\sin2v\\). Vilka värden kan \\(2v\\) ha?', 2,
      fig_halvcirkel(), raknare=False, formaga=('procedur',), kg='Svara i grader.'),
    U('när två spänningar är lika', TF,
      '<p>Två växelspänningar beskrivs av \\(u_1=\\sin t\\) och \\(u_2=2\\cos t\\) (volt), där \\(t\\) är en vinkel i grader '
      'och \\(0^\\circ\\le t&lt;360^\\circ\\).</p>{FIG}<p>Bestäm de värden på \\(t\\) där spänningarna är lika stora.</p>',
      Mangd([Grad(63.4, tol=0.1), Grad(243.4, tol=0.1)], ['t', 't']),
      [S('Sätt spänningarna lika', M('\\sin t=2\\cos t')),
       S('Dela med \\(\\cos t\\) och använd \\(\\tan t=\\dfrac{\\sin t}{\\cos t}\\)',
         P('\\(\\cos t\\) kan inte vara 0 här, för då vore \\(\\sin t=\\pm1\\) men \\(2\\cos t=0\\).'),
         M('\\tan t=2')),
       S('Tangens har perioden \\(180^\\circ\\)', M('t\\approx63{,}4^\\circ+n\\cdot180^\\circ'),
         M('t\\approx63{,}4^\\circ\\quad\\text{eller}\\quad t\\approx243{,}4^\\circ'),
         P('Det stämmer med de två skärningspunkterna i figuren.'))],
      '\\(t\\approx63{,}4^\\circ\\) eller \\(t\\approx243{,}4^\\circ\\)',
      'Dela båda leden med \\(\\cos t\\). Vilken trigonometrisk funktion får du då?', 2,
      fig_spanningar(), formaga=('procedur',), kg='Svara i grader. Avrunda till en decimal.'),
    U('den andra kastvinkeln', TF,
      '<p>Kastlängden för ett kast från marken är \\(R=\\dfrac{v_0^2\\sin2\\theta}{g}\\), där \\(\\theta\\) är kastvinkeln. '
      'Ett kast med vinkeln \\(20^\\circ\\) landar 25 m bort.</p>{FIG}'
      '<p>Bestäm den andra kastvinkel som ger samma kastlängd med samma utgångsfart.</p>',
      Grad(70),
      [S('Samma kastlängd betyder samma värde på \\(\\sin2\\theta\\)', M('\\sin2\\theta=\\sin(2\\cdot20^\\circ)=\\sin40^\\circ')),
       S('\\(\\sin(180^\\circ-x)=\\sin x\\) ger den andra vinkeln', M('2\\theta=180^\\circ-40^\\circ=140^\\circ'),
         M('\\theta=70^\\circ'))],
      'Kastvinkeln \\(70^\\circ\\) ger samma kastlängd.',
      'Kastlängden beror bara på \\(\\sin2\\theta\\). Vilken annan vinkel än \\(40^\\circ\\) har samma sinusvärde?', 1,
      fig_kast(), raknare=False, formaga=('begrepp',), kg='Svara i grader.'),
    U('vindkraftverkets bladspets', PA,
      '<p>Navet på ett vindkraftverk sitter 12 m över marken och bladen är 8 m långa. När bladet har vridits vinkeln \\(v\\) '
      'är spetsens höjd \\(h=12+8\\sin v\\) meter.</p>{FIG}'
      '<p>Hur många gånger under ett varv, \\(0^\\circ\\le v&lt;360^\\circ\\), är spetsen 16 m över marken?</p>',
      Num(2),
      [S('Sätt höjden till 16 m', M('12+8\\sin v=16\\quad\\Rightarrow\\quad\\sin v=0{,}5')),
       S('\\(\\sin v=0{,}5\\) har två lösningar under ett varv', M('v=30^\\circ\\quad\\text{eller}\\quad v=150^\\circ'),
         P('I figuren skär den streckade linjen spetsens cirkel i två punkter, en på väg upp och en på väg ned.'))],
      'Två gånger.', 'Lös ut \\(\\sin v\\). Hur många vinklar under ett varv har det sinusvärdet?', 1,
      fig_vindkraft(), raknare=False, formaga=('begrepp',), kg='Svara med ett heltal.'),
    U('tidvatten under ett dygn', PA,
      '<p>I en hamn är vattendjupet \\(d=4+1{,}5\\sin(30^\\circ\\cdot t)\\) meter, där \\(t\\) är tiden i timmar efter '
      'midnatt. Grafen visar de första tolv timmarna.</p>{FIG}'
      '<p>Hamnens djupmätare piper varje gång djupet är exakt 5,0 m. Hur många gånger piper den under dygnet, '
      '\\(0\\le t&lt;24\\)?</p>',
      Num(4),
      [S('Perioden: \\(30^\\circ\\cdot t\\) ökar med \\(360^\\circ\\) på 12 timmar', M('\\text{period}=\\frac{360^\\circ}{30^\\circ}=12\\ \\text{h}'),
         P('Under ett dygn hinner djupet alltså gå igenom två hela perioder.')),
       S('Djupet 5,0 m nås två gånger per period', M('4+1{,}5\\sin(30^\\circ\\cdot t)=5'), M('\\sin(30^\\circ\\cdot t)=\\tfrac{2}{3}'),
         P('Grafen skär linjen \\(d=5{,}0\\) två gånger under de första tolv timmarna.')),
       S('Två perioder ger dubbelt så många skärningar', M('2\\cdot2=4'))],
      'Fyra gånger.', 'Hur lång är en period? Hur många perioder ryms på ett dygn?', 2,
      fig_tidvatten(), raknare=False, formaga=('begrepp', 'procedur'), kg='Svara med ett heltal.'),
    U('ändpunkterna och exakt en lösning', PA,
      '<p>Figuren visar \\(y=2\\cos x\\) i intervallet \\(0^\\circ\\le x&lt;360^\\circ\\).</p>{FIG}'
      '<p>Bestäm alla värden på \\(a\\) som gör att ekvationen \\(2\\cos x=a\\) har exakt en lösning i intervallet.</p>',
      Mangd([Num(2), Num(-2)], ['a', 'a']),
      [S('En vågrät linje \\(y=a\\) ger en lösning för varje skärning med grafen',
         P('För \\(-2&lt;a&lt;2\\) skär linjen grafen två gånger, en gång på var sida om \\(x=180^\\circ\\).')),
       S('Minsta värdet \\(y=-2\\) nås bara i \\(x=180^\\circ\\)', M('a=-2\\ \\text{ger en lösning}')),
       S('Största värdet \\(y=2\\): \\(x=360^\\circ\\) ingår inte i intervallet',
         M('a=2\\ \\text{ger bara}\\ x=0^\\circ'),
         P('Punkten vid \\(x=360^\\circ\\) är ofylld, så den räknas inte.'))],
      '\\(a=-2\\) eller \\(a=2\\)', 'Följ en vågrät linje uppifrån och ned. Titta noga på grafens ändpunkter.', 2,
      fig_2cos(), raknare=False, formaga=('begrepp',), kg='Ange båda värdena.'),
    U('exakt två lösningar på en halv period', PA,
      '<p>Ekvationen \\(\\sin x=k\\) studeras i intervallet \\(0^\\circ\\le x\\le180^\\circ\\).</p>{FIG}'
      '<p>Avgör för vilka värden på \\(k\\) ekvationen har exakt två lösningar.</p>',
      Alt([('\\(0\\le k&lt;1\\)', True,
            'För \\(0&lt;k&lt;1\\) skär linjen bågen två gånger. För \\(k=0\\) är både \\(0^\\circ\\) och \\(180^\\circ\\) lösningar, '
            'eftersom båda ändpunkterna ingår.'),
           ('\\(0&lt;k&lt;1\\)', False,
            '\\(k=0\\) saknas. Både \\(x=0^\\circ\\) och \\(x=180^\\circ\\) ingår i intervallet, så \\(k=0\\) ger två lösningar.'),
           ('\\(0&lt;k\\le1\\)', False, 'För \\(k=1\\) finns bara lösningen \\(x=90^\\circ\\).'),
           ('\\(-1&lt;k&lt;1\\)', False,
            '\\(\\sin x\\) är aldrig negativ när \\(0^\\circ\\le x\\le180^\\circ\\), så negativa \\(k\\) ger inga lösningar.')]),
      [S('Grafen till \\(y=\\sin x\\) är en båge från 0 upp till 1 och ned till 0',
         P('En vågrät linje \\(y=k\\) med \\(0&lt;k&lt;1\\) skär bågen två gånger.')),
       S('Toppen: \\(k=1\\) ger bara \\(x=90^\\circ\\)', P('Linjen tangerar bågen, så det blir en lösning.')),
       S('Ändpunkterna: \\(k=0\\) ger \\(x=0^\\circ\\) och \\(x=180^\\circ\\)',
         P('Båda ingår eftersom intervallet har \\(\\le\\) i båda ändar. Negativa \\(k\\) ger inga lösningar.'))],
      '\\(0\\le k&lt;1\\)', 'Följ en vågrät linje \\(y=k\\) i figuren. Vad händer vid toppen och vid ändpunkterna?', 2,
      fig_sin_halv(), raknare=False, formaga=('begrepp',), niva='C', poang='0/1/0'),
]
