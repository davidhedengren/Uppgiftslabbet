r"""Kvalitetslyft fas 5, Ma2c: yttervinkelsatsen, fjärde delen 3.490–3.562 (12 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker.
- Beviset för stjärnan i 3.490 var en lista utan figur, där det var svårt att se vilka trianglar som används.
- I 3.556 och 3.560 nämndes hjälplinjen genom \(D\) bara i ord.
- 3.491 hade en lång kedja på en rad.

Nu:
- Stegfacit med satsen i rubriken.
- 3.490 får en facitfigur med triangeln \(APQ\). Vinkeln vid \(P\) och spetsarna \(B\) och \(D\) är orange, och vinkeln vid \(Q\) och spetsarna \(C\) och \(E\) är gröna.
- 3.556 och 3.560 får en facitfigur med hjälplinjen \(AE\) genom \(D\). Där delas \(\angle BDC\) i två yttervinklar,
  \(u\) och \(w\).
- 3.491 räknas en rad i taget.
- I 3.562 är rubriken ”Yttervinkelsatsen: \(130^\circ=x+65^\circ\)” huvudvägen, och vinkelsumman står som prövning.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-yttervinkelsatsen-d-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon, INK, BLA, ORA, GRA  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import bage, btext, prick  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'yttervinkelsatsen'


def skarning(P1, P2, P3, P4):
    """Skärningspunkten mellan linjerna P1P2 och P3P4 (SVG-koordinater)."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P1, P2, P3, P4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def rikt(P, Q):
    """Riktningen från P mot Q i grader moturs med y uppåt."""
    return math.degrees(math.atan2(P[1] - Q[1], Q[0] - P[0])) % 360


def vinkelbage(V, P1, P2, r, farg):
    """Båge i hörnet V mellan riktningarna mot P1 och P2, den kortare vägen."""
    a1, a2 = rikt(V, P1), rikt(V, P2)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return bage(*V, r, a1, a2, farg, 2.4)


def fig_stjarna():
    A, B, C, D, E = (180, 40), (318.4, 115.3), (259.4, 284.2), (92.6, 294.2), (51.6, 133.3)
    P = skarning(A, D, E, B)
    Q = skarning(A, C, E, B)
    GRO = '#2f855a'
    b = [polygon([A, P, Q], fill='#d9e8f5', stroke='none')]
    for X, Y in ((A, C), (C, E), (E, B), (B, D), (D, A)):
        b.append(linje(*X, *Y, INK, 2.2))
    b += [polygon([A, P, Q], stroke=BLA, w=2.6),
          vinkelbage(B, E, D, 30, ORA), vinkelbage(D, B, A, 30, ORA), vinkelbage(P, A, Q, 16, ORA),
          vinkelbage(C, A, E, 30, GRO), vinkelbage(E, C, B, 30, GRO), vinkelbage(Q, A, P, 16, GRO),
          vinkelbage(A, P, Q, 26, BLA), prick(*P), prick(*Q),
          tt(P[0] - 14, P[1] - 6, 'P', 15, fill=ORA, bold=True, halo=True),
          tt(Q[0] + 14, Q[1] - 6, 'Q', 15, fill=GRO, bold=True, halo=True),
          tt(180, 30, 'A', 16), tt(333, 115, 'B', 16, fill=ORA, bold=True), tt(269, 303, 'C', 16, fill=GRO, bold=True),
          tt(83, 313, 'D', 16, fill=ORA, bold=True), tt(36, 134, 'E', 16, fill=GRO, bold=True)]
    return svg(370, 325, ''.join(b), 'Femuddig stjärna ABCDE med triangeln APQ vid spetsen A. Vinkeln vid P och '
                                     'spetsarna B och D är orange, vinkeln vid Q och spetsarna C och E är gröna')


def fig_hjalplinje(A, B, C, D, vB, vC, label, dx=0, w=440):
    """Triangel ABC med punkten D inuti, sträckorna BD och CD och hjälplinjen från A genom D till E på BC.
    vB och vC står vid vinklarna ABD och ACD. Vinkeln BDC delas i u (mot B) och w (mot C)."""
    k = 1.3
    A, B, C, D = [((x - dx) * k, (y - 20) * k) for x, y in (A, B, C, D)]
    E = skarning(A, D, B, C)
    rDB, rDE, rDC = rikt(D, B), rikt(D, E), rikt(D, C)
    b = [polygon([A, B, C], fill='#f2f6fb'), linje(*B, *D, INK, 2.2), linje(*C, *D, INK, 2.2),
         linje(*A, *E, BLA, 2, dash='6 5'),
         bage(*D, 22, rDB, rDE, ORA), btext(*D, 38, rDB, rDE, 'u', ORA),
         bage(*D, 18, rDE, rDC, BLA), btext(*D, 36, rDE, rDC, 'w', BLA)]
    for V, P1, P2, s in ((B, A, D, vB), (C, A, D, vC)):
        a1, a2 = rikt(V, P1), rikt(V, P2)
        if (a2 - a1) % 360 > 180:
            a1, a2 = a2, a1
        b += [bage(*V, 34, a1, a2, GRA), btext(*V, 58, a1, a2, s, GRA)]
    b += [prick(*A), prick(*B), prick(*C), prick(*D), prick(*E),
          tt(A[0], A[1] - 10, 'A', 16), tt(B[0] - 12, B[1] + 18, 'B', 16), tt(C[0] + 12, C[1] + 18, 'C', 16),
          tt(D[0] - 14, D[1] - 6, 'D', 16), tt(E[0] + 2, E[1] + 20, 'E', 16, fill=BLA)]
    return svg(round(w * k), round(270 * k), ''.join(b), label)


