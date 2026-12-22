r"""Kvalitetslyft fas 5, Ma2c: konjugatregeln, första delen 1.07–1.674 (26 uppgifter, 2026-12-21).

Många facit hade steg utan rubriker (”Konjugatregeln ger”, ”Alltså”, ”Därmed”), \qquad-par, \boxed, ⇒-kedjor och i
1.277 ingen uträkning alls före svaret. 1.84 skrev ”1,000,000”. Nu säger rubriken vad \(a\) och \(b\) är i
konjugatregeln eller vilka två uttryck som är \(A\) och \(B\) när regeln används baklänges, och varje rad har en
uträkning. Differenser av kvadrater som \((x+4)^2-(x-4)^2\) räknas med summan och skillnaden var för sig.
Ekvationerna slutar med en kontroll. Ledtrådarna är skrivna för varje uppgift i stället för de två gemensamma
meningarna ”Leta efter två uttryck som bara skiljer sig åt …” och ”Leta efter en kvadreringsregel eller
konjugatregeln …”. ”Endast svar krävs.” är borttaget ur 1.84 och 1.674, och 1.22 skriver \(x\gt 3\).
Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-konjugatregeln-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'konjugatregeln'
KONJ = r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def byt(g, gammalt, nytt):
    assert g['t'].count(gammalt) == 1, g['id']
    return g['t'].replace(gammalt, nytt)


def u_1_07(g):
    return en(
        [li(KONJ + r' med \(a=4x\) och \(b=5\)', mt(r'(4x+5)(4x-5)=(4x)^2-5^2')),
         li(r'Kvadrera \(4x\) och 5', mt(r'(4x)^2=16x^2'), mt(r'5^2=25')),
         li(r'Kontroll: multiplicera ut, och \(x\)-termerna tar ut varandra', mt(r'(4x+5)(4x-5)'),
            mt(r'=16x^2-20x+20x-25'), mt(r'=16x^2-25'))],
        r'\(16x^2-25\)',
        r'Parenteserna har samma termer, \(4x\) och 5, men olika tecken. Vad är \(a\) och \(b\) i konjugatregeln?')


def u_1_08(g):
    return en(
        [li(r'Konjugatregeln baklänges: \(A^2-B^2=(A+B)(A-B)\) med \(A=x+4\) och \(B=x-4\)',
            mt(r'(x+4)^2-(x-4)^2'), mt(r'=(A+B)(A-B)')),
         li(r'Summan \(A+B\)', mt(r'(x+4)+(x-4)=2x')),
         li(r'Skillnaden \(A-B\): minustecknet byter tecken på \(-4\)', mt(r'(x+4)-(x-4)'), mt(r'=x+4-x+4=8')),
         li(r'Vänsterledet är \(2x\cdot8=16x\)', *rader(r'16x=96', r'x=6')),
         li(r'Kontroll med \(x=6\)', mt(r'10^2-2^2=100-4=96'))],
        r'\(x=6\)',
        r'Vänsterledet är en kvadrat minus en kvadrat. Skriv det som en produkt av summan och skillnaden av '
        r'\((x+4)\) och \((x-4)\).')


def u_1_09(g):
    return en(
        [li('62 och 58 ligger lika långt från 60', mt(r'62\cdot58=(60+2)(60-2)')),
         li(KONJ + r' med \(a=60\) och \(b=2\)', mt(r'60^2-2^2')),
         li(r'\(60^2=3\,600\) och \(2^2=4\)', mt(r'3\,600-4=3\,596'))],
        r'3 596',
        r'Vilket tal ligger mitt emellan 62 och 58? Skriv båda talen med hjälp av det.')


def u_1_20(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=6\)', mt(r'(x+6)(x-6)=x^2-36')),
         li(r'Lös \(x^2-36=13\)', *rader(r'x^2=49', r'x=7\text{ eller }x=-7')),
         li(r'Kontroll med \(x=7\) och \(x=-7\)', mt(r'(7+6)(7-6)=13\cdot1=13'), mt(r'(-7+6)(-7-6)'), mt(r'=(-1)\cdot(-13)=13'))],
        r'\(x=-7\) eller \(x=7\)',
        r'Skriv vänsterledet som \(x^2\) minus ett tal med konjugatregeln. Vilka tal har kvadraten 49?')


def u_1_21(g):
    return en(
        [li(r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\) med \(a=7y\) och \(b=3\)', mt(r'(7y-3)(7y+3)=(7y)^2-3^2')),
         li(r'Kvadrera \(7y\) och 3', mt(r'(7y)^2=49y^2'), mt(r'3^2=9'))],
        r'\(49y^2-9\)',
        r'Parenteserna har samma termer, \(7y\) och 3, men olika tecken. Kvadrera båda termerna.')


def u_1_22(g):
    ut = en(
        [li(r'Skillnaden mellan areorna: \((x+3)^2-(x-3)^2\)',
            p(r'Den stora kvadraten har sidan \(x+3\) och den lilla sidan \(x-3\).')),
         li(r'Konjugatregeln baklänges: \(A^2-B^2=(A+B)(A-B)\) med \(A=x+3\) och \(B=x-3\)',
            p(r'Summan och skillnaden av sidorna:'), mt(r'(x+3)+(x-3)=2x'), mt(r'(x+3)-(x-3)=6')),
         li(r'Areaskillnaden är \(2x\cdot6=12x\)', *rader(r'12x=72', r'x=6')),
         li(r'Kontroll: sidorna är 9 cm och 3 cm', mt(r'9^2-3^2=81-9=72'))],
        r'\(x=6\)',
        r'Skriv areaskillnaden som \((x+3)^2-(x-3)^2\). Det är en kvadrat minus en kvadrat, så konjugatregeln kan '
        r'användas baklänges.')
    ut['t'] = byt(g, r'där \(x>3\)', r'där \(x\gt 3\)')
    return ut


def u_1_42(g):
    return en(
        [li(r'Konjugatregeln: \((A-B)(A+B)=A^2-B^2\) med \(A=5a\) och \(B=2\)', mt(r'(5a-2)(5a+2)=(5a)^2-2^2')),
         li(r'Kvadrera \(5a\) och 2', mt(r'(5a)^2=25a^2'), mt(r'2^2=4'))],
        r'\(25a^2-4\)',
        r'Kvadrera den första termen, \(5a\), och den andra termen, 2. Vilket tecken står mellan kvadraterna?')


def u_1_68(g):
    return en(
        [li(KONJ + r' med \(b=9\)', mt(r'(x+9)(x-9)=x^2-9^2')),
         li(r'\(9^2=81\)', mt(r'x^2-81')),
         li(r'Kontroll: \(9x\) och \(-9x\) tar ut varandra', mt(r'(x+9)(x-9)'), mt(r'=x^2-9x+9x-81'))],
        r'\(x^2-81\)',
        r'Det är samma två termer, \(x\) och 9, med plus i den ena parentesen och minus i den andra.')


def u_1_84(g):
    ut = en(
        [li('1003 och 997 ligger lika långt från 1000', mt(r'1003\cdot997=(1000+3)(1000-3)')),
         li(KONJ + r' med \(a=1000\) och \(b=3\)', mt(r'1000^2-3^2')),
         li(r'\(1000^2=1\,000\,000\) och \(3^2=9\)', mt(r'1\,000\,000-9=999\,991'))],
        r'999 991',
        r'Skriv 1003 och 997 som två tal lika långt från 1000 och använd \((a+b)(a-b)=a^2-b^2\).')
    ut['t'] = byt(g, '<p>Endast svar krävs.</p>', '')
    return ut


def u_1_120(g):
    return en(
        [li(KONJ + r' med \(a=2y\) och \(b=5\)', mt(r'(2y+5)(2y-5)=(2y)^2-5^2')),
         li(r'\((2y)^2=4y^2\), eftersom både 2 och \(y\) kvadreras', mt(r'4y^2-25'))],
        r'\(4y^2-25\)',
        r'Uttrycket har formen \((a+b)(a-b)\). Glöm inte att kvadrera både 2 och \(y\) i \(2y\).')


def u_1_245(g):
    return en(
        [li(KONJ + r' i den första produkten', mt(r'(3x-1)(3x+1)=9x^2-1')),
         li(KONJ + r' i den andra produkten', mt(r'(x-5)(x+5)=x^2-25')),
         li('Minustecknet byter tecken på båda termerna i den andra produkten', mt(r'9x^2-1-(x^2-25)'),
            mt(r'=9x^2-1-x^2+25')),
         li(r'Slå ihop \(9x^2-x^2\) och \(-1+25\)', mt(r'=8x^2+24'))],
        r'\(8x^2+24\)',
        r'Använd konjugatregeln i båda produkterna. Sätt sedan parentes runt den andra produkten när du subtraherar.')


def u_1_246(g):
    return en(
        [li(r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\) med \(a=7\) och \(b=y\)', mt(r'(7-y)(7+y)=7^2-y^2')),
         li(r'\(7^2=49\), och \(y^2\) dras bort', mt(r'49-y^2'))],
        r'\(49-y^2\)',
        r'Här står talet först: \(a=7\) och \(b=y\) i \((a-b)(a+b)=a^2-b^2\).')


def u_1_247(g):
    return en(
        [li('103 och 97 ligger lika långt från 100', mt(r'103\cdot97=(100+3)(100-3)')),
         li(KONJ + r' med \(a=100\) och \(b=3\)', mt(r'100^2-3^2')),
         li(r'\(100^2=10\,000\) och \(3^2=9\)', mt(r'10\,000-9=9\,991'))],
        r'9 991',
        r'Skriv 103 och 97 som \(100+3\) och \(100-3\).')


def u_1_248(g):
    return en(
        [li(KONJ + r' med \(a=2x\) och \(b=3y\)', mt(r'(2x+3y)(2x-3y)'), mt(r'=(2x)^2-(3y)^2')),
         li(r'Kvadrera både talet och variabeln i varje term', mt(r'(2x)^2=4x^2'), mt(r'(3y)^2=9y^2'))],
        r'\(4x^2-9y^2\)',
        r'Se \(2x\) och \(3y\) som de två termerna i konjugatregeln.')


def u_1_277(g):
    return en(
        [li(r'Båda termerna är kvadrater: \(25x^2=(5x)^2\) och \(4=2^2\)', mt(r'25x^2-4=(5x)^2-2^2')),
         li(r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\) med \(a=5x\) och \(b=2\)', mt(r'=(5x-2)(5x+2)')),
         li('Kontroll: multiplicera ihop faktorerna', mt(r'(5x-2)(5x+2)'), mt(r'=25x^2+10x-10x-4'), mt(r'=25x^2-4'))],
        r'\((5x-2)(5x+2)\)',
        r'Skriv \(25x^2\) och 4 som kvadrater och använd konjugatregeln baklänges.')


def u_1_278(g):
    return en(
        [li(KONJ + r' med \(a=7x\) och \(b=3\)', mt(r'(7x+3)(7x-3)=49x^2-9')),
         li(r'Lös \(49x^2-9=40\)', *rader(r'49x^2=49', r'x^2=1', r'x=1\text{ eller }x=-1')),
         li(r'Kontroll med \(x=1\)', mt(r'(7+3)(7-3)=10\cdot4=40'))],
        r'\(x=1\) eller \(x=-1\)',
        r'Förenkla vänsterledet med konjugatregeln. Vilka tal har kvadraten 1?')


def u_2_666(g):
    return en(
        [li(r'Konjugatregeln baklänges: \(A^2-B^2=(A+B)(A-B)\) med \(A=x+4\) och \(B=x-4\)',
            p(r'Hela uttrycket är en kvadrat minus en kvadrat.')),
         li(r'Summan \(A+B\)', mt(r'(x+4)+(x-4)=2x')),
         li(r'Skillnaden \(A-B\)', mt(r'(x+4)-(x-4)=8')),
         li(r'Produkten av summan och skillnaden', mt(r'2x\cdot8=16x')),
         li(r'Kontroll med \(x=1\)', mt(r'5^2-(-3)^2=25-9=16'))],
        r'\(16x\)',
        r'Uttrycket är en kvadrat minus en kvadrat. Konjugatregeln baklänges gör att du inte behöver utveckla '
        r'kvadraterna.')


def u_2_667(g):
    return en(
        [li(KONJ + r' med \(a=\sqrt{13}\) och \(b=3\)', mt(r'(\sqrt{13}+3)(\sqrt{13}-3)'), mt(r'=(\sqrt{13})^2-3^2')),
         li(r'\((\sqrt{13})^2=13\), eftersom kvadraten tar bort roten', mt(r'13-9=4'))],
        r'\(4\)',
        r'Parenteserna är konjugat. Vad blir \((\sqrt{13})^2\)?')


def u_2_670(g):
    return en(
        [li(KONJ + r' med \(a=2^x\) och \(b=3\)', mt(r'(2^x+3)(2^x-3)=(2^x)^2-3^2')),
         li(r'Potenslagen \((2^x)^2=2^{2x}=4^x\)', mt(r'(2^x)^2-3^2=4^x-9')),
         li(r'Uttryckets värde är 55', *rader(r'4^x-9=55', r'4^x=64')),
         li(r'\(64=4^3\)', mt(r'x=3')),
         li(r'Kontroll med \(x=3\): \(2^3=8\)', mt(r'(8+3)(8-3)=11\cdot5=55'))],
        r'\(x=3\)',
        r'Förenkla med konjugatregeln. Vad blir \((2^x)^2\) skrivet som en potens med basen 4?')


def u_2_671(g):
    return en(
        [li(KONJ + r' med \(a=x\) och \(b=\sqrt7\)', mt(r'(x+\sqrt7)(x-\sqrt7)=x^2-(\sqrt7)^2'), mt(r'=x^2-7')),
         li(r'Lös \(x^2-7=18\)', *rader(r'x^2=25', r'x=5\text{ eller }x=-5'))],
        r'\(x=-5\) eller \(x=5\)',
        r'Vad blir vänsterledet med konjugatregeln? Tänk på att \((\sqrt7)^2=7\).')


def u_2_672(g):
    return en(
        [li(r'Potenslagen \(A^2B^2=(AB)^2\)', mt(r'(\sqrt{x}+2)^2(\sqrt{x}-2)^2'), mt(r'=\big((\sqrt{x}+2)(\sqrt{x}-2)\big)^2')),
         li(KONJ + r' med \(a=\sqrt{x}\) och \(b=2\)', mt(r'(\sqrt{x}+2)(\sqrt{x}-2)=x-4'),
            p('Ekvationen blir'), mt(r'(x-4)^2=81')),
         li(r'\(x-4\) är 9 eller \(-9\)', *rader(r'x-4=9', r'x=13'), mt(r'x-4=-9'), mt(r'x=-5')),
         li(r'\(\sqrt{x}\) finns bara när \(x\ge0\)', p(r'Lösningen \(x=-5\) gäller därför inte.')),
         li(r'Kontroll med \(x=13\)', mt(r'(\sqrt{13}+2)(\sqrt{13}-2)=13-4=9'), mt(r'9^2=81'))],
        r'\(x=13\)',
        r'Utveckla inte kvadraterna var för sig. Skriv vänsterledet som en kvadrat av en enda produkt.')


def u_1_332(g):
    return en(
        [li(r'Kalla produkten \(P\) och multiplicera med \(2-1\), som är lika med 1', mt(r'P=(2-1)\cdot P'),
            p(r'Den första faktorn i \(P\) är \((2+1)\), så konjugatregeln kan användas direkt.')),
         li(KONJ + r' på de två första faktorerna', mt(r'(2-1)(2+1)=2^2-1')),
         li(r'Samma regel på \((2^2-1)(2^2+1)\)', mt(r'(2^2-1)(2^2+1)=2^4-1')),
         li(r'Samma regel två gånger till', mt(r'(2^4-1)(2^4+1)=2^8-1'), mt(r'(2^8-1)(2^8+1)=2^{16}-1')),
         li(r'\(2^{16}=2^8\cdot2^8=256\cdot256=65\,536\)', mt(r'P=65\,536-1=65\,535'))],
        r'65 535',
        r'Multiplicera med \(2-1\), som är lika med 1. Vilken regel kan du sedan använda gång på gång?')


def u_1_333(g):
    return en(
        [li(r'Konjugatregeln baklänges: \(x^2-y^2=(x-y)(x+y)\)', mt(r'(x-y)(x+y)=21')),
         li(r'Båda faktorerna är positiva heltal, och \(x+y\) är den större',
            p(r'21 kan skrivas som \(1\cdot21\) och \(3\cdot7\).')),
         li(r'Faktorparet \(1\cdot21\): \(x-y=1\) och \(x+y=21\)', p('Addera ekvationerna:'), *rader(r'2x=22', r'x=11'), mt(r'y=21-11=10')),
         li(r'Faktorparet \(3\cdot7\): \(x-y=3\) och \(x+y=7\)', p('Addera ekvationerna:'), *rader(r'2x=10', r'x=5'), mt(r'y=7-5=2')),
         li('Kontroll av båda lösningarna', mt(r'11^2-10^2=121-100=21'), mt(r'5^2-2^2=25-4=21'))],
        r'\((x,y)=(11,10)\) och \((5,2)\)',
        r'Faktorisera vänsterledet med konjugatregeln. På vilka sätt kan 21 skrivas som en produkt av två positiva heltal?')


def u_1_338(g):
    return en(
        [li(r'Kalla produkten \(P\) och multiplicera med \(3-1=2\)', mt(r'2P=(3-1)\cdot P'),
            p(r'Den första faktorn i \(P\) är \((3+1)\), så konjugatregeln kan användas direkt.')),
         li(KONJ + r' på de två första faktorerna', mt(r'(3-1)(3+1)=3^2-1')),
         li('Samma regel tre gånger till', mt(r'(3^2-1)(3^2+1)=3^4-1'), mt(r'(3^4-1)(3^4+1)=3^8-1'),
            mt(r'(3^8-1)(3^8+1)=3^{16}-1')),
         li(r'\(2P=3^{16}-1\), så dela med 2', mt(r'2P=43\,046\,721-1=43\,046\,720'),
            mt(r'P=\frac{43\,046\,720}{2}=21\,523\,360'))],
        r'21 523 360',
        r'Vad händer om du multiplicerar produkten med \((3-1)\)? Använd konjugatregeln steg för steg, och kom ihåg '
        r'att dela med 2 till sist.')


def u_1_339(g):
    return en(
        [li(r'899 ligger precis under kvadraten \(900=30^2\)', mt(r'899=900-1=30^2-1^2')),
         li(r'Konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\) med \(a=30\) och \(b=1\)', mt(r'30^2-1^2=(30-1)(30+1)'),
            mt(r'=29\cdot31')),
         li('Både 29 och 31 är primtal', p('Inget av dem är delbart med 2, 3 eller 5.'))],
        r'\(899=29\cdot31\)',
        r'Finns det en kvadrat nära 899? Använd konjugatregeln baklänges: \(a^2-b^2=(a-b)(a+b)\).')


def u_1_674(g):
    ut = en(
        [li(r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\) med \(a=x\) och \(b=4\)', mt(r'(x-4)(x+4)=x^2-16')),
         li('Dra bort 16 till', mt(r'x^2-16-16=x^2-32'))],
        r'\(x^2-32\)',
        r'Vilken regel kan du använda på \((x-4)(x+4)\)? Glöm inte att \(-16\) står kvar efter produkten.')
    ut['t'] = byt(g, '<p>Endast svar krävs.</p>', '')
    return ut


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
