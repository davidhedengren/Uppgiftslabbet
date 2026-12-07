"""Ma4, formler för dubbla vinkeln. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade mest ”Förenkla …”, ”Visa att …” och ”sin v är givet, bestäm cos 2v”. Här: vilket uttryck som är lika med
\\(\\cos2x\\) (flerval), ett motexempel till \\(\\sin2x=2\\sin x\\) (flerval), kvoten \\(\\sin80^\\circ/\\sin40^\\circ\\)
(flerval), vinkeln i en romb (figur), en punkt på enhetscirkeln med dubbla vinkeln (figur), det längsta kastet,
arean av ett tält (figur), vilken graf som är \\(y=1-2\\sin^2x\\) (graf), \\(\\sin2x\\) när \\(\\sin x\\cos x\\) är
känd och \\((\\sin x+\\cos x)^2\\).
"""
import math

from .figurer import BLA, GRON, INK, ROD, graf, linje, mitt_etikett, ratvinkel, svg, text, vinkelbage
from .hjalp import Alt, Flera, Grad, M, Num, P, S, U, cosd, nara, sind
from .ma3c_trig_ekvationer import CX, CY, R, axlar, bage, pkt, strale
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 1, ['2c'], 'dubbla_vinkeln'
VISA = 'Visa och förenkla med formler för dubbla vinkeln'
ANV = 'Använda formler för dubbla vinkeln'
SIN2 = 'Dubbla vinkeln för sinus: \\(\\sin2x=2\\sin x\\cos x\\)'
COS2 = 'Dubbla vinkeln för cosinus: \\(\\cos2x=\\cos^2x-\\sin^2x\\)'

# ------------------------------------------------------------------ kontroller
for x in (0, 17, 90, 200):
    nara(cosd(2 * x), 1 - 2 * sind(x) ** 2)
assert [x for x in (0, 90, 180, 360) if abs(sind(2 * x) - 2 * sind(x)) > 1e-9] == [90]
nara(sind(80) / sind(40), 2 * cosd(40))
V_ROMB = math.degrees(math.atan2(3, 4))
nara(cosd(2 * V_ROMB), 7 / 25)
V_P = math.degrees(math.atan2(0.8, 0.6))
nara(cosd(2 * V_P), -0.28)
nara(sind(2 * V_P), 0.96)
L = [20 * sind(v) * cosd(v) for v in range(1, 90)]
assert max(L) == L[44] and abs(L[44] - 10) < 1e-9  # v = 45°
nara(4 * sind(15) * 2 * cosd(15) / 2, 1)
assert cosd(2 * 90) == -1 and abs(cosd(90)) < 1e-12 and abs(cosd(90) ** 2) < 1e-12  # bara graf C har y = −1 vid 90°
for x in (0, 30, 111):
    nara((sind(x) + cosd(x)) ** 2, 1 + sind(2 * x))


# ------------------------------------------------------------------ figurer
def fig_romb():
    k = 26
    A, C = (52, 128), (52 + 8 * k, 128)
    B, D = (52 + 4 * k, 128 - 3 * k), (52 + 4 * k, 128 + 3 * k)
    inre = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#eef4fc" stroke="{BLA}" stroke-width="2.6"/>'
            + linje(A, C, INK, 1.6, '6 4') + linje(B, D, INK, 1.6, '6 4')
            + vinkelbage(A, 30, -V_ROMB, V_ROMB, None, None, ROD)
            + text(A[0] + 44, A[1] - 9, '2v', 15, 'middle', ROD, True)
            + text(A[0] - 10, A[1] + 5, 'A', 16, 'end', INK, True) + text(B[0], B[1] - 10, 'B', 16, 'middle', INK, True)
            + text(C[0] + 10, C[1] + 5, 'C', 16, 'start', INK, True) + text(D[0], D[1] + 22, 'D', 16, 'middle', INK, True)
            + text(C[0] - 52, C[1] + 18, '8 cm', 14, 'middle', INK, True) + text(B[0] + 8, B[1] + 54, '6 cm', 14, 'start', INK, True))
    return svg(320, 240, 'Romben ABCD med diagonalerna AC = 8 cm, vågrät, och BD = 6 cm, lodrät. Diagonalerna är streckade och '
               'skär varandra i mitten. Vinkeln vid A är markerad med en båge och betecknas 2v.', inre)


