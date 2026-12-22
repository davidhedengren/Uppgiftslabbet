r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktion_graf, tredje delen 2.506–2.759 och 6.03 (10 uppgifter, 2026-12-22).

Facit var stycken utan rubriker (2.694, 2.734, 2.740, 2.759), mallmeningar (”Leta upp grafens lägsta punkt. Läs först
av …”), \(\Leftrightarrow\), ”alltså”, ”x-axeln” och ”a = −2” som vanlig text, och 6.03 hade en fetstilt rubrik utan
steglista. Nu har varje facit steg med rubriker och en räkning per rad. 2.759 löser \(k^2-6k+5=0\) med pq-formeln.
Graferna är kontrollerade: 2.506 och 2.507 med kurvornas koordinater, 2.540, 2.571 och 2.694 i skärmbild. Svaren är
omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktion-graf-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktion_graf'
NOLL = r'Nollställena: där grafen skär \(x\)-axeln'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_506(g):
    a = [li(r'Minimipunkten: grafens lägsta punkt', p(r'Den ligger där \(x=3\) och \(y=-1\).'))]
    b = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=2\) och \(x=4\), ett steg på var sida om \(x=3\).'))]
    return dict(delf(g, (a, r'\((3,\ -1)\)'), (b, r'\(x=2\) och \(x=4\)')),
                ledtrad=p(r'Läs först av parabelns lägsta punkt och därefter skärningarna med \(x\)-axeln.'))


def u_2_507(g):
    a = [li(r'Maximipunkten: grafens högsta punkt', p(r'Den ligger där \(x=2\) och \(y=8\).'))]
    b = [li(r'Till höger om \(x=2\) går grafen nedåt', p(r'När \(x\) ökar blir \(y\) mindre. Funktionen är avtagande.'))]
    c = [li(r'Största värdet: \(y\)-koordinaten i grafens högsta punkt', p(r'Toppen ligger på höjden \(y=8\).'))]
    return delf(g, (a, r'\((2,\ 8)\)'), (b, 'Avtagande'), (c, '8'))


def u_2_540(g):
    return en(
        [li(r'Minsta värdet: \(y\)-koordinaten i grafens lägsta punkt', p(r'Minimipunkten är \((2,\ -3)\).'))],
        r'\(-3\)', ledtrad=r'Det minsta värdet är \(y\)-koordinaten i parabelns lägsta punkt.')


def u_2_568(g):
    return en(
        [li(r'Koefficienten för \(x^2\) är \(-2\)', p(r'I \(f(x)=-2x^2+3x+1\) är \(a=-2\), som är negativt.')),
         li(r'\(a\lt0\) ger en nedåtvänd parabel', p(r'För stora \(x\) blir \(-2x^2\) mycket negativt, så grafen går '
                                                     r'nedåt åt båda hållen.'))],
        'Parabeln är nedåtvänd.')


def u_2_571(g):
    return en(
        [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=1\) och \(x=5\).'))],
        r'\(x=1\) och \(x=5\)')


def u_2_694(g):
    a = [li(NOLL, p(r'Grafen skär \(x\)-axeln när \(x=-1\) och \(x=3\).'))]
    b = [li(SYM, mt(r'x=\frac{-1+3}{2}=1'))]
    c = [li(r'Minimipunkten ligger på symmetrilinjen \(x=1\)', p(r'Där läser man av \(y=-4\).'))]
    return dict(delf(g, (a, r'\(x=-1\) och \(x=3\)'), (b, r'\(x=1\)'), (c, r'\((1,\ -4)\)')),
                ledtrad=p(r'Nollställena är där grafen skär \(x\)-axeln. Symmetrilinjen ligger mitt emellan dem, och '
                          r'minimipunkten ligger på symmetrilinjen.'))


def u_2_734(g):
    return en(
        [li(r'Nollställena \(-2\) och 6 ger faktorformen', mt(r'f(x)=a(x+2)(x-6)')),
         li(r'Bestäm \(a\) med \(f(0)=6\)', mt(r'a\cdot2\cdot(-6)=6'), mt(r'-12a=6'), mt(r'a=-\frac{1}{2}'),
            mt(r'f(x)=-\frac{1}{2}x^2+2x+6')),
         li(r'Gemensamma punkter: \(f(x)=x+m\)', mt(r'-\frac{1}{2}x^2+2x+6=x+m'), p(r'Multiplicera med \(-2\).'),
            mt(r'x^2-4x-12=-2x-2m'), mt(r'x^2-2x+2m-12=0')),
         li(PQR, p(r'Här är \(p=-2\) och \(q=2m-12\).'), mt(r'x=1\pm\sqrt{1-(2m-12)}'), mt(r'x=1\pm\sqrt{13-2m}')),
         li('Exakt en lösning när talet under roten är 0', mt(r'13-2m=0'), mt(r'm=6{,}5'),
            p(r'Linjen \(y=x+6{,}5\) tangerar grafen i \((1;\ 7{,}5)\).'))],
        r'\(m=6{,}5\)')


def u_2_740(g):
    return en(
        [li(r'Kalla \(B\):s \(x\)-koordinat för \(x\), där \(0\lt x\lt3\)', p(r'Då är bredden \(2x\) och höjden \(9-x^2\).')),
         li(r'Omkretsen \(O=2\cdot\text{bredd}+2\cdot\text{höjd}\)', mt(r'O(x)=2\cdot2x+2(9-x^2)'), mt(r'=-2x^2+4x+18')),
         li(r'\(O(x)\) är en nedåtvänd parabel', p(r'Den har sitt största värde på symmetrilinjen. Konstanten 18 '
                                                    r'flyttar inte linjen, så den är densamma som för '
                                                    r'\(-2x^2+4x=-2x(x-2)\), med nollställena 0 och 2.'),
            mt(r'x=\frac{0+2}{2}=1')),
         li(r'Största omkretsen \(O(1)\)', mt(r'O(1)=-2+4+18=20'),
            p(r'Rektangeln är då 2 bred och 8 hög, och \(x=1\) ligger mellan 0 och 3.'))],
        '20 längdenheter')


def u_2_759(g):
    return en(
        [li(r'Skärning: \(-x^2+6x=kx\)', mt(r'-x^2+(6-k)x=0'), mt(r'x\left(6-k-x\right)=0'),
            p(r'Utöver \(x=0\) är \(x=6-k\).')),
         li(r'Punkten \(P\) ligger på linjen \(y=kx\)', mt(r'y=k(6-k)')),
         li(r'Villkoret \(y=5\)', mt(r'k(6-k)=5'), mt(r'k^2-6k+5=0')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=5\).'), mt(r'k=3\pm\sqrt{9-5}'), mt(r'k=3\pm2')),
         li(r'Kontroll: båda punkterna ligger på grafen', p(r'\(k=1\) ger \(P=(5,\ 5)\) och \(k=5\) ger \(P=(1,\ 5)\).'),
            mt(r'f(5)=-25+30=5'), mt(r'f(1)=-1+6=5'))],
        r'\(k=1\) eller \(k=5\)')


def u_6_03(g):
    return en(
        [li(r'Minsta värdet antas i grafens lägsta punkt', p(r'Den lägsta punkten ligger där \(x=2\).')),
         li(r'Frågan gäller \(x\)-koordinaten', p(r'Höjden \(y=-4\) är det minsta värdet, men det är \(x\)-värdet som '
                                                  r'efterfrågas.'))],
        r'\(x=2\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
