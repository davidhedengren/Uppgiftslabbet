r"""Kvalitetslyftet fas 5, Ma1a (2026-12-17): område `omkrets_area` (Omkrets och area, 39 uppgifter).

Brister:
- Mallrubriker med bara formeln (”Rektangelns area: A = b · h”, ”Cirkelns area: A = πr²”) och i 4.732 en lista över
  orelaterade enhetsbyten (”1 km = 1 000 m, 1 kg = 1 000 g …”). Nu säger rubriken vad formeln används till i just
  den uppgiften, och formeln står kvar.
- Facit utan steglista: 4.567, 4.568, 4.586 och 4.588–4.592. Nu följer de FACITMALL.
- Avrundade facitvärden (4.533–4.537, 4.568, 4.591) och för stora toleranser för exakta π-värden (4.586, 4.721, 4.722,
  4.726, 4.728, 4.730, 4.733) är nu exakta värden med `tolerans` 1e-9. `decimalform` byts mot talformat, eftersom det
  underkänner korrekt avrundade svar på irrationella värden.
- Dubbletter: 4.533 var samma runda bord som Ma1 4.602 (radien 0,6 m, arean 1,13 m²) och är nu en rund matta. 4.534
  var ännu ett cykelhjul (som 4.567) och är nu ett mäthjul.
- 4.537 hade svaret ”371,06 m”, med orimlig precision.

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-omkrets-area-2026-12-17.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'omkrets_area'
EX = dict(tolerans=1e-9)
NUM = dict(svarFormat='numeriskt', tolerans=1e-9)
PI = math.pi


# ================================================================== månghörningar
def u_4_525(g):
    har(g, 'En rektangulär rabatt är 4,5 m lång och 2,0 m bred.')
    return enkel([li(r'Rabatten är en rektangel: \(A=l\cdot b\)', mt(r'A=4{,}5\cdot2{,}0=9{,}0'))], '9,0 m²')


def u_4_526(g):
    har(g, 'En rektangulär hage är 12 m lång och 7,5 m bred.')
    return enkel([li(r'Staketet går runt alla fyra sidorna: \(O=2l+2b\)', al(r'O=2\cdot12+2\cdot7{,}5', r'=24+15=39'))], '39 m')


def u_4_527(g):
    har(g, 'Ett triangulärt segel har basen 3,2 m och höjden 4,5 m.')
    return enkel([li(r'Seglet är en triangel: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{3{,}2\cdot4{,}5}{2}=\frac{14{,}4}{2}=7{,}2'),
                     p('Triangeln är halva rektangeln med samma bas och höjd.'))], '7,2 m²')


def u_4_528(g):
    har(g, 'En parkeringsruta har formen av ett parallellogram')
    return enkel([li(r'Parallellogram: \(A=b\cdot h\)', p('Höjden 5,0 m mäts vinkelrätt mot basen, inte längs den sneda sidan.'),
                     mt(r'A=2{,}5\cdot5{,}0=12{,}5'))], '12,5 m²')


def u_4_529(g):
    har(g, 'Ett dike har ett tvärsnitt som är en parallelltrapets.')
    return enkel([li(r'Tvärsnittet är en parallelltrapets: \(A=\frac{(a+b)\cdot h}{2}\)',
                     al(r'A=\frac{(1{,}8+0{,}8)\cdot0{,}6}{2}', r'=\frac{2{,}6\cdot0{,}6}{2}=0{,}78'))], '0,78 m²')


def u_4_530(g):
    har(g, 'Ett L-format rum är en rektangel på 6 m × 4 m där ett hörn på 2 m × 1,5 m saknas.')
    return enkel([li(r'Hela rektangeln: \(A=l\cdot b\)', mt(r'6\cdot4=24')),
                  li('Dra bort hörnet som saknas', mt(r'24-2\cdot1{,}5=24-3=21'))], '21 m²')


def u_4_531(g):
    har(g, 'En rektangulär skylt har arean 54 dm² och bredden 6 dm.')
    return enkel([li(r'Längden ur arean: \(A=l\cdot b\)', al(r'54=l\cdot6', r'l=9')),
                  li(r'Skyltens omkrets: \(O=2l+2b\)', mt(r'O=2\cdot9+2\cdot6=30'))], '30 dm')


def u_4_532(g):
    har(g, 'En kvadratisk matta görs dubbelt så lång och dubbelt så bred.')
    return enkel([li(r'Kvadratens area: \(A=s^2\)', p(r'Med sidan \(2s\) blir arean'), mt(r'(2s)^2=2s\cdot2s=4s^2')),
                  li('Exempel', p('En matta på 1 m · 1 m har arean 1 m². En matta på 2 m · 2 m har arean 4 m².'))],
                 'Arean blir fyra gånger så stor.')


def u_4_582(g):
    har(g, 'En rabatt har formen av en parallelltrapets.')
    return enkel([li(r'Rabatten är en parallelltrapets: \(A=\frac{(a+b)\cdot h}{2}\)',
                     mt(r'A=\frac{(8+5)\cdot3}{2}=\frac{39}{2}=19{,}5'))], '19,5 m²')


def u_4_717(g):
    har(g, 'Hur stor är rektangelns area?')
    return enkel([li(r'Rektangelns area: \(A=l\cdot b\)', mt(r'A=8\cdot5=40'))], '40 cm²')


def u_4_718(g):
    har(g, 'Hur lång är kanten runt den rektangulära mattan?')
    return enkel([li(r'Kanten runt mattan är omkretsen: \(O=2l+2b\)', mt(r'O=2\cdot14+2\cdot3=28+6=34'))], '34 dm')


def u_4_719(g):
    har(g, 'Hur stor är triangelns area?')
    return enkel([li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{10\cdot7}{2}=35'))], '35 cm²')


def u_4_720(g):
    har(g, 'Varje ruta i rutnätet har arean 1 cm².')
    return enkel([li('Räkna de färgade rutorna rad för rad', p('Det blir 14 rutor.')),
                  li('Varje ruta är 1 cm²', mt(r'14\cdot1=14'))], '14 cm²')


def u_4_723(g):
    har(g, 'Vilken area har parallellogrammen?')
    return enkel([li(r'Parallellogram: \(A=b\cdot h\)', p('Höjden 4 cm står vinkelrätt mot basen. Den sneda sidan används inte.'),
                     mt(r'A=7\cdot4=28'))], '28 cm²')


def u_4_724(g):
    har(g, 'En kvadratisk tavla har omkretsen 36 cm.')
    return enkel([li(r'Sidan ur omkretsen: \(O=4s\)', al(r'36=4s', r's=9')),
                  li(r'Tavlans area: \(A=s^2\)', mt(r'A=9^2=81'))], '81 cm²')


def u_4_725(g):
    har(g, 'Husgaveln i figuren ska målas.')
    return enkel([li(r'Den nedre delen är en rektangel: \(A=l\cdot b\)', mt(r'6\cdot3=18')),
                  li(r'Taket är en triangel: \(A=\frac{b\cdot h}{2}\)', mt(r'\frac{6\cdot2}{2}=6')),
                  li('Lägg ihop delarna', mt(r'18+6=24'))], '24 m²')


def u_4_727(g):
    har(g, 'Beräkna parallelltrapetsens area.')
    return enkel([li(r'Parallelltrapets: \(A=\frac{(a+b)\cdot h}{2}\)', mt(r'A=\frac{(10+6)\cdot4}{2}=\frac{64}{2}=32'))],
                 '32 cm²')


def u_4_729(g):
    har(g, 'Vilken figur har störst area?')
    return enkel([li('Rektangeln A och parallellogrammet C: bas · höjd', al(r'A:\ 4\cdot3=12', r'C:\ 2\cdot5=10')),
                  li(r'Triangeln B: \(\frac{b\cdot h}{2}\)', mt(r'\frac{5\cdot5}{2}=12{,}5')),
                  li('Figur D delas i en kvadrat och en rektangel', mt(r'3\cdot3+1\cdot2=11')),
                  li('Jämför', p('12,5 cm² är störst.'))], 'B')


def u_4_731(g):
    har(g, 'En fotbollsplan är 105 m lång och 68 m bred.')
    return enkel([li(r'Planen är en rektangel: \(A=l\cdot b\)', mt(r'A=105\cdot68=7\,140'),
                     p('Det är ungefär 0,7 hektar.'))], '7 140 m²')


def u_4_732(g):
    har(g, 'En altan är 3 m lång och 250 cm bred.')
    return enkel([li('Gör om bredden till meter', mt(r'250\text{ cm}=2{,}5\text{ m}')),
                  li(r'Altanens area: \(A=l\cdot b\)', mt(r'A=3\cdot2{,}5=7{,}5'))], '7,5 m²')


# ================================================================== cirklar
def u_4_533(g):
    har(g, 'Ett runt köksbord har diametern 1,2 m.')
    return enkel([li('Radien är halva diametern', mt(r'r=\frac{1{,}6}{2}=0{,}8\text{ m}')),
                  li(r'Mattans area: \(A=\pi r^2\)', mt(r'A=\pi\cdot0{,}8^2=0{,}64\pi\approx2{,}0'))], 'Cirka 2,0 m²',
                 'Arean räknas med radien, inte med diametern.',
                 'En rund matta har diametern 1,6 m. Hur stor är mattans area?', rättSvar=0.64 * PI, **NUM)


def u_4_534(g):
    har(g, 'Ett cykelhjul har diametern 66 cm.')
    return enkel([li(r'Ett varv är hjulets omkrets: \(O=\pi d\)', mt(r'O=\pi\cdot32\approx100{,}5')),
                  li('Tolka', p('Hjulet är byggt så att ett varv blir ungefär en meter.'))], 'Cirka 101 cm',
                 'Hur långt rullar hjulet på ett varv? Tänk på hjulets kant.',
                 'Ett mäthjul används för att mäta sträckor på marken. Hjulet har diametern 32 cm. Hur långt har man gått '
                 'när hjulet har snurrat ett varv?', rättSvar=32 * PI, **NUM)


def u_4_535(g):
    har(g, 'En cirkelformad gräsmatta har radien 3,5 m.')
    return enkel([li(r'Gräsmattans area: \(A=\pi r^2\)', mt(r'A=\pi\cdot3{,}5^2=12{,}25\pi\approx38{,}5'))], 'Cirka 38,5 m²',
                 rättSvar=12.25 * PI, **NUM)


def u_4_536(g):
    har(g, 'En rund pizza har diametern 30 cm.')
    return enkel([li('Radien är halva diametern', mt(r'r=15\text{ cm}')),
                  li(r'Pizzans area: \(A=\pi r^2\)', mt(r'A=\pi\cdot15^2=225\pi\approx707'))], 'Cirka 707 cm²',
                 rättSvar=225 * PI, **NUM)


def u_4_537(g):
    har(g, 'Längs innerkanten av en löparbana finns två raksträckor på 85 m var')
    return enkel([li('Två halvcirklar blir en hel cirkel', p(r'Deras sammanlagda längd är en cirkels omkrets: \(O=\pi d\).'),
                     mt(r'\pi\cdot64\approx201{,}1')),
                  li('Lägg till raksträckorna', al(r'2\cdot85+64\pi', r'\approx170+201{,}1=371{,}1'))], 'Cirka 371 m',
                 rättSvar=170 + 64 * PI, **NUM)


def u_4_567(g):
    har(g, 'Ett cykelhjul har diametern 70 cm.')
    v = 1000 / (0.7 * PI)
    nara(v, 454.73, 0.01)
    return enkel([li(r'Ett varv är hjulets omkrets: \(O=\pi d\)', mt(r'O=\pi\cdot0{,}70\approx2{,}199\text{ m}')),
                  li('Antal varv på 1 km = 1 000 m', mt(r'\frac{1\,000}{2{,}199}\approx455'))], 'Cirka 455 varv')


def u_4_568(g):
    har(g, 'Ett 40 m långt rep läggs som en kvadrat på gräset.')
    A = 400 / PI
    return enkel([li(r'Cirkelns radie ur omkretsen: \(O=2\pi r\)', al(r'2\pi r=40', r'r=\frac{20}{\pi}\approx6{,}37')),
                  li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'A=\pi\cdot\left(\frac{20}{\pi}\right)^2=\frac{400}{\pi}\approx127{,}3')),
                  li('Jämför med kvadratens 100 m²', mt(r'\frac{127{,}3}{100}=1{,}273'), p('Cirkelns area är cirka 27,3 % större. '
                                                                                         'Av alla figurer med samma omkrets har cirkeln störst area.'))],
                 'Cirka 127,3 m², alltså cirka 27,3 % större', rättSvar=[A, (A / 100 - 1) * 100], tolerans=[1e-9, 1e-9])


def u_4_586(g):
    har(g, 'Ett rep ligger sträckt runt jorden längs ekvatorn')
    return enkel([li(r'Omkretsen före och efter: \(O=2\pi r\)', al(r'O_1=2\pi r', r'O_2=2\pi(r+h)=2\pi r+2\pi h')),
                  li('Skillnaden är 1 m', al(r'2\pi h=1', r'h=\frac{1}{2\pi}\approx0{,}159\text{ m}\approx15{,}9\text{ cm}')),
                  li('Tolka', p('Radien r tar ut sig, så svaret beror inte på jordens storlek. Samma förlängning runt en fotboll ger samma höjd.'))],
                 'Cirka 15,9 cm', rättSvar=100 / (2 * PI), **EX)


def u_4_721(g):
    har(g, 'Beräkna cirkelns area.')
    return enkel([li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'A=\pi\cdot5^2=25\pi\approx78{,}5'))], 'Cirka 78,5 cm²', **EX)


def u_4_722(g):
    har(g, 'En rund tallrik har diametern 26 cm.')
    return enkel([li(r'Tallrikens omkrets: \(O=\pi d\)', mt(r'O=\pi\cdot26\approx81{,}7'))], 'Cirka 82 cm', **EX)


def u_4_726(g):
    har(g, 'En scen har formen av en halvcirkel med radien 4 m.')
    return enkel([li(r'Halva cirkelns area: \(A=\frac{\pi r^2}{2}\)', mt(r'A=\frac{\pi\cdot4^2}{2}=8\pi\approx25{,}1'))],
                 'Cirka 25 m²', **EX)


def u_4_730(g):
    har(g, 'En gräsmatta har formen av en kvartscirkel med radien 8 m.')
    return enkel([li(r'En fjärdedel av cirkelns area: \(A=\frac{\pi r^2}{4}\)', mt(r'A=\frac{\pi\cdot8^2}{4}=16\pi\approx50{,}3'))],
                 'Cirka 50 m²', **EX)


def u_4_728(g):
    har(g, 'En skylt är 60 cm lång och 40 cm bred.')
    return enkel([li(r'Hela skylten: \(A=l\cdot b\)', mt(r'60\cdot40=2\,400')),
                  li(r'Hålet: \(A=\pi r^2\)', mt(r'\pi\cdot10^2=100\pi\approx314')),
                  li('Dra bort hålet', mt(r'2\,400-314\approx2\,086'))], 'Cirka 2 090 cm²', **EX)


def u_4_733(g):
    har(g, 'Den nedre delen av ett fönster är en rektangel')
    return enkel([li('De raka delarna', p('Rektangelns översida ingår inte, eftersom halvcirkeln sitter där.'),
                     mt(r'100+80+100=280')),
                  li(r'Halva cirkelns omkrets: \(\frac{\pi d}{2}\)', mt(r'\frac{\pi\cdot80}{2}=40\pi\approx125{,}7')),
                  li('Lägg ihop', mt(r'280+125{,}7\approx406'))], 'Cirka 406 cm', **EX)


# ================================================================== ritningar och arbetsliv
def u_4_588(g):
    har(g, 'Ett rum ska få nytt laminatgolv.')
    nara(18.5 * 1.1 / 2.2, 9.25)
    return enkel([li(r'Golvarean: hela rektangeln minus hörnet', mt(r'5{,}0\cdot4{,}0-1{,}5\cdot1{,}0=20-1{,}5=18{,}5')),
                  li('Lägg till 10 % spill: förändringsfaktorn 1,10', mt(r'18{,}5\cdot1{,}10=20{,}35')),
                  li('Antal paket', mt(r'\frac{20{,}35}{2{,}2}\approx9{,}25'),
                     p('Det går inte att köpa en del av ett paket, så det behövs 10 paket.'))], '10 paket')


def u_4_589(g):
    har(g, 'En vägg som är 2,40 m bred och 1,50 m hög ska kaklas')
    return enkel([li('Plattor på bredden', mt(r'\frac{240}{20}=12')),
                  li('Rader på höjden', mt(r'\frac{150}{20}=7{,}5'), p('Det blir 7 hela rader och en kapad rad, alltså 8 rader.')),
                  li('Antal plattor', mt(r'12\cdot8=96'))], '96 plattor')


def u_4_590(g):
    har(g, 'På en ritning i skala 1 : 50 är ett förråd 9,0 cm långt och 6,0 cm brett.')
    return enkel([li('Verkliga längder: gånger 50', al(r'9{,}0\cdot50=450\text{ cm}=4{,}5\text{ m}', r'6{,}0\cdot50=300\text{ cm}=3{,}0\text{ m}')),
                  li(r'Golvets area: \(A=l\cdot b\)', mt(r'A=4{,}5\cdot3{,}0=13{,}5')),
                  li(r'Kontroll med areaskalan \(50^2=2\,500\)', p(r'På ritningen är arean \(9{,}0\cdot6{,}0=54\) cm². I verkligheten blir '
                                                                     r'den 2 500 gånger så stor:'),
                     mt(r'54\cdot2\,500=135\,000\text{ cm}^2=13{,}5\text{ m}^2'))],
                 '13,5 m²')


def u_4_591(g):
    har(g, 'Hur långt staket behövs för att hägna in hela tomten i figuren?')
    return enkel([li('Den sneda sidan är en hypotenusa', p('Kateterna är \\(20-14=6\\) m och 12 m.')),
                  li(r'Pythagoras sats: \(c^2=6^2+12^2\)', mt(r'c=\sqrt{36+144}=\sqrt{180}\approx13{,}4')),
                  li('Tomtens omkrets', mt(r'20+12+14+13{,}4\approx59{,}4'))], 'Cirka 59,4 m',
                 rättSvar=46 + math.sqrt(180), **EX)


def u_4_592(g):
    har(g, 'En skiva har arean 3 500 cm².')
    return enkel([li(r'En kvadratmeter: \(1\text{ m}^2=100\text{ cm}\cdot100\text{ cm}\)', mt(r'1\text{ m}^2=10\,000\text{ cm}^2')),
                  li('Dela med 10 000', mt(r'\frac{3\,500}{10\,000}=0{,}35'))], '0,35 m²')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    lika(len(ANDRINGAR), 39)
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
