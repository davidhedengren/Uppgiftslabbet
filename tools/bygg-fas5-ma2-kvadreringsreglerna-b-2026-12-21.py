r"""Kvalitetslyft fas 5, Ma2c: kvadreringsreglerna, andra delen 1.1015–1.1030 och 1.1101–1.1111 (27 uppgifter,
2026-12-21).

Facit hade ofta bara regeln och en lång rad med tre likhetstecken, några steg utan rubrik (1.1019, 1.1025, 1.1029)
och gathered-block, ⇒ och \qquad-par. Rubriker som ”Utveckla den första kvadraten”, ”Utveckla vänster led med
kvadreringsregeln” och ”Lös ut xy” sa inte vilken regel som används. Nu står regeln i rubriken med vad \(a\) och
\(b\) är (\(A\) och \(B\) när uppgiftens variabler heter \(a\) och \(b\)), dubbla produkten räknas ut på en egen rad,
och ekvationerna och konstanterna avslutas med en kontroll. Ledtrådarna som bara upprepade regeln (1.1015, 1.1016,
1.1017, 1.1023, 1.1027) säger nu vad \(a\) och \(b\) är eller vad som ska göras. Svaren är oförändrade. 1.1028
behåller \((a-b)^2=a^2-2ab+b^2\), som `felrapporter-kg-2026-12-01-1451.test.js` kräver.

Kör: python3 tools/bygg-fas5-ma2-kvadreringsreglerna-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvadreringsreglerna'
K1 = r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)'
K2 = r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
K1AB = r'Första kvadreringsregeln: \((A+B)^2=A^2+2AB+B^2\)'
K2AB = r'Andra kvadreringsregeln: \((A-B)^2=A^2-2AB+B^2\)'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_1015(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=3\)', mt(r'(x-3)^2=x^2-2\cdot x\cdot3+3^2')),
         li(r'Dubbla produkten är \(2\cdot x\cdot3=6x\)', mt(r'=x^2-6x+9'))],
        r'\(x^2-6x+9\)',
        r'Andra kvadreringsregeln med \(a=x\) och \(b=3\). Mittentermen får minustecken.')


def u_1_1016(g):
    return en(
        [li(K1 + r' med \(a=y\) och \(b=8\)', mt(r'(y+8)^2=y^2+2\cdot y\cdot8+8^2')),
         li(r'Dubbla produkten är \(16y\) och \(8^2=64\)', mt(r'=y^2+16y+64'))],
        r'\(y^2+16y+64\)',
        r'Första kvadreringsregeln med \(a=y\) och \(b=8\). Glöm inte dubbla produkten \(2\cdot y\cdot8\).')


def u_1_1017(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=7\)', mt(r'(x+7)(x-7)=x^2-7^2')),
         li(r'\(7^2=49\), och ingen mittenterm blir kvar', mt(r'=x^2-49'))],
        r'\(x^2-49\)',
        r'Parenteserna har samma termer, \(x\) och 7, men olika tecken. Kvadrera båda och sätt minus emellan.')


def u_1_1018(g):
    return en(
        [li(KONJ + r' med \(a=2x\) och \(b=3\)', mt(r'(2x+3)(2x-3)=(2x)^2-3^2')),
         li(r'\((2x)^2=4x^2\) och \(3^2=9\)', mt(r'=4x^2-9'))],
        r'\(4x^2-9\)')


def u_1_1019(g):
    return en(
        [li(r'Varje rektangel är \(x\) lång och 3 bred', mt(r'x\cdot3=3x')),
         li('De två rektanglarna tillsammans', mt(r'3x+3x=6x')),
         li(r'Därför är mittentermen i \((x+3)^2\) dubbla produkten \(6x\)', mt(r'(x+3)^2=x^2+6x+9'))],
        r'\(6x\)')


def u_1_1020(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=4\)', mt(r'(x+4)^2=x^2+2\cdot x\cdot4+4^2')),
         li(r'Dubbla produkten är \(8x\)', mt(r'=x^2+8x+16'),
            p(r'\(x^2+16\) saknar dubbla produkten, och \(x^2+4x+16\) har bara den enkla produkten \(4x\).'))],
        r'\(x^2+8x+16\)',
        r'Glöm inte dubbla produkten \(2\cdot x\cdot4\).')


def u_1_1021(g):
    return en(
        [li(K1 + r' med \(a=30\) och \(b=1\)', mt(r'31^2=(30+1)^2'), mt(r'=30^2+2\cdot30\cdot1+1^2')),
         li('Räkna ut de tre termerna', mt(r'=900+60+1=961'))],
        r'961')


def u_1_1022(g):
    return en(
        [li('49 och 51 ligger 1 från 50 åt var sitt håll', mt(r'49\cdot51=(50-1)(50+1)')),
         li(KONJ + r' med \(a=50\) och \(b=1\)', mt(r'=50^2-1^2'), mt(r'=2\,500-1=2\,499'))],
        r'2 499')


def u_1_1023(g):
    return en(
        [li(K2 + r' med \(a=20\) och \(b=1\)', mt(r'19^2=(20-1)^2'), mt(r'=20^2-2\cdot20\cdot1+1^2')),
         li('Räkna ut de tre termerna', mt(r'=400-40+1=361'))],
        r'361',
        r'Andra kvadreringsregeln med \(a=20\) och \(b=1\): \((a-b)^2=a^2-2ab+b^2\).')


def u_1_1024(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=7\)', mt(r'(x+7)^2=x^2+2\cdot x\cdot7+7^2')),
         li(r'Rutan är dubbla produkten \(2\cdot x\cdot7\)', mt(r'2\cdot x\cdot7=14x'))],
        r'\(14x\)')


def u_1_1025(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=\frac{1}{2}\)', mt(r'\left(x-\frac{1}{2}\right)^2'),
            mt(r'=x^2-2\cdot x\cdot\frac{1}{2}+\left(\frac{1}{2}\right)^2')),
         li(r'\(2\cdot\frac{1}{2}=1\) och \(\left(\frac{1}{2}\right)^2=\frac{1}{4}\)', mt(r'=x^2-x+\frac{1}{4}'))],
        r'\(x^2-x+\frac{1}{4}\)')


def u_1_1026(g):
    return en(
        [li(K1AB + r' med \(A=a\) och \(B=2b\)', mt(r'(a+2b)^2'), mt(r'=a^2+2\cdot a\cdot2b+(2b)^2')),
         li(r'Dubbla produkten är \(4ab\) och \((2b)^2=4b^2\)', mt(r'=a^2+4ab+4b^2'))],
        r'\(a^2+4ab+4b^2\)')


def u_1_1027(g):
    return en(
        [li(K2 + r' med \(a=6\) och \(b=x\)', mt(r'(6-x)^2=6^2-2\cdot6\cdot x+x^2')),
         li(r'Räkna ut termerna och skriv \(x^2\)-termen först', mt(r'=36-12x+x^2'), mt(r'=x^2-12x+36'))],
        r'\(x^2-12x+36\)',
        r'Andra kvadreringsregeln med \(a=6\) och \(b=x\). Skriv sedan om svaret med \(x^2\)-termen först.')


def u_1_1028(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=2\)', mt(r'(x+2)^2=x^2+4x+4')),
         li(K2 + r' med \(a=x\) och \(b=2\)', mt(r'(x-2)^2=x^2-4x+4')),
         li('Minustecknet byter tecken på alla termer i den andra kvadraten', mt(r'(x^2+4x+4)-(x^2-4x+4)'),
            mt(r'=x^2+4x+4-x^2+4x-4')),
         li(r'Bara \(x\)-termerna blir kvar', mt(r'4x+4x=8x'))],
        r'\(8x\)')


def u_1_1029(g):
    return en(
        [li(r'En kvadrat \((x+a)^2=x^2+2ax+a^2\) har en positiv konstantterm \(a^2\)',
            p(r'Mittentermen ska vara \(2\cdot a\cdot x\).')),
         li(r'\(x^2+6x+9\): \(9=3^2\) och \(6x=2\cdot3\cdot x\)', mt(r'x^2+6x+9=(x+3)^2')),
         li('De andra alternativen passar inte',
            p(r'6 är inget kvadrattal, \(x^2+9\) saknar mittenterm och \(-9\) är negativt.'))],
        r'\(x^2+6x+9\)')


def u_1_1030(g):
    return en(
        [li(K1 + r' med \(a=\sqrt3\) och \(b=1\)', mt(r'(\sqrt3+1)^2'), mt(r'=(\sqrt3)^2+2\cdot\sqrt3\cdot1+1^2')),
         li(r'\((\sqrt3)^2=3\); slå ihop heltalen', mt(r'=3+2\sqrt3+1'), mt(r'=4+2\sqrt3'))],
        r'\(4+2\sqrt3\)',
        r'Första kvadreringsregeln med \(a=\sqrt3\) och \(b=1\). Vad blir \((\sqrt3)^2\)?')


def u_1_1101(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=3\)', mt(r'(x+3)^2=x^2+6x+9')),
         li(K2 + r' med \(a=x\) och \(b=3\)', mt(r'(x-3)^2=x^2-6x+9')),
         li(r'Addera; \(6x\) och \(-6x\) tar ut varandra', mt(r'x^2+6x+9+x^2-6x+9'), mt(r'=2x^2+18'))],
        r'\(2x^2+18\)')


def u_1_1102(g):
    return en(
        [li(K2AB + r' med \(A=3a\) och \(B=2b\)', mt(r'(3a-2b)^2'), mt(r'=(3a)^2-2\cdot3a\cdot2b+(2b)^2')),
         li(r'\((3a)^2=9a^2\), dubbla produkten \(12ab\) och \((2b)^2=4b^2\)', mt(r'=9a^2-12ab+4b^2'))],
        r'\(9a^2-12ab+4b^2\)')


def u_1_1103(g):
    return en(
        [li(K2 + r' på vänsterledet', mt(r'(x-7)^2=x^2-14x+49')),
         li(K1 + r' på högerledet', mt(r'(x+1)^2=x^2+2x+1')),
         li(r'\(x^2\) tar ut varandra', mt(r'x^2-14x+49=x^2+2x+1'), mt(r'-14x+49=2x+1'), mt(r'48=16x')),
         li('Dela båda leden med 16', mt(r'x=3')),
         li('Kontrollera i ursprungsekvationen', mt(r'(3-7)^2=(-4)^2=16'), mt(r'(3+1)^2=4^2=16'))],
        r'\(x=3\)')


def u_1_1104(g):
    return en(
        [li(K1 + r' med \(a=\sqrt2\) och \(b=3\)', mt(r'(\sqrt2+3)^2'), mt(r'=(\sqrt2)^2+2\cdot3\sqrt2+3^2')),
         li(r'\((\sqrt2)^2=2\); slå ihop heltalen', mt(r'=2+6\sqrt2+9'), mt(r'=11+6\sqrt2'))],
        r'\(11+6\sqrt2\)')


def u_1_1105(g):
    return en(
        [li(K1 + r' med \(a=\frac{x}{2}\) och \(b=4\)', mt(r'\left(\frac{x}{2}+4\right)^2'),
            mt(r'=\left(\frac{x}{2}\right)^2+2\cdot\frac{x}{2}\cdot4+4^2')),
         li(r'\(\left(\frac{x}{2}\right)^2=\frac{x^2}{4}\) och \(2\cdot\frac{x}{2}\cdot4=4x\)', mt(r'=\frac{x^2}{4}+4x+16'))],
        r'\(\frac{x^2}{4}+4x+16\)')


def u_1_1106(g):
    return en(
        [li(K1 + r' med \(a=1000\) och \(b=1\)', mt(r'1001^2=(1000+1)^2'), mt(r'=1000^2+2\cdot1000\cdot1+1^2')),
         li('Räkna ut de tre termerna', mt(r'=1\,000\,000+2\,000+1'), mt(r'=1\,002\,001'))],
        r'1 002 001')


def u_1_1107(g):
    return en(
        [li(K1 + r' med \(a=2x\) och \(b=c\)', mt(r'(2x+c)^2=4x^2+4cx+c^2')),
         li(r'\(x\)-termerna ska vara lika: \(4c=-12\)', *rader(r'4c=-12', r'c=-3')),
         li(r'Konstanttermerna ska vara lika: \(d=c^2\)', mt(r'd=(-3)^2=9')),
         li(r'Kontroll: \((2x-3)^2\)', mt(r'(2x-3)^2=4x^2-12x+9'))],
        r'\(c=-3\) och \(d=9\)',
        r'Utveckla vänsterledet och jämför \(x\)-termerna. Konstanttermen ger sedan \(d\).')


def u_1_1108(g):
    return en(
        [li(r'Första kvadreringsregeln: \((x+y)^2=x^2+2xy+y^2\)', p(r'Den innehåller både summan, produkten och kvadraterna.')),
         li(r'Lös ut \(x^2+y^2\)', mt(r'x^2+y^2=(x+y)^2-2xy')),
         li(r'Sätt in \(x+y=7\) och \(xy=10\)', mt(r'=7^2-2\cdot10'), mt(r'=49-20=29'))],
        r'29')


def u_1_1109(g):
    return en(
        [li(r'Andra kvadreringsregeln: \((x-y)^2=x^2-2xy+y^2\)', p(r'Den innehåller både \(x^2+y^2\) och \(xy\).')),
         li(r'Sätt in \(x-y=3\) och \(x^2+y^2=29\)', mt(r'3^2=29-2xy'), mt(r'9=29-2xy')),
         li(r'Lös ut \(xy\)', *rader(r'2xy=20', r'xy=10'))],
        r'10',
        r'Kvadrera \(x-y\) med andra kvadreringsregeln. Var finns \(x^2+y^2\) och \(xy\) i resultatet?')


def u_1_1110(g):
    return en(
        [li('Ökningen är den nya arean minus den gamla', mt(r'(x+3)^2-x^2=75')),
         li(K1 + r' med \(a=x\) och \(b=3\)', mt(r'x^2+6x+9-x^2=75'), mt(r'6x+9=75')),
         li(r'Lös \(6x+9=75\)', *rader(r'6x=66', r'x=11')),
         li('Kontroll: sidan 11 cm blir 14 cm', mt(r'14^2-11^2=196-121=75'))],
        r'\(x=11\)')


def u_1_1111(g):
    return en(
        [li(r'Kvadreringsreglerna: \((x+a)^2=x^2+2ax+a^2\) och \((x-a)^2=x^2-2ax+a^2\)',
            mt(r'(x+a)^2=x^2+2ax+a^2'), mt(r'(x-a)^2=x^2-2ax+a^2')),
         li(r'Subtrahera: \(x^2\) och \(a^2\) tar ut varandra, och \(2ax-(-2ax)=4ax\)',
            mt(r'(x+a)^2-(x-a)^2=4ax')),
         li(r'Jämför med \(24x\)', *rader(r'4a=24', r'a=6')),
         li(r'Kontroll med \(x=1\)', mt(r'7^2-(-5)^2=49-25=24'))],
        r'\(a=6\)',
        r'Utveckla båda kvadraterna och förenkla vänsterledet. Vilken koefficient får \(x\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
