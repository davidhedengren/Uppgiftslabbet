r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktion_graf, fjärde delen 2.1390–2.1421 (12 av 32 kort ändrade, 2026-12-22).

Korten från påfyllnaden 2026-12-08 har steg och rubriker. Tolv av dem hade aligned-block med flera rader, \quad
mellan två räkningar, ⇒ (2.1421), ”x-axeln” som vanlig text (2.1410) eller rubriken ”Kontroll” utan innehåll. Nu har
de en räkning per rad, och varje kontroll säger i rubriken vad som kontrolleras. Övriga 20 kort var redan bra och är
orörda. Ledtrådarna och svaren är oförändrade. Därmed är hela området omskrivet.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktion-graf-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktion_graf'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1402(g):
    return en(
        [li(r'Lösningarna är \(x\)-koordinaterna där grafen skär linjen \(y=3\)',
            p(r'Skärningspunkterna är \((-1,\ 3)\) och \((3,\ 3)\).')),
         li(r'Kontroll: sätt in i \(f(x)=x^2-2x\)', mt(r'f(-1)=1+2=3'), mt(r'f(3)=9-6=3'))],
        r'\(x=-1\) och \(x=3\).')


def u_2_1405(g):
    return en(
        [li(r'\(c=f(0)\)', p(r'Grafen skär \(y\)-axeln där \(y=8\), så \(c=8\).')),
         li(r'Sätt in nollstället \(x=2\) i \(f(x)=ax^2+8\)', mt(r'a\cdot2^2+8=0'), mt(r'4a=-8'), mt(r'a=-2'))],
        r'\(a=-2\) och \(c=8\).')


def u_2_1406(g):
    return en(
        [li(r'\(f(x)=g(x)\) där graferna skär varandra', p(r'Skärningspunkterna är \((-2,\ 2)\) och \((2,\ 2)\).')),
         li(r'Kontroll: lös \(x^2-2=-x^2+6\)', mt(r'2x^2=8'), mt(r'x^2=4'), mt(r'x=-2\ \text{eller}\ x=2'))],
        r'\(x=-2\) och \(x=2\).')


def u_2_1409(g):
    return en(
        [li(r'Grafen skär \(y\)-axeln där \(y=6\), så \(f(0)=6\)', mt(r'f(0)=a(0+1)(0-3)'), mt(r'=-3a')),
         li(r'Lös \(-3a=6\)', mt(r'a=-2')),
         li(r'Kontroll: \(a\lt0\) ger en nedåtvänd parabel', p('Det stämmer med figuren.'))],
        r'\(a=-2\)')


def u_2_1410(g):
    return en(
        [li(r'Nollställena är lösningarna till \(f(x)=0\), där grafen skär \(x\)-axeln',
            p(r'Grafens lägsta punkt är \((2,\ 2)\), som ligger ovanför \(x\)-axeln.')),
         li(r'Grafen når aldrig ner till \(x\)-axeln', p(r'\(f(x)\ge2\) för alla \(x\), så funktionen har inga nollställen.'))],
        'Inga nollställen.')


def u_2_1412(g):
    return en(
        [li(r'Nollställena 0 och 4 ger \(f(x)=k\cdot x(x-4)\)', p(r'Faktorn \(k\) bestäms med maximipunkten \((2,\ 8)\).')),
         li(r'Sätt in \(x=2\)', mt(r'k\cdot2\cdot(2-4)=8'), mt(r'-4k=8'), mt(r'k=-2')),
         li('Multiplicera ut', mt(r'f(x)=-2x(x-4)'), mt(r'=-2x^2+8x'))],
        r'\(a=-2\), \(b=8\) och \(c=0\).')


