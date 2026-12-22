r"""Kvalitetslyft fas 5, Ma2c: likformighet, sista delen 3.636–3.2170 och 6.08 (22 uppgifter, 2026-12-22).

Förut:
- Nivå 1-uppgifterna 3.636–3.647 hade facit som löpande text, eller rubriker utan matematik.
- Exempel på rubriker: ”Lös”, ”Multiplicera”, ”Sidan”, ”Priset” och ”Proportionen”.
- Det fanns ⇒ i 3.2010, 3.2014, 3.2169 och 3.2170, och \quad i 3.2011.
- Svaret i 3.645 var bara ”Ja.”.
- 3.2014 svarade 202,50 kr, fast frågan bad om en decimal.

Nu:
- Skalan eller proportionen står i rubriken, och varje räkning står på en egen rad.
- Svarsraden i 3.645 är samma som det rätta alternativet.
- 3.2014 svarar 202,5 kr.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-likformighet-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'likformighet'
SOL = 'Solstrålarna är parallella, så föremålen bildar likformiga trianglar med sina skuggor.'


def u_3_636(g):
    return enkel(
        [li(r'Längdskalan: \(\frac63=\frac84\)', mt(r'\frac63=2'), mt(r'\frac84=2'),
            p('Den stora triangelns sidor är dubbelt så långa.')),
         li(r'\(x\) motsvarar \(5\): \(x=2\cdot5\)', mt(r'x=10'))],
        r'\(x=10\).')


def u_3_637(g):
    return enkel(
        [li(r'Skala \(1:20\): verkligheten är \(20\) gånger så lång', mt(r'20\cdot21=420\text{ cm}')),
         li(r'Byt enhet: \(100\text{ cm}=1\text{ m}\)', mt(r'420\text{ cm}=4{,}2\text{ m}'))],
        '4,2 m.')


def u_3_638(g):
    return enkel(
        [li(r'Längdskalan ur bredderna: \(\frac{20}{10}\)', mt(r'\frac{20}{10}=2')),
         li(r'Höjden förstoras lika mycket: \(2\cdot15\)', mt(r'2\cdot15=30\text{ cm}'))],
        '30 cm.')


def u_3_639(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{DE}{AB}=\frac{12}{4}\)', mt(r'\frac{12}{4}=3')),
         li(r'\(EF\) motsvarar \(BC\): \(EF=3\cdot BC\)', mt(r'EF=3\cdot3'), mt(r'EF=9\text{ cm}'))],
        'Sidan EF är 9 cm.')


def u_3_640(g):
    return enkel(
        [li(r'Skala \(1:50\): verkligheten är \(50\) gånger så lång', mt(r'8\cdot50=400\text{ cm}')),
         li(r'Byt enhet: \(100\text{ cm}=1\text{ m}\)', mt(r'400\text{ cm}=4\text{ m}'))],
        '4 m')


def u_3_641(g):
    return enkel(
        [li(r'Längdskalan ur bredderna: \(\frac62\)', mt(r'\frac62=3')),
         li(r'Längden förstoras lika mycket: \(3\cdot5\)', mt(r'3\cdot5=15'))],
        '15 cm')


def u_3_642(g):
    return enkel(
        [li(r'Omkretsen följer längdskalan \(3\)', p('Alla sidor blir tre gånger så långa, så omkretsen blir också '
                                                    'tre gånger så stor.')),
         li(r'Den stora omkretsen \(=3\cdot12\)', mt(r'3\cdot12=36'))],
        '36 m')


def u_3_643(g):
    return enkel(
        [li(r'Pinnen: skuggan är \(\frac21=2\) gånger höjden', p(SOL)),
         li(r'Flaggstången har samma förhållande: \(\text{höjd}=\frac{16}{2}\)', mt(r'\frac{16}{2}=8\text{ m}'))],
        '8 m.')


def u_3_644(g):
    return enkel(
        [li(r'Skuggornas längdskala: \(\frac{18}{3}\)', p(SOL), mt(r'\frac{18}{3}=6')),
         li(r'Trädet är lika många gånger högre: \(6\cdot1{,}5\)', mt(r'6\cdot1{,}5=9\text{ m}'))],
        '9 m.')


def u_3_645(g):
    return enkel(
        [li(r'Vinkelsumman: den tredje vinkeln \(=180^\circ-50^\circ-70^\circ\)', mt(r'180^\circ-50^\circ-70^\circ=60^\circ'),
            p(r'Båda trianglarna har vinklarna \(50^\circ\), \(60^\circ\) och \(70^\circ\).')),
         li('Samma vinklar ger likformiga trianglar', p('Trianglar med samma vinklar är likformiga. '
                                                                     'Storleken spelar ingen roll.'))],
        'Ja, eftersom vinklarna är lika stora')


def u_3_647(g):
    return enkel(
        [li(r'Längdskalan \(2\) ger areaskalan \(2^2\)', mt(r'2^2=4'),
            p('Figuren visar att fyra kopior av den lilla kvadraten får plats i den stora.'))],
        '4 gånger')


def u_6_08(g):
    return enkel(
        [li(r'Likformiga trianglar: \(\frac{h}{5{,}4}=\frac{1{,}6}{2{,}4}\)', p(SOL)),
         li(r'Lös ut \(h\): \(h=5{,}4\cdot\frac{1{,}6}{2{,}4}\)', mt(r'h=3{,}6'))],
        '3,6 m.')


def u_3_2009(g):
    return enkel(
        [li(r'Likformiga trianglar: \(\frac{h}{11}=\frac{1{,}2}{1{,}5}\)', p(SOL), mt(r'\frac{1{,}2}{1{,}5}=0{,}8')),
         li(r'Lös ut \(h\): \(h=11\cdot0{,}8\)', mt(r'h=8{,}8'))],
        '8,8 m')


def u_3_2010(g):
    return enkel(
        [li(r'Areaskalan \(=(\text{längdskalan})^2=25\,000^2\)', mt(r'25\,000^2=625\,000\,000')),
         li(r'Verklig area: \(8\cdot625\,000\,000\text{ cm}^2\)', mt(r'8\cdot625\,000\,000=5\cdot10^{9}\text{ cm}^2')),
         li(r'Byt enhet: \(1\text{ km}^2=10^{10}\text{ cm}^2\)', p(r'\(1\text{ km}=10^5\text{ cm}\), så '
                                                                  r'\(1\text{ km}^2=(10^5)^2\text{ cm}^2\).'),
            mt(r'\frac{5\cdot10^9}{10^{10}}=0{,}5\text{ km}^2'))],
        '0,5 km²')


def u_3_2011(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{13{,}5}{6}\) och \(\frac{22{,}5}{10}\)', mt(r'\frac{13{,}5}{6}=2{,}25'),
            mt(r'\frac{22{,}5}{10}=2{,}25')),
         li(r'\(x\) motsvarar \(8\): \(x=2{,}25\cdot8\)', mt(r'x=18'))],
        r'\(x=18\)')


def u_3_2012(g):
    return enkel(
        [li(r'Areaskalan \(=(\text{längdskalan})^2\)', p('Både bredden och höjden blir 5 gånger så stora.'),
            mt(r'5^2=25'))],
        '25 gånger')


def u_3_2013(g):
    return enkel(
        [li(r'Likformiga trianglar: \(\frac{h}{14}=\frac{1{,}6}{2{,}0}\)',
            p('Lea och trädet står lodrätt, och ljuset har samma vinkel mot marken på båda sidor om spegeln.'),
            mt(r'\frac{1{,}6}{2{,}0}=0{,}8')),
         li(r'Lös ut \(h\): \(h=14\cdot0{,}8\)', mt(r'h=11{,}2'))],
        '11,2 m')


def u_3_2014(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{90}{60}\)', mt(r'\frac{90}{60}=1{,}5')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\)', mt(r'1{,}5^2=2{,}25')),
         li(r'Priset följer arean: \(90\cdot2{,}25\)', mt(r'90\cdot2{,}25=202{,}5'))],
        '202,5 kr')


def u_3_2015(g):
    return enkel(
        [li(r'Skala \(1:18\): verkligheten är \(18\) gånger så lång', mt(r'25\cdot18=450\text{ cm}')),
         li(r'Byt enhet: \(100\text{ cm}=1\text{ m}\)', mt(r'450\text{ cm}=4{,}5\text{ m}'))],
        '4,5 m')


def u_3_2016(g):
    return enkel(
        [li(r'Areaskalan \(=\frac{75}{12}\)', mt(r'\frac{75}{12}=6{,}25')),
         li(r'Längdskalan \(=\sqrt{\text{areaskalan}}\)', mt(r'\sqrt{6{,}25}=2{,}5')),
         li(r'Den större sidan \(=4{,}4\cdot2{,}5\)', mt(r'4{,}4\cdot2{,}5=11'))],
        '11 cm')


def u_3_2169(g):
    return enkel(
        [li(r'Vågrät linje i ögonhöjd \(1{,}6\) m',
            p('Synlinjen bildar två likformiga trianglar med spetsen i ögat: en upp till lyktstolpens topp och en '
              'upp till flaggstångens topp.')),
         li(r'Höjder över ögonhöjden: \(3{,}0-1{,}6\) och \(y\)', mt(r'3{,}0-1{,}6=1{,}4'),
            p(r'Kalla flaggstångens höjd över ögonhöjden \(y\).')),
         li(r'Likformiga trianglar: \(\frac{y}{1{,}4}=\frac{4{,}0+12{,}0}{4{,}0}\)', mt(r'\frac{y}{1{,}4}=4'),
            mt(r'y=5{,}6')),
         li(r'Flaggstångens höjd: \(h=1{,}6+y\)', mt(r'h=1{,}6+5{,}6'), mt(r'h=7{,}2'))],
        '7,2 m')


def u_3_2170(g):
    return enkel(
        [li(r'Gemensam spetsig vinkel och var sin rät vinkel',
            p('Den lilla och den stora triangeln har samma vinklar och är därför likformiga.')),
         li(r'Motsvarande sidor: \(3\leftrightarrow6\) och \(x\leftrightarrow10\)',
            p(r'3 och 6 ligger mitt emot den gemensamma vinkeln. \(x\) och 10 är hypotenusorna.')),
         li(r'Likformiga trianglar: \(\frac{x}{10}=\frac36\)', mt(r'x=10\cdot\frac36'), mt(r'x=5'))],
        r'\(x=5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
