r"""Kvalitetslyft fas 5, Ma2c: geometriska begrepp och definitioner, andra delen 3.291–3.2081 och 6.07 (25 uppgifter, 2026-12-22).

Förut:
- Rubrikerna var allmänna: ”Definition”, ”Lös”, ”Kontroll”, ”Slutsats”, ”Känn igen höjden”, ”Tre trianglar”.
- 3.494, 3.495, 3.496 och 3.505 var löptext utan rubriker. 3.494 hade lösa stycken som ”Kl.” och ”3.40 pekar den …”.
- 3.495 hade en ⇔-kedja på en rad. 3.2074, 3.2075, 3.2076 och 3.2080 hade ⇒. 3.2079 hade \qquad.
- Ledtrådarna i 3.321 och 3.351 upprepade frågan.

Nu:
- Facit har numrerade steg, och rubriken visar regeln med uppgiftens vinklar, till exempel ”Vertikalvinklar:
  \(4x-35=2x+15\)” eller ”Minutvisaren: \(6^\circ\) per minut”.
- Nya figurer i facit:
  - medianen (3.321)
  - parallellogram och parallelltrapets (3.351, 3.2069)
  - höjden (3.2070)
  - urtavlan kl. 3.40 (3.494)
  - komplementvinklar (3.327)
  - den regelbundna sexhörningen (3.2071)
  - femhörningen delad i tre trianglar (3.2073)
  - triangeln med bisektrisen (3.505)
- 3.496 löses med pq-formeln, med p och q utskrivna.

Svaren är kontrollräknade och oförändrade:
- 3.494: \(240^\circ-110^\circ=130^\circ\)
- 3.496: 12 och 15
- 3.505: \(82{,}5^\circ\)
- 3.2080: 9
- 3.2081: \(125^\circ\)

Figurerna ritas med `tools/fas5_geo_hjalp.py`.

Kör: python3 tools/bygg-fas5-ma2-geometriska-begrepp-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import (fig_hojd, fig_median, fig_fyrhorning, fig_klocka, fig_komplement,  # noqa: E402
                            fig_regelbunden, fig_triangel_bisektris)

FIL, OMR = 'uppgifterma2.js', 'geometriska_begrepp_definitioner'


def u_3_291(g):
    return enkel(
        [li(r'\(AD\) är höjden: den bildar rät vinkel med \(BC\)'),
         li(r'\(AF\) är medianen: strecken visar att \(BF=FC\)', p(r'\(AF\) går till mittpunkten av \(BC\).')),
         li(r'Kvar är \(AE\), som delar vinkeln \(A\) mitt itu',
            p(r'Bisektrisen ligger mellan höjden och medianen.'))],
        r'\(AE\)')


def u_3_303(g):
    return enkel(
        [li(r'Linjen har bara punkten \(T\) gemensam med cirkeln',
            p(r'En sådan linje kallas tangent. Radien till \(T\) är vinkelrät mot tangenten.')),
         li('Sekant, korda och transversal skär fler gånger',
            p('En sekant skär cirkeln i två punkter. En korda är en sträcka mellan två punkter på cirkeln. En '
              'transversal skär två andra linjer.'))],
        'Tangent')


def u_3_321(g):
    return enkel(
        [li(r'Medianen \(AM\) går till mittpunkten \(M\) på \(BC\)', fig_median(),
            p(r'Strecken visar att \(BM=MC\).'))],
        'Median',
        ledtrad='Ordet kommer från latinets <em>medius</em>, som betyder mitten.')


def u_3_327(g):
    return enkel(
        [li(r'Komplementvinklar: \(v+35^\circ=90^\circ\)', fig_komplement(35, 'v'),
            mt(r'v=90^\circ-35^\circ'), mt(r'v=55^\circ'))],
        r'\(55^\circ\).')


def u_3_347(g):
    return enkel(
        [li(r'Sidovinklar: \(x+118^\circ=180^\circ\)',
            p(r'\(x\) och \(118^\circ\) ligger bredvid varandra längs samma linje och bildar en rak vinkel.'),
            mt(r'x=180^\circ-118^\circ'), mt(r'x=62^\circ'))],
        r'\(x=62^\circ\)')


def u_3_351(g):
    return enkel(
        [li(r'Två par parallella sidor: \(AB\parallel DC\) och \(AD\parallel BC\)', fig_fyrhorning('parallellogram'),
            p('Pilarna visar vilka sidor som är parallella. En sådan fyrhörning kallas parallellogram.'))],
        'Parallellogram',
        ledtrad='Rita två par parallella linjer som skär varandra. Vilken figur bildas?')


def u_3_494(g):
    return enkel(
        [li(r'Minutvisaren: \(6^\circ\) per minut', fig_klocka(3, 40),
            p(r'Den går \(360^\circ\) på 60 minuter. Klockan 3.40 pekar den \(240^\circ\) från tolvan.'),
            mt(r'40\cdot6^\circ=240^\circ')),
         li(r'Timvisaren: \(30^\circ\) per timme och \(0{,}5^\circ\) per minut',
            p('Klockan 3.40 har den gått förbi trean med 40 minuter.'),
            mt(r'3\cdot30^\circ+40\cdot0{,}5^\circ=110^\circ')),
         li(r'Vinkeln mellan visarna: \(240^\circ-110^\circ\)', mt(r'240^\circ-110^\circ=130^\circ'),
            p(r'Den är mindre än \(180^\circ\), så det är den minsta vinkeln.'))],
        r'\(130^\circ\)')


def u_3_495(g):
    return enkel(
        [li(r'Kalla vinkeln \(v\): supplementvinkeln är \(180^\circ-v\) och komplementvinkeln \(90^\circ-v\)'),
         li(r'Supplementvinkeln är fyra gånger komplementvinkeln', mt(r'180-v=4(90-v)'), mt(r'180-v=360-4v'),
            mt(r'3v=180'), mt(r'v=60')),
         li(r'Pröva: \(120^\circ=4\cdot30^\circ\)',
            p(r'Supplementvinkeln är \(120^\circ\) och komplementvinkeln \(30^\circ\).'))],
        r'\(60^\circ\)')


def u_3_496(g):
    return enkel(
        [li(r'Med \(n\) hörn är varje yttervinkel \(\frac{360^\circ}{n}\)',
            p(r'Yttervinklarnas summa är alltid \(360^\circ\). När den inre vinkeln är \(6^\circ\) större, är '
              r'yttervinkeln \(6^\circ\) mindre.'), mt(r'\frac{360}{n}-\frac{360}{n+3}=6')),
         li(r'Multiplicera med \(n(n+3)\)', mt(r'360(n+3)-360n=6n(n+3)'), mt(r'1080=6n^2+18n'),
            mt(r'n^2+3n-180=0')),
         li(r'Pq-formeln med \(p=3\) och \(q=-180\)', mt(r'n=-1{,}5\pm\sqrt{1{,}5^2+180}'),
            mt(r'n=-1{,}5\pm13{,}5'), mt(r'n=12'), p('eller'), mt(r'n=-15'),
            p(r'Antalet hörn är positivt. Den ena månghörningen har 12 hörn och den andra \(12+3=15\).')),
         li(r'Pröva: \(156^\circ-150^\circ=6^\circ\)',
            mt(r'180^\circ-\frac{360^\circ}{12}=150^\circ'), mt(r'180^\circ-\frac{360^\circ}{15}=156^\circ'))],
        '12 hörn och 15 hörn')


def u_3_505(g):
    return enkel(
        [li(r'Vinklarna \(2t\), \(3t\) och \(7t\) har summan \(180^\circ\)', mt(r'12t=180^\circ'), mt(r't=15^\circ'),
            p(r'Vinklarna är \(30^\circ\), \(45^\circ\) och \(105^\circ\).')),
         li(r'Bisektrisen \(CD\) delar \(105^\circ\) i två vinklar på \(52{,}5^\circ\)',
            fig_triangel_bisektris(30, 45, {'A': '30°', 'B': '45°', 'D': 'x'})),
         li(r'Triangeln \(BDC\): \(x=180^\circ-45^\circ-52{,}5^\circ\)', mt(r'x=82{,}5^\circ')),
         li(r'Triangeln \(ADC\) ger den andra vinkeln vid \(D\)', mt(r'180^\circ-30^\circ-52{,}5^\circ=97{,}5^\circ'),
            p(r'Vinklarna vid \(D\) är sidovinklar: \(82{,}5^\circ+97{,}5^\circ=180^\circ\). Den minsta är '
              r'\(82{,}5^\circ\).'))],
        r'\(82{,}5^\circ\)')


def u_6_07(g):
    return enkel(
        [li(r'Basvinklarna är lika stora: \(B=C\)', p(r'Triangeln är likbent med \(AB=AC\).')),
         li(r'Vinkelsumman: \(2B+50^\circ=180^\circ\)', mt(r'2B=130^\circ'), mt(r'B=65^\circ'))],
        '65°.')


def u_3_2068(g):
    return enkel(
        [li(r'Likbelägna vinklar: \(57^\circ\) även vid den övre linjen',
            p(r'Vid den övre linjen är vinkeln mellan linjen åt höger och transversalen uppåt också \(57^\circ\).')),
         li(r'Sidovinklar: \(x+57^\circ=180^\circ\)', mt(r'x=180^\circ-57^\circ'), mt(r'x=123^\circ'))],
        r'\(123^\circ\)')


def u_3_2069(g):
    return enkel(
        [li(r'Bara \(AB\parallel DC\): ett par parallella sidor', fig_fyrhorning('trapets'),
            p('Parallellogram, romb och rektangel har två par parallella sidor. Med exakt ett par heter fyrhörningen '
              'parallelltrapets.'))],
        'Parallelltrapets')


def u_3_2070(g):
    return enkel(
        [li(r'Höjden \(h\) från \(C\) är vinkelrät mot \(AB\)', fig_hojd(),
            p(r'Den används när triangelns area beräknas: \(A=\frac{b\cdot h}{2}\).'))],
        'Höjd')


def u_3_2071(g):
    return enkel(
        [li(r'Sex lika stora vinklar delar på \(720^\circ\)', fig_regelbunden(6, vinkeltext='120°'),
            mt(r'\frac{720^\circ}{6}=120^\circ'))],
        r'\(120^\circ\)')


def u_3_2072(g):
    return enkel(
        [li(r'Den tredje vinkeln: \(180^\circ-34^\circ-56^\circ\)', mt(r'180^\circ-34^\circ-56^\circ=90^\circ')),
         li(r'En vinkel är \(90^\circ\): triangeln är rätvinklig')],
        'Rätvinklig')


def u_3_2073(g):
    return enkel(
        [li(r'Diagonalerna \(AC\) och \(AD\) delar femhörningen i tre trianglar', fig_regelbunden(5, True),
            p('Trianglarnas vinklar bildar tillsammans femhörningens vinklar.')),
         li(r'Tre trianglar med \(180^\circ\) var', mt(r'3\cdot180^\circ=540^\circ'))],
        r'\(540^\circ\)')


def u_3_2074(g):
    return enkel(
        [li(r'Likbelägna vinklar är lika stora: \(5x-20=3x+12\)', mt(r'2x=32'), mt(r'x=16')),
         li(r'Pröva: båda vinklarna blir \(60^\circ\)', mt(r'5\cdot16-20=60'), mt(r'3\cdot16+12=60'))],
        r'\(x=16\)')


def u_3_2075(g):
    return enkel(
        [li(r'Den större vinkeln \(v\), den mindre \(v-24^\circ\)', mt(r'v+(v-24^\circ)=90^\circ')),
         li(r'Lös \(2v-24^\circ=90^\circ\)', mt(r'2v=114^\circ'), mt(r'v=57^\circ')),
         li(r'Pröva: \(57^\circ+33^\circ=90^\circ\) och \(57^\circ-33^\circ=24^\circ\)')],
        r'Den större vinkeln är \(57^\circ\).')


def u_3_2076(g):
    return enkel(
        [li(r'Vertikalvinklar är lika stora: \(4x-35=2x+15\)', mt(r'2x=50'), mt(r'x=25')),
         li(r'Pröva: båda vinklarna blir \(65^\circ\)', mt(r'4\cdot25-35=65'), mt(r'2\cdot25+15=65'))],
        r'\(x=25\)')


def u_3_2077(g):
    return enkel(
        [li(r'Kvadraten har fyra vinklar på \(90^\circ\) och fyra lika långa sidor',
            p('Fyra räta vinklar gör kvadraten till en rektangel. Fyra lika långa sidor gör den till en romb.')),
         li('Omvänt gäller inte',
            p('En rektangel behöver inte ha lika långa sidor, och en romb behöver inte ha räta vinklar.'))],
        'Alla kvadrater är rektanglar, och alla kvadrater är romber.')


def u_3_2078(g):
    return enkel(
        [li(r'En hjälplinje genom \(Z\), parallell med de andra, delar \(x\) i två delar'),
         li(r'Alternatvinklar: delarna är \(38^\circ\) och \(47^\circ\)', mt(r'x=38^\circ+47^\circ'),
            mt(r'x=85^\circ'))],
        r'\(85^\circ\)')


def u_3_2079(g):
    return enkel(
        [li(r'Bisektriserna halverar \(64^\circ\) och \(116^\circ\)', mt(r'\frac{64^\circ}{2}=32^\circ'),
            mt(r'\frac{116^\circ}{2}=58^\circ')),
         li(r'Vinkeln mellan bisektriserna: \(x=32^\circ+58^\circ\)', mt(r'x=90^\circ'),
            p(r'Sidovinklar har summan \(180^\circ\), så halvorna har alltid summan \(90^\circ\).'))],
        r'\(90^\circ\)')


def u_3_2080(g):
    return enkel(
        [li(r'Vinkelsumman på två sätt: \((n-2)\cdot180=140n\)', mt(r'180n-360=140n'), mt(r'40n=360'), mt(r'n=9')),
         li(r'Pröva: \(7\cdot180^\circ=1260^\circ=9\cdot140^\circ\)')],
        '9 hörn')


def u_3_2081(g):
    return enkel(
        [li(r'Vinklarna \(B\) och \(C\) har summan \(180^\circ-70^\circ\)', mt(r'\angle B+\angle C=110^\circ')),
         li(r'Bisektriserna halverar: \(\angle IBC+\angle ICB=55^\circ\)', mt(r'\frac{110^\circ}{2}=55^\circ')),
         li(r'Triangeln \(BIC\): \(x=180^\circ-55^\circ\)', mt(r'x=125^\circ'))],
        r'\(125^\circ\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
