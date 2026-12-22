r"""Kvalitetslyft fas 5, Ma2c: mer_om_andragradsekvationer, tredje delen 2.1036–2.1048 (13 uppgifter, 2026-12-22).

Sju facit (2.1037, 2.1039, 2.1040, 2.1042, 2.1043, 2.1045, 2.1048) var formelrader utan rubriker, och 2.1036,
2.1038, 2.1041 och 2.1044 hade ett eller två steg med ⇒. Nu har varje steg en rubrik som säger vad som görs: antalet
lösningar avgörs av talet under rottecknet eller av skärningarna i figuren, och 2.1038 och 2.1039 får en algebraisk
kontroll av det som läses av i grafen. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-mer-andragrad-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'mer_om_andragradsekvationer'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_2_1036(g):
    return en(
        [li(r'Talet under rottecknet i pq-formeln: \(\left(\frac{p}{2}\right)^2-q\)', p(r'Här är \(p=-4\) och \(q=4\).'),
            mt(r'(-2)^2-4=0')),
         li('Roten ur 0 är 0, så plus och minus ger samma tal', mt(r'x=2\pm0=2'),
            p(r'Vänsterledet är \((x-2)^2\), som bara är 0 när \(x=2\).'))],
        '1 lösning')


def u_2_1037(g):
    return en(
        [li(r'Talet under rottecknet i pq-formeln med \(p=1\) och \(q=-6\)', mt(r'\left(\frac{1}{2}\right)^2+6=6{,}25')),
         li('Talet är positivt, så det finns två lösningar', mt(r'x=-0{,}5\pm2{,}5'), p(r'Lösningarna är \(x=2\) och \(x=-3\).'))],
        'Två')


def u_2_1038(g):
    return en(
        [li(r'Lösningarna är skärningarna mellan parabeln och linjen \(y=2\)',
            p('Linjen skär parabeln i två punkter, en på var sida om minimipunkten.')),
         li(r'Kontroll med pq-formeln: \(x^2-4x+1=2\)', mt(r'x^2-4x-1=0'), mt(r'x=2\pm\sqrt{4+1}=2\pm\sqrt5'),
            p('Talet under rottecknet är positivt, så det finns två lösningar.'))],
        '2')


def u_2_1039(g):
    return en(
        [li(r'Läs av där grafen har höjden 1', p(r'Linjen \(y=1\) skär parabeln där \(x=0\) och \(x=4\).')),
         li(r'Kontroll: \(x^2-4x+1=1\) ger \(x(x-4)=0\)', mt(r'0^2-4\cdot0+1=1'), mt(r'4^2-4\cdot4+1=1'))],
        r'\(x=0\) eller \(x=4\)',
        ledtrad=r'<p>Vid vilka \(x\)-värden har grafen höjden 1?</p>')


def u_2_1040(g):
    return en(
        [li(r'Sätt \(t=x^2\), så att \(x^4=t^2\)', mt(r't^2-5t+4=0')),
         li(r'Pq-formeln med \(p=-5\) och \(q=4\)', mt(r't=2{,}5\pm\sqrt{6{,}25-4}'), mt(r't=2{,}5\pm1{,}5'),
            p(r'Det ger \(t=4\) eller \(t=1\).')),
         li(r'Tillbaka till \(x\): \(x^2=4\) eller \(x^2=1\)', mt(r'x=\pm2'), mt(r'x=\pm1'))],
        r'\(x=-2\), \(x=-1\), \(x=1\) eller \(x=2\)')


def u_2_1041(g):
    return en(
        [li(r'Kvadratrotsmetoden: \((x+2)^2=25\) ger \(x+2=\pm5\)', mt(r'x+2=\pm\sqrt{25}=\pm5')),
         li(r'Två fall: \(x+2=5\) och \(x+2=-5\)', mt(r'x=5-2=3'), mt(r'x=-5-2=-7')),
         li(r'Kontroll med \(x=-7\)', mt(r'(-7+2)^2=(-5)^2=25'))],
        r'\(x=3\) eller \(x=-7\)')


def u_2_1042(g):
    return en(
        [li('Nollproduktmetoden: produkten är noll bara om någon faktor är noll', mt(r'2x-1=0'), mt(r'x+3=0')),
         li(r'Lös varje faktor för sig', mt(r'2x=1\ \text{ger}\ x=\frac{1}{2}'), mt(r'x=-3'))],
        r'\(x=\frac12\) eller \(x=-3\)')


def u_2_1043(g):
    return en(
        [li('Högerledet är 6, inte 0: multiplicera ut och samla allt i ett led', mt(r'x^2-5x=6'), mt(r'x^2-5x-6=0')),
         li(r'Pq-formeln med \(p=-5\) och \(q=-6\)', mt(r'x=2{,}5\pm\sqrt{6{,}25+6}'), mt(r'x=2{,}5\pm3{,}5')),
         li(r'Två fall: \(x=6\) och \(x=-1\)', mt(r'6\cdot(6-5)=6'), mt(r'(-1)\cdot(-1-5)=6'))],
        r'\(x=6\) eller \(x=-1\)')


def u_2_1044(g):
    return en(
        [li(r'En lösning gör vänsterledet lika med 0: sätt in \(x=2\)', mt(r'2^2+2k-10=0'), mt(r'2k-6=0')),
         li(r'Lös ut \(k\)', mt(r'2k=6'), mt(r'k=3'), p(r'Kontroll: \(4+6-10=0\).'))],
        r'\(k=3\)')


def u_2_1045(g):
    return en(
        [li(r'Nudda \(x\)-axeln i en punkt: \(x^2-10x+c=0\) har en enda lösning', p(r'Här är \(p=-10\) och \(q=c\).')),
         li(r'Talet under rottecknet ska vara 0: \(\left(\frac{p}{2}\right)^2-q=0\)', mt(r'5^2-c=0'), mt(r'c=25')),
         li(r'Kontroll: \(x^2-10x+25=(x-5)^2\)', p(r'Parabeln nuddar \(x\)-axeln i \((5,\ 0)\).'))],
        r'\(c=25\)')


def u_2_1046(g):
    return en(
        [li(r'En kvadrat är aldrig negativ: \(x^2\ge0\)', p(r'Både positiva och negativa tal ger en positiv kvadrat, och \(0^2=0\).')),
         li(r'Därför kan \(x^2\) aldrig bli \(-4\)', p('Ekvationen har inga reella lösningar.'))],
        'Den saknar reella lösningar.')


def u_2_1047(g):
    return en(
        [li('Multiplicera båda leden med 2', mt(r'x^2=16')),
         li(r'Kvadratrotsmetoden: \(x^2=16\) ger \(x=\pm\sqrt{16}\)', mt(r'x=\pm4'), p(r'Kontroll: \(\frac{16}{2}=8\).'))],
        r'\(x=-4\) eller \(x=4\)')


def u_2_1048(g):
    return en(
        [li(r'Multiplicera båda leden med \(x\), som inte är 0', mt(r'x^2=6x-8')),
         li('Samla alla termer i vänsterledet', mt(r'x^2-6x+8=0')),
         li(r'Pq-formeln med \(p=-6\) och \(q=8\)', mt(r'x=3\pm\sqrt{9-8}'), mt(r'x=3\pm1')),
         li(r'Två fall: \(x=2\) och \(x=4\)', mt(r'6-\frac{8}{2}=2'), mt(r'6-\frac{8}{4}=4'))],
        r'\(x=2\) eller \(x=4\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
