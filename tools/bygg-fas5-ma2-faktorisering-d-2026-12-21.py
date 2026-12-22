r"""Kvalitetslyft fas 5, Ma2c: faktorisering, fjärde delen 1.1465–1.1496 (32 uppgifter, 2026-12-22).

Påfyllnaden från 2026-12-10 hade regelrubriker, men nollproduktmetoden stod som rader med \quad och ⇒, några
rubriker var allmänna (”Räkna”, ”Lös varje ekvation”, ”Jämför koefficienterna”, ensamt ”Kontroll”), ekvationerna
saknade kontroll och femton ledtrådar hade matematik i vanlig text. I 1.1467 och 1.1495 heter variablerna \(a\)
och \(b\), så regeln \(ab+ac=a(b+c)\) krockade, och i 1.1495 krockade \(x^2+px+q\) med polynomet \(p(x)\). I 1.1494
stod pq-formeln med \(x\) fast variabeln var \(t\). Nu ger nollproduktmetoden en rad per faktor, rubrikerna säger
vad som händer, ekvationerna avslutas med en kontroll, ledtrådarna skriver matematiken som matematik och
svarsraderna har faktorerna i samma ordning som rättSvar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-faktorisering-d-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'faktorisering'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'
K1B = r'Första kvadreringsregeln baklänges: \(a^2+2ab+b^2=(a+b)^2\)'
K2B = r'Andra kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'
NST = r'Faktorisering med nollställen: \(x^2+px+q=(x-x_1)(x-x_2)\)'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
UTBR = r'\(ab+ac=a(b+c)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par):
    return li(NOLL, *[p(rf'\({f}=0\) ger \(x={x}\).') for f, x in par])


def u_1_1465(g):
    return en(
        [li('4 är det största tal som delar både 8 och 12', mt(r'8x-12=4\cdot2x-4\cdot3')),
         li('Bryt ut 4: ' + UTBR, mt(r'=4(2x-3)')),
         li('Kontroll: multiplicera in', mt(r'4(2x-3)=8x-12'))],
        r'\(4(2x-3)\)')


def u_1_1466(g):
    return en(
        [li(r'Båda termerna har faktorn \(x\), och \(x=x\cdot1\)', mt(r'3x^2+x=x\cdot3x+x\cdot1')),
         li(r'Bryt ut \(x\); kvar blir \(3x\) och 1', mt(r'=x(3x+1)')),
         li('Kontroll: multiplicera in', mt(r'x(3x+1)=3x^2+x'))],
        r'\(x(3x+1)\)',
        r'När du bryter ut \(x\) ur termen \(x\) blir det 1 kvar, inte 0.')


def u_1_1467(g):
    return en(
        [li(r'5 delar både 10 och 15, och båda termerna har \(b\)', p(r'Den största gemensamma faktorn är \(5b\).'),
            mt(r'10ab-15b=5b\cdot2a-5b\cdot3')),
         li(r'Bryt ut \(5b\)', mt(r'=5b(2a-3)')),
         li('Kontroll: multiplicera in', mt(r'5b(2a-3)=10ab-15b'))],
        r'\(5b(2a-3)\)')


def u_1_1468(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(25x^2=(5x)^2\) och \(9=3^2\)', mt(r'25x^2-9=(5x)^2-3^2')),
         li(KONJ + r' med \(a=5x\) och \(b=3\)', mt(r'=(5x-3)(5x+3)')),
         li('Kontroll med konjugatregeln', mt(r'(5x-3)(5x+3)=25x^2-9'))],
        r'\((5x-3)(5x+3)\)')


def u_1_1469(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(16=4^2\)',
            p(r'Mittentermen stämmer: \(2\cdot x\cdot4=8x\), med minustecken.')),
         li(K2B + r' med \(a=x\) och \(b=4\)', mt(r'x^2-8x+16=(x-4)^2'))],
        r'\((x-4)^2\)')


def u_1_1470(g):
    return en(
        [li(r'Båda termerna är kvadrater, och talet står först: \(81=9^2\)', mt(r'81-x^2=9^2-x^2')),
         li(KONJ + r' med \(a=9\) och \(b=x\)', mt(r'=(9-x)(9+x)')),
         li('Kontroll med konjugatregeln', mt(r'(9-x)(9+x)=81-x^2'))],
        r'\((9-x)(9+x)\)')


def u_1_1471(g):
    return en(
        [li(r'Vänsterledet är redan en produkt av \(x-6\) och \(x+1\)', p('Produkten är noll när någon faktor är noll.')),
         noll(('x-6', '6'), ('x+1', '-1')),
         li(r'Kontroll med \(x=-1\)', mt(r'(-1-6)(-1+1)=-7\cdot0=0'))],
        r'\(x=6\) eller \(x=-1\)')


def u_1_1472(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x\)', mt(r'x^2-11x=0')),
         li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(x-11)=0')),
         noll(('x', '0'), ('x-11', '11')),
         li(r'Kontroll med \(x=11\)', mt(r'11^2=121'), mt(r'11\cdot11=121'))],
        r'\(x=0\) eller \(x=11\)',
        r'Flytta \(11x\) till vänsterledet så att högerledet blir 0. Bryt sedan ut \(x\).')


def u_1_1473(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=8\)', mt(r'x^2-64=x^2-8^2'), mt(r'=(x-8)(x+8)')),
         noll(('x-8', '8'), ('x+8', '-8')),
         li(r'Kontroll med \(x=\pm8\)', mt(r'(\pm8)^2-64=64-64=0'))],
        r'\(x=-8\) eller \(x=8\)')


def u_1_1474(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(9=3^2\)',
            p(r'Mittentermen stämmer: \(2\cdot x\cdot3=6x\).')),
         li(K1B + r' med \(a=x\) och \(b=3\)', mt(r'x^2+6x+9=(x+3)^2'))],
        r'\((x+3)^2\)')


def u_1_1475(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(25=5^2\)', mt(r'x^2-25=x^2-5^2')),
         li(KONJ + r' med \(a=x\) och \(b=5\)', mt(r'=(x-5)(x+5)'), p(r'Den andra parentesen har plustecken.')),
         li('Kontroll: multiplicera ut', mt(r'(x-5)(x+5)'), mt(r'=x^2+5x-5x-25'), mt(r'=x^2-25'))],
        r'Den saknade faktorn är \(x+5\).')


def u_1_1476(g):
    return en(
        [li(KONJ + r' med \(a=75\) och \(b=25\)', mt(r'75^2-25^2=(75-25)(75+25)')),
         li(r'Parenteserna blir \(50\) och \(100\)', mt(r'=50\cdot100=5000'))],
        r'\(75^2-25^2=5000\)')


def u_1_1477(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(9x^2=(3x)^2\) och \(25=5^2\)',
            p(r'Mittentermen stämmer: \(2\cdot3x\cdot5=30x\).')),
         li(K1B + r' med \(a=3x\) och \(b=5\)', mt(r'9x^2+30x+25=(3x+5)^2')),
         li('Kontroll med första kvadreringsregeln', mt(r'(3x+5)^2=9x^2+30x+25'))],
        r'\((3x+5)^2\)')


def u_1_1478(g):
    return en(
        [li(r'Bryt ut \(2x\): 2 delar 2 och 50, och båda termerna har \(x\)', mt(r'2x^3-50x=2x(x^2-25)')),
         li(KONJ + r' med \(a=x\) och \(b=5\)', mt(r'x^2-25=(x-5)(x+5)')),
         li('Sätt ihop faktorerna', mt(r'2x^3-50x=2x(x-5)(x+5)'))],
        r'\(2x(x-5)(x+5)\)',
        r'Bryt ut både ett tal och \(x\). Kan uttrycket i parentesen faktoriseras?')


def u_1_1479(g):
    return en(
        [li(r'Båda termerna har minst ett \(x\) och ett \(y\)', mt(r'x^2y-xy^2=xy\cdot x-xy\cdot y')),
         li(r'Bryt ut \(xy\)', mt(r'=xy(x-y)')),
         li('Kontroll: multiplicera in', mt(r'xy(x-y)=x^2y-xy^2'))],
        r'\(xy(x-y)\)')


def u_1_1480(g):
    return en(
        [li(K1B + r' med \(a=x\) och \(b=7\)', mt(r'x^2+14x+49=(x+7)^2'), mt(r'(x+7)^2=0')),
         li(r'En kvadrat är noll bara om det som kvadreras är noll', *rader(r'x+7=0', r'x=-7'),
            p(r'Båda faktorerna i \((x+7)(x+7)\) ger samma lösning. Ekvationen har en dubbelrot.')),
         li(r'Kontroll med \(x=-7\)', mt(r'49-98+49=0'))],
        r'\(x=-7\)')


def u_1_1481(g):
    return en(
        [li('Samla allt i vänsterledet', mt(r'16x^2-25=0')),
         li(KONJ + r' med \(a=4x\) och \(b=5\)', mt(r'(4x)^2-5^2=(4x-5)(4x+5)'), mt(r'(4x-5)(4x+5)=0')),
         li(NOLL, *rader(r'4x-5=0', r'x=\frac{5}{4}=1{,}25'), *rader(r'4x+5=0', r'x=-\frac{5}{4}=-1{,}25')),
         li(r'Kontroll med \(x=1{,}25\)', mt(r'16\cdot1{,}25^2=16\cdot1{,}5625=25'))],
        r'\(x=-1{,}25\) eller \(x=1{,}25\)',
        r'Skriv om så att högerledet är 0. Vilka uttryck har kvadraterna \(16x^2\) och 25?')


def u_1_1482(g):
    return en(
        [li(r'Bryt ut \(4x\): 4 delar 4 och 20, och båda termerna har \(x\)', mt(r'4x^2+20x=4x(x+5)'), mt(r'4x(x+5)=0')),
         noll(('4x', '0'), ('x+5', '-5')),
         li(r'Kontroll med \(x=-5\)', mt(r'4\cdot25+20\cdot(-5)=100-100=0'))],
        r'\(x=0\) eller \(x=-5\)')


def u_1_1483(g):
    return en(
        [li(r'Läs av nollställena där grafen skär \(x\)-axeln', p(r'\(x_1=-4\) och \(x_2=3\).')),
         li(NST, mt(r'f(x)=\big(x-(-4)\big)(x-3)'), mt(r'=(x+4)(x-3)')),
         li('Kontroll: multiplicera ut', mt(r'(x+4)(x-3)'), mt(r'=x^2-3x+4x-12'), mt(r'=x^2+x-12'))],
        r'\(f(x)=(x+4)(x-3)\)',
        r'Var skär grafen \(x\)-axeln? Varje nollställe ger en faktor.')


def u_1_1484(g):
    return en(
        [li('Bryt ut 2, som delar 2, 8 och 8', mt(r'2x^2-8x+8=2(x^2-4x+4)')),
         li(K2B + r' med \(a=x\) och \(b=2\)', p(r'\(4=2^2\) och \(2\cdot x\cdot2=4x\).'), mt(r'x^2-4x+4=(x-2)^2')),
         li('Sätt ihop faktorerna', mt(r'2x^2-8x+8=2(x-2)^2'))],
        r'\(2(x-2)^2\)')


def u_1_1485(g):
    return en(
        [li(KONJ + r' med \(a=1001\) och \(b=999\)', mt(r'1001^2-999^2'), mt(r'=(1001-999)(1001+999)')),
         li(r'Parenteserna blir \(2\) och \(2000\)', mt(r'=2\cdot2000=4000'))],
        r'\(1001^2-999^2=4000\)',
        r'Skriv skillnaden mellan kvadraterna som en produkt. Vad blir \(1001-999\) och \(1001+999\)?')


def u_1_1486(g):
    return en(
        [li(r'Samla allt i vänsterledet och bryt ut \(x\)', mt(r'x^2-5x=0'), mt(r'x(x-5)=0')),
         noll(('x', '0'), ('x-5', '5')),
         li(r'Kim delar med \(x\), men \(x\) kan vara 0', p(r'Man får inte dela med 0. När Kim delar med \(x\) försvinner lösningen \(x=0\).'),
            p(r'\(x=0\) uppfyller ekvationen:'), mt(r'0^2=5\cdot0'))],
        r'Lösningen \(x=0\) försvinner.',
        r'Pröva att sätta in \(x=0\) i ekvationen.')


def u_1_1487(g):
    return en(
        [li(r'Bestäm nollställena med ' + PQ, p(r'Här är \(p=-1\) och \(q=-20\):'), mt(r'x=0{,}5\pm\sqrt{0{,}25+20}'),
            mt(r'x=0{,}5\pm4{,}5'), p(r'\(x_1=5\) och \(x_2=-4\).')),
         li(NST, mt(r'x^2-x-20=(x-5)(x+4)')),
         li('Kontroll: multiplicera ut', mt(r'(x-5)(x+4)=x^2+4x-5x-20'), mt(r'=x^2-x-20'))],
        r'\((x-5)(x+4)\)',
        r'Lös först ekvationen \(x^2-x-20=0\). Varje nollställe ger en faktor.')


def u_1_1488(g):
    return en(
        [li(KONJ + r' med \(a=4x^2\) och \(b=1\)', mt(r'16x^4-1=(4x^2)^2-1^2'), mt(r'=(4x^2-1)(4x^2+1)')),
         li(r'Samma regel en gång till, med \(a=2x\) och \(b=1\)', mt(r'4x^2-1=(2x-1)(2x+1)')),
         li(r'\(4x^2+1\) kan inte faktoriseras', p(r'\(4x^2+1\) är alltid positivt och har inga nollställen.')),
         li('Sätt ihop faktorerna', mt(r'16x^4-1'), mt(r'=(4x^2+1)(2x+1)(2x-1)'))],
        r'\((4x^2+1)(2x+1)(2x-1)\)',
        r'Vilket uttryck har kvadraten \(16x^4\)? Använd konjugatregeln två gånger.')


def u_1_1489(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x\)', mt(r'x^3-49x=0')),
         li(r'Bryt ut \(x\)', mt(r'x(x^2-49)=0')),
         li(KONJ + r' med \(a=x\) och \(b=7\)', mt(r'x(x-7)(x+7)=0')),
         noll(('x', '0'), ('x-7', '7'), ('x+7', '-7')),
         li(r'Kontroll med \(x=-7\)', mt(r'(-7)^3=-343'), mt(r'49\cdot(-7)=-343'))],
        r'\(x=-7\), \(x=0\) eller \(x=7\)',
        r'Flytta \(49x\) till vänsterledet och bryt ut \(x\). Kan det som står kvar faktoriseras?')


def u_1_1490(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x-3\)', mt(r'x(x-3)-2(x-3)=0'),
            p(r'Delar du med \(x-3\) försvinner lösningen \(x=3\).')),
         li(r'Bryt ut den gemensamma faktorn \(x-3\)', mt(r'(x-3)(x-2)=0')),
         noll(('x-3', '3'), ('x-2', '2')),
         li(r'Kontroll med \(x=2\)', p(r'Vänsterledet: \(x(x-3)=2\cdot(-1)=-2\).'), p(r'Högerledet: \(2(x-3)=2\cdot(-1)=-2\).'))],
        r'\(x=2\) eller \(x=3\)',
        r'Båda leden innehåller faktorn \(x-3\). Vad händer med en lösning om du delar med den?')


def u_1_1491(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', p(r'Arean ska skrivas som \((x+2)\) gånger något.')),
         li(r'Nollställen till \(x^2+9x+14\) med ' + PQ, mt(r'x=-4{,}5\pm\sqrt{20{,}25-14}'), mt(r'x=-4{,}5\pm2{,}5'),
            p(r'\(x_1=-2\) och \(x_2=-7\).')),
         li(NST, mt(r'x^2+9x+14=(x+2)(x+7)')),
         li(r'Den ena sidan är \(x+2\), så den andra är \(x+7\)', mt(r'(x+2)(x+7)=x^2+9x+14'))],
        r'Den andra sidan är \(x+7\) cm.',
        r'Faktorisera arean. En av faktorerna ska vara \(x+2\).')


def u_1_1492(g):
    return en(
        [li('Gruppera termerna parvis och bryt ut ur varje par', mt(r'x^3+2x^2=x^2(x+2)'), mt(r'-9x-18=-9(x+2)')),
         li(r'Båda paren har faktorn \(x+2\)', mt(r'x^2(x+2)-9(x+2)=0'), mt(r'(x+2)(x^2-9)=0')),
         li(KONJ + r' med \(a=x\) och \(b=3\)', mt(r'(x+2)(x-3)(x+3)=0')),
         noll(('x+2', '-2'), ('x-3', '3'), ('x+3', '-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'-27+18+27-18=0'))],
        r'\(x=-3\), \(x=-2\) eller \(x=3\)',
        r'Bryt ut \(x^2\) ur de två första termerna och \(-9\) ur de två sista.')


def u_1_1493(g):
    return en(
        [li(r'Faktorn \(x+3\) betyder att \(x=-3\) är ett nollställe', mt(r'(-3)^2+b\cdot(-3)-12=0')),
         li(r'Lös ut \(b\)', *rader(r'9-3b-12=0', r'-3b=3', r'b=-1')),
         li(r'Kontroll: \(x^2-x-12\) har faktorn \(x+3\)', mt(r'(x+3)(x-4)'), mt(r'=x^2-4x+3x-12'), mt(r'=x^2-x-12'))],
        r'\(b=-1\)',
        r'Om \(x+3\) är en faktor blir uttrycket 0 för ett visst \(x\). Vilket?')


def u_1_1494(g):
    return en(
        [li(r'Sätt \(t=x^2\)', mt(r'x^4-5x^2+4=t^2-5t+4')),
         li(r'Nollställen till \(t^2-5t+4\) med pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            mt(r't=2{,}5\pm\sqrt{6{,}25-4}'), mt(r't=2{,}5\pm1{,}5'), p(r'\(t_1=4\) och \(t_2=1\).')),
         li(r'Faktorisera med nollställena och sätt tillbaka \(t=x^2\)', mt(r't^2-5t+4=(t-4)(t-1)'),
            mt(r'=(x^2-4)(x^2-1)')),
         li(KONJ + r' på båda faktorerna', mt(r'x^2-1=(x-1)(x+1)'), mt(r'x^2-4=(x-2)(x+2)')),
         li('Sätt ihop faktorerna', mt(r'x^4-5x^2+4'), mt(r'=(x-1)(x+1)(x-2)(x+2)'))],
        r'\((x-1)(x+1)(x-2)(x+2)\)',
        r'Uttrycket innehåller bara \(x^4\) och \(x^2\). Sätt \(t=x^2\), så får du ett andragradsuttryck.')


def u_1_1495(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i alla tre termerna', mt(r'p(x)=x(x^2+ax+b)'),
            p(r'\(x=0\) är ett nollställe. De givna nollställena 2 och \(-5\) hör till parentesen.')),
         li(r'Faktorisering med nollställena 2 och \(-5\)', mt(r'x^2+ax+b=(x-2)(x+5)'), mt(r'=x^2+3x-10')),
         li(r'\(x\)-termerna och konstanttermerna ska vara lika', mt(r'a=3'), mt(r'b=-10')),
         li(r'Kontroll: \(p(2)=0\) och \(p(-5)=0\)', mt(r'p(2)=8+12-20=0'), mt(r'p(-5)=-125+75+50=0'))],
        r'\(a=3\) och \(b=-10\)',
        r'Bryt ut \(x\). Vilka faktorer måste andragradsuttrycket i parentesen ha?')


def u_1_1496(g):
    return en(
        [li('Exakt en lösning betyder en dubbelrot',
            p(r'Vänsterledet måste då kunna skrivas som en kvadrat \((x+c)^2\), som bara är noll för \(x=-c\).')),
         li(r'Första kvadreringsregeln: \((x+c)^2=x^2+2cx+c^2\)', p(r'Jämför med \(x^2+kx+36\).')),
         li(r'Konstanttermerna: \(c^2=36\)', mt(r'c=6\text{ eller }c=-6')),
         li(r'\(x\)-termerna: \(k=2c\)', mt(r'c=6:\ k=12'), mt(r'c=-6:\ k=-12')),
         li(r'Kontroll: båda ger en kvadrat', mt(r'x^2+12x+36=(x+6)^2'), mt(r'x^2-12x+36=(x-6)^2'))],
        r'\(k=-12\) eller \(k=12\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
