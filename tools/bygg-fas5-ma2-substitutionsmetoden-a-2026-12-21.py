r"""Kvalitetslyft fas 5, Ma2c: substitutionsmetoden, första delen 1.26–1.341 (27 uppgifter, 2026-12-21).

Facit hade en gemensam mall i löpande text (”Den första ekvationen ger … Sätt in det uttrycket i den andra
ekvationen. Efter insättning och förenkling fås \(3y-9=0\)”), utan steglista och ofta utan själva insättningen.
Nu är facit steglistor där rubriken säger vilket uttryck som sätts in var, insättningen och varje förenkling står
med, och en kontroll avslutar. ⇒-kedjor och \Leftrightarrow-kedjor är delade. Ledtrådar har formler som matematik,
och 1.153 säger ”Elias” i stället för ”eleven”. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-substitutionsmetoden-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'substitutionsmetoden'
SUB = 'Substitutionsmetoden'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def xy(x, y):
    return rf'\(x={x}\) och \(y={y}\)'


def u_1_26(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=2y-3\) i \(x+4y=15\)', *rader(r'(2y-3)+4y=15', r'6y-3=15', r'6y=18', r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=2y-3\)', mt(r'x=2\cdot3-3=3')),
         li(r'Kontroll i \(x+4y=15\)', mt(r'3+4\cdot3=15'))],
        xy(3, 3), r'Den första ekvationen säger vad \(x\) är. Sätt in det uttrycket i stället för \(x\) i den andra.')


def u_1_60(g):
    return en(
        [li(r'Punkten \((2,\ 4)\) ligger på linjen \(y=ax+2\)', *rader(r'4=2a+2', r'2a=2',
                                                                                             r'a=1')),
         li(r'Skriv båda linjerna på formen \(y=kx+m\)', p(r'Den första linjen är \(y=x+2\).'),
            *rader(r'x+2y=10', r'2y=-x+10', r'y=-0{,}5x+5')),
         li(r'Linjerna har olika riktningskoefficienter och skär varandra i en enda punkt',
            p(r'Riktningskoefficienterna är 1 och \(-0{,}5\). Två räta linjer med olika lutning skär varandra i exakt en punkt. Den punkten är \((2,\ 4)\), så '
              r'systemet har ingen annan lösning.'))],
        r'\(a=1\). Nej, systemet har ingen annan lösning, eftersom linjerna har olika riktningskoefficienter.')


def u_1_109(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=y+4\) i \(2x+y=17\)', *rader(r'2(y+4)+y=17', r'2y+8+y=17', r'3y=9', r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=y+4\)', mt(r'x=3+4=7')),
         li(r'Kontroll i \(2x+y=17\)', mt(r'2\cdot7+3=17'))],
        xy(7, 3))


def u_1_151(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=\frac32x-4\) i \(2x+y=10\)', *rader(r'2x+\frac32x-4=10', r'\frac72x=14',
                                                                      r'x=14\cdot\frac27=4')),
         li(r'Sätt in \(x=4\) i \(y=\frac32x-4\)', mt(r'y=\frac32\cdot4-4=6-4=2')),
         li(r'Kontroll i \(2x+y=10\)', mt(r'2\cdot4+2=10'))],
        xy(4, 2))


def u_1_152(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=y+5\) i \(2x+y=19\)', *rader(r'2(y+5)+y=19', r'3y+10=19', r'3y=9', r'y=3')),
         li(r'Sätt in \(y=3\) i \(x=y+5\)', mt(r'x=3+5=8')),
         li(r'Kontroll i \(2x+y=19\)', mt(r'2\cdot8+3=19'))],
        xy(8, 3))


def u_1_153(g):
    return en(
        [li(rf'{SUB}: hela uttrycket \(2x-4\) ska stå i stället för \(y\)', *rader(r'3x+(2x-4)=11', r'3x+2x-4=11')),
         li(r'När \(-4\) flyttas till högerledet byter den tecken', mt(r'3x+2x=11+4'),
            p(r'Elias skrev \(11-4\), alltså utan att byta tecken på \(-4\).')),
         li(r'Samla \(x\)-termerna och dela med 5', *rader(r'5x=15', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x-4\)', mt(r'y=2\cdot3-4=2')),
         li(r'Kontroll i \(3x+y=11\)', mt(r'3\cdot3+2=11'))],
        r'Elias flyttade \(-4\) till högerledet utan att byta tecken. Det ska stå \(3x+2x=11+4\). '
        r'Lösningen är \(x=3\) och \(y=2\).',
        r'När \(y\) ersätts ska hela uttrycket \(2x-4\) stå i stället för \(y\). Jämför sedan med Elias rad: vad '
        r'har hänt med \(-4\)?')


def u_1_154(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=2-y\) i \(4x+3y=11\)', *rader(r'4(2-y)+3y=11', r'8-4y+3y=11', r'8-y=11',
                                                                r'-y=3', r'y=-3')),
         li(r'Sätt in \(y=-3\) i \(x=2-y\)', mt(r'x=2-(-3)=5')),
         li(r'Kontroll i \(4x+3y=11\)', mt(r'4\cdot5+3\cdot(-3)=20-9=11'))],
        xy(5, -3))


def u_1_155(g):
    return en(
        [li(r'Sätt in \(x=3\) i \(x+y=8\), som inte innehåller \(a\)', *rader(r'3+y=8', r'y=5')),
         li(r'Sätt in \(x=3\) och \(y=5\) i \(y=2x+a\)', *rader(r'5=2\cdot3+a', r'5=6+a', r'a=-1'))],
        r'\(a=-1\) och \(y=5\)',
        r'Det givna \(x\)-värdet kan sättas in direkt i den ekvation som inte innehåller \(a\).')


def u_1_156(g):
    return en(
        [li(r'Lös ut \(y\) ur \(x+y=7\)', mt(r'y=7-x')),
         li(rf'{SUB}: sätt in \(y=7-x\) i \(2x-y=5\)', *rader(r'2x-(7-x)=5', r'2x-7+x=5', r'3x=12', r'x=4')),
         li(r'Sätt in \(x=4\) i \(y=7-x\)', mt(r'y=7-4=3')),
         li(r'Kontroll i \(2x-y=5\)', mt(r'2\cdot4-3=5'))],
        xy(4, 3))


def u_1_177(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=3y-2\) i \(x+y=14\)', *rader(r'(3y-2)+y=14', r'4y-2=14', r'4y=16', r'y=4')),
         li(r'Sätt in \(y=4\) i \(x=3y-2\)', mt(r'x=3\cdot4-2=10')),
         li(r'Kontroll i \(x+y=14\)', mt(r'10+4=14'))],
        xy(10, 4))


def u_1_178(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=2x+1\) i \(3x-y=9\), med parentes', *rader(r'3x-(2x+1)=9', r'3x-2x-1=9',
                                                                            r'x-1=9', r'x=10')),
         li(r'Sätt in \(x=10\) i \(y=2x+1\)', mt(r'y=2\cdot10+1=21')),
         li(r'Kontroll i \(3x-y=9\)', mt(r'3\cdot10-21=9'))],
        r'\(x=10\) och \(y=21\), alltså \((10,\ 21)\)')


def u_1_179(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=2x+1\) i \(3x+y=16\)', *rader(r'3x+2x+1=16', r'5x=15', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x+1\)', mt(r'y=2\cdot3+1=7')),
         li(r'Kontroll i \(3x+y=16\)', mt(r'3\cdot3+7=16'))],
        xy(3, 7))


def u_1_180(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=\frac12x+1\) i \(x-y=5\), med parentes',
            *rader(r'x-\left(\frac12x+1\right)=5', r'\frac12x-1=5', r'\frac12x=6', r'x=12')),
         li(r'Sätt in \(x=12\) i \(y=\frac12x+1\)', mt(r'y=\frac12\cdot12+1=7')),
         li(r'Kontroll i \(x-y=5\)', mt(r'12-7=5'))],
        xy(12, 7), r'Sätt \(\frac12x+1\) i stället för \(y\) och samla \(x\)-termerna.')


def u_1_181(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=2x+1\) i \(2y=4x+6\)', *rader(r'2(2x+1)=4x+6', r'4x+2=4x+6')),
         li(r'\(4x\) finns i båda leden och tar ut varandra', mt(r'2=6')),
         li(r'Likheten \(2=6\) är falsk för alla \(x\)',
            p(r'Inget \(x\) ger en sann likhet, så systemet saknar lösning. Den andra ekvationen är \(y=2x+3\), '
              r'så linjerna är parallella.'))],
        r'Systemet saknar lösning, eftersom substitutionen ger den falska likheten \(2=6\).',
        r'Sätt uttrycket för \(y\) i den andra ekvationen. Får du en sann likhet, en falsk likhet eller ett bestämt '
        r'\(x\)-värde?')


def u_1_182(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=4-y\) i \(3x+2y=7\)', *rader(r'3(4-y)+2y=7', r'12-3y+2y=7', r'12-y=7', r'y=5')),
         li(r'Sätt in \(y=5\) i \(x=4-y\)', mt(r'x=4-5=-1')),
         li(r'Kontroll i \(3x+2y=7\)', mt(r'3\cdot(-1)+2\cdot5=-3+10=7'))],
        xy(-1, 5), r'Sätt \(4-y\) i stället för \(x\). En lösning kan mycket väl ha ett negativt \(x\)-värde.')


def u_1_183(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=2x+4\) i \(x+y=13\)', *rader(r'x+2x+4=13', r'3x=9', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x+4\)', mt(r'y=2\cdot3+4=10')),
         li(r'Kontroll i \(x+y=13\)', mt(r'3+10=13'))],
        xy(3, 10))


def u_1_184(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=\frac12x+3\) i \(x+y=12\)', *rader(r'x+\frac12x+3=12', r'\frac32x=9',
                                                                     r'x=9\cdot\frac23=6')),
         li(r'Sätt in \(x=6\) i \(y=\frac12x+3\)', mt(r'y=\frac12\cdot6+3=6')),
         li(r'Kontroll i \(x+y=12\)', mt(r'6+6=12'))],
        xy(6, 6), r'Sätt \(\frac12x+3\) i stället för \(y\) och lös den nya ekvationen.')


def u_1_235(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=3-2x\) i \(5x-2y=11\)', *rader(r'5x-2(3-2x)=11', r'5x-6+4x=11', r'9x=17',
                                                                 r'x=\frac{17}{9}')),
         li(r'Sätt in \(x=\frac{17}{9}\) i \(y=3-2x\)', *rader(r'y=3-\frac{34}{9}', r'y=\frac{27}{9}-\frac{34}{9}',
                                                               r'y=-\frac79')),
         li(r'Kontroll i \(5x-2y=11\)',
            mt(r'\frac{85}{9}+\frac{14}{9}=\frac{99}{9}=11'))],
        r'\(x=\frac{17}{9}\) och \(y=-\frac79\)',
        r'Sätt uttrycket \(3-2x\) i stället för \(y\) i den andra ekvationen. Svaret blir ett bråk.')


def u_1_236(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=9-x\) i \(2x-y=3\), med parentes', *rader(r'2x-(9-x)=3', r'2x-9+x=3', r'3x=12',
                                                                            r'x=4')),
         li(r'Sätt in \(x=4\) i \(y=9-x\)', mt(r'y=9-4=5')),
         li(r'Kontroll i \(2x-y=3\)', mt(r'2\cdot4-5=3'))],
        xy(4, 5))


def u_1_273(g):
    return en(
        [li(rf'{SUB}: sätt in \(x=12-2y\) i \(3x+y=16\)', *rader(r'3(12-2y)+y=16', r'36-6y+y=16', r'36-5y=16',
                                                                 r'-5y=-20', r'y=4')),
         li(r'Sätt in \(y=4\) i \(x=12-2y\)', mt(r'x=12-2\cdot4=4')),
         li(r'Kontroll i \(3x+y=16\)', mt(r'3\cdot4+4=16'))],
        xy(4, 4))


def u_1_274(g):
    return en(
        [li(rf'{SUB}: sätt in \(y=2x+1\) i \(x+y=10\)', *rader(r'x+2x+1=10', r'3x=9', r'x=3')),
         li(r'Sätt in \(x=3\) i \(y=2x+1\)', mt(r'y=2\cdot3+1=7')),
         li(r'Kontroll i \(x+y=10\)', mt(r'3+7=10'))],
        xy(3, 7))


def u_1_318(g):
    return en(
        [li(r'Sätt in \(x=2\) i \(y=3x-1\)', mt(r'y=3\cdot2-1=5')),
         li(r'Sätt in \(x=2\) och \(y=5\) i \(2x+y=k\)', mt(r'k=2\cdot2+5=9'))],
        r'\(k=9\)', r'Bestäm först \(y\) med hjälp av den första ekvationen.')


def u_1_319(g):
    return en(
        [li(r'Minustecknet ska gälla hela uttrycket \(x+3\)',
            p(r'När \(y\) byts mot \(x+3\) i \(2x-y=1\) behövs en parentes:'), mt(r'2x-(x+3)=1'),
            p(r'Linnea skrev \(2x-x+3=1\). Där gäller minustecknet bara \(x\), och 3 får fel tecken.')),
         li(r'Ta bort parentesen: \(-(x+3)=-x-3\)', *rader(r'2x-x-3=1', r'x-3=1', r'x=4'),
            p(r'Då är \(y=4+3=7\).'))],
        r'Parentes saknas: det ska stå \(2x-(x+3)=1\).',
        r'Vad händer med tecknet framför 3 när hela \(y\) ska subtraheras?')


def u_1_320(g):
    return en(
        [li(rf'{SUB}: båda uttrycken är lika med \(y\)', mt(r'2x+3=2x+b')),
         li(r'\(2x\) finns i båda leden och tar ut varandra', mt(r'3=b')),
         li(r'Med \(b=3\) beskriver ekvationerna samma linje',
            p(r'Då gäller likheten för alla \(x\), och systemet har oändligt många lösningar. För andra värden på '
              r'\(b\) är linjerna parallella och har ingen gemensam punkt.'))],
        r'\(b=3\)', r'Sätt uttrycken för \(y\) lika. När blir likheten sann för alla \(x\)?')


def u_1_327(g):
    return en(
        [li(rf'{SUB}: sätt \(mx+2=2x+m\)', *rader(r'mx+2=2x+m', r'mx-2x=m-2', r'x(m-2)=m-2')),
         li(r'Dela med \(m-2\), som inte är 0 eftersom \(m\ne2\)', mt(r'x=1')),
         li(r'Sätt in \(x=1\) i \(y=mx+2\)', mt(r'y=m+2'), p(r'Skärningspunkten är \((1,\ m+2)\).')),
         li(r'\(x\)-koordinaten är alltid 1',
            p(r'\(y\)-värdet ändras med \(m\), men \(x\)-värdet är alltid 1. Alla skärningspunkter ligger därför på '
              r'den vertikala linjen \(x=1\).'))],
        r'\(x=1\)')


def u_1_328(g):
    return en(
        [li(rf'{SUB}: lös ut \(x\) ur \(x+ay=1\)', mt(r'x=1-ay')),
         li(r'Sätt in \(x=1-ay\) i \(ax+y=1\)', *rader(r'a(1-ay)+y=1', r'a-a^2y+y=1', r'y-a^2y=1-a',
                                                       r'y(1-a^2)=1-a')),
         li(r'Faktorisera \(1-a^2\) med konjugatregeln', *rader(r'1-a^2=(1-a)(1+a)', r'y(1-a)(1+a)=1-a')),
         li(r'Dela båda leden med \((1-a)(1+a)\)', p(r'Det går när \(a\ne1\) och \(a\ne-1\).'),
            *rader(r'y=\frac{1-a}{(1-a)(1+a)}', r'y=\frac{1}{1+a}')),
         li(r'Sätt in \(y=\frac{1}{1+a}\) i \(x=1-ay\)', *rader(r'x=1-\frac{a}{1+a}', r'x=\frac{1+a-a}{1+a}',
                                                                r'x=\frac{1}{1+a}')),
         li(r'Undantagen \(a=1\) och \(a=-1\)',
            p(r'Med \(a=1\) blir båda ekvationerna \(x+y=1\), så systemet har oändligt många lösningar.'),
            p(r'Med \(a=-1\) blir ekvationerna \(x-y=1\) och \(-x+y=1\). Addition ger \(0=2\), så systemet har '
              r'ingen lösning.'))],
        r'\(x=\dfrac{1}{1+a}\) och \(y=\dfrac{1}{1+a}\) när \(a\ne\pm1\)')


def u_1_341(g):
    return en(
        [li(rf'{SUB}: sätt parabelns uttryck lika med linjens', *rader(r'x^2-4x+7=2x+m', r'x^2-6x+7-m=0')),
         li(r'pq-formeln med \(p=-6\) och \(q=7-m\)', *rader(r'x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}',
                                                            r'x=3\pm\sqrt{9-(7-m)}', r'x=3\pm\sqrt{2+m}')),
         li('Exakt en lösning när uttrycket under rottecknet är 0', *rader(r'2+m=0', r'm=-2')),
         li(r'Med \(m=-2\) är \(x=3\): sätt in i \(y=2x-2\)', mt(r'y=2\cdot3-2=4')),
         li(r'Kontroll: \((3,\ 4)\) ligger också på parabeln', mt(r'3^2-4\cdot3+7=9-12+7=4'))],
        r'\(m=-2\), och den gemensamma punkten är \((3,\ 4)\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
