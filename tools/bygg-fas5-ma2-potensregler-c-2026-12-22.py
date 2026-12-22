r"""Kvalitetslyft fas 5, Ma2c: potensregler, sista delen 2.681 och 2.1781–2.1805 (9 uppgifter, 2026-12-22).

Facit hade redan rubriker men också aligned-block, \quad, \qquad och ⇒, flera räkningar per rad och i 2.1803 en
allmän rubrik ”Kontroll: …”. 2.681 hade två lagar i samma steg och den allmänna ledtråden ”Försök först skriva om
uttrycken …”, som nu är ersatt. Nu har varje rad en räkning, och rubrikerna säger vad som jämförs. Uppgiftstexterna,
de övriga ledtrådarna och svaren är oförändrade. Området är därmed genomgånget.

Kör: python3 tools/bygg-fas5-ma2-potensregler-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensregler'
POTPOT = r'Potens av en potens: \((a^m)^n=a^{m\cdot n}\)'
SAMMA = r'Samma bas: \(a^m=a^n\) ger \(m=n\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_681(g):
    return en(
        [li(r'Multiplikation med samma bas: \(a^m\cdot a^n=a^{m+n}\)', mt(r'x^{5/2}\cdot x^{3/2}=x^{\frac{5}{2}+\frac{3}{2}}'),
            mt(r'=x^{8/2}=x^4')),
         li(r'Division med samma bas: \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'\frac{x^4}{x^3}=x^{4-3}=x'))],
        r'\(x\)',
        ledtrad=r'Addera exponenterna i täljaren först. Bråken har redan samma nämnare.')


def u_2_1781(g):
    return en(
        [li(r'Skriv 1 024 som en potens av 2: \(2^{10}=1\,024\)',
            p('Dubblera från 2: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1 024. Det är tio tvåor.')),
         li(SAMMA, mt(r'2^n=2^{10}'), mt(r'n=10'))],
        r'\(n=10\)')


def u_2_1791(g):
    return en(
        [li(r'Skriv 9 som en potens av 3: \(9=3^2\)', mt(r'9^4=\left(3^2\right)^4')),
         li(POTPOT, mt(r'\left(3^2\right)^4=3^{2\cdot4}=3^8')),
         li(SAMMA, mt(r'3^8=3^n'), mt(r'n=8'))],
        r'\(n=8\)')


def u_2_1797(g):
    return en(
        [li(r'Skriv alla tal som potenser av 2: \(4=2^2\) och \(8=2^3\)',
            mt(r'\frac{2^n\cdot\left(2^2\right)^3}{2^3}=\frac{2^n\cdot2^6}{2^3}')),
         li(r'Potenslagarna: \(a^m\cdot a^n=a^{m+n}\) och \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'2^{n+6-3}=2^{n+3}')),
         li(SAMMA, mt(r'n+3=10'), mt(r'n=7'))],
        r'\(n=7\)')


def u_2_1800(g):
    return en(
        [li(r'Skriv alla med exponenten 10: \((a^m)^n=a^{m\cdot n}\)', mt(r'2^{30}=\left(2^3\right)^{10}=8^{10}'),
            mt(r'3^{20}=\left(3^2\right)^{10}=9^{10}'), p(r'\(5^{10}\) har redan exponenten 10.')),
         li('Samma exponent: störst bas ger störst tal', p(r'\(9\gt8\gt5\), så \(9^{10}=3^{20}\) är störst.'))],
        r'\(3^{20}\) är störst.')


def u_2_1801(g):
    return en(
        [li(r'Skriv båda leden med basen 5: \(25=5^2\) och \(125=5^3\)', mt(r'\left(5^2\right)^x=\left(5^3\right)^{x-1}')),
         li(POTPOT, mt(r'5^{2x}=5^{3x-3}')),
         li(SAMMA, mt(r'2x=3x-3'), mt(r'x=3')),
         li(r'Båda leden när \(x=3\)', mt(r'25^3=\left(5^2\right)^3=5^6'), mt(r'125^2=\left(5^3\right)^2=5^6'))],
        r'\(x=3\)')


def u_2_1802(g):
    return en(
        [li(r'Rationell exponent: \(\sqrt[n]{a^m}=a^{m/n}\)', mt(r'\sqrt[3]{x^2}=x^{2/3}'), mt(r'\sqrt{x^3}=x^{3/2}')),
         li(r'Potenslagarna: \(a^m\cdot a^n=a^{m+n}\) och \(\frac{a^m}{a^n}=a^{m-n}\)',
            mt(r'\frac{x^{2/3}\cdot x^{3/2}}{x^{1/6}}=x^{\frac{2}{3}+\frac{3}{2}-\frac{1}{6}}')),
         li(r'Gemensam nämnare 6 i exponenten', mt(r'\frac{4}{6}+\frac{9}{6}-\frac{1}{6}=\frac{12}{6}=2'), mt(r'x^2'))],
        r'\(x^2\)')


def u_2_1803(g):
    return en(
        [li(r'Samma enhet: \(100\text{ m}=100\,000\text{ mm}\)', mt(r'0{,}1\cdot2^n\gt100\,000'),
            p(r'Multiplicera med 10.'), mt(r'2^n\gt1\,000\,000')),
         li(r'Uppskatta med \(2^{10}=1\,024\approx10^3\) och \((a^m)^n=a^{m\cdot n}\)',
            mt(r'2^{20}=\left(2^{10}\right)^2\approx10^6')),
         li(r'\(2^{19}\) räcker inte men \(2^{20}\) gör det', mt(r'2^{19}=524\,288\lt10^6'),
            mt(r'2^{20}=1\,048\,576\gt10^6'))],
        'Papperet skulle behöva vikas 20 gånger.')


def u_2_1805(g):
    return en(
        [li(r'Bryt ut \(2^{46}\) i täljaren: \(a^m\cdot a^n=a^{m+n}\)', mt(r'2^{50}+2^{48}=2^{46}\left(2^4+2^2\right)'),
            mt(r'=2^{46}\cdot20')),
         li(r'Bryt ut \(2^{46}\) i nämnaren', mt(r'2^{48}-2^{46}=2^{46}\left(2^2-1\right)'), mt(r'=2^{46}\cdot3')),
         li(r'Förkorta med \(2^{46}\)', mt(r'\frac{2^{46}\cdot20}{2^{46}\cdot3}=\frac{20}{3}'))],
        r'\(\dfrac{20}{3}\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
