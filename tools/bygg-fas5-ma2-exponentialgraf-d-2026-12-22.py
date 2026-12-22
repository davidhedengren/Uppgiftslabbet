r"""Kvalitetslyft fas 5, Ma2c: exponentialgraf, sista delen 2.1914–2.1932 (10 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-10 hade aligned-block, \quad och allmänna rubriker (”Läs av”, ”Formeln”, ”Jämför”, ”Kontroll”).
Nu står en räkning per rad, och rubrikerna säger vad som läses av eller prövas, till exempel ”Pröva \(x=16\) och
\(x=17\) mot 10 000”. Ledtråden i 2.1927 har fått \(y\) i matematikläge. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialgraf-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialgraf'


def u_2_1914(g):
    return enkel(
        [li(r'Fördubblingstiden är tiden från \(y\) till \(2y\)', p('I början finns 120 bakterier. Sök när antalet är 240.')),
         li(r'Grafen går genom \((50,\ 240)\)', p(r'Pröva nästa fördubbling: grafen går också genom \((100,\ 480)\), '
                                                  '50 minuter senare.'))],
        'Fördubblingstiden är 50 minuter.')


def u_2_1917(g):
    return enkel(
        [li(r'Grafen går genom \((-2,\ 2)\)', p(r'När \(x\) minskar med 1 halveras funktionsvärdet.')),
         li('Halvera tills värdet är 0,5', mt(r'f(-3)=1'), mt(r'f(-4)=0{,}5')),
         li(r'Pröva med formeln: \(2^{-4}=\frac{1}{16}\)', mt(r'8\cdot\frac{1}{16}=0{,}5'))],
        r'\(x=-4\)')


def u_2_1924(g):
    return enkel(
        [li(r'Från \(x=1\) till \(x=3\) multipliceras \(y\) med \(a\) två gånger', mt(r'48\cdot a^2=12'), mt(r'a^2=0{,}25')),
         li(r'\(a\gt0\), så \(a=\sqrt{0{,}25}\)', mt(r'a=0{,}5')),
         li(r'Ett steg bakåt från \(x=1\): \(C=\frac{f(1)}{a}\)', mt(r'C=\frac{48}{0{,}5}=96'), mt(r'f(x)=96\cdot0{,}5^x'))],
        r'\(f(x)=96\cdot0{,}5^x\)')


def u_2_1925(g):
    return enkel(
        [li(r'Leo: \(L(x)=1000\cdot1{,}1^x\). Nora: \(N(x)=2500\cdot1{,}03^x\)',
            p('Grafen visar att de skär varandra mellan 13 och 14 år.')),
         li(r'Pröva \(x=13\): Nora har mer', mt(r'L(13)\approx3452'), mt(r'N(13)\approx3671')),
         li(r'Pröva \(x=14\): Leo har mer', mt(r'L(14)\approx3797'), mt(r'N(14)\approx3781'))],
        'Efter 14 år har Leo för första gången mer pengar än Nora.')


def u_2_1926(g):
    return enkel(
        [li(r'Två steg från \(x=2\) till \(x=4\)', mt(r'36\cdot a^2=16'), mt(r'a^2=\frac{16}{36}=\frac{4}{9}')),
         li(r'\(a\gt0\), så \(a=\sqrt{\frac{4}{9}}\)', mt(r'a=\frac{2}{3}')),
         li(r'Ett steg bakåt från \(x=2\): dela med \(a\)', mt(r'f(1)=\frac{36}{2/3}'), mt(r'=36\cdot\frac{3}{2}=54'))],
        r'\(f(1)=54\)')


def u_2_1927(g):
    return enkel(
        [li(r'Punkten \((0,\ 4)\) ger \(C=4\)', mt(r'4\cdot a^2=64'), mt(r'a^2=16')),
         li(r'\(a\gt0\), så \(a=4\)', mt(r'f(1)=4\cdot4=16')),
         li(r'Lisas medelvärde \(34\) gäller en rät linje',
            p(r'En exponentialfunktion multipliceras med samma tal i varje steg: \(4\to16\to64\). En rät linje ökar '
              'med samma tal i varje steg.'))],
        r'\(f(1)=16\)',
        ledtrad=r'En exponentialfunktion ökar inte med samma tal i varje steg. Vilket tal multipliceras \(y\)-värdet '
                'med i varje steg?')


def u_2_1928(g):
    return enkel(
        [li(r'En minskning med 4 % ger faktorn \(1-0{,}04=0{,}96\)', mt(r'A(x)=20\,000\cdot0{,}96^x'),
            p('Grafen når 10 tusen nära 17 år.')),
         li(r'Pröva \(x=16\) och \(x=17\) mot 10 000', mt(r'A(16)=20\,000\cdot0{,}96^{16}\approx10\,408'),
            mt(r'A(17)=20\,000\cdot0{,}96^{17}\approx9\,992'),
            p('Efter 16 år finns fler än 10 000 kvar, efter 17 år färre.'))],
        'Efter 17 år har antalet för första gången blivit mindre än hälften.')


def u_2_1929(g):
    return enkel(
        [li(r'Två steg från \(x=1\) till \(x=3\)', mt(r'12\cdot a^2=27'), mt(r'a^2=\frac{27}{12}=\frac{9}{4}')),
         li(r'\(a\gt0\), så \(a=\frac{3}{2}\)', p(r'Från \(x=1\) till \(x=-1\) är det två steg bakåt.')),
         li(r'Dela med \(a\) två gånger: \(f(-1)=\frac{12}{a^2}\)', mt(r'f(-1)=\frac{12}{9/4}'),
            mt(r'=12\cdot\frac{4}{9}=\frac{16}{3}'))],
        r'\(f(-1)=\dfrac{16}{3}\approx5{,}33\)')


def u_2_1930(g):
    return enkel(
        [li(r'Sätt \(f(x)=g(x)\) och skriv \(0{,}5^x=\frac{1}{2^x}\)', mt(r'3\cdot2^x=\frac{192}{2^x}')),
         li(r'Multiplicera med \(2^x\) och dela med 3', mt(r'2^x\cdot2^x=64'), mt(r'4^x=64')),
         li(r'\(64=4^3\), så exponenterna är lika', mt(r'x=3')),
         li(r'Sätt in \(x=3\) i båda funktionerna', mt(r'f(3)=3\cdot2^3=24'), mt(r'g(3)=192\cdot0{,}5^3=24'))],
        r'Skärningspunkten är \((3,\ 24)\).')


def u_2_1932(g):
    return enkel(
        [li(r'Från \(x=-1\) till \(x=2\) är det tre steg', mt(r'50\cdot a^3=3{,}2'), mt(r'a^3=0{,}064')),
         li(r'\(0{,}4^3=0{,}064\)', mt(r'a=0{,}4')),
         li(r'\(C=f(0)\) ligger ett steg efter \(x=-1\)', mt(r'C=50\cdot0{,}4=20')),
         li(r'Pröva punkten \((2;\ 3{,}2)\)', mt(r'f(2)=20\cdot0{,}4^2'), mt(r'=20\cdot0{,}16=3{,}2'))],
        r'\(C=20\) och \(a=0{,}4\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
