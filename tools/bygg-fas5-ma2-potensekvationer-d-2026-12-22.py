r"""Kvalitetslyft fas 5, Ma2c: potensekvationer, sista delen 2.1806–2.1837 (15 uppgifter, 2026-12-22).

Påfyllnaden från 2026-12 hade bra rubriker men skrev båda lösningarna på en rad med \quad, hade aligned-block och ⇒
och i 2.1836 två rötter på samma rad med \qquad. Rubriken ”Jämn exponent: \(x^n=a\) …” upprepades ordagrant med
\(x\) som bas även där basen är en parentes. Nu har varje rad en räkning, ”eller” står mellan lösningarna, och
rubriken säger vilken bas som gäller. Pq-stegen i 2.1836 och 2.1837 har p och q utskrivna. Uppgiftstexterna,
ledtrådarna och svaren är oförändrade. Området är därmed genomgånget.

Kör: python3 tools/bygg-fas5-ma2-potensekvationer-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensekvationer'
JAMN = r'Jämn exponent: \(x^n=a\) med \(a\gt0\) har två lösningar, \(x=\pm\sqrt[n]{a}\)'
UDDA = r'Udda exponent: \(x^n=a\) har en lösning, \(x=\sqrt[n]{a}\)'


def jamn(bas, n='2', a='a'):
    return rf'Jämn exponent: \(({bas})^{n}={a}\) ger \({bas}=\pm\sqrt{{{a}}}\)' if n == '2' else \
        rf'Jämn exponent: \(({bas})^{n}={a}\) ger \({bas}=\pm\sqrt[{n}]{{{a}}}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1806(g):
    return en(
        [li(JAMN, mt(r'x=\pm\sqrt{121}')),
         li(r'\(11^2=121\) och \((-11)^2=121\)', mt(r'x=-11\ \text{eller}\ x=11'))],
        r'\(x=-11\) eller \(x=11\)')


def u_2_1810(g):
    return en(
        [li(JAMN, mt(r'x=\pm\sqrt[4]{625}')),
         li(r'\(5^4=625\)', mt(r'x=-5\ \text{eller}\ x=5'))],
        r'\(x=-5\) eller \(x=5\)')


def u_2_1816(g):
    return en(
        [li(jamn('x+1', a='36'), mt(r'x+1=6\ \text{eller}\ x+1=-6')),
         li(r'Lös ut \(x\) i båda fallen', mt(r'x=6-1=5'), mt(r'x=-6-1=-7'))],
        r'\(x=5\) eller \(x=-7\)')


def u_2_1817(g):
    return en(
        [li(JAMN, mt(r'x=\pm\sqrt{0{,}49}')),
         li(r'\(0{,}7^2=0{,}49\)', mt(r'x=-0{,}7\ \text{eller}\ x=0{,}7'))],
        r'\(x=-0{,}7\) eller \(x=0{,}7\)')


def u_2_1818(g):
    return en(
        [li('Dela båda leden med 5', mt(r'x^2=36')),
         li(JAMN, mt(r'x=\pm\sqrt{36}'), mt(r'x=-6\ \text{eller}\ x=6'))],
        r'\(x=-6\) eller \(x=6\)')


def u_2_1821(g):
    return en(
        [li('Dela båda leden med 2', mt(r'(x-3)^2=25')),
         li(jamn('x-3', a='25'), mt(r'x-3=5\ \text{eller}\ x-3=-5')),
         li(r'Lös ut \(x\)', mt(r'x=3+5=8'), mt(r'x=3-5=-2'))],
        r'\(x=8\) eller \(x=-2\)')


def u_2_1825(g):
    return en(
        [li(jamn('2x-1', a='81'), mt(r'2x-1=9\ \text{eller}\ 2x-1=-9')),
         li(r'Lös \(2x-1=9\)', mt(r'2x=10'), mt(r'x=5')),
         li(r'Lös \(2x-1=-9\)', mt(r'2x=-8'), mt(r'x=-4'))],
        r'\(x=5\) eller \(x=-4\)')


def u_2_1828(g):
    return en(
        [li(jamn('x^2-13', a='144'), mt(r'x^2-13=12\ \text{eller}\ x^2-13=-12')),
         li(r'Lös ut \(x^2\)', mt(r'x^2=25\ \text{eller}\ x^2=1')),
         li(r'Båda har två lösningar: \(x^2=25\) ger \(x=\pm5\) och \(x^2=1\) ger \(x=\pm1\)',
            p('Alla fyra lösningarna ger rätt värde i parentesen.'))],
        r'\(x=-5\), \(x=-1\), \(x=1\) eller \(x=5\)')


def u_2_1829(g):
    return en(
        [li(r'Samla allt i ett led och bryt ut \(x^3\)', mt(r'x^5-9x^3=0'), mt(r'x^3\left(x^2-9\right)=0')),
         li(r'Nollproduktmetoden: \(x^3=0\) eller \(x^2=9\)', mt(r'x^3=0\ \text{ger}\ x=0'),
            mt(r'x^2=9\ \text{ger}\ x=\pm3'),
            p(r'Om man delar med \(x^3\) försvinner lösningen \(x=0\).'))],
        r'\(x=-3\), \(x=0\) eller \(x=3\)')


def u_2_1831(g):
    return en(
        [li(r'Förändringsfaktor: \(K=K_0\cdot a^n\)', mt(r'200\,000\cdot a^5=120\,000'), mt(r'a^5=0{,}6')),
         li(UDDA, mt(r'a=0{,}6^{1/5}\approx0{,}9029')),
         li(r'Förändringsfaktorn är mindre än 1: minskningen är \(1-a\)', mt(r'1-0{,}9029=0{,}0971'),
            mt(r'0{,}0971\approx9{,}7\,\%'))],
        'Värdet minskar med cirka 9,7 % per år.')


def u_2_1832(g):
    return en(
        [li(r'Lösningarna är \(x=a\pm\sqrt{k}\)', p(r'De ligger lika långt från \(a\) på var sin sida.')),
         li(r'\(a\) ligger mitt emellan lösningarna', mt(r'a=\frac{-2+12}{2}=5')),
         li(r'Avståndet till lösningarna är \(\sqrt k\)', mt(r'\sqrt k=12-5=7'), mt(r'k=7^2=49'))],
        r'\(a=5\) och \(k=49\)')


def u_2_1834(g):
    return en(
        [li(r'Få \((x-1)^4\) ensam', mt(r'2(x-1)^4=162'), mt(r'(x-1)^4=81')),
         li(jamn('x-1', n='4', a='81'), mt(r'x-1=3\ \text{eller}\ x-1=-3')),
         li(r'Lös ut \(x\)', mt(r'x=1+3=4'), mt(r'x=1-3=-2'))],
        r'\(x=4\) eller \(x=-2\)')


def u_2_1835(g):
    return en(
        [li(r'Kubens volym: \(V=s^3\)', mt(r'V=20^3=8\,000')),
         li(r'Klotets volym: \(V=\frac{4\pi r^3}{3}\)', mt(r'\frac{4\pi r^3}{3}=8\,000'),
            mt(r'r^3=\frac{3\cdot8\,000}{4\pi}\approx1\,909{,}9')),
         li(UDDA, mt(r'r=\sqrt[3]{1\,909{,}9}\approx12{,}4'))],
        'Radien är cirka 12,4 cm.')


def u_2_1836(g):
    return en(
        [li(r'Sätt \(t=x^3\). Då är \(x^6=t^2\)', mt(r't^2-9t+8=0')),
         li(r'Lös med pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', p(r'Här är \(p=-9\) och \(q=8\).'),
            mt(r't=4{,}5\pm\sqrt{20{,}25-8}'), mt(r't=4{,}5\pm3{,}5'), mt(r't=1\ \text{eller}\ t=8')),
         li(r'Tillbaka till \(x\) med udda exponent: \(x^3=a\) ger \(x=\sqrt[3]{a}\)', mt(r'x^3=1\ \text{ger}\ x=1'),
            mt(r'x^3=8\ \text{ger}\ x=2'))],
        r'\(x=1\) eller \(x=2\)')


def u_2_1837(g):
    return en(
        [li(jamn('x^2-2x', a='9'), mt(r'x^2-2x=3\ \text{eller}\ x^2-2x=-3')),
         li(r'Första fallet: \(x^2-2x-3=0\) med pq-formeln', p(r'Här är \(p=-2\) och \(q=-3\).'),
            mt(r'x=1\pm\sqrt{1+3}'), mt(r'x=1\pm2'), mt(r'x=3\ \text{eller}\ x=-1')),
         li(r'Andra fallet: \(x^2-2x+3=0\)', p(r'Här är \(p=-2\) och \(q=3\).'), mt(r'x=1\pm\sqrt{1-3}'),
            mt(r'x=1\pm\sqrt{-2}'), p('Roten ur ett negativt tal är inte reell, så fallet ger inga lösningar.'))],
        r'\(x=-1\) eller \(x=3\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
