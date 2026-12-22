r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner, andra delen 2.297–2.724 och 6.16 (16 uppgifter, 2026-12-22).

Facit var löpande stycken utan rubriker (2.298, 2.299, 2.301, 2.627, 2.628, 2.631, 6.16), aligned-block med hela
pq-räkningen i en ruta (2.297, 2.300, 2.302, 2.303) eller rader med ⇒ (2.564, 2.723, 2.724, 2.629). 2.628 hade
”Dessutom” och ”Alltså”. Nu har varje facit steg med rubriker för uppgiften och en räkning per rad. 2.627 löses med
kvadratkomplettering: konstanten som blir kvar är det minsta värdet. Kraven i de äldre testerna står kvar: pq-formeln
med exakt \(p\) och \(q\) i 2.297, 2.302 och 2.303, inget om det andra nollstället i 2.297b, ingen pq-formel i 6.16
och ledtrådar i matematikläge. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktioner-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_297(g):
    a = [li(r'Sätt in \(x=2\)', mt(r'f(2)=2^2-6\cdot2+5'), mt(r'=4-12+5=-3'))]
    b = [li(r'\(x=1\) är ett nollställe om \(f(1)=0\)', mt(r'f(1)=1-6+5'), mt(r'=0'))]
    c = [li(r'Nollställen: \(x^2-6x+5=0\)', p('Ekvationen står redan på normalform.')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=5\).'), mt(r'x=3\pm\sqrt{9-5}'), mt(r'x=3\pm2')),
         li(r'Rötterna är 1 och 5', p(r'\(x=1\) är det givna nollstället, så det andra är \(x=5\).'))]
    return delf(g, (a, r'\(f(2)=-3\)'), (b, r'Ja, \(x=1\) är ett nollställe.'), (c, r'Det andra nollstället är \(x=5\).'))


def u_2_298(g):
    return en(
        [li(r'Kvadratkomplettera: \((x-2a)^2=x^2-4ax+4a^2\)', mt(r'f_a(x)=(x-2a)^2-4a^2+5a^2'), mt(r'=(x-2a)^2+a^2')),
         li(r'\((x-2a)^2\ge0\), så minsta värdet är \(a^2\)', p(r'Det antas när \(x=2a\).')),
         li(r'Villkoret \(a^2=20\)', mt(r'a=\pm\sqrt{20}'), mt(r'=\pm\sqrt{4\cdot5}=\pm2\sqrt{5}'))],
        r'\(a=-2\sqrt5\) eller \(a=2\sqrt5\)')


def u_2_299(g):
    return en(
        [li(r'Faktorform: \(f(x)=(x-r)(x-s)\)', mt(r'(x-r)(x-s)'), mt(r'=x^2-(r+s)x+rs')),
         li(r'Sätt in \(r+s=8\) och \(rs=12\)', mt(r'f(x)=x^2-8x+12')),
         li('Symmetrilinjen mitt mellan nollställena', mt(r'x=\frac{r+s}{2}=4')),
         li(r'Minsta värdet \(f(4)\)', mt(r'f(4)=16-32+12=-4'))],
        r'\(f(x)=x^2-8x+12\), minsta värde \(-4\)')


def u_2_300(g):
    a = [li(r'\((0,4)\): beräkna \(f(0)\)', mt(r'f(0)=(0-2)^2=4'), p(r'Funktionsvärdet är 4, så punkten ligger på grafen.'))]
    b = [li(r'\((1,1)\): beräkna \(f(1)\)', mt(r'f(1)=(1-2)^2=1'), p(r'Funktionsvärdet är 1, så punkten ligger på grafen.'))]
    c = [li(r'\((2,0)\): beräkna \(f(2)\)', mt(r'f(2)=(2-2)^2=0'), p('Punkten är parabelns minimipunkt.'))]
    d = [li(r'\((3,2)\): beräkna \(f(3)\)', mt(r'f(3)=(3-2)^2=1'), p(r'Funktionsvärdet är 1, inte 2. Punkten ligger inte på '
                                                                    'grafen.'))]
    return delf(g, (a, 'Ja'), (b, 'Ja'), (c, 'Ja'), (d, 'Nej'))


