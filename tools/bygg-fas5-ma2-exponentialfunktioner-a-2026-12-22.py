r"""Kvalitetslyft fas 5, Ma2c: exponentialfunktioner, första delen 2.11–2.458 (12 uppgifter, 2026-12-22).

De äldsta korten hade facit utan rubriker, ibland med en lös ”\[t=3\]:” mitt i texten, ⇒ och ”ungefär”. Flera delkort
saknade ledtråd, och 2.66 a hade inget facit alls utöver svarsraden. Nu står startvärdet och förändringsfaktorn i
rubrikerna: \(f(0)=C\), en ökning med 18 % ger \(1{,}18\), och tre tidssteg mellan mätningarna ger \(a^3\).
Delkorten utan ledtråd har fått en egen. Uppgiftstexterna och svaren är oförändrade, och testet för
exponentialfunktioner (2026-12-09) kräver att ledtråden i 2.108 och 2.458 står kvar.

Kör: python3 tools/bygg-fas5-ma2-exponentialfunktioner-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialfunktioner'


def u_2_11(g):
    a = [li('Förändringsfaktorn är kvoten mellan två värden i rad', mt(r'\frac{240}{200}=1{,}2'),
            mt(r'\frac{288}{240}=1{,}2'), p('Kvoten är densamma, så följden är exponentiell.'))]
    b = [li(r'Multiplicera det senaste värdet med \(1{,}2\)', mt(r'288\cdot1{,}2=345{,}6'))]
    return delf(g, (a, '1,2', 'Dela ett värde med värdet före. Blir kvoten densamma för båda paren?'),
                (b, '345,6', 'Multiplicera det senaste värdet med förändringsfaktorn.'))


def u_2_25(g):
    return enkel(
        [li(r'\(f(0)=C\cdot a^0=C\), så startvärdet är \(C=6\)', mt(r'C=6')),
         li(r'Sätt in \(f(2)=24\)', mt(r'6\cdot a^2=24'), mt(r'a^2=4')),
         li(r'En förändringsfaktor är positiv: \(a=\sqrt{4}\)', mt(r'a=2'))],
        r'\(f(x)=6\cdot2^x\).')


def u_2_36(g):
    a = [li(r'En ökning med 18 % ger förändringsfaktorn \(1+0{,}18=1{,}18\)',
            p(r'Startvärdet 240 står framför potensen.'), mt(r'N(t)=240\cdot1{,}18^t'))]
    b = [li(r'Sätt in \(t=6\) i \(N(t)=240\cdot1{,}18^t\)', mt(r'N(6)=240\cdot1{,}18^6'), mt(r'\approx647{,}9'))]
    return delf(g, (a, r'\(N(t)=240\cdot1{,}18^t\)', r'Vilken förändringsfaktor ger en ökning med 18 %? Startvärdet '
                                                       'står framför potensen.'),
                (b, 'Cirka 648 bakterier', r'Sätt in \(t=6\) i modellen.'))


def u_2_51(g):
    return enkel(
        [li(r'Två år mellan mätningarna: faktorn \(a\) används två gånger', mt(r'12\,500\cdot a^2=15\,125')),
         li(r'Dela med 12 500', mt(r'a^2=1{,}21')),
         li(r'En förändringsfaktor är positiv: \(a=\sqrt{1{,}21}\)', mt(r'a=1{,}10'),
            p(r'Faktorn \(1{,}10\) betyder en ökning med 10 % per år.'))],
        'Den årliga förändringsfaktorn är 1,10.')


def u_2_66(g):
    a = [li(r'En ökning med 6 % ger förändringsfaktorn \(1{,}06\)', p('Startvärdet 5 000 kr står framför potensen.'),
            mt(r'V(t)=5000\cdot1{,}06^t'))]
    b = [li(r'Sätt in \(t=4\) i \(V(t)=5000\cdot1{,}06^t\)', mt(r'V(4)=5000\cdot1{,}06^4'), mt(r'\approx6312'))]
    return delf(g, (a, r'\(V(t)=5000\cdot1{,}06^t\)', r'Vilken förändringsfaktor ger en ökning med 6 %? Vad är '
                                                        r'värdet när \(t=0\)?'),
                (b, 'Cirka 6 312 kr', r'Sätt in \(t=4\) i modellen.'))


def u_2_76(g):
    a = [li(r'Sätt in \(t=3\) och \(N(3)=864\)', mt(r'864=C\cdot1{,}2^3'), mt(r'864=C\cdot1{,}728')),
         li(r'Dela med \(1{,}728\)', mt(r'C=\frac{864}{1{,}728}=500'))]
    b = [li(r'Sätt in \(C=500\) i \(N(t)=C\cdot1{,}2^t\)', mt(r'N(t)=500\cdot1{,}2^t'))]
    return delf(g, (a, r'\(C=500\)', r'Sätt in \(t=3\) i modellen och lös ut \(C\).'),
                (b, r'\(N(t)=500\cdot1{,}2^t\)', r'Sätt in värdet på \(C\) i modellen.'))


def u_2_91(g):
    a = [li(r'Villkoren: \(A=C\cdot a\) och \(B=C\cdot a^4\)', p(r'Bilda \(\frac{A^4}{B}\), så att \(a^4\) står i både '
                                                                    'täljare och nämnare.'),
            mt(r'\frac{A^4}{B}=\frac{(Ca)^4}{Ca^4}'), mt(r'=\frac{C^4a^4}{Ca^4}'), mt(r'=C^3')),
         li(r'Startvärdet är \(f(0)=C\cdot a^0=C\)', mt(r'f(0)^3=C^3=\frac{A^4}{B}'))]
    b = [li(r'Sätt in \(A=12\) och \(B=96\) i \(f(0)^3=\frac{A^4}{B}\)', mt(r'f(0)^3=\frac{12^4}{96}'),
            mt(r'=\frac{20\,736}{96}=216')),
         li(r'Udda exponent: \(f(0)=\sqrt[3]{216}\)', mt(r'f(0)=6'))]
    return delf(g, (a, r'Visat: \(f(0)^3=\frac{A^4}{B}\).'), (b, r'\(f(0)=6\).'))


def u_2_108(g):
    return enkel(
        [li(r'Tre timmar mellan mätningarna: faktorn \(a\) används tre gånger', mt(r'4000\cdot a^3=9000')),
         li(r'Dela med 4000', mt(r'a^3=2{,}25')),
         li(r'Udda exponent: \(a=\sqrt[3]{2{,}25}\)', mt(r'a\approx1{,}31'))],
        'Förändringsfaktorn är cirka 1,31 per timme.')


def u_2_116(g):
    return enkel(
        [li('Villkoren ger två ekvationer', mt(r'C\cdot a^2=72'), mt(r'C\cdot a^5=576')),
         li(r'Dela den andra med den första så att \(C\) försvinner', mt(r'a^3=\frac{576}{72}=8'), mt(r'a=2')),
         li(r'Sätt in \(a=2\) i \(C\cdot a^2=72\)', mt(r'4C=72'), mt(r'C=18'))],
        r'\(C=18\) och \(a=2\), så \(f(x)=18\cdot2^x\).')


def u_2_278(g):
    return enkel(
        [li(r'En ökning med 7 % ger förändringsfaktorn \(1+0{,}07=1{,}07\)',
            p('Startvärdet 300 står framför potensen.'))],
        r'\(P(t)=300\cdot1{,}07^t\)')


def u_2_457(g):
    return enkel(
        [li(r'Tre år mellan mätningarna: faktorn \(a\) används tre gånger', mt(r'182\,250\cdot a^3=132\,860')),
         li(r'Dela med 182 250', mt(r'a^3=\frac{132\,860}{182\,250}'), mt(r'a^3\approx0{,}7290')),
         li(r'Udda exponent: \(a=\sqrt[3]{0{,}7290}\)', mt(r'a\approx0{,}900'),
            p(r'Faktorn \(0{,}90\) betyder en minskning med 10 % per år.'))],
        'Den årliga förändringsfaktorn är cirka 0,90.')


def u_2_458(g):
    return enkel(
        [li(r'Dela \(f(5)\) med \(f(2)\) så att \(C\) försvinner', mt(r'a^3=\frac{144}{18}=8'), mt(r'a=2')),
         li(r'Sätt in \(a=2\) i \(f(2)=C\cdot a^2=18\)', mt(r'4C=18'), mt(r'C=\frac{9}{2}')),
         li(r'Ett steg bakåt: \(f(-1)=C\cdot a^{-1}\)', mt(r'f(-1)=\frac{9}{2}\cdot2^{-1}'),
            mt(r'=\frac{9}{2}\cdot\frac{1}{2}=\frac{9}{4}'))],
        r'\(f(-1)=\frac94\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
