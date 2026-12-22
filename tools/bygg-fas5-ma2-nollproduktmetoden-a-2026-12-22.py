r"""Kvalitetslyft fas 5, Ma2c: nollproduktmetoden, första delen 2.122–2.762 (22 uppgifter, 2026-12-22).

Många facit var en enda rad utan rubrik med en ⇒-kedja (”\(2x^2-10x=2x(x-5)=0\Rightarrow x=0\text{ eller }x=5\)”),
och delkorten i 2.123 och 2.256 visade bara den faktoriserade ekvationen utan att lösa den. Delkorten saknade
ledtrådar. Nu står nollproduktmetoden i en rubrik och ger en rad per faktor (”\(x-5=0\) ger \(x=5\).”), utbrytningen
och konjugatregeln har egna steg, och uppgifterna där någon delar med \(x\) eller en parentes (2.127, 2.729, 2.749,
2.750) förklarar i ett eget steg vilken lösning som försvinner. ”Endast svar krävs.” är borttaget ur 2.762, och ekvationen i 2.729 står på två rader så att den får plats på mobilen.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-nollproduktmetoden-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'nollproduktmetoden'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par):
    return [p(r'\(' + f + r'=0\) ger \(x=' + v + r'\).') for f, v in par]


def u_2_122(g):
    a = [li(r'Nollställen: \(f(x)=0\)', mt(r'2(x+3)(x-5)=0'), p('Konstanten 2 är inte noll.')),
         li(NOLL, *noll(('x+3', '-3'), ('x-5', '5')))]
    b = [li(r'Sätt in \(x=0\) i \(f(x)=2(x+3)(x-5)\)', mt(r'f(0)=2(0+3)(0-5)'), mt(r'f(0)=2\cdot3\cdot(-5)=-30'))]
    return delf(g, (a, r'\(x=-3\) eller \(x=5\).', r'När är produkten \(2(x+3)(x-5)\) lika med noll?'),
                (b, r'\(f(0)=-30\).', r'Sätt in \(x=0\) i funktionsuttrycket.'))


def u_2_123(g):
    a = [li(r'Bryt ut \(2x\), som finns i båda termerna', mt(r'2x(x-5)=0')),
         li(NOLL, *noll(('2x', '0'), ('x-5', '5')))]
    b = [li(r'Bryt ut \(3x\), som finns i båda termerna', mt(r'3x(x+4)=0')),
         li(NOLL, *noll(('3x', '0'), ('x+4', '-4')))]
    c = [li('Bryt ut 5', mt(r'5(x^2-4)=0')),
         li(KONJ, mt(r'5(x-2)(x+2)=0')),
         li(NOLL, *noll(('x-2', '2'), ('x+2', '-2')))]
    return delf(g, (a, r'\(x=0\) eller \(x=5\).', r'Vilken faktor finns i både \(2x^2\) och \(10x\)?'),
                (b, r'\(x=0\) eller \(x=-4\).', r'Bryt ut \(3x\) och använd nollproduktmetoden.'),
                (c, r'\(x=2\) eller \(x=-2\).', r'Bryt ut 5. Känner du igen \(x^2-4\)?'))


def u_2_124(g):
    return en(
        [li(r'Samla allt i vänsterledet: subtrahera \(5x\)', mt(r'x(x-4)-5x=0')),
         li(r'Bryt ut \(x\) ur båda termerna', mt(r'x\big((x-4)-5\big)=0'), mt(r'x(x-9)=0')),
         li(NOLL, *noll(('x', '0'), ('x-9', '9'))),
         li(r'Kontroll med \(x=9\)', mt(r'9\cdot5=45'), mt(r'5\cdot9=45'))],
        r'\(x=0\) eller \(x=9\).')


def u_2_125(g):
    return en(
        [li(r'Samla allt i vänsterledet utan att utveckla', mt(r'(x-2)(x+5)-3(x-2)=0')),
         li(r'Bryt ut den gemensamma faktorn \(x-2\)', mt(r'(x-2)\big((x+5)-3\big)=0'), mt(r'(x-2)(x+2)=0')),
         li(NOLL, *noll(('x-2', '2'), ('x+2', '-2'))),
         li(r'Kontroll med \(x=-2\)', mt(r'(-4)\cdot3=-12'), mt(r'3\cdot(-4)=-12'))],
        r'\(x=2\) eller \(x=-2\).')


def u_2_126(g):
    return en(
        [li(r'Roten \(x=r\) hör till faktorn \(x-r\)', p(r'Då blir faktorn noll just när \(x=r\).')),
         li('En faktor för varje rot', p(r'Roten \(x=-2\) ger faktorn \(x-(-2)=x+2\).'), p(r'Roten \(x=7\) ger faktorn \(x-7\).')),
         li(r'Kontroll med nollproduktmetoden', *noll(('x+2', '-2'), ('x-7', '7')))],
        r'\((x+2)(x-7)=0\)')


def u_2_127(g):
    return en(
        [li(r'Division med \(x\) kräver att \(x\ne0\)', p(r'När Wilma delar med \(x\) antar hon att \(x\) inte är noll. Då försvinner möjligheten \(x=0\).')),
         li(NOLL, *noll(('x', '0'), ('x-5', '5'))),
         li(r'Kontroll med \(x=0\)', mt(r'0\cdot(0-5)=0'))],
        r'Lösningarna är \(x=0\) och \(x=5\).')


def u_2_133(g):
    a = [li(NOLL, *rader(r'2x+3=0', r'x=-\frac32'), mt(r'x-4=0'), mt(r'x=4'))]
    b = [li(NOLL, *rader(r'5x-10=0', r'x=2'), mt(r'x+1=0'), mt(r'x=-1'))]
    c = [li(NOLL, *rader(r'4x+1=0', r'x=-\frac14'), mt(r'2x-6=0'), mt(r'x=3'))]
    a.append(li(r'Kontroll med \(x=-\frac32\)', mt(r'2\cdot\left(-\frac32\right)+3=0')))
    b.append(li(r'Kontroll med \(x=2\)', mt(r'5\cdot2-10=0')))
    c.append(li(r'Kontroll med \(x=-\frac14\)', mt(r'4\cdot\left(-\frac14\right)+1=0')))
    return delf(g, (a, r'\(x=-\frac32\) eller \(x=4\).', r'Sätt \(2x+3\) och \(x-4\) lika med noll var för sig.'),
                (b, r'\(x=2\) eller \(x=-1\).', r'Vilket \(x\) gör \(5x-10\) till noll? Och \(x+1\)?'),
                (c, r'\(x=-\frac14\) eller \(x=3\).', r'Lös \(4x+1=0\) och \(2x-6=0\).'))


def u_2_134(g):
    a = [li(NOLL + ', här tre faktorer', *noll(('x', '0'), ('x+2', '-2'), ('x-5', '5')))]
    b = [li(NOLL + ', här tre faktorer', *noll(('x-1', '1'), ('x+4', '-4'))),
         li(r'Den tredje faktorn: \(2x-3=0\)', *rader(r'2x=3', r'x=\frac32'))]
    return delf(g, (a, r'\(x=-2\), \(x=0\) eller \(x=5\).', r'Tre faktorer ger tre möjligheter. Glöm inte faktorn \(x\).'),
                (b, r'\(x=-4\), \(x=1\) eller \(x=\frac32\).', r'Sätt var och en av de tre faktorerna lika med noll.'))


def u_2_151(g):
    return en(
        [li(r'Samla allt i vänsterledet utan att utveckla', mt(r'(2x-3)^2-5(2x-3)=0')),
         li(r'Bryt ut den gemensamma faktorn \(2x-3\)', mt(r'(2x-3)\big((2x-3)-5\big)=0'), mt(r'(2x-3)(2x-8)=0')),
         li(NOLL, *rader(r'2x-3=0', r'x=\frac32'), mt(r'2x-8=0'), mt(r'x=4')),
         li(r'Kontroll med \(x=4\)', mt(r'5^2=25'), mt(r'5\cdot5=25'))],
        r'\(x=3/2\) eller \(x=4\).')


def u_2_160(g):
    return en(
        [li(r'Bryt ut den gemensamma faktorn \(x\)', mt(r'x(x^2-9)=0')),
         li(KONJ, mt(r'x(x-3)(x+3)=0')),
         li(NOLL, *noll(('x', '0'), ('x-3', '3'), ('x+3', '-3'))),
         li(r'Kontroll med \(x=3\)', mt(r'27-9\cdot3=0'))],
        r'\(x=-3\), \(x=0\) eller \(x=3\).')


def u_2_256(g):
    a = [li(r'Bryt ut \(2x\), som finns i båda termerna', mt(r'2x(x-4)=0')),
         li(NOLL, *noll(('2x', '0'), ('x-4', '4')))]
    b = [li(r'Bryt ut \(4x\), som finns i båda termerna', mt(r'4x(x+3)=0')),
         li(NOLL, *noll(('4x', '0'), ('x+3', '-3')))]
    c = [li('Bryt ut 3', mt(r'3(x^2-9)=0')),
         li(KONJ, mt(r'3(x-3)(x+3)=0')),
         li(NOLL, *noll(('x-3', '3'), ('x+3', '-3')))]
    return delf(g, (a, r'\(x=0\) eller \(x=4\).', r'Vilken faktor finns i både \(2x^2\) och \(8x\)?'),
                (b, r'\(x=0\) eller \(x=-3\).', r'Bryt ut \(4x\) och använd nollproduktmetoden.'),
                (c, r'\(x=-3\) eller \(x=3\).', r'Bryt ut 3. Känner du igen \(x^2-9\)?'))


def u_2_519(g):
    return en(
        [li(NOLL, p('Vänsterledet är redan en produkt av två faktorer.')),
         li(r'Faktorn \(2x+3=0\)', *rader(r'2x=-3', r'x=-\frac32')),
         li(r'Faktorn \(x-5=0\)', mt(r'x=5'))],
        r'\(x=-\frac32\) eller \(x=5\).')


def u_2_520(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x(x+4)=0')),
         li(NOLL, *noll(('x', '0'), ('x+4', '-4'))),
         li(r'Kontroll med \(x=-4\)', mt(r'(-4)^2+4\cdot(-4)=16-16=0'))],
        r'\(x=0\) eller \(x=-4\)')


def u_2_521(g):
    a = [li(r'Bryt ut \(x\)', mt(r'x(x-9)=0')), li(NOLL, *noll(('x', '0'), ('x-9', '9')))]
    b = [li(r'Bryt ut \(x\)', mt(r'x(x+5)=0')), li(NOLL, *noll(('x', '0'), ('x+5', '-5')))]
    c = [li(r'Bryt ut \(4x\), så blir parentesen enkel', mt(r'4x(x-3)=0')),
         li(NOLL, *noll(('4x', '0'), ('x-3', '3')))]
    return delf(g, (a, r'\(x=0\) eller \(x=9\).', r'Båda termerna innehåller \(x\). Bryt ut det.'),
                (b, r'\(x=0\) eller \(x=-5\).', r'Bryt ut \(x\). När blir \(x+5\) noll?'),
                (c, r'\(x=0\) eller \(x=3\).', r'Både 4 och \(x\) går att bryta ut.'))


def u_2_531(g):
    return en(
        [li(r'Nollställen: \(f(x)=0\)', mt(r'(x-4)(x+1)=0')),
         li(NOLL, *noll(('x-4', '4'), ('x+1', '-1')))],
        r'\(x=-1\) och \(x=4\)')


def u_2_533(g):
    return en(
        [li(NOLL, *noll(('x', '0'), ('x+5', '-5'))),
         li(r'Kontroll med \(x=-5\)', mt(r'(-5)\cdot(-5+5)=(-5)\cdot0=0'))],
        r'\(x=0\) eller \(x=-5\)')


def u_2_609(g):
    return en(
        [li(r'Vänsterledet är produkten av \(x\) och \(x-6\)', p('Produkten är noll när någon av faktorerna är noll.')),
         li(NOLL, *noll(('x', '0'), ('x-6', '6')))],
        r'\(x=0\) eller \(x=6\)')


def u_2_729(g):
    return en(
        [li(r'Division med \((x-1)(x-2)\) kräver att den inte är noll',
            p(r'Lena tappar därför de lösningar där \(x-1=0\) eller \(x-2=0\).')),
         li('Samla allt i vänsterledet och bryt ut den gemensamma faktorn',
            p(r'Subtrahera högerledet. Båda termerna har faktorn \((x-1)(x-2)\), och det som blir kvar i parentesen är'),
            mt(r'(x-3)-(5-x)=2x-8'), mt(r'(x-1)(x-2)(2x-8)=0')),
         li(NOLL, *noll(('x-1', '1'), ('x-2', '2'), ('2x-8', '4'))),
         li(r'Kontroll med \(x=1\)', p(r'Båda leden innehåller faktorn \(x-1=0\), så båda är 0.'))],
        r'\(x=1,\;2\) eller \(4\)',
        t=r'<p>Lös ekvationen</p><p>\[(x-1)(x-2)(x-3)\]</p><p>\[=(x-1)(x-2)(5-x).\]</p>'
          r'<p>Lena delar båda leden med \((x-1)(x-2)\) och får bara lösningen \(x=4\). Vilka lösningar har ekvationen?</p>')


def u_2_749(g):
    return en(
        [li(r'Samla allt i vänsterledet: subtrahera \(4x\)', mt(r'x^3-4x=0'),
            p(r'Dela inte med \(x\), för då försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(x\)', mt(r'x(x^2-4)=0')),
         li(KONJ, mt(r'x(x-2)(x+2)=0')),
         li(NOLL, *noll(('x', '0'), ('x-2', '2'), ('x+2', '-2')))],
        r'\(x=-2\), \(x=0\) eller \(x=2\)')


def u_2_750(g):
    return en(
        [li(r'Samla allt i vänsterledet och bryt ut \(x-3\)', mt(r'(x-3)\big((x+1)-(2x-5)\big)=0'), mt(r'(x-3)(6-x)=0')),
         li(NOLL, *noll(('x-3', '3'), ('6-x', '6'))),
         li(r'Att dela med \(x-3\) tappar \(x=3\)',
            p(r'Den som delar båda leden med \(x-3\) får bara \(x+1=2x-5\), som ger \(x=6\).'))],
        r'\(x=3\) eller \(x=6\)')


def u_2_761(g):
    return en(
        [li(NOLL, p(r'\(x-2=0\) ger \(x=2\), som alltid är en lösning.'), p(r'Den andra faktorn ger \(x^2=a\).')),
         li(r'Antalet lösningar till \(x^2=a\) beror på tecknet på \(a\)',
            p(r'\(a\lt0\): inga lösningar. Ekvationen har då bara \(x=2\).'),
            p(r'\(a=0\): bara \(x=0\). Lösningarna blir 0 och 2, två stycken.'),
            p(r'\(a\gt0\): \(x=\pm\sqrt a\). Det blir tre olika lösningar, utom när en av dem är 2.')),
         li(r'\(\sqrt a=2\) ger \(a=4\)', p(r'Då är lösningarna \(x=2\) och \(x=-2\), två stycken.'))],
        r'\(a=0\) eller \(a=4\)')


def u_2_762(g):
    return en(
        [li(r'Produkten av 5, \(x\) och \(x+7\)', p('Konstanten 5 kan aldrig bli noll.')),
         li(NOLL, *noll(('x', '0'), ('x+7', '-7')))],
        r'\(x=0\) eller \(x=-7\)', t=r'<p>Lös ekvationen \(5x(x+7)=0\).</p>')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
