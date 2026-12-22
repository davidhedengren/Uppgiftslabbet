r"""Kvalitetslyft fas 5, Ma2c: regressionsanalys med olika modeller, första delen 2.17–2.119 (12 uppgifter, 2026-12-22).

Förut:
- Resonemangsuppgifterna hade facit som stycken utan rubriker. Svarsraden var ofta en ny mening som inte svarade
  på frågan.
- Ordet extrapolation stod i ledtrådarna till 2.17 och 2.119 och i facit till 2.72. Begreppet används inte i
  uppgifterna (användarbeslut 2026-10-22).

Nu:
- Facit har numrerade steg. Varje rubrik är en tanke i resonemanget, till exempel ”\(x=50\) ligger långt utanför
  \(1\le x\le6\)” eller ”Kvoterna är nästan lika: cirka \(1{,}5\)”.
- Svarsraden svarar på frågan.
- Ordet extrapolation är ersatt med ”långt utanför mätintervallet”.
- 2.39 och 2.100 jämför modellerna med en tabell. Den är lodrät och smal, så att den får plats på mobil.
- 2.92 har delat facit för a), b) och c).
- Regressionerna är kontrollräknade:
  - 2.79: \(20{,}0\cdot1{,}20^t\)
  - 2.92: \(50{,}0\cdot1{,}50^x\)
  - 2.100: \(4{,}07x-1{,}49\) och \(2{,}71\cdot1{,}50^x\)

I 2.28 står ”nästan lika väl” i stället för ”ungefär lika väl”. Uppgiftstexterna och svaren är i övrigt oförändrade.

Kör: python3 tools/bygg-fas5-ma2-regression-modeller-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'regressionsanalys_olika_modeller'


def vtab(rubriker, rader):
    """Lodrät tabell med smala kolumner, så att den får plats på mobil."""
    stil = 'text-align:center;white-space:nowrap'
    th = ''.join(f'<th scope="col" style="text-align:center">{r}</th>' for r in rubriker)
    tb = ''.join('<tr>' + ''.join(f'<td style="{stil}">{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data" style="width:100%;max-width:380px"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>'


def byt_t(g, gammal, ny):
    har(g, gammal)
    return g['t'].replace(gammal, ny)


def u_2_17(g):
    return enkel(
        [li(r'\(x=50\) ligger långt utanför \(1\le x\le6\)',
            p(r'Mätvärdena visar bara hur sambandet ser ut mellan \(x=1\) och \(x=6\). Vid \(x=50\) finns inga mätningar '
              'att jämföra med.')),
         li('Små skillnader växer långt bort',
            p('En linjär modell ökar lika mycket för varje steg, en exponentialmodell med samma faktor. Två modeller som '
              'nästan sammanfaller i mätintervallet kan därför ge helt olika värden långt utanför det.')),
         li('Modellen måste vara rimlig i sammanhanget',
            p('Man behöver bedöma om modellens fortsatta utveckling är rimlig, till exempel om en tillväxt verkligen kan '
              'fortsätta så länge.'))],
        r'Nej. Att exponentialmodellen ligger närmast punkterna mellan \(x=1\) och \(x=6\) säger lite om \(x=50\). '
        'Valet måste också motiveras av om modellen är rimlig i sammanhanget.',
        ledtrad=r'Jämför hur långt \(x=50\) ligger utanför mätintervallet. Vad händer med en liten skillnad mellan '
                'modellerna när man går långt utanför det?')


def u_2_28(g):
    return enkel(
        [li('Hur väl följer graferna punkterna?',
            p('Jämför avstånden mellan mätvärden och modellvärden för båda modellerna. Se också efter om avvikelserna har '
              'ett mönster, till exempel att de sista punkterna ligger över grafen.')),
         li(r'Prognosen ligger \(30\) år fram, långt efter mätperioden',
            p('Ju längre bort prognosen ligger, desto mer kan modellerna skilja sig åt, även om de nästan sammanfaller där '
              'det finns mätvärden.')),
         li('Kan förändringen vara lika många procent varje år så länge?',
            p('En exponentialmodell förutsätter samma procentuella förändring varje år. Begränsade resurser eller ändrade '
              'villkor i verkligheten kan göra modellen olämplig.'))],
        'En modell som råkar ligga något närmare de uppmätta punkterna är inte säkert bäst 30 år fram. Man måste undersöka '
        'avvikelserna, hur långt utanför mätperioden prognosen ligger och om tillväxten är rimlig.',
        t=byt_t(g, 'samma datamaterial ungefär lika väl', 'samma datamaterial nästan lika väl'))


def u_2_37(g):
    return enkel(
        [li(r'Linjär modell: lika stor ökning för varje steg i \(x\)',
            p('Den röda grafen är en rät linje. Den ökar med samma belopp hela tiden.')),
         li(r'Exponentialmodell: samma faktor för varje steg i \(x\)',
            p('Den blå grafen ökar först långsamt, men ökningen blir större för varje steg. Till slut går den förbi den '
              'linjära och fortsätter att dra ifrån.'))],
        'Den linjära modellen ökar lika mycket hela tiden, medan exponentialmodellen ökar allt snabbare och till slut '
        'blir mycket större.')


def u_2_39(g):
    tab = vtab([r'\(t\)', 'Mätt', r'\(L(t)\)', r'\(E(t)\)'],
               [['0', '102', '100', '100'], ['1', '119', '123', '119'], ['2', '143', '146', r'\(141{,}6\)'],
                ['3', '169', '169', r'\(168{,}5\)']])
    return enkel(
        [li(r'Modellernas värden vid \(t=0,1,2,3\)', tab),
         li('Avvikelserna från mätvärdena, utan tecken', mt(r'L:\ 2+4+3+0=9'), mt(r'E:\ 2+0+1{,}4+0{,}5\approx3{,}9'),
            p('Exponentialmodellen ligger närmare vid tre av fyra tider och har mindre avvikelse totalt.')),
         li(r'Bara fyra mätningar under \(0\le t\le3\)',
            p('Ett så kort intervall visar inte säkert hur sambandet fortsätter. Långt fram ger modellerna mycket olika '
              'värden, eftersom den ena ökar med 23 per tidsenhet och den andra med 19 %.'))],
        'Exponentialmodellen ligger närmast de givna mätvärdena, men underlaget är för litet för en säker slutsats om hur '
        'det blir långt fram i tiden.')


def u_2_58(g):
    return enkel(
        [li(r'Kvoten mellan två värden i rad: \(\frac{8}{4}=\frac{16}{8}=2\)', mt(r'\frac{32}{16}=\frac{64}{32}=2'),
            p('Varje värde är dubbelt så stort som det föregående. Skillnaderna 4, 8, 16, 32 är inte lika, så en linjär '
              'modell passar inte.')),
         li(r'Konstant kvot ger en exponentialmodell: \(y=C\cdot2^x\)',
            p('En andragradsmodell har skillnader som växer lika mycket varje gång, men här fördubblas skillnaderna.'))],
        'En exponentialmodell är mest naturlig.')


def u_2_69(g):
    return enkel(
        [li(r'Den linjära modellen vid \(x=4\)', mt(r'L(4)=5{,}6\cdot4+4{,}2=26{,}6'),
            p('Residualen är mätvärdet minus modellvärdet:'), mt(r'23{,}7-26{,}6=-2{,}9')),
         li(r'Exponentialmodellen vid \(x=4\)', mt(r'E(4)=4{,}9\cdot1{,}48^4\approx23{,}5'), mt(r'23{,}7-23{,}5=0{,}2')),
         li('En punkt säger inte allt',
            p(r'Vid \(x=4\) ligger exponentialmodellen mycket närmare mätvärdet. För att bedöma hela mätserien behöver '
              'man jämföra vid alla punkter.'))],
        r'Residualen är \(-2{,}9\) för den linjära modellen och cirka \(0{,}2\) för den exponentiella. Vid \(x=4\) passar '
        'den exponentiella bättre.')


def u_2_72(g):
    return enkel(
        [li(r'Potensmodellen \(s=0{,}0063v^2\) vid tabellens hastigheter', mt(r's(30)=0{,}0063\cdot30^2\approx5{,}7'),
            mt(r's(50)=0{,}0063\cdot50^2\approx15{,}8'), mt(r's(70)=0{,}0063\cdot70^2\approx30{,}9'),
            mt(r's(90)=0{,}0063\cdot90^2\approx51{,}0'),
            p('Alla ligger mycket nära mätvärdena 6, 16, 31 och 51 m.')),
         li(r'Ökningen växer: \(10\), \(15\) och \(20\) m per 20 km/h',
            p('Bromssträckan ökar allt snabbare. En rät linje ökar lika mycket hela tiden och kan inte följa det.')),
         li(r'Långt utanför \(30\)–\(90\) km/h finns inga mätningar',
            p('Vägunderlag, däck och bromsar kan göra att samma samband inte gäller vid mycket höga eller mycket låga '
              'hastigheter.'))],
        'Potensmodellen, eftersom sträckan ökar allt snabbare. Långt utanför det undersökta intervallet kan sambandet '
        'ändras.')


def u_2_79(g):
    return enkel(
        [li(r'Kvoterna mellan värden i rad är nästan lika: cirka \(1{,}20\)', mt(r'\frac{24{,}1}{20{,}0}\approx1{,}21'),
            mt(r'\frac{28{,}8}{24{,}1}\approx1{,}20'), mt(r'\frac{41{,}5}{34{,}7}\approx1{,}20'),
            p('Indexet ökar med nästan lika många procent varje gång, så en exponentialmodell passar för en kort '
              'prognos.')),
         li(r'Exponentiell regression: \(I(t)\approx20{,}0\cdot1{,}20^t\)',
            p('Skriv in punkterna i GeoGebras kalkylblad och använd <code>RegExp</code>.')),
         li(r'Två tidsenheter efter \(t=4\): \(I(6)\)', mt(r'I(6)=20{,}0\cdot1{,}20^6\approx59{,}7')),
         li(r'Indexet kan aldrig bli större än \(100\)',
            p(r'Exponentialmodellen växer utan gräns och passerar 100 när \(1{,}20^t=5\), vid \(t\approx8{,}8\). En linjär '
              'modell passerar också 100 om tiden blir tillräckligt lång.'))],
        'En kort prognos med exponentialmodellen ger cirka 60. Ingen av modellerna är rimlig långt fram, eftersom '
        'indexet har en övre gräns på 100.')


def u_2_92(g):
    a = [li(r'Differenserna \(25\), \(37\) och \(57\) växer',
            p('Med en linjär modell skulle y öka lika mycket varje gång.')),
         li(r'Kvoterna är nästan lika: cirka \(1{,}5\)', mt(r'\frac{75}{50}=1{,}5'), mt(r'\frac{112}{75}\approx1{,}49'),
            mt(r'\frac{169}{112}\approx1{,}51'))]
    b = [li(r'Startvärdet \(50\) och faktorn \(1{,}5\)', mt(r'y=50\cdot1{,}5^x'),
            p('Exponentiell regression med <code>RegExp</code> i GeoGebra ger samma modell.'))]
    c = [li(r'Sätt in \(x=5\)', mt(r'y=50\cdot1{,}5^5'), mt(r'\approx380'))]
    ut = delf(g, (a, 'En exponentiell modell, eftersom kvoterna är nästan lika stora.'), (b, r'\(y=50\cdot1{,}5^x\).'),
              (c, 'Cirka 380.'))
    ut['ledtrad'] = p('Jämför först differenserna mellan y-värdena och därefter kvoterna mellan värden i rad. Vilken av '
                      'dem är nästan konstant?')
    return ut


def u_2_100(g):
    tab = vtab([r'\(x\)', r'\(y\)', 'Linjär', 'Exp.'],
               [['1', r'\(4{,}1\)', r'\(2{,}6\)', r'\(4{,}1\)'], ['2', r'\(6{,}0\)', r'\(6{,}7\)', r'\(6{,}1\)'],
                ['3', r'\(9{,}2\)', r'\(10{,}7\)', r'\(9{,}1\)'], ['4', r'\(13{,}7\)', r'\(14{,}8\)', r'\(13{,}7\)'],
                ['5', r'\(20{,}6\)', r'\(18{,}9\)', r'\(20{,}6\)']])
    return enkel(
        [li(r'Linjär regression: \(y\approx4{,}07x-1{,}49\)',
            p('Skriv in punkterna i GeoGebras kalkylblad och använd <code>RegLin</code>.')),
         li(r'Exponentiell regression: \(y\approx2{,}71\cdot1{,}50^x\)', p('Använd <code>RegExp</code> på samma punkter.')),
         li('Jämför modellvärdena med mätvärdena', tab,
            p('Den räta linjen ligger under punkterna i ändarna och över i mitten, eftersom punkterna böjer uppåt. '
              'Exponentialmodellen ligger nära alla punkter.'))],
        'Exponentialmodellen passar de givna mätvärdena bäst.')


def u_2_112(g):
    return enkel(
        [li(r'Pröva \(\frac{y}{x^2}\) för varje punkt', mt(r'\frac{3}{1^2}=3'), mt(r'\frac{12}{2^2}=3'),
            mt(r'\frac{27}{3^2}=3'), mt(r'\frac{48}{4^2}=3')),
         li(r'Kvoten är alltid 3: \(C=3\) och \(a=2\)', mt(r'y=3x^2'))],
        r'\(y=3x^2\)')


def u_2_119(g):
    return enkel(
        [li('Hur väl följer graferna punkterna?',
            p('Jämför avvikelserna mellan mätvärden och modellvärden. En liten skillnad i hur väl modellerna passar under '
              'sex år avgör inte valet.')),
         li(r'Prognosen ligger \(40\) år fram, långt efter mätperioden',
            p('Två modeller som nästan sammanfaller under sex år kan ge helt olika värden efter 40 år.')),
         li('Kan populationen växa lika många procent varje år så länge?',
            p('Begränsad mat, plats eller ändrade villkor gör ofta att tillväxten avtar. Då blir exponentialmodellen '
              'orimlig.'))],
        'För att välja modell behöver man både jämföra med data och bedöma om modellen är rimlig i situationen så långt '
        'fram.',
        ledtrad='En liten skillnad under sex år säger inte vilken modell som är rimlig 40 år framåt. Tänk på avvikelserna '
                'från punkterna, hur långt utanför mätperioden prognosen ligger och om en konstant procentuell tillväxt '
                'är rimlig.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
