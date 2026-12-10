r"""Påfyllnad Ma2 faktorisering, andra omgången (10 december 2026), omgång 28 i den löpande Ma2-påfyllnaden.

Området hade 82 kort efter omgång 27. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): bryta ut, konjugat- och kvadreringsreglerna baklänges, faktorn som saknas, faktorisera med nollställen ur en graf,
flera steg, nollproduktmetoden, felet att dela med \(x\), räkna smart, en rektangel med känd area, gruppering, substitution
med \(t=x^2\), ett tredjegradspolynom med givna nollställen och dubbelrot. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_FAKTORISERING_2_2026-12-10.md.

  python tools/bygg-ma2-faktorisering-2-2026-12-10.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, tt, tal  # noqa: E402

G = Omgang('faktorisering', 1, K2ABC, 'ma2 faktorisering 2 2026-12-10')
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


def lika(f, g):
    for x in (-2.3, -0.7, 0.4, 1.9, 3.1):
        assert abs(f(x) - g(x)) < 1e-9, (x, f(x), g(x))


def noll(f, *rotter):
    for r in rotter:
        assert abs(f(r)) < 1e-9, (r, f(r))


def fig_parabel():
    f = lambda x: x * x + x - 12  # noqa: E731
    Pl = Plot(-6, 5, -14, 10, W=380, H=300).axlar(xt=range(-6, 6), yt=range(-12, 11, 4), siffror=False)
    X, Y = Pl.X, Pl.Y
    # Siffrorna vid nollställena står ovanför axeln där kurvan inte går, och −12 utelämnas vid vertex.
    for v in range(-6, 6):
        if v and v not in (-4, 3):
            Pl.ut.append(tt(X(v), Y(0) + 18, tal(v), 13, halo=True))
    Pl.ut.append(tt(X(-4) + 7, Y(0) - 8, tal(-4), 13, 'start', halo=True))
    Pl.ut.append(tt(X(3) - 7, Y(0) - 8, tal(3), 13, 'end', halo=True))
    for v in (-8, -4, 4, 8):
        Pl.ut.append(tt(X(0) - 8, Y(v) + 4.5, tal(v), 13, 'end', halo=True))
    Pl.kurva(f, -5.3, 4.3, BLA)
    Pl.punkt(-4, 0, '', 0, 0)
    Pl.punkt(3, 0, '', 0, 0)
    return Pl.svg('Grafen till f(x) = x² + x − 12, som skär x-axeln i x = −4 och x = 3')


def bygg():
    # ================================================================== nivå 1
    lika(lambda x: 8 * x - 12, lambda x: 4 * (2 * x - 3))
    UT(FS, 1, p(r'Faktorisera \(8x-12\).'),
       [li(r'Den största gemensamma faktorn i \(8x\) och \(12\) är 4', mt(r'8x-12=4\cdot2x-4\cdot3')),
        li(BRYT, mt(r'4\cdot2x-4\cdot3=4(2x-3)'))],
       r'\(4(2x-3)\)', 'Vilket är det största tal som delar både 8 och 12? Det är inte 2.', svar='4(2x-3)')

    lika(lambda x: 3 * x * x + x, lambda x: x * (3 * x + 1))
    UT(FS, 1, p(r'Faktorisera \(3x^2+x\).'),
       [li(r'Båda termerna innehåller \(x\). Den andra termen är \(x=x\cdot1\)', mt(r'3x^2+x=x\cdot3x+x\cdot1')),
        li(BRYT, mt(r'x\cdot3x+x\cdot1=x(3x+1)'))],
       r'\(x(3x+1)\)', r'När du bryter ut x ur termen x blir det 1 kvar, inte 0.', svar='x(3x+1)')

    UT(FS, 1, p(r'Faktorisera \(10ab-15b\).'),
       [li(r'Den största gemensamma faktorn är \(5b\)', p(r'5 delar både 10 och 15, och båda termerna innehåller \(b\).')),
        li(BRYT, mt(r'10ab-15b=5b\cdot2a-5b\cdot3=5b(2a-3)'))],
       r'\(5b(2a-3)\)', 'Vilket tal och vilken bokstav finns i båda termerna?', svar='5b(2a-3)')

    UT(FS, 1, p(r'Faktorisera \(4x^2-1\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(4x^2=(2x)^2\) och \(1=1^2\)', mt(r'4x^2-1=(2x)^2-1^2')),
        li(BAK, mt(r'(2x)^2-1^2=(2x+1)(2x-1)'))],
       r'\((2x+1)(2x-1)\)', r'Vilket uttryck har kvadraten \(4x^2\)? Talet 1 är också en kvadrat.', svar='(2x-1)(2x+1)')

    UT(FS, 1, p(r'Faktorisera \(x^2-8x+16\).'),
       [li(r'Första och sista termen är kvadrater: \(x^2\) och \(16=4^2\)', p(r'Mittentermen är \(2\cdot x\cdot4=8x\), med minustecken.')),
        li(KV2, mt(r'x^2-8x+16=(x-4)^2'))],
       r'\((x-4)^2\)', r'Vilket tal har kvadraten 16? Mittentermen är negativ.', svar='(x-4)^2')

    UT(FS, 1, p(r'Faktorisera \(81-x^2\).'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(81=9^2\)', mt(r'81-x^2=9^2-x^2')),
        li(BAK, mt(r'9^2-x^2=(9+x)(9-x)'))],
       r'\((9+x)(9-x)\)', 'Vilket tal har kvadraten 81? Ordningen i uttrycket spelar roll för tecknen.', svar='(9-x)(9+x)')

    K(FE, 1, p(r'Lös ekvationen \((x-6)(x+1)=0\).'),
      [li(NOLL, mt(r'x-6=0\quad\text{eller}\quad x+1=0')),
       li('Lös varje ekvation', mt(r'x=6\quad\text{eller}\quad x=-1'))],
      r'\(x=6\) eller \(x=-1\)', 'När är produkten noll? Lös en ekvation för varje faktor.', [6, -1], mangd='x', formaga=('procedur', 'begrepp'))

    K(FE, 1, p(r'Lös ekvationen \(x^2=11x\).'),
      [li('Samla allt i vänsterledet', mt(r'x^2-11x=0')),
       li(BRYT, mt(r'x(x-11)=0')),
       li(NOLL, mt(r'x=0\quad\text{eller}\quad x=11'))],
      r'\(x=0\) eller \(x=11\)', 'Flytta 11x till vänster led så att högerledet blir 0. Bryt sedan ut x.', [0, 11], mangd='x')

    K(FE, 1, p(r'Lös ekvationen \(x^2-64=0\) med konjugatregeln.'),
      [li(BAK, mt(r'x^2-64=x^2-8^2=(x+8)(x-8)')),
       li(NOLL, mt(r'x+8=0\quad\text{eller}\quad x-8=0\quad\Rightarrow\quad x=-8\ \text{eller}\ x=8'))],
      r'\(x=-8\) eller \(x=8\)', r'Skriv 64 som en kvadrat. Faktorisera och sätt varje faktor lika med noll.', [-8, 8], mangd='x')

    r = r'\((x+3)^2\)'
    K(FS, 1, p(r'Vilket uttryck är \(x^2+6x+9\) faktoriserat?'),
      [li(KV1, p(r'\(x^2\) och \(9=3^2\) är kvadrater, och mittentermen är \(2\cdot x\cdot3=6x\).') + mt(r'x^2+6x+9=(x+3)^2'))],
      r, 'Är första och sista termen kvadrater? Stämmer mittentermen?', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\((x+3)(x-3)\)', r'\((x+3)(x-3)=x^2-9\). Det ger ingen \(x\)-term.'),
           (r'\((x+9)^2\)', r'\((x+9)^2=x^2+18x+81\). Talet i parentesen ska ha kvadraten 9.'),
           (r, None),
           (r'\(x(x+6)+9\)', 'Det är inte en produkt, eftersom 9 läggs till efter multiplikationen.')])

    UT(FS, 1, p(r'Vilken faktor ska stå i den tomma parentesen? \[x^2-25=(x-5)(\quad)\]'),
       [li(BAK, mt(r'x^2-25=x^2-5^2=(x-5)(x+5)')),
        li('Kontroll genom att multiplicera', mt(r'(x-5)(x+5)=x^2+5x-5x-25=x^2-25'))],
       r'Den saknade faktorn är \(x+5\).', r'Vilket tal har kvadraten 25? I konjugatregeln är tecknen olika i de två parenteserna.',
       svar='x+5', fmt='uttryck', formaga=('begrepp', 'procedur'))

    K(FS, 1, p(r'Beräkna \(75^2-25^2\) utan räknare med hjälp av konjugatregeln.'),
      [li(BAK, mt(r'75^2-25^2=(75+25)(75-25)')),
       li('Räkna', mt(r'100\cdot50=5000'))],
      r'\(75^2-25^2=5000\)', 'Summan av talen blir ett jämnt hundratal.', 5000)

    # ================================================================== nivå 2
    lika(lambda x: 9 * x * x + 30 * x + 25, lambda x: (3 * x + 5) ** 2)
    UT(FS, 2, p(r'Faktorisera \(9x^2+30x+25\).'),
       [li(r'Första och sista termen är kvadrater: \(9x^2=(3x)^2\) och \(25=5^2\)', p(r'Mittentermen är \(2\cdot3x\cdot5=30x\).')),
        li(KV1, mt(r'9x^2+30x+25=(3x+5)^2'))],
       r'\((3x+5)^2\)', r'Vilket uttryck har kvadraten \(9x^2\)? Stämmer mittentermen?', svar='(3x+5)^2')

    lika(lambda x: 2 * x ** 3 - 50 * x, lambda x: 2 * x * (x - 5) * (x + 5))
    UT(FS, 2, p(r'Faktorisera \(2x^3-50x\) så långt som möjligt.'),
       [li(BRYT, mt(r'2x^3-50x=2x(x^2-25)')),
        li(BAK, mt(r'2x(x^2-25)=2x(x+5)(x-5)'))],
       r'\(2x(x+5)(x-5)\)', 'Bryt ut både ett tal och x. Kan uttrycket i parentesen faktoriseras?', svar='2x(x-5)(x+5)')

    UT(FS, 2, p(r'Faktorisera \(x^2y-xy^2\).'),
       [li(r'Båda termerna innehåller \(x\) och \(y\)', mt(r'x^2y-xy^2=xy\cdot x-xy\cdot y')),
        li(BRYT, mt(r'xy\cdot x-xy\cdot y=xy(x-y)'))],
       r'\(xy(x-y)\)', 'Vilka bokstäver finns i båda termerna, och hur många gånger?', svar='xy(x-y)')

    K(FE, 2, p(r'Lös ekvationen \(x^2+14x+49=0\) genom att faktorisera vänsterledet.'),
      [li(KV1, mt(r'x^2+14x+49=(x+7)^2')),
       li(NOLL, p(r'\((x+7)(x+7)=0\) när \(x+7=0\).') + mt(r'x=-7')),
       li('Ekvationen har en dubbelrot', p(r'Båda faktorerna ger samma lösning.'))],
      r'\(x=-7\)', r'Är vänsterledet en kvadrat? Vilket tal har kvadraten 49?', -7)

    K(FE, 2, p(r'Lös ekvationen \(16x^2=25\) genom att faktorisera.'),
      [li('Samla allt i vänsterledet', mt(r'16x^2-25=0')),
       li(BAK, mt(r'(4x)^2-5^2=(4x+5)(4x-5)=0')),
       li(NOLL, mt(r'x=-\frac54=-1{,}25\quad\text{eller}\quad x=\frac54=1{,}25'))],
      r'\(x=-1{,}25\) eller \(x=1{,}25\)', r'Skriv om så att högerledet är 0. Vilka uttryck har kvadraterna 16x² och 25?', [-1.25, 1.25], mangd='x')

    K(FE, 2, p(r'Lös ekvationen \(4x^2+20x=0\).'),
      [li(BRYT, mt(r'4x^2+20x=4x(x+5)=0')),
       li(NOLL, mt(r'4x=0\quad\text{eller}\quad x+5=0\quad\Rightarrow\quad x=0\ \text{eller}\ x=-5'))],
      r'\(x=0\) eller \(x=-5\)', 'Vilken är den största gemensamma faktorn i de två termerna?', [0, -5], mangd='x')

    f = lambda x: x * x + x - 12  # noqa: E731
    noll(f, -4, 3)
    UT(FS, 2, p(r'Figuren visar grafen till \(f(x)=x^2+x-12\).') + fig_parabel()
       + p(r'Skriv \(f(x)\) som en produkt av två faktorer med hjälp av grafen.'),
       [li(r'Läs av nollställena där grafen skär \(x\)-axeln', p(r'\(x_1=-4\) och \(x_2=3\).')),
        li(NST, mt(r'f(x)=(x-(-4))(x-3)=(x+4)(x-3)')),
        li('Kontroll genom att multiplicera', mt(r'(x+4)(x-3)=x^2-3x+4x-12=x^2+x-12'))],
       r'\(f(x)=(x+4)(x-3)\)', r'Var skär grafen x-axeln? Varje nollställe ger en faktor.', svar='(x+4)(x-3)', formaga=('begrepp', 'procedur'))

    lika(lambda x: 2 * x * x - 8 * x + 8, lambda x: 2 * (x - 2) ** 2)
    UT(FS, 2, p(r'Faktorisera \(2x^2-8x+8\) så långt som möjligt.'),
       [li(BRYT, mt(r'2x^2-8x+8=2(x^2-4x+4)')),
        li(KV2, mt(r'x^2-4x+4=(x-2)^2')),
        li('Sätt ihop faktorerna', mt(r'2(x-2)^2'))],
       r'\(2(x-2)^2\)', 'Bryt ut 2 först. Känner du igen det som står kvar?', svar='2(x-2)^2')

    K(FS, 2, p(r'Beräkna \(1001^2-999^2\) utan räknare.'),
      [li(BAK, mt(r'1001^2-999^2=(1001+999)(1001-999)')),
       li('Räkna', mt(r'2000\cdot2=4000'))],
      r'\(1001^2-999^2=4000\)', 'Skriv skillnaden mellan kvadraterna som en produkt.', 4000)

    r = r'Lösningen \(x=0\) försvinner.'
    K(FE, 2, p(r'Kim löser ekvationen \(x^2=5x\) genom att dela båda leden med \(x\) och får svaret \(x=5\). Vilket påstående stämmer?'),
      [li('Samla allt i vänsterledet och bryt ut', mt(r'x^2-5x=x(x-5)=0')),
       li(NOLL, mt(r'x=0\quad\text{eller}\quad x=5')),
       li(r'Därför blir det fel att dela med \(x\)', p(r'Man får inte dela med 0. När Kim delar med \(x\) försvinner lösningen \(x=0\).'))],
      r, r'Pröva att sätta in x = 0 i ekvationen.', r, fmt='text', formaga=('resonemang', 'begrepp'),
      alt=[(r'Kim har gjort rätt. Ekvationen har bara lösningen \(x=5\).', r'\(x=0\) ger \(0=0\), så \(x=0\) är också en lösning.'),
           (r'Kim skulle ha fått \(x=-5\).', r'\(x=-5\) ger \(25=-25\), som inte stämmer.'),
           (r, None),
           (r'Ekvationen saknar lösning.', r'Både \(x=0\) och \(x=5\) stämmer när de sätts in.')])

    # ================================================================== nivå 3
    f = lambda x: x * x - x - 20  # noqa: E731
    noll(f, 5, -4)
    UT(FS, 3, p(r'Faktorisera \(x^2-x-20\).'),
       [li(r'Bestäm nollställena. ' + PQ, mt(r'x=0{,}5\pm\sqrt{0{,}25+20}=0{,}5\pm4{,}5') + p(r'\(x_1=5\) och \(x_2=-4\).')),
        li(NST, mt(r'x^2-x-20=(x-5)(x+4)')),
        li('Kontroll genom att multiplicera', mt(r'(x-5)(x+4)=x^2+4x-5x-20=x^2-x-20'))],
       r'\((x-5)(x+4)\)', r'Lös x² − x − 20 = 0 först. Varje nollställe ger en faktor.', svar='(x-5)(x+4)',
       formaga=('procedur', 'problemlösning'))

    lika(lambda x: 16 * x ** 4 - 1, lambda x: (4 * x * x + 1) * (2 * x + 1) * (2 * x - 1))
    UT(FS, 3, p(r'Faktorisera \(16x^4-1\) så långt som möjligt.'),
       [li(r'Skriv som en skillnad mellan två kvadrater: \(16x^4=(4x^2)^2\)', mt(r'16x^4-1=(4x^2+1)(4x^2-1)')),
        li(BAK + r', en gång till', mt(r'4x^2-1=(2x+1)(2x-1)')),
        li(r'\(4x^2+1\) kan inte faktoriseras', p('Det är en summa av två kvadrater.') + mt(r'16x^4-1=(4x^2+1)(2x+1)(2x-1)'))],
       r'\((4x^2+1)(2x+1)(2x-1)\)', r'Vilket uttryck har kvadraten 16x⁴? Använd konjugatregeln två gånger.', svar='(4x^2+1)(2x+1)(2x-1)')

    K(FE, 3, p(r'Lös ekvationen \(x^3=49x\).'),
      [li(r'Samla allt i vänsterledet. Dela inte med \(x\)', mt(r'x^3-49x=0')),
       li(BRYT, mt(r'x(x^2-49)=0')),
       li(BAK, mt(r'x(x+7)(x-7)=0')),
       li(NOLL, mt(r'x=0\quad\text{eller}\quad x=-7\quad\text{eller}\quad x=7'))],
      r'\(x=-7\), \(x=0\) eller \(x=7\)', 'Flytta 49x till vänster led och bryt ut x. Kan det som står kvar faktoriseras?', [-7, 0, 7], mangd='x',
      formaga=('procedur', 'problemlösning'))

    K(FE, 3, p(r'Lös ekvationen \(x(x-3)=2(x-3)\).'),
      [li(r'Samla allt i vänsterledet. Dela inte med \(x-3\)', mt(r'x(x-3)-2(x-3)=0')),
       li(r'Bryt ut den gemensamma faktorn \(x-3\)', mt(r'(x-3)(x-2)=0')),
       li(NOLL, mt(r'x=3\quad\text{eller}\quad x=2'))],
      r'\(x=2\) eller \(x=3\)', 'Båda leden innehåller faktorn (x − 3). Vad händer med en lösning om du delar med den?', [2, 3], mangd='x',
      formaga=('procedur', 'problemlösning'))

    lika(lambda x: x * x + 9 * x + 14, lambda x: (x + 2) * (x + 7))
    UT(FS, 3, p(r'En rektangel har arean \(x^2+9x+14\) cm². Den ena sidan är \(x+2\) cm. Bestäm ett uttryck för den andra sidan.'),
       [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', p(r'Arean ska skrivas som \((x+2)\) gånger något.')),
        li(r'Nollställen till \(x^2+9x+14\). ' + PQ, mt(r'x=-4{,}5\pm\sqrt{20{,}25-14}=-4{,}5\pm2{,}5') + p(r'\(x_1=-2\) och \(x_2=-7\).')),
        li(NST, mt(r'x^2+9x+14=(x+2)(x+7)')),
        li('Den andra sidan är den andra faktorn', mt(r'x+7'))],
       r'Den andra sidan är \(x+7\) cm.', r'Faktorisera arean. En av faktorerna ska vara x + 2.', svar='x+7', fmt='uttryck',
       formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    f = lambda x: x ** 3 + 2 * x * x - 9 * x - 18  # noqa: E731
    noll(f, -3, -2, 3)
    K(FE, 4, p(r'Lös ekvationen \(x^3+2x^2-9x-18=0\) genom att faktorisera vänsterledet.'),
      [li('Gruppera termerna två och två och bryt ut', mt(r'x^2(x+2)-9(x+2)=0')),
       li(r'Bryt ut den gemensamma faktorn \(x+2\)', mt(r'(x+2)(x^2-9)=0')),
       li(BAK, mt(r'(x+2)(x+3)(x-3)=0')),
       li(NOLL, mt(r'x=-2\quad\text{eller}\quad x=-3\quad\text{eller}\quad x=3'))],
      r'\(x=-3\), \(x=-2\) eller \(x=3\)', r'Bryt ut x² ur de två första termerna och −9 ur de två sista.', [-3, -2, 3], mangd='x',
      formaga=('procedur', 'problemlösning'))

    noll(lambda x: x * x - x - 12, -3)
    K(FS, 4, p(r'Bestäm \(b\) så att \(x+3\) är en faktor i \(x^2+bx-12\).'),
      [li(r'Faktorn \(x+3\) betyder att \(x=-3\) är ett nollställe', mt(r'(-3)^2+b\cdot(-3)-12=0')),
       li(r'Lös ut \(b\)', mt(r'9-3b-12=0\quad\Rightarrow\quad -3b=3\quad\Rightarrow\quad b=-1')),
       li('Kontroll med faktorisering', mt(r'x^2-x-12=(x+3)(x-4)'))],
      r'\(b=-1\)', r'Om x + 3 är en faktor blir uttrycket 0 för ett visst x. Vilket?', -1, formaga=('problemlösning', 'procedur'))

    lika(lambda x: x ** 4 - 5 * x * x + 4, lambda x: (x - 1) * (x + 1) * (x - 2) * (x + 2))
    UT(FS, 4, p(r'Faktorisera \(x^4-5x^2+4\) så långt som möjligt.'),
       [li(r'Sätt \(t=x^2\)', mt(r'x^4-5x^2+4=t^2-5t+4')),
        li(r'Nollställen till \(t^2-5t+4\). ' + PQ, mt(r't=2{,}5\pm\sqrt{6{,}25-4}=2{,}5\pm1{,}5') + p(r'\(t_1=4\) och \(t_2=1\).')),
        li(NST, mt(r't^2-5t+4=(t-4)(t-1)=(x^2-4)(x^2-1)')),
        li(BAK + r', på båda faktorerna', mt(r'(x-2)(x+2)(x-1)(x+1)'))],
       r'\((x-2)(x+2)(x-1)(x+1)\)', r'Uttrycket innehåller bara x⁴ och x². Skriv x² = t så får du ett andragradsuttryck.',
       svar='(x-1)(x+1)(x-2)(x+2)', formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    a, b = 3, -10
    lika(lambda x: x ** 3 + a * x * x + b * x, lambda x: x * (x - 2) * (x + 5))
    q = K(FS, 5, p(r'Polynomet \(p(x)=x^3+ax^2+bx\) har nollställena \(x=2\) och \(x=-5\). Bestäm konstanterna \(a\) och \(b\).'),
          [li(BRYT, mt(r'p(x)=x(x^2+ax+b)') + p(r'Ett nollställe är \(x=0\). De givna nollställena är nollställen till \(x^2+ax+b\).')),
           li(NST, mt(r'x^2+ax+b=(x-2)(x+5)=x^2+3x-10')),
           li('Jämför koefficienterna', mt(r'a=3,\qquad b=-10')),
           li('Kontroll', mt(r'p(2)=8+12-20=0,\qquad p(-5)=-125+75+50=0'))],
          r'\(a=3\) och \(b=-10\)', 'Bryt ut x. Vilka faktorer måste andragradsuttrycket i parentesen ha?', [3, -10],
          formaga=('problemlösning', 'resonemang'))
    ordnad(q, [3, -10], ['a', 'b'])

    for k in (-12, 12):
        noll(lambda x: x * x + k * x + 36, -k / 2)
    K(FE, 5, p(r'Ekvationen \(x^2+kx+36=0\) har exakt en lösning. Bestäm alla möjliga värden på \(k\).'),
      [li(r'Exakt en lösning betyder en dubbelrot', p(r'Vänsterledet måste då kunna skrivas som en kvadrat \((x+c)^2\), som bara är noll för \(x=-c\).')),
       li(KV1, mt(r'(x+c)^2=x^2+2cx+c^2')),
       li('Jämför med ekvationen', mt(r'c^2=36\quad\Rightarrow\quad c=6\ \text{eller}\ c=-6') + mt(r'k=2c=12\quad\text{eller}\quad k=-12')),
       li('Kontroll', p(r'\(x^2+12x+36=(x+6)^2\) och \(x^2-12x+36=(x-6)^2\). Båda har en enda lösning.'))],
      r'\(k=-12\) eller \(k=12\)', 'När har en andragradsekvation bara en lösning? Vilken kvadrat har konstanttermen 36?', [-12, 12], mangd='k',
      formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
