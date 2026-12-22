r"""Kvalitetslyft fas 5, Ma2c: pythagoras, andra delen 3.187–3.353 (12 uppgifter, 2026-12-22).

Förut:
- Facit var löpande text (3.193, 3.199 och 3.241–3.243), eller hade rubriker utan matematik.
- Exempel på rubriker: ”Dra roten ur”, ”Lös ut x²” och ”Pythagoras sats”.
- 3.187 och 3.302 hade aligned, \quad och ⇒.

Nu:
- Pythagoras sats står i rubriken med uppgiftens tal, och roten skrivs ut, till exempel ”Dra roten ur:
  \(x=\sqrt{5{,}76}\)”.
- Varje räkning står på en egen rad.
- Uppgifterna utan figur får `fig_rattri` eller `fig_rekt_diag` i facit (3.193, 3.199, 3.241, 3.242, 3.243 och 3.302).
- 3.187 behåller pq-formeln med stegen ”Pq-formeln” och ”Sätt in p och q”.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-pythagoras-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_rattri, fig_rekt_diag  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'pythagoras'


def u_3_187(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+(x+7)^2=17^2\)',
            p('Diagonalen är hypotenusa i en rätvinklig triangel med rektangelns sidor som kateter.'),
            mt(r'x^2+x^2+14x+49=289'), mt(r'2x^2+14x-240=0'), mt(r'x^2+7x-120=0')),
         li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
            p(r'Jämför med \(x^2+px+q=0\). Här är \(p=7\) och \(q=-120\).')),
         li(r'Sätt in p och q: \(-\frac p2=-3{,}5\)', mt(r'x=-3{,}5\pm\sqrt{3{,}5^2+120}'),
            mt(r'x=-3{,}5\pm\sqrt{132{,}25}'), mt(r'x=-3{,}5\pm11{,}5')),
         li(r'Rötterna \(x_1=8\) och \(x_2=-15\)',
            p(r'En sida kan inte vara negativ, så \(x=8\). Den längre sidan är \(8+7=15\) cm.')),
         li(r'Pröva: \(8^2+15^2=17^2\)', mt(r'64+225=289'))],
        'Sidorna är 8 cm och 15 cm.')


def u_3_193(g):
    return enkel(
        [li(r'Diagonalen \(d\) delar kvadraten i två rätvinkliga trianglar',
            fig_rekt_diag(1, 1, 'a', 'a', 'd', 'd', 'Kvadrat med sidan a och diagonalen d'),
            p(r'Kateterna är \(a\) och \(a\), och diagonalen är hypotenusa.')),
         li(r'Pythagoras sats: \(d^2=a^2+a^2\)', mt(r'd^2=2a^2')),
         li(r'Dra roten ur: \(d=\sqrt{2a^2}\)', p(r'\(d\) och \(a\) är positiva.'), mt(r'd=\sqrt2\cdot\sqrt{a^2}'),
            mt(r'd=a\sqrt2'))],
        r'\(d=a\sqrt2\).',
        ledtrad='Diagonalen delar kvadraten i två rätvinkliga trianglar. Vilka är kateterna?')


def u_3_199(g):
    return enkel(
        [li(r'Pythagoras sats: \(L^2=2{,}5^2+6{,}0^2\)',
            fig_rattri(6, 2.5, '6,0 m', '2,5 m', 'L', 'c', 'Väggen 6,0 m, avståndet 2,5 m och stegen L som hypotenusa'),
            p(r'Stegen \(L\) är hypotenusan.'), mt(r'L^2=6{,}25+36'), mt(r'L^2=42{,}25')),
         li(r'Dra roten ur: \(L=\sqrt{42{,}25}\)', mt(r'L=6{,}5'))],
        'Stegen är 6,5 m lång.',
        ledtrad='Väggen och marken bildar en rät vinkel. Vilken sida är hypotenusan?')


def u_3_200(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+1{,}0^2=2{,}6^2\)', p('Diagonalen är hypotenusan.'), mt(r'x^2=6{,}76-1'),
            mt(r'x^2=5{,}76')),
         li(r'Dra roten ur: \(x=\sqrt{5{,}76}\)', mt(r'x=2{,}4'))],
        '2,4 m',
        ledtrad='Diagonalen är hypotenusan. Bredden och längden är kateter.')


def u_3_240(g):
    return enkel(
        [li(r'Pythagoras sats: \(L^2=2{,}0^2+1{,}5^2\)',
            p('Bredden och höjden är kateter, och staget är hypotenusan.'), mt(r'L^2=4+2{,}25'), mt(r'L^2=6{,}25')),
         li(r'Dra roten ur: \(L=\sqrt{6{,}25}\)', mt(r'L=2{,}5'))],
        '2,5 m')


def u_3_241(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+5^2=13^2\)',
            fig_rattri(5, 12, '5 cm', 'x', '13 cm', 'b', 'Rätvinklig triangel med hypotenusan 13 cm, kateten 5 cm och '
                                                       'den sökta kateten x'),
            mt(r'x^2=169-25'), mt(r'x^2=144')),
         li(r'Dra roten ur: \(x=\sqrt{144}\)', mt(r'x=12'))],
        '12 cm.')


def u_3_242(g):
    return enkel(
        [li(r'Pythagoras sats: \(d^2=8^2+15^2\)',
            fig_rekt_diag(15, 8, '15 cm', '8 cm', 'd', 'd', 'Rektangel 15 cm gånger 8 cm med diagonalen d'),
            p('Diagonalen är hypotenusa i en rätvinklig triangel.'), mt(r'd^2=64+225'), mt(r'd^2=289')),
         li(r'Dra roten ur: \(d=\sqrt{289}\)', mt(r'd=17'))],
        '17 cm.')


def u_3_243(g):
    return enkel(
        [li(r'Pythagoras sats: \(d^2=6^2+6^2\)',
            fig_rekt_diag(1, 1, '6 cm', '6 cm', 'd', 'd', 'Kvadrat med sidan 6 cm och diagonalen d'),
            p('Diagonalen delar kvadraten i två rätvinkliga trianglar.'), mt(r'd^2=72')),
         li(r'Dra roten ur och förenkla: \(\sqrt{72}=\sqrt{36\cdot2}\)', mt(r'd=\sqrt{72}'), mt(r'd=6\sqrt2'))],
        r'\(6\sqrt2\) cm.')


def u_3_302(g):
    return enkel(
        [li(r'Den längsta sidan, \(53\) cm, är hypotenusan',
            fig_rattri(28, 45, '28 cm', 'x', '53 cm', 'b', 'Rätvinklig triangel med hypotenusan 53 cm, kateten 28 cm och '
                                                         'den sökta kateten x'),
            p('Hypotenusan är alltid den längsta sidan, så 28 cm är en katet.')),
         li(r'Pythagoras sats: \(x^2+28^2=53^2\)', mt(r'x^2=2809-784'), mt(r'x^2=2025')),
         li(r'Dra roten ur: \(x=\sqrt{2025}\)', mt(r'x=45'))],
        '45 cm')


def u_3_310(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+12^2=37^2\)', mt(r'x^2=1369-144'), mt(r'x^2=1225')),
         li(r'Dra roten ur: \(x=\sqrt{1225}\)', mt(r'x=35'))],
        '35 cm')


def u_3_333(g):
    return enkel(
        [li(r'Pythagoras sats: \(c^2=6^2+8^2\)', mt(r'c^2=36+64'), mt(r'c^2=100')),
         li(r'Dra roten ur: \(c=\sqrt{100}\)', mt(r'c=10'))],
        r'\(c=10\)')


def u_3_353(g):
    return enkel(
        [li(r'\(AB\) ligger mitt emot den räta vinkeln vid \(C\)', p(r'\(AB\) är hypotenusan.')),
         li(r'Pythagoras sats: \(AB^2=20^2+21^2\)', mt(r'AB^2=400+441'), mt(r'AB^2=841')),
         li(r'Dra roten ur: \(AB=\sqrt{841}\)', mt(r'AB=29'))],
        '29 mm')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
