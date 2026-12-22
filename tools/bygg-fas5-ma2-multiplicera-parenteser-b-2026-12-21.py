r"""Kvalitetslyft fas 5, Ma2c: multiplicera parenteser, andra delen 1.1000–1.1014 och 1.1090–1.1100 (26 uppgifter,
2026-12-21).

Facit hade allmänna rubriker (”Distributiva lagen: utveckla produkten”, ”Multiplicera varje term i den första
parentesen med varje term i den andra”, ”Samla termer av samma slag”), steg helt utan rubriker (1.1001, 1.1009, 1.1014)
och uträkningar i gathered/aligned, med ⇒ och \qquad-par. Nu säger rubriken vilka termer som multipliceras eller slås
ihop, och varje rad har en egen uträkning. 1.1014 multiplicerar med \(x\) och med 3 var för sig. 1.1096 hittar \(a\)
och \(b\) som talparet med summan \(-2\) och produkten \(-15\), med pq-formeln som alternativ. Ledtrådarna skriver
variablerna som matematik och är olika för 1.1000 och 1.1013. 1.1100 har fått en figur av tavlan med ramen.
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-multiplicera-parenteser-b-2026-12-21.py [--skriv]
"""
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


def u_1_1000(g):
    return en(
        [li(r'Multiplicera \(x\) och 2 med båda termerna i \((x+5)\)', mt(r'(x+2)(x+5)'), mt(r'=x^2+5x+2x+10')),
         li(r'Slå ihop \(5x\) och \(2x\)', mt(r'5x+2x=7x'))],
        r'\(x^2+7x+10\)',
        r'Multiplicera \(x\) med båda termerna i \((x+5)\) och sedan 2 med båda termerna.')


def u_1_1001(g):
    return en(
        [li(r'Arean av varje del är bredd gånger höjd',
            p(r'Övre raden har höjden \(x\):'), *rader(r'x\cdot x=x^2', r'4\cdot x=4x'),
            p(r'Nedre raden har höjden 3:'), *rader(r'x\cdot 3=3x', r'4\cdot 3=12')),
         li(r'Lägg ihop de fyra delarna och slå ihop \(4x\) och \(3x\)', mt(r'x^2+4x+3x+12'), mt(r'=x^2+7x+12')),
         li(r'Samma resultat som när \((x+4)(x+3)\) multipliceras ut',
            p(r'Varje ruta i figuren är en av de fyra produkterna när varje term i \((x+4)\) multipliceras med varje '
              r'term i \((x+3)\).'))],
        r'\(x^2+7x+12\)',
        r'Räkna ut arean av var och en av de fyra delarna och lägg ihop dem.')


def u_1_1002(g):
    return en(
        [li(r'Multiplicera \(a\) och \(-6\) med båda termerna i \((a-2)\)', mt(r'(a-6)(a-2)'), mt(r'=a^2-2a-6a+12')),
         li(r'Minus gånger minus: \((-6)\cdot(-2)=12\)', p(r'Konstanttermen blir positiv.')),
         li(r'Slå ihop \(-2a\) och \(-6a\)', mt(r'-2a-6a=-8a'))],
        r'\(a^2-8a+12\)',
        r'Multiplicera \(a\) och \(-6\) med båda termerna i \((a-2)\). Vilket tecken får \((-6)\cdot(-2)\)?')


def u_1_1003(g):
    return en(
        [li(r'Multiplicera först ihop \((x+2)\) och \((x-1)\)', mt(r'(x+2)(x-1)'), mt(r'=x^2-x+2x-2'), mt(r'=x^2+x-2')),
         li(r'Multiplicera varje term med 3', mt(r'3(x^2+x-2)'), mt(r'=3x^2+3x-6'))],
        r'\(3x^2+3x-6\)',
        r'Multiplicera ihop de två parenteserna först. Multiplicera sedan varje term i resultatet med 3.')


