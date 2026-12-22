r"""Kvalitetslyft fas 5, Ma2c: regressionsanalys med olika modeller, andra delen 2.240–2.374 (12 uppgifter, 2026-12-22).

Förut:
- Facit var korta stycken utan rubriker med ”alltså”, ”ungefär” och ”dessutom”.
- 2.369 kallade Liam för ”Eleven”, och 2.282 hade en trasig mening (”mätintervalleten”).

Nu:
- Facit har numrerade steg, och rubriken säger vad som jämförs, till exempel ”Första differenserna \(3, 7, 11, 15\)
  växer lika mycket” eller ”\(r=0{,}91\) visar samband, inte orsak”.
- Flervalsuppgifterna (2.240, 2.368, 2.373, 2.374) förklarar varför det rätta alternativet stämmer.
- 2.370 har nya delfacit med \(x\) i matematikläge.
- GeoGebraguiden i 2.372 med bilderna står kvar och är bara rättad riktat:
  - kvoterna står på var sin rad i stället för två och två med \qquad
  - ”ungefär” heter ”cirka”
  - den första rubriken säger att kvoterna är nästan lika

I tränarens citat i 2.282 står ”cirka” i stället för ”ungefär”. I övrigt är uppgiftstexterna, ledtrådarna och
svaren oförändrade.

Kör: python3 tools/bygg-fas5-ma2-regression-modeller-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'regressionsanalys_olika_modeller'


def byt_t(g, gammal, ny):
    har(g, gammal)
    return g['t'].replace(gammal, ny)


def u_2_240(g):
    return enkel(
        [li(r'1,07 är förändringsfaktorn i \(y=6{,}2\cdot1{,}07^x\)',
            p(r'När \(x\) ökar med 1 multipliceras \(y\) med 1,07.')),
         li(r'Förändringsfaktorn \(1{,}07=1+0{,}07\)',
            p('Faktorn är större än 1, så det är en ökning, och 0,07 är 7 %. Startvärdet är 6,2, inte 1,07.'))],
        r'En ökning med 7 % per \(x\)-enhet.')


def u_2_254(g):
    return enkel(
        [li(r'Den röda linjen: lika stor ökning för varje steg i \(x\)',
            p('En linjär modell adderar samma belopp hela tiden.')),
         li(r'Den blå kurvan: samma faktor för varje steg i \(x\)',
            p('En exponentialmodell multipliceras med samma tal varje steg. Ökningen blir därför större och större, och '
              'kurvan går till slut förbi linjen även om den börjar lägre.'))],
        'Den linjära modellen ökar lika mycket hela tiden, medan den exponentiella ökar allt snabbare och på lång sikt '
        'växer förbi den linjära.')


def u_2_266(g):
    return enkel(
        [li(r'Modellernas värden vid \(x=0,1,2,3,4\)', p(r'Oscar, \(12+12x\):'), mt(r'12,\ 24,\ 36,\ 48,\ 60'),
            p(r'Nora, \(12\cdot1{,}5^x\):'), mt(r'12,\ 18,\ 27,\ 40{,}5,\ 60{,}75'),
            p('Oscars modell ligger tydligt för högt i mitten. Noras ligger nära alla datapunkter.')),
         li(r'Kvoterna är nästan lika: cirka \(1{,}5\)', mt(r'\frac{18}{12}=\frac{27}{18}=1{,}5'),
            mt(r'\frac{40}{27}\approx1{,}48'), mt(r'\frac{61}{40}\approx1{,}53'),
            p('Differenserna 6, 9, 13 och 21 växer, så ökningen är inte lika stor varje steg. En nästan konstant kvot '
              'passar en exponentialmodell.'))],
        'Noras exponentialmodell är klart rimligast. Den ligger nära alla punkter, och kvoterna är nästan konstanta medan '
        'differenserna växer.')


def u_2_282(g):
    return enkel(
        [li(r'Insättningen stämmer: \(0{,}42\cdot20+1{,}1=9{,}5\)', p('Räkningen följer modellen.')),
         li(r'\(x=20\) ligger långt utanför \(3\le x\le9\)',
            p('Data finns bara mellan 3 och 9 timmar. Ingenting visar att sambandet fortsätter som en rät linje till 20 '
              'timmar, där till exempel trötthet eller skador kan spela in.')),
         li(r'\(r=0{,}91\) visar samband, inte orsak',
            p('Korrelationskoefficienten visar ett starkt positivt linjärt samband i datamaterialet. Den bevisar inte att '
              'träningen orsakar förbättringen. Andra faktorer, som motivation eller sömn, kan påverka båda.'))],
        'Beräkningen 9,5 följer modellen, men prognosen långt utanför mätintervallet och påståendet om orsak är inte väl '
        'underbyggda.',
        t=byt_t(g, r'ger ungefär \(9{,}5\) enheters', r'ger cirka \(9{,}5\) enheters'))


def u_2_367(g):
    return enkel(
        [li(r'Linjära modellen: negativ i ändarna, positiv i mitten',
            p(r'Skillnaderna \(-2{,}1\), \(0{,}2\), \(1{,}8\), \(0{,}3\), \(-2{,}0\) följer ett mönster. Den räta linjen '
              'missar en böjning i sambandet.')),
         li(r'Exponentialmodellen: små skillnader kring \(0\)',
            p(r'Skillnaderna är som störst \(0{,}3\) och växlar mellan plus och minus utan mönster.'))],
        'Exponentialmodellen verkar bäst, eftersom skillnaderna är små och saknar mönster.')


def u_2_368(g):
    return enkel(
        [li(r'Den linjära modellen adderar samma belopp för varje steg i \(x\)',
            p('Grafen är en rät linje. Ökningen är lika stor hela tiden.')),
         li('Exponentialmodellen multiplicerar med samma faktor per steg',
            p(r'Med en faktor större än 1 blir ökningen större för varje steg. På lång sikt växer den därför snabbast, '
              r'även om linjen ligger högre för små \(x\).'))],
        'Exponentialmodellen växer snabbast på lång sikt.')


def u_2_369(g):
    return enkel(
        [li(r'Prognoserna vid \(x=20\)', mt(r'L(20)=18+7{,}5\cdot20=168'), mt(r'E(20)=17{,}2\cdot1{,}24^{20}\approx1270')),
         li(r'\(x=20\) ligger långt utanför \(0\le x\le6\)',
            p('Modellerna följer varandra nära där det finns mätningar, men vid 20 skiljer de sig med mer än 1 000. Att de '
              'passar lika bra i mätintervallet säger inget om vilken som stämmer vid 20.')),
         li('Valet måste motiveras av sammanhanget',
            p('Man behöver veta om förändringen rimligen är lika stor varje steg eller lika många procent varje steg.'))],
        'Liams påstående håller inte. Prognoserna blir 168 och cirka 1 270, och ingen av dem är säker så långt utanför '
        'mätintervallet.')


def u_2_370(g):
    a = [li(r'Sätt in \(x=6\) i \(y=1{,}52x+1{,}3\)', mt(r'y=1{,}52\cdot6+1{,}3'), mt(r'=9{,}12+1{,}3'), mt(r'=10{,}42'))]
    b = [li(r'Koefficienten framför \(x\) är ökningen per steg',
            p(r'När \(x\) ökar med 1 ökar termen \(1{,}52x\) med 1,52. Konstanten 1,3 ändras inte.'))]
    return delf(g, (a, r'Modellvärdet är \(10{,}42\).'), (b, r'Ökningen är \(1{,}52\) per \(x\)-enhet.'))


def u_2_371(g):
    return enkel(
        [li(r'Linjär regression med alla punkter: \(y=kx+m\)',
            p(r'Skriv in punkterna i GeoGebras kalkylblad, använd <code>RegLin</code> och notera \(k\) och \(m\).')),
         li('Ta bort den avvikande punkten och gör om regressionen',
            p(r'Notera de nya värdena på \(k\) och \(m\).')),
         li(r'Jämför de två linjerna',
            p(r'Ändras \(k\) eller \(m\) mycket, eller hamnar linjen tydligt närmare de övriga punkterna, så påverkar '
              'punkten modellen mycket.'))],
        'Gör regressionen med och utan punkten. En stor förändring av linjen visar att punkten påverkar modellen mycket.')


def u_2_372(g):
    s = g['s']
    byt = [
        ('<p class="facit-rubrik">Växande ökningar räcker inte för att välja modell</p>',
         r'<p class="facit-rubrik">Kvoterna är nästan lika: cirka \(1{,}6\)</p>'),
        ('Kvoterna mellan efterföljande y-värden är ungefär 1,62; 1,64; 1,59 och 1,60.',
         r'Kvoterna mellan värden i rad är cirka 1,62; 1,64; 1,59 och 1,60.'),
        (r'\approx1{,}62\qquad\frac{16{,}2}{9{,}9}', r'\approx1{,}62\]</div><div class="facit-matte">\[\frac{16{,}2}{9{,}9}'),
        (r'\approx1{,}59\qquad\frac{41{,}3}{25{,}8}', r'\approx1{,}59\]</div><div class="facit-matte">\[\frac{41{,}3}{25{,}8}'),
    ]
    for a, b in byt:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    assert 'qquad' not in s and 'ungefär' not in s
    return dict(s=s)


def u_2_373(g):
    return enkel(
        [li(r'0,92 är förändringsfaktorn i \(y=4{,}5\cdot0{,}92^x\)',
            p(r'För varje steg i \(x\) multipliceras värdet med 0,92, så 92 % finns kvar.')),
         li(r'Förändringsfaktorn \(0{,}92=1-0{,}08\)',
            p('Faktorn är mindre än 1, så det är en minskning, och det som försvinner är 8 %.'))],
        'Faktorn 0,92 betyder en minskning med 8 % per steg.')


def u_2_374(g):
    return enkel(
        [li(r'Första differenserna \(3, 7, 11, 15\) är inte lika', mt(r'6-3=3'), mt(r'13-6=7'), mt(r'24-13=11'),
            mt(r'39-24=15'), p('En linjär modell skulle ha lika stora differenser.')),
         li(r'Andra differenserna är konstanta: \(4\)', mt(r'7-3=11-7=15-11=4'),
            p(r'Konstanta andra differenser är kännetecknet för en andragradsfunktion. Kvoterna \(\frac{6}{3}\), '
              r'\(\frac{13}{6}\) och \(\frac{24}{13}\) är olika, så en exponentialmodell passar inte.'))],
        'En andragradsmodell är rimligast.',
        alternativ=[dict(d, kommentar=d['kommentar'].replace('15, alltså inte lika stora', '15, och de är inte lika stora'))
                    if 'kommentar' in d else d for d in g['alternativ']])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
