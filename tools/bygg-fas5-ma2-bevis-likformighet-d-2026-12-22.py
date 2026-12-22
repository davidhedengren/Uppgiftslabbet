r"""Kvalitetslyft fas 5, Ma2c: bevis_likformighet, sista delen 3.686–3.2173 (27 uppgifter, 2026-12-22).

Förut:
- Nivå 1-uppgifterna 3.686–3.697 var lösa stycken med \quad-rader, och svarsraderna var bara ”Ja.” eller ”Nej.”
  fast uppgiften är ett flerval med motiverande alternativ.
- 3.2082–3.2173 hade rubriker utan matematik, till exempel ”Lös”, ”Längdskala”, ”Motsvarande sidor” och
  ”Kommentar”, och ⇒-kedjor.
- Ledtrådarna hade hörn och sträckor utan matematikläge.

Nu:
- Varje facit är en steglista där rubriken visar vinklarna, kvoterna eller sambandet.
- Svarsraderna i flervalen har det rätta alternativets text.
- 3.2083 och 3.2084 löser ut höjden och kateten ur likformigheten, utan att namnge någon sats.
- I Noahs citat i 3.2088 står ”Därför är” i stället för ”Alltså är”.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-bevis-likformighet-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'bevis_likformighet'


def u_3_686(g):
    return enkel(
        [li(r'Den vänstra triangeln: \(180^\circ-45^\circ-65^\circ\)', mt(r'180^\circ-45^\circ-65^\circ=70^\circ')),
         li(r'Den högra triangeln: \(180^\circ-45^\circ-80^\circ\)', mt(r'180^\circ-45^\circ-80^\circ=55^\circ')),
         li(r'Bara \(45^\circ\) finns i båda', p('Trianglarna har olika vinklar och därför olika form.'))],
        'Nej, vinklarna är inte desamma')


def u_3_687(g):
    return enkel(
        [li(r'Den vänstra triangelns tredje vinkel: \(180^\circ-35^\circ-85^\circ\)', mt(r'180^\circ-35^\circ-85^\circ=60^\circ')),
         li(r'Båda har \(35^\circ\), \(60^\circ\) och \(85^\circ\)', p('Två par lika vinklar räcker för likformighet.'))],
        'Ja, båda har vinklarna 35°, 60° och 85°')


def u_3_688(g):
    return enkel(
        [li(r'Kvoten för varje sidpar: \(\frac42\), \(\frac63\) och \(\frac84\)', mt(r'\frac42=2'), mt(r'\frac63=2'),
            mt(r'\frac84=2')),
         li(r'Tre par proportionella sidor: längdskalan \(2\)')],
        'Ja, alla sidor är dubbelt så långa')


def u_3_689(g):
    return enkel(
        [li(r'Kvoten för varje sidpar, kortast med kortast: \(\frac63\), \(\frac84\) och \(\frac{10}{6}\)', mt(r'\frac63=2'),
            mt(r'\frac84=2'), mt(r'\frac{10}{6}\approx1{,}67')),
         li(r'Den tredje kvoten är inte \(2\)', p('Sidorna är inte proportionella, så det stora seglet är ingen förstoring '
                                                 'av det lilla.'))],
        'Nej, kvoterna mellan sidorna är inte lika')


def u_3_690(g):
    return enkel(
        [li(r'Vertikalvinklar vid \(S\): \(\angle ASB=\angle DSE\)',
            p(r'Vinklarna ligger mittemot varandra där linjerna \(AE\) och \(BD\) skär varandra. Sådana vinklar är alltid '
              'lika stora.'))],
        'De är vertikalvinklar')


def u_3_691(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{DE}{AB}=\frac96\)', mt(r'\frac96=1{,}5')),
         li(r'\(DF\) motsvarar \(AC\): \(DF=1{,}5\cdot AC\)', mt(r'DF=1{,}5\cdot8'), mt(r'DF=12\text{ cm}'))],
        '12 cm')


def u_3_692(g):
    return enkel(
        [li(r'\(Q\) motsvarar \(B\): \(\angle Q=\angle B\)', p('I likformiga trianglar är motsvarande vinklar lika stora.'),
            mt(r'\angle Q=48^\circ'))],
        r'\(48^\circ\)')


def u_3_693(g):
    return enkel(
        [li(r'Två par lika vinklar: \(90^\circ\) och \(35^\circ\)',
            p(r'Den tredje vinkeln är \(180^\circ-90^\circ-35^\circ=55^\circ\) i båda.'))],
        'Ja, de har två par lika stora vinklar')


def u_3_695(g):
    return enkel(
        [li(r'\(B\leftrightarrow Y\) och \(C\leftrightarrow Z\) ger \(BC\leftrightarrow YZ\)')],
        r'\(YZ\)',
        ledtrad=r'Byt ut \(B\) och \(C\) mot hörnen som motsvarar dem.')


def u_3_696(g):
    return enkel(
        [li(r'Basvinklarna: \(\frac{180^\circ-50^\circ}{2}\)', mt(r'\frac{180^\circ-50^\circ}{2}=65^\circ'),
            p('Basvinklarna i en likbent triangel är lika stora.')),
         li(r'Båda har \(50^\circ\), \(65^\circ\) och \(65^\circ\)', p('Alla vinklar stämmer överens.'))],
        'Ja, båda har vinklarna 50°, 65° och 65°')


def u_3_697(g):
    return enkel(
        [li(r'Längdskalan: \(\frac63\)', mt(r'\frac63=2')),
         li(r'Hypotenusan \(=2\cdot5\)', mt(r'2\cdot5=10\text{ cm}'))],
        '10 cm',
        ledtrad='Jämför en katet i den stora triangeln med motsvarande katet i den lilla.')


def u_3_2082(g):
    return enkel(
        [li(r'Vinkeln \(A\) ligger mellan \(AB\) och \(AC\)',
            p(r'Sidorna \(AB\) och \(AC\) möts i \(A\), och \(DE\) och \(DF\) möts i \(D\).')),
         li(r'\(\frac{AB}{DE}=\frac{AC}{DF}\) och \(\angle A=\angle D\): sida–vinkel–sida',
            p('Två sidor i samma förhållande och lika stora vinklar mellan dem.'))],
        'Sida–vinkel–sida (SVS)')


def u_3_2083(g):
    return enkel(
        [li(r'Motsvarande sidor i \(\triangle ADC\) och \(\triangle CDB\): \(\frac{AD}{CD}=\frac{CD}{DB}\)',
            p(r'\(AD\) motsvarar \(CD\), och \(CD\) motsvarar \(DB\).')),
         li(r'Multiplicera korsvis: \(CD^2=AD\cdot DB\)', mt(r'CD^2=4\cdot16'), mt(r'CD^2=64'), mt(r'CD=8'))],
        '8 cm',
        ledtrad=r'Höjden \(CD\) finns i båda de små trianglarna. Ställ upp ett förhållande där \(CD\) förekommer två gånger.')


def u_3_2084(g):
    return enkel(
        [li(r'Hela hypotenusan \(AB=5+11{,}2\)', mt(r'AB=16{,}2')),
         li(r'Motsvarande sidor i \(\triangle ADC\) och \(\triangle ACB\): \(\frac{AD}{AC}=\frac{AC}{AB}\)',
            p(r'\(AD\) motsvarar \(AC\), och \(AC\) motsvarar \(AB\).')),
         li(r'Multiplicera korsvis: \(AC^2=AD\cdot AB\)', mt(r'AC^2=5\cdot16{,}2'), mt(r'AC^2=81'), mt(r'AC=9'))],
        '9 cm',
        ledtrad=r'Båda trianglarna har vinkeln \(A\). Ställ upp ett förhållande där \(AC\) förekommer två gånger.')


def u_3_2085(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\angle A\) gemensam och \(\angle ACD=\angle ABC\)',
            p(r'Trianglarna \(ACD\) och \(ABC\) är likformiga.')),
         li(r'Hörnen: \(A\leftrightarrow A\), \(C\leftrightarrow B\), \(D\leftrightarrow C\)',
            p(r'Den lika stora vinkeln sitter vid \(C\) i den lilla triangeln och vid \(B\) i den stora. Det tredje hörnet '
              r'\(D\) motsvarar \(C\).'))],
        'ACD ∼ ABC med A↔A, C↔B och D↔C.',
        ledtrad=r'Vilken vinkel har trianglarna \(ACD\) och \(ABC\) gemensam? Var sitter den andra lika vinkeln?')


def u_3_2086(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\triangle ACD\sim\triangle ABC\)',
            p(r'Vinkeln \(A\) är gemensam och \(\angle ACD=\angle ABC\). Hörnen: \(A\leftrightarrow A\), '
              r'\(C\leftrightarrow B\), \(D\leftrightarrow C\).')),
         li(r'Motsvarande sidor: \(\frac{AD}{AC}=\frac{AC}{AB}\)', mt(r'\frac{AD}{6}=\frac69'), mt(r'AD=\frac{6\cdot6}{9}'),
            mt(r'AD=4'))],
        '4 cm',
        ledtrad=r'Vilka sidor motsvarar varandra? \(AC\) finns i båda trianglarna.')


def u_3_2087(g):
    return enkel(
        [li(r'Vertikalvinklar vid hålet: två likformiga trianglar',
            p('Strålarna från huvud och fötter korsar varandra i hålet. Personen och bilden är parallella, så trianglarna '
              'framför och bakom hålet är likformiga.')),
         li(r'Samma enhet: \(6\text{ m}=600\text{ cm}\) och \(1{,}8\text{ m}=180\text{ cm}\)'),
         li(r'Bildens höjd \(h\): \(\frac{h}{180}=\frac{5}{600}\)', mt(r'h=\frac{180\cdot5}{600}'), mt(r'h=1{,}5'))],
        '1,5 cm')


def u_3_2088(g):
    return enkel(
        [li(r'Två sidpar räcker bara med lika vinkel mellan dem: \(\angle B=\angle E\)',
            p(r'Sidorna \(AB\) och \(BC\) möts i \(B\), och \(DE\) och \(EF\) möts i \(E\) (sida–vinkel–sida).')),
         li(r'Eller alla tre sidpar: \(\frac{CA}{FD}=2\)', p('Då gäller sida–sida–sida.'))],
        'Att vinkel B = vinkel E, eller att även CA/FD = 2.',
        ledtrad='Vilka likformighetsfall bygger på sidor? Vad behövs utöver två sidpar?',
        t=g['t'].replace('Alltså är trianglarna likformiga.', 'Därför är trianglarna likformiga.'),
        alternativ=[dict(x, kommentar=x['kommentar'].replace('alltså B och E', 'här B och E')) for x in g['alternativ']])


def u_3_2089(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\triangle APB\sim\triangle CPD\)',
            p(r'Vertikalvinklarna vid \(P\) är lika, och \(\angle PAB=\angle PCD\) (alternatvinklar, eftersom '
              r'\(AB\parallel DC\)).')),
         li(r'Motsvarande sidor: \(\frac{AP}{PC}=\frac{AB}{DC}=\frac{16}{10}\)',
            p(r'\(AC\) delas i \(16+10=26\) delar, och \(PC\) är 10 av dem.')),
         li(r'\(PC=\frac{10}{26}\cdot13\)', mt(r'PC=5'))],
        '5 cm',
        ledtrad=r'Leta efter två likformiga trianglar med hörnet \(P\). I vilket förhållande delas \(AC\)?')


def u_3_2090(g):
    return enkel(
        [li(r'\(AD:DB=2:3\) ger \(AD:AB=2:5\)',
            p(r'\(\triangle ADE\sim\triangle ABC\) eftersom \(DE\parallel BC\). Längdskalan från den stora till den lilla '
              r'är \(\frac25\).')),
         li(r'Areaskalan \(=\left(\frac25\right)^2=\frac{4}{25}\)', mt(r'A_{ABC}=12\cdot\frac{25}{4}'), mt(r'A_{ABC}=75')),
         li(r'Fyrhörningen \(DBCE\): \(75-12\)', mt(r'75-12=63'))],
        '63 cm²',
        ledtrad=r'\(AD:DB=2:3\) betyder att \(AD\) är 2 av de 5 delarna i \(AB\). Areaskalan är längdskalan i kvadrat.')


def u_3_2091(g):
    return enkel(
        [li(r'Avståndet mellan stolparna \(d\), punkten under korsningen \(a\) från den låga stolpen'),
         li(r'Stagen ger två par likformiga trianglar: \(\frac h6=\frac ad\) och \(\frac h4=\frac{d-a}{d}\)',
            p('Varje triangel har en stolpe som höjd och delar en vinkel vid marken med en mindre triangel med höjden h.')),
         li(r'Addera: \(\frac h6+\frac h4=\frac ad+\frac{d-a}{d}\)', mt(r'\frac h6+\frac h4=1'), mt(r'\frac{5h}{12}=1'),
            mt(r'h=2{,}4')),
         li(r'Avståndet \(d\) försvann', p('Höjden beror inte på avståndet mellan stolparna.'))],
        '2,4 m',
        ledtrad=r'Det finns två par likformiga trianglar. Skriv \(\frac h6\) och \(\frac h4\) som andelar av avståndet '
                r'mellan stolparna och addera.')


def u_3_2092(g):
    return enkel(
        [li(r'Vinkel–vinkel: \(\angle A=\angle D\) och \(\angle B=\angle E\) räcker'),
         li(r'Sida–sida–sida: \(\frac{AB}{DE}=\frac{BC}{EF}=\frac{CA}{FD}\) räcker'),
         li(r'\(\frac{AB}{DE}=\frac{BC}{EF}\) och \(\angle C=\angle F\) räcker inte',
            p(r'Vinkeln \(C\) ligger inte mellan sidorna \(AB\) och \(BC\). Det skulle ha behövts \(\angle B=\angle E\).')),
         li(r'\(AB=DE\) räcker inte', p('Ett enda sidpar säger ingenting om formen.'))],
        'Villkoren ∠A = ∠D och ∠B = ∠E (VV) och AB/DE = BC/EF = CA/FD (SSS).')


def u_3_2093(g):
    return enkel(
        [li(r'Vinklarna ändras inte vid en förstoring: \(\angle D=\angle A\)',
            p('Sidorna blir 1,5 gånger längre, men formen är densamma.'), mt(r'\angle D=40^\circ'))],
        r'\(40^\circ\)')


def u_3_2094(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{DE}{AB}=\frac{10}{4}\)', mt(r'\frac{10}{4}=2{,}5')),
         li(r'\(EF\) motsvarar \(BC\): \(EF=2{,}5\cdot BC\)', mt(r'EF=2{,}5\cdot5{,}2'), mt(r'EF=13'))],
        '13 cm',
        ledtrad=r'Hur många gånger längre är \(DE\) än \(AB\)?')


def u_3_2095(g):
    return enkel(
        [li(r'Vinkeln \(A\) i \(\triangle ABC\): \(90^\circ-37^\circ\)', mt(r'\angle A=53^\circ')),
         li(r'\(\triangle ADC\) är rätvinklig vid \(D\): \(x=90^\circ-\angle A\)', mt(r'x=90^\circ-53^\circ'),
            mt(r'x=37^\circ'),
            p(r'\(\angle ACD=\angle B\), så trianglarna \(ADC\) och \(ACB\) har två par lika vinklar.'))],
        r'\(37^\circ\)',
        ledtrad=r'Räkna först ut vinkeln \(A\). Använd sedan att triangeln \(ADC\) är rätvinklig.')


def u_3_2171(g):
    return enkel(
        [li(r'Höjden \(h\) ger två likformiga trianglar: \(\frac h6=\frac4h\)',
            p(r'Båda deltrianglarna är likformiga med \(ABC\) och därmed med varandra. \(h\) ligger mot den lika stora '
              r'vinkeln i den ena och intill den i den andra.')),
         li(r'Multiplicera korsvis: \(h^2=6\cdot4\)', mt(r'h^2=24'), mt(r'h=\sqrt{24}=2\sqrt6')),
         li(r'Arean: \(\frac{\text{bas}\cdot\text{höjd}}{2}\) med basen \(6+4\)', mt(r'\frac{10\cdot2\sqrt6}{2}=10\sqrt6'))],
        r'\(10\sqrt6\) a.e.',
        ledtrad=r'Kalla höjden \(h\). Vilka två trianglar är likformiga, och vilka sidor motsvarar varandra?')


def u_3_2173(g):
    return enkel(
        [li(r'Två par lika vinklar: \(\triangle PBQ\sim\triangle PCD\)',
            p(r'Vertikalvinklarna vid \(P\) är lika, och båda trianglarna har en rät vinkel, vid \(B\) respektive \(C\).')),
         li(r'Motsvarande sidor: \(\frac{BQ}{CD}=\frac{BP}{PC}\)', mt(r'\frac{BQ}{CD}=\frac{a}{2a}=\frac12'),
            p(r'\(CD=AB\) i rektangeln, så \(BQ=\frac12AB\).')),
         li(r'\(AQ=AB+BQ\)', mt(r'AQ=\frac32AB'), mt(r'\frac{AB}{AQ}=\frac23'))],
        r'\(\frac23\)',
        ledtrad=r'Leta efter två likformiga trianglar med hörnet \(P\). Hur lång är \(BQ\) jämfört med \(AB\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