def u_1_1004(g):
    return en(
        [li(r'Multiplicera \(x\) och 5 med båda termerna i \((x-3)\)', mt(r'(x+5)(x-3)'), mt(r'=x^2-3x+5x-15')),
         li(r'\(x\)-termerna kommer från \(x\cdot(-3)\) och \(5\cdot x\)', mt(r'-3x+5x=2x'))],
        r'\(2x\)',
        r'Vilka två produkter innehåller \(x\) men inte \(x^2\)?')


def u_1_1005(g):
    return en(
        [li(r'Konstanttermen får du när \(-7\) multipliceras med 4', p(r'Alla andra produkter innehåller \(x\).'),
            mt(r'(-7)\cdot4=-28')),
         li(r'Kontroll med hela utvecklingen', mt(r'(2x-7)(x+4)'), mt(r'=2x^2+8x-7x-28'), mt(r'=2x^2+x-28'))],
        r'\(-28\)',
        r'Konstanttermen är den term som inte innehåller \(x\). Vilka två tal multipliceras då?')


def u_1_1006(g):
    return en(
        [li(r'Multiplicera 5 och \(-x\) med båda termerna i \((2+x)\)', mt(r'(5-x)(2+x)'), mt(r'=10+5x-2x-x^2')),
         li(r'\((-x)\cdot x=-x^2\), så \(x^2\)-termen blir negativ', p(r'Slå ihop \(5x\) och \(-2x\):'),
            mt(r'5x-2x=3x')),
         li(r'Skriv termerna med högsta potensen först', mt(r'-x^2+3x+10'))],
        r'\(-x^2+3x+10\)',
        r'Multiplicera 5 och \(-x\) med båda termerna i \((2+x)\). Vilket tecken får \((-x)\cdot x\)?')


def u_1_1007(g):
    return en(
        [li(r'Rektangelns area: \(A=\text{längd}\cdot\text{bredd}\)', mt(r'A=(2x+1)(x+2)')),
         li(r'Multiplicera \(2x\) och 1 med båda termerna i \((x+2)\)', mt(r'A=2x^2+4x+x+2')),
         li(r'Slå ihop \(4x\) och \(x\)', mt(r'A=2x^2+5x+2'))],
        r'\(2x^2+5x+2\) m²',
        r'Arean är längd gånger bredd. Multiplicera \(2x\) och 1 med båda termerna i \((x+2)\).')


def u_1_1008(g):
    return en(
        [li(r'Multiplicera ut den första produkten', mt(r'(x+3)(x+2)'), mt(r'=x^2+2x+3x+6'), mt(r'=x^2+5x+6')),
         li(r'Multiplicera ut den andra produkten', mt(r'(x+1)(x+4)'), mt(r'=x^2+4x+x+4'), mt(r'=x^2+5x+4')),
         li(r'Minustecknet byter tecken på alla termer i den andra produkten',
            mt(r'(x^2+5x+6)-(x^2+5x+4)'), mt(r'=x^2+5x+6-x^2-5x-4')),
         li(r'\(x^2\)-termerna och \(x\)-termerna tar ut varandra', mt(r'6-4=2'))],
        r'2',
        r'Multiplicera ut båda produkterna. Sätt den andra inom parentes innan du subtraherar.')


def u_1_1009(g):
    return en(
        [li(r'Multiplicera ut vänsterledet med \(c\) kvar', mt(r'(2x+1)(x+c)'), mt(r'=2x^2+2cx+x+c')),
         li(r'Konstanttermerna i båda leden ska vara lika', mt(r'c=3')),
         li(r'Kontroll av \(x\)-termen: \(2cx+x\) ska bli \(7x\)', mt(r'2\cdot3x+x=6x+x=7x'))],
        r'\(c=3\)',
        r'Multiplicera ut vänsterledet. Vilken term saknar \(x\)? Jämför den med högerledet.')


