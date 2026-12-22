r"""Kvalitetslyft fas 5, Ma2c: multiplicera parenteser, tredje delen 1.1305–1.1336 (32 uppgifter, 2026-12-21).

Alla 32 facit började med samma mallrubrik, ”Varje term gånger varje term: \((a+b)(c+d)=ac+ad+bc+bd\)”. Den
krockade dessutom med konstanterna \(a\) och \(b\) i 1.1323, 1.1327, 1.1330, 1.1332 och 1.1336. Nu säger rubriken
vilka termer som multipliceras med vilken parentes, och vilka termer som slås ihop. Långa rader med flera
likhetstecken, aligned-block, ⇒ och \quad-par är uppdelade så att varje rad har en uträkning. Uppgifter med konstanter
jämför koefficienterna en i taget och avslutas med en kontroll. I 1.1309 och 1.1333 står figuren före frågan, och i 1.1332 och 1.1336 står
likheten i texten, så att den radbryts på mobil.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-multiplicera-parenteser-c-2026-12-21.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'multiplicera_parenteser'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def byt(g, gammalt, nytt):
    assert g['t'].count(gammalt) == 1, g['id']
    return g['t'].replace(gammalt, nytt)


def figur_forst(g, fraga_gammal, intro, fraga):
    """Flytta figuren före frågan: intro, figur, fråga."""
    t = g['t']
    m = re.search(r'<span class="fig">.*?</span>', t, re.S)
    assert m and t.count(fraga_gammal) == 1, g['id']
    return '<p>' + intro + '</p>' + m.group(0) + '<p>' + fraga + '</p>'


def u_1_1305(g):
    return en(
        [li(r'Multiplicera \(x\) och 6 med båda termerna i \((x+1)\)', mt(r'(x+6)(x+1)'), mt(r'=x\cdot x+x\cdot1+6\cdot x+6\cdot1'),
            mt(r'=x^2+x+6x+6')),
         li(r'Slå ihop \(x\) och \(6x\)', mt(r'x+6x=7x'))],
        r'\(x^2+7x+6\)',
        r'Multiplicera \(x\) med båda termerna i \((x+1)\) och sedan 6 med båda termerna.')


def u_1_1306(g):
    return en(
        [li(r'Multiplicera \(y\) och \(-5\) med båda termerna i \((y+8)\)', mt(r'(y-5)(y+8)'), mt(r'=y^2+8y-5y-40')),
         li(r'Minus gånger plus: \((-5)\cdot8=-40\)', p(r'Slå ihop \(8y\) och \(-5y\):'), mt(r'8y-5y=3y'))],
        r'\(y^2+3y-40\)')


def u_1_1307(g):
    return en(
        [li(r'Multiplicera \(3x\) och 2 med båda termerna i \((x+4)\)', mt(r'(3x+2)(x+4)'), mt(r'=3x^2+12x+2x+8')),
         li(r'Slå ihop \(12x\) och \(2x\)', mt(r'12x+2x=14x'))],
        r'\(3x^2+14x+8\)')


def u_1_1308(g):
    return en(
        [li(r'Multiplicera \(a\) och 1 med båda termerna i \((a-9)\)', mt(r'(a+1)(a-9)'), mt(r'=a^2-9a+a-9')),
         li(r'Slå ihop \(-9a\) och \(a\)', mt(r'-9a+a=-8a'))],
        r'\(a^2-8a-9\)')


def u_1_1309(g):
    ut = en(
        [li(r'Arean av varje del är bredd gånger höjd',
            p(r'Övre raden har höjden \(x\):'), *rader(r'2x\cdot x=2x^2', r'1\cdot x=x'),
            p(r'Nedre raden har höjden 5:'), *rader(r'2x\cdot5=10x', r'1\cdot5=5')),
         li(r'Hela arean är summan av delarna; slå ihop \(x\) och \(10x\)', mt(r'2x^2+x+10x+5'), mt(r'=2x^2+11x+5')),
         li(r'Samma resultat som \((2x+1)(x+5)\)',
            p(r'Hela rektangeln är \(2x+1\) bred och \(x+5\) hög, och de fyra delarna är de fyra produkterna när '
              r'parenteserna multipliceras ut.'))],
        r'\(2x^2+11x+5\)')
    ut['t'] = figur_forst(g, 'Teckna arean av varje del',
                          r'Figuren visar en rektangel som är uppdelad i fyra mindre rektanglar.',
                          r'Teckna arean av varje del och skriv sedan hela arean som ett förenklat polynom.')
    return ut


def u_1_1310(g):
    return en(
        [li(r'Multiplicera \(2x\) och \(-1\) med båda termerna i \((x+3)\)', mt(r'(2x-1)(x+3)'), mt(r'=2x^2+6x-x-3')),
         li(r'Slå ihop \(6x\) och \(-x\)', mt(r'6x-x=5x')),
         li(r'Jämför med alternativen',
            p(r'\(2x^2-3\) saknar \(x\)-termerna, \(2x^2+6x-3\) saknar \(-x\) och \(2x^2+5x+3\) har fel tecken på '
              r'konstanttermen.'))],
        r'\((2x-1)(x+3)=2x^2+5x-3\)')


def u_1_1311(g):
    return en(
        [li(r'Multiplicera \(x\) och 5 med båda termerna i \((x+2)\)', mt(r'(x+5)(x+2)'), mt(r'=x^2+2x+5x+10'),
            mt(r'=x^2+7x+10')),
         li(r'\(x^2\) och \(-x^2\) tar ut varandra', mt(r'x^2+7x+10-x^2'), mt(r'=7x+10'))],
        r'\(7x+10\)')


def u_1_1312(g):
    return en(
        [li(r'Multiplicera 2 och \(-x\) med båda termerna i \((4+x)\)', mt(r'(2-x)(4+x)'), mt(r'=8+2x-4x-x^2')),
         li(r'\((-x)\cdot x=-x^2\) och \(2x-4x=-2x\)', mt(r'=8-2x-x^2')),
         li(r'Skriv termerna med högsta potensen först', mt(r'-x^2-2x+8'))],
        r'\(-x^2-2x+8\)')


def u_1_1313(g):
    return en(
        [li(r'Bara \(4x\cdot3x\) ger en \(x^2\)-term', mt(r'4x\cdot3x=12x^2'),
            p(r'De andra tre produkterna ger \(x\)-termer eller en konstant.')),
         li(r'Kontroll med hela utvecklingen', mt(r'(4x-1)(3x+2)'), mt(r'=12x^2+8x-3x-2'), mt(r'=12x^2+5x-2'))],
        r'Talet framför \(x^2\) är 12.')


def u_1_1314(g):
    return en(
        [li(r'Multiplicera \(5a\) och 2 med båda termerna i \((a-1)\)', mt(r'(5a+2)(a-1)'), mt(r'=5a^2-5a+2a-2')),
         li(r'Slå ihop \(-5a\) och \(2a\)', mt(r'-5a+2a=-3a'))],
        r'\(5a^2-3a-2\)')


def u_1_1315(g):
    return en(
        [li(r'Multiplicera in 2 i \((x+3)\)', mt(r'2(x+3)=2x+6')),
         li(r'Multiplicera \(x\) och 1 med båda termerna i \((x+2)\)', mt(r'(x+1)(x+2)'), mt(r'=x^2+2x+x+2'),
            mt(r'=x^2+3x+2')),
         li(r'Lägg ihop: \(2x+3x=5x\) och \(6+2=8\)', mt(r'2x+6+x^2+3x+2'), mt(r'=x^2+5x+8'))],
        r'\(x^2+5x+8\)')


def u_1_1316(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(x+7)(x-2)')),
         li(r'Multiplicera \(x\) och 7 med båda termerna i \((x-2)\)', mt(r'A=x^2-2x+7x-14')),
         li(r'Slå ihop \(-2x\) och \(7x\)', mt(r'A=x^2+5x-14'))],
        r'Arean är \(x^2+5x-14\) m².')


def u_1_1317(g):
    return en(
        [li(r'Multiplicera \(2x\) och 3 med båda termerna i \((3x-4)\)', mt(r'(2x+3)(3x-4)'), mt(r'=6x^2-8x+9x-12')),
         li(r'Slå ihop \(-8x\) och \(9x\)', mt(r'-8x+9x=x'))],
        r'\(6x^2+x-12\)')


def u_1_1318(g):
    return en(
        [li(r'Multiplicera först ihop \((x-4)\) och \((x+1)\)', mt(r'(x-4)(x+1)'), mt(r'=x^2+x-4x-4'), mt(r'=x^2-3x-4')),
         li(r'Multiplicera varje term med \(-2\); tecknen byts', mt(r'-2(x^2-3x-4)'), mt(r'=-2x^2+6x+8'))],
        r'\(-2x^2+6x+8\)')


def u_1_1319(g):
    return en(
        [li(r'Multiplicera ut den första produkten', mt(r'(x+2)(x+6)'), mt(r'=x^2+6x+2x+12'), mt(r'=x^2+8x+12')),
         li(r'Multiplicera ut den andra produkten', mt(r'(x+3)(x+4)'), mt(r'=x^2+4x+3x+12'), mt(r'=x^2+7x+12')),
         li(r'Minustecknet byter tecken på alla termer i den andra produkten',
            mt(r'x^2+8x+12-(x^2+7x+12)'), mt(r'=x^2+8x+12-x^2-7x-12')),
         li(r'\(x^2\)-termerna och konstanterna tar ut varandra', mt(r'8x-7x=x'))],
        r'\(x\)')


def u_1_1320(g):
    return en(
        [li(r'Multiplicera först ihop \((x+2)\) och \((x-5)\)', mt(r'(x+2)(x-5)'), mt(r'=x^2-5x+2x-10'), mt(r'=x^2-3x-10')),
         li(r'Multiplicera varje term med \(x\)', mt(r'x(x^2-3x-10)'), mt(r'=x^3-3x^2-10x'))],
        r'\(x^3-3x^2-10x\)')


def u_1_1321(g):
    return en(
        [li(r'Multiplicera \(x^2\) och 1 med båda termerna i \((x-3)\)', mt(r'(x^2+1)(x-3)'), mt(r'=x^2\cdot x-3x^2+x-3'),
            mt(r'=x^3-3x^2+x-3')),
         li(r'Alla fyra termerna har olika grad', p(r'\(x^3\), \(x^2\), \(x\) och konstanten kan inte slås ihop.'))],
        r'\(x^3-3x^2+x-3\)')


def u_1_1322(g):
    return en(
        [li(r'Multiplicera \(x\) och 5 med båda termerna i \((x-1)\)', mt(r'(x+5)(x-1)'), mt(r'=x^2-x+5x-5'),
            mt(r'=x^2+4x-5')),
         li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'x^2+4x-5=x^2+11'), mt(r'4x-5=11'), mt(r'4x=16')),
         li('Dela båda leden med 4', mt(r'x=4')),
         li(r'Kontroll: båda leden blir 27 när \(x=4\)', mt(r'(4+5)(4-1)=9\cdot3=27'), mt(r'4^2+11=27'))],
        r'\(x=4\)')


def u_1_1323(g):
    return en(
        [li(r'Multiplicera ut vänsterledet med \(b\) kvar', mt(r'(x-3)(x+b)'), mt(r'=x^2+bx-3x-3b'),
            mt(r'=x^2+(b-3)x-3b')),
         li(r'\(x\)-koefficienterna ska vara lika: \(b-3=2\)', *rader(r'b-3=2', r'b=5')),
         li(r'Kontroll av konstanttermen: \(-3b\) ska vara \(-15\)', mt(r'-3\cdot5=-15'))],
        r'\(b=5\)')


def u_1_1324(g):
    return en(
        [li(r'Den nya gräsmattan är \(x+3\) lång och \(x-2\) bred',
            p(r'Den blir 3 m längre och 2 m smalare än kvadraten med sidan \(x\).'), mt(r'A=(x+3)(x-2)')),
         li(r'Multiplicera \(x\) och 3 med båda termerna i \((x-2)\)', mt(r'A=x^2-2x+3x-6')),
         li(r'Slå ihop \(-2x\) och \(3x\)', mt(r'A=x^2+x-6'))],
        r'Arean är \(x^2+x-6\) m².')


def u_1_1325(g):
    return en(
        [li(r'Multiplicera \(a\) och \(2b\) med båda termerna i \((3a-b)\)', mt(r'(a+2b)(3a-b)'), mt(r'=3a^2-ab+6ab-2b^2')),
         li(r'\(-ab\) och \(6ab\) är termer av samma slag', mt(r'-ab+6ab=5ab'))],
        r'\(3a^2+5ab-2b^2\)')


def u_1_1326(g):
    return en(
        [li(r'Multiplicera \(3x\) och \(-1\) med båda termerna i \((x+2)\)', mt(r'(3x-1)(x+2)'), mt(r'=3x^2+6x-x-2'),
            mt(r'=3x^2+5x-2')),
         li(r'Multiplicera in \(-3\) i \((x^2+1)\)', mt(r'-3(x^2+1)=-3x^2-3')),
         li(r'Lägg ihop; \(3x^2\) och \(-3x^2\) tar ut varandra', mt(r'3x^2+5x-2-3x^2-3'), mt(r'=5x-5'))],
        r'\(5x-5\)')


def u_1_1327(g):
    return en(
        [li(r'Multiplicera ut med \(a\) kvar', mt(r'(x+a)(x+4)'), mt(r'=x^2+4x+ax+4a'), mt(r'=x^2+(a+4)x+4a')),
         li(r'\(x\)-koefficienten \(a+4\) ska vara lika med konstanttermen \(4a\)', *rader(r'a+4=4a', r'4=3a',
                                                                                         r'a=\frac{4}{3}')),
         li(r'Kontroll: båda blir \(\frac{16}{3}\)', mt(r'a+4=\frac{4}{3}+\frac{12}{3}=\frac{16}{3}'),
            mt(r'4a=4\cdot\frac{4}{3}=\frac{16}{3}'))],
        r'\(a=\frac{4}{3}\)')


def u_1_1328(g):
    return en(
        [li(r'Multiplicera ut vänsterledet', mt(r'(2x+1)(x-3)'), mt(r'=2x^2-6x+x-3'), mt(r'=2x^2-5x-3')),
         li(r'Multiplicera ut högerledet', mt(r'(2x-1)(x+2)'), mt(r'=2x^2+4x-x-2'), mt(r'=2x^2+3x-2')),
         li(r'\(2x^2\) finns i båda leden och tar ut varandra', mt(r'2x^2-5x-3=2x^2+3x-2'), mt(r'-5x-3=3x-2'),
            mt(r'-8x=1')),
         li(r'Dela båda leden med \(-8\)', mt(r'x=-\frac{1}{8}'))],
        r'\(x=-\frac{1}{8}\)')


def u_1_1329(g):
    return en(
        [li(r'Kvadratens area: \((x+4)(x+4)\)', mt(r'(x+4)(x+4)'), mt(r'=x^2+4x+4x+16'), mt(r'=x^2+8x+16')),
         li(r'Rektangelns area: \((x+3)(x+5)\)', mt(r'(x+3)(x+5)'), mt(r'=x^2+5x+3x+15'), mt(r'=x^2+8x+15')),
         li(r'Skillnaden: \(x^2\)-termerna och \(x\)-termerna tar ut varandra',
            mt(r'x^2+8x+16-(x^2+8x+15)'), mt(r'=16-15=1')),
         li(r'Kontroll med \(x=1\)', mt(r'5^2-4\cdot6=25-24=1'))],
        r'Kvadratens area är 1 cm² större, oavsett \(x\).')


def u_1_1330(g):
    return en(
        [li(r'Multiplicera ut vänsterledet med \(a\) och \(b\) kvar', mt(r'(ax-2)(x+b)'), mt(r'=ax^2+abx-2x-2b'),
            mt(r'=ax^2+(ab-2)x-2b')),
         li(r'\(x^2\)-termerna ska vara lika', mt(r'a=4')),
         li(r'Konstanttermerna ska vara lika: \(-2b=-6\)', *rader(r'-2b=-6', r'b=3')),
         li(r'Kontroll av \(x\)-termen: \(ab-2\) ska vara 10', mt(r'4\cdot3-2=10'))],
        r'\(a=4\) och \(b=3\)')


def u_1_1331(g):
    return en(
        [li(r'Multiplicera först ihop \((x+1)\) och \((x+2)\)', mt(r'(x+1)(x+2)'), mt(r'=x^2+2x+x+2'), mt(r'=x^2+3x+2')),
         li(r'Multiplicera \(x^2+3x+2\) med \(x\)', mt(r'(x^2+3x+2)\cdot x'), mt(r'=x^3+3x^2+2x')),
         li(r'Multiplicera \(x^2+3x+2\) med \(-3\)', mt(r'(x^2+3x+2)\cdot(-3)'), mt(r'=-3x^2-9x-6')),
         li(r'\(3x^2-3x^2=0\) och \(2x-9x=-7x\)', mt(r'x^3+3x^2+2x-3x^2-9x-6'), mt(r'=x^3-7x-6'))],
        r'\(x^3-7x-6\)')


def u_1_1332(g):
    return en(
        [li(r'Multiplicera \(x\) och \(a\) med alla tre termerna i \((x^2-2x+b)\)', mt(r'x(x^2-2x+b)=x^3-2x^2+bx'),
            mt(r'a(x^2-2x+b)=ax^2-2ax+ab')),
         li(r'Samla termerna efter grad', mt(r'x^3+(a-2)x^2+(b-2a)x+ab')),
         li(r'\(x^2\)-termerna ska vara lika: \(a-2=3\)', *rader(r'a-2=3', r'a=5')),
         li(r'\(x\)-termerna ska vara lika: \(b-2a=-7\)', *rader(r'b-2\cdot5=-7', r'b=3')),
         li(r'Kontroll av konstanttermen: \(ab\) ska vara 15', mt(r'5\cdot3=15'))],
        r'\(a=5\) och \(b=3\)',
        t=byt(g, r'så att \[(x+a)\left(x^2-2x+b\right)=x^3+3x^2-7x+15\] gäller',
              r'så att \((x+a)\left(x^2-2x+b\right)=x^3+3x^2-7x+15\) gäller'))


def u_1_1333(g):
    ut = en(
        [li(r'Lådans botten är \(30-2x\) lång och \(20-2x\) bred, och höjden är \(x\)',
            p(r'En kvadrat klipps bort i båda ändarna av varje sida, och kanterna som viks upp blir \(x\) höga.')),
         li(r'Volym: \(V=\text{längd}\cdot\text{bredd}\cdot\text{höjd}\)', mt(r'V=x(30-2x)(20-2x)')),
         li(r'Multiplicera 30 och \(-2x\) med båda termerna i \((20-2x)\)', mt(r'(30-2x)(20-2x)'),
            mt(r'=600-60x-40x+4x^2'), mt(r'=4x^2-100x+600')),
         li(r'Multiplicera varje term med \(x\)', mt(r'V=x(4x^2-100x+600)'), mt(r'V=4x^3-100x^2+600x')),
         li(r'Kontroll med \(x=5\): lådan är \(20\cdot10\cdot5\) cm', mt(r'20\cdot10\cdot5=1000'),
            mt(r'4\cdot125-100\cdot25+600\cdot5=1000'))],
        r'Volymen är \(4x^3-100x^2+600x\) cm³.')
    ut['t'] = figur_forst(g, 'Skriv lådans volym som ett förenklat polynom.',
                          r'Ett rektangulärt papper är 30 cm långt och 20 cm brett. I varje hörn klipps en kvadrat med '
                          r'sidan \(x\) cm bort. Kanterna viks sedan upp till en öppen låda.',
                          r'Skriv lådans volym som ett förenklat polynom.')
    return ut


def u_1_1334(g):
    return en(
        [li(r'Multiplicera ut \((x+2)(x+3)\)', mt(r'(x+2)(x+3)'), mt(r'=x^2+3x+2x+6'), mt(r'=x^2+5x+6')),
         li(r'Multiplicera ut \((x-1)(x+4)\)', mt(r'(x-1)(x+4)'), mt(r'=x^2+4x-x-4'), mt(r'=x^2+3x-4')),
         li(r'Minustecknet byter tecken på alla termer i den andra produkten', mt(r'x^2+5x+6-(x^2+3x-4)'),
            mt(r'=x^2+5x+6-x^2-3x+4'), mt(r'=2x+10')),
         li(r'Lös \(2x+10=3x\)', *rader(r'2x+10=3x', r'10=x')),
         li(r'Kontroll: vänsterledet blir 30 när \(x=10\)', mt(r'12\cdot13-9\cdot14=156-126=30'), mt(r'3\cdot10=30'))],
        r'\(x=10\)')


def u_1_1335(g):
    return en(
        [li('Produkten av de två största minus produkten av de två minsta är 98', mt(r'(n+2)(n+3)-n(n+1)=98')),
         li(r'Multiplicera ut de två produkterna', mt(r'(n+2)(n+3)=n^2+5n+6'), mt(r'n(n+1)=n^2+n')),
         li(r'\(n^2\) tar ut varandra', mt(r'n^2+5n+6-(n^2+n)'), mt(r'=4n+6')),
         li(r'Lös \(4n+6=98\)', *rader(r'4n=92', r'n=23')),
         li(r'Kontroll med talen 23, 24, 25 och 26', mt(r'25\cdot26-23\cdot24'), mt(r'=650-552=98'))],
        r'\(n=23\). Talen är 23, 24, 25 och 26.')


def u_1_1336(g):
    return en(
        [li(r'Multiplicera \(x^2\), \(ax\) och 2 med båda termerna i \((x+b)\)', mt(r'(x^2+ax+2)(x+b)'),
            mt(r'=x^3+bx^2+ax^2+abx+2x+2b'), mt(r'=x^3+(a+b)x^2+(ab+2)x+2b')),
         li(r'Konstanttermen innehåller bara \(b\): \(2b=6\)', *rader(r'2b=6', r'b=3')),
         li(r'\(x^2\)-termerna ger \(a\): \(a+b=5\)', *rader(r'a+3=5', r'a=2')),
         li(r'\(x\)-termerna ger \(c\): \(c=ab+2\)', mt(r'c=2\cdot3+2=8'))],
        r'\(a=2\), \(b=3\) och \(c=8\)',
        t=byt(g, r'så att \[\left(x^2+ax+2\right)(x+b)=x^3+5x^2+cx+6\] gäller',
              r'så att \(\left(x^2+ax+2\right)(x+b)=x^3+5x^2+cx+6\) gäller'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