def fig_enhet():
    inre = (axlar(False) + text(CX + 122, CY - 6, 'x', 14, 'end', INK) + text(CX + 8, CY - 104, 'y', 14, 'start', INK)
            + text(CX + R + 4, CY + 16, '1', 13, 'start', INK) + strale(V_P, BLA) + bage(V_P, 24, 'v', BLA)
            + linje((CX, CY), (CX + R * cosd(2 * V_P), CY - R * sind(2 * V_P)), ROD, 1.6, '6 4')
            + bage(2 * V_P, 56, None, ROD) + text(CX + 76 * cosd(78), CY - 76 * sind(78) + 5, '2v', 13, 'middle', ROD, True)
            + pkt(V_P, 'P (0,6; 0,8)', BLA) + pkt(2 * V_P, 'Q', ROD, False, -8, -8, 'end'))
    return svg(420, 250, 'Enhetscirkeln. Punkten P = (0,6; 0,8) ligger på cirkeln, och vinkeln från positiva x-axeln till '
               'sträckan OP är v. Punkten Q ligger på cirkeln i andra kvadranten, och vinkeln från positiva x-axeln till den '
               'streckade sträckan OQ är 2v.', inre)


def fig_talt():
    ben, v = 150, 35
    topp = (170, 26)
    va, ho = (topp[0] - ben * sind(v), topp[1] + ben * cosd(v)), (topp[0] + ben * sind(v), topp[1] + ben * cosd(v))
    fot = (topp[0], va[1])
    inre = (linje((30, fot[1]), (310, fot[1]), INK, 2)
            + f'<polygon points="{topp[0]},{topp[1]} {va[0]:.1f},{va[1]:.1f} {ho[0]:.1f},{ho[1]:.1f}" fill="#f3efe4" stroke="{INK}" stroke-width="2.4"/>'
            + linje(topp, fot, INK, 1.4, '6 4') + ratvinkel(fot, 0, 90)
            + vinkelbage(topp, 30, 270 - v, 270, 'v', 48, ROD) + vinkelbage(topp, 36, 270, 270 + v, 'v', 54, ROD)
            + mitt_etikett(topp, va, '2 m', -1, 14) + mitt_etikett(topp, ho, '2 m', 1, 14))
    return svg(340, 200, 'Tältets framsida, en likbent triangel med de lutande sidorna 2 m. En streckad höjd går från toppen '
               'rakt ner till marken och delar toppvinkeln i två vinklar v.', inre)