def u_1_1010(g):
    return en(
        [li(r'Elin har bara multiplicerat \(x\cdot x\) och \(3\cdot(-5)\)',
            p(r'Hon har glömt \(x\cdot(-5)\) och \(3\cdot x\).')),
         li(r'Multiplicera \(x\) och 3 med båda termerna i \((x-5)\)', mt(r'(x+3)(x-5)'), mt(r'=x^2-5x+3x-15')),
         li(r'Slå ihop \(-5x\) och \(3x\)', mt(r'-5x+3x=-2x'))],
        r'\(x^2-2x-15\)',
        r'Vilka två produkter har Elin hoppat över?')


def u_1_1011(g):
    return en(
        [li(r'Multiplicera \(2a\) och \(b\) med båda termerna i \((a-3b)\)', mt(r'(2a+b)(a-3b)'),
            mt(r'=2a^2-6ab+ab-3b^2')),
         li(r'\(-6ab\) och \(ab\) är lika termer', mt(r'-6ab+ab=-5ab'))],
        r'\(2a^2-5ab-3b^2\)',
        r'Multiplicera \(2a\) och \(b\) med båda termerna i \((a-3b)\). Vilka av produkterna innehåller både \(a\) och \(b\)?')


def u_1_1012(g):
    return en(
        [li(r'Multiplicera in \(x\) i \((x+4)\)', mt(r'x(x+4)=x^2+4x')),
         li(r'Multiplicera ut \((x+1)(x-2)\)', mt(r'(x+1)(x-2)'), mt(r'=x^2-2x+x-2'), mt(r'=x^2-x-2')),
         li(r'Lägg ihop och slå ihop \(x^2\)-termerna och \(x\)-termerna', mt(r'x^2+4x+x^2-x-2'), mt(r'=2x^2+3x-2'))],
        r'\(2x^2+3x-2\)',
        r'Multiplicera ut varje del för sig och lägg sedan ihop dem.')


def u_1_1013(g):
    return en(
        [li(r'Multiplicera \(x\) och \(-4\) med båda termerna i \((x-9)\)', mt(r'(x-4)(x-9)'), mt(r'=x^2-9x-4x+36')),
         li(r'Minus gånger minus: \((-4)\cdot(-9)=36\)', p(r'Slå ihop \(-9x\) och \(-4x\):'), mt(r'-9x-4x=-13x'))],
        r'\(x^2-13x+36\)',
        r'Båda parenteserna har ett minustecken. Vilket tecken får \((-4)\cdot(-9)\), och vilket får \(x\)-termerna?')


def u_1_1014(g):
    return en(
        [li(r'Multiplicera först ihop \((x+1)\) och \((x+2)\)', mt(r'(x+1)(x+2)'), mt(r'=x^2+2x+x+2'), mt(r'=x^2+3x+2')),
         li(r'Multiplicera \(x^2+3x+2\) med \(x\)', mt(r'(x^2+3x+2)\cdot x'), mt(r'=x^3+3x^2+2x')),
         li(r'Multiplicera \(x^2+3x+2\) med 3', mt(r'(x^2+3x+2)\cdot 3'), mt(r'=3x^2+9x+6')),
         li(r'Lägg ihop och slå ihop lika termer', mt(r'x^3+3x^2+2x+3x^2+9x+6'), mt(r'=x^3+6x^2+11x+6'))],
        r'\(x^3+6x^2+11x+6\)',
        r'Multiplicera ihop två av parenteserna först. Multiplicera sedan resultatet med den tredje, en term i taget.')


def u_1_1090(g):
    return en(
        [li(r'Multiplicera \(x\) med alla tre termerna i \((x^2-2x+1)\)', mt(r'x\cdot(x^2-2x+1)'), mt(r'=x^3-2x^2+x')),
         li(r'Multiplicera 3 med alla tre termerna', mt(r'3\cdot(x^2-2x+1)'), mt(r'=3x^2-6x+3')),
         li(r'Lägg ihop och slå ihop \(-2x^2+3x^2\) och \(x-6x\)', mt(r'x^3-2x^2+x+3x^2-6x+3'), mt(r'=x^3+x^2-5x+3'))],
        r'\(x^3+x^2-5x+3\)',
        r'Multiplicera \(x\) med alla tre termerna i den andra parentesen och sedan 3 med alla tre termerna.')


