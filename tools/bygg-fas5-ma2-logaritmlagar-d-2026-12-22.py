r"""Kvalitetslyft fas 5, Ma2c: logaritmlagar, sista delen 2.1302–2.1325 (15 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-07 hade bra rubriker, men flera räkningar stod i aligned-block och \quad stod mellan
pq-formelns rötter. Tre rubriker saknade matematik (”Talen innanför är lika”). Nu står en räkning per rad, och
rubrikerna har likheten eller lagen, till exempel ”\(\lg(4x)=\lg20\) ger \(4x=20\)” eller ”Ökningen är \(10\lg k\)”.
Ledtråden i 2.1308 har fått \(x^2\) och \(\lg x\) i matematikläge. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmlagar-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmlagar'


def u_2_1302(g):
    return enkel(
        [li(r'Faktorn blir en exponent: \(p\lg a=\lg a^p\)', mt(r'\frac{1}{2}\lg49=\lg49^{1/2}')),
         li(r'Exponenten \(\frac{1}{2}\) är kvadratroten', mt(r'=\lg\sqrt{49}'), mt(r'=\lg7'))],
        r'\(\lg7\)')


def u_2_1303(g):
    return enkel(
        [li(r'Produktlagen: \(\lg x+\lg4=\lg(4x)\)', mt(r'\lg(4x)=\lg20')),
         li(r'\(\lg(4x)=\lg20\) ger \(4x=20\)', mt(r'4x=20'), mt(r'x=5'))],
        r'\(x=5\)')


def u_2_1304(g):
    return enkel(
        [li(r'Kvotlagen: \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg\frac{x}{2}=\lg9')),
         li(r'\(\lg\frac{x}{2}=\lg9\) ger \(\frac{x}{2}=9\)', mt(r'\frac{x}{2}=9'), mt(r'x=18'))],
        r'\(x=18\)')


def u_2_1305(g):
    return enkel(
        [li(r'Produktlagen: \(\lg2+\lg a=\lg(2a)\)', mt(r'\lg(2a)=\lg6')),
         li(r'\(\lg(2a)=\lg6\) ger \(2a=6\)', mt(r'2a=6'), mt(r'a=3'))],
        r'\(a=3\)')


def u_2_1306(g):
    return enkel(
        [li(r'Produktlagen: \(\lg x+\lg5=\lg(5x)\)', mt(r'\lg(5x)=2')),
         li(r'\(\lg(5x)=2\) betyder \(5x=10^2\)', mt(r'5x=100'), mt(r'x=20'))],
        r'\(x=20\)')


def u_2_1307(g):
    return enkel(
        [li(r'Kvotlagen: \(\lg(4x)-\lg2=\lg\frac{4x}{2}\)', mt(r'=\lg(2x)'), mt(r'\lg(2x)=2')),
         li(r'\(\lg(2x)=2\) betyder \(2x=10^2\)', mt(r'2x=100'), mt(r'x=50'))],
        r'\(x=50\)')


def u_2_1308(g):
    return enkel(
        [li(r'Produktlagen: \(\lg x+\lg(4x)=\lg(4x^2)\)', mt(r'\lg(4x^2)=2')),
         li(r'\(\lg(4x^2)=2\) betyder \(4x^2=10^2\)', mt(r'4x^2=100'), mt(r'x^2=25'), mt(r'x=\pm5')),
         li(r'\(\lg x\) finns bara för \(x\gt0\)',
            p(r'\(x=-5\) är ingen lösning. Pröva: \(\lg5+\lg20=\lg100=2\).'))],
        r'\(x=5\)',
        ledtrad=r'Slå ihop till en logaritm och lös ut \(x^2\). Vilka \(x\) går att sätta in i \(\lg x\)?')


def u_2_1310(g):
    return enkel(
        [li(r'Produktlagen: \(\lg\big((x+2)(x-1)\big)=1\)', p(r'\(\lg y=1\) betyder \(y=10\):'),
            mt(r'(x+2)(x-1)=10'), mt(r'x^2+x-2=10'), mt(r'x^2+x-12=0')),
         li(r'pq-formeln med \(p=1\) och \(q=-12\)', mt(r'x=-\frac{1}{2}\pm\sqrt{\frac{1}{4}+12}'),
            mt(r'=-\frac{1}{2}\pm\frac{7}{2}'), mt(r'x=3'), p('eller'), mt(r'x=-4')),
         li(r'Båda logaritmerna kräver \(x\gt1\)',
            p(r'\(x=-4\) ger \(\lg(-2)\), som inte finns. Pröva: \(\lg5+\lg2=\lg10=1\).'))],
        r'\(x=3\)')


def u_2_1311(g):
    return enkel(
        [li(r'Kvotlagen: \(\lg\frac{x+6}{x-3}=1\)', p(r'\(\lg y=1\) betyder \(y=10\):'), mt(r'\frac{x+6}{x-3}=10')),
         li(r'Multiplicera med \(x-3\)', mt(r'x+6=10x-30'), mt(r'36=9x'), mt(r'x=4')),
         li(r'Logaritmerna kräver \(x\gt3\), och \(4\gt3\)', mt(r'\lg10-\lg1=1-0=1'))],
        r'\(x=4\)')


def u_2_1312(g):
    return enkel(
        [li(r'Potenslagen: \(2\lg(x-1)=\lg(x-1)^2\)', mt(r'(x-1)^2=x+11'), mt(r'x^2-2x+1=x+11'), mt(r'x^2-3x-10=0')),
         li(r'pq-formeln med \(p=-3\) och \(q=-10\)', mt(r'x=\frac{3}{2}\pm\sqrt{\frac{9}{4}+10}'),
            mt(r'=\frac{3}{2}\pm\frac{7}{2}'), mt(r'x=5'), p('eller'), mt(r'x=-2')),
         li(r'\(\lg(x-1)\) kräver \(x\gt1\)',
            p(r'\(x=-2\) är ingen lösning. Pröva: \(2\lg4=\lg16\) och \(\lg(5+11)=\lg16\).'))],
        r'\(x=5\)')


def u_2_1320(g):
    return enkel(
        [li(r'Intensiteten \(100I\) och produktlagen', mt(r'L_{\text{ny}}=10\lg\frac{100I}{I_0}'),
            mt(r'=10\left(\lg100+\lg\frac{I}{I_0}\right)')),
         li(r'\(\lg100=2\)', mt(r'=10\cdot2+10\lg\frac{I}{I_0}'), mt(r'=20+L'))],
        'Med 20 dB.')


def u_2_1321(g):
    return enkel(
        [li(r'Intensiteten \(kI\) och produktlagen', mt(r'10\lg\frac{kI}{I_0}=10\lg k+10\lg\frac{I}{I_0}'),
            p(r'Ökningen är termen \(10\lg k\).')),
         li(r'Lös \(10\lg k=30\)', mt(r'\lg k=3'), mt(r'k=10^3=1000'))],
        '1000 gånger större.')


def u_2_1322(g):
    return enkel(
        [li(r'Koncentrationen i A är \(1000c\)', mt(r'\text{pH}_A=-\lg(1000c)'), mt(r'=-(\lg1000+\lg c)')),
         li(r'\(\lg1000=3\)', mt(r'=-3-\lg c'), mt(r'=\text{pH}_B-3'))],
        'pH är 3 lägre i lösning A.')


def u_2_1323(g):
    return enkel(
        [li(r'Utslaget \(10A\) och produktlagen', mt(r'M_{\text{ny}}=\lg\frac{10A}{A_0}'), mt(r'=\lg10+\lg\frac{A}{A_0}')),
         li(r'\(\lg10=1\)', mt(r'=1+4{,}6=5{,}6'))],
        'Magnituden 5,6.')


def u_2_1325(g):
    return enkel(
        [li(r'Dubbla intensiteten och produktlagen', mt(r'L_2=10\lg\frac{2I}{I_0}'), mt(r'=10\lg2+10\lg\frac{I}{I_0}')),
         li(r'\(\lg2\approx0{,}30\)', mt(r'\approx10\cdot0{,}30+70'), mt(r'=73'))],
        '73 dB.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
