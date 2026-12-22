r"""Kvalitetslyft fas 5, Ma2c: grafisk lösning av ekvationssystem, sista delen 1.1625–1.1656 (32 uppgifter,
2026-12-21).

Serien byggdes 2026-12-10 och hade redan steglistor, men nio avläsningskort hade samma mallrubrik (”Lösningen är
skärningspunkten \((x,\ y)\), som ligger på båda linjerna”), kontrollerna stod med \qquad på en rad, flera steg
hade ⇒-kedjor och fem rubriker hette bara ”Kontroll”. Nu säger rubriken var linjerna korsar varandra och hur
punkten läses av, kontrollen har en rad per linje, och ⇒-kedjorna är delade i en rad per steg. 1.1645 räknar ut
det exakta värdet med additionsmetoden. Ledtrådar skriver \(x\), \(y\), \(k\) och \(m\) som matematik. Linjerna i
figurerna är kontrollerade mot facit. Svaren och flervalen är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-grafisk-losning-d-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'grafisk_losning_ekvationssystem'
PQ = r'x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def kontroll(rubrik, l1, y1, l2, y2):
    """Sätt in punkten i båda linjernas ekvationer."""
    return li(rubrik, p(rf'Linjen \({l1}\):'), mt(y1), p(rf'Linjen \({l2}\):'), mt(y2))


def u_1_1625(g):
    return en(
        [li(r'Linjerna korsar varandra i \((2,4)\)',
            p(r'Rakt ner till \(x\)-axeln: \(x=2\). Rakt åt vänster till \(y\)-axeln: \(y=4\).')),
         kontroll(r'Kontroll: sätt in \(x=2\) i båda ekvationerna',
                  r'y=x+2', r'y=2+2=4', r'y=-2x+8', r'y=-2\cdot2+8=4')],
        xy(2, 4),
        r'Leta upp punkten där linjerna korsar varandra och läs av båda koordinaterna.')


def u_1_1626(g):
    return en(
        [li(r'Den stigande och den fallande linjen möts i \((3,1)\)',
            p(r'Punkten ligger tre steg åt höger och ett steg upp från origo.')),
         kontroll(r'Kontroll med \(x=3\)', r'y=x-2', r'y=3-2=1', r'y=-2x+7', r'y=-2\cdot3+7=1')],
        xy(3, 1),
        r'Lösningen är punkten som ligger på båda linjerna.')


def u_1_1627(g):
    return en(
        [li(r'Linjerna skär varandra till vänster om \(y\)-axeln, i \((-2,2)\)',
            p(r'Två steg åt vänster från origo ger \(x=-2\), två steg upp ger \(y=2\).')),
         kontroll(r'Kontroll med \(x=-2\)', r'y=x+4', r'y=-2+4=2', r'y=-x', r'y=-(-2)=2')],
        xy(-2, 2),
        r'Skärningspunkten ligger till vänster om \(y\)-axeln, så \(x\) är negativt.')


def u_1_1628(g):
    return en(
        [li(r'På den blå linjen är alltid \(y=-3\)',
            p(r'Linjen är parallell med \(x\)-axeln. Den röda linjen \(y=2x+1\) korsar den där \(x=-2\).')),
         li(r'Kontroll: sätt in \(x=-2\) i \(y=2x+1\)', mt(r'y=2\cdot(-2)+1=-3'))],
        xy(-2, -3),
        r'På den blå linjen är \(y\) alltid \(-3\). Var korsar den röda linjen den?')


def u_1_1629(g):
    return en(
        [li(r'Linjerna \(y=2x+1\) och \(y=-x+4\) korsar varandra i \((1,3)\)',
            p(r'Bara skärningspunkten ligger på båda linjerna. De andra punkterna ligger där en av linjerna skär '
              r'en axel.')),
         kontroll(r'Kontroll med \(x=1\)', r'y=2x+1', r'y=2\cdot1+1=3', r'y=-x+4', r'y=-1+4=3')],
        r'\((1,\ 3)\)',
        r'Bara en punkt ligger på båda linjerna.')


def u_1_1630(g):
    return en(
        [li(r'Leta efter kolumnen där båda raderna har samma \(y\)',
            p(r'När \(x=3\) ger båda ekvationerna \(y=7\). Där skulle linjerna korsa varandra.')),
         li(r'Kontroll med \(x=3\)', *rader(r'y=3\cdot3-2=7', r'y=3+4=7'))],
        xy(3, 7),
        r'Leta efter kolumnen där de två raderna har samma värde.')


def u_1_1631(g):
    return en(
        [li(r'Graferna A och B korsar varandra vid \(x=15\) km',
            p(r'Från skärningspunkten rakt ner till km-axeln: 15 km. Rakt åt vänster till kr-axeln: 220 kr.')),
         li(r'Kontroll: A kostar \(100+8x\) kr och B \(40+12x\) kr för \(x\) km',
            *rader(r'100+8\cdot15=220', r'40+12\cdot15=220'))],
        r'En resa på 15 km kostar lika mycket hos båda bolagen.',
        r'Var har graferna samma höjd? Läs av antalet kilometer på den liggande axeln.')


def u_1_1632(g):
    return en(
        [li(r'\(L_1\) och \(L_2\) korsar varandra i \((3,4)\)',
            p(r'\(L_3\) ingår inte i systemet, så dess skärningspunkter med de andra linjerna räknas inte.')),
         kontroll(r'Kontroll: \(L_1\) är \(y=x+1\) och \(L_2\) är \(y=-x+7\)',
                  r'y=x+1', r'y=3+1=4', r'y=-x+7', r'y=-3+7=4')],
        xy(3, 4),
        r'Titta bara på den blå linjen \(L_1\) och den röda linjen \(L_2\).')


def u_1_1633(g):
    return en(
        [li(r'Ekvationen \(0{,}5x+1=4\) gäller där linjerna har samma \(y\)',
            p(r'Den lutande linjen når höjden \(y=4\) i punkten \((6,4)\). Lösningen är \(x\)-koordinaten.')),
         li(r'Kontroll med \(x=6\)', mt(r'0{,}5\cdot6+1=4'))],
        r'\(x=6\)',
        r'Vänsterledet är den lutande linjen och högerledet linjen \(y=4\). Var möts de?')


def u_1_1634(g):
    return en(
        [li(r'Linjerna \(x+y=5\) och \(x-y=1\) korsar varandra i \((3,2)\)',
            p(r'Det spelar ingen roll att ekvationerna inte står på formen \(y=kx+m\). Skärningspunkten avläses '
              r'på samma sätt.')),
         li(r'Kontroll med \(x=3\) och \(y=2\)', *rader(r'3+2=5', r'3-2=1'))],
        xy(3, 2),
        r'Det spelar ingen roll hur ekvationerna är skrivna. Lösningen är skärningspunkten.')


def u_1_1635(g):
    return en(
        [li(r'\(f(x)=g(x)\) där graferna skär varandra',
            p(r'Graferna korsar varandra i \((5,5)\). Där har funktionerna samma värde, så \(x=5\).')),
         li(r'Kontroll med \(f(x)=2x-5\) och \(g(x)=-x+10\)',
            *rader(r'f(5)=2\cdot5-5=5', r'g(5)=-5+10=5'))],
        r'\(x=5\)',
        r'Där graferna korsar varandra har funktionerna samma värde.')


def u_1_1636(g):
    return en(
        [li(r'I GeoGebra: rita båda linjerna och skriv \(\text{Skärning}(f,\ g)\)',
            p(r'Skriv \(f(x)=1.2x+0.4\) och \(g(x)=-0.8x+5.4\). GeoGebra ger punkten \((2{,}5;\ 3{,}4)\).')),
         kontroll(r'Kontroll med \(x=2{,}5\)', r'y=1{,}2x+0{,}4', r'y=1{,}2\cdot2{,}5+0{,}4=3{,}4',
                  r'y=-0{,}8x+5{,}4', r'y=-0{,}8\cdot2{,}5+5{,}4=3{,}4')],
        r'Skärningspunkten är \((2{,}5;\ 3{,}4)\).',
        r'Skriv in båda ekvationerna och låt programmet hitta skärningen.')


def u_1_1637(g):
    return en(
        [li(r'Varje ruta är 0,5: linjerna korsar varandra i \((1{,}5;\ 2)\)',
            p(r'Skärningspunkten ligger tre rutor åt höger och fyra rutor upp från origo.'),
            *rader(r'x=3\cdot0{,}5=1{,}5', r'y=4\cdot0{,}5=2')),
         kontroll(r'Kontroll med \(x=1{,}5\)', r'y=x+0{,}5', r'y=1{,}5+0{,}5=2', r'y=-x+3{,}5',
                  r'y=-1{,}5+3{,}5=2')],
        xy('1{,}5', 2),
        r'Titta noga på talen vid axlarna. Varje ruta är inte 1.')


def u_1_1638(g):
    return en(
        [li(r'De möts där graferna korsar varandra, i \((2,8)\)',
            p(r'Att mötas betyder att vara lika långt från skolan vid samma tid \(t\). Rakt ner till tidsaxeln: '
              r'2 h. Rakt åt vänster till sträckaxeln: 8 km.')),
         li(r'Kontroll: Anna är \(s=4t\) km och Bo \(s=12-2t\) km från skolan',
            *rader(r'4\cdot2=8', r'12-2\cdot2=8'))],
        r'De möts efter 2 h, 8 km från skolan.',
        r'Att mötas betyder att vara på samma ställe vid samma tid.')


def u_1_1639(g):
    return en(
        [li(r'Ekvationen \(3x-2=x+4\) gäller där linjerna har samma \(y\)',
            p(r'Linjerna korsar varandra i \((3,7)\). Där har båda leden värdet 7.')),
         li(r'Ekvationens obekanta är \(x\), så Erik ska läsa av \(x=3\)',
            *rader(r'3\cdot3-2=7', r'3+4=7'),
            p(r'\(y\)-koordinaten 7 är ledens gemensamma värde, inte ekvationens lösning.'))],
        r'Skärningspunktens \(x\)-koordinat',
        r'Vilken bokstav är den obekanta i ekvationen?')


def u_1_1640(g):
    return en(
        [li(r'Linjerna korsar varandra i tredje kvadranten, i \((-2,-1)\)',
            p(r'Två steg åt vänster och ett steg ner från origo.')),
         kontroll(r'Kontroll med \(x=-2\)', r'y=-2x-5', r'y=-2\cdot(-2)-5=-1', r'y=x+1', r'y=-2+1=-1')],
        xy(-2, -1),
        r'Båda koordinaterna är negativa. Räkna rutorna från origo.')


def u_1_1641(g):
    return en(
        [li(r'Kostnaderna för \(x\) kWh: \(y=15+3{,}2x\) och \(y=3{,}8x\)',
            p(r'Rita båda linjerna i GeoGebra och skriv \(\text{Skärning}(f,\ g)\). GeoGebra ger \((25,\ 95)\).')),
         li(r'Kontroll: båda stationerna tar 95 kr för 25 kWh',
            *rader(r'15+3{,}2\cdot25=95', r'3{,}8\cdot25=95'))],
        r'Laddningen kostar lika mycket vid 25 kWh.',
        r'Skriv kostnaden för varje station som en linje och sök skärningen.')


def u_1_1642(g):
    return en(
        [li(r'Skärningspunkten ligger på \(y=4x-2\) där \(x=2\)', mt(r'y=4\cdot2-2=6'),
            p(r'Punkten är \((2,6)\).')),
         li(r'Linjen genom origo har formen \(y=kx\) och går genom \((2,6)\)', *rader(r'6=k\cdot2', r'k=3')),
         li(r'Kontroll: \(y=3x\) ger \(y=6\) när \(x=2\)', mt(r'3\cdot2=6'))],
        r'\(y=3x\)',
        r'Bestäm först \(y\) i skärningspunkten. En linje genom origo har \(m=0\).')


def u_1_1643(g):
    return en(
        [li(r'Linjerna korsar varandra under \(x\)-axeln, i \((4,-1)\)',
            p(r'Rakt upp till \(x\)-axeln: \(x=4\). Rakt åt vänster till \(y\)-axeln: \(y=-1\).')),
         li(r'Kontroll: sätt in \(x=4\) och \(y=-1\) i båda ekvationerna',
            *rader(r'4+2\cdot(-1)=2', r'3\cdot4-(-1)=13'))],
        xy(4, -1),
        r'Läs av skärningspunkten. Sätt sedan in den i båda ekvationerna.')


def u_1_1644(g):
    return en(
        [li(r'\(x^2=x+2\) gäller där kurvan och linjen skär varandra',
            p(r'De skär varandra i \((-1,1)\) och \((2,4)\). Lösningarna är \(x\)-koordinaterna.')),
         li(r'Kontroll: båda leden får samma värde i båda punkterna',
            p(r'\(x=-1\):'), *rader(r'(-1)^2=1', r'-1+2=1'), p(r'\(x=2\):'), *rader(r'2^2=4', r'2+2=4')),
         li(rf'Alternativ med pq-formeln: \({PQ}\)',
            p(r'Normalform \(x^2-x-2=0\) ger \(p=-1\) och \(q=-2\).'),
            *rader(r'x=\frac12\pm\sqrt{\frac14+2}', r'x=\frac12\pm\frac32'))],
        r'\(x=-1\) och \(x=2\)',
        r'Kurvan och linjen skär varandra i två punkter. Läs av \(x\) i båda.')


def u_1_1645(g):
    return en(
        [li(r'I GeoGebra: skriv in båda ekvationerna och använd \(\text{Skärning}\)',
            p(r'GeoGebra ger skärningspunkten \((2{,}82;\ 1{,}77)\) med två decimaler.')),
         li(r'Kontroll i \(3x+2y=12\)', mt(r'3\cdot2{,}82+2\cdot1{,}77=12{,}00')),
         li(r'Exakt lösning med additionsmetoden: multiplicera \(3x+2y=12\) med 2',
            *rader(r'6x+4y=24', r'(6x+4y)+(5x-4y)=24+7', r'11x=31', r'x=\frac{31}{11}\approx2{,}82'),
            p(r'Insättning i \(3x+2y=12\) ger \(y=\frac{39}{22}\approx1{,}77\).'))],
        r'\(x\approx2{,}82\) och \(y\approx1{,}77\)',
        r'Ekvationerna kan skrivas in som de står. Skärningen går inte att läsa av exakt för hand.')


def u_1_1646(g):
    return en(
        [li(r'På linjen \(x=-1\) är \(x\) alltid \(-1\)',
            p(r'Linjen är parallell med \(y\)-axeln. Den blå linjen \(y=2x+5\) korsar den i \((-1,3)\).')),
         li(r'Kontroll: sätt in \(x=-1\) i \(y=2x+5\)', mt(r'y=2\cdot(-1)+5=3'))],
        xy(-1, 3),
        r'Linjen \(x=-1\) är parallell med \(y\)-axeln. Var korsar den blå linjen den?')


def u_1_1647(g):
    return en(
        [li(r'\(L_1\) går genom \((0,1)\) och \((2,4)\): \(k=\dfrac{\Delta y}{\Delta x}\)',
            *rader(r'k=\frac{4-1}{2-0}=1{,}5', r'L_1:\ y=1{,}5x+1')),
         li(r'\(L_2\) går genom \((0,5)\) och \((5,0)\)',
            *rader(r'k=\frac{0-5}{5-0}=-1', r'L_2:\ y=-x+5')),
         li(r'I skärningspunkten har linjerna samma \(y\)',
            *rader(r'1{,}5x+1=-x+5', r'2{,}5x=4', r'x=1{,}6')),
         li(r'Sätt in \(x=1{,}6\) i båda linjerna',
            *rader(r'y=-1{,}6+5=3{,}4', r'y=1{,}5\cdot1{,}6+1=3{,}4'))],
        r'Linjerna skär varandra i \((1{,}6;\ 3{,}4)\).',
        r'Läs av två tydliga punkter på varje linje och bestäm \(k\) och \(m\).')


def u_1_1648(g):
    return en(
        [li(r'Skriv \(4x+2y=7\) på formen \(y=kx+m\)', *rader(r'2y=-4x+7', r'y=-2x+3{,}5')),
         li(r'Linjer som aldrig skär varandra är parallella och har samma \(k\)',
            p(r'Med \(a=-2\) har båda linjerna \(k=-2\). De har olika \(m\), 2 och 3,5, så de är inte samma '
              r'linje.'))],
        r'\(a=-2\)',
        r'Lös ut \(y\) ur den andra ekvationen. Vad gäller för \(k\) hos parallella linjer?')


def u_1_1649(g):
    return en(
        [li(r'Modeller för antalet invånare efter \(x\) år',
            *rader(r'A:\ y=12\,400+150x', r'B:\ y=15\,100-120x'),
            p(r'Rita båda linjerna i GeoGebra och använd \(\text{Skärning}\). GeoGebra ger \((10;\ 13\,900)\).')),
         li(r'Kontroll: båda orterna har 13 900 invånare efter 10 år',
            *rader(r'12\,400+150\cdot10=13\,900', r'15\,100-120\cdot10=13\,900'))],
        r'Efter 10 år har båda orterna 13 900 invånare.',
        r'Skriv invånarantalet i varje ort som en linjär modell och sök skärningen.')


def u_1_1650(g):
    return en(
        [li(r'Hörnet till höger är skärningspunkten: \(x+1=-x+5\)',
            *rader(r'2x=4', r'x=2', r'y=2+1=3')),
         li(r'Basen ligger på \(y\)-axeln, mellan \(y=1\) och \(y=5\)', mt(r'b=5-1=4')),
         li(r'Höjden är avståndet från \(y\)-axeln till hörnet: \(A=\dfrac{b\cdot h}{2}\)',
            p(r'Hörnet har \(x=2\), så \(h=2\).'), mt(r'A=\frac{4\cdot2}{2}=4'))],
        r'Triangeln har arean 4 areaenheter.',
        r'Använd sidan längs \(y\)-axeln som bas. Höjden är skärningspunktens \(x\)-koordinat.')


def u_1_1651(g):
    return en(
        [li(r'Lösningarna är skärningspunkterna mellan kurvan och linjen',
            p(r'De skär varandra i \((-2,1)\) och \((4,13)\).')),
         li(r'Kontroll: punkterna ligger både på \(y=x^2-3\) och på \(y=2x+5\)',
            p(r'\((-2,1)\):'), *rader(r'(-2)^2-3=1', r'2\cdot(-2)+5=1'),
            p(r'\((4,13)\):'), *rader(r'4^2-3=13', r'2\cdot4+5=13')),
         li(rf'Alternativ med pq-formeln: \({PQ}\)',
            p(r'Sätt uttrycken lika och skriv på normalform:'), *rader(r'x^2-3=2x+5', r'x^2-2x-8=0'),
            p(r'Med \(p=-2\) och \(q=-8\):'), *rader(r'x=1\pm\sqrt{1+8}', r'x=1\pm3'))],
        r'\(x=-2\) och \(x=4\). Lösningarna är \((-2,\ 1)\) och \((4,\ 13)\).',
        r'Systemet har två lösningar, en för varje skärningspunkt.')


def u_1_1652(g):
    return en(
        [li(r'Hörnen är linjernas skärningspunkter, parvis',
            p(r'Använd \(\text{Skärning}\) för varje par av linjer. GeoGebra ger \(A=(2,\ 4)\), \(B=(-6,\ -4)\) '
              r'och \(C=(3{,}6;\ 0{,}8)\).')),
         li(r'Kontroll av \(B\): \(x+2=0{,}5x-1\)', *rader(r'0{,}5x=-3', r'x=-6', r'y=-6+2=-4')),
         li(r'Rita triangeln med \(\text{Polygon}(A,\ B,\ C)\)', p(r'GeoGebra visar arean 19,2.'))],
        r'Triangeln har arean 19,2 areaenheter.',
        r'Hörnen är punkterna där två av linjerna skär varandra. Det finns tre sådana punkter.')


def u_1_1653(g):
    return en(
        [li(r'Kostnader för \(x\) besök: \(A=400+20x\), \(B=150+45x\), \(C=650\)',
            p(r'C är billigast där dess linje ligger under både A och B.')),
         li(r'C under B: \(150+45x\gt 650\)', *rader(r'45x\gt 500', r'x\gt 11{,}1')),
         li(r'C under A: \(400+20x\gt 650\)', *rader(r'20x\gt 250', r'x\gt 12{,}5')),
         li(r'Båda villkoren gäller från 13 besök',
            p(r'Med 13 besök:'), *rader(r'A=400+20\cdot13=660', r'B=150+45\cdot13=735'),
            p(r'C kostar 650 kr och är billigast. Med 12 besök kostar A 640 kr, mindre än C.'))],
        r'C är billigast från 13 besök i månaden.',
        r'C måste vara billigare än både A och B. Vilken linje skär C sist?')


def u_1_1654(g):
    return en(
        [li(r'Gemensamma punkter: \(x^2=2x+m\)', mt(r'x^2-2x-m=0')),
         li(rf'pq-formeln: \({PQ}\)', p(r'Med \(p=-2\) och \(q=-m\):'), mt(r'x=1\pm\sqrt{1+m}')),
         li(r'Exakt en lösning när talet under rottecknet är 0', *rader(r'1+m=0', r'm=-1')),
         li(r'Kontroll: med \(m=-1\) blir ekvationen en jämn kvadrat',
            *rader(r'x^2-2x+1=0', r'(x-1)^2=0'),
            p(r'Den enda lösningen är \(x=1\), och linjen tangerar kurvan i \((1,1)\).'))],
        r'\(m=-1\)',
        r'Sätt uttrycken lika. Hur många lösningar har en andragradsekvation när talet under rottecknet blir 0?')


def u_1_1655(g):
    return en(
        [li(r'Gemensamma punkter: \(x^2+4=kx\)', mt(r'x^2-kx+4=0')),
         li(rf'pq-formeln: \({PQ}\)', p(r'Med \(p=-k\) och \(q=4\):'),
            mt(r'x=\frac{k}{2}\pm\sqrt{\left(\frac{k}{2}\right)^2-4}')),
         li(r'Tangering: exakt en lösning när talet under rottecknet är 0',
            *rader(r'\left(\frac{k}{2}\right)^2=4', r'\frac{k}{2}=\pm2', r'k=\pm4'),
            p(r'Eftersom \(k\gt0\) är \(k=4\).')),
         li(r'Tangeringspunkten: \(x=\frac{k}{2}\)', *rader(r'x=2', r'y=4\cdot2=8')),
         li(r'Kontroll: punkten \((2,8)\) ligger på kurvan', mt(r'2^2+4=8'))],
        r'\(k=4\) och tangeringspunkten är \((2,\ 8)\).',
        r'Tangering betyder exakt en gemensam punkt.')


def u_1_1656(g):
    return en(
        [li(r'Basen ligger på \(y\)-axeln mellan \(y=1\) och \(y=7\)', mt(r'b=7-1=6')),
         li(r'Höjden är \(|x|\) för skärningspunkten: \(\dfrac{6\cdot|x|}{2}=9\)',
            *rader(r'|x|=3', r'x=3\ \text{eller}\ x=-3')),
         li(r'Skärningspunkten: \(ax+1=-x+7\)', *rader(r'(a+1)x=6', r'x=\frac{6}{a+1}')),
         li(r'Lös \(\dfrac{6}{a+1}=3\) och \(\dfrac{6}{a+1}=-3\)',
            *rader(r'a+1=2\ \text{ ger }\ a=1', r'a+1=-2\ \text{ ger }\ a=-3')),
         li(r'Kontroll: skärningspunkten har \(x=3\) respektive \(x=-3\)',
            p(r'\(a=1\):'), *rader(r'x+1=-x+7', r'x=3'),
            p(r'\(a=-3\):'), *rader(r'-3x+1=-x+7', r'x=-3'))],
        r'\(a=-3\) och \(a=1\)',
        r'Sidan längs \(y\)-axeln är basen. Skärningspunkten kan ligga på båda sidor om \(y\)-axeln.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
