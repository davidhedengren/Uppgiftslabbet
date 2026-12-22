r"""Kvalitetslyft fas 5, Ma2c: topptriangel_transversal, sista delen 3.600–3.2175 (29 uppgifter, 2026-12-22).

Förut:
- Nivå 1-uppgifterna 3.600–3.611 hade rubriker utan matematik, till exempel ”Halvera BC”, ”Lös ut x”,
  ”Längdskala” och ”Lös”.
- Det fanns ⇒-kedjor i 3.607, 3.2017–3.2021, 3.2142, 3.2143, 3.2146 och 3.2172.
- 3.2174 och 3.2175 hade aligned-block och rubriken ”Kontroll”.

Nu:
- Satsen eller delningsförhållandet står i rubriken, och varje räkning står på en egen rad.
- Prövningen heter ”Pröva: …”.
- 3.2175 har pq-formeln i stegen ”Pq-formeln” och ”Sätt in p och q”.
- 3.2174 behåller sin figur.
- I 3.611 har ”alltså” strukits.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-topptriangel-c-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'topptriangel_transversal'
TT = r'Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}\)'
TV = r'Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)'


def u_3_600(g):
    return enkel(
        [li(r'\(D\) är mittpunkt: \(\frac{AD}{AB}=\frac12\)', p(r'Triangeln \(ADE\) har hälften så långa sidor som \(ABC\).')),
         li(r'\(DE=\frac12\cdot BC\)', mt(r'DE=\frac{18}{2}'), mt(r'DE=9'))],
        '9 cm')


def u_3_601(g):
    return enkel(
        [li(r'Tvärslån sitter mitt på benen: längdskalan \(\frac12\)',
            p('Tvärslån och marken är parallella, så den lilla triangeln upptill har hälften så långa sidor som hela.')),
         li(r'Tvärslån \(=\frac12\cdot1{,}2\)', mt(r'\frac{1{,}2}{2}=0{,}6'))],
        '0,6 m')


def u_3_602(g):
    return enkel(
        [li(r'Längdskalan: \(\frac{AD}{AB}=\frac13\)', p(r'\(DE\parallel BC\), så triangeln \(ADE\) är likformig med '
                                                         r'\(ABC\).')),
         li(r'\(DE=\frac13\cdot BC\)', mt(r'DE=\frac{24}{3}'), mt(r'DE=8'))],
        r'\(DE=8\)')


def u_3_603(g):
    return enkel(
        [li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{AE}{AC}=\frac{DE}{BC}\)',
            p(r'Triangeln \(ADE\) är likformig med \(ABC\). Hela sidor jämförs med hela sidor.')),
         li(r'\(DB\) är bara en del av sidan',
            p(r'Kvoten \(\dfrac{AD}{DB}\) jämför två delar av samma sida och kan inte jämföras med \(\dfrac{DE}{BC}\).'))],
        r'\(\dfrac{AD}{AB}=\dfrac{DE}{BC}\)')


def u_3_604(g):
    return enkel(
        [li(r'Längdskalan från \(ABC\) till \(ADE\): \(\frac{AD}{AB}\)', mt(r'\frac{5}{20}=0{,}25'))],
        '0,25')


def u_3_605(g):
    return enkel(
        [li(r'Linan sitter \(\frac23\) av vägen ner: längdskalan \(\frac23\)',
            p('Stödlinan är parallell med botten, så triangeln ovanför linan är likformig med hela tältet.')),
         li(r'Stödlinan \(=\frac23\cdot2{,}4\)', mt(r'\frac23\cdot2{,}4=1{,}6'))],
        '1,6 m')


def u_3_606(g):
    return enkel(
        [li(r'\(D\) delar \(AB\) mitt itu, så \(E\) delar \(AC\) mitt itu',
            p(r'En sträcka parallell med \(BC\) delar sidorna i samma förhållande.')),
         li(r'\(x\) är lika lång som den andra halvan', mt(r'x=7'))],
        r'\(x=7\)')


def u_3_607(g):
    return enkel(
        [li(TV, mt(r'\frac26=\frac3x')), li(r'Lös ut \(x\): \(x=\frac{3\cdot6}{2}\)', mt(r'x=9'))],
        r'\(x=9\)')


def u_3_608(g):
    return enkel(
        [li(r'\(DE\parallel BC\): sidorna delas i samma förhållande räknat från \(A\)',
            p(r'Först biten närmast \(A\), sedan biten närmast basen, på båda sidorna.')),
         li(TV)],
        r'\(\dfrac{AE}{EC}\)')


def u_3_609(g):
    return enkel(
        [li(r'Samma delning på båda sidorna: \(AE:EC=AD:DB=1:2\)'),
         li(r'\(EC\) är dubbelt så lång som \(AE\)', mt(r'EC=2\cdot4'), mt(r'EC=8'))],
        '8 cm')


def u_3_610(g):
    return enkel(
        [li(r'\(AD=DB\), så \(D\) ligger mitt på \(AB\)',
            p(r'Cykelbanorna är parallella, så \(E\) ligger också mitt på \(AC\).')),
         li(r'\(EC=AE\)', mt(r'EC=420'))],
        '420 m')


def u_3_611(g):
    return enkel(
        [li(r'\(AD=DB=3\): \(AB\) delas mitt itu',
            p(r'Eftersom \(DE\parallel BC\) delas \(AC\) i samma förhållande, också mitt itu.')),
         li(r'\(AE=EC\)', mt(r'x=5{,}5'))],
        r'\(x=5{,}5\)')


def u_3_2017(g):
    return enkel(
        [li(r'Hela sidan \(AB=4+6\)', mt(r'AB=10')),
         li(TT, mt(r'\frac{7}{BC}=\frac{4}{10}'), mt(r'BC=\frac{7\cdot10}{4}'), mt(r'BC=17{,}5'))],
        '17,5',
        ledtrad=r'Jämför den lilla triangeln \(ADE\) med hela triangeln \(ABC\). Vilken sida i \(ABC\) motsvarar \(AD\)?')


def u_3_2018(g):
    return enkel(
        [li(TV, mt(r'\frac64=\frac{7{,}5}{x}')), li(r'Lös ut \(x\): \(x=\frac{7{,}5\cdot4}{6}\)', mt(r'x=5'))],
        r'\(EC=5\)')


def u_3_2019(g):
    return enkel(
        [li(r'Likformiga trianglar med spetsen i skuggans ände',
            p(r'Kalla skuggan \(s\). Den stora triangeln har basen \(s+8{,}1\) och höjden 4,5 m.')),
         li(r'Topptriangelsatsen: \(\frac{1{,}8}{4{,}5}=\frac{s}{s+8{,}1}\)', mt(r'1{,}8(s+8{,}1)=4{,}5s'),
            mt(r'1{,}8s+14{,}58=4{,}5s'), mt(r'14{,}58=2{,}7s'), mt(r's=5{,}4'))],
        '5,4 m',
        ledtrad=r'Den stora triangeln har basen \(s+8{,}1\) och den lilla basen \(s\). Höjderna är 4,5 m och 1,8 m.')


def u_3_2020(g):
    return enkel(
        [li(r'Topptriangeln ovanför bjälken har höjden \(3{,}0-1{,}2\)', mt(r'3{,}0-1{,}2=1{,}8'),
            p('Den är likformig med hela takstolen.')),
         li(r'Topptriangelsatsen: \(\frac{b}{8{,}0}=\frac{1{,}8}{3{,}0}\)', mt(r'b=8{,}0\cdot0{,}6'), mt(r'b=4{,}8'))],
        '4,8 m')


def u_3_2021(g):
    return enkel(
        [li(r'Hela sidan \(AB=x+3\)'),
         li(r'Topptriangelsatsen: \(\frac{AD}{AB}=\frac{DE}{BC}\)', mt(r'\frac{x}{x+3}=\frac{4}{10}'), mt(r'10x=4(x+3)'),
            mt(r'10x=4x+12'), mt(r'6x=12'), mt(r'x=2'))],
        r'\(x=2\)',
        ledtrad=r'Hela sidan \(AB\) är \(x+3\). Jämför med förhållandet \(DE:BC\).')


def u_3_2022(g):
    return enkel(
        [li(TT, p(r'Triangeln \(ADE\) är likformig med \(ABC\), så hela sidor ska jämföras med hela sidor.'))],
        r'\(\frac{AD}{AB}=\frac{DE}{BC}\)',
        ledtrad=r'Vilka sidor i den lilla triangeln \(ADE\) motsvarar vilka sidor i \(ABC\)?')


def u_3_2140(g):
    return enkel(
        [li(r'Randen går mellan mittpunkterna: längdskalan \(\frac12\)',
            p('Randen är parallell med basen, så den lilla triangeln vid spetsen är likformig med hela vimpeln.')),
         li(r'Randen \(=\frac12\cdot36\)', mt(r'\frac12\cdot36=18'))],
        '18 cm')


def u_3_2141(g):
    return enkel(
        [li(r'Mittpunkter: \(\frac{AD}{AB}=\frac{AE}{AC}=\frac12\)',
            p(r'Då är \(DE\parallel BC\) enligt omvändningen av topptriangelsatsen.')),
         li(r'\(DE=\frac12\cdot BC\)', mt(r'DE=\frac12\cdot13'), mt(r'DE=6{,}5'))],
        '6,5 cm',
        ledtrad=r'Den lilla triangeln \(ADE\) har längdskalan \(\frac12\) jämfört med \(ABC\).')


def u_3_2142(g):
    return enkel(
        [li(r'Den lodräta sträckan \(h\) är parallell med rampens höjd',
            p('Den lilla triangeln vid starten är likformig med hela triangeln.')),
         li(r'Topptriangelsatsen: \(\frac{h}{1{,}2}=\frac38\)', mt(r'h=\frac{3\cdot1{,}2}{8}'), mt(r'h=0{,}45'))],
        '0,45 m')


def u_3_2143(g):
    return enkel(
        [li(TV, mt(r'\frac{10}{7}=\frac{14}{x}')), li(r'Lös ut \(x\): \(x=\frac{7\cdot14}{10}\)', mt(r'x=9{,}8'))],
        '9,8 m',
        ledtrad=r'\(DE\) delar de två sidorna i samma förhållande.')


def u_3_2144(g):
    return enkel(
        [li(TV, mt(r'\frac x6=\frac58')), li(r'Lös ut \(x\): \(x=\frac{6\cdot5}{8}\)', mt(r'x=\frac{30}{8}'),
                                               mt(r'x=3{,}75'))],
        r'\(x=3{,}75\)')


def u_3_2145(g):
    return enkel(
        [li(r'Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}=\frac{AE}{AC}\)'),
         li(TV),
         li(r'Felet: \(\frac{DE}{BC}=\frac{AD}{DB}\)',
            p(r'\(DE\) ska jämföras med hela sidan \(AB\), inte med delen \(DB\).'))],
        r'\(\frac{DE}{BC}=\frac{AD}{DB}\)',
        ledtrad=r'När \(DE\) jämförs med \(BC\) ska du jämföra hela trianglarnas sidor.')


def u_3_2146(g):
    return enkel(
        [li(r'Hela sidan: \(AB=AD+DB\)',
            p(r'\(AD:DB=2:3\) betyder att \(AD\) är 2 delar och \(DB\) är 3 delar. Hela \(AB\) är då \(2+3=5\) delar.'),
            mt(r'AD:AB=2:5')),
         li(r'Topptriangelsatsen: \(\dfrac{DE}{BC}=\dfrac{AD}{AB}\)', mt(r'\frac{8}{BC}=\frac25'),
            mt(r'BC=\frac{8\cdot5}{2}'), mt(r'BC=20'))],
        '20 cm',
        ledtrad=r'\(AD\) är 2 av de 5 delarna i \(AB\).')


def u_3_2147(g):
    return enkel(
        [li(r'Trianglar från spetsen: längdskalorna \(1:2:3\)',
            p('Banden är lika höga, så trianglarna från spetsen ned till första linjen, andra linjen och basen har '
              'höjderna 1, 2 och 3 delar.')),
         li(r'Areaskalan \(=(\text{längdskalan})^2\): \(1:4:9\)', mt(r'4\cdot5=20'), mt(r'9\cdot5=45')),
         li(r'Det nedersta bandet: \(45-20\)', mt(r'45-20=25'))],
        '25 cm²')


def u_3_2172(g):
    return enkel(
        [li(r'Topptriangelsatsen från den gemensamma spetsen',
            p(r'Den lilla triangeln har sidan \(b\), och den stora har sidan \(a\). Längs den nedre sidan är avstånden '
              r'\(3x\) och \(2x+3x=5x\).')),
         li(r'\(\frac ba=\frac{3x}{5x}\)', mt(r'\frac ba=\frac35'), mt(r'a=\frac53b'))],
        r'\(a=\frac53b\)')


def u_3_2174(g):
    fig = re.search(r'<span class="fig">.*?</svg></span>', g['spelDelar'][0]['s'], re.S).group(0)
    lik = li(r'Triangeln ovanför rektangeln är likformig med hela triangeln (basen \(12\), höjden \(8\))',
             p('Rektangelns översida är parallell med basen. Förhållandet mellan bas och höjd är därför detsamma i båda '
               'trianglarna.'), fig)
    a = [lik,
         li(r'Kvadratens sida \(s\): den lilla triangeln har basen \(s\) och höjden \(8-s\)',
            mt(r'\frac{s}{12}=\frac{8-s}{8}')),
         li(r'Multiplicera korsvis: \(8s=12(8-s)\)', mt(r'8s=96-12s'), mt(r'20s=96'), mt(r's=4{,}8')),
         li(r'Pröva: \(\frac{4{,}8}{12}=\frac{8-4{,}8}{8}\)', mt(r'\frac{4{,}8}{12}=0{,}4'), mt(r'\frac{3{,}2}{8}=0{,}4'))]
    b = [lik,
         li(r'Bredden \(b\) uttryckt i höjden \(h\): \(\frac{b}{12}=\frac{8-h}{8}\)', mt(r'b=\frac{12(8-h)}{8}'),
            mt(r'b=12-1{,}5h')),
         li(r'Rektangelns area: \(A=b\cdot h\)', mt(r'A(h)=(12-1{,}5h)\,h'), mt(r'A(h)=12h-1{,}5h^2')),
         li(r'Största värdet mitt emellan nollställena \(h=0\) och \(h=8\)',
            p(r'\(A(h)=h(12-1{,}5h)\) är 0 för \(h=0\) och \(h=8\). Symmetrilinjen ligger mitt emellan.'),
            mt(r'h=\frac{0+8}{2}=4')),
         li(r'Största arean: \(A(4)\)', mt(r'A(4)=12\cdot4-1{,}5\cdot4^2'), mt(r'A(4)=48-24=24')),
         li(r'Rektangeln är \(6\) cm bred och \(4\) cm hög',
            p('Den täcker precis halva triangeln, som har arean 48 cm².'))]
    return delf(g, (a, '4,8 cm'),
                (b, '24 cm²', r'Kalla rektangelns höjd \(h\). Uttryck bredden i \(h\) med hjälp av den lilla triangeln, och '
                              r'ställ upp arean som en funktion av \(h\).'))


def u_3_2175(g):
    return enkel(
        [li(TV, p(r'\(DE\) är parallell med \(BC\), så den delar sidorna \(AB\) och \(AC\) i samma förhållande.'),
            mt(r'\frac{x}{6}=\frac{4}{x+2}')),
         li(r'Multiplicera korsvis: \(x(x+2)=6\cdot4\)', mt(r'x^2+2x=24'), mt(r'x^2+2x-24=0')),
         li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)', p(r'Ekvationen har formen \(x^2+px+q=0\), så vi använder pq-formeln. Här är \(p=2\) och '
                                                                         r'\(q=-24\).')),
         li(r'Sätt in p och q: \(-\frac p2=-1\)', mt(r'x=-1\pm\sqrt{1+24}'), mt(r'x=-1\pm5'), mt(r'x_1=4'),
            mt(r'x_2=-6')),
         li(r'Längden är positiv: \(x=4\)', p(r'En sträcka kan inte ha negativ längd, så \(x=-6\) förkastas.')),
         li(r'Pröva: \(\frac{AD}{DB}=\frac{AE}{EC}\) med \(x=4\)', mt(r'\frac{AD}{DB}=\frac46'),
            mt(r'\frac{AE}{EC}=\frac{4}{4+2}=\frac46'))],
        r'\(x=4\)',
        ledtrad=r'Transversalsatsen ger en ekvation med \(x\) på båda sidorna av likhetstecknet.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
