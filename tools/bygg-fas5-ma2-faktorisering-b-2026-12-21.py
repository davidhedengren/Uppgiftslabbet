r"""Kvalitetslyft fas 5, Ma2c: faktorisering, andra delen 1.1031–1.1047 och 1.1123–1.1131 (26 uppgifter, 2026-12-22).

Sju facit hade samma enda rubrik ”Bryt ut den största gemensamma faktorn” och en lång rad, och sex facit (1.1037,
1.1040, 1.1041, 1.1042, 1.1044, 1.1046) hade inga rubriker alls. Nollproduktmetoden skrevs med \quad-par, och
rubrikerna ”Nollproduktmetoden”, ”Bryt ut n” och ”Räkna ut de enkla faktorerna” sa inte vad som händer. Nu säger
rubriken vilken faktor som bryts ut och varför (talet som delar koefficienterna och potensen av \(x\) som finns i
alla termer), regeln står baklänges med vad \(a\) och \(b\) är, nollproduktmetoden ger en rad per faktor och
ekvationerna har en kontroll. Ledtrådar med x i vanlig text är skrivna som matematik. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-faktorisering-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'faktorisering'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'
K1B = r'Första kvadreringsregeln baklänges: \(a^2+2ab+b^2=(a+b)^2\)'
K2B = r'Andra kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par):
    return li(NOLL, *[p(rf'\({f}=0\) ger \(x={x}\).') for f, x in par])


def u_1_1031(g):
    return en(
        [li(r'5 delar både 5 och 15, så 5 är en gemensam faktor', mt(r'5x+15=5\cdot x+5\cdot3')),
         li('Skriv 5 framför parentesen', mt(r'=5(x+3)')),
         li('Kontroll: multiplicera in', mt(r'5(x+3)=5x+15'))],
        r'\(5(x+3)\)')


def u_1_1032(g):
    return en(
        [li(r'Båda termerna har faktorn \(x\)', mt(r'x^2+8x=x\cdot x+x\cdot8')),
         li(r'Skriv \(x\) framför parentesen', mt(r'=x(x+8)')),
         li('Kontroll: multiplicera in', mt(r'x(x+8)=x^2+8x'))],
        r'\(x(x+8)\)',
        r'Vilken faktor finns i både \(x^2\) och \(8x\)?')


def u_1_1033(g):
    return en(
        [li(r'7 delar 7 och 14, och båda termerna har \(x\)', mt(r'7x^2-14x=7x\cdot x-7x\cdot2')),
         li(r'Skriv \(7x\) framför parentesen', mt(r'=7x(x-2)')),
         li('Kontroll: multiplicera in', mt(r'7x(x-2)=7x^2-14x'))],
        r'\(7x(x-2)\)',
        r'Både 7 och \(x\) finns i båda termerna.')


def u_1_1034(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(81=9^2\)', mt(r'x^2-81=x^2-9^2')),
         li(KONJ + r' med \(a=x\) och \(b=9\)', mt(r'=(x-9)(x+9)'))],
        r'\((x-9)(x+9)\)')


def u_1_1035(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(16x^2=(4x)^2\) och \(1=1^2\)', mt(r'16x^2-1=(4x)^2-1^2')),
         li(KONJ + r' med \(a=4x\) och \(b=1\)', mt(r'=(4x-1)(4x+1)'))],
        r'\((4x-1)(4x+1)\)')


def u_1_1036(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(25=5^2\)',
            p(r'Mittentermen stämmer: \(2\cdot x\cdot5=10x\).')),
         li(K1B + r' med \(a=x\) och \(b=5\)', mt(r'x^2+10x+25=(x+5)^2'))],
        r'\((x+5)^2\)')


def u_1_1037(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(4x^2=(2x)^2\) och \(9=3^2\)',
            p(r'Mittentermen stämmer: \(2\cdot2x\cdot3=12x\).')),
         li(K1B + r' med \(a=2x\) och \(b=3\)', mt(r'4x^2+12x+9=(2x+3)^2')),
         li(r'Kontroll med första kvadreringsregeln', mt(r'(2x+3)^2=4x^2+12x+9'))],
        r'\((2x+3)^2\)')


def u_1_1038(g):
    return en(
        [li(r'Bryt ut 2, som delar både 2 och 50', mt(r'2x^2-50=2(x^2-25)')),
         li(KONJ + r' med \(a=x\) och \(b=5\)', mt(r'x^2-25=(x-5)(x+5)')),
         li('Tre faktorer: talet 2 och två parenteser', mt(r'2x^2-50=2(x-5)(x+5)'))],
        r'\(2(x-5)(x+5)\)')


def u_1_1039(g):
    return en(
        [li(r'Båda termerna har faktorn \(x\)', mt(r'x^3-4x=x(x^2-4)')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'x^2-4=(x-2)(x+2)')),
         li('Sätt ihop faktorerna', mt(r'x^3-4x=x(x-2)(x+2)'))],
        r'\(x(x-2)(x+2)\)',
        r'Bryt ut \(x\) först. Kan parentesen faktoriseras med konjugatregeln?')


def u_1_1040(g):
    return en(
        [li(r'Bryt ut \(x\), som finns i båda termerna', mt(r'x^2-7x=x(x-7)'), mt(r'x(x-7)=0')),
         noll(('x', '0'), ('x-7', '7')),
         li(r'Kontroll med \(x=7\)', mt(r'7^2-7\cdot7=0'))],
        r'\(x=0\) eller \(x=7\)')


def u_1_1041(g):
    return en(
        [li(r'Vänsterledet är redan en produkt av \(x-3\) och \(x+8\)', p('Produkten är noll när någon av faktorerna är noll.')),
         noll(('x-3', '3'), ('x+8', '-8')),
         li(r'Kontroll med \(x=-8\)', mt(r'(-8-3)(-8+8)=-11\cdot0=0'))],
        r'\(x=3\) eller \(x=-8\)')


def u_1_1042(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=6\)', mt(r'x^2-36=(x-6)(x+6)'), mt(r'(x-6)(x+6)=0')),
         noll(('x-6', '6'), ('x+6', '-6')),
         li(r'Kontroll med \(x=6\) och \(x=-6\)', mt(r'6^2-36=0'), mt(r'(-6)^2-36=0'))],
        r'\(x=\pm6\)')


def u_1_1043(g):
    return en(
        [li(r'Bryt ut 3, som delar både 12 och 3', mt(r'12x^2-3=3(4x^2-1)')),
         li(KONJ + r' med \(a=2x\) och \(b=1\)', mt(r'4x^2-1=(2x)^2-1^2'), mt(r'=(2x-1)(2x+1)')),
         li('Sätt ihop faktorerna', mt(r'12x^2-3=3(2x-1)(2x+1)'),
            p(r'\(3(4x^2-1)\) är inte färdigt, eftersom parentesen kan faktoriseras vidare.'))],
        r'\(3(2x-1)(2x+1)\)')


def u_1_1044(g):
    return en(
        [li(r'5 delar 10 och 15, och \(x^2\) är den högsta potens som finns i båda termerna',
            mt(r'10x^3=5x^2\cdot2x'), mt(r'15x^2=5x^2\cdot3')),
         li(r'Bryt ut \(5x^2\)', mt(r'10x^3+15x^2=5x^2(2x+3)')),
         li('Kontroll: multiplicera in', mt(r'5x^2(2x+3)=10x^3+15x^2'))],
        r'\(5x^2(2x+3)\)',
        r'Vilket tal och vilken potens av \(x\) finns i båda termerna?')


def u_1_1045(g):
    return en(
        [li(KONJ + r' med \(a=53\) och \(b=47\)', mt(r'53^2-47^2=(53-47)(53+47)')),
         li(r'Parenteserna blir \(6\) och \(100\)', mt(r'=6\cdot100=600'))],
        r'600',
        r'Skriv \(53^2-47^2\) som \((a-b)(a+b)\). Vad blir \(53-47\) och \(53+47\)?')


def u_1_1046(g):
    return en(
        [li(r'Samla allt i vänsterledet i stället för att dela med \(x\)', mt(r'3x^2-12x=0'),
            p(r'Delar du med \(x\) försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(3x\), som finns i båda termerna', mt(r'3x(x-4)=0')),
         noll(('3x', '0'), ('x-4', '4')),
         li(r'Kontroll med \(x=4\)', mt(r'3\cdot16=48'), mt(r'12\cdot4=48'))],
        r'\(x=0\) eller \(x=4\)',
        r'Dela inte med \(x\), då tappar du en lösning. Samla allt i vänsterledet och bryt ut \(3x\).')


def u_1_1047(g):
    return en(
        [li(r'Det största tal som delar både 8 och 12 är 4', p(r'Båda termerna har också faktorn \(x\).')),
         li(r'Den största gemensamma faktorn är \(4x\)', mt(r'8x^2+12x=4x\cdot2x+4x\cdot3'), mt(r'=4x(2x+3)'))],
        r'\(4x\)',
        r'Vilket är det största tal som delar både 8 och 12? Finns \(x\) i båda termerna?')


def u_1_1123(g):
    return en(
        [li('Bryt ut 3, som delar 3, 12 och 12', mt(r'3x^2+12x+12=3(x^2+4x+4)')),
         li(K1B + r' med \(a=x\) och \(b=2\)', p(r'\(4=2^2\) och \(2\cdot x\cdot2=4x\).'), mt(r'x^2+4x+4=(x+2)^2')),
         li('Sätt ihop faktorerna', mt(r'3x^2+12x+12=3(x+2)^2'))],
        r'\(3(x+2)^2\)')


def u_1_1124(g):
    return en(
        [li('Samla allt i vänsterledet', mt(r'4x^2-9=0')),
         li(KONJ + r' med \(a=2x\) och \(b=3\)', mt(r'(2x)^2-3^2=(2x-3)(2x+3)'), mt(r'(2x-3)(2x+3)=0')),
         li(NOLL, p(r'\(2x-3=0\) ger \(x=1{,}5\).'), p(r'\(2x+3=0\) ger \(x=-1{,}5\).')),
         li(r'Kontroll med \(x=1{,}5\)', mt(r'4\cdot1{,}5^2=4\cdot2{,}25=9'))],
        r'\(x=\pm1{,}5\)')


def u_1_1125(g):
    return en(
        [li('Bryt ut 3, som delar både 12 och 27', mt(r'12x^2-27=3(4x^2-9)')),
         li(KONJ + r' med \(a=2x\) och \(b=3\)', mt(r'4x^2-9=(2x-3)(2x+3)')),
         li('Sätt ihop faktorerna', mt(r'12x^2-27=3(2x-3)(2x+3)'))],
        r'\(3(2x-3)(2x+3)\)',
        r'Vilket är det största tal som delar både 12 och 27? Kan parentesen sedan faktoriseras vidare?')


def u_1_1126(g):
    return en(
        [li(r'Bryt ut \(5x\): 5 delar 5, 20 och 20, och alla termer har \(x\)', mt(r'5x^3-20x^2+20x'),
            mt(r'=5x(x^2-4x+4)')),
         li(K2B + r' med \(a=x\) och \(b=2\)', p(r'\(4=2^2\) och \(2\cdot x\cdot2=4x\).'), mt(r'x^2-4x+4=(x-2)^2')),
         li('Sätt ihop faktorerna', mt(r'5x^3-20x^2+20x=5x(x-2)^2'))],
        r'\(5x(x-2)^2\)')


def u_1_1127(g):
    return en(
        [li(r'Samla allt i ett led i stället för att dela med \(x\)', mt(r'x^3-25x=0'),
            p(r'Delar du med \(x\) försvinner lösningen \(x=0\).')),
         li(r'Bryt ut \(x\)', mt(r'x(x^2-25)=0')),
         li(KONJ + r' med \(a=x\) och \(b=5\)', mt(r'x(x-5)(x+5)=0')),
         noll(('x', '0'), ('x-5', '5'), ('x+5', '-5')),
         li(r'Kontroll med \(x=-5\)', mt(r'(-5)^3=-125'), mt(r'25\cdot(-5)=-125'))],
        r'\(x=0\), \(x=5\) eller \(x=-5\)',
        r'Dela inte med \(x\). Samla allt i ett led och faktorisera.')


def u_1_1128(g):
    return en(
        [li(r'Samla allt i ett led i stället för att dela med \(x-2\)', mt(r'(x-2)^2-3(x-2)=0')),
         li(r'Bryt ut den gemensamma faktorn \(x-2\)', mt(r'(x-2)\big((x-2)-3\big)=0'), mt(r'(x-2)(x-5)=0')),
         noll(('x-2', '2'), ('x-5', '5')),
         li(r'Kontroll med \(x=5\)', mt(r'(5-2)^2=9'), mt(r'3\cdot(5-2)=9'))],
        r'\(x=2\) eller \(x=5\)')


def u_1_1129(g):
    return en(
        [li(r'Bryt ut \(n\), som finns i båda termerna', mt(r'n^2-n=n(n-1)')),
         li(r'\(n-1\) och \(n\) är två heltal i följd, och ett av dem är jämnt',
            p(r'En produkt med en jämn faktor är jämn.')),
         li(r'Exempel med \(n=3\) och \(n=4\)', mt(r'3\cdot2=6'), mt(r'4\cdot3=12'))],
        r'\(n^2-n=n(n-1)\) är produkten av två på varandra följande heltal.')


def u_1_1130(g):
    return en(
        [li(r'Bryt ut \(2x\): 2 delar 2, 8 och 8, och alla termer har \(x\)', mt(r'2x(x^2-4x+4)=0')),
         li(K2B + r' med \(a=x\) och \(b=2\)', mt(r'2x(x-2)^2=0')),
         noll(('2x', '0'), ('x-2', '2')),
         li(r'Kontroll med \(x=2\)', mt(r'2\cdot8-8\cdot4+8\cdot2'), mt(r'=16-32+16=0'))],
        r'\(x=0\) eller \(x=2\)')


def u_1_1131(g):
    return en(
        [li('Bryt ut den gemensamma faktorn 3', mt(r'3\cdot17^2-3\cdot13^2=3(17^2-13^2)')),
         li(KONJ + r' med \(a=17\) och \(b=13\)', mt(r'=3(17-13)(17+13)')),
         li(r'Parenteserna blir \(4\) och \(30\)', mt(r'=3\cdot4\cdot30=360'))],
        r'360')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
