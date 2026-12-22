r"""Kvalitetslyft fas 5, Ma2c: exponentialfunktioner, andra delen 2.459–2.1116 (18 uppgifter, 2026-12-22).

Facit hade ⇒, \iff och \quad, allmänna rubriker (”Sätt in x-värdet i funktionsuttrycket”, ”Översätt
förändringsfaktorn till procent”), ”Ungefär” och ”Dessutom”, och 2.549 och 2.605 saknade rubriker. Delkorten i 2.549
hade varken facit eller ledtråd. Nu står förändringsfaktorn och startvärdet med tal i rubrikerna, och A-uppgiften
2.618 löser \(a^2-a-6=0\) med pq-formeln i stället för faktorisering. Ledtrådarna står kvar, eftersom testet för
exponentialfunktioner (2026-12-09) kräver dem. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialfunktioner-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialfunktioner'


def u_2_459(g):
    a = [li(r'En ökning med 4 % ger förändringsfaktorn \(1+0{,}04=1{,}04\)',
            p(r'Startvärdet 8 000 kr multipliceras med 1,04 en gång per år, och \(t\) gånger på \(t\) år.'),
            mt(r'V(t)=8000\cdot1{,}04^t'))]
    b = [li(r'Sätt in \(t=5\) i \(V(t)=8000\cdot1{,}04^t\)', mt(r'V(5)=8000\cdot1{,}04^5'), mt(r'\approx9733{,}22'),
            p('I hela kronor är det 9 733 kr.'))]
    return delf(g, (a, r'\(V(t)=8000\cdot1{,}04^t\) kr.'), (b, 'Cirka 9 733 kr.'))


def u_2_460(g):
    a = [li(r'Två tidsenheter: faktorn \(a\) används två gånger', mt(r'1200\cdot a^2=972'),
            mt(r'a^2=\frac{972}{1200}=0{,}81')),
         li(r'En förändringsfaktor är positiv: \(a=\sqrt{0{,}81}\)', mt(r'a=0{,}9'))]
    b = [li(r'Startvärdet 1200 och faktorn \(0{,}9\) i \(N(t)=C\cdot a^t\)', mt(r'N(t)=1200\cdot0{,}9^t')),
         li(r'Pröva \(t=2\)', mt(r'N(2)=1200\cdot0{,}9^2'), mt(r'=1200\cdot0{,}81=972'))]
    return delf(g, (a, r'Förändringsfaktorn är \(0{,}9\).'), (b, r'\(N(t)=1200\cdot0{,}9^t\).'))


def u_2_461(g):
    a = [li(r'Sätt \(t=0\): \(1{,}04^0=1\)', mt(r'P(0)=850\cdot1{,}04^0'), mt(r'=850\cdot1=850'))]
    b = [li(r'Förändringsfaktorn \(1{,}04\) är 0,04 större än 1', mt(r'1{,}04-1=0{,}04'),
            p(r'\(0{,}04=4\) %, så värdet ökar med 4 % per tidsenhet.'))]
    return delf(g, (a, r'Startvärdet är \(850\).'), (b, r'Ökningen är \(4\,\%\) per tidsenhet.'))


def u_2_528(g):
    return enkel(
        [li(r'Dela \(f(5)\) med \(f(2)\) så att \(C\) försvinner', mt(r'a^3=\frac{486}{18}=27'), mt(r'a=3')),
         li(r'Sätt in \(a=3\) i \(f(2)=C\cdot a^2=18\)', mt(r'9C=18'), mt(r'C=2')),
         li(r'\(f(0)=C\cdot a^0=C\)', p(r'Startvärdet är \(C=2\).'))],
        r'\(f(0)=2\).')


def u_2_549(g):
    a = [li(r'Dela varje \(y\)-värde med värdet före', mt(r'\frac{10}{5}=\frac{20}{10}=\frac{40}{20}=2'))]
    b = [li(r'Startvärdet är \(y=5\), som står vid \(x=0\)', p(r'Förändringsfaktorn är 2, så \(y=C\cdot a^x\) blir'),
            mt(r'y=5\cdot2^x'))]
    return delf(g, (a, '2', r'Dela ett \(y\)-värde med värdet före. Blir kvoten densamma för alla par?'),
                (b, r'\(y=5\cdot2^x\)', r'Startvärdet är \(y\) när \(x=0\). Förändringsfaktorn står som bas.'))


def u_2_555(g):
    return enkel(
        [li(r'Dela varje \(y\)-värde med värdet före', mt(r'\frac{10}{5}=\frac{20}{10}=\frac{40}{20}=2'),
            p('Kvoten är densamma, så den är förändringsfaktorn.'))],
        '2')


def u_2_556(g):
    return enkel([li(r'Sätt in \(x=3\) i \(f(x)=4\cdot2^x\)', mt(r'f(3)=4\cdot2^3'), mt(r'=4\cdot8=32'))], '32')


def u_2_557(g):
    return enkel(
        [li(r'Differenserna: \(12-6=6\), \(24-12=12\), \(48-24=24\)', p('Differenserna är inte lika, så sambandet är '
                                                                         'inte linjärt.')),
         li(r'Kvoterna: \(\frac{12}{6}=\frac{24}{12}=\frac{48}{24}=2\)',
            p(r'Varje \(y\)-värde är dubbelt så stort som det före, så sambandet är exponentiellt.'))],
        'Exponentiellt.')


def u_2_599(g):
    return enkel([li(r'Sätt in \(t=2\) i \(V(t)=200\cdot1{,}1^t\)', mt(r'V(2)=200\cdot1{,}1^2'),
                     mt(r'=200\cdot1{,}21=242'))], '242')


def u_2_605(g):
    return enkel(
        [li(r'Startvärdet är talet framför potensen: \(N(0)=240\)', mt(r'N(0)=240\cdot0{,}92^0=240')),
         li(r'Förändringsfaktorn \(0{,}92\) är 0,08 mindre än 1', mt(r'1-0{,}92=0{,}08'),
            p('92 % återstår varje tidsenhet, så värdet minskar med 8 %.'))],
        '240 och 8 %')


def u_2_618(g):
    return enkel(
        [li(r'Skriv om med potenslagarna: \(a^{x+1}=a^x\cdot a\)', mt(r'f(x+1)=C\cdot a^x\cdot a'),
            mt(r'f(x+2)=C\cdot a^x\cdot a^2'), p('Villkoret blir'),
            mt(r'C\cdot a^x\cdot a^2=C\cdot a^x\cdot a+6\cdot C\cdot a^x')),
         li(r'Dela båda leden med \(C\cdot a^x\), som är positivt för alla \(x\)',
            p(r'Kvar blir en ekvation utan \(x\). Därför kan villkoret gälla för alla \(x\) på en gång.'),
            mt(r'a^2=a+6'), mt(r'a^2-a-6=0')),
         li(r'pq-formeln med \(p=-1\) och \(q=-6\)', mt(r'a=\frac{1}{2}\pm\sqrt{\frac{1}{4}+6}'),
            mt(r'=\frac{1}{2}\pm\frac{5}{2}'), mt(r'a=3'), p('eller'), mt(r'a=-2')),
         li(r'Basen måste vara positiv, så \(a=3\)', p(r'Villkoret bestämmer bara \(a\). \(C\) bestäms av '
                                                       r'\(f(1)+f(2)=24\).'),
            mt(r'3C+9C=24'), mt(r'12C=24'), mt(r'C=2')),
         li(r'Pröva \(f(x)=2\cdot3^x\) i villkoret', mt(r'f(x+2)=18\cdot3^x'),
            mt(r'f(x+1)+6f(x)=6\cdot3^x+12\cdot3^x'), mt(r'=18\cdot3^x'), mt(r'f(1)+f(2)=6+18=24'))],
        r'\(a=3\) och \(C=2\), så \(f(x)=2\cdot3^x\).')


def u_2_1109(g):
    return enkel(
        [li(r'Minskning med 20 % ger \(0{,}80\) och ökning med 20 % ger \(1{,}20\)', mt(r'0{,}80\cdot1{,}20=0{,}96')),
         li(r'Faktorn \(0{,}96\) är 0,04 mindre än 1', p('Värdet har minskat med 4 % totalt.'))],
        '4 %')


def u_2_1111(g):
    return enkel(
        [li(r'Startvärdet är \(y\) när \(x=0\), och kvoten ger faktorn', mt(r'C=3'), mt(r'a=\frac{12}{3}=4')),
         li(r'Sätt in \(x=5\) i \(y=3\cdot4^x\)', mt(r'y=3\cdot4^5'), mt(r'=3\cdot1024=3072'))],
        '3 072')


def u_2_1112(g):
    return enkel(
        [li(r'\(f(0)\) är startvärdet och \(\frac{f(1)}{f(0)}\) förändringsfaktorn', mt(r'C=50'),
            mt(r'a=\frac{40}{50}=0{,}8')),
         li(r'Sätt in \(x=3\) i \(f(x)=50\cdot0{,}8^x\)', mt(r'f(3)=50\cdot0{,}8^3'), mt(r'=50\cdot0{,}512=25{,}6'))],
        '25,6')


def u_2_1113(g):
    return enkel(
        [li(r'Fyra år med samma förändringsfaktor \(a\)', mt(r'2400\cdot a^4=3000'), mt(r'a^4=1{,}25')),
         li(r'Jämn exponent och \(a\gt0\): \(a=\sqrt[4]{1{,}25}\)', mt(r'a=1{,}25^{1/4}'), mt(r'a\approx1{,}057')),
         li(r'Faktorn \(1{,}057\) är 0,057 större än 1', p('Befolkningen ökar med cirka 5,7 % per år.'))],
        'Cirka 5,7 % per år')


def u_2_1114(g):
    return enkel(
        [li(r'Varje år återstår 85 %: värdet är \(0{,}85^n\) av nypriset efter \(n\) år',
            mt(r'0{,}85^4\approx0{,}522'), p(r'Efter 4 år är värdet fortfarande mer än hälften, eftersom '
                                             r'\(0{,}522\gt0{,}5\).')),
         li(r'Efter 5 år: \(0{,}85^5\approx0{,}444\)', p(r'\(0{,}444\lt0{,}5\), så värdet är för första gången mindre '
                                                          'än hälften.'))],
        'Efter 5 år')


def u_2_1115(g):
    return enkel(
        [li(r'Dela \(f(3)\) med \(f(1)\) så att \(C\) försvinner', mt(r'\frac{C\cdot a^3}{C\cdot a}=\frac{40}{10}'),
            mt(r'a^2=4')),
         li(r'\(a\gt0\), så \(a=\sqrt{4}\)', mt(r'a=2')),
         li(r'Sätt in \(a=2\) i \(f(1)=C\cdot a=10\)', mt(r'2C=10'), mt(r'C=5'))],
        r'\(C=5\), \(a=2\)')


def u_2_1116(g):
    return enkel(
        [li(r'Halvera tills 10 g återstår: \(80\to40\to20\to10\)', p('Mängden har halverats tre gånger på 9 dygn.')),
         li(r'Halveringstiden: \(T=\frac{\text{tiden}}{\text{antalet halveringar}}\)', mt(r'T=\frac{9}{3}=3'))],
        '3 dygn')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