def u_1_1091(g):
    return en(
        [li(r'Multiplicera ut den första produkten', mt(r'(2x-1)(x+3)'), mt(r'=2x^2+6x-x-3'), mt(r'=2x^2+5x-3')),
         li(r'Multiplicera ut den andra produkten', mt(r'(x-2)(2x+5)'), mt(r'=2x^2+5x-4x-10'), mt(r'=2x^2+x-10')),
         li(r'Minustecknet byter tecken på alla termer i den andra produkten',
            mt(r'(2x^2+5x-3)-(2x^2+x-10)'), mt(r'=2x^2+5x-3-2x^2-x+10')),
         li(r'\(2x^2\)-termerna tar ut varandra', mt(r'5x-x-3+10=4x+7'))],
        r'\(4x+7\)',
        r'Multiplicera ut varje produkt för sig och sätt den andra inom parentes innan du subtraherar.')


def u_1_1092(g):
    return en(
        [li(r'Gången finns på båda sidor, så hela ytan är \(8+2x\) lång och \(5+2x\) bred',
            p(r'Varje sida av poolen får en gång med bredden \(x\) på båda sidor.')),
         li(r'Arean av hela ytan är längd gånger bredd', mt(r'(8+2x)(5+2x)'), mt(r'=40+16x+10x+4x^2')),
         li(r'Slå ihop \(16x\) och \(10x\) och skriv högsta potensen först', mt(r'=4x^2+26x+40')),
         li(r'Kontroll: utan gång, \(x=0\), blir arean poolens \(8\cdot5=40\) m²', mt(r'4\cdot0^2+26\cdot0+40=40'))],
        r'\(4x^2+26x+40\)',
        r'Gången finns på båda sidor av poolen. Hur lång och hur bred blir hela ytan?')


def u_1_1093(g):
    return en(
        [li(r'Multiplicera ut vänsterledet', mt(r'(x+4)(x+3)'), mt(r'=x^2+3x+4x+12'), mt(r'=x^2+7x+12')),
         li(r'Multiplicera ut högerledet', mt(r'x(x+9)=x^2+9x')),
         li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'x^2+7x+12=x^2+9x'), mt(r'7x+12=9x'),
            mt(r'12=2x')),
         li('Dela båda leden med 2', mt(r'x=6')),
         li(r'Kontrollera i ursprungsekvationen: båda leden blir 90 när \(x=6\)', mt(r'(6+4)(6+3)=10\cdot9=90'), mt(r'6\cdot(6+9)=6\cdot15=90'))],
        r'\(x=6\)',
        r'Multiplicera ut båda leden. Vad händer med \(x^2\)?')


def u_1_1094(g):
    return en(
        [li(r'Multiplicera \(3x\) och \(-2y\) med båda termerna i \((2x+y)\)', mt(r'(3x-2y)(2x+y)'),
            mt(r'=6x^2+3xy-4xy-2y^2')),
         li(r'\(3xy\) och \(-4xy\) är lika termer', mt(r'3xy-4xy=-xy'))],
        r'\(6x^2-xy-2y^2\)',
        r'Multiplicera \(3x\) och \(-2y\) med båda termerna i \((2x+y)\). Vilka produkter innehåller både \(x\) och \(y\)?')


def u_1_1095(g):
    return en(
        [li(r'Multiplicera ut med \(a\) kvar', mt(r'(x+a)(2x-3)'), mt(r'=2x^2-3x+2ax-3a')),
         li(r'Samla \(x\)-termerna: \(-3x+2ax=(2a-3)x\)', mt(r'=2x^2+(2a-3)x-3a')),
         li(r'Ingen \(x\)-term betyder att koefficienten \(2a-3\) är 0', *rader(r'2a-3=0', r'2a=3', r'a=1{,}5')),
         li(r'Kontroll med \(a=1{,}5\)', mt(r'(x+1{,}5)(2x-3)'), mt(r'=2x^2-3x+3x-4{,}5'), mt(r'=2x^2-4{,}5'))],
        r'\(a=1{,}5\)',
        r'Multiplicera ut med \(a\) kvar och samla alla \(x\)-termer. Vilken koefficient ska de ha tillsammans?')


