r"""Kvalitetslyft fas 5, Ma2c: funktionsskrivsatt_rep, fjärde delen 2.408–2.421 (14 uppgifter, 2026-12-22).

2.409, 2.412, 2.415 och 2.417 hade löpande stycken utan rubriker. I 2.409 bröts också en mening mitt i
”kl. 07.30”. Övriga hade rubriker, men matematiken stod som vanlig text (”f(2) = 2,5”, ”x = −2”), med ”vågrät”,
”Alltså” och ⇒, och flera delkortsledtrådar sa ”nivån y = 2” eller ”x + 1” utan matematikläge. Nu har varje facit
steg med rubriker för uppgiften och formler i matematikläge, och delkorten har nya ledtrådar. Graferna är avlästa i
figurerna: i 2.411 och 2.421 går kurvan genom \((-1;1{,}5)\), \((0,2)\), \((1;2{,}5)\) och \((2,6)\) respektive
\((0;1{,}5)\), \((1,2)\) och \((2;2{,}5)\). I 2.414 är grafen \(x^2-1\), i 2.415 är \(f(x)=|x-1|+2\) och
\(g(x)=|x|-1\), i 2.416 är grafen \(x+2\) och i 2.420 \(2x-1\). ”Dessutom” i 2.417 är borta, och \(4/3\) i
2.419 skrivs som bråk. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-funktioner-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'funktionsskrivsatt_rep'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


def u_2_408(g):
    return en(
        [li(r'I \(H(d)\) är \(d\) antal dygn och \(H\) höjden', p(r'Talet inuti parentesen är tiden, och funktionsvärdet '
                                                                  'är höjden vid den tiden.')),
         li(r'\(H(12)=38\): \(d=12\) och \(H=38\)', p('Efter 12 dygn är växten 38 cm hög.'))],
        'Växten är 38 cm hög efter 12 dygn.')


def u_2_409(g):
    return en(
        [li(r'\(t\) är minuter efter kl. 07.30', p('Talet inuti parentesen är inte själva klockslaget.')),
         li('Från 07.30 till 08.45', p('Det är 1 timme och 15 minuter.'), mt(r't=60+15=75')),
         li(r'Temperaturen är 12 °C när \(t=75\)', mt(r'T(75)=12'))],
        r'\(T(75)=12\)')


def u_2_410(g):
    return en(
        [li(r'En funktion ger exakt ett \(y\) för varje \(x\)', p('Det är precis vad alternativ A säger.')),
         li(r'B: ett \(x\) med två \(y\)', p(r'Om samma \(x\) kan ge två olika \(y\) är sambandet ingen funktion.'))],
        'A', ledtrad=r'En funktion får inte ge två olika \(y\)-värden för samma \(x\).')


def u_2_411(g):
    a = [li(r'Läs av \(f(2)\) och \(f(0)\)', p(r'Grafen går genom \((2;2{,}5)\) och \((0;1{,}5)\).')),
         li(r'Subtrahera i ordningen \(f(2)-f(0)\)', mt(r'2{,}5-1{,}5=1'))]
    b = [li(r'Dra linjen \(y=2\)', p(r'Den skär kurvan i \((1,2)\), och bara där.')),
         li(r'Svaret är \(x\)-koordinaten', mt(r'x=1'))]
    return delf(g, (a, r'Skillnaden är \(1\).', r'Läs av \(f(2)\) och \(f(0)\) var för sig och subtrahera i den ordning '
                                                 r'som står i frågan.'),
                (b, r'\(x=1\)', r'Börja vid 2 på \(y\)-axeln, gå till kurvan och läs av \(x\).'))


def u_2_412(g):
    return en(
        [li(r'Mängden vatten: \(f(t)=120-6t\)', p('Varje minut rinner 6 liter ut.')),
         li(r'Sätt in \(t=5\)', mt(r'f(5)=120-6\cdot5'), mt(r'=120-30=90')),
         li(r'Tolka \(f(5)=90\)', p('Efter 5 minuter finns 90 liter vatten kvar i tanken.'))],
        r'\(f(5)=90\). Efter 5 minuter finns 90 liter kvar.',
        ledtrad=r'Hur många liter har runnit ut efter 5 minuter? Dra bort det från 120.')


def u_2_413(g):
    a = [li(r'Den inre funktionen först: \(f(0)=0^2-1=-1\)', mt(r'f(f(0))=f(-1)'), mt(r'=(-1)^2-1=0'))]
    b = [li(r'Den inre funktionen först: \(f(2)=2^2-1=3\)', mt(r'f(f(2))=f(3)')),
         li(r'\(x=3\) ligger utanför figuren, så använd formeln', mt(r'f(3)=3^2-1=8'))]
    return delf(g, (a, r'\(f(f(0))=0\)', r'Räkna ut \(f(0)\) först. Resultatet sätts sedan in i \(f\) igen.'),
                (b, r'\(f(f(2))=8\)', r'Räkna ut \(f(2)\) först. Nästa tal ligger utanför figuren, så använd formeln.'))


def u_2_414(g):
    a = [li(r'Gå från \(x=2\) till parabeln', p(r'Parabeln går genom \((2,3)\).'), mt(r'f(2)=3'))]
    b = [li(r'Gå från \(x=-2\) till parabeln', p(r'Parabeln går genom \((-2,3)\). Den är symmetrisk kring \(y\)-axeln.'),
            mt(r'f(-2)=3'))]
    c = [li(r'\(f(x)=0\) där grafen skär \(x\)-axeln', p(r'Parabeln skär \(x\)-axeln i \((-1,0)\) och \((1,0)\).'),
            mt(r'x=-1'), mt(r'x=1'))]
    return delf(g, (a, r'\(f(2)=3\)', r'Gå från \(x=2\) på \(x\)-axeln till parabeln och läs av höjden.'),
                (b, r'\(f(-2)=3\)', r'Gå från \(x=-2\), till vänster om \(y\)-axeln, till parabeln.'),
                (c, r'\(x=-1\) och \(x=1\)', r'Var har grafen höjden 0? Leta på båda sidor om \(y\)-axeln.'))


def u_2_415(g):
    return en(
        [li(r'Den yttre funktionen: vilka \(u\) ger \(f(u)=4\)?', p(r'Grafen till \(f\) har höjden 4 vid \(x=-1\) och '
                                                                    r'\(x=3\).'), mt(r'u=-1\ \text{eller}\ u=3')),
         li(r'Den inre funktionen: lös \(g(x)=-1\)', p(r'Grafen till \(g\) har sin lägsta punkt i \((0,-1)\).'),
            mt(r'x=0')),
         li(r'Lös \(g(x)=3\)', p(r'Grafen till \(g\) har höjden 3 vid \(x=-4\) och \(x=4\).')),
         li(r'Kontroll med \(x=4\): \(g(4)=3\) och \(f(3)=4\)', p('Lösningen stämmer.'))],
        r'\(x=-4\), \(x=0\) eller \(x=4\)',
        ledtrad=r'Börja med den yttre funktionen. Vilka tal \(u\) ger \(f(u)=4\)? Lös sedan \(g(x)=u\).')


def u_2_416(g):
    a = [li(r'Gå från \(x=2\) till linjen', p(r'Linjen går genom \((2,4)\).'), mt(r'f(2)=4'))]
    b = [li(r'Gå från \(x=-3\) till linjen', p(r'Linjen ligger en enhet under \(x\)-axeln, i \((-3,-1)\).'),
            mt(r'f(-3)=-1'))]
    c = [li(r'Dra linjen \(y=5\)', p(r'Den skär grafen i \((3,5)\).'), mt(r'x=3'))]
    return delf(g, (a, r'\(f(2)=4\)', r'Gå från \(x=2\) på \(x\)-axeln till linjen och läs av höjden.'),
                (b, r'\(f(-3)=-1\)', r'Funktionsvärdet är negativt där linjen ligger under \(x\)-axeln.'),
                (c, r'\(x=3\)', r'Börja vid 5 på \(y\)-axeln, gå till linjen och läs av \(x\).'))


def u_2_417(g):
    a = [li(r'Sätt \(x=1\) i \(f(x)=f(6-x)\)', mt(r'f(1)=f(5)'), p(r'Då är \(f(5)=4\).')),
         li(r'Sätt \(x=2\)', mt(r'f(2)=f(4)'), p(r'Då är \(f(4)=7\).'))]
    b = [li(r'Sätt \(x=3\): \(6-3=3\)', mt(r'f(3)=f(3)'), p('Likheten gäller för alla värden och säger ingenting nytt.')),
         li(r'Villkoret parar ihop \(x\) och \(6-x\)', p(r'Bara \(x=3\) paras ihop med sig själv, så \(f(3)\) kan vara '
                                                         'vilket tal som helst. Omar har fel.'))]
    d = delf(g, (a, r'\(f(5)=4\) och \(f(4)=7\)'), (b, r'Nej, \(f(3)\) kan inte bestämmas av uppgifterna.'))
    d['t'] = byt(g['t'], r'Dessutom är \(f(1)=4\)', r'Det är också känt att \(f(1)=4\)')
    d['ledtrad'] = p(r'Villkoret kopplar ihop \(x\) och \(6-x\). Pröva \(x=1\), \(x=2\) och \(x=3\).')
    return d


def u_2_418(g):
    return en(
        [li(r'Multiplicera med 4: \(x\to4x\)', p(r'Det första steget ger \(4x\).')),
         li(r'Minska med 1: \(4x\to4x-1\)', p(r'Funktionen är \(f(x)=4x-1\). Kontroll: talet 2 ger \(4\cdot2-1=7\).'))],
        r'\(f(x)=4x-1\)')


def u_2_419(g):
    a = [li(r'Beräkna \(f(1)\) och \(g(1)\)', mt(r'f(1)=2\cdot1-1=1'), mt(r'g(1)=-1+5=4')),
         li(r'Subtrahera i ordningen \(f(1)-g(1)\)', mt(r'1-4=-3'))]
    b = [li(r'Sätt uttrycken lika: \(2x-1=-x+5\)', mt(r'3x=6'), mt(r'x=2')),
         li('Jämför med figuren', p(r'Linjerna skär varandra i \((2,3)\).'))]
    c = [li(r'Sätt in \(x+1\) i \(f\)', mt(r'f(x+1)=2(x+1)-1'), mt(r'=2x+1')),
         li(r'Lös \(2x+1=-x+5\)', mt(r'3x=4'), mt(r'x=\frac{4}{3}'))]
    return delf(g, (a, r'Skillnaden är \(-3\).', r'Räkna ut \(f(1)\) och \(g(1)\) var för sig. Ordningen i subtraktionen '
                                                  'spelar roll.'),
                (b, r'\(x=2\)', r'Linjerna har samma funktionsvärde i skärningspunkten. Sätt uttrycken lika.'),
                (c, r'\(x=\frac{4}{3}\)', r'Hela \(x+1\) ersätter \(x\) i \(f\). Sätt sedan uttrycket lika med \(g(x)\).'))


def u_2_420(g):
    a = [li(r'Gå från \(x=1\) till linjen', p(r'Linjen går genom \((1,1)\).'), mt(r'f(1)=1'),
            p(r'Kontroll med formeln: \(2\cdot1-1=1\).'))]
    b = [li(r'\(x=4\) ligger utanför figuren, så använd formeln', mt(r'f(4)=2\cdot4-1'), mt(r'=8-1=7'))]
    return delf(g, (a, r'\(f(1)=1\)', r'Gå från \(x=1\) på \(x\)-axeln till linjen och läs av höjden.'),
                (b, r'\(f(4)=7\)', r'Figuren visar bara en del av grafen. Använd formeln \(f(x)=2x-1\).'))


def u_2_421(g):
    a = [li(r'Läs av \(f(2)\) och \(f(-1)\)', p(r'Grafen går genom \((2,6)\) och \((-1;1{,}5)\).')),
         li(r'Subtrahera i ordningen \(f(2)-f(-1)\)', mt(r'6-1{,}5=4{,}5'))]
    b = [li(r'Grafen har höjden \(2{,}5\) vid \(x=1\)', p(r'Kurvan går genom \((1;2{,}5)\).')),
         li(r'Det som står inuti \(f\) ska vara 1', mt(r'x+2=1'), mt(r'x=-1'))]
    return delf(g, (a, r'Skillnaden är \(4{,}5\).', r'Se efter hur stor en ruta är. Läs av \(f(2)\) och \(f(-1)\) var '
                                                     'för sig.'),
                (b, r'\(x=-1\)', r'Vilket tal inuti \(f\) ger höjden \(2{,}5\)? Hela \(x+2\) ska vara lika med det talet.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
