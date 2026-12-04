"""Ma4, Integraler och areor. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade mest ”Bestäm arean mellan kurvan och x-axeln” och parameterproblem på nivå 3. Här: välja integralen till
ett skuggat område (flerval), arean under x² + 1, arean när integralen är negativ, integralens värde jämfört med
arean för en linje som byter tecken, en rabatt under en parabel, gränsen a när arean är given, arean under 2/x och
arean under sin x + 1.
"""
import math

from .figurer import BLA, INK, text
from .hjalp import Alt, Flera, M, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402
from .ma4_areor_mellan_kurvor import integral, med_skugga

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 4, ['2c'], 'integraler_areor'
IDPREFIX = 3  # området ligger i kapitel 4 men har id:n 3.x
AX = 'Area mot x-axeln med integral'
PAR = 'Parameterproblem med area och integral'
AREA = 'Arean under en positiv funktion: \\(A=\\int_a^b f(x)\\,dx\\)'
FTS = 'Integralkalkylens huvudsats: \\(\\int_a^b f(x)\\,dx=F(b)-F(a)\\)'

nara(integral(lambda x: x * x + 1, 0, 3), 12, 1e-6)
nara(integral(lambda x: 4 / 3 * (x - 1) * (x - 4), 1, 4), -6, 1e-6)
nara(integral(lambda x: 6 - 2 * x, 0, 5), 5, 1e-6)
nara(integral(lambda x: abs(6 - 2 * x), 0, 5), 13, 1e-5)
nara(integral(lambda x: 0.5 * (6 * x - x * x), 0, 6), 18, 1e-6)
nara(integral(lambda x: 3 * x * x, 0, 5), 125, 1e-5)
nara(integral(lambda x: 2 / x, 1, 5), 2 * math.log(5), 1e-6)
nara(integral(lambda x: math.sin(x) + 1, 0, math.pi), math.pi + 2, 1e-6)


def F1(x):
    return 0.25 * x * x - x + 3


