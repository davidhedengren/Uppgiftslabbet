r"""Kvalitetslyft fas 5, Ma2c: koordinatgeometri_problemlosning, andra delen 3.268–3.2164 (37 uppgifter, 2026-12-22).

Förut:
- Facit var stycken eller rubriker som ”Sidornas längder”, ”Arean”, ”Lös”, ”Kontroll” och ”Förenkla”. Flera rader
  hade \qquad, \quad, \Rightarrow eller gathered.
- Ledtråden i 3.362 påstod att basen \(AB\) ligger på \(x\)-axeln, men den ligger på linjen \(y=-1\).
- Svaren skrev ”a.e.”, ”ca” och ”ungefär”.

Nu:
- Numrerade steg med rubriker för just uppgiften. Avståndsformeln, mittpunktsformeln, areaformlerna och
  Pythagoras sats står utskrivna i rubrikerna.
- En räkning per rad. I 3.2044 får de tre trianglarna utanför fyrhörningen var sin rad.
- Ledtrådarna har bokstäver och koordinater i matematikläge, och 3.362 är rättad.
- 3.2042 och 3.2114 har fått figurer med de givna punkterna. 3.2046 får ingen figur, eftersom en punkt \(C\) i
  rutnätet skulle avslöja eller vilseleda om \(k\). 3.2043 får ingen figur, eftersom det som prövas är att hitta
  linjens skärningar med axlarna.

Svaren och alternativen är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-koordgeo-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, BLA, INK  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import koordfig  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'koordinatgeometri_problemlosning'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MP = r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\)'
PYT = r'Pythagoras sats: \(a^2+b^2=c^2\)'
TRI = r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)'
REKT = r'Rektangelns area: \(A=b\cdot h\)'
OMKR = r'Rektangelns omkrets: \(O=2b+2h\)'


def u_3_268(g):
    return enkel([li(r'Basen \(AB\) ligger på \(x\)-axeln', mt(r'b=10-0=10')),
                  li(r'Höjden är \(C\):s avstånd till \(x\)-axeln', mt(r'h=6')),
                  li(TRI, mt(r'A=\frac{10\cdot6}{2}=30'))],
                 '30 areaenheter.',
                 r'\(AB\) ligger på \(x\)-axeln. Läs av basens längd och hur högt \(C\) ligger över \(x\)-axeln.')


def u_3_269(g):
    return enkel([li(r'\(A\) och \(B\) har samma \(y\)-koordinat', p(r'Sträckan \(AB\) är vågrät.')),
                  li(r'Längden är skillnaden i \(x\)-led', mt(r'AB=8-2=6'))],
                 '6 längdenheter.',
                 r'När \(y\)-koordinaterna är lika räcker det att jämföra \(x\)-koordinaterna.')


def u_3_287(g):
    return enkel([li(r'\(AB\) är vågrät och \(BC\) lodrät', mt(r'AB=7-1=6'), mt(r'BC=5-1=4')),
                  li(r'Hypotenusan \(AC\) med Pythagoras sats: \(AC^2=AB^2+BC^2\)', mt(r'AC=\sqrt{6^2+4^2}'),
                     mt(r'AC=\sqrt{52}=2\sqrt{13}')),
                  li(r'Omkretsen är summan av sidorna', mt(r'O=6+4+2\sqrt{13}'), mt(r'O=10+2\sqrt{13}'))],
                 r'\(10+2\sqrt{13}\) längdenheter.',
                 r'Bestäm först de två sidor som är vågräta eller lodräta. Använd Pythagoras sats för den tredje.')


def u_3_288(g):
    return enkel([li(r'Bredden ur \(x\)-koordinaterna', mt(r'b=6-1=5')),
                  li(r'Höjden ur \(y\)-koordinaterna', mt(r'h=5-2=3')),
                  li(REKT, mt(r'A=5\cdot3=15'))],
                 '15 areaenheter.',
                 r'Bestäm rektangelns bredd ur \(x\)-koordinaterna och höjden ur \(y\)-koordinaterna.')


def u_3_289(g):
    return enkel([li(MP, mt(r'x_M=\frac{-3+5}{2}=1'), mt(r'y_M=\frac{4+4}{2}=4'))],
                 r'\((1,4)\).',
                 r'Ta medelvärdet av \(x\)-koordinaterna och av \(y\)-koordinaterna.')


def u_3_290(g):
    return enkel([li(r'Basen \(AB\) ligger på \(x\)-axeln',
                     p(r'Höjden mot \(AB\) är det lodräta avståndet från \(C\) till \(x\)-axeln.')),
                  li(r'Avståndet till \(x\)-axeln är \(C\):s \(y\)-koordinat', mt(r'h=4'))],
                 '4 längdenheter.',
                 r'När basen ligger på \(x\)-axeln kan du läsa höjden ur \(C\):s \(y\)-koordinat.')


def u_3_319(g):
    return enkel([li(r'Längden i \(x\)-led', mt(r'b=5-(-3)=8')),
                  li(r'Bredden i \(y\)-led', mt(r'h=4-(-1)=5')),
                  li(REKT, mt(r'A=8\cdot5=40'))],
                 '40 m².',
                 r'Räkna sidornas längder som skillnader i \(x\)-led och \(y\)-led.')


def u_3_320(g):
    return enkel([li(r'Sidorna i en axelparallell rektangel är vågräta och lodräta',
                     p(r'\(AB\) är vågrät och \(BC\) lodrät. Då ligger \(D\) rakt ovanför \(A\) och i höjd med \(C\).')),
                  li(r'\(D\) får \(A\):s \(x\)-koordinat och \(C\):s \(y\)-koordinat', mt(r'x_D=2'), mt(r'y_D=5'))],
                 r'\(D=(2,5)\).',
                 r'Använd samma \(x\)-koordinat som \(A\) och samma \(y\)-koordinat som \(C\).')


def u_3_344(g):
    return enkel([li(r'\(C\) ligger mitt över \(AB\), så jämför \(AC\) och \(BC\)'),
                  li(AV, mt(r'AC=\sqrt{(2-0)^2+(3-0)^2}'), mt(r'AC=\sqrt{13}'), mt(r'BC=\sqrt{(2-4)^2+(3-0)^2}'),
                     mt(r'BC=\sqrt{13}')),
                  li(r'\(AC=BC\)', p(r'Två sidor är lika långa, så triangeln är likbent.'))],
                 'Ja',
                 'Jämför två sidlängder med avståndsformeln.')


def u_3_362(g):
    return enkel([li(r'\(AB\) är vågrät och kan vara bas', mt(r'b=6-(-2)=8')),
                  li(r'Höjden är avståndet i \(y\)-led från \(C\) ner till linjen \(y=-1\)', mt(r'h=8-(-1)=9')),
                  li(TRI, mt(r'A=\frac{8\cdot9}{2}=36'))],
                 '36 areaenheter.',
                 r'\(AB\) är vågrät och kan vara bas. Höjden räknas från \(C\) ner till linjen genom \(A\) och \(B\).')


def u_3_413(g):
    a = [li(r'Kalla \(P=(x,y)\). Avståndet 5 m med avståndsformeln, utan rottecken', mt(r'x^2+y^2=25'),
            mt(r'(x-8)^2+y^2=25')),
         li(r'Subtrahera ekvationerna, så försvinner \(y^2\)', mt(r'(x-8)^2-x^2=0'), mt(r'-16x+64=0'), mt(r'x=4')),
         li(r'Sätt in \(x=4\) i \(x^2+y^2=25\)', mt(r'16+y^2=25'), mt(r'y^2=9'), mt(r'y=\pm3'))]
    b = [li(r'Båda punkterna har samma \(x\)-koordinat som \(C=(4,8)\)',
            p(r'Avståndet till \(C\) är skillnaden i \(y\)-led.'), mt(r'(4,3):\ 8-3=5'), mt(r'(4,-3):\ 8-(-3)=11')),
         li(r'Bara \((4,-3)\) ligger 11 m från \(C\)',
            p(r'\(A\) och \(B\) ligger på \(x\)-axeln, så de två punkterna i a) är spegelbilder i \(x\)-axeln och '
              r'lika långt från \(A\) och \(B\). \(C\) ligger ovanför \(x\)-axeln och skiljer dem åt.'))]
    return delf(g, (a, r'\(P=(4,\,-3)\) eller \(P=(4,\,3)\).',
                    r'Kalla \(P=(x,y)\) och skriv avstånden till \(A\) och \(B\) med avståndsformeln. Subtrahera '
                    r'ekvationerna så att \(y^2\) försvinner.'),
                (b, r'\(P=(4,\,-3)\). Bara den punkten ligger 11 m från \(C\).',
                 r'Båda punkterna från a) har samma \(x\)-koordinat som \(C\). Jämför deras lodräta avstånd till '
                 r'\(C\).'))


def u_3_515(g):
    a = [li(AV, mt(r'AP=\sqrt{(4-0)^2+(0-3)^2}=5'), mt(r'PB=\sqrt{(8-4)^2+(5-0)^2}'), mt(r'PB=\sqrt{41}\approx6{,}40')),
         li(r'Lägg ihop och räkna om till meter (1 längdenhet = 100 m)', mt(r'5+6{,}40=11{,}40'),
            mt(r'11{,}40\cdot100\approx1140'))]
    b = [li(r"Spegla \(B\) i bäcken: \(B'=(8,-5)\)",
            p(r"För varje punkt \(P\) på \(x\)-axeln är \(PB=PB'\). Promenaden är lika lång som \(AP+PB'\).")),
         li(r"Kortast när \(A\), \(P\) och \(B'\) ligger på en rät linje",
            p(r"Den raka vägen från \(A\) till \(B'\) är kortare än alla omvägar.")),
         li(r"Linjen genom \(A=(0,3)\) och \(B'=(8,-5)\): \(k=\dfrac{\Delta y}{\Delta x}\)",
            mt(r'k=\frac{-5-3}{8-0}=-1'), mt(r'y=3-x')),
         li(r'Linjen skär bäcken där \(y=0\)', mt(r'0=3-x'), mt(r'x=3')),
         li(r"Promenadens längd är \(AB'\)", mt(r"AB'=\sqrt{8^2+8^2}=8\sqrt2"), mt(r'8\sqrt2\approx11{,}31'),
            mt(r'11{,}31\cdot100\approx1131'))]
    return delf(g, (a, 'Cirka 1 140 m.', r'Beräkna \(AP\) och \(PB\) var för sig med avståndsformeln.'),
                (b, r'Punkten \((3,0)\), cirka 1 131 m.',
                 r'Pröva några punkter först. Tänk sedan på hur bäcken skulle fungera som en spegel för tältet '
                 r'\(B\).'))


def u_3_663(g):
    return enkel([li(r'Triangeln är rätvinklig i origo', p(r'Kateterna ligger längs axlarna.'), mt(r'AB=6'),
                     mt(r'AC=7')),
                  li(TRI, p('Den ena kateten är bas och den andra höjd.'), mt(r'A=\frac{6\cdot7}{2}=21'))],
                 '21 areaenheter.',
                 'Kateterna ligger längs axlarna.')


def u_3_664(g):
    return enkel([li(r'Bredden ur \(x\)-koordinaterna', mt(r'b=4-(-2)=6')),
                  li(r'Höjden ur \(y\)-koordinaterna', mt(r'h=5-1=4')),
                  li(OMKR, mt(r'O=2\cdot6+2\cdot4=20'))],
                 '20 längdenheter.',
                 'Räkna ut bredden och höjden först.')


def u_3_665(g):
    return enkel([li(r'Sidan är 4', p(r'Från \((-6,2)\) till \((-2,2)\) ökar \(x\) med 4, och från \((-2,2)\) till '
                                       r'\((-2,6)\) ökar \(y\) med 4.')),
                  li(r'Det fjärde hörnet ligger rakt ovanför \((-6,2)\) och i höjd med \((-2,6)\)', mt(r'x=-6'),
                     mt(r'y=6'))],
                 r'\((-6,6)\).',
                 r'Det fjärde hörnet har samma \(x\)-koordinat som ett hörn och samma \(y\)-koordinat som ett annat.')


def u_3_666(g):
    return enkel([li(r'Höjden är det lodräta avståndet från toppen till \(x\)-axeln',
                     p(r'Det avståndet är toppens \(y\)-koordinat.'), mt(r'h=7'))],
                 '7 längdenheter.',
                 r'Hur långt ovanför \(x\)-axeln ligger toppen?')


def u_3_667(g):
    return enkel([li(r'En punkt på \(y\)-axeln har \(x\)-koordinaten 0',
                     p(r'Av punkterna i figuren gäller det bara \(Q=(0,4)\).'))],
                 r'\(Q=(0,4)\)',
                 r'Vilken \(x\)-koordinat har alla punkter på \(y\)-axeln?')


def u_3_668(g):
    return enkel([li(r'Avståndet till \(x\)-axeln är \(y\)-koordinatens belopp',
                     p(r'\(P=(5,-3)\) ligger 3 rutor under \(x\)-axeln.'), mt(r'|-3|=3'))],
                 '3 längdenheter.',
                 r'Gå rakt upp från \(P\) till \(x\)-axeln och räkna rutorna.')


def u_3_669(g):
    return enkel([li(r'Tecknen: \(x=-4<0\) och \(y=2>0\)',
                     p(r'Negativ \(x\)-koordinat och positiv \(y\)-koordinat ger en punkt uppe till vänster om origo. '
                       r'Det är andra kvadranten.'))],
                 'Andra kvadranten (II)',
                 r'Titta på tecknen för \(x\) och \(y\).')


def u_3_670(g):
    return enkel([li(r'\(A\) och \(B\) har samma \(x\)-koordinat', p(r'Sträckan \(AB\) är lodrät.')),
                  li(r'Längden är skillnaden i \(y\)-led', mt(r'AB=5-(-2)=7'))],
                 '7 längdenheter.',
                 r'Räkna rutorna från \(y=-2\) upp till \(y=5\).')


def u_3_671(g):
    return enkel([li(r'Den lodräta sidan \(AB\) är bas', mt(r'b=9-1=8')),
                  li(r'Höjden är det vågräta avståndet från \(C\) till \(AB\)', mt(r'h=6-2=4')),
                  li(TRI, mt(r'A=\frac{8\cdot4}{2}=16'))],
                 '16 areaenheter.',
                 'Använd den lodräta sidan som bas.')


def u_3_673(g):
    return enkel([li(r'\(AB\) ligger längs \(x\)-axeln och är vågrät', p(r'\(A\) och \(B\) har \(y\)-koordinaten 0.')),
                  li(r'\(BC\) är lodrät', p(r'\(B\) och \(C\) har \(x\)-koordinaten 4.')),
                  li(r'En vågrät och en lodrät sida möts i en rät vinkel', p(r'Vinkeln vid \(B\) är rät.'))],
                 r'Ja, vinkeln vid \(B\) är rät',
                 r'Titta på riktningen hos sidorna \(AB\) och \(BC\).')


def u_3_2041(g):
    return enkel([li(r'Två hörn har \(y=1\), så den sidan är vågrät och kan vara bas', mt(r'b=9-0=9')),
                  li(r'Höjden från \((4,7)\) ner till linjen \(y=1\)', mt(r'h=7-1=6')),
                  li(TRI, mt(r'A=\frac{9\cdot6}{2}=27'))],
                 '27 areaenheter.',
                 r'Två hörn har samma \(y\)-koordinat. Använd den sidan som bas.')


FIG_2042 = koordfig((0, 9), (0, 7), [(1, 1, 'A(1, 1)', 4, 20), (6, 2, 'B(6, 2)', 22, 16), (8, 6, 'C(8, 6)', -30, -8)],
                    'Koordinatsystem med punkterna A(1, 1), B(6, 2) och C(8, 6) och sidorna AB och BC',
                    linjer=[(1, 1, 6, 2, BLA, None), (6, 2, 8, 6, BLA, None)])


def u_3_2042(g):
    t = g['t']
    assert t.count('</p>') == 1 and '<svg' not in t
    return enkel([li(r'Motstående sidor i en parallellogram är parallella och lika långa',
                     p(r'Förflyttningen från \(B\) till \(A\) är densamma som från \(C\) till \(D\).')),
                  li(r'Förflyttningen från \(B\) till \(A\)', mt(r'\Delta x=1-6=-5'), mt(r'\Delta y=1-2=-1')),
                  li(r'Samma förflyttning från \(C=(8,6)\)', mt(r'x_D=8-5=3'), mt(r'y_D=6-1=5')),
                  li(r'Kontroll med diagonalernas mittpunkter',
                     p(r'Mitten av \(AC\) är \((4{,}5;\ 3{,}5)\) och mitten av \(BD\) är också \((4{,}5;\ 3{,}5)\).'))],
                 r'\(D=(3,\ 5)\).',
                 r'Sidan \(DC\) ska vara lika lång som och parallell med \(AB\).',
                 t=t + FIG_2042)


def u_3_2043(g):
    return enkel([li(r'Linjen skär \(y\)-axeln där \(x=0\)', mt(r'y=-3\cdot0+9=9')),
                  li(r'Linjen skär \(x\)-axeln där \(y=0\)', mt(r'0=-3x+9'), mt(r'x=3')),
                  li(TRI, p(r'Triangeln är rätvinklig i origo med kateterna 3 och 9.'), mt(r'A=\frac{3\cdot9}{2}=13{,}5'))],
                 '13,5 areaenheter.',
                 r'Var skär linjen \(x\)-axeln och \(y\)-axeln?')


def u_3_2044(g):
    return enkel([li(r'Rita en rektangel runt fyrhörningen, från \((0,0)\) till \((8,5)\)', p('Rektangelns area är bredden gånger höjden.'),
                     mt(r'8\cdot5=40')),
                  li(r'Tre rätvinkliga trianglar ligger utanför fyrhörningen', mt(r'\text{höger nedre: }\frac{2\cdot4}{2}=4'),
                     mt(r'\text{höger övre: }\frac{6\cdot1}{2}=3'), mt(r'\text{vänster: }\frac{2\cdot5}{2}=5')),
                  li(r'Fyrhörningens area: rektangeln minus trianglarna', mt(r'A=40-4-3-5=28'))],
                 '28 areaenheter.',
                 'Rita en rektangel runt fyrhörningen och dra bort de rätvinkliga trianglarna som blir över.')


def u_3_2045(g):
    return enkel([li(r'Sidan i \(x\)-led', mt(r'b=5-(-2)=7')),
                  li(r'Sidan i \(y\)-led', mt(r'h=5-1=4')),
                  li(OMKR, mt(r'O=2\cdot7+2\cdot4=22'))],
                 '22 m.',
                 'Räkna ut sidornas längder ur koordinaterna.')


def u_3_2046(g):
    return enkel([li(r'\(AB\) är vågrät och är bas', mt(r'AB=5-1=4')),
                  li(r'Höjden från \(C\) ner till linjen \(y=2\)', p(r'\(k>2\), så \(C\) ligger ovanför \(AB\).'),
                     mt(r'h=k-2')),
                  li(TRI, mt(r'\frac{4(k-2)}{2}=14'), mt(r'2(k-2)=14'), mt(r'k-2=7'), mt(r'k=9'))],
                 r'\(k=9\).',
                 r'\(AB\) är vågrät. Hur hög måste triangeln vara?')


def u_3_2107(g):
    return enkel([li(r'Förflyttningen från skolan till simhallen', mt(r'\Delta x=11-(-1)=12'), mt(r'\Delta y=7-2=5')),
                  li(AV, mt(r'd=\sqrt{12^2+5^2}'), mt(r'd=\sqrt{169}=13'))],
                 '13 km.',
                 r'Räkna ut skillnaden i \(x\)-led och i \(y\)-led. Använd sedan Pythagoras sats.')


def u_3_2108(g):
    return enkel([li(MP, mt(r'x_M=\frac{-2+6}{2}=2'), mt(r'y_M=\frac{3+(-1)}{2}=1'))],
                 r'\((2,\ 1)\).',
                 r'Ta medelvärdet av \(x\)-koordinaterna och medelvärdet av \(y\)-koordinaterna.')


def u_3_2109(g):
    return enkel([li(r'Avståndet till butik \(A=(7,5)\) med avståndsformeln', mt(r'\sqrt{(7-1)^2+(5-2)^2}=\sqrt{45}'),
                     mt(r'\sqrt{45}\approx6{,}708')),
                  li(r'Avståndet till butik \(B=(-3,8)\) med avståndsformeln',
                     mt(r'\sqrt{(-3-1)^2+(8-2)^2}=\sqrt{52}'), mt(r'\sqrt{52}\approx7{,}211')),
                  li(r'Butik \(A\) ligger närmast. Skillnaden', mt(r'7{,}211-6{,}708\approx0{,}50'))],
                 '0,50 km.',
                 'Räkna ut båda avstånden med avståndsformeln innan du avrundar.')


def u_3_2110(g):
    return enkel([li(r'Avståndet från medelpunkten \((2,-1)\) till \((5,3)\) med avståndsformeln',
                     mt(r'd=\sqrt{(5-2)^2+(3-(-1))^2}'), mt(r'd=\sqrt{9+16}=5')),
                  li(r'Jämför med radien', p('Avståndet är lika med radien 5, så punkten ligger på cirkeln.'))],
                 'Ja, avståndet till medelpunkten är 5.',
                 'En punkt ligger på cirkeln om avståndet till medelpunkten är lika med radien.')


def u_3_2111(g):
    return enkel([li(r'Sträckan \(AB\) med avståndsformeln', mt(r'AB=\sqrt{6^2+8^2}=10')),
                  li(r'Sträckan \(BC\) med avståndsformeln', mt(r'BC=\sqrt{(11-6)^2+(-4-8)^2}'),
                     mt(r'BC=\sqrt{25+144}=13')),
                  li(r'Hela promenaden, med 1 enhet = 100 m', mt(r'10+13=23'), mt(r'23\cdot100=2300'))],
                 '2 300 m.',
                 'Räkna ut de två delsträckorna var för sig och lägg ihop dem.')


def u_3_2112(g):
    return enkel([li(r'Kvadratens sida \(s\) från \((1,0)\) till \((5,1)\) med avståndsformeln',
                     mt(r's^2=(5-1)^2+(1-0)^2'), mt(r's^2=16+1=17')),
                  li(r'Kvadratens area: \(A=s^2\)', p('Arean är sidan i kvadrat, så roten behövs inte.'), mt(r'A=17')),
                  li(r'Kontroll med en omskriven kvadrat med sidan 5',
                     p(r'Den omskrivna kvadraten har fyra rätvinkliga trianglar med kateterna 4 och 1 i hörnen.'),
                     mt(r'5^2-4\cdot\frac{4\cdot1}{2}=25-8=17'))],
                 '17 areaenheter.',
                 'Arean av en kvadrat är sidan i kvadrat. Du behöver inte dra roten ur.')


def u_3_2113(g):
    return enkel([li(r'Masten på \(y\)-axeln: \(P=(0,y)\)'),
                  li(r'Kvadrerade avstånd till husen med avståndsformeln', mt(r'd_1^2=(2-0)^2+(5-y)^2'),
                     mt(r'd_1^2=29-10y+y^2'), mt(r'd_2^2=(6-0)^2+(1-y)^2'), mt(r'd_2^2=37-2y+y^2')),
                  li(r'Lika avstånd: sätt uttrycken lika, och \(y^2\) tar ut varandra', mt(r'29-10y=37-2y'),
                     mt(r'-8y=8'), mt(r'y=-1')),
                  li(r'Kontroll: båda avstånden är \(\sqrt{40}\)', mt(r'2^2+6^2=40'), mt(r'6^2+2^2=40'))],
                 r'\(y=-1\).',
                 r'Kalla punkten \((0,y)\). Sätt kvadraterna på de två avstånden lika.')


FIG_2114 = koordfig((0, 12), (-2, 6), [(1, 1, 'A', -12, 16), (4, 5, 'B', 0, -10), (12, -1, 'C', 12, 16)],
                    'Koordinatsystem med stolparna A(1, 1), B(4, 5) och C(12, −1) och triangeln ABC', u=24, xtal_nere=True,
                    linjer=[(1, 1, 4, 5, BLA, None), (4, 5, 12, -1, BLA, None), (1, 1, 12, -1, INK, '6 4')])


def u_3_2114(g):
    t = g['t']
    assert '<svg' not in t
    return enkel([li(r'Sidorna i kvadrat med avståndsformeln', mt(r'AB^2=3^2+4^2=25'), mt(r'BC^2=8^2+6^2=100'),
                     mt(r'AC^2=11^2+2^2=125')),
                  li(r'Pythagoras sats omvänd: \(AB^2+BC^2=AC^2\)?', mt(r'25+100=125'),
                     p(r'Sambandet gäller. Vinkeln mitt emot \(AC\), vid \(B\), är rät.'))],
                 'Ja, eftersom AB² + BC² = AC².',
                 r'Räkna ut kvadraterna på alla tre sidorna. Vilken sida ligger mitt emot \(B\)?',
                 t=t + FIG_2114)


def u_3_2164(g):
    return enkel([li(r'Dela sexhörningen i sex trianglar från origo',
                     p(r'Alla hörn ligger på avståndet \(s\) från origo, och vinkeln vid origo är '
                       r'\(\frac{360^\circ}{6}=60^\circ\). Trianglarna är därför liksidiga med sidan \(s\).')),
                  li(r'En triangels höjd med Pythagoras sats', mt(r'h^2+\left(\frac s2\right)^2=s^2'),
                     mt(r'h=\sqrt{s^2-\frac{s^2}{4}}'), mt(r'h=\frac{\sqrt3}{2}s')),
                  li(TRI, mt(r'A_{\triangle}=\frac{s\cdot\frac{\sqrt3}{2}s}{2}=\frac{\sqrt3}{4}s^2')),
                  li(r'Sex trianglar', mt(r'A=6\cdot\frac{\sqrt3}{4}s^2'), mt(r'A=\frac{3\sqrt3}{2}s^2'))],
                 r'\(\frac{3\sqrt3}{2}s^2\).',
                 'Dela sexhörningen i trianglar från origo. Vilken sorts trianglar blir det?')


def ny_komm(g, kommentar):
    """Samma alternativ i samma ordning, med nya kommentarer till de felaktiga."""
    assert set(kommentar) == {a['txt'] for a in g['alternativ'] if not a['ratt']}, g['id']
    return [dict(a, kommentar=kommentar[a['txt']]) if a['txt'] in kommentar else dict(a) for a in g['alternativ']]


for _id, _komm in {
    '3.344': {'Nej': r'\(AC^2=4+9=13\) och \(BC^2=4+9=13\), så \(AC=BC\).'},
    '3.667': {r'\(P=(4,0)\)': r'\(P\) ligger på \(x\)-axeln.', r'\(R=(-3,-3)\)': r'\(R\) ligger inte på någon axel.',
              r'\(S=(2,2)\)': r'\(S\) ligger inte på någon axel.'},
    '3.673': {'Nej, ingen vinkel är rät': r'\(AB\) är vågrät och \(BC\) lodrät, så vinkeln vid \(B\) är rät.',
              r'Ja, vinkeln vid \(A\) är rät': r'Vid \(A\) möts \(AB\) och \(AC\), som inte är vinkelräta.',
              'Det går inte att avgöra utan att mäta': 'Koordinaterna räcker för att se vilka sidor som är vågräta '
                                                        'och lodräta.'},
    '3.2114': {'Nej, eftersom AB och BC är olika långa.': 'Sidorna behöver inte vara lika långa för att vinkeln ska '
                                                          'vara rät.',
               'Nej, eftersom AB² + AC² ≠ BC².': r'\(BC\) ligger inte mitt emot \(B\). Pröva \(AB^2+BC^2=AC^2\).',
               'Det går bara att avgöra med gradskiva.': 'Pythagoras sats omvänd räcker.'},
}.items():
    _fn = globals()['u_' + _id.replace('.', '_')]

    def _med_komm(g, _fn=_fn, _komm=_komm):
        return dict(_fn(g), alternativ=ny_komm(g, _komm))
    globals()['u_' + _id.replace('.', '_')] = _med_komm

ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
