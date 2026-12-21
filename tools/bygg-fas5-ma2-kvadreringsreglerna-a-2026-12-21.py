r"""Kvalitetslyft fas 5, Ma2c: kvadreringsreglerna, första delen 1.23–1.350 (22 uppgifter, 2026-12-21).

Många facit hade steg utan rubriker (”Utveckla vänsterledet:”, ”Alltså”, ”Då är”), uträkningar inbakade i löptext,
⇒-kedjor och långa rader med tre likhetstecken. I 1.69 stod rötterna utan metod, och delkorten i 1.46 hade bara en
rad och ingen ledtråd. Nu står kvadreringsregeln utskriven i rubriken med vad \(a\) och \(b\) är (\(A\) och \(B\)
när uppgiftens variabel heter \(a\)), och varje rad har en uträkning: kvadraten, dubbla produkten och den sista
kvadraten var för sig. Koefficienter jämförs en i taget, och 1.69 löser andragradsekvationen med pq-formeln
(Ma2-undantaget i FACITMALL). Ledtrådarna är skrivna för varje uppgift i stället för de gemensamma meningarna
”Jämför uttrycket med någon av kvadreringsreglerna …” och ”Leta efter en kvadreringsregel eller konjugatregeln …”.
”Endast svar krävs.” är borttaget ur 1.222. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-kvadreringsreglerna-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, facit, delad  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kvadreringsreglerna'
K1 = r'Första kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)'
K2 = r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)'
K1AB = r'Första kvadreringsregeln: \((A+B)^2=A^2+2AB+B^2\)'
K2AB = r'Andra kvadreringsregeln: \((A-B)^2=A^2-2AB+B^2\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def byt(g, gammalt, nytt):
    assert g['t'].count(gammalt) == 1, g['id']
    return g['t'].replace(gammalt, nytt)


def u_1_23(g):
    return en(
        [li(K1 + r' med \(a=3x\) och \(b=4\)', mt(r'(3x+4)^2'), mt(r'=(3x)^2+2\cdot3x\cdot4+4^2')),
         li(r'Räkna ut de tre termerna', mt(r'(3x)^2=9x^2'), mt(r'2\cdot3x\cdot4=24x'), mt(r'4^2=16'))],
        r'\(9x^2+24x+16\)',
        r'Använd \((a+b)^2=a^2+2ab+b^2\) med \(a=3x\) och \(b=4\). Glöm inte mittentermen \(2ab\).')


def u_1_24(g):
    return en(
        [li(K1 + r' med \(a=x\)', mt(r'(x+b)^2=x^2+2bx+b^2')),
         li(r'\(x\)-termerna ska vara lika: \(2b=12\)', *rader(r'2b=12', r'b=6')),
         li(r'Konstanttermen är \(c=b^2\)', mt(r'c=6^2=36')),
         li(r'Kontroll: \((x+6)^2\)', mt(r'(x+6)^2=x^2+12x+36'))],
        r'\(b=6\) och \(c=36\)')


def u_1_40(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=5\)', mt(r'(x+5)^2=x^2+2\cdot x\cdot5+5^2')),
         li(r'Mittentermen är \(2\cdot x\cdot5=10x\)', mt(r'=x^2+10x+25'))],
        r'\(x^2+10x+25\)',
        r'Skriv \((x+5)^2\) som \((x+5)(x+5)\), eller använd första kvadreringsregeln. Hur stor blir mittentermen?')


def u_1_43(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=6\)', mt(r'(x-6)^2=x^2-2\cdot x\cdot6+6^2'), mt(r'=x^2-12x+36')),
         li(r'Jämför \(x\)-termerna i \(x^2+ax+36\) och \(x^2-12x+36\)', mt(r'a=-12'))],
        r'\(a=-12\)',
        r'Utveckla \((x-6)^2\) med andra kvadreringsregeln och jämför \(x\)-termen med \(ax\).')


def u_1_46(g):
    a = [li(K1 + r' med \(a=x\) och \(b=6\)', mt(r'(x+6)^2=x^2+2\cdot x\cdot6+6^2')),
         li(r'Mittentermen är \(2\cdot x\cdot6=12x\)', mt(r'=x^2+12x+36'))]
    b = [li(K2 + r' med \(a=3x\) och \(b=2\)', mt(r'(3x-2)^2'), mt(r'=(3x)^2-2\cdot3x\cdot2+2^2')),
         li(r'\((3x)^2=9x^2\) och mittentermen \(2\cdot3x\cdot2=12x\)', mt(r'=9x^2-12x+4'))]
    return delf(g, (a, r'\(x^2+12x+36\)', r'Använd \((a+b)^2=a^2+2ab+b^2\). Vad blir mittentermen \(2ab\)?'),
                (b, r'\(9x^2-12x+4\)', r'Använd \((a-b)^2=a^2-2ab+b^2\) med \(a=3x\) och \(b=2\). Kvadrera hela \(3x\).'))


def u_1_48(g):
    return en(
        [li(K2 + r' med \(a=x\) och \(b=4\)', mt(r'(x-4)^2'), mt(r'=x^2-2\cdot x\cdot4+4^2'), mt(r'=x^2-8x+16')),
         li('Leo har glömt mittentermen och fått fel tecken på konstanten',
            p(r'Mittentermen \(-8x\) saknas, och \((-4)^2=16\) är positivt, inte \(-16\).'),
            p(r'\(x^2-16\) är i stället konjugatregeln, \((x-4)(x+4)\).')),
         li(r'Kontroll med \(x=5\)', mt(r'(5-4)^2=1'), mt(r'25-40+16=1'), p(r'Leos uttryck ger \(25-16=9\), som är fel.'))],
        r'Leo har tappat mittentermen \(-8x\) och fått fel tecken på konstanttermen. Rätt är \((x-4)^2=x^2-8x+16\).')


def u_1_49(g):
    return en(
        [li(K2 + r' med \(a=2x\) och \(b=5\)', mt(r'(2x-5)^2'), mt(r'=(2x)^2-2\cdot2x\cdot5+5^2')),
         li(r'Räkna ut de tre termerna', mt(r'(2x)^2=4x^2'), mt(r'2\cdot2x\cdot5=20x'), mt(r'5^2=25'))],
        r'\(4x^2-20x+25\)',
        r'Använd \((a-b)^2=a^2-2ab+b^2\) med \(a=2x\) och \(b=5\). Mittentermen får minustecken.')


def u_1_69(g):
    return en(
        [li(r'Kvadreringsreglerna: \((A+B)^2=A^2+2AB+B^2\) och \((A-B)^2=A^2-2AB+B^2\)', mt(r'(2x+a)^2=4x^2+4ax+a^2'), mt(r'(x-b)^2=x^2-2bx+b^2')),
         li('Subtrahera och samla termerna efter grad', mt(r'4x^2+4ax+a^2-(x^2-2bx+b^2)'),
            mt(r'=3x^2+(4a+2b)x+a^2-b^2')),
         li(r'Jämför \(x\)-termerna och konstanttermerna med \(3x^2+14x-5\)', *rader(r'4a+2b=14', r'b=7-2a'),
            mt(r'a^2-b^2=-5')),
         li(r'Sätt in \(b=7-2a\) och skriv på normalform', mt(r'a^2-(49-28a+4a^2)=-5'), mt(r'-3a^2+28a-44=0'),
            mt(r'a^2-\frac{28}{3}a+\frac{44}{3}=0')),
         li(r'pq-formeln: \(a=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
            p(r'Här är \(p=-\frac{28}{3}\) och \(q=\frac{44}{3}\):'),
            mt(r'a=\frac{14}{3}\pm\sqrt{\frac{196}{9}-\frac{132}{9}}'), mt(r'a=\frac{14}{3}\pm\frac{8}{3}')),
         li(r'Bara \(a=2\) ger ett positivt \(b\)', mt(r'a=\frac{22}{3}:\ b=7-\frac{44}{3}=-\frac{23}{3}'),
            mt(r'a=2:\ b=7-4=3')),
         li(r'Kontroll med \(a=2\) och \(b=3\)', mt(r'(2x+2)^2-(x-3)^2'), mt(r'=4x^2+8x+4-x^2+6x-9'),
            mt(r'=3x^2+14x-5'))],
        r'\(a=2\) och \(b=3\)',
        r'Utveckla båda kvadraterna och jämför \(x\)-termerna och konstanttermerna med högerledet. Du får två ekvationer '
        r'för \(a\) och \(b\).')


def u_1_85(g):
    return en(
        [li(K2AB + r' med \(A=2a\) och \(B=3\)', mt(r'(2a-3)^2'), mt(r'=(2a)^2-2\cdot2a\cdot3+3^2')),
         li(r'Räkna ut de tre termerna', mt(r'(2a)^2=4a^2'), mt(r'2\cdot2a\cdot3=12a'), mt(r'3^2=9'))],
        r'\(4a^2-12a+9\)',
        r'Andra kvadreringsregeln med termerna \(2a\) och 3. Kvadrera hela \(2a\) och glöm inte mittentermen.')


def u_1_95(g):
    return en(
        [li(K1 + r' med \(a=x\)', mt(r'(x+b)^2=x^2+2bx+b^2')),
         li(r'Konstanttermerna ska vara lika: \(b^2=16\)', mt(r'b=4\text{ eller }b=-4')),
         li(r'\(x\)-termerna ska vara lika: \(a=2b\)', mt(r'b=4:\ a=8'), mt(r'b=-4:\ a=-8')),
         li('Kontroll', mt(r'(x+4)^2=x^2+8x+16'), mt(r'(x-4)^2=x^2-8x+16'))],
        r'\(a=8\) eller \(a=-8\)')


def u_1_135(g):
    return en(
        [li(r'Kvadreringsreglerna: \((x+a)^2=x^2+2ax+a^2\) och \((x-b)^2=x^2-2bx+b^2\)',
            mt(r'(x+a)^2-(x-b)^2'), mt(r'=x^2+2ax+a^2-x^2+2bx-b^2')),
         li(r'\(x^2\) tar ut varandra', mt(r'=2(a+b)x+a^2-b^2')),
         li(r'\(x\)-termerna ska vara lika: \(2(a+b)=10\)', mt(r'a+b=5')),
         li(r'Konstanttermerna: \(a^2-b^2=15\), och konjugatregeln ger \((a+b)(a-b)\)', mt(r'5(a-b)=15'),
            mt(r'a-b=3')),
         li(r'Addera \(a+b=5\) och \(a-b=3\)', *rader(r'2a=8', r'a=4'), mt(r'b=5-4=1')),
         li(r'Kontroll med \(a=4\) och \(b=1\)', mt(r'(x+4)^2-(x-1)^2'), mt(r'=x^2+8x+16-(x^2-2x+1)'), mt(r'=10x+15'))],
        r'\(a=4\) och \(b=1\)')


def u_1_212(g):
    return en(
        [li(r'Första kvadreringsregeln: \((x+a)^2=x^2+2ax+a^2\)', p(r'Jämför med \(x^2+px+49\).')),
         li(r'Konstanttermerna ska vara lika: \(a^2=49\)', mt(r'a=7\text{ eller }a=-7')),
         li(r'\(x\)-termerna ger \(p=2a\)', mt(r'a=7:\ p=14'), mt(r'a=-7:\ p=-14')),
         li('Kontroll', mt(r'(x+7)^2=x^2+14x+49'), mt(r'(x-7)^2=x^2-14x+49'))],
        r'\(p=14\) eller \(p=-14\)')


def u_1_222(g):
    ut = en(
        [li(K2 + r' med \(a=3x\) och \(b=2\)', mt(r'(3x-2)^2'), mt(r'=(3x)^2-2\cdot3x\cdot2+2^2')),
         li(r'Räkna ut de tre termerna', mt(r'=9x^2-12x+4'))],
        r'\(9x^2-12x+4\)')
    ut['t'] = byt(g, '<p><strong>Endast svar krävs.</strong></p>', '')
    return ut


def u_1_249(g):
    return en(
        [li(K2 + r' med \(a=2x\) och \(b=7\)', mt(r'(2x-7)^2'), mt(r'=(2x)^2-2\cdot2x\cdot7+7^2')),
         li(r'\((2x)^2=4x^2\), \(2\cdot2x\cdot7=28x\) och \(7^2=49\)', mt(r'=4x^2-28x+49'))],
        r'\(4x^2-28x+49\)')


def u_1_250(g):
    return en(
        [li(r'Första och sista termen är kvadrater: \(x^2\) och \(36=6^2\)',
            p(r'Om uttrycket är \((x+6)^2\) ska mittentermen vara \(2\cdot x\cdot6\).')),
         li(r'Mittentermen stämmer: \(2\cdot x\cdot6=12x\)', p(r'Uttrycket har formen \(a^2+2ab+b^2\) med \(a=x\) och \(b=6\).')),
         li(K1 + r' baklänges', mt(r'x^2+12x+36=(x+6)^2'))],
        r'\(x^2+12x+36=(x+6)^2\)',
        r'Vilket tal har kvadraten 36? Jämför sedan mittentermen \(12x\) med \(2\cdot x\cdot b\).')


def u_1_251(g):
    return en(
        [li(r'Andra kvadreringsregeln: \((x-a)^2=x^2-2ax+a^2\)', p(r'Jämför med \(x^2-10x+25\).')),
         li(r'\(x\)-termerna ska vara lika: \(2a=10\)', *rader(r'2a=10', r'a=5')),
         li(r'Kontroll av konstanttermen', mt(r'a^2=5^2=25'))],
        r'\(a=5\)')


def u_1_252(g):
    return en(
        [li(K1 + r' på vänsterledet', mt(r'(x+3)^2=x^2+6x+9')),
         li(r'\(x^2\) finns i båda leden och tar ut varandra', mt(r'x^2+6x+9=x^2+15'), mt(r'6x+9=15')),
         li(r'Lös \(6x+9=15\)', *rader(r'6x=6', r'x=1')),
         li(r'Kontroll med \(x=1\)', mt(r'(1+3)^2=16'), mt(r'1^2+15=16'))],
        r'\(x=1\)')


def u_1_309(g):
    a = facit([li(K1 + r' med \(a=x\) och \(b=5\)', mt(r'(x+5)^2=x^2+2\cdot x\cdot5+5^2'), mt(r'=x^2+10x+25'))],
              r'\(x^2+10x+25\)')
    b = facit([li(r'Konjugatregeln: \((a-b)(a+b)=a^2-b^2\) med \(a=3x\) och \(b=2\)', mt(r'(3x-2)(3x+2)'),
                  mt(r'=(3x)^2-2^2=9x^2-4'))],
              r'\(9x^2-4\)')
    c = facit([li(r'Första och sista termen är kvadrater: \(x^2\) och \(25=5^2\)',
                  p(r'Mittentermen \(-10x=-2\cdot x\cdot5\) passar andra kvadreringsregeln.')),
               li(K2 + r' baklänges', mt(r'x^2-10x+25=(x-5)^2'))],
              r'\((x-5)^2\)')
    return dict(s=delad([a, b, c]))


def u_2_668(g):
    return en(
        [li(K1 + r' med \(a=\sqrt{x}\) och \(b=2\)', mt(r'(\sqrt{x}+2)^2'), mt(r'=(\sqrt{x})^2+2\cdot2\sqrt{x}+2^2'),
            mt(r'=x+4\sqrt{x}+4')),
         li(r'\(4\sqrt{x}\) och \(-4\sqrt{x}\) tar ut varandra', mt(r'x+4\sqrt{x}+4-4\sqrt{x}=x+4'))],
        r'\(x+4\)',
        r'Utveckla \((\sqrt{x}+2)^2\) med första kvadreringsregeln. Vad blir \((\sqrt{x})^2\)?')


def u_2_669(g):
    return en(
        [li(K1 + r' med \(a=x\) och \(b=\sqrt5\)', mt(r'(x+\sqrt5)^2=x^2+2\sqrt5x+5')),
         li(K2 + r' med \(a=x\) och \(b=\sqrt5\)', mt(r'(x-\sqrt5)^2=x^2-2\sqrt5x+5')),
         li(r'Mittentermerna \(2\sqrt5x\) och \(-2\sqrt5x\) tar ut varandra', mt(r'x^2+5+x^2+5=2x^2+10'))],
        r'\(2x^2+10\)',
        r'Utveckla båda kvadraterna. Vad händer med mittentermerna när du lägger ihop dem?')


def u_2_673(g):
    return en(
        [li(r'Kvadreringsreglerna med \(a=2^x\) och \(b=\sqrt5\)', mt(r'(2^x+\sqrt5)^2=2^{2x}+2\sqrt5\cdot2^x+5'),
            mt(r'(2^x-\sqrt5)^2=2^{2x}-2\sqrt5\cdot2^x+5')),
         li('Mittentermerna tar ut varandra när kvadraterna adderas', mt(r'2\cdot2^{2x}+10=42')),
         li(r'Lös ut \(2^{2x}\)', *rader(r'2\cdot2^{2x}=32', r'2^{2x}=16')),
         li(r'\(16=2^4\), så exponenterna är lika', *rader(r'2x=4', r'x=2')),
         li(r'Kontroll med \(x=2\): \(2^2=4\)', mt(r'(4+\sqrt5)^2+(4-\sqrt5)^2'), mt(r'=2\cdot16+2\cdot5=42'))],
        r'\(x=2\)',
        r'Utveckla båda kvadraterna. Mittentermerna tar ut varandra, och kvar blir en ekvation med \(2^{2x}\).')


def u_1_350(g):
    a = facit([li(K1 + r' på \(x+\frac{1}{x}\)', mt(r'\left(x+\frac{1}{x}\right)^2'),
                  mt(r'=x^2+2\cdot x\cdot\frac{1}{x}+\frac{1}{x^2}')),
               li(r'Mittentermen är \(2\cdot x\cdot\frac{1}{x}=2\)', mt(r'\left(x+\frac{1}{x}\right)^2=x^2+2+\frac{1}{x^2}')),
               li(r'Sätt in \(x+\frac{1}{x}=5\)', mt(r'25=x^2+2+\frac{1}{x^2}'), mt(r'x^2+\frac{1}{x^2}=23'))],
              '23')
    b = facit([li(r'Samma regel på \(x^2+\frac{1}{x^2}\)', mt(r'\left(x^2+\frac{1}{x^2}\right)^2'),
                  mt(r'=x^4+2+\frac{1}{x^4}')),
               li(r'Sätt in \(x^2+\frac{1}{x^2}=23\)', mt(r'23^2=x^4+2+\frac{1}{x^4}'), mt(r'x^4+\frac{1}{x^4}=529-2=527'))],
              '527')
    return dict(s=delad([a, b]), ledtrad=p(r'Kvadrera \(x+\frac{1}{x}\). Vad blir mittentermen '
                                         r'\(2\cdot x\cdot\frac{1}{x}\)?'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
