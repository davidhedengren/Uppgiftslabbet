r"""Kvalitetslyft fas 5, Ma2c: nollproduktmetoden, sista delen 2.1336–2.1357 (22 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-08 hade aligned-block med ⇒ i nästan varje facit, samma rubrik ”Nollproduktmetoden: \(A\cdot B=0\)
ger \(A=0\) eller \(B=0\)” följd av lösningarna i löptext, allmänna rubriker (”Kontroll”, ”Slutsats”, ”Läs av
nollställena”) och svarsrader med ”och” om lösningar. Nu ger nollproduktmetoden en rad per faktor, varje beräkning
står en rad i taget, kontrollerna har en rubrik som säger vad som prövas och svarsraderna säger ”eller”. Svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-nollproduktmetoden-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'nollproduktmetoden'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par):
    return [p(r'\(' + f + r'=0\) ger \(x=' + v + r'\).') for f, v in par]


def u_2_1336(g):
    return en(
        [li(NOLL, p('Vänsterledet är redan en produkt av två faktorer.')),
         li(r'Faktorn \(10-2x=0\): addera \(2x\) till båda leden', *rader(r'10=2x', r'x=5')),
         li(r'Faktorn \(x+3=0\)', mt(r'x=-3')),
         li(r'Kontroll med \(x=5\) och \(x=-3\)', mt(r'(10-10)(5+3)=0'), mt(r'(10+6)(-3+3)=0'))],
        r'\(x=5\) eller \(x=-3\).')


def u_2_1337(g):
    return en(
        [li(r'Skriv 49 som en kvadrat: \(49=7^2\)', mt(r'x^2-49=x^2-7^2')),
         li(KONJ, mt(r'(x-7)(x+7)=0')),
         li(NOLL, *noll(('x-7', '7'), ('x+7', '-7')))],
        r'\(x=-7\) eller \(x=7\).')


def u_2_1338(g):
    return en(
        [li(r'Samla allt i vänsterledet: subtrahera \(20x\)', mt(r'4x^2-20x=0'),
            p(r'Dela inte med \(x\), för då försvinner lösningen \(x=0\).')),
         li(r'Bryt ut den största gemensamma faktorn \(4x\)', mt(r'4x(x-5)=0')),
         li(NOLL, *noll(('4x', '0'), ('x-5', '5'))),
         li(r'Kontroll med \(x=5\)', mt(r'4\cdot25=100'), mt(r'20\cdot5=100'))],
        r'\(x=0\) eller \(x=5\).')


def u_2_1339(g):
    return en(
        [li(r'Multiplicera in \(x\) och samla allt i vänsterledet', mt(r'2x^2-x=3x'), mt(r'2x^2-4x=0')),
         li(r'Bryt ut \(2x\), som finns i båda termerna', mt(r'2x(x-2)=0')),
         li(NOLL, *noll(('2x', '0'), ('x-2', '2'))),
         li(r'Kontroll med \(x=2\)', p(r'Vänsterledet: \(2\cdot(4-1)=6\). Högerledet: \(3\cdot2=6\).'))],
        r'\(x=0\) eller \(x=2\).')


def u_2_1340(g):
    return en(
        [li(r'Samla allt i vänsterledet utan att multiplicera ut', mt(r'(x+4)(x-1)-6(x+4)=0')),
         li(r'Bryt ut den gemensamma faktorn \(x+4\)', mt(r'(x+4)\big((x-1)-6\big)=0'), mt(r'(x+4)(x-7)=0')),
         li(NOLL, *noll(('x+4', '-4'), ('x-7', '7'))),
         li(r'Kontroll med \(x=7\)', mt(r'11\cdot6=66'), mt(r'6\cdot11=66'))],
        r'\(x=-4\) eller \(x=7\).')


def u_2_1341(g):
    return en(
        [li(r'Grafen skär \(x\)-axeln där \(x=-1\) och \(x=3\)', p('Det är funktionens nollställen.')),
         li(r'Nollproduktmetoden baklänges: nollstället \(x=r\) ger faktorn \(x-r\)',
            p(r'\(x=-1\) ger faktorn \(x+1\), och \(x=3\) ger faktorn \(x-3\).')),
         li(r'Kontroll med skärningen med \(y\)-axeln', mt(r'y(0)=(0+1)(0-3)=-3'), p(r'Grafen skär \(y\)-axeln i \(-3\).'))],
        r'\(y=(x+1)(x-3)\)')


def u_2_1342(g):
    return en(
        [li(r'Bryt ut den största gemensamma faktorn \(x^2\)', mt(r'x^2(x+5)=0')),
         li(NOLL, p(r'\(x^2=0\) ger \(x=0\).'), p(r'\(x+5=0\) ger \(x=-5\).')),
         li(r'Kontroll med \(x=-5\)', mt(r'(-125)+5\cdot25=0'))],
        r'\(x=0\) eller \(x=-5\).')


def u_2_1343(g):
    return en(
        [li(r'Vattnet är vid marken när \(y=0\)', mt(r'0{,}5x-0{,}05x^2=0')),
         li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(0{,}5-0{,}05x)=0')),
         li(NOLL, p(r'\(x=0\) är där slangen hålls.'), *rader(r'0{,}5-0{,}05x=0', r'x=\frac{0{,}5}{0{,}05}=10')),
         li(r'Kontroll med \(x=10\)', mt(r'0{,}5\cdot10-0{,}05\cdot100=5-5=0'))],
        'Vattnet landar 10 m bort.')


def u_2_1344(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', p(r'A: \(3x\). B: \(x(x-4)\).'), mt(r'x(x-4)=3x')),
         li(r'Samla allt i vänsterledet och bryt ut \(x\)', mt(r'x^2-4x-3x=0'), mt(r'x^2-7x=0'), mt(r'x(x-7)=0')),
         li(NOLL, *noll(('x', '0'), ('x-7', '7')), p('En rabatt kan inte ha längden 0.')),
         li('Kontroll: båda rabatterna får arean 21 m²', mt(r'3\cdot7=21'), mt(r'7\cdot(7-4)=21'))],
        'Rabatterna är 7 m långa.')


def u_2_1345(g):
    return en(
        [li(r'Samla allt i vänsterledet: båda termerna har faktorn \(x+2\)', mt(r'(x+2)^2-(x+2)=0')),
         li(r'Bryt ut \(x+2\)', mt(r'(x+2)\big((x+2)-1\big)=0'), mt(r'(x+2)(x+1)=0')),
         li(NOLL, *noll(('x+2', '-2'), ('x+1', '-1'))),
         li(r'Kontroll med \(x=-1\)', mt(r'(-1+2)^2=1'), mt(r'-1+2=1'))],
        r'\(x=-2\) eller \(x=-1\).')


def u_2_1346(g):
    return en(
        [li(r'Faktorn \(x+1\) är inte noll när \(x=3\)', mt(r'3+1=4'),
            p(r'Då måste faktorn \(2x-a\) vara noll när \(x=3\).')),
         li(r'Sätt in \(x=3\) i \(2x-a=0\)', *rader(r'2\cdot3-a=0', r'6-a=0', r'a=6')),
         li(r'Kontroll med \(a=6\) och \(x=3\)', mt(r'(2\cdot3-6)(3+1)=0\cdot4=0'))],
        r'\(a=6\).')


def u_2_1347(g):
    return en(
        [li(r'Samla allt i vänsterledet och bryt ut \(x\)', mt(r'x^2-6x=0'), mt(r'x(x-6)=0')),
         li(NOLL, *noll(('x', '0'), ('x-6', '6'))),
         li(r'Division med \(x\) kräver att \(x\ne0\)',
            p(r'Man får inte dela med 0. När Ola delar med \(x\) antar han att \(x\) inte är 0, och då försvinner \(x=0\).'))],
        r'\(x=0\)')


def u_2_1348(g):
    return en(
        [li(r'Bryt ut den största gemensamma faktorn \(x^2\)', mt(r'x^2(x^2-16)=0')),
         li(KONJ, mt(r'x^2(x-4)(x+4)=0')),
         li(NOLL, p(r'\(x^2=0\) ger \(x=0\).'), *noll(('x-4', '4'), ('x+4', '-4'))),
         li(r'Kontroll med \(x=4\)', mt(r'4^4-16\cdot4^2=256-256=0'))],
        r'\(x=0\), \(x=-4\) eller \(x=4\).')


def u_2_1349(g):
    return en(
        [li(r'Graferna skär varandra där \(f(x)=g(x)\)', mt(r'(x-3)(x+1)=x-3')),
         li(r'Samla allt i vänsterledet och bryt ut \(x-3\)', mt(r'(x-3)(x+1)-(x-3)=0'),
            mt(r'(x-3)\big((x+1)-1\big)=0'), mt(r'(x-3)\cdot x=0')),
         li(NOLL, *noll(('x-3', '3'), ('x', '0')), p('Det stämmer med skärningspunkterna i figuren.'))],
        r'\(x=0\) eller \(x=3\).')


def u_2_1350(g):
    return en(
        [li(NOLL, *noll(('x-2', '2'), ('x+k', '-k'))),
         li('Bara en lösning: de två lösningarna är samma tal', *rader(r'-k=2', r'k=-2')),
         li(r'Kontroll med \(k=-2\)', mt(r'(x-2)(x-2)=(x-2)^2=0'), p(r'Ekvationen har bara lösningen \(x=2\).'))],
        r'\(k=-2\).')


def u_2_1351(g):
    return en(
        [li(r'Sätt in \(x=-6\) och lös ut \(k\)', mt(r'(-6)^2+k\cdot(-6)=0'), mt(r'36-6k=0'), mt(r'k=6')),
         li(r'Bryt ut \(x\) i \(x^2+6x=0\)', mt(r'x(x+6)=0')),
         li(NOLL, *noll(('x', '0'), ('x+6', '-6')),
            p(r'Varje ekvation av formen \(x^2+kx=0\) har lösningen \(x=0\).'))],
        r'\(k=6\), och den andra lösningen är \(x=0\).')


def u_2_1352(g):
    return en(
        [li('Samla allt i vänsterledet utan att multiplicera ut', mt(r'(2x-1)^2-(2x-1)(x+3)=0')),
         li(r'Bryt ut \(2x-1\) och se upp med minustecknet', mt(r'(2x-1)\big((2x-1)-(x+3)\big)=0'),
            mt(r'(2x-1)(x-4)=0')),
         li(NOLL, *rader(r'2x-1=0', r'x=0{,}5'), p(r'\(x-4=0\) ger \(x=4\).')),
         li(r'Kontroll med \(x=4\)', mt(r'7^2=49'), mt(r'7\cdot7=49'))],
        r'\(x=0{,}5\) eller \(x=4\).')


def u_2_1353(g):
    return en(
        [li(r'Samla allt i vänsterledet: båda termerna har faktorn \((x-1)(x+2)\)',
            mt(r'(x-1)(x+2)'), mt(r'-(x-1)(x+2)(x-4)=0')),
         li(r'Bryt ut \((x-1)(x+2)\)', mt(r'(x-1)(x+2)\big(1-(x-4)\big)=0'), mt(r'(x-1)(x+2)(5-x)=0')),
         li(NOLL + ', här tre faktorer', *noll(('x-1', '1'), ('x+2', '-2'), ('5-x', '5'))),
         li(r'Kontroll med \(x=5\)', mt(r'4\cdot7=28'), mt(r'4\cdot7\cdot1=28'))],
        r'\(x=1\), \(x=-2\) eller \(x=5\).')


def u_2_1354(g):
    return en(
        [li(r'Sätt in \(x=5\) och bestäm \(a\)', mt(r'5^3-a\cdot5=0'), mt(r'125=5a'), mt(r'a=25')),
         li(r'Bryt ut \(x\) i \(x^3-25x=0\)', mt(r'x(x^2-25)=0')),
         li(KONJ, mt(r'x(x-5)(x+5)=0')),
         li(NOLL, *noll(('x', '0'), ('x-5', '5'), ('x+5', '-5')))],
        r'\(x=0\), \(x=-5\) eller \(x=5\).')


def u_2_1355(g):
    return en(
        [li(r'Samla allt i vänsterledet och bryt ut \(x-3\)', mt(r'x^2(x-3)-4(x-3)=0'), mt(r'(x-3)(x^2-4)=0'),
            p(r'Den som delar med \(x-3\) tappar lösningen \(x=3\).')),
         li(KONJ, mt(r'(x-3)(x-2)(x+2)=0')),
         li(NOLL, *noll(('x-3', '3'), ('x-2', '2'), ('x+2', '-2')))],
        r'\(x=3\), \(x=-2\) eller \(x=2\).')


def u_2_1356(g):
    return en(
        [li(NOLL, p(r'Faktorn \(x-3\) ger alltid lösningen \(x=3\). Faktorn \(x^2-a\) ger lösningarna till \(x^2=a\).')),
         li(r'Antalet lösningar till \(x^2=a\) beror på tecknet på \(a\)',
            p(r'\(a\gt0\): två lösningar, \(x=\pm\sqrt a\).'), p(r'\(a=0\): bara \(x=0\).'), p(r'\(a\lt0\): inga lösningar.')),
         li(r'Ingen av \(\pm\sqrt a\) får vara 3', p(r'Om \(a=9\) blir lösningarna \(\pm3\), och \(x=3\) finns redan. Då finns bara två olika lösningar.')),
         li(r'Tre olika lösningar kräver \(a\gt0\) och \(a\ne9\)', p(r'Till exempel ger \(a=4\) lösningarna \(-2\), 2 och 3.'))],
        r'\(a\gt 0\) och \(a\ne 9\)')


def u_2_1357(g):
    return en(
        [li(r'Samla allt i vänsterledet och bryt ut \(x-a\)', mt(r'(x-a)\big((x-3)-(2x-5)\big)=0'), mt(r'(x-a)(2-x)=0')),
         li(NOLL, *noll(('x-a', 'a'), ('2-x', '2'))),
         li('Bara en lösning: de två lösningarna sammanfaller', mt(r'a=2'),
            p(r'Då blir ekvationen \((x-2)(2-x)=0\), med bara lösningen \(x=2\).')),
         li(r'Jämför med ett annat \(a\), till exempel \(a=1\)', p(r'Då finns två lösningar, \(x=1\) och \(x=2\).'))],
        r'\(a=2\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
