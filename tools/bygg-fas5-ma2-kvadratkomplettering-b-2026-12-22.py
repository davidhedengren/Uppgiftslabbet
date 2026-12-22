r"""Kvalitetslyft fas 5, Ma2c: kvadratkomplettering, andra delen 2.1000–2.1011 och 2.1229–2.1234 (18 uppgifter, 2026-12-22).

Sex facit (2.1003–2.1006, 2.1009, 2.1011) bestod av den allmänna regeln \(x^2+bx+c=\left(x+\frac b2\right)^2-\ldots\)
och en enda lång rad, och 2.1010 hade fyra formelrader utan rubrik. 2.1002, 2.1007 och 2.1008 hade ⇒ och \qquad, och
2.1229–2.1234 hade gathered-block. Nu visar rubriken kvadreringsregeln för uppgiftens egen halva \(x\)-koefficient,
konstanten justeras i ett eget steg och varje beräkning står en rad i taget. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvadratkomplettering-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvadratkomplettering'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_2_1000(g):
    return en(
        [li(r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(x+4)^2=x^2+2\cdot4\cdot x+4^2'), mt(r'=x^2+8x+16')),
         li(r'Jämför med \(x^2+8x+\square\)', p(r'Rutan ska vara \(4^2=16\), halva \(x\)-koefficienten i kvadrat.'))],
        '16')


def u_2_1001(g):
    return en(
        [li('Rektanglarna har sidorna \\(x\\) och 3', p(r'Hörnet som saknas har därför sidan 3 åt båda hållen.')),
         li(r'Hörnet är en kvadrat med arean \(3\cdot3=9\)', p(r'Med hörnet blir figuren en hel kvadrat:'), mt(r'x^2+6x+9=(x+3)^2'))],
        '9')


def u_2_1002(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-5\)', mt(r'\frac{-10}{2}=-5')),
         li(r'Lägg till \((-5)^2=25\): \((x-5)^2=x^2-10x+25\)', mt(r'x^2-10x+25=(x-5)^2'))],
        '25')


def u_2_1003(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 1: \((x+1)^2=x^2+2x+1\)', p('Kvadraten ger konstanten 1, men uttrycket har 5.')),
         li(r'Lägg till det som fattas: \(5-1=4\)', mt(r'x^2+2x+5=(x+1)^2+4'))],
        r'\((x+1)^2+4\)')


def u_2_1004(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-2\): \((x-2)^2=x^2-4x+4\)', mt(r'x^2-4x=(x-2)^2-4')),
         li('Lägg till konstanten 7', mt(r'x^2-4x+7=(x-2)^2-4+7'), mt(r'=(x-2)^2+3'))],
        r'\((x-2)^2+3\)')


def u_2_1005(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 3: \((x+3)^2=x^2+6x+9\)', p('Kvadraten ger 9 som uttrycket inte har.')),
         li('Dra bort 9 igen så att uttrycket inte ändras', mt(r'x^2+6x=(x+3)^2-9')),
         li(r'Kontroll med \(x=1\)', mt(r'1+6=7'), mt(r'4^2-9=7'))],
        r'\((x+3)^2-9\)')


def u_2_1006(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-6\): \((x-6)^2=x^2-12x+36\)', p('Kvadraten ger konstanten 36, men uttrycket har 30.')),
         li(r'Dra bort det som är för mycket: \(36-30=6\)', mt(r'x^2-12x+30=(x-6)^2-6'), p(r'Nu finns \(x\) bara i kvadraten.'))],
        r'\((x-6)^2-6\)')


def u_2_1007(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x+1)^2\ge0\)', p(r'Kvadraten är 0 när \(x=-1\).')),
         li(r'Minimipunktens \(y\)-koordinat är \(f(-1)\)', mt(r'f(-1)=0-6=-6'))],
        r'\((-1,-6)\)')


def u_2_1008(g):
    return en(
        [li(r'Kvadratrotsmetoden: \((x-3)^2=16\) ger \(x-3=\pm4\)', mt(r'x-3=\pm\sqrt{16}=\pm4')),
         li('Plusfallet och minusfallet', mt(r'x=3+4=7'), mt(r'x=3-4=-1')),
         li(r'Kontroll med \(x=-1\) i \(x^2-6x-7=0\)', mt(r'1+6-7=0'))],
        r'\(x=7\) eller \(x=-1\)')


def u_2_1009(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 5: \((x+5)^2=x^2+10x+25\)', p('Kvadraten ger konstanten 25, men uttrycket har 18.')),
         li(r'Dra bort det som är för mycket: \(25-18=7\)', mt(r'x^2+10x+18=(x+5)^2-7'))],
        r'\((x+5)^2-7\)')


def u_2_1010(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 2: \((x+2)^2=x^2+4x+4\)', mt(r'x^2+4x-5=(x+2)^2-4-5'), mt(r'=(x+2)^2-9')),
         li(r'Ekvationen blir \((x+2)^2=9\)', mt(r'(x+2)^2-9=0'), mt(r'(x+2)^2=9')),
         li(r'Kvadratrotsmetoden: \(x+2=\pm3\)', mt(r'x=-2+3=1'), mt(r'x=-2-3=-5'))],
        r'\(x=1\) eller \(x=-5\)')


def u_2_1011(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-1\): \((x-1)^2=x^2-2x+1\)', mt(r'f(x)=(x-1)^2-1+8'), mt(r'f(x)=(x-1)^2+7')),
         li(r'En kvadrat är aldrig negativ: \((x-1)^2\ge0\)', p(r'Kvadraten är 0 när \(x=1\). Då är \(f(1)=7\).'))],
        '7')


def u_2_1229(g):
    return en(
        [li(r'Rektanglarna är tillsammans \(10x\)', p(r'Varje rektangel har sidorna \(x\) och 5, så \(x^2+10x\) är kvadraten och två rektanglar \(5x\).')),
         li(r'Biten som saknas är en kvadrat med sidan 5: \((x+5)^2=x^2+10x+25\)',
            p(r'Med biten blir figuren en hel kvadrat med sidan \(x+5\).')),
         li('Lägg till 25 och dra bort 25 igen', mt(r'x^2+10x+18'), mt(r'=(x+5)^2-25+18'), mt(r'=(x+5)^2-7'))],
        r'\((x+5)^2-7\)')


def u_2_1230(g):
    return en(
        [li(r'Bryt ut \(-1\) ur de två första termerna', mt(r'f(x)=-(x^2-4x)+1')),
         li(r'Kvadratkomplettera parentesen: \((x-2)^2=x^2-4x+4\)', mt(r'x^2-4x=(x-2)^2-4')),
         li('Sätt in; minustecknet gäller båda termerna', mt(r'f(x)=-\big((x-2)^2-4\big)+1'), mt(r'f(x)=-(x-2)^2+5')),
         li(r'\(-(x-2)^2\) är aldrig större än 0', p(r'Det största värdet är 5, när \(x-2=0\), det vill säga \(x=2\).'))],
        r'Största värdet är 5, och det antas när \(x=2\).')


def u_2_1231(g):
    return en(
        [li('Multiplicera ut och ordna termerna', mt(r'A(x)=12x-x^2'), mt(r'=-(x^2-12x)')),
         li(r'Kvadratkomplettera: \((x-6)^2=x^2-12x+36\)', mt(r'x^2-12x=(x-6)^2-36')),
         li('Sätt in; minustecknet gäller båda termerna', mt(r'A(x)=-\big((x-6)^2-36\big)'), mt(r'A(x)=-(x-6)^2+36')),
         li('Arean är som störst när kvadraten är 0',
            p(r'När \(x=6\) är arean 36 m². Båda sidorna är då 6 m, så rektangeln är en kvadrat.'))],
        'Den största arean är 36 m².')


def u_2_1232(g):
    return en(
        [li(r'Utveckla Alices kvadrat: \((x-5)^2=x^2-10x+25\)', p(r'Kvadraten ger konstanten 25 som inte fanns i uttrycket.')),
         li('25 måste dras bort igen', p('Alice har glömt det, så hennes uttryck är 25 för stort.')),
         li('Rätt kvadratkomplettering', mt(r'x^2-10x+7'), mt(r'=(x-5)^2-25+7'), mt(r'=(x-5)^2-18'))],
        r'Eleven har inte dragit bort 25. Rätt är \((x-5)^2-18\).')


def u_2_1233(g):
    return en(
        [li(r'Läs av minimipunkten: \((3,\ 2)\)', p(r'Koefficienten framför \(x^2\) är 1.')),
         li(r'Minimipunkten \((p,\ q)\) ger formen \((x-p)^2+q\)', mt(r'f(x)=(x-3)^2+2')),
         li(r'Utveckla och jämför med \(x^2+bx+c\)', mt(r'(x-3)^2+2=x^2-6x+9+2'), mt(r'=x^2-6x+11')),
         li(r'Kontroll med skärningen med \(y\)-axeln', p(r'\(f(0)=11\), som i grafen.'))],
        r'\(b=-6\) och \(c=11\)')


def u_2_1234(g):
    return en(
        [li(r'Multiplicera ihop parenteserna \((x-1)(x-5)\)', mt(r'x^2-5x-x+5'), mt(r'=x^2-6x+5')),
         li(r'Halva \(x\)-koefficienten är \(-3\): \((x-3)^2=x^2-6x+9\)', mt(r'x^2-6x+5=(x-3)^2-9+5'), mt(r'=(x-3)^2-4')),
         li(r'Kvadraten är som minst 0, när \(x=3\)', p(r'Det minsta värdet är \(-4\).'),
            mt(r'(3-1)(3-5)=2\cdot(-2)=-4'))],
        r'Det minsta värdet är \(-4\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
