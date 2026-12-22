r"""Kvalitetslyft fas 5, Ma2c: samband_roter_koefficienter, sista delen 2.1358–2.1389 (32 uppgifter, 2026-12-22).

Korten från 2026-12-08 hade steglistor, men 26 av dem inledde med samma rubrik ”Rötternas summa och produkt:
\(x_1+x_2=-p\) och \(x_1\cdot x_2=q\)”, också när bara det ena sambandet används. 19 hade aligned-block med ⇒,
och flera slutade med de allmänna rubrikerna ”Kontroll”, ”Slutsats”, ”Sätt in”, ”Tolkning” eller ”Den nya
ekvationen”. Nu står bara det samband som används i rubriken, med talen från uppgiften. Varje beräkning står på
en egen rad, och kontrollerna säger vad som prövas. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-samband-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'samband_roter_koefficienter'
YAXEL = r'Grafen skär \(x\)-axeln i de två punkterna.'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1358(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p\)', p(r'Ekvationen står på formen \(x^2+px+q=0\) med \(p=-13\).')),
         li(r'Byt tecken på \(p\)', mt(r'x_1+x_2=-(-13)=13'))],
        'Summan av rötterna är 13.')


def u_2_1359(g):
    return en(
        [li(r'Rötternas produkt: \(x_1\cdot x_2=q\)', p(r'Här är \(q=-21\).'), mt(r'x_1\cdot x_2=-21')),
         li(r'Kontroll: \(x^2+4x-21=(x+7)(x-3)\)', mt(r'(-7)\cdot3=-21'))],
        r'Produkten är \(-21\).')


def u_2_1360(g):
    return en(
        [li(r'Summan 6 är \(-p\)', mt(r'-p=6'), mt(r'p=-6')),
         li(r'Produkten \(-7\) är \(q\)', mt(r'q=-7'), p(r'Ekvationen blir \(x^2-6x-7=0\).')),
         li(r'Kontroll med rötterna 7 och \(-1\)', mt(r'7+(-1)=6'), mt(r'7\cdot(-1)=-7'))],
        r'\(x^2-6x-7=0\)')


def u_2_1361(g):
    return en(
        [li(r'Rötternas summa \(4+7=11\) är \(-p\)', mt(r'p=-11')),
         li(r'Rötternas produkt \(4\cdot7=28\) är \(q\)', mt(r'q=28')),
         li(r'Kontroll: multiplicera ut \((x-4)(x-7)\)', mt(r'x^2-7x-4x+28'), mt(r'=x^2-11x+28'))],
        r'\(p=-11\) och \(q=28\).')


def u_2_1362(g):
    return en(
        [li(r'Roten \(-3\) ger faktorn \(x+3\) och roten \(-6\) faktorn \(x+6\)', mt(r'(x+3)(x+6)=0')),
         li(r'Multiplicera ut \((x+3)(x+6)\)', mt(r'x^2+6x+3x+18=0'), mt(r'x^2+9x+18=0'))],
        r'\(x^2+9x+18=0\)')


def u_2_1363(g):
    return en(
        [li(r'Rötternas summa \(5+(-5)=0\) ger \(p=0\)', p(r'Ekvationen saknar \(x\)-term.')),
         li(r'Rötternas produkt \(5\cdot(-5)\) är \(q\)', mt(r'q=-25'), mt(r'x^2-25=0')),
         li(r'Kontroll med konjugatregeln: \((x+5)(x-5)=x^2-25\)',
            p(r'Faktorerna blir 0 för \(x=-5\) respektive \(x=5\).'))],
        r'\(x^2-25=0\)')


def u_2_1364(g):
    return en(
        [li(r'Läs av nollställena: \(x=-4\) och \(x=1\)', p(YAXEL)),
         li(r'Rötternas produkt är \(q\)', mt(r'q=(-4)\cdot1=-4')),
         li(r'Kontroll: grafen skär \(y\)-axeln i \(y=q\)', p(r'När \(x=0\) är \(y=q\), och grafen skär \(y\)-axeln i \(-4\).'))],
        r'\(q=-4\)')


def u_2_1365(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p=21\)', mt(r'9+x_2=21')),
         li(r'Lös ut \(x_2\)', mt(r'x_2=21-9=12'),
            p(r'Kontroll: \(q=9\cdot12=108\), och \(9^2-21\cdot9+108=81-189+108=0\).'))],
        r'Den andra roten är \(x=12\).')


def u_2_1366(g):
    return en(
        [li(r'Rötternas produkt: \(x_1\cdot x_2=q=30\)', mt(r'2\cdot x_2=30')),
         li(r'Lös ut \(x_2\)', mt(r'x_2=\frac{30}{2}=15'),
            p(r'Kontroll: summan \(2+15=17\) ger \(p=-17\), och \(2^2-17\cdot2+30=0\).'))],
        r'Den andra roten är \(x=15\).')


def u_2_1367(g):
    return en(
        [li('Räkna med rötterna 3 och 5', mt(r'x_1+x_2=3+5=8'), mt(r'x_1\cdot x_2=3\cdot5=15')),
         li(r'Jämför med \(p=-8\) och \(q=15\)',
            p(r'Summan är \(-p=8\) och produkten är \(q=15\). Det stämmer med sambanden \(x_1+x_2=-p\) och \(x_1\cdot x_2=q\).'))],
        r'\(x_1+x_2=8\) och \(x_1\cdot x_2=15\).')


def u_2_1368(g):
    return en(
        [li(r'Läs av nollställena: \(x=2\) och \(x=6\)', p(YAXEL)),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=2+6=8'), mt(r'p=-8'))],
        r'\(p=-8\)')


def u_2_1369(g):
    return en(
        [li(r'Rötternas summa \(2+(-9)=-7\) är \(-p\)', mt(r'p=7')),
         li(r'Rötternas produkt \(2\cdot(-9)\) är \(q\)', mt(r'q=-18')),
         li(r'Kontroll: multiplicera ut \((x-2)(x+9)\)', mt(r'x^2+9x-2x-18'), mt(r'=x^2+7x-18'))],
        r'\(x^2+7x-18=0\)')


def u_2_1370(g):
    return en(
        [li(r'Rötternas summa \(\frac12+4=4{,}5\) är \(-p\)', mt(r'p=-4{,}5')),
         li(r'Rötternas produkt \(\frac12\cdot4=2\) är \(q\)', mt(r'q=2')),
         li(r'Kontroll: multiplicera ut \(\left(x-\frac12\right)(x-4)\)', mt(r'x^2-4x-\frac{1}{2}x+2'), mt(r'=x^2-4{,}5x+2'))],
        r'\(p=-4{,}5\) och \(q=2\).')


def u_2_1371(g):
    return en(
        [li(r'Rötternas produkt är \(q=-24\)', mt(r'-8\cdot x_2=-24'), mt(r'x_2=3')),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=-8+3=-5'), mt(r'p=5')),
         li(r'Kontroll: sätt in \(x=-8\) i \(x^2+5x-24\)', mt(r'64-40-24=0'))],
        r'Den andra roten är \(x=3\) och \(p=5\).')


def u_2_1372(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p\)', mt(r'x_1+x_2=-(-11)=11')),
         li('Medelvärdet är summan delad med 2', mt(r'\frac{x_1+x_2}{2}=\frac{11}{2}=5{,}5')),
         li('Medelvärdet ligger på symmetrilinjen',
            p(r'Parabeln \(y=x^2-11x+3\) har symmetrilinjen \(x=5{,}5\), mitt emellan nollställena.'))],
        'Medelvärdet är 5,5.')


def u_2_1373(g):
    return en(
        [li(r'Läs av \(q\) där grafen skär \(y\)-axeln',
            p(r'Grafen skär \(y\)-axeln där \(y=-6\), så \(q=-6\). Ett nollställe är \(x=-2\).')),
         li(r'Rötternas produkt är \(q\)', mt(r'-2\cdot x_2=-6'), mt(r'x_2=3'))],
        r'Det andra nollstället är \(x=3\).')


def u_2_1374(g):
    return en(
        [li(r'Summan 10 ger \(p=-10\) och produkten 21 ger \(q=21\)', mt(r'x^2-10x+21=0')),
         li(r'Pq-formeln med \(p=-10\) och \(q=21\)', mt(r'x=5\pm\sqrt{25-21}'), mt(r'x=5\pm2')),
         li('Talen är 3 och 7', mt(r'3+7=10'), mt(r'3\cdot7=21'))],
        'Talen är 3 och 7.')


def u_2_1375(g):
    return en(
        [li(r'Symmetrilinjen ligger mitt emellan nollställena: \(\frac{x_1+x_2}{2}=-3\)', mt(r'\frac{1+x_2}{2}=-3'),
            mt(r'1+x_2=-6'), mt(r'x_2=-7')),
         li(r'Rötternas summa \(1+(-7)=-6\) är \(-p\)', mt(r'p=6')),
         li(r'Rötternas produkt \(1\cdot(-7)\) är \(q\)', mt(r'q=-7'),
            p(r'Grafen skär \(y\)-axeln i \(y=q=-7\), som i figuren.'))],
        r'\(p=6\) och \(q=-7\).')


def u_2_1376(g):
    return en(
        [li(r'Två positiva rötter har positiv summa: \(-p\gt0\)', mt(r'p\lt0')),
         li(r'Två positiva rötter har positiv produkt: \(q\gt0\)',
            p(r'Exempel: rötterna 2 och 3 ger \(x^2-5x+6=0\) med \(p=-5\) och \(q=6\).'))],
        r'\(p\lt 0\) och \(q\gt 0\)')


def u_2_1377(g):
    return en(
        [li(r'Rötternas summa \(\sqrt5+(-\sqrt5)=0\) är \(-p\)', mt(r'p=0')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=\sqrt5\cdot(-\sqrt5)=-5')),
         li(r'Kontroll: \(x^2-5=0\) ger \(x^2=5\)', mt(r'x=\pm\sqrt5'))],
        r'\(p=0\) och \(q=-5\).')


def u_2_1378(g):
    return en(
        [li(r'Dela båda leden med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2-4x+3=0'),
            p('Sambanden gäller bara på den formen.')),
         li(r'Rötternas summa är \(-p\) och produkten \(q\)', mt(r'x_1+x_2=-(-4)=4'), mt(r'x_1\cdot x_2=3')),
         li(r'Kontroll: \(x^2-4x+3=(x-1)(x-3)\)', mt(r'1+3=4'), mt(r'1\cdot3=3'))],
        'Summan är 4 och produkten är 3.')


def u_2_1379(g):
    return en(
        [li(r'Omkretsen ger summan av sidorna: \(2(a+b)=18\)', mt(r'a+b=9')),
         li('Arean ger produkten av sidorna', mt(r'a\cdot b=20')),
         li(r'Summan är \(-p\) och produkten \(q\)', mt(r'p=-9'), mt(r'q=20')),
         li(r'Kontroll: \(x^2-9x+20=(x-4)(x-5)\)',
            p(r'Sidorna är 4 cm och 5 cm: omkretsen är \(2(4+5)=18\) och arean \(4\cdot5=20\).'))],
        r'\(p=-9\) och \(q=20\).')


def u_2_1380(g):
    return en(
        [li(r'Kalla rötterna \(r\) och \(2r\)', p('Den ena roten är dubbelt så stor som den andra.')),
         li(r'Rötternas summa är \(-p=9\)', mt(r'r+2r=9'), mt(r'3r=9'), mt(r'r=3'), p('Rötterna är 3 och 6.')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=3\cdot6=18'), p(r'Kontroll: \(x^2-9x+18=(x-3)(x-6)\).'))],
        r'\(q=18\)')


def u_2_1381(g):
    return en(
        [li(r'Bryt ut den gemensamma faktorn \(x_1x_2\)', mt(r'x_1^2x_2+x_1x_2^2'), mt(r'=x_1x_2(x_1+x_2)')),
         li(r'Summan och produkten ur \(p=3\) och \(q=-10\)', mt(r'x_1+x_2=-3'), mt(r'x_1x_2=-10')),
         li('Sätt in i det faktoriserade uttrycket', mt(r'(-10)\cdot(-3)=30')),
         li(r'Kontroll med rötterna 2 och \(-5\)', mt(r'2^2\cdot(-5)+2\cdot(-5)^2'), mt(r'=-20+50=30'))],
        'Värdet är 30.')


def u_2_1382(g):
    return en(
        [li(r'En dubbelrot \(r\) betyder att båda rötterna är \(r\)', p(r'Ekvationen kan skrivas \((x-r)^2=0\).')),
         li(r'Rötternas produkt är \(q=9\)', mt(r'r\cdot r=9'), mt(r'r=\pm3')),
         li(r'Rötternas summa \(r+r\) är \(-a\)', mt(r'r=3\ \text{ger}\ a=-6'), mt(r'r=-3\ \text{ger}\ a=6')),
         li('Kontroll med kvadreringsreglerna', mt(r'x^2-6x+9=(x-3)^2'), mt(r'x^2+6x+9=(x+3)^2'))],
        r'\(a=6\) eller \(a=-6\).')


def u_2_1383(g):
    return en(
        [li(r'Nollstället \(x=-1\) ligger 3,5 till vänster om symmetrilinjen',
            p(r'Det andra ligger lika långt till höger: \(2{,}5+3{,}5=6\).')),
         li(r'Rötternas summa \(-1+6=5\) är \(-p\)', mt(r'p=-5')),
         li(r'Rötternas produkt \((-1)\cdot6\) är \(q\)', mt(r'q=-6'),
            p(r'Grafen skär \(y\)-axeln i \(y=q=-6\), som i figuren.'))],
        r'\(p=-5\) och \(q=-6\).')


def u_2_1384(g):
    return en(
        [li(r'Multiplicera ut \((x_1+1)(x_2+1)\)', mt(r'x_1x_2+x_1+x_2+1')),
         li(r'Summan och produkten ur \(p=6\) och \(q=4\)', mt(r'x_1+x_2=-6'), mt(r'x_1x_2=4')),
         li(r'Sätt in i \(x_1x_2+(x_1+x_2)+1\)', mt(r'4+(-6)+1=-1'))],
        r'\((x_1+1)(x_2+1)=-1\)')


def u_2_1385(g):
    return en(
        [li(r'Summan och produkten i \(x^2-5x+3=0\)', mt(r'x_1+x_2=5'), mt(r'x_1x_2=3')),
         li(r'Summan av de nya rötterna: \(2x_1+2x_2=2(x_1+x_2)\)', mt(r'2\cdot5=10'), mt(r'p=-10')),
         li(r'Produkten av de nya rötterna: \(2x_1\cdot2x_2=4x_1x_2\)', mt(r'4\cdot3=12'), mt(r'q=12'),
            p(r'Den nya ekvationen är \(x^2-10x+12=0\).'))],
        r'\(p=-10\) och \(q=12\).')


def u_2_1386(g):
    return en(
        [li(r'Kvadreringsregeln: \((x_1+x_2)^2=x_1^2+2x_1x_2+x_2^2\)', mt(r'x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2')),
         li(r'Rötternas summa är 7 och produkten \(q\)', mt(r'29=7^2-2q')),
         li(r'Lös ut \(q\)', mt(r'29=49-2q'), mt(r'2q=20'), mt(r'q=10')),
         li(r'Kontroll: \(x^2-7x+10=(x-2)(x-5)\)', mt(r'2^2+5^2=4+25=29'))],
        r'\(q=10\)')


def u_2_1387(g):
    return en(
        [li(r'Rötternas produkt är \(q\lt0\)', p('En produkt av två tal är negativ bara om talen har olika tecken.')),
         li('Den ena roten är positiv och den andra negativ', p('Två positiva rötter skulle ge en positiv produkt.')),
         li(r'Två rötter finns alltid när \(q\lt0\)', mt(r'\left(\frac{p}{2}\right)^2-q\gt0'),
            p(r'Talet under rottecknet är positivt eftersom \(-q\gt0\). Ekvationen har två rötter, men de kan aldrig båda vara positiva.'))],
        'Nej, produkten av rötterna är negativ, så rötterna har olika tecken.')


def u_2_1388(g):
    return en(
        [li(r'Rötternas produkt är 12 och summan \(-p\)', p('Rötterna är heltal, så de bildar ett heltalspar med produkten 12.')),
         li('Positiva heltalspar med produkten 12', mt(r'1\cdot12\ \text{ger}\ p=-13'), mt(r'2\cdot6\ \text{ger}\ p=-8'),
            mt(r'3\cdot4\ \text{ger}\ p=-7')),
         li('Negativa heltalspar med produkten 12', mt(r'(-1)(-12)\ \text{ger}\ p=13'), mt(r'(-2)(-6)\ \text{ger}\ p=8'),
            mt(r'(-3)(-4)\ \text{ger}\ p=7')),
         li(r'Sex värden på \(p\)', p(r'Till exempel ger \(p=-8\) ekvationen \(x^2-8x+12=(x-2)(x-6)=0\).'))],
        r'\(p=-13,\ -8,\ -7,\ 7,\ 8\) eller \(13\).')


def u_2_1389(g):
    return en(
        [li(r'Summan och produkten i \(x^2-3x-1=0\)', mt(r'x_1+x_2=3'), mt(r'x_1x_2=-1')),
         li(r'Summan av de nya rötterna: \(x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2\)', mt(r'3^2-2\cdot(-1)=11'), mt(r'p=-11')),
         li(r'Produkten av de nya rötterna: \(x_1^2x_2^2=(x_1x_2)^2\)', mt(r'(-1)^2=1'), mt(r'q=1'),
            p(r'Den nya ekvationen är \(x^2-11x+1=0\).'))],
        r'\(p=-11\) och \(q=1\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
