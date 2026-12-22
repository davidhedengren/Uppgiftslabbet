r"""Kvalitetslyft fas 5, Ma2c: pythagoras, tredje delen 3.455–3.503 (11 uppgifter, 2026-12-22).

Förut:
- Uppgifterna på nivå 3–5 hade facit som löpande text utan rubriker.
- Det fanns långa ⇒-kedjor med \quad, listor utan punkter och ”alltså” i svaren.

Nu:
- Stegfacit där Pythagoras sats står i rubriken med uppgiftens storheter.
- Varje räkning står på en egen rad.
- Delkorten får egna delfacit. En senare del räknar själv om det den behöver.
- Myran (3.456) och spindeln (3.503) får en figur av den utvikta rektangeln med vägen som diagonal.
- 3.465 får en figur av ramen.
- Svarsraden i 3.465 stämmer nu med det rätta alternativet.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-pythagoras-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, tt, linje  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_rekt_diag, GRA  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'pythagoras'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=ledtrad if ledtrad.startswith('<p>') else p(ledtrad))


def fig_utvikt(b, h1, h2, tb, t1, t2, td, y1, y2, label):
    """Två utvikta ytor (b × h1 nederst och b × h2 överst) som en rektangel med vägen som diagonal."""
    f = fig_rekt_diag(b, h1 + h2, tb, '', td, 'd', label)
    s = min(230 / b, 140 / (h1 + h2))
    x0, y0 = 30, 20
    yv = y0 + h2 * s
    xr = x0 + b * s
    extra = (linje(x0, yv, xr, yv, GRA, 1.6, '6 4') +
             tt(x0 + 8, y0 + 18, y2, 13, 'start', GRA) + tt(xr - 24, y0 + (h1 + h2) * s - 8, y1, 13, 'end', GRA) +
             tt(xr + 9, y0 + h2 * s / 2 + 5, t2, 13, 'start', GRA) + tt(xr + 9, yv + h1 * s / 2 + 5, t1, 13, 'start', GRA))
    return f.replace('</svg>', extra + '</svg>')


def u_3_455(g):
    a = [li(r'Pythagoras sats i botten: \(d^2=1{,}2^2+0{,}9^2\)',
            p('Bottendiagonalen är hypotenusa i en rätvinklig triangel med kateterna 1,2 m och 0,9 m.'),
            mt(r'd^2=1{,}44+0{,}81'), mt(r'd^2=2{,}25')),
         li(r'Dra roten ur: \(d=\sqrt{2{,}25}\)', mt(r'd=1{,}5\ \mathrm m'))]
    b = [li(r'Bottendiagonalen: \(d=\sqrt{1{,}2^2+0{,}9^2}\)', mt(r'd=1{,}5\ \mathrm m')),
         li(r'Pythagoras sats för rymddiagonalen: \(D^2=d^2+0{,}8^2\)',
            p('Bottendiagonalen och höjden 0,8 m är vinkelräta. Den längsta raka sträckan i lådan är hypotenusan.'),
            mt(r'D^2=2{,}25+0{,}64'), mt(r'D^2=2{,}89')),
         li(r'Dra roten ur: \(D=\sqrt{2{,}89}\)', mt(r'D=1{,}7\ \mathrm m'), p('Ett längre spö får inte plats.'))]
    return delf(g, (a, '1,5 m.'), (b, '1,7 m.'))


def u_3_456(g):
    return enkel(
        [li(r'Vik ut två sidoytor till en rektangel',
            fig_utvikt(24, 12, 6, '24 cm', '12', '6', '30 cm', 'framsida', 'ovansida',
                       'Framsidan och ovansidan utvikta till en rektangel 24 gånger 18 cm. Vägen från A till G är '
                       'diagonalen 30 cm'),
            p('Den kortaste vägen går över två ytor som möts längs en kant. Utvikta blir de en plan rektangel, och '
              'vägen blir rektangelns diagonal.')),
         li(r'Över kanten \(24\) cm: rektangeln \(24\times(12+6)\)', mt(r'\sqrt{24^2+18^2}=\sqrt{900}=30')),
         li(r'Över kanten \(12\) cm: rektangeln \(12\times(24+6)\)', mt(r'\sqrt{12^2+30^2}=\sqrt{1044}\approx32{,}3')),
         li(r'Över kanten \(6\) cm: rektangeln \(6\times(24+12)\)', mt(r'\sqrt{6^2+36^2}=\sqrt{1332}\approx36{,}5')),
         li(r'Jämför talen under rottecknet: \(900\lt1044\lt1332\)',
            p(r'Den kortaste vägen är 30 cm. Rymddiagonalen rakt genom stenen, \(\sqrt{756}\approx27{,}5\) cm, är '
              r'kortare, men myran kan inte gå genom stenen.'))],
        '30 cm')


def u_3_457(g):
    a = [li(r'De spetsiga vinklarna \(u\) och \(v\): \(u+v=90^\circ\)',
            p(r'Vinkelsumman i en rätvinklig triangel ger \(u+v=180^\circ-90^\circ\).')),
         li(r'Vid \(M\) ligger \(u\), \(\angle M\) och \(v\) längs en rät linje',
            p(r'Trianglarna är likadana men vända, så de två spetsiga vinklarna vid \(M\) är \(u\) och \(v\).'),
            mt(r'u+\angle M+v=180^\circ'), mt(r'\angle M=180^\circ-90^\circ'), mt(r'\angle M=90^\circ'))]
    b = [li(r'Sätt 1: parallelltrapetsens area \(=\frac{(a+b)(a+b)}{2}\)',
            p(r'De parallella sidorna är \(a\) och \(b\), och höjden är \(a+b\).'),
            mt(r'\text{Arean}=\frac{a^2+2ab+b^2}{2}')),
         li(r'Sätt 2: de tre trianglarna, \(\frac{ab}{2}+\frac{ab}{2}+\frac{c\cdot c}{2}\)',
            p(r'Mittentriangeln är rätvinklig enligt a), med kateterna \(c\) och \(c\).'),
            mt(r'\text{Arean}=\frac{2ab+c^2}{2}')),
         li(r'Areorna är lika: \(\frac{a^2+2ab+b^2}{2}=\frac{2ab+c^2}{2}\)', mt(r'a^2+2ab+b^2=2ab+c^2'),
            mt(r'a^2+b^2=c^2'))]
    return delf(g, (a, r'Vinkeln vid \(M\) är \(180^\circ-90^\circ=90^\circ\).'),
                (b, r'\(\frac{a^2+2ab+b^2}{2}=\frac{2ab+c^2}{2}\), så \(a^2+b^2=c^2\).'))


def u_3_458(g):
    a = [li(r'Höjden delar triangeln: hypotenusan \(a\) och kateten \(\frac a2\)',
            p('Höjden i en liksidig triangel träffar mitt på sidan.')),
         li(r'Pythagoras sats: \(h^2+\left(\frac a2\right)^2=a^2\)', mt(r'h^2=a^2-\frac{a^2}{4}'),
            mt(r'h^2=\frac{3a^2}{4}'), mt(r'h=\frac{\sqrt3}{2}a'), p(r'\(h\) och \(a\) är positiva.'))]
    b = [li(r'Pythagoras sats i en av trianglarna: \(h^2+2^2=4^2\)',
            p('Sexhörningen består av sex liksidiga trianglar med sidan 4 cm. Höjden delar sidan i två delar på 2 cm.'),
            mt(r'h^2=16-4=12'), mt(r'h=\sqrt{12}=2\sqrt3')),
         li(r'En triangel: \(\frac{\text{bas}\cdot\text{höjd}}{2}=\frac{4\cdot2\sqrt3}{2}\)', mt(r'\frac{4\cdot2\sqrt3}{2}=4\sqrt3')),
         li(r'Sex trianglar: \(6\cdot4\sqrt3\)', mt(r'6\cdot4\sqrt3=24\sqrt3\approx41{,}6'))]
    return delf(g, (a, r'Pythagoras sats ger \(h^2=\frac{3a^2}{4}\), så \(h=\frac{\sqrt3}{2}a\).'),
                (b, r'\(24\sqrt3\) cm², cirka 41,6 cm².'))


def u_3_459(g):
    hsteg = [li(r'Kalla \(AH=x\), så \(HB=14-x\)',
                p(r'Trianglarna \(AHC\) och \(BHC\) är rätvinkliga vid \(H\) och har båda kateten \(h\).')),
             li(r'Pythagoras sats i \(AHC\) och \(BHC\)', mt(r'h^2=13^2-x^2'), mt(r'h^2=15^2-(14-x)^2')),
             li(r'Sätt uttrycken lika: \(13^2-x^2=15^2-(14-x)^2\)', mt(r'169-x^2=225-196+28x-x^2'),
                mt(r'169=29+28x'), mt(r'x=5')),
             li(r'Höjden: \(h=\sqrt{13^2-5^2}\)', mt(r'h=\sqrt{144}'), mt(r'h=12\text{ cm}'))]
    b = hsteg + [li(r'Arean \(=\frac{AB\cdot h}{2}\)', mt(r'\text{Arean}=\frac{14\cdot12}{2}'),
                    mt(r'\text{Arean}=84\text{ cm}^2'))]
    return delfl(g, (hsteg, '12 cm.', r'Kalla \(AH\) för \(x\). Använd Pythagoras sats i båda de rätvinkliga '
                                     r'trianglarna, som båda har kateten \(h\).'),
                 (b, '84 cm².', r'För att beräkna arean behövs höjden. Kalla \(AH\) för \(x\) och använd Pythagoras '
                               r'sats i båda de rätvinkliga trianglarna.'),
                 ledtrad=r'Kalla \(AH\) för \(x\). Använd Pythagoras sats i båda de rätvinkliga trianglarna, som båda '
                         r'har kateten \(h\).')


def u_3_460(g):
    xsteg = li(r'Pythagoras sats: \((16x)^2+(9x)^2=55^2\)', p(r'Sätt bredden till \(16x\) och höjden till \(9x\).'),
               mt(r'256x^2+81x^2=3025'), mt(r'337x^2=3025'), mt(r'x=\sqrt{\frac{3025}{337}}\approx2{,}996'))
    a = [xsteg, li(r'Bredden \(=16x\)', mt(r'16x\approx47{,}9\text{ tum}'))]
    b = [xsteg, li(r'Höjden \(=9x\)', mt(r'9x\approx27{,}0\text{ tum}'))]
    c = [li(r'16:9-skärmens area: \(16x\cdot9x=144x^2\)', mt(r'144\cdot\frac{3025}{337}\approx1292{,}6')),
         li(r'4:3-skärmen: \((4y)^2+(3y)^2=55^2\)', mt(r'25y^2=3025'), mt(r'y^2=121'), mt(r'y=11')),
         li(r'4:3-skärmens area: \(44\cdot33\)', p('Sidorna är 44 och 33 tum.'), mt(r'44\cdot33=1452')),
         li(r'Förändringsfaktorn: \(\frac{1452}{1292{,}6}\)', mt(r'\frac{1452}{1292{,}6}\approx1{,}12'),
            p('4:3-skärmen har cirka 12 % större area, trots att diagonalen är lika lång.'))]
    return delf(g, (a, '47,9 tum.'), (b, '27,0 tum.'), (c, 'Cirka 12 %.'))


def u_3_461(g):
    fore = li(r'Före: \(h^2+2{,}5^2=6{,}5^2\)', p('Stegen är hypotenusan.'), mt(r'h^2=42{,}25-6{,}25'), mt(r'h^2=36'),
              mt(r'h=6{,}0\ \mathrm m'))
    b = [fore,
         li(r'Efter: foten står \(2{,}5+0{,}8=3{,}3\) m från väggen', mt(r'h_2^2+3{,}3^2=6{,}5^2'),
            mt(r'h_2^2=42{,}25-10{,}89'), mt(r'h_2^2=31{,}36'), mt(r'h_2=5{,}6\ \mathrm m')),
         li(r'Toppen glider \(6{,}0-5{,}6\) m', mt(r'6{,}0-5{,}6=0{,}4\ \mathrm m'),
            p('Toppen glider bara hälften så långt som foten.'))]
    return delf(g, ([fore], '6,0 m.'), (b, '0,4 m.'))


def u_3_462(g):
    a4d = [li(r'Hypotenusan är den längsta sidan, \(a+d\)'),
           li(r'Pythagoras sats: \((a-d)^2+a^2=(a+d)^2\)', mt(r'2a^2-2ad+d^2=a^2+2ad+d^2'), mt(r'a^2=4ad')),
           li(r'Dividera med \(a\gt0\): \(a=4d\)',
              p(r'Sidorna blir \(a-d=3d\), \(a=4d\) och \(a+d=5d\), i förhållandet \(3:4:5\).'))]
    d3 = li(r'Omkretsen: \(3d+4d+5d=36\)', mt(r'12d=36'), mt(r'd=3'))
    b = a4d + [d3, li(r'Hypotenusan \(=5d\)', mt(r'5\cdot3=15'))]
    c = a4d + [d3, li(r'Kateterna \(3d=9\) och \(4d=12\)'),
               li(r'Arean \(=\frac{9\cdot12}{2}\)', mt(r'\text{Arean}=54\text{ cm}^2'))]
    return delf(g, (a4d, r'Pythagoras sats ger \(a=4d\), så sidorna är \(3d\), \(4d\) och \(5d\).'),
                (b, '15 cm.'), (c, '54 cm².'))


def u_3_463(g):
    return enkel(
        [li(r'Den avbrutna delen \(10-x\) är hypotenusa',
            p(r'Den nedre delen \(x\), marken 3 chi och den avbrutna delen bildar en rätvinklig triangel.')),
         li(r'Pythagoras sats: \(x^2+3^2=(10-x)^2\)', mt(r'x^2+9=100-20x+x^2'), mt(r'20x=91'), mt(r'x=4{,}55')),
         li(r'Pröva: \(4{,}55^2+3^2=5{,}45^2\)', mt(r'4{,}55^2+9=29{,}7025'), mt(r'5{,}45^2=29{,}7025'))],
        'Bambun har brutits 4,55 chi över marken.',
        t=g['t'].replace('som är ungefär 2000 år gammal', 'som är cirka 2000 år gammal'))


def u_3_465(g):
    return enkel(
        [li(r'Med räta hörn: \(d=\sqrt{60^2+80^2}\)',
            fig_rekt_diag(80, 60, '80 cm', '60 cm', 'd', 'd', 'Ramen 80 gånger 60 cm med diagonalen d'),
            mt(r'd=\sqrt{3600+6400}'), mt(r'd=\sqrt{10\,000}=100')),
         li(r'\(99\ne100\), så hörnen är inte räta', p('Diagonalen är kortare än den skulle vara, och ramen är något '
                                                       'sned.'))],
        'Nej, med räta hörn skulle diagonalen vara 100 cm.')


def u_3_503(g):
    return enkel(
        [li(r'Vik ut två ytor till en rektangel',
            fig_utvikt(6, 3, 4, '6 m', '3', '4', r'√85 m', 'vägg', 'golv',
                       'Golvet och väggen utvikta till en rektangel 6 gånger 7 m. Vägen är diagonalen roten ur 85 m'),
            p('Spindelns kortaste väg går över två ytor. Utvikta blir de en plan rektangel, och vägen blir '
              'diagonalen.')),
         li(r'Kateterna \(6\) och \(4+3=7\)', mt(r'\sqrt{6^2+7^2}=\sqrt{85}\approx9{,}22')),
         li(r'Kateterna \(4\) och \(6+3=9\)', mt(r'\sqrt{4^2+9^2}=\sqrt{97}\approx9{,}85')),
         li(r'Kateterna \(3\) och \(6+4=10\)', mt(r'\sqrt{3^2+10^2}=\sqrt{109}\approx10{,}44')),
         li(r'Jämför talen under rottecknet: \(85\lt97\lt109\)',
            p(r'Den kortaste vägen är \(\sqrt{85}\approx9{,}22\) m. Den går över golvet och en långvägg. Rymddiagonalen '
              r'\(\sqrt{61}\approx7{,}81\) m går genom luften, så den kan spindeln inte gå.'))],
        r'\(\sqrt{85}\approx9{,}22\) m')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
