"""Ma4, Sneda asymptoter. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade mest ”Bestäm den sneda asymptoten” med polynomdivision. Här: läsa av båda asymptoterna när funktionen
redan är uppdelad, den lodräta asymptoten ensam, dela term för term med x, polynomdivision med figur, negativ
ledande koefficient, resten c i f(x) = kx + m + c/(x + 1), omkretsen av en inhägnad med given area och en funktion
vars gradskillnad är två (flerval).
"""
from .figurer import BLA, INK, graf, linje, svg, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'sneda_asymptoter'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
POL = 'Asymptoter med polynomdivision'
TOLKA = 'Tolka sneda asymptoter i grafer och tillämpningar'
SNED = 'Sned asymptot: \\(y=kx+m\\) om \\(f(x)-(kx+m)\\to0\\) när \\(x\\to\\pm\\infty\\)'
DIV = 'Polynomdivision: \\(f(x)=kx+m+\\dfrac{r}{x-a}\\)'


def kvot(t, a):
    """Dividera polynomet t (koefficienter, högsta grad först) med (x − a). Ger (kvot, rest)."""
    k = [t[0]]
    for c in t[1:]:
        k.append(c + a * k[-1])
    return k[:-1], k[-1]


assert kvot([1, -5, 9], 2) == ([1, -3], 3)
assert kvot([-2, 0, 3], -1) == ([-2, 2], 1)
assert kvot([2, 3, 6], -1) == ([2, 1], 5)
assert kvot([1, 0, 0, 1], 1) == ([1, 1, 1], 2)
for x in (3.0, 7.5, 40.0):
    nara((4 * x * x - 3 * x + 2) / x - (4 * x - 3), 2 / x)
    nara((x * x + 3) / (x + 5), x - 5 + 28 / (x + 5))


def f_d(x):
    return (x * x - 5 * x + 9) / (x - 2)


# ------------------------------------------------------------------ figurer
def fig_division():
    def k(x):
        if abs(x - 2) < 0.05:
            return None
        y = f_d(x)
        return y if -7 <= y <= 9 else None

    def extra(X, Y):
        return text(X(5.6), Y(6.4), 'y = f(x)', 14, 'end', BLA, True)
    return graf(380, 270, -3, 7, -7, 9, [(k, BLA)], [(-2, '−2'), (2, '2'), (4, '4'), (6, '6')],
                [(-6, '−6'), (-4, '−4'), (-2, '−2'), (2, '2'), (4, '4'), (6, '6'), (8, '8')],
                etikett='Grafen till f(x) = (x² − 5x + 9)/(x − 2). Grafen har två grenar på var sin sida om x = 2.', extra=extra)


