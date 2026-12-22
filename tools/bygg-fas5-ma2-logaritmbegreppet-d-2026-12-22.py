r"""Kvalitetslyft fas 5, Ma2c: logaritmbegreppet, sista delen 2.1681–2.1708 (16 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-09 upprepade rubriken ”Definitionen: \(\lg a=x\) betyder att \(10^x=a\)” i nästan varje facit,
med ⇔ eller ⇒ och \quad på samma rad, aligned-block och allmänna rubriker (”Tolka”, ”Kvoten”, ”Rimlighet”,
”Beräkna med räknaren”). Nu säger rubriken vad som görs med just det talet, till exempel ”\(\lg x=5\): 10 upphöjt
till 5 ger \(x\)” eller ”31 maskiner räcker inte, 32 gör det”, och varje räkning står på en egen rad. 2.1708 har
”eller” mellan lösningarna. Uppgiftstexterna, ledtrådarna och svaren är oförändrade, och testet
ma2-logaritmbegreppet (2026-12-09) gäller fortfarande.

Kör: python3 tools/bygg-fas5-ma2-logaritmbegreppet-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmbegreppet'


def u_2_1681(g):
    return enkel(
        [li(r'\(\lg x=5\): 10 upphöjt till 5 ger \(x\)', mt(r'x=10^5')),
         li('En etta och fem nollor', mt(r'x=100\,000'))],
        r'\(x=100\,000\)')


def u_2_1682(g):
    return enkel(
        [li(r'\(\lg x=-1\) betyder \(x=10^{-1}\)', mt(r'x=10^{-1}')),
         li(r'Negativ exponent: \(10^{-1}=\frac{1}{10}\)', mt(r'x=0{,}1'))],
        r'\(x=0{,}1\)')


def u_2_1683(g):
    return enkel(
        [li(r'Nio nollor: \(1\,000\,000\,000=10^9\)', mt(r'10^x=10^9')),
         li('Samma bas: exponenterna är lika', mt(r'x=9'))],
        r'\(x=9\)')


def u_2_1685(g):
    return enkel(
        [li(r'\(\lg50\) är exponenten som 10 ska upphöjas till för att ge 50',
            p(r'Om den exponenten heter \(x\) gäller:'), mt(r'10^x=50'))],
        r'\(10^x=50\)')


def u_2_1689(g):
    return enkel(
        [li(r'10 är \(10^1\)', mt(r'10^x=10^1')),
         li(r'Samma bas: \(x=1\)', mt(r'x=1'))],
        r'\(x=1\)')


def u_2_1690(g):
    return enkel(
        [li(r'350 ligger mellan \(10^2\) och \(10^3\)', mt(r'100\lt350\lt1000')),
         li(r'\(\lg\) växer med talet: \(\lg10^2=2\) och \(\lg10^3=3\)', mt(r'2\lt\lg350\lt3'))],
        r'\(\lg350\) ligger mellan 2 och 3.')


def u_2_1692(g):
    return enkel(
        [li(r'40 är ingen jämn tiopotens: \(x=\lg40\)', mt(r'x=\lg40'), mt(r'x\approx1{,}602')),
         li(r'Rimligt: \(10\lt40\lt100\) ger \(1\lt x\lt2\)', p(r'Pröva: \(10^{1{,}602}\approx40\).'))],
        r'\(x=\lg40\approx1{,}602\)')


def u_2_1693(g):
    return enkel(
        [li(r'\(\lg x=1{,}2\) betyder \(x=10^{1{,}2}\)', mt(r'x=10^{1{,}2}'), mt(r'x\approx15{,}85')),
         li(r'Exponenten ligger mellan 1 och 2, så \(10\lt x\lt100\)', p('Svaret 15,85 ligger där.'))],
        r'\(x=10^{1{,}2}\approx15{,}85\)')


def u_2_1695(g):
    return enkel(
        [li(r'Skriv 1000 som \(10^3\)', mt(r'10^{2x}=10^3')),
         li(r'Samma bas: \(2x=3\)', mt(r'2x=3'), mt(r'x=1{,}5'))],
        r'\(x=1{,}5\)')


def u_2_1697(g):
    return enkel(
        [li(r'\(0{,}05\) ligger mellan \(10^{-2}\) och \(10^{-1}\)', mt(r'0{,}01\lt0{,}05\lt0{,}1')),
         li(r'Därför ligger \(\lg0{,}05\) mellan \(-2\) och \(-1\)',
            p(r'Bara \(-1{,}3\) ligger där. Med räknaren är \(\lg0{,}05\approx-1{,}301\).'))],
        r'\(\lg0{,}05\approx-1{,}3\)')


def u_2_1698(g):
    return enkel(
        [li(r'\(\lg(2x)=3\) betyder \(2x=10^3\)', mt(r'2x=1000')),
         li(r'Dela med 2', mt(r'x=500'))],
        r'\(x=500\)')


def u_2_1703(g):
    return enkel(
        [li(r'Logaritmlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg\frac{a}{b}=2{,}4-0{,}4'), mt(r'=2')),
         li(r'\(\lg\frac{a}{b}=2\) betyder \(\frac{a}{b}=10^2\)', mt(r'\frac{a}{b}=100'), mt(r'a=100b'))],
        r'\(a=100b\)')


def u_2_1704(g):
    return enkel(
        [li(r'\(\mathrm{pH}=-\lg[\mathrm H^+]\) ger \([\mathrm H^+]=10^{-\mathrm{pH}}\)',
            mt(r'[\mathrm H^+]_{\text{före}}=10^{-6{,}5}'), mt(r'[\mathrm H^+]_{\text{efter}}=10^{-5{,}0}')),
         li(r'Dela efter med före: \(\frac{10^a}{10^b}=10^{a-b}\)', mt(r'\frac{10^{-5{,}0}}{10^{-6{,}5}}=10^{1{,}5}'),
            mt(r'\approx31{,}6'))],
        'Koncentrationen har blivit cirka 32 gånger större.')


def u_2_1705(g):
    return enkel(
        [li(r'Logaritmlagen \(\lg a+\lg b=\lg(ab)\)', mt(r'\lg\big(x(x-15)\big)=2')),
         li(r'\(\lg(\ldots)=2\) betyder att talet är \(10^2\)', mt(r'x(x-15)=100'), mt(r'x^2-15x-100=0')),
         li(r'pq-formeln med \(p=-15\) och \(q=-100\)', mt(r'x=7{,}5\pm\sqrt{56{,}25+100}'), mt(r'=7{,}5\pm12{,}5'),
            mt(r'x=-5'), p('eller'), mt(r'x=20')),
         li(r'Pröva: \(\lg(-5)\) är inte definierat',
            p(r'\(x=-5\) går inte. \(x=20\) ger \(\lg20+\lg5=\lg100=2\).'))],
        r'\(x=20\)')


def u_2_1707(g):
    return enkel(
        [li(r'\(n\) maskiner ger \(n\) gånger så stor intensitet', mt(r'L_n=85+10\cdot\lg n')),
         li(r'Lös \(85+10\cdot\lg n=100\)', mt(r'10\cdot\lg n=15'), mt(r'\lg n=1{,}5'), mt(r'n=10^{1{,}5}\approx31{,}6')),
         li('31 maskiner räcker inte, 32 gör det', mt(r'85+10\lg31\approx99{,}9'), mt(r'85+10\lg32\approx100{,}05'))],
        '32 maskiner behövs.')


def u_2_1708(g):
    return enkel(
        [li(r'Inför \(t=10^x\), så att \(10^{2x}=t^2\)', mt(r't^2-11t+10=0')),
         li(r'pq-formeln med \(p=-11\) och \(q=10\)', mt(r't=5{,}5\pm\sqrt{30{,}25-10}'), mt(r'=5{,}5\pm4{,}5'),
            mt(r't=1'), p('eller'), mt(r't=10')),
         li(r'Tillbaka till \(x\): \(10^x=1\) eller \(10^x=10\)', mt(r'x=0'), p('eller'), mt(r'x=1'))],
        r'\(x=0\) eller \(x=1\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
