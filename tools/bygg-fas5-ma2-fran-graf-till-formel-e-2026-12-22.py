r"""Kvalitetslyft fas 5, Ma2c: fran_graf_till_formel, femte delen 2.1444–2.1453 (10 kort, 2026-12-22).

De svåraste korten från påfyllnaden 2026-12-08 (nivå 3–5). Alla hade aligned-block med flera rader, och de flesta hade
rubrikerna ”Svaret” eller ”Kontroll” utan innehåll. Nu har de en räkning per rad, och varje rubrik säger vad som görs.
I 2.1452 och 2.1453 står p och q utskrivna före pq-formeln. Ledtrådarna och svaren är oförändrade. Därmed är hela
området omskrivet.

Kör: python3 tools/bygg-fas5-ma2-fran-graf-till-formel-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'fran_graf_till_formel'
TOPP = r'Med extrempunkten \((h,\ k)\) kan funktionen skrivas \(f(x)=a(x-h)^2+k\)'
FAKT = r'Ett nollställe \(x=r\) ger faktorn \((x-r)\)'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1444(g):
    return en(
        [li(TOPP, p(r'Minimipunkten \((-2,\ -3)\) ger \(f(x)=a(x+2)^2-3\).')),
         li(r'Sätt in \((0,\ 5)\) och lös ut \(a\)', mt(r'a(0+2)^2-3=5'), mt(r'4a=8'), mt(r'a=2'),
            mt(r'f(x)=2(x+2)^2-3')),
         li(r'Kontroll med symmetrin kring \(x=-2\)', mt(r'f(-4)=2\cdot(-2)^2-3=5'),
            p(r'\(f(-4)=f(0)\), som det ska vara när \(-4\) och 0 ligger lika långt från \(x=-2\).'))],
        r'\(f(x)=2(x+2)^2-3\)')


def u_2_1445(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-1)(x-5)')),
         li(r'Största värdet antas på symmetrilinjen \(x=\frac{1+5}{2}=3\)', p(r'Det betyder att \(f(3)=8\).')),
         li(r'Sätt in \(x=3\) och lös ut \(a\)', mt(r'a(3-1)(3-5)=8'), mt(r'-4a=8'), mt(r'a=-2'),
            p(r'\(a\lt0\), så parabeln har ett största värde, som det ska.'))],
        r'\(f(x)=-2(x-1)(x-5)\)')


def u_2_1446(g):
    return en(
        [li(FAKT, p(r'Nollställena \(-1\) och 4 ger \(f(x)=a(x+1)(x-4)\).')),
         li(r'Sätt in \((0,\ 2)\) och lös ut \(a\)', mt(r'a\cdot1\cdot(-4)=2'), mt(r'-4a=2'), mt(r'a=-0{,}5')),
         li(r'Multiplicera ut till \(ax^2+bx+c\)', mt(r'(x+1)(x-4)=x^2-3x-4'), mt(r'f(x)=-0{,}5(x^2-3x-4)'),
            mt(r'=-0{,}5x^2+1{,}5x+2'))],
        r'\(a=-0{,}5\), \(b=1{,}5\) och \(c=2\).')


def u_2_1447(g):
    return en(
        [li(TOPP, p(r'Den högsta punkten \((4,\ 6)\) ger \(y=a(x-4)^2+6\).')),
         li(r'Sätt in startpunkten \((0,\ 2)\) och lös ut \(a\)', mt(r'a(0-4)^2+6=2'), mt(r'16a=-4'), mt(r'a=-0{,}25'),
            mt(r'y=-0{,}25(x-4)^2+6'))],
        r'\(y=-0{,}25(x-4)^2+6\)')


def u_2_1448(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+4)(x-2)')),
         li(r'Sätt in \((0,\ 4)\) och lös ut \(a\)', mt(r'a\cdot4\cdot(-2)=4'), mt(r'-8a=4'), mt(r'a=-0{,}5')),
         li(r'Största värdet på symmetrilinjen \(x=\frac{-4+2}{2}=-1\)',
            p(r'\(a\lt0\), så parabeln har sitt största värde där.'), mt(r'f(-1)=-0{,}5\cdot3\cdot(-3)'), mt(r'=4{,}5'))],
        'Det största värdet är 4,5.')


def u_2_1449(g):
    return en(
        [li('Lägg origo vid marken mitt i öppningen',
            p(r'Nollställena är \(x=-5\) och \(x=5\), och den högsta punkten är \((0,\ 5)\).')),
         li(r'Formel: \(y=a(x+5)(x-5)\) med punkten \((0,\ 5)\)', mt(r'a\cdot5\cdot(-5)=5'), mt(r'-25a=5'),
            mt(r'a=-0{,}2'), mt(r'y=-0{,}2(x^2-25)=-0{,}2x^2+5')),
         li(r'Lastbilens övre hörn ligger 1,5 m från mitten: \(y(1{,}5)\)', mt(r'y(1{,}5)=-0{,}2\cdot1{,}5^2+5'),
            mt(r'=-0{,}45+5=4{,}55'), p('Taket är 4,55 m högt där, så lastbilen får vara högst 4,55 m hög.'))],
        'Högst 4,55 m.')


def u_2_1450(g):
    return en(
        [li(r'Sätt in båda punkterna i \(f(x)=x^2+bx+c\)', p(r'\((1,\ 2)\) ger'), mt(r'1+b+c=2'),
            p(r'\((3,\ 0)\) ger'), mt(r'9+3b+c=0')),
         li(r'Subtrahera den första ekvationen från den andra så att \(c\) försvinner', mt(r'8+2b=-2'), mt(r'2b=-10'),
            mt(r'b=-5')),
         li(r'Sätt in \(b=-5\) i den första ekvationen', mt(r'1-5+c=2'), mt(r'c=6')),
         li(r'Kontroll: \(x^2-5x+6=(x-2)(x-3)\)', mt(r'f(1)=(-1)\cdot(-2)=2'), mt(r'f(3)=1\cdot0=0'))],
        r'\(b=-5\) och \(c=6\).')


def u_2_1451(g):
    return en(
        [li(r'\(c=f(0)=1\)', p(r'Grafen skär \(y\)-axeln i 1.')),
         li(r'Symmetrin: \(f(4)=f(0)=1\)', p(r'0 och 4 ligger lika långt från \(x=2\). Därför är \(f(x)-1\) noll när '
                                            r'\(x=0\) och \(x=4\), så \(f(x)-1=ax(x-4)\).')),
         li(r'Sätt in \((1,\ -2)\) i \(f(x)=ax(x-4)+1\)', mt(r'a\cdot1\cdot(-3)+1=-2'), mt(r'-3a=-3'), mt(r'a=1')),
         li('Multiplicera ut', mt(r'f(x)=x(x-4)+1'), mt(r'=x^2-4x+1'))],
        r'\(f(x)=x^2-4x+1\)')


def u_2_1452(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-r)(x-r-4)'), p(r'Symmetrilinjen är \(x=r+2\), mitt emellan nollställena.')),
         li(r'Minsta värdet \(f(r+2)=-2\) ger \(a\)', mt(r'f(r+2)=a\cdot2\cdot(-2)=-4a'), mt(r'-4a=-2'),
            mt(r'a=0{,}5')),
         li(r'Sätt in \((0,\ 6)\) och skriv ekvationen på normalform', mt(r'0{,}5\cdot(-r)\cdot(-r-4)=6'),
            mt(r'0{,}5(r^2+4r)=6'), mt(r'r^2+4r-12=0')),
         li(PQ, p(r'Här är \(p=4\) och \(q=-12\).'), mt(r'r=-2\pm\sqrt{4+12}'), mt(r'r=-2\pm4'),
            mt(r'r=2\ \text{eller}\ r=-6')),
         li(r'Symmetrilinjen \(x=r+2\) ska ligga till höger om \(y\)-axeln',
            p(r'\(r=2\) ger \(x=4\), men \(r=-6\) ger \(x=-4\). Då är \(r=2\) och nollställena 2 och 6.'),
            mt(r'f(x)=0{,}5(x-2)(x-6)'))],
        r'\(f(x)=0{,}5(x-2)(x-6)\)')


def u_2_1453(g):
    return en(
        [li(r'Symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac{b}{2}\)', p(r'Minimipunkten har \(x=-\frac{b}{2}\).')),
         li(r'Minsta värdet \(f\left(-\frac{b}{2}\right)\)', mt(r'f\left(-\frac{b}{2}\right)=\frac{b^2}{4}-\frac{b^2}{2}+2'),
            mt(r'=2-\frac{b^2}{4}')),
         li(r'På linjen \(y=x\) är \(y\)-koordinaten lika med \(x\)-koordinaten', mt(r'2-\frac{b^2}{4}=-\frac{b}{2}'),
            p(r'Multiplicera båda leden med \(-4\).'), mt(r'b^2-8=2b'), mt(r'b^2-2b-8=0')),
         li(PQ, p(r'Här är \(p=-2\) och \(q=-8\).'), mt(r'b=1\pm\sqrt{1+8}'), mt(r'b=1\pm3'),
            mt(r'b=4\ \text{eller}\ b=-2')),
         li(r'Kontroll: minimipunkterna ligger på \(y=x\)',
            p(r'\(b=4\) ger minimipunkten \((-2,\ -2)\) och \(b=-2\) ger \((1,\ 1)\).'))],
        r'\(b=-2\) eller \(b=4\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