def u_3_490(g):
    return enkel(
        [li(r'Titta på triangeln \(APQ\) vid spetsen \(A\)', fig_stjarna(),
            p(r'\(P\) och \(Q\) är skärningspunkterna på strecket \(BE\).')),
         li(r'Yttervinkelsatsen i triangeln \(BDP\): \(\angle P=\angle B+\angle D\)',
            p(r'Triangeln \(BDP\) har sidorna \(BD\), \(DP\) och \(PB\). Vinkeln vid \(P\) i triangeln \(APQ\) är '
              r'en yttervinkel till den. De orange vinklarna hör ihop.')),
         li(r'Yttervinkelsatsen i triangeln \(CEQ\): \(\angle Q=\angle C+\angle E\)',
            p('De gröna vinklarna hör ihop på samma sätt.')),
         li(r'Vinkelsumman i triangeln \(APQ\)', mt(r'\angle A+\angle P+\angle Q=180^\circ'),
            mt(r'\angle A+(\angle B+\angle D)'), mt(r'{}+(\angle C+\angle E)=180^\circ'),
            p('Resonemanget gäller för alla sådana stjärnor, eftersom inga mått används.'))],
        r'\(180^\circ\)')


def u_3_491(g):
    return enkel(
        [li(r'Yttervinkeln vid \(B\) är \(180^\circ-B\), och bisektrisen halverar den',
            mt(r'\angle PBC=\frac{180^\circ-B}{2}'), mt(r'\angle PBC=90^\circ-\frac B2')),
         li(r'Samma sak vid \(C\)', mt(r'\angle PCB=90^\circ-\frac C2')),
         li(r'Vinkelsumman i triangeln \(BPC\)', mt(r'\angle BPC=180^\circ-\left(90^\circ-\frac B2\right)'),
            mt(r'{}-\left(90^\circ-\frac C2\right)'), mt(r'\angle BPC=\frac{B+C}{2}')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(B+C=180^\circ-A\)', mt(r'\angle BPC=\frac{180^\circ-A}{2}'),
            mt(r'\angle BPC=90^\circ-\frac A2'), p(r'Bara vinkeln \(A\) finns kvar, så \(B\) och \(C\) spelar ingen roll.')),
         li(r'Sätt in \(A=40^\circ\)', mt(r'\angle BPC=90^\circ-20^\circ=70^\circ'))],
        r'\(70^\circ\)',
        ledtrad=r'Uttryck vinklarna \(PBC\) och \(PCB\) med triangelns vinklar \(B\) och \(C\). Använd sedan '
                'vinkelsumman två gånger.')


def u_3_499(g):
    return enkel(
        [li(r'Kalla \(\angle B=x\). \(AB=AC\) ger \(\angle C=x\)'),
         li(r'\(AD=BD\) ger \(\angle BAD=x\)'),
         li(r'Yttervinkelsatsen i triangeln \(ABD\): \(\angle ADC=x+x=2x\)'),
         li(r'\(DC=AC\) ger \(\angle DAC=\angle ADC=2x\)'),
         li(r'Vinkelsumman i triangeln \(ABC\)', mt(r'(x+2x)+x+x=180^\circ'), mt(r'5x=180^\circ'), mt(r'x=36^\circ')),
         li(r'\(\angle BAC=x+2x=3x\)', mt(r'3\cdot36^\circ=108^\circ'))],
        r'\(108^\circ\)',
        ledtrad=r'Kalla \(\angle B=x\). Leta efter likbenta trianglar och använd yttervinkelsatsen i triangeln '
                r'\(ABD\).')


def u_3_509(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(3x+10=(x+20)+50\)', mt(r'3x+10=x+70'), mt(r'2x=60'), mt(r'x=30')),
         li(r'Yttervinkeln är \(3x+10\)', mt(r'3\cdot30+10=100'))],
        r'\(x=30\), yttervinkeln är \(100^\circ\).')


def u_3_555(g):
    return enkel(
        [li(r'\(x=\angle ADC\) är en yttervinkel till triangeln \(ABD\)',
            p(r'Sidan \(BD\) fortsätter förbi \(D\) till \(C\).')),
         li(r'Yttervinkelsatsen: \(x=\angle A+\angle B\) i triangeln \(ABD\)', mt(r'x=50^\circ+25^\circ'),
            mt(r'x=75^\circ'))],
        r'\(x=75^\circ\)')


