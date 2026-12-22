r"""Kvalitetslyft fas 5, Ma2c: andragradsekvationer_tillampningar, fjärde delen 2.1742–2.1757 (16 uppgifter, 2026-12-22).

Uppgifterna från påfyllnaden 2026-12-09 hade redan rubriker, men räkningarna stod i aligned-block med flera led
i samma ruta, ⇒ och \quad i raderna, och rubriker som ”Ställ upp ekvationen” och ”Ställ upp och skriv i
normalform”. Nu står en räkning per rad, rubrikerna beskriver steget, och roten som inte passar prövas i
ett eget steg. Metoderna varierar: 2.1754 faktoriseras och 2.1756 löses med kvadratkomplettering i stället för
pq-formeln. Ledtråden i 2.1754 följer det nya facit. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tillampningar-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsekvationer_tillampningar'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1742(g):
    return en(
        [li(r'Tomtens area: \(x^2=625\)', p(r'Kalla sidan \(x\) m.')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{625}=\pm25\)',
            p(r'En sida kan inte vara \(-25\) m. Kontroll: \(25\cdot25=625\).'))],
        'Tomtens sida är 25 m.')


def u_2_1743(g):
    return en(
        [li(r'Talet som är 4 större: \(x+4\)', p(r'Det första talet är \(x\), och det andra är 4 större.')),
         li(r'Produkten är \(x\cdot(x+4)\)', mt(r'x(x+4)=45'),
            p(r'Ekvationen har lösningen \(x=5\), som ger \(5\cdot9=45\).'))],
        r'\(x(x+4)=45\)')


def u_2_1744(g):
    return en(
        [li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=121\pi')),
         li(r'Dela båda leden med \(\pi\)', mt(r'r^2=121')),
         li(r'Kvadratrotsmetoden: \(r=\pm11\)', p(r'En radie är positiv, så \(r=11\).'))],
        'Radien är 11 m.')


def u_2_1745(g):
    return en(
        [li(r'Kvadraten lika med fem gånger talet: \(x^2=5x\)', mt(r'x^2-5x=0'),
            p(r'Att dela med \(x\) tar bort lösningen \(x=0\).')),
         li(r'Bryt ut \(x\)', mt(r'x(x-5)=0')),
         li(r'Nollproduktmetoden: \(x=0\) eller \(x-5=0\)', mt(r'x=0'), mt(r'x=5'),
            p(r'Kontroll: \(0^2=5\cdot0\) och \(5^2=25=5\cdot5\).'))],
        'Talet kan vara 0 eller 5.')


def u_2_1746(g):
    return en(
        [li(r'Bredden \(x\) cm och längden \(3x\) cm', mt(r'x\cdot3x=108'), mt(r'3x^2=108')),
         li(r'Dela med 3: \(x^2=36\)', p(r'Bredden är positiv, så \(x=6\).')),
         li(r'Längden är tre gånger bredden: \(3\cdot6=18\)', p(r'Kontroll: \(6\cdot18=108\).'))],
        'Rektangeln är 18 cm lång.')


def u_2_1747(g):
    return en(
        [li(r'Kvadraten plus 7: \(x^2+7=32\)', mt(r'x^2=25')),
         li(r'Både \(5^2\) och \((-5)^2\) är 25', mt(r'x=\pm5'),
            p(r'Kontroll: \((-5)^2+7=25+7=32\).'))],
        r'Talet kan vara 5 eller \(-5\).')


def u_2_1748(g):
    return en(
        [li(r'Pythagoras sats: \(x^2+x^2=10^2\)',
            p(r'Diagonalen delar kvadraten i två rätvinkliga trianglar med kateterna \(x\) och \(x\).'), mt(r'2x^2=100'),
            mt(r'x^2=50')),
         li(r'Sidan är den positiva roten: \(x=\sqrt{50}\)', mt(r'x\approx7{,}07'),
            p(r'Kontroll: \(7{,}07^2+7{,}07^2\approx100\).'))],
        r'Sidan är \(\sqrt{50}\approx7{,}07\) cm.')


def u_2_1749(g):
    return en(
        [li(r'Kvadraten av ett negativt tal är positiv: \((-6)^2=(-6)\cdot(-6)\)', mt(r'(-6)^2=36')),
         li(r'\(x^2=36\) har två lösningar', mt(r'x=6'), mt(r'x=-6'),
            p(r'Lisa har missat den negativa lösningen.'))],
        r'Lösningen \(x=-6\).')


def u_2_1750(g):
    return en(
        [li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'\frac{2x\cdot x}{2}=121'), mt(r'x^2=121')),
         li(r'Höjden är den positiva roten: \(x=11\)', p(r'\(x=-11\) kan inte vara en höjd.')),
         li(r'Basen är \(2x=2\cdot11=22\)', p(r'Kontroll: \(\frac{22\cdot11}{2}=121\).'))],
        'Basen är 22 cm.')


def u_2_1751(g):
    return en(
        [li(r'Produkten är noll: \((x-3)(x+7)=0\)', p('Parenteserna behöver inte multipliceras ihop.')),
         li(r'Nollproduktmetoden: \(x-3=0\) eller \(x+7=0\)', mt(r'x=3'), mt(r'x=-7'))],
        r'\(x=3\) eller \(x=-7\)')


def u_2_1752(g):
    return en(
        [li(r'Bordets area: \(x^2=12{,}25\)', p(r'Kalla sidan \(x\) dm.')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{12{,}25}=\pm3{,}5\)',
            p(r'En sida är positiv, så \(x=3{,}5\). Kontroll: \(3{,}5\cdot3{,}5=12{,}25\).'))],
        'Sidan är 3,5 dm.')


def u_2_1753(g):
    return en(
        [li(r'Kvadratens area: \((x-1)^2=144\)', mt(r'x-1=12'), mt(r'x-1=-12'),
            p(r'Både 12 och \(-12\) har kvadraten 144.')),
         li(r'Sidan \(x-1\) måste vara positiv', mt(r'x-1=12'), mt(r'x=13'),
            p(r'Kontroll: sidan är \(13-1=12\) cm och \(12^2=144\).'))],
        r'\(x=13\)')


def u_2_1754(g):
    return en(
        [li(r'Talet plus dess kvadrat: \(x+x^2=12\)', mt(r'x^2+x-12=0')),
         li(r'Faktorisera: två tal med summan \(1\) och produkten \(-12\)', p(r'Talen 4 och \(-3\) fungerar.'),
            mt(r'(x+4)(x-3)=0')),
         li(r'Nollproduktmetoden: \(x=-4\) eller \(x=3\)', mt(r'3+3^2=12'), mt(r'-4+(-4)^2=12'))],
        r'Talet kan vara 3 eller \(-4\).',
        ledtrad=r'Kalla talet \(x\) och skriv ekvationen som \(x^2+x-12=0\). Vilka två tal har summan 1 och produkten \(-12\)?')


def u_2_1755(g):
    return en(
        [li(r'Bredden \(x\) m och längden \(x+5\) m', mt(r'x(x+5)=104'), mt(r'x^2+5x-104=0')),
         li(PQR, p(r'Här är \(p=5\) och \(q=-104\).'), mt(r'x=-2{,}5\pm\sqrt{6{,}25+104}'),
            mt(r'x=-2{,}5\pm\sqrt{110{,}25}'), mt(r'x=-2{,}5\pm10{,}5')),
         li(r'Två fall: \(x=8\) och \(x=-13\)',
            p(r'En bredd kan inte vara negativ. Bredden är 8 m och längden \(8+5=13\) m.'), mt(r'8\cdot13=104'))],
        'Altanen är 8 m bred och 13 m lång.')


def u_2_1756(g):
    return en(
        [li(r'Udda tal i följd skiljer sig med 2: \(x\) och \(x+2\)', mt(r'x(x+2)=143'), mt(r'x^2+2x=143')),
         li(r'Kvadratkomplettering: lägg till \(1\) i båda leden', mt(r'x^2+2x+1=144'), mt(r'(x+1)^2=144')),
         li(r'Två fall: \(x+1=12\) eller \(x+1=-12\)', mt(r'x=11'), mt(r'x=-13'),
            p(r'Talen ska vara positiva, så \(x=11\). Talen är 11 och 13, och \(11\cdot13=143\).'))],
        'Talen är 11 och 13.')


def u_2_1757(g):
    return en(
        [li(r'Pythagoras sats: \(x^2+(x+14)^2=26^2\)', mt(r'x^2+x^2+28x+196=676'), mt(r'2x^2+28x-480=0')),
         li(r'Dela med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2+14x-240=0')),
         li(PQR, p(r'Här är \(p=14\) och \(q=-240\).'), mt(r'x=-7\pm\sqrt{49+240}'), mt(r'x=-7\pm17')),
         li(r'Två fall: \(x=10\) och \(x=-24\)',
            p(r'En katet kan inte vara negativ. Kateterna är 10 cm och \(10+14=24\) cm.'), mt(r'10^2+24^2=676=26^2'))],
        'Kateterna är 10 cm och 24 cm.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
