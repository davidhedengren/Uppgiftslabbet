r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner_tillampningar, andra delen 2.267–2.453 (13 uppgifter, 2026-12-22).

Facit var stycken utan rubriker eller steg med aligned-block och \qquad, med ⇒, \quad, ”alltså”, ”ungefär”, ”x²”
som vanlig text och \(x=-\frac{b}{2a}\) (2.339). Nu har varje facit steg som börjar i sammanhanget och visar
symmetrilinjen med nollställena eller kvadratkomplettering och ekvationerna med pq-formeln, p och q utskrivna. Kraven
i ma2-pq-runda2 står kvar: 2.267, 2.338 och 2.452 har rubriken ”Pq-formeln” och p och q, och texten i 2.338 är
orörd. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-agf-tillampningar-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner_tillampningar'
PQ = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
PQT = r'Pq-formeln: \(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_267(g):
    return en(
        [li(r'Gränserna uppfyller \(h(x)=5\)', mt(r'-x^2+6x=5'), mt(r'x^2-6x+5=0')),
         li(PQ, p(r'Här är \(p=-6\) och \(q=5\).'), mt(r'x=3\pm\sqrt{9-5}'), mt(r'x=3\pm2'),
            mt(r'x=1\ \text{eller}\ x=5')),
         li(r'Parabeln är nedåtvänd: höjden är minst 5 mellan \(x=1\) och \(x=5\)',
            p('Ändpunkterna ingår, eftersom höjden där är exakt 5.'))],
        r'\(1\le x\le5\)',
        ledtrad=r'Sätt \(h(x)=5\) för att hitta gränserna. Fundera sedan på var parabeln ligger över nivån 5.')


def u_2_275(g):
    return en(
        [li(r'Maximipunkten \((6,\ 3)\) ger \(h(x)=a(x-6)^2+3\)', p(r'Bara \(a\) är okänt.')),
         li(r'Bestäm \(a\) med startpunkten \(h(0)=1{,}8\)', mt(r'a(0-6)^2+3=1{,}8'), mt(r'36a=-1{,}2'),
            mt(r'a=-\frac{1}{30}')),
         li(r'Landningen: \(h(x)=0\)', mt(r'-\frac{1}{30}(x-6)^2+3=0'), mt(r'(x-6)^2=90'),
            mt(r'x=6\pm\sqrt{90}')),
         li('Välj lösningen efter kastpunkten', mt(r'x=6+\sqrt{90}'), mt(r'=6+3\sqrt{10}\approx15{,}5'),
            p('Den andra lösningen är negativ och ligger före kastpunkten.'))],
        r'Bollen landar vid \(x=6+3\sqrt{10}\approx15{,}5\) m.')


def u_2_334(g):
    return en(
        [li(r'Gränspunkterna uppfyller \(h(x)=6\)', mt(r'-0{,}16(x-7)^2+7{,}84=6'), mt(r'-0{,}16(x-7)^2=-1{,}84'),
            mt(r'(x-7)^2=11{,}5')),
         li('Två tal har kvadraten 11,5', mt(r'x-7=\pm\sqrt{11{,}5}'), mt(r'x\approx3{,}61\ \text{eller}\ x\approx10{,}39')),
         li(r'Parabeln är nedåtvänd: höjden är minst 6 m mellan gränspunkterna', mt(r'2\sqrt{11{,}5}\approx6{,}78'))],
        'Området är cirka 6,8 m brett.')


def u_2_335(g):
    return en(
        [li(r'Arean: \(A(x)=x(72-2x)\)', p(r'De två sidorna vinkelräta mot muren är \(x\) m var, och den tredje är '
                                           r'\(72-2x\) m.')),
         li(r'Gränserna uppfyller \(x(72-2x)=600\)', mt(r'-2x^2+72x=600'), p(r'Dela med \(-2\).'),
            mt(r'x^2-36x+300=0')),
         li(PQ, p(r'Här är \(p=-36\) och \(q=300\).'), mt(r'x=18\pm\sqrt{324-300}'), mt(r'x=18\pm\sqrt{24}=18\pm2\sqrt6'),
            mt(r'x\approx13{,}1\ \text{eller}\ x\approx22{,}9')),
         li(r'\(A(x)\) är nedåtvänd: arean är minst 600 m² mellan gränserna',
            p(r'Gränserna ingår, eftersom arean där är exakt 600 m².'))],
        r'\(18-2\sqrt6\le x\le18+2\sqrt6\), cirka 13,1–22,9 m.')


def u_2_336(g):
    a = [li(r'Omkretsen: \(2x+2y=120\)', mt(r'x+y=60'), mt(r'y=60-x')),
         li(r'Arean är sida gånger sida: \(A=xy\)', mt(r'A(x)=x(60-x)'), mt(r'=-x^2+60x'),
            p(r'Båda sidorna är positiva, så \(0\lt x\lt60\).'))]
    b = [li(r'Nollställena 0 och 60 ger symmetrilinjen \(x=30\)', mt(r'x=\frac{0+60}{2}=30'),
            p(r'Koefficienten för \(x^2\) är negativ, så arean är störst där.')),
         li(r'Största arean \(A(30)\)', mt(r'A(30)=-30^2+60\cdot30'), mt(r'=-900+1800=900'))]
    return delf(g, (a, r'\(A(x)=-x^2+60x\) m², för \(0\lt x\lt60\).'), (b, r'Största arean är \(900\) m².'))


