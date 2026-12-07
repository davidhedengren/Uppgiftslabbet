"""Ma4, kort om derivator. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade nästan bara ”Derivera …” i listor. Här: tangentens lutning i en figur, hur snabbt temperaturen i en ugn
stiger, vilka funktioner som har derivatan \\(6x^2\\) (flerval), en bakteriekultur som växer med \\(e^{0{,}2t}\\),
farten för en gunga med \\(\\sin2t\\), tangenten till \\(y=\\sqrt x\\) (figur), en kvot som skrivs om innan den
deriveras, var kurvan \\(y=x^3\\) har lutningen 12, ett glömt inre derivata (flerval) och \\(4\\cos x\\) i \\(\\frac\\pi2\\).
"""
import math

from .figurer import BLA, INK, ROD, graf, text
from .hjalp import Alt, Flera, M, Mangd, Num, P, S, U, nara
from ma1_vvs_algebra.hjalp import Expr  # noqa: E402

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 3, ['2c'], 'kort_om_derivator'
IDPREFIX = 2  # området ligger i kapitel 3 men har id:n 2.x
FAM = 'Grundläggande deriveringsregler'
POT = 'Deriveringsregeln för potenser: \\(D(x^n)=nx^{n-1}\\)'
EXP = 'Derivatan av en exponentialfunktion: \\(D(e^{kx})=ke^{kx}\\)'
SIN = 'Derivatan av sinus: \\(D(\\sin kx)=k\\cos kx\\)'
COS = 'Derivatan av cosinus: \\(D(\\cos x)=-\\sin x\\)'
TANG = 'Tangentens ekvation: \\(y=kx+m\\) med \\(k=f\'(a)\\)'


def d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


# ------------------------------------------------------------------ kontroller
F1 = lambda x: x ** 2 - 4 * x + 5  # noqa: E731
nara(d(F1, 3), 2, 1e-6)
nara(F1(3), 2)
T = lambda t: 20 + 15 * t - 0.5 * t ** 2  # noqa: E731
nara(d(T, 4), 11, 1e-6)
for g in (lambda x: 2 * x ** 3, lambda x: 2 * x ** 3 + 5):
    nara(d(g, 1.7), 6 * 1.7 ** 2, 1e-5)
nara(d(lambda t: 500 * math.exp(0.2 * t), 0), 100, 1e-5)
nara(d(lambda t: 0.3 * math.sin(2 * t), 0), 0.6, 1e-6)
nara(d(math.sqrt, 4), 0.25, 1e-6)
nara(math.sqrt(4) - 0.25 * 4, 1)
nara(d(lambda x: (x ** 2 + 3) / x, 2), 1 - 3 / 4, 1e-6)
assert [x for x in (-2, 2) if abs(3 * x ** 2 - 12) < 1e-12] == [-2, 2]
nara(d(lambda x: 3 * math.exp(2 * x), 0.5), 6 * math.exp(1), 1e-5)
nara(d(lambda x: 4 * math.cos(x), math.pi / 2), -4, 1e-6)


# ------------------------------------------------------------------ figurer
def fig_parabel():
    def extra(X, Y):
        return text(X(3) + 10, Y(2) + 18, 'P', 15, 'start', INK, True) + text(X(1) + 3, Y(3.5) + 5, 'y = f(x)', 13, 'start', BLA, True)
    return graf(330, 260, -0.5, 5, -1, 6.5, [(lambda x: F1(x) if 0 <= x <= 4.3 else None, BLA), (lambda x: 2 * x - 4 if 1.55 <= x <= 4.8 else None, ROD)],
                [(1, '1'), (2, ''), (3, '3'), (4, '4')], [(v, str(v)) for v in range(1, 7)], punkter=[(3, 2, True, INK)],
                etikett='Grafen till f(x) = x² − 4x + 5, en parabel med lägsta punkten i (2, 1). En röd rät linje tangerar '
                        'parabeln i punkten P = (3, 2).', extra=extra)


