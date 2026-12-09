r"""Påfyllnad Ma2 potensregler (9 december 2026), omgång 16 i den löpande Ma2-påfyllnaden.

Området hade 43 kort och bara 6 i delmomentet Negativa och rationella exponenter. Här läggs 32 handskrivna kort till
(nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): de tre grundlagarna, potens av produkt och kvot, negativa
exponenter, kvadratrot och kubikrot som potens, \(a^{m/n}\), vanliga fel (flerval), exponent ur \(2^n\) och \(9^4=3^n\),
bakterier som fördubblas, filer på en hårddisk, ljusets tid från solen, kub ur volymen, att jämföra \(2^{30}\), \(3^{20}\) och
\(5^{10}\), ett papper som viks och uttryck där \(2^x\) är känt. Alla svar räknas om här.
Logg: agent/MA2_POTENSREGLER_2026-12-09.md.

  python tools/bygg-ma2-potensregler-2026-12-09.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402

G = Omgang('potensregler', 2, K2ABC, 'ma2 potensregler 2026-12-09')
K = G.K
F, NR, BE = 'Förenkla med potensregler', 'Negativa och rationella exponenter', 'Bestämma exponenter och tillämpningar'
MUL = r'Potenslagen: \(a^m\cdot a^n=a^{m+n}\)'
DIV = r'Potenslagen: \(\frac{a^m}{a^n}=a^{m-n}\)'
POT = r'Potenslagen: \((a^m)^n=a^{m\cdot n}\)'
PROD = r'Potens av en produkt: \((ab)^n=a^n\cdot b^n\)'
KVOT = r'Potens av en kvot: \(\left(\frac ab\right)^n=\frac{a^n}{b^n}\)'
NEG = r'Negativ exponent: \(a^{-n}=\frac1{a^n}\)'
ROT = r'Rot som potens: \(a^{1/n}=\sqrt[n]{a}\)'
RAT = r'Rationell exponent: \(a^{m/n}=\left(\sqrt[n]{a}\right)^m\)'


def uttryck(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck')
    return q


def UT(*a, svar, **kw):
    return uttryck(K(*a, **kw), svar)


def bygg():
    # ================================================================== nivå 1
    UT(F, 1, p(r'Förenkla \(x^4\cdot x^6\).'),
       [li(MUL, p('Baserna är lika, så exponenterna adderas.')),
        li(r'Addera exponenterna: \(4+6\)', mt(r'x^4\cdot x^6=x^{4+6}=x^{10}'))],
       r'\(x^{10}\)', r'Båda faktorerna har basen \(x\). Ska exponenterna adderas eller multipliceras?', 'x^10', svar='x^10')

    UT(F, 1, p(r'Förenkla \(\dfrac{y^{12}}{y^3}\), där \(y\ne0\).'),
       [li(DIV, p('Baserna är lika, så nämnarens exponent dras från täljarens.')),
        li(r'Subtrahera exponenterna: \(12-3\)', mt(r'\frac{y^{12}}{y^3}=y^{12-3}=y^9'))],
       r'\(y^9\)', 'Vid division med samma bas ska exponenterna subtraheras, inte divideras.', 'y^9', svar='y^9')

    UT(F, 1, p(r'Förenkla \(\left(b^4\right)^3\).'),
       [li(POT, p(r'\(\left(b^4\right)^3=b^4\cdot b^4\cdot b^4\)')),
        li(r'Multiplicera exponenterna: \(4\cdot3\)', mt(r'\left(b^4\right)^3=b^{12}'))],
       r'\(b^{12}\)', r'En potens upphöjs till 3. Skriv ut \(b^4\cdot b^4\cdot b^4\) om du är osäker.', 'b^12', svar='b^12')

    r = r'\(\dfrac18\)'
    K(NR, 1, p(r'Vilket tal är lika med \(2^{-3}\)?'),
      [li(NEG, mt(r'2^{-3}=\frac1{2^3}')),
       li(r'Beräkna \(2^3=8\)', mt(r'2^{-3}=\frac18'))],
      r'\(2^{-3}=\dfrac18\)', 'En negativ exponent gör inte talet negativt. Vad betyder minustecknet i exponenten?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(-8\)', r'Minustecknet i exponenten gör inte talet negativt. Det betyder ett genom \(2^3\).'),
           (r'\(-6\)', r'Det är \(2\cdot(-3)\). En potens är upprepad multiplikation, inte bas gånger exponent.'),
           (r, None),
           (r'\(\dfrac16\)', r'Nämnaren ska vara \(2^3=8\), inte \(2\cdot3=6\).')])

    K(NR, 1, p(r'Beräkna \(36^{1/2}\).'),
      [li(ROT, mt(r'36^{1/2}=\sqrt{36}')),
       li(r'\(6^2=36\)', mt(r'\sqrt{36}=6'))],
      r'\(36^{1/2}=6\)', r'Exponenten \(\frac12\) betyder en rot. Vilken rot?', 6)

    UT(F, 1, p(r'Förenkla \(3x^2\cdot4x^5\).'),
       [li('Multiplicera talen för sig och potenserna för sig', mt(r'3\cdot4\cdot x^2\cdot x^5')),
        li(MUL, mt(r'12\cdot x^{2+5}=12x^7'))],
       r'\(12x^7\)', 'Multiplicera koefficienterna 3 och 4 för sig. Vad händer med exponenterna när potenserna multipliceras?',
       '12*x^7', svar='12*x^7')

    UT(F, 1, p(r'Förenkla \((2y)^3\).'),
       [li(PROD, mt(r'(2y)^3=2^3\cdot y^3')),
        li(r'Beräkna \(2^3=8\)', mt(r'(2y)^3=8y^3'))],
       r'\(8y^3\)', r'Både 2 och \(y\) står innanför parentesen. Vilka faktorer ska upphöjas till 3?', '8*y^3', svar='8*y^3')

    K(BE, 1, p(r'Bestäm \(n\) så att \(2^n=1\,024\).'),
      [li(r'Skriv 1 024 som en potens av 2: \(2^{10}=1\,024\)', p('Dubblera från 2: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1 024. Det är tio tvåor.')),
       li(r'Samma bas ger samma exponent', mt(r'2^n=2^{10}\quad\Rightarrow\quad n=10'))],
      r'\(n=10\)', 'Dubblera från 2 och räkna hur många gånger du multiplicerar med 2 innan du når 1 024.', 10)

    K(BE, 1, p(r'Antalet bakterier i en odling fördubblas varje timme. Efter \(t\) timmar finns \(500\cdot2^t\) bakterier. '
               'Hur många gånger fler bakterier finns det efter 15 timmar än efter 10 timmar?'),
      [li('Jämför antalen genom att dividera', mt(r'\frac{500\cdot2^{15}}{500\cdot2^{10}}=\frac{2^{15}}{2^{10}}')),
       li(DIV, mt(r'2^{15-10}=2^5=32'))],
      'Det finns 32 gånger fler bakterier.', '”Hur många gånger fler” betyder att antalen ska divideras. Vad händer med 500?', 32,
      formaga=('procedur', 'modellering'))

    r = r'\(x^7\)'
    K(F, 1, p(r'Vilket uttryck är lika med \(x^3\cdot x^4\)?'),
      [li(MUL, mt(r'x^3\cdot x^4=x^{3+4}=x^7')),
       li(r'Skriv ut faktorerna', mt(r'(x\cdot x\cdot x)\cdot(x\cdot x\cdot x\cdot x)=x^7'))],
      r'\(x^3\cdot x^4=x^7\)', r'Skriv ut alla \(x\) som multipliceras. Hur många blir det?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(x^{12}\)', r'Exponenterna har multiplicerats. Vid multiplikation med samma bas ska de adderas.'),
           (r'\(2x^7\)', r'Det finns ingen faktor 2. Exponenterna adderas, men inga \(x\) läggs ihop till \(2x\).'),
           (r, None),
           (r'\(x^{34}\)', 'Exponenterna har skrivits efter varandra. De ska adderas.')])

    K(NR, 1, p(r'Skriv \(10^{-2}\) som ett decimaltal.'),
      [li(NEG, mt(r'10^{-2}=\frac1{10^2}=\frac1{100}')),
       li('Skriv som decimaltal', mt(r'\frac1{100}=0{,}01'))],
      r'\(10^{-2}=0{,}01\)', r'Vad betyder minustecknet i exponenten? Skriv först som ett bråk.', 0.01)

    UT(F, 1, p(r'Förenkla \(\dfrac{15a^6}{5a^2}\), där \(a\ne0\).'),
       [li('Dividera talen för sig och potenserna för sig', mt(r'\frac{15}{5}\cdot\frac{a^6}{a^2}')),
        li(DIV, mt(r'3\cdot a^{6-2}=3a^4'))],
       r'\(3a^4\)', 'Dela 15 med 5 för sig. Vad händer med exponenterna när potenserna divideras?', '3*a^4', svar='3*a^4')

    # ================================================================== nivå 2
    UT(F, 2, p(r'Förenkla \(\left(x^2y^3\right)^4\).'),
       [li(PROD, mt(r'\left(x^2y^3\right)^4=\left(x^2\right)^4\cdot\left(y^3\right)^4')),
        li(POT, mt(r'x^{2\cdot4}\cdot y^{3\cdot4}=x^8y^{12}'))],
       r'\(x^8y^{12}\)', 'Varje faktor i parentesen ska upphöjas till 4. Vad händer med en exponent som upphöjs?', 'x^8*y^12', svar='x^8*y^12')

    UT(F, 2, p(r'Förenkla \(\dfrac{x^3\cdot x^7}{\left(x^2\right)^3}\), där \(x\ne0\).'),
       [li(MUL + ' i täljaren', mt(r'x^3\cdot x^7=x^{10}')),
        li(POT + ' i nämnaren', mt(r'\left(x^2\right)^3=x^6')),
        li(DIV, mt(r'\frac{x^{10}}{x^6}=x^4'))],
       r'\(x^4\)', 'Förenkla täljaren och nämnaren var för sig först. Dividera sedan.', 'x^4', svar='x^4')

    UT(NR, 2, p(r'Förenkla \(\dfrac{6x^{-2}}{2x^3}\), där \(x\ne0\). Skriv svaret utan negativa exponenter.'),
       [li(DIV, mt(r'\frac62\cdot x^{-2-3}=3x^{-5}')),
        li(NEG, mt(r'3x^{-5}=\frac{3}{x^5}'))],
       r'\(\dfrac{3}{x^5}\)', r'Subtrahera exponenterna: \(-2-3\). Hur skriver man en negativ exponent som ett bråk?', '3/x^5', svar='3/x^5')

    K(NR, 2, p(r'Beräkna \(27^{2/3}\).'),
      [li(RAT, mt(r'27^{2/3}=\left(\sqrt[3]{27}\right)^2')),
       li(r'\(3^3=27\), så \(\sqrt[3]{27}=3\)', mt(r'27^{2/3}=3^2=9'))],
      r'\(27^{2/3}=9\)', r'Nämnaren 3 i exponenten betyder kubikrot. Ta roten först och kvadrera sedan.', 9)

    K(NR, 2, p(r'Beräkna \(16^{-1/2}\).'),
      [li(NEG, mt(r'16^{-1/2}=\frac1{16^{1/2}}')),
       li(ROT, mt(r'\frac1{\sqrt{16}}=\frac14=0{,}25'))],
      r'\(16^{-1/2}=\dfrac14\)', r'Ta hand om minustecknet och \(\frac12\) var för sig. Vad betyder vart och ett?', 0.25)

    K(BE, 2, p(r'Bestäm \(n\) så att \(9^4=3^n\).'),
      [li(r'Skriv 9 som en potens av 3: \(9=3^2\)', mt(r'9^4=\left(3^2\right)^4')),
       li(POT, mt(r'\left(3^2\right)^4=3^8\quad\Rightarrow\quad n=8'))],
      r'\(n=8\)', 'Skriv vänsterledet med basen 3. Vilken potens av 3 är 9?', 8)

    K(BE, 2, p(r'En hårddisk rymmer \(2^{40}\) byte. En film tar \(2^{25}\) byte. Hur många filmer får plats på hårddisken?'),
      [li('Antalet filmer är kvoten', mt(r'\frac{2^{40}}{2^{25}}')),
       li(DIV, mt(r'2^{40-25}=2^{15}=32\,768'))],
      'Det får plats 32 768 filmer.', 'Dela hårddiskens storlek med filmens storlek. Använd en potenslag innan du räknar ut talet.', 2 ** 15,
      mr=True, formaga=('procedur', 'modellering'))

    UT(F, 2, p(r'Förenkla \(\left(\dfrac{2a^3}{b}\right)^2\), där \(b\ne0\).'),
       [li(KVOT, mt(r'\left(\frac{2a^3}{b}\right)^2=\frac{\left(2a^3\right)^2}{b^2}')),
        li(PROD, mt(r'\left(2a^3\right)^2=2^2\cdot a^{3\cdot2}=4a^6')),
        li('Sätt ihop', mt(r'\frac{4a^6}{b^2}'))],
       r'\(\dfrac{4a^6}{b^2}\)', 'Både täljaren och nämnaren ska kvadreras. Glöm inte att kvadrera talet 2.', '4*a^6/b^2', svar='4*a^6/b^2')

    K(BE, 2, p(r'Avståndet mellan jorden och solen är cirka \(1{,}5\cdot10^{11}\) m. Ljuset färdas \(3\cdot10^8\) m på en sekund. '
               'Hur många sekunder tar det för ljuset att nå jorden från solen?'),
      [li(r'Tiden är sträckan delad med sträckan per sekund', mt(r'\frac{1{,}5\cdot10^{11}}{3\cdot10^8}')),
       li(r'Dela talen för sig och tiopotenserna för sig: \(\frac{10^m}{10^n}=10^{m-n}\)', mt(r'\frac{1{,}5}{3}\cdot10^{11-8}=0{,}5\cdot10^3=500'))],
      'Det tar cirka 500 s.', 'Dela 1,5 med 3 för sig och tiopotenserna för sig.', 500, enhet='s', formaga=('procedur', 'modellering'))

    r = r'\(x^{1/3}\)'
    K(NR, 2, p(r'Vilket uttryck är lika med \(\sqrt[3]{x}\), där \(x\gt0\)?'),
      [li(ROT, p(r'Kubikroten är potensen med exponenten \(\frac13\).')),
       li(r'Kontroll: \(\left(x^{1/3}\right)^3=x^{1/3\cdot3}=x^1=x\)', p(r'Precis som \(\left(\sqrt[3]{x}\right)^3=x\).'))],
      r'\(\sqrt[3]{x}=x^{1/3}\)', 'Vad ska du upphöja till 3 för att få x? Vilken exponent ger då 1 när den multipliceras med 3?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(x^3\)', r'\(x^3\) är \(x\cdot x\cdot x\). Roten går åt andra hållet.'),
           (r'\(x^{-3}\)', r'\(x^{-3}=\frac1{x^3}\). En negativ exponent är inte en rot.'),
           (r, None),
           (r'\(3x\)', r'\(3x\) är tre gånger \(x\). En rot är ingen multiplikation med 3.')])

    # ================================================================== nivå 3
    UT(NR, 3, p(r'Förenkla \(\dfrac{\left(2x^{-1}y^2\right)^3}{4x^{-5}y}\), där \(x\ne0\) och \(y\ne0\).'),
       [li(r'Potens av en produkt och potens av en potens: \((ab)^n=a^nb^n\), \((a^m)^n=a^{mn}\)', mt(r'\left(2x^{-1}y^2\right)^3=8x^{-3}y^6')),
        li(DIV, mt(r'\frac{8x^{-3}y^6}{4x^{-5}y}=2x^{-3-(-5)}y^{6-1}')),
        li(r'Räkna ut exponenterna: \(-3+5=2\)', mt(r'2x^2y^5'))],
       r'\(2x^2y^5\)', 'Upphöj varje faktor i täljaren till 3 först. Var försiktig när du subtraherar en negativ exponent.', '2*x^2*y^5',
       svar='2*x^2*y^5')

    K(BE, 3, p(r'Bestäm \(n\) så att \(\dfrac{2^n\cdot4^3}{8}=2^{10}\).'),
      [li(r'Skriv alla tal som potenser av 2: \(4=2^2\) och \(8=2^3\)', mt(r'\frac{2^n\cdot\left(2^2\right)^3}{2^3}=\frac{2^n\cdot2^6}{2^3}')),
       li(r'Potenslagarna: \(a^m\cdot a^n=a^{m+n}\) och \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'2^{n+6-3}=2^{n+3}')),
       li('Samma bas ger samma exponent', al(r'n+3=10', r'n=7'))],
      r'\(n=7\)', 'Skriv 4 och 8 som potenser av 2. Förenkla vänsterledet till en enda potens av 2.', 7)

    UT(BE, 3, p(r'En kub har volymen \(125a^9\) cm³, där \(a\gt0\). Bestäm ett uttryck för kubens sida.'),
       [li(r'Kubens volym: \(V=s^3\)', mt(r's^3=125a^9')),
        li(r'Dra kubikroten. ' + POT, mt(r's=\sqrt[3]{125}\cdot\left(a^9\right)^{1/3}=5a^3')),
        li(r'Kontroll: \(\left(5a^3\right)^3\)', mt(r'125a^9'))],
       r'Sidan är \(5a^3\) cm.', r'Vilket uttryck ska upphöjas till 3 för att ge \(125a^9\)? Ta talet och potensen var för sig.', '5*a^3',
       svar='5*a^3', formaga=('procedur', 'problemlösning'))

    K(NR, 3, p(r'Beräkna \(\left(\dfrac{8}{27}\right)^{-2/3}\).'),
      [li(NEG, mt(r'\left(\frac{8}{27}\right)^{-2/3}=\left(\frac{27}{8}\right)^{2/3}')),
       li(RAT, mt(r'\left(\sqrt[3]{\frac{27}{8}}\right)^2=\left(\frac32\right)^2=\frac94=2{,}25'))],
      r'\(\dfrac94=2{,}25\)', r'En negativ exponent på ett bråk vänder på bråket. Ta sedan kubikroten och kvadrera.', 2.25)
    assert Fr(27, 8) ** 2 == Fr(9, 4) ** 3

    r = r'\(3^{20}\)'
    K(BE, 3, p(r'Vilket av talen \(2^{30}\), \(3^{20}\) och \(5^{10}\) är störst?'),
      [li(r'Skriv alla med exponenten 10. ' + POT, al(r'2^{30}=\left(2^3\right)^{10}=8^{10}', r'3^{20}=\left(3^2\right)^{10}=9^{10}', r'5^{10}')),
       li('Samma exponent: störst bas ger störst tal', p(r'\(9\gt8\gt5\), så \(3^{20}\) är störst.'))],
      r'\(3^{20}\) är störst.', 'Talen har olika baser och exponenter. Kan du skriva om dem så att de får samma exponent?', r, fmt='text',
      formaga=('resonemang', 'problemlösning'),
      alt=[(r'\(2^{30}\)', r'Exponenten 30 är störst, men basen är liten. \(2^{30}=8^{10}\) och \(3^{20}=9^{10}\).'),
           (r, None),
           (r'\(5^{10}\)', r'Basen 5 är störst, men exponenten är liten. \(5^{10}\) är minst av de tre.'),
           ('De är lika stora.', r'\(2\cdot30\), \(3\cdot20\) och \(5\cdot10\) är lika, men potenser beräknas inte som bas gånger exponent.')])
    assert 3 ** 20 > 2 ** 30 > 5 ** 10

    # ================================================================== nivå 4
    K(BE, 4, p(r'Lös ekvationen \(25^x=125^{x-1}\).'),
      [li(r'Skriv båda leden med basen 5: \(25=5^2\) och \(125=5^3\)', mt(r'\left(5^2\right)^x=\left(5^3\right)^{x-1}')),
       li(POT, mt(r'5^{2x}=5^{3x-3}')),
       li('Samma bas ger samma exponent', al(r'2x=3x-3', r'x=3')),
       li(r'Kontroll: \(25^3=5^6\) och \(125^2=5^6\)', p('Båda leden är lika.'))],
      r'\(x=3\)', 'Skriv 25 och 125 som potenser av samma bas. Sätt sedan exponenterna lika.', 3, formaga=('procedur', 'problemlösning'))

    UT(NR, 4, p(r'Förenkla \(\dfrac{\sqrt[3]{x^2}\cdot\sqrt{x^3}}{x^{1/6}}\), där \(x\gt0\).'),
       [li(RAT, al(r'\sqrt[3]{x^2}=x^{2/3}', r'\sqrt{x^3}=x^{3/2}')),
        li(r'Potenslagarna: \(a^m\cdot a^n=a^{m+n}\) och \(\frac{a^m}{a^n}=a^{m-n}\)', mt(r'x^{2/3}\cdot x^{3/2}\cdot x^{-1/6}') + p('Exponenten blir') + mt(r'\frac23+\frac32-\frac16')),
        li(r'Gemensam nämnare 6: \(\frac46+\frac96-\frac16=\frac{12}6\)', mt(r'x^{12/6}=x^2'))],
       r'\(x^2\)', 'Skriv rötterna som potenser med bråk i exponenten. Använd gemensam nämnare när du adderar exponenterna.', 'x^2',
       svar='x^2')
    assert Fr(2, 3) + Fr(3, 2) - Fr(1, 6) == 2

    n30 = next(n for n in range(40) if 0.1 * 2 ** n > 100_000)
    K(BE, 4, p(r'Ett papper är 0,1 mm tjockt. Varje gång det viks dubbelt fördubblas tjockleken, så efter \(n\) vikningar är det '
               r'\(0{,}1\cdot2^n\) mm tjockt. Hur många gånger skulle papperet behöva vikas för att bli tjockare än 100 m?'),
      [li(r'Samma enhet: \(100\text{ m}=100\,000\text{ mm}\)', mt(r'0{,}1\cdot2^n\gt100\,000\quad\Rightarrow\quad2^n\gt1\,000\,000')),
       li(r'Uppskatta med \(2^{10}=1\,024\approx10^3\). ' + POT, mt(r'2^{20}=\left(2^{10}\right)^2\approx10^6')),
       li(r'Kontroll: \(2^{19}\) och \(2^{20}\)', mt(r'2^{19}=524\,288\lt10^6,\qquad2^{20}=1\,048\,576\gt10^6'))],
      'Papperet skulle behöva vikas 20 gånger.', r'Gör om 100 m till mm. Hur många gånger ska 2 multipliceras för att passera en miljon? \(2^{10}\) är nästan 1 000.',
      n30, mr=True, formaga=('problemlösning', 'modellering'))
    assert n30 == 20

    # ================================================================== nivå 5
    K(BE, 5, p(r'Det gäller att \(2^x=5\). Bestäm värdet av \(4^x+2^{x+3}\).'),
      [li(r'Skriv \(4^x\) med basen 2. ' + POT, mt(r'4^x=\left(2^2\right)^x=\left(2^x\right)^2=5^2=25')),
       li(MUL, mt(r'2^{x+3}=2^x\cdot2^3=5\cdot8=40')),
       li('Addera', mt(r'25+40=65'))],
      r'Värdet är 65.', r'Du behöver inte bestämma \(x\). Skriv båda termerna med hjälp av \(2^x\).', 65, formaga=('problemlösning', 'resonemang'))

    UT(BE, 5, p(r'Beräkna \(\dfrac{2^{50}+2^{48}}{2^{48}-2^{46}}\) exakt.'),
       [li(r'Bryt ut \(2^{46}\) i täljare och nämnare. ' + MUL, al(r'2^{50}+2^{48}=2^{46}\left(2^4+2^2\right)=2^{46}\cdot20',
                                                                     r'2^{48}-2^{46}=2^{46}\left(2^2-1\right)=2^{46}\cdot3')),
        li(r'Förkorta med \(2^{46}\)', mt(r'\frac{2^{46}\cdot20}{2^{46}\cdot3}=\frac{20}{3}'))],
       r'\(\dfrac{20}{3}\)', 'Talen är för stora att räkna ut. Bryt ut den minsta potensen av 2 ur både täljaren och nämnaren.', '20/3',
       svar='20/3', formaga=('problemlösning', 'resonemang'))
    assert Fr(2 ** 50 + 2 ** 48, 2 ** 48 - 2 ** 46) == Fr(20, 3)
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
