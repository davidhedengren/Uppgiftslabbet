r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktion_graf, andra delen 2.244–2.313 (13 uppgifter, 2026-12-22).

Facit var stycken utan rubriker eller med en enda mallmening (”Ett nollställe är ett \(x\)-värde där \(y=0\). Läs
därför av …”) i varje del, med ”x-axeln” som vanlig text, ⇒-rader, aligned-block, ”Alltså” och svar med semikolon.
Nu har varje facit steg med rubriker för det man läser av eller räknar och en räkning per rad. Avläsningarna är
kontrollerade mot kurvornas pixelkoordinater (till exempel 2.313: toppen på pixel 76,4 med axeln på 189,1 och 28,2
pixlar per enhet ger \(y=4\)). Ledtråden i 2.308 har \(y\)-axeln och \(a\) i matematikläge. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktion-graf-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktion_graf'
NOLL = r'Nollställena: där grafen skär \(x\)-axeln'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def noll(x1, x2):
    return li(NOLL, p(rf'Grafen skär \(x\)-axeln när \(x={x1}\) och \(x={x2}\).'))


def u_2_244(g):
    a = [li(r'Största värdet: \(y\)-koordinaten i grafens högsta punkt', p(r'Toppen ligger i \((2,\ 9)\).'))]
    b = [noll(-1, 5),
         li(r'\(f(x)\gt0\) där grafen ligger ovanför \(x\)-axeln', p('Det gör den mellan nollställena.'))]
    return delf(g, (a, '9'), (b, r'\(-1\lt x\lt5\)'))


def u_2_258(g):
    return en(
        [li(r'Nollställena \(-2\) och 6 ger faktorformen', mt(r'f(x)=a(x+2)(x-6)')),
         li(r'Bestäm \(a\) med punkten \((0,\ -12)\)', mt(r'a\cdot2\cdot(-6)=-12'), mt(r'-12a=-12'), mt(r'a=1')),
         li('Multiplicera parenteserna', mt(r'(x+2)(x-6)'), mt(r'=x^2-6x+2x-12'), mt(r'=x^2-4x-12'))],
        r'\(f(x)=(x+2)(x-6)=x^2-4x-12\)')


def u_2_273(g):
    a = [noll(-1, 3)]
    b = [li(SYM, mt(r'x=\frac{-1+3}{2}=1'))]
    c = [li(r'Minimipunkten ligger på symmetrilinjen \(x=1\)', p(r'Där läser man av \(y=-4\).'))]
    return delf(g, (a, r'\(x=-1\) och \(x=3\)'), (b, r'\(x=1\)'), (c, r'\((1,\ -4)\)'))


def u_2_304(g):
    return en(
        [li(r'Nollställena \(-1\) och 4, och koefficienten för \(x^2\) är 1', mt(r'f(x)=(x+1)(x-4)')),
         li(r'Multiplicera och jämför med \(x^2+px+q\)', mt(r'(x+1)(x-4)=x^2-3x-4'), p(r'Det ger \(p=-3\) och \(q=-4\).')),
         li(SYM, mt(r'x=\frac{-1+4}{2}=1{,}5')),
         li(r'Minsta värdet \(f(1{,}5)\)', mt(r'f(1{,}5)=2{,}5\cdot(-2{,}5)'), mt(r'=-6{,}25'))],
        r'\(p=-3\), \(q=-4\) och minimipunkten \((1{,}5;\ -6{,}25)\)')


def u_2_305(g):
    return en(
        [noll(-4, 2),
         li(FAKT, mt(r'f(x)=a(x+4)(x-2)')),
         li(r'Läs av \(f(0)=-8\) och bestäm \(a\)', mt(r'a\cdot4\cdot(-2)=-8'), mt(r'-8a=-8'), mt(r'a=1'))],
        r'Nollställena är \(x=-4\) och \(x=2\), och \(f(x)=(x+4)(x-2)\).')


def u_2_306(g):
    return en(
        [li(r'Sätt \((x-1)^2-4=5\)', mt(r'(x-1)^2=9')),
         li(r'Två tal har kvadraten 9: \(3\) och \(-3\)', mt(r'x-1=3\ \text{ger}\ x=4'), mt(r'x-1=-3\ \text{ger}\ x=-2')),
         li(r'Kontroll i grafen', p(r'Linjen \(y=5\) skär parabeln där \(x=-2\) och \(x=4\).'))],
        r'\(x=-2\) eller \(x=4\)')


def u_2_307(g):
    return en(
        [noll(-2, 4), li(SYM, mt(r'x=\frac{-2+4}{2}=1'))],
        r'Nollställena är \(x=-2\) och \(x=4\). Symmetrilinjen är \(x=1\).')


def u_2_308(g):
    a = [noll(-1, 5), li(FAKT, mt(r'f(x)=a(x+1)(x-5)')),
         li(r'Läs av \(f(0)=5\) och bestäm \(a\)', mt(r'a\cdot1\cdot(-5)=5'), mt(r'-5a=5'), mt(r'a=-1'))]
    b = [li(r'\(f(x)\gt0\) där grafen ligger ovanför \(x\)-axeln',
            p(r'Parabeln är nedåtvänd och ligger ovanför \(x\)-axeln mellan nollställena \(-1\) och 5.'))]
    return dict(delf(g, (a, r'\(f(x)=-(x+1)(x-5)\)'), (b, r'\(-1\lt x\lt5\)')),
                ledtrad=p(r'Börja med faktorformen från nollställena och använd punkten på \(y\)-axeln för att bestämma '
                          r'\(a\).'))


def u_2_309(g):
    return en(
        [noll(1, 3), li(SYM, mt(r'x=\frac{1+3}{2}=2')),
         li(r'Minimipunkten ligger på linjen \(x=2\)', p(r'Där läser man av \(y=-2\).'))],
        r'Nollställena är \(x=1\) och \(x=3\). Minimipunkten är \((2,\ -2)\).')


def u_2_310(g):
    a = [noll(-2, 4)]
    b = [li(r'Maximipunkten ligger på symmetrilinjen: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{-2+4}{2}=1'))]
    return delf(g, (a, r'\(x=-2\) och \(x=4\)'), (b, r'\(x=1\)'))


def u_2_311(g):
    a = [noll(1, 6)]
    b = [li(r'Parabeln är nedåtvänd', p('Grafen har en högsta punkt men går nedåt utan slut åt båda hållen. Därför har '
                                        'funktionen ett största värde men inget minsta.'))]
    return delf(g, (a, r'\(x=1\) och \(x=6\)'), (b, 'Ett största värde'))


def u_2_312(g):
    return en(
        [noll(2, 6), li(SYM, mt(r'x=\frac{2+6}{2}=4')),
         li(r'Maximipunkten ligger på linjen \(x=4\)', p(r'Där läser man av \(y=2\).'))],
        r'Nollställena är \(x=2\) och \(x=6\). Maximipunkten är \((4,\ 2)\).')


def u_2_313(g):
    a = [noll(1, 5)]
    b = [li(SYM, mt(r'x=\frac{1+5}{2}=3'))]
    c = [li(r'Maximipunkten ligger på symmetrilinjen \(x=3\)', p(r'Där läser man av \(y=4\).'))]
    d = [li(r'Största värdet: \(y\)-koordinaten i maximipunkten', p(r'Grafens högsta punkt har \(y=4\).'))]
    return delf(g, (a, r'\(x=1\) och \(x=5\)'), (b, r'\(x=3\)'), (c, r'\((3,\ 4)\)'), (d, '4'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
