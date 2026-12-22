r"""Kvalitetslyft fas 5, Ma2c: geometri_problemlosning, andra delen 3.650–3.2162 (36 uppgifter, 2026-12-22).

Förut:
- 3.650–3.661 hade korta stycken utan rubriker. 3.2047–3.2162 hade rubriker utan formler (”Ta skillnaden”,
  ”Lägg ihop”, ”Räkna sidorna och arean”), och flera rader med \Rightarrow, \qquad och gathered.
- 3.2101 skrev ”ungefär” i alternativen.

Nu:
- Numrerade steg där formeln eller satsen står i rubriken: cirkelns area och omkrets, cirkelbågens längd,
  vinkelsumman i triangel och fyrhörning, Pythagoras sats, randvinkelsatsen, areaskalan och areaformlerna.
- En räkning per rad.
- 3.2101 skriver ”cirka” i alternativen, och kommentarerna står i matematikläge. 3.2102 behåller raden om att
  50 m (en värdesiffra) godtas, enligt felrapporten 2026-11-05.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-geopl-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'geometri_problemlosning'
PYT = r'Pythagoras sats: \(a^2+b^2=c^2\)'
TRI = r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)'
REKT = r'Rektangelns area: \(A=b\cdot h\)'
CIRKEL = r'Cirkelns area: \(A=\pi r^2\)'
OMKR = r'Cirkelns omkrets: \(O=2\pi r\)'
VSUM = r'Vinkelsumman i en triangel: \(180^\circ\)'
RANDV = r'Randvinkelsatsen: \(\text{randvinkeln}=\dfrac{\text{medelpunktsvinkeln}}{2}\)'


def u_3_650(g):
    return enkel([li(r'Randvinkeln över en diameter är rät: \(\angle C=90^\circ\)'),
                  li(VSUM, mt(r'\angle B=180^\circ-90^\circ-35^\circ=55^\circ'))],
                 r'\(55^\circ\).')


def u_3_651(g):
    return enkel([li(RANDV, p(r'\(x\) och \(\angle AOB\) står på samma båge \(AB\).'), mt(r'x=\frac{100^\circ}{2}=50^\circ'))],
                 r'\(50^\circ\).')


def u_3_652(g):
    return enkel([li(r'En tangent är vinkelrät mot radien i tangeringspunkten: \(OA\perp\) tangenten',
                     p('Det gäller alla tangenter till en cirkel.'))],
                 r'\(90^\circ\).')


def u_3_653(g):
    return enkel([li(REKT + ' för hela rektangeln', mt(r'10\cdot6=60')),
                  li(r'Hörnet som saknas', mt(r'4\cdot3=12')),
                  li(r'Tomten är rektangeln minus hörnet', mt(r'60-12=48'))],
                 '48 m².')


def u_3_654(g):
    return enkel([li(r'Diagonalen \(AC\) delar parallellogrammet i två lika stora trianglar',
                     p(r'Trianglarna \(ABC\) och \(CDA\) har samma sidor och därför samma area.'),
                     mt(r'A_{ABC}=\frac{30}{2}=15'))],
                 '15 cm².')


def u_3_655(g):
    return enkel([li(r'Basvinklarna i en likbent triangel är lika stora'),
                  li(VSUM, mt(r'40^\circ+2x=180^\circ'), mt(r'2x=140^\circ'), mt(r'x=70^\circ'))],
                 r'\(70^\circ\).')


def u_3_656(g):
    return enkel([li(r'Vinkelsumman i en fyrhörning: \(360^\circ\)', mt(r'x=360^\circ-85^\circ-95^\circ-110^\circ'),
                     mt(r'x=70^\circ'))],
                 r'\(70^\circ\).')


def u_3_657(g):
    return enkel([li(r'Alternatvinklar vid parallella linjer är lika stora: \(x=65^\circ\)',
                     p(r'Vinklarna ligger på var sin sida om den skärande linjen, mellan de parallella linjerna.'),
                     mt(r'x=65^\circ'))],
                 r'\(x=65^\circ\).')


def u_3_658(g):
    return enkel([li(r'Likbelägna vinklar vid parallella linjer är lika stora',
                     p(r'Vid den nedre linjen är vinkeln intill \(x\) också \(65^\circ\).')),
                  li(r'Sidovinklar: \(x+65^\circ=180^\circ\)', mt(r'x=180^\circ-65^\circ=115^\circ'))],
                 r'\(x=115^\circ\).')


def u_3_659(g):
    return enkel([li(r'Gångarna är kordor som skär varandra i cirkeln'),
                  li(r'Kordasatsen: \(AP\cdot PB=CP\cdot PD\)', p('Med de tre kända delarna i figuren blir det'),
                     mt(r'12\cdot15=10\cdot x'))],
                 'Kordasatsen')


def u_3_660(g):
    return enkel([li(r'Väggen och marken bildar en rät vinkel',
                     p('Stegen, väggen och marken bildar en rätvinklig triangel där stegen är hypotenusan.')),
                  li(PYT, p('Med höjden på väggen och avståndet till foten som kateter får du stegens längd.'))],
                 'Pythagoras sats')


def u_3_661(g):
    return enkel([li(r'Rektangelns hörn är räta vinklar med spetsen på cirkeln',
                     p('En rät randvinkel står på en diameter, så rektangelns diagonal är en diameter.')),
                  li(r'Diametern: \(d=2r\)', mt(r'd=2\cdot5=10'))],
                 '10 cm.')


def u_3_2047(g):
    return enkel([li(r'Kalla kvadratens sida \(x\)', p(r'Då är \(EF=DF=x\).')),
                  li(r'Trianglarna \(EBF\) och \(DFC\) är likformiga',
                     p(r'Båda har en rät vinkel, och \(EB\parallel DF\) och \(EF\parallel DC\) ger lika vinklar.')),
                  li(r'Motsvarande sidor: \(\dfrac{EF}{EB}=\dfrac{DC}{DF}\)', mt(r'\frac{x}{9}=\frac{4}{x}'),
                     mt(r'x^2=9\cdot4=36')),
                  li(r'Kvadratens area är \(x^2\)', p(r'Du behöver inte räkna ut \(x\).'), mt(r'A=36'))],
                 '36 cm².',
                 r'Leta efter två likformiga trianglar utanför kvadraten. Kvadratens area är \(x^2\), så du behöver '
                 r'inte räkna ut \(x\).')


def u_3_2048(g):
    return enkel([li(r'Den stora cirkelns medelpunkt är \((10,10)\)',
                     p('Den tangerar båda axlarna och har radien 10 cm, så medelpunkten ligger 10 cm från varje axel.')),
                  li(r'Avståndsformeln från origo till \((10,10)\)', mt(r'\sqrt{10^2+10^2}=\sqrt{200}'),
                     mt(r'\sqrt{200}=10\sqrt2\approx14{,}142')),
                  li(r'Avståndet är \(r+10\), där \(r\) är den lilla radien',
                     p('Sträckan från origo går först genom den lilla cirkeln och sedan genom den stora.'),
                     mt(r'r=10\sqrt2-10\approx4{,}14'))],
                 '4,14 cm.')


def u_3_2049(g):
    return enkel([li(r'Kvadratens area: \(A=s^2\)', mt(r'8^2=64')),
                  li(CIRKEL + ', en fjärdedel', mt(r'\frac{\pi\cdot8^2}{4}=16\pi'), mt(r'16\pi\approx50{,}27')),
                  li(r'Det skuggade området är kvadraten minus kvartscirkeln', mt(r'64-16\pi\approx13{,}7'))],
                 '13,7 cm².')


def u_3_2050(g):
    return enkel([li(r'Kalla sidorna mot väggen \(x\)', p(r'Staketet räcker då till \(40-2x\) m längs väggen.')),
                  li(r'Arean som andragradsfunktion: \(A(x)=x(40-2x)\)', mt(r'A(x)=-2x^2+40x')),
                  li(r'Största värdet ligger mitt mellan nollställena', mt(r'x=0\ \text{och}\ x=20'),
                     mt(r'x=\frac{0+20}{2}=10')),
                  li(r'Största arean', mt(r'A(10)=10\cdot(40-20)=200'),
                     p('Hagen blir 10 m bred och 20 m lång.'))],
                 '200 m².')


def u_3_2051(g):
    return enkel([li(r'Basvinklarna är lika: \(AB=AC\) ger \(\angle C=\angle B\)', mt(r'\angle C=64^\circ')),
                  li(VSUM, mt(r'\angle A=180^\circ-2\cdot64^\circ=52^\circ')),
                  li(r'Bisektrisen halverar vinkeln \(A\)', mt(r'\angle BAD=\frac{52^\circ}{2}=26^\circ'))],
                 r'\(26^\circ\).',
                 r'Vilken vinkel har triangeln vid \(C\)? Räkna sedan ut vinkeln \(A\).')


def u_3_2052(g):
    return enkel([li(r'Yttervinkelsatsen: yttervinkeln \(=\angle A+\angle B\)',
                     p('En yttervinkel i en triangel är lika med summan av de två inre vinklar som inte ligger intill '
                       'den.')),
                  li(r'Vinkeln vid \(C\) behövs inte', mt(r'58^\circ+47^\circ=105^\circ'))],
                 'Yttervinkelsatsen')


def u_3_2096(g):
    return enkel([li(r'Räkna i centimeter', mt(r'4{,}2\ \text{m}=420\ \text{cm}'), mt(r'2{,}7\ \text{m}=270\ \text{cm}')),
                  li(r'Antal plattor längs varje sida', mt(r'\frac{420}{30}=14'), mt(r'\frac{270}{30}=9')),
                  li(r'Antal plattor: rader gånger kolumner', mt(r'14\cdot9=126')),
                  li(r'Kontroll med areorna: \(\dfrac{A_{\text{golv}}}{A_{\text{platta}}}\)',
                     mt(r'\frac{420\cdot270}{30\cdot30}=126'))],
                 '126 plattor.')


def u_3_2097(g):
    return enkel([li(r'Takets båda vinklar vid takfötterna är \(35^\circ\)'),
                  li(VSUM, mt(r'x=180^\circ-2\cdot35^\circ=110^\circ'))],
                 r'\(110^\circ\).')


def u_3_2098(g):
    return enkel([li(r'Dela draken längs diagonalen på 60 cm',
                     p(r'Det ger två trianglar med basen 60 cm. Deras höjder är tillsammans den andra diagonalen: '
                       r'\(h_1+h_2=90\).')),
                  li(TRI + ' för båda trianglarna', mt(r'\frac{60\cdot h_1}{2}+\frac{60\cdot h_2}{2}=\frac{60(h_1+h_2)}{2}'),
                     mt(r'\frac{60\cdot90}{2}=2700'))],
                 '2 700 cm².')


def u_3_2099(g):
    return enkel([li(r'De två halvcirklarna blir en hel cirkel med diametern 60 m'),
                  li(r'Cirkelns omkrets: \(O=\pi d\)', mt(r'\pi\cdot60\approx188{,}5')),
                  li(r'Raksträckor och kurvor', mt(r'2\cdot100+188{,}5=388{,}5'))],
                 '388,5 m.')


def u_3_2100(g):
    return enkel([li(REKT, mt(r'1{,}2\cdot1{,}4=1{,}68')),
                  li(CIRKEL + r', halva cirkeln med \(r=0{,}6\)', mt(r'\frac{\pi\cdot0{,}6^2}{2}\approx0{,}565')),
                  li(r'Glasytan är rektangeln plus halvcirkeln', mt(r'1{,}68+0{,}565\approx2{,}25'))],
                 '2,25 m².')


def u_3_2101(g):
    return enkel([li(r'Den längsta sträckan i en rektangel är diagonalen',
                     p('Skivan får plats i dörrens plan bara om den högst är lika lång som diagonalen.')),
                  li(PYT, mt(r'd=\sqrt{2{,}0^2+0{,}9^2}'), mt(r'd=\sqrt{4{,}81}\approx2{,}19')),
                  li(r'Jämför: \(2{,}19\ \text{m}<2{,}3\ \text{m}\)',
                     p('Skivan är för lång för att föras igenom parallellt med dörren.'))],
                 'Nej, diagonalen är bara cirka 2,19 m.')


def u_3_2102(g):
    return enkel([li(r'Synlinjerna ger två likformiga trianglar: \(\dfrac{\text{avstånd}}{60}=\dfrac{180}{2}\)',
                     p('Den lilla har linjalbiten som sida och den stora har personen.')),
                  li(r'Skalan i samma enhet', mt(r'\frac{180\ \text{cm}}{2\ \text{cm}}=90')),
                  li(r'Avståndet förstoras lika mycket', mt(r'90\cdot60\ \text{cm}=5400\ \text{cm}'),
                     mt(r'5400\ \text{cm}=54\ \text{m}'),
                     p('Avrundat till en värdesiffra blir avståndet 50 m, och det svaret godtas också.'))],
                 '54 m.')


def u_3_2103(g):
    return enkel([li(r'Kvadratens area: \(A=s^2\)', mt(r'32^2=1024')),
                  li(CIRKEL + r' med \(r=15\)', mt(r'\pi\cdot15^2=225\pi\approx706{,}9')),
                  li(r'Ytan utan pizza är kvadraten minus cirkeln', mt(r'1024-225\pi\approx317{,}1'))],
                 '317,1 cm².')


def u_3_2104(g):
    return enkel([li(r'Andel av ett varv', mt(r'\frac{20}{60}=\frac13')),
                  li(OMKR + ', en tredjedel', mt(r'\frac{2\pi\cdot12}{3}=8\pi'), mt(r'8\pi\approx25{,}1'))],
                 '25,1 cm.')


def u_3_2105(g):
    return enkel([li(r'Triangeln \(ABC\) är likbent', p(r'\(AB=BC\) i en regelbunden femhörning, och toppvinkeln vid '
                                                        r'\(B\) är \(108^\circ\).')),
                  li(r'Basvinkeln med vinkelsumman', mt(r'\angle BCA=\frac{180^\circ-108^\circ}{2}=36^\circ')),
                  li(r'Hela vinkeln vid \(C\) är \(108^\circ\)', mt(r'x=108^\circ-36^\circ=72^\circ'))],
                 r'\(72^\circ\).',
                 r'Börja med vinkeln \(BCA\) i den likbenta triangeln \(ABC\). Vinkeln vid \(C\) är \(108^\circ\) '
                 r'totalt.')


def u_3_2106(g):
    return enkel([li(r'Diagonalen är en diameter', p('En rät randvinkel står på en diameter.'), mt(r'd=2\cdot10=20')),
                  li(r'Kalla sidorna \(3k\) och \(4k\). Pythagoras sats', mt(r'(3k)^2+(4k)^2=20^2'),
                     mt(r'25k^2=400'), mt(r'k^2=16'), mt(r'k=4')),
                  li(REKT, mt(r'3\cdot4=12'), mt(r'4\cdot4=16'), mt(r'A=12\cdot16=192'))],
                 '192 cm².',
                 r'Hur lång är rektangelns diagonal? Kalla sidorna \(3k\) och \(4k\).')


def u_3_2156(g):
    return enkel([li(REKT + ' för hela trädgården', mt(r'12\cdot8=96')),
                  li(r'Gräsytan: gången tar 1,5 m på båda sidor', mt(r'12-2\cdot1{,}5=9'), mt(r'8-2\cdot1{,}5=5'),
                     mt(r'9\cdot5=45')),
                  li(r'Grusgången är trädgården minus gräsytan', mt(r'96-45=51'))],
                 '51 m².')


def u_3_2157(g):
    return enkel([li(r'Vinkeln mellan två siffror bredvid varandra', mt(r'\frac{360^\circ}{12}=30^\circ')),
                  li(r'Fem steg från 12 till 5: \(5\cdot30^\circ\)', mt(r'5\cdot30^\circ=150^\circ')),
                  li(r'Den minsta vinkeln', p(r'Åt andra hållet är vinkeln \(360^\circ-150^\circ=210^\circ\).'))],
                 r'\(150^\circ\).')


def u_3_2158(g):
    return enkel([li(r'Dukens sida är bordets diameter',
                     p('Avståndet från mitten till dukens sida är bordets radie, 0,6 m.')),
                  li(r'Halva diagonalen med Pythagoras sats: \(c^2=a^2+b^2\)', mt(r'\sqrt{0{,}6^2+0{,}6^2}=0{,}6\sqrt2'),
                     mt(r'0{,}6\sqrt2\approx0{,}849')),
                  li(r'Dra bort bordets radie', mt(r'0{,}849-0{,}6\approx0{,}25'))],
                 '0,25 m.')


def u_3_2159(g):
    return enkel([li(r'Höjden delar den likbenta triangeln i två rätvinkliga', mt(r'\frac{10}{2}=5')),
                  li(r'Pythagoras sats: \(h^2+5^2=13^2\)', mt(r'h=\sqrt{169-25}'), mt(r'h=\sqrt{144}=12')),
                  li(TRI, mt(r'A=\frac{10\cdot12}{2}=60'))],
                 '60 m².')


def u_3_2160(g):
    return enkel([li(OMKR + ': ett varv', mt(r'2\pi\cdot30=60\pi'), mt(r'60\pi\approx188{,}5\ \text{cm}')),
                  li(r'Tio varv', mt(r'10\cdot60\pi=600\pi'), mt(r'600\pi\approx1885\ \text{cm}'),
                     mt(r'1885\ \text{cm}\approx18{,}85\ \text{m}'))],
                 '18,85 m.')


def u_3_2161(g):
    return enkel([li(r'Kvadratens diagonal är en diameter', mt(r'd=2\cdot7=14')),
                  li(r'Pythagoras sats med sidan \(s\)', mt(r's^2+s^2=14^2'), mt(r'2s^2=196')),
                  li(r'Kvadratens area: \(A=s^2\)', mt(r's^2=\frac{196}{2}=98'))],
                 '98 cm².',
                 r'Kvadratens diagonal är en diameter i cirkeln. Arean är \(s^2\).')


def u_3_2162(g):
    return enkel([li(r'Två radier ger en likbent triangel: \(MA=MB\)',
                     p(r'Vinklarna vid \(A\) och \(B\) i triangeln \(ABM\) är lika stora. Kalla dem \(a\).')),
                  li(r'Sidovinkel till \(115^\circ\)', mt(r'\angle APM=180^\circ-115^\circ=65^\circ')),
                  li(r'Vinkelsumman i triangeln \(AMP\) med rät vinkel vid \(M\)',
                     mt(r'a=180^\circ-90^\circ-65^\circ=25^\circ')),
                  li(r'Vinkelsumman i triangeln \(BMP\)', mt(r'v=180^\circ-25^\circ-115^\circ=40^\circ'))],
                 r'\(40^\circ\).',
                 r'Vilka sidor i triangeln \(ABM\) är lika långa? Börja med triangeln \(AMP\).')


def _u_3_2101_alternativ(g):
    ut = []
    for a in g['alternativ']:
        a = dict(a)
        if a['txt'] == 'Ja, diagonalen är ungefär 2,4 m.':
            a.update(txt='Ja, diagonalen är cirka 2,4 m.', kommentar=r'Räkna igen: \(\sqrt{4+0{,}81}\approx2{,}19\).')
        elif a['txt'] == 'Nej, diagonalen är bara ungefär 2,19 m.':
            a.update(txt='Nej, diagonalen är bara cirka 2,19 m.', kommentar='Pythagoras sats ger diagonalen.')
        elif a['txt'].startswith('Ja, eftersom 2,0 + 0,9'):
            a['kommentar'] = 'Man kan inte lägga ihop höjd och bredd. Den längsta sträckan är diagonalen.'
        ut.append(a)
    assert sum('cirka' in a['txt'] for a in ut) == 2
    return ut


_u_2101 = u_3_2101


def u_3_2101(g):  # noqa: F811
    return dict(_u_2101(g), alternativ=_u_3_2101_alternativ(g))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
