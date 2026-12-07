"""Ma4, problemlösning med derivata. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest rektanglar med given omkrets, lådor ur kartong och \\(te^{-kt}\\)-modeller. Här: tangent till
\\(x^3/4\\) (graf), en skateramp (vinkel ur derivatan), vilken linje som är tangent till \\(\\ln x\\) (flerval, graf),
punkten där \\(e^x\\) har lutningen 3, största vinst ur en tabell med \\(V'(x)\\), pris på cykeluthyrning, en lastbils
kostnad per mil, gödsling med \\(\\ln\\)-modell, en altan i en triangelformad tomt (figur) och ett solsegel med
\\(A=20\\sin v\\) (figur).
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Flera, Grad, M, Num, P, S, U, nara, sind
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'derivata_problemlosning'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
TAN = 'Tangentproblem i tillämpningar'
GEO = 'Geometrisk optimering med derivata'
TIL = 'Tillämpad optimering med derivata'
POT = 'Derivatan av en potensfunktion: \\(D(x^n)=nx^{n-1}\\)'
ENP = 'Enpunktsformen: \\(y-y_1=k(x-x_1)\\)'
BRUN = '#8a5a00'

# ------------------------------------------------------------------ kontroller
d = lambda f, x, h=1e-6: (f(x + h) - f(x - h)) / (2 * h)  # noqa: E731
nara(d(lambda x: x ** 3 / 4, 2), 3)
nara(math.degrees(math.atan(d(lambda x: 0.25 * x * x, 4))), 63.43, 0.01)
nara(d(math.log, 1), 1)
nara(d(math.exp, math.log(3)), 3)
V_ = {10: 6, 20: 3, 30: 0, 40: -2, 50: -5}
assert [x for x in V_ if V_[x] == 0 and V_[x - 10] > 0 and V_[x + 10] < 0] == [30]
I = lambda p: p * (120 - 2 * p)  # noqa: E731
assert max(range(0, 61), key=I) == 30 and I(30) == 1800
K = lambda v: 0.5 * v + 2450 / v  # noqa: E731
assert min(range(30, 91), key=K) == 70 and K(70) == 70
V = lambda x: 300 * math.log(x) - 6 * x  # noqa: E731
assert max(range(1, 101), key=V) == 50
A = lambda x: x * (8 - 4 * x / 3)  # noqa: E731
assert max((x / 100 for x in range(601)), key=A) == 3 and nara(A(3), 12)
assert max(range(181), key=lambda v: 20 * sind(v)) == 90


# ------------------------------------------------------------------ figurer
def fig_kub():
    def extra(X, Y):
        return text(X(2) + 10, Y(2) + 18, '(2, 2)', 13, 'start', INK, True)
    return graf(320, 280, -1, 3.4, -2.5, 6.5,
                [(lambda x: x ** 3 / 4 if x ** 3 / 4 <= 6.5 else None, BLA),
                 (lambda x: 3 * x - 4 if 0.55 <= x <= 3.4 and 3 * x - 4 <= 6.3 else None, ROD)],
                [(1, ''), (2, '2'), (3, '3')], [(-2, '−2'), (2, '2'), (4, '4'), (6, '6')], punkter=[(2, 2, True, INK)],
                etikett='Grafen till y = x³/4 och en rät linje som tangerar grafen i punkten (2, 2).', extra=extra)


def fig_ramp():
    def extra(X, Y):
        pts = ' '.join(f'{X(x / 20):.1f},{Y(0.25 * (x / 20) ** 2):.1f}' for x in range(81))
        sv = math.degrees(math.atan2(Y(4) - Y(6), X(5) - X(4)))
        return (f'<polygon points="{X(0):.1f},{Y(0):.1f} {pts} {X(4):.1f},{Y(0):.1f}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.6"/>'
                + linje((X(4), Y(4)), (X(5), Y(6)), ROD, 2.2, '7 5') + linje((X(4), Y(4)), (X(5.3), Y(4)), INK, 1.4, '5 4')
                + vinkelbage((X(4), Y(4)), 24, 0, sv, 'v', 40, ROD)
                + f'<circle cx="{X(4):.1f}" cy="{Y(4):.1f}" r="4.5" fill="{INK}"/>'
                + text(X(4) + 8, Y(4) + 20, 'kanten', 13, 'start', INK, True))
    return graf(300, 330, -0.3, 5.4, -0.3, 6.6, [], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                [(2, '2'), (4, '4'), (6, '6')], xnamn='x (m)', ynamn='y (m)',
                etikett='Rampens profil y = 0,25x² från x = 0 till kanten i x = 4, där y = 4. En streckad linje fortsätter från '
                        'kanten i tangentens riktning, och vinkeln v mellan den och marken är markerad.', extra=extra)


def fig_ln():
    def lin(k, x0=1):
        return lambda x: k * (x - x0) if 0.05 <= x <= 4 and -2.2 <= k * (x - x0) <= 2.1 else None

    def extra(X, Y):
        return (text(X(2.05) + 6, Y(2.1) + 6, 'A', 15, 'start', ROD, True) + text(X(3.08) + 6, Y(2.1) + 6, 'B', 15, 'start', GRON, True)
                + text(X(3.95), Y(1.5) - 8, 'C', 15, 'end', BRUN, True) + text(X(3.8), Y(math.log(3.8)) + 28, 'y = ln x', 13, 'middle', BLA, True))
    return graf(360, 260, 0, 4.2, -2.2, 2.3,
                [(lambda x: math.log(x) if x >= 0.11 else None, BLA), (lin(2), ROD), (lin(1), GRON), (lin(0.5), BRUN)],
                [(1, '1'), (2, '2'), (3, '3')], [(-2, '−2'), (-1, '−1'), (1, '1')], punkter=[(1, 0, True, INK)],
                etikett='Grafen till y = ln x och tre räta linjer A, B och C som alla går genom punkten (1, 0). A är brantast och C '
                        'flackast.', extra=extra)


TAB = ('<table class="data" style="width:100%;max-width:260px;text-align:center"><thead><tr><th scope="col">\\(x\\) (st)</th>'
       '<th scope="col">\\(V\'(x)\\) (kr/st)</th></tr></thead><tbody>'
       + ''.join(f'<tr><td>{x}</td><td>{str(v).replace("-", "−")}</td></tr>' for x, v in V_.items())
       + '</tbody></table>')


def fig_altan():
    k = 22
    O, B, T = (60, 205), (60 + 6 * k, 205), (60, 205 - 8 * k)
    x = 2
    R = (60 + x * k, 205 - (8 - 4 * x / 3) * k)
    inre = (f'<polygon points="{O[0]},{O[1]} {B[0]},{B[1]} {T[0]},{T[1]}" fill="#f4f7fb" stroke="{INK}" stroke-width="2.2"/>'
            + f'<rect x="{O[0]}" y="{R[1]:.1f}" width="{x * k}" height="{O[1] - R[1]:.1f}" fill="#d9e7f8" stroke="{BLA}" stroke-width="2.4"/>'
            + f'<circle cx="{R[0]}" cy="{R[1]:.1f}" r="4" fill="{BLA}"/>'
            + ratvinkel(O, 0, 90) + text(O[0] + x * k / 2, O[1] - 10, 'x', 15, 'middle', BLA, True)
            + text(O[0] + x * k / 2, (O[1] + R[1]) / 2, 'altan', 13, 'middle', BLA)
            + text((O[0] + B[0]) / 2, O[1] + 22, '6 m', 15) + text(O[0] - 10, (O[1] + T[1]) / 2 + 5, '8 m', 15, 'end'))
    return svg(260, 235, 'En rätvinklig triangel med kateterna 6 m vågrätt och 8 m lodrätt. I det räta hörnet ligger en rektangel, '
               'altanen, med bredden x. Rektangelns övre högra hörn ligger på hypotenusan.', inre)


def fig_segel():
    P_, Q = (50, 170), (290, 170)
    v = 50
    R_ = (P_[0] + 150 * math.cos(math.radians(v)), P_[1] - 150 * math.sin(math.radians(v)))
    inre = (f'<polygon points="{P_[0]},{P_[1]} {Q[0]},{Q[1]} {R_[0]:.1f},{R_[1]:.1f}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.4"/>'
            + vinkelbage(P_, 30, 0, v, 'v', 48, ROD) + mitt_etikett(P_, Q, '8 m', -1, 14) + mitt_etikett(P_, R_, '5 m', 1, 14))
    return svg(320, 200, 'Ett triangulärt solsegel. Två av kanterna är 5 m och 8 m, och vinkeln mellan dem är v.', inre)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('tangent till x³/4 i (2, 2)', TAN,
      '<p>Figuren visar grafen till \\(f(x)=\\dfrac{x^3}{4}\\) och tangenten i punkten \\((2,\\ 2)\\).</p>{FIG}<p>Bestäm tangentens ekvation.</p>',
      Expr('y=3*x-4'),
      [S(POT, M("f'(x)=\\frac{3x^2}{4}")),
       S('Tangentens lutning är derivatan i \\(x=2\\)', M("k=f'(2)=\\frac{3\\cdot4}{4}=3")),
       S(ENP, M('y-2=3(x-2)'), M('y=3x-4')),
       S('Kontroll i figuren', P('Linjen skär y-axeln i \\(-4\\) om man förlänger den, och den går genom \\((2,\\ 2)\\).'))],
      'Tangentens ekvation är \\(y=3x-4\\).', 'Tangentens lutning är \\(f\'(2)\\).', 2,
      fig_kub(), raknare=False, formaga=('procedur',), kg='Skriv ekvationen som y = kx + m.'),
    U('skateramp: vinkeln vid kanten', TAN,
      '<p>En skateramp har profilen \\(y=0{,}25x^2\\) för \\(0\\le x\\le4\\), där \\(x\\) och \\(y\\) mäts i meter. Lisa åker uppför '
      'rampen och lämnar den vid kanten, där \\(x=4\\). I det ögonblicket rör hon sig i tangentens riktning.</p>{FIG}'
      '<p>Vilken vinkel \\(v\\) mot marken har hon när hon lämnar rampen?</p>',
      Grad(63.4, tol=0.05),
      [S(POT, M("y'=0{,}25\\cdot2x=0{,}5x")),
       S('Tangentens lutning vid kanten', M("k=y'(4)=0{,}5\\cdot4=2")),
       S('Lutningen är tangens för vinkeln mot marken: \\(\\tan v=k\\)', M('\\tan v=2'), M('v=\\arctan2\\approx63{,}4^\\circ'))],
      'Hon lämnar rampen med vinkeln \\(63{,}4^\\circ\\) mot marken.', 'Hur hänger tangentens lutning ihop med vinkeln mot marken?', 2,
      fig_ramp(), formaga=('modellering', 'procedur')),
    U('flerval: vilken linje är tangent till ln x', TAN,
      '<p>Figuren visar grafen till \\(y=\\ln x\\) och tre linjer som går genom punkten \\((1,\\ 0)\\).</p>{FIG}'
      '<p>Vilken av linjerna är tangent till grafen i \\((1,\\ 0)\\)?</p>',
      Alt([('Linje B, som har lutningen 1', True, 'Derivatan av \\(\\ln x\\) är \\(\\frac1x\\), som är 1 i \\(x=1\\).'),
           ('Linje A, som har lutningen 2', False, 'Den är för brant. Den skär grafen i stället för att bara nudda den.'),
           ('Linje C, som har lutningen 0,5', False, 'Den är för flack. Lutningen 0,5 har tangenten i \\(x=2\\).'),
           ('Ingen av linjerna', False, 'Linje B har samma lutning som grafen i \\((1,\\ 0)\\).')]),
      [S('Derivatan av \\(\\ln x\\): \\(D(\\ln x)=\\frac1x\\)', M("y'(1)=\\frac11=1")),
       S('Jämför med linjerna', P('Tangenten går genom \\((1,\\ 0)\\) och har lutningen 1, alltså \\(y=x-1\\). Det är linje B. '
                                 'A har lutningen 2 och C lutningen 0,5.'))],
      'Linje B är tangenten. Den har ekvationen \\(y=x-1\\).', 'Vilken lutning har grafen i \\(x=1\\)?', 1,
      fig_ln(), raknare=False, formaga=('begrepp',)),
    U('punkten där e^x har lutningen 3', TAN,
      '<p>I vilken punkt har tangenten till kurvan \\(y=e^x\\) lutningen 3?</p>',
      Flera([Expr('ln(3)'), Num(3)], ['x', 'y']),
      [S('Derivatan av \\(e^x\\): \\(D(e^x)=e^x\\)', P('Lutningen i punkten med x-koordinaten \\(x\\) är \\(e^x\\).')),
       S('Lös ekvationen \\(e^x=3\\) med naturliga logaritmen', M('x=\\ln3\\approx1{,}10')),
       S('Punktens y-koordinat', M('y=e^{\\ln3}=3'))],
      'Punkten är \\((\\ln3,\\ 3)\\), ungefär \\((1{,}10;\\ 3)\\).', 'Vilken lutning har kurvan i en punkt med x-koordinaten \\(x\\)?', 2,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt. Skriv ln(3) för ln 3.'),
    U('största vinst ur en tabell med derivatan', TIL,
      '<p>Melker säljer armband. Vinsten är \\(V(x)\\) kr när han säljer \\(x\\) armband i veckan. Tabellen visar derivatan \\(V\'(x)\\).</p>'
      + TAB + '<p>Hur många armband i veckan ger störst vinst?</p>',
      Num(30),
      [S('Derivatans tecken visar om vinsten ökar eller minskar',
         P('\\(V\'(x)&gt;0\\) betyder att vinsten ökar och \\(V\'(x)&lt;0\\) att den minskar.')),
       S('Derivatan byter tecken från plus till minus i \\(x=30\\)', M("V'(20)=3&gt;0,\\quad V'(30)=0"), M("V'(40)=-2&lt;0")),
       S('Slutsats', P('Vinsten ökar fram till 30 armband och minskar sedan. Därför är vinsten störst vid 30 armband.'))],
      'Störst vinst ger 30 armband i veckan.', 'När ökar vinsten och när minskar den?', 1,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
    U('pris för cykeluthyrning', TIL,
      '<p>En cykeluthyrning tar \\(p\\) kr per dag för en cykel. Då hyrs \\(120-2p\\) cyklar per dag, så dagens intäkt är</p>'
      '<p>\\[I(p)=p(120-2p)\\ \\text{kr}.\\]</p><p>Vilket pris ger störst intäkt?</p>',
      Num(30, 'kr'),
      [S('Multiplicera in och derivera med \\(D(x^n)=nx^{n-1}\\)', M('I(p)=120p-2p^2'), M("I'(p)=120-4p")),
       S('Största intäkten där \\(I\'(p)=0\\)', M('120-4p=0\\ \\Rightarrow\\ p=30')),
       S('Maximum eller minimum?', P('\\(I\'(p)\\) går från plus till minus i \\(p=30\\), eftersom \\(I\'(20)=40\\) och \\(I\'(40)=-40\\). '
                                    'Då är det ett maximum.'), M('I(30)=30\\cdot60=1800'))],
      'Priset 30 kr per dag ger störst intäkt, 1800 kr.', 'Derivera \\(I(p)\\) och sök var derivatan är noll.', 2,
      None, raknare=False, formaga=('modellering', 'procedur')),
    U('lastbilens kostnad per mil', TIL,
      '<p>Kostnaden för en lastbil beror på farten. Vid farten \\(v\\) km/h är kostnaden</p>'
      '<p>\\[K(v)=0{,}5v+\\frac{2450}{v}\\ \\text{kr per mil}\\]</p><p>för \\(30\\le v\\le90\\). Vid vilken fart är kostnaden per mil lägst?</p>',
      Num(70, 'km/h'),
      [S('Derivera med \\(D(x^n)=nx^{n-1}\\)', M('K(v)=0{,}5v+2450v^{-1}'), M("K'(v)=0{,}5-\\frac{2450}{v^2}")),
       S('Lägsta kostnaden där \\(K\'(v)=0\\)', M('\\frac{2450}{v^2}=0{,}5\\ \\Rightarrow\\ v^2=4900\\ \\Rightarrow\\ v=70')),
       S('Kontroll att det är ett minimum',
         M("K'(50)=0{,}5-0{,}98&lt;0"), M("K'(90)=0{,}5-0{,}30&gt;0"), P('Kostnaden minskar före 70 km/h och ökar efter.'))],
      'Kostnaden är lägst vid 70 km/h. Då är den 70 kr per mil.', 'Skriv \\(\\frac{2450}{v}\\) som \\(2450v^{-1}\\) innan du deriverar.', 2,
      None, formaga=('modellering', 'procedur')),
    U('gödsling med ln-modell', TIL,
      '<p>Ronja odlar potatis. Vinsten från en åker beror på hur många kilogram gödsel \\(x\\) hon sprider ut:</p>'
      '<p>\\[V(x)=300\\ln x-6x\\ \\text{kr}\\]</p><p>för \\(1\\le x\\le100\\). Hur mycket gödsel ger störst vinst?</p>',
      Num(50, 'kg'),
      [S('Derivatan av \\(\\ln x\\): \\(D(\\ln x)=\\frac1x\\)', M("V'(x)=\\frac{300}{x}-6")),
       S('Största vinsten där \\(V\'(x)=0\\)', M('\\frac{300}{x}=6\\ \\Rightarrow\\ x=50')),
       S('Kontroll att det är ett maximum', M("V'(10)=30-6&gt;0"), M("V'(100)=3-6&lt;0"),
         P('Vinsten ökar upp till 50 kg och minskar sedan, eftersom gödseln kostar mer än den ger.'))],
      'Störst vinst ger 50 kg gödsel.', 'Vilken derivata har \\(300\\ln x\\)?', 2,
      None, raknare=False, formaga=('modellering', 'procedur')),
    U('altan i en triangelformad tomt', GEO,
      '<p>En tomt har formen av en rätvinklig triangel med kateterna 6 m och 8 m. I det räta hörnet ska en rektangulär altan '
      'byggas. Altanens bredd är \\(x\\) m, och dess yttre hörn ska ligga på tomtens sneda kant.</p>{FIG}'
      '<p>Altanens djup är då \\(8-\\frac{4x}{3}\\) m. Hur stor kan altanen som mest bli?</p>',
      Num(12, 'm²'),
      [S('Arean som en funktion av \\(x\\)', M('A(x)=x\\left(8-\\frac{4x}{3}\\right)=8x-\\frac{4x^2}{3}')),
       S('Derivera med \\(D(x^n)=nx^{n-1}\\)', M("A'(x)=8-\\frac{8x}{3}")),
       S('Största arean där \\(A\'(x)=0\\)', M('8-\\frac{8x}{3}=0\\ \\Rightarrow\\ x=3'),
         P('Derivatan går från plus till minus i \\(x=3\\), så det är ett maximum.')),
       S('Arean för \\(x=3\\)', M('A(3)=3\\cdot\\left(8-4\\right)=12'))],
      'Altanen kan som mest bli 12 m² (3 m bred och 4 m djup).', 'Skriv arean som en funktion av \\(x\\) och derivera.', 2,
      fig_altan(), raknare=False, formaga=('modellering', 'procedur')),
    U('solsegel med största arean', GEO,
      '<p>Ett solsegel har formen av en triangel. Två av kanterna är 5 m och 8 m, och vinkeln \\(v\\) mellan dem kan ändras. '
      'Seglets area är</p><p>\\[A(v)=20\\sin v\\ \\text{m}^2\\]</p><p>för \\(0^\\circ&lt;v&lt;180^\\circ\\).</p>{FIG}'
      '<p>Vilken vinkel ger störst area, och hur stor är den arean?</p>',
      Flera([Grad(90), Num(20, 'm²')], ['v', 'arean']),
      [S('Areasatsen: \\(A=\\frac12ab\\sin v\\)', M('A=\\frac12\\cdot5\\cdot8\\sin v=20\\sin v')),
       S('Derivatan av \\(\\sin v\\): \\(D(\\sin v)=\\cos v\\)', M("A'(v)=20\\cos v")),
       S('Största arean där \\(A\'(v)=0\\)', M('\\cos v=0\\ \\Rightarrow\\ v=90^\\circ'),
         P('För \\(v&lt;90^\\circ\\) är \\(\\cos v&gt;0\\) och för \\(v&gt;90^\\circ\\) är \\(\\cos v&lt;0\\), så det är ett maximum.')),
       S('Arean vid \\(90^\\circ\\)', M('A(90^\\circ)=20\\sin90^\\circ=20'))],
      'Vinkeln \\(90^\\circ\\) ger störst area, 20 m².', 'När är derivatan av \\(20\\sin v\\) lika med noll?', 1,
      fig_segel(), raknare=False, formaga=('begrepp', 'procedur')),
]
