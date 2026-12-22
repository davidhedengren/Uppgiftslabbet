r"""Kvalitetslyft fas 5, Ma2c: fran_graf_till_formel, första delen 2.07–2.325 (14 uppgifter, 2026-12-22).

Facit var två eller tre stycken utan rubriker, med ⇒ på samma rad som insättningen, ”Alltså” och ”x²” som vanlig text.
Nu har varje facit steg med rubriker som säger vilken form man väljer och varför, en räkning per rad och en kontroll
när den tillför något. Kraven i de äldre testerna står kvar: delkorten i 2.259 börjar med ”Funktionen är”, och figuren
i 2.259 har kvar sina prickar. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-fran-graf-till-formel-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'fran_graf_till_formel'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def topp(punkt, form):
    return li(rf'Extrempunkten \({punkt}\) ger \(f(x)={form}\)',
              p(r'I den formen syns extrempunkten direkt, och bara \(a\) är okänt.'))


def u_2_07(g):
    return en(
        [topp(r'(2,\ 5)', r'a(x-2)^2+5'),
         li(r'Bestäm \(a\) med punkten \((0,\ -3)\)', mt(r'a(0-2)^2+5=-3'), mt(r'4a=-8'), mt(r'a=-2')),
         li(r'Utveckla med kvadreringsregeln: \((x-2)^2=x^2-4x+4\)', mt(r'f(x)=-2(x^2-4x+4)+5'), mt(r'=-2x^2+8x-8+5'),
            mt(r'=-2x^2+8x-3'))],
        r'\(f(x)=-2(x-2)^2+5=-2x^2+8x-3\)')


def u_2_23(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-2)(x-6)')),
         li(r'Bestäm \(a\) med \(f(0)=12\)', mt(r'a\cdot(-2)\cdot(-6)=12'), mt(r'12a=12'), mt(r'a=1'))],
        r'\(f(x)=(x-2)(x-6)\)')


def u_2_47(g):
    return en(
        [topp(r'(-3,\ 9)', r'a(x+3)^2+9'),
         li(r'Nollstället \(x=0\) ger \(f(0)=0\)', mt(r'a(0+3)^2+9=0'), mt(r'9a=-9'), mt(r'a=-1'),
            p(r'\(a\lt0\) stämmer med att \((-3,\ 9)\) är en maximipunkt.'))],
        r'\(f(x)=-(x+3)^2+9\)')


def u_2_64(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-1)(x-5)')),
         li(r'Bestäm \(a\) med punkten \((0,\ 10)\)', mt(r'a\cdot(-1)\cdot(-5)=10'), mt(r'5a=10'), mt(r'a=2')),
         li('Multiplicera ut', mt(r'2(x-1)(x-5)=2(x^2-6x+5)'), mt(r'=2x^2-12x+10'))],
        r'\(f(x)=2(x-1)(x-5)=2x^2-12x+10\)')


def u_2_87(g):
    return en(
        [topp(r'(3,\ -2)', r'a(x-3)^2-2'),
         li(r'Bestäm \(a\) med punkten \((1,\ 6)\)', mt(r'a(1-3)^2-2=6'), mt(r'4a=8'), mt(r'a=2'),
            p(r'\(a\gt0\) stämmer med att \((3,\ -2)\) är en minimipunkt.'))],
        r'\(f(x)=2(x-3)^2-2\)')


def u_2_105(g):
    return en(
        [li(r'Nollställena: där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln när \(x=-1\) och \(x=4\).')),
         li(FAKT, mt(r'f(x)=a(x+1)(x-4)')),
         li(r'Läs av \(f(0)=-4\) och bestäm \(a\)', mt(r'a\cdot1\cdot(-4)=-4'), mt(r'-4a=-4'), mt(r'a=1'))],
        r'\(f(x)=(x+1)(x-4)\)',
        ledtrad=r'Läs av nollställena och skriv faktorformen. Använd sedan skärningen med \(y\)-axeln för att bestämma '
                r'faktorn framför parenteserna.')


def u_2_149(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-1)(x-5)')),
         li(r'Bestäm \(a\) med punkten \((3,\ -8)\)', mt(r'a\cdot2\cdot(-2)=-8'), mt(r'-4a=-8'), mt(r'a=2')),
         li(r'\(x=3\) ligger mitt mellan nollställena', p(r'Punkten \((3,\ -8)\) är därför parabelns minimipunkt.'))],
        r'\(f(x)=2(x-1)(x-5)\)')


def u_2_150(g):
    return en(
        [li(r'Ett enda nollställe: \(x=3\) är en dubbelrot', p(r'Parabeln nuddar \(x\)-axeln där, så faktorn \((x-3)\) '
                                                               'finns två gånger.'), mt(r'f(x)=a(x-3)^2')),
         li(r'Bestäm \(a\) med punkten \((0,\ 18)\)', mt(r'a(0-3)^2=18'), mt(r'9a=18'), mt(r'a=2'))],
        r'\(f(x)=2(x-3)^2\)')


def u_2_158(g):
    return en(
        [li(r'Symmetrilinjen mitt mellan \(r\) och \(r+6\)', mt(r'\frac{r+(r+6)}{2}=5'), mt(r'r+3=5'), mt(r'r=2'),
            p('Nollställena är 2 och 8.')),
         li(FAKT, mt(r'f(x)=a(x-2)(x-8)')),
         li(r'Bestäm \(a\) med punkten \((0,\ 20)\)', mt(r'a\cdot(-2)\cdot(-8)=20'), mt(r'16a=20'), mt(r'a=\frac{5}{4}'))],
        r'\(f(x)=\frac54(x-2)(x-8)\)')


def u_2_167(g):
    return en(
        [li(r'Nollställena \(-1\) och 5 ger faktorerna \((x+1)\) och \((x-5)\)', mt(r'f(x)=a(x+1)(x-5)')),
         li(r'Koefficienten för \(x^2\) är \(a\)', p(r'När parenteserna multipliceras blir \(x^2\)-termen \(a\cdot x^2\). '
                                                     r'Den ska vara 1, så \(a=1\).'))],
        r'\(f(x)=(x+1)(x-5)\)')


def u_2_259(g):
    a = [li(FAKT, mt(r'f(x)=a(x-1)(x-6)')),
         li(r'Bestäm \(a\) med punkten \((0,\ -6)\)', mt(r'a\cdot(-1)\cdot(-6)=-6'), mt(r'6a=-6'), mt(r'a=-1'))]
    b = [li(r'Symmetrilinjen mitt mellan nollställena 1 och 6', mt(r'x=\frac{1+6}{2}=3{,}5')),
         li(r'Största värdet \(f(3{,}5)\)', p(r'Koefficienten för \(x^2\) är negativ, så toppen ger det största värdet.'),
            mt(r'f(3{,}5)=-(2{,}5)\cdot(-2{,}5)'), mt(r'=6{,}25'))]
    return dict(delf(g, (a, r'\(f(x)=-(x-1)(x-6)\)'), (b, 'Det största värdet är 6,25.')),
                ledtrad=p(r'Nollställena ger faktorformen. Punkten på \(y\)-axeln bestämmer faktorn framför '
                          r'parenteserna. Symmetrilinjen ligger mitt emellan nollställena.'))


def u_2_274(g):
    return en(
        [topp(r'(-2,\ 6)', r'a(x+2)^2+6'),
         li(r'Bestäm \(a\) med punkten \((0,\ -2)\)', mt(r'a(0+2)^2+6=-2'), mt(r'4a=-8'), mt(r'a=-2'))],
        r'\(f(x)=-2(x+2)^2+6\)')


def u_2_324(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från \(x=2\)', p(r'\(-1\) ligger 3 steg till vänster om 2.'),
            mt(r'x=2+3=5')),
         li(FAKT, mt(r'f(x)=a(x+1)(x-5)')),
         li(r'Bestäm \(a\) med punkten \((0,\ -6)\)', mt(r'a\cdot1\cdot(-5)=-6'), mt(r'-5a=-6'), mt(r'a=\frac{6}{5}'))],
        r'\(f(x)=\frac65(x+1)(x-5)\)')


def u_2_325(g):
    return en(
        [topp(r'(3,\ -8)', r'a(x-3)^2-8'),
         li(r'Nollstället \(x=1\) ger \(f(1)=0\)', mt(r'a(1-3)^2-8=0'), mt(r'4a=8'), mt(r'a=2')),
         li(r'Kontroll med nollstället \(x=5\)', mt(r'2(5-3)^2-8=0'))],
        r'\(f(x)=2(x-3)^2-8\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
