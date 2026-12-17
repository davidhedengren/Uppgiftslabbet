r"""Påfyllnad Ma3c deriveringsregler, andra omgången (10 december 2026), omgång 31 i den löpande påfyllnaden.

Området hade 111 kort efter omgång 30. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): mer mängdträning i att derivera polynom (även funktionerna g och h och variabeln t), rötter och negativa
exponenter, produkter och kvoter som skrivs om, derivatans värde, marginalkostnad, hastighet, felsökning, när f'(x) = f(x),
tangentens ekvation, villkor som bestämmer konstanter, tangenter genom en punkt utanför kurvan och en andragradsfunktion ur
villkor på derivatan. Produkt- och kedjeregeln hör till Ma4 och används inte. Inga svar upprepar ett annat kort i området.
Logg: agent/MA3_DERIVERINGSREGLER_2_2026-12-10.md.

  python tools/bygg-ma3-deriveringsregler-2-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('deriveringsregler', 2, ['1b', '1c'], 'ma3 deriveringsregler 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
DP, DV = 'Derivera polynom', 'Beräkna derivatans värde'
POT = r"Deriveringsregeln för potenser: \(f(x)=x^n\ \Rightarrow\ f'(x)=nx^{n-1}\)"
TERM = r"Derivera term för term: \(f(x)=ax^n+bx^m\ \Rightarrow\ f'(x)=anx^{n-1}+bmx^{m-1}\)"
KONST = r"Derivatan av en konstant är noll: \(f(x)=c\ \Rightarrow\ f'(x)=0\)"
ROT = r'Skriv roten som en potens: \(\sqrt x=x^{1/2}\)'
NEG = r'Skriv bråket som en potens: \(\dfrac{1}{x^n}=x^{-n}\)'
TAN = r"Tangentens lutning är derivatans värde: \(k=f'(a)\)"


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
    lika(lambda x: 7 * x ** 3, lambda x: 21 * x * x)
    UT(DP, 1, p(r"Derivera \(f(x)=7x^3\)."),
       [li(POT + ', med en konstant faktor', mt(r"f'(x)=7\cdot3x^2=21x^2"))],
       r"\(f'(x)=21x^2\)", 'Konstanten 7 står kvar. Vad blir derivatan av x³?', svar='21x^2')

    lika(lambda x: x * x - 9 * x + 4, lambda x: 2 * x - 9)
    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=x^2-9x+4\)."),
       [li(TERM, mt(r"f'(x)=2x-9+0=2x-9")),
        li(KONST, p('Konstanten 4 försvinner.'))],
       r"\(f'(x)=2x-9\)", 'Derivera varje term för sig. Vad händer med konstanten?', svar='2x-9')

    lika(lambda x: 4 * x ** 5 - x ** 3, lambda x: 20 * x ** 4 - 3 * x * x)
    UT(DP, 1, p(r"Derivera \(f(x)=4x^5-x^3\)."),
       [li(TERM, mt(r"f'(x)=4\cdot5x^4-3x^2=20x^4-3x^2"))],
       r"\(f'(x)=20x^4-3x^2\)", 'Multiplicera varje koefficient med exponenten och minska exponenten med 1.', svar='20x^4-3x^2')

    UT(DP, 1, p(r"Bestäm \(g'(x)\) då \(g(x)=6x^2-5\)."),
       [li(TERM, mt(r"g'(x)=6\cdot2x-0=12x"))],
       r"\(g'(x)=12x\)", 'Det spelar ingen roll att funktionen heter g. Derivera som vanligt.', svar='12x')

    lika(lambda x: x ** 3 / 6, lambda x: 0.5 * x * x)
    UT(DP, 1, p(r"Derivera \(f(x)=\dfrac{x^3}{6}\)."),
       [li('Skriv om som en konstant gånger en potens', mt(r'f(x)=\frac16x^3')),
        li(POT, mt(r"f'(x)=\frac16\cdot3x^2=\frac12x^2=0{,}5x^2"))],
       r"\(f'(x)=0{,}5x^2\)", 'Se 1/6 som en konstant faktor. Vad blir 3/6?', svar='0.5x^2')

    UT(DP, 1, p(r"En boll kastas rakt upp. Efter \(t\) sekunder är höjden \(h(t)=20t-5t^2\) meter. Bestäm \(h'(t)\)."),
       [li(TERM + r', med variabeln \(t\)', mt(r"h'(t)=20-5\cdot2t=20-10t")),
        li('Tolkning', p(r"\(h'(t)\) är bollens hastighet uppåt i m/s."))],
       r"\(h'(t)=20-10t\)", 'Derivera på samma sätt som när variabeln heter x.', svar='20-10t', formaga=('procedur', 'begrepp'))

    lika(lambda x: 1 - x ** 4, lambda x: -4 * x ** 3)
    UT(DP, 1, p(r"Bestäm \(f'(x)\) då \(f(x)=1-x^4\)."),
       [li(TERM, mt(r"f'(x)=0-4x^3=-4x^3"))],
       r"\(f'(x)=-4x^3\)", 'Konstanten 1 försvinner. Minustecknet framför x⁴ står kvar.', svar='-4x^3')

    K(DV, 1, p(r"Bestäm \(f'(7)\) då \(f(x)=x^2+x\)."),
      [li(TERM, mt(r"f'(x)=2x+1")),
       li(r'Sätt in \(x=7\)', mt(r"f'(7)=2\cdot7+1=15"))],
      r"\(f'(7)=15\)", 'Derivera först. Sätt sedan in x = 7 i derivatan.', 15)

    K(DV, 1, p(r"Bestäm \(f'(-1)\) då \(f(x)=2x^4\)."),
      [li(POT, mt(r"f'(x)=2\cdot4x^3=8x^3")),
       li(r'Sätt in \(x=-1\)', mt(r"f'(-1)=8\cdot(-1)^3=-8"))],
      r"\(f'(-1)=-8\)", r'Derivera först. Vad blir (−1)³?', -8)

    r = r'\(f(x)=x^2+5\)'
    K(DP, 1, p(r"Vilken av funktionerna har derivatan \(f'(x)=2x\)?"),
      [li(TERM, p(r"\(f(x)=x^2+5\) ger \(f'(x)=2x+0=2x\).")),
       li(KONST, p('Konstanten 5 påverkar inte derivatan.'))],
      r, 'Derivera varje alternativ och jämför med 2x.', r, fmt='text', mr=True, formaga=('procedur', 'begrepp'),
      alt=[(r'\(f(x)=2x^2\)', r"Derivatan blir \(4x\), inte \(2x\)."),
           (r'\(f(x)=x^2+2x\)', r"Derivatan blir \(2x+2\). Termen \(2x\) ger 2."),
           (r, None),
           (r'\(f(x)=2\)', 'En konstant har derivatan 0.')])

    K(DV, 1, p(r"Bestäm \(f'(-3)\) då \(f(x)=4x^2\)."),
      [li(POT, mt(r"f'(x)=4\cdot2x=8x")),
       li(r'Sätt in \(x=-3\)', mt(r"f'(-3)=8\cdot(-3)=-24"))],
      r"\(f'(-3)=-24\)", 'Derivera först och sätt sedan in x = −3.', -24)

    lika(lambda x: 2 * x + x * x + x ** 3, lambda x: 3 * x * x + 2 * x + 2)
    UT(DP, 1, p(r"Derivera \(f(x)=2x+x^2+x^3\)."),
       [li(TERM, mt(r"f'(x)=2+2x+3x^2"))],
       r"\(f'(x)=3x^2+2x+2\)", 'Derivera varje term för sig. Ordningen på termerna spelar ingen roll.', svar='3x^2+2x+2')

    # ================================================================== nivå 2
    lika(lambda x: math.sqrt(x) + x, lambda x: 1 / (2 * math.sqrt(x)) + 1)
    UT(DP, 2, p(r"Bestäm \(f'(x)\) då \(f(x)=\sqrt{x}+x\)."),
       [li(ROT, mt(r'f(x)=x^{1/2}+x')),
        li(POT, mt(r"f'(x)=\frac12x^{-1/2}+1=\frac{1}{2\sqrt x}+1"))],
       r"\(f'(x)=\dfrac{1}{2\sqrt x}+1\)", 'Skriv √x som en potens. Derivatan av x är 1.', svar='1/(2*sqrt(x))+1')

    lika(lambda x: 2 / x ** 2, lambda x: -4 / x ** 3)
    UT(DP, 2, p(r"Derivera \(f(x)=\dfrac{2}{x^2}\)."),
       [li(NEG, mt(r'f(x)=2x^{-2}')),
        li(POT, mt(r"f'(x)=2\cdot(-2)x^{-3}=-4x^{-3}=-\frac{4}{x^3}"))],
       r"\(f'(x)=-\dfrac{4}{x^3}\)", 'Skriv bråket som en potens med negativ exponent.', svar='-4/x^3')

    lika(lambda x: x * (4 - x), lambda x: 4 - 2 * x)
    UT(DP, 2, p(r"Derivera \(f(x)=x(4-x)\)."),
       [li('Multiplicera in', mt(r'f(x)=4x-x^2')),
        li(TERM, mt(r"f'(x)=4-2x"))],
       r"\(f'(x)=4-2x\)", 'Multiplicera först in x i parentesen.', svar='4-2x')

    lika(lambda x: (x + 4) * (x - 1), lambda x: 2 * x + 3)
    UT(DP, 2, p(r"Bestäm \(f'(x)\) då \(f(x)=(x+4)(x-1)\)."),
       [li('Multiplicera ihop parenteserna', mt(r'f(x)=x^2-x+4x-4=x^2+3x-4')),
        li(TERM, mt(r"f'(x)=2x+3"))],
       r"\(f'(x)=2x+3\)", 'Multiplicera ihop parenteserna så att du får ett polynom.', svar='2x+3')

    lika(lambda x: (6 * x ** 3 + x * x) / x, lambda x: 12 * x + 1)
    UT(DP, 2, p(r"Derivera \[f(x)=\frac{6x^3+x^2}{x},\qquad x\ne0.\]"),
       [li(r'Dela varje term i täljaren med \(x\)', mt(r'f(x)=6x^2+x')),
        li(TERM, mt(r"f'(x)=12x+1"))],
       r"\(f'(x)=12x+1\)", 'Förenkla bråket först genom att dela varje term med x.', svar='12x+1')

    K(DV, 2, p(r"Bestäm \(f'(4)\) då \(f(x)=10\sqrt{x}\)."),
      [li(ROT, mt(r"f(x)=10x^{1/2}\quad\Rightarrow\quad f'(x)=5x^{-1/2}=\frac{5}{\sqrt x}")),
       li(r'Sätt in \(x=4\)', mt(r"f'(4)=\frac{5}{\sqrt4}=\frac52=2{,}5"))],
      r"\(f'(4)=2{,}5\)", 'Skriv roten som en potens och derivera. Sätt sedan in x = 4.', 2.5)

    K(DV, 2, p(r"Bestäm \(f'(0{,}5)\) då \(f(x)=\dfrac{1}{x^2}\)."),
      [li(NEG, mt(r"f(x)=x^{-2}\quad\Rightarrow\quad f'(x)=-2x^{-3}=-\frac{2}{x^3}")),
       li(r'Sätt in \(x=0{,}5\)', mt(r"f'(0{,}5)=-\frac{2}{0{,}125}=-16"))],
      r"\(f'(0{,}5)=-16\)", 'Derivera x^(−2). Vad blir 0,5³?', -16)

    K(DV, 2, p(r"Kostnaden för att tillverka \(x\) stolar är \(K(x)=0{,}02x^2+3x+400\) kr. Beräkna \(K'(350)\) och tolka svaret."),
      [li(TERM, mt(r"K'(x)=0{,}04x+3")),
       li(r'Sätt in \(x=350\)', mt(r"K'(350)=0{,}04\cdot350+3=14+3=17")),
       li('Tolkning', p('När 350 stolar tillverkas ökar kostnaden med 17 kr för varje extra stol.'))],
      r"\(K'(350)=17\), så nästa stol kostar 17 kr att tillverka.", 'Derivera K(x). Vad betyder derivatan i det här sammanhanget?',
      17, enhet='kr', mr=True, formaga=('procedur', 'modellering'))

    r = r"\(f'(x)=\dfrac{3}{\sqrt x}\)"
    K(DP, 2, p(r"Alex deriverar \(f(x)=6\sqrt{x}\) och får \(f'(x)=3\sqrt{x}\). Vilket är rätt svar?"),
      [li(ROT, mt(r'f(x)=6x^{1/2}')),
       li(POT, mt(r"f'(x)=6\cdot\frac12x^{-1/2}=3x^{-1/2}=\frac{3}{\sqrt x}")),
       li('Alex fel', p(r'Exponenten \(\frac12\) ska minska med 1 och bli \(-\frac12\). Alex behöll exponenten \(\frac12\).'))],
      r, r'Vad blir 1/2 − 1? En negativ exponent ger ett bråk.', r, fmt='text', mr=True, formaga=('procedur', 'begrepp'),
      alt=[(r"\(f'(x)=3\sqrt{x}\)", 'Det är Alex svar. Exponenten ska minska från 1/2 till −1/2.'),
           (r"\(f'(x)=\dfrac{6}{\sqrt x}\)", 'Exponenten 1/2 ska multipliceras med 6, så det blir 3 i täljaren.'),
           (r, None),
           (r"\(f'(x)=\dfrac{3}{x}\)", r'\(x^{-1/2}\) är \(\frac{1}{\sqrt x}\), inte \(\frac1x\).')])

    K(DV, 2, p(r'En partikel har efter \(t\) sekunder rört sig \(s(t)=2t^3\) meter. Hur stor är hastigheten efter 2 sekunder?'),
      [li(POT, mt(r"s'(t)=2\cdot3t^2=6t^2")),
       li(r"Hastigheten är \(s'(t)\). Sätt in \(t=2\)", mt(r"s'(2)=6\cdot2^2=24"))],
      r'Hastigheten är 24 m/s.', 'Hastigheten är derivatan av sträckan.', 24, enhet='m/s', formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    lika(lambda x: (x * x + 1) ** 2, lambda x: 4 * x ** 3 + 4 * x)
    UT(DP, 3, p(r"Derivera \(f(x)=(x^2+1)^2\)."),
       [li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'f(x)=x^4+2x^2+1')),
        li(TERM, mt(r"f'(x)=4x^3+4x"))],
       r"\(f'(x)=4x^3+4x\)", 'Utveckla kvadraten med kvadreringsregeln. Derivera sedan term för term.', svar='4x^3+4x', formaga=('procedur', 'problemlösning'))

    K(DV, 3, p(r"För vilka \(x\) är \(f'(x)=f(x)\) om \(f(x)=x^2\)?"),
      [li(POT, mt(r"f'(x)=2x")),
       li('Ställ upp ekvationen', mt(r'2x=x^2\quad\Rightarrow\quad x^2-2x=0\quad\Rightarrow\quad x(x-2)=0')),
       li(r'Nollproduktmetoden: \(A\cdot B=0\) om \(A=0\) eller \(B=0\)', mt(r'x=0\quad\text{eller}\quad x=2'))],
      r'\(x=0\) eller \(x=2\)', r'Derivera och sätt derivatan lika med funktionen. Dela inte med x.', [0, 2], mangd='x',
      formaga=('procedur', 'problemlösning'))

    K(DV, 3, p(r"För vilka \(x\) är \(f'(x)=-9\) om \(f(x)=x^3-6x^2\)?"),
      [li(TERM, mt(r"f'(x)=3x^2-12x")),
       li('Ställ upp ekvationen och dela med 3', mt(r'3x^2-12x=-9\quad\Rightarrow\quad x^2-4x+3=0')),
       li(r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', mt(r'x=2\pm\sqrt{4-3}=2\pm1'))],
      r'\(x=1\) eller \(x=3\)', 'Derivera och sätt derivatan lika med −9. Du får en andragradsekvation.', [1, 3], mangd='x',
      formaga=('procedur', 'problemlösning'))

    K(DV, 3, p(r"För funktionen \(f(x)=a\sqrt{x}\) gäller att \(f'(4)=5\). Bestäm konstanten \(a\)."),
      [li(ROT, mt(r"f(x)=ax^{1/2}\quad\Rightarrow\quad f'(x)=\frac a2x^{-1/2}=\frac{a}{2\sqrt x}")),
       li(r"Använd \(f'(4)=5\)", mt(r'\frac{a}{2\cdot2}=5\quad\Rightarrow\quad a=20'))],
      r'\(a=20\)', 'Derivera med a som en konstant. Sätt sedan in x = 4.', 20, formaga=('procedur', 'problemlösning'))

    UT(DV, 3, p(r'Bestäm ekvationen för tangenten till kurvan \(y=x^3-2x\) i punkten där \(x=1\).'),
       [li(TAN, mt(r"y'=3x^2-2\quad\Rightarrow\quad k=3\cdot1^2-2=1")),
        li(r'Tangeringspunkten: sätt in \(x=1\) i kurvans ekvation', mt(r'y=1-2=-1') + p(r'Punkten är \((1,\ -1)\).')),
        li(r'Räta linjens ekvation: \(y=kx+m\)', mt(r'-1=1\cdot1+m\quad\Rightarrow\quad m=-2'))],
       r'Tangenten är \(y=x-2\).', 'Tangentens lutning är derivatans värde. Vilken punkt på kurvan går tangenten genom?',
       svar='y=x-2', mr=False, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    q = K(DV, 4, p(r"För funktionen \(f(x)=x^3+ax^2+bx\) gäller att \(f'(1)=0\) och \(f'(-1)=8\). Bestäm konstanterna \(a\) och \(b\)."),
          [li(TERM, mt(r"f'(x)=3x^2+2ax+b")),
           li('Ställ upp ett ekvationssystem', mt(r"f'(1)=3+2a+b=0,\qquad f'(-1)=3-2a+b=8")),
           li('Subtrahera den andra ekvationen från den första', mt(r'4a=-8\quad\Rightarrow\quad a=-2,\qquad b=-3-2a=1')),
           li('Kontroll', mt(r"f'(x)=3x^2-4x+1,\qquad f'(1)=0,\qquad f'(-1)=3+4+1=8"))],
          r'\(a=-2\) och \(b=1\)', 'Derivera. Varje villkor ger en ekvation med a och b.', [-2, 1], formaga=('problemlösning', 'procedur'))
    ordnad(q, [-2, 1], ['a', 'b'])

    K(DV, 4, p(r'I vilka punkter på kurvan \(y=x^3\) är tangenten parallell med linjen \(y=27x\)? Ange punkternas \(x\)-koordinater.'),
      [li(r'Parallella linjer har samma riktningskoefficient: \(k_1=k_2\)', p(r'Tangenten ska ha lutningen 27.')),
       li(TAN, mt(r"y'=3x^2=27\quad\Rightarrow\quad x^2=9\quad\Rightarrow\quad x=\pm3")),
       li('Punkterna', p(r'\((-3,\ -27)\) och \((3,\ 27)\).'))],
      r'\(x=-3\) eller \(x=3\)', 'Vilken lutning har linjen? Var har kurvan samma lutning?', [-3, 3], mangd='x',
      formaga=('problemlösning', 'begrepp'))

    K(DV, 4, p(r"För funktionen \(f(x)=x^n\), där \(n\) är ett positivt heltal, gäller att \(f'(1)=6\). Bestäm \(f'(2)\)."),
      [li(POT, mt(r"f'(x)=nx^{n-1}")),
       li(r"Använd \(f'(1)=6\)", mt(r'n\cdot1^{n-1}=n=6')),
       li(r'Sätt in \(x=2\) med \(n=6\)', mt(r"f'(2)=6\cdot2^5=6\cdot32=192"))],
      r"\(f'(2)=192\)", r'Vad blir 1 upphöjt till något? Det ger n direkt.', 192, formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    K(DV, 5, p(r'Från punkten \((1,\ -3)\) dras tangenter till kurvan \(y=x^2\). Bestäm tangenternas riktningskoefficienter.'),
      [li(TAN + r'. Tangenten i punkten \((a,\ a^2)\)', mt(r"k=2a,\qquad y=2a\cdot x+m")),
       li(r'Tangeringspunkten ligger på tangenten', mt(r'a^2=2a\cdot a+m\quad\Rightarrow\quad m=-a^2') + mt(r'y=2ax-a^2')),
       li(r'Tangenten går genom \((1,\ -3)\)', mt(r'-3=2a-a^2\quad\Rightarrow\quad a^2-2a-3=0\quad\Rightarrow\quad a=1\pm2')),
       li('Riktningskoefficienterna', p(r'\(a=3\) ger \(k=6\) och tangenten \(y=6x-9\). \(a=-1\) ger \(k=-2\) och tangenten \(y=-2x-1\).'))],
      r'\(k=-2\) eller \(k=6\)', 'Skriv tangenten i en punkt (a, a²) med a som okänd. Tangenten ska gå genom (1, −3).',
      [-2, 6], mangd='k', formaga=('problemlösning', 'resonemang'))

    for x in (0, 1, 3):
        assert (x * x - 4 * x + 3) == [3, 0, 0][(0, 1, 3).index(x)]
    UT(DV, 5, p(r"En andragradsfunktion \(f(x)=ax^2+bx+c\) har \(f(0)=3\), \(f'(0)=-4\) och \(f'(2)=0\). Bestäm \(f(x)\)."),
       [li(TERM, mt(r"f'(x)=2ax+b")),
        li('Använd villkoren', mt(r"f(0)=c=3,\qquad f'(0)=b=-4,\qquad f'(2)=4a+b=0\quad\Rightarrow\quad a=1")),
        li('Kontroll', mt(r"f(x)=x^2-4x+3,\qquad f'(x)=2x-4,\qquad f'(2)=0"))],
       r'\(f(x)=x^2-4x+3\)', 'Sätt in x = 0 i både f(x) och f′(x). Det ger c och b direkt.', svar='x^2-4x+3', mr=False,
       formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
