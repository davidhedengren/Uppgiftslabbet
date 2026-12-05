"""Ma4, Derivatan av sin och cos. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod nästan bara av ”Derivera …”. Här: i vilken punkt på sinuskurvan derivatan är negativ (flerval med
figur), f′(π/2) för 3 cos x, vilken funktion som har en given derivata (flerval), hur snabbt tidvattnet stiger,
tangenten till sin x i x = π (med figur), f′(π/6) med inre derivata, var x + 2 cos x har derivatan noll och hur
snabbt en gondol i ett pariserhjul stiger.
"""
import math

from .figurer import BLA, INK, ROD, graf, text
from .hjalp import Alt, M, Mangd, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 2, ['2c'], 'derivatan_sin_cos'
F = 'Derivering av trigonometriska funktioner'
SIN = "Derivatan av sinus: \\(D\\,\\sin x=\\cos x\\)"
COS = "Derivatan av cosinus: \\(D\\,\\cos x=-\\sin x\\)"
KEDJA = "Inre derivata: \\(D\\,\\sin kx=k\\cos kx\\) och \\(D\\,\\cos kx=-k\\sin kx\\)"
PI = math.pi

nara(-3 * math.sin(PI / 2), -3)
nara(3 * math.cos(3 * PI / 6) - 2 * math.sin(2 * PI / 6), -math.sqrt(3))
for x in (PI / 6, 5 * PI / 6):
    nara(1 - 2 * math.sin(x), 0)
HJUL = 3.6 * math.sin(1.0)
nara(HJUL, 3.029, 0.001)
assert [math.cos(x) < 0 for x in (PI / 4, PI / 2, 3 * PI / 4, 7 * PI / 4)] == [False, False, True, False]


# ------------------------------------------------------------------ figurer
SIN2 = lambda x: math.sin(x) if x <= 2 * PI + 0.01 else None  # noqa: E731
XT = [(PI / 2, 'π/2'), (PI, 'π'), (3 * PI / 2, '3π/2'), (2 * PI, '2π')]


def fig_punkter():
    pkt = [(PI / 4, 'A', 0, -10), (PI / 2, 'B', 0, -10), (3 * PI / 4, 'C', 4, -10), (7 * PI / 4, 'D', 0, 22)]

    def extra(X, Y):
        s = ''
        for x, n, dx, dy in pkt:
            s += f'<circle cx="{X(x):.1f}" cy="{Y(math.sin(x)):.1f}" r="5" fill="{ROD}"/>' + text(X(x) + dx, Y(math.sin(x)) + dy, n, 15, 'middle', ROD, True)
        return s + text(X(5.6), Y(0.75), 'y = sin x', 14, 'middle', BLA, True)
    return graf(400, 220, 0, 6.6, -1.4, 1.5, [(SIN2, BLA)], XT, [(-1, '−1'), (1, '1')],
                etikett='Grafen till y = sin x från 0 till 2π med fyra punkter: A vid π/4, B vid π/2, C vid 3π/4 och D vid 7π/4.', extra=extra)


