r"""Kvalitetslyft fas 5, Ma2c: fran_graf_till_formel, fjärde delen 2.1422–2.1443 (13 av 22 kort ändrade, 2026-12-22).

Korten från påfyllnaden 2026-12-08 har steg och rubriker. Tretton av dem hade aligned-block med flera rader eller
rubrikerna ”Kontroll”, ”Läs av” och ”Svaret” utan innehåll. Nu har de en räkning per rad, och varje rubrik säger vad
som görs i steget. Övriga nio kort var redan bra och är orörda. Ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-fran-graf-till-formel-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'fran_graf_till_formel'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1425(g):
    return en(
        [li(r'\(f(x)=(x-h)^2\) har sin minimipunkt i \((h,\ 0)\)', p(r'Kvadraten är noll bara när \(x=h\).')),
         li(r'Läs av var grafen nuddar \(x\)-axeln', p(r'Grafen nuddar \(x\)-axeln där \(x=-3\), så \(h=-3\).')),
         li(r'Kontroll: \(f(x)=(x+3)^2\) ger \(f(-3)=0\)', mt(r'f(-3)=(-3+3)^2=0'))],
        r'\(h=-3\)')


def u_2_1427(g):
    return en(
        [li(r'Läs av nollställena där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln där \(x=-1\) och \(x=3\).')),
         li(r'Ett nollställe \(x=r\) ger faktorn \((x-r)\)', p(r'\(x=-1\) ger \((x+1)\) och \(x=3\) ger \((x-3)\).')),
         li(r'Minustecknet framför ger en nedåtvänd parabel', mt(r'f(x)=-(x+1)(x-3)'), p('Det stämmer med figuren.'))],
        r'\(f(x)=-(x+1)(x-3)\)')


def u_2_1429(g):
    return en(
        [li(r'Sätt in punkten \((2,\ 2)\) i \(y=ax^2\)', mt(r'a\cdot2^2=2'), mt(r'4a=2'), mt(r'a=0{,}5')),
         li(r'Kontroll: \(0\lt a\lt1\) ger en bredare parabel än \(y=x^2\)', p('Det stämmer med figuren.'))],
        r'\(a=0{,}5\)')


def u_2_1430(g):
    return en(
        [li(r'Nollställena är de \(x\) där \(f(x)=0\)', p(r'Tabellen ger \(f(-4)=0\) och \(f(1)=0\).')),
         li(r'Ett nollställe \(x=r\) ger faktorn \((x-r)\)', mt(r'f(x)=(x+4)(x-1)')),
         li(r'Kontroll med tabellens värde för \(x=0\)', mt(r'f(0)=4\cdot(-1)=-4'), p('Det stämmer med tabellen.'))],
        r'\(f(x)=(x+4)(x-1)\)')


def u_2_1433(g):
    return en(
        [li(r'Bryt ut \(x\): \(f(x)=x(x+b)\)', p(r'Nollställena är \(x=0\) och \(x=-b\).')),
         li(r'Läs av det andra nollstället: \(x=4\)', mt(r'-b=4'), mt(r'b=-4')),
         li(r'Kontroll: \(x^2-4x=x(x-4)\) har nollställena 0 och 4', p('Det stämmer med figuren.'))],
        r'\(b=-4\)')


def u_2_1434(g):
    return en(
        [li(r'Ett nollställe \(x=r\) ger faktorn \((x-r)\)',
            p(r'Nollställena \(-3\) och 1 ger \(f(x)=a(x+3)(x-1)\).')),
         li(r'Sätt in punkten \((0,\ -6)\) och lös ut \(a\)', mt(r'a(0+3)(0-1)=-6'), mt(r'-3a=-6'), mt(r'a=2'),
            mt(r'f(x)=2(x+3)(x-1)'))],
        r'\(f(x)=2(x+3)(x-1)\)')


def u_2_1435(g):
    return en(
        [li(r'Med extrempunkten \((h,\ k)\) kan funktionen skrivas \(f(x)=a(x-h)^2+k\)',
            p(r'Maximipunkten \((-1,\ 4)\) ger \(f(x)=a(x+1)^2+4\).')),
         li(r'Sätt in nollstället: \(f(1)=0\)', mt(r'a(1+1)^2+4=0'), mt(r'4a=-4'), mt(r'a=-1'),
            mt(r'f(x)=-(x+1)^2+4'))],
        r'\(f(x)=-(x+1)^2+4\)')


def u_2_1437(g):
    return en(
        [li(r'\(x=0\) ger \(y=c\)', p(r'Punkten \((0,\ 6)\) ger \(c=6\).')),
         li(r'Sätt in \((2,\ -2)\) i \(y=ax^2+6\)', mt(r'a\cdot2^2+6=-2'), mt(r'4a=-8'), mt(r'a=-2'),
            mt(r'y=-2x^2+6'))],
        r'\(y=-2x^2+6\)')


def u_2_1438(g):
    return en(
        [li(r'\(f(0)=c\)', p(r'Tabellen ger \(c=-3\).')),
         li(r'Nollställena \(x=-1\) och \(x=3\) ger faktorformen', mt(r'f(x)=(x+1)(x-3)'), mt(r'=x^2-3x+x-3'),
            mt(r'=x^2-2x-3')),
         li(r'Kontroll med tabellens värde för \(x=1\)', mt(r'f(1)=1-2-3=-4'), p('Det stämmer med tabellen.'))],
        r'\(b=-2\) och \(c=-3\).')


def u_2_1439(g):
    return en(
        [li(r'Grafen nuddar \(x\)-axeln i minimipunkten \((-2,\ 0)\)', p(r'Då är \(f(x)=a(x+2)^2\), en dubbelrot.')),
         li(r'Sätt in \((0,\ 2)\) och lös ut \(a\)', mt(r'a(0+2)^2=2'), mt(r'4a=2'), mt(r'a=0{,}5'),
            mt(r'f(x)=0{,}5(x+2)^2'))],
        r'\(f(x)=0{,}5(x+2)^2\)')


def u_2_1441(g):
    return en(
        [li(r'\(c=f(0)=5\)', p(r'Punkten \((0,\ 5)\) ligger på \(y\)-axeln.')),
         li('Punkterna har samma \\(y\\)-värde och ligger symmetriskt kring symmetrilinjen', mt(r'x=\frac{0+4}{2}=2')),
         li(r'Symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac{b}{2}\)', mt(r'-\frac{b}{2}=2'), mt(r'b=-4'),
            mt(r'f(x)=x^2-4x+5'))],
        r'\(f(x)=x^2-4x+5\)')


def u_2_1442(g):
    return en(
        [li(r'Bågens fötter är nollställen: \(x=-4\) och \(x=4\)',
            p('De ligger 4 m åt var sitt håll från origo.'), mt(r'y=a(x+4)(x-4)')),
         li(r'Sätt in den högsta punkten \((0,\ 4)\)', mt(r'a(0+4)(0-4)=4'), mt(r'-16a=4'), mt(r'a=-0{,}25')),
         li(r'Konjugatregeln: \((x+4)(x-4)=x^2-16\)', mt(r'y=-0{,}25(x^2-16)'), mt(r'=-0{,}25x^2+4'))],
        r'\(y=-0{,}25x^2+4\)')


def u_2_1443(g):
    return en(
        [li(r'\(c=f(0)=4\)', p(r'Då är \(f(x)=x^2+bx+4\).')),
         li(r'Sätt in nollstället: \(f(1)=0\)', mt(r'1^2+b\cdot1+4=0'), mt(r'b+5=0'), mt(r'b=-5')),
         li(r'Kontroll: \(x^2-5x+4=(x-1)(x-4)\)', p('Det andra nollstället 4 stämmer med figuren.'))],
        r'\(b=-5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
