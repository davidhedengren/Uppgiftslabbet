r"""Kvalitetslyft fas 5, Ma2c: symmetrilinje_extrempunkt, andra delen 2.504–2.1071 (17 uppgifter, 2026-12-22).

Facit var stycken utan rubriker (2.504, 2.505, 2.735, 2.748, 2.1064, 2.1065, 2.1068, 2.1070, 2.1071) eller hade en
enda rubrik utan matematikläge, med ⇒, ⇔, \quad, \qquad och ”alltså”. Nu har varje facit steg som säger varför
symmetrilinjen eller extrempunkten ligger där den ligger. Nollställena i 2.1068 bestäms med pq-formeln med p och q
utskrivna. Uppgiftstexterna är orörda, och svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-symmetrilinje-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'symmetrilinje_extrempunkt'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def kvadrat(uttryck, x0, varde):
    return li(rf'En kvadrat är aldrig negativ: \({uttryck}\ge0\)',
              p(rf'Kvadraten är 0 när \(x={x0}\), och då är funktionsvärdet som minst.'), mt(rf'f({x0})={varde}'))


def u_2_504(g):
    return en(
        [li(r'Symmetrilinjen \(x=3\) och minsta värdet 1 ger minimipunkten \((3,\ 1)\)', mt(r'f(x)=a(x-3)^2+1')),
         li(r'Bestäm \(a\) med punkten \((1,\ 5)\)', mt(r'a(1-3)^2+1=5'), mt(r'4a=4'), mt(r'a=1'),
            p(r'\(a\gt0\), så \((3,\ 1)\) är en minimipunkt, som det ska.'))],
        r'Ett svar är \(f(x)=(x-3)^2+1\).')


def u_2_505(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från \(x=4\) som \(x=2\)', p('2 ligger 2 steg till vänster om 4.'),
            mt(r'x=4+2=6')),
         li(FAKT, mt(r'f(x)=a(x-2)(x-6)')),
         li(r'Bestäm \(a\) med punkten \((1,\ 7)\)', mt(r'a(1-2)(1-6)=7'), mt(r'5a=7'), mt(r'a=\frac{7}{5}')),
         li(r'Minsta värdet finns på symmetrilinjen: \(f(4)\)', mt(r'f(4)=\frac{7}{5}\cdot2\cdot(-2)'),
            mt(r'=-\frac{28}{5}=-5{,}6'))],
        r'Det minsta värdet är \(-\frac{28}{5}=-5{,}6\).')


def u_2_547(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x-3)^2\ge0\)', p(r'Kvadraten är 0 när \(x=3\).')),
         li(r'Minsta värdet \(f(3)\)', mt(r'f(3)=2\cdot0-5=-5'),
            p(r'För alla andra \(x\) är \(2(x-3)^2\) positivt, så \(f(x)\) blir större.'))],
        r'\(-5\)')


def u_2_548(g):
    return en([li(SYM, mt(r'x=\frac{-2+6}{2}=2'))], r'\(x=2\)')


def u_2_565(g):
    return en([li(SYM, mt(r'x=\frac{1+7}{2}=4'))], r'\(x=4\)')


def u_2_566(g):
    return en([kvadrat('(x-3)^2', '3', '0-5=-5')], r'\(-5\)')


def u_2_612(g):
    return en([li(SYM, mt(r'x=\frac{1+7}{2}=4'))], r'\(x=4\)')


def u_2_735(g):
    return en(
        [li(r'Minsta värdet \(-4\) och koefficienten 1 ger \(f(x)=(x-x_0)^2-4\)',
            p(r'\(x_0\) är minimipunktens \(x\)-koordinat.')),
         li(r'Nollstället \(x=1\) ger \(f(1)=0\)', mt(r'(1-x_0)^2-4=0'), mt(r'(1-x_0)^2=4')),
         li('Två tal har kvadraten 4', mt(r'1-x_0=2\ \text{eller}\ 1-x_0=-2'), mt(r'x_0=-1\ \text{eller}\ x_0=3')),
         li(r'Utveckla för \(x_0=-1\)', mt(r'f(x)=(x+1)^2-4'), mt(r'=x^2+2x+1-4'), mt(r'=x^2+2x-3')),
         li(r'Utveckla för \(x_0=3\)', mt(r'f(x)=(x-3)^2-4'), mt(r'=x^2-6x+9-4'), mt(r'=x^2-6x+5'))],
        r'\(b=2\) och \(c=-3\) eller \(b=-6\) och \(c=5\)')


def u_2_748(g):
    return en(
        [li(r'Symmetrilinjen för \(-x^2+kx+k\) är \(x=\frac{k}{2}\)',
            p(r'\(-x^2+kx+k=-(x^2-kx-k)\), och symmetrilinjen är \(x=-\frac{p}{2}\) med \(p=-k\).')),
         li(r'Största värdet \(M(k)=f\left(\frac{k}{2}\right)\)', mt(r'M(k)=-\frac{k^2}{4}+\frac{k^2}{2}+k'),
            mt(r'=\frac{k^2}{4}+k')),
         li(r'\(M(k)\) är en uppåtvänd parabel i \(k\)', p(r'\(M(k)=k\left(\frac{k}{4}+1\right)\) har nollställena '
                                                         r'\(k=0\) och \(k=-4\).'),
            mt(r'k=\frac{0+(-4)}{2}=-2')),
         li(r'Beräkna \(M(-2)\)', mt(r'M(-2)=\frac{4}{4}-2=-1')),
         li(r'Kontroll: \(f(x)=-x^2-2x-2=-(x+1)^2-1\)', p(r'Största värdet är \(-1\), när \(x=-1\).'))],
        r'\(k=-2\), och då är det största värdet \(-1\)')


def u_2_1061(g):
    return en([li(SYM, mt(r'x=\frac{-4+2}{2}=-1'))], r'\(x=-1\)')


def u_2_1062(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \((x+3)^2\ge0\)', p(r'Kvadraten är 0 när \(x=-3\).')),
         li(r'Minsta värdet \(f(-3)\)', mt(r'f(-3)=0+2=2'))],
        r'\((-3,\ 2)\)')


def u_2_1064(g):
    return en(
        [li(r'Koefficienten \(-2\) är negativ', p('Parabeln är nedåtvänd och har en maximipunkt.')),
         li(r'Parentesen \((x-1)\) är 0 när \(x=1\)', mt(r'f(1)=-2\cdot0+3=3'), p(r'Maximipunkten är \((1,\ 3)\).'))],
        r'Maximipunkt i \((1,\ 3)\).')


def u_2_1065(g):
    return en(
        [li(r'Nollställena ur parenteserna: \(x=2\) och \(x=8\)', p('En produkt är noll när en faktor är noll.')),
         li(SYM, mt(r'x=\frac{2+8}{2}=5')),
         li(r'Minsta värdet \(f(5)\)', mt(r'f(5)=(5-2)(5-8)'), mt(r'=3\cdot(-3)=-9'))],
        r'Symmetrilinjen är \(x=5\) och det minsta värdet är \(-9\).')


def u_2_1068(g):
    return en(
        [li(r'Nollställen: multiplicera \(-x^2+4x+5=0\) med \(-1\)', mt(r'x^2-4x-5=0')),
         li(PQ, p(r'Här är \(p=-4\) och \(q=-5\).'), mt(r'x=2\pm\sqrt{4+5}'), mt(r'x=2\pm3'),
            p(r'Nollställena är \(x=-1\) och \(x=5\).')),
         li(SYM, mt(r'x=\frac{-1+5}{2}=2'), p(r'Parabeln är nedåtvänd, så det största värdet finns där.')),
         li(r'Största värdet \(f(2)\)', mt(r'f(2)=-(2^2)+4\cdot2+5'), mt(r'=-4+8+5=9'))],
        '9')


def u_2_1069(g):
    return en(
        [li(SYM, mt(r'x=\frac{-3+5}{2}=1'), p('Parabelns lägsta punkt ligger på symmetrilinjen.'))],
        r'\(x=1\)')


def u_2_1070(g):
    return en(
        [li(r'\(f(-2)=f(6)\): punkterna ligger lika långt från symmetrilinjen',
            p('Symmetrilinjen ligger därför mitt emellan dem.')),
         li(r'Medelvärdet av \(-2\) och 6', mt(r'x=\frac{-2+6}{2}=2'))],
        r'\(x=2\)')


def u_2_1071(g):
    return en(
        [li(r'Tabellen är symmetrisk kring \(x=2\)', mt(r'f(1)=f(3)=2'), mt(r'f(0)=f(4)=5')),
         li(r'Minimipunkten ligger på symmetrilinjen: \(f(2)=1\)', p(r'Värdena växer åt båda hållen från \(x=2\).'))],
        r'\((2,\ 1)\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