def fig_grafer():
    def extra(X, Y):
        tal = ''.join(text(X(v), Y(-1.35) + 18, f'{v}°', 13, 'middle', '#4a5b6a') for v in (90, 180, 270, 360))
        return (tal + text(X(215), Y(-1.2) + 5, 'A', 16, 'middle', BLA, True)
                + text(X(232), Y(0.62) + 5, 'B', 16, 'middle', GRON, True)
                + text(X(72), Y(-1.12) + 8, 'C', 16, 'middle', ROD, True))
    return graf(420, 250, 0, 370, -1.35, 1.3, [(cosd, BLA), (lambda x: cosd(x) ** 2, GRON), (lambda x: cosd(2 * x), ROD)],
                [(90, ''), (180, ''), (270, ''), (360, '')], [(-1, '−1'), (1, '1')], marg=(44, 22, 22, 30),
                etikett='Tre grafer för x från 0° till 360°. Graf A (blå) har perioden 360° och går mellan −1 och 1. Graf B (grön) '
                        'har perioden 180° och går mellan 0 och 1. Graf C (röd) har perioden 180° och går mellan −1 och 1, med '
                        'minimipunkter vid 90° och 270°.', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('flerval: vilket uttryck är lika med cos 2x', VISA,
      '<p>Vilket uttryck är lika med \\(\\cos2x\\) för alla \\(x\\)?</p>',
      Alt([('\\(1-2\\sin^2x\\)', True, 'Byt \\(\\cos^2x\\) mot \\(1-\\sin^2x\\) i \\(\\cos^2x-\\sin^2x\\).'),
           ('\\(2\\cos x\\)', False, '\\(\\cos2x\\) är cosinus för den dubbla vinkeln, inte två gånger \\(\\cos x\\). För \\(x=0\\) är '
            '\\(\\cos0=1\\) men \\(2\\cos0=2\\).'),
           ('\\(1-2\\cos^2x\\)', False, 'Tecknet blir fel. \\(\\cos2x=2\\cos^2x-1\\), som är \\(-(1-2\\cos^2x)\\).'),
           ('\\(\\cos^2x+\\sin^2x\\)', False, 'Det är trigonometriska ettan, som alltid är 1. Formeln för dubbla vinkeln har ett minustecken.')]),
      [S(COS2, P('Formeln har en variant för varje uttryck som ska stå kvar.')),
       S('Trigonometriska ettan: \\(\\sin^2x+\\cos^2x=1\\), alltså \\(\\cos^2x=1-\\sin^2x\\)',
         M('\\cos2x=(1-\\sin^2x)-\\sin^2x=1-2\\sin^2x')),
       S('Kontroll med \\(x=90^\\circ\\)', M('\\cos180^\\circ=-1'), M('1-2\\sin^290^\\circ=1-2=-1'))],
      '\\(\\cos2x=1-2\\sin^2x\\).', 'Utgå från \\(\\cos2x=\\cos^2x-\\sin^2x\\). Vad kan \\(\\cos^2x\\) bytas mot?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('motexempel till sin 2x = 2 sin x', VISA,
      '<p>Tim påstår att \\(\\sin2x=2\\sin x\\) för alla \\(x\\).</p><p>Vilket värde på \\(x\\) visar att påståendet är fel?</p>',
      Alt([('\\(x=0^\\circ\\)', False, 'Båda leden blir 0: \\(\\sin0^\\circ=0\\) och \\(2\\sin0^\\circ=0\\). Det visar inget fel.'),
           ('\\(x=90^\\circ\\)', True, '\\(\\sin180^\\circ=0\\) men \\(2\\sin90^\\circ=2\\). Leden är olika.'),
           ('\\(x=180^\\circ\\)', False, 'Båda leden blir 0: \\(\\sin360^\\circ=0\\) och \\(2\\sin180^\\circ=0\\).'),
           ('\\(x=360^\\circ\\)', False, 'Båda leden blir 0: \\(\\sin720^\\circ=0\\) och \\(2\\sin360^\\circ=0\\).')]),
      [S('Ett motexempel är ett \\(x\\) där leden blir olika',
         P('Ett enda sådant värde räcker för att visa att likheten inte gäller för alla \\(x\\).')),
       S('Pröva \\(x=90^\\circ\\)', M('\\text{VL}=\\sin180^\\circ=0'), M('\\text{HL}=2\\sin90^\\circ=2\\cdot1=2')),
       S('De andra värdena', P('För \\(x=0^\\circ\\), \\(180^\\circ\\) och \\(360^\\circ\\) blir båda leden 0, så de visar inte felet.')),
       S(SIN2, P('Det rätta sambandet har faktorn \\(\\cos x\\), som Tim har glömt.'))],
      '\\(x=90^\\circ\\) ger \\(\\sin180^\\circ=0\\) men \\(2\\sin90^\\circ=2\\).', 'Räkna ut båda leden för varje värde.', 1,
      None, raknare=False, formaga=('resonemang', 'begrepp')),
    U('kvoten sin 80° / sin 40°', VISA,
      '<p>Vilket uttryck är lika med \\(\\dfrac{\\sin80^\\circ}{\\sin40^\\circ}\\)?</p>',
      Alt([('\\(2\\cos40^\\circ\\)', True, '\\(\\sin80^\\circ=2\\sin40^\\circ\\cos40^\\circ\\), och \\(\\sin40^\\circ\\) förkortas bort.'),
           ('\\(2\\)', False, 'Vinklarna står inne i sinusfunktionen och kan inte förkortas. Kvoten är ungefär 1,53.'),
           ('\\(\\sin2^\\circ\\)', False, '\\(\\dfrac{\\sin80^\\circ}{\\sin40^\\circ}\\) är inte \\(\\sin\\dfrac{80^\\circ}{40^\\circ}\\).'),
           ('\\(\\cos40^\\circ\\)', False, 'Faktorn 2 i \\(2\\sin40^\\circ\\cos40^\\circ\\) blir kvar efter förkortningen.')]),
      [S('Se \\(80^\\circ\\) som den dubbla vinkeln till \\(40^\\circ\\)', M('\\sin80^\\circ=\\sin(2\\cdot40^\\circ)')),
       S(SIN2, M('\\sin80^\\circ=2\\sin40^\\circ\\cos40^\\circ')),
       S('Förkorta med \\(\\sin40^\\circ\\)', M('\\frac{2\\sin40^\\circ\\cos40^\\circ}{\\sin40^\\circ}=2\\cos40^\\circ'))],
      '\\(\\dfrac{\\sin80^\\circ}{\\sin40^\\circ}=2\\cos40^\\circ\\).', 'Hur hänger \\(80^\\circ\\) och \\(40^\\circ\\) ihop?', 2,
      None, raknare=False, formaga=('begrepp', 'procedur')),
    U('vinkeln i en romb', ANV,
      '<p>Romben ABCD har diagonalerna 8 cm och 6 cm. Vinkeln vid A är \\(2v\\).</p>{FIG}<p>Bestäm \\(\\cos2v\\).</p>',
      Expr('7/25'),
      [S('Diagonalerna i en romb halverar varandra och skär varandra under rät vinkel',
         P('Diagonalen AC delar vinkeln vid A i två vinklar \\(v\\). Halva diagonalerna är 4 cm och 3 cm.')),
       S('Pythagoras sats: \\(c^2=a^2+b^2\\) ger sidan AB', M('AB=\\sqrt{4^2+3^2}=\\sqrt{25}=5\\text{ cm}')),
       S('Cosinus och sinus för \\(v\\) i den rätvinkliga triangeln', M('\\cos v=\\frac45,\\qquad \\sin v=\\frac35')),
       S(COS2, M('\\cos2v=\\left(\\frac45\\right)^2-\\left(\\frac35\\right)^2=\\frac{16}{25}-\\frac{9}{25}=\\frac{7}{25}'))],
      '\\(\\cos2v=\\frac{7}{25}\\).', 'Diagonalen AC delar vinkeln vid A mitt itu. Vilken rätvinklig triangel får du?', 2,
      fig_romb(), raknare=False, formaga=('procedur', 'begrepp'), kg='Svara exakt, till exempel som ett bråk.'),
    U('punkt med dubbla vinkeln på enhetscirkeln', ANV,
      '<p>Punkten P ligger på enhetscirkeln, och vinkeln från den positiva x-axeln till OP är \\(v\\). '
      'Punkten Q ligger också på enhetscirkeln och har vinkeln \\(2v\\).</p>{FIG}<p>Bestäm koordinaterna för Q.</p>',
      Flera([Num(-0.28), Num(0.96)], ['x', 'y']),
      [S('En punkt på enhetscirkeln med vinkeln \\(u\\) har koordinaterna \\((\\cos u,\\ \\sin u)\\)',
         M('P:\\ \\cos v=0{,}6,\\quad \\sin v=0{,}8'), M('Q=(\\cos2v,\\ \\sin2v)')),
       S(COS2, M('\\cos2v=0{,}6^2-0{,}8^2=0{,}36-0{,}64=-0{,}28')),
       S(SIN2, M('\\sin2v=2\\cdot0{,}8\\cdot0{,}6=0{,}96')),
       S('Kontroll: Q ska ligga på enhetscirkeln', M('(-0{,}28)^2+0{,}96^2=0{,}0784+0{,}9216=1'))],
      'Q har koordinaterna \\((-0{,}28;\\ 0{,}96)\\).', 'Vilka koordinater har en punkt på enhetscirkeln med vinkeln \\(2v\\)?', 2,
      fig_enhet(), raknare=False, formaga=('begrepp', 'procedur')),
    U('det längsta kastet', ANV,
      '<p>Ebba kastar en boll med samma fart men med olika utkastvinkel \\(v\\), där \\(0^\\circ&lt;v&lt;90^\\circ\\). Kastlängden är</p>'
      '<p>\\[L(v)=20\\sin v\\cos v\\]</p><p>meter. Vilken utkastvinkel ger det längsta kastet, och hur långt blir det?</p>',
      Flera([Grad(45), Num(10, 'm')], ['v', 'L']),
      [S(SIN2, P('Skriv \\(20\\sin v\\cos v\\) som \\(10\\cdot2\\sin v\\cos v\\).'), M('L(v)=10\\sin2v')),
       S('Sinus är som störst 1, när vinkeln är \\(90^\\circ\\)', M('2v=90^\\circ\\ \\Rightarrow\\ v=45^\\circ')),
       S('Den längsta kastlängden', M('L(45^\\circ)=10\\sin90^\\circ=10\\cdot1=10'))],
      'Utkastvinkeln \\(45^\\circ\\) ger det längsta kastet, 10 m.', 'Skriv \\(L(v)\\) med \\(\\sin2v\\). När är sinus som störst?', 2,
      None, raknare=False, formaga=('modellering', 'procedur')),
    U('arean av ett tält', ANV,
      '<p>Framsidan av ett tält är en likbent triangel. De lutande sidorna är 2 m och toppvinkeln är \\(2v\\). '
      'Höjden är \\(2\\cos v\\) meter och bredden längs marken är \\(4\\sin v\\) meter.</p>{FIG}'
      '<p>Hur stor är framsidans area när \\(v=15^\\circ\\)?</p>',
      Num(1, 'm²'),
      [S('Triangelns area: \\(A=\\dfrac{b\\cdot h}{2}\\)', M('A=\\frac{4\\sin v\\cdot2\\cos v}{2}=4\\sin v\\cos v')),
       S(SIN2, M('A=2\\cdot2\\sin v\\cos v=2\\sin2v')),
       S('Sätt \\(v=15^\\circ\\), så att \\(2v=30^\\circ\\)', M('A=2\\sin30^\\circ=2\\cdot\\frac12=1'))],
      'Arean är 1 m².', 'Skriv arean med \\(\\sin2v\\). Vilket exakt värde har \\(\\sin30^\\circ\\)?', 2,
      fig_talt(), raknare=False, formaga=('procedur', 'modellering')),
    U('vilken graf är 1 − 2sin²x', VISA,
      '<p>Figuren visar tre grafer.</p>{FIG}<p>Vilken av dem är grafen till \\(y=1-2\\sin^2x\\)?</p>',
      Alt([('Graf A', False, 'Graf A har perioden \\(360^\\circ\\) och är \\(y=\\cos x\\). Vid \\(x=90^\\circ\\) är den 0, men \\(1-2\\sin^290^\\circ=-1\\).'),
           ('Graf B', False, 'Graf B är aldrig negativ, men \\(1-2\\sin^2x=-1\\) när \\(x=90^\\circ\\).'),
           ('Graf C', True, '\\(1-2\\sin^2x=\\cos2x\\), som har perioden \\(180^\\circ\\) och går mellan \\(-1\\) och 1.'),
           ('Ingen av dem', False, 'Uttrycket är lika med \\(\\cos2x\\), och den grafen finns i figuren.')]),
      [S('Dubbla vinkeln för cosinus: \\(\\cos2x=1-2\\sin^2x\\)', M('y=1-2\\sin^2x=\\cos2x')),
       S('Egenskaper för \\(y=\\cos2x\\)', P('Perioden är \\(\\dfrac{360^\\circ}{2}=180^\\circ\\), och värdena går mellan \\(-1\\) och 1.')),
       S('Kontroll i en punkt', M('x=90^\\circ:\\quad 1-2\\sin^290^\\circ=1-2=-1'),
         P('Bara graf C har värdet \\(-1\\) vid \\(x=90^\\circ\\).'))],
      'Graf C är grafen till \\(y=1-2\\sin^2x\\).', 'Vilket värde har \\(1-2\\sin^2x\\) när \\(x=90^\\circ\\)?', 2,
      fig_grafer(), raknare=False, formaga=('begrepp',)),
    U('sin 2x när sin x cos x är känd', ANV,
      '<p>För en vinkel \\(x\\) gäller \\(\\sin x\\cos x=0{,}2\\).</p><p>Bestäm \\(\\sin2x\\).</p>',
      Num(0.4),
      [S(SIN2, P('Produkten \\(\\sin x\\cos x\\) finns redan i formeln.')),
       S('Sätt in \\(\\sin x\\cos x=0{,}2\\)', M('\\sin2x=2\\cdot0{,}2=0{,}4'))],
      '\\(\\sin2x=0{,}4\\).', 'Vad står i högerledet i formeln för \\(\\sin2x\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
    U('kvadraten av sin x + cos x', VISA,
      '<p>Förenkla \\((\\sin x+\\cos x)^2\\).</p>',
      Expr('1+sin(2x)'),
      [S('Kvadreringsregeln: \\((a+b)^2=a^2+2ab+b^2\\)', M('(\\sin x+\\cos x)^2'), M('=\\sin^2x+2\\sin x\\cos x+\\cos^2x')),
       S('Trigonometriska ettan: \\(\\sin^2x+\\cos^2x=1\\)', M('=1+2\\sin x\\cos x')),
       S(SIN2, M('=1+\\sin2x')),
       S('Kontroll med \\(x=45^\\circ\\)', M('\\left(\\tfrac{\\sqrt2}2+\\tfrac{\\sqrt2}2\\right)^2=\\left(\\sqrt2\\right)^2=2'),
         M('1+\\sin90^\\circ=1+1=2'))],
      '\\((\\sin x+\\cos x)^2=1+\\sin2x\\).', 'Utveckla kvadraten. Vilka termer kan slås ihop?', 2,
      None, raknare=False, formaga=('procedur',)),
]
