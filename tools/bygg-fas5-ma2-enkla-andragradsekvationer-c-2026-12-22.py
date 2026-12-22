r"""Kvalitetslyft fas 5, Ma2c: enkla_andragradsekvationer, sista delen 2.1500–2.1517 (18 uppgifter, 2026-12-22).

Påfyllnaden 2026-12-08 hade facit med aligned-block, ⇒ och \quad (2.1504, 2.1506, 2.1508, 2.1510, 2.1512–2.1514,
2.1517), allmänna rubriker (”Lös båda”, ”Två värden”, ”Alla lösningar”, ett ensamt ”Kontroll”) och svarsrader som sa
”och” om två lösningar. Nu har varje steg en rubrik för just uppgiften, uträkningen står en rad i taget, och varje
uppgift avslutas med en kontroll. pq-formeln i 2.1516 står med formeln i rubriken och normalformen först. Svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-enkla-andragradsekvationer-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'enkla_andragradsekvationer'
KVR = r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def kvr(uttr):
    return r'Kvadratrotsmetoden med \(' + uttr + r'\) som det kvadrerade uttrycket'


def u_2_1500(g):
    return en(
        [li(r'Få \(x^2\) ensamt: dela båda leden med 4', mt(r'x^2=\frac{9}{4}')),
         li(KVR, mt(r'x=\pm\sqrt{\frac{9}{4}}')),
         li(r'Dra roten ur täljare och nämnare: \(\sqrt{\frac{a}{b}}=\frac{\sqrt a}{\sqrt b}\)',
            mt(r'\sqrt{\frac{9}{4}}=\frac{3}{2}=1{,}5')),
         li(r'Kontroll med \(x=1{,}5\)', mt(r'4\cdot1{,}5^2=4\cdot2{,}25=9'))],
        r'\(x=-1{,}5\) eller \(x=1{,}5\).')


def u_2_1501(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt7'), p(r'7 är ingen jämn kvadrat, så roten står kvar.')),
         li(r'Närmevärde: \(\sqrt7\) ligger mellan \(\sqrt4=2\) och \(\sqrt9=3\)',
            mt(r'\sqrt7\approx2{,}65'), mt(r'2{,}65^2\approx7{,}02'))],
        r'\(x=-\sqrt7\) eller \(x=\sqrt7\).')


def u_2_1502(g):
    return en(
        [li(kvr('x+3'), mt(r'x+3=\pm\sqrt{25}=\pm5')),
         li('Subtrahera 3 i plusfallet och minusfallet', mt(r'x=5-3=2'), mt(r'x=-5-3=-8')),
         li(r'Kontroll med \(x=-8\)', mt(r'(-8+3)^2=(-5)^2=25'))],
        r'\(x=-8\) eller \(x=2\).')


def u_2_1503(g):
    return en(
        [li('Få kvadraten ensam: dela båda leden med 2', mt(r'(x-1)^2=9')),
         li(kvr('x-1'), mt(r'x-1=\pm3')),
         li('Addera 1 i plusfallet och minusfallet', mt(r'x=3+1=4'), mt(r'x=-3+1=-2')),
         li(r'Kontroll med \(x=-2\)', mt(r'2\cdot(-2-1)^2=2\cdot9=18'))],
        r'\(x=-2\) eller \(x=4\).')


def u_2_1504(g):
    return en(
        [li(kvr('2x-1'), mt(r'2x-1=\pm\sqrt9=\pm3')),
         li('Plusfallet', *rader(r'2x-1=3', r'2x=4', r'x=2')),
         li('Minusfallet', *rader(r'2x-1=-3', r'2x=-2', r'x=-1')),
         li(r'Kontroll med \(x=-1\)', mt(r'(2\cdot(-1)-1)^2=(-3)^2=9'))],
        r'\(x=-1\) eller \(x=2\).')


def u_2_1505(g):
    return en(
        [li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=144\pi')),
         li(r'Dela båda leden med \(\pi\)', mt(r'r^2=144')),
         li('Kvadratrotsmetoden: bara den positiva roten är en radie', mt(r'r=\sqrt{144}=12')),
         li(r'Kontroll med \(r=12\)', mt(r'\pi\cdot12^2=144\pi'))],
        'Radien är 12 cm.')


def u_2_1506(g):
    return en(
        [li(r'Sätt in \(s=20\) i \(s=5t^2\)', mt(r'5t^2=20')),
         li(r'Få \(t^2\) ensamt: dela båda leden med 5', mt(r't^2=4')),
         li('Kvadratrotsmetoden: bara den positiva roten är en tid', mt(r't=\sqrt4=2'),
            p(r'\(t=-2\) skulle betyda två sekunder innan stenen släpptes.')),
         li(r'Kontroll med \(t=2\)', mt(r'5\cdot2^2=20'))],
        'Det tar 2 s.')


def u_2_1507(g):
    return en(
        [li(kvr('x-5'), mt(r'x-5=\pm\sqrt2'), p(r'2 är ingen jämn kvadrat, så \(\sqrt2\) står kvar.')),
         li('Addera 5 i plusfallet och minusfallet', mt(r'x=5+\sqrt2'), mt(r'x=5-\sqrt2')),
         li(r'Närmevärden med \(\sqrt2\approx1{,}41\)', mt(r'x\approx6{,}41'), mt(r'x\approx3{,}59'))],
        r'\(x=5-\sqrt2\) eller \(x=5+\sqrt2\).')


def u_2_1508(g):
    return en(
        [li('Få kvadraten ensam: addera 1 och dela med 4', mt(r'4(x+5)^2=100'), mt(r'(x+5)^2=25')),
         li(kvr('x+5'), mt(r'x+5=\pm5')),
         li('Subtrahera 5 i plusfallet och minusfallet', mt(r'x=5-5=0'), mt(r'x=-5-5=-10')),
         li(r'Kontroll med \(x=-10\)', mt(r'4\cdot(-5)^2-1=100-1=99'))],
        r'\(x=-10\) eller \(x=0\).')


def u_2_1509(g):
    return en(
        [li(r'Med ram blir sidan \(x+2\) dm', p('Ramen lägger till 1 dm på varje sida, så sidan blir 2 dm längre.')),
         li(r'Kvadratens area: \(A=s^2\)', mt(r'(x+2)^2=121')),
         li('Kvadratrotsmetoden: bara den positiva roten är en sida', mt(r'x+2=11'), mt(r'x=9')),
         li(r'Kontroll: sidan med ram är 11 dm', mt(r'11^2=121'))],
        'Tavlans sida är 9 dm.')


def u_2_1510(g):
    return en(
        [li(r'Pythagoras sats: \(a^2+b^2=c^2\)', mt(r'x^2+(2x)^2=10^2')),
         li(r'Kvadrera \(2x\): \((2x)^2=4x^2\)', mt(r'x^2+4x^2=100'), mt(r'5x^2=100'), mt(r'x^2=20')),
         li('Kvadratrotsmetoden: bara den positiva roten är en längd', mt(r'x=\sqrt{20}')),
         li(r'Förenkla roten: \(20=4\cdot5\)', mt(r'\sqrt{20}=2\sqrt5\approx4{,}47'))],
        r'\(x=\sqrt{20}=2\sqrt5\approx4{,}47\)')


def u_2_1511(g):
    return en(
        [li(kvr('x-a'), mt(r'x-a=\pm3'), mt(r'x=a\pm3')),
         li(r'Pröva \(a+3=2\)', *rader(r'a=-1', r'a-3=-4'), p('Den andra lösningen är negativ, som den ska.')),
         li(r'Pröva \(a-3=2\)', *rader(r'a=5', r'a+3=8'), p('Den andra lösningen är positiv, så det fallet går inte.')),
         li(r'Kontroll med \(a=-1\)', mt(r'(2+1)^2=9'))],
        r'\(a=-1\)')


def u_2_1512(g):
    return en(
        [li(r'Förändringsfaktorn \(k\) två år i rad: nytt värde \(=\) gammalt \(\cdot\,k^2\)',
            mt(r'200\,000\cdot k^2=128\,000')),
         li('Dela båda leden med 200 000', mt(r'k^2=\frac{128\,000}{200\,000}=0{,}64')),
         li('Kvadratrotsmetoden: förändringsfaktorn är positiv', mt(r'k=\sqrt{0{,}64}=0{,}8')),
         li(r'Förändringsfaktorn \(0{,}8=1-0{,}2\) betyder en minskning med 20 %',
            p(r'Kontroll: \(200\,000\cdot0{,}8=160\,000\) och \(160\,000\cdot0{,}8=128\,000\).'))],
        'Värdet minskar med 20 % per år.')


def u_2_1513(g):
    return en(
        [li(kvr('x^2-10'), mt(r'x^2-10=6'), mt(r'x^2-10=-6')),
         li(r'Plusfallet: \(x^2=16\)', mt(r'x=\pm4')),
         li(r'Minusfallet: \(x^2=4\)', mt(r'x=\pm2')),
         li(r'Kontroll med \(x=2\)', mt(r'(4-10)^2=(-6)^2=36'))],
        r'\(x=-4\), \(x=-2\), \(x=2\) eller \(x=4\).')


def u_2_1514(g):
    return en(
        [li(r'Om \(A^2=B^2\) är \(A=B\) eller \(A=-B\)', p('Två tal har samma kvadrat om de är lika eller motsatta.')),
         li(r'Fallet \(3x-1=x+5\)', *rader(r'2x=6', r'x=3')),
         li(r'Fallet \(3x-1=-(x+5)\)', *rader(r'3x-1=-x-5', r'4x=-4', r'x=-1')),
         li(r'Kontroll med \(x=3\) och \(x=-1\)', mt(r'8^2=8^2'), mt(r'(-4)^2=4^2'))],
        r'\(x=-1\) eller \(x=3\).')


def u_2_1515(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\)', mt(r'(x+3)^2=4x^2')),
         li(r'Högerledet är en kvadrat: \(4x^2=(2x)^2\)', mt(r'(x+3)^2=(2x)^2'),
            p(r'Båda sidorna är positiva längder, så bara den positiva roten gäller.')),
         li(r'Lös \(x+3=2x\)', mt(r'x=3')),
         li('Kontroll: sidorna 3 cm och 6 cm', mt(r'6^2=36'), mt(r'4\cdot3^2=36'))],
        r'\(x=3\)')


def u_2_1516(g):
    return en(
        [li(r'Sätt in \(x=0\) och skriv på normalform \(k^2+pk+q=0\)',
            mt(r'(0-k)^2=k+6'), mt(r'k^2=k+6'), mt(r'k^2-k-6=0')),
         li(r'Pq-formeln: \(k=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\) med \(p=-1\) och \(q=-6\)',
            mt(r'k=\frac12\pm\sqrt{\frac14+6}'), mt(r'k=\frac12\pm\frac52')),
         li(r'Plusfallet och minusfallet', mt(r'k=\frac{1+5}{2}=3'), mt(r'k=\frac{1-5}{2}=-2')),
         li(r'Kontroll: båda ekvationerna har lösningen \(x=0\)',
            p(r'\(k=3\): \((x-3)^2=9\) har lösningarna 0 och 6.'),
            p(r'\(k=-2\): \((x+2)^2=4\) har lösningarna 0 och \(-4\).'))],
        r'\(k=-2\) eller \(k=3\).')


def u_2_1517(g):
    return en(
        [li(r'Lösningarna till \(x^2=c\) är \(\sqrt c\) och \(-\sqrt c\)',
            p(r'Avståndet mellan dem är \(2\sqrt c\).'), *rader(r'2\sqrt c=10', r'\sqrt c=5', r'c=25')),
         li(kvr('x-3'), mt(r'(x-3)^2=25'), mt(r'x-3=\pm5')),
         li('Addera 3 i plusfallet och minusfallet', mt(r'x=3+5=8'), mt(r'x=3-5=-2')),
         li('Kontroll: avståndet mellan lösningarna är 10', p(r'\(8-(-2)=10\), och mittpunkten är 3.'))],
        r'\(x=-2\) eller \(x=8\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
