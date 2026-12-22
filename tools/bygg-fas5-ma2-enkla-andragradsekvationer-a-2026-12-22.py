r"""Kvalitetslyft fas 5, Ma2c: enkla_andragradsekvationer, första delen 2.01–6.01 (28 uppgifter, 2026-12-22).

Delkorten i 2.04, 2.10, 2.16, 2.41 och 2.50 hade en enda rad utan rubrik, ofta med svaret i fetstil mitt i texten
(”\(x(x-9)=0\), alltså \(x=0\) eller \(x=9\)”), och ingen ledtråd. Kvadratrotsmetoden skrevs som ⇒-kedjor med
\quad, och 2.269, 2.482, 2.484, 2.608, 2.727, 2.728, 2.741, 2.742, 2.743, 2.760 och 6.01 hade steg helt utan
rubrik. Nu står metoden i rubriken (”Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)”, ”Nollproduktmetoden …”)
med vad som är det kvadrerade uttrycket, plus- och minusfallet löses på var sin rad, och uppgifterna avslutas med en
kontroll. Delkorten har egna ledtrådar. Flera uppgifter har samma ekvation (\(x^2=49\) i 2.128 och 2.562,
\((x^2-5)^2=16\) i 2.727 och 2.743); deras facit har olika kontroller och förklaringar så att de inte är kopior.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-enkla-andragradsekvationer-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'enkla_andragradsekvationer'
KVR = r'Kvadratrotsmetoden: \(x^2=a\) ger \(x=\pm\sqrt{a}\)'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def kvr(uttr):
    return r'Kvadratrotsmetoden med \(' + uttr + r'\) som det kvadrerade uttrycket'


def u_2_01(g):
    return en(
        [li('Isolera kvadraten: dela båda leden med 4', mt(r'(x-1)^2=\frac{25}{4}')),
         li(kvr('x-1'), mt(r'x-1=\pm\sqrt{\frac{25}{4}}=\pm\frac{5}{2}')),
         li(r'Plusfallet och minusfallet', mt(r'x=1+\frac{5}{2}=\frac{7}{2}'), mt(r'x=1-\frac{5}{2}=-\frac{3}{2}')),
         li(r'Kontroll med \(x=\frac{7}{2}\)', mt(r'4\left(\frac{5}{2}\right)^2=4\cdot\frac{25}{4}=25'))],
        r'\(x=\frac72\) eller \(x=-\frac32\).')


def u_2_04(g):
    a = [li(kvr('x-2'), mt(r'x-2=\pm\sqrt{25}=\pm5')),
         li('Plusfallet och minusfallet', mt(r'x=2+5=7'), mt(r'x=2-5=-3'))]
    b = [li(kvr('x+1'), mt(r'x+1=\pm\sqrt{9}=\pm3')),
         li('Plusfallet och minusfallet', mt(r'x=-1+3=2'), mt(r'x=-1-3=-4'))]
    c = [li(kvr('2x-3'), mt(r'2x-3=\pm\sqrt{1}=\pm1')),
         li('Plusfallet', *rader(r'2x-3=1', r'2x=4', r'x=2')),
         li('Minusfallet', *rader(r'2x-3=-1', r'2x=2', r'x=1'))]
    return delf(g, (a, r'\(x=7\) eller \(x=-3\).', r'Vilka två tal har kvadraten 25? Sätt \(x-2\) lika med vart och ett.'),
                (b, r'\(x=2\) eller \(x=-4\).', r'\(x+1\) är antingen 3 eller \(-3\). Lös båda fallen.'),
                (c, r'\(x=2\) eller \(x=1\).', r'\(2x-3\) är antingen 1 eller \(-1\). Lös båda fallen.'))


def u_2_10(g):
    a = [li(KVR, mt(r'x=\pm\sqrt{81}=\pm9')),
         li(r'Både 9 och \(-9\) har kvadraten 81', mt(r'(-9)^2=81'))]
    b = [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(x-9)=0')),
         li(NOLL, p(r'\(x=0\) ger \(x=0\).'), p(r'\(x-9=0\) ger \(x=9\).'))]
    c = [li('Dela båda leden med 2', mt(r'x^2=25')),
         li(KVR, mt(r'x=\pm\sqrt{25}=\pm5'))]
    return delf(g, (a, r'\(x=9\) eller \(x=-9\).', r'Vilka två tal har kvadraten 81?'),
                (b, r'\(x=0\) eller \(x=9\).', r'Bryt ut \(x\) och använd nollproduktmetoden.'),
                (c, r'\(x=5\) eller \(x=-5\).', r'Dela först med 2 så att \(x^2\) står ensamt.'))


def u_2_16(g):
    a = [li(KVR, mt(r'x=\pm\sqrt{36}=\pm6')),
         li(r'Kontroll: \(6\) och \(-6\) har kvadraten 36', mt(r'6^2=(-6)^2=36'))]
    b = [li(KVR, mt(r'x=\pm\sqrt{\frac{9}{4}}')),
         li(r'Dra roten ur täljare och nämnare var för sig', mt(r'\sqrt{\frac{9}{4}}=\frac{\sqrt9}{\sqrt4}=\frac{3}{2}'))]
    c = [li('Dela båda leden med 4', mt(r'x^2=\frac{25}{4}')),
         li(KVR, mt(r'x=\pm\sqrt{\frac{25}{4}}=\pm\frac{5}{2}'))]
    return delf(g, (a, r'\(x=6\) eller \(x=-6\).', r'Vilka två tal har kvadraten 36?'),
                (b, r'\(x=\frac32\) eller \(x=-\frac32\).', r'Dra roten ur täljaren och nämnaren var för sig. Glöm inte minusfallet.'),
                (c, r'\(x=\frac52\) eller \(x=-\frac52\).', r'Dela först med 4 så att \(x^2\) står ensamt.'))


def u_2_41(g):
    a = [li(KVR, mt(r'x=\pm\sqrt{49}=\pm7')),
         li('Det finns ett positivt och ett negativt tal med kvadraten 49', mt(r'7^2=(-7)^2=49'))]
    b = [li(r'Vänsterledet är redan en produkt av \(x\) och \(x-7\)', p('Produkten är noll när någon faktor är noll.')),
         li(NOLL, p(r'\(x=0\) ger \(x=0\).'), p(r'\(x-7=0\) ger \(x=7\).'))]
    c = [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(x+5)=0')),
         li(NOLL, p(r'\(x=0\) ger \(x=0\).'), p(r'\(x+5=0\) ger \(x=-5\).'))]
    return delf(g, (a, r'\(x=7\) eller \(x=-7\).', r'Vilka två tal har kvadraten 49?'),
                (b, r'\(x=0\) eller \(x=7\).', r'Vänsterledet är redan en produkt. När blir den noll?'),
                (c, r'\(x=0\) eller \(x=-5\).', r'Bryt ut \(x\). När blir produkten noll?'))


def u_2_49(g):
    return en(
        [li('Dela båda leden med 5', mt(r'x^2=16')),
         li(KVR, mt(r'x=\pm\sqrt{16}=\pm4')),
         li(r'Kontroll med \(x=-4\)', mt(r'5\cdot(-4)^2=5\cdot16=80'))],
        r'\(x=4\) eller \(x=-4\)')


def u_2_50(g):
    a = [li(r'Vänsterledet är redan en produkt av \(x-4\) och \(x+7\)', p('Produkten är noll när någon faktor är noll.')),
         li(NOLL, p(r'\(x-4=0\) ger \(x=4\).'), p(r'\(x+7=0\) ger \(x=-7\).'))]
    b = [li(r'Andra kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)', mt(r'x^2-10x+25=(x-5)^2'), mt(r'(x-5)^2=0')),
         li('En kvadrat är noll bara om det som kvadreras är noll', *rader(r'x-5=0', r'x=5'))]
    c = [li('Dela båda leden med 9', mt(r'x^2=\frac{16}{9}')),
         li(KVR, mt(r'x=\pm\sqrt{\frac{16}{9}}=\pm\frac{4}{3}'))]
    return delf(g, (a, r'\(x=4\) eller \(x=-7\).', r'Vänsterledet är redan en produkt. När blir den noll?'),
                (b, r'\(x=5\).', r'Känner du igen \(x^2-10x+25\) som en kvadrat?'),
                (c, r'\(x=\frac43\) eller \(x=-\frac43\).', r'Dela först med 9 så att \(x^2\) står ensamt.'))


def u_2_57(g):
    return en(
        [li(kvr('2x+1'), mt(r'2x+1=\pm\sqrt{25}=\pm5')),
         li('Plusfallet', *rader(r'2x+1=5', r'2x=4', r'x=2')),
         li('Minusfallet', *rader(r'2x+1=-5', r'2x=-6', r'x=-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'(2\cdot(-3)+1)^2=(-5)^2=25'))],
        r'\(x=2\) eller \(x=-3\)')


def u_2_81(g):
    return en(
        [li('Isolera kvadraten: dela båda leden med 3', mt(r'(x-2)^2=9')),
         li(kvr('x-2'), mt(r'x-2=\pm3')),
         li('Plusfallet och minusfallet', mt(r'x=2+3=5'), mt(r'x=2-3=-1')),
         li(r'Kontroll med \(x=-1\)', mt(r'3\cdot(-1-2)^2=3\cdot9=27'))],
        r'\(x=5\) eller \(x=-1\)')


def u_2_128(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{49}=\pm7')),
         li(r'Kontroll: både \(7\) och \(-7\) har kvadraten 49', mt(r'7\cdot7=49'), mt(r'(-7)\cdot(-7)=49'))],
        r'\(x=7\) eller \(x=-7\)')


def u_2_129(g):
    return en(
        [li(kvr('x+3'), mt(r'x+3=\pm\sqrt{16}=\pm4')),
         li('Plusfallet och minusfallet', mt(r'x=-3+4=1'), mt(r'x=-3-4=-7')),
         li(r'Kontroll med \(x=-7\)', mt(r'(-7+3)^2=(-4)^2=16'))],
        r'\(x=1\) eller \(x=-7\)')


def u_2_269(g):
    return en(
        [li(kvr('x-4'), mt(r'x-4=\pm\sqrt{18}')),
         li(r'Förenkla roten: \(18=9\cdot2\)', mt(r'\sqrt{18}=\sqrt{9}\cdot\sqrt{2}=3\sqrt2')),
         li(r'Lös ut \(x\)', mt(r'x=4+3\sqrt2'), mt(r'x=4-3\sqrt2'))],
        r'\(x=4\pm3\sqrt2\).')


def u_2_481(g):
    return en(
        [li(kvr('x+4'), mt(r'x+4=\pm\sqrt{49}=\pm7')),
         li('Plusfallet och minusfallet', mt(r'x=-4+7=3'), mt(r'x=-4-7=-11')),
         li(r'Kontroll med \(x=-11\)', mt(r'(-11+4)^2=(-7)^2=49'))],
        r'\(x=3\) eller \(x=-11\)')


def u_2_482(g):
    return en(
        [li('Isolera kvadraten: dela båda leden med 9', mt(r'(x-2)^2=\frac{16}{9}')),
         li(kvr('x-2'), mt(r'x-2=\pm\sqrt{\frac{16}{9}}=\pm\frac{4}{3}')),
         li('Plusfallet och minusfallet', mt(r'x=2+\frac{4}{3}=\frac{10}{3}'), mt(r'x=2-\frac{4}{3}=\frac{2}{3}')),
         li(r'Kontroll med \(x=\frac{2}{3}\)', mt(r'9\left(-\frac{4}{3}\right)^2=9\cdot\frac{16}{9}=16'))],
        r'\(x=\frac{10}{3}\) eller \(x=\frac{2}{3}\).')


def u_2_483(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{20}')),
         li(r'Förenkla roten: \(20=4\cdot5\)', mt(r'\sqrt{20}=\sqrt4\cdot\sqrt5=2\sqrt5'), mt(r'2\sqrt5\approx4{,}47'))],
        r'\(x=\pm2\sqrt5\approx\pm4{,}47\)')


def u_2_484(g):
    return en(
        [li(r'En kvadrat av ett reellt tal är aldrig negativ', mt(r'(x-3)^2\ge0')),
         li(r'Högerledet \(-4\) är negativt', p(r'Ingen kvadrat kan bli \(-4\), så det finns inget reellt \(x\) som uppfyller ekvationen.'))],
        'Ingen reell lösning.')


def u_2_532(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{36}=\pm6')),
         li(r'Kontroll med \(x=-6\)', mt(r'(-6)^2=36'))],
        r'\(x=6\) eller \(x=-6\)')


def u_2_551(g):
    return en(
        [li(kvr('x-2'), mt(r'x-2=\pm\sqrt{25}=\pm5')),
         li('Plusfallet och minusfallet', mt(r'x=2+5=7'), mt(r'x=2-5=-3')),
         li(r'Kontroll med \(x=7\) och \(x=-3\)', mt(r'(7-2)^2=25'), mt(r'(-3-2)^2=25'))],
        r'\(x=7\) eller \(x=-3\)')


def u_2_562(g):
    return en(
        [li(r'\(49\gt0\), så ekvationen har två lösningar', p('Den ena är positiv och den andra negativ.')),
         li(KVR, mt(r'x=\pm\sqrt{49}=\pm7'))],
        r'\(x=7\) eller \(x=-7\)')


def u_2_563(g):
    return en(
        [li(kvr('x-3'), mt(r'x-3=\pm\sqrt{16}=\pm4')),
         li('Plusfallet och minusfallet', mt(r'x=3+4=7'), mt(r'x=3-4=-1')),
         li(r'Kontroll med \(x=-1\)', mt(r'(-1-3)^2=(-4)^2=16'))],
        r'\(x=7\) eller \(x=-1\)')


def u_2_608(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{81}=\pm9')),
         li(r'Både \(9\) och \(-9\) gånger sig själva blir 81', mt(r'9\cdot9=81'), mt(r'(-9)\cdot(-9)=81'))],
        r'\(x=9\) eller \(x=-9\).')


def u_2_727(g):
    return en(
        [li(kvr('x^2-5'), mt(r'x^2-5=\pm\sqrt{16}=\pm4')),
         li(r'Plusfallet: \(x^2-5=4\)', mt(r'x^2=9'), mt(r'x=\pm3')),
         li(r'Minusfallet: \(x^2-5=-4\)', mt(r'x^2=1'), mt(r'x=\pm1')),
         li(r'Kontroll med \(x=1\)', mt(r'(1-5)^2=(-4)^2=16'))],
        r'\(x=-3,\;-1,\;1\) eller \(3\)')


def u_2_728(g):
    return en(
        [li(r'Om \(A^2=B^2\) är \(A=B\) eller \(A=-B\)', p(r'Två tal har samma kvadrat om de är lika eller motsatta.')),
         li(r'Fallet \(2x-3=x+3\)', *rader(r'2x-x=3+3', r'x=6')),
         li(r'Fallet \(2x-3=-(x+3)\)', *rader(r'2x-3=-x-3', r'3x=0', r'x=0')),
         li(r'Kontroll med \(x=6\) och \(x=0\)', mt(r'9^2=9^2'), mt(r'(-3)^2=3^2'))],
        r'\(x=0\) eller \(x=6\)')


def u_2_741(g):
    return en(
        [li(kvr('2x-3'), mt(r'2x-3=\pm\sqrt{49}=\pm7')),
         li('Plusfallet', *rader(r'2x-3=7', r'2x=10', r'x=5')),
         li('Minusfallet', *rader(r'2x-3=-7', r'2x=-4', r'x=-2')),
         li(r'Kontroll med \(x=5\) och \(x=-2\)', mt(r'(10-3)^2=49'), mt(r'(-4-3)^2=49'))],
        r'\(x=5\) eller \(x=-2\)')


def u_2_742(g):
    return en(
        [li(r'Isolera kvadraten: addera 12 och dela med 3', mt(r'3(x+1)^2=12'), mt(r'(x+1)^2=4')),
         li(kvr('x+1'), mt(r'x+1=\pm2')),
         li('Plusfallet och minusfallet', mt(r'x=-1+2=1'), mt(r'x=-1-2=-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'3\cdot(-2)^2-12=12-12=0'))],
        r'\(x=1\) eller \(x=-3\)')


def u_2_743(g):
    return en(
        [li(r'Se \(x^2-5\) som en enhet. ' + KVR, mt(r'x^2-5=4'), mt(r'x^2-5=-4')),
         li(r'Lös ut \(x^2\) i båda fallen', mt(r'x^2=9'), mt(r'x^2=1')),
         li('Kvadratrotsmetoden en gång till', mt(r'x=\pm3'), mt(r'x=\pm1'),
            p(r'Den som bara tar den positiva roten i första steget missar \(x=\pm1\).')),
         li(r'Kontroll med \(x=3\)', mt(r'(9-5)^2=4^2=16'))],
        r'\(x=-3\), \(x=-1\), \(x=1\) eller \(x=3\)')


def u_2_760(g):
    return en(
        [li(r'Kvadratens area: \(A=s^2\)', p(r'Den nya arean ska vara 2,25 gånger den gamla:'), mt(r'(x+3)^2=2{,}25x^2')),
         li(r'Båda leden är kvadrater: \(2{,}25x^2=(1{,}5x)^2\)', mt(r'(x+3)^2=(1{,}5x)^2')),
         li(r'\(x\) och \(x+3\) är längder, så bara den positiva roten gäller', *rader(r'x+3=1{,}5x', r'0{,}5x=3', r'x=6'),
            p(r'Den negativa roten, \(x+3=-1{,}5x\), ger \(x=-1{,}2\), som inte är en längd.')),
         li('Kontroll: sidorna 6 cm och 9 cm', mt(r'9^2=81'), mt(r'2{,}25\cdot6^2=2{,}25\cdot36=81'))],
        r'\(x=6\). Sidan är 6 cm.')


def u_6_01(g):
    return en(
        [li(KVR, mt(r'x=\pm\sqrt{169}=\pm13')),
         li('Både ett positivt och ett negativt tal har kvadraten 169', mt(r'13^2=169'), mt(r'(-13)^2=169'))],
        r'\(x=-13\) eller \(x=13\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