def u_3_556(g):
    return enkel(
        [li(r'Dra hjälplinjen från \(A\) genom \(D\) till \(E\) på \(BC\)',
            fig_hjalplinje((197.8, 46.0), (122.1, 254.0), (317.9, 254.0), (186.0, 177.8),
                           '20°', '30°',
                           'Triangel ABC med punkten D inuti. Hjälplinjen från A genom D når BC i E och delar vinkeln '
                           'BDC i u och w', dx=80, w=280),
            p(r'Vinkeln \(x\) delas i \(u\) och \(w\).')),
         li(r'Yttervinkelsatsen i triangeln \(ABD\): \(u=\angle BAD+20^\circ\)'),
         li(r'Yttervinkelsatsen i triangeln \(ACD\): \(w=\angle DAC+30^\circ\)'),
         li(r'Lägg ihop: \(\angle BAD+\angle DAC=\angle A=50^\circ\)', mt(r'x=u+w'),
            mt(r'x=50^\circ+20^\circ+30^\circ'), mt(r'x=100^\circ'))],
        r'\(x=100^\circ\)',
        ledtrad=r'Dra en linje från \(A\) genom \(D\). Använd yttervinkelsatsen i de två trianglar som bildas.')


def u_3_557(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(A\) är \(\angle B+\angle C\)', mt(r'x=35^\circ+72^\circ'),
            mt(r'x=107^\circ'))],
        r'\(x=107^\circ\)')


def u_3_558(g):
    return enkel(
        [li(r'Vertikalvinklar vid \(C\): \(\angle C=65^\circ\)',
            p(r'Vinkeln \(65^\circ\) mellan förlängningarna och den inre vinkeln vid \(C\) är vertikalvinklar.')),
         li(r'Yttervinkelsatsen: \(x=\angle A+\angle C\)', mt(r'x=45^\circ+65^\circ'), mt(r'x=110^\circ'))],
        r'\(x=110^\circ\)')


def u_3_559(g):
    return enkel(
        [li(r'\(\angle ADC=105^\circ\) är en yttervinkel till triangeln \(ABD\)'),
         li(r'Yttervinkelsatsen: \(x+2x=105^\circ\)', mt(r'3x=105^\circ'), mt(r'x=35^\circ'))],
        r'\(x=35^\circ\)',
        ledtrad=r'Vilken triangel har vinkeln \(105^\circ\) som yttervinkel?')


def u_3_560(g):
    return enkel(
        [li(r'Hjälplinjen från \(A\) genom \(D\) delar \(\angle BDC\) i \(u\) och \(w\)',
            fig_hjalplinje((195.7, 46.0), (98.7, 254.0), (341.3, 254.0), (195.7, 186.1),
                           '30°', '30°',
                           'Triangel ABC med punkten D inuti. Hjälplinjen från A genom D når BC i E och delar vinkeln '
                           'BDC i u och w', dx=60, w=320)),
         li(r'Yttervinkelsatsen i \(ABD\) och \(ACD\): \(u+w=\angle A+30^\circ+30^\circ\)',
            mt(r'2x=x+30^\circ+30^\circ'), mt(r'x=60^\circ')),
         li(r'Pröva: \(\angle BDC=2\cdot60^\circ=120^\circ\)', mt(r'60^\circ+30^\circ+30^\circ=120^\circ'))],
        r'\(x=60^\circ\)',
        ledtrad=r'Dra en linje från \(A\) genom \(D\). Hur hänger \(\angle BDC\) ihop med vinkeln vid \(A\) och de två '
                'markerade vinklarna?')


def u_3_561(g):
    return enkel(
        [li(r'I triangeln \(ABD\) fortsätter sidan \(BD\) förbi \(D\) till \(C\)',
            p('En yttervinkel ligger mellan en sida och förlängningen av sidan bredvid.')),
         li(r'\(\beta\) ligger mellan \(DA\) och förlängningen \(DC\)', p(r'Därför är \(\beta\) en yttervinkel till '
                                                                          r'triangeln \(ABD\).'))],
        r'Vinkeln \(\beta\).',
        ledtrad=r'Vilken sida i triangeln \(ABD\) är förlängd?')


def u_3_562(g):
    return enkel(
        [li(r'Sidovinklar vid \(C\): \(\angle C=180^\circ-115^\circ=65^\circ\)'),
         li(r'Yttervinkelsatsen: \(130^\circ=x+65^\circ\)', mt(r'x=130^\circ-65^\circ'), mt(r'x=65^\circ')),
         li(r'Pröva med vinkelsumman: \(\angle B=180^\circ-130^\circ=50^\circ\)',
            mt(r'65^\circ+50^\circ+65^\circ=180^\circ'))],
        r'\(x=65^\circ\)',
        ledtrad=r'Bestäm först den inre vinkeln vid \(C\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
