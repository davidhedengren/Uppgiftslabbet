r"""Kvalitetslyft fas 5, Ma2c: pythagoras, första delen 3.04–3.145 (15 uppgifter, 2026-12-22).

Förut:
- Flera facit var löpande text utan rubriker (3.76, 3.90, 3.103, 3.123 och 3.129–3.144).
- Andra hade rubriker utan matematik, till exempel ”Dra roten ur” och ”Räkna arean”.
- Det fanns ⇒-kedjor, \quad och aligned.
- Många uppgifter saknade figur.

Nu:
- Stegfacit där sambandet står i rubriken: ”Pythagoras sats: \(c^2=9^2+12^2\)” och
  ”Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)”.
- Varje räkning står på en egen rad.
- Nya figurer finns i `tools/fas5_geo_hjalp.py`:
  - `fig_rattri` ger en rätvinklig triangel med den sökta sidan i orange.
  - `fig_rekt_diag` ger en rektangel med diagonalen.
- Romben i 3.76 och koordinatfiguren i 3.90 ritas i det här skriptet.
- 3.145 får egna delfacit för höjden och arean.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-pythagoras-a-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_rattri, fig_rekt_diag, prick, ratvinkel, INK, BLA, ORA  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'pythagoras'


def gammalt_svar(g):
    return re.search(r'<strong>Svar:</strong>\s*(.*?)</p>', g['s'], re.S).group(1).strip()


def fig_romb():
    O, k = (150, 80), 10
    P = [(O[0] + 12 * k, O[1]), (O[0], O[1] - 5 * k), (O[0] - 12 * k, O[1]), (O[0], O[1] + 5 * k)]
    d = [polygon(P, fill='#edf4f8', stroke=INK, w=2.4), linje(*P[0], *P[2], BLA, 1.8, '6 4'),
         linje(*P[1], *P[3], BLA, 1.8, '6 4'), polygon([O, P[0], P[1]], fill='#d9e8f5', stroke=ORA, w=2.6),
         ratvinkel(*O, 0, 11),
         tt(O[0] + 6 * k, O[1] + 18, '12', 15, fill=BLA, bold=True, halo=True),
         tt(O[0] - 8, O[1] - 2.5 * k + 5, '5', 15, 'end', BLA, True, True),
         tt(O[0] + 6 * k + 10, O[1] - 2.5 * k - 8, 's', 16, fill=ORA, bold=True, halo=True, italic=True)]
    return svg(300, 165, ''.join(d), 'Romb med diagonalerna 24 och 10 cm. Halvorna 12 och 5 och sidan s bildar en '
                                     'rätvinklig triangel')


def fig_koord():
    O, s = (50, 180), 70
    A, B, C = O, (O[0] + 3 * s, O[1]), (O[0], O[1] - 2.2 * s)
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    d = [linje(20, O[1], 300, O[1], '#9aa5b1', 1.4), linje(O[0], 10, O[0], 205, '#9aa5b1', 1.4),
         polygon([A, B, C], fill='#edf4f8', stroke=INK, w=2.4), ratvinkel(*A, 0, 12),
         linje(*M, *A, ORA, 2.2, '6 4'), linje(*M, *B, ORA, 2.6), linje(*M, *C, ORA, 2.6),
         prick(*A), prick(*B), prick(*C), prick(*M),
         tt(A[0] - 8, A[1] + 18, 'A(0, 0)', 14, 'end'), tt(B[0], B[1] + 20, 'B(2a, 0)', 14),
         tt(C[0] + 10, C[1] - 4, 'C(0, 2b)', 14, 'start'), tt(M[0] + 10, M[1] - 8, 'M(a, b)', 14, 'start', ORA, True, True)]
    return svg(320, 215, ''.join(d), 'Rätvinklig triangel med A i origo, B(2a, 0), C(0, 2b) och mittpunkten M(a, b) på '
                                     'hypotenusan')


def u_3_04(g):
    return enkel(
        [li(r'Pythagoras sats: \(L^2=6{,}4^2+2{,}7^2\)',
            fig_rattri(6.4, 2.7, '6,4 m', '2,7 m', 'L', 'c', 'Väggen 6,4 m, marken 2,7 m och stegen L som hypotenusa'),
            p(r'Väggen och marken bildar en rät vinkel, och stegen \(L\) är hypotenusan.'),
            mt(r'L^2=40{,}96+7{,}29'), mt(r'L^2=48{,}25')),
         li(r'Dra roten ur: \(L=\sqrt{48{,}25}\)', p('Längden är positiv, så vi tar den positiva roten.'),
            mt(r'L\approx6{,}95\ \mathrm m'))],
        r'Stegen är \(6{,}95\ \mathrm m\) lång.')


def u_3_34(g):
    return enkel(
        [li(r'Hela förflyttningen: \(6+9\) m åt höger och \(4+3\) m uppåt', mt(r'6+9=15'), mt(r'4+3=7')),
         li(r'Pythagoras sats: \(AE^2=15^2+7^2\)',
            fig_rattri(7, 15, '7 m', '15 m', 'AE', 'c', 'Rätvinklig triangel med kateterna 15 m och 7 m och '
                                                     'hypotenusan AE'),
            mt(r'AE^2=225+49'), mt(r'AE^2=274')),
         li(r'Dra roten ur: \(AE=\sqrt{274}\)', mt(r'AE\approx16{,}6\ \mathrm m'))],
        'cirka 16,6 m',
        ledtrad='Hur långt har du gått åt höger sammanlagt? Hur långt uppåt?')


def u_3_76(g):
    return enkel(
        [li(r'Diagonalerna halveras: \(\frac{24}{2}=12\) cm och \(\frac{10}{2}=5\) cm', fig_romb(),
            p(r'Diagonalerna skär varandra vinkelrätt, så halvorna och sidan \(s\) bildar en rätvinklig triangel.')),
         li(r'Pythagoras sats: \(s^2=5^2+12^2\)', mt(r's^2=25+144'), mt(r's^2=169'), mt(r's=13')),
         li(r'Omkretsen \(=4s\)', mt(r'4\cdot13=52'))],
        '52 cm.')


def u_3_90(g):
    return enkel(
        [li(r'Placera triangeln: \(A(0,0)\), \(B(2a,0)\) och \(C(0,2b)\)', fig_koord(),
            p(r'Den räta vinkeln ligger i origo. Med \(2a\) och \(2b\) blir mittpunkten enkel att skriva.')),
         li(r'Mittpunkten på hypotenusan \(BC\) är \(M(a,b)\)',
            mt(r'M=\left(\frac{2a+0}{2},\frac{0+2b}{2}\right)'), mt(r'M=(a,b)')),
         li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'MA=\sqrt{a^2+b^2}'),
            mt(r'MB=\sqrt{(2a-a)^2+(0-b)^2}'), mt(r'MB=\sqrt{a^2+b^2}'),
            mt(r'MC=\sqrt{(0-a)^2+(2b-b)^2}'), mt(r'MC=\sqrt{a^2+b^2}')),
         li(r'\(MA=MB=MC\)', p('Mittpunkten har samma avstånd till alla tre hörnen.'))],
        r'\(MA=MB=MC=\sqrt{a^2+b^2}\), så mittpunkten har samma avstånd till alla tre hörnen.')


def u_3_103(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+33^2=65^2\)',
            fig_rekt_diag(56, 33, 'x', '33 cm', '65 cm', 'b', 'Skärmen med höjden 33 cm, diagonalen 65 cm och bredden x'),
            p(r'Diagonalen är hypotenusa. Kalla bredden \(x\).'), mt(r'x^2=4225-1089'), mt(r'x^2=3136')),
         li(r'Dra roten ur: \(x=\sqrt{3136}\)', mt(r'x=56'))],
        'Bredden är 56 cm.')


def u_3_123(g):
    return enkel(
        [li(r'Sidorna skiljer \(6\) cm: kalla dem \(x\) och \(x+6\)',
            p(r'Efter ändringen är sidorna \(x+3\) och \((x+6)-3=x+3\), och de är lika långa.')),
         li(r'Pythagoras sats: \(x^2+(x+6)^2=17^2\)', mt(r'x^2+x^2+12x+36=289'), mt(r'2x^2+12x-253=0'),
            mt(r'x^2+6x-126{,}5=0')),
         li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
            p(r'Här är \(p=6\) och \(q=-126{,}5\).'), mt(r'x=-3\pm\sqrt{9+126{,}5}'), mt(r'x=-3\pm\sqrt{135{,}5}')),
         li(r'Den positiva lösningen \(x=-3+\sqrt{135{,}5}\)', mt(r'x\approx8{,}64'),
            p('Den negativa lösningen kan inte vara en sidlängd.')),
         li(r'Den längre sidan är \(x+6\)', mt(r'x+6\approx14{,}64'))],
        'Sidorna är cirka 8,64 cm och 14,64 cm.')


def u_3_129(g):
    return enkel(
        [li(r'Pythagoras sats: \(c^2=9^2+12^2\)',
            fig_rattri(9, 12, '9,0 cm', '12,0 cm', 'c', 'c', 'Rätvinklig triangel med kateterna 9 och 12 cm'),
            p('Hypotenusan är sidan mitt emot den räta vinkeln.'), mt(r'c^2=81+144'), mt(r'c^2=225')),
         li(r'Dra roten ur: \(c=\sqrt{225}\)', mt(r'c=15'))],
        'Hypotenusan är 15 cm.')


def u_3_138(g):
    return enkel(
        [li(r'Pythagoras sats: \(5^2+x^2=13^2\)',
            fig_rekt_diag(12, 5, 'x', '5 dm', '13 dm', 'b', 'Skivan med sidan 5 dm, diagonalen 13 dm och sidan x'),
            p('Diagonalen är hypotenusa.'), mt(r'x^2=169-25'), mt(r'x^2=144')),
         li(r'Dra roten ur: \(x=\sqrt{144}\)', mt(r'x=12'))],
        r'\(x=12\) dm.')


def u_3_139(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+8^2=17^2\)',
            fig_rattri(8, 15, '8 m', 'x', '17 m', 'b', 'Masten 8 m, vajern 17 m och avståndet x på marken'),
            p('Mast, mark och vajer bildar en rätvinklig triangel med vajern som hypotenusa.'),
            mt(r'x^2=289-64'), mt(r'x^2=225')),
         li(r'Dra roten ur: \(x=\sqrt{225}\)', mt(r'x=15'))],
        '15 m')


def u_3_140(g):
    return enkel(
        [li(r'Arean och Pythagoras sats: \(ab=60\) och \(a^2+b^2=13^2\)',
            p('Diagonalen är hypotenusa i en rätvinklig triangel där sidorna är kateter.')),
         li(r'Kvadreringsregeln: \((a+b)^2=a^2+b^2+2ab\)', mt(r'(a+b)^2=169+2\cdot60'), mt(r'(a+b)^2=289'),
            mt(r'a+b=17')),
         li(r'Två tal med summan \(17\) och produkten \(60\)', p('Talen är 5 och 12.'), mt(r'5+12=17'),
            mt(r'5\cdot12=60')),
         li(r'Pröva: \(5^2+12^2=169=13^2\)')],
        'Sidorna är 5 cm och 12 cm.',
        ledtrad=r'Skriv två ekvationer, en för arean och en för diagonalen. Vad blir \((a+b)^2\)?')


def pq_17_60():
    return [li(r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)',
               p(r'Jämför med \(x^2+px+q=0\). Här är \(p=-17\) och \(q=60\).')),
            li(r'Sätt in p och q: \(-\frac p2=8{,}5\)', mt(r'x=8{,}5\pm\sqrt{8{,}5^2-60}'),
               mt(r'x=8{,}5\pm\sqrt{12{,}25}'), mt(r'x=8{,}5\pm3{,}5'))]


def u_3_141(g):
    return enkel(
        [li(r'Omkretsen ger kateternas summa: \(x+y=30-13\)', mt(r'x+y=17'), mt(r'y=17-x')),
         li(r'Pythagoras sats: \(x^2+(17-x)^2=13^2\)', mt(r'x^2+289-34x+x^2=169'), mt(r'2x^2-34x+120=0'),
            mt(r'x^2-17x+60=0')),
         *pq_17_60(),
         li(r'Rötterna \(x_1=12\) och \(x_2=5\) ger samma kateter',
            p(r'Med \(x=5\) blir \(y=12\), och med \(x=12\) blir \(y=5\).')),
         li(r'Pröva: \(5+12+13=30\) och \(5^2+12^2=13^2\)')],
        gammalt_svar(g),
        ledtrad='Omkretsen ger summan av kateterna. Sätt in den i Pythagoras sats.')


def u_3_142(g):
    return enkel(
        [li(r'Pythagoras sats: \(c^2=8^2+15^2\)', mt(r'c^2=64+225'), mt(r'c^2=289')),
         li(r'Dra roten ur: \(c=\sqrt{289}\)', mt(r'c=17'))],
        '17 cm')


def u_3_143(g):
    return enkel(
        [li(r'Omkretsen ger sidornas summa: \(x+y=\frac{34}{2}\)', mt(r'x+y=17'), mt(r'y=17-x')),
         li(r'Diagonalen och Pythagoras sats: \(x^2+(17-x)^2=13^2\)', mt(r'x^2+289-34x+x^2=169'),
            mt(r'2x^2-34x+120=0'), mt(r'x^2-17x+60=0')),
         *pq_17_60(),
         li(r'Rötterna \(12\) och \(5\) är rektangelns två sidor'),
         li(r'Pröva: \(2(5+12)=34\) och \(5^2+12^2=13^2\)')],
        gammalt_svar(g),
        ledtrad='Omkretsen ger summan av två sidor. Diagonalen ger en ekvation med Pythagoras sats.')


def u_3_144(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2+8^2=17^2\)',
            fig_rekt_diag(15, 8, 'x', '8 cm', '17 cm', 'b', 'Rektangel med sidan 8 cm, diagonalen 17 cm och sidan x'),
            mt(r'x^2=289-64'), mt(r'x^2=225'), mt(r'x=15')),
         li(r'Arean \(=8\cdot15\)', mt(r'8\cdot15=120'))],
        'Sidan är 15 cm och arean 120 cm².',
        ledtrad='Diagonalen är hypotenusa i en rätvinklig triangel där sidorna är kateter.')


def u_3_145(g):
    a = [li(r'Höjden delar basen mitt itu: \(\frac{16}{2}=8\) cm',
            p(r'Höjden mot basen träffar basens mittpunkt. Den bildar en rätvinklig triangel med kateterna \(8\) cm och '
              r'\(h\) och hypotenusan \(10\) cm.')),
         li(r'Pythagoras sats: \(h^2+8^2=10^2\)', mt(r'h^2=100-64'), mt(r'h^2=36'), mt(r'h=6'))]
    b = [li(r'Arean \(=\frac{\text{bas}\cdot\text{höjd}}{2}\)', mt(r'\text{Arean}=\frac{16\cdot6}{2}'),
            mt(r'\text{Arean}=48\text{ cm}^2'))]
    return delf(g, (a, r'\(h=6\) cm'), (b, r'\(48\) cm²'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
