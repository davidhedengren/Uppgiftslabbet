"""Ma4, trigonometrisk problemlösning, andra omgången. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade 18 kort på nivå 1–2. Här: antalet lösningar på tre varv (graf), varför \\(\\sin x=1{,}2\\) saknar lösning och hur
många lösningar \\(\\tan x=a\\) har (flerval), för vilka \\(k\\) \\(4\\cos x+k=0\\) har lösningar, exakt en lösning på ett halvt
varv (graf), arean av en triangel med \\(\\frac12ab\\sin v\\) (figur), \\(\\cos2v\\) i en 3-4-5-triangel (figur), en solpanel,
avståndet mellan visarna på en klocka med cosinussatsen (figur) och \\(\\sin v\\), \\(\\cos v\\) ur en lutning.
"""
import math

from .figurer import BLA, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Flera, Grad, M, Mangd, Num, P, S, U, cosd, nara, sind

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'trig_problemlosning_1'
PAR = 'Parameterproblem med antal trigonometriska lösningar'
TIL = 'Tillämpningar med trigonometriska formler'
INT = 'i intervallet \\({0^\\circ\\le x&lt;360^\\circ}\\)'
GRA = '#4a5b6a'

# ------------------------------------------------------------------ kontroller
assert [x for x in range(1080) if abs(sind(x) - 0.5) < 1e-12] == [30, 150, 390, 510, 750, 870]
assert all(abs(sind(x)) <= 1 for x in range(360))
for a in (-3, 0, 0.5, 10):
    assert len([x for x in [math.degrees(math.atan(a)) % 180 + 180 * n for n in (0, 1)] if 0 <= x < 360]) == 2
assert min(-4 * cosd(x) for x in range(360)) == -4 and max(-4 * cosd(x) for x in range(360)) == 4
halv = [x / 10 for x in range(1800)]  # 0 ≤ x < 180
for a, antal in ((0, 1), (1, 1), (0.5, 2), (-0.5, 0)):
    assert len([x for x in halv if abs(sind(x) - a) < 1e-9]) == antal, a
nara(0.5 * 5 * 8 * sind(30), 10)
nara(0.8 ** 2 - 0.6 ** 2, 0.28)
assert [x for x in range(91) if abs(300 * cosd(x) - 150) < 1e-9] == [60]
d2 = lambda v: 3 ** 2 + 5 ** 2 - 2 * 3 * 5 * cosd(v)  # noqa: E731
nara(d2(120), 49)
nara(math.sin(math.atan(0.75)), 0.6)
nara(math.cos(math.atan(0.75)), 0.8)


# ------------------------------------------------------------------ figurer
def fig_tre_varv():
    y0, y1 = -1.4, 1.45

    def extra(X, Y):
        return (''.join(linje((X(v), Y(0) - 4), (X(v), Y(0) + 4), INK, 1.4) + text(X(v), Y(y0) + 18, f'{v}°', 13, 'middle', GRA)
                        for v in (360, 720, 1080))
                + text(X(1060), Y(0.5) - 8, 'y = 0,5', 13, 'end', ROD, True))
    return graf(440, 220, 0, 1130, y0, y1, [(lambda x: sind(x) if x <= 1080 else None, BLA)], [], [(-1, '−1'), (1, '1')],
                hlinjer=[(0.5, ROD, '')], marg=(40, 22, 22, 30), extra=extra,
                etikett='Grafen till y = sin x för x från 0° till 1080°, alltså tre varv, och den streckade linjen y = 0,5.')


