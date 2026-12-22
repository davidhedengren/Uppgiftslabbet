r"""Kvalitetslyft fas 5, Ma2c: regressionsanalys med olika modeller, tredje delen 2.454–2.711 (13 uppgifter, 2026-12-22).

Förut:
- Facit var stycken utan rubriker, och svarsraden började ofta med ”Att modellerna …” eller ”Modell A verkar därför
  …”.
- 2.711 hade text som ”Q(0) = 1 ger” utanför matematikläge.
- Ledtråden i 2.480 sa ”extrapolera”.
- Uppgiftstexterna i 2.478 och 2.480 hade ”ungefär” tre gånger.

Nu:
- Facit har numrerade steg. Rubriken säger vad som jämförs, till exempel ”Differenserna \(6, 12, 24\) växer, kvoten
  är alltid \(2\)” eller ”Pumpen tar bort nästan \(50\) liter per minut”.
- Flervalsuppgifterna 2.582–2.613 har matematik i rubriken. Felkommentaren i 2.583 har inte längre ”alltså”.
- 2.477, 2.480 och 2.711 har delade facit. 2.711 har nya ledtrådar med \(x=0\) och \(a\), \(b\), \(c\) i
  matematikläge.
- I uppgiftstexterna står ”cirka” och ”nästan” i stället för ”ungefär”. I 2.480 a frågas ”vid vilken tidpunkt”.

Svaren är kontrollräknade och oförändrade:
- 2.454: \(E(40)\approx2730\)
- 2.480: skärningen vid \(t\approx19{,}9\)

Kör: python3 tools/bygg-fas5-ma2-regression-modeller-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'regressionsanalys_olika_modeller'


def byt_t(g, *par):
    t = g['t']
    for gammal, ny in par:
        har(g, gammal)
        t = t.replace(gammal, ny)
    return t


def u_2_454(g):
    return enkel(
        [li('Lika stort belopp mot samma faktor för varje steg',
            p('Den linjära modellen ökar med 7,8 för varje steg, exponentialmodellen med 11 %. Ökningen i '
              'exponentialmodellen blir därför större och större.')),
         li(r'Prognoserna vid \(x=40\)', mt(r'L(40)=7{,}8\cdot40+40=352'), mt(r'E(40)=42\cdot1{,}11^{40}\approx2730')),
         li(r'\(x=40\) ligger långt utanför \(0\le x\le10\)',
            p('Modellerna nästan sammanfaller där de anpassades, men vid 40 ger den ena nästan åtta gånger så stort värde '
              'som den andra.'))],
        'Modellerna följer data lika bra i mätintervallet, men vid \\(x=40\\) ger de 352 och cirka 2 730. Valet av '
        'modell avgör därför helt vilken prognos man får.')


def u_2_455(g):
    return enkel(
        [li(r'Modell A: små skillnader kring \(0\)',
            p(r'Skillnaderna är som störst \(0{,}3\) och växlar mellan plus och minus utan mönster.')),
         li(r'Modell B: skillnaderna växer från \(-2{,}0\) till \(2{,}0\)',
            p('Skillnaderna är större och ökar systematiskt. Modellen missar en förändring i sambandet, till exempel att '
              'punkterna böjer av.'))],
        'Modell A passar mätdata bäst.')


def u_2_477(g):
    a = [li(r'Punkterna ligger nära linjen på båda sidor',
            p(r'Avstånden till linjen är små, och punkterna ligger omväxlande över och under den. De böjer inte av åt '
              r'något håll, så en linjär modell verkar rimlig i det visade intervallet.'))]
    b = [li(r'Gäller sambandet även långt utanför det visade \(x\)-intervallet?',
            p('Kontrollera om det finns skäl att tro att samma trend fortsätter, till exempel genom nya mätningar längre '
              'bort eller kunskap om vad som mäts.'))]
    return delf(g, (a, 'Den linjära modellen passar bra, eftersom punkterna ligger nära linjen utan något böjt mönster.'),
                (b, 'Till exempel om sambandet fortfarande är linjärt utanför intervallet.'))


def u_2_478(g):
    return enkel(
        [li(r'Pumpen tar bort nästan \(50\) liter per minut',
            p('Mätvärdena minskar med 50, 49, 51 och 50 liter. Den linjära modellen minskar med exakt 50 liter varje '
              'minut och följer det.')),
         li(r'Exponentialmodellen tar bort \(12\,\%\) av det som är kvar',
            mt(r'E(1)=440'), mt(r'E(2)\approx387'),
            p('Den tar bort mindre och mindre för varje minut och blir aldrig 0. Det passar inte en pump som tar bort lika '
              'mycket hela tiden.')),
         li(r'Den linjära modellen ger en tom tank: \(L(10)=0\)', p('Tanken är tom efter 10 minuter, vilket är rimligt.'))],
        'Den linjära modellen är mest rimlig i den här situationen.',
        t=byt_t(g, ('En tank innehåller ungefär 500 liter vatten. En pump tar bort ungefär samma volym vatten varje minut.',
                    'En tank innehåller cirka 500 liter vatten. En pump tar bort nästan samma volym vatten varje minut.')),
        ledtrad='Koppla modellernas matematiska beteende till vad en pump med nästan konstant flöde faktiskt gör.')


def u_2_479(g):
    return enkel(
        [li(r'Differenserna \(6, 12, 24\) växer, kvoten är alltid \(2\)', mt(r'\frac{12}{6}=\frac{24}{12}=\frac{48}{24}=2'),
            p(r'Värdet fördubblas när \(x\) ökar med 1. En linjär modell skulle ha lika stora differenser.'))],
        r'En exponentialmodell är mest lämplig, eftersom värdet fördubblas när \(x\) ökar med 1.')


def u_2_480(g):
    a = [li(r'Samma höjd: \(8+3{,}2t=7{,}5\cdot1{,}12^t\)',
            p(r'Rita båda modellerna i GeoGebra och använd <code>Skärning</code>, eller skriv '
              r'<code>NLös(8+3.2t=7.5*1.12^t)</code>.'), mt(r't\approx19{,}9')),
         li(r'Utanför \(0\le t\le12\)',
            p('Tidpunkten ligger redan utanför de 12 veckor där modellerna beskriver växten.'))]
    b = [li(r'Vecka 12: \(A(12)=46{,}4\) och \(B(12)\approx29{,}2\)',
            p('Ludvig skulle välja den linjära modellen A.')),
         li(r'Fem år är cirka \(5\cdot52=260\) veckor',
            p('Det är mer än 20 gånger så lång tid som mätperioden. En växt växer inte i samma takt i fem år, varken '
              'linjärt eller exponentiellt.'))]
    ut = delf(g, (a, 'Efter cirka 19,9 veckor.'),
              (b, 'Idén är inte bra. Fem år ligger långt utanför de 12 veckor som modellerna gäller för.'))
    ut['t'] = byt_t(g, ('a) Om modellerna förlängs matematiskt, ungefär när ger de samma höjd?',
                        'a) Om modellerna förlängs matematiskt, vid vilken tidpunkt ger de samma höjd?'))
    ut['ledtrad'] = p('Lös först när modellerna är lika. Bedöm sedan om det är rimligt att använda modellerna långt '
                      'utanför 0–12 veckor.')
    return ut


def u_2_513(g):
    return enkel(
        [li(r'Första differenserna är alla \(3\)', mt(r'8-5=11-8=3'), mt(r'14-11=17-14=3'),
            p('Lika stora differenser ger en linjär modell.')),
         li(r'Startvärdet \(5\) och lutningen \(3\)', mt(r'y=3x+5'))],
        r'En linjär modell, \(y=3x+5\), eftersom differenserna är konstanta.')


def u_2_514(g):
    return enkel(
        [li(r'Första differenserna \(5, 7, 9, 11\) är inte lika', p('En linjär modell passar inte.')),
         li(r'Andra differenserna är konstanta: \(2\)', mt(r'7-5=9-7=11-9=2'),
            p('Konstanta andra differenser är kännetecknet för en andragradsfunktion.')),
         li(r'Värdena är kvadrattal: \(4=2^2\), \(9=3^2\), \(16=4^2\)', mt(r'y=(x+2)^2'),
            p(r'I GeoGebra ger <code>RegPoly(lista, 2)</code> samma modell.')),
         li(r'Sätt in \(x=6\)', mt(r'y=(6+2)^2=64'))],
        r'En andragradsmodell. När \(x=6\) är \(y=64\).')


def u_2_582(g):
    return enkel(
        [li(r'Skillnaden är alltid \(3\)', mt(r'8-5=11-8=3'), mt(r'14-11=17-14=3'),
            p('När y ökar lika mycket för varje steg är modellen linjär.'))],
        'Linjär')


def u_2_583(g):
    return enkel(
        [li(r'Kvoten är alltid \(1{,}5\)', mt(r'\frac{15}{10}=\frac{22{,}5}{15}=\frac{33{,}75}{22{,}5}=1{,}5'),
            p('När y multipliceras med samma tal för varje steg är modellen exponentiell. Ökningarna 5; 7,5 och 11,25 är '
              'inte lika stora.'))],
        'Exponentiell',
        alternativ=[dict(d, kommentar=d['kommentar'].replace('11,25, alltså inte lika stora', '11,25 och inte lika stora'))
                    if 'kommentar' in d else d for d in g['alternativ']])


def u_2_600(g):
    return enkel(
        [li(r'Andra differenserna är alla \(2\)', mt(r'6-4=8-6=10-8=2'),
            p('Första differenserna ökar lika mycket varje gång. Det är kännetecknet för en andragradsfunktion.'))],
        'Andragrad')


def u_2_613(g):
    return enkel(
        [li(r'Skillnaden är alltid \(4\)', mt(r'11-7=15-11=19-15=4'),
            p(r'Lika stor ökning för varje steg ger en linjär modell, \(y=4x+7\) om första värdet hör till \(x=0\).'))],
        'Linjär modell')


def u_2_711(g):
    a = [li(r'Mätpunkten \((0,1)\): \(Q(0)=c\)', mt(r'c=1')),
         li(r'Mätpunkterna \((1,2)\) och \((2,4)\)', mt(r'a+b+1=2'), mt(r'a+b=1'), mt(r'4a+2b+1=4'), mt(r'4a+2b=3')),
         li(r'Dra bort \(2(a+b)=2\) från \(4a+2b=3\)', mt(r'2a=1'), mt(r'a=0{,}5'), mt(r'b=1-0{,}5=0{,}5'))]
    b = [li(r'Anpassa \(Q\) till punkterna', p(r'\(Q(0)=1\) ger \(c=1\). \(Q(1)=2\) och \(Q(2)=4\) ger \(a+b=1\) och '
                                             r'\(4a+2b=3\), så \(a=b=0{,}5\).')),
         li(r'Sätt in \(x=3\) i båda modellerna', mt(r'E(3)=2^3=8'), mt(r'Q(3)=0{,}5\cdot9+0{,}5\cdot3+1=7')),
         li('Tre punkter räcker inte för att välja modell',
            p('Båda modellerna går exakt genom de tre punkterna men skiljer sig utanför dem. Fler mätningar eller kunskap '
              'om vad som mäts behövs.'))]
    return delf(g, (a, r'\(a=0{,}5\), \(b=0{,}5\) och \(c=1\).',
                    r'Sätt in varje mätpunkt i \(Q(x)\). Värdet vid \(x=0\) ger \(c\) direkt.'),
                (b, r'\(E(3)=8\) och \(Q(3)=7\). Båda modellerna passar mätpunkterna exakt, så punkterna kan inte skilja '
                    'dem åt.',
                 r'Bestäm först \(a\), \(b\) och \(c\) från mätpunkterna. Sätt sedan in \(x=3\) i båda modellerna.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