def u_1_1096(g):
    return en(
        [li(r'Multiplicera ut vänsterledet: \((x+a)(x+b)=x^2+(a+b)x+ab\)', mt(r'(x+a)(x+b)'), mt(r'=x^2+bx+ax+ab'),
            mt(r'=x^2+(a+b)x+ab')),
         li(r'Jämför med \(x^2-2x-15\): summan ska vara \(-2\) och produkten \(-15\)', *rader(r'a+b=-2', r'ab=-15')),
         li(r'Pröva heltalspar med produkten \(-15\)',
            p(r'\(1\) och \(-15\) har summan \(-14\).'),
            p(r'\(-1\) och \(15\) har summan \(14\).'),
            p(r'\(3\) och \(-5\) har summan \(-2\).'),
            p(r'\(-3\) och \(5\) har summan \(2\).')),
         li(r'Villkoret \(a\gt b\) ger \(a=3\) och \(b=-5\)', p(r'Talparet är 3 och \(-5\), och det största talet är \(a\).')),
         li(r'Kontroll: \((x+3)(x-5)\)', mt(r'(x+3)(x-5)'), mt(r'=x^2-5x+3x-15'), mt(r'=x^2-2x-15')),
         li(r'Pq-formeln som alternativ: \(a=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            p(r'Sätt in \(b=-2-a\) i \(ab=-15\):'),
            mt(r'a(-2-a)=-15'), mt(r'a^2+2a-15=0'),
            p(r'Här är \(p=2\) och \(q=-15\):'),
            mt(r'a=-1\pm\sqrt{1+15}'), mt(r'a=-1\pm4'),
            p(r'Rötterna är 3 och \(-5\), samma tal som ovan.'))],
        r'\(a=3\) och \(b=-5\)',
        r'Multiplicera ut vänsterledet. Vilken summa och vilken produkt ska \(a\) och \(b\) ha?')


def u_1_1097(g):
    return en(
        [li(r'Rektangelns area: multiplicera \((x+5)\) och \((x-2)\)', mt(r'(x+5)(x-2)'), mt(r'=x^2-2x+5x-10'),
            mt(r'=x^2+3x-10')),
         li(r'Kvadratens area med kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(x+1)^2=x^2+2x+1')),
         li('Sätt areorna lika', mt(r'x^2+3x-10=x^2+2x+1')),
         li(r'\(x^2\) tar ut varandra, och kvar blir en ekvation av första graden', *rader(r'3x-10=2x+1', r'x=11')),
         li(r'Kontroll: båda areorna blir 144 cm²', mt(r'(11+5)(11-2)=16\cdot9=144'), mt(r'(11+1)^2=12^2=144'))],
        r'\(x=11\)',
        r'Teckna rektangelns och kvadratens area och sätt dem lika. Vad händer med \(x^2\)?')


def u_1_1098(g):
    return en(
        [li(r'Multiplicera in \(n\) i Kalles uttryck', mt(r'n(n+4)+4'), mt(r'=n^2+4n+4')),
         li(r'Kvadreringsregeln: \((n+2)^2=n^2+2\cdot2\cdot n+2^2\)', mt(r'(n+2)^2=n^2+4n+4'),
            p(r'Det är precis Kalles uttryck.')),
         li(r'\(n+2\) är ett heltal, så \((n+2)^2\) är ett kvadrattal',
            p(r'Till exempel ger \(n=3\) talen 3 och 7: \(3\cdot7+4=25=5^2\).'))],
        r'\(n(n+4)+4=(n+2)^2\)',
        r'Multiplicera ut \(n(n+4)+4\). Känner du igen en kvadreringsregel?')


