r"""Kvalitetslyft fas 5, Ma2c: logaritmlagar, första delen 2.26–2.529 (16 uppgifter, 2026-12-22).

De äldsta korten hade facit utan rubriker och med lösa formler mitt i meningar. Några hade fel:
- 2.54 och 2.467 skrev lagen två gånger med olika bokstäver.
- 2.67 hade svarsraden ”et är 2.”.
- 2.281 och 2.529 slutade innan sista steget.
- 2.218 löste andragradsekvationen genom faktorisering.

Ledtrådarna i 2.54, 2.467, 2.469 och 2.470 hade lagar och uttryck som vanlig text.

Nu har varje facit numrerade steg, och rubriken namnger lagen, till exempel ”Produktlagen \(\lg a+\lg b=\lg(ab)\)” eller
”Potenslagen \(p\lg a=\lg a^p\)”. 2.218 använder pq-formeln. Ledtrådarna har matematiken i matematikläge.

I 2.468 är ”Endast svar krävs.” borttaget ur uppgiftstexten (svarsinstruktion, se ”Rena uppgifter”). Övriga
uppgiftstexter och alla svar är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmlagar-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmlagar'


def u_2_26(g):
    return enkel(
        [li(r'Produktlagen \(\lg a+\lg b=\lg(ab)\)', mt(r'\lg(2x)+\lg(5x)=\lg(10x^2)')),
         li(r'Kvotlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg(10x^2)-\lg10=\lg\frac{10x^2}{10}'), mt(r'=\lg(x^2)'))],
        r'\(\lg(x^2)\)')


def u_2_54(g):
    return enkel(
        [li(r'Produktlagen \(\lg a+\lg b=\lg(ab)\)', mt(r'\lg2+\lg50=\lg(2\cdot50)'), mt(r'=\lg100')),
         li(r'\(100=10^2\)', mt(r'\lg100=2'))],
        r'\(2\)',
        ledtrad=r'Använd produktlagen för logaritmer och förenkla produkten \(2\cdot50\).')


def u_2_67(g):
    return enkel(
        [li(r'Produktlagen: \(\lg(100a^2)=\lg100+\lg(a^2)\)', mt(r'\lg(100a^2)=2+\lg(a^2)')),
         li(r'Potenslagen \(\lg(a^2)=2\lg a\)', mt(r'\lg(100a^2)=2+2\lg a')),
         li(r'Dra bort \(2\lg a\)', mt(r'2+2\lg a-2\lg a=2'))],
        '2')


def u_2_109(g):
    return enkel(
        [li(r'Potenslagen \(p\lg a=\lg(a^p)\)', mt(r'2\lg(3x)=\lg\big((3x)^2\big)'), mt(r'=\lg(9x^2)')),
         li(r'Kvotlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg(9x^2)-\lg9=\lg\frac{9x^2}{9}'), mt(r'=\lg(x^2)'))],
        r'\(\lg(x^2)\)')


def u_2_217(g):
    return enkel(
        [li(r'Produktlagen \(\lg a+\lg b=\lg(ab)\)', mt(r'\lg5+\lg8=\lg(5\cdot8)'), mt(r'=\lg40'))],
        r'\(\lg40\)')


def u_2_218(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt0\) och \(x-6\gt0\)', p(r'Båda gäller när \(x\gt6\).')),
         li(r'Produktlagen: \(\lg\big(x(x-6)\big)=\lg40\)', mt(r'x(x-6)=40'), mt(r'x^2-6x-40=0')),
         li(r'pq-formeln med \(p=-6\) och \(q=-40\)', mt(r'x=3\pm\sqrt{9+40}'), mt(r'=3\pm7'), mt(r'x=10'), p('eller'),
            mt(r'x=-4')),
         li(r'Bara \(x=10\) uppfyller \(x\gt6\)', p(r'Pröva: \(\lg10+\lg4=\lg40\).'))],
        r'\(x=10\).')


def u_2_220(g):
    return enkel(
        [li(r'Potenslagen: \(2\lg x=\lg(x^2)\)', mt(r'\lg(x^2)=\lg81'), mt(r'x^2=81')),
         li(r'\(\lg x\) kräver \(x\gt0\), så bara den positiva roten', mt(r'x=\sqrt{81}'), mt(r'x=9'))],
        r'\(x=9\).')


def u_2_241(g):
    return enkel(
        [li(r'Potenslagen \(p\lg a=\lg(a^p)\)', p('Faktorn 2 flyttas upp som exponent.'), mt(r'2\lg3=\lg(3^2)'),
            mt(r'=\lg9'))],
        r'\(\lg9\).')


def u_2_250(g):
    return enkel(
        [li(r'Potenslagen: \(3\lg x=\lg(x^3)\)', mt(r'\lg(x^3)+\lg4-\lg(2x)')),
         li(r'Produkt- och kvotlagen: allt under en logaritm', mt(r'=\lg\frac{4x^3}{2x}')),
         li(r'Förkorta med \(2x\)', mt(r'=\lg(2x^2)'))],
        r'\(\lg(2x^2)\).')


def u_2_263(g):
    return enkel(
        [li(r'Addera ekvationerna: \(\lg b\) tar ut varandra', mt(r'2\lg a=4'), mt(r'\lg a=2'), mt(r'a=100')),
         li(r'Sätt in \(\lg a=2\) i \(\lg a+\lg b=3\)', mt(r'2+\lg b=3'), mt(r'\lg b=1'), mt(r'b=10'))],
        r'\(a=100\) och \(b=10\)')


def u_2_281(g):
    return enkel(
        [li(r'Kvotlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg(5x)-\lg x=\lg\frac{5x}{x}')),
         li(r'\(x\gt0\), så \(x\) kan förkortas bort', mt(r'\lg\frac{5x}{x}=\lg5'))],
        r'\(\lg5\).')


def u_2_467(g):
    return enkel(
        [li(r'Kvotlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg80-\lg8=\lg\frac{80}{8}'), mt(r'=\lg10')),
         li(r'\(10=10^1\)', mt(r'\lg10=1'))],
        r'\(1\)',
        ledtrad=r'Använd logaritmlagen för en differens: \(\lg a-\lg b=\lg\frac{a}{b}\).')


def u_2_468(g):
    har(g, '<p><strong>Endast svar krävs.</strong></p>')
    return enkel(
        [li(r'Produkt- och kvotlagen: allt under en logaritm', mt(r'\lg45+\lg20-\lg9=\lg\frac{45\cdot20}{9}')),
         li(r'Förenkla talet: \(\frac{45\cdot20}{9}=5\cdot20\)', mt(r'\lg(5\cdot20)=\lg100'), mt(r'=2'))],
        r'\(\lg100=2\).',
        t=g['t'].replace('<p><strong>Endast svar krävs.</strong></p>', ''))


def u_2_469(g):
    return enkel(
        [li(r'Kvotlagen \(\lg a-\lg b=\lg\frac{a}{b}\)', mt(r'\lg(50x)-\lg(2x)=\lg\frac{50x}{2x}')),
         li(r'\(x\gt0\), så \(x\) kan förkortas bort', mt(r'\lg\frac{50x}{2x}=\lg25'))],
        r'\(\lg25\).',
        ledtrad=r'Skriv differensen som logaritmen av en kvot och förkorta bort \(x\).')


def u_2_470(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x-1\gt0\) och \(x+1\gt0\)', p(r'Båda gäller när \(x\gt1\).')),
         li(r'Produktlagen: \(\lg\big((x-1)(x+1)\big)=1\)', mt(r'(x-1)(x+1)=10^1'), mt(r'x^2-1=10'), mt(r'x^2=11')),
         li(r'\(x=\pm\sqrt{11}\), men bara \(x\gt1\) fungerar', mt(r'x=\sqrt{11}'))],
        r'\(x=\sqrt{11}\).',
        ledtrad=r'Samla vänsterledet till \(\lg\big((x-1)(x+1)\big)\) och kom ihåg definitionsvillkoret.')


def u_2_529(g):
    return enkel(
        [li(r'Kvotlagen: \(\lg(50x)-\lg2=\lg\frac{50x}{2}\)', mt(r'=\lg(25x)')),
         li(r'Potenslagen: \(2\lg y=\lg(y^2)\)', mt(r'\lg(25x)+\lg(y^2)')),
         li(r'Produktlagen: \(\lg a+\lg b=\lg(ab)\)', mt(r'=\lg(25xy^2)'))],
        r'\(\lg(25xy^2)\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