# ------------------------------------------------------------------ figurer
def fig_valj():
    def extra(X, Y):
        return text(X(4.9), Y(F1(4.9)) - 10, 'y = f(x)', 14, 'end', BLA, True)
    return med_skugga(400, 230, 0, 5.4, 0, 5, [(F1, BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], F1, lambda x: 0, 1, 4,
                      'Grafen till y = f(x). Området mellan grafen och x-axeln från x = 1 till x = 4 är skuggat.', extra2=extra)


def fig_parabel():
    def extra(X, Y):
        return text(X(2.2), Y(9.2), 'y = x² + 1', 14, 'end', BLA, True)
    return med_skugga(360, 260, 0, 3.6, 0, 11.5, [(lambda x: x * x + 1 if x <= 3.2 else None, BLA)], [(1, '1'), (2, '2'), (3, '3')],
                      [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')], lambda x: x * x + 1, lambda x: 0, 0, 3,
                      'Grafen till y = x² + 1. Området mellan grafen och x-axeln från x = 0 till x = 3 är skuggat.', extra2=extra)


def fig_negativ():
    f = lambda x: 4 / 3 * (x - 1) * (x - 4)  # noqa: E731
    def extra(X, Y):
        return text(X(5.15), Y(-1.2), 'y = f(x)', 14, 'end', BLA, True)
    return med_skugga(380, 230, 0, 5.2, -3.6, 3.2, [(lambda x: f(x) if f(x) < 3.2 else None, BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      [(-3, '−3'), (-2, '−2'), (-1, '−1'), (1, '1'), (2, '2'), (3, '3')], f, lambda x: 0, 1, 4,
                      'Grafen till y = f(x) ligger under x-axeln mellan x = 1 och x = 4. Området mellan grafen och x-axeln där är skuggat.', extra2=extra)


def fig_linje():
    def extra(X, Y):
        return text(X(0.4), Y(6.6), 'y = 6 − 2x', 14, 'start', BLA, True)
    return med_skugga(380, 250, 0, 5.6, -4.8, 7.2, [(lambda x: 6 - 2 * x, BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      [(-4, '−4'), (-2, '−2'), (2, '2'), (4, '4'), (6, '6')], lambda x: 6 - 2 * x, lambda x: 0, 0, 5,
                      'Linjen y = 6 − 2x från x = 0 till x = 5. Området mellan linjen och x-axeln är skuggat, ovanför axeln till x = 3 och under axeln från x = 3 till 5.',
                      extra2=extra)


def fig_rabatt():
    f = lambda x: 0.5 * (6 * x - x * x)  # noqa: E731
    def extra(X, Y):
        return text(X(3), Y(2), 'rabatt', 14, 'middle', INK, True)
    return med_skugga(380, 200, -0.4, 6.6, 0, 5.2, [(lambda x: f(x) if 0 <= x <= 6 else None, BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5'), (6, '6')],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], f, lambda x: 0, 0, 6,
                      'En rabatt mellan x-axeln och kurvan y = 0,5(6x − x²) från x = 0 till x = 6. Längderna är i meter.',
                      xnamn='x (m)', ynamn='y (m)', extra2=extra, marg=(44, 34, 24, 34))


def fig_sin():
    def extra(X, Y):
        return text(X(math.pi) - 2, Y(2.3), 'y = sin x + 1', 14, 'end', BLA, True)
    return med_skugga(380, 210, 0, 3.6, 0, 2.6, [(lambda x: math.sin(x) + 1, BLA)], [(math.pi / 2, 'π/2'), (math.pi, 'π')],
                      [(1, '1'), (2, '2')], lambda x: math.sin(x) + 1, lambda x: 0, 0, math.pi,
                      'Grafen till y = sin x + 1. Området mellan grafen och x-axeln från x = 0 till x = π är skuggat.', extra2=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('välj integralen till ett skuggat område', AX,
      '<p>Figuren visar grafen till \\(y=f(x)\\).</p>{FIG}<p>Vilket uttryck ger det skuggade områdets area?</p>',
      Alt([('\\(\\displaystyle\\int_1^4 f(x)\\,dx\\)', True, 'Området börjar vid \\(x=1\\) och slutar vid \\(x=4\\), och \\(f(x)\\) är positiv där.'),
           ('\\(\\displaystyle\\int_0^4 f(x)\\,dx\\)', False, 'Integralen tar med området från \\(x=0\\) till \\(x=1\\), som inte är skuggat.'),
           ('\\(\\displaystyle\\int_4^1 f(x)\\,dx\\)', False, 'Med gränserna i omvänd ordning blir värdet negativt.'),
           ('\\(f(4)-f(1)\\)', False, 'Det är skillnaden mellan två funktionsvärden, inte en area. Arean är \\(F(4)-F(1)\\), där \\(F\\) är en primitiv funktion.')]),
      [S(AREA, P('Undre gränsen \\(a\\) är där området börjar och övre gränsen \\(b\\) är där det slutar.')),
       S('Läs av gränserna i figuren', P('Det skuggade området går från \\(x=1\\) till \\(x=4\\), och grafen ligger ovanför x-axeln.'),
         M('A=\\int_1^4 f(x)\\,dx'))],
      '\\(\\displaystyle\\int_1^4 f(x)\\,dx\\)', 'Var börjar och slutar det skuggade området?', 1,
      fig_valj(), raknare=False, formaga=('begrepp',)),
    U('arean under x² + 1', AX,
      '<p>Beräkna arean av det skuggade området mellan kurvan \\(y=x^2+1\\) och x-axeln.</p>{FIG}',
      Num(12),
      [S(AREA, M('A=\\int_0^3(x^2+1)\\,dx')),
       S('Primitiv funktion: \\(F(x)=\\dfrac{x^3}{3}+x\\)', M('A=\\left[\\frac{x^3}{3}+x\\right]_0^3')),
       S(FTS, M('A=\\left(\\frac{27}{3}+3\\right)-0=12'))],
      'Arean är 12 areaenheter.', 'Läs av gränserna i figuren och bestäm en primitiv funktion till \\(x^2+1\\).', 1,
      fig_parabel(), raknare=False, formaga=('procedur',)),
    U('arean när integralen är negativ', AX,
      '<p>Grafen till \\(y=f(x)\\) ligger under x-axeln mellan \\(x=1\\) och \\(x=4\\), och</p>'
      '<p>\\[\\int_1^4 f(x)\\,dx=-6.\\]</p>{FIG}<p>Hur stor är det skuggade områdets area?</p>',
      Num(6),
      [S('Integralen räknar område under x-axeln som negativt', P('Arean är alltid positiv, men integralen blir negativ när \\(f(x)&lt;0\\).')),
       S('Arean är integralens belopp', M('A=\\left|\\int_1^4 f(x)\\,dx\\right|=|-6|=6'))],
      'Arean är 6 areaenheter.', 'Kan en area vara negativ?', 1,
      fig_negativ(), raknare=False, formaga=('begrepp',)),
    U('integralens värde och arean för en linje som byter tecken', AX,
      '<p>Linjen \\(y=6-2x\\) skär x-axeln i \\(x=3\\).</p>{FIG}'
      '<p>Bestäm</p><p>a) integralen \\(\\displaystyle\\int_0^5(6-2x)\\,dx\\)</p><p>b) den skuggade arean.</p>',
      Flera([Num(5), Num(13)], ['integral', 'area']),
      [S(FTS, M('\\int_0^5(6-2x)\\,dx=\\big[6x-x^2\\big]_0^5'), M('=30-25=5')),
       S('Dela upp arean vid nollstället \\(x=3\\)', M('\\int_0^3(6-2x)\\,dx=\\big[6x-x^2\\big]_0^3=18-9=9'),
         M('\\int_3^5(6-2x)\\,dx=(30-25)-(18-9)'), M('=5-9=-4')),
       S('Området under x-axeln räknas med plustecken i arean', M('A=9+|-4|=13'),
         P('Kontroll med trianglar: \\(\\frac{3\\cdot6}{2}+\\frac{2\\cdot4}{2}=9+4=13\\).'))],
      'a) Integralen är 5. b) Arean är 13 areaenheter.', 'Var är linjen positiv och var är den negativ?', 2,
      fig_linje(), raknare=False, formaga=('procedur', 'begrepp')),
    U('en rabatt under en parabel', AX,
      '<p>En rabatt i en park begränsas av en rak kant längs x-axeln och en krökt kant som följer kurvan</p>'
      '<p>\\[y=0{,}5(6x-x^2),\\]</p><p>där \\(x\\) och \\(y\\) är i meter.</p>{FIG}<p>Hur stor är rabattens area?</p>',
      Num(18, 'm²'),
      [S('Kurvan skär x-axeln där \\(0{,}5x(6-x)=0\\)', M('x=0\\quad\\text{eller}\\quad x=6')),
       S(AREA, M('A=\\int_0^6(3x-0{,}5x^2)\\,dx=\\left[\\frac{3x^2}{2}-\\frac{x^3}{6}\\right]_0^6')),
       S(FTS, M('A=\\frac{3\\cdot36}{2}-\\frac{216}{6}=54-36=18'))],
      'Rabattens area är 18 m².', 'Var skär kurvan x-axeln? Det är integrationsgränserna.', 2,
      fig_rabatt(), raknare=False, formaga=('procedur', 'modellering')),
    U('övre gränsen när arean är given', PAR,
      '<p>Arean mellan kurvan \\(y=3x^2\\), x-axeln och linjen \\(x=a\\), där \\(a&gt;0\\), är 125 areaenheter.</p><p>Bestäm \\(a\\).</p>',
      Num(5),
      [S(AREA, M('\\int_0^a3x^2\\,dx=\\big[x^3\\big]_0^a=a^3')),
       S('Arean ska vara 125', M('a^3=125\\ \\Rightarrow\\ a=\\sqrt[3]{125}=5'))],
      '\\(a=5\\).', 'Teckna arean som en integral med \\(a\\) som övre gräns.', 2,
      None, raknare=False, formaga=('procedur', 'problemlösning')),
    U('arean under 2/x', AX,
      '<p>Bestäm arean mellan kurvan \\(y=\\dfrac2x\\), x-axeln och linjerna \\(x=1\\) och \\(x=5\\).</p>',
      Expr('2*ln(5)'),
      [S('Primitiv funktion: \\(\\displaystyle\\int\\frac1x\\,dx=\\ln|x|+C\\)', M('F(x)=2\\ln x\\quad\\text{när }x&gt;0')),
       S(FTS, M('A=\\big[2\\ln x\\big]_1^5=2\\ln5-2\\ln1=2\\ln5'), P('\\(2\\ln5\\approx3{,}22\\)'))],
      'Arean är \\(2\\ln5\\approx3{,}22\\) areaenheter.', 'Vilken funktion har derivatan \\(\\dfrac1x\\)?', 2,
      None, raknare=False, formaga=('procedur',), kg='Svara exakt.'),
    U('arean under sin x + 1', AX,
      '<p>Beräkna arean av det skuggade området mellan kurvan \\(y=\\sin x+1\\) och x-axeln.</p>{FIG}',
      Expr('pi+2'),
      [S(AREA, M('A=\\int_0^{\\pi}(\\sin x+1)\\,dx')),
       S('Primitiv funktion: \\(F(x)=-\\cos x+x\\)', M('A=\\big[-\\cos x+x\\big]_0^{\\pi}')),
       S(FTS, M('A=(-\\cos\\pi+\\pi)-(-\\cos0+0)'), M('=(1+\\pi)-(-1)=\\pi+2'), P('\\(\\pi+2\\approx5{,}14\\)'))],
      'Arean är \\(\\pi+2\\approx5{,}14\\) areaenheter.', 'Läs av gränserna i figuren. Vilken funktion har derivatan \\(\\sin x\\)?', 2,
      fig_sin(), raknare=False, formaga=('procedur',), kg='Svara exakt.'),
]
