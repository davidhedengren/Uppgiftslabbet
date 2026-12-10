r"""Påfyllnad Ma3c deriveringsregler (10 december 2026), omgång 30 i den löpande påfyllnaden (första omgången i Ma3).

Användaren bad 2026-12-10 om två omgångar på deriveringsreglerna i Ma3c (mato1), som behöver mycket mängdträning. Området
hade 79 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): derivera
polynom term för term, med bråkkoefficienter och andra variabler, potenser med negativa och bråkexponenter (rötter och 1/x),
skriva om produkter och kvoter innan man deriverar, derivatans värde i en punkt, felsökning i flerval, cirkelns area, fritt
fall, när derivatan är noll, konstanter ur villkor på derivatan och en tangent med given lutning. Produkt- och kedjeregeln
hör till Ma4 och används inte. Inga svar upprepar ett annat kort i området.
Logg: agent/MA3_DERIVERINGSREGLER_2026-12-10.md.

  python tools/bygg-ma3-deriveringsregler-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('deriveringsregler', 2, ['1b', '1c'], 'ma3 deriveringsregler 2026-12-10', fil='uppgiftermato1.js')
K = G.K
DP, DV = 'Derivera polynom', 'Beräkna derivatans värde'
POT = r"Deriveringsregeln för potenser: \(f(x)=x^n\ \Rightarrow\ f'(x)=nx^{n-1}\)"
TERM = r"Derivera term för term: \(f(x)=ax^n+bx^m\ \Rightarrow\ f'(x)=anx^{n-1}+bmx^{m-1}\)"
KONST = r"Derivatan av en konstant är noll: \(f(x)=c\ \Rightarrow\ f'(x)=0\)"
ROT = r'Skriv roten som en potens: \(\sqrt x=x^{1/2}\)'
NEG = r'Skriv bråket som en potens: \(\dfrac{1}{x^n}=x^{-n}\)'
KVR = r'Kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'


def UT(*a, svar, **kw):
    q = K(*a, svar, mr=kw.pop('mr', True), **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def deriv(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def lika(f, df):
    for x in (0.4, 1.3, 2.7, 4.1):
        assert abs(deriv(f, x) - df(x)) < 1e-5, (x, deriv(f, x), df(x))


def bygg():
    # ================================================================== nivå 1
    lika(lambda x: 5 * x * x, lambda x: 10 * x)
    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=5x^2\)."),
       [li(POT + r', med en konstant faktor', mt(r"f'(x)=5\cdot2x^{2-1}=10x"))],
       r"\(f'(x)=10x\)", 'Konstanten 5 står kvar. Derivera x² och multiplicera.', svar='10x')

    lika(lambda x: x ** 4 - 6 * x, lambda x: 4 * x ** 3 - 6)
    UT(DP, 1, p(r"Derivera \(f(x)=x^4-6x\)."),
       [li(TERM, mt(r"f'(x)=4x^3-6\cdot1=4x^3-6"))],
       r"\(f'(x)=4x^3-6\)", 'Derivera varje term för sig. Derivatan av 6x är 6.', svar='4x^3-6')

    lika(lambda x: 2 * x ** 3 + x * x, lambda x: 6 * x * x + 2 * x)
    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=2x^3+x^2\)."),
       [li(TERM, mt(r"f'(x)=2\cdot3x^2+2x=6x^2+2x"))],
       r"\(f'(x)=6x^2+2x\)", 'Flytta ner exponenten som en faktor och minska exponenten med 1.', svar='6x^2+2x')

    lika(lambda x: 8 - 3 * x + x * x, lambda x: 2 * x - 3)
    UT(DP, 1, p(r"Derivera \(f(x)=8-3x+x^2\)."),
       [li(KONST, p(r'Termen 8 försvinner.')),
        li(TERM, mt(r"f'(x)=0-3+2x=2x-3"))],
       r"\(f'(x)=2x-3\)", 'Vad blir derivatan av konstanten 8? Ordningen på termerna spelar ingen roll.', svar='2x-3')

    lika(lambda x: x ** 5 / 5, lambda x: x ** 4)
    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=\dfrac{x^5}{5}\)."),
       [li(r'Skriv om som en konstant gånger en potens', mt(r'f(x)=\frac15\cdot x^5')),
        li(POT, mt(r"f'(x)=\frac15\cdot5x^4=x^4"))],
       r"\(f'(x)=x^4\)", 'Se 1/5 som en konstant faktor.', svar='x^4')

    UT(DP, 1, p(r"Ett föremål har efter \(t\) sekunder rört sig \(s(t)=4t^2+3t\) meter. Bestäm \(s'(t)\)."),
       [li(TERM + r', med variabeln \(t\) i stället för \(x\)', mt(r"s'(t)=4\cdot2t+3=8t+3")),
        li('Tolkning', p(r"\(s'(t)\) är föremålets hastighet i m/s efter \(t\) sekunder."))],
       r"\(s'(t)=8t+3\)", 'Derivera på samma sätt som när variabeln heter x.', svar='8t+3', formaga=('procedur', 'begrepp'))

    lika(lambda x: 0.5 * x * x + 4 * x, lambda x: x + 4)
    UT(DP, 1, p(r"Derivera \(f(x)=0{,}5x^2+4x\)."),
       [li(TERM, mt(r"f'(x)=0{,}5\cdot2x+4=x+4"))],
       r"\(f'(x)=x+4\)", 'Vad blir 0,5 gånger 2?', svar='x+4')

    r = r"\(f'(x)=6x\)"
    K(DP, 1, p(r'Vilken är derivatan till \(f(x)=3x^2+7\)?'),
      [li(TERM, mt(r"f'(x)=3\cdot2x+0=6x")),
       li(KONST, p(r'Konstanten 7 ger ingenting i derivatan.'))],
      r, 'Vad händer med konstanten 7 när man deriverar?', r, fmt='text', mr=True, formaga=('procedur', 'begrepp'),
      alt=[(r"\(f'(x)=6x+7\)", 'Konstanten 7 ska bli 0 när man deriverar.'),
           (r"\(f'(x)=3x\)", r'Exponenten 2 ska multipliceras med koefficienten 3, och exponenten minskar med 1.'),
           (r, None),
           (r"\(f'(x)=6x^2\)", r'Exponenten ska minska med 1, från 2 till 1.')])

    K(DV, 1, p(r"Bestäm \(f'(3)\) då \(f(x)=x^2+4x\)."),
      [li(TERM, mt(r"f'(x)=2x+4")),
       li(r'Sätt in \(x=3\)', mt(r"f'(3)=2\cdot3+4=10"))],
      r"\(f'(3)=10\)", 'Derivera först. Sätt sedan in x = 3 i derivatan, inte i f(x).', 10)

    K(DV, 1, p(r"Bestäm \(f'(-2)\) då \(f(x)=x^3+2x\)."),
      [li(TERM, mt(r"f'(x)=3x^2+2")),
       li(r'Sätt in \(x=-2\)', mt(r"f'(-2)=3\cdot(-2)^2+2=12+2=14"))],
      r"\(f'(-2)=14\)", r'Derivera först. Var noga med att (−2)² är positivt.', 14)

    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=9-4x\)."),
       [li(TERM, mt(r"f'(x)=0-4=-4")),
        li('Tolkning', p('Grafen är en rät linje med riktningskoefficienten −4, och derivatan är lutningen.'))],
       r"\(f'(x)=-4\)", 'Grafen är en rät linje. Vad är dess lutning?', svar='-4')

    lika(lambda x: 3 * x ** 4 - 2, lambda x: 12 * x ** 3)
    UT(DP, 1, p(r"Derivera \(f(x)=3x^4-2\)."),
       [li(TERM, mt(r"f'(x)=3\cdot4x^3-0=12x^3"))],
       r"\(f'(x)=12x^3\)", 'Multiplicera koefficienten med exponenten. Vad händer med −2?', svar='12x^3')

    # ================================================================== nivå 2
    lika(lambda x: 4 * math.sqrt(x), lambda x: 2 / math.sqrt(x))
    UT(DP, 2, p(r"Bestäm \(f'(x)\) då \(f(x)=4\sqrt{x}\)."),
       [li(ROT, mt(r'f(x)=4x^{1/2}')),
        li(POT, mt(r"f'(x)=4\cdot\frac12x^{-1/2}=2x^{-1/2}=\frac{2}{\sqrt x}"))],
       r"\(f'(x)=\dfrac{2}{\sqrt x}\)", 'Skriv √x som en potens med exponenten 1/2.', svar='2/sqrt(x)')

    lika(lambda x: 3 / x, lambda x: -3 / x ** 2)
    UT(DP, 2, p(r"Bestäm \(f'(x)\) då \(f(x)=\dfrac{3}{x}\)."),
       [li(NEG, mt(r'f(x)=3x^{-1}')),
        li(POT, mt(r"f'(x)=3\cdot(-1)x^{-2}=-3x^{-2}=-\frac{3}{x^2}"))],
       r"\(f'(x)=-\dfrac{3}{x^2}\)", 'Skriv 1/x som x upphöjt till −1.', svar='-3/x^2')

    lika(lambda x: x * x * (x + 3), lambda x: 3 * x * x + 6 * x)
    UT(DP, 2, p(r"Derivera \(f(x)=x^2(x+3)\)."),
       [li('Multiplicera in, så att funktionen blir en summa av potenser', mt(r'f(x)=x^3+3x^2')),
        li(TERM, mt(r"f'(x)=3x^2+6x"))],
       r"\(f'(x)=3x^2+6x\)", 'Multiplicera först in x² i parentesen.', svar='3x^2+6x')

    lika(lambda x: (x - 3) ** 2, lambda x: 2 * x - 6)
    UT(DP, 2, p(r"Derivera \(f(x)=(x-3)^2\)."),
       [li(KVR, mt(r'f(x)=x^2-6x+9')),
        li(TERM, mt(r"f'(x)=2x-6"))],
       r"\(f'(x)=2x-6\)", 'Utveckla kvadraten först.', svar='2x-6')

    K(DV, 2, p(r"Bestäm \(f'(9)\) då \(f(x)=6\sqrt{x}\)."),
      [li(ROT, mt(r"f(x)=6x^{1/2}\quad\Rightarrow\quad f'(x)=3x^{-1/2}=\frac{3}{\sqrt x}")),
       li(r'Sätt in \(x=9\)', mt(r"f'(9)=\frac{3}{\sqrt9}=\frac33=1"))],
      r"\(f'(9)=1\)", 'Skriv roten som en potens och derivera. Sätt sedan in x = 9.', 1)

    K(DV, 2, p(r"Bestäm \(f'(-1)\) då \(f(x)=\dfrac{5}{x}\)."),
      [li(NEG, mt(r"f(x)=5x^{-1}\quad\Rightarrow\quad f'(x)=-5x^{-2}=-\frac{5}{x^2}")),
       li(r'Sätt in \(x=-1\)', mt(r"f'(-1)=-\frac{5}{(-1)^2}=-5"))],
      r"\(f'(-1)=-5\)", r'Derivera 5x^(−1). Tänk på att (−1)² = 1.', -5)

    K(DV, 2, p(r"Bestäm \(f'(-3)\) då \[f(x)=\frac{x^3+2x}{x},\qquad x\ne0.\]"),
      [li('Dela varje term i täljaren med \\(x\\)', mt(r'f(x)=\frac{x^3}{x}+\frac{2x}{x}=x^2+2')),
       li(TERM, mt(r"f'(x)=2x")),
       li(r'Sätt in \(x=-3\)', mt(r"f'(-3)=2\cdot(-3)=-6"))],
      r"\(f'(-3)=-6\)", 'Förenkla bråket först genom att dela varje term med x.', -6)

    q = K(DV, 2, p(r"En cirkel med radien \(r\) cm har arean \(A(r)=\pi r^2\) cm². Beräkna \(A'(4)\)."),
      [li(POT + r', där \(\pi\) är en konstant faktor', mt(r"A'(r)=\pi\cdot2r=2\pi r")),
       li(r'Sätt in \(r=4\)', mt(r"A'(4)=8\pi\approx25{,}1")),
       li('Tolkning', p(r'När radien är 4 cm ökar arean med drygt 25 cm² per cm som radien ökar.'))],
      r"\(A'(4)=8\pi\approx25{,}1\)", 'π är bara ett tal. Derivera r² och multiplicera med π.', 8 * math.pi, mr=True,
          formaga=('procedur', 'begrepp'))
    q['tolerans'] = 0.06

    r = r"\(f'(x)=-\dfrac{2}{x^3}\)"
    K(DP, 2, p(r"Sam deriverar \(f(x)=\dfrac{1}{x^2}\) och skriver \(f'(x)=-\dfrac{2}{x}\). Vilket är rätt svar?"),
      [li(NEG, mt(r'f(x)=x^{-2}')),
       li(POT, mt(r"f'(x)=-2x^{-3}=-\frac{2}{x^3}")),
       li('Sams fel', p(r'Exponenten \(-2\) ska minska med 1 och bli \(-3\). Sam minskade nämnarens exponent i stället.'))],
      r, r'Skriv 1/x² som x^(−2). Vad blir −2 − 1?', r, fmt='text', mr=True, formaga=('procedur', 'begrepp'),
      alt=[(r"\(f'(x)=-\dfrac{2}{x}\)", 'Det är Sams svar. Exponenten ska gå från −2 till −3, inte från 2 till 1 i nämnaren.'),
           (r"\(f'(x)=\dfrac{1}{2x}\)", 'Man kan inte derivera nämnaren för sig. Skriv om bråket som en potens först.'),
           (r, None),
           (r"\(f'(x)=-\dfrac{1}{x^3}\)", 'Exponenten −2 ska också bli en faktor, så det ska stå 2 i täljaren.')])

    lika(lambda x: x ** 3 / 3 - x * x / 2 + x, lambda x: x * x - x + 1)
    UT(DP, 2, p(r"Derivera \[f(x)=\frac{x^3}{3}-\frac{x^2}{2}+x.\]"),
       [li(TERM, mt(r"f'(x)=\frac{3x^2}{3}-\frac{2x}{2}+1=x^2-x+1"))],
       r"\(f'(x)=x^2-x+1\)", 'Se nämnarna som konstanta faktorer. Vad blir 3/3 och 2/2?', svar='x^2-x+1')

    # ================================================================== nivå 3
    lika(lambda x: x * math.sqrt(x) + 4 / math.sqrt(x), lambda x: 1.5 * math.sqrt(x) - 2 / (x * math.sqrt(x)))
    UT(DP, 3, p(r"Bestäm \(f'(x)\) då \[f(x)=x\sqrt{x}+\frac{4}{\sqrt x},\qquad x\gt0.\]"),
       [li(r'Skriv termerna som potenser: \(x\sqrt x=x^{3/2}\) och \(\dfrac{1}{\sqrt x}=x^{-1/2}\)', mt(r'f(x)=x^{3/2}+4x^{-1/2}')),
        li(POT, mt(r"f'(x)=\frac32x^{1/2}+4\cdot\left(-\frac12\right)x^{-3/2}=\frac32x^{1/2}-2x^{-3/2}")),
        li('Skriv med rötter', mt(r"f'(x)=1{,}5\sqrt x-\frac{2}{x\sqrt x}"))],
       r"\(f'(x)=1{,}5\sqrt x-\dfrac{2}{x\sqrt x}\)", r'Skriv båda termerna som potenser av x. x·√x = x^(3/2).',
       svar='1.5*sqrt(x)-2/(x*sqrt(x))', formaga=('procedur', 'problemlösning'))

    K(DV, 3, p(r"För vilka \(x\) är \(f'(x)=0\) om \(f(x)=x^3-12x\)?"),
      [li(TERM, mt(r"f'(x)=3x^2-12")),
       li(r"Lös ekvationen \(f'(x)=0\)", mt(r'3x^2-12=0\quad\Rightarrow\quad x^2=4\quad\Rightarrow\quad x=\pm2'))],
      r'\(x=-2\) eller \(x=2\)', 'Derivera och sätt derivatan lika med noll.', [-2, 2], mangd='x', mr=False,
      formaga=('procedur', 'problemlösning'))

    lika(lambda x: (2 * x - 1) * (x + 3), lambda x: 4 * x + 5)
    K(DV, 3, p(r"Bestäm \(f'(2)\) då \(f(x)=(2x-1)(x+3)\)."),
      [li('Multiplicera ihop parenteserna', mt(r'f(x)=2x^2+6x-x-3=2x^2+5x-3')),
       li(TERM, mt(r"f'(x)=4x+5")),
       li(r'Sätt in \(x=2\)', mt(r"f'(2)=4\cdot2+5=13"))],
      r"\(f'(2)=13\)", 'Multiplicera ihop parenteserna först så att du får ett polynom.', 13)

    K(DV, 3, p(r"För funktionen \(f(x)=ax^3-2x\) gäller att \(f'(2)=4\). Bestäm konstanten \(a\)."),
      [li(TERM, mt(r"f'(x)=3ax^2-2")),
       li(r"Sätt in \(x=2\) och använd \(f'(2)=4\)", mt(r'3a\cdot4-2=4\quad\Rightarrow\quad 12a=6\quad\Rightarrow\quad a=0{,}5'))],
      r'\(a=0{,}5\)', 'Derivera med a som en vanlig konstant. Sätt sedan in x = 2.', 0.5, formaga=('procedur', 'problemlösning'))

    K(DV, 3, p(r'En sten släpps från en klippa. Efter \(t\) sekunder har den fallit \(s(t)=5t^2\) meter. Hur stor är stenens fart efter 3 sekunder?'),
      [li(POT, mt(r"s'(t)=5\cdot2t=10t")),
       li(r"Farten är derivatan av sträckan. Sätt in \(t=3\)", mt(r"s'(3)=10\cdot3=30"))],
      r'Farten är 30 m/s.', 'Farten är hur snabbt sträckan ändras. Vilken derivata beskriver det?', 30, enhet='m/s',
      formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 4
    q = K(DV, 4, p(r"För funktionen \(f(x)=ax^2+bx\) gäller att \(f'(1)=4\) och \(f'(3)=16\). Bestäm konstanterna \(a\) och \(b\)."),
          [li(TERM, mt(r"f'(x)=2ax+b")),
           li('Ställ upp ett ekvationssystem', mt(r"f'(1)=2a+b=4,\qquad f'(3)=6a+b=16")),
           li('Subtrahera den första ekvationen från den andra', mt(r'4a=12\quad\Rightarrow\quad a=3,\qquad b=4-6=-2'))],
          r'\(a=3\) och \(b=-2\)', 'Derivera. Varje villkor ger en ekvation med a och b.', [3, -2], formaga=('problemlösning', 'procedur'))
    ordnad(q, [3, -2], ['a', 'b'])

    q = K(DV, 4, p(r'I vilken punkt på kurvan \(y=x^2-4x+1\) har tangenten lutningen 6?'),
          [li(r"Tangentens lutning är derivatans värde: \(k=f'(a)\)", mt(r"y'=2x-4")),
           li(r'Sätt derivatan lika med 6', mt(r'2x-4=6\quad\Rightarrow\quad x=5')),
           li(r'Beräkna \(y\)-koordinaten på kurvan', mt(r'y=5^2-4\cdot5+1=6'))],
          r'Punkten är \((5,\ 6)\).', 'Tangentens lutning i en punkt är derivatans värde där.', [5, 6], formaga=('problemlösning', 'begrepp'))
    ordnad(q, [5, 6], ['x', 'y'])

    K(DV, 4, p(r"För vilket \(x\) är \(f'(x)=\dfrac{1}{10}\) om \(f(x)=\sqrt{x}\)?"),
      [li(ROT, mt(r"f(x)=x^{1/2}\quad\Rightarrow\quad f'(x)=\frac12x^{-1/2}=\frac{1}{2\sqrt x}")),
       li('Lös ekvationen', mt(r'\frac{1}{2\sqrt x}=\frac{1}{10}\quad\Rightarrow\quad 2\sqrt x=10\quad\Rightarrow\quad\sqrt x=5')),
       li('Kvadrera', mt(r'x=25'))],
      r'\(x=25\)', 'Derivera √x. När är bråken lika?', 25, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    q = K(DV, 5, p(r"För funktionen \(f(x)=ax^3+bx^2\) gäller att grafen har en tangent med lutningen 0 där \(x=2\) och att \(f'(1)=-9\). Bestäm \(a\) och \(b\)."),
          [li(TERM, mt(r"f'(x)=3ax^2+2bx")),
           li('Lutningen 0 där \\(x=2\\)', mt(r"f'(2)=12a+4b=0\quad\Rightarrow\quad b=-3a")),
           li(r"Använd \(f'(1)=-9\)", mt(r'3a+2b=-9\quad\Rightarrow\quad 3a-6a=-9\quad\Rightarrow\quad a=3') + mt(r'b=-3\cdot3=-9')),
           li('Kontroll', mt(r"f'(x)=9x^2-18x,\qquad f'(2)=36-36=0,\qquad f'(1)=9-18=-9"))],
          r'\(a=3\) och \(b=-9\)', 'Tangenten har lutningen 0 betyder att derivatan är 0 där. Varje villkor ger en ekvation.',
          [3, -9], formaga=('problemlösning', 'procedur'))
    ordnad(q, [3, -9], ['a', 'b'])

    K(DV, 5, p(r'Linjen \(y=8x+k\) är en tangent till kurvan \(y=x^2+2x\). Bestäm \(k\).'),
      [li(r"Tangentens lutning är derivatans värde i tangeringspunkten: \(k=f'(a)\)", mt(r"y'=2x+2=8\quad\Rightarrow\quad x=3")),
       li('Tangeringspunkten ligger på kurvan', mt(r'y=3^2+2\cdot3=15')),
       li('Punkten ligger också på linjen', mt(r'15=8\cdot3+k\quad\Rightarrow\quad k=-9')),
       li('Kontroll', p(r'\(x^2+2x=8x-9\) ger \(x^2-6x+9=(x-3)^2=0\), som bara har lösningen \(x=3\). Linjen och kurvan har en enda gemensam punkt.'))],
      r'\(k=-9\)', 'Var på kurvan är lutningen 8? Den punkten måste också ligga på linjen.', -9, formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