def fig_rot():
    def extra(X, Y):
        return text(X(4) + 4, Y(2) + 20, '(4, 2)', 14, 'start', INK, True) + text(X(6) + 4, Y(1.6) + 5, 'y = √x', 14, 'start', BLA, True)
    return graf(360, 230, -1, 9, -0.6, 3.6, [(lambda x: math.sqrt(x) if x >= 0 else None, BLA), (lambda x: x / 4 + 1 if x >= 0 else None, ROD)],
                [(v, str(v)) for v in (2, 4, 6, 8)], [(v, str(v)) for v in range(1, 4)], punkter=[(4, 2, True, INK)],
                etikett='Grafen till y = √x för x från 0 till 9 och en röd rät linje som tangerar kurvan i punkten (4, 2).', extra=extra)


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('tangentens lutning i en figur', FAM,
      '<p>Figuren visar grafen till \\(f(x)=x^2-4x+5\\) och tangenten i punkten P, där \\(x=3\\).</p>{FIG}'
      '<p>Bestäm tangentens lutning.</p>',
      Num(2),
      [S('Tangentens lutning i punkten är derivatans värde: \\(k=f\'(3)\\)', P('Derivera först och sätt sedan in \\(x=3\\).')),
       S(POT, M("f'(x)=2x-4")),
       S('Sätt in \\(x=3\\)', M("f'(3)=2\\cdot3-4=2")),
       S('Kontroll i figuren', P('Från P går tangenten 1 steg åt höger och 2 steg uppåt, alltså lutningen 2.'))],
      'Tangentens lutning är 2.', 'Tangentens lutning är derivatans värde i punkten.', 1,
      fig_parabel(), raknare=False, formaga=('begrepp', 'procedur')),
    U('temperaturen i en ugn', FAM,
      '<p>Gustav sätter på en ugn. Temperaturen \\(t\\) minuter senare är</p><p>\\[T(t)=20+15t-0{,}5t^2\\]</p>'
      '<p>grader Celsius. Hur snabbt stiger temperaturen efter 4 minuter?</p>',
      Num(11, '°C/min'),
      [S('Hur snabbt temperaturen stiger är derivatan \\(T\'(t)\\)', P('Enheten blir grader per minut.')),
       S(POT, M("T'(t)=15-0{,}5\\cdot2t=15-t")),
       S('Sätt in \\(t=4\\)', M("T'(4)=15-4=11"))],
      'Temperaturen stiger med 11 °C/min.', 'Derivera \\(T(t)\\) och sätt in \\(t=4\\).', 1,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('vilka funktioner har derivatan 6x²', FAM,
      '<p>Vilka av funktionerna har derivatan \\(f\'(x)=6x^2\\)?</p>',
      Alt([('\\(f(x)=2x^3\\)', True, '\\(D(2x^3)=2\\cdot3x^2=6x^2\\).'),
           ('\\(f(x)=2x^3+5\\)', True, 'Konstanten 5 har derivatan 0, så derivatan blir \\(6x^2\\).'),
           ('\\(f(x)=6x^3\\)', False, '\\(D(6x^3)=18x^2\\). Exponenten 3 multipliceras också med.'),
           ('\\(f(x)=12x\\)', False, '\\(12x\\) är derivatan av \\(6x^2\\), inte en funktion med derivatan \\(6x^2\\). \\(D(12x)=12\\).')]),
      [S(POT, P('Derivera varje funktion och jämför med \\(6x^2\\).')),
       S('Derivera alternativen', M('D(2x^3)=6x^2'), M('D(2x^3+5)=6x^2+0=6x^2'), M('D(6x^3)=18x^2,\\qquad D(12x)=12')),
       S('Slutsats', P('Två funktioner har derivatan \\(6x^2\\). De skiljer sig bara med en konstant, och en konstant har derivatan 0.'))],
      '\\(f(x)=2x^3\\) och \\(f(x)=2x^3+5\\) har derivatan \\(6x^2\\).', 'Derivera varje alternativ. Vad händer med en konstant?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('bakteriekultur som växer', FAM,
      '<p>Antalet bakterier i en odling är</p><p>\\[N(t)=500e^{0{,}2t}\\]</p><p>där \\(t\\) är tiden i timmar. '
      'Hur snabbt ökar antalet bakterier vid starten, när \\(t=0\\)?</p>',
      Num(100, 'bakterier/h'),
      [S('Ökningstakten är derivatan \\(N\'(t)\\)', P('Enheten blir bakterier per timme.')),
       S(EXP, M("N'(t)=500\\cdot0{,}2e^{0{,}2t}=100e^{0{,}2t}")),
       S('Sätt in \\(t=0\\)', M("N'(0)=100e^{0}=100\\cdot1=100"))],
      'Antalet ökar med 100 bakterier/h vid starten.', 'Vad blir derivatan av \\(e^{0{,}2t}\\)?', 2,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('farten för en gunga', FAM,
      '<p>En gunga svänger fram och tillbaka. Gungans läge i sidled är</p><p>\\[x(t)=0{,}3\\sin2t\\]</p>'
      '<p>meter, där \\(t\\) är tiden i sekunder. Vilken hastighet har gungan när \\(t=0\\)?</p>',
      Num(0.6, 'm/s'),
      [S('Hastigheten är derivatan av läget: \\(v(t)=x\'(t)\\)', P('Läget är i meter och tiden i sekunder, så hastigheten blir i m/s.')),
       S(SIN, M("x'(t)=0{,}3\\cdot2\\cos2t=0{,}6\\cos2t")),
       S('Sätt in \\(t=0\\)', M("x'(0)=0{,}6\\cos0=0{,}6\\cdot1=0{,}6"))],
      'Hastigheten är 0,6 m/s när \\(t=0\\).', 'Derivera \\(\\sin2t\\). Glöm inte den inre derivatan.', 2,
      None, raknare=False, formaga=('procedur', 'modellering')),
    U('tangenten till y = √x', FAM,
      '<p>Figuren visar grafen till \\(y=\\sqrt x\\) och tangenten i punkten \\((4,\\ 2)\\).</p>{FIG}'
      '<p>Bestäm tangentens ekvation på formen \\(y=kx+m\\).</p>',
      Flera([Num(0.25), Num(1)], ['k', 'm']),
      [S('Skriv roten som en potens', M('y=\\sqrt x=x^{1/2}')),
       S(POT, M("y'=\\frac12x^{-1/2}=\\frac{1}{2\\sqrt x}")),
       S(TANG, M('k=\\frac{1}{2\\sqrt4}=\\frac14=0{,}25')),
       S('Sätt in punkten \\((4,\\ 2)\\) och lös ut \\(m\\)', M('2=0{,}25\\cdot4+m'), M('m=2-1=1')),
       S('Kontroll i figuren', P('Tangenten skär y-axeln i \\(y=1\\).'))],
      'Tangenten är \\(y=0{,}25x+1\\).', 'Bestäm först lutningen \\(k\\) med derivatan i \\(x=4\\).', 2,
      fig_rot(), raknare=False, formaga=('procedur',)),
    U('skriv om kvoten innan du deriverar', FAM,
      '<p>Derivera</p><p>\\[f(x)=\\frac{x^2+3}{x}.\\]</p>',
      Expr('1-3/x^2'),
      [S('Dela upp kvoten i två termer', M('f(x)=\\frac{x^2}{x}+\\frac3x=x+3x^{-1}')),
       S(POT, M("f'(x)=1+3\\cdot(-1)x^{-2}=1-3x^{-2}")),
       S('Skriv med bråk', M("f'(x)=1-\\frac{3}{x^2}"))],
      '\\(f\'(x)=1-\\dfrac{3}{x^2}\\).', 'Dela upp bråket i två termer och skriv \\(\\frac3x\\) som en potens.', 2,
      None, raknare=False, formaga=('procedur',)),
    U('där kurvan har lutningen 12', FAM,
      '<p>I vilka punkter har kurvan \\(y=x^3\\) lutningen 12? Ange x-koordinaterna.</p>',
      Mangd([Num(2), Num(-2)], ['x', 'x']),
      [S('Kurvans lutning är derivatans värde', M("y'=3x^2")),
       S('Sätt derivatan lika med 12', M('3x^2=12'), M('x^2=4')),
       S('Lös ekvationen', M('x=\\pm\\sqrt4=\\pm2'),
         P('Både \\(x=2\\) och \\(x=-2\\) ger \\(3x^2=12\\), eftersom \\(x^2\\) är positivt i båda fallen.'))],
      'Kurvan har lutningen 12 där \\(x=2\\) och \\(x=-2\\).', 'Skriv en ekvation där derivatan är 12.', 2,
      None, raknare=False, formaga=('procedur', 'begrepp')),
    U('den glömda inre derivatan', FAM,
      '<p>Sara deriverar \\(f(x)=3e^{2x}\\) och får \\(f\'(x)=3e^{2x}\\).</p><p>Vad har hon gjort fel?</p>',
      Alt([('Hon har glömt att multiplicera med 2 från exponenten.', True,
            '\\(D(e^{2x})=2e^{2x}\\), så \\(f\'(x)=3\\cdot2e^{2x}=6e^{2x}\\).'),
           ('Hon ska ha minskat exponenten med 1.', False,
            'Regeln \\(D(x^n)=nx^{n-1}\\) gäller potenser av \\(x\\), inte exponentialfunktioner.'),
           ('Konstanten 3 ska försvinna vid deriveringen.', False,
            'En faktor står kvar. Det är en ensam konstant term som får derivatan 0.'),
           ('Inget, svaret är rätt.', False, 'Det gäller bara för \\(e^x\\). Med \\(e^{2x}\\) tillkommer faktorn 2.')]),
      [S(EXP, P('Här är \\(k=2\\).')),
       S('Derivera rätt', M("f'(x)=3\\cdot2e^{2x}=6e^{2x}")),
       S('Jämför med Saras svar', P('Sara har skrivit av funktionen. Hon har glömt faktorn 2 från exponenten.'))],
      'Sara har glömt faktorn 2. Rätt derivata är \\(6e^{2x}\\).', 'Vad är derivatan av \\(e^{kx}\\)?', 1,
      None, raknare=False, formaga=('begrepp',)),
    U('derivatan av 4 cos x', FAM,
      '<p>Funktionen är \\(f(x)=4\\cos x\\).</p><p>Bestäm \\(f\'\\left(\\frac\\pi2\\right)\\).</p>',
      Num(-4),
      [S(COS, M("f'(x)=4\\cdot(-\\sin x)=-4\\sin x")),
       S('Sätt in \\(x=\\frac\\pi2\\)', M("f'\\left(\\frac\\pi2\\right)=-4\\sin\\frac\\pi2=-4\\cdot1=-4"))],
      '\\(f\'\\left(\\frac\\pi2\\right)=-4\\).', 'Vad är derivatan av \\(\\cos x\\)?', 1,
      None, raknare=False, formaga=('procedur',)),
]
