r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktion_graf, första delen 2.06–2.239 (14 uppgifter, 2026-12-22).

Facit var löpande stycken utan rubriker, med ”x-axeln” som vanlig text, ⇒-kedjor, aligned-block, ”alltså” och
svar som ”Nollställen −2 och 4; symmetrilinje \(x=1\)”. Nu har varje facit steg med rubriker som säger vad man läser
av i grafen och en räkning per rad. Avläsningarna är kontrollerade mot kurvornas koordinater (2.83: axeln ligger på
pixel 155,2 och toppen på 217, det vill säga \(f(4)=-4{,}5\)). Skissfigurerna i facit till 2.45 och 2.143 står kvar,
och inga prickar eller punktetiketter läggs till i avläsningsgraferna. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktion-graf-a-2026-12-22.py [--skriv]
"""
import re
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


def figur(s):
    m = re.findall(r'<span class="fig[^"]*"><svg[\s\S]*?</svg></span>', s)
    assert len(m) == 1, len(m)
    return m[0]


def u_2_06(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-2\) och \(x=4\).'))]
    b = [li(SYM, mt(r'x=\frac{-2+4}{2}=1'), p('Grafens lägsta punkt ligger också på den linjen.'))]
    return delf(g, (a, r'\(x=-2\) och \(x=4\)'), (b, r'\(x=1\)'))


def u_2_45(g):
    return en(
        [li(r'Nollställena \(-3\) och 5 ger faktorformen', mt(r'f(x)=a(x+3)(x-5)')),
         li(SYM, mt(r'x=\frac{-3+5}{2}=1'), p(r'Maximipunkten är \((1,\ 16)\).')),
         li(r'Bestäm \(a\) med \(f(1)=16\)', mt(r'a\cdot4\cdot(-4)=16'), mt(r'-16a=16'), mt(r'a=-1')),
         li('Skissa grafen', p(r'Rita en nedåtvänd parabel genom \((-3,\ 0)\), \((5,\ 0)\) och toppen \((1,\ 16)\).'),
            figur(g['s']))],
        r'\(f(x)=-(x+3)(x-5)\)')


def u_2_83(g):
    a = [li(r'Gå från \(x=4\) på \(x\)-axeln till grafen', p(r'Punkten ligger mitt mellan \(y=-4\) och \(y=-5\).'))]
    b = [li(r'Lösningar till \(f(x)=2\): där linjen \(y=2\) skär grafen',
            p(r'Linjen \(y=2\) skär parabeln en gång till vänster om toppen och en gång till höger.'))]
    return delf(g, (a, r'\(f(4)=-4{,}5\)'), (b, '2'))


def u_2_86(g):
    return en(
        [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-2\) och \(x=1\).')),
         li(FAKT, mt(r'f(x)=a(x+2)(x-1)')),
         li(r'Läs av \(f(0)=4\) och bestäm \(a\)', mt(r'a\cdot2\cdot(-1)=4'), mt(r'-2a=4'), mt(r'a=-2'),
            p(r'\(a\lt0\) stämmer med att parabeln är nedåtvänd.'))],
        r'\(f(x)=-2(x+2)(x-1)\)')


def u_2_107(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-2\) och \(x=1\).'))]
    b = [li(r'Tecknet på koefficienten för \(x^2\)', p('Parabeln är nedåtvänd. Det betyder att koefficienten är '
                                                       'negativ.'))]
    return delf(g, (a, r'\(x=-2\) och \(x=1\)'), (b, 'Negativ'))


def u_2_139(g):
    return en(
        [li(r'Samma nollställen ger samma faktorer: \(a(x-1)(x-7)\)', p(r'Bara \(a\) skiljer funktionerna åt.')),
         li(r'Första grafen genom \((0,\ 14)\)', mt(r'a\cdot(-1)\cdot(-7)=14'), mt(r'7a=14'), mt(r'a=2')),
         li(r'Andra grafen genom \((0,\ -7)\)', mt(r'7a=-7'), mt(r'a=-1')),
         li(r'\(a=2\gt0\) och \(a=-1\lt0\)', p(r'Den första parabeln är uppåtvänd och ligger under \(x\)-axeln mellan '
                                               r'\(x=1\) och \(x=7\). Den andra är nedåtvänd och ligger över '
                                               r'\(x\)-axeln där. Utanför nollställena är det tvärtom.'))],
        r'\(f(x)=2(x-1)(x-7)\) och \(g(x)=-(x-1)(x-7)\). Graferna skär \(x\)-axeln på samma ställen men ligger på '
        r'var sin sida om den.')


def u_2_140(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-3\) och \(x=1\).'))]
    b = [li(r'Största värdet: \(y\)-koordinaten i grafens högsta punkt', p(r'Toppen ligger på symmetrilinjen.'),
            mt(r'x=\frac{-3+1}{2}=-1'), p(r'Där läser man av \(y=4\).'))]
    return delf(g, (a, r'\(x=-3\) och \(x=1\)'), (b, '4'))


def u_2_141(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-1\) och \(x=4\).'))]
    b = [li(SYM, mt(r'x=\frac{-1+4}{2}=1{,}5')),
         li(r'Läs av \(y\) på linjen \(x=1{,}5\)', p(r'Grafens lägsta punkt ligger en fjärdedels ruta under \(y=-6\), '
                                                       r'det vill säga \(y=-6{,}25\).'))]
    c = [li(FAKT, mt(r'f(x)=a(x+1)(x-4)')),
         li(r'Läs av \(f(0)=-4\) och bestäm \(a\)', mt(r'a\cdot1\cdot(-4)=-4'), mt(r'a=1')),
         li('Multiplicera parenteserna', mt(r'(x+1)(x-4)=x^2-4x+x-4'), mt(r'=x^2-3x-4'))]
    return delf(g, (a, r'\(x=-1\) och \(x=4\)'), (b, r'\((1{,}5;\ -6{,}25)\)'), (c, r'\(f(x)=x^2-3x-4\)'))


def u_2_142(g):
    return en(
        [li(r'Nollställena: där grafen har \(y=0\)', p(r'Grafen skär \(x\)-axeln när \(x=-3\) och \(x=1\).')),
         li(r'Kontroll i \(f(x)=(x+1)^2-4\)', mt(r'f(-3)=4-4=0'), mt(r'f(1)=4-4=0'))],
        r'\(x=-3\) och \(x=1\)')


def u_2_143(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från \(x=5\)', p(r'2 ligger 3 steg till vänster om 5.'),
            mt(r'x=5+3=8')),
         li(FAKT, mt(r'f(x)=a(x-2)(x-8)')),
         li(r'Bestäm \(a\) med \(f(0)=40\)', mt(r'a\cdot(-2)\cdot(-8)=40'), mt(r'16a=40'), mt(r'a=2{,}5')),
         li(r'Minimipunkten på symmetrilinjen \(x=5\)', mt(r'f(5)=2{,}5\cdot3\cdot(-3)'), mt(r'=-22{,}5')),
         li('Skissa grafen', p(r'Rita nollställena 2 och 8, punkten \((0,\ 40)\), symmetrilinjen och minimipunkten '
                               r'\((5;\ -22{,}5)\).'), figur(g['s']))],
        r'\(f(x)=2{,}5(x-2)(x-8)\)')


def u_2_144(g):
    return en(
        [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=1\) och \(x=5\).')),
         li(FAKT, mt(r'f(x)=a(x-1)(x-5)')),
         li(r'Läs av \(f(0)=5\) och bestäm \(a\)', mt(r'a\cdot(-1)\cdot(-5)=5'), mt(r'5a=5'), mt(r'a=1'))],
        r'\(f(x)=(x-1)(x-5)\)')


def u_2_145(g):
    return en(
        [li(r'Grafen är symmetrisk kring \(y\)-axeln', p(r'Därför har funktionen formen \(ax^2+c\), utan \(x\)-term.')),
         li(r'Läs av \(c=f(0)\)', mt(r'c=-4')),
         li(r'Nollstället \(x=4\) ger \(a\)', mt(r'a\cdot4^2-4=0'), mt(r'16a=4'), mt(r'a=\frac{1}{4}'))],
        r'\(f(x)=\frac14x^2-4\)')


def u_2_146(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-1\) och \(x=3\).'))]
    b = [li(SYM, mt(r'x=\frac{-1+3}{2}=1'))]
    c = [li(r'Minimipunkten ligger på symmetrilinjen \(x=1\)', p(r'Där läser man av \(y=-4\).'))]
    return delf(g, (a, r'\(x=-1\) och \(x=3\)'), (b, r'\(x=1\)'), (c, r'\((1,\ -4)\)'))


def u_2_239(g):
    return en(
        [li(r'Minimipunkten \((2,\ -5)\) ger vertexformen', mt(r'f(x)=a(x-2)^2-5')),
         li(r'Skärningarna med \(y=3\) ligger 2 steg på var sida om \(x=2\)', mt(r'x=2-2=0'), mt(r'x=2+2=4')),
         li(r'Sätt in punkten \((0,\ 3)\)', mt(r'a(0-2)^2-5=3'), mt(r'4a=8'), mt(r'a=2'))],
        r'\(f(x)=2(x-2)^2-5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
