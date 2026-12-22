r"""Kvalitetslyft fas 5, Ma2c: koordinatgeometri_problemlosning, första delen 3.12–3.205 (26 uppgifter, 2026-12-22).

Förut:
- Facit var stycken utan rubriker, ofta med \Rightarrow och \qquad på samma rad.
- Formeln stod sällan utskriven, och flera ledtrådar hade bokstäver och koordinater utan matematikläge.
- 3.195 och 3.205 hade en allmän ledtråd (”Översätt den geometriska egenskapen …”), och 3.112 gav både basen och
  höjden i ledtråden.

Nu:
- Numrerade steg med rubriker för just uppgiften. Avståndsformeln, mittpunktsformeln, Pythagoras sats och pq-formeln
  står utskrivna i rubrikerna där de används.
- En räkning per rad. Andragradsekvationerna (3.12, 3.53) löses med pq-formeln.
- Bevisuppgifterna (3.15, 3.28, 3.55) har ett steg för valet av koordinater och ett för slutsatsen.
- Figuren i facit till 3.112 står kvar.

Svaren och flervalsalternativen är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-koordgeo-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'koordinatgeometri_problemlosning'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MP = r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)'
PQ = r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
PYT = r'Pythagoras sats: \(a^2+b^2=c^2\)'
AREA = r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)'


def lika_avstand(punkt, pa, pb, pa2, pb2, ekv, losn, var):
    """P på en linje med samma avstånd till A och B: kvadrerade avstånd, förenkling, lösning."""
    return [li(rf'Punkten på linjen: \(P={punkt}\)'),
            li(r'Avståndsformeln utan rottecken: \(PA^2\) och \(PB^2\)', mt(rf'PA^2={pa}'), mt(rf'PA^2={pa2}'),
               mt(rf'PB^2={pb}'), mt(rf'PB^2={pb2}')),
            li(rf'Lika avstånd ger \(PA^2=PB^2\), och \({var}^2\) tar ut varandra', mt(ekv),
               *[mt(r) for r in losn])]


def u_3_12(g):
    return enkel([li(r'Rät vinkel vid \(P\) ger Pythagoras sats: \(AP^2+BP^2=AB^2\)'),
                  li(r'De kvadrerade sidorna med avståndsformeln', mt(r'AP^2=t^2+(t+1)^2'),
                     mt(r'BP^2=(t-6)^2+(t+1)^2'), mt(r'AB^2=6^2=36')),
                  li(r'Utveckla kvadraterna', mt(r'AP^2=2t^2+2t+1'), mt(r'BP^2=2t^2-10t+37')),
                  li(r'Sätt in i \(AP^2+BP^2=AB^2\)', mt(r'4t^2-8t+38=36'), mt(r'4t^2-8t+2=0')),
                  li(r'Dela med 4 för att få normalform', mt(r't^2-2t+\frac12=0')),
                  li(PQ, p(r'Ekvationen har formen \(t^2+pt+q=0\). Här är \(p=-2\) och \(q=\frac12\).')),
                  li(r'Sätt in p och q: \(-\frac p2=1\)', mt(r't=1\pm\sqrt{1-\frac12}'),
                     mt(r't=1\pm\frac{\sqrt2}{2}'), mt(r't_1=1-\frac{\sqrt2}{2}\approx0{,}29'),
                     mt(r't_2=1+\frac{\sqrt2}{2}\approx1{,}71'),
                     p(r'Båda värdena ger en punkt \(P\) som inte ligger på \(AB\), så båda duger.'))],
                 r'\(t=1-\frac{\sqrt2}{2}\) eller \(t=1+\frac{\sqrt2}{2}\).',
                 r'En rät vinkel vid \(P\) betyder att \(AB\) är hypotenusan. Ställ upp Pythagoras sats med '
                 r'avståndsformeln.')


def u_3_13(g):
    return enkel([li(r'Läs av hörnen i figuren', mt(r'A=(0,0)'), mt(r'B=(6,0)'), mt(r'C=(3,4)')),
                  li(r'Basen \(AB\) ligger på \(x\)-axeln', mt(r'b=6-0=6')),
                  li(r'Höjden är \(C\):s avstånd till \(x\)-axeln', mt(r'h=4')),
                  li(AREA, mt(r'A=\frac{6\cdot4}{2}=12'))],
                 '12 areaenheter.',
                 r'Använd sidan \(AB\) som bas. Höjden är det lodräta avståndet från \(C\) till \(AB\).')


def u_3_15(g):
    return enkel([li(r'Lägg den räta vinkeln i origo och kateterna längs axlarna',
                     p(r'Låt \(A=(0,0)\), \(B=(2b,0)\) och \(C=(0,2c)\). Hypotenusan är \(BC\). Faktorn 2 gör '
                       r'mittpunkten enkel.')),
                  li(MP, mt(r'M=\left(\frac{2b+0}{2},\frac{0+2c}{2}\right)'), mt(r'M=(b,c)')),
                  li(r'Kvadrerade avstånd från \(M=(b,c)\) till hörnen', mt(r'MA^2=b^2+c^2'),
                     mt(r'MB^2=(b-2b)^2+c^2=b^2+c^2'), mt(r'MC^2=b^2+(c-2c)^2=b^2+c^2')),
                  li(r'Samma kvadrat ger samma avstånd',
                     p(r'Avstånd är positiva, så \(MA=MB=MC=\sqrt{b^2+c^2}\). Resonemanget gäller alla '
                       r'rätvinkliga trianglar, eftersom \(b\) och \(c\) kan vara vilka positiva tal som helst.'))],
                 r'\(MA=MB=MC\).',
                 r'Placera den räta vinkeln i origo och kateterna längs koordinataxlarna. Kalla kateterna '
                 r'\(2b\) och \(2c\).')


def u_3_23(g):
    return enkel(lika_avstand('(t,t-1)', '(t-1)^2+(t-1-5)^2', '(t-7)^2+(t-1-1)^2', '2t^2-14t+37',
                              '2t^2-18t+53', r'2t^2-14t+37=2t^2-18t+53', ['4t=16', 't=4'], 't')
                 + [li(r'Koordinaterna för \(P\)', mt(r'P=(4,\ 4-1)=(4,\ 3)')),
                    li(AV, mt(r'PA=\sqrt{(4-1)^2+(3-5)^2}'), mt(r'PA=\sqrt{9+4}=\sqrt{13}'),
                       p(r'Kontroll: \(PB=\sqrt{(4-7)^2+(3-1)^2}=\sqrt{13}\).'))],
                 r'\(P=(4,3)\), och avståndet är \(\sqrt{13}\).',
                 r'Skriv \(P=(t,t-1)\). Jämför \(PA^2\) och \(PB^2\), så slipper du rottecken.')


def u_3_25(g):
    return enkel([li(r'Medianen från \(C\) går till mittpunkten på \(AB\)'),
                  li(MP, mt(r'M=\left(\frac{0+6}{2},\frac{0+0}{2}\right)=(3,0)')),
                  li(AV, mt(r'CM=\sqrt{(4-3)^2+(3-0)^2}'), mt(r'CM=\sqrt{1+9}=\sqrt{10}'))],
                 r'\(\sqrt{10}\).',
                 r'Medianen går till mittpunkten på \(AB\). Bestäm den punkten först.')


def u_3_28(g):
    return enkel([li(r'Diagonalerna är \(AC\) och \(BD\)'),
                  li(r'Mittpunkten på \(AC\) med mittpunktsformeln',
                     mt(r'M_{AC}=\left(\frac{0+a+b}{2},\frac{0+c}{2}\right)'),
                     mt(r'M_{AC}=\left(\frac{a+b}{2},\frac c2\right)')),
                  li(r'Mittpunkten på \(BD\) med mittpunktsformeln',
                     mt(r'M_{BD}=\left(\frac{a+b}{2},\frac{0+c}{2}\right)'),
                     mt(r'M_{BD}=\left(\frac{a+b}{2},\frac c2\right)')),
                  li(r'Samma mittpunkt betyder att diagonalerna halverar varandra',
                     p(r'Skärningspunkten ligger mitt på både \(AC\) och \(BD\).'))],
                 'Diagonalerna har samma mittpunkt och halverar därför varandra.',
                 r'Bestäm mittpunkten på \(AC\) och mittpunkten på \(BD\) och jämför dem.')


def u_3_39(g):
    a = [li(MP, mt(r'M_{AB}=\left(\frac{0+6}{2},\frac{0+0}{2}\right)=(3,0)')),
         li(r'\(AB\) är vågrät, så mittnormalen är lodrät', mt(r'x=3'))]
    b = [li(MP, mt(r'M_{AC}=\left(\frac{0+2}{2},\frac{0+4}{2}\right)=(1,2)')),
         li(r'Riktningskoefficienten för \(AC\): \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'k_{AC}=\frac{4-0}{2-0}=2')),
         li(r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)', mt(r'2\cdot k=-1'), mt(r'k=-\frac12')),
         li(r'Mittnormalen går genom \((1,2)\): \(y-y_1=k(x-x_1)\)', mt(r'y-2=-\frac12(x-1)'),
            mt(r'y=-\frac12x+\frac52'))]
    c = [li(r'Centrum ligger på båda mittnormalerna', mt(r'x=3'), mt(r'y=-\frac12\cdot3+\frac52=1')),
         li(r'Radien är avståndet från centrum \((3,1)\) till ett hörn', mt(r'r=\sqrt{(3-0)^2+(1-0)^2}'),
            mt(r'r=\sqrt{10}'), p(r'Kontroll med \(C\): \((2-3)^2+(4-1)^2=10\).'))]
    d = delf(g, (a, r'a) \(x=3\).'), (b, r'b) \(y=-\frac12x+\frac52\).'),
             (c, r'c) Centrum är \((3,1)\) och radien är \(\sqrt{10}\).'))
    d['ledtrad'] = p(r'Varje punkt på en mittnormal ligger lika långt från sträckans ändpunkter. Cirkelns centrum '
                     r'ligger på mittnormalerna till triangelns sidor.')
    return d


def u_3_45(g):
    a = [li(MP, mt(r'x_M=\frac{-2+4}{2}=1'), mt(r'y_M=\frac{-1+(-1)}{2}=-1'))]
    b = [li(r'\(C=(1,4)\) och \(M=(1,-1)\) har samma \(x\)-koordinat',
            p(r'Sträckan \(CM\) är lodrät, så längden är skillnaden i \(y\)-led.'), mt(r'CM=4-(-1)=5'))]
    d = delf(g, (a, r'a) \(M=(1,-1)\).'), (b, r'b) \(CM=5\).'))
    d['ledtrad'] = p(r'Bestäm först mittpunkten på \(AB\). Jämför sedan koordinaterna för \(C\) och \(M\).')
    return d


def u_3_53(g):
    return enkel([li(r'Kalla \(B=(x,y)\) och bestäm mittpunkten med mittpunktsformeln',
                     mt(r'M=\left(\frac{2+x}{2},\frac{-1+y}{2}\right)')),
                  li(r'\(M\) ligger på \(y=x\): koordinaterna är lika', mt(r'\frac{-1+y}{2}=\frac{2+x}{2}'),
                     mt(r'-1+y=2+x'), mt(r'y=x+3')),
                  li(r'\(AB=10\) med avståndsformeln: \(AB^2=100\)', mt(r'(x-2)^2+(y+1)^2=100')),
                  li(r'Sätt in \(y=x+3\) och utveckla', mt(r'(x-2)^2+(x+4)^2=100'), mt(r'2x^2+4x+20=100'),
                     mt(r'x^2+2x-40=0')),
                  li(PQ, p(r'Ekvationen har formen \(x^2+px+q=0\). Här är \(p=2\) och \(q=-40\).')),
                  li(r'Sätt in p och q: \(-\frac p2=-1\)', mt(r'x=-1\pm\sqrt{1+40}'), mt(r'x_1=-1+\sqrt{41}'),
                     mt(r'x_2=-1-\sqrt{41}')),
                  li(r'\(B\) ska ligga ovanför \(A\): \(y>-1\)',
                     mt(r'x_1:\ y=2+\sqrt{41}\approx8{,}40'), mt(r'x_2:\ y=2-\sqrt{41}\approx-4{,}40'),
                     p(r'Bara \(x_1\) ger en punkt ovanför \(A\).'))],
                 r'\(B=(-1+\sqrt{41},\ 2+\sqrt{41})\approx(5{,}40;\ 8{,}40)\).',
                 r'Använd först villkoret för mittpunkten. Det ger ett samband mellan \(x\) och \(y\). Använd '
                 r'därefter avståndet 10.')


def u_3_55(g):
    return enkel([li(r'Hörnen \(O=(0,0)\), \(A=(a,0)\), \(C=(a+b,c)\) och \(D=(b,c)\)',
                     p(r'Diagonalerna är \(OC\) och \(AD\).')),
                  li(r'Mittpunkten på \(OC\) med mittpunktsformeln',
                     mt(r'\left(\frac{0+a+b}{2},\frac{0+c}{2}\right)=\left(\frac{a+b}{2},\frac c2\right)')),
                  li(r'Mittpunkten på \(AD\) med mittpunktsformeln',
                     mt(r'\left(\frac{a+b}{2},\frac{0+c}{2}\right)=\left(\frac{a+b}{2},\frac c2\right)')),
                  li(r'Samma mittpunkt betyder att diagonalerna halverar varandra',
                     p(r'Skärningspunkten ligger mitt på båda diagonalerna. Eftersom \(a\), \(b\) och \(c\) är '
                       r'godtyckliga gäller det alla parallellogram.'))],
                 'Diagonalerna har samma mittpunkt och halverar därför varandra.',
                 r'Bestäm mittpunkten på båda diagonalerna och jämför dem.')


def u_3_58(g):
    return enkel([li(r'Läs av punkterna', mt(r'A=(-3,1)'), mt(r'B=(4,5)')),
                  li(r'Förflyttningen från \(A\) till \(B\)', mt(r'\Delta x=4-(-3)=7'), mt(r'\Delta y=5-1=4')),
                  li(AV, mt(r'AB=\sqrt{7^2+4^2}'), mt(r'AB=\sqrt{65}\approx8{,}06'))],
                 r'\(AB=\sqrt{65}\).',
                 r'Skillnaderna i \(x\)-led och \(y\)-led är kateter i en rätvinklig triangel.')


def u_3_63(g):
    return enkel(lika_avstand('(x,2x-1)', '(x-1)^2+(2x-1-4)^2', '(x-7)^2+(2x-1+2)^2', '5x^2-22x+26',
                              '5x^2-10x+50', r'5x^2-22x+26=5x^2-10x+50', ['-12x=24', 'x=-2'], 'x')
                 + [li(r'\(y\)-koordinaten ur \(P=(x,2x-1)\)', mt(r'y=2\cdot(-2)-1=-5'))],
                 r'\(P=(-2,-5)\).',
                 r'Sätt de kvadrerade avstånden \(PA^2\) och \(PB^2\) lika, så slipper du rottecken.')


def u_3_66(g):
    return enkel([li(r'\(AB\) är vågrät och \(BC\) lodrät', mt(r'AB=7-1=6'), mt(r'BC=9-1=8')),
                  li(AV, mt(r'AC=\sqrt{(7-1)^2+(9-1)^2}'), mt(r'AC=\sqrt{36+64}=10')),
                  li(PYT, mt(r'AB^2+BC^2=36+64=100'), mt(r'AC^2=100'),
                     p(r'Sambandet gäller, så triangeln är rätvinklig. Den räta vinkeln ligger vid \(B\), mitt emot '
                       r'den längsta sidan \(AC\).'))],
                 'Ja, vinkeln vid B är rät',
                 r'Jämför kvadraterna på sidlängderna. Om den största är summan av de två andra är triangeln '
                 r'rätvinklig.')


def u_3_74(g):
    return enkel(lika_avstand('(x,x+2)', 'x^2+(x+2)^2', '(x-8)^2+(x+2-4)^2', '2x^2+4x+4', '2x^2-20x+68',
                              r'2x^2+4x+4=2x^2-20x+68', ['24x=64', r'x=\frac{8}{3}'], 'x')
                 + [li(r'\(y\)-koordinaten ur \(P=(x,x+2)\)', mt(r'y=\frac83+2=\frac{14}{3}'))],
                 r'\(P=\left(\frac83,\frac{14}{3}\right)\approx(2{,}67;\ 4{,}67)\).',
                 r'Sätt de kvadrerade avstånden till \(A\) och \(B\) lika.')


def u_3_80(g):
    return enkel([li(r'\(AB\) är vågrät', mt(r'AB=7-1=6')),
                  li(AV, mt(r'AC=\sqrt{(4-1)^2+(8-2)^2}'), mt(r'AC=\sqrt{9+36}=\sqrt{45}'), mt(r'BC=\sqrt{(4-7)^2+(8-2)^2}'),
                     mt(r'BC=\sqrt{9+36}=\sqrt{45}')),
                  li(r'Likbent betyder att två sidor är lika långa', p(r'\(AC=BC=\sqrt{45}\), medan \(AB=6\).'))],
                 r'Ja, triangeln är likbent eftersom \(AC=BC\).',
                 r'Beräkna de tre sidlängderna med avståndsformeln och jämför dem.')


def u_3_82(g):
    return enkel([li(r'Läs av \(A=(-2,-1)\) och \(B=(4,-1)\)',
                     p(r'Punkterna har samma \(y\)-koordinat, så \(AB\) är vågrät.')),
                  li(r'Längden är skillnaden i \(x\)-led', mt(r'AB=4-(-2)=6'))],
                 r'\(AB=6\).',
                 r'\(AB\) är vågrät, så längden är skillnaden mellan \(x\)-koordinaterna.')


def u_3_88(g):
    return enkel([li(r'I en parallellogram har diagonalerna \(AC\) och \(BD\) samma mittpunkt'),
                  li(MP, mt(r'M=\left(\frac{1+9}{2},\frac{2+6}{2}\right)'), mt(r'M=(5,4)')),
                  li(r'\(x\)-led: \(\dfrac{7+x_D}{2}=5\)', mt(r'7+x_D=10'), mt(r'x_D=3')),
                  li(r'\(y\)-led: \(\dfrac{2+y_D}{2}=4\)', mt(r'2+y_D=8'), mt(r'y_D=6')),
                  li(r'Kontroll: \(DC\) är lika lång som och parallell med \(AB\)',
                     p(r'\(D=(3,6)\) och \(C=(9,6)\) har samma \(y\)-koordinat, och \(DC=9-3=6=AB\).'))],
                 r'\(D=(3,6)\).',
                 'I en parallellogram har diagonalerna samma mittpunkt.')


def u_3_112(g):
    fig = re.search(r'<span class="fig smal"><svg.*?</svg></span>', g['s'], re.S).group(0)
    return enkel([li(r'Basen \(AB\) är vågrät', mt(r'b=6-(-2)=8')),
                  li(r'Höjden är \(C\):s avstånd till linjen \(y=1\)', mt(r'h=|c-1|')),
                  li(AREA, mt(r'\frac{8\cdot|c-1|}{2}=16'), mt(r'4|c-1|=16'), mt(r'|c-1|=4')),
                  li(r'\(C\) kan ligga ovanför eller under \(AB\)', mt(r'c-1=4\ \text{ger}\ c=5'),
                     mt(r'c-1=-4\ \text{ger}\ c=-3'),
                     p(r'De två fallen motsvarar två lägen för punkten \(C\):'), fig)],
                 r'\(c=5\) eller \(c=-3\).',
                 r'Använd \(AB\) som bas. Höjden är avståndet från \(C\) till linjen \(y=1\), och \(C\) kan ligga '
                 r'ovanför eller under den.')


def u_3_116(g):
    a = [li(r'\(AB\) är vågrät och \(BC\) lodrät',
            p(r'Det fjärde hörnet ligger rakt ovanför \(A\) och i höjd med \(C\).'), mt(r'D=(1,5)'))]
    b = [li(r'Förflyttningen från \(A\) till \(C\)', mt(r'\Delta x=7-1=6'), mt(r'\Delta y=5-1=4')),
         li(AV, mt(r'd=\sqrt{6^2+4^2}=\sqrt{52}'), mt(r'd=2\sqrt{13}\approx7{,}21'))]
    d = delf(g, (a, r'a) \((1,5)\).'), (b, r'b) \(2\sqrt{13}\).'))
    d['ledtrad'] = p(r'Rita gärna rektangeln. Diagonalen får du med avståndsformeln.')
    return d


def u_3_126(g):
    return enkel(lika_avstand('(x,x+1)', '(x-1)^2+(x+1-7)^2', '(x-7)^2+(x+1-3)^2', '2x^2-14x+37',
                              '2x^2-18x+53', r'2x^2-14x+37=2x^2-18x+53', ['4x=16', 'x=4'], 'x')
                 + [li(r'\(y\)-koordinaten ur \(P=(x,x+1)\)', mt(r'y=4+1=5'))],
                 r'\(P=(4,5)\).',
                 r'Skriv \(P=(x,x+1)\) och sätt \(PA^2=PB^2\).')


def u_3_135(g):
    return enkel([li(r'De kvadrerade sidlängderna med avståndsformeln', mt(r'AB^2=6^2+(-4)^2=52'),
                     mt(r'AC^2=(-4)^2+(-6)^2=52'), mt(r'BC^2=(-10)^2+(-2)^2=104')),
                  li(PYT, mt(r'AB^2+AC^2=52+52=104'), mt(r'BC^2=104'),
                     p(r'Sambandet gäller, så triangeln är rätvinklig. Den räta vinkeln ligger vid \(A\), mitt emot '
                       r'den längsta sidan \(BC\).'))],
                 'Ja, triangeln är rätvinklig vid A.',
                 r'Jämför de kvadrerade sidlängderna. Om de två mindre tillsammans blir den största är triangeln '
                 r'rätvinklig.')


def u_3_188(g):
    return enkel([li(MP, p(r'Med \(A=(-1,5)\) och \(B=(x,y)\) ska mittpunkten bli \(M=(3,-2)\).')),
                  li(r'\(x\)-led: \(\dfrac{-1+x}{2}=3\)', mt(r'-1+x=6'), mt(r'x=7')),
                  li(r'\(y\)-led: \(\dfrac{5+y}{2}=-2\)', mt(r'5+y=-4'), mt(r'y=-9'))],
                 r'\(B=(7,-9)\).')


def u_3_195(g):
    return enkel([li(r'Likbent betyder att två sidor är lika långa',
                     p(r'\(C\) ligger mitt över \(AB\), så \(AC\) och \(BC\) är de sidor som ska jämföras.')),
                  li(AV, mt(r'AC=\sqrt{(3-0)^2+(4-0)^2}'), mt(r'AC=\sqrt{25}=5'), mt(r'BC=\sqrt{(3-6)^2+(4-0)^2}'),
                     mt(r'BC=\sqrt{25}=5')),
                  li(r'\(AC=BC\)', p(r'Två sidor är lika långa, så triangeln är likbent.'))],
                 'Triangeln är likbent eftersom \\(AC=BC=5\\).',
                 'Likbent betyder att två sidor är lika långa. Jämför sidlängderna.')


def u_3_202(g):
    a = [li(r'Centrum är diameterns mittpunkt', mt(r'x_M=\frac{1+7}{2}=4'), mt(r'y_M=\frac{2+4}{2}=3'))]
    b = [li(AV, mt(r'AB=\sqrt{(7-1)^2+(4-2)^2}'), mt(r'AB=\sqrt{40}=2\sqrt{10}')),
         li(r'Radien är halva diametern', mt(r'r=\frac{2\sqrt{10}}{2}=\sqrt{10}'))]
    c = [li(r'Cirkelns ekvation: \((x-a)^2+(y-b)^2=r^2\)',
            p(r'Centrum \((a,b)=(4,3)\) och \(r^2=\left(\sqrt{10}\right)^2=10\).'), mt(r'(x-4)^2+(y-3)^2=10'))]
    return delf(g, (a, r'Centrum är \((4,3)\).', r'Centrum ligger mitt på diametern \(AB\).'),
                (b, r'\(r=\sqrt{10}\).', 'Radien är halva diameterns längd.'),
                (c, r'\((x-4)^2+(y-3)^2=10\).', r'Sätt in centrum och \(r^2\) i cirkelns ekvation.'))


def u_3_203(g):
    return enkel([li(r'De kvadrerade sidlängderna med avståndsformeln', mt(r'AB^2=6^2+2^2=40'),
                     mt(r'AC^2=2^2+6^2=40'), mt(r'BC^2=(2-6)^2+(6-2)^2=32')),
                  li(r'\(AB^2=AC^2\) ger \(AB=AC\)', p(r'Två sidor är lika långa, så triangeln är likbent.'))],
                 'Ja, AB=AC.',
                 'Jämför gärna sidornas kvadrerade längder, så slipper du rottecken.')


def u_3_205(g):
    return enkel([li(r'Läs av \(A=(-3,1)\) och \(B=(2,1)\)',
                     p(r'Punkterna har samma \(y\)-koordinat, så \(AB\) är vågrät.')),
                  li(r'Längden är skillnaden i \(x\)-led', mt(r'AB=2-(-3)=5'))],
                 r'\(AB=5\).',
                 r'\(A\) och \(B\) har samma \(y\)-koordinat.')


def ny_komm(g, kommentar):
    """Samma alternativ i samma ordning, med nya kommentarer till de felaktiga."""
    ut = []
    for a in g['alternativ']:
        ut.append(dict(a, kommentar=kommentar[a['txt']]) if a['txt'] in kommentar else dict(a))
    assert len(kommentar) == sum(not a['ratt'] for a in g['alternativ']), g['id']
    return ut


for _id, _komm in {
    '3.66': {'Nej, triangeln är inte rätvinklig': r'\(AB\) är vågrät och \(BC\) lodrät, så vinkeln vid \(B\) är rät.',
             'Ja, vinkeln vid A är rät': r'\(AB\) är vågrät och \(BC\) lodrät, så den räta vinkeln ligger vid \(B\).',
             'Ja, vinkeln vid C är rät': r'\(AB\) är vågrät och \(BC\) lodrät, så den räta vinkeln ligger vid \(B\).'},
    '3.135': {'Ja, triangeln är rätvinklig vid B.': r'Den längsta sidan är \(BC\), eftersom \(BC^2=104\). Den räta '
                                                    r'vinkeln ligger mitt emot den, vid \(A\).',
              'Ja, triangeln är rätvinklig vid C.': r'Den längsta sidan är \(BC\), eftersom \(BC^2=104\). Den räta '
                                                    r'vinkeln ligger mitt emot den, vid \(A\).',
              'Nej, triangeln är inte rätvinklig.': r'\(AB^2+AC^2=52+52=104=BC^2\), så triangeln är rätvinklig.'},
    '3.203': {'Ja, AB=BC.': r'\(AB^2=40\) men \(BC^2=16+16=32\).',
              'Ja, AC=BC.': r'\(AC^2=40\) men \(BC^2=32\).',
              'Nej.': r'\(AB^2=36+4=40\) och \(AC^2=4+36=40\), så två sidor är lika långa.'},
}.items():
    _fn = globals()['u_' + _id.replace('.', '_')]

    def _med_komm(g, _fn=_fn, _komm=_komm):
        return dict(_fn(g), alternativ=ny_komm(g, _komm))
    globals()['u_' + _id.replace('.', '_')] = _med_komm

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
