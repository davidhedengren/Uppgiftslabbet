r"""Kvalitetslyft fas 5, Ma2c: potensekvationer, första delen 2.197–2.382 (15 uppgifter, 2026-12-22).

Facit var korta stycken utan rubriker, eller steg med ⇒ och \quad. Ofta stod två räkningar på samma rad. Några facit
slutade utan sista räkningen (2.236), och 2.233 byggde på rötternas summa, som inte är genomgången, och slutade med
”Svar: Alltså gäller …”. Nu skriver varje facit ut metoden i rubriken: kvadratrotsmetoden \(x^2=a\) ger
\(x=\pm\sqrt a\), kubikroten för udda exponent, att bryta ut en faktor och att jämn exponent ger två lösningar.
2.233 löses med pq-formeln i \(u=x^2\). Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensekvationer-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensekvationer'
KUB = r'Udda exponent: \(x^3=a\) ger \(x=\sqrt[3]{a}\)'
KVAD = r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_197(g):
    return en(
        [li(KUB, mt(r'2x+1=\sqrt[3]{27}'), mt(r'2x+1=3')),
         li(r'Lös ut \(x\)', mt(r'2x=2'), mt(r'x=1'))],
        r'\(x=1\)')


def u_2_198(g):
    return en(
        [li(r'Flytta allt till vänsterledet och bryt ut \(x^2\)', mt(r'x^6-64x^2=0'), mt(r'x^2(x^4-64)=0')),
         li(r'Nollproduktmetoden: \(x^2=0\) eller \(x^4=64\)', mt(r'x^2=0'), mt(r'x=0')),
         li(r'Jämn exponent: \(x^4=64\) ger \(x=\pm\sqrt[4]{64}\)', mt(r'x^4=64'), mt(r'x^2=8'),
            mt(r'x=\pm\sqrt{8}=\pm2\sqrt{2}'), p(r'\(x^2=-8\) ger inga reella lösningar.'))],
        r'\(x=0\) eller \(x=\pm2\sqrt2\).')


def u_2_231(g):
    return en(
        [li(KUB, mt(r'x-2=\sqrt[3]{64}'), mt(r'x-2=4')),
         li(r'Lös ut \(x\)', mt(r'x=6'))],
        r'\(x=6\)')


def u_2_233(g):
    return en(
        [li(r'Sätt \(u=x^2\)', mt(r'u^2-au+4=0'),
            p(r'Varje positiv rot \(u\) ger två \(x\): \(x=\pm\sqrt{u}\). Fyra olika \(x\) kräver två olika positiva '
              r'\(u\).')),
         li(r'Pq-formeln: \(u=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            p(r'Här är \(p=-a\) och \(q=4\).'), mt(r'u=\frac{a}{2}\pm\sqrt{\frac{a^2}{4}-4}')),
         li(r'Två olika rötter: uttrycket under roten är positivt', mt(r'\frac{a^2}{4}-4\gt0'), mt(r'a^2\gt16'),
            mt(r'a\lt-4\ \text{eller}\ a\gt4')),
         li(r'Båda rötterna positiva kräver \(a\gt0\)',
            p(r'Roten är mindre än \(\frac{|a|}{2}\). Om \(a\gt4\) är båda \(u\) positiva. Om \(a\lt-4\) är båda '
              r'negativa.'))],
        r'\(a\gt4\)',
        ledtrad=r'Sätt \(u=x^2\). Fyra olika reella \(x\) kräver två olika positiva rötter \(u\).')


def u_2_234(g):
    return en(
        [li(r'Dela båda leden med 4', mt(r'x^2=\frac{49}{4}')),
         li(KVAD, mt(r'x=\pm\sqrt{\frac{49}{4}}'), mt(r'x=\pm\frac{7}{2}'))],
        r'\(x=\pm\frac72\).')


def u_2_235(g):
    return en(
        [li('Dela båda leden med 3', mt(r'(x+1)^2=9')),
         li(KVAD, mt(r'x+1=\pm3')),
         li('Lös de två ekvationerna', mt(r'x=-1+3=2'), mt(r'x=-1-3=-4'))],
        r'\(x=2\) eller \(x=-4\)')


def u_2_236(g):
    return en(
        [li('Dela båda leden med 3', mt(r'x^4=16')),
         li(r'Jämn exponent ger två lösningar: \(x=\pm\sqrt[4]{16}\)', mt(r'2^4=16'), mt(r'x=\pm2'))],
        r'\(x=-2\) eller \(x=2\).')


def u_2_242(g):
    return en(
        [li(KVAD.replace('x^2=a', 'u^2=a').replace('x=', 'u='), p(r'Här är \(u=x^2-1\).'), mt(r'x^2-1=\pm4')),
         li(r'Fallet \(x^2-1=4\)', mt(r'x^2=5'), mt(r'x=\pm\sqrt{5}')),
         li(r'Fallet \(x^2-1=-4\)', mt(r'x^2=-3'), p('En kvadrat kan inte vara negativ, så det fallet ger inga '
                                                     'reella lösningar.'))],
        r'\(x=\pm\sqrt5\).',
        ledtrad=r'Sätt \(u=x^2-1\). Då blir ekvationen \(u^2=16\), som ger två möjliga värden på \(u\). Vilka av dem '
                r'ger reella \(x\)?')


def u_2_252(g):
    return en(
        [li('Dela båda leden med 2', mt(r'x^3=27')),
         li(KUB, mt(r'x=\sqrt[3]{27}=3'))],
        r'\(x=3\).')


def u_2_265(g):
    return en(
        [li(r'Två lösningar kräver \(a\gt0\): \(x=\pm\sqrt{a}\)', p(r'Lösningarna är \(-\sqrt{a}\) och \(\sqrt{a}\).')),
         li(r'Skillnaden mellan lösningarna är \(2\sqrt{a}\)', mt(r'2\sqrt{a}=10'), mt(r'\sqrt{a}=5'), mt(r'a=25'))],
        r'\(a=25\).')


def u_2_348(g):
    return en(
        [li(r'Lös ut \(x^2\)', mt(r'3x^2=48'), mt(r'x^2=16')),
         li(KVAD, mt(r'x=\pm4'))],
        r'\(x=4\) eller \(x=-4\)')


def u_2_349(g):
    return en(
        [li(r'Flytta allt till vänsterledet och bryt ut \(x^4\)', mt(r'x^8-16x^4=0'), mt(r'x^4(x^4-16)=0')),
         li(r'Nollproduktmetoden: \(x^4=0\) eller \(x^4=16\)', mt(r'x^4=0'), mt(r'x=0')),
         li(r'Jämn exponent: \(x^4=16\) ger \(x=\pm\sqrt[4]{16}\)', mt(r'x=\pm2'))],
        r'\(x=-2,0,2\).',
        ledtrad=r'Faktorisera ut \(x^4\) innan du löser de två faktorerna.')


def u_2_350(g):
    return en(
        [li(KUB, mt(r'x-2=\sqrt[3]{125}'), mt(r'x-2=5')),
         li(r'Lös ut \(x\)', mt(r'x=7'))],
        r'\(x=7\)',
        ledtrad=r'Ta kubikroten ur båda leden innan du löser ut \(x\).')


def u_2_381(g):
    return en(
        [li(r'Lös ut \(x^2\)', mt(r'x^2=-4')),
         li(r'En kvadrat är aldrig negativ: \(x^2\ge0\)', p(r'Inget reellt \(x\) ger \(x^2=-4\).'))],
        'Inga reella lösningar (0 stycken)')


def u_2_382(g):
    return en(
        [li(KVAD, mt(r'x-1=\pm4')),
         li('Lös de två ekvationerna', mt(r'x=1+4=5'), mt(r'x=1-4=-3'))],
        r'\(x=5\) eller \(x=-3\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