def fig_tangent():
    def extra(X, Y):
        return (f'<circle cx="{X(PI):.1f}" cy="{Y(0):.1f}" r="5" fill="{ROD}"/>' + text(X(PI) + 8, Y(0) - 10, '(π, 0)', 14, 'start', ROD, True)
                + text(X(5.0), Y(1.15), 'y = sin x', 14, 'middle', BLA, True))
    tang = lambda x: -(x - PI) if -1.6 <= -(x - PI) <= 1.6 else None  # noqa: E731
    return graf(400, 230, 0, 6.6, -1.6, 1.6, [(SIN2, BLA), (tang, ROD)], XT, [(-1, '−1'), (1, '1')],
                etikett='Grafen till y = sin x och tangenten i punkten (π, 0), ritad i rött.', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('punkten där derivatan är negativ', F,
      '<p>Figuren visar grafen till \\(y=\\sin x\\) och fyra punkter A–D.</p>{FIG}<p>I vilken av punkterna är derivatan negativ?</p>',
      Alt([('C', True, 'Grafen lutar nedåt där, och \\(\\cos\\frac{3\\pi}4&lt;0\\).'),
           ('A', False, 'Grafen lutar uppåt i A, och \\(\\cos\\frac\\pi4&gt;0\\).'),
           ('B', False, 'B är en maxpunkt. Där är derivatan 0, inte negativ.'),
           ('D', False, 'Grafen är på väg uppåt mot \\(2\\pi\\) i D, och \\(\\cos\\frac{7\\pi}4&gt;0\\).')]),
      [S(SIN, P('Derivatan är negativ där grafen lutar nedåt, alltså där \\(\\cos x&lt;0\\).')),
       S('Avläs grafen', P('Mellan maxpunkten \\(x=\\frac\\pi2\\) och minpunkten \\(x=\\frac{3\\pi}2\\) lutar grafen nedåt. Bara C ligger där.'))],
      'Punkten C.', 'Var lutar grafen nedåt?', 1,
      fig_punkter(), raknare=False, formaga=('begrepp',)),
    U('f′(π/2) för 3 cos x', F,
      "<p>Funktionen \\(f\\) ges av \\(f(x)=3\\cos x\\).</p><p>Bestäm \\(f'\\!\\left(\\dfrac\\pi2\\right)\\).</p>",
      Num(-3),
      [S(COS, M("f'(x)=-3\\sin x")),
       S('Sätt in \\(x=\\dfrac\\pi2\\)', M("f'\\!\\left(\\frac\\pi2\\right)=-3\\sin\\frac\\pi2=-3\\cdot1=-3"))],
      "\\(f'\\!\\left(\\dfrac\\pi2\\right)=-3\\).", 'Derivera först. Vad är \\(\\sin\\frac\\pi2\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('vilken funktion som har en given derivata', F,
      "<p>Vilken av funktionerna har derivatan \\(f'(x)=\\cos x-\\sin x\\)?</p>",
      Alt([('\\(f(x)=\\sin x+\\cos x\\)', True, 'Derivatan blir \\(\\cos x-\\sin x\\).'),
           ('\\(f(x)=\\sin x-\\cos x\\)', False, 'Derivatan blir \\(\\cos x+\\sin x\\).'),
           ('\\(f(x)=-\\sin x+\\cos x\\)', False, 'Derivatan blir \\(-\\cos x-\\sin x\\).'),
           ('\\(f(x)=\\cos x-\\sin x\\)', False, 'Det är derivatan själv. Dess derivata är \\(-\\sin x-\\cos x\\).')]),
      [S(SIN + ' och ' + COS, P('Derivera varje alternativ och jämför.')),
       S('Derivera \\(\\sin x+\\cos x\\)', M("D(\\sin x+\\cos x)=\\cos x+(-\\sin x)"), M("=\\cos x-\\sin x"))],
      '\\(f(x)=\\sin x+\\cos x\\).', 'Derivera alternativen. Tänk på tecknet när du deriverar \\(\\cos x\\).', 1,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('hur snabbt tidvattnet stiger', F,
      '<p>Vattennivån i en hamn varierar med tidvattnet. Nivån över medelvattenståndet är</p><p>\\[h(t)=1{,}2\\sin(0{,}5t)\\]</p>'
      '<p>meter, där \\(t\\) är tiden i timmar efter midnatt.</p><p>Hur snabbt stiger vattnet vid midnatt?</p>',
      Num(0.6, 'm/h'),
      [S(KEDJA, M("h'(t)=1{,}2\\cdot0{,}5\\cos(0{,}5t)=0{,}6\\cos(0{,}5t)")),
       S('Sätt in \\(t=0\\)', M("h'(0)=0{,}6\\cos0=0{,}6"), P('Vid midnatt stiger vattnet med 0,6 m per timme.'))],
      'Vattnet stiger med 0,6 m/h vid midnatt.', 'Förändringshastigheten är derivatan. Glöm inte den inre derivatan 0,5.', 1,
      None, raknare=False, formaga=('procedur', 'modellering'), kg='Svara i m/h.'),
    U('tangenten till sin x i x = π', F,
      '<p>Figuren visar grafen till \\(y=\\sin x\\) och tangenten i punkten \\((\\pi,\\ 0)\\).</p>{FIG}<p>Bestäm tangentens ekvation.</p>',
      Expr('y=-x+pi'),
      [S(SIN, P('Tangentens lutning är derivatan i \\(x=\\pi\\).'), M("k=\\cos\\pi=-1")),
       S('Enpunktsformen: \\(y-y_1=k(x-x_1)\\)', M('y-0=-1\\cdot(x-\\pi)'), M('y=-x+\\pi'))],
      'Tangentens ekvation är \\(y=-x+\\pi\\).', 'Räkna ut lutningen med derivatan i \\(x=\\pi\\).', 2,
      fig_tangent(), raknare=False, formaga=('procedur',), kg='Skriv ekvationen som y = kx + m. Skriv pi för π.'),
    U('f′(π/6) med inre derivata', F,
      "<p>Funktionen \\(f\\) ges av \\(f(x)=\\sin3x+\\cos2x\\).</p><p>Bestäm \\(f'\\!\\left(\\dfrac\\pi6\\right)\\) exakt.</p>",
      Expr('-sqrt(3)'),
      [S(KEDJA, M("f'(x)=3\\cos3x-2\\sin2x")),
       S('Sätt in \\(x=\\dfrac\\pi6\\)', M("f'\\!\\left(\\frac\\pi6\\right)=3\\cos\\frac\\pi2-2\\sin\\frac\\pi3")),
       S('Exakta värden', M('=3\\cdot0-2\\cdot\\frac{\\sqrt3}{2}=-\\sqrt3'))],
      "\\(f'\\!\\left(\\dfrac\\pi6\\right)=-\\sqrt3\\).", 'Derivera varje term med sin inre derivata. Vad blir \\(3\\cdot\\frac\\pi6\\)?', 2,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt. Skriv sqrt(3) för √3.'),
    U('var x + 2 cos x har derivatan noll', F,
      "<p>Funktionen \\(f\\) ges av \\(f(x)=x+2\\cos x\\).</p><p>För vilka \\(x\\) i intervallet \\(0\\le x\\le\\pi\\) är \\(f'(x)=0\\)?</p>",
      Mangd([Expr('pi/6'), Expr('5*pi/6')], ['x', 'x']),
      [S(COS, M("f'(x)=1-2\\sin x")),
       S("Lös \\(f'(x)=0\\)", M('1-2\\sin x=0\\ \\Rightarrow\\ \\sin x=\\frac12')),
       S('Båda lösningarna i intervallet', P('Enhetscirkeln ger en lösning i första och en i andra kvadranten.'), M('x=\\frac\\pi6\\quad\\text{eller}\\quad x=\\pi-\\frac\\pi6=\\frac{5\\pi}6'))],
      '\\(x=\\dfrac\\pi6\\) och \\(x=\\dfrac{5\\pi}6\\).', "Derivera och lös ekvationen \\(f'(x)=0\\). Det finns två lösningar.", 2,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt i radianer. Skriv pi för π och en lösning i varje fält.'),
    U('hur snabbt en gondol i ett pariserhjul stiger', F,
      '<p>En gondol i ett pariserhjul befinner sig på höjden</p><p>\\[h(t)=20-18\\cos(0{,}2t)\\]</p><p>meter över marken, där \\(t\\) är tiden i sekunder.</p>'
      '<p>Hur snabbt stiger gondolen när \\(t=5\\) s?</p>',
      Num(HJUL, 'm/s', 0.006),
      [S(KEDJA, M("h'(t)=-18\\cdot(-0{,}2\\sin(0{,}2t))"), M("=3{,}6\\sin(0{,}2t)")),
       S('Sätt in \\(t=5\\) (räknaren i radianer)', M("h'(5)=3{,}6\\sin1\\approx3{,}6\\cdot0{,}841\\approx3{,}03"))],
      'Gondolen stiger med ungefär 3,03 m/s.', 'Derivera höjden. Ställ räknaren i radianer.', 2,
      None, raknare=True, formaga=('procedur', 'modellering'), kg='Svara i m/s med två decimaler.'),
]