def u_2_1413(g):
    return en(
        [li(r'Symmetrilinjen ligger mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{-3+1}{2}=-1'),
            p(r'Maximipunkten är \((-1,\ 6)\).')),
         li(r'Sätt in \((-1,\ 6)\)', mt(r'a(-1+3)(-1-1)=6'), mt(r'-4a=6'), mt(r'a=-1{,}5')),
         li(r'Kontroll: \(f(0)\) mot figuren', mt(r'f(0)=-1{,}5\cdot3\cdot(-1)=4{,}5'),
            p(r'Grafen skär \(y\)-axeln mitt emellan 4 och 5.'))],
        r'\(a=-1{,}5\)')


def u_2_1414(g):
    return en(
        [li(r'\(f(x)\gt g(x)\) där parabeln ligger ovanför linjen', p(r'Graferna skär varandra där \(x=-1\) och \(x=2\).')),
         li('Utanför skärningspunkterna ligger parabeln överst', p(r'Det gäller när \(x\lt-1\) eller \(x\gt2\).')),
         li(r'Kontroll: lös \(x^2-1=x+1\)', mt(r'x^2-x-2=0'), mt(r'(x+1)(x-2)=0'),
            p(r'Nollproduktmetoden ger \(x=-1\) och \(x=2\).'))],
        r'\(x\lt-1\) eller \(x\gt2\).')


def u_2_1415(g):
    return en(
        [li(r'\(c=f(0)=-2\)', p(r'Punkten \((0,\ -2)\) ger \(c\) direkt.')),
         li(r'Sätt in \((2,\ 0)\) i \(f(x)=ax^2-2\)', mt(r'a\cdot4-2=0'), mt(r'4a=2'), mt(r'a=0{,}5')),
         li(r'Kontroll: \(0\lt a\lt1\) ger en bredare parabel än \(y=x^2\)', mt(r'f(4)=0{,}5\cdot16-2=6'),
            p('Det stämmer med figuren.'))],
        r'\(a=0{,}5\) och \(c=-2\).')


def u_2_1417(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från symmetrilinjen \(x=1\)',
            p(r'\(3\) ligger 2 steg till höger, så det andra är \(x=-1\).')),
         li(r'Skriv \(f(x)=a(x+1)(x-3)\) och sätt in \((1,\ -8)\)', mt(r'a\cdot2\cdot(-2)=-8'), mt(r'-4a=-8'), mt(r'a=2')),
         li('Multiplicera ut', mt(r'f(x)=2(x+1)(x-3)'), mt(r'=2(x^2-2x-3)'), mt(r'=2x^2-4x-6'))],
        r'\(a=2\), \(b=-4\) och \(c=-6\).')


def u_2_1418(g):
    return en(
        [li(r'Symmetrilinjen är \(x=2\)', p(r'Minimipunkten är \((2,\ -3)\). Skärningspunkterna ligger lika långt från '
                                            r'symmetrilinjen, 3 längdenheter åt var sitt håll.')),
         li(r'Punkternas \(x\)-koordinater', mt(r'x=2-3=-1'), mt(r'x=2+3=5')),
         li(r'\(k\) är funktionsvärdet där', mt(r'k=f(5)=25-20+1=6'), p(r'Kontroll: \(f(-1)=1+4+1=6\).'))],
        r'\(k=6\)')


def u_2_1421(g):
    return en(
        [li(r'Symmetrilinjen för \(x^2+px+q\) är \(x=-\frac{p}{2}\)', p(r'Här ger det \(x=3\), oberoende av \(c\).')),
         li('Minsta värdet', mt(r'f(3)=9-18+c=c-9')),
         li(r'Avståndet 2 från \(x\)-axeln: minimipunkten ligger på \(y=2\) eller \(y=-2\)', mt(r'c-9=2\ \text{ger}\ c=11'),
            mt(r'c-9=-2\ \text{ger}\ c=7')),
         li(r'Kontroll: \(c=11\) ger \((3,\ 2)\) och \(c=7\) ger \((3,\ -2)\)',
            p(r'Den ena minimipunkten ligger ovanför axeln och den andra under.'))],
        r'\(c=7\) eller \(c=11\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
