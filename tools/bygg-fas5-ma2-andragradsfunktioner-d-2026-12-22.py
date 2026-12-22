r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner, fjärde delen 2.1646–2.1661 (9 av 16 kort ändrade, 2026-12-22).

Korten från påfyllnaden 2026-12-09 har steg och rubriker. Nio av dem hade ändå ⇒-rader (2.1656, 2.1660, 2.1661),
aligned-block med hela pq-räkningen (2.1658, 2.1659, 2.1660, 2.1661), två räkningar på samma rad med \qquad (2.1646,
2.1653) eller mallrubriker som ”Tolka”, ”Lös båda” och ”Faktorn 3” (2.1651, 2.1652). Nu har de en räkning per rad och
rubriker som säger vad som händer. 2.1647–2.1650, 2.1654, 2.1655 och 2.1657 var redan bra och är orörda. Ledtrådarna
och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktioner-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1646(g):
    return en(
        [li(r'Nollställena är där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln när \(x=-4\) och \(x=2\).')),
         li(r'Kontroll: sätt in i \(f(x)=x^2+2x-8\)', mt(r'f(-4)=16-8-8=0'), mt(r'f(2)=4+4-8=0'))],
        r'Nollställena är \(x=-4\) och \(x=2\).')


def u_2_1651(g):
    return en(
        [li(r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{-3+7}{2}'),
            mt(r'=\frac{4}{2}=2')),
         li(r'Båda nollställena ligger 5 steg från \(x=2\)', mt(r'2-(-3)=5'), mt(r'7-2=5'))],
        r'Symmetrilinjen är \(x=2\).')


def u_2_1652(g):
    return en(
        [li(r'Nollproduktmetoden: \(3(x+4)(x-1{,}5)=0\)', p('En produkt är 0 när någon av faktorerna är 0. Faktorn 3 kan '
                                                             'aldrig bli 0.')),
         li('Sätt varje parentes lika med 0', mt(r'x+4=0\ \text{ger}\ x=-4'), mt(r'x-1{,}5=0\ \text{ger}\ x=1{,}5'))],
        r'Nollställena är \(x=-4\) och \(x=1{,}5\).')


def u_2_1653(g):
    return en(
        [li(r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)',
            p(r'Med \(x_1=2\) och \(x_2=-5\) blir faktorerna \(x-2\) och \(x-(-5)=x+5\).')),
         li(r'Kontroll: båda faktorerna blir 0', mt(r'f(2)=0\cdot7=0'), mt(r'f(-5)=(-7)\cdot0=0'))],
        r'\(f(x)=(x-2)(x+5)\)')


def u_2_1656(g):
    return en(
        [li(r'Sätt in \(x=4\) och \(f(x)=6\)', mt(r'4^2+c=6'), mt(r'16+c=6')),
         li(r'Lös ut \(c\)', mt(r'c=6-16=-10'))],
        r'\(c=-10\)')


def u_2_1658(g):
    return en(
        [li(r'Nollställen: \(x^2-10x+21=0\)', p(r'Pq-formeln med \(p=-10\) och \(q=21\).'),
            mt(r'x=5\pm\sqrt{25-21}'), mt(r'x=5\pm2'), p(r'Nollställena är \(x=3\) och \(x=7\).')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{3+7}{2}=5')),
         li(r'Minsta värdet \(f(5)\)', mt(r'f(5)=25-50+21=-4'))],
        r'Minimipunkten är \((5,\ -4)\).')


def u_2_1659(g):
    return en(
        [li(r'Nollställen: \(-x^2+4x+12=0\)', p(r'Multiplicera med \(-1\).'), mt(r'x^2-4x-12=0')),
         li(PQR, p(r'Här är \(p=-4\) och \(q=-12\).'), mt(r'x=2\pm\sqrt{4+12}'), mt(r'x=2\pm4'),
            p(r'Nollställena är \(x=-2\) och \(x=6\).')),
         li(r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{-2+6}{2}=2')),
         li(r'Största värdet \(f(2)\)', mt(r'f(2)=-4+8+12=16'))],
        'Det största värdet är 16.')


def u_2_1660(g):
    return en(
        [li(r'Sätt \(f(x)=14\) och samla allt i ett led', mt(r'x^2+3x-4=14'), mt(r'x^2+3x-18=0')),
         li(PQR, p(r'Här är \(p=3\) och \(q=-18\).'), mt(r'x=-1{,}5\pm\sqrt{2{,}25+18}'), mt(r'x=-1{,}5\pm4{,}5')),
         li(r'Kontroll med \(x=-6\)', mt(r'36-18-4=14'))],
        r'\(x=-6\) och \(x=3\).')


def u_2_1661(g):
    return en(
        [li(r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)', mt(r'f(x)=a(x+2)(x-3)')),
         li(r'Bestäm \(a\) med \(f(0)=12\)', mt(r'a\cdot2\cdot(-3)=12'), mt(r'-6a=12'), mt(r'a=-2')),
         li('Multiplicera parenteserna', mt(r'(x+2)(x-3)'), mt(r'=x^2-3x+2x-6'), mt(r'=x^2-x-6')),
         li(r'Multiplicera med \(-2\)', mt(r'f(x)=-2x^2+2x+12'))],
        r'\(f(x)=-2x^2+2x+12\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
