r"""Kvalitetslyft fas 5, Ma2c: fran_graf_till_formel, tredje delen 2.1049–2.1060 (11 av 12 uppgifter, 2026-12-22).

Korten är avläsningsuppgifter på nivå 1–2 från omgång 2. Facit var ett eller två stycken utan rubriker, med ⇒,
\quad och ”x-axeln” som vanlig text. Nu har varje facit två eller tre steg: vad som läses av i grafen och vilken regel
som ger svaret. Ledtråden i 2.1051 använder \(r\) för nollstället, eftersom \(a\) i övrigt är koefficienten för
\(x^2\). 2.1055 har redan steg med rubriker och är orörd. Avläsningarna är kontrollerade i figurerna och svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-fran-graf-till-formel-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'fran_graf_till_formel'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1049(g):
    return en(
        [li(r'Sätt in \(x=0\): \(y=0^2+b\cdot0+c=c\)', p(r'\(c\) är alltså \(y\)-värdet där grafen skär \(y\)-axeln.')),
         li(r'Läs av skärningen med \(y\)-axeln', p(r'Grafen skär \(y\)-axeln i \((0,\ 3)\).'), mt(r'c=3'))],
        r'\(c=3\)')


def u_2_1050(g):
    return en(
        [li('Parabeln är nedåtvänd', p('Grafen har en högsta punkt och går nedåt åt båda hållen.')),
         li(r'Tecknet på \(a\) avgör hur parabeln vänder', p(r'\(a\gt0\) ger en uppåtvänd parabel och \(a\lt0\) en '
                                                            r'nedåtvänd. Därför är \(a\) negativt.'))],
        r'\(a\) är negativt.')


def u_2_1051(g):
    return en(
        [li(r'Läs av nollställena där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln i \(x=2\) och \(x=5\).')),
         li(r'Varje nollställe \(x=r\) ger faktorn \((x-r)\)', p(r'Koefficienten för \(x^2\) är 1, så det behövs ingen '
                                                               'faktor framför parenteserna.'), mt(r'f(x)=(x-2)(x-5)'))],
        r'\(f(x)=(x-2)(x-5)\)',
        ledtrad=r'Ett nollställe \(x=r\) ger faktorn \((x-r)\).')


def u_2_1052(g):
    return en(
        [li('Läs av minimipunkten', p(r'Grafens lägsta punkt är \((1,\ -4)\).')),
         li(r'I \(f(x)=(x-h)^2+k\) är minimipunkten \((h,\ k)\)', mt(r'h=1'), mt(r'k=-4'), mt(r'f(x)=(x-1)^2-4'))],
        r'\(f(x)=(x-1)^2-4\)')


def u_2_1053(g):
    return en(
        [li(r'Nollställena \(x=-3\) och \(x=1\) ger faktorerna', p(r'Koefficienten för \(x^2\) är 1.'),
            mt(r'y=(x+3)(x-1)')),
         li('Multiplicera varje term i den första parentesen med varje term i den andra', mt(r'y=x^2-x+3x-3'),
            mt(r'=x^2+2x-3')),
         li(r'Kontroll: grafen skär \(y\)-axeln i \(c=-3\)', p(r'Det stämmer med punkten \((0,\ -3)\) i figuren.'))],
        r'\(y=x^2+2x-3\)')


def u_2_1054(g):
    return en(
        [li(r'Symmetrilinjen för \(y=x^2+bx+c\) är \(x=-\frac{b}{2}\)',
            p(r'Det är samma uttryck som \(-\frac{p}{2}\) i pq-formeln.')),
         li(r'Sätt \(-\frac{b}{2}=3\)', mt(r'-\frac{b}{2}=3'), mt(r'b=-6'))],
        r'\(b=-6\)')


def u_2_1056(g):
    return en(
        [li(r'Nollställena 0 och 4 ger \(y=ax(x-4)\)', p(r'Faktorn för nollstället 0 är \(x-0=x\).')),
         li(r'Bestäm \(a\) med högsta punkten \((2,\ 4)\)', mt(r'a\cdot2\cdot(2-4)=4'), mt(r'-4a=4'), mt(r'a=-1')),
         li('Multiplicera ut', mt(r'y=-x(x-4)'), mt(r'=-x^2+4x'))],
        r'\(y=-x^2+4x\)')


def u_2_1057(g):
    return en(
        [li(r'Nollställena för \(y=(x-1)(x-3)\)', p(r'En produkt är noll när en faktor är noll: \(x=1\) eller \(x=3\).')),
         li(r'Koefficienten för \(x^2\) är positiv', mt(r'(x-1)(x-3)=x^2-4x+3'),
            p(r'Parabeln är uppåtvänd. Bara graf A är uppåtvänd och skär \(x\)-axeln i 1 och 3.'))],
        'A')


def u_2_1058(g):
    return en(
        [li('Läs av parabelns lägsta punkt', p(r'Den lägsta punkten är \((-2,\ 1)\).')),
         li(r'Symmetrilinjen går genom lägsta punkten: \(x=-2\)',
            p('Parabeln är spegelsymmetrisk kring den linjen.'))],
        r'\(x=-2\)')


def u_2_1059(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+2)(x-2)')),
         li(r'Bestäm \(a\) med \(f(0)=8\)', mt(r'a\cdot2\cdot(-2)=8'), mt(r'-4a=8'), mt(r'a=-2'))],
        r'\(f(x)=-2(x+2)(x-2)\)')


def u_2_1060(g):
    return en(
        [li(r'Lösningarna är där grafen skär \(x\)-axeln', p(r'Där är \(y=0\). Grafen skär \(x\)-axeln i \(x=-2\) och '
                                                           r'\(x=3\).')),
         li(r'Kontroll: sätt in i \(x^2-x-6\)', mt(r'(-2)^2-(-2)-6=0'), mt(r'3^2-3-6=0'))],
        r'\(x=-2\) eller \(x=3\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
