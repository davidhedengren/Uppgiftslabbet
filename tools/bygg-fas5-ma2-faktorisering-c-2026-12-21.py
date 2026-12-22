r"""Kvalitetslyft fas 5, Ma2c: faktorisering, tredje delen 1.1433–1.1464 (32 uppgifter, 2026-12-22).

Påfyllnaden från 2026-12-10 hade redan rubriker med regler, men nollproduktmetoden skrevs som långa rader med
\quad och ⇒ (tio uppgifter), några rubriker var allmänna (”Räkna”, ”Lös varje ekvation”, ”Lös den andra
ekvationen”, ”Tolkning”), ekvationerna saknade kontroll och elva ledtrådar hade matematik i vanlig text (”Bryt ut
x”, ”x² + 7x + 12 = 0”, ”(x − a)”). I 1.1435, där variabeln heter \(a\), stod utbrytningsregeln \(ab+ac=a(b+c)\)
med \(a=3a\). Nu ger nollproduktmetoden en rad per faktor, rubrikerna säger vad som händer i just den uppgiften,
ekvationerna avslutas med en kontroll och ledtrådarna skriver matematiken som matematik. Konjugatregeln står som
\(a^2-b^2=(a-b)(a+b)\) och svarsraderna har samma ordning på faktorerna som rättSvar. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-faktorisering-c-2026-12-21.py [--skriv]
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


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par, v='x'):
    return li(NOLL, *[p(rf'\({f}=0\) ger \({v}={x}\).') for f, x in par])


def u_1_1433(g):
    return en(
        [li(r'6 är det största tal som delar både 6 och 18', mt(r'6x+18=6\cdot x+6\cdot3')),
         li(r'Bryt ut 6: \(ab+ac=a(b+c)\)', mt(r'=6(x+3)')),
         li('Kontroll: multiplicera in', mt(r'6(x+3)=6x+18'))],
        r'\(6(x+3)\)')


def u_1_1434(g):
    return en(
        [li(r'Båda termerna har faktorn \(x\)', mt(r'x^2-5x=x\cdot x-5\cdot x')),
         li(r'Bryt ut \(x\)', mt(r'=x(x-5)')),
         li('Kontroll: multiplicera in', mt(r'x(x-5)=x^2-5x'))],
        r'\(x(x-5)\)')


def u_1_1435(g):
    return en(
        [li(r'3 är det största tal som delar 9 och 6, och båda termerna har \(a\)',
            p(r'Den största gemensamma faktorn är \(3a\).'), mt(r'9a^2+6a=3a\cdot3a+3a\cdot2')),
         li(r'Bryt ut \(3a\)', mt(r'=3a(3a+2)')),
         li('Kontroll: multiplicera in', mt(r'3a(3a+2)=9a^2+6a'))],
        r'\(3a(3a+2)\)')


def u_1_1436(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(49=7^2\)', mt(r'x^2-49=x^2-7^2')),
         li(KONJ + r' med \(a=x\) och \(b=7\)', mt(r'=(x-7)(x+7)')),
         li('Kontroll med konjugatregeln', mt(r'(x-7)(x+7)=x^2-49'))],
        r'\((x-7)(x+7)\)')


def u_1_1437(g):
    return en(
        [li(r'Båda termerna är kvadrater, och talet står först: \(25=5^2\)', mt(r'25-y^2=5^2-y^2')),
         li(KONJ + r' med \(a=5\) och \(b=y\)', mt(r'=(5-y)(5+y)')),
         li('Kontroll med konjugatregeln', mt(r'(5-y)(5+y)=25-y^2'))],
        r'\((5-y)(5+y)\)')


def u_1_1438(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(36=6^2\)',
            p(r'Mittentermen stämmer: \(2\cdot x\cdot6=12x\).')),
         li(K1B + r' med \(a=x\) och \(b=6\)', mt(r'x^2+12x+36=(x+6)^2'))],
        r'\((x+6)^2\)',
        r'Vilket tal har kvadraten 36? Stämmer mittentermen med \(2\cdot x\cdot\) det talet?')


def u_1_1439(g):
    return en(
        [li(r'Vänsterledet är redan en produkt av \(x\) och \(x+4\)', p('Produkten är noll när någon faktor är noll.')),
         noll(('x', '0'), ('x+4', '-4')),
         li(r'Kontroll med \(x=-4\)', mt(r'-4\cdot(-4+4)=-4\cdot0=0'))],
        r'\(x=0\) eller \(x=-4\)')


def u_1_1440(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x^2+9x=x(x+9)'), mt(r'x(x+9)=0')),
         noll(('x', '0'), ('x+9', '-9')),
         li(r'Kontroll med \(x=-9\)', mt(r'(-9)^2+9\cdot(-9)=81-81=0'))],
        r'\(x=0\) eller \(x=-9\)',
        r'Bryt ut \(x\). När blir produkten noll?')


def u_1_1441(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=10\)', mt(r'x^2-100=x^2-10^2'), mt(r'=(x-10)(x+10)')),
         noll(('x-10', '10'), ('x+10', '-10')),
         li(r'Kontroll med \(x=\pm10\)', mt(r'(\pm10)^2-100=100-100=0'))],
        r'\(x=-10\) eller \(x=10\)')


def u_1_1442(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(16=4^2\)', mt(r'x^2-16=x^2-4^2')),
         li(KONJ + r' med \(a=x\) och \(b=4\)', mt(r'=(x-4)(x+4)')),
         li('Kontroll: multiplicera ut', mt(r'(x-4)(x+4)'), mt(r'=x^2+4x-4x-16'), mt(r'=x^2-16'),
            p(r'\((x-4)^2\) har en \(x\)-term, och \((x-8)(x+8)\) ger \(x^2-64\).'))],
        r'\((x-4)(x+4)\)')


def u_1_1443(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{höjd}\)', p(r'Arean ska skrivas som \(x\) gånger längden.')),
         li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x^2+3x=x(x+3)')),
         li(r'Höjden är \(x\), så längden är den andra faktorn', mt(r'\text{längd}=x+3'))],
        r'Längden är \(x+3\).',
        r'Skriv arean som en produkt där den ena faktorn är \(x\).')


def u_1_1444(g):
    return en(
        [li(KONJ + r' med \(a=102\) och \(b=98\)', mt(r'102^2-98^2=(102-98)(102+98)')),
         li(r'Parenteserna blir \(4\) och \(200\)', mt(r'=4\cdot200=800'))],
        r'\(102^2-98^2=800\)')


def u_1_1445(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(4x^2=(2x)^2\) och \(25=5^2\)',
            p(r'Mittentermen stämmer: \(2\cdot2x\cdot5=20x\), med minustecken.')),
         li(K2B + r' med \(a=2x\) och \(b=5\)', mt(r'4x^2-20x+25=(2x-5)^2')),
         li('Kontroll med andra kvadreringsregeln', mt(r'(2x-5)^2=4x^2-20x+25'))],
        r'\((2x-5)^2\)')


def u_1_1446(g):
    return en(
        [li('Bryt ut 5, som delar både 5 och 45', mt(r'5x^2-45=5(x^2-9)')),
         li(KONJ + r' med \(a=x\) och \(b=3\)', mt(r'x^2-9=(x-3)(x+3)')),
         li('Sätt ihop faktorerna', mt(r'5x^2-45=5(x-3)(x+3)'))],
        r'\(5(x-3)(x+3)\)')


def u_1_1447(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i alla tre termerna', mt(r'x^3-10x^2+25x'), mt(r'=x(x^2-10x+25)')),
         li(K2B + r' med \(a=x\) och \(b=5\)', p(r'\(25=5^2\) och \(2\cdot x\cdot5=10x\).'), mt(r'x^2-10x+25=(x-5)^2')),
         li('Sätt ihop faktorerna', mt(r'x^3-10x^2+25x=x(x-5)^2'))],
        r'\(x(x-5)^2\)',
        r'Bryt ut \(x\) först. Känner du igen uttrycket i parentesen?')


def u_1_1448(g):
    return en(
        [li(K2B + r' med \(a=x\) och \(b=3\)', mt(r'x^2-6x+9=(x-3)^2'), mt(r'(x-3)^2=0')),
         li(r'En kvadrat är noll bara om det som kvadreras är noll', *rader(r'x-3=0', r'x=3'),
            p(r'Båda faktorerna i \((x-3)(x-3)\) ger samma lösning. Ekvationen har en dubbelrot.')),
         li(r'Kontroll med \(x=3\)', mt(r'9-18+9=0'))],
        r'\(x=3\)')


def u_1_1449(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x\)', mt(r'6x^2-30x=0'),
            p(r'Delar du med \(x\) försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(6x\): 6 delar 6 och 30, och båda termerna har \(x\)', mt(r'6x(x-5)=0')),
         noll(('6x', '0'), ('x-5', '5')),
         li(r'Kontroll med \(x=5\)', mt(r'6\cdot25=150'), mt(r'30\cdot5=150'))],
        r'\(x=0\) eller \(x=5\)')


def u_1_1450(g):
    return en(
        [li(KONJ + r' med \(a=3x\) och \(b=2\)', mt(r'9x^2-4=(3x)^2-2^2'), mt(r'=(3x-2)(3x+2)')),
         li(NOLL, *rader(r'3x-2=0', r'x=\frac{2}{3}'), *rader(r'3x+2=0', r'x=-\frac{2}{3}')),
         li(r'Kontroll med \(x=\frac{2}{3}\)', mt(r'9\cdot\frac{4}{9}-4=0'))],
        r'\(x=-\dfrac23\) eller \(x=\dfrac23\)')


def u_1_1451(g):
    return en(
        [li(NST, p(r'Här är \(x_1=5\) och \(x_2=-3\).'), mt(r'x^2-2x-15=(x-5)\big(x-(-3)\big)'), mt(r'=(x-5)(x+3)')),
         li('Kontroll: multiplicera ut', mt(r'(x-5)(x+3)'), mt(r'=x^2+3x-5x-15'), mt(r'=x^2-2x-15'))],
        r'\((x-5)(x+3)\)',
        r'Varje nollställe \(x_1\) ger en faktor \(x-x_1\). Var noga med tecknet för det negativa nollstället.')


def u_1_1452(g):
    return en(
        [li(r'Vänsterledet är redan en produkt av \(2x-1\) och \(x+5\)', p('Produkten är noll när någon faktor är noll.')),
         li(NOLL, *rader(r'2x-1=0', r'x=\frac{1}{2}=0{,}5'), p(r'\(x+5=0\) ger \(x=-5\).')),
         li(r'Kontroll med \(x=0{,}5\)', mt(r'(2\cdot0{,}5-1)(0{,}5+5)=0\cdot5{,}5=0'))],
        r'\(x=0{,}5\) eller \(x=-5\)')


def u_1_1453(g):
    return en(
        [li(KONJ + r' med \(a=88\) och \(b=12\)', mt(r'88^2-12^2=(88-12)(88+12)'), mt(r'=76\cdot100')),
         li('Förkorta med 100', mt(r'\frac{76\cdot100}{100}=76'))],
        r'\(76\)')


def u_1_1454(g):
    return en(
        [li('Ett uttryck är fullständigt faktoriserat när ingen faktor kan delas upp mer',
            p('Pröva varje faktor: går det att bryta ut något, eller passar konjugat- eller kvadreringsreglerna?')),
         li(KONJ + r' och ' + K1B, p(r'\(x^2-9\) och \(x^2-1\) kan faktoriseras med konjugatregeln, och \(x^2+2x+1=(x+1)^2\).')),
         li(r'I \(4x(x+5)\) går ingen faktor att dela upp mer', p(r'\(x+5\) har ingen gemensam faktor och är ingen differens av kvadrater.'))],
        r'\(4x(x+5)\)')


def u_1_1455(g):
    return en(
        [li(r'Bestäm nollställena med ' + PQ, p(r'Här är \(p=7\) och \(q=12\):'), mt(r'x=-3{,}5\pm\sqrt{12{,}25-12}'),
            mt(r'x=-3{,}5\pm0{,}5'), p(r'\(x_1=-3\) och \(x_2=-4\).')),
         li(NST, mt(r'x^2+7x+12=(x+3)(x+4)')),
         li('Kontroll: multiplicera ut', mt(r'(x+3)(x+4)=x^2+4x+3x+12'), mt(r'=x^2+7x+12'))],
        r'\((x+3)(x+4)\)',
        r'Lös först ekvationen \(x^2+7x+12=0\). Varje nollställe ger en faktor.')


def u_1_1456(g):
    return en(
        [li(KONJ + r' med \(a=x^2\) och \(b=4\)', mt(r'x^4-16=(x^2)^2-4^2'), mt(r'=(x^2-4)(x^2+4)')),
         li(r'Samma regel en gång till, med \(a=x\) och \(b=2\)', mt(r'x^2-4=(x-2)(x+2)')),
         li(r'\(x^2+4\) kan inte faktoriseras', p(r'\(x^2+4\) är alltid positivt och har inga nollställen.')),
         li('Sätt ihop faktorerna', mt(r'x^4-16=(x^2+4)(x+2)(x-2)'))],
        r'\((x^2+4)(x+2)(x-2)\)')


def u_1_1457(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i alla tre termerna', mt(r'x(x^2-6x+9)=0')),
         li(K2B + r' med \(a=x\) och \(b=3\)', mt(r'x(x-3)^2=0')),
         noll(('x', '0'), ('x-3', '3')),
         li(r'Kontroll med \(x=3\)', mt(r'27-54+27=0'))],
        r'\(x=0\) eller \(x=3\)',
        r'Bryt ut \(x\). Känner du igen uttrycket som står kvar?')


def u_1_1458(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x+1\)', mt(r'(x+1)^2-4(x+1)=0'),
            p(r'Delar du med \(x+1\) försvinner lösningen \(x=-1\).')),
         li(r'Bryt ut den gemensamma faktorn \(x+1\)', mt(r'(x+1)\big((x+1)-4\big)=0'), mt(r'(x+1)(x-3)=0')),
         noll(('x+1', '-1'), ('x-3', '3')),
         li(r'Kontroll med \(x=3\)', mt(r'(3+1)^2=16'), mt(r'4\cdot(3+1)=16'))],
        r'\(x=-1\) eller \(x=3\)',
        r'Se \((x+1)\) som en enda faktor. Vad har båda leden gemensamt?')


def u_1_1459(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\). Stor kvadrat minus liten kvadrat', mt(r'A=x^2-2^2=x^2-4')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'x^2-4=(x-2)(x+2)')),
         li(r'Produkten är arean av en rektangel med sidorna \(x-2\) och \(x+2\) cm',
            p('Plattan har samma area som en sådan rektangel.'))],
        r'Arean är \((x-2)(x+2)\) cm².')


def u_1_1460(g):
    return en(
        [li(r'Gruppera termerna parvis och bryt ut ur varje par', mt(r'x^3-x^2=x^2(x-1)'), mt(r'-4x+4=-4(x-1)')),
         li(r'Båda paren har faktorn \(x-1\)', mt(r'x^2(x-1)-4(x-1)=0'), mt(r'(x-1)(x^2-4)=0')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'(x-1)(x-2)(x+2)=0')),
         noll(('x-1', '1'), ('x-2', '2'), ('x+2', '-2')),
         li(r'Kontroll med \(x=-2\)', mt(r'-8-4+8+4=0'))],
        r'\(x=-2\), \(x=1\) eller \(x=2\)',
        r'Bryt ut \(x^2\) ur de två första termerna och \(-4\) ur de två sista.')


def u_1_1461(g):
    return en(
        [li(r'Faktorn \(x-7\) betyder att \(x=7\) är ett nollställe', mt(r'7^2+7k-28=0')),
         li(r'Lös ut \(k\)', *rader(r'49+7k-28=0', r'7k=-21', r'k=-3')),
         li(r'Kontroll: \(x^2-3x-28\) har faktorn \(x-7\)', mt(r'(x-7)(x+4)'), mt(r'=x^2+4x-7x-28'), mt(r'=x^2-3x-28'))],
        r'\(k=-3\)',
        r'Om \(x-7\) är en faktor blir uttrycket 0 när \(x=7\).')


def u_1_1462(g):
    return en(
        [li(r'Bryt ut \(3x\): 3 delar 3, 12 och 15, och alla termer har \(x\)', mt(r'3x^3-12x^2-15x'),
            mt(r'=3x(x^2-4x-5)')),
         li(r'Nollställen till \(x^2-4x-5\) med ' + PQ, p(r'Här är \(p=-4\) och \(q=-5\):'), mt(r'x=2\pm\sqrt{4+5}'),
            mt(r'x=2\pm3'), p(r'\(x_1=5\) och \(x_2=-1\).')),
         li(NST, mt(r'x^2-4x-5=(x-5)(x+1)')),
         li('Sätt ihop faktorerna', mt(r'3x^3-12x^2-15x'), mt(r'=3x(x-5)(x+1)'))],
        r'\(3x(x-5)(x+1)\)')


def u_1_1463(g):
    return en(
        [li(r'Faktorisera: sök två tal med produkten \(-8\) och summan 2', p(r'\(4\cdot(-2)=-8\) och \(4+(-2)=2\).'),
            mt(r'n^2+2n-8=(n+4)(n-2)')),
         li('Ett primtal är bara delbart med 1 och sig självt',
            p(r'En produkt av två heltal är ett primtal bara om en faktor är \(1\) eller \(-1\).')),
         li(r'Pröva de fyra fallen', p(r'\(n-2=1\): \(n=3\) ger \(7\cdot1=7\), ett primtal.'),
            p(r'\(n+4=1\): \(n=-3\) ger \(1\cdot(-5)=-5\), inget primtal.'),
            p(r'\(n-2=-1\): \(n=1\) ger \(5\cdot(-1)=-5\), inget primtal.'),
            p(r'\(n+4=-1\): \(n=-5\) ger \((-1)\cdot(-7)=7\), ett primtal.'))],
        r'\(n=-5\) eller \(n=3\)')


def u_1_1464(g):
    return en(
        [li(KONJ + r' med \(a=x^2-4\) och \(b=x+2\)', mt(r'\big((x^2-4)-(x+2)\big)\cdot'), mt(r'\big((x^2-4)+(x+2)\big)=0'),
            mt(r'(x^2-x-6)(x^2+x-2)=0')),
         li(r'Nollställen till \(x^2-x-6\) med ' + PQ, mt(r'x=0{,}5\pm\sqrt{0{,}25+6}'), mt(r'x=0{,}5\pm2{,}5'),
            p(r'\(x=3\) eller \(x=-2\).')),
         li(r'Nollställen till \(x^2+x-2\) med pq-formeln', mt(r'x=-0{,}5\pm\sqrt{0{,}25+2}'), mt(r'x=-0{,}5\pm1{,}5'),
            p(r'\(x=1\) eller \(x=-2\).')),
         li(r'Nollproduktmetoden: \(-2\) är en lösning till båda faktorerna', p(r'Lösningarna är \(x=-2\), \(x=1\) och \(x=3\).')),
         li(r'Kontroll med \(x=3\)', mt(r'(9-4)^2-(3+2)^2=25-25=0'))],
        r'\(x=-2\), \(x=1\) eller \(x=3\)',
        r'Se uttrycket som \(a^2-b^2\). Vad är \(a\) och vad är \(b\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