def fig_hage():
    x0, y0, b, h = 90, 46, 220, 110
    r = (f'<rect x="{x0}" y="{y0}" width="{b}" height="{h}" fill="#e6f1e3" stroke="{INK}" stroke-width="2.5"/>'
         + text(x0 + b / 2, y0 + h / 2 + 6, 'area 50 m²', 16, 'middle', INK, True)
         + text(x0 + b / 2, y0 + h + 24, 'x', 16, 'middle', BLA, True)
         + text(x0 + b + 12, y0 + h / 2 + 6, '50/x', 16, 'start', BLA, True)
         + linje((x0, y0 - 12), (x0 + b, y0 - 12), BLA, 1.4) + text(x0 + b / 2, y0 - 18, 'staket runt hela hagen', 13, 'middle', BLA))
    return svg(400, 200, 'En rektangulär hage med arean 50 kvadratmeter. Ena sidan är x meter och den andra 50/x meter.', r)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('båda asymptoterna när funktionen redan är uppdelad', POL,
      '<p>Funktionen \\(f\\) ges av</p><p>\\[f(x)=3x-2+\\frac{6}{x+4}.\\]</p><p>Bestäm grafens sneda och lodräta asymptot.</p>',
      Flera([Expr('y=3x-2'), Expr('x=-4')], ['sned asymptot', 'lodrät asymptot']),
      [S(SNED, P('När \\(x\\) blir mycket stort eller mycket negativt går \\(\\dfrac{6}{x+4}\\) mot 0.'), M('y=3x-2')),
       S('Lodrät asymptot där nämnaren är noll', M('x+4=0\\ \\Rightarrow\\ x=-4'),
         P('Täljaren är 6 och inte 0 där, så \\(f(x)\\) växer obegränsat nära \\(x=-4\\).'))],
      'Sned asymptot \\(y=3x-2\\), lodrät asymptot \\(x=-4\\).', 'Vilken del av \\(f(x)\\) går mot 0 när \\(x\\) blir stort?', 1,
      None, raknare=False, formaga=('begrepp',), kg='Skriv asymptoterna som y = … och x = ….'),
    U('den lodräta asymptoten', POL,
      '<p>Funktionen \\(f(x)=\\dfrac{x^2+3}{x+5}\\) har en lodrät asymptot.</p><p>Bestäm den lodräta asymptoten.</p>',
      Expr('x=-5'),
      [S('Lodrät asymptot där nämnaren är noll men inte täljaren', M('x+5=0\\ \\Rightarrow\\ x=-5')),
       S('Kontrollera täljaren', M('(-5)^2+3=28\\ne0'), P('Nämnaren går mot 0 medan täljaren går mot 28, så \\(|f(x)|\\) blir obegränsat stort.'))],
      'Den lodräta asymptoten är \\(x=-5\\).', 'För vilket \\(x\\) är nämnaren noll?', 1,
      None, raknare=False, formaga=('begrepp',), kg='Skriv asymptoten som x = ….'),
    U('dela varje term med x', POL,
      '<p>Bestäm den sneda asymptoten till</p><p>\\[f(x)=\\frac{4x^2-3x+2}{x}.\\]</p>',
      Expr('y=4x-3'),
      [S('Dela varje term i täljaren med \\(x\\)', M('f(x)=\\frac{4x^2}{x}-\\frac{3x}{x}+\\frac2x=4x-3+\\frac2x')),
       S(SNED, P('\\(\\dfrac2x\\to0\\) när \\(x\\to\\pm\\infty\\).'), M('y=4x-3'))],
      'Den sneda asymptoten är \\(y=4x-3\\).', 'Skriv \\(f(x)\\) som tre bråk med nämnaren \\(x\\).', 1,
      None, raknare=False, formaga=('procedur',), kg='Skriv asymptoten som y = ….'),
    U('polynomdivision med figur', POL,
      '<p>Figuren visar grafen till</p><p>\\[f(x)=\\frac{x^2-5x+9}{x-2}.\\]</p>{FIG}<p>Bestäm grafens sneda asymptot.</p>',
      Expr('y=x-3'),
      [S(DIV, P('Dela \\(x^2-5x+9\\) med \\(x-2\\).'), M('x^2-5x+9=(x-2)(x-3)+3')),
       S('Kontrollera genom att multiplicera ut', M('(x-2)(x-3)+3=x^2-5x+6+3'), M('=x^2-5x+9')),
       S(SNED, M('f(x)=x-3+\\frac{3}{x-2}'), P('Bråket går mot 0 när \\(x\\) blir stort, så asymptoten är \\(y=x-3\\).'))],
      'Den sneda asymptoten är \\(y=x-3\\).', 'Skriv täljaren som \\((x-2)(x+c)+r\\). Vilka tal är \\(c\\) och \\(r\\)?', 2,
      fig_division(), raknare=False, formaga=('procedur',), kg='Skriv asymptoten som y = ….'),
    U('negativ ledande koefficient', POL,
      '<p>Bestäm den sneda asymptoten till</p><p>\\[f(x)=\\frac{3-2x^2}{x+1}.\\]</p>',
      Expr('y=-2x+2'),
      [S(DIV, P('Ordna täljaren efter fallande grad: \\(-2x^2+3\\). Dela med \\(x+1\\).'), M('-2x^2+3=(x+1)(-2x+2)+1')),
       S('Kontrollera genom att multiplicera ut', M('(x+1)(-2x+2)=-2x^2+2x-2x+2=-2x^2+2'), M('-2x^2+2+1=-2x^2+3')),
       S(SNED, M('f(x)=-2x+2+\\frac{1}{x+1}'), M('y=-2x+2'))],
      'Den sneda asymptoten är \\(y=-2x+2\\).', 'Skriv täljaren som \\(-2x^2+0x+3\\) innan du dividerar.', 2,
      None, raknare=False, formaga=('procedur',), kg='Skriv asymptoten som y = ….'),
    U('resten c i kx + m + c/(x + 1)', POL,
      '<p>Funktionen \\(f(x)=\\dfrac{2x^2+3x+6}{x+1}\\) kan skrivas</p><p>\\[f(x)=2x+1+\\frac{c}{x+1}.\\]</p><p>Bestäm konstanten \\(c\\).</p>',
      Num(5),
      [S('Skriv om till samma nämnare', M('2x+1+\\frac{c}{x+1}=\\frac{(2x+1)(x+1)+c}{x+1}')),
       S('Multiplicera ut och jämför täljarna', M('(2x+1)(x+1)+c=2x^2+3x+1+c'), M('1+c=6\\ \\Rightarrow\\ c=5'))],
      '\\(c=5\\).', 'Multiplicera ut \\((2x+1)(x+1)\\) och jämför med täljaren.', 2,
      None, raknare=False, formaga=('procedur', 'problemlösning')),
    U('omkretsen av en hage med arean 50 m²', TOLKA,
      '<p>En rektangulär hage ska ha arean 50 m². Ena sidan är \\(x\\) meter.</p>{FIG}'
      '<p>Omkretsen \\(O(x)\\) är staketets längd i meter. Bestäm den sneda asymptoten till grafen för \\(O\\).</p>',
      Expr('y=2x'),
      [S('Teckna omkretsen', P('Den andra sidan är \\(\\dfrac{50}{x}\\) meter.'), M('O(x)=2x+2\\cdot\\frac{50}{x}=2x+\\frac{100}{x}')),
       S(SNED, P('\\(\\dfrac{100}{x}\\to0\\) när \\(x\\) blir stort.'), M('y=2x')),
       S('Tolkning', P('En mycket lång och smal hage behöver ungefär \\(2x\\) meter staket, eftersom de korta sidorna nästan inte bidrar.'))],
      'Den sneda asymptoten är \\(y=2x\\).', 'Teckna först omkretsen som en funktion av \\(x\\).', 2,
      fig_hage(), raknare=False, formaga=('modellering', 'procedur'), kg='Skriv asymptoten som y = ….'),
    U('gradskillnad två ger ingen sned asymptot', TOLKA,
      '<p>Elsa säger att \\(f(x)=\\dfrac{x^3+1}{x-1}\\) har en sned asymptot, eftersom täljaren har högre grad än nämnaren.</p>'
      '<p>Har Elsa rätt?</p>',
      Alt([('Nej. Kvoten blir \\(x^2+x+1\\) plus en rest, så grafen närmar sig en parabel och inte en rät linje.', True,
            'En sned asymptot kräver att täljarens grad är exakt ett högre än nämnarens.'),
           ('Ja. Asymptoten är \\(y=x^2+x+1\\).', False, 'Det är en parabel. En asymptot \\(y=kx+m\\) är en rät linje.'),
           ('Ja. Asymptoten är \\(y=x+1\\).', False, 'Skillnaden \\(f(x)-(x+1)\\) växer obegränsat, så grafen närmar sig inte linjen.'),
           ('Nej. Funktionen har bara den lodräta asymptoten \\(x=-1\\).', False, 'Nämnaren är noll när \\(x=1\\), inte \\(x=-1\\).')]),
      [S('Polynomdivision', M('x^3+1=(x-1)(x^2+x+1)+2'), M('f(x)=x^2+x+1+\\frac{2}{x-1}')),
       S(SNED, P('För stora \\(x\\) närmar sig grafen parabeln \\(y=x^2+x+1\\). Ingen rät linje \\(y=kx+m\\) kommer nära grafen, så det finns ingen sned asymptot.')),
       S('Gradskillnaden avgör', P('Täljaren har grad 3 och nämnaren grad 1. En sned asymptot kräver gradskillnaden 1.'))],
      'Nej, grafen närmar sig en parabel. Det finns ingen sned asymptot.', 'Vad blir kvoten när du delar \\(x^3+1\\) med \\(x-1\\)?', 2,
      None, raknare=False, formaga=('begrepp', 'resonemang')),
]
