r"""Kvalitetslyft fas 5, Ma2c: avstandsformeln_mittpunktsformeln, första delen 3.05–3.358 (27 uppgifter, 2026-12-22).

Förut:
- Facit var oftast stycken utan rubriker. Ekvationer stod som \((1+x_B)/2=4\Rightarrow x_B=7\) och
  \(\Delta x=6,\qquad\Delta y=8\).
- Formeln stod sällan utskriven.

Nu:
- Varje facit har ett steg vars rubrik visar formeln: ”Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)” eller
  ”Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)”.
- Förflyttningen i \(x\)-led och \(y\)-led står på egna rader.
- När mittpunktsformeln används baklänges får varje koordinat ett eget steg.
- Ledtrådarna har \(x\) och \(y\) i matematikläge. Ledtrådar som gav siffrorna (3.128) eller var allmänna
  (3.174, 3.183) är omskrivna.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-avstand-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'avstandsformeln_mittpunktsformeln'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MP = r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)'
LT_AV = r'Skillnaderna i \(x\)-led och \(y\)-led är kateter i en rätvinklig triangel.'
LT_MP = r'Ta medelvärdet av \(x\)-koordinaterna och av \(y\)-koordinaterna.'


def forfl(fran, till, dx, dy):
    return li(rf'Förflyttningen från \({fran}\) till \({till}\)', mt(rf'\Delta x={dx}'), mt(rf'\Delta y={dy}'))


def bakl(a, m, xa, ya, xm, ym, xb, yb, namn='B'):
    """Mittpunktsformeln baklänges: given ändpunkt a och mittpunkt m."""
    return [li(MP, p(rf'Med \({a}\) och \({namn}=(x_{namn},y_{namn})\) ska mittpunkten bli \({m}\).')),
            li(rf'\(x\)-led: \(\dfrac{{{xa}+x_{namn}}}{{2}}={xm}\)', mt(rf'{xa}+x_{namn}={2 * xm}'), mt(rf'x_{namn}={xb}')),
            li(rf'\(y\)-led: \(\dfrac{{{ya}+y_{namn}}}{{2}}={ym}\)', mt(rf'{ya}+y_{namn}={2 * ym}'), mt(rf'y_{namn}={yb}'))]


def u_3_05(g):
    a = [li(MP, mt(r'x_M=\frac{-4+2}{2}=-1'), mt(r'y_M=\frac{2+10}{2}=6'))]
    b = [forfl('A', 'B', '2-(-4)=6', '10-2=8'),
         li(AV, mt(r'AB=\sqrt{6^2+8^2}'), mt(r'AB=\sqrt{100}=10'))]
    return delf(g, (a, r'\(M=(-1,6)\).', LT_MP), (b, '10 längdenheter.', LT_AV))


def u_3_06(g):
    return enkel([li(r'\(P\) ligger på \(x\)-axeln: \(P=(p,0)\)'),
                  li(r'Avståndsformeln utan rottecken: \(PA^2\) och \(PB^2\)', mt(r'PA^2=(p+2)^2+(0-5)^2'),
                     mt(r'PA^2=p^2+4p+29'), mt(r'PB^2=(p-6)^2+(0-1)^2'), mt(r'PB^2=p^2-12p+37')),
                  li(r'Lika avstånd ger lika kvadrerade avstånd: \(PA^2=PB^2\)', mt(r'p^2+4p+29=p^2-12p+37')),
                  li(r'\(p^2\) finns i båda leden och tar ut varandra', mt(r'16p=8'), mt(r'p=\frac12'))],
                 r'\(P=\left(\frac12,0\right)\).')


def u_3_19(g):
    return enkel(bakl('A=(1,-2)', '(4,3)', 1, -2, 4, 3, 7, 8), r'\(B=(7,8)\).',
                 ledtrad='Använd mittpunktsformeln baklänges, en koordinat i taget.')


def u_3_24(g):
    return enkel([li(r'Medelpunkten \(M\) är diameterns mittpunkt', mt(r'x_M=\frac{-3+5}{2}=1'),
                     mt(r'y_M=\frac{4+(-2)}{2}=1')),
                  li(r'Diameterns längd: \(AB=\sqrt{(5-(-3))^2+(-2-4)^2}\)', mt(r'AB=\sqrt{8^2+(-6)^2}'),
                     mt(r'AB=\sqrt{100}=10')),
                  li(r'Radien är halva diametern: \(r=\dfrac{AB}{2}\)', mt(r'r=\frac{10}{2}=5'))],
                 r'Medelpunkt \((1,1)\), radie 5.')


def u_3_38(g):
    return enkel([forfl('A', 'B', '4-(-2)=6', '-5-3=-8'),
                  li(AV, mt(r'AB=\sqrt{6^2+(-8)^2}'), mt(r'AB=\sqrt{100}=10'))],
                 r'\(AB=10\) längdenheter.', ledtrad=LT_AV)


def u_3_50(g):
    return enkel(bakl('A=(-2,4)', '(3,-1)', -2, 4, 3, -1, 8, -6), r'\(B=(8,-6)\).')


def u_3_64(g):
    return enkel([li(r'Mittpunkten \(M\) på \(BC\) med mittpunktsformeln', mt(r'x_M=\frac{-1+13}{2}=6'),
                     mt(r'y_M=\frac{-5+3}{2}=-1')),
                  forfl('A=(-5,7)', 'M=(6,-1)', '6-(-5)=11', '-1-7=-8'),
                  li(r'Avståndsformeln: \(AM=\sqrt{\Delta x^2+\Delta y^2}\)', mt(r'AM=\sqrt{11^2+(-8)^2}'),
                     mt(r'AM=\sqrt{121+64}'), mt(r'AM=\sqrt{185}\approx13{,}6'))],
                 r'Medianens längd är \(\sqrt{185}\approx13{,}6\) längdenheter.',
                 ledtrad=r'Bestäm först mittpunkten på \(BC\). Medianen går från \(A\) till den punkten.')


def u_3_75(g):
    return enkel([li(MP, mt(r'x_M=\frac{-6+2}{2}=-2'), mt(r'y_M=\frac{4+(-8)}{2}=-2'))],
                 r'\((-2,-2)\).', ledtrad=LT_MP)


def u_3_84(g):
    return enkel(bakl('A=(-2,5)', '(4,1)', -2, 5, 4, 1, 10, -3), r'\(B=(10,-3)\).',
                 ledtrad=r'Om \(M\) är mittpunkt är \(x_M\) medelvärdet av \(x_A\) och \(x_B\). Detsamma gäller i '
                         r'\(y\)-led.')


def u_3_85(g):
    return enkel([li(r'En rätvinklig triangel med kateterna \(|x|\) och \(|y|\)',
                     p(r'Punkten \((x,y)\), origo och punkten \((x,0)\) bildar en rätvinklig triangel. Den vågräta '
                       r'kateten är \(|x|\) och den lodräta \(|y|\).')),
                  li(r'Pythagoras sats: \(d^2=|x|^2+|y|^2\)',
                     p('Kvadraten på ett tal är lika med kvadraten på dess belopp.'), mt(r'd^2=x^2+y^2')),
                  li(r'Ett avstånd är positivt: \(d=\sqrt{x^2+y^2}\)')],
                 r'Avståndet till origo är \(d=\sqrt{x^2+y^2}\).',
                 ledtrad=r'Rita punkten och dess projektioner på axlarna. Då får du en rätvinklig triangel med '
                         r'kateterna \(|x|\) och \(|y|\).')


def u_3_128(g):
    return enkel([forfl('(-1,2)', '(5,10)', '5-(-1)=6', '10-2=8'),
                  li(AV, mt(r'd=\sqrt{6^2+8^2}'), mt(r'd=\sqrt{100}=10'))],
                 '10 m', ledtrad=r'Hur långt flyger fågeln i \(x\)-led och i \(y\)-led? Den raka sträckan är '
                                 r'hypotenusan.')


def u_3_134(g):
    return enkel([li(r'Avläs punkterna: \(A=(-3,5)\) och \(M=(2,1)\)')] + bakl('A=(-3,5)', '(2,1)', -3, 5, 2, 1, 7, -3),
                 r'\(B=(7,-3)\).')


def u_3_174(g):
    return enkel([li(MP, mt(r'M=\left(\frac{-4+6}{2},\frac{2+8}{2}\right)'), mt(r'M=(1,5)')),
                  li(r'Avståndsformeln: \(AM=\sqrt{(1-(-4))^2+(5-2)^2}\)', mt(r'AM=\sqrt{25+9}=\sqrt{34}')),
                  li(r'\(P\) ligger på \(y\)-axeln: \(P=(0,y)\)', p(r'Villkoret \(PM=\sqrt{34}\) ger i kvadrat'),
                     mt(r'(0-1)^2+(y-5)^2=34'), mt(r'1+(y-5)^2=34'), mt(r'(y-5)^2=33')),
                  li(r'Två lösningar: \(y-5=\pm\sqrt{33}\)', mt(r'y=5+\sqrt{33}'), mt(r'y=5-\sqrt{33}'))],
                 r'\(P=(0,5+\sqrt{33})\) eller \(P=(0,5-\sqrt{33})\).',
                 ledtrad=r'Bestäm först \(M\) och avståndet \(AM\). Skriv sedan \(P=(0,y)\) och ställ upp villkoret '
                         r'\(PM=AM\).')


def u_3_175(g):
    a = [li(MP, mt(r'x_M=\frac{-2+4}{2}=1'), mt(r'y_M=\frac{-1+7}{2}=3'))]
    b = [forfl('A', 'B', '4-(-2)=6', '7-(-1)=8'),
         li(AV, mt(r'AB=\sqrt{6^2+8^2}'), mt(r'AB=\sqrt{36+64}'), mt(r'AB=\sqrt{100}=10'))]
    return delf(g, (a, r'\(M=(1,3)\).', LT_MP), (b, r'\(AB=10\).', LT_AV))


def u_3_183(g):
    return enkel([li(r'Avståndsformeln i kvadrat: \(PA^2=(p+3)^2+(4-1)^2\)', mt(r'PA^2=(p+3)^2+9'),
                     mt(r'PA^2=p^2+6p+18')),
                  li(r'På samma sätt: \(PB^2=(p-5)^2+(4-7)^2\)', mt(r'PB^2=(p-5)^2+9'), mt(r'PB^2=p^2-10p+34')),
                  li(r'Villkoret \(PA^2+PB^2=50\)', p('Lägg ihop de två uttrycken.'), mt(r'2p^2-4p+52=50'),
                     mt(r'2p^2-4p+2=0')),
                  li(r'Kvadreringsregeln: \(p^2-2p+1=(p-1)^2\)', p(r'Dela först med \(2\).'), mt(r'p^2-2p+1=0'),
                     mt(r'(p-1)^2=0'), mt(r'p=1'))],
                 r'Det enda möjliga värdet är \(p=1\).',
                 ledtrad=r'Skriv \(PA^2\) och \(PB^2\) med avståndsformeln utan rottecken och sätt in dem i villkoret.')


def u_3_201(g):
    a = bakl('B=(7,-1)', '(2,5)', 7, -1, 2, 5, -3, 11, namn='A')
    b = [li(r'\(M\) ligger mitt på \(AB\), så \(AB=2\cdot MB\)'),
         forfl('M=(2,5)', 'B=(7,-1)', '7-2=5', '-1-5=-6'),
         li(r'Avståndsformeln: \(MB=\sqrt{\Delta x^2+\Delta y^2}\)', mt(r'MB=\sqrt{5^2+(-6)^2}'), mt(r'MB=\sqrt{61}')),
         li(r'Hela sträckan: \(AB=2\cdot MB\)', mt(r'AB=2\sqrt{61}'))]
    return delf(g, (a, r'\(A=(-3,11)\).', 'Använd mittpunktsformeln baklänges, en koordinat i taget.'),
                (b, r'\(AB=2\sqrt{61}\).', r'Hur lång är \(MB\) jämfört med \(AB\)?'))


def u_3_263(g):
    return enkel([li(MP, mt(r'x_M=\frac{2+8}{2}=5'), mt(r'y_M=\frac{4+10}{2}=7'))], r'\((5,7)\).')


def u_3_264(g):
    return enkel([forfl('A', 'B', '4-1=3', '6-2=4'),
                  li(AV, mt(r'AB=\sqrt{3^2+4^2}'), mt(r'AB=\sqrt{25}=5'))],
                 '5 längdenheter.', ledtrad=LT_AV)


def u_3_265(g):
    return enkel(bakl('A=(1,2)', '(3,5)', 1, 2, 3, 5, 5, 8), r'\(B=(5,8)\).')


def u_3_266(g):
    return enkel([forfl('A', 'B', '4-(-2)=6', '9-1=8'),
                  li(r'Pythagoras sats: \(AB^2=\Delta x^2+\Delta y^2\)', mt(r'AB^2=6^2+8^2=100'), mt(r'AB=10'))],
                 '10 längdenheter.',
                 ledtrad=r'Beräkna först skillnaden i \(x\)-led och \(y\)-led. Använd sedan Pythagoras sats.')


def u_3_296(g):
    return enkel([li(r'Samma \(y\)-koordinat: avståndet är skillnaden i \(x\)', mt(r'AB=7-1=6'))],
                 '6 längdenheter')


def u_3_317(g):
    return enkel([li(r'Sträckan är vågrät: \(AB=x_B-x_A\)', mt(r'AB=5-(-2)'), mt(r'AB=7'))],
                 '7 längdenheter', ledtrad=r'Punkterna har samma \(y\)-koordinat.')


def u_3_326(g):
    return enkel([li(r'Elins fel: hon har adderat \(\Delta x\) och \(\Delta y\)',
                     p('Summan är vägen längs rutnätet, inte det raka avståndet.')),
                  li('Förflyttningarna är kateter', mt(r'\Delta x=5-2=3'), mt(r'\Delta y=3-(-1)=4')),
                  li(r'Avståndet är hypotenusan: \(d=\sqrt{\Delta x^2+\Delta y^2}\)', mt(r'd=\sqrt{3^2+4^2}'),
                     mt(r'd=\sqrt{25}=5'))],
                 r'\(5\) längdenheter. Elin adderade kateterna i stället för att använda Pythagoras sats.')


def u_3_341(g):
    return enkel([li(r'Lyktan hänger i linans mittpunkt: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)',
                     mt(r'x=\frac{-3+7}{2}=2'), mt(r'y=\frac{8+2}{2}=5'))],
                 r'\((2,5)\)', ledtrad=LT_MP)


def u_3_342(g):
    return enkel([forfl('(-2,-3)', '(7,9)', '7-(-2)=9', '9-(-3)=12'),
                  li(AV, mt(r'd=\sqrt{9^2+12^2}'), mt(r'd=\sqrt{81+144}'), mt(r'd=\sqrt{225}=15'))],
                 '15 m', ledtrad=r'Räkna hur långt det är i \(x\)-led och i \(y\)-led. Sträckan är hypotenusan.')


def u_3_343(g):
    return enkel([li(r'Trädet \(M\) är mittpunkt på hennes väg från \(A\) till slutpunkten \(B\)'),
                  forfl('A=(1,1)', 'M=(4,3)', '4-1=3', '3-1=2'),
                  li(r'Samma förflyttning från \(M\) ger \(B\)', mt(r'x_B=4+3=7'), mt(r'y_B=3+2=5')),
                  li(r'Kontroll med mittpunktsformeln: \(\left(\dfrac{1+7}{2},\dfrac{1+5}{2}\right)=(4,3)\)')],
                 r'\((7,5)\)',
                 ledtrad=r'Trädet är mittpunkt på hennes väg. Hur långt går hon i \(x\)-led och \(y\)-led fram till '
                         r'trädet?')


def u_3_358(g):
    return enkel([li(r'Sträckan är vågrät, eftersom båda punkterna har \(y=2\)', p(r'Avståndet är skillnaden i '
                                                                                    r'\(x\)-led.'),
                     mt(r'b-(-3)=8'), mt(r'b+3=8')),
                  li(r'Lös ut \(b\)', mt(r'b=5'))],
                 r'\(b=5\)', ledtrad=r'Hur långt till höger om \(x=-3\) ligger \(B\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
