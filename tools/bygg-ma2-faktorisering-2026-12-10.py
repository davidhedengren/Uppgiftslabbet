r"""Påfyllnad Ma2 faktorisering (10 december 2026), omgång 27 i den löpande Ma2-påfyllnaden.

Området hade 50 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): bryta ut
den största gemensamma faktorn, konjugatregeln och kvadreringsreglerna baklänges, faktorisera i flera steg, faktorisera med
nollställen, nollproduktmetoden, räkna smart med konjugatregeln, areamodeller (rektangel och platta med hål), ett polynom av
tredje graden och för vilka heltal ett uttryck blir ett primtal. Inga svar upprepar ett annat kort i området.
Användaren vill ha två omgångar på området (2026-12-10). Logg: agent/MA2_FAKTORISERING_2026-12-10.md.

  python tools/bygg-ma2-faktorisering-2026-12-10.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, tt, BLA, ORA, INK  # noqa: E402

G = Omgang('faktorisering', 1, K2ABC, 'ma2 faktorisering 2026-12-10')
K = G.K
FS, FE = 'Faktorisera i flera steg', 'Faktorisering för ekvationslösning'
BRYT = r'Bryt ut den största gemensamma faktorn: \(ab+ac=a(b+c)\)'
BAK = r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)'
KV1 = r'Kvadreringsregeln baklänges: \(a^2+2ab+b^2=(a+b)^2\)'
KV2 = r'Kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)'
NOLL = r'Nollproduktmetoden: \(A\cdot B=0\) om \(A=0\) eller \(B=0\)'
NST = r'Faktorisering med nollställen: \(x^2+px+q=(x-x_1)(x-x_2)\)'
PQ = r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)'


def UT(*a, svar, fmt='faktoriserat', **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat=fmt)
    return q


def poly(koef, x):
    return sum(c * x ** i for i, c in enumerate(reversed(koef)))


def lika(f, g):
    for x in (-2.3, -0.7, 0.4, 1.9, 3.1):
        assert abs(f(x) - g(x)) < 1e-9, (x, f(x), g(x))


def fig_rektangel():
    b = (f'<rect x="60" y="40" width="250" height="110" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>'
         + tt(185, 101, 'Arean är x² + 3x', 16, bold=True)
         + tt(46, 101, 'x', 16, 'end', INK, italic=True, halo=True)
         + tt(185, 172, '?', 17, 'middle', ORA, bold=True, halo=True))
    return svg(370, 190, b, 'En rektangel med höjden x och arean x² + 3x. Längden är okänd.')


def fig_platta():
    b = (f'<rect x="70" y="25" width="190" height="190" fill="#dbe9f4" stroke="{BLA}" stroke-width="2"/>'
         + f'<rect x="200" y="25" width="60" height="60" fill="#fff" stroke="{BLA}" stroke-width="2" stroke-dasharray="6 4"/>'
         + tt(165, 237, 'x', 16, 'middle', INK, italic=True, halo=True)
         + tt(56, 125, 'x', 16, 'end', INK, italic=True, halo=True)
         + tt(230, 104, '2', 15, 'middle', INK, halo=True)
         + tt(276, 60, '2', 15, 'start', INK, halo=True)
         + tt(140, 140, 'platta', 15, 'middle', BLA, bold=True, halo=True))
    return svg(330, 250, b, 'En kvadratisk platta med sidan x. I ena hörnet är en kvadrat med sidan 2 bortskuren.')


def bygg():
    # ================================================================== nivå 1
    lika(lambda x: 6 * x + 18, lambda x: 6 * (x + 3))
    UT(FS, 1, p(r'Faktorisera \(6x+18\).'),
       [li(r'Den största gemensamma faktorn i \(6x\) och \(18\) är 6', mt(r'6x+18=6\cdot x+6\cdot3')),
        li(BRYT, mt(r'6\cdot x+6\cdot3=6(x+3)'))],
       r'\(6(x+3)\)', 'Vilket är det största tal som både 6 och 18 är delbara med?', svar='6(x+3)')

    UT(FS, 1, p(r'Faktorisera \(x^2-5x\).'),
       [li(r'Båda termerna innehåller faktorn \(x\)', mt(r'x^2-5x=x\cdot x-5\cdot x')),
        li(BRYT, mt(r'x\cdot x-5\cdot x=x(x-5)'))],
       r'\(x(x-5)\)', 'Vilken faktor finns i båda termerna?', svar='x(x-5)')

    lika(lambda a: 9 * a * a + 6 * a, lambda a: 3 * a * (3 * a + 2))
    UT(FS, 1, p(r'Bryt ut den största gemensamma faktorn ur \(9a^2+6a\).'),
       [li(r'Den största gemensamma faktorn är \(3a\)', p(r'3 är det största tal som delar både 9 och 6, och båda termerna innehåller \(a\).')),
        li(BRYT, mt(r'9a^2+6a=3a\cdot3a+3a\cdot2=3a(3a+2)')),
        li('Kontroll genom att multiplicera', mt(r'3a(3a+2)=9a^2+6a'))],
       r'\(3a(3a+2)\)', 'Leta efter både det största talet och den variabel som finns i båda termerna.', svar='3a(3a+2)')

    UT(FS, 1, p(r'Faktorisera \(x^2-49\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(49=7^2\)', mt(r'x^2-49=x^2-7^2')),
        li(BAK, mt(r'x^2-7^2=(x+7)(x-7)'))],
       r'\((x+7)(x-7)\)', r'Vilket tal har kvadraten 49?', svar='(x-7)(x+7)')

    UT(FS, 1, p(r'Faktorisera \(25-y^2\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(25=5^2\)', mt(r'25-y^2=5^2-y^2')),
        li(BAK, mt(r'5^2-y^2=(5+y)(5-y)'))],
       r'\((5+y)(5-y)\)', r'Här står kvadraten av ett tal först. Vilket tal har kvadraten 25?', svar='(5-y)(5+y)')

    UT(FS, 1, p(r'Faktorisera \(x^2+12x+36\) med en kvadreringsregel.'),
       [li(r'Första och sista termen är kvadrater: \(x^2\) och \(36=6^2\)', p(r'Mittentermen är \(2\cdot x\cdot6=12x\).')),
        li(KV1, mt(r'x^2+12x+36=(x+6)^2'))],
       r'\((x+6)^2\)', 'Vilket tal har kvadraten 36? Stämmer mittentermen med 2 gånger x gånger det talet?', svar='(x+6)^2')

    K(FE, 1, p(r'Lös ekvationen \(x(x+4)=0\).'),
      [li(NOLL, mt(r'x=0\quad\text{eller}\quad x+4=0')),
       li('Lös den andra ekvationen', mt(r'x=-4'))],
      r'\(x=0\) eller \(x=-4\)', 'En produkt är noll när någon av faktorerna är noll.', [0, -4], mangd='x', formaga=('procedur', 'begrepp'))

    K(FE, 1, p(r'Lös ekvationen \(x^2+9x=0\).'),
      [li(BRYT, mt(r'x^2+9x=x(x+9)')),
       li(NOLL, mt(r'x=0\quad\text{eller}\quad x+9=0\quad\Rightarrow\quad x=-9'))],
      r'\(x=0\) eller \(x=-9\)', r'Bryt ut x. När blir produkten noll?', [0, -9], mangd='x')

    K(FE, 1, p(r'Lös ekvationen \(x^2-100=0\) genom att faktorisera vänsterledet.'),
      [li(BAK, mt(r'x^2-100=x^2-10^2=(x+10)(x-10)')),
       li(NOLL, mt(r'x+10=0\quad\text{eller}\quad x-10=0\quad\Rightarrow\quad x=-10\ \text{eller}\ x=10'))],
      r'\(x=-10\) eller \(x=10\)', r'Skriv 100 som en kvadrat och använd konjugatregeln.', [-10, 10], mangd='x')

    r = r'\((x-4)(x+4)\)'
    K(FS, 1, p(r'Vilket uttryck är \(x^2-16\) faktoriserat?'),
      [li(BAK, mt(r'x^2-16=x^2-4^2=(x-4)(x+4)')),
       li('Kontroll genom att multiplicera', mt(r'(x-4)(x+4)=x^2+4x-4x-16=x^2-16'))],
      r, r'Skriv 16 som en kvadrat. Vilken regel ger en skillnad mellan två kvadrater?', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\((x-4)^2\)', r'\((x-4)^2=x^2-8x+16\). Det finns ingen \(x\)-term i \(x^2-16\), och konstanten har fel tecken.'),
           (r'\((x-8)(x+8)\)', r'\((x-8)(x+8)=x^2-64\). Talet i parentesen ska ha kvadraten 16, inte vara hälften av 16.'),
           (r, None),
           (r'\(x(x-16)\)', r'\(x(x-16)=x^2-16x\). Det blir en \(x\)-term i stället för konstanten \(-16\).')])

    UT(FS, 1, p(r'En rektangel har höjden \(x\) och arean \(x^2+3x\).') + fig_rektangel() + p('Bestäm ett uttryck för rektangelns längd.'),
       [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{höjd}\)', p(r'Arean ska skrivas som \(x\) gånger något.')),
        li(BRYT, mt(r'x^2+3x=x(x+3)')),
        li(r'Höjden är \(x\), så längden är den andra faktorn', mt(r'x+3'))],
       r'Längden är \(x+3\).', r'Skriv arean som en produkt där en av faktorerna är x.', svar='x+3', fmt='uttryck',
       formaga=('begrepp', 'procedur'))

    K(FS, 1, p(r'Beräkna \(102^2-98^2\) utan räknare med hjälp av konjugatregeln.'),
      [li(BAK, mt(r'102^2-98^2=(102+98)(102-98)')),
       li('Räkna', mt(r'200\cdot4=800'))],
      r'\(102^2-98^2=800\)', 'Skriv skillnaden mellan kvadraterna som en produkt. Summan och skillnaden av talen blir jämna tal.', 800)

    # ================================================================== nivå 2
    lika(lambda x: 4 * x * x - 20 * x + 25, lambda x: (2 * x - 5) ** 2)
    UT(FS, 2, p(r'Faktorisera \(4x^2-20x+25\).'),
       [li(r'Första och sista termen är kvadrater: \(4x^2=(2x)^2\) och \(25=5^2\)', p(r'Mittentermen är \(2\cdot2x\cdot5=20x\), med minustecken.')),
        li(KV2, mt(r'4x^2-20x+25=(2x-5)^2')),
        li('Kontroll genom att utveckla', mt(r'(2x-5)^2=4x^2-20x+25'))],
       r'\((2x-5)^2\)', r'Vilket uttryck har kvadraten \(4x^2\)? Kontrollera mittentermen.', svar='(2x-5)^2')

    lika(lambda x: 5 * x * x - 45, lambda x: 5 * (x - 3) * (x + 3))
    UT(FS, 2, p(r'Faktorisera \(5x^2-45\) så långt som möjligt.'),
       [li(BRYT, mt(r'5x^2-45=5(x^2-9)')),
        li(BAK, mt(r'5(x^2-9)=5(x+3)(x-3)'))],
       r'\(5(x+3)(x-3)\)', 'Bryt först ut ett tal. Kan det som står kvar i parentesen faktoriseras?', svar='5(x-3)(x+3)')

    lika(lambda x: x ** 3 - 10 * x * x + 25 * x, lambda x: x * (x - 5) ** 2)
    UT(FS, 2, p(r'Faktorisera \(x^3-10x^2+25x\) så långt som möjligt.'),
       [li(BRYT, mt(r'x^3-10x^2+25x=x(x^2-10x+25)')),
        li(KV2, mt(r'x^2-10x+25=(x-5)^2')),
        li('Sätt ihop faktorerna', mt(r'x(x-5)^2'))],
       r'\(x(x-5)^2\)', 'Bryt ut x först. Känner du igen uttrycket i parentesen?', svar='x(x-5)^2')

    K(FE, 2, p(r'Lös ekvationen \(x^2-6x+9=0\) genom att faktorisera vänsterledet.'),
      [li(KV2, mt(r'x^2-6x+9=(x-3)^2')),
       li(NOLL, p(r'\((x-3)(x-3)=0\) när \(x-3=0\).') + mt(r'x=3')),
       li('Ekvationen har en dubbelrot', p(r'Båda faktorerna ger samma lösning, \(x=3\).'))],
      r'\(x=3\)', 'Skriv vänsterledet som en kvadrat. När blir den noll?', 3)

    K(FE, 2, p(r'Lös ekvationen \(6x^2=30x\).'),
      [li(r'Samla alla termer i vänsterledet. Dela inte med \(x\), då försvinner lösningen \(x=0\)', mt(r'6x^2-30x=0')),
       li(BRYT, mt(r'6x(x-5)=0')),
       li(NOLL, mt(r'6x=0\quad\text{eller}\quad x-5=0\quad\Rightarrow\quad x=0\ \text{eller}\ x=5'))],
      r'\(x=0\) eller \(x=5\)', 'Flytta över allt till vänster led så att högerledet blir 0. Bryt sedan ut den gemensamma faktorn.',
      [0, 5], mangd='x', formaga=('procedur', 'begrepp'))

    K(FE, 2, p(r'Lös ekvationen \(9x^2-4=0\) genom att faktorisera vänsterledet.'),
      [li(BAK, mt(r'9x^2-4=(3x)^2-2^2=(3x+2)(3x-2)')),
       li(NOLL, mt(r'3x+2=0\quad\text{eller}\quad 3x-2=0')),
       li('Lös varje ekvation', mt(r'x=-\frac23\quad\text{eller}\quad x=\frac23'))],
      r'\(x=-\dfrac23\) eller \(x=\dfrac23\)', r'Vilket uttryck har kvadraten \(9x^2\)? Vilket tal har kvadraten 4?', [-2 / 3, 2 / 3], mangd='x')

    lika(lambda x: x * x - 2 * x - 15, lambda x: (x - 5) * (x + 3))
    UT(FS, 2, p(r'Polynomet \(x^2-2x-15\) har nollställena \(x=5\) och \(x=-3\). Skriv polynomet som en produkt av två faktorer.'),
       [li(NST, p(r'Här är \(x_1=5\) och \(x_2=-3\).') + mt(r'x^2-2x-15=(x-5)(x-(-3))=(x-5)(x+3)')),
        li('Kontroll genom att multiplicera', mt(r'(x-5)(x+3)=x^2+3x-5x-15=x^2-2x-15'))],
       r'\((x-5)(x+3)\)', r'Varje nollställe a ger en faktor (x − a). Var noga med tecknet för det negativa nollstället.', svar='(x-5)(x+3)')

    K(FE, 2, p(r'Lös ekvationen \((2x-1)(x+5)=0\).'),
      [li(NOLL, mt(r'2x-1=0\quad\text{eller}\quad x+5=0')),
       li('Lös varje ekvation', mt(r'x=\frac12=0{,}5\quad\text{eller}\quad x=-5'))],
      r'\(x=0{,}5\) eller \(x=-5\)', 'Sätt varje faktor lika med noll. Den första faktorn ger inte ett heltal.', [0.5, -5], mangd='x')

    K(FS, 2, p(r'Beräkna \(\dfrac{88^2-12^2}{100}\) utan räknare.'),
      [li(BAK, mt(r'88^2-12^2=(88+12)(88-12)=100\cdot76')),
       li('Förkorta med 100', mt(r'\frac{100\cdot76}{100}=76'))],
      r'\(76\)', 'Faktorisera täljaren med konjugatregeln. Vad blir summan av 88 och 12?', 76)

    r = r'\(4x(x+5)\)'
    K(FS, 2, p('Vilket av uttrycken är faktoriserat så långt som möjligt?'),
      [li(r'Ett uttryck är fullständigt faktoriserat när ingen faktor kan faktoriseras mer', p(r'Pröva varje faktor med att bryta ut och med konjugat- och kvadreringsreglerna.')),
       li(BAK, p(r'\(x^2-9\) och \(x^2-1\) kan faktoriseras med konjugatregeln, och \(x^2+2x+1=(x+1)^2\). '
                 r'I \(4x(x+5)\) går ingen faktor att dela upp mer.'))],
      r, 'Kan någon av parenteserna faktoriseras igen?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(2x(x^2-9)\)', r'\(x^2-9=(x+3)(x-3)\), så uttrycket kan faktoriseras mer.'),
           (r'\(3(x^2+2x+1)\)', r'\(x^2+2x+1=(x+1)^2\) enligt kvadreringsregeln.'),
           (r, None),
           (r'\((x^2-1)(x+2)\)', r'\(x^2-1=(x+1)(x-1)\), så den första faktorn kan delas upp.')])

    # ================================================================== nivå 3
    lika(lambda x: x * x + 7 * x + 12, lambda x: (x + 3) * (x + 4))
    UT(FS, 3, p(r'Faktorisera \(x^2+7x+12\).'),
       [li(r'Bestäm nollställena. ' + PQ, mt(r'x=-3{,}5\pm\sqrt{12{,}25-12}=-3{,}5\pm0{,}5') + p(r'\(x_1=-3\) och \(x_2=-4\).')),
        li(NST, mt(r'x^2+7x+12=(x+3)(x+4)')),
        li('Kontroll genom att multiplicera', mt(r'(x+3)(x+4)=x^2+7x+12'))],
       r'\((x+3)(x+4)\)', r'Lös ekvationen x² + 7x + 12 = 0 först. Varje nollställe ger en faktor.', svar='(x+3)(x+4)',
       formaga=('procedur', 'problemlösning'))

    lika(lambda x: x ** 4 - 16, lambda x: (x * x + 4) * (x + 2) * (x - 2))
    UT(FS, 3, p(r'Faktorisera \(x^4-16\) så långt som möjligt.'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(x^4=(x^2)^2\) och \(16=4^2\)', mt(r'x^4-16=(x^2+4)(x^2-4)')),
        li(BAK + r', en gång till', mt(r'x^2-4=(x+2)(x-2)')),
        li(r'\(x^2+4\) kan inte faktoriseras', p(r'\(x^2+4\) är en summa av två kvadrater och har inga nollställen.') + mt(r'x^4-16=(x^2+4)(x+2)(x-2)'))],
       r'\((x^2+4)(x+2)(x-2)\)', 'Använd konjugatregeln en gång. Kan någon av faktorerna faktoriseras igen?', svar='(x^2+4)(x+2)(x-2)')

    K(FE, 3, p(r'Lös ekvationen \(x^3-6x^2+9x=0\).'),
      [li(BRYT, mt(r'x(x^2-6x+9)=0')),
       li(KV2, mt(r'x(x-3)^2=0')),
       li(NOLL, mt(r'x=0\quad\text{eller}\quad x-3=0\quad\Rightarrow\quad x=3'))],
      r'\(x=0\) eller \(x=3\)', r'Bryt ut x. Känner du igen uttrycket som står kvar?', [0, 3], mangd='x', formaga=('procedur', 'problemlösning'))

    K(FE, 3, p(r'Lös ekvationen \((x+1)^2=4(x+1)\).'),
      [li(r'Samla allt i vänsterledet. Dela inte med \(x+1\), då försvinner en lösning', mt(r'(x+1)^2-4(x+1)=0')),
       li(r'Bryt ut den gemensamma faktorn \(x+1\)', mt(r'(x+1)\bigl((x+1)-4\bigr)=(x+1)(x-3)=0')),
       li(NOLL, mt(r'x+1=0\quad\text{eller}\quad x-3=0\quad\Rightarrow\quad x=-1\ \text{eller}\ x=3'))],
      r'\(x=-1\) eller \(x=3\)', 'Se (x + 1) som en enda faktor. Vad har båda termerna gemensamt?', [-1, 3], mangd='x',
      formaga=('procedur', 'problemlösning'))

    lika(lambda x: x * x - 4, lambda x: (x - 2) * (x + 2))
    UT(FS, 3, p(r'Ur en kvadratisk platta med sidan \(x\) cm skärs en kvadrat med sidan 2 cm bort.') + fig_platta()
       + p(r'Skriv plattans area som en produkt av två faktorer.'),
       [li(r'Kvadratens area: \(A=s^2\)', mt(r'A=x^2-2^2=x^2-4')),
        li(BAK, mt(r'x^2-4=(x+2)(x-2)')),
        li('Tolkning', p(r'Plattan har samma area som en rektangel med sidorna \(x+2\) och \(x-2\) cm.'))],
       r'Arean är \((x+2)(x-2)\) cm².', 'Skriv först arean som stor kvadrat minus liten kvadrat.', svar='(x-2)(x+2)',
       formaga=('modellering', 'procedur'))

    # ================================================================== nivå 4
    lika(lambda x: x ** 3 - x * x - 4 * x + 4, lambda x: (x - 1) * (x - 2) * (x + 2))
    K(FE, 4, p(r'Lös ekvationen \(x^3-x^2-4x+4=0\) genom att faktorisera vänsterledet.'),
      [li('Gruppera termerna två och två och bryt ut', mt(r'x^2(x-1)-4(x-1)=0')),
       li(r'Bryt ut den gemensamma faktorn \(x-1\)', mt(r'(x-1)(x^2-4)=0')),
       li(BAK, mt(r'(x-1)(x+2)(x-2)=0')),
       li(NOLL, mt(r'x=1\quad\text{eller}\quad x=-2\quad\text{eller}\quad x=2'))],
      r'\(x=-2\), \(x=1\) eller \(x=2\)', r'Bryt ut x² ur de två första termerna och −4 ur de två sista.', [-2, 1, 2], mangd='x',
      formaga=('procedur', 'problemlösning'))

    for k in (-3,):
        lika(lambda x: x * x + k * x - 28, lambda x: (x - 7) * (x + 4))
    K(FS, 4, p(r'Uttrycket \(x^2+kx-28\) har faktorn \(x-7\). Bestäm \(k\).'),
      [li(r'Faktorn \(x-7\) betyder att \(x=7\) är ett nollställe', mt(r'7^2+7k-28=0')),
       li(r'Lös ut \(k\)', mt(r'49+7k-28=0\quad\Rightarrow\quad 7k=-21\quad\Rightarrow\quad k=-3')),
       li('Kontroll med faktorisering', mt(r'x^2-3x-28=(x-7)(x+4)'))],
      r'\(k=-3\)', r'Om x − 7 är en faktor blir uttrycket 0 när x = 7.', -3, formaga=('problemlösning', 'procedur'))

    lika(lambda x: 3 * x ** 3 - 12 * x * x - 15 * x, lambda x: 3 * x * (x - 5) * (x + 1))
    UT(FS, 4, p(r'Faktorisera \(3x^3-12x^2-15x\) så långt som möjligt.'),
       [li(BRYT, mt(r'3x^3-12x^2-15x=3x(x^2-4x-5)')),
        li(r'Nollställen till \(x^2-4x-5\). ' + PQ, mt(r'x=2\pm\sqrt{4+5}=2\pm3') + p(r'\(x_1=5\) och \(x_2=-1\).')),
        li(NST, mt(r'x^2-4x-5=(x-5)(x+1)')),
        li('Sätt ihop faktorerna', mt(r'3x^3-12x^2-15x=3x(x-5)(x+1)'))],
       r'\(3x(x-5)(x+1)\)', 'Bryt ut den största gemensamma faktorn först. Faktorisera sedan andragradsuttrycket med hjälp av dess nollställen.',
       svar='3x(x-5)(x+1)', formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    prim = [n for n in range(-50, 51) if (v := n * n + 2 * n - 8) > 1 and all(v % d for d in range(2, int(v ** 0.5) + 1))]
    assert prim == [-5, 3], prim
    K(FS, 5, p(r'För vilka heltal \(n\) är \(n^2+2n-8\) ett primtal?'),
      [li(NST + r'. Nollställena är \(n=-4\) och \(n=2\)', mt(r'n^2+2n-8=(n+4)(n-2)')),
       li('Ett primtal har bara faktorerna 1 och talet självt', p(r'En produkt av två heltal är ett primtal bara om en faktor är \(1\) eller \(-1\). '
                                                                    r'Primtal är positiva, så båda faktorerna har samma tecken.')),
       li('Pröva de fyra fallen', p(r'\(n-2=1\): \(n=3\) ger \(7\cdot1=7\), ett primtal.')
          + p(r'\(n+4=1\): \(n=-3\) ger \(1\cdot(-5)=-5\), inget primtal.')
          + p(r'\(n-2=-1\): \(n=1\) ger \(5\cdot(-1)=-5\), inget primtal.')
          + p(r'\(n+4=-1\): \(n=-5\) ger \((-1)\cdot(-7)=7\), ett primtal.'))],
      r'\(n=-5\) eller \(n=3\)', 'Faktorisera uttrycket. När kan en produkt av två heltal vara ett primtal?', [-5, 3], mangd='n',
      formaga=('problemlösning', 'resonemang'))

    lika(lambda x: (x * x - 4) ** 2 - (x + 2) ** 2, lambda x: (x - 3) * (x + 2) ** 2 * (x - 1))
    K(FE, 5, p(r'Lös ekvationen \((x^2-4)^2-(x+2)^2=0\).'),
      [li(BAK + r', med \(a=x^2-4\) och \(b=x+2\)', mt(r'\bigl(x^2-4+x+2\bigr)\bigl(x^2-4-x-2\bigr)=(x^2+x-2)(x^2-x-6)=0')),
       li(r'Nollställen till \(x^2+x-2\). ' + PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+2}=-0{,}5\pm1{,}5') + p(r'\(x=1\) eller \(x=-2\).')),
       li(r'Nollställen till \(x^2-x-6\)', mt(r'x=0{,}5\pm\sqrt{0{,}25+6}=0{,}5\pm2{,}5') + p(r'\(x=3\) eller \(x=-2\).')),
       li(NOLL, p(r'Lösningarna är \(x=-2\), \(x=1\) och \(x=3\). Talet \(-2\) är en lösning till båda faktorerna.'))],
      r'\(x=-2\), \(x=1\) eller \(x=3\)', 'Se uttrycket som a² − b². Vad är a och vad är b?', [-2, 1, 3], mangd='x',
      formaga=('problemlösning', 'procedur'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