def u_1_1099(g):
    return en(
        [li(r'Multiplicera ut vänsterledet', mt(r'(ax+1)(x+b)'), mt(r'=ax^2+abx+x+b'), mt(r'=ax^2+(ab+1)x+b')),
         li(r'\(x^2\)-termerna ska vara lika', mt(r'a=3')),
         li('Konstanttermerna ska vara lika', mt(r'b=2')),
         li(r'Kontroll av \(x\)-termen: \(ab+1\) ska vara 7', mt(r'3\cdot2+1=7'))],
        r'\(a=3\) och \(b=2\)',
        r'Multiplicera ut vänsterledet och jämför först \(x^2\)-termerna och konstanttermerna med högerledet.')


SVG_RAM = (
    '<span class="fig"><svg xmlns="http://www.w3.org/2000/svg" width="280" height="300" viewBox="0 0 280 300" '
    'role="img" aria-label="En tavla 20 cm bred och 30 cm hög med en ram som är x cm bred runt om.">'
    '<title>En tavla 20 cm bred och 30 cm hög med en ram som är x cm bred runt om.</title>'
    '<rect x="1" y="1" width="278" height="298" rx="10" fill="#fff" stroke="#dce4ed"/>'
    '<rect x="50" y="30" width="180" height="240" fill="#ECE7DF" stroke="#172b3a" stroke-width="1.6"/>'
    '<rect x="80" y="60" width="120" height="180" fill="#d9ecf2" stroke="#216d87" stroke-width="1.6"/>'
    '<text x="140.0" y="155.0" font-family="Arial,sans-serif" font-size="15" text-anchor="middle" '
    'fill="#216d87">tavla</text>'
    '<text x="140.0" y="82.0" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" '
    'fill="#172b3a">20 cm</text>'
    '<text x="100.0" y="150.0" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" '
    'fill="#172b3a" transform="rotate(-90 100 150)">30 cm</text>'
    '<line x1="140" y1="30" x2="140" y2="60" stroke="#5b6773" stroke-width="1.2" stroke-dasharray="4 3"/>'
    '<text x="150.0" y="50.0" font-family="Arial,sans-serif" font-size="14" text-anchor="start" '
    'fill="#c2410c" font-style="italic">x</text>'
    '<line x1="200" y1="190" x2="230" y2="190" stroke="#5b6773" stroke-width="1.2" stroke-dasharray="4 3"/>'
    '<text x="215.0" y="182.0" font-family="Arial,sans-serif" font-size="14" text-anchor="middle" '
    'fill="#c2410c" font-style="italic">x</text>'
    '</svg></span>')


def u_1_1100(g):
    ut = en(
        [li(r'Tavlan med ramen är \(20+2x\) bred och \(30+2x\) hög',
            p(r'Ramen har bredden \(x\) på båda sidor, både på bredden och på höjden.')),
         li(r'Ramens area är hela ytan minus tavlans area \(20\cdot30=600\) cm²', mt(r'(20+2x)(30+2x)-600')),
         li(r'Multiplicera 20 och \(2x\) med båda termerna i \((30+2x)\)', mt(r'(20+2x)(30+2x)'),
            mt(r'=600+40x+60x+4x^2'), mt(r'=4x^2+100x+600')),
         li(r'Dra bort 600, så att bara ramen blir kvar', mt(r'4x^2+100x+600-600'), mt(r'=4x^2+100x')),
         li(r'Kontroll: en ram med bredden 1 cm', mt(r'22\cdot32-600=704-600=104'), mt(r'4\cdot1^2+100\cdot1=104'))],
        r'\(4x^2+100x\) cm²',
        r'Ramens area är arean av tavlan med ram minus tavlans egen area. Hur bred och hur hög är tavlan med ram?')
    ut['t'] = byt(g, r'<p>En tavla är 20 cm bred och 30 cm hög. Den får en ram som är \(x\) cm bred runt om. Teckna '
                     r'ett förenklat polynom för arean av bara ramen, utan tavlan.</p>',
                  r'<p>En tavla är 20 cm bred och 30 cm hög. Den får en ram som är \(x\) cm bred runt om.</p>'
                  + SVG_RAM + r'<p>Skriv ramens area, utan tavlan, som ett förenklat polynom.</p>')
    return ut


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
