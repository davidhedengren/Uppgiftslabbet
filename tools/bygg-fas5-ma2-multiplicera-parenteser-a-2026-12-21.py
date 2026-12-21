r"""Kvalitetslyft fas 5, Ma2c: multiplicera parenteser, första delen 1.01–1.337 (20 uppgifter, 2026-12-21).

Facit hade allmänna rubriker (”Multiplicera parenteserna”, ”Multiplicera varje term i den första parentesen med varje
term i den andra”), steg utan rubriker, \qquad-par och en lista utanför steglistan (1.337). 1.134 och 1.196 hade bara
meningen ”Använd distributiva lagen” som huvudfacit, och 1.83 hade svarsraden ”et är \(5x-12\)”. Nu säger rubriken
vilka termer som multipliceras eller slås ihop, och varje produkt står på en egen rad. Uppgifter med konstanter
jämför koefficienterna en i taget och slutar med en kontroll. Ledtrådarna är skrivna för just uppgiften i stället för
den gemensamma meningen ”Multiplicera varje term i den ena parentesen med varje term i den andra”, och \(2x\) och
\(-5\) står som matematik. ”Endast svar krävs.” är borttaget ur 1.01, 1.83, 1.241 och 1.242. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-multiplicera-parenteser-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'multiplicera_parenteser'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def byt(g, gammalt, nytt):
    assert g['t'].count(gammalt) == 1, g['id']
    return g['t'].replace(gammalt, nytt)


def utan(g, fras):
    assert g['t'].count(fras) == 1, g['id']
    return g['t'].replace(fras, '')


def u_1_01(g):
    ut = en(
        [li(r'Multiplicera \(x\) och \(-7\) med båda termerna i \((x+3)\)', mt(r'(x-7)(x+3)'), mt(r'=x^2+3x-7x-21')),
         li(r'Slå ihop \(3x\) och \(-7x\)', mt(r'3x-7x=-4x'))],
        r'\(x^2-4x-21\)',
        r'Multiplicera \(x\) med båda termerna i \((x+3)\) och sedan \(-7\) med båda termerna.')
    ut['t'] = byt(g, r'<p>Utveckla och förenkla \((x-7)(x+3)\).</p><p>Endast svar krävs.</p>',
                  r'<p>Skriv \((x-7)(x+3)\) utan parenteser och förenkla.</p>')
    return ut


def u_1_02(g):
    a = [li(r'Utveckla med \(a\) kvar', mt(r'(x+a)(x-4)'), mt(r'=x^2-4x+ax-4a'), mt(r'=x^2+(a-4)x-4a')),
         li(r'\(x\)-termen försvinner när dess koefficient är 0', *rader(r'a-4=0', r'a=4'))]
    b = [li(r'Sätt in \(a=4\): produkten blir ett konjugatpar', mt(r'(x+4)(x-4)'), mt(r'=x^2-4x+4x-16'), mt(r'=x^2-16'))]
    ut = delf(g, (a, r'\(a=4\)', r'Utveckla produkten med \(a\) kvar. Vilken koefficient får \(x\)-termen?'),
              (b, r'\(x^2-16\)', r'Sätt in \(a=4\) och multiplicera ut. Vad händer med \(x\)-termerna?'))
    ut['s'] = facit(a + b, r'a) \(a=4\) b) \(x^2-16\)')
    return ut


def u_1_03(g):
    return en(
        [li(r'Multiplicera \(2a\) och 5 med båda termerna i \((a-4)\)', mt(r'(2a+5)(a-4)'), mt(r'=2a^2-8a+5a-20')),
         li(r'Slå ihop \(-8a\) och \(5a\)', mt(r'-8a+5a=-3a'))],
        r'\(2a^2-3a-20\)',
        r'Multiplicera \(2a\) med båda termerna i den andra parentesen och sedan 5 med båda termerna.')


def u_1_04(g):
    return en(
        [li(r'Konjugatregeln: \((x+a)(x-a)=x^2-a^2\)', mt(r'(x+a)(x-a)=x^2-a^2')),
         li(r'Kvadreringsregeln: \((x+2)^2=x^2+4x+4\)', mt(r'(x+2)^2=x^2+4x+4')),
         li('Lägg ihop de två delarna', mt(r'x^2-a^2+x^2+4x+4'), mt(r'=2x^2+4x+4-a^2')),
         li(r'Konstanttermen \(4-a^2\) ska vara \(-5\)', *rader(r'4-a^2=-5', r'a^2=9', r'a=\pm3'))],
        r'Uttrycket är \(2x^2+4x+4-a^2\), och \(a=3\) eller \(a=-3\).',
        r'Förenkla de två produkterna var för sig. Vilka termer saknar \(x\)?')


def u_1_05(g):
    return en(
        [li(r'Multiplicera ut \((x+6)(x-1)\)', mt(r'(x+6)(x-1)'), mt(r'=x^2-x+6x-6'), mt(r'=x^2+5x-6')),
         li(r'Dra bort \(x^2\): \(x^2\)-termerna tar ut varandra', mt(r'x^2+5x-6-x^2=5x-6'))],
        r'\(5x-6\)',
        r'Multiplicera ut parenteserna först. Vad händer med \(x^2\)-termerna?')


def u_1_06(g):
    return en(
        [li(r'Utveckla vänsterledet med \(b\) kvar', mt(r'(x+b)(x-4)'), mt(r'=x^2-4x+bx-4b'), mt(r'=x^2+(b-4)x-4b')),
         li(r'\(x\)-koefficienterna ska vara lika', *rader(r'b-4=3', r'b=7')),
         li(r'Kontroll av konstanttermen: \(-4b=-28\)', mt(r'-4\cdot7=-28'))],
        r'\(b=7\)',
        r'Utveckla vänsterledet till \(x^2+(b-4)x-4b\). Jämför sedan med högerledet.')


def u_1_41(g):
    return en(
        [li(r'Multiplicera \(2x\) och \(-3\) med båda termerna i \((x+5)\)', mt(r'(2x-3)(x+5)'), mt(r'=2x^2+10x-3x-15')),
         li(r'Slå ihop \(10x\) och \(-3x\)', mt(r'10x-3x=7x'))],
        r'\(2x^2+7x-15\)',
        r'Multiplicera \(2x\) med båda termerna i \((x+5)\) och sedan \(-3\) med båda termerna.')


def u_1_67(g):
    return en(
        [li(r'Multiplicera \(4y\) och 1 med båda termerna i \((y-3)\)', mt(r'(4y+1)(y-3)'), mt(r'=4y^2-12y+y-3')),
         li(r'Slå ihop \(-12y\) och \(y\)', mt(r'-12y+y=-11y'))],
        r'\(4y^2-11y-3\)',
        r'Glöm inte att 1 också ska multipliceras med både \(y\) och \(-3\).')


def u_1_83(g):
    ut = en(
        [li(r'Multiplicera ut \((2x-3)(x+4)\)', mt(r'(2x-3)(x+4)'), mt(r'=2x^2+8x-3x-12'), mt(r'=2x^2+5x-12')),
         li(r'Dra bort \(2x^2\): \(x^2\)-termerna tar ut varandra', mt(r'2x^2+5x-12-2x^2=5x-12'))],
        r'\(5x-12\)',
        r'Multiplicera ut parenteserna först och dra sedan bort \(2x^2\).')
    ut['t'] = utan(g, '<p><strong>Endast svar krävs.</strong></p>')
    return ut


def u_1_119(g):
    return en(
        [li(r'Multiplicera \(3x\) och \(-2\) med båda termerna i \((2x+5)\)', mt(r'(3x-2)(2x+5)'), mt(r'=6x^2+15x-4x-10')),
         li(r'Slå ihop \(15x\) och \(-4x\)', mt(r'15x-4x=11x'))],
        r'\(6x^2+11x-10\)',
        r'Multiplicera varje term i den första parentesen med varje term i den andra och samla sedan '
        r'\(x\)-termerna. Var noga med tecknet på \(-2\cdot5\).')


def u_1_134(g):
    return delf(
        g,
        ([li(r'Multiplicera \(x\) och 4 med båda termerna i \((x-2)\)', mt(r'(x+4)(x-2)'), mt(r'=x^2-2x+4x-8')),
          li(r'Slå ihop \(-2x\) och \(4x\)', mt(r'-2x+4x=2x'))],
         r'\(x^2+2x-8\)', r'Multiplicera \(x\) med båda termerna i \((x-2)\) och sedan 4 med båda termerna.'),
        ([li(r'Multiplicera \(3x\) och 1 med båda termerna i \((x-5)\)', mt(r'(3x+1)(x-5)'), mt(r'=3x^2-15x+x-5')),
          li(r'Slå ihop \(-15x\) och \(x\)', mt(r'-15x+x=-14x'))],
         r'\(3x^2-14x-5\)', r'Glöm inte att 1 också ska multipliceras med både \(x\) och \(-5\).'))


def u_1_196(g):
    return delf(
        g,
        ([li(r'Multiplicera \(x\) och 3 med båda termerna i \((x+5)\)', mt(r'(x+3)(x+5)'), mt(r'=x^2+5x+3x+15')),
          li(r'Slå ihop \(5x\) och \(3x\)', mt(r'5x+3x=8x'))],
         r'\(x^2+8x+15\)', r'Multiplicera \(x\) med båda termerna i \((x+5)\) och sedan 3 med båda termerna.'),
        ([li(r'Multiplicera \(2x\) och \(-1\) med båda termerna i \((x+4)\)', mt(r'(2x-1)(x+4)'), mt(r'=2x^2+8x-x-4')),
          li(r'Slå ihop \(8x\) och \(-x\)', mt(r'8x-x=7x'))],
         r'\(2x^2+7x-4\)', r'Multiplicera \(2x\) med båda termerna i \((x+4)\) och sedan \(-1\) med båda termerna.'))


def u_1_241(g):
    ut = en(
        [li(r'Multiplicera \(2x\) och \(-5\) med båda termerna i \((x+4)\)', mt(r'(2x-5)(x+4)'), mt(r'=2x^2+8x-5x-20')),
         li(r'Slå ihop \(8x\) och \(-5x\)', mt(r'8x-5x=3x')),
         li(r'Kontroll med \(x=1\)', *rader(r'(2-5)(1+4)=-15', r'2+3-20=-15'))],
        r'\(2x^2+3x-20\)',
        r'Multiplicera först \(2x\) med båda termerna och därefter \(-5\) med båda termerna.')
    ut['t'] = byt(g, r'<p>Utveckla och förenkla \((2x-5)(x+4)\).</p><p>Endast svar krävs.</p>',
                  r'<p>Multiplicera ut och förenkla \((2x-5)(x+4)\).</p>')
    return ut


def u_1_242(g):
    ut = en(
        [li(r'Multiplicera 3 och \(-2x\) med båda termerna i \((x-5)\)', mt(r'(3-2x)(x-5)'), mt(r'=3x-15-2x^2+10x')),
         li(r'\(-2x\cdot(-5)\) blir positivt', mt(r'-2x\cdot(-5)=10x')),
         li(r'Slå ihop \(3x\) och \(10x\) och ordna efter gradtal', mt(r'-2x^2+13x-15'))],
        r'\(-2x^2+13x-15\)',
        r'Var noga med tecknet när \(-2x\) multipliceras med \(-5\).')
    ut['t'] = utan(g, '<p>Endast svar krävs.</p>')
    return ut


def u_1_243(g):
    return en(
        [li(r'Konjugatregeln på den första produkten', mt(r'(x-3)(x+3)=x^2-9')),
         li('Konjugatregeln på den andra produkten', mt(r'(x+1)(x-1)=x^2-1')),
         li('Lägg ihop resultaten', mt(r'x^2-9+x^2-1=2x^2-10'))],
        r'\(2x^2-10\)',
        'Båda produkterna är konjugatpar. Förenkla dem var för sig innan du lägger ihop dem.')


def u_1_244(g):
    return en(
        [li(r'Utveckla vänsterledet med \(k\) kvar', mt(r'(x+2)(x+k)'), mt(r'=x^2+kx+2x+2k'), mt(r'=x^2+(k+2)x+2k')),
         li(r'\(x\)-koefficienterna ska vara lika', *rader(r'k+2=7', r'k=5')),
         li('Konstanttermerna ska också vara lika', mt(r'2k=2\cdot5=10'), p('Båda villkoren stämmer med \\(k=5\\).'))],
        r'\(k=5\)',
        r'Utveckla vänsterledet och jämför både \(x\)-koefficienten och konstanttermen med högerledet.')


def u_1_330(g):
    ut = en(
        [li(r'Multiplicera \(x\) och \(a\) med alla tre termerna i den andra parentesen',
            mt(r'x^3+bx^2+4x+ax^2+abx+4a')),
         li('Samla termer med samma potens av \\(x\\)', mt(r'x^3+(a+b)x^2+(4+ab)x+4a')),
         li(r'Konstanttermerna ska vara lika', *rader(r'4a=8', r'a=2')),
         li(r'\(x^2\)-koefficienterna ska vara lika', *rader(r'a+b=5', r'b=5-2=3')),
         li(r'Kontroll av \(x\)-koefficienten', mt(r'4+ab=4+2\cdot3=10'))],
        r'\(a=2\) och \(b=3\)',
        r'Multiplicera ihop vänsterledet och jämför koefficienterna framför \(x^2\), \(x\) och konstanttermen.')
    ut['t'] = byt(g, r'<p>Bestäm konstanterna \(a\) och \(b\) så att</p><p>\[(x+a)(x^2+bx+4)=x^3+5x^2+10x+8\]</p>'
                     r'<p>gäller för alla \(x\).</p>',
                  r'<p>Produkten \((x+a)(x^2+bx+4)\) blir \(x^3+5x^2+10x+8\) när den multipliceras ut.</p>'
                  r'<p>Bestäm konstanterna \(a\) och \(b\).</p>')
    return ut


def u_1_331(g):
    ut = delf(
        g,
        ([li('Multiplicera den yttre och de inre faktorerna för sig',
             *rader(r'n(n+3)=n^2+3n', r'(n+1)(n+2)=n^2+3n+2')),
          li(r'Kalla \(n^2+3n\) för \(u\)', mt(r'n(n+1)(n+2)(n+3)+1'), mt(r'=u(u+2)+1')),
          li('Kvadreringsregeln baklänges', mt(r'u^2+2u+1=(u+1)^2'), mt(r'=(n^2+3n+1)^2'))],
         r'\((n^2+3n+1)^2\)'),
        ([li(r'Produkten \(10\cdot11\cdot12\cdot13\) har \(n=10\)', mt(r'k=10^2+3\cdot10+1=131'))],
         r'\(k=131\)'))
    ut['ledtrad'] = p('Multiplicera den första och den sista faktorn för sig, och de två mittersta för sig. Vad har '
                      'produkterna gemensamt?')
    ut['t'] = byt(g, r'\[1\cdot2\cdot3\cdot4+1=25=5^2,\qquad 2\cdot3\cdot4\cdot5+1=121=11^2.\]',
                  r'\[1\cdot2\cdot3\cdot4+1=25=5^2\]</p><p>\[2\cdot3\cdot4\cdot5+1=121=11^2\]')
    return ut


def u_1_336(g):
    return en(
        [li(r'Utveckla vänsterledet', mt(r'(x+a)(x+b)'), mt(r'=x^2+(a+b)x+ab')),
         li(r'Jämför med \(x^2+7x+c\)', *rader(r'a+b=7', r'c=ab')),
         li('Positiva heltal med summan 7',
            p(r'Paren är 1 och 6, 2 och 5 samt 3 och 4. Ordningen spelar ingen roll för produkten.'),
            *rader(r'1\cdot6=6', r'2\cdot5=10', r'3\cdot4=12'))],
        r'\(c=6\), \(c=10\) eller \(c=12\)',
        r'Utveckla \((x+a)(x+b)\) och jämför med högerledet. Vilka positiva heltal har summan 7?')


def u_1_337(g):
    return en(
        [li(r'Utveckla vänsterledet', mt(r'(2x+a)(bx-3)'), mt(r'=2bx^2-6x+abx-3a'), mt(r'=2bx^2+(ab-6)x-3a')),
         li(r'\(x^2\)-koefficienterna ska vara lika', *rader(r'2b=6', r'b=3')),
         li('Konstanttermerna ska vara lika', *rader(r'-3a=-12', r'a=4')),
         li(r'\(x\)-koefficienten ger \(c\)', mt(r'c=ab-6=4\cdot3-6=6'))],
        r'\(a=4\), \(b=3\) och \(c=6\)',
        r'Multiplicera ut vänsterledet och jämför koefficienterna framför \(x^2\), \(x\) och konstanttermen.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