def u_2_301(g):
    return en(
        [li(r'Faktorform med \(r+s=12\)', mt(r'f(x)=x^2-(r+s)x+rs'), mt(r'=x^2-12x+rs')),
         li(r'Kvadratkomplettera: \((x-6)^2=x^2-12x+36\)', mt(r'f(x)=(x-6)^2+rs-36')),
         li(r'Minsta värdet när \((x-6)^2=0\)', p(r'Då är \(x=6\) och \(f(6)=rs-36\). Uttrycket innehåller bara produkten '
                                                   r'\(rs\).'))],
        r'Minsta värdet är \(rs-36\).')


def u_2_302(g):
    return en(
        [li(r'Nollställen: \(x^2-6x+8=0\)', p('Ekvationen står redan på normalform.')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=8\).'), mt(r'x=3\pm\sqrt{9-8}'), mt(r'x=3\pm1'),
            p(r'Nollställena är \(x=2\) och \(x=4\).')),
         li('Symmetrilinjen mitt mellan nollställena', mt(r'x=\frac{2+4}{2}=3')),
         li(r'Minsta värdet \(f(3)\)', mt(r'f(3)=9-18+8=-1'),
            p(r'Koefficienten för \(x^2\) är positiv, så parabeln har ett minsta värde.'))],
        r'Nollställena är 2 och 4. Symmetrilinjen är \(x=3\). Minsta värdet är \(-1\).')


def u_2_303(g):
    return en(
        [li(r'Sätt \(f(x)=g(x)\) och samla allt i ett led', mt(r'x^2-4x+3=x-1'), mt(r'x^2-5x+4=0')),
         li(PQR, p(r'Här är \(p=-5\) och \(q=4\).'), mt(r'x=2{,}5\pm\sqrt{6{,}25-4}'), mt(r'x=2{,}5\pm1{,}5')),
         li('Kontroll i båda funktionerna', mt(r'f(1)=0=g(1)'), mt(r'f(4)=3=g(4)'))],
        r'\(x=1\) eller \(x=4\)')


def u_2_564(g):
    return en(
        [li(r'Nollproduktmetoden: \((x-2)(x+5)=0\)', p('En produkt är 0 när någon av faktorerna är 0.')),
         li('Sätt varje faktor lika med 0', mt(r'x-2=0\ \text{ger}\ x=2'), mt(r'x+5=0\ \text{ger}\ x=-5'))],
        r'\(x=-5\) och \(x=2\)')


def u_2_567(g):
    return en(
        [li(r'Sätt in \(x=2\): \(2^2=4\)', mt(r'f(2)=4-4\cdot2+1')),
         li('Räkna ut', mt(r'f(2)=4-8+1=-3'))],
        r'\(-3\)')


def u_2_627(g):
    return en(
        [li(r'Punkten \((1,8)\): \(f(1)=8\)', mt(r'1+a+b=8'), mt(r'b=7-a')),
         li(r'Kvadratkomplettera: \(x^2+ax=\left(x+\frac{a}{2}\right)^2-\frac{a^2}{4}\)',
            mt(r'f(x)=\left(x+\frac{a}{2}\right)^2+b-\frac{a^2}{4}'),
            p(r'Det minsta värdet är konstanten \(b-\frac{a^2}{4}\).')),
         li(r'Minsta värdet ska vara \(-1\)', mt(r'7-a-\frac{a^2}{4}=-1'), p('Multiplicera med \\(-4\\).'),
            mt(r'a^2+4a-32=0')),
         li(PQR, p(r'Här är \(p=4\) och \(q=-32\).'), mt(r'a=-2\pm\sqrt{4+32}'), mt(r'a=-2\pm6')),
         li(r'\(a=4\) ger \(b=3\), \(a=-8\) ger \(b=15\)', mt(r'x^2+4x+3=(x+2)^2-1'), mt(r'x^2-8x+15=(x-4)^2-1'),
            p(r'Båda har minsta värdet \(-1\) och \(f(1)=8\).'))],
        r'\(f(x)=x^2+4x+3\) eller \(f(x)=x^2-8x+15\)',
        ledtrad=r'Använd punkten för att skriva \(b\) med hjälp av \(a\). Kvadratkomplettera sedan: konstanten som blir '
                r'kvar är det minsta värdet.')


