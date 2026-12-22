r"""Kvalitetslyft fas 5, Ma2c: symmetrilinje_extrempunkt, tredje delen 2.1454–2.1485 (13 av 32 kort ändrade, 2026-12-22).

Korten från påfyllnaden 2026-12-08 har steg och rubriker. Tretton av dem hade aligned-block, \qquad eller rubrikerna
”Svaret” och ”Kontroll” utan innehåll, och några rubriker sa bara ”Största arean” eller ”Minsta värdet”. Nu har de en
räkning per rad och rubriker som säger vad som görs, med formeln utskriven där den används. Övriga 19 kort var redan
bra och är orörda. Uppgiftstexterna, ledtrådarna och svaren är oförändrade. Därmed är hela området omskrivet.

Kör: python3 tools/bygg-fas5-ma2-symmetrilinje-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'symmetrilinje_extrempunkt'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
SYMP = r'Symmetrilinjen för \(x^2+px+q\) är \(x=-\frac{p}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1471(g):
    return en(
        [li(r'Arean som funktion av \(x\): \(A(x)=x(10-x)\)', p(r'Nollställena är \(x=0\) och \(x=10\).')),
         li(SYM, mt(r'x=\frac{0+10}{2}=5'), p(r'Parabeln är nedåtvänd, så arean är störst där.')),
         li(r'Största arean \(A(5)\)', mt(r'A(5)=5\cdot(10-5)=25'),
            p('Båda sidorna är då 5 cm, så rektangeln är en kvadrat.'))],
        'Största arean är 25 cm².')


def u_2_1472(g):
    return en(
        [li(SYMP, p(r'Här är \(p=b\), och figuren visar symmetrilinjen \(x=5\).'), mt(r'-\frac{b}{2}=5'), mt(r'b=-10')),
         li(r'Kontroll: \(x^2-10x+16=(x-2)(x-8)\)', p('Nollställena 2 och 8 har 5 mitt emellan sig.'))],
        r'\(b=-10\)')


def u_2_1473(g):
    return en(
        [li(r'Bryt ut \(-2\): \(V(x)=-2(x^2-20x)-160\)', p(r'Symmetrilinjen för \(x^2-20x\) är \(x=-\frac{-20}{2}=10\).')),
         li(r'Största vinsten \(V(10)\)', p(r'Koefficienten för \(x^2\) är negativ, så vinsten är störst på symmetrilinjen.'),
            mt(r'V(10)=-2\cdot10^2+40\cdot10-160'), mt(r'=-200+400-160=40'),
            p('Den största vinsten är 40 tusen kronor, när företaget tillverkar 10 000 enheter.'))],
        'Den största vinsten är 40 tusen kronor.')


def u_2_1476(g):
    return en(
        [li(SYMP, p(r'Här är \(p=b\), och minimipunkten ligger på symmetrilinjen \(x=4\).'), mt(r'-\frac{b}{2}=4'),
            mt(r'b=-8')),
         li(r'Minsta värdet \(f(4)\) med \(f(x)=x^2-8x+7\)', mt(r'f(4)=4^2-8\cdot4+7'), mt(r'=16-32+7=-9'))],
        r'Det minsta värdet är \(-9\).')


def u_2_1477(g):
    return en(
        [li(r'Nollställena är \(x=0\) och \(x=40\)', p('Där är bollen på marken.')),
         li(SYM, mt(r'x=\frac{0+40}{2}=20')),
         li(r'Största höjden \(y(20)\)', mt(r'y(20)=-0{,}05\cdot20\cdot(20-40)'), mt(r'=-0{,}05\cdot20\cdot(-20)'),
            mt(r'=20'))],
        'Bollen når 20 m.')


def u_2_1478(g):
    return en(
        [li(r'Nollställena \(-1\) och 5 ger \(f(x)=a(x+1)(x-5)\)', p(r'Bara \(a\) är okänt.')),
         li(r'Bestäm \(a\) med \(f(0)=-15\)', mt(r'a\cdot1\cdot(-5)=-15'), mt(r'-5a=-15'), mt(r'a=3')),
         li(SYM, mt(r'x=\frac{-1+5}{2}=2')),
         li(r'Minsta värdet \(f(2)\)', mt(r'f(2)=3\cdot3\cdot(-3)=-27'))],
        r'Det minsta värdet är \(-27\).')


def u_2_1479(g):
    return en(
        [li(SYMP, mt(r'x=-\frac{-4}{2}=2')),
         li(r'Minsta värdet \(f(2)\) uttryckt i \(c\)', mt(r'f(2)=2^2-4\cdot2+c'), mt(r'=c-4')),
         li(r'Minsta värdet ska vara 3: \(c-4=3\)', mt(r'c=7'))],
        r'\(c=7\)')


def u_2_1480(g):
    return en(
        [li(r'Sidan mot väggen är \(40-2x\) m', p(r'De två sidorna ut från väggen är \(x\) m var.'), mt(r'A(x)=x(40-2x)')),
         li(r'Arean är noll när \(x=0\) och när \(40-2x=0\)', mt(r'40-2x=0'), mt(r'x=20'), mt(r'x=\frac{0+20}{2}=10'),
            p('Symmetrilinjen ligger mitt emellan nollställena, och där är arean störst.')),
         li(r'Största arean \(A(10)\)', mt(r'A(10)=10\cdot(40-20)=200'),
            p('Hagen blir 10 m ut från väggen och 20 m längs väggen.'))],
        'Största arean är 200 m².')


def u_2_1481(g):
    return en(
        [li(r'Grafen nuddar \(x\)-axeln i minimipunkten, där \(f(x)=0\)', p('Funktionens minsta värde är 0.')),
         li(SYMP, mt(r'x=-\frac{8}{2}=-4')),
         li(r'Minsta värdet \(f(-4)\) ska vara 0', mt(r'(-4)^2+8\cdot(-4)+c=0'), mt(r'16-32+c=0'), mt(r'c=16')),
         li(r'Kontroll: \(x^2+8x+16=(x+4)^2\)', p(r'Grafen nuddar \(x\)-axeln där \(x=-4\).'))],
        r'\(c=16\)')


def u_2_1482(g):
    return en(
        [li(r'\(f(-1)=f(5)\): symmetrilinjen ligger mitt emellan \(-1\) och 5', mt(r'x=\frac{-1+5}{2}=2')),
         li(r'Minimipunkten \((2,\ -2)\) ger \(f(x)=a(x-2)^2-2\)', p(r'Bara \(a\) är okänt.')),
         li(r'Bestäm \(a\) med \(f(5)=7\)', mt(r'a(5-2)^2-2=7'), mt(r'9a=9'), mt(r'a=1'))],
        r'\(f(x)=(x-2)^2-2\)')


def u_2_1483(g):
    return en(
        [li(r'Intäkten är pris gånger antal: \(I(p)=p(600-4p)\)',
            p(r'Intäkten är noll när \(p=0\) och när \(600-4p=0\), det vill säga \(p=150\).')),
         li(SYM, mt(r'p=\frac{0+150}{2}=75'), p('Parabeln är nedåtvänd, så intäkten är störst där.')),
         li(r'Jämför \(I(75)\) med ett närliggande pris', mt(r'I(75)=75\cdot300=22\,500'),
            mt(r'I(70)=70\cdot320=22\,400'), p('Intäkten är mindre vid 70 kr.'))],
        'Biljettpriset 75 kr ger störst intäkt.')


def u_2_1484(g):
    return en(
        [li(r'Kalla talen \(x\) och \(10-x\)', mt(r'S(x)=x^2+(10-x)^2'), mt(r'=x^2+100-20x+x^2'), mt(r'=2x^2-20x+100')),
         li(r'Bryt ut 2: \(S(x)=2(x^2-10x)+100\)', p(r'Symmetrilinjen är \(x=-\frac{-10}{2}=5\). Parabeln är '
                                                     'uppåtvänd, så summan är minst där.')),
         li(r'Minsta värdet \(S(5)\)', mt(r'S(5)=5^2+5^2=50'), p('Båda talen är då 5.'))],
        'Det minsta värdet är 50.')


def u_2_1485(g):
    return en(
        [li(r'Nollställena: \(x(x+b)=0\) ger \(x=0\) och \(x=-b\)',
            p(r'Eftersom \(b\lt0\) ligger \(-b\) till höger om origo. Triangelns bas är \(-b\).')),
         li(SYM, mt(r'x=-\frac{b}{2}'), mt(r'f\left(-\frac{b}{2}\right)=\frac{b^2}{4}-\frac{b^2}{2}'),
            mt(r'=-\frac{b^2}{4}'), p(r'Minimipunkten ligger \(\frac{b^2}{4}\) under \(x\)-axeln. Det är höjden.')),
         li(r'Triangelns area: \(\frac{\text{bas}\cdot\text{höjd}}{2}=27\)', mt(r'\frac{(-b)\cdot\frac{b^2}{4}}{2}=27'),
            mt(r'-b^3=216'), mt(r'b^3=-216'), mt(r'b=-6')),
         li(r'Kontroll: \(f(x)=x^2-6x\)', p(r'Nollställena är 0 och 6 och minimipunkten är \((3,\ -9)\).'),
            mt(r'\frac{6\cdot9}{2}=27'))],
        r'\(b=-6\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
