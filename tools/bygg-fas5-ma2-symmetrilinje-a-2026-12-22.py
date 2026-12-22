r"""Kvalitetslyft fas 5, Ma2c: symmetrilinje_extrempunkt, första delen 2.08–2.323 (16 uppgifter, 2026-12-22).

Facit var stycken utan rubriker eller med rubriker utan matematikläge, med ⇒, aligned-block, ”Alltså”, ”lodräta linjen”
och ”Kvadratkomplettera:” som enda förklaring. Nu har varje facit steg som visar kvadratkompletteringen rad för rad,
var symmetrilinjen ligger och varför extrempunkten ligger där. Kraven i de äldre testerna står kvar: 2.315 har kvar
rubriken med pq-formeln, figuren och alternativet med kvadratkomplettering, uppgiftstexterna i 2.157, 2.247 och 2.319
är orörda, och miniräknar- och GeoGebraflaggorna är oförändrade. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-symmetrilinje-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'symmetrilinje_extrempunkt'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def figur(s):
    m = re.findall(r'<span class="fig[^"]*"><svg[\s\S]*?</svg></span>', s)
    assert len(m) == 1, len(m)
    return m[0]


def u_2_08(g):
    return en(
        [li(r'Kvadratkomplettera: \(x^2-6x=(x-3)^2-9\)', mt(r'f(x)=(x-3)^2-9+m')),
         li(r'Minsta värdet är \(m-9\)', p(r'Kvadraten är som minst 0, när \(x=3\). Då är \(f(3)=m-9\).')),
         li(r'Minsta värdet ska vara negativt: \(m-9\lt0\)', mt(r'm\lt9'))],
        r'\(m\lt9\)')


def u_2_46(g):
    return en([li(SYM, mt(r'x=\frac{3+11}{2}=7'))], r'Symmetrilinjen är \(x=7\).')


def u_2_85(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+2)(x-8)')),
         li(r'Bestäm \(a\) med punkten \((0,\ -16)\)', mt(r'a\cdot2\cdot(-8)=-16'), mt(r'-16a=-16'), mt(r'a=1')),
         li(SYM, mt(r'x=\frac{-2+8}{2}=3'), p(r'\(a\gt0\), så parabeln har sitt minsta värde där.')),
         li(r'Minsta värdet \(f(3)\)', mt(r'f(3)=(3+2)(3-8)'), mt(r'=5\cdot(-5)=-25'))],
        r'Minsta värdet är \(-25\).')


def u_2_157(g):
    a = [li(r'Kvadratkomplettera: \(x^2+4x=(x+2)^2-4\)', mt(r'f(x)=(x+2)^2-4-5'), mt(r'=(x+2)^2-9')),
         li(r'\((x+2)^2\) är lika stor på lika avstånd från \(x=-2\)',
            p(r'Grafen är därför symmetrisk kring linjen \(x=-2\).'))]
    b = [li(r'Kvadratkomplettera: \(x^2+4x=(x+2)^2-4\)', mt(r'f(x)=(x+2)^2-4-5'), mt(r'=(x+2)^2-9')),
         li(r'Kvadraten är som minst 0, när \(x=-2\)', mt(r'f(-2)=0-9=-9'))]
    return delf(g, (a, r'\(x=-2\)'), (b, r'\(-9\)'))


def u_2_238(g):
    return en(
        [li(r'Symmetrilinjen \(x=4\) och värdet 1 där ger extrempunkten \((4,\ 1)\)', mt(r'f(x)=a(x-4)^2+1')),
         li(r'Bestäm \(a\) med punkten \((1,\ 10)\)', mt(r'a(1-4)^2+1=10'), mt(r'9a=9'), mt(r'a=1'),
            p(r'\(a\gt0\), så \((4,\ 1)\) är en minimipunkt.')),
         li(r'Utveckla med kvadreringsregeln: \((x-4)^2=x^2-8x+16\)', mt(r'f(x)=x^2-8x+16+1'), mt(r'=x^2-8x+17'))],
        r'\(f(x)=(x-4)^2+1=x^2-8x+17\)')


def u_2_247(g):
    a = [li(r'Kvadratkomplettera: \(x^2-10x=(x-5)^2-25\)', mt(r'f(x)=(x-5)^2-25+21'), mt(r'=(x-5)^2-4')),
         li(r'\((x-5)^2\) är lika stor på lika avstånd från \(x=5\)',
            p(r'Grafens två sidor är därför spegelvända kring linjen \(x=5\).'))]
    b = [li(r'Kvadratkomplettera: \(x^2-10x=(x-5)^2-25\)', mt(r'f(x)=(x-5)^2-25+21'), mt(r'=(x-5)^2-4')),
         li(r'Kvadraten är som minst 0, när \(x=5\)', mt(r'f(5)=0-4=-4'))]
    return delf(g, (a, r'\(x=5\)'), (b, r'\(-4\)'))


def u_2_314(g):
    return en(
        [li(SYM, mt(r'x=\frac{2+10}{2}=6')),
         li(FAKT, mt(r'f(x)=a(x-2)(x-10)')),
         li(r'Minsta värdet finns på symmetrilinjen: \(f(6)=-16\)', mt(r'a(6-2)(6-10)=-16'), mt(r'-16a=-16'),
            mt(r'a=1')),
         li('Multiplicera ut', mt(r'(x-2)(x-10)'), mt(r'=x^2-10x-2x+20'), mt(r'=x^2-12x+20'))],
        r'\(f(x)=(x-2)(x-10)=x^2-12x+20\)')


def u_2_315(g):
    return en(
        [li(r'Nollställena med pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
            p(r'Lös \(x^2-8x+12=0\). Här är \(p=-8\) och \(q=12\).'), mt(r'x=4\pm\sqrt{4^2-12}'), mt(r'=4\pm\sqrt4'),
            mt(r'=4\pm2'), p(r'Nollställena är \(x_1=2\) och \(x_2=6\).')),
         li('Symmetrilinjen går mitt emellan nollställena 2 och 6', mt(r'x=\frac{2+6}{2}=4')),
         li(r'Det minsta värdet är \(f(4)\), på symmetrilinjen',
            p(r'Koefficienten för \(x^2\) är positiv, så parabeln är uppåtvänd och har sin lägsta punkt på '
              'symmetrilinjen.'), mt(r'f(4)=4^2-8\cdot4+12'), mt(r'=16-32+12'), mt(r'=-4'), figur(g['s'])),
         li(r'Alternativ: kvadratkomplettera till \((x-4)^2-4\)', mt(r'x^2-8x+12=(x-4)^2-16+12'), mt(r'=(x-4)^2-4'),
            p(r'Kvadraten är som minst 0 när \(x=4\), och då är \(f(4)=-4\).'))],
        r'Symmetrilinjen är \(x=4\) och det minsta värdet är \(-4\).')


def u_2_316(g):
    return en(
        [li(r'Extrempunktsform med minimipunkten \((3,\ 1)\): \(f(x)=a(x-3)^2+1\)',
            p('Utveckla med kvadreringsregeln.'), mt(r'f(x)=a(x^2-6x+9)+1'), mt(r'=ax^2-6ax+9a+1')),
         li(r'Konstanttermen \(9a+1\) ska vara 10', mt(r'9a+1=10'), mt(r'9a=9'), mt(r'a=1')),
         li(r'Koefficienten för \(x\) är \(b=-6a\)', mt(r'b=-6\cdot1=-6'))],
        r'\(a=1\) och \(b=-6\).')


def u_2_317(g):
    return en(
        [li(r'\(f(0)=f(4)\): symmetrilinjen ligger mitt emellan 0 och 4', mt(r'x=\frac{0+4}{2}=2'),
            p(r'Minimipunkten är därför \((2,\ -3)\).')),
         li(r'Extrempunktsform: \(f(x)=a(x-2)^2-3\)', p(r'Bara \(a\) är okänt.')),
         li(r'Bestäm \(a\) med \(f(0)=5\)', mt(r'a(0-2)^2-3=5'), mt(r'4a=8'), mt(r'a=2'))],
        r'Funktionen är \(f(x)=2(x-2)^2-3\).')


def u_2_318(g):
    return en(
        [li(r'Största värdet 12 vid \(x=-2\) ger maximipunkten \((-2,\ 12)\)', mt(r'f(x)=a(x+2)^2+12')),
         li(r'Bestäm \(a\) med punkten \((1,\ 3)\)', mt(r'a(1+2)^2+12=3'), mt(r'9a=-9'), mt(r'a=-1'),
            p(r'\(a\lt0\) stämmer med att funktionen har ett största värde.'))],
        r'\(f(x)=-(x+2)^2+12\)')


def u_2_319(g):
    a = [li(r'Bryt ut \(-2\) ur \(x\)-termerna', mt(r'f(x)=-2(x^2-4x)+3')),
         li(r'Kvadratkomplettera: \(x^2-4x=(x-2)^2-4\)', mt(r'f(x)=-2\left((x-2)^2-4\right)+3'),
            mt(r'=-2(x-2)^2+8+3'), mt(r'=-2(x-2)^2+11')),
         li(r'Lika stora avstånd från \(x=2\) ger samma kvadrat', p(r'Grafen är därför symmetrisk kring linjen \(x=2\).'))]
    b = [li(r'Bryt ut \(-2\) och kvadratkomplettera', mt(r'f(x)=-2(x^2-4x)+3'), mt(r'=-2(x-2)^2+11')),
         li(r'Kvadraten är som minst 0, när \(x=2\)',
            p(r'Den multipliceras med \(-2\), så funktionsvärdet är som störst när \(x=2\).'), mt(r'f(2)=0+11=11'))]
    return delf(g, (a, r'\(x=2\)'), (b, r'\((2,\ 11)\)'))


def u_2_320(g):
    return en(
        [li(r'Bryt ut 2 ur \(x\)-termerna', mt(r'f(x)=2(x^2-6x)+k')),
         li(r'Kvadratkomplettera: \(x^2-6x=(x-3)^2-9\)', mt(r'f(x)=2\left((x-3)^2-9\right)+k'), mt(r'=2(x-3)^2+k-18')),
         li(r'Minsta värdet \(k-18\) ska vara 5', mt(r'k-18=5'), mt(r'k=23'))],
        r'\(k=23\)')


def u_2_321(g):
    return en(
        [li(r'Bryt ut minustecknet ur \(x\)-termerna', mt(r'g(x)=-(x^2-10x)-16')),
         li(r'Kvadratkomplettera: \(x^2-10x=(x-5)^2-25\)', mt(r'g(x)=-\left((x-5)^2-25\right)-16'),
            mt(r'=-(x-5)^2+25-16'), mt(r'=-(x-5)^2+9')),
         li(r'Maximipunkten är \((5,\ 9)\)', p(r'Kvadraten är som minst 0, när \(x=5\). Minustecknet framför gör att '
                                              r'\(g(x)\) är som störst där: \(g(5)=9\).'))],
        r'Symmetrilinjen är \(x=5\) och det största värdet är 9.')


def u_2_322(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+1)(x-7)')),
         li(r'Bestäm \(a\) med \(f(0)=-14\)', mt(r'a\cdot1\cdot(-7)=-14'), mt(r'-7a=-14'), mt(r'a=2')),
         li(SYM, mt(r'x=\frac{-1+7}{2}=3')),
         li(r'Minsta värdet \(f(3)\)', mt(r'f(3)=2\cdot4\cdot(-4)'), mt(r'=-32'))],
        r'Funktionens minsta värde är \(-32\).')


def u_2_323(g):
    return en(
        [li(r'Koefficienten 1 och minsta värdet \(-16\) ger \(f(x)=(x-h)^2-16\)', p(r'Bara \(h\) är okänt.')),
         li(r'Nollstället \(x=1\) ger \(f(1)=0\)', mt(r'(1-h)^2-16=0'), mt(r'(1-h)^2=16')),
         li('Två tal har kvadraten 16', mt(r'1-h=4\ \text{eller}\ 1-h=-4'), mt(r'h=-3\ \text{eller}\ h=5')),
         li(r'Skriv funktionen för båda värdena på \(h\)', mt(r'f(x)=(x+3)^2-16'), mt(r'f(x)=(x-5)^2-16'))],
        r'\(f(x)=(x+3)^2-16\) eller \(f(x)=(x-5)^2-16\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
