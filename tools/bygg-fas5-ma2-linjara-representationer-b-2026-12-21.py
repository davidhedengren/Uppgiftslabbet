r"""Kvalitetslyft fas 5, Ma2c: linjara_representationer, andra delen 1.1048–1.1060, 1.1132–1.1141 och
1.1235–1.1240 (29 uppgifter, 28 ändrade, 2026-12-21; 1.1133 var redan bra).

1.1048–1.1059 saknade rubriker. Flera facit hade ⇒-kedjor, också inne i gathered-block, och rubriker där
bokstäverna stod som vanlig text (”m är f(0)=−4; sätt in x = 10”). Ledtrådarna har formlerna skrivna som
matematik. Tabellen i 1.1237 är lodrät, eftersom de smala cellerna i den vågräta bröt 2 040 mitt i på mobilen.
1.1140 behåller \frac, som felrapporter-2026-12-07-1729.test.js kräver. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-linjara-representationer-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'linjara_representationer'
K = r'Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
FORM = r'Räta linjens ekvation: \(y=kx+m\)'


def lodrat_tabell(t, gammal, rubriker, rader):
    """Byter en vågrät tabell mot en lodrät. Smala celler i den vågräta bröt fyrsiffriga tal mitt i på mobilen."""
    assert t.count(gammal) == 1
    huvud = ''.join(f'<th scope="col">{r}</th>' for r in rubriker)
    kropp = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return t.replace(gammal, f'<table class="data"><thead><tr>{huvud}</tr></thead><tbody>{kropp}</tbody></table>')


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


# ---------------------------------------------------------------- 1.1048–1.1060

def u_1_1048(g):
    return en(
        [li(r'\(k\): ökningen i \(y\) när \(x\) ökar med 1', p(r'\(y\) ökar med 3 för varje steg: 5, 8, 11, 14.'),
            mt(r'k=3')),
         li(r'\(m\): \(y\)-värdet när \(x=0\)', p(r'Tabellen visar \(y=5\) när \(x=0\).'), mt(r'y=3x+5'))],
        r'\(y=3x+5\)', r'Hur mycket ökar \(y\) för varje steg i \(x\)? Vad är \(y\) när \(x=0\)?')


def u_1_1049(g):
    return en(
        [li(r'Priset per besök är \(k\)', p(r'Kostnaden ökar med 50 kr för varje besök, så \(k=50\).')),
         li(r'Startavgiften är \(m\)', p(r'Startavgiften betalas en gång, även när \(x=0\), så \(m=200\).'),
            mt(r'y=50x+200'))],
        r'\(y=50x+200\)')


def u_1_1050(g):
    return en(
        [li('Läs av två punkter på linjen', p('Dag 0 är snödjupet 60 cm, och dag 4 är det 40 cm.')),
         li('Minskningen per dag', mt(r'\dfrac{60-40}{4-0}=\dfrac{20}{4}=5'))],
        '5 cm per dag')


def u_1_1051(g):
    return en(
        [li(r'Startvärdet är värdet när \(t=0\)', p(r'Linjen skär \(V\)-axeln vid 20.'))],
        '20 liter', r'Kranen sattes på vid \(t=0\).')


def u_1_1052(g):
    return en(
        [li(r'Sätt in \(x=-1\)', mt(r'f(-1)=4\cdot(-1)-3=-7')),
         li(r'Sätt in \(x=0\)', mt(r'f(0)=4\cdot0-3=-3')),
         li(r'Sätt in \(x=2\)', mt(r'f(2)=4\cdot2-3=5'))],
        r'\(f(-1)=-7\), \(f(0)=-3\) och \(f(2)=5\)', r'Sätt in \(x\)-värdet i stället för \(x\) i formeln.')


def u_1_1053(g):
    return en(
        [li(r'Ökningen i \(y\) för varje steg i \(x\)',
            p(r'A: 1, 2 och 4. B: 3, 3 och 3. C: 1, 3 och 5.')),
         li('Bara B ökar lika mycket hela tiden', p(r'I A fördubblas \(y\), och i C blir ökningen större för '
                                                   r'varje steg.'))],
        'Tabell B', r'I ett linjärt samband ökar \(y\) lika mycket för varje steg i \(x\).')


def u_1_1054(g):
    return en(
        [li(r'Linjen ska ha \(m=6\) och \(k=-2\)', p(r'Den börjar i \(y=6\) och går 2 steg nedåt för varje steg åt '
                                                   r'höger: \(y=-2x+6\).')),
         li('Jämför med linjerna',
            p(r'A går genom \((0,6)\) och \((3,0)\), alltså 2 steg nedåt per steg. B minskar bara med 1 per steg, '
              r'och C skär \(y\)-axeln i 4.'))],
        'Linje A',
        r'Vilka linjer skär \(y\)-axeln i 6? Vilken av dem går ned 2 rutor för varje ruta åt höger?')


def u_1_1055(g):
    return en(
        [li(r'\(x\) ökar med 2 i varje steg', p(r'\(y\) ökar med 6 när \(x\) ökar med 2.'),
            mt(r'k=\dfrac{6}{2}=3')),
         li(r'\(m\): \(y\)-värdet när \(x=0\)', p(r'När \(x=0\) är \(y=1\).'), mt(r'y=3x+1'))],
        r'\(y=3x+1\)')


def u_1_1056(g):
    return en(
        [li(r'120 är talet framför \(x\)',
            p(r'Det är riktningskoefficienten. Kostnaden ökar med 120 kr för varje extra timme.')),
         li('80 är den fasta delen', p('80 kr betalas oavsett hur länge båten hyrs.'))],
        'Båten kostar 120 kr per timme.')


def u_1_1057(g):
    return en(
        [li(r'Läs av i grafen där \(y=3\)',
            p(r'Gå från 3 på \(y\)-axeln vågrätt till linjen och sedan rakt ned. Där är \(x=4\).')),
         li(r'Kontroll med \(y=0{,}5x+1\)', mt(r'0{,}5\cdot4+1=3'))],
        r'\(x=4\)', r'Leta upp punkten på linjen där \(y=3\).')


def u_1_1058(g):
    return en(
        [li(r'\(k\): ändringen i \(y\) när \(x\) ökar med 1', p(r'\(y\) minskar med 4 för varje steg, så \(k=-4\).')),
         li(r'Gå ett steg bakåt till \(x=0\)', p(r'Från \(x=1\) till \(x=0\) ökar \(y\) med 4:'), mt(r'm=20+4=24'),
            mt(r'y=-4x+24'))],
        r'\(y=-4x+24\)', r'Räkna ut vad \(y\) är när \(x=0\) genom att gå ett steg bakåt i tabellen.')


def u_1_1059(g):
    return en(
        [li(r'Höjden minskar med 2 m per sekund, så \(k=-2\)', p(r'Starthöjden är 30 m, så \(m=30\).'),
            mt(r'h=-2t+30'))],
        r'\(h=30-2t\)')


def u_1_1060(g):
    return en(
        [li(FORM, p(r'\(k\) är ökningen per steg i \(x\), och \(m\) är \(y\)-värdet när \(x=0\).'),
            mt(r'k=4'), mt(r'm=-3'), mt(r'y=4x-3'))],
        r'\(y=4x-3\)', r'Ökningen per steg är \(k\), och värdet när \(x=0\) är \(m\).')


# ---------------------------------------------------------------- 1.1132–1.1141

def u_1_1132(g):
    return en(
        [li(K, p(r'Stegen i \(x\) är olika stora. Använd till exempel \((1,5)\) och \((3,11)\).'),
            mt(r'k=\dfrac{11-5}{3-1}=3')),
         li(r'Sätt in punkten \((1,5)\) i \(y=3x+m\)', mt(r'5=3\cdot1+m'), mt(r'm=2')),
         li(r'Kontroll med \((7,23)\)', mt(r'3\cdot7+2=23'))],
        r'\(y=3x+2\)', r'Stegen i \(x\) är olika stora. Dela ändringen i \(y\) med ändringen i \(x\).')


def u_1_1134(g):
    return en(
        [li('Läs av två punkter långt ifrån varandra',
            p('Från 0 MB till 250 MB ökar kostnaden från 100 kr till 200 kr.')),
         li('Priset per MB är grafens lutning', mt(r'k=\dfrac{200-100}{250-0}=\dfrac{100}{250}=0{,}4'))],
        '0,40 kr per MB')


def u_1_1135(g):
    return en(
        [li(r'Funktionen är positiv när \(f(x)\gt0\)', mt(r'-3x+12\gt0')),
         li(r'Addera \(3x\) till båda leden', mt(r'12\gt3x')),
         li('Dela båda leden med 3', mt(r'4\gt x'), p(r'Linjen lutar nedåt och har nollstället \(x=4\), så den '
                                                     r'ligger ovanför \(x\)-axeln till vänster om 4.'))],
        r'\(x\lt4\)')


def u_1_1136(g):
    return en(
        [li(K, p(r'Använd de två fullständiga kolumnerna \((2,7)\) och \((5,16)\).'),
            mt(r'k=\dfrac{16-7}{5-2}=3')),
         li(r'Sätt in punkten \((2,7)\) i \(y=3x+m\)', mt(r'7=3\cdot2+m'), mt(r'm=1')),
         li(r'Det saknade \(x\)-värdet ger \(y=22\)', mt(r'3x+1=22'), mt(r'3x=21'), mt(r'x=7'),
            p(r'Kontroll med sista kolumnen: \(3\cdot11+1=34\).'))],
        r'\(x=7\)')


def u_1_1137(g):
    return en(
        [li('Två punkter på grafen', p(r'\(f(0)=-4\) och nollstället \(x=2\) ger punkterna \((0,-4)\) och '
                                       r'\((2,0)\).')),
         li(K, mt(r'k=\dfrac{0-(-4)}{2-0}=2')),
         li(r'\(m=f(0)=-4\). Sätt in \(x=10\)', mt(r'f(x)=2x-4'), mt(r'f(10)=2\cdot10-4=16'))],
        r'\(f(10)=16\)', r'Ett nollställe är en punkt på \(x\)-axeln. Använd de två punkterna.')


def u_1_1138(g):
    return en(
        [li('Kostnaden är upplåsningen plus 2,50 kr per minut', mt(r'10+2{,}5x=70')),
         li('Dra bort upplåsningen och dela med priset per minut', mt(r'2{,}5x=60'), mt(r'x=\dfrac{60}{2{,}5}=24'))],
        '24 minuter', r'Skriv kostnaden för \(x\) minuter och sätt den lika med 70.')


def u_1_1139(g):
    return en(
        [li('A är billigare när A:s pris är lägre än B:s', mt(r'150+8x\lt40+12x')),
         li(r'Subtrahera \(8x\) och 40 från båda leden', mt(r'110\lt4x')),
         li('Dela båda leden med 4', mt(r'27{,}5\lt x'),
            p(r'Vid 27,5 km kostar båda \(150+8\cdot27{,}5=370\) kr.'))],
        'Längre än 27,5 km.')


def u_1_1140(g):
    return en(
        [li(r'Samma tal på båda skalorna betyder \(F=C\)', mt(r'C=1{,}8C+32')),
         li(r'Subtrahera \(1{,}8C\) från båda leden', mt(r'-0{,}8C=32')),
         li(r'Dela båda leden med \(-0{,}8\)', mt(r'C=\frac{32}{-0{,}8}=-40'),
            p(r'Kontroll: \(1{,}8\cdot(-40)+32=-40\).'))],
        r'\(-40\) grader')


def u_1_1141(g):
    return en(
        [li(r'Sätt in \(x=3\) och \(x=7\) i \(kx+m\)', mt(r'3k+m=7k+m+8')),
         li(r'\(m\) finns i båda leden och tar ut varandra', mt(r'3k=7k+8'), mt(r'-4k=8')),
         li(r'Dela med \(-4\)', mt(r'k=-2'))],
        r'\(k=-2\)', r'Sätt in \(x=3\) och \(x=7\) i \(kx+m\). Vad händer med \(m\)?')


# ---------------------------------------------------------------- 1.1235–1.1240

def u_1_1235(g):
    return en(
        [li(K, p(r'\(A=(1,5)\) och \(B=(4,3)\).'), mt(r'k=\dfrac{3-5}{4-1}=-\dfrac23')),
         li(r'Sätt in punkten \(A\) i \(y=-\frac23x+m\)', mt(r'5=-\dfrac23\cdot1+m'), mt(r'm=5+\dfrac23=\dfrac{17}3')),
         li(r'På \(x\)-axeln är \(y=0\)', mt(r'-\dfrac23x+\dfrac{17}3=0'), p('Multiplicera båda leden med 3:'),
            mt(r'-2x+17=0'), mt(r'x=8{,}5'))],
        r'Linjen skär \(x\)-axeln där \(x=8{,}5\).',
        r'Bestäm linjens ekvation med hjälp av \(A\) och \(B\). Vilket \(y\)-värde har en punkt på \(x\)-axeln?')


def u_1_1236(g):
    return en(
        [li('Läs av startdjupet och ökningen per minut',
            p('Vid tiden 0 är djupet 20 cm. På 4 minuter ökar djupet från 20 cm till 30 cm.'),
            mt(r'k=\dfrac{30-20}{4}=2{,}5\ \text{cm/min}')),
         li(r'Djupet efter \(t\) minuter', mt(r'd=2{,}5t+20')),
         li('Djupet ska vara 100 cm', mt(r'2{,}5t+20=100'), mt(r'2{,}5t=80'), mt(r't=32'))],
        'Efter 32 minuter.')


def u_1_1237(g):
    return en(
        [li('Priset per person: ändringen i kostnad delad med ändringen i antal',
            p('Från 12 till 20 personer ökar kostnaden med 1 120 kr.'),
            mt(r'k=\dfrac{3\,160-2\,040}{20-12}'), mt(r'=\dfrac{1\,120}{8}=140\ \text{kr}')),
         li('Den fasta avgiften är det som blir kvar när personerna är betalda',
            mt(r'2\,040-12\cdot140=2\,040-1\,680'), mt(r'=360\ \text{kr}')),
         li('Kontroll med den tredje resan', mt(r'360+35\cdot140=5\,260\ \text{kr}'), p('som i tabellen.'))],
        'Den fasta avgiften är 360 kr och det kostar 140 kr per person.',
        t=lodrat_tabell(g['t'], '<table class="data"><tbody><tr><th>antal personer</th><td>12</td><td>20</td><td>35</td></tr>'
                         '<tr><th>kostnad (kr)</th><td>2 040</td><td>3 160</td><td>5 260</td></tr></tbody></table>',
                         ['antal personer', 'kostnad (kr)'], [(12, '2 040'), (20, '3 160'), (35, '5 260')]))


def u_1_1238(g):
    return en(
        [li('Ljuset blir lika mycket kortare varje timme', p('På 3 timmar blir ljuset 9 cm kortare.'),
            mt(r'k=\dfrac{12-21}{5-2}=-3\ \text{cm/h}')),
         li(r'Längden från början är \(m\)', mt(r'21=-3\cdot2+m'), mt(r'm=27'),
            p(r'Längden efter \(t\) timmar är \(L=-3t+27\).')),
         li('Ljuset har brunnit ut när längden är 0', mt(r'-3t+27=0'), mt(r't=9'))],
        'Ljuset var 27 cm från början och brinner i 9 timmar.')


def u_1_1239(g):
    return en(
        [li(r'\(m=450\) är det som fanns på kortet från början', p(r'När \(x=0\) är \(y=450\).')),
         li(r'\(k=-15\) är ändringen per resa', p('Varje resa kostar 15 kr.')),
         li(r'Kortet är tomt när \(y=0\)', mt(r'450-15x=0'), mt(r'15x=450'), mt(r'x=30'))],
        'Efter 30 resor är kortet tomt.',
        r'Vad betyder talet som står ensamt, och vad betyder talet framför \(x\)? När är \(y=0\)?')


def u_1_1240(g):
    return en(
        [li(r'Bestäm en formel för \(f\) ur tabellen',
            p(r'När \(x\) ökar med 2 minskar \(f(x)\) med 3, och \(f(0)=10\).'),
            mt(r'k=\dfrac{-3}{2}=-1{,}5'), mt(r'f(x)=-1{,}5x+10')),
         li(r'\(f(x)\) och \(g(x)\) ska ha samma värde', mt(r'-1{,}5x+10=x+1'), mt(r'9=2{,}5x'), mt(r'x=3{,}6')),
         li(r'Kontroll: båda funktionerna ger 4,6 när \(x=3{,}6\)',
            p(r'\(f(3{,}6)=-5{,}4+10=4{,}6\) och \(g(3{,}6)=4{,}6\).'))],
        r'\(x=3{,}6\)',
        r'Ta fram en formel för \(f\) med hjälp av tabellen. Sätt sedan \(f(x)\) lika med \(g(x)\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
