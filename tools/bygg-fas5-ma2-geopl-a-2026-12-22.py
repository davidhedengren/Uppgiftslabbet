r"""Kvalitetslyft fas 5, Ma2c: geometri_problemlosning, första delen 3.478–3.554 (30 uppgifter, 2026-12-22).

Förut:
- Facit var löpande stycken utan rubriker, ofta med aligned, \quad\Rightarrow\quad och flera räkningar på samma
  rad. Satserna (bisektrissatsen, kordasatsen, randvinkelsatsen, areaskalan) stod bara i ord.

Nu:
- Numrerade steg med rubriker för just uppgiften. Satsen eller formeln som används står utskriven i rubriken,
  till exempel ”Bisektrissatsen: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)” och ”Areaskalan: \(\dfrac{A_1}{A_2}=k^2\)”.
- En räkning per rad.
- 3.538 bestämmer största arean med nollställena och symmetrilinjen, så att kvadratkomplettering inte behövs.
- 3.544 och 3.479 visar likformigheten med motsvarande sidor, inte höjdsatsen (som inte ingår i kursen).

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-geopl-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'geometri_problemlosning'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
PYT = r'Pythagoras sats: \(a^2+b^2=c^2\)'
TRI = r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)'
BIS = r'Bisektrissatsen: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)'
AREASKALA = r'Areaskalan är längdskalan i kvadrat: \(\dfrac{A_1}{A_2}=k^2\)'
THALES = r'Randvinkeln över en diameter är rät: \(\angle ACB=90^\circ\)'
VSUM = r'Vinkelsumman i en triangel: \(180^\circ\)'


def u_3_530(g):
    return enkel([li(AV, mt(r'AB=\sqrt{3^2+4^2}=5'), mt(r'AC=\sqrt{12^2+(-9)^2}=15')),
                  li(BIS, mt(r'\frac{BD}{DC}=\frac{5}{15}=\frac13'),
                     p(r'\(BC\) består av \(1+3=4\) lika delar, och \(BD\) är en av dem. \(D\) ligger en fjärdedel '
                       r'av vägen från \(B\) till \(C\).')),
                  li(r'Förflyttningen från \(B\) till \(C\)', mt(r'\Delta x=12-3=9'), mt(r'\Delta y=-9-4=-13')),
                  li(r'Gå en fjärdedel av förflyttningen från \(B=(3,4)\)', mt(r'x_D=3+\frac94=5{,}25'),
                     mt(r'y_D=4-\frac{13}{4}=0{,}75'))],
                 r'\(D=(5{,}25;\;0{,}75)\).',
                 r'Bestäm \(AB\) och \(AC\) med avståndsformeln. Hur stor del av sträckan från \(B\) till \(C\) ligger '
                 r'\(D\) då?')


def u_3_478(g):
    return enkel([li(r'Den stora triangelns area', mt(r'A=\frac{10\cdot9}{2}=45')),
                  li(r'Den rosa triangeln är likformig med den stora',
                     p('Sträckan är parallell med basen, så trianglarna har samma vinklar.')),
                  li(r'Längdskalan \(k\) ur sidan som delas i 8 och 4', mt(r'k=\frac{8}{8+4}=\frac23')),
                  li(AREASKALA, mt(r'k^2=\left(\frac23\right)^2=\frac49'), mt(r'A=45\cdot\frac49=20'))],
                 '20 areaenheter.')


def u_3_479(g):
    return enkel([li(r'Trianglarna \(AHC\) och \(CHB\) är likformiga',
                     p(r'Båda är rätvinkliga vid \(H\), och \(\angle CAH=\angle BCH\), eftersom båda är '
                       r'\(90^\circ-\angle ACH\).')),
                  li(r'Motsvarande sidor: \(\dfrac{h}{8}=\dfrac{4}{h}\)', mt(r'h^2=32'),
                     mt(r'h=\sqrt{32}=4\sqrt2'), p('Höjden är positiv, så bara den positiva roten gäller.')),
                  li(TRI, mt(r'b=8+4=12'), mt(r'A=\frac{12\cdot4\sqrt2}{2}=24\sqrt2'))],
                 r'\(24\sqrt2\) areaenheter.')


def u_3_484(g):
    return enkel([li(r'Bjälken är hypotenusa i hela takstolen', mt(r'\sqrt{6^2+8^2}=10\ \text{m}')),
                  li(r'Den vänstra deltriangeln är likformig med hela takstolen',
                     p('Båda är rätvinkliga och har vinkeln vid bjälkens vänstra ände gemensam.')),
                  li(r'Motsvarande sidor: \(\dfrac{x}{6}=\dfrac{6}{10}\)',
                     p(r'I den lilla triangeln är 6 m hypotenusa och \(x\) kateten vid den gemensamma vinkeln. I '
                       r'takstolen är 10 m hypotenusa och 6 m kateten vid samma vinkel.'),
                     mt(r'x=\frac{6\cdot6}{10}=3{,}6'))],
                 'Stödet står 3,6 m från den vänstra änden.')


def u_3_485(g):
    return enkel([li(r'Triangeln ovanför fönstret är likformig med hela gaveln',
                     p(r'Fönstrets överkant är parallell med golvet. Den lilla triangeln har basen \(x\) och höjden '
                       r'\(8-x\).')),
                  li(r'Motsvarande sidor: \(\dfrac{x}{12}=\dfrac{8-x}{8}\)', mt(r'8x=12(8-x)'), mt(r'8x=96-12x'),
                     mt(r'20x=96'), mt(r'x=4{,}8'))],
                 'Fönstrets sida är 4,8 m.')


def u_3_486(g):
    return enkel([li(r'Pinnens skugga ger förhållandet mellan höjd och skugga',
                     p('Solstrålarna är parallella, så förhållandet gäller också för trädet.'),
                     mt(r'\frac{1{,}0}{0{,}8}=1{,}25')),
                  li(r'Hjälptriangeln ovanför linjen på 2,0 m höjd',
                     p(r'Dra en vågrät linje från skuggans topp på väggen till trädet. Den triangel som bildas har '
                       r'den vågräta sidan 6,0 m och höjden \(h-2{,}0\).')),
                  li(r'Likformighet: \(\dfrac{h-2{,}0}{6{,}0}=\dfrac{1{,}0}{0{,}8}\)', mt(r'h-2{,}0=6{,}0\cdot1{,}25'),
                     mt(r'h-2{,}0=7{,}5'), mt(r'h=9{,}5'))],
                 'Trädet är 9,5 m högt.')


def u_3_531(g):
    return enkel([li(THALES, p(r'\(AB\) är diameter, så triangeln är rätvinklig vid \(C\) och \(AB\) är hypotenusan.')),
                  li(r'Pythagoras sats: \(AC^2+BC^2=AB^2\)', mt(r'BC^2=10^2-6^2=64'), mt(r'BC=8'))],
                 '8 cm.')


def u_3_532(g):
    return enkel([li(VSUM + ' i hela triangeln', mt(r'\angle C=180^\circ-40^\circ-60^\circ=80^\circ')),
                  li(r'\(AD\) halverar vinkeln \(A\)', mt(r'\angle DAC=\frac{40^\circ}{2}=20^\circ')),
                  li(r'Vinkelsumman i triangeln \(ADC\)', mt(r'\angle ADC=180^\circ-80^\circ-20^\circ=80^\circ'))],
                 r'\(80^\circ\).')


def u_3_533(g):
    return enkel([li(r'Rektangelns höjd med Pythagoras sats i triangeln \(ABD\)', mt(r'AD=\sqrt{10^2-8^2}'),
                     mt(r'AD=6')),
                  li(r'Diagonalerna halverar varandra',
                     p(r'\(E\) ligger mitt mellan \(AB\) och \(CD\), så höjden från \(E\) till \(AB\) är halva '
                       r'rektangelns höjd.'), mt(r'h=\frac62=3')),
                  li(TRI, mt(r'A_{ABE}=\frac{8\cdot3}{2}=12'))],
                 '12 cm².')


def u_3_534(g):
    return enkel([li(r'Kalla \(BH=x\) och \(AH=h\)', mt(r'HC=14-x')),
                  li(r'Pythagoras sats i de två deltrianglarna', mt(r'h^2+x^2=13^2'), mt(r'h^2+(14-x)^2=15^2')),
                  li(r'Subtrahera ekvationerna, så försvinner \(h^2\)', mt(r'(14-x)^2-x^2=225-169'),
                     mt(r'196-28x=56'), mt(r'28x=140'), mt(r'x=5')),
                  li(r'Sätt in \(x=5\) i \(h^2+x^2=169\)', mt(r'h^2=169-25=144'), mt(r'h=12'))],
                 '12 cm.')


def u_3_535(g):
    return enkel([li(PYT, mt(r'BC=\sqrt{6^2+8^2}=10')),
                  li(BIS, mt(r'\frac{BD}{DC}=\frac68=\frac34'),
                     p(r'\(BC\) består av \(3+4=7\) lika delar, och \(BD\) är tre av dem.')),
                  li(r'\(BD\) är \(\frac37\) av \(BC\)', mt(r'BD=\frac37\cdot10=\frac{30}{7}'),
                     mt(r'BD\approx4{,}29'))],
                 '4,29 cm.')


def u_3_536(g):
    return enkel([li(r'Trianglarna \(OCD\) och \(OAB\) är likformiga',
                     p(r'Vinklarna vid \(O\) är vertikalvinklar, och de parallella sidorna ger lika vinklar vid '
                       r'baserna.')),
                  li(r'Höjderna har samma förhållande som baserna',
                     p(r'Kalla avståndet från \(O\) till \(CD\) för \(h\). Avståndet till \(AB\) är då \(8-h\).'),
                     mt(r'\frac{h}{8-h}=\frac{6}{14}')),
                  li(r'Lös ekvationen', mt(r'14h=6(8-h)'), mt(r'14h=48-6h'), mt(r'20h=48'), mt(r'h=2{,}4'))],
                 '2,4 cm.')


def u_3_537(g):
    return enkel([li(r'Randvinkelsatsen: medelpunktsvinkeln är dubbelt så stor, \(\angle AOB=2\cdot\angle ACB\)',
                     mt(r'\angle AOB=2\cdot35^\circ=70^\circ')),
                  li(r'Triangeln \(OAB\) är likbent', p(r'\(OA\) och \(OB\) är radier, så basvinklarna är lika.'),
                     mt(r'\angle OAB=\frac{180^\circ-70^\circ}{2}=55^\circ'))],
                 r'\(55^\circ\).')


def u_3_538(g):
    return enkel([li(r'Triangelns höjd med Pythagoras sats', p('Höjden delar basen i två delar om 6 cm.'),
                     mt(r'\sqrt{10^2-6^2}=8')),
                  li(r'Triangeln ovanför rektangeln är likformig med hela triangeln',
                     p(r'Kalla rektangelns höjd \(h\) och bredd \(b\). Den lilla triangeln har basen \(b\) och höjden '
                       r'\(8-h\).'), mt(r'\frac{b}{12}=\frac{8-h}{8}'), mt(r'b=12-1{,}5h')),
                  li(r'Rektangelns area som funktion av \(h\)', mt(r'A(h)=h(12-1{,}5h)'),
                     p(r'Nollställena är \(h=0\) och \(h=8\).')),
                  li(r'Största värdet ligger mitt mellan nollställena', mt(r'h=\frac{0+8}{2}=4'),
                     mt(r'A(4)=4\cdot(12-6)=24'), p(r'Då är \(b=6\) cm, så rektangeln ryms i triangeln.'))],
                 '24 cm².')


def u_3_539(g):
    return enkel([li(r'Randvinkeln är hälften av medelpunktsvinkeln: \(\angle ACB=\dfrac{\angle AOB}{2}\)',
                     p(r'Vinkeln \(ACB\) står på diametern \(AB\). Medelpunktsvinkeln över en diameter är '
                       r'\(180^\circ\).'), mt(r'\angle ACB=\frac{180^\circ}{2}=90^\circ'))],
                 r'\(90^\circ\).')


def u_3_540(g):
    return enkel([li(r'\(OH\) delar kordan mitt itu', mt(r'AH=\frac{24}{2}=12')),
                  li(r'Pythagoras sats i triangeln \(OHA\): \(OH^2+AH^2=OA^2\)', mt(r'OH^2=13^2-12^2=25'),
                     mt(r'OH=5'))],
                 '5 cm.')


def u_3_541(g):
    return enkel([li(r'Kordasatsen: \(AP\cdot PB=CP\cdot PD\)', mt(r'3\cdot8=4\cdot PD'), mt(r'PD=6')),
                  li(r'Hela kordan \(CD\)', mt(r'CD=4+6=10'))],
                 '10 cm.')


def u_3_542(g):
    return enkel([li(BIS, mt(r'\frac{BD}{DC}=\frac{13}{15}')),
                  li(r'Samma höjd från \(A\): areorna har samma förhållande som baserna',
                     p(r'Triangeln \(ABD\) får 13 av \(13+15=28\) lika stora delar av arean.'),
                     mt(r'A_{ABD}=\frac{13}{28}\cdot84=39'))],
                 '39 cm².')


def u_3_543(g):
    return enkel([li(r'Diagonalen är hypotenusa i triangeln \(ABC\)', mt(r'BC=\sqrt{17^2-8^2}'),
                     mt(r'BC=\sqrt{225}=15')),
                  li(r'Rektangelns area: \(A=b\cdot h\)', mt(r'A=8\cdot15=120'))],
                 '120 cm².')


def u_3_544(g):
    return enkel([li(r'Bestäm vinkeln vid C: randvinkeln över diametern är rät, \(\angle ACB=90^\circ\)',
                     p(r'\(AB\) är diameter, så triangeln är rätvinklig vid \(C\).')),
                  li(r'Använd likformighet: höjden \(CH\) delar triangeln i två likformiga trianglar',
                     p(r'Trianglarna \(AHC\) och \(CHB\) är rätvinkliga vid \(H\) och har samma vinklar.'),
                     mt(r'\frac{AH}{CH}=\frac{CH}{HB}')),
                  li(r'Sätt in \(AH=9\) och \(CH=12\)', mt(r'\frac{9}{12}=\frac{12}{HB}'), mt(r'HB=\frac{144}{9}=16')),
                  li(r'Bestäm radien: \(r=\dfrac{AB}{2}\)', mt(r'AB=9+16=25'), mt(r'r=\frac{25}{2}=12{,}5'))],
                 r'Radien är \(12{,}5\) cm.')


def u_3_545(g):
    return enkel([li(r'Triangeln \(OAB\) är likbent', p(r'\(OA\) och \(OB\) är radier.'),
                     mt(r'\angle OAB=\frac{180^\circ-110^\circ}{2}=35^\circ')),
                  li(r'Radien och tangenten bildar rät vinkel: \(\angle OAT=90^\circ\)',
                     p(r'Kordan \(AB\) delar den räta vinkeln i två delar.'), mt(r'x=90^\circ-35^\circ=55^\circ'))],
                 r'\(55^\circ\).')


def u_3_546(g):
    return enkel([li(r'Trianglarna \(ADE\) och \(ABC\) är likformiga',
                     p(r'\(DE\) är parallell med \(BC\).'), mt(r'k=\frac{6}{10}=0{,}6')),
                  li(AREASKALA, mt(r'A_{ADE}=0{,}6^2\cdot50=18')),
                  li(r'Trapetsen är det som blir kvar', mt(r'50-18=32'))],
                 '32 cm².')


def u_3_547(g):
    return enkel([li(r'Dra höjden \(CH\) mot \(AB\)', p(r'\(HB\) är skillnaden mellan de parallella sidorna.'),
                     mt(r'HB=14-8=6')),
                  li(r'Pythagoras sats i triangeln \(CHB\)', mt(r'CH=\sqrt{10^2-6^2}=8')),
                  li(r'Trapetsens area: \(A=\dfrac{(a+b)\cdot h}{2}\)', mt(r'A=\frac{(14+8)\cdot8}{2}=88'))],
                 '88 cm².')


def u_3_548(g):
    return enkel([li(r'Diagonalerna halverar varandra: \(OA=\dfrac{AC}{2}\)', mt(r'OA=\frac{12}{2}=6')),
                  li(r'Pythagoras sats i en av de fyra rätvinkliga trianglarna', mt(r'OB=\sqrt{10^2-6^2}=8')),
                  li(r'Fyra lika stora trianglar', mt(r'A=4\cdot\frac{6\cdot8}{2}=96'))],
                 '96 cm².')


def u_3_549(g):
    return enkel([li(r'Deltrianglarna har lika långa baser och samma höjd',
                     p(r'\(BD=DC\), och höjden från \(A\) till \(BC\) är gemensam.')),
                  li(r'\(ABD\) är hälften av hela triangeln', mt(r'A_{ABD}=\frac{36}{2}=18'))],
                 '18 cm².')


def u_3_550(g):
    return enkel([li(PYT, mt(r'BC=\sqrt{9^2+12^2}=15')),
                  li(TRI + ' för hela triangeln', mt(r'A=\frac{9\cdot12}{2}=54')),
                  li(r'Tre deltrianglar med höjden \(r\)',
                     p(r'Dra linjer från cirkelns medelpunkt till hörnen. Avståndet från medelpunkten till varje sida '
                       r'är radien.'), mt(r'\frac{9r}{2}+\frac{12r}{2}+\frac{15r}{2}=54'), mt(r'18r=54'), mt(r'r=3'))],
                 '3 cm.')


def u_3_551(g):
    return enkel([li(TRI + ' för hela triangeln', mt(r'b=6-(-2)=8'), mt(r'h=7-1=6'), mt(r'A=\frac{8\cdot6}{2}=24')),
                  li(r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)',
                     mt(r'D=\left(\frac{-2+2}{2},\frac{1+7}{2}\right)=(0,4)'),
                     mt(r'E=\left(\frac{6+2}{2},\frac{1+7}{2}\right)=(4,4)')),
                  li(r'Den övre triangeln \(DEC\)', mt(r'DE=4-0=4'), mt(r'h=7-4=3'), mt(r'A=\frac{4\cdot3}{2}=6')),
                  li(r'Fyrhörningen är det som blir kvar', mt(r'24-6=18'))],
                 '18 areaenheter.')


def u_3_552(g):
    return enkel([li(r'Halva vinklarna vid \(A\) och \(B\)', mt(r'\angle IAB=\frac{50^\circ}{2}=25^\circ'),
                     mt(r'\angle IBA=\frac{70^\circ}{2}=35^\circ')),
                  li(VSUM + r' i triangeln \(AIB\)', mt(r'x=180^\circ-25^\circ-35^\circ=120^\circ'))],
                 r'\(120^\circ\).', r'Vilka vinklar får den mindre triangeln vid \(A\) och \(B\)?')


def u_3_553(g):
    return enkel([li(r'Den mindre radien \(r\) är halva sidan', mt(r'r=3'), p(r'Cirkelns area är \(\pi r^2\).'), mt(r'\pi r^2=9\pi')),
                  li(r'Den större radien \(R\) går till ett hörn: Pythagoras sats', mt(r'R^2=3^2+3^2=18'),
                     mt(r'\pi R^2=18\pi')),
                  li(r'Jämför areorna', mt(r'\frac{18\pi}{9\pi}=2'))],
                 '2 gånger.')


def u_3_554(g):
    return enkel([li(BIS, mt(r'\frac{BD}{DC}=\frac{12}{18}=\frac23'),
                     p(r'\(BC\) består av \(2+3=5\) lika delar, och \(BD\) är två av dem.'),
                     mt(r'\frac{BD}{BC}=\frac25')),
                  li(r'Trianglarna \(BDE\) och \(BCA\) är likformiga', p(r'\(DE\) är parallell med \(AC\).'),
                     mt(r'\frac{BE}{BA}=\frac{BD}{BC}=\frac25'), mt(r'BE=\frac25\cdot12=4{,}8')),
                  li(r'\(AE\) är resten av \(AB\)', mt(r'AE=12-4{,}8=7{,}2'))],
                 '7,2 cm.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
