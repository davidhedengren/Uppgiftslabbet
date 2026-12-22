r"""Kvalitetslyft fas 5, Ma2c: fran_graf_till_formel, andra delen 2.326–2.747 (11 uppgifter, 2026-12-22).

Facit var stycken utan rubriker (2.326–2.329, 2.331, 2.332, 2.736, 2.747) eller rubriker utan matematikläge (”Punkten
med x = 3 bestämmer faktorn a”), med ⇒, \(\Leftrightarrow\), \quad, ”Alltså”, ”x²” och ”y-axeln” som vanlig text och
sju decimaler i 2.333. Nu har varje facit steg med rubriker för vald form och insättning och en räkning per rad. 2.747
använder ordet maximipunkt i stället för vertex. Graferna i 2.331 och 2.332 är kontrollerade mot kurvornas koordinater.
Delkortens texter i 2.330 och 2.333 är orörda. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-fran-graf-till-formel-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'fran_graf_till_formel'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_326(g):
    return en(
        [li(r'Punkterna \((-1,\ 0)\) och \((5,\ 0)\) är nollställen', p(r'Då räcker en okänd, \(a\).'),
            mt(r'f(x)=a(x+1)(x-5)')),
         li(r'Bestäm \(a\) med punkten \((2,\ -9)\)', mt(r'a\cdot3\cdot(-3)=-9'), mt(r'-9a=-9'), mt(r'a=1')),
         li('Multiplicera ut', mt(r'(x+1)(x-5)=x^2-5x+x-5'), mt(r'=x^2-4x-5'))],
        r'\(f(x)=(x+1)(x-5)=x^2-4x-5\)',
        ledtrad=r'Nollställena \(-1\) och 5 ger faktorformen direkt. Använd därefter punkten \((2,-9)\).')


def u_2_327(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+4)(x-2)'), mt(r'f(0)=a\cdot4\cdot(-2)=-8a')),
         li(r'Triangelns area: \(\frac{\text{bas}\cdot\text{höjd}}{2}\)', p(r'Basen är 4 (från \(-4\) till 0) och höjden '
                                                                          r'är \(|f(0)|\).'),
            mt(r'\frac{4\cdot|f(0)|}{2}=8'), mt(r'|f(0)|=4')),
         li(r'Parabeln är uppåtvänd: \(a\gt0\)', p(r'Då är \(f(0)=-8a\) negativt, så \(f(0)=-4\).')),
         li(r'Lös \(-8a=-4\)', mt(r'a=\frac{1}{2}'))],
        r'\(f(x)=\frac12(x+4)(x-2)\)')


def u_2_328(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x+2)(x-4)')),
         li(r'Bestäm \(a\) med punkten \((0,\ -8)\)', mt(r'a\cdot2\cdot(-4)=-8'), mt(r'-8a=-8'), mt(r'a=1')),
         li('Multiplicera ut', mt(r'(x+2)(x-4)=x^2-4x+2x-8'), mt(r'=x^2-2x-8'))],
        r'\(f(x)=(x+2)(x-4)=x^2-2x-8\)',
        ledtrad=r'Skriv funktionen som \(a(x+2)(x-4)\) och använd punkten på \(y\)-axeln.')


def u_2_329(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från \(x=1\)', p(r'\(-2\) ligger 3 steg till vänster om 1.'),
            mt(r'x=1+3=4')),
         li(FAKT, mt(r'f(x)=a(x+2)(x-4)')),
         li(r'Bestäm \(a\) med \(f(0)=6\)', mt(r'a\cdot2\cdot(-4)=6'), mt(r'-8a=6'), mt(r'a=-\frac{3}{4}'))],
        r'\(f(x)=-\frac34(x+2)(x-4)\)')


def u_2_330(g):
    a = [li(FAKT, mt(r'f(x)=a(x-1)(x-7)')),
         li(r'Bestäm \(a\) med \(f(3)=-16\)', mt(r'a(3-1)(3-7)=-16'), mt(r'-8a=-16'), mt(r'a=2'))]
    b = [li(SYM, mt(r'x=\frac{1+7}{2}=4'),
            p(r'Koefficienten för \(x^2\) är positiv, så parabeln har sitt minsta värde där.')),
         li(r'Beräkna \(f(4)\)', mt(r'f(4)=2(4-1)(4-7)'), mt(r'=2\cdot3\cdot(-3)=-18'))]
    return delf(g, (a, r'\(f(x)=2(x-1)(x-7)\)'), (b, r'Minsta värdet är \(-18\).'))


def u_2_331(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-2)(x-8)')),
         li(r'Bestäm \(a\) med punkten \((4,\ 4)\)', mt(r'a\cdot2\cdot(-4)=4'), mt(r'-8a=4'), mt(r'a=-\frac{1}{2}')),
         li(r'Kontroll: toppen på symmetrilinjen \(x=5\)', mt(r'f(5)=-\frac{1}{2}\cdot3\cdot(-3)=4{,}5'),
            p('Det stämmer med grafens högsta punkt.'))],
        r'\(f(x)=-\frac12(x-2)(x-8)\)')


def u_2_332(g):
    return en(
        [li(r'Nollställena 0 och 4 ger \(f(x)=ax(x-4)\)', p(r'Faktorn för nollstället 0 är \(x-0=x\).')),
         li(r'Läs av minimipunkten på symmetrilinjen \(x=2\)', p(r'Grafens lägsta punkt är \((2,\ -2)\).')),
         li(r'Bestäm \(a\) med punkten \((2,\ -2)\)', mt(r'a\cdot2\cdot(2-4)=-2'), mt(r'-4a=-2'), mt(r'a=\frac{1}{2}'))],
        r'\(f(x)=\frac12x(x-4)\)')


def u_2_333(g):
    a = [li(r'Minimipunkten \((2,\ -9)\) ger \(f(x)=a(x-2)^2-9\)', p(r'Bara \(a\) är okänt.')),
         li(r'Bestäm \(a\) med punkten \((5,\ 9)\)', mt(r'a(5-2)^2-9=9'), mt(r'9a=18'), mt(r'a=2'))]
    b = [li(r'Nollställen: \(2(x-2)^2-9=0\)', mt(r'2(x-2)^2=9'), mt(r'(x-2)^2=4{,}5')),
         li(r'Två tal har kvadraten 4,5', mt(r'x-2=\pm\sqrt{4{,}5}'), mt(r'x=2-\sqrt{4{,}5}\approx-0{,}12'),
            mt(r'x=2+\sqrt{4{,}5}\approx4{,}12'))]
    return delf(g, (a, r'\(f(x)=2(x-2)^2-9\)'), (b, r'\(x\approx-0{,}12\) och \(x\approx4{,}12\)'))


def u_2_572(g):
    return en(
        [li(r'Varje nollställe \(x=r\) ger en faktor \((x-r)\)', p(r'Nollställena 1 och 5 ger \((x-1)\) och \((x-5)\).')),
         li(r'Koefficienten för \(x^2\) är 1', p('Då behövs ingen faktor framför parenteserna.'),
            mt(r'f(x)=(x-1)(x-5)'))],
        r'\(f(x)=(x-1)(x-5)\)')


def u_2_736(g):
    return en(
        [li(r'Grafen tangerar \(x\)-axeln i \(x=2\): dubbelrot', p(r'Faktorn \((x-2)\) finns två gånger.'),
            mt(r'y=a(x-2)^2')),
         li(r'Bestäm \(a\) med punkten \((0,\ 3)\)', mt(r'a(0-2)^2=3'), mt(r'4a=3'), mt(r'a=\frac{3}{4}')),
         li(r'Utveckla med kvadreringsregeln: \((x-2)^2=x^2-4x+4\)', mt(r'y=\frac{3}{4}(x^2-4x+4)'),
            mt(r'=\frac{3}{4}x^2-3x+3'))],
        r'\(a=0{,}75\), \(b=-3\) och \(c=3\)')


def u_2_747(g):
    return en(
        [li(r'Maximipunkten \((1{,}5;\ 3{,}2)\) ger \(y=3{,}2-a(x-1{,}5)^2\)',
            p(r'Lägg munstycket i origo med marken som \(x\)-axel.')),
         li(r'Bestäm \(a\) med munstycket \((0;\ 0{,}5)\)', mt(r'3{,}2-a\cdot1{,}5^2=0{,}5'), mt(r'2{,}25a=2{,}7'),
            mt(r'a=1{,}2')),
         li(r'Marken: \(y=0\)', mt(r'1{,}2(x-1{,}5)^2=3{,}2'), mt(r'(x-1{,}5)^2=\frac{8}{3}'),
            mt(r'x=1{,}5\pm\sqrt{\frac{8}{3}}')),
         li('Välj lösningen framför munstycket', mt(r'x=1{,}5+1{,}633\approx3{,}13'),
            p('Den negativa lösningen ligger bakom munstycket, där strålen inte finns.'))],
        'cirka 3,13 m',
        ledtrad=r'Utgå från strålens högsta punkt och skriv \(y=3{,}2-a(x-1{,}5)^2\). Bestäm \(a\) med munstyckets punkt.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
