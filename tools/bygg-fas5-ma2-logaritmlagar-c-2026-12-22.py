r"""Kvalitetslyft fas 5, Ma2c: logaritmlagar, tredje delen 2.642–2.698 och 6.06 (11 uppgifter, 2026-12-22).

Ekvationerna på nivå 3 (2.642–2.649) hade löptext med ”Därför”, ”Alltså” och ⇔ mellan korta rader. Två av dem
löste andragradsekvationen genom faktorisering: 2.643 och 2.646. Nu använder de pq-formeln. 2.693, 2.698 och 6.06
hade ingen rubrik eller en rubrik utan matematik.

Nu har varje facit numrerade steg:
- Definitionsvillkoret står först.
- Rubriken namnger lagen, till exempel ”Skriv 1 som \(\lg10\)” eller ”Potenslagen: \(3\lg x=\lg(x^3)\)”.
- 2.693 har delat facit.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmlagar-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmlagar'


def u_2_642(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg x\) kräver \(x\gt0\), och då är också \(x+12\gt0\).')),
         li(r'Produktlagen: \(\lg x+\lg5=\lg(5x)\)', mt(r'\lg(5x)=\lg(x+12)'), mt(r'5x=x+12')),
         li(r'Lös ut \(x\)', mt(r'4x=12'), mt(r'x=3'), p(r'Det uppfyller \(x\gt0\).'))],
        r'\(x=3\).')


def u_2_643(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg x\) kräver \(x\gt0\), och då är också \(3x+4\gt0\).')),
         li(r'Potenslagen: \(2\lg x=\lg(x^2)\)', mt(r'\lg(x^2)=\lg(3x+4)'), mt(r'x^2=3x+4'), mt(r'x^2-3x-4=0')),
         li(r'pq-formeln med \(p=-3\) och \(q=-4\)', mt(r'x=1{,}5\pm\sqrt{2{,}25+4}'), mt(r'=1{,}5\pm2{,}5'), mt(r'x=4'),
            p('eller'), mt(r'x=-1')),
         li(r'Bara \(x=4\) uppfyller \(x\gt0\)', p(r'Pröva: \(2\lg4=\lg16=\lg(3\cdot4+4)\).'))],
        r'\(x=4\).')


def u_2_644(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg\frac{x}{2}\) kräver \(x\gt0\).')),
         li(r'Produktlagen: \(\lg\frac{x}{2}+\lg4=\lg\left(\frac{x}{2}\cdot4\right)\)', mt(r'\lg(2x)=\lg(x+6)'),
            mt(r'2x=x+6')),
         li(r'Lös ut \(x\)', mt(r'x=6'), p(r'Det uppfyller \(x\gt0\).'))],
        r'\(x=6\).')


def u_2_645(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg x\) kräver \(x\gt0\).')),
         li(r'Kvotlagen: \(\lg(x+2)-\lg x=\lg\frac{x+2}{x}\)', mt(r'\lg\frac{x+2}{x}=\lg2'), mt(r'\frac{x+2}{x}=2')),
         li(r'Multiplicera med \(x\)', mt(r'x+2=2x'), mt(r'x=2'))],
        r'\(x=2\).')


def u_2_646(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt1\)', p(r'Både \(x\) och \(x-1\) måste vara positiva.')),
         li(r'Produkt- och kvotlagen: \(\lg\frac{x(x-1)}{2}=1\)', p(r'\(\lg10=1\), så argumentet är 10:'),
            mt(r'\frac{x(x-1)}{2}=10'), mt(r'x^2-x-20=0')),
         li(r'pq-formeln med \(p=-1\) och \(q=-20\)', mt(r'x=0{,}5\pm\sqrt{0{,}25+20}'), mt(r'=0{,}5\pm4{,}5'),
            mt(r'x=5'), p('eller'), mt(r'x=-4')),
         li(r'Bara \(x=5\) uppfyller \(x\gt1\)', p(r'Pröva: \(\lg5-\lg2+\lg4=\lg\frac{5\cdot4}{2}=\lg10=1\).'))],
        r'\(x=5\).')


def u_2_647(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt-4\)', p(r'\(\lg(x+4)\) kräver \(x+4\gt0\).')),
         li(r'Skriv 1 som \(\lg10\)', mt(r'1+\lg2=\lg10+\lg2'), mt(r'=\lg20')),
         li(r'\(\lg(x+4)=\lg20\)', mt(r'x+4=20'), mt(r'x=16'))],
        r'\(x=16\).')


def u_2_648(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg x\) kräver \(x\gt0\).')),
         li(r'Skriv 1 som \(\lg10\) och använd produktlagen', mt(r'\lg x+\lg10=\lg(x+9)'), mt(r'\lg(10x)=\lg(x+9)')),
         li(r'Sätt argumenten lika: \(10x=x+9\)', mt(r'9x=9'), mt(r'x=1'))],
        r'\(x=1\).')


def u_2_649(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\)', p(r'\(\lg x\) kräver \(x\gt0\).')),
         li(r'Potenslagen: \(3\lg x=\lg(x^3)\)', mt(r'x^3=8x')),
         li(r'\(x\gt0\), så vi får dela med \(x\)', mt(r'x^2=8'), mt(r'x=\pm\sqrt8'),
            p(r'Bara den positiva roten är tillåten: \(\sqrt8=\sqrt{4\cdot2}=2\sqrt2\).'))],
        r'\(x=\sqrt8=2\sqrt2\).')


def u_2_693(g):
    a = [li(r'Produktlagen: \(\lg4+\lg25=\lg(4\cdot25)\)', mt(r'=\lg100'), mt(r'=2'))]
    b = [li(r'Kvotlagen: \(\lg2000-\lg2=\lg\frac{2000}{2}\)', mt(r'=\lg1000'), mt(r'=3'))]
    c = [li(r'Potenslagen: \(2\lg5=\lg25\)', mt(r'\lg25+\lg4=\lg100'), mt(r'=2'))]
    return delf(g, (a, '2.'), (b, '3.'), (c, '2.'))


def u_2_698(g):
    return enkel(
        [li(r'Logaritmlagarna: \(\lg x+\lg y=3\) och \(2\lg x-\lg y=1\)',
            p(r'Sätt \(u=\lg x\) och \(v=\lg y\):'), mt(r'u+v=3'), mt(r'2u-v=1')),
         li(r'Addera ekvationerna: \(v\) tar ut varandra', mt(r'3u=4'), mt(r'u=\frac{4}{3}')),
         li(r'Sätt in \(u\) i \(u+v=3\)', mt(r'v=3-\frac{4}{3}=\frac{5}{3}')),
         li(r'Tillbaka till \(x=10^u\) och \(y=10^v\)', mt(r'x=10^{4/3}'), mt(r'y=10^{5/3}'))],
        r'\((x,y)=(10^{4/3},10^{5/3})\).')


def u_6_06(g):
    return enkel(
        [li(r'Produktlagen \(\lg a+\lg b=\lg(ab)\)', p('En summa av logaritmer blir logaritmen av en produkt.'),
            mt(r'\lg2+\lg7=\lg(2\cdot7)'), mt(r'=\lg14'))],
        r'\(\lg14\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
