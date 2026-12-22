r"""Kvalitetslyft fas 5, Ma2c: pythagoras, femte delen 3.2000–3.2008 och 3.2148–3.2155 (17 uppgifter, 2026-12-22).

Förut:
- Rubrikerna saknade matematik, till exempel ”Pythagoras sats”, ”Dra roten ur”, ”Arean”, ”Skillnad” och ”Tolka”.
- Det fanns ⇒-kedjor och gathered (3.2008).
- I 3.2154 stod ”Ungefär” i svaret.

Nu:
- Sambandet står i rubriken med uppgiftens tal, och varje räkning står på en egen rad.
- Omvändningen till Pythagoras sats prövas triangel för triangel i 3.2008.
- I 3.2154 förenklas \((R+h)^2-R^2\) till \(2Rh+h^2\), så att räknaren inte behöver subtrahera två nästan lika stora tal.
- 3.2007 får en figur av kvadraten med diagonalen.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-pythagoras-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_rekt_diag  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'pythagoras'


def u_3_2000(g):
    return enkel(
        [li(r'Pythagoras sats: \(h^2+1{,}4^2=5{,}0^2\)', p('Stegen är hypotenusan.'), mt(r'h^2=25-1{,}96'),
            mt(r'h^2=23{,}04')),
         li(r'Dra roten ur: \(h=\sqrt{23{,}04}\)', mt(r'h=4{,}8'))],
        '4,8 m')


def u_3_2001(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2=2{,}4^2+7{,}0^2\)', mt(r'x^2=5{,}76+49'), mt(r'x^2=54{,}76')),
         li(r'Dra roten ur: \(x=\sqrt{54{,}76}\)', mt(r'x=7{,}4'))],
        '7,4 cm')


def u_3_2002(g):
    return enkel(
        [li(r'Formatet \(16:9\) ger bredden \(16x\) och höjden \(9x\)'),
         li(r'Pythagoras sats: \((16x)^2+(9x)^2=55^2\)', mt(r'256x^2+81x^2=3025'), mt(r'337x^2=3025'),
            mt(r'x=\sqrt{\frac{3025}{337}}\approx2{,}996')),
         li(r'Bredden \(=16x\)', mt(r'16x\approx47{,}9'))],
        '47,9 tum')


def u_3_2003(g):
    return enkel(
        [li(r'Med en rät vinkel: avståndet \(=\sqrt{60^2+80^2}\)', mt(r'\sqrt{3600+6400}=\sqrt{10\,000}'),
            mt(r'\sqrt{10\,000}=100')),
         li(r'\(98\lt100\): mätpunkterna ligger närmare varandra än vid rät vinkel',
            p(r'Väggarna lutar mot varandra, så vinkeln i hörnet är mindre än \(90^\circ\).'))],
        'Vinkeln är spetsig.')


def u_3_2004(g):
    return enkel(
        [li(r'Pythagoras sats i golvet: \(d^2=4{,}0^2+3{,}0^2\)', mt(r'd^2=16+9=25'), mt(r'd=5{,}0')),
         li(r'Pythagoras sats för stången: \(D^2=d^2+2{,}5^2\)',
            p('Golvets diagonal och rummets höjd är vinkelräta, och stången är hypotenusan.'),
            mt(r'D^2=25+6{,}25'), mt(r'D^2=31{,}25')),
         li(r'Dra roten ur: \(D=\sqrt{31{,}25}\)', mt(r'D\approx5{,}59'))],
        '5,59 m')


def u_3_2005(g):
    return enkel(
        [li(r'Höjden delar basen mitt itu: \(\frac{12}{2}=6\) cm',
            p('Höjden mot basen bildar två rätvinkliga trianglar med hypotenusan 10 cm.')),
         li(r'Pythagoras sats: \(h^2+6^2=10^2\)', mt(r'h^2=100-36'), mt(r'h^2=64'), mt(r'h=8')),
         li(r'Arean \(=\frac{\text{bas}\cdot\text{höjd}}{2}\)', mt(r'A=\frac{12\cdot8}{2}'), mt(r'A=48'))],
        '48 cm²')


def u_3_2006(g):
    return enkel(
        [li(r'Pythagoras sats: \(x^2=6{,}0^2+0{,}50^2\)', p('Rampen är hypotenusan.'), mt(r'x^2=36+0{,}25'),
            mt(r'x^2=36{,}25')),
         li(r'Dra roten ur: \(x=\sqrt{36{,}25}\)', mt(r'x\approx6{,}02'))],
        '6,02 m')


def u_3_2007(g):
    return enkel(
        [li(r'Sidans kvadrat är arean: \(s^2=98\)',
            fig_rekt_diag(1, 1, 's', 's', 'd', 'd', 'Kvadrat med sidan s och diagonalen d')),
         li(r'Pythagoras sats: \(d^2=s^2+s^2\)', p(r'Sätt in \(s^2=98\) direkt.'), mt(r'd^2=98+98'), mt(r'd^2=196')),
         li(r'Dra roten ur: \(d=\sqrt{196}\)', mt(r'd=14'))],
        '14 cm')


def u_3_2008(g):
    return enkel(
        [li(r'Omvändningen till Pythagoras sats: är \(a^2+b^2=c^2\) för den längsta sidan \(c\)?'),
         li(r'Triangeln \(8,\ 15,\ 17\)', mt(r'8^2+15^2=64+225=289'), mt(r'17^2=289'), p('Lika, så triangeln är rätvinklig.')),
         li(r'Triangeln \(7,\ 24,\ 25\)', mt(r'7^2+24^2=49+576=625'), mt(r'25^2=625'), p('Lika, så triangeln är rätvinklig.')),
         li(r'Triangeln \(6,\ 9,\ 11\)', mt(r'6^2+9^2=36+81=117'), mt(r'11^2=121'), p('Olika, så triangeln är inte rätvinklig.')),
         li(r'Triangeln \(5,\ 11,\ 12\)', mt(r'5^2+11^2=25+121=146'), mt(r'12^2=144'),
            p('Olika, så triangeln är inte rätvinklig.'))],
        '8, 15, 17 och 7, 24, 25')


def u_3_2148(g):
    return enkel(
        [li(r'Norrut och österut är vinkelräta riktningar',
            p('Båtarnas vägar är kateter, och avståndet mellan båtarna är hypotenusan.')),
         li(r'Pythagoras sats: \(d^2=5^2+12^2\)', mt(r'd^2=25+144'), mt(r'd^2=169')),
         li(r'Dra roten ur: \(d=\sqrt{169}\)', mt(r'd=13'))],
        '13 km')


def u_3_2149(g):
    return enkel(
        [li(r'Pythagoras sats: \(L^2=1{,}6^2+1{,}2^2\)', p('Linan är hypotenusan.'), mt(r'L^2=2{,}56+1{,}44'),
            mt(r'L^2=4')),
         li(r'Dra roten ur: \(L=\sqrt4\)', mt(r'L=2'))],
        '2 m')


def u_3_2150(g):
    return enkel(
        [li(r'Höjden delar bredden mitt itu: \(\frac82=4\) m',
            p('Höjden bildar två rätvinkliga trianglar med kateten 4 m och takfallet 5 m som hypotenusa.')),
         li(r'Pythagoras sats: \(h^2+4^2=5^2\)', mt(r'h^2=25-16'), mt(r'h^2=9')),
         li(r'Dra roten ur: \(h=\sqrt9\)', mt(r'h=3'))],
        '3 m')


def u_3_2151(g):
    return enkel(
        [li(r'Pythagoras sats för diagonalen: \(d^2=120^2+90^2\)', mt(r'd^2=14\,400+8100'), mt(r'd^2=22\,500'),
            mt(r'd=150')),
         li(r'Vägen längs två sidor: \(120+90\)', mt(r'120+90=210')),
         li(r'Skillnaden: \(210-150\)', mt(r'210-150=60'))],
        '60 m')


def u_3_2152(g):
    return enkel(
        [li(r'Pythagoras sats: \(s^2+s^2=50^2\)',
            p(r'Kalla sidan \(s\). Diagonalen är hypotenusa med kateterna \(s\) och \(s\).'), mt(r'2s^2=2500'),
            mt(r's^2=1250')),
         li(r'Arean av en kvadrat \(=s^2\)', p(r'Arean är \(s^2=1250\) m². Du behöver inte räkna ut \(s\).'))],
        '1 250 m²')


def u_3_2153(g):
    return enkel(
        [li(r'Pythagoras sats i botten: \(d_1^2=10^2+6^2\)', mt(r'd_1^2=100+36'), mt(r'd_1^2=136')),
         li(r'Pythagoras sats för pennan: \(d^2=d_1^2+4^2\)',
            p(r'Den längsta sträckan går från ett nedre hörn till det motsatta övre hörnet. Bottendiagonalen och '
              r'höjden är kateter.'),
            mt(r'd^2=136+16'), mt(r'd^2=152')),
         li(r'Dra roten ur: \(d=\sqrt{152}\)', mt(r'd\approx12{,}33'))],
        '12,33 cm')


def u_3_2154(g):
    return enkel(
        [li(r'Rät vinkel vid tangeringspunkten: hypotenusan är \(R+h\)',
            p(r'Kateterna är radien \(R=6371\) km och avståndet \(d\). Ögonhöjden är \(h=3\) m \(=0{,}003\) km.')),
         li(r'Pythagoras sats: \(d^2+R^2=(R+h)^2\)', mt(r'd^2=(R+h)^2-R^2'), mt(r'd^2=R^2+2Rh+h^2-R^2'), mt(r'd^2=2Rh+h^2')),
         li(r'Sätt in: \(d^2=2\cdot6371\cdot0{,}003+0{,}003^2\)', mt(r'd^2\approx38{,}23'),
            mt(r'd\approx6{,}2\ \text{km}'))],
        'Cirka 6,2 km')


def u_3_2155(g):
    return enkel(
        [li(r'Varje halva av repet: kateterna \(\frac{12}{2}=6\) m och \(0{,}5\) m'),
         li(r'Pythagoras sats: \(x^2=6^2+0{,}5^2\)', mt(r'x^2=36+0{,}25'), mt(r'x^2=36{,}25'),
            mt(r'x=\sqrt{36{,}25}')),
         li(r'Hela repet \(=2x\)', mt(r'2\sqrt{36{,}25}\approx12{,}04'))],
        '12,04 m')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
