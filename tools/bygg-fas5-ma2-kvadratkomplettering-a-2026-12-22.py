r"""Kvalitetslyft fas 5, Ma2c: kvadratkomplettering, första delen 2.19–2.755 (22 uppgifter, 2026-12-22).

Hälften av facit hade steg utan rubrik och slutade mitt i en mening (”För att få konstanttermen 13 behöver vi lägga
till 4:” utan uträkning i 2.376 och 2.449), och 2.71, 2.88 och 2.195 hade inga steg alls. Fyra uppgifter hade samma
facit med den allmänna regeln och en enda lång rad. Nu börjar varje facit med en rubrik som visar kvadreringsregeln
för just den uppgiftens halva \(x\)-koefficient (”\((x-3)^2=x^2-6x+9\)”), konstanten justeras i ett eget steg och
avslutas med en kontroll eller med vad formen visar (minsta värde, symmetrilinje). 2.19 och 2.376 har samma uttryck;
den ena kontrollerar genom att utveckla, den andra läser av minsta värdet. Delkorten i 2.718 har steg med rubriker.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvadratkomplettering-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvadratkomplettering'
MIN = r'En kvadrat är aldrig negativ: \((x-a)^2\ge0\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_2_19(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-3\): \((x-3)^2=x^2-6x+9\)', p(r'Kvadraten ger konstanten 9, men uttrycket har 13.')),
         li(r'Lägg till det som fattas: \(13-9=4\)', mt(r'x^2-6x+13=(x-3)^2+4')),
         li('Kontroll: utveckla svaret', mt(r'(x-3)^2+4=x^2-6x+9+4'), mt(r'=x^2-6x+13'))],
        r'\(x^2-6x+13=(x-3)^2+4\).')


def u_2_44(g):
    return en(
        [li(r'Kvadratkomplettera: \((x-3)^2=x^2-6x+9\)', mt(r'x^2-6x+k=(x-3)^2-9+k')),
         li(r'Ekvationen blir \((x-3)^2=9-k\)', p(r'\((x-3)^2=c\) har två lösningar om \(c\gt0\), en om \(c=0\) och ingen om \(c\lt0\).')),
         li('Exakt en lösning när högerledet är 0', *rader(r'9-k=0', r'k=9'),
            p(r'Då blir ekvationen \((x-3)^2=0\) med bara lösningen \(x=3\).'))],
        r'\(k=9\).')


def u_2_71(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 2: \((x+2)^2=x^2+4x+4\)', p('Kvadraten ger konstanten 4, men uttrycket har 1.')),
         li(r'Dra bort det som är för mycket: \(4-1=3\)', mt(r'x^2+4x+1=(x+2)^2-3'))],
        r'\((x+2)^2-3\).')


def u_2_84(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 3: \((x+3)^2=x^2+6x+9\)', mt(r'f(x)=(x+3)^2-9+14'), mt(r'f(x)=(x+3)^2+5')),
         li(r'En kvadrat är aldrig negativ: \((x+3)^2\ge0\)', p(r'Kvadraten är 0 när \(x=-3\). Då är \(f(-3)=0+5=5\).'))],
        r'Det minsta värdet är 5 och fås vid \(x=-3\).')


def u_2_88(g):
    a = [li(r'Bryt ut 2 ur termerna med \(x\)', mt(r'f(x)=2(x^2-4x)+3')),
         li(r'Kvadratkomplettera parentesen: \(x^2-4x=(x-2)^2-4\)', mt(r'f(x)=2\big((x-2)^2-4\big)+3')),
         li('Multiplicera in 2 och samla konstanterna', mt(r'f(x)=2(x-2)^2-8+3'), mt(r'f(x)=2(x-2)^2-5'))]
    b = [li(r'Kvadraten \((x-2)^2\) är 0 när \(x=2\)', p(r'Den får samma värde lika långt till vänster och till höger om \(x=2\).')),
         li(r'Symmetrilinjen går genom \(x=2\)', mt(r'x=2'))]
    return delf(g, (a, r'\(f(x)=2(x-2)^2-5\).', r'Bryt ut 2 ur \(2x^2-8x\). Kvadratkomplettera sedan \(x^2-4x\).'),
                (b, r'\(x=2\).'))


def u_2_190(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 3: \((x+3)^2=x^2+6x+9\)', mt(r'x^2+6x=(x+3)^2-9')),
         li('Lägg till konstanten 2', mt(r'x^2+6x+2=(x+3)^2-9+2'), mt(r'=(x+3)^2-7')),
         li(r'Kontroll med \(x=0\)', mt(r'0+0+2=2'), mt(r'3^2-7=2'))],
        r'\((x+3)^2-7\)')


def u_2_193(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-4\): \((x-4)^2=x^2-8x+16\)', mt(r'x^2-8x+3=(x-4)^2-16+3'), mt(r'=(x-4)^2-13')),
         li(r'Ekvationen blir \((x-4)^2=13\)', mt(r'(x-4)^2-13=0'), mt(r'(x-4)^2=13')),
         li(r'Kvadratrotsmetoden: \(x-4=\pm\sqrt{13}\)', mt(r'x=4+\sqrt{13}'), mt(r'x=4-\sqrt{13}'))],
        r'\(x=4\pm\sqrt{13}\).')


def u_2_194(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 5: \((x+5)^2=x^2+10x+25\)', p('Kvadraten ger konstanten 25, men uttrycket har 21.')),
         li(r'Dra bort det som är för mycket: \(25-21=4\)', mt(r'x^2+10x+21=(x+5)^2-4')),
         li(r'Kontroll med \(x=-5\)', mt(r'25-50+21=-4'), mt(r'0^2-4=-4'))],
        r'\(x^2+10x+21=(x+5)^2-4\).')


def u_2_195(g):
    a = [li(r'Halva \(x\)-koefficienten är 3: \((x+3)^2=x^2+6x+9\)', mt(r'f(x)=(x+3)^2-9-2')),
         li('Samla konstanterna', mt(r'f(x)=(x+3)^2-11'))]
    b = [li(r'En kvadrat är aldrig negativ: \((x+3)^2\ge0\)', p(r'Kvadraten är 0 när \(x=-3\).')),
         li(r'Minsta värdet fås när \(x=-3\)', mt(r'f(-3)=0-11=-11'))]
    return delf(g, (a, r'\(f(x)=(x+3)^2-11\).', r'Vad blir \((x+3)^2\) utvecklat? Justera sedan konstanten så att den blir \(-2\).'),
                (b, r'Det minsta värdet är \(-11\).'))


def u_2_237(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-5\): \((x-5)^2=x^2-10x+25\)', mt(r'x^2-10x=(x-5)^2-25')),
         li('Lägg till konstanten 22', mt(r'x^2-10x+22'), mt(r'=(x-5)^2-25+22'), mt(r'=(x-5)^2-3')),
         li(r'Kontroll med \(x=5\)', mt(r'25-50+22=-3'), mt(r'0^2-3=-3'))],
        r'\((x-5)^2-3\)')


def u_2_271(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 2: \((x+2)^2=x^2+4x+4\)', mt(r'x^2+4x+k=(x+2)^2+k-4')),
         li(r'En kvadrat är aldrig negativ: \((x+2)^2\ge0\)', p(r'Minsta värdet fås när \(x=-2\) och är \(k-4\).')),
         li('Minsta värdet ska vara 7', *rader(r'k-4=7', r'k=11'))],
        r'\(k=11\).')


def u_2_375(g):
    return en(
        [li(r'Kvadratkomplettera med halva \(x\)-koefficienten \(\frac{a}{2}\)',
            mt(r'x^2+ax+16'), mt(r'=\left(x+\frac{a}{2}\right)^2+16-\frac{a^2}{4}')),
         li(r'Minsta värdet \(16-\frac{a^2}{4}\) ska vara 7', mt(r'16-\frac{a^2}{4}=7'), mt(r'\frac{a^2}{4}=9'), mt(r'a^2=36')),
         li(r'Kvadratrotsmetoden ger två kandidater', mt(r'a=6'), mt(r'a=-6')),
         li(r'Minimipunktens \(x\)-koordinat \(-\frac{a}{2}\) ska vara positiv', p(r'Det kräver \(a\lt0\), så \(a=-6\). Då är minimipunkten \((3,\ 7)\).'))],
        r'\(a=-6\)')


def u_2_376(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-3\), så kvadraten är \((x-3)^2\)', mt(r'(x-3)^2=x^2-6x+9')),
         li(r'Konstanten ska vara 13: lägg till \(13-9=4\)', mt(r'x^2-6x+13=(x-3)^2+4')),
         li(r'Formen visar minsta värdet 4 vid \(x=3\)', mt(r'3^2-6\cdot3+13=4'))],
        r'\(x^2-6x+13=(x-3)^2+4\).')


def u_2_377(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-4\): \((x-4)^2=x^2-8x+16\)', mt(r'x^2-8x+k=(x-4)^2-16+k')),
         li(r'En kvadrat är aldrig negativ: \((x-4)^2\ge0\)', p(r'Funktionens minsta värde är \(k-16\), när \(x=4\).')),
         li(r'Minsta värdet ska vara \(-3\)', *rader(r'k-16=-3', r'k=13'))],
        r'\(k=13\).')


def u_2_448(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är \(-3\): \((x-3)^2=x^2-6x+9\)', mt(r'x^2-6x+k=(x-3)^2+k-9')),
         li(r'En kvadrat är aldrig negativ: \((x-3)^2\ge0\)', p(r'Uttryckets minsta värde är \(k-9\), när \(x=3\).')),
         li('Det minsta värdet ska vara minst 2', *rader(r'k-9\ge2', r'k\ge11'), p(r'Det minsta möjliga \(k\) är 11.'))],
        r'Det minsta möjliga värdet är \(k=11\).')


def u_2_449(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 4: \((x+4)^2=x^2+8x+16\)', p('Kvadraten ger konstanten 16, men uttrycket har 19.')),
         li(r'Lägg till det som fattas: \(19-16=3\)', mt(r'x^2+8x+19=(x+4)^2+3')),
         li(r'Kontroll med \(x=-4\)', mt(r'16-32+19=3'), mt(r'0^2+3=3'))],
        r'\(x^2+8x+19=(x+4)^2+3\).')


def u_2_546(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 2: \((x+2)^2=x^2+4x+4\)', mt(r'x^2+4x=(x+2)^2-4')),
         li('Lägg till konstanten 1', mt(r'x^2+4x+1=(x+2)^2-4+1'), mt(r'=(x+2)^2-3')),
         li(r'Kontroll med \(x=1\)', mt(r'1+4+1=6'), mt(r'3^2-3=6'))],
        r'\((x+2)^2-3\)')


def u_2_584(g):
    return en(
        [li(r'Halva \(x\)-koefficienten är 3: \((x+3)^2=x^2+6x+9\)', mt(r'x^2+6x=(x+3)^2-9')),
         li('Lägg till konstanten 10', mt(r'x^2+6x+10=(x+3)^2-9+10'), mt(r'=(x+3)^2+1')),
         li(r'Kontroll med \(x=-3\)', mt(r'9-18+10=1'), mt(r'0^2+1=1'))],
        r'\((x+3)^2+1\)')


def u_2_585(g):
    return en(
        [li(MIN.replace('x-a', 'x-4'), p(r'Kvadraten är 0 när \(x=4\) och positiv för alla andra \(x\).')),
         li(r'Minsta värdet fås när \(x=4\)', mt(r'f(4)=0+2=2'))],
        '2')


def u_2_718(g):
    a = [li(r'Skillnaden mellan linjen och kurvan: \(d(x)=(-2x+k)-(9-x^2)\)', mt(r'd(x)=x^2-2x+k-9')),
         li(r'Kvadratkomplettera: \((x-1)^2=x^2-2x+1\)', mt(r'd(x)=(x-1)^2+k-10')),
         li(r'Minsta skillnaden är \(k-10\), vid \(x=1\)', p(r'\(x=1\) ligger i intervallet. Linjen ligger ovanför eller på kurvan överallt om \(k-10\ge0\).'),
            mt(r'k\ge10')),
         li(r'Beröringspunkten när \(k=10\)', mt(r'y=9-1^2=8'), p(r'Linjen nuddar kurvan i \((1,\ 8)\).'))]
    b = [li(r'Jasmins två punkter med \(k=6\)', p(r'Vid \(x=\pm3\) är kurvans höjd 0, och linjen har höjderna 12 och 0. Där är linjen inte under kurvan.')),
         li(r'Skillnaden med \(k=6\): \(d(x)=(x-1)^2-4\)', p(r'Skillnaden är minst vid \(x=1\):'), mt(r'd(1)=0-4=-4')),
         li('Ändpunkterna säger inget om resten av intervallet',
            p(r'Mellan ändpunkterna kan linjen ligga under kurvan. Vid \(x=1\) ligger den 4 cm under.'))]
    return delf(g, (a, r'\(k=10\), och linjen nuddar kurvan i \((1,\ 8)\).',
                    r'Skriv skillnaden mellan linjens höjd och kurvans höjd och kvadratkomplettera den.'),
                (b, 'Linjen ligger som mest 4 cm under kurvan.',
                    r'Kvadratkomplettera skillnaden mellan linjen och kurvan när \(k=6\). Var är den minst?'))


def u_2_733(g):
    return en(
        [li(r'Kvadratkomplettera i \(x\): \((x-2)^2=x^2-4x+4\)', mt(r'x^2-4x=(x-2)^2-4')),
         li(r'Kvadratkomplettera i \(y\): \((y+3)^2=y^2+6y+9\)', mt(r'y^2+6y=(y+3)^2-9')),
         li('Sätt ihop och samla konstanterna', mt(r'(x-2)^2+(y+3)^2-4-9+20'), mt(r'=(x-2)^2+(y+3)^2+7')),
         li('Båda kvadraterna är minst 0', p(r'De är 0 samtidigt när \(x=2\) och \(y=-3\). Då är uttryckets värde 7.'))],
        r'Minsta värdet är 7, för \(x=2\) och \(y=-3\).')


def u_2_755(g):
    return en(
        [li(r'Kvadratkomplettera i \(x\): \((x-3)^2=x^2-6x+9\)', mt(r'x^2-6x=(x-3)^2-9')),
         li(r'Bryt ut 2 i \(y\)-delen: \((y+2)^2=y^2+4y+4\)', mt(r'2y^2+8y=2(y^2+4y)'), mt(r'=2(y+2)^2-8')),
         li('Sätt ihop och samla konstanterna', mt(r'(x-3)^2+2(y+2)^2-9-8+20'), mt(r'=(x-3)^2+2(y+2)^2+3')),
         li('Båda kvadraterna är minst 0', p(r'De är 0 samtidigt när \(x=3\) och \(y=-2\). Då är uttryckets värde 3.'))],
        r'Minsta värdet är 3, när \(x=3\) och \(y=-2\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
