r"""Kvalitetslyft fas 5, Ma2c: enkla_andragradsekvationer, andra delen 2.1129–2.1138 och 2.1486–2.1499 (24 uppgifter, 2026-12-22).

2.1129–2.1138 hade ⇒-kedjor, \quad och gathered (2.1130), och sidan, radien, tiden och förändringsfaktorn förkastade
den negativa roten inom parentes i en formelrad. Nu har det ett eget steg med en mening. 2.1486–2.1499 (påfyllnaden 2026-12-08) hade ett ensamt ”Kontroll” som
rubrik (2.1486, 2.1497), aligned (2.1498) och ⇒ (2.1497); svarsraderna sa ”och” om två lösningar och säger nu
”eller”. Uppgifter med samma metod har kontroller och förklaringar som skiljer sig åt. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-enkla-andragradsekvationer-b-2026-12-22.py [--skriv]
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


def u_2_1129(g):
    return en(
        [li(kvr('2x-1'), mt(r'2x-1=\pm\sqrt{49}=\pm7')),
         li('Plusfallet', *rader(r'2x-1=7', r'2x=8', r'x=4')),
         li('Minusfallet', *rader(r'2x-1=-7', r'2x=-6', r'x=-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'(2\cdot(-3)-1)^2=(-7)^2=49'))],
        r'\(x=4\) eller \(x=-3\)')


def u_2_1130(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\)', mt(r'(x+2)^2=50')),
         li(kvr('x+2'), mt(r'x+2=\pm\sqrt{50}')),
         li(r'Sidan \(x+2\) är positiv, så bara den positiva roten gäller', mt(r'x+2=\sqrt{50}')),
         li(r'Förenkla roten: \(50=25\cdot2\)', mt(r'\sqrt{50}=\sqrt{25}\cdot\sqrt2=5\sqrt2'), mt(r'x=5\sqrt2-2'))],
        r'\(x=5\sqrt2-2\)')


def u_2_1131(g):
    return en(
        [li(r'Cirkelns area: \(A=\pi r^2\), med den nya radien \(r+2\)', mt(r'\pi(r+2)^2=100\pi')),
         li(r'Dela båda leden med \(\pi\)', mt(r'(r+2)^2=100')),
         li(kvr('r+2'), mt(r'r+2=\pm10'),
            p(r'En radie är positiv, så \(r+2=-10\) är inte möjligt.')),
         li(r'Lös \(r+2=10\)', mt(r'r=8'), p(r'Kontroll: \(\pi\cdot10^2=100\pi\).'))],
        '8 cm')


def u_2_1132(g):
    return en(
        [li('Sätt sträckan till 20 m', mt(r'4{,}91t^2=20')),
         li('Dela båda leden med 4,91', mt(r't^2=\frac{20}{4{,}91}\approx4{,}073')),
         li(r'Kvadratrotsmetoden: bara den positiva roten är en tid', mt(r't=\sqrt{4{,}073}\approx2{,}02'),
            p(r'Den negativa roten, \(t\approx-2{,}02\), är ingen tid efter att föremålet släppts.'))],
        'Det tar ungefär 2,02 s.')


def u_2_1133(g):
    return en(
        [li(r'Samla \(x^2\)-termerna i ett led: subtrahera \(x^2\)', mt(r'0=x^2-8'), mt(r'x^2=8')),
         li(KVR, mt(r'x=\pm\sqrt8')),
         li(r'Förenkla roten: \(8=4\cdot2\)', mt(r'\sqrt8=\sqrt4\cdot\sqrt2=2\sqrt2')),
         li(r'Kontroll med \(x^2=8\)', mt(r'8=2\cdot8-8'))],
        r'\(x=\pm2\sqrt2\)')


def u_2_1134(g):
    return en(
        [li(kvr('x-a'), mt(r'x-a=\pm4'), mt(r'x=a\pm4'),
            p(r'Lösningarna ligger 4 steg på var sin sida om \(a\).')),
         li(r'Den mindre lösningen \(a-4\) är 1', p('Den andra lösningen ska vara större, så 1 är den mindre av dem.'),
            *rader(r'a-4=1', r'a=5')),
         li(r'Kontroll: lösningarna med \(a=5\)', mt(r'x=5\pm4'), p(r'\(x=1\) eller \(x=9\), och 9 är större än 1.'))],
        r'\(a=5\)')


def u_2_1135(g):
    return en(
        [li('Dela båda leden med 10 000', mt(r'(1+r)^2=\frac{12\,100}{10\,000}=1{,}21')),
         li(kvr('1+r'), mt(r'1+r=\pm1{,}1'),
            p(r'Förändringsfaktorn \(1+r\) är positiv, så bara \(1+r=1{,}1\) gäller.')),
         li('Översätt förändringsfaktorn till procent', mt(r'r=0{,}10=10\,\%')),
         li('Kontroll: två år med 10 %', mt(r'10\,000\cdot1{,}1^2=12\,100'))],
        '10 %')


def u_2_1136(g):
    return en(
        [li(r'En kvadrat är noll bara när det som kvadreras är noll', mt(r'x+5=0'), mt(r'x=-5')),
         li(r'Plus- och minusfallet sammanfaller: \(\pm\sqrt0=0\)',
            p('Ekvationen har bara en lösning, en dubbelrot.'))],
        r'\(x=-5\)')


def u_2_1137(g):
    return en(
        [li(r'Pythagoras sats: \(a^2+b^2=c^2\) med två lika långa kateter', mt(r'x^2+x^2=10^2'), mt(r'2x^2=100')),
         li('Dela båda leden med 2', mt(r'x^2=50')),
         li('Kvadratrotsmetoden: bara den positiva roten är en längd', mt(r'x=\sqrt{50}\approx7{,}1'))],
        'Varje katet är ungefär 7,1 cm.')


def u_2_1138(g):
    return en(
        [li(kvr('x^2-3'), mt(r'x^2-3=\pm1')),
         li(r'Lös ut \(x^2\) i båda fallen', mt(r'x^2=3+1=4'), mt(r'x^2=3-1=2')),
         li('Kvadratrotsmetoden en gång till: varje fall ger två lösningar', mt(r'x=\pm2'), mt(r'x=\pm\sqrt2')),
         li(r'Kontroll med \(x=\sqrt2\)', mt(r'\left((\sqrt2)^2-3\right)^2=(-1)^2=1'))],
        r'\(x=\pm2\) eller \(x=\pm\sqrt2\)')


def u_2_1486(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{64}=\pm8')),
         li(r'Kontroll: \(8\) och \(-8\) har båda kvadraten 64', mt(r'8^2=64'), mt(r'(-8)^2=64'))],
        r'\(x=-8\) eller \(x=8\).')


def u_2_1487(g):
    return en(
        [li(r'Få \(x^2\) ensamt: addera 25 till båda leden', mt(r'x^2=25')),
         li(KVR, mt(r'x=\pm\sqrt{25}=\pm5')),
         li(r'Kontroll med \(x=-5\)', mt(r'(-5)^2-25=0'))],
        r'\(x=-5\) eller \(x=5\).')


def u_2_1488(g):
    return en(
        [li(r'Få \(x^2\) ensamt: dela båda leden med 3', mt(r'x^2=4')),
         li(KVR, mt(r'x=\pm\sqrt4=\pm2')),
         li(r'Kontroll med \(x=-2\)', mt(r'3\cdot(-2)^2=3\cdot4=12'))],
        r'\(x=-2\) eller \(x=2\).')


def u_2_1489(g):
    return en(
        [li(r'En kvadrat \(x^2\) är aldrig negativ', p(r'Därför kan \(x^2\) aldrig bli \(-9\).')),
         li(r'De andra ekvationerna har lösningar',
            p(r'\(x^2=9\) och \(x^2-9=0\) har lösningarna \(x=\pm3\).'),
            p(r'\((x-9)^2=0\) har lösningen \(x=9\).'))],
        r'\(x^2=-9\)')


def u_2_1490(g):
    return en(
        [li(r'Få \(x^2\) ensamt: subtrahera 7 från båda leden', mt(r'x^2=43-7=36')),
         li(KVR, mt(r'x=\pm\sqrt{36}=\pm6')),
         li(r'Kontroll med \(x=6\)', mt(r'6^2+7=36+7=43'))],
        r'\(x=-6\) eller \(x=6\).')


def u_2_1491(g):
    return en(
        [li(r'Lösningarna är \(x\)-värdena där parabeln och linjen \(y=9\) skär varandra',
            p(r'Skärningspunkterna är \((-3,\ 9)\) och \((3,\ 9)\).')),
         li(r'Kontroll med kvadratrotsmetoden: \(x=\pm\sqrt{9}=\pm3\)', mt(r'3^2=(-3)^2=9'))],
        r'\(x=-3\) eller \(x=3\).')


def u_2_1492(g):
    return en(
        [li(kvr('x-1'), mt(r'x-1=\pm\sqrt{36}=\pm6')),
         li('Plusfallet och minusfallet', mt(r'x=1+6=7'), mt(r'x=1-6=-5')),
         li(r'Kontroll med \(x=-5\)', mt(r'(-5-1)^2=(-6)^2=36'))],
        r'\(x=-5\) eller \(x=7\).')


def u_2_1493(g):
    return en(
        [li(kvr('x+2'), mt(r'x+2=\pm\sqrt1=\pm1')),
         li('Plusfallet och minusfallet', mt(r'x=-2+1=-1'), mt(r'x=-2-1=-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'(-3+2)^2=(-1)^2=1'))],
        r'\(x=-3\) eller \(x=-1\).')


def u_2_1494(g):
    return en(
        [li(r'Bara talet 0 har kvadraten 0', mt(r'x-4=0'), mt(r'x=4')),
         li(r'En enda lösning: grafen till \(y=(x-4)^2\) nuddar \(x\)-axeln',
            p(r'Ekvationen har en dubbelrot. Grafen nuddar \(x\)-axeln där \(x=4\).'))],
        r'\(x=4\)')


def u_2_1495(g):
    return en(
        [li(r'Kvadratens area: \(A=x\cdot x=x^2\)', mt(r'x^2=49')),
         li(KVR, mt(r'x=\pm\sqrt{49}=\pm7')),
         li('En sida kan inte vara negativ', p(r'Bara \(x=7\) är en längd. Kontroll: \(7\cdot7=49\).'))],
        'Sidan är 7 cm.')


def u_2_1496(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{0{,}25}')),
         li(r'Skriv 0,25 som bråket \(\frac14\)', mt(r'\sqrt{\frac14}=\frac{\sqrt1}{\sqrt4}=\frac12=0{,}5')),
         li(r'Kontroll: \(0{,}5\cdot0{,}5=0{,}25\)', p(r'Också \((-0{,}5)\cdot(-0{,}5)=0{,}25\).'))],
        r'\(x=-0{,}5\) eller \(x=0{,}5\).')


def u_2_1497(g):
    return en(
        [li(r'Om \(u^2=b\) är \(u=\sqrt b\) eller \(u=-\sqrt b\)',
            p(r'Både \(4^2\) och \((-4)^2\) är 16, så \(x-3=4\) eller \(x-3=-4\).')),
         li(r'Kim har missat minusfallet \(x-3=-4\)', *rader(r'x-3=-4', r'x=-1')),
         li(r'Kontroll med \(x=-1\)', mt(r'(-1-3)^2=(-4)^2=16'),
            p(r'Ekvationen har lösningarna \(x=-1\) och \(x=7\).'))],
        r'Den negativa roten: \(x-3=-4\).')


def u_2_1498(g):
    return en(
        [li(r'Få \(x^2\) ensamt: addera 242 och dela med 2', mt(r'2x^2=242'), mt(r'x^2=121')),
         li(KVR, mt(r'x=\pm\sqrt{121}=\pm11')),
         li(r'Kontroll med \(x=11\)', mt(r'2\cdot121-242=0'))],
        r'\(x=-11\) eller \(x=11\).')


def u_2_1499(g):
    return en(
        [li(r'Få \(x^2\) ensamt: multiplicera båda leden med 2', mt(r'x^2=100')),
         li(KVR, mt(r'x=\pm\sqrt{100}=\pm10')),
         li(r'Kontroll med \(x=-10\)', mt(r'\frac{(-10)^2}{2}=\frac{100}{2}=50'))],
        r'\(x=-10\) eller \(x=10\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
