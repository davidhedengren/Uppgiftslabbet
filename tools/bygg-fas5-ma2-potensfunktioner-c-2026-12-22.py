r"""Kvalitetslyft fas 5, Ma2c: potensfunktioner, sista delen 2.1715–2.1740 (14 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-09 hade aligned, ⇒ och \quad, allmänna rubriker (”Kontroll”, ”Slutsats”, ”Beräkna”, ”Några
värden”) och räknarsvar utan förklaring. Nu står en räkning per rad, rubrikerna säger vad som prövas, och lösningar med
rationell exponent visar varför man upphöjer till det inverterade talet. Uppgiftstexterna, ledtrådarna och svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensfunktioner-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensfunktioner'


def u_2_1715(g):
    return enkel(
        [li('Dela båda leden med 2', mt(r'x^4=81')),
         li(r'Jämn exponent och \(x\gt0\): ta den positiva fjärderoten', mt(r'x=\sqrt[4]{81}'), mt(r'x=3'),
            p(r'Det stämmer, eftersom \(3^4=81\).'))],
        r'\(x=3\)')


def u_2_1716(g):
    return enkel(
        [li(r'Läs av punkten \((2,\ 6)\) på grafen', p('Punkten är utsatt i figuren, och där kan både \\(x\\) och \\(y\\) läsas av exakt.')),
         li(r'Sätt in \(x=2\) och \(y=6\) i \(y=ax^3\)', mt(r'6=a\cdot2^3'), mt(r'6=8a'), mt(r'a=\frac{6}{8}=0{,}75'))],
        r'\(a=0{,}75\)')


def u_2_1723(g):
    return enkel(
        [li(r'\(x=1\) ger \(a\) direkt, eftersom \(1^n=1\)', mt(r'y=a\cdot1^n=a'), mt(r'a=2')),
         li(r'Använd \(x=2\): \(16=2\cdot2^n\)', mt(r'2^n=8'), mt(r'n=3')),
         li(r'Pröva \(x=3\) i \(y=2x^3\)', mt(r'2\cdot3^3=2\cdot27=54'), p('Det stämmer med tabellen.'))],
        r'\(a=2,\ n=3\)')


def u_2_1724(g):
    return enkel(
        [li('Dela båda leden med 3', mt(r'x^{0{,}5}=7')),
         li(r'\(x^{0{,}5}=\sqrt{x}\): kvadrera båda leden', mt(r'\sqrt{x}=7'), mt(r'x=7^2=49'))],
        r'\(x=49\)')


def u_2_1727(g):
    return enkel(
        [li(r'Udda exponent: tredjeroten ur båda leden ger \(x=\sqrt[3]{50}\)', mt(r'x=50^{1/3}'),
            mt(r'x\approx3{,}684')),
         li(r'Rimligt: \(3^3=27\) och \(4^3=64\)', p(r'50 ligger mellan 27 och 64, så \(x\) ligger mellan 3 och 4.'),
            mt(r'3{,}684^3\approx50{,}0'))],
        r'\(x\approx3{,}684\)')


def u_2_1728(g):
    return enkel(
        [li(r'Fördubblat \(x\) multiplicerar \(y\) med \(2^n\)', mt(r'\frac{a(2x)^n}{ax^n}=2^n')),
         li(r'\(y\) blir en fjärdedel: \(2^n=\frac{1}{4}\)', mt(r'\frac{1}{4}=\frac{1}{2^2}=2^{-2}'), mt(r'n=-2'))],
        r'\(n=-2\)')


def u_2_1729(g):
    return enkel(
        [li(r'Punkten \((1,\ 4)\) ger \(a\), eftersom \(1^n=1\)', mt(r'4=a\cdot1^n'), mt(r'a=4')),
         li(r'Sätt in \((2,\ 32)\) i \(y=4x^n\)', mt(r'32=4\cdot2^n'), mt(r'2^n=8'), mt(r'n=3'))],
        r'\(a=4,\ n=3\)')


def u_2_1730(g):
    return enkel(
        [li(r'Skriv om: \(5x^{-1}=\frac{5}{x}\)', p(r'När \(x\) blir större blir nämnaren större och bråket mindre.')),
         li(r'Pröva \(x=1\), \(x=5\) och \(x=10\)', mt(r'x=1\text{ ger }y=5'), mt(r'x=5\text{ ger }y=1'),
            mt(r'x=10\text{ ger }y=0{,}5')),
         li(r'\(\frac{5}{x}\) minskar men blir aldrig 0',
            p(r'Täljaren är 5, så bråket är positivt för alla \(x\gt0\).'))],
        r'\(y\) minskar när \(x\) ökar.')


def u_2_1732(g):
    return enkel(
        [li(r'Dividera ekvationerna så att \(a\) försvinner', mt(r'\frac{90}{10}=\frac{a\cdot6^n}{a\cdot2^n}'),
            mt(r'9=3^n'), mt(r'n=2')),
         li(r'Sätt in \((2,\ 10)\) i \(y=ax^2\)', mt(r'10=a\cdot4'), mt(r'a=2{,}5')),
         li(r'Pröva \((6,\ 90)\) i \(y=2{,}5x^2\)', mt(r'2{,}5\cdot36=90'))],
        r'\(a=2{,}5,\ n=2\)')


def u_2_1734(g):
    return enkel(
        [li(r'Sätt \(y=12\) och dela med 2,4', mt(r'2{,}4x^{0{,}6}=12'), mt(r'x^{0{,}6}=5')),
         li(r'Upphöj båda leden till \(\frac{1}{0{,}6}\), eftersom \(0{,}6\cdot\frac{1}{0{,}6}=1\)',
            mt(r'x=5^{1/0{,}6}=5^{5/3}'), mt(r'x\approx14{,}62')),
         li(r'Pröva \(x=14{,}62\) i modellen', mt(r'2{,}4\cdot14{,}62^{0{,}6}\approx12{,}0'))],
        r'\(x\approx14{,}62\)')


def u_2_1736(g):
    return enkel(
        [li(r'Sätt modellerna lika och dela med \(x^{0{,}5}\)', mt(r'4x^{0{,}5}=x^2'), mt(r'4=x^{1{,}5}')),
         li(r'Upphöj båda leden till \(\frac{1}{1{,}5}=\frac{2}{3}\)', mt(r'x=4^{2/3}'), mt(r'x\approx2{,}52')),
         li(r'Båda modellerna ger samma värde för \(x=2{,}52\)', mt(r'f(2{,}52)=4\cdot2{,}52^{0{,}5}\approx6{,}35'),
            mt(r'g(2{,}52)=2{,}52^2\approx6{,}35'))],
        r'\(x\approx2{,}52\)')


def u_2_1737(g):
    return enkel(
        [li(r'Om \(L\) multipliceras med \(k\) multipliceras \(T\) med \(k^{0{,}5}\)',
            mt(r'\frac{2{,}0\cdot(kL)^{0{,}5}}{2{,}0\cdot L^{0{,}5}}=k^{0{,}5}')),
         li(r'En ökning med 50 % ger faktorn 1,5: \(k^{0{,}5}=1{,}5\)', p('Kvadrera båda leden.'),
            mt(r'k=1{,}5^2=2{,}25'))],
        r'Pendeln måste bli \(2{,}25\) gånger så lång.')


def u_2_1738(g):
    return enkel(
        [li(r'Dividera ekvationerna så att \(a\) försvinner', mt(r'\frac{15}{10}=\frac{a\cdot9^n}{a\cdot4^n}'),
            mt(r'1{,}5=\left(\frac{9}{4}\right)^n')),
         li(r'\(\frac{9}{4}=1{,}5^2\), så båda leden är potenser av 1,5', mt(r'1{,}5=\left(1{,}5^2\right)^n=1{,}5^{2n}'),
            mt(r'2n=1'), mt(r'n=0{,}5')),
         li(r'Sätt in \((4,\ 10)\) i \(y=ax^{0{,}5}\)', mt(r'10=a\cdot\sqrt{4}=2a'), mt(r'a=5')),
         li(r'Pröva \((9,\ 15)\) i \(y=5x^{0{,}5}\)', mt(r'5\cdot\sqrt{9}=15'))],
        r'\(a=5,\ n=0{,}5\)')


def u_2_1740(g):
    return enkel(
        [li(r'Dividera så att \(a\) försvinner: \(\frac{f(8)}{f(2)}=4^n\)', mt(r'4^n=\frac{48}{6}=8'),
            mt(r'2^{2n}=2^3'), mt(r'n=1{,}5')),
         li(r'Från \(x=8\) till \(x=32\) multipliceras \(x\) också med 4', mt(r'\frac{f(32)}{f(8)}=4^n=8')),
         li(r'Multiplicera \(f(8)\) med 8', mt(r'f(32)=48\cdot8=384'))],
        r'\(f(32)=384\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
