r"""Kvalitetslyft fas 5, Ma2c: logaritmbegreppet, andra delen 2.534–2.764 (11 uppgifter, 2026-12-22).

De fyra korta korten 2.534–2.603 hade samma mallrubrik som första delen och en rad med ⇒/⇔ och \quad. Nu säger
rubriken vad som görs med just det talet. De längre uppgifterna (2.714–2.764) hade löptext utan rubriker,
”alltså” och ”Ungefär” i svaret. 2.739 löste andragradsekvationen i \(u\) genom faktorisering. Nu används pq-formeln.

Nu har varje uppgift numrerade steg, och rubrikerna säger vad steget visar, till exempel ”Intensiteterna adderas:
\(I=1100I_0\)” eller ”\(\lg2^{50}=50\lg2\)”. Delkorten i 2.714 har fått eget facit med rubriker.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmbegreppet-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmbegreppet'


def u_2_534(g):
    return enkel(
        [li(r'100 är 10 upphöjt till 2: \(100=10^2\)', mt(r'\lg100=\lg10^2'), mt(r'=2'))],
        '2')


def u_2_535(g):
    return enkel(
        [li(r'Exponenten 4 blir logaritmen av \(10\,000\)', p(r'\(10^b=a\) skrivs \(\lg a=b\) med \(a=10\,000\) och '
                                                              r'\(b=4\).'), mt(r'\lg10\,000=4'))],
        r'\(\lg10\,000=4\)')


def u_2_559(g):
    return enkel(
        [li(r'I \(10^3=1000\) är exponenten 3', p(r'Logaritmen av 1000 är den exponenten.'), mt(r'\lg1000=3'))],
        r'\(\lg1\,000=3\)')


def u_2_603(g):
    return enkel(
        [li(r'\(\lg x=4\): 10 upphöjt till 4 ger \(x\)', mt(r'x=10^4'), mt(r'x=10\,000'))],
        r'\(x=10\,000\)')


def u_2_714(g):
    a = [li(r'Lampa A: \(20=10\lg\frac{I_A}{I_0}\)', mt(r'\lg\frac{I_A}{I_0}=2'), mt(r'I_A=100I_0')),
         li(r'Lampa B: \(30=10\lg\frac{I_B}{I_0}\)', mt(r'\lg\frac{I_B}{I_0}=3'), mt(r'I_B=1000I_0')),
         li(r'Intensiteterna adderas: \(I=1100I_0\)', mt(r'S=10\lg1100'), mt(r'S\approx30{,}41'),
            p(r'Mätarvärdena kan inte adderas, eftersom \(\lg(a+b)\) inte är lika med \(\lg a+\lg b\).'))]
    b = [li(r'Jämför intensiteterna \(I_B=1000I_0\) och \(I_A=100I_0\)', mt(r'\frac{I_B}{I_A}=\frac{1000I_0}{100I_0}'),
            mt(r'=10'))]
    return delf(g, (a, 'Cirka 30,41. Det är intensiteterna som adderas, inte mätarvärdena.',
                    r'Räkna först ut hur många gånger större än \(I_0\) intensiteten är för varje lampa. Lägg sedan '
                    'ihop intensiteterna.'),
                (b, '10 lampor.', r'Hur många gånger större än \(I_0\) är intensiteten för varje lampa? Jämför '
                                  'intensiteterna, inte mätarvärdena.'))


def u_2_738(g):
    a = [li(r'\(10^3\lt2026\lt10^4\)', mt(r'1000\lt2026\lt10\,000'), mt(r'3\lt\lg2026\lt4'))]
    b = [li(r'\(\lg2^{50}=50\lg2\)', mt(r'50\cdot0{,}30103\approx15{,}05'), p(r'\(2^{50}\approx10^{15{,}05}\).')),
         li(r'\(10^{15}\lt2^{50}\lt10^{16}\) ger 16 siffror',
            p(r'\(10^{15}\) är en etta och 15 nollor, det minsta talet med 16 siffror.'))]
    return delf(g, (a, r'3 (\(\lg2026\) ligger mellan 3 och 4).'), (b, '16 siffror.'))


def u_2_739(g):
    return enkel(
        [li(r'Sätt \(u=10^x\gt0\), så att \(10^{2x}=u^2\)', mt(r'u^2-7u+10=0')),
         li(r'pq-formeln med \(p=-7\) och \(q=10\)', mt(r'u=3{,}5\pm\sqrt{3{,}5^2-10}'), mt(r'=3{,}5\pm\sqrt{2{,}25}'),
            mt(r'=3{,}5\pm1{,}5'), mt(r'u=2'), p('eller'), mt(r'u=5')),
         li(r'Båda är positiva: lös \(10^x=2\) och \(10^x=5\)', mt(r'x=\lg2'), p('eller'), mt(r'x=\lg5'))],
        r'\(x=\lg2\approx0{,}301\) eller \(x=\lg5\approx0{,}699\)')


def u_2_752(g):
    return enkel(
        [li(r'\(\lg x=2{,}5\) betyder \(x=10^{2{,}5}\)', mt(r'x=10^2\cdot10^{0{,}5}'), mt(r'=100\sqrt{10}'),
            mt(r'\approx316{,}2')),
         li(r'Rimligt: \(\lg100=2\) och \(\lg1000=3\)', p(r'Svaret ska ligga mellan 100 och 1000, och det gör det.'))],
        r'\(x=10^{2{,}5}\approx316{,}2\)')


def u_2_753(g):
    return enkel(
        [li('Dela båda leden med 5', mt(r'10^{2x-1}=400')),
         li(r'\(10^u=400\) betyder \(u=\lg400\)', mt(r'2x-1=\lg400'), mt(r'2x-1\approx2{,}602')),
         li(r'Lös ut \(x\)', mt(r'2x\approx3{,}602'), mt(r'x\approx1{,}80'))],
        r'\(x=\dfrac{1+\lg400}{2}\approx1{,}80\)')


def u_2_754(g):
    a = [li(r'En maskin: \(82=10\lg\frac{I}{I_0}\). Två maskiner ger \(2I\)', mt(r'L=10\lg\frac{2I}{I_0}')),
         li(r'Logaritmlagen \(\lg(2a)=\lg2+\lg a\)', mt(r'L=10\lg2+10\lg\frac{I}{I_0}'),
            mt(r'\approx3{,}0+82=85{,}0\text{ dB}'), p('Ljudnivån blir inte 164 dB, den ökar bara med cirka 3 dB.'))]
    b = [li(r'\(n\) maskiner: \(L=82+10\lg n\)', mt(r'82+10\lg n=92'), mt(r'\lg n=1'), mt(r'n=10'))]
    return delf(g, (a, 'Cirka 85,0 dB.'), (b, '10 maskiner.'))


def u_2_764(g):
    return enkel(
        [li(r'C: \(\lg100=2\) och \(400\gt100\)', p(r'Då är \(\lg400\gt2\) (cirka 2,6). Påstående C är falskt.')),
         li(r'De andra stämmer: \(10^4=10\,000\), \(10^6=1\,000\,000\)',
            p(r'\(10^{-1}=0{,}1\) och \(10^1=10\). \(10^x\) är alltid positivt, så \(\lg(-1)\) är inte definierat.'))],
        'C')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
