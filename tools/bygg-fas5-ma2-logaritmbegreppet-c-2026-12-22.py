r"""Kvalitetslyft fas 5, Ma2c: logaritmbegreppet, tredje delen 2.1097–2.1107 (8 uppgifter, 2026-12-22).

Påfyllnaden 2026-11 hade bra steg, men flera rader hade ⇒, ⇔ eller \quad, några rubriker saknade matematik
(”Ringa in 4500 mellan två tiopotenser”, ”Vid multiplikation adderas exponenterna”), en rubrik sa ”avrunda” och
2.1105 hade ”Ungefär” i svaret. Nu står en räkning per rad och rubrikerna har formeln eller talet, till exempel
”\(10^a\cdot10^b=10^{a+b}\)” och ”\(pH=3{,}2\) ger \(\lg[\mathrm H^+]=-3{,}2\)”. Uppgiftstexterna, ledtrådarna och
svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmbegreppet-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmbegreppet'


def u_2_1097(g):
    return enkel(
        [li(r'\(10^x=500\) betyder att \(x=\lg500\)', mt(r'x=\lg500')),
         li(r'Beräkna \(\lg500\) med räknaren', mt(r'x\approx2{,}699'),
            p(r'Rimligt: 500 ligger mellan \(10^2\) och \(10^3\).'))],
        r'\(x\approx2{,}699\)')


def u_2_1098(g):
    return enkel(
        [li(r'4500 ligger mellan \(10^3\) och \(10^4\)', mt(r'1000\lt4500\lt10\,000')),
         li(r'\(\lg\) växer med talet: \(\lg10^3=3\) och \(\lg10^4=4\)', mt(r'3\lt\lg4500\lt4'))],
        'Mellan 3 och 4.')


def u_2_1101(g):
    return enkel(
        [li(r'Potenslagen \(10^a\cdot10^b=10^{a+b}\)', mt(r'10^{2{,}5}\cdot10^{1{,}5}=10^{2{,}5+1{,}5}'), mt(r'=10^4')),
         li(r'\(\lg\) av en tiopotens är exponenten', mt(r'\lg10^4=4'))],
        '4')


def u_2_1103(g):
    return enkel(
        [li(r'Skriv högerledet som en tiopotens: \(0{,}1=10^{-1}\)', mt(r'10^{x-4}=10^{-1}')),
         li('Samma bas: exponenterna är lika', mt(r'x-4=-1'), mt(r'x=3'))],
        r'\(x=3\)')


def u_2_1104(g):
    return enkel(
        [li(r'\(\mathrm{pH}=3{,}2\) ger \(\lg[\mathrm H^+]=-3{,}2\)', mt(r'-\lg[\mathrm H^+]=3{,}2'),
            mt(r'\lg[\mathrm H^+]=-3{,}2')),
         li(r'Skriv om till en tiopotens: \([\mathrm H^+]=10^{-3{,}2}\)', mt(r'[\mathrm H^+]\approx6{,}3\cdot10^{-4}'))],
        r'\(6{,}3\cdot10^{-4}\) mol/dm³')


def u_2_1105(g):
    return enkel(
        [li(r'Ökningen är \(L_2-L_1\) med intensiteten \(2I\)',
            mt(r'L_2-L_1=10\lg\frac{2I}{I_0}-10\lg\frac{I}{I_0}')),
         li(r'Logaritmlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'=10\lg\frac{2I/I_0}{I/I_0}'), mt(r'=10\lg2'),
            mt(r'\approx3{,}0'))],
        'Cirka 3,0 dB')


def u_2_1106(g):
    return enkel(
        [li(r'Skriv om varje magnitud: \(\frac{A}{A_0}=10^M\)', mt(r'\frac{A_6}{A_0}=10^6'), mt(r'\frac{A_4}{A_0}=10^4')),
         li(r'\(A_0\) tar ut varandra när utslagen jämförs', mt(r'\frac{A_6}{A_4}=\frac{10^6}{10^4}'), mt(r'=100'))],
        '100 gånger större')


def u_2_1107(g):
    return enkel(
        [li(r'\(\lg(x^2)=2\) betyder \(x^2=10^2\)', mt(r'x^2=100')),
         li(r'\(x=\pm10\), men villkoret \(x\gt0\) utesluter \(-10\)', mt(r'x=10'))],
        r'\(x=10\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
