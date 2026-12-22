r"""Kvalitetslyft fas 5, Ma2c: kvadratkomplettering, sista delen 2.1582–2.1613 (32 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-09 hade samma rubrik i femton facit, den allmänna regeln
”\(x^2+bx=\left(x+\frac b2\right)^2-\left(\frac b2\right)^2\)”, också där uppgiftens egen okända heter \(b\) (2.1600).
Facit hade aligned-block, ⇒ och \quad och allmänna rubriker som ”Jämför”, ”Kontroll”, ”Lös båda”, ”Minimipunkten” och
”Största arean”. Nu visar rubriken kvadreringsregeln för uppgiftens egen halva \(x\)-koefficient, varje beräkning står
en rad i taget och sista steget säger vad formen visar. Svarsraderna säger ”eller” om lösningar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvadratkomplettering-c-2026-12-22.py [--skriv]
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


def halv(h, utv):
    return r'Halva \(x\)-koefficienten är \(' + h + r'\): \(' + utv + r'\)'


def u_2_1582(g):
    return en(
        [li(r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-7)^2=x^2-2\cdot7x+7^2'), mt(r'=x^2-14x+49')),
         li(r'Rutan är halva \(x\)-koefficienten i kvadrat', mt(r'7^2=49'))],
        'Talet i rutan är 49.')


def u_2_1583(g):
    return en(
        [li(halv('4', '(x+4)^2=x^2+8x+16'), p('Kvadraten ger konstanten 16, men uttrycket har 20.')),
         li(r'Lägg till det som fattas: \(20-16=4\)', mt(r'x^2+8x+20=(x+4)^2+4'))],
        r'\(x^2+8x+20=(x+4)^2+4\)')


def u_2_1584(g):
    return en(
        [li(halv('-1', '(x-1)^2=x^2-2x+1'), mt(r'x^2-2x=(x-1)^2-1')),
         li('Lägg till konstanten 6', mt(r'x^2-2x+6=(x-1)^2-1+6'), mt(r'=(x-1)^2+5')),
         li(r'Kontroll: utveckla \((x-1)^2+5\)', mt(r'x^2-2x+1+5=x^2-2x+6'))],
        r'\(x^2-2x+6=(x-1)^2+5\)')


def u_2_1585(g):
    return en(
        [li('Hörnets sidor är 2 och 2', p('Hörnet sitter där de två rektanglarnas korta sidor möts.')),
         li(r'Hörnets area: \(2\cdot2=4\)', p('Med hörnet blir figuren en hel kvadrat:'), mt(r'x^2+4x+4=(x+2)^2'))],
        'Hörnet har arean 4.')


def u_2_1586(g):
    return en(
        [li(halv('-4', '(x-4)^2=x^2-8x+16'), p('Kvadraten ger konstanten 16, men uttrycket har 10.')),
         li(r'Dra bort det som är för mycket: \(16-10=6\)', mt(r'x^2-8x+10=(x-4)^2-6'))],
        r'\((x-4)^2-6\)')


def u_2_1587(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x+5)^2\ge0\)', p(r'Kvadraten är 0 när \(x=-5\).')),
         li(r'Minimipunktens \(y\)-koordinat är \(f(-5)\)', mt(r'f(-5)=0-3=-3'))],
        r'Minimipunkten är \((-5,\ -3)\).')


def u_2_1588(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x-1)^2\ge0\)', p(r'\((x-1)^2\) kan bli 0, men aldrig mindre.')),
         li(r'Minsta värdet antas när \(x=1\)', mt(r'f(1)=0+12=12'))],
        'Det minsta värdet är 12.')


def u_2_1589(g):
    return en(
        [li(r'Kvadratrotsmetoden: \((x-1)^2=25\) ger \(x-1=\pm5\)', mt(r'x-1=\pm\sqrt{25}=\pm5')),
         li('Plusfallet och minusfallet', mt(r'x=1+5=6'), mt(r'x=1-5=-4')),
         li(r'Kontroll med \(x=6\) i \(x^2-2x-24=0\)', mt(r'36-12-24=0'))],
        r'\(x=-4\) eller \(x=6\).')


def u_2_1590(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x-3)^2\ge0\)', p(r'Funktionen är minst när \((x-3)^2=0\).')),
         li(r'Kvadraten är 0 när \(x-3=0\)', mt(r'x=3'), p(r'Då är \(f(3)=1\).'))],
        r'Det minsta värdet antas när \(x=3\).')


def u_2_1591(g):
    return en(
        [li(r'\((x+2)^2\ge0\), så \(-(x+2)^2\le0\)', p('Det som dras bort från 10 är aldrig negativt.')),
         li(r'Största värdet när kvadraten är 0, vid \(x=-2\)', mt(r'g(-2)=10-0=10'))],
        'Det största värdet är 10.')


def u_2_1592(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 8', mt(r'\frac{16}{2}=8')),
         li(r'Lägg till \(8^2=64\): \((x+8)^2=x^2+16x+64\)', mt(r'x^2+16x+64=(x+8)^2'))],
        'Man ska lägga till 64.')


def u_2_1593(g):
    return en(
        [li(r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-6)^2=x^2-12x+36')),
         li('Lägg till 2 och samla konstanterna', mt(r'x^2-12x+36+2'), mt(r'=x^2-12x+38'))],
        r'\(x^2-12x+38\)')


def u_2_1594(g):
    return en(
        [li(halv('2{,}5', '(x+2{,}5)^2=x^2+5x+6{,}25'), mt(r'x^2+5x=(x+2{,}5)^2-6{,}25')),
         li('Lägg till konstanten 4', mt(r'x^2+5x+4'), mt(r'=(x+2{,}5)^2-6{,}25+4'), mt(r'=(x+2{,}5)^2-2{,}25')),
         li(r'Kontroll med \(x=0\)', mt(r'2{,}5^2-2{,}25=6{,}25-2{,}25=4'))],
        r'\(x^2+5x+4=(x+2{,}5)^2-2{,}25\)')


def u_2_1595(g):
    return en(
        [li(halv('1', '(x+1)^2=x^2+2x+1'), mt(r'x^2+2x=(x+1)^2-1')),
         li(r'Ekvationen blir \((x+1)^2=9\)', mt(r'(x+1)^2-1-8=0'), mt(r'(x+1)^2=9')),
         li(r'Kvadratrotsmetoden: \(x+1=\pm3\)', mt(r'x=-1+3=2'), mt(r'x=-1-3=-4'))],
        r'\(x=-4\) eller \(x=2\).')


def u_2_1596(g):
    return en(
        [li(halv('-5', '(x-5)^2=x^2-10x+25'), mt(r'f(x)=(x-5)^2-25+30'), mt(r'f(x)=(x-5)^2+5')),
         li(r'En kvadrat är aldrig negativ: \((x-5)^2\ge0\)', p(r'Den är 0 när \(x=5\), och då är \(f(5)=5\).'))],
        r'Minimipunkten är \((5,\ 5)\).')


def u_2_1597(g):
    return en(
        [li(halv('6', '(x+6)^2=x^2+12x+36'), mt(r'f(x)=(x+6)^2-36+50'), mt(r'f(x)=(x+6)^2+14')),
         li(r'En kvadrat är aldrig negativ: \((x+6)^2\ge0\)', p(r'Det minsta värdet antas när \(x=-6\) och är 14.'))],
        'Det minsta värdet är 14.')


def u_2_1598(g):
    return en(
        [li(halv('-3', '(x-3)^2=x^2-6x+9'), mt(r'x^2-6x=(x-3)^2-9')),
         li(r'Ekvationen blir \((x-3)^2=5\)', mt(r'(x-3)^2-9+4=0'), mt(r'(x-3)^2=5')),
         li(r'Kvadratrotsmetoden: \(x-3=\pm\sqrt5\)', mt(r'x=3+\sqrt5\approx5{,}24'), mt(r'x=3-\sqrt5\approx0{,}76'))],
        r'\(x=3-\sqrt5\) eller \(x=3+\sqrt5\).')


def u_2_1599(g):
    return en(
        [li(r'Termen \(-14x\) ger halva \(x\)-koefficienten \(-7\), så \(b=-7\)', mt(r'(x-7)^2=x^2-14x+49')),
         li(r'Konstanttermen: \(a=49-1\)', mt(r'(x-7)^2-1=x^2-14x+48'), mt(r'a=48'))],
        r'\(a=48\) och \(b=-7\).')


def u_2_1600(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(\frac{b}{2}\)', mt(r'x^2+bx=\left(x+\frac{b}{2}\right)^2-\frac{b^2}{4}')),
         li(r'Minimum när \(x+\frac{b}{2}=0\)', p(r'Då är \(x=-\frac{b}{2}\), och det ska vara 4.')),
         li(r'Lös \(-\frac{b}{2}=4\)', mt(r'b=-8'), p(r'Kontroll: \(x^2-8x=(x-4)^2-16\) har minimum vid \(x=4\).'))],
        r'\(b=-8\)')


def u_2_1601(g):
    return en(
        [li(r'Första kvadreringsregeln: \((x+c)^2=x^2+2cx+c^2\)', p(r'Konstanttermen ska vara 9, så \(c^2=9\).'), mt(r'c=\pm3')),
         li(r'\(x\)-koefficienten är \(b=2c\)', p(r'\(c=3\) ger \(b=6\), och \(c=-3\) ger \(b=-6\).'))],
        r'\(b=-6\) eller \(b=6\).')


def u_2_1602(g):
    return en(
        [li(halv('9', '(x+9)^2=x^2+18x+81'), p('Kvadraten ger konstanten 81, men uttrycket har 90.')),
         li(r'Lägg till det som fattas: \(90-81=9\)', mt(r'x^2+18x+90=(x+9)^2+9'))],
        r'\(x^2+18x+90=(x+9)^2+9\)')


def u_2_1603(g):
    return en(
        [li(halv('2', '(x+2)^2=x^2+4x+4'), mt(r'x^2+4x+7=(x+2)^2-4+7'), mt(r'=(x+2)^2+3')),
         li(r'En kvadrat är aldrig negativ: \((x+2)^2\ge0\)',
            p(r'Därför är \((x+2)^2+3\ge3\) för alla \(x\), och vänsterledet kan aldrig bli 0.'))],
        r'Nej, eftersom \((x+2)^2+3\) alltid är minst 3.')


def u_2_1604(g):
    return en(
        [li(r'Bryt ut 2 ur termerna med \(x\)', mt(r'2x^2+12x+7=2(x^2+6x)+7')),
         li(halv('3', '(x+3)^2=x^2+6x+9'), mt(r'x^2+6x=(x+3)^2-9')),
         li('Multiplicera in 2 och samla konstanterna', mt(r'2\big((x+3)^2-9\big)+7'), mt(r'=2(x+3)^2-18+7'), mt(r'=2(x+3)^2-11'))],
        r'\(2x^2+12x+7=2(x+3)^2-11\)')


def u_2_1605(g):
    return en(
        [li(r'Bryt ut \(-5\) ur termerna med \(t\)', mt(r'h(t)=-5(t^2-4t)+1')),
         li(r'Halva \(t\)-koefficienten är \(-2\): \((t-2)^2=t^2-4t+4\)', mt(r't^2-4t=(t-2)^2-4')),
         li(r'Multiplicera in \(-5\)', mt(r'h(t)=-5(t-2)^2+20+1'), mt(r'h(t)=-5(t-2)^2+21')),
         li(r'\(-5(t-2)^2\) är aldrig större än 0', p(r'Höjden är störst när \(t=2\), och den är då 21 m.'))],
        'Bollens största höjd är 21 m.')


def u_2_1606(g):
    return en(
        [li(halv('-5', '(x-5)^2=x^2-10x+25'), mt(r'f(x)=(x-5)^2-25+k')),
         li(r'Minsta värdet \(k-25\) antas när \(x=5\)', p(r'Minimipunkten är \((5,\ k-25)\).')),
         li(r'Minimipunkten ligger på \(y=3\)', *rader(r'k-25=3', r'k=28'))],
        r'\(k=28\)')


def u_2_1607(g):
    return en(
        [li(r'Utveckla och bryt ut \(-2\)', mt(r'A(x)=40x-2x^2'), mt(r'=-2(x^2-20x)')),
         li(halv('-10', '(x-10)^2=x^2-20x+100'), mt(r'x^2-20x=(x-10)^2-100')),
         li(r'Multiplicera in \(-2\)', mt(r'A(x)=-2(x-10)^2+200')),
         li(r'Arean är störst när kvadraten är 0, vid \(x=10\)', p('Arean är då 200 m², och hagen är 10 m gånger 20 m.'))],
        'Den största arean är 200 m².')


def u_2_1608(g):
    return en(
        [li(r'Dela båda leden med 2 så att \(x^2\)-termen får koefficienten 1', mt(r'x^2-4x-5=0')),
         li(halv('-2', '(x-2)^2=x^2-4x+4'), mt(r'(x-2)^2-4-5=0'), mt(r'(x-2)^2=9')),
         li(r'Kvadratrotsmetoden: \(x-2=\pm3\)', mt(r'x=2+3=5'), mt(r'x=2-3=-1'))],
        r'\(x=-1\) eller \(x=5\).')


def u_2_1609(g):
    return en(
        [li(r'Bryt ut \(-2\) ur termerna med \(x\)', mt(r'f(x)=-2(x^2-6x)-10')),
         li(halv('-3', '(x-3)^2=x^2-6x+9'), mt(r'x^2-6x=(x-3)^2-9')),
         li(r'Multiplicera in \(-2\)', mt(r'f(x)=-2(x-3)^2+18-10'), mt(r'f(x)=-2(x-3)^2+8')),
         li(r'\(-2(x-3)^2\) är aldrig större än 0', p(r'Största värdet är 8 och antas när \(x=3\).'))],
        r'Största värdet är 8, när \(x=3\).')


def u_2_1610(g):
    return en(
        [li(halv('3', '(x+3)^2=x^2+6x+9'), mt(r'x^2+6x+k=(x+3)^2-9+k')),
         li(r'Ekvationen blir \((x+3)^2=9-k\)', p('En kvadrat kan inte vara negativ.')),
         li(r'Inga lösningar när högerledet är negativt', *rader(r'9-k\lt0', r'k\gt9')),
         li(r'Gränsfallet \(k=9\) ger en lösning', p(r'Då är \((x+3)^2=0\), som har lösningen \(x=-3\). Därför ingår inte 9.'))],
        r'\(k\gt9\)')


def u_2_1611(g):
    return en(
        [li(r'Kalla talen \(x\) och \(14-x\)', mt(r'S(x)=x^2+(14-x)^2'), mt(r'=2x^2-28x+196')),
         li('Bryt ut 2 ur termerna med \\(x\\)', mt(r'S(x)=2(x^2-14x)+196')),
         li(halv('-7', '(x-7)^2=x^2-14x+49'), mt(r'S(x)=2\big((x-7)^2-49\big)+196'), mt(r'=2(x-7)^2+98')),
         li(r'Kvadraten är 0 när \(x=7\)', p('Det minsta värdet är 98, när båda talen är 7.'))],
        'Det minsta värdet är 98.')


def u_2_1612(g):
    return en(
        [li(r'Se \(x^4\) som \((x^2)^2\)', mt(r'x^4-4x^2=(x^2)^2-4x^2')),
         li(r'Kvadratkomplettera i \(x^2\): \((x^2-2)^2=x^4-4x^2+4\)', mt(r'x^4-4x^2+10'), mt(r'=(x^2-2)^2-4+10'), mt(r'=(x^2-2)^2+6')),
         li(r'Kvadraten är 0 när \(x^2=2\)', p(r'Det vill säga \(x=\pm\sqrt2\). Då är värdet 6.'))],
        'Det minsta värdet är 6.')


def u_2_1613(g):
    return en(
        [li(r'Avståndet i \(y\)-led: \(d(x)=\text{parabeln}-\text{linjen}\)', mt(r'd(x)=(x^2-4x+7)-(2x-10)'), mt(r'=x^2-6x+17')),
         li(halv('-3', '(x-3)^2=x^2-6x+9'), mt(r'd(x)=(x-3)^2-9+17'), mt(r'=(x-3)^2+8')),
         li(r'Avståndet är minst när \(x=3\)', p(r'Då är det 8. Eftersom \(d(x)\ge8\gt0\) ligger parabeln alltid ovanför linjen.'))],
        'Det minsta avståndet är 8.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
