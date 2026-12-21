r"""Kvalitetslyft fas 5, Ma2c: konjugatregeln, andra delen 1.1112–1.1122 och 1.1215–1.1222 (19 uppgifter,
2026-12-21).

Facit hade rubriker utan regel (”Konjugatregeln med termerna …”, ”Förenkla vänster led med konjugatregeln”,
”Kvadrera båda termerna”), gathered-block, ⇒ och \quad-par. Nu står konjugatregeln utskriven i rubriken med vad
\(a\) och \(b\) är, eller \(A\) och \(B\) när uppgiftens egna variabler heter \(a\) och \(b\) (1.1220) eller när
regeln används baklänges på hela parenteser (1.1122). Varje rad har en uträkning, och ekvationerna slutar med en
kontroll. Ledtrådarna i 1.1119, 1.1122 och 1.1220 är tydligare. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-konjugatregeln-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'konjugatregeln'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'
BAKL = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_1_1112(g):
    return en(
        [li(KONJ + r' med \(a=x^2\) och \(b=3\)', mt(r'(x^2+3)(x^2-3)=(x^2)^2-3^2')),
         li(r'Potenslagen \((x^2)^2=x^{2\cdot2}=x^4\)', mt(r'=x^4-9'))],
        r'\(x^4-9\)')


def u_1_1113(g):
    return en(
        [li(KONJ + r' med \(a=0{,}5x\) och \(b=4\)', mt(r'(0{,}5x+4)(0{,}5x-4)'), mt(r'=(0{,}5x)^2-4^2')),
         li(r'Kvadrera både 0,5 och \(x\): \(0{,}5^2=0{,}25\)', mt(r'=0{,}25x^2-16'))],
        r'\(0{,}25x^2-16\)')


def u_1_1114(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(49=7^2\)', mt(r'49-x^2=7^2-x^2')),
         li(BAKL + r' med \(a=7\) och \(b=x\)', mt(r'=(7-x)(7+x)')),
         li('Kontroll: multiplicera ihop faktorerna', mt(r'(7-x)(7+x)'), mt(r'=49+7x-7x-x^2=49-x^2'))],
        r'\((7-x)(7+x)\)')


def u_1_1115(g):
    return en(
        [li('7,5 och 8,5 ligger 0,5 från 8 åt var sitt håll', mt(r'7{,}5\cdot8{,}5=(8-0{,}5)(8+0{,}5)')),
         li(KONJ + r' med \(a=8\) och \(b=0{,}5\)', mt(r'=8^2-0{,}5^2')),
         li(r'\(8^2=64\) och \(0{,}5^2=0{,}25\)', mt(r'=64-0{,}25=63{,}75'))],
        r'63,75')


def u_1_1116(g):
    return en(
        [li(r'Skriv \(\frac{1}{4}\) som kvadraten \(\left(\frac{1}{2}\right)^2\)',
            mt(r'x^2-\frac{1}{4}=x^2-\left(\frac{1}{2}\right)^2')),
         li(BAKL + r' med \(a=x\) och \(b=\frac{1}{2}\)', mt(r'\left(x-\frac{1}{2}\right)\left(x+\frac{1}{2}\right)=0')),
         li('En produkt är noll när någon av faktorerna är noll', *rader(r'x-\frac{1}{2}=0', r'x=\frac{1}{2}'),
            mt(r'x+\frac{1}{2}=0'), mt(r'x=-\frac{1}{2}')),
         li(r'Kontroll: \(\left(\pm\frac{1}{2}\right)^2=\frac{1}{4}\)', mt(r'\frac{1}{4}-\frac{1}{4}=0'))],
        r'\(x=-\frac{1}{2}\) eller \(x=\frac{1}{2}\)')


def u_1_1117(g):
    return en(
        [li(BAKL + r' med \(a=2026\) och \(b=2024\)', mt(r'2026^2-2024^2'), mt(r'=(2026-2024)(2026+2024)')),
         li('Skillnaden är 2 och summan 4050', mt(r'=2\cdot4050=8\,100'))],
        r'8 100')


def u_1_1118(g):
    return en(
        [li(BAKL + r' med \(a=x^2\) och \(b=4\)', mt(r'x^4-16=(x^2)^2-4^2'), mt(r'=(x^2-4)(x^2+4)')),
         li(r'\(x^2-4=x^2-2^2\) är också en skillnad mellan två kvadrater', mt(r'x^2-4=(x-2)(x+2)')),
         li(r'\(x^2+4\) är en summa av två kvadrater och kan inte faktoriseras',
            p(r'\(x^2+4\) är alltid positivt, så det finns ingen faktor \(x-k\).'),
            mt(r'x^4-16=(x-2)(x+2)(x^2+4)'))],
        r'\((x-2)(x+2)(x^2+4)\)')


def u_1_1119(g):
    return en(
        [li(r'Kvadratens area minus rektangelns area', mt(r'x^2-(x+5)(x-5)')),
         li(KONJ + r' på rektangelns area', mt(r'(x+5)(x-5)=x^2-25')),
         li(r'Minustecknet byter tecken på båda termerna; \(x^2\) tar ut varandra', mt(r'x^2-(x^2-25)'),
            mt(r'=x^2-x^2+25=25')),
         li(r'Kontroll med \(x=10\)', mt(r'10^2-15\cdot5=100-75=25'))],
        r'25 cm²',
        r'Teckna kvadratens area minus rektangelns area. Rektangelns area kan förenklas med konjugatregeln.')


def u_1_1120(g):
    return en(
        [li(r'Konjugatregeln baklänges: \(a^2-b^2=(a+b)(a-b)\)', mt(r'33=(a+b)(a-b)')),
         li(r'Sätt in \(a+b=11\)', *rader(r'33=11(a-b)', r'a-b=3')),
         li(r'Addera \(a+b=11\) och \(a-b=3\)', *rader(r'2a=14', r'a=7'), mt(r'b=11-7=4')),
         li(r'Kontroll: \(a=7\) och \(b=4\) uppfyller båda villkoren', mt(r'7+4=11'), mt(r'7^2-4^2=49-16=33'))],
        r'\(a=7\) och \(b=4\)')


def u_1_1121(g):
    return en(
        [li(KONJ + r' med \(a=2\sqrt3\) och \(b=1\)', mt(r'(2\sqrt3+1)(2\sqrt3-1)'), mt(r'=(2\sqrt3)^2-1^2')),
         li(r'\((2\sqrt3)^2=2^2\cdot(\sqrt3)^2=4\cdot3\)', mt(r'=4\cdot3-1=11'))],
        r'11')


def u_1_1122(g):
    return en(
        [li(r'Konjugatregeln baklänges: \(A^2-B^2=(A-B)(A+B)\) med \(A=2x+1\) och \(B=x+2\)',
            p(r'Räkna ut skillnaden och summan av \(A\) och \(B\):'),
            mt(r'(2x+1)-(x+2)=x-1'), mt(r'(2x+1)+(x+2)=3x+3')),
         li('Ekvationen blir en produkt som är noll', mt(r'(x-1)(3x+3)=0')),
         li(r'Nollproduktmetoden: \(x-1=0\) eller \(3x+3=0\)', *rader(r'x=1', r'3x=-3', r'x=-1')),
         li(r'Kontroll med \(x=1\) och \(x=-1\)', mt(r'3^2-3^2=0'), mt(r'(-1)^2-1^2=0'))],
        r'\(x=1\) eller \(x=-1\)',
        r'Se \(2x+1\) och \(x+2\) som de två termerna i \(A^2-B^2=(A-B)(A+B)\).')


def u_1_1215(g):
    return en(
        [li(r'Den blå delen är hela kvadraten minus den bortklippta kvadraten', mt(r'7^2-3^2=49-9=40')),
         li(BAKL + r' ger samma resultat', mt(r'7^2-3^2=(7-3)(7+3)'), mt(r'=4\cdot10=40'))],
        r'40 cm²',
        r'Hela kvadraten minus den bortklippta kvadraten. Vilka sidor har de två kvadraterna?')


def u_1_1216(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=6\)', mt(r'(x+6)(x-6)=x^2-6^2'), mt(r'=x^2-36')),
         li(r'\(x\)-termerna tar ut varandra', mt(r'(x+6)(x-6)'), mt(r'=x^2-6x+6x-36'),
            p(r'Därför har svaret ingen \(x\)-term, och 6 ska kvadreras.'))],
        r'\(x^2-36\)')


def u_1_1217(g):
    return en(
        [li(KONJ + r': rutan är \(b\), och \(b^2=49\)', mt(r'x^2-\square^2=x^2-49'), mt(r'7^2=49')),
         li(KONJ + r' med \(b=7\) som kontroll', mt(r'(x+7)(x-7)=x^2-49'))],
        r'7')


def u_1_1218(g):
    return en(
        [li(r'Skriv 1 som kvadraten \(1^2\)', mt(r'x^2-1=x^2-1^2')),
         li(BAKL + r' med \(a=x\) och \(b=1\)', mt(r'=(x-1)(x+1)')),
         li('Kontroll: multiplicera ihop faktorerna', mt(r'(x-1)(x+1)'), mt(r'=x^2+x-x-1=x^2-1'))],
        r'\((x-1)(x+1)\)')


def u_1_1219(g):
    return en(
        [li('1,1 och 0,9 ligger 0,1 från 1 åt var sitt håll', mt(r'1{,}1\cdot0{,}9=(1+0{,}1)(1-0{,}1)')),
         li(KONJ + r' med \(a=1\) och \(b=0{,}1\)', mt(r'=1^2-0{,}1^2')),
         li(r'\(0{,}1^2=0{,}01\)', mt(r'=1-0{,}01=0{,}99'))],
        r'0,99')


def u_1_1220(g):
    return en(
        [li(r'Konjugatregeln: \((A+B)(A-B)=A^2-B^2\) med \(A=3a\) och \(B=2b\)', mt(r'(3a+2b)(3a-2b)'),
            mt(r'=(3a)^2-(2b)^2')),
         li('Kvadrera både talet och variabeln i varje term', mt(r'(3a)^2=9a^2'), mt(r'(2b)^2=4b^2'))],
        r'\(9a^2-4b^2\)',
        r'Termerna är \(3a\) och \(2b\). Kvadrera båda, och tänk på att både talet och variabeln ska kvadreras.')


def u_1_1221(g):
    return en(
        [li(KONJ + r' på den första produkten', mt(r'(x+5)(x-5)=x^2-25')),
         li(KONJ + r' på den andra produkten', mt(r'(x+3)(x-3)=x^2-9')),
         li(r'Minustecknet byter tecken på båda termerna i den andra; \(x^2\) tar ut varandra',
            mt(r'x^2-25-(x^2-9)'), mt(r'=x^2-25-x^2+9=-16'))],
        r'\(-16\)')


def u_1_1222(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=4\)', mt(r'(x+4)(x-4)=x^2-16')),
         li(r'Lös \(x^2-16=9\)', *rader(r'x^2=25', r'x=5\text{ eller }x=-5')),
         li(r'Kontroll med \(x=5\) och \(x=-5\)', mt(r'(5+4)(5-4)=9\cdot1=9'), mt(r'(-5+4)(-5-4)'), mt(r'=(-1)\cdot(-9)=9'))],
        r'\(x=-5\) eller \(x=5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
