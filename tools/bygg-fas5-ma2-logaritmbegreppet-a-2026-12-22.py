r"""Kvalitetslyft fas 5, Ma2c: logaritmbegreppet, första delen 2.13–2.500 (16 uppgifter, 2026-12-22).

Nästan alla korta kort hade samma rubrik, ”Tiologaritmen: \(\lg a=b\) betyder \(10^b=a\)”, och en rad med ⇒ eller
⇔ och \quad. Nu säger rubriken vad som görs med just det talet, till exempel ”Flytta decimaltecknet fyra steg:
\(0{,}0001=10^{-4}\)” eller ”\(\lg x=-2\) betyder att \(x\) är 10 upphöjt till \(-2\)”. Varje räkning står på en
egen rad. Delkorten i 2.183 och 2.213 har fått eget facit och egen ledtråd. 2.214 och 2.498 har fått numrerade steg.
Ledtråden i 2.53 har inte längre \iff. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmbegreppet-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmbegreppet'


def u_2_13(g):
    return enkel(
        [li(r'Flytta decimaltecknet fyra steg: \(0{,}0001=10^{-4}\)',
            p(r'\(\lg0{,}0001\) är exponenten som 10 ska upphöjas till för att ge \(0{,}0001\).'),
            mt(r'\lg0{,}0001=\lg10^{-4}'), mt(r'=-4'))],
        r'\(-4\)')


def u_2_53(g):
    return enkel(
        [li(r'\(\lg x=-3\) betyder \(x=10^{-3}\)', mt(r'x=10^{-3}'), mt(r'=\frac{1}{1000}'), mt(r'=0{,}001'))],
        r'\(x=0{,}001\)',
        ledtrad=r'Använd definitionen: \(\lg x=y\) betyder att \(x=10^y\).')


def u_2_181(g):
    return enkel(
        [li(r'1000 har tre nollor: \(1000=10^3\)', p('Exponenten 3 är logaritmen.'), mt(r'\lg1000=\lg10^3'),
            mt(r'=3'))],
        '3')


def u_2_182(g):
    return enkel(
        [li(r'\(\lg x=-2\) betyder att \(x\) är 10 upphöjt till \(-2\)', mt(r'x=10^{-2}'), mt(r'=\frac{1}{100}'),
            mt(r'=0{,}01'))],
        r'\(x=0{,}01\)')


def u_2_183(g):
    a = [li(r'\(100=10^2\)', mt(r'\lg100=2'))]
    b = [li(r'\(0{,}001=10^{-3}\)', mt(r'\lg0{,}001=-3'))]
    c = [li(r'\(10^x\) och \(\lg x\) tar ut varandra',
            p(r'\(\lg7\) är exponenten som 10 ska upphöjas till för att ge 7. Då blir \(10^{\lg7}\) just 7.'),
            mt(r'10^{\lg7}=7'))]
    return delf(g, (a, '2', r'Skriv 100 som en tiopotens \(10^n\).'),
                (b, r'\(-3\)', r'Skriv \(0{,}001\) som en tiopotens med negativ exponent.'),
                (c, '7', r'Vad betyder \(\lg7\)? Vad händer när du upphöjer 10 till just det talet?'))


def u_2_184(g):
    return enkel(
        [li(r'En tiondel är \(10^{-1}\)', mt(r'0{,}1=\frac{1}{10}'), mt(r'=10^{-1}')),
         li(r'Exponenten \(-1\) är logaritmen', mt(r'\lg0{,}1=-1'))],
        r'\(-1\)')


def u_2_185(g):
    return enkel(
        [li(r'\(\lg a=b\) skrivs \(10^b=a\)', p(r'Här är \(a=1000\) och \(b=3\).'), mt(r'10^3=1000'))],
        r'\(10^3=1\,000\)')


def u_2_186(g):
    return enkel(
        [li(r'\(\lg x=3\): \(x\) är tiopotensen med exponenten 3', mt(r'x=10^3'), mt(r'=1000'))],
        r'\(x=1\,000\)')


def u_2_213(g):
    a = [li(r'\(1000=10^3\)', mt(r'\lg1000=3'))]
    b = [li(r'\(0{,}01=10^{-2}\)', mt(r'\lg0{,}01=-2'))]
    c = [li(r'Formelbladet: \(y=10^x\) och \(x=\lg y\) betyder samma sak',
            p(r'\(\lg12\) är exponenten som ger 12, så \(10^{\lg12}\) blir 12.'), mt(r'10^{\lg12}=12'))]
    return delf(g, (a, '3', r'Hur många nollor har 1000? Skriv talet som \(10^n\).'),
                (b, r'\(-2\)', r'Skriv \(0{,}01\) som en tiopotens med negativ exponent.'),
                (c, '12', r'Vad betyder \(\lg12\)? Vad blir 10 upphöjt till just det talet?'))


def u_2_214(g):
    return enkel(
        [li(r'\(\lg23\) är exponenten som 10 ska upphöjas till för att ge 23',
            p(r'När 10 upphöjs till just den exponenten blir resultatet 23.'), mt(r'10^{\lg23}=23'))],
        '23.')


def u_2_215(g):
    return enkel(
        [li(r'\(10^b=a\) skrivs \(\lg a=b\)', p(r'Här är \(a=0{,}001\) och \(b=-3\).'), mt(r'\lg0{,}001=-3'))],
        r'\(\lg0{,}001=-3\)')


def u_2_216(g):
    return enkel(
        [li(r'Tre decimaler: \(0{,}001=10^{-3}\)', mt(r'0{,}001=\frac{1}{1000}'), mt(r'=10^{-3}')),
         li(r'Exponenten \(-3\) är logaritmen', mt(r'\lg0{,}001=-3'))],
        r'\(-3\)')


def u_2_262(g):
    return enkel(
        [li(r'\(\lg x=2\): 10 upphöjt till 2 ger \(x\)', mt(r'x=10^2'), mt(r'x=100'))],
        r'\(x=100\)')


def u_2_498(g):
    return enkel(
        [li(r'Formelbladet: \(10^a=x\) och \(a=\lg x\) betyder samma sak', p(r'Här är \(a=2{,}7\).'),
            mt(r'x=10^{2{,}7}'))],
        r'\(x=10^{2{,}7}\)')


def u_2_499(g):
    return enkel(
        [li(r'Skriv högerledet som en tiopotens: \(0{,}001=10^{-3}\)', mt(r'10^x=10^{-3}')),
         li('Samma bas: exponenterna är lika', mt(r'x=-3'))],
        r'\(x=-3\)')


def u_2_500(g):
    return enkel(
        [li(r'\(\lg x=-0{,}3\) betyder \(x=10^{-0{,}3}\)', mt(r'x=10^{-0{,}3}')),
         li(r'Beräkna \(10^{-0{,}3}\) med räknaren', mt(r'x\approx0{,}501'))],
        r'\(x\approx0{,}50\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