def fig_halvt_varv():
    y0, y1 = -0.4, 1.3

    def extra(X, Y):
        return (''.join(linje((X(v), Y(0) - 4), (X(v), Y(0) + 4), INK, 1.4) + text(X(v), Y(y0) + 18, f'{v}°', 13, 'middle', GRA)
                        for v in (90, 180))
                + f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="5" fill="{BLA}"/>'
                + f'<circle cx="{X(180):.1f}" cy="{Y(0):.1f}" r="5" fill="#fff" stroke="{BLA}" stroke-width="2"/>')
    return graf(380, 210, 0, 205, y0, y1, [(lambda x: sind(x) if x <= 178 else None, BLA)], [], [(0.5, '0,5'), (1, '1')],
                marg=(44, 22, 22, 30), extra=extra,
                etikett='Grafen till y = sin x för x från 0° upp till 180°. Punkten i origo är med och är ifylld. Punkten vid 180° är '
                        'inte med och är ofylld.')


def fig_triangel():
    A = (40, 170)
    B = (A[0] + 8 * 30, 170)
    C = (A[0] + 5 * 30 * cosd(30), 170 - 5 * 30 * sind(30))
    inre = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}" fill="#eaf6ec" stroke="#2f7d4a" stroke-width="2.4"/>'
            + vinkelbage(A, 40, 0, 30, '30°', 62, ROD, 14)
            + mitt_etikett(A, B, '8 m', -1, 14) + mitt_etikett(A, C, '5 m', 1, 14))
    return svg(320, 200, 'Ett trädgårdsland format som en triangel. Två sidor är 5 m och 8 m, och vinkeln mellan dem är 30°.', inre)


def fig_345():
    s = 40
    A, B, C = (50, 180), (50 + 4 * s, 180), (50 + 4 * s, 180 - 3 * s)
    inre = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.4"/>'
            + ratvinkel(B, 180, 90) + vinkelbage(A, 36, 0, math.degrees(math.atan(0.75)), 'v', 54, ROD)
            + mitt_etikett(A, B, '4', -1, 14) + mitt_etikett(B, C, '3', -1, 14) + mitt_etikett(A, C, '5', 1, 14))
    return svg(290, 210, 'En rätvinklig triangel med kateterna 4 och 3 och hypotenusan 5. Vinkeln v sitter mellan kateten 4 och '
               'hypotenusan, mitt emot kateten 3.', inre)


