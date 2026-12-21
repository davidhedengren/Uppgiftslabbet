r"""Kvalitetslyft fas 5, Ma2c: additionsmetoden, andra delen 1.918–1.935 (18 uppgifter, 2026-12-21).

Nästan alla facit hade samma två mallrubriker (”Additionsmetoden: addera ekvationerna så att en variabel försvinner”
och ”Sätt in värdet i en av ekvationerna”) och ⇒-kedjor, och några var rader utan rubrik. Nu säger rubriken vilka
termer som tar ut varandra och i vilken ekvation värdet sätts in, och varje förenkling står på egen rad. Svaren är
oförändrade.

Kör: python3 tools/bygg-fas5-ma2-additionsmetoden-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'additionsmetoden'
ADD = 'Additionsmetoden'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def u_1_918(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra',
            *rader(r'(x+y)+(x-y)=10+2', r'2x=12', r'x=6')),
         li(r'Sätt in \(x=6\) i \(x+y=10\)', *rader(r'6+y=10', r'y=4'))],
        xy(6, 4), r'Vad händer med \(y\) om du adderar ekvationerna?')


def u_1_919(g):
    return en(
        [li('Addera vänsterleden för sig och högerleden för sig', mt(r'(3x+y)+(2x-y)=11+4')),
         li(r'\(y\) och \(-y\) tar ut varandra', mt(r'5x=15'))],
        r'\(5x=15\)')


def u_1_920(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'3x=9', r'x=3')),
         li(r'Sätt in \(x=3\) i \(x-y=1\)', *rader(r'3-y=1', r'y=2')),
         li(r'Kontroll i \(2x+y=8\)', mt(r'2\cdot3+2=8'))],
        xy(3, 2))


def u_1_921(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(x\) och \(-x\) ut varandra', *rader(r'5y=10', r'y=2')),
         li(r'Sätt in \(y=2\) i \(x+2y=9\)', *rader(r'x+4=9', r'x=5')),
         li(r'Kontroll i \(-x+3y=1\)', mt(r'-5+3\cdot2=1'))],
        xy(5, 2))


def u_1_922(g):
    return en(
        [li(r'Båda ekvationerna har \(+y\): subtrahera den nedre från den övre', *rader(r'(3x+y)-(x+y)=14-6',
                                                                                      r'2x=8', r'x=4')),
         li(r'Sätt in \(x=4\) i \(x+y=6\)', *rader(r'4+y=6', r'y=2'))],
        xy(4, 2))


def u_1_923(g):
    return en(
        [li(r'Den första ekvationen ska få \(-2x\), som tar ut \(2x\)',
            p(r'Den första ekvationen har \(x\). För att få \(-2x\) multipliceras den med \(-2\):'),
            mt(r'-2x-2y=-10')),
         li(r'Addera \(-2x-2y=-10\) och \(2x+3y=12\)', mt(r'y=2'),
            p(r'\(x\)-termerna tar ut varandra, och bara \(y\) blir kvar.'))],
        r'\(-2\)')


def u_1_924(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(2x\) och \(-2x\) ut varandra', *rader(r'4y=16', r'y=4')),
         li(r'Sätt in \(y=4\) i \(2x+3y=12\)', *rader(r'2x+12=12', r'2x=0', r'x=0')),
         li(r'Kontroll i \(-2x+y=4\)', mt(r'-2\cdot0+4=4'))],
        xy(0, 4))


def u_1_925(g):
    return en(
        [li(r'Sätt in \(x=3\) i \(x+y=8\)', *rader(r'3+y=8', r'y=5')),
         li(r'Kontroll i \(x-y=-2\)', mt(r'3-5=-2'))],
        r'\(y=5\)')


def u_1_926(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'6x=18', r'x=3')),
         li(r'Sätt in \(x=3\) i \(4x+y=13\)', *rader(r'12+y=13', r'y=1')),
         li(r'Kontroll i \(2x-y=5\)', mt(r'2\cdot3-1=5'))],
        xy(3, 1))


def u_1_927(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(b\) och \(-b\) ut varandra', *rader(r'2a=18', r'a=9')),
         li(r'Sätt in \(a=9\) i \(a+b=15\)', *rader(r'9+b=15', r'b=6'))],
        r'\(a=9\) och \(b=6\)')


def u_1_928(g):
    return en(
        [li('Subtrahera vänsterleden för sig och högerleden för sig', mt(r'(5x+2y)-(3x+2y)=16-12')),
         li(r'\(2y-2y=0\), så \(y\) försvinner', mt(r'2x=4'))],
        r'\(2x=4\)')


def u_1_929(g):
    return en(
        [li(r'Skärningspunkten uppfyller båda ekvationerna: addera dem', p(r'\(-y\) och \(y\) tar ut varandra.'),
            *rader(r'4x=12', r'x=3')),
         li(r'Sätt in \(x=3\) i \(x+y=7\)', *rader(r'3+y=7', r'y=4')),
         li(r'Kontroll i \(3x-y=5\)', mt(r'3\cdot3-4=5'))],
        r'\((3,\ 4)\)')


def u_1_930(g):
    return en(
        [li(r'\(y\)-termerna ska bli motsatta tal',
            p(r'Den andra ekvationen har \(-2y\), så den första behöver \(+2y\).')),
         li(r'Multiplicera \(2x+y=7\) med 2', mt(r'4x+2y=14'),
            p(r'Vid addition tar \(2y\) och \(-2y\) ut varandra.'))],
        '2', r'Hur stor ska \(y\)-termen bli för att ta ut \(-2y\)?')


def u_1_931(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(3y\) och \(-3y\) ut varandra', *rader(r'2x=11+(-1)',
                                                                                         r'2x=10', r'x=5')),
         li(r'Sätt in \(x=5\) i \(x+3y=11\)', *rader(r'5+3y=11', r'3y=6', r'y=2')),
         li(r'Kontroll i \(x-3y=-1\)', mt(r'5-3\cdot2=-1'))],
        xy(5, 2))


def u_1_932(g):
    return en(
        [li('Addera vänsterleden och högerleden var för sig', *rader(r'(2x+y)+(x-y)=7+2', r'3x=9')),
         li(r'Jämför med Ebbas rad \(3x=5\)',
            p(r'Vänsterledet \(3x\) är rätt. Ebba har räknat fel på högerledet, som ska bli \(7+2=9\).'))],
        r'Högerleden ska också adderas: \(7+2=9\), så det ska stå \(3x=9\).')


def u_1_933(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(-x\) och \(x\) ut varandra', *rader(r'2y=8', r'y=4')),
         li(r'Sätt in \(y=4\) i \(x+y=7\)', *rader(r'x+4=7', r'x=3')),
         li(r'Kontroll i \(-x+y=1\)', mt(r'-3+4=1'))],
        xy(3, 4))


def u_1_934(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'12x=36', r'x=3')),
         li(r'Sätt in \(x=3\) i \(6x+y=20\)', *rader(r'18+y=20', r'y=2')),
         li(r'Kontroll i \(6x-y=16\)', mt(r'18-2=16'))],
        xy(3, 2))


def u_1_935(g):
    return en(
        [li(rf'{ADD}: addera ekvationerna, så tar \(y\) och \(-y\) ut varandra', *rader(r'2x=6', r'x=3')),
         li(r'Sätt in \(x=3\) i \(x+y=0\)', *rader(r'3+y=0', r'y=-3')),
         li(r'Kontroll i \(x-y=6\)', mt(r'3-(-3)=6'))],
        xy(3, -3))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
