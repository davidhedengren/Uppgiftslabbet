r"""Kvalitetslyft fas 5, Ma2c: samband_roter_koefficienter, första delen 2.22–2.756 (18 uppgifter, 2026-12-22).

Tolv facit var löpande stycken utan rubriker, flera med ⇒ och fet text i brödtexten. 2.154 slutade mitt i en mening,
och delfacit b i 2.756 kontrollerade svaret i a. Nu har varje steg en rubrik som säger vilket samband som används:
faktorerna \((x-r)(x-s)\), rötternas summa \(-p\) eller produkten \(q\). Uppgifter med samma rötter löses på olika
sätt: 2.114 med symmetri kring medelvärdet, 2.492 med summa och skillnad, 2.135 och 2.610 med faktorer
respektive summa och produkt. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-samband-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'samband_roter_koefficienter'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_22(g):
    return en(
        [li(r'Rötterna \(r\) och \(s\) ger faktorerna \((x-r)(x-s)\)', mt(r'(x-r)(x-s)'), mt(r'=x^2-(r+s)x+rs'),
            p(r'Jämför med \(x^2+px+q\): \(p=-(r+s)\) och \(q=rs\).')),
         li(r'Villkoret \(p+q=11\) uttryckt i rötterna', mt(r'rs-r-s=11')),
         li('Lägg till 1 i båda leden och faktorisera', mt(r'rs-r-s+1=12'), mt(r'(r-1)(s-1)=12')),
         li(r'Faktorparen till 12: \((1,\ 12)\), \((2,\ 6)\) och \((3,\ 4)\)',
            p(r'Rötterna är positiva heltal, så \(r-1\) och \(s-1\) är heltal som inte är negativa. Lägg till 1 i varje tal:'),
            mt(r'(2,\ 13),\ (3,\ 7),\ (4,\ 5)')),
         li(r'Multiplicera ut \((x-r)(x-s)\) för varje par', mt(r'(x-2)(x-13)=x^2-15x+26'),
            mt(r'(x-3)(x-7)=x^2-10x+21'), mt(r'(x-4)(x-5)=x^2-9x+20'),
            p(r'I alla tre är \(p+q=11\): \(-15+26\), \(-10+21\) och \(-9+20\).'))],
        r'\(x^2-15x+26=0\), \(x^2-10x+21=0\) eller \(x^2-9x+20=0\).')


def u_2_33(g):
    return en(
        [li(r'Rötternas summa: \(r+3r=16\)', mt(r'4r=16'), mt(r'r=4'), p('Rötterna är 4 och 12.')),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=16'), mt(r'p=-16')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=4\cdot12=48'), p(r'Kontroll: \((x-4)(x-12)=x^2-16x+48\).'))],
        r'\(p=-16\) och \(q=48\).')


def u_2_63(g):
    return en(
        [li(r'Kalla rötterna \(r\) och \(2r\)', p('Den ena roten är dubbelt så stor som den andra.')),
         li(r'Rötternas produkt är konstanttermen 18', mt(r'r\cdot2r=18'), mt(r'r^2=9'),
            p(r'Rötterna är positiva, så \(r=3\). Rötterna är 3 och 6.')),
         li(r'Rötternas summa är \(a\), eftersom \(p=-a\)', mt(r'a=3+6=9'), p(r'Kontroll: \((x-3)(x-6)=x^2-9x+18\).'))],
        r'\(a=9\).')


def u_2_75(g):
    return en(
        [li(r'Rötterna \(r\) och \(r+3\) ger faktorerna \((x-r)(x-r-3)\)',
            mt(r'(x-r)(x-r-3)'), mt(r'=x^2-(2r+3)x+r(r+3)')),
         li(r'Jämför koefficienten framför \(x\) med \(-11\)', mt(r'2r+3=11'), mt(r'2r=8'), mt(r'r=4')),
         li(r'Konstanttermen: \(k=r(r+3)\)', p('Rötterna är 4 och 7.'), mt(r'k=4\cdot7=28'))],
        r'\(k=28\).')


def u_2_104(g):
    return en(
        [li(r'Rötternas produkt är konstanttermen: \(rs=24\)', p('Rötterna är positiva heltal, så de är ett faktorpar till 24.')),
         li('Positiva faktorpar till 24', mt(r'(1,\ 24),\ (2,\ 12),\ (3,\ 8),\ (4,\ 6)'),
            p(r'Bara paret \((3,\ 8)\) har skillnaden 5.')),
         li(r'Rötternas summa är \(k\), eftersom \(p=-k\)', mt(r'k=3+8=11'), mt(r'(x-3)(x-8)=x^2-11x+24'))],
        r'\(k=11\).')


def u_2_114(g):
    return en(
        [li(r'Rötterna ligger symmetriskt kring \(\frac{10}{2}=5\)',
            p('Summan är 10, så medelvärdet av rötterna är 5. Skillnaden 2 betyder att de ligger 1 steg åt var sitt håll.'),
            mt(r'5-1=4'), mt(r'5+1=6')),
         li(r'Rötternas produkt är \(k\)', mt(r'k=4\cdot6=24')),
         li(r'Kontroll med pq-formeln för \(x^2-10x+24=0\)', mt(r'x=5\pm\sqrt{25-24}'), mt(r'x=5\pm1'))],
        r'\(k=24\).')


def u_2_135(g):
    return en(
        [li(r'Varje rot \(r\) ger en faktor \(x-r\)', mt(r'(x-1)(x-5)=0')),
         li(r'Multiplicera ut \((x-1)(x-5)\)', mt(r'x^2-5x-x+5=0'), mt(r'x^2-6x+5=0')),
         li(r'Kontroll: summan \(1+5=-p\) och produkten \(1\cdot5=q\)', mt(r'p=-6'), mt(r'q=5'))],
        r'\(x^2-6x+5=0\)')


def u_2_154(g):
    return en(
        [li(r'Skriv funktionen med nollställena: \(f(x)=a(x-r)(x-s)\)',
            p(r'Här är \(a\ne0\). Sätt \(m=\frac{r+s}{2}\) och \(d=\frac{s-r}{2}\). Då är \(r=m-d\) och \(s=m+d\).')),
         li(r'Beräkna \(f(m+h)\) för ett tal \(h\)', mt(r'm+h-r=h+d'), mt(r'm+h-s=h-d'), mt(r'f(m+h)=a(h+d)(h-d)'), mt(r'=a(h^2-d^2)')),
         li(r'Byt \(h\) mot \(-h\)', mt(r'f(m-h)=a\left((-h)^2-d^2\right)'), mt(r'=a(h^2-d^2)'),
            p(r'Därför är \(f(m+h)=f(m-h)\) för alla \(h\).')),
         li(r'Samma värde lika långt på var sida om \(x=m\)',
            p(r'Grafen är symmetrisk kring linjen \(x=m\), som ligger mitt emellan nollställena \(r\) och \(s\).'))],
        r'Symmetrilinjen är \(x=\frac{r+s}{2}\).')


def u_2_163(g):
    return en(
        [li(r'Sätt in den kända roten \(x=3\)', mt(r'3^2+3p-18=0'), mt(r'3p-9=0'), mt(r'p=3')),
         li(r'Rötternas produkt är \(q=-18\)', mt(r'3\cdot x_2=-18'), mt(r'x_2=-6')),
         li(PQR, p(r'Kontroll av hela ekvationen \(x^2+3x-18=0\). Här är \(p=3\) och \(q=-18\).'),
            mt(r'x=-1{,}5\pm\sqrt{2{,}25+18}'), mt(r'x=-1{,}5\pm4{,}5'), p(r'Rötterna är 3 och \(-6\).'))],
        r'\(p=3\) och den andra roten är \(x=-6\).')


def u_2_272(g):
    return en(
        [li(r'Kalla rötterna \(r\) och \(r+1\)', p('Skillnaden mellan rötterna är 1.')),
         li(r'Rötternas summa är 9', mt(r'r+(r+1)=9'), mt(r'2r=8'), mt(r'r=4'), p('Rötterna är 4 och 5.')),
         li(r'Rötternas produkt är \(k\)', mt(r'k=4\cdot5=20'), mt(r'(x-4)(x-5)=x^2-9x+20'))],
        r'\(k=20\).')


def u_2_489(g):
    return en(
        [li(r'Rötterna ger faktorerna \((x-3)\) och \((x+5)\)', mt(r'(x-3)(x+5)=0')),
         li(r'Multiplicera ut \((x-3)(x+5)\)', mt(r'x^2+5x-3x-15=0'), mt(r'x^2+2x-15=0')),
         li(r'Jämför med \(x^2+px+q=0\)', mt(r'p=2'), mt(r'q=-15'))],
        r'\(p=2\) och \(q=-15\).')


def u_2_490(g):
    return en(
        [li(r'Rötternas produkt är \(q=12\)', mt(r'4\cdot x_2=12'), mt(r'x_2=3')),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=4+3=7'), mt(r'p=-7')),
         li(r'Kontroll: \(x^2-7x+12=(x-3)(x-4)\)', p('Rötterna är 3 och 4.'))],
        r'\(p=-7\).')


def u_2_491(g):
    return en(
        [li(r'Rötternas summa är \(-p\) och produkten \(q\)', mt(r'-p=8'), mt(r'q=12')),
         li(r'Sätt in \(p=-8\) och \(q=12\)', mt(r'x^2-8x+12=0')),
         li(r'Kontroll: \(x^2-8x+12=(x-2)(x-6)\)', p('Rötterna 2 och 6 har summan 8 och produkten 12.'))],
        r'\(x^2-8x+12=0\)')


def u_2_492(g):
    return en(
        [li(r'Rötterna \(r\) och \(s\): \(r+s=10\) och \(s-r=2\)', p('Addera de två ekvationerna:'), mt(r'2s=12'),
            mt(r's=6'), mt(r'r=10-6=4')),
         li(r'Rötternas summa är \(-p\)', mt(r'p=-10')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=4\cdot6=24'))],
        r'\(p=-10\) och \(q=24\).')


def u_2_610(g):
    return en(
        [li(r'Rötternas summa \(2+5=7\) är \(-p\)', mt(r'p=-7')),
         li(r'Rötternas produkt \(2\cdot5=10\) är \(q\)', mt(r'q=10')),
         li(r'Kontroll: multiplicera ut \((x-2)(x-5)\)', mt(r'(x-2)(x-5)'), mt(r'=x^2-5x-2x+10'), mt(r'=x^2-7x+10'))],
        r'\(x^2-7x+10=0\)')


def u_2_719(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p\)', p(r'Här är \(p=-9\).'), mt(r'x_1+x_2=-(-9)=9')),
         li(r'Kontroll: \(x^2-9x+14=(x-2)(x-7)\)', mt(r'2+7=9'))],
        '9')


def u_2_720(g):
    return en(
        [li(r'Rötternas produkt: \(x_1\cdot x_2=q\)', mt(r'3\cdot x_2=12')),
         li(r'Lös ut \(x_2\)', mt(r'x_2=\frac{12}{3}=4')),
         li(r'Kontroll: summan \(3+4=7\) ger \(p=-7\)', mt(r'3^2-7\cdot3+12=0'), mt(r'4^2-7\cdot4+12=0'))],
        r'\(x=4\)')


def u_2_756(g):
    sp = li(r'Rötternas summa \(-p\) och produkt \(q\)', mt(r'x_1+x_2=5'), mt(r'x_1x_2=3'))
    return delf(
        g,
        ([sp,
          li(r'Kvadreringsregeln: \((x_1+x_2)^2=x_1^2+2x_1x_2+x_2^2\)', mt(r'x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2')),
          li('Sätt in summan och produkten', mt(r'x_1^2+x_2^2=5^2-2\cdot3'), mt(r'=25-6=19')),
          li(r'Kontroll med pq-formeln: \(x=2{,}5\pm\sqrt{3{,}25}\)', p('Rötterna är cirka 4,303 och 0,697.'),
             mt(r'4{,}303^2+0{,}697^2\approx19'))],
         '19'),
        ([sp,
          li(r'Gemensam nämnare: \(\frac{1}{x_1}+\frac{1}{x_2}=\frac{x_1+x_2}{x_1x_2}\)', mt(r'\frac{1}{x_1}+\frac{1}{x_2}=\frac{5}{3}')),
          li('Kontroll med rötterna cirka 4,303 och 0,697', mt(r'\frac{1}{4{,}303}+\frac{1}{0{,}697}'),
             mt(r'\approx0{,}232+1{,}435\approx1{,}667'))],
         r'\(\frac53\)'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
