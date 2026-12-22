r"""Kvalitetslyft fas 5, Ma2c: faktorisering, första delen 1.44–6.02 (24 uppgifter, 2026-12-21).

Sju uppgifter delade ledtråden ”Leta först efter en gemensam faktor. Kontrollera sedan om det som återstår kan
faktoriseras vidare.”, även när det inte fanns någon gemensam faktor (1.44, 1.53, 1.86). Många steg saknade rubrik
(”Uttrycket är en differens av två kvadrater:”, ”Konjugatregeln baklänges ger”), svaret stod ibland bara i fetstil
mitt i facit, nollproduktmetoden skrevs som ⇒-kedjor, och 6.02 hade ingen steglista. Delkorten i 1.52, 1.136 och
1.256 hade bara en rad utan uträkning. Nu står regeln baklänges i rubriken med vad \(a\) och \(b\) är, den
gemensamma faktorn motiveras, nollproduktmetoden ger en rad per faktor, och ekvationerna avslutas med en kontroll.
1.307 har fått rubriker i alla tre delar. Ledtrådarna är skrivna för varje uppgift. ”Endast svar krävs.” är
borttaget ur 1.280, som fick en ny formulering så att den inte blir en kopia av 1.310. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-faktorisering-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'faktorisering'
KONJ = r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\)'
K1B = r'Första kvadreringsregeln baklänges: \(a^2+2ab+b^2=(a+b)^2\)'
K2B = r'Andra kvadreringsregeln baklänges: \(a^2-2ab+b^2=(a-b)^2\)'
NOLL = 'Nollproduktmetoden: produkten är noll bara om någon faktor är noll'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def noll(*par, v='x'):
    return li(NOLL, *[p(rf'\({f}=0\) ger \({v}={x}\).') for f, x in par])


def u_1_44(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(25=5^2\)', mt(r'x^2-25=x^2-5^2')),
         li(KONJ + r' med \(a=x\) och \(b=5\)', mt(r'x^2-5^2=(x-5)(x+5)')),
         li('Kontroll med konjugatregeln', mt(r'(x-5)(x+5)=x^2-25'))],
        r'\((x-5)(x+5)\)',
        r'Det finns ingen gemensam faktor. Är \(x^2\) och 25 båda kvadrater?')


def u_1_45(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(9x^2=(3x)^2\) och \(25=5^2\)', mt(r'9x^2-25=(3x)^2-5^2')),
         li(KONJ + r' med \(a=3x\) och \(b=5\)', mt(r'(3x)^2-5^2=(3x-5)(3x+5)')),
         li('Kontroll med konjugatregeln', mt(r'(3x-5)(3x+5)=9x^2-25'))],
        r'\((3x-5)(3x+5)\)')


def u_1_47(g):
    return en(
        [li(KONJ + r' med \(a=n+2\) och \(b=n\)', mt(r'(n+2)^2-n^2'), mt(r'=\big((n+2)-n\big)\big((n+2)+n\big)')),
         li(r'Parenteserna blir \(2\) och \(2n+2\)', mt(r'=2(2n+2)'), mt(r'=4(n+1)')),
         li(r'\(n\) är udda, så \(n+1\) är jämnt', p(r'Skriv \(n+1=2k\), där \(k\) är ett heltal.'), mt(r'4(n+1)=4\cdot2k=8k')),
         li(r'Exempel med \(n=3\)', mt(r'5^2-3^2=25-9=16=8\cdot2'))],
        r'\((n+2)^2-n^2=4(n+1)=8k\), som är delbart med 8.')


def u_1_50(g):
    return en(
        [li(r'Största gemensamma faktorn: 4 delar 4 och 12, och båda termerna har \(x\)', p(r'Bryt ut \(4x\).'),
            mt(r'4x^2-12x=4x\cdot x-4x\cdot3')),
         li(r'Skriv \(4x\) framför parentesen', mt(r'=4x(x-3)')),
         li('Kontroll: multiplicera in', mt(r'4x(x-3)=4x^2-12x'))],
        r'\(4x(x-3)\)',
        r'Vilket är det största tal som delar både 4 och 12? Har båda termerna också faktorn \(x\)?')


def u_1_51(g):
    return en(
        [li(r'Bryt ut den gemensamma faktorn \(2x\)', mt(r'2x^3-18x=2x(x^2-9)')),
         li(KONJ + r' med \(a=x\) och \(b=3\)', mt(r'x^2-9=(x-3)(x+3)'), mt(r'2x(x-3)(x+3)=0')),
         noll(('2x', '0'), ('x-3', '3'), ('x+3', '-3')),
         li(r'Kontroll med \(x=3\)', mt(r'2\cdot27-18\cdot3=54-54=0'))],
        r'\(x=-3\), \(x=0\) eller \(x=3\).',
        r'Bryt först ut \(2x\). Kan det som blir kvar i parentesen faktoriseras med konjugatregeln?')


def u_1_52(g):
    a = [li(r'Största gemensamma faktorn: 6 delar 12 och 18, och båda termerna har \(x\)',
            mt(r'12x^2-18x=6x\cdot2x-6x\cdot3')),
         li(r'Skriv \(6x\) framför parentesen', mt(r'=6x(2x-3)'))]
    b = [li(r'Båda termerna är kvadrater: \(9x^2=(3x)^2\) och \(25=5^2\)', mt(r'9x^2-25=(3x)^2-5^2')),
         li(KONJ + r' med \(a=3x\) och \(b=5\)', mt(r'=(3x-5)(3x+5)'))]
    return delf(g, (a, r'\(6x(2x-3)\)', r'Vilket är det största tal som delar både 12 och 18? Glöm inte faktorn \(x\).'),
                (b, r'\((3x-5)(3x+5)\)', r'Skriv \(9x^2\) och 25 som kvadrater och använd konjugatregeln baklänges.'))


def u_1_53(g):
    return en(
        [li(r'Faktorisera: sök två tal med produkten 24 och summan \(-11\)', p(r'\(-3\cdot(-8)=24\) och \(-3+(-8)=-11\).'),
            mt(r'x^2-11x+24=(x-3)(x-8)')),
         li(r'Ekvationen blir en produkt lika med noll', mt(r'(x-3)(x-8)=0')),
         noll(('x-3', '3'), ('x-8', '8')),
         li(r'Kontroll med \(x=3\) och \(x=8\)', mt(r'9-33+24=0'), mt(r'64-88+24=0'))],
        r'\(x=3\) eller \(x=8\).',
        r'Sök två tal vars produkt är 24 och vars summa är \(-11\). Skriv vänsterledet som \((x-\ldots)(x-\ldots)\).')


def u_1_70(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(49=7^2\)',
            p(r'Mittentermen \(-14x=-2\cdot x\cdot7\) passar andra kvadreringsregeln.')),
         li(K2B + r' med \(a=x\) och \(b=7\)', mt(r'x^2-14x+49=(x-7)^2')),
         li(r'Kontroll med andra kvadreringsregeln', mt(r'(x-7)^2=x^2-14x+49'))],
        r'\((x-7)^2\)',
        r'Vilket tal har kvadraten 49? Stämmer mittentermen med \(2\cdot x\cdot\) det talet?')


def u_1_86(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(4y^2=(2y)^2\)', mt(r'(x-3)^2-4y^2=(x-3)^2-(2y)^2')),
         li(KONJ + r' med \(a=x-3\) och \(b=2y\)', mt(r'=\big((x-3)-2y\big)\big((x-3)+2y\big)')),
         li('Ta bort de inre parenteserna', mt(r'=(x-3-2y)(x-3+2y)'))],
        r'\((x-3-2y)(x-3+2y)\)',
        r'Skriv \(4y^2\) som en kvadrat. Låt hela \((x-3)\) vara den ena termen i konjugatregeln.')


def u_1_96(g):
    return en(
        [li(r'Största gemensamma faktorn: 3 delar 6 och 9, och båda termerna har \(x\)',
            mt(r'6x^2+9x=3x\cdot2x+3x\cdot3')),
         li(r'Skriv \(3x\) framför parentesen', mt(r'=3x(2x+3)')),
         li('Kontroll: multiplicera in', mt(r'3x(2x+3)=6x^2+9x'))],
        r'\(3x(2x+3)\)',
        r'Vilket är det största tal som delar både 6 och 9? Har båda termerna också faktorn \(x\)?')


def u_1_136(g):
    a = [li(r'Om \(x-4\) är en faktor blir uttrycket 0 när \(x=4\)', mt(r'4^2+4k+24=0')),
         li(r'Lös ut \(k\)', *rader(r'16+4k+24=0', r'4k=-40', r'k=-10'))]
    b = [li(r'Sök två tal med produkten 24 och summan \(-10\)', p(r'\(-4\cdot(-6)=24\) och \(-4+(-6)=-10\).')),
         li(r'Skriv uttrycket som en produkt', mt(r'x^2-10x+24=(x-4)(x-6)')),
         li('Kontroll: multiplicera ut', mt(r'(x-4)(x-6)'), mt(r'=x^2-6x-4x+24'), mt(r'=x^2-10x+24'))]
    return delf(g, (a, r'\(k=-10\)', r'Om \(x-4\) är en faktor, vilket värde på \(x\) gör då uttrycket till 0?'),
                (b, r'\((x-4)(x-6)\)', r'Sök två tal vars produkt är 24 och vars summa är \(-10\).'))


def u_1_143(g):
    return en(
        [li(r'Bryt ut den gemensamma faktorn \(3x\)', mt(r'3x^3-12x=3x(x^2-4)')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'x^2-4=(x-2)(x+2)'), mt(r'3x(x-2)(x+2)=0')),
         noll(('3x', '0'), ('x-2', '2'), ('x+2', '-2')),
         li(r'Kontroll med \(x=-2\)', mt(r'3\cdot(-8)-12\cdot(-2)'), mt(r'=-24+24=0'))],
        r'\(x=-2\), \(x=0\) eller \(x=2\).')


def u_1_204(g):
    return en(
        [li(r'Faktorisera: \(2x^2\) ger faktorerna \(2x\) och \(x\), och 3 ger 1 och 3',
            p(r'Pröva så att mittentermen blir \(7x\):'), mt(r'2x^2+7x+3=(2x+1)(x+3)')),
         li('Kontroll: multiplicera ut', mt(r'(2x+1)(x+3)'), mt(r'=2x^2+6x+x+3'), mt(r'=2x^2+7x+3')),
         li(NOLL, p(r'\(2x+1=0\) ger \(x=-\frac{1}{2}\).'), p(r'\(x+3=0\) ger \(x=-3\).'))],
        r'\(x=-\frac12\) eller \(x=-3\).')


def u_1_221(g):
    return en(
        [li(r'Största gemensamma faktorn: 3 delar 12 och 27, och båda termerna har \(x\)',
            mt(r'12x^2-27x=3x\cdot4x-3x\cdot9')),
         li(r'Skriv \(3x\) framför parentesen', mt(r'=3x(4x-9)')),
         li(r'\(4x-9\) kan inte faktoriseras vidare', p(r'4 och 9 har ingen gemensam faktor större än 1.'))],
        r'\(3x(4x-9)\)')


def u_1_253(g):
    a = facit([li(KONJ + r' med \(a=2n+1\) och \(b=2n-1\)', mt(r'(2n+1)^2-(2n-1)^2'),
                  mt(r'=\big((2n+1)-(2n-1)\big)\cdot'), mt(r'\big((2n+1)+(2n-1)\big)')),
               li(r'Parenteserna blir \(2\) och \(4n\)', mt(r'=2\cdot4n=8n')),
               li(r'\(8n\) är 8 gånger ett heltal', p(r'Skillnaden är därför alltid delbar med 8.'))],
              r'Skillnaden är \(8n\), som alltid är delbar med 8.')
    b = facit([li(r'\(8n\) är delbart med 16 när \(n\) är delbart med 2', mt(r'8n=16\cdot\frac{n}{2}')),
               li(r'Exempel med \(n=1\) och \(n=2\)', mt(r'3^2-1^2=8'), mt(r'5^2-3^2=16'))],
              r'Skillnaden är delbar med 16 precis när \(n\) är jämnt.')
    return dict(s=delad([a, b]))


def u_1_254(g):
    return en(
        [li(r'Största gemensamma faktorn: 2 delar 8 och 18, och båda termerna har \(x\)', mt(r'8x^3-18x=2x(4x^2-9)')),
         li(KONJ + r' med \(a=2x\) och \(b=3\)', mt(r'4x^2-9=(2x)^2-3^2'), mt(r'=(2x-3)(2x+3)')),
         li('Sätt ihop faktorerna', mt(r'8x^3-18x=2x(2x-3)(2x+3)'))],
        r'\(2x(2x-3)(2x+3)\)')


def u_1_255(g):
    return en(
        [li(K1B + r' med \(a=x\) och \(b=3\)', mt(r'x^2+6x+9=(x+3)^2')),
         li('Nu är uttrycket en differens av två kvadrater', mt(r'x^2+6x+9-y^2=(x+3)^2-y^2')),
         li(KONJ + r' med \(a=x+3\) och \(b=y\)', mt(r'=(x+3-y)(x+3+y)'))],
        r'\((x+3-y)(x+3+y)\)')


def u_1_256(g):
    a = [li(r'Största gemensamma faktorn: 5 delar 15 och 10, och båda termerna har \(x\)',
            mt(r'15x^2+10x=5x\cdot3x+5x\cdot2')),
         li(r'Skriv \(5x\) framför parentesen', mt(r'=5x(3x+2)'))]
    b = [li(r'Båda termerna är kvadrater: \(36=6^2\)', mt(r'x^2-36=x^2-6^2')),
         li(KONJ + r' med \(a=x\) och \(b=6\)', mt(r'=(x-6)(x+6)'))]
    return delf(g, (a, r'\(5x(3x+2)\)', r'Vilket är det största tal som delar både 15 och 10? Glöm inte faktorn \(x\).'),
                (b, r'\((x-6)(x+6)\)', r'Vilket tal har kvadraten 36? Använd konjugatregeln baklänges.'))


def u_1_280(g):
    ut = en(
        [li(r'Bryt ut den gemensamma faktorn 6', mt(r'6x^2-24=6(x^2-4)')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'x^2-4=(x-2)(x+2)')),
         li('Sätt ihop faktorerna och kontrollera', mt(r'6(x-2)(x+2)=6(x^2-4)'), mt(r'=6x^2-24'))],
        r'\(6(x-2)(x+2)\)')
    ut['t'] = r'<p>Faktorisera uttrycket fullständigt.</p><p>\[6x^2-24\]</p>'
    return ut


def u_1_307(g):
    a = facit([li(KONJ + r' med \(a=2^{10}\) och \(b=1\)', mt(r'2^{20}-1=(2^{10})^2-1^2'),
                  mt(r'=(2^{10}-1)(2^{10}+1)'), mt(r'=1023\cdot1025')),
               li(r'Samma regel på \(1023=2^{10}-1\) med \(a=2^5\) och \(b=1\)', mt(r'1023=(2^5-1)(2^5+1)'),
                  mt(r'=31\cdot33=3\cdot11\cdot31')),
               li(r'1025 slutar på 5', mt(r'1025=25\cdot41=5^2\cdot41')),
               li('Alla primtalsfaktorer', mt(r'2^{20}-1=3\cdot5^2\cdot11\cdot31\cdot41')),
               li(r'41 är ett primtal', p(r'41 är inte delbart med 2, 3 eller 5, och \(7^2\gt 41\).'))],
              '41.')
    b = facit([li('Ett primtal är inte en produkt av två heltal som båda är större än 1',
                  p('Faktorisera därför och undersök när den mindre faktorn är 1.')),
               li(r'Faktorisera: sök två tal med produkten \(-8\) och summan 2', p(r'\(4\cdot(-2)=-8\) och \(4+(-2)=2\).'),
                  mt(r'n^2+2n-8=(n+4)(n-2)')),
               li(r'Pröva \(n=1\) och \(n=2\)', mt(r'n=1:\ 5\cdot(-1)=-5'), mt(r'n=2:\ 6\cdot0=0'),
                  p('Inget av dem är ett primtal.')),
               li(r'För \(n\ge3\) är \(n+4\ge7\), så \(n-2\) måste vara 1', mt(r'n-2=1'), mt(r'n=3:\ 7\cdot1=7'),
                  p(r'För \(n\ge4\) är båda faktorerna minst 2.'))],
              r'\(n=3\).')
    c = facit([li(r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(n^2+2)^2=n^4+4n^2+4'),
                  mt(r'(n^2+2)^2-(2n)^2'), mt(r'=n^4+4n^2+4-4n^2'), mt(r'=n^4+4')),
               li(KONJ + r' med \(a=n^2+2\) och \(b=2n\)', mt(r'n^4+4'), mt(r'=(n^2+2-2n)(n^2+2+2n)'),
                  mt(r'=(n^2-2n+2)(n^2+2n+2)')),
               li(r'Den mindre faktorn \(n^2-2n+2=(n-1)^2+1\) är 1 bara när \(n=1\)', mt(r'n=1:\ 1^4+4=5'),
                  p('5 är ett primtal.')),
               li(r'För \(n\ge2\) är båda faktorerna minst 2', mt(r'3^4+4=85=5\cdot17'))],
              r'\(n=1\).')
    return dict(s=delad([a, b, c]))


def u_1_310(g):
    return en(
        [li(r'Bryt ut den gemensamma faktorn 6', p('6 delar både 6 och 24.'), mt(r'6x^2-24=6(x^2-4)')),
         li(KONJ + r' med \(a=x\) och \(b=2\)', mt(r'x^2-4=x^2-2^2'), mt(r'=(x-2)(x+2)'))],
        r'\(6(x-2)(x+2)\).')


def u_1_311(g):
    return en(
        [li(r'Bryt ut \(2x\), som finns i båda termerna', mt(r'2x^3-18x=2x(x^2-9)')),
         li(r'Faktorisera \(x^2-9\) med konjugatregeln: \(a^2-b^2=(a-b)(a+b)\)', mt(r'2x(x^2-9)=2x(x-3)(x+3)'),
            mt(r'2x(x-3)(x+3)=0')),
         noll(('2x', '0'), ('x-3', '3'), ('x+3', '-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'2\cdot(-27)-18\cdot(-3)'), mt(r'=-54+54=0'))],
        r'\(x=-3\), \(x=0\) eller \(x=3\).')


def u_1_346(g):
    return en(
        [li('Gruppera termerna parvis och bryt ut ur varje par', mt(r'x^3-2x^2=x^2(x-2)'), mt(r'-9x+18=-9(x-2)')),
         li(r'Båda paren har faktorn \(x-2\)', mt(r'x^2(x-2)-9(x-2)'), mt(r'=(x-2)(x^2-9)')),
         li(KONJ + r' med \(a=x\) och \(b=3\)', mt(r'(x-2)(x^2-9)'), mt(r'=(x-2)(x-3)(x+3)')),
         noll(('x-2', '2'), ('x-3', '3'), ('x+3', '-3')),
         li(r'Kontroll med \(x=-3\)', mt(r'-27-18+27+18=0'))],
        r'\(x=-3\), \(x=2\) eller \(x=3\)')


def u_6_02(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(9=3^2\)',
            p(r'Mittentermen \(-6x=-2\cdot x\cdot3\) passar andra kvadreringsregeln.')),
         li(K2B + r' med \(a=x\) och \(b=3\)', mt(r'x^2-6x+9=(x-3)^2')),
         li('Som produkt av förstagradsfaktorer', mt(r'(x-3)^2=(x-3)(x-3)'))],
        r'\((x-3)^2\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