def fig_klocka():
    c, r = (160, 130), 112
    tim = (c[0] + 3 * 20 * cosd(90 - 120), c[1] - 3 * 20 * sind(90 - 120))  # klockan 4: timvisaren mot 4
    minut = (c[0], c[1] - 5 * 20)  # minutvisaren mot 12
    inre = (f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
            + ''.join(linje((c[0] + (r - 8) * cosd(90 - 30 * k), c[1] - (r - 8) * sind(90 - 30 * k)),
                            (c[0] + r * cosd(90 - 30 * k), c[1] - r * sind(90 - 30 * k)), INK, 2) for k in range(12))
            + linje(c, tim, INK, 6) + linje(c, minut, BLA, 3.5)
            + linje(tim, minut, ROD, 1.8, '6 4')
            + vinkelbage(c, 18, 90 - 120, 90, 'v', 29, ROD, 14)
            + f'<circle cx="{c[0]}" cy="{c[1]}" r="5" fill="{INK}"/>'
            + text(tim[0] - 8, tim[1] + 22, '3 cm', 13, 'end') + text(minut[0] - 10, minut[1] + 30, '5 cm', 13, 'end', BLA)
            + text((tim[0] + minut[0]) / 2 + 14, (tim[1] + minut[1]) / 2 - 6, 'd', 15, 'start', ROD, True))
    return svg(320, 260, 'En klocka som visar klockan fyra. Timvisaren är 3 cm och pekar på 4, och minutvisaren är 5 cm och pekar på 12. Vinkeln mellan visarna är v, och en streckad röd '
               'linje d går mellan visarnas spetsar.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('antal lösningar på tre varv', PAR,
      '<p>Figuren visar \\(y=\\sin x\\) och linjen \\({y=0{,}5}\\) för \\({0^\\circ\\le x&lt;1080^\\circ}\\).</p>{FIG}'
      '<p>Hur många lösningar har ekvationen \\(\\sin x=0{,}5\\) i intervallet?</p>',
      Num(6),
      [S('Lösningar på ett varv: \\(\\sin x=0{,}5\\) i första och andra kvadranten', M('x=30^\\circ\\quad\\text{och}\\quad x=150^\\circ')),
       S('Sinus har perioden \\(360^\\circ\\)', P('Varje varv ger två nya lösningar.'),
         M('x=30^\\circ,\\ 150^\\circ,\\ 390^\\circ,\\ 510^\\circ,\\ 750^\\circ,\\ 870^\\circ')),
       S('Räkna', M('3\\cdot2=6'), P('Det stämmer med de sex skärningspunkterna i figuren.'))],
      'Ekvationen har 6 lösningar i intervallet.', 'Hur många gånger skär linjen kurvan på ett varv?', 1,
      fig_tre_varv(), raknare=False, formaga=('begrepp',)),
    U('flerval: varför sin x = 1,2 saknar lösning', PAR,
      '<p>Kim försöker lösa \\(\\sin x=1{,}2\\) men hittar ingen lösning. Varför finns det ingen?</p>',
      Alt([('\\(\\sin x\\) är aldrig större än 1.', True, 'Sinus är y-koordinaten på enhetscirkeln och ligger mellan −1 och 1.'),
           ('Det finns en lösning, men den är större än \\(360^\\circ\\).', False,
            'Sinus upprepar samma värden varje varv, så inget varv ger 1,2.'),
           ('Ekvationen saknar lösning eftersom 1,2 inte är ett heltal.', False, '\\(\\sin x=0{,}5\\) har lösningar, trots att 0,5 inte är ett heltal.'),
           ('Det finns en lösning, men bara i radianer.', False, 'Värdet på \\(\\sin x\\) beror inte på vilken vinkelenhet man använder.')]),
      [S('\\(\\sin x\\) är y-koordinaten på enhetscirkeln: \\(-1\\le\\sin x\\le1\\)', P('Ingen punkt på enhetscirkeln har y-koordinaten 1,2.')),
       S('Jämför med grafen', P('Kurvan \\(y=\\sin x\\) ligger mellan \\(y=-1\\) och \\(y=1\\), så linjen \\(y=1{,}2\\) skär den aldrig.'))],
      'Det finns ingen lösning, eftersom \\(\\sin x\\) aldrig är större än 1.', 'Vilka värden kan \\(\\sin x\\) ha?', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('flerval: hur många lösningar tan x = a har', PAR,
      f'<p>Hur många lösningar har ekvationen \\(\\tan x=a\\) {INT}?</p>',
      Alt([('Två lösningar, för alla värden på \\(a\\).', True,
            'Tangens antar alla värden en gång på varje halvt varv, och intervallet är två halva varv.'),
           ('Två lösningar om \\(-1\\le a\\le1\\), annars ingen.', False, 'Så är det för sinus och cosinus. \\(\\tan x\\) kan vara hur stort som helst.'),
           ('En lösning, för alla värden på \\(a\\).', False, 'Tangens har perioden \\(180^\\circ\\), så lösningen kommer igen ett halvt varv senare.'),
           ('Fyra lösningar, för alla värden på \\(a\\).', False, 'Det blir två halva varv, och en lösning på varje.')]),
      [S('Tangens har perioden \\(180^\\circ\\): \\(\\tan(x+180^\\circ)=\\tan x\\)',
         P('Mellan två asymptoter antar \\(\\tan x\\) varje värde exakt en gång.')),
       S('Räkna halva varv', P('\\(0^\\circ\\le x&lt;360^\\circ\\) består av två perioder, så varje \\(a\\) ger två lösningar.')),
       S('Exempel', M('\\tan x=1:\\ x=45^\\circ\\ \\text{och}\\ 225^\\circ'))],
      'Ekvationen har två lösningar för alla \\(a\\).', 'Vilka värden kan \\(\\tan x\\) ha? Vilken period har tangens?', 2,
      None, raknare=False, formaga=('begrepp',)),
    U('för vilka k har 4cos x + k = 0 lösningar', PAR,
      '<p>Ekvationen \\(4\\cos x+k=0\\) har lösningar för vissa värden på konstanten \\(k\\).</p>'
      '<p>Bestäm det minsta och det största värdet på \\(k\\) som ger lösningar.</p>',
      Flera([Num(-4), Num(4)], ['minsta k', 'största k']),
      [S('Lös ut \\(\\cos x\\)', M('\\cos x=-\\frac k4')),
       S('Villkor: \\(-1\\le\\cos x\\le1\\)', M('-1\\le-\\frac k4\\le1')),
       S('Multiplicera med \\(-4\\) och vänd olikheterna', M('4\\ge k\\ge-4'))],
      'Det minsta värdet är \\(k=-4\\) och det största \\(k=4\\).', 'Lös ut \\(\\cos x\\). Vilka värden kan \\(\\cos x\\) ha?', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('exakt en lösning på ett halvt varv', PAR,
      '<p>Figuren visar \\(y=\\sin x\\) för \\({0^\\circ\\le x&lt;180^\\circ}\\).</p>{FIG}'
      '<p>För vilka värden på \\(a\\) har ekvationen \\(\\sin x=a\\) exakt en lösning i intervallet?</p>',
      Mangd([Num(0), Num(1)], ['a', 'a']),
      [S('Tänk dig en vågrät linje \\(y=a\\)', P('Antalet lösningar är antalet gånger linjen skär kurvan.')),
       S('Toppen: \\(a=1\\)', P('Linjen nuddar kurvan bara i \\(x=90^\\circ\\).')),
       S('Ändpunkterna: \\(a=0\\)', P('Linjen går genom origo, som är med. Punkten vid \\(180^\\circ\\) är inte med, så det blir bara '
                                       'lösningen \\(x=0^\\circ\\).')),
       S('Övriga värden', P('\\(0&lt;a&lt;1\\) ger två lösningar, och \\(a&lt;0\\) eller \\(a&gt;1\\) ger ingen.'))],
      'Ekvationen har exakt en lösning när \\(a=0\\) och när \\(a=1\\).',
      'Dra vågräta linjer i figuren. Var skär de kurvan bara en gång? Titta noga på ändpunkterna.', 2,
      fig_halvt_varv(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('arean av ett trädgårdsland', TIL,
      '<p>Ett trädgårdsland har formen av en triangel. Två av sidorna är 5 m och 8 m, och vinkeln mellan dem är \\(30^\\circ\\).</p>{FIG}'
      '<p>Hur stor är arean?</p>',
      Num(10, 'm²'),
      [S('Areasatsen: \\(T=\\dfrac{ab\\sin v}{2}\\)', P('Den gäller när två sidor och vinkeln mellan dem är kända.')),
       S('Sätt in', M('T=\\frac{5\\cdot8\\cdot\\sin30^\\circ}{2}=\\frac{40\\cdot0{,}5}{2}=10\\ \\text{m}^2'))],
      'Arean är 10 m².', 'Vilken formel ger arean när du vet två sidor och vinkeln mellan dem?', 1,
      fig_triangel(), raknare=False, formaga=('procedur',)),
    U('cos 2v i en 3-4-5-triangel', TIL,
      '<p>Figuren visar en rätvinklig triangel med sidorna 3, 4 och 5.</p>{FIG}<p>Bestäm \\(\\cos2v\\).</p>',
      Num(0.28),
      [S('Sinus och cosinus i triangeln', M('\\sin v=\\frac35=0{,}6,\\qquad \\cos v=\\frac45=0{,}8')),
       S('Dubbla vinkeln för cosinus: \\(\\cos2v=\\cos^2v-\\sin^2v\\)', M('\\cos2v=0{,}8^2-0{,}6^2=0{,}64-0{,}36=0{,}28'))],
      '\\(\\cos2v=0{,}28\\).', 'Läs av \\(\\sin v\\) och \\(\\cos v\\) i triangeln. Vilken formel finns för \\(\\cos2v\\)?', 1,
      fig_345(), raknare=False, formaga=('procedur',)),
    U('solpanelens vinkel', TIL,
      '<p>En solpanel ger effekten \\(P=300\\cos v\\) watt. Vinkeln \\(v\\) ligger mellan solstrålarna och linjen som står vinkelrätt '
      'mot panelen, och den är mellan \\(0^\\circ\\) och \\(90^\\circ\\).</p><p>För vilken vinkel ger panelen 150 W?</p>',
      Grad(60),
      [S('Sätt \\(P=150\\)', M('300\\cos v=150\\ \\Rightarrow\\ \\cos v=0{,}5')),
       S('Exakt värde: \\(\\cos60^\\circ=0{,}5\\)', M('v=60^\\circ'), P('Det är den enda lösningen mellan \\(0^\\circ\\) och \\(90^\\circ\\).')),
       S('Tolkning', P('Vid \\(v=0^\\circ\\) träffar solen panelen rakt framifrån och ger 300 W. Vid \\(60^\\circ\\) ger den hälften.'))],
      'Panelen ger 150 W när \\(v=60^\\circ\\).', 'Vilket värde ska \\(\\cos v\\) ha?', 1,
      None, raknare=False, formaga=('modellering',)),
    U('avståndet mellan visarnas spetsar', TIL,
      '<p>På en klocka är timvisaren 3&nbsp;cm och minutvisaren 5&nbsp;cm. Avståndet \\(d\\) mellan visarnas spetsar ges av cosinussatsen,</p>'
      '<p>\\[d^2=3^2+5^2-2\\cdot3\\cdot5\\cos v,\\]</p><p>där \\(v\\) är vinkeln mellan visarna.</p>{FIG}'
      '<p>Hur stor är vinkeln \\(v\\) när \\(d=7\\)&nbsp;cm, om \\({0^\\circ\\le v\\le180^\\circ}\\)?</p>',
      Grad(120),
      [S('Cosinussatsen: \\(d^2=a^2+b^2-2ab\\cos v\\)', M('49=9+25-30\\cos v')),
       S('Lös ut \\(\\cos v\\)', M('30\\cos v=34-49=-15'), M('\\cos v=-0{,}5')),
       S('Vinkeln mellan \\(0^\\circ\\) och \\(180^\\circ\\)', M('v=120^\\circ'),
         P('Cosinus är negativ, så vinkeln är trubbig. Klockan 4 är vinkeln \\(120^\\circ\\).'))],
      'Vinkeln är \\(120^\\circ\\).', 'Sätt in \\(d=7\\) och lös ut \\(\\cos v\\).', 2,
      fig_klocka(), raknare=False, formaga=('procedur', 'modellering')),
    U('sin v och cos v ur en lutning', TIL,
      '<p>En ramp har lutningen \\(\\tan v=0{,}75\\), där \\(v\\) är den spetsiga vinkeln mot marken.</p>'
      '<p>Bestäm \\(\\sin v\\) och \\(\\cos v\\).</p>',
      Flera([Num(0.6), Num(0.8)], ['sin v', 'cos v']),
      [S('Tangens i en rätvinklig triangel: \\(\\tan v=\\dfrac{\\text{motstående}}{\\text{närliggande}}\\)',
         P('\\(0{,}75=\\frac34\\). Rita en triangel med kateterna 3 (höjd) och 4 (längs marken).')),
       S('Pythagoras sats ger hypotenusan', M('c=\\sqrt{3^2+4^2}=5')),
       S('Läs av sinus och cosinus', M('\\sin v=\\frac35=0{,}6,\\qquad \\cos v=\\frac45=0{,}8')),
       S('Kontroll med trigonometriska ettan: \\(\\sin^2v+\\cos^2v=1\\)', M('0{,}36+0{,}64=1'))],
      '\\(\\sin v=0{,}6\\) och \\(\\cos v=0{,}8\\).', 'Skriv 0,75 som ett bråk och rita en rätvinklig triangel.', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
]
