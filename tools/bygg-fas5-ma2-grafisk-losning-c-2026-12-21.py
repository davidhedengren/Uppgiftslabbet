r"""Kvalitetslyft fas 5, Ma2c: grafisk lösning av ekvationssystem, tredje delen 1.1174–1.1181 och 1.1229–1.1234
(14 uppgifter, 2026-12-21).

Serien hade redan steglistor, men med ⇒-kedjor, \quad- och \qquad-rader, en gathered-miljö (1.1230), allmänna
rubriker (”Läs av skärningspunkten i figuren”, ”Läs av var linjerna skär varandra”) och \(x\), \(y\) och
\(y=kx+m\) som vanlig text. Nu har varje steg en rad per beräkning, rubriken säger vilken punkt eller linje det
gäller, och tunna facit (1.1176, 1.1177) visar varför svaret stämmer. 1.1233 säger ”Ella” i svaret i stället för
”Eleven”. Linjerna i figurerna är kontrollerade mot facit. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-grafisk-losning-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'grafisk_losning_ekvationssystem'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def kontroll(rubrik, l1, y1, l2, y2):
    """Sätt in punkten i båda linjernas ekvationer."""
    return li(rubrik, p(rf'Linjen \({l1}\):'), mt(y1), p(rf'Linjen \({l2}\):'), mt(y2))


def u_1_1174(g):
    return en(
        [li(r'Skärningspunkten ligger på rutlinjen \(x=3\), mitt mellan \(y=2\) och \(y=3\)',
            p(r'Avläsningen ger \((3;\ 2{,}5)\).')),
         kontroll(r'Kontroll: sätt in \(x=3\) i båda ekvationerna',
                  r'y=0{,}5x+1', r'y=0{,}5\cdot3+1=2{,}5', r'y=-x+5{,}5', r'y=-3+5{,}5=2{,}5')],
        r'\(x=3\) och \(y=2{,}5\)',
        r'Skärningspunkten ligger mitt emellan två vågräta rutlinjer, så \(y\) är inte ett heltal.')


def u_1_1175(g):
    return en(
        [li(r'Graferna A och B korsar varandra vid \(t=1{,}5\) h och \(s=18\) km',
            p(r'A har då hunnit ikapp B.')),
         li(r'Kontroll med en ekvation: A har kört \(12t\) km och B är \(9+6t\) km från skolan',
            *rader(r'12t=9+6t', r'6t=9', r't=1{,}5')),
         li(r'Sträckan när \(t=1{,}5\)', *rader(r's=12\cdot1{,}5=18', r's=9+6\cdot1{,}5=18'))],
        r'Efter 1,5 h, 18 km från skolan.',
        r'Var korsar linjerna varandra? Kontrollera med en ekvation där båda sträckorna är lika.')


def u_1_1176(g):
    return en(
        [li(r'Vänsterledet och högerledet blir var sin linje',
            *rader(r'y=2x+1', r'y=-x+7')),
         li(r'Där linjerna skär varandra har leden samma värde',
            p(r'Skärningspunktens \(x\)-koordinat är ekvationens lösning. Här möts linjerna i \((2,5)\), '
              r'eftersom:'),
            *rader(r'2\cdot2+1=5', r'-2+7=5'),
            p(r'Ekvationen har alltså lösningen \(x=2\).'))],
        r'\(y=2x+1\) och \(y=-x+7\)',
        r'Låt vänsterledet och högerledet vara var sin linje.')


def u_1_1177(g):
    return en(
        [li(r'\(L_1\) och \(L_3\) har samma lutning: båda stiger 2 steg per steg åt höger',
            p(r'\(L_1\) skär \(y\)-axeln i \((0,1)\) och \(L_3\) i \((0,-3)\). Linjerna är parallella och möts '
              r'aldrig.')),
         li(r'\(L_2\) lutar nedåt och skär både \(L_1\) och \(L_3\)',
            p(r'Systemen med \(L_2\) har därför en lösning var.'))],
        r'\(L_1\) och \(L_3\)',
        r'Leta efter två linjer som aldrig möts. Jämför hur mycket linjerna lutar.')


def u_1_1178(g):
    return en(
        [li(r'Linjerna A och B korsar varandra vid 50 minuter',
            p(r'Från skärningspunkten rakt ner till minutaxeln: 50 min. Rakt åt vänster till kostnadsaxeln: '
              r'300 kr.')),
         li(r'Kontroll: A kostar \(200+2x\) kr och B \(50+5x\) kr för \(x\) minuter',
            *rader(r'200+2\cdot50=300', r'50+5\cdot50=300'))],
        r'50 minuter',
        r'Leta upp punkten där linjerna korsar varandra och läs av antalet minuter.')


def u_1_1179(g):
    return en(
        [li(r'I skärningspunkten har linjerna samma \(y\)', mt(r'2x-1=-x+7')),
         li(r'Samla \(x\)-termerna och behåll bråket', *rader(r'3x=8', r'x=\frac83')),
         li(r'GeoGebras 2,67 är \(\frac83\) avrundat', mt(r'\frac83=2{,}666\ldots\approx2{,}67'))],
        r'\(x=\frac83\)',
        r'Sätt högerleden lika och lös ekvationen utan att avrunda.')


def u_1_1180(g):
    return en(
        [li(r'Skärningspunkten ligger på \(y=-x+7\) där \(x=2\)', mt(r'y=-2+7=5'),
            p(r'Punkten är \((2,5)\).')),
         li(r'Punkten \((2,5)\) ska ligga på \(y=kx+1\)', *rader(r'5=2k+1', r'2k=4', r'k=2')),
         li(r'Kontroll: \(y=2x+1\) ger \(y=5\) när \(x=2\)', mt(r'2\cdot2+1=5'))],
        r'\(k=2\)',
        r'Bestäm först \(y\) i skärningspunkten med den linje som är helt känd.')


def u_1_1181(g):
    return en(
        [li(r'Triangelns översta hörn är linjernas skärningspunkt',
            *rader(r'2x-2=-x+7', r'3x=9', r'x=3', r'y=2\cdot3-2=4')),
         li(r'De andra hörnen ligger där linjerna skär \(x\)-axeln, alltså där \(y=0\)',
            *rader(r'2x-2=0\ \text{ ger }\ x=1', r'-x+7=0\ \text{ ger }\ x=7'),
            p(r'Basen längs \(x\)-axeln är \(7-1=6\), och höjden är skärningspunktens \(y\)-värde, 4.')),
         li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{6\cdot4}{2}=12'))],
        r'12 areaenheter',
        r'Bestäm triangelns tre hörn: skärningspunkten och de två punkterna på \(x\)-axeln.')


def u_1_1229(g):
    return en(
        [li(r'\(L_1\) skär \(y\)-axeln i \((0,-1)\) och stiger 2 steg per steg åt höger', mt(r'y=2x-1')),
         li(r'\(L_2\) skär \(y\)-axeln i \((0,5)\) och sjunker 1 steg på 2 steg åt höger', mt(r'y=-0{,}5x+5')),
         li(r'I skärningspunkten har linjerna samma \(y\)',
            *rader(r'2x-1=-0{,}5x+5', r'2{,}5x=6', r'x=2{,}4')),
         li(r'Sätt in \(x=2{,}4\) i \(L_1\) och kontrollera i \(L_2\)',
            *rader(r'y=2\cdot2{,}4-1=3{,}8', r'y=-0{,}5\cdot2{,}4+5=3{,}8'))],
        r'\(x=2{,}4\) och \(y=3{,}8\)',
        r'Läs av var varje linje skär \(y\)-axeln och hur mycket den lutar. Sätt sedan uttrycken för \(y\) lika.')


def u_1_1230(g):
    return en(
        [li(r'Oändligt många lösningar betyder att linjerna sammanfaller',
            p(r'Båda ekvationerna måste beskriva samma linje.')),
         li(r'Skriv \(6x-2y=4\) på formen \(y=kx+m\)', *rader(r'-2y=-6x+4', r'y=3x-2')),
         li(r'Samma linje som \(y=ax+b\): samma \(k\) och samma \(m\)', *rader(r'a=3', r'b=-2'))],
        r'\(a=3\) och \(b=-2\)',
        r'Hur ligger två linjer som har oändligt många gemensamma punkter? Skriv om den andra ekvationen på '
        r'formen \(y=kx+m\).')


def u_1_1231(g):
    return en(
        [li(r'Vattenmängden i liter efter \(t\) minuter', *rader(r'V_1=200-8t', r'V_2=50+4t')),
         li(r'Tankarna innehåller lika mycket när \(V_1=V_2\)',
            *rader(r'200-8t=50+4t', r'150=12t', r't=12{,}5')),
         li(r'Vattenmängden efter 12,5 minuter, i båda tankarna',
            *rader(r'V_1=200-8\cdot12{,}5=100', r'V_2=50+4\cdot12{,}5=100'),
            p(r'Graferna korsar varandra i \((12{,}5;\ 100)\).'))],
        r'Efter 12,5 minuter. Då innehåller båda tankarna 100 liter.',
        r'Skriv vattenmängden i varje tank som ett uttryck i tiden \(t\). När är uttrycken lika?')


def u_1_1232(g):
    return en(
        [li(r'En punkt på \(x\)-axeln har \(y=0\)', p(r'Börja med linjen som är helt känd:'),
            *rader(r'-x+8=0', r'x=8'), p(r'Skärningspunkten är \((8,0)\).')),
         li(r'Punkten \((8,0)\) ligger också på \(y=2x+m\)', *rader(r'0=2\cdot8+m', r'm=-16')),
         li(r'Kontroll: \(y=2x-16\) går genom \((8,0)\)', mt(r'2\cdot8-16=0'))],
        r'\(m=-16\)',
        r'Vilket \(y\)-värde har en punkt på \(x\)-axeln? Börja med linjen som är helt känd.')


def u_1_1233(g):
    return en(
        [li(r'Linjerna har olika lutning, 0,5 och 0,6, så de skär varandra',
            p(r'Linjerna är inte parallella, och systemet har exakt en lösning. Skärningspunkten ligger bara '
              r'utanför figuren.')),
         li(r'I skärningspunkten har linjerna samma \(y\)',
            *rader(r'0{,}5x+1=0{,}6x-1', r'2=0{,}1x', r'x=20')),
         li(r'Sätt in \(x=20\) i båda ekvationerna',
            *rader(r'y=0{,}5\cdot20+1=11', r'y=0{,}6\cdot20-1=11'))],
        r'Ella har fel. Lösningen är \(x=20\) och \(y=11\).',
        r'Jämför linjernas riktningskoefficienter. Kan två linjer med olika lutning sakna skärningspunkt?')


def u_1_1234(g):
    return en(
        [li(r'Skriv båda ekvationerna på formen \(y=kx+m\)',
            p(r'\(2x+y=5\):'), mt(r'y=-2x+5'),
            p(r'\(4x+2y=c\), dela med 2:'), *rader(r'2x+y=\frac{c}{2}', r'y=-2x+\frac{c}{2}')),
         li(r'Båda linjerna har \(k=-2\)',
            p(r'De är alltså parallella eller sammanfaller. Systemet kan aldrig ha exakt en lösning.')),
         li(r'Linjerna sammanfaller när \(m\)-värdena är lika', *rader(r'\frac{c}{2}=5', r'c=10'),
            p(r'För alla andra värden på \(c\) är linjerna parallella, och då saknar systemet lösning.'))],
        r'Om \(c=10\) har systemet oändligt många lösningar.',
        r'Skriv båda ekvationerna på formen \(y=kx+m\) och jämför \(k\) och \(m\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
