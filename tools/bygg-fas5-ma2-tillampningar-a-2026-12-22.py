r"""Kvalitetslyft fas 5, Ma2c: andragradsekvationer_tillampningar, första delen 2.21–2.288 (14 uppgifter, 2026-12-22).

Åtta facit (2.21, 2.32, 2.61, 2.113, 2.284, 2.285, 2.286, 2.287) var löpande stycken utan rubriker. Där stod
”pq-formeln” i fet stil och ⇒ i kedjor. Sex facit hade pq-steg med aligned-block, rubriker som ”Beräkna båda
rötterna” och ”Välj den positiva bredden”, och 2.21 och 2.61 visade aldrig den förkastade roten. Nu har varje
modell ett eget steg med figurens mått i rubriken. Den förkastade roten prövas mot situationen, och svaret
kontrolleras mot villkoren i uppgiften. 2.286 löses med summa och produkt av sidorna i stället för en
bråkekvation. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tillampningar-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsekvationer_tillampningar'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def pq(p_, q_, halv, *rader):
    """Två steg som de äldre pq-testerna kräver: formeln med p och q, sedan insättningen."""
    return [li(PQR, p(rf'Här är \(p={p_}\) och \(q={q_}\).')),
            li(rf'Sätt in p och q: \(-\frac{{p}}{{2}}={halv}\)', *[mt(r) for r in rader])]


def u_2_21(g):
    return en(
        [li(r'Triangelns area: \(A=\frac{bh}{2}\)', mt(r'\frac{(x+4)(x-2)}{2}=36')),
         li('Multiplicera båda leden med 2 och multiplicera ut', mt(r'(x+4)(x-2)=72'), mt(r'x^2+2x-8=72'),
            mt(r'x^2+2x-80=0')),
         li(PQR, p(r'Här är \(p=2\) och \(q=-80\).'), mt(r'x=-1\pm\sqrt{1+80}'), mt(r'x=-1\pm9')),
         li(r'Två fall: \(x=8\) och \(x=-10\)',
            p(r'\(x=-10\) ger höjden \(-12\) cm, som är omöjlig. Med \(x=8\) blir basen \(8+4=12\) cm och höjden \(8-2=6\) cm.'),
            mt(r'\frac{12\cdot6}{2}=36'))],
        'Basen är 12 cm och höjden 6 cm.',
        ledtrad=r'Triangelns area är \(\frac{bh}{2}\) med basen \(x+4\) och höjden \(x-2\). Förkasta en lösning som ger en negativ längd.')


def u_2_32(g):
    return en(
        [li(r'Rötterna \(r\) och \(2r\) ger faktorerna \((x-r)(x-2r)\)', mt(r'(x-r)(x-2r)=x^2-3rx+2r^2')),
         li(r'Jämför med \(x^2-2ax+(a+3)\)', mt(r'3r=2a'), mt(r'2r^2=a+3')),
         li(r'Sätt in \(r=\frac{2a}{3}\) i den andra likheten', mt(r'2\left(\frac{2a}{3}\right)^2=a+3'),
            mt(r'\frac{8a^2}{9}=a+3'), mt(r'8a^2-9a-27=0')),
         li(r'Dela med 8 så att \(a^2\) får koefficienten 1', mt(r'a^2-\frac{9}{8}a-\frac{27}{8}=0'), p('Nu står ekvationen på normalform och kan lösas med pq-formeln.')),
         li(r'Pq-formeln med \(p=-\frac{9}{8}\) och \(q=-\frac{27}{8}\)',
            mt(r'a=\frac{9}{16}\pm\sqrt{\frac{81}{256}+\frac{864}{256}}'), mt(r'a=\frac{9}{16}\pm\frac{\sqrt{945}}{16}'),
            mt(r'\sqrt{945}=\sqrt{9\cdot105}=3\sqrt{105}')),
         li('Båda värdena ger två olika reella rötter',
            p(r'För båda värdena är \(r=\frac{2a}{3}\ne0\), så \(r\) och \(2r\) är olika reella tal.'))],
        r'\(a=\frac{9+3\sqrt{105}}{16}\) eller \(a=\frac{9-3\sqrt{105}}{16}\).')


def u_2_34(g):
    return en(
        [li(r'Kalla den kortare sidan \(x\) cm och den längre \(y\) cm', mt(r'xy=84')),
         li(r'Den nya arean: \((x+3)(y-3)=90\)', mt(r'xy-3x+3y-9=90'), mt(r'84-3x+3y-9=90'), mt(r'3y-3x=15'),
            mt(r'y=x+5')),
         li(r'Sätt in \(y=x+5\) i \(xy=84\)', mt(r'x(x+5)=84'), mt(r'x^2+5x-84=0')),
         *pq('5', '-84', r'-2{,}5', r'x=-2{,}5\pm\sqrt{6{,}25+84}', r'x=-2{,}5\pm\sqrt{90{,}25}', r'x=-2{,}5\pm9{,}5'),
         li(r'Den positiva roten \(x=7\) ger \(y=12\)', p(r'\(x=-12\) kan inte vara en sida.'), mt(r'7\cdot12=84'),
            mt(r'(7+3)\cdot(12-3)=10\cdot9=90'))],
        'Sidorna är 7 cm och 12 cm.',
        ledtrad=r'Låt sidorna vara \(x\) och \(y\). Multiplicera ut uttrycket för den nya arean och använd att den ursprungliga arean är 84 cm².')


def u_2_61(g):
    return en(
        [li(r'Bredden är \(x\) cm och längden \(x+4\) cm', mt(r'x(x+4)=96'), mt(r'x^2+4x-96=0')),
         li(PQR, p(r'Här är \(p=4\) och \(q=-96\).'), mt(r'x=-2\pm\sqrt{4+96}'), mt(r'x=-2\pm10')),
         li(r'Två fall: \(x=8\) och \(x=-12\)', p('En bredd kan inte vara negativ. Bredden är 8 cm och längden 12 cm.'),
            mt(r'8\cdot12=96'))],
        'Sidorna är 8 cm och 12 cm.')


def u_2_73(g):
    return en(
        [li(r'Halva omkretsen: \(x+y=17\)', p(r'Låt sidorna vara \(x\) och \(17-x\) cm.')),
         li(r'Rektangelns area: \(x(17-x)=60\)', mt(r'17x-x^2=60'), mt(r'x^2-17x+60=0')),
         *pq('-17', '60', r'8{,}5', r'x=8{,}5\pm\sqrt{72{,}25-60}', r'x=8{,}5\pm\sqrt{12{,}25}', r'x=8{,}5\pm3{,}5'),
         li('Båda rötterna ger samma rektangel', p(r'\(x=12\) ger den andra sidan 5 cm, och \(x=5\) ger 12 cm.'),
            mt(r'5\cdot12=60'), mt(r'2\cdot(5+12)=34'))],
        'Sidorna är 5 cm och 12 cm.')


def u_2_102(g):
    return en(
        [li(r'Ramen ökar båda måtten med \(2x\)', p(r'Yttermåtten blir \(12+2x\) och \(8+2x\) cm.')),
         li(r'Hela tavlans area: \((12+2x)(8+2x)=192\)', mt(r'96+24x+16x+4x^2=192'), mt(r'4x^2+40x-96=0')),
         li(r'Dela med 4 så att \(x^2\) får koefficienten 1', mt(r'x^2+10x-24=0')),
         *pq('10', '-24', '-5', r'x=-5\pm\sqrt{25+24}', r'x=-5\pm7'),
         li(r'Två fall: \(x=2\) och \(x=-12\)', p(r'En bredd kan inte vara negativ. Med \(x=2\) blir yttermåtten 16 cm och 12 cm.'),
            mt(r'16\cdot12=192'))],
        'Ramen är 2 cm bred.')


def u_2_113(g):
    return en(
        [li(r'Halva omkretsen: sidorna är \(x\) och \(17-x\)', p('Två sidor tillsammans är 17 cm.')),
         li(r'Pythagoras sats: \(x^2+(17-x)^2=13^2\)', mt(r'x^2+289-34x+x^2=169'), mt(r'2x^2-34x+120=0')),
         li(r'Dela med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2-17x+60=0')),
         li(r'Pq-formeln med \(p=-17\) och \(q=60\)', mt(r'x=8{,}5\pm\sqrt{72{,}25-60}'), mt(r'x=8{,}5\pm3{,}5'),
            p(r'Rötterna 12 och 5 ger samma rektangel.')),
         li(r'Kontroll med diagonalen: \(5^2+12^2=13^2\)', mt(r'25+144=169'), p(r'Omkretsen är \(2\cdot(5+12)=34\) cm.'))],
        'Sidorna är 5 cm och 12 cm.')


def u_2_138(g):
    return en(
        [li(r'Två heltal i följd: \(x\) och \(x+1\)', p(r'Låt det mindre talet vara \(x\).'), mt(r'x(x+1)=72'),
            mt(r'x^2+x-72=0')),
         *pq('1', '-72', r'-0{,}5', r'x=-0{,}5\pm\sqrt{0{,}25+72}', r'x=-0{,}5\pm\sqrt{72{,}25}', r'x=-0{,}5\pm8{,}5'),
         li(r'Två fall: \(x=8\) och \(x=-9\)',
            p(r'\(x=8\) ger talen 8 och 9. \(x=-9\) ger talen \(-9\) och \(-8\). Två negativa tal har också positiv produkt.'),
            mt(r'8\cdot9=72'), mt(r'(-9)\cdot(-8)=72'))],
        r'8 och 9 eller \(-9\) och \(-8\).')


def u_2_152(g):
    return en(
        [li(r'Rektangelns area: \(x(x+3)=40\)', p(r'Bredden är \(x\) cm och längden \(x+3\) cm.'), mt(r'x^2+3x-40=0')),
         *pq('3', '-40', r'-1{,}5', r'x=-1{,}5\pm\sqrt{2{,}25+40}', r'x=-1{,}5\pm\sqrt{42{,}25}', r'x=-1{,}5\pm6{,}5'),
         li(r'Den positiva roten \(x=5\) är bredden', p(r'\(x=-8\) kan inte vara en sida. Längden är \(5+3=8\) cm.'),
            mt(r'5\cdot8=40'))],
        'Sidorna är 5 cm och 8 cm.')


def u_2_284(g):
    return en(
        [li(r'Bredden vinkelrätt mot muren är \(x\) m',
            p(r'Två sidor är \(x\) m, så stängslet räcker till långsidan \(48-2x\) m.'), mt(r'A=x(48-2x)')),
         li(r'Kravet \(A\ge250\)', mt(r'48x-2x^2\ge250'), mt(r'-2x^2+48x-250\ge0')),
         li(r'Gränserna: dela \(-2x^2+48x-250=0\) med \(-2\)', mt(r'x^2-24x+125=0')),
         li(r'Pq-formeln med \(p=-24\) och \(q=125\)', mt(r'x=12\pm\sqrt{144-125}'), mt(r'x=12\pm\sqrt{19}'),
            p('Gränserna är cirka 7,64 m och 16,36 m.')),
         li('Arean är minst 250 m² mellan gränserna',
            p(r'Grafen till \(A=x(48-2x)\) är nedåtvänd, så arean är minst 250 m² för alla \(x\) mellan rötterna.'))],
        r'\(12-\sqrt{19}\le x\le12+\sqrt{19}\) meter.')


def u_2_285(g):
    return en(
        [li(r'Ramen ökar varje sida med \(2\cdot1=2\) dm', p(r'Yttermåttet blir \(x+2\) dm.')),
         li(r'Kvadratrotsmetoden: \((x+2)^2=100\)', mt(r'x+2=\pm10')),
         li(r'En längd är positiv: \(x+2=10\)', mt(r'x=8'), p(r'Kontroll: \(10\cdot10=100\).'))],
        'Skyltens sida är 8 dm.')


def u_2_286(g):
    return en(
        [li(r'Kalla sidorna \(x\) och \(y\)', mt(r'xy=180')),
         li(r'Den nya arean: \((x-3)(y-3)=99\)', mt(r'xy-3x-3y+9=99'), mt(r'180-3(x+y)+9=99'), mt(r'x+y=30')),
         li(r'Sätt \(y=30-x\) i \(xy=180\)', mt(r'x(30-x)=180'), mt(r'x^2-30x+180=0')),
         li(r'Pq-formeln med \(p=-30\) och \(q=180\)', mt(r'x=15\pm\sqrt{225-180}'), mt(r'x=15\pm\sqrt{45}'),
            mt(r'x=15\pm3\sqrt5')),
         li(r'Sidorna är \(15-3\sqrt5\) och \(15+3\sqrt5\)',
            p(r'Den ena roten är \(x\) och den andra \(y=30-x\). Det är cirka 8,29 cm och 21,71 cm.'))],
        r'Måtten är \(15-3\sqrt5\) cm och \(15+3\sqrt5\) cm, cirka 8,29 cm och 21,71 cm.')


def u_2_287(g):
    return en(
        [li(r'Bildytans mått: \(30-2x\) och \(40-2x\)', p(r'Ramen tar \(x\) cm på varje sida.')),
         li(r'Bildytan: \((30-2x)(40-2x)=704\)', mt(r'1200-140x+4x^2=704'), mt(r'4x^2-140x+496=0')),
         li(r'Dela med 4 så att \(x^2\) får koefficienten 1', mt(r'x^2-35x+124=0')),
         li(r'Pq-formeln med \(p=-35\) och \(q=124\)', mt(r'x=17{,}5\pm\sqrt{306{,}25-124}'),
            mt(r'x=17{,}5\pm\sqrt{182{,}25}'), mt(r'x=17{,}5\pm13{,}5')),
         li(r'Två fall: \(x=4\) och \(x=31\)',
            p(r'\(x=31\) ger negativa mått, till exempel \(30-62\lt0\). Med \(x=4\) blir bildytan 22 cm gånger 32 cm.'),
            mt(r'22\cdot32=704'))],
        'Ramen är 4 cm bred.',
        ledtrad=r'Bildytans mått blir \(30-2x\) och \(40-2x\) cm.')


def u_2_288(g):
    return en(
        [li(r'Två positiva heltal i följd: \(x\) och \(x+1\)', mt(r'x(x+1)=132'), mt(r'x^2+x-132=0')),
         *pq('1', '-132', r'-0{,}5', r'x=-0{,}5\pm\sqrt{0{,}25+132}', r'x=-0{,}5\pm\sqrt{132{,}25}', r'x=-0{,}5\pm11{,}5'),
         li(r'Talen ska vara positiva: \(x=11\)', p(r'\(x=-12\) ger negativa tal. Talen är 11 och 12.'), mt(r'11\cdot12=132'))],
        'Talen är 11 och 12.',
        ledtrad=r'Låt det mindre talet vara \(x\) och det nästa \(x+1\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