def u_2_337(g):
    return en(
        [li(r'Kvadratkomplettera: \(x^2-6x=(x-3)^2-9\)', mt(r'h(x)=-(x^2-6x)+7'), mt(r'=-\left((x-3)^2-9\right)+7'),
            mt(r'=-(x-3)^2+16')),
         li(r'\(-(x-3)^2\le0\), så \(h(x)\) är som störst när \(x=3\)', mt(r'h(3)=0+16=16'))],
        'Bollens största höjd är 16 m.')


def u_2_338(g):
    return en(
        [li(r'Markkontakt betyder \(h(t)=0\)', mt(r'-5t^2+20t+25=0'), p(r'Dela med \(-5\).'), mt(r't^2-4t-5=0')),
         li(PQT, p(r'Här är \(p=-4\) och \(q=-5\).'), mt(r't=2\pm\sqrt{4+5}'), mt(r't=2\pm3'),
            mt(r't=5\ \text{eller}\ t=-1')),
         li(r'Välj tiden efter kastet: \(t=5\)', p(r'\(t=-1\) ligger före kastet och används inte.'),
            mt(r'h(5)=-5\cdot25+20\cdot5+25=0'))],
        'Bollen träffar marken efter 5 s.')


def u_2_339(g):
    return en(
        [li(r'Arean: \(A(x)=x(80-2x)\)', p(r'De två sidorna ut från väggen är \(x\) m var, och den tredje är '
                                           r'\(80-2x\) m.')),
         li(r'Nollställena 0 och 40 ger symmetrilinjen \(x=20\)', mt(r'80-2x=0'), mt(r'x=40'),
            mt(r'x=\frac{0+40}{2}=20'), p('Parabeln är nedåtvänd, så arean är störst där.')),
         li(r'Måtten och arean när \(x=20\)', mt(r'80-2\cdot20=40'), mt(r'A(20)=20\cdot40=800'))],
        'Största arean är 800 m², med måtten 20 m × 40 m.')


def u_2_340(g):
    return en(
        [li(r'Sidorna är \(x\) och \(13-x\)', p('Halva omkretsen är 13 cm.'), mt(r'A(x)=x(13-x)')),
         li(r'Nollställena 0 och 13 ger symmetrilinjen \(x=6{,}5\)', mt(r'x=\frac{0+13}{2}=6{,}5'),
            p('Parabeln är nedåtvänd, så arean är störst där.')),
         li(r'Största arean \(A(6{,}5)\)', mt(r'A(6{,}5)=6{,}5\cdot6{,}5=42{,}25'),
            p('Rektangeln är då en kvadrat.'))],
        'Största möjliga area är 42,25 cm².')


def u_2_341(g):
    return en(
        [li(r'Nollställena 0 och 20 ger symmetrilinjen \(x=10\)', mt(r'x=\frac{0+20}{2}=10'),
            p(r'\(A(x)=-x^2+20x\) är nedåtvänd, så arean är störst där.')),
         li(r'Största arean \(A(10)\)', mt(r'A(10)=10\cdot(20-10)=100'))],
        'Största möjliga area är 100 areaenheter.')


def u_2_343(g):
    return en(
        [li(r'Vinsten 600 kr: \(V(x)=600\)', mt(r'-2x^2+120x-1000=600'), mt(r'-2x^2+120x-1600=0'),
            p(r'Dela med \(-2\).'), mt(r'x^2-60x+800=0')),
         li(PQ, p(r'Här är \(p=-60\) och \(q=800\).'), mt(r'x=30\pm\sqrt{900-800}'), mt(r'x=30\pm10'),
            mt(r'x=20\ \text{eller}\ x=40'))],
        'Vid 20 och 40 enheter.')


def u_2_452(g):
    return en(
        [li(r'Rektangelns area: \(A(x)=x(12-x)\)', p(r'I första kvadranten är \(0\lt x\lt12\).')),
         li(r'Gränserna där arean är exakt 32', mt(r'x(12-x)=32'), mt(r'x^2-12x+32=0')),
         li(PQ, p(r'Här är \(p=-12\) och \(q=32\).'), mt(r'x=6\pm\sqrt{36-32}'), mt(r'x=6\pm2'),
            mt(r'x=4\ \text{eller}\ x=8')),
         li(r'\(A(x)\) är nedåtvänd: arean är minst 32 mellan \(x=4\) och \(x=8\)',
            p(r'Gränserna ingår och ligger i intervallet \(0\lt x\lt12\).'))],
        r'\(4\le x\le8\).')


def u_2_453(g):
    return en(
        [li(r'Vinsten är noll: \(V(x)=0\)', mt(r'-x^2+140x-3600=0'), p(r'Multiplicera med \(-1\).'),
            mt(r'x^2-140x+3600=0')),
         li(PQ, p(r'Här är \(p=-140\) och \(q=3600\).'), mt(r'x=70\pm\sqrt{4900-3600}'), mt(r'x=70\pm\sqrt{1300}'),
            mt(r'x\approx33{,}94\ \text{eller}\ x\approx106{,}06')),
         li(r'\(V(x)\) är nedåtvänd: vinsten är positiv mellan nollställena',
            p('De hela antal som ligger mellan 33,94 och 106,06 är 34 till 106.'))],
        'För hela antal luncher: 34–106 luncher.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
