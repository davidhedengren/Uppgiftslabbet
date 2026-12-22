r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner, tredje delen 2.1159–2.1170 (12 uppgifter, 2026-12-22).

Korten hade rubriker men också ⇒-rader (2.1164, 2.1166, 2.1168, 2.1169, 2.1170), flera led i samma rad, rubriker med
semikolon och \(x\)-axeln, \(y\)-värdet och \(a\) som vanlig text. Nu har varje facit en räkning per rad och rubriker i
matematikläge. 2.1160 och 2.1163 förklarar svaret med ett räknat exempel, och 2.1168 och 2.1169 har en kontroll.
Ledtrådarna är oförändrade. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktioner-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1159(g):
    return en(
        [li(r'Sätt in \(x=-1\) med parentes', mt(r'f(-1)=(-1)^2-3\cdot(-1)+2')),
         li(r'\((-1)^2=1\) och \(-3\cdot(-1)=3\)', mt(r'f(-1)=1+3+2=6'))],
        '6')


def u_2_1160(g):
    return en(
        [li(r'Koefficienten för \(x^2\) är \(-2\)', p('Den är negativ. För stora positiva och negativa \\(x\\) blir '
                                                      '\\(-2x^2\\) mycket negativt, så grafen går nedåt åt båda hållen.')),
         li(r'Exempel: \(x=\pm10\)', mt(r'-2\cdot100+10+5=-185'), mt(r'-2\cdot100-10+5=-205'),
            p('Parabeln är nedåtvänd och har en högsta punkt.'))],
        'Nedåtvänd')


def u_2_1161(g):
    return en(
        [li(r'På \(y\)-axeln är \(x=0\)', mt(r'f(0)=3\cdot0^2-0-7'), mt(r'=-7'))],
        r'\(y=-7\)')


def u_2_1162(g):
    return en(
        [li(r'Grafen skär \(x\)-axeln där \((x-1)(x+6)=0\)', p('En produkt är 0 när någon av faktorerna är 0.')),
         li('Sätt varje faktor lika med 0', mt(r'x-1=0\ \text{ger}\ x=1'), mt(r'x+6=0\ \text{ger}\ x=-6'))],
        r'\(x=1\) eller \(x=-6\)')


def u_2_1163(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(y=x^2-1\)', mt(r'y=2^2-1=3')),
         li(r'Jämför med punktens \(y\)-koordinat 3', p('Värdena är lika, så punkten ligger på grafen.'))],
        'Ja')


def u_2_1164(g):
    return en(
        [li(r'Nollställen: \(2x^2-8=0\)', mt(r'2x^2=8'), mt(r'x^2=4')),
         li(r'\(x^2=4\) har två lösningar', mt(r'x=-2\ \text{eller}\ x=2'), p(r'Kontroll: \(2\cdot4-8=0\).'))],
        r'\(x=-2\) eller \(x=2\)')


def u_2_1165(g):
    return en(
        [li(r'Sätt \(x^2-4x=5\) och samla allt i ett led', mt(r'x^2-4x-5=0')),
         li(r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', p(r'Här är \(p=-4\) och \(q=-5\).'),
            mt(r'x=2\pm\sqrt{4+5}'), mt(r'x=2\pm3')),
         li(r'Kontroll med \(x=-1\)', mt(r'(-1)^2-4\cdot(-1)=1+4=5'))],
        r'\(x=5\) eller \(x=-1\)')


def u_2_1166(g):
    return en(
        [li(r'Punkten \((2,\ 13)\) ger \(f(2)=13\)', mt(r'a\cdot2^2-3=13'), mt(r'4a-3=13')),
         li(r'Lös ut \(a\)', mt(r'4a=16'), mt(r'a=4'))],
        r'\(a=4\)')


def u_2_1167(g):
    return en(
        [li(r'Nollställena 1 och 5 och \(a=-1\) ger faktorformen', mt(r'f(x)=-(x-1)(x-5)')),
         li('Multiplicera parenteserna', mt(r'(x-1)(x-5)=x^2-5x-x+5'), mt(r'=x^2-6x+5')),
         li(r'Byt tecken på varje term', mt(r'f(x)=-x^2+6x-5'))],
        r'\(f(x)=-x^2+6x-5\)')


def u_2_1168(g):
    return en(
        [li('Exakt ett nollställe: uttrycket under rottecknet i pq-formeln är 0',
            p(r'I \(x^2+kx+9=0\) är \(p=k\) och \(q=9\).'), mt(r'\left(\frac{k}{2}\right)^2-9=0')),
         li(r'Lös ut \(k\)', mt(r'\frac{k^2}{4}=9'), mt(r'k^2=36'), mt(r'k=-6\ \text{eller}\ k=6')),
         li(r'Kontroll med \(k=6\)', mt(r'x^2+6x+9=(x+3)^2'), p(r'Enda nollstället är \(x=-3\).'))],
        r'\(k=-6\) eller \(k=6\)')


def u_2_1169(g):
    return en(
        [li(r'Kvadratkomplettera: \((x-3)^2=x^2-6x+9\)', mt(r'f(x)=(x-3)^2-9+c')),
         li(r'\((x-3)^2\ge0\), så minsta värdet är \(c-9\)', p(r'Det antas när \(x=3\).')),
         li('Minsta värdet ska vara 2', mt(r'c-9=2'), mt(r'c=11'), p(r'Kontroll: \(f(3)=9-18+11=2\).'))],
        r'\(c=11\)')


def u_2_1170(g):
    return en(
        [li(r'\(f(0)\) ger konstanttermen \(c\)', mt(r'f(0)=0+0+c=3'), mt(r'c=3')),
         li(r'\(f(1)=0\) ger en ekvation för \(b\)', mt(r'1+b+3=0'), mt(r'b=-4')),
         li(r'Sätt in \(b=-4\) och \(c=3\)', mt(r'f(x)=x^2-4x+3'), p(r'Kontroll: \(f(1)=1-4+3=0\).'))],
        r'\(f(x)=x^2-4x+3\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
