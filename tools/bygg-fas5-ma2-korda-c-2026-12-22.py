r"""Kvalitetslyft fas 5, Ma2c: kordasatsen_biskarningssatsen, sista delen 3.612–3.2121 (20 uppgifter, 2026-12-22).

Förut:
- Nivå 1-korten 3.612–3.621 hade facit med ett enda stycke och ⇒.
- 3.2023–3.2121 hade allmänna rubriker som ”Kordasatsen”, ”Lös” och ”Radien”.
- 3.2026 hade ett aligned-block.

Nu:
- Satsen står i rubriken med uppgiftens egna beteckningar, till exempel ”Kordasatsen: \(AE\cdot EB=CE\cdot ED\)” och
  ”Bisektrissatsen: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)”, och varje räkning står på en egen rad.
- Flervalens svarsrad är det rätta alternativets text.
- 3.2026, 3.2120 och 3.2121 har fått figur. I 3.2121 är medelpunkten O markerad.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-korda-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon, INK, BLA, ORA  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_kordor, vbage, prick  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'kordasatsen_biskarningssatsen'
KS_ORD = r'Kordasatsen: produkterna av delarna är lika, \(a\cdot b=c\cdot d\)'
KS_E = r'Kordasatsen: \(AE\cdot EB=CE\cdot ED\)'
BS = r'Bisektrissatsen: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)'
PQ = r'Pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'


def fig_3_2120():
    """Triangeln ABC med AB = 16, AC = 8 och BC = 21 (skala 14 px per cm) och bisektrisen AD."""
    s, B = 14, (40, 132)
    xa = (16 ** 2 - 8 ** 2 + 21 ** 2) / (2 * 21)
    ya = (16 ** 2 - xa ** 2) ** 0.5
    A, C, D = (B[0] + s * xa, B[1] - s * ya), (B[0] + 21 * s, B[1]), (B[0] + 14 * s, B[1])
    b = [polygon([A, B, C]), linje(*A, *D, BLA, 2.4),
         vbage(A, B, D, 24, ORA)[2], vbage(A, D, C, 24, ORA)[2]]
    b += [prick(*X) for X in (A, B, C, D)]
    b += [tt(A[0], A[1] - 12, 'A', 16), tt(B[0] - 14, B[1] + 6, 'B', 16), tt(C[0] + 14, C[1] + 6, 'C', 16),
          tt(D[0], D[1] + 22, 'D', 16),
          tt((A[0] + B[0]) / 2 - 10, (A[1] + B[1]) / 2 - 10, '16 cm', 15, bold=True, halo=True),
          tt((A[0] + C[0]) / 2 + 26, (A[1] + C[1]) / 2 - 6, '8 cm', 15, bold=True, halo=True)]
    return svg(380, 170, ''.join(b), 'Triangeln ABC med AB = 16 cm och AC = 8 cm. Bisektrisen från A träffar BC i D.')


def med_fig(g, fig, fore):
    """Lägger figuren före den sista meningen (fore) i uppgiftstexten."""
    t = g['t'].replace(' ' + fore + '</p>', '</p>' + fig + '<p>' + fore + '</p>')
    assert t != g['t'], g['id']
    return t


def u_3_612(g):
    return enkel([li(r'Kordasatsen: \(PA\cdot PB=PC\cdot PD\)', mt(r'2\cdot6=3x'), mt(r'12=3x')),
                  li(r'Dela med \(3\)', mt(r'x=4'))],
                 r'\(x=4\).', ledtrad='Multiplicera de två delarna på varje korda. Produkterna är lika.')


def u_3_613(g):
    return enkel([li(r'Kordasatsen: \(PC\cdot PD=PA\cdot PB\)',
                     p('Produkten av delarna är densamma för båda kordorna.'), mt(r'PC\cdot PD=4\cdot5'),
                     mt(r'PC\cdot PD=20'))],
                 '20.')


def u_3_614(g):
    return enkel([li('Kordasatsen: delarna av samma korda multipliceras',
                     p(r'Den ena kordan har delarna \(a\) och \(b\), den andra \(c\) och \(d\).')),
                  li(r'Produkterna är lika: \(a\cdot b=c\cdot d\)')],
                 r'\(ab=cd\)')


def u_3_617(g):
    return enkel([li(r'Snitten är kordor: \(8\cdot18=12x\)',
                     p('Pizzan är en cirkel och snitten går från kant till kant, så kordasatsen gäller.'),
                     mt(r'144=12x')),
                  li(r'Dela med \(12\)', mt(r'x=12'))],
                 '12 cm.')


def u_3_619(g):
    return enkel([li(r'Villkoret: två kordor \(AB\) och \(CD\) skär varandra i \(P\)',
                     p(r'Kordasatsen \(PA\cdot PB=PC\cdot PD\) gäller när två kordor skär varandra i en punkt inne i '
                       r'cirkeln.')),
                  li('Kordornas läge spelar ingen roll',
                     p('Kordorna behöver inte gå genom medelpunkten och behöver inte vara vinkelräta.'))],
                 'När två kordor skär varandra i en punkt inne i cirkeln')


def u_3_620(g):
    return enkel([li(BS, mt(r'\dfrac{4}{x}=\dfrac{6}{9}')),
                  li('Multiplicera korsvis', mt(r'6x=4\cdot9'), mt(r'6x=36'), mt(r'x=6'))],
                 r'\(x=6\).')


def u_3_621(g):
    return enkel([li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{AB}{AC}=1'), p(r'Kvoten är \(1\) eftersom \(AB=AC\).')),
                  li(r'\(BD=DC\): \(D\) är mittpunkt på \(BC\)', mt(r'BD=\dfrac{10}{2}=5\text{ cm}'))],
                 '5 cm.')


def u_3_2023(g):
    return enkel([li(KS_E, mt(r'7\cdot9=6x'), mt(r'63=6x')),
                  li(r'Dela med \(6\)', mt(r'x=\frac{63}{6}=10{,}5'))],
                 r'\(x=10{,}5\).')


def u_3_2024(g):
    return enkel([li(r'Den lodräta diametern genom valvets topp',
                     p(r'Diametern står vinkelrätt på foten och delar den mitt itu i \(8\) m och \(8\) m. Diametern '
                       r'delas i \(2{,}0\) m och \(2r-2{,}0\) m.')),
                  li(r'Kordasatsen: \(8\cdot8=2{,}0\cdot(2r-2{,}0)\)', mt(r'64=4r-4{,}0'), mt(r'68=4r'), mt(r'r=17'))],
                 '17 m')


def u_3_2025(g):
    return enkel([li(r'Diametern är vinkelrät mot kordan och halverar den: \(AE=EB=12\)'),
                  li(r'Kordasatsen: \(AE\cdot EB=PE\cdot EQ\)', mt(r'12\cdot12=6\cdot EQ'), mt(r'144=6\cdot EQ'),
                     mt(r'EQ=24')),
                  li(r'Diametern \(PQ=PE+EQ\)', mt(r'PQ=6+24=30'), mt(r'r=\frac{30}{2}=15'))],
                 '15 cm')


def u_3_2026(g):
    fig = fig_kordor('8', '22', 'x', 'x + 5', farg={'PC': ORA, 'PD': ORA}, namn=False,
                     label='Två gångar som korsar varandra i en cirkelformad trädgård. Den ena delas i 8 m och 22 m, '
                           'den andra i x och x + 5.')
    # testet för 3.2000–3.2052 (ma2-geometri-s2) kräver en största bredd i px och ofyllda cirklar
    fig = fig.replace('style="max-width:100%;height:auto"', 'style="width:100%;max-width:350px;height:auto"', 1)
    fig = fig.replace('r="98" fill="#f6f9fb"', 'r="98" fill="none"', 1)
    assert 'max-width:350px' in fig
    return enkel([li(KS_ORD, mt(r'x(x+5)=8\cdot22')),
                  li('Multiplicera ut och samla termerna i normalform', mt(r'x^2+5x=176'), mt(r'x^2+5x-176=0')),
                  li(PQ, p(r'Ekvationen har formen \(x^2+px+q=0\). Här är \(p=5\) och \(q=-176\).')),
                  li(r'Sätt in p och q: \(-\frac p2=-2{,}5\)', mt(r'x=-2{,}5\pm\sqrt{6{,}25+176}'),
                     mt(r'x=-2{,}5\pm\sqrt{182{,}25}'), mt(r'x=-2{,}5\pm13{,}5'), mt(r'x_1=11'), mt(r'x_2=-16')),
                  li(r'Delarna måste vara positiva: \(x\gt0\)', p(r'Kvar blir \(x=11\).'))],
                 r'\(x=11\) m.', t=med_fig(g, fig, r'Bestäm \(x\).'))


def u_3_2027(g):
    return enkel([li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{12}{8}=\dfrac32')),
                  li(r'\(BC=12{,}5\) delas i \(3+2=5\) lika delar', mt(r'BD=\dfrac35\cdot12{,}5'), mt(r'BD=7{,}5'))],
                 r'\(BD=7{,}5\).')


def u_3_2028(g):
    return enkel([li(KS_E, mt(r'4{,}0\cdot4{,}5=4{,}8\cdot x'), mt(r'18=4{,}8x')),
                  li(r'Dela med \(4{,}8\)', mt(r'x=\frac{18}{4{,}8}=3{,}75'))],
                 r'\(ED=3{,}75\).')


def u_3_2115(g):
    return enkel([li(r'Staketet är bisektris: \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\)', mt(r'\dfrac{BD}{DC}=\dfrac{40}{30}=\dfrac43')),
                  li(r'\(BC=49\) m delas i \(4+3=7\) lika delar', mt(r'BD=\dfrac47\cdot49'), mt(r'BD=28\text{ m}'))],
                 '28 m', ledtrad=r'Bisektrisen delar \(BC\) i samma förhållande som \(AB:AC\).')


def u_3_2116(g):
    return enkel([li(BS, p(r'Bisektrisen delar den motstående sidan \(BC\) i samma förhållande som de två sidor som '
                           r'bildar vinkeln \(A\).')),
                  li(r'Delen vid \(B\) hör ihop med sidan \(AB\)',
                     p(r'\(BD\) ligger intill \(AB\), och \(DC\) ligger intill \(AC\).'))],
                 'BD/DC = AB/AC', ledtrad=r'Delen närmast \(B\) hör ihop med sidan som går till \(B\).')


def u_3_2117(g):
    return enkel([li(r'Bisektrissatsen: \(\dfrac{AB}{AC}=\dfrac{BD}{DC}\)', p(r'Kalla \(AB=x\).'),
                     mt(r'\dfrac{x}{10}=\dfrac95')),
                  li(r'Multiplicera med \(10\)', mt(r'x=10\cdot\dfrac95'), mt(r'x=18'))],
                 '18 cm', ledtrad=r'\(BD\) hör ihop med \(AB\) och \(DC\) med \(AC\).')


def u_3_2118(g):
    return enkel([li('Diametern genom snittets mittpunkt',
                     p(r'Tänk dig hela cirkeln. Diametern vinkelrätt mot snittet delar det i \(15\) cm och \(15\) cm, '
                       r'och diametern delas i \(5\) cm och \(2r-5\) cm.')),
                  li(r'Kordasatsen: \(15\cdot15=5(2r-5)\)', mt(r'225=10r-25'), mt(r'250=10r'), mt(r'r=25'))],
                 '25 cm')


def u_3_2119(g):
    return enkel([li(KS_E, mt(r'x\cdot3x=6\cdot8'), mt(r'3x^2=48'), mt(r'x^2=16')),
                  li(r'En längd är positiv: \(x=4\)'),
                  li(r'Hela kordan: \(AB=x+3x\)', mt(r'AB=4x=16'))],
                 r'\(AB=16\).')


def u_3_2120(g):
    return enkel([li(r'Sidan \(BC\) från omkretsen', mt(r'BC=45-16-8'), mt(r'BC=21\text{ cm}')),
                  li(BS, mt(r'\dfrac{BD}{DC}=\dfrac{16}{8}=2')),
                  li(r'\(BC\) delas i \(2+1=3\) lika delar', mt(r'BD=\dfrac23\cdot21'), mt(r'BD=14\text{ cm}'))],
                 '14 cm', ledtrad=r'Räkna först ut \(BC\) med hjälp av omkretsen.',
                 t=med_fig(g, fig_3_2120(), r'Bestäm \(BD\).'))


def u_3_2121(g):
    fig = fig_kordor('', '', 'y', 'y', vinklar=(0, 90), forskj=(-42, 0), mitt='CD', namn=False, medel='8 cm',
                     label='Cirkel med medelpunkten O. En diameter och en korda är vinkelräta. Skärningspunkten ligger '
                           '8 cm från O och delar kordan i två delar y.')
    return enkel([li('Diameterns delar i skärningspunkten',
                     p('Skärningspunkten ligger 8 cm från medelpunkten, så diametern delas i två delar:'),
                     mt(r'13+8=21\text{ cm}'), mt(r'13-8=5\text{ cm}')),
                  li(r'Diametern är vinkelrät mot kordan och delar den i två lika delar \(y\)'),
                  li(r'Kordasatsen: \(y\cdot y=21\cdot5\)', mt(r'y^2=105'), mt(r'y=\sqrt{105}')),
                  li(r'Hela kordan: \(2y\)', mt(r'2\sqrt{105}\approx20{,}5\text{ cm}'))],
                 r'\(2\sqrt{105}\approx20{,}5\) cm',
                 t=med_fig(g, fig, 'Bestäm kordans längd.'))


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