def u_2_628(g):
    return en(
        [li(r'Nollställena 2 och 8 ger faktorformen', mt(r'f(x)=a(x-2)(x-8)')),
         li('Största värdet på symmetrilinjen', mt(r'x=\frac{2+8}{2}=5'), mt(r'f(5)=a\cdot3\cdot(-3)=-9a')),
         li(r'Funktionsvärdet i \(x=0\)', mt(r'f(0)=a\cdot(-2)\cdot(-8)=16a')),
         li('Skillnaden är 25', mt(r'-9a-16a=25'), mt(r'-25a=25'), mt(r'a=-1')),
         li(r'Utveckla \(-(x-2)(x-8)\)', mt(r'f(x)=-x^2+10x-16'),
            p(r'Kontroll: \(f(5)=9\) och \(f(0)=-16\), och \(9-(-16)=25\).'))],
        r'\(f(x)=-x^2+10x-16\)')


def u_2_629(g):
    a = [li(r'Största värdet då \(x=3\): symmetrilinjen är \(x=3\)', p('Nollställena ligger lika långt från symmetrilinjen.'),
            mt(r'3-(-1)=4')),
         li('Gå lika långt åt andra hållet', mt(r'x=3+4=7'))]
    b = [li(r'Nollställena \(-1\) och 7 ger faktorformen', mt(r'f(x)=a(x+1)(x-7)')),
         li(r'Bestäm \(a\) med \(f(0)=\frac{21}{4}\)', mt(r'a\cdot1\cdot(-7)=\frac{21}{4}'), mt(r'a=-\frac{3}{4}')),
         li(r'Kontroll: \(f(3)=12\)', mt(r'-\frac{3}{4}\cdot4\cdot(-4)=12'))]
    return delf(g, (a, r'Det andra nollstället är \(x=7\).'), (b, r'\(f(x)=-\frac34(x+1)(x-7)\)'))


def u_2_631(g):
    return en(
        [li(r'Nollställena ligger 3 steg på var sin sida om \(x=4\)', p('Avståndet mellan dem är 6, och symmetrilinjen ligger '
                                                                       'mitt emellan.'), mt(r'x=4-3=1'), mt(r'x=4+3=7')),
         li(r'Koefficienten för \(x^2\) är 1', mt(r'f(x)=(x-1)(x-7)'), mt(r'=x^2-8x+7')),
         li(r'Kontroll av \(f(0)=7\)', mt(r'f(0)=0-0+7=7'), p('Alla uppgifter stämmer samtidigt.'))],
        r'\(f(x)=x^2-8x+7\)')


def u_2_723(g):
    return en(
        [li(r'Punkten \((2,15)\): sätt in \(x=2\) och \(f(x)=15\)', mt(r'a\cdot2^2+3=15'), mt(r'4a+3=15')),
         li(r'Lös ut \(a\)', mt(r'4a=12'), mt(r'a=3'), p(r'Kontroll: \(3\cdot4+3=15\).'))],
        r'\(a=3\)')


def u_2_724(g):
    return en(
        [li(r'Nollställen: \(-x^2+c=0\)', mt(r'x^2=c')),
         li(r'\(x^2=c\) har två lösningar \(x=\pm\sqrt{c}\) när \(c\gt0\)',
            p(r'Om \(c=0\) finns bara lösningen \(x=0\), och om \(c\lt0\) finns ingen lösning.'))],
        r'\(c\gt0\)')


def u_6_16(g):
    return en(
        [li(r'Nollställena 2 och 8 ger faktorformen', mt(r'f(x)=a(x-2)(x-8)')),
         li(r'Bestäm \(a\) med punkten \((0,32)\)', mt(r'a\cdot(-2)\cdot(-8)=32'), mt(r'16a=32'), mt(r'a=2')),
         li(r'Beräkna \(f(5)\)', mt(r'f(5)=2\cdot3\cdot(-3)'), mt(r'=-18'))],
        r'\(f(5)=-18\)', ledtrad=r'Skriv funktionen som \(a(x-2)(x-8)\) och bestäm \(a\) med punkten \((0,32)\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
