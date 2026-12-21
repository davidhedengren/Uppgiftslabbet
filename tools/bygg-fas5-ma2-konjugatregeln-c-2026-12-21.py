r"""Kvalitetslyft fas 5, Ma2c: konjugatregeln, tredje delen 1.1273–1.1304 (32 uppgifter, 2026-12-21).

Facit hade redan regeln i rubriken men också allmänna rubriker (”Förenkla parenteserna”, ”Räkna parenteserna först”,
”Konjugatregeln igen”, ”Och en gång till”, ”Lös ut \(x\)”, ”Talen”), aligned-block, ⇒, \qquad-par och långa rader
med flera likhetstecken. I 1.1274, 1.1283 och 1.1301 heter variabeln \(a\), som krockade med regelns \(a\); där används
\(A\) och \(B\). Nu säger varje rubrik vad som händer i steget, varje rad har en uträkning, och ekvationerna och
faktoriseringarna slutar med en kontroll. Ledtrådarna i 1.1295, 1.1296 och 1.1303 skriver variablerna som
matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-konjugatregeln-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'konjugatregeln'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'
BAKL = r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)'
KONJ_AB = r'Konjugatregeln: \((A+B)(A-B)=A^2-B^2\)'
BAKL_AB = r'Konjugatregeln baklänges: \(A^2-B^2=(A+B)(A-B)\)'
NOLL = r'Nollproduktmetoden: en produkt är 0 när någon faktor är 0'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_1273(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=8\)', mt(r'(x+8)(x-8)=x^2-8^2')),
         li(r'\(8^2=64\)', mt(r'=x^2-64'))],
        r'\(x^2-64\)')


def u_1_1274(g):
    return en(
        [li(KONJ_AB + r' med \(A=3a\) och \(B=1\)',
            mt(r'(3a-1)(3a+1)=(3a)^2-1^2')),
         li(r'Kvadrera hela termen \(3a\): \((3a)^2=9a^2\)', mt(r'=9a^2-1'))],
        r'\(9a^2-1\)')


def u_1_1275(g):
    return en(
        [li(KONJ + r' med \(a=6\) och \(b=t\)', p(r'Här står talet först, så det är 6 som kvadreras först.'),
            mt(r'(6-t)(6+t)=6^2-t^2')),
         li(r'\(6^2=36\)', mt(r'=36-t^2'))],
        r'\(36-t^2\)')


def u_1_1276(g):
    return en(
        [li(r'Skriv 36 som kvadraten \(6^2\)', mt(r'x^2-36=x^2-6^2')),
         li(BAKL + r' med \(a=x\) och \(b=6\)', mt(r'=(x+6)(x-6)')),
         li('Kontroll: multiplicera ihop faktorerna', mt(r'(x+6)(x-6)'), mt(r'=x^2-6x+6x-36=x^2-36'))],
        r'\((x+6)(x-6)\)')


def u_1_1277(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(9y^2=(3y)^2\) och \(16=4^2\)', mt(r'9y^2-16=(3y)^2-4^2')),
         li(BAKL + r' med \(a=3y\) och \(b=4\)', mt(r'=(3y+4)(3y-4)'))],
        r'\((3y+4)(3y-4)\)')


def u_1_1278(g):
    return en(
        [li('41 och 39 ligger 1 från 40 åt var sitt håll', mt(r'41\cdot39=(40+1)(40-1)')),
         li(KONJ + r' med \(a=40\) och \(b=1\)', mt(r'=40^2-1^2')),
         li(r'\(40^2=1\,600\)', mt(r'=1\,600-1=1\,599'))],
        r'\(41\cdot39=1\,599\)')


def u_1_1279(g):
    return en(
        [li('20 ligger mitt emellan 21 och 19', mt(r'21\cdot19=(20+1)(20-1)')),
         li(KONJ + r' med \(a=20\) och \(b=1\)', mt(r'=20^2-1^2')),
         li(r'\(20^2=400\)', mt(r'=400-1=399'))],
        r'\(21\cdot19=399\)')


def u_1_1280(g):
    return en(
        [li(NOLL, p(r'Vänsterledet är redan en produkt, så du behöver inte multiplicera ihop parenteserna.'),
            mt(r'x+10=0'), mt(r'x-10=0')),
         li(r'Lös de två enkla ekvationerna', mt(r'x=-10'), mt(r'x=10')),
         li(r'Kontroll med konjugatregeln: \((x+10)(x-10)=x^2-100\)', mt(r'(\pm10)^2-100=0'))],
        r'\(x=-10\) eller \(x=10\)')


def u_1_1281(g):
    return en(
        [li(KONJ + r' med \(a=2x\) och \(b=3\)', mt(r'(2x+3)(2x-3)=(2x)^2-3^2')),
         li(r'Kvadrera hela \(2x\) och 3', mt(r'=4x^2-9')),
         li(r'\(x\)-termerna \(-6x\) och \(6x\) tar ut varandra', mt(r'(2x+3)(2x-3)'), mt(r'=4x^2-6x+6x-9'),
            p(r'Därför har svaret ingen \(x\)-term och ett minustecken före 9.'))],
        r'\(4x^2-9\)')


def u_1_1282(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=12\)', mt(r'(x+12)(x-12)=x^2-12^2')),
         li(r'Rutan är \(12^2\)', mt(r'12^2=144'))],
        r'Talet är 144.')


def u_1_1283(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(a+3)(a-3)')),
         li(r'Konjugatregeln med de två termerna \(a\) och 3: \((a+3)(a-3)=a^2-3^2\)', mt(r'A=a^2-9')),
         li(r'Kontroll med \(a=5\): sidorna 8 cm och 2 cm', mt(r'8\cdot2=16'), mt(r'5^2-9=16'))],
        r'Arean är \((a^2-9)\) cm².')


def u_1_1284(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(4x^2=(2x)^2\) och \(1=1^2\)', mt(r'4x^2-1=(2x)^2-1^2')),
         li(BAKL + r' med \(a=2x\) och \(b=1\)', mt(r'=(2x+1)(2x-1)')),
         li('Kontroll: multiplicera ihop faktorerna', mt(r'(2x+1)(2x-1)'), mt(r'=4x^2-2x+2x-1=4x^2-1'))],
        r'\((2x+1)(2x-1)\)')


def u_1_1285(g):
    return en(
        [li(KONJ + r' med \(a=x^3\) och \(b=2\)', mt(r'(x^3+2)(x^3-2)=(x^3)^2-2^2')),
         li(r'Potenslagen \((x^3)^2=x^{3\cdot2}=x^6\)', mt(r'=x^6-4'))],
        r'\(x^6-4\)')


def u_1_1286(g):
    return en(
        [li(KONJ + r' med \(a=2x\) och \(b=5\)', mt(r'(2x+5)(2x-5)=4x^2-25')),
         li(r'\(4x^2\) och \(-4x^2\) tar ut varandra', mt(r'4x^2-25-4x^2=-25'))],
        r'\(-25\)')


def u_1_1287(g):
    return en(
        [li('Bryt ut den gemensamma faktorn 2', mt(r'50-2x^2=2(25-x^2)')),
         li(BAKL + r' med \(a=5\) och \(b=x\) på \(25-x^2\)', mt(r'25-x^2=5^2-x^2'), mt(r'=(5+x)(5-x)')),
         li('Sätt ihop faktorerna', mt(r'50-2x^2=2(5+x)(5-x)')),
         li(r'Kontroll med \(x=1\)', mt(r'50-2=48'), mt(r'2\cdot6\cdot4=48'))],
        r'\(2(5+x)(5-x)\)')


def u_1_1288(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(4x^2=(2x)^2\) och \(81=9^2\)', mt(r'4x^2-81=(2x)^2-9^2')),
         li(BAKL + r' med \(a=2x\) och \(b=9\)', mt(r'(2x+9)(2x-9)=0')),
         li(NOLL, *rader(r'2x+9=0', r'x=-4{,}5'), mt(r'2x-9=0'), mt(r'x=4{,}5')),
         li(r'Kontroll: \(2\cdot4{,}5=9\)', mt(r'4\cdot4{,}5^2=4\cdot20{,}25=81'))],
        r'\(x=-4{,}5\) eller \(x=4{,}5\)')


def u_1_1289(g):
    return en(
        [li('9,8 och 10,2 ligger 0,2 från 10 åt var sitt håll', mt(r'9{,}8\cdot10{,}2=(10-0{,}2)(10+0{,}2)')),
         li(KONJ + r' med \(a=10\) och \(b=0{,}2\)', mt(r'=10^2-0{,}2^2')),
         li(r'\(0{,}2^2=0{,}04\)', mt(r'=100-0{,}04=99{,}96'))],
        r'\(9{,}8\cdot10{,}2=99{,}96\)')


def u_1_1290(g):
    return en(
        [li(BAKL + r' med \(a=75\) och \(b=25\)', mt(r'75^2-25^2=(75+25)(75-25)')),
         li('Summan är 100 och skillnaden 50', mt(r'=100\cdot50=5\,000'))],
        r'\(75^2-25^2=5\,000\)')


def u_1_1291(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'(x-2)(x+2)=x^2-4')),
         li(r'Lös \(x^2-4=60\)', *rader(r'x^2=64', r'x=8\text{ eller }x=-8')),
         li(r'Kontroll med \(x=8\)', mt(r'(8-2)(8+2)=6\cdot10=60'))],
        r'\(x=-8\) eller \(x=8\)')


def u_1_1292(g):
    return en(
        [li(r'Produkten är precis konjugatregeln: \((a+b)(a-b)=a^2-b^2\)', mt(r'(a+b)(a-b)+b^2=a^2-b^2+b^2')),
         li(r'\(-b^2\) och \(b^2\) tar ut varandra', mt(r'=a^2'))],
        r'\(a^2\)')


def u_1_1293(g):
    return en(
        [li(BAKL + r' kräver två kvadrater med minus emellan',
            p(r'\(x^2+49\) har plus, \(x^3\) är ingen kvadrat och \(49x\) är ingen kvadrat.')),
         li(r'\(x^2-49=x^2-7^2\) är en skillnad mellan två kvadrater', mt(r'x^2-49=(x+7)(x-7)'))],
        r'\(x^2-49=(x+7)(x-7)\)')


def u_1_1294(g):
    return en(
        [li(BAKL + r' med \(a=1\,001\) och \(b=999\)', mt(r'1\,001^2-999^2'), mt(r'=(1\,001+999)(1\,001-999)')),
         li(r'Summan är \(2\,000\) och skillnaden 2', mt(r'=2\,000\cdot2=4\,000'))],
        r'\(1\,001^2-999^2=4\,000\)')


def u_1_1295(g):
    return en(
        [li(BAKL_AB + r' med \(A=2x+3\) och \(B=2x-3\)', p(r'Räkna ut summan och skillnaden av \(A\) och \(B\):'),
            mt(r'(2x+3)+(2x-3)=4x'), mt(r'(2x+3)-(2x-3)=6')),
         li(r'Produkten av summan och skillnaden', mt(r'4x\cdot6=24x')),
         li(r'Kontroll med \(x=1\)', mt(r'5^2-(-1)^2=25-1=24'))],
        r'\(24x\)',
        r'Se hela parenteserna som \(A\) och \(B\) i \(A^2-B^2\). Vad blir \(A+B\) och \(A-B\)?')


def u_1_1296(g):
    return en(
        [li(BAKL_AB + r' med \(A=3x-1\) och \(B=x+5\)', p(r'Räkna ut summan och skillnaden av \(A\) och \(B\):'),
            mt(r'(3x-1)+(x+5)=4x+4'), mt(r'(3x-1)-(x+5)=2x-6')),
         li('Ekvationen blir en produkt som är 0', mt(r'(4x+4)(2x-6)=0')),
         li(NOLL, *rader(r'4x+4=0', r'x=-1'), mt(r'2x-6=0'), mt(r'x=3')),
         li(r'Kontroll med \(x=3\) och \(x=-1\)', mt(r'8^2-8^2=0'), mt(r'(-4)^2-4^2=0'))],
        r'\(x=-1\) eller \(x=3\)',
        r'Vänsterledet är en skillnad mellan två kvadrater. Faktorisera med parenteserna som \(A\) och \(B\).')


def u_1_1297(g):
    return en(
        [li(KONJ + r' med \(a=\sqrt{11}\) och \(b=\sqrt6\)', mt(r'(\sqrt{11}+\sqrt6)(\sqrt{11}-\sqrt6)'),
            mt(r'=(\sqrt{11})^2-(\sqrt6)^2')),
         li(r'En kvadratrot i kvadrat ger talet under roten', mt(r'=11-6=5'))],
        r'Värdet är 5.')


def u_1_1298(g):
    return en(
        [li(r'Kalla talen \(n\) och \(n+1\); skillnaden mellan kvadraterna är 45', mt(r'(n+1)^2-n^2=45')),
         li(BAKL_AB + r' med \(A=n+1\) och \(B=n\)', mt(r'(n+1)+n=2n+1'), mt(r'(n+1)-n=1'),
            mt(r'(2n+1)\cdot1=45')),
         li(r'Lös \(2n+1=45\)', *rader(r'2n=44', r'n=22')),
         li('Kontroll med 22 och 23', mt(r'23^2-22^2=529-484=45'))],
        r'Talen är 22 och 23.')


def u_1_1299(g):
    return en(
        [li('Plattans area är den stora kvadraten minus hålet', mt(r'A=3{,}5^2-1{,}5^2')),
         li(BAKL + r' med \(a=3{,}5\) och \(b=1{,}5\)', mt(r'A=(3{,}5+1{,}5)(3{,}5-1{,}5)')),
         li('Summan är 5 och skillnaden 2', mt(r'A=5\cdot2=10'))],
        r'Plattans area är 10 m².')


def u_1_1300(g):
    return en(
        [li(BAKL + r' med \(a=x^2\) och \(b=9\)', mt(r'x^4-81=(x^2)^2-9^2'), mt(r'=(x^2+9)(x^2-9)')),
         li(r'\(x^2-9=x^2-3^2\) kan faktoriseras en gång till', mt(r'x^2-9=(x+3)(x-3)')),
         li(r'\(x^2+9\) är en summa av två kvadrater och kan inte faktoriseras',
            mt(r'x^4-81=(x^2+9)(x+3)(x-3)')),
         li(r'Kontroll med \(x=1\)', mt(r'1-81=-80'), mt(r'10\cdot4\cdot(-2)=-80'))],
        r'\(\left(x^2+9\right)(x+3)(x-3)\)')


def u_1_1301(g):
    return en(
        [li(KONJ_AB + r' på \((a-2)(a+2)\)', mt(r'(a-2)(a+2)=a^2-4')),
         li(r'Samma regel med \(A=a^2\) och \(B=4\)', mt(r'(a^2-4)(a^2+4)=a^4-16')),
         li(r'Samma regel med \(A=a^4\) och \(B=16\)', mt(r'(a^4-16)(a^4+16)=a^8-256')),
         li(r'\((a^4)^2=a^8\) och \(16^2=256\)', p(r'Varje steg fördubblar exponenten.'))],
        r'\(a^8-256\)')


def u_1_1302(g):
    return en(
        [li(r'Tyget blir 1 dm längre åt båda hållen: sidorna \(x+8\) och \(x-6\)',
            mt(r'(x+8)(x-6)-(x+7)(x-7)'), mt(r'=29')),
         li(r'Multiplicera ut den nya arean', mt(r'(x+8)(x-6)'), mt(r'=x^2-6x+8x-48'), mt(r'=x^2+2x-48')),
         li(KONJ + r' på den gamla arean', mt(r'(x+7)(x-7)=x^2-49')),
         li(r'\(x^2\) tar ut varandra', mt(r'x^2+2x-48-(x^2-49)'), mt(r'=x^2+2x-48-x^2+49'), mt(r'=2x+1'), p(r'Ekvationen blir \(2x+1=29\).')),
         li(r'Lös \(2x+1=29\)', *rader(r'2x=28', r'x=14')),
         li(r'Kontroll med \(x=14\): \(22\cdot8-21\cdot7\)', mt(r'176-147=29'))],
        r'\(x=14\)')


def u_1_1303(g):
    return en(
        [li(r'Kalla talet mitt emellan \(n\); de udda talen är \(n-1\) och \(n+1\)', mt(r'(n-1)(n+1)=2\,499')),
         li(KONJ + r' med \(a=n\) och \(b=1\)', mt(r'n^2-1=2\,499'), mt(r'n^2=2\,500')),
         li(r'Talen är positiva, så \(n=50\)', mt(r'n-1=49'), mt(r'n+1=51')),
         li(r'Kontroll: \(49\cdot51=50^2-1\)', mt(r'2\,500-1=2\,499'))],
        r'Talen är 49 och 51.',
        r'Kalla talet som ligger mitt emellan de två udda talen \(n\). Hur kan produkten skrivas då?')


def u_1_1304(g):
    return en(
        [li(BAKL + r' med \(a=2\,025\) och \(b=1\)', mt(r'2\,025^2-1^2'), mt(r'=(2\,025+1)(2\,025-1)'),
            mt(r'=2\,026\cdot2\,024')),
         li(r'Förkorta med \(2\,024\)', mt(r'\frac{2\,026\cdot2\,024}{2\,024}=2\,026'))],
        r'Värdet är 2 026.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
