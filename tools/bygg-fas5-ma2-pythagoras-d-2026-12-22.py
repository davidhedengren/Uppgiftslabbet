r"""Kvalitetslyft fas 5, Ma2c: pythagoras, fjärde delen 3.624–3.634 (11 uppgifter på nivå 1, 2026-12-22).

Förut:
- Facit var löpande text (3.626–3.629, 3.631, 3.633 och 3.634), eller hade rubriker utan matematik.
- Exempel på rubriker: ”Pythagoras sats”, ”Lös ut x²” och ”Rimlighet”.
- I 3.629 och 3.632 stod flera likheter på samma rad.
- I 3.632 stod ”ungefär”.
- Flervalens svarsrader (”Ja.”, ”Nej.”) motiverade inte svaret.

Nu:
- Pythagoras sats står i rubriken med uppgiftens tal, och roten skrivs ut.
- Varje räkning står på en egen rad.
- Omvändningen till Pythagoras sats har en egen rubrik.
- Svarsraderna i flervalen är samma som det rätta alternativet.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-pythagoras-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'pythagoras'


def u_3_624(g):
    return enkel(
        [li(r'Pythagoras sats: \(c^2=9^2+40^2\)', p(r'Hypotenusan \(c\) ligger mitt emot den räta vinkeln.'),
            mt(r'c^2=81+1600'), mt(r'c^2=1681')),
         li(r'Dra roten ur: \(c=\sqrt{1681}\)', mt(r'c=41'))],
        r'\(c=41\)')


def u_3_625(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+10^2=26^2\)', p('Hypotenusan är 26 cm.'), mt(r'x^2=676-100'), mt(r'x^2=576')),
         li(r'Dra roten ur: \(x=\sqrt{576}\)', mt(r'x=24'))],
        r'\(x=24\) cm')


def u_3_626(g):
    return enkel(
        [li(r'Hypotenusan ligger mitt emot den räta vinkeln vid \(P\)',
            p(r'Sidan mitt emot hörnet \(P\) är den som inte går genom \(P\). Både \(PQ\) och \(PR\) går genom \(P\).')),
         li(r'Sidan som inte går genom \(P\) är \(QR\)', p('Hypotenusan är också triangelns längsta sida.'))],
        r'Sidan \(QR\).')


def u_3_627(g):
    return enkel(
        [li(r'Sidan \(r\) ligger mitt emot den räta vinkeln', p(r'\(r\) är hypotenusan, och \(p\) och \(q\) är kateter.')),
         li(r'Pythagoras sats: kateternas kvadrater tillsammans \(=\) hypotenusans kvadrat', mt(r'p^2+q^2=r^2'))],
        r'\(p^2+q^2=r^2\).')


def u_3_628(g):
    return enkel(
        [li(r'Pythagoras sats: \(d^2=7^2+15^2\)', p('Diagonalen är hypotenusa med kateterna 7 cm och 15 cm.'),
            mt(r'd^2=49+225'), mt(r'd^2=274')),
         li(r'Dra roten ur: \(d=\sqrt{274}\)', mt(r'd\approx16{,}6\ \text{cm}'))],
        'Cirka 16,6 cm.')


def u_3_629(g):
    return enkel(
        [li(r'Pythagoras sats: \(d^2=100^2+64^2\)', p('Planens längd och bredd är kateter, och Elins väg är hypotenusan.'),
            mt(r'd^2=10\,000+4096'), mt(r'd^2=14\,096')),
         li(r'Dra roten ur: \(d=\sqrt{14\,096}\)', mt(r'd\approx118{,}7\ \mathrm m'))],
        'Cirka 119 m.')


def u_3_630(g):
    return enkel(
        [li(r'Pythagoras sats: \(h^2+30^2=50^2\)', p('Linan är hypotenusan.'), mt(r'h^2=2500-900'), mt(r'h^2=1600')),
         li(r'Dra roten ur: \(h=\sqrt{1600}\)', mt(r'h=40'))],
        '40 m')


def u_3_631(g):
    return enkel(
        [li(r'Räkna rutorna: \(3\) cm åt sidan och \(4\) cm uppåt',
            p(r'Den räta vinkeln bildas av rutnätets linjer, och \(AB\) är hypotenusan.')),
         li(r'Pythagoras sats: \(AB^2=3^2+4^2\)', mt(r'AB^2=9+16'), mt(r'AB^2=25')),
         li(r'Dra roten ur: \(AB=\sqrt{25}\)', mt(r'AB=5\ \text{cm}'))],
        '5 cm.')


def u_3_632(g):
    return enkel(
        [li(r'Pythagoras sats: \(L^2=9{,}6^2+0{,}8^2\)', p('Rampen är hypotenusan.'), mt(r'L^2=92{,}16+0{,}64'),
            mt(r'L^2=92{,}8')),
         li(r'Dra roten ur: \(L=\sqrt{92{,}8}\)', mt(r'L\approx9{,}63\ \mathrm m'),
            p('Rampen är flack, så den blir bara lite längre än 9,6 m.'))],
        'cirka 9,63 m')


def u_3_633(g):
    return enkel(
        [li(r'De två kortaste sidorna: \(8^2+15^2\)', mt(r'8^2+15^2=64+225'), mt(r'8^2+15^2=289')),
         li(r'Den längsta sidan: \(17^2\)', mt(r'17^2=289')),
         li(r'Omvändningen till Pythagoras sats: \(8^2+15^2=17^2\)',
            p('När summan av de två kortaste sidornas kvadrater är lika med den längsta sidans kvadrat är triangeln '
              'rätvinklig.'))],
        r'Ja, eftersom \(8^2+15^2=17^2\)')


def u_3_634(g):
    return enkel(
        [li(r'De två kortaste sidorna: \(5^2+6^2\)', mt(r'5^2+6^2=25+36'), mt(r'5^2+6^2=61')),
         li(r'Den längsta sidan: \(8^2\)', mt(r'8^2=64')),
         li(r'\(61\ne64\), så Pythagoras sats gäller inte',
            p('I en rätvinklig triangel skulle summan bli lika med den längsta sidans kvadrat.'))],
        r'Nej, eftersom \(5^2+6^2\neq8^2\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
