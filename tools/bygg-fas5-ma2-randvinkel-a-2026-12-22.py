r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, första delen 3.03–3.87 (12 uppgifter, 2026-12-22).

Förut:
- Många facit var löpande text utan rubriker (3.27, 3.33, 3.41, 3.56, 3.61, 3.67, 3.78 och 3.87).
- De övriga hade rubriker utan matematik.

Nu:
- Stegfacit där satsen står i rubriken: ”Randvinkelsatsen: \(\angle AMB=2\cdot\angle ACB\)” och ”Thales sats: …”.
- Uppgifterna med en diameter (3.27, 3.33, 3.56 och 3.78) får en facitfigur med den räta vinkeln vid \(C\) och de
  vinklar som används.
- 3.41 får en figur med de två bågarna \(b\) och \(360^\circ-b\) som ligger mitt emot de motstående vinklarna.
- 3.61 visar kordan och vinklarna med figurer.
- Delkorten i 3.03, 3.42 och 3.78 får egna delfacit.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-a-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, svg, tt, linje, polygon  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=p(ledtrad))
from fas5_geo_hjalp import (pkt, bage, btext, prick, ratvinkel, fig_cirkel, fig_rand_medel,  # noqa: E402
                            INK, BLA, ORA)

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'
GRO = '#2f855a'


def rikt(P, Q):
    return math.degrees(math.atan2(-(Q[1] - P[1]), Q[0] - P[0])) % 360


def vbage(V, P1, P2, r, farg):
    a1, a2 = rikt(V, P1), rikt(V, P2)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    a2 = a1 + (a2 - a1) % 360  # så att mitten (a1 + a2) / 2 hamnar inne i vinkeln
    return a1, a2, bage(*V, r, a1, a2, farg, 2.4)


def fig_thales(phi, vA=None, vB=None, vM=None, rat=True, label=''):
    """Cirkel med diametern AB, medelpunkten M och C på cirkeln (medelpunktsvinkeln BMC = phi grader)."""
    O, r = (150, 126), 95
    A, B, C = pkt(*O, r, 180), pkt(*O, r, 0), pkt(*O, r, phi)
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#edf4f8" stroke="{INK}" stroke-width="2.2"/>',
         polygon([A, B, C], fill='#d9e8f5', stroke=INK, w=2.4)]
    if vM:
        b.append(linje(*O, *C, ORA, 2.4))
        a1, a2, s = vbage(O, B, C, 20, ORA)
        b += [s, btext(*O, 36, a1, a2, vM, ORA)]
    if vA:
        a1, a2, s = vbage(A, B, C, 44, BLA)
        b += [s, btext(*A, 60, a1, a2, vA, BLA)]
    if vB:
        a1, a2, s = vbage(B, A, C, 34, GRO)
        b += [s, btext(*B, 56, a1, a2, vB, GRO)]
    if rat:
        rCA, rCB = rikt(C, A), rikt(C, B)
        b.append(ratvinkel(*C, rCB if (rCA - rCB) % 360 == 90 or abs((rCA - rCB) % 360 - 90) < 1 else rCA, 13))
    b += [prick(*A), prick(*B), prick(*C), prick(*O),
          tt(A[0] - 14, A[1] + 5, 'A', 16), tt(B[0] + 14, B[1] + 5, 'B', 16),
          tt(*pkt(*O, r + 16, phi), 'C', 16), tt(O[0], O[1] + 20, 'M', 15)]
    return svg(300, 245, ''.join(b), label or 'Cirkel med diametern AB och medelpunkten M. Punkten C ligger på cirkeln')


def fig_kordafyrhorning():
    O, r = (178, 125), 92
    A, B, C, D = (pkt(*O, r, a) for a in (210, 280, 20, 120))
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#f6f9fb" stroke="{INK}" stroke-width="1.6"/>',
         bage(*O, r, 280, 120, BLA, 5), bage(*O, r, 120, 280, ORA, 5),
         polygon([A, B, C, D], fill='#edf4f8', stroke=INK, w=2.4)]
    a1, a2, s = vbage(A, B, D, 30, BLA)
    b.append(s)
    a1, a2, s = vbage(C, B, D, 30, ORA)
    b.append(s)
    b += [prick(*A), prick(*B), prick(*C), prick(*D),
          tt(*pkt(*O, r + 16, 210), 'A', 16, fill=BLA, bold=True), tt(*pkt(*O, r + 22, 280), 'B', 16),
          tt(*pkt(*O, r + 16, 20), 'C', 16, fill=ORA, bold=True), tt(*pkt(*O, r + 16, 120), 'D', 16),
          tt(*pkt(*O, r + 22, 340), 'b', 17, fill=BLA, bold=True, italic=True, halo=True),
          tt(*pkt(*O, r + 34, 165), '360° − b', 15, fill=ORA, bold=True, halo=True)]
    return svg(345, 262, ''.join(b), 'Fyrhörningen ABCD inskriven i en cirkel. Bågen BCD (b) ligger mitt emot A och '
                                     'bågen DAB (360° − b) mitt emot C')


def u_3_03(g):
    a = [li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AMB\)',
            p(r'Båda vinklarna står på bågen \(AB\).'), mt(r'\angle ACB=\frac{116^\circ}{2}'), mt(r'\angle ACB=58^\circ'))]
    b = [li(r'\(MA=MB\) är radier, så triangeln \(MAB\) är likbent',
            p(r'Basvinklarna \(\angle MAB\) och \(\angle MBA\) är lika stora.')),
         li(r'Basvinklarna delar på \(180^\circ-116^\circ\)', mt(r'\angle MAB=\frac{180^\circ-116^\circ}{2}'),
            mt(r'\angle MAB=\frac{64^\circ}{2}=32^\circ'))]
    return delfl(g, (a, r'\(58^\circ\)', 'Randvinkeln är hälften av medelpunktsvinkeln på samma båge.'),
                 (b, r'\(32^\circ\)', r'\(MA\) och \(MB\) är radier. Vad säger det om basvinklarna i triangeln \(MAB\)?'),
                ledtrad=r'Randvinkeln är hälften av medelpunktsvinkeln. Vilka sidor i triangeln \(MAB\) är radier?')


def u_3_17(g):
    return enkel(
        [li(r'Både \(x\) och \(80^\circ\) står på bågen \(AB\)'),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot\angle AMB\)', mt(r'x=\frac{80^\circ}{2}'), mt(r'x=40^\circ'))],
        r'\(x=40^\circ\)')


def u_3_27(g):
    return enkel(
        [li(r'Thales sats: \(\angle ACB=90^\circ\)',
            fig_thales(124, vA='62°', vB='28°', vM='124°',
                       label='Diametern AB, rät vinkel vid C, 28 grader vid B, 62 grader vid A och 124 grader vid M'),
            p(r'Vinkeln vid \(C\) står på diametern \(AB\).')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(\angle BAC=180^\circ-90^\circ-28^\circ\)', mt(r'\angle BAC=62^\circ')),
         li(r'Randvinkelsatsen: \(\angle BMC=2\cdot\angle BAC\)',
            p(r'Båda vinklarna står på bågen \(BC\).'), mt(r'\angle BMC=2\cdot62^\circ'), mt(r'\angle BMC=124^\circ'))],
        r'\(\angle BAC=62^\circ\) och \(\angle BMC=124^\circ\)',
        ledtrad=r'Eftersom \(AB\) är en diameter är \(\angle ACB=90^\circ\). Vilken båge står \(\angle BAC\) på?')


def u_3_33(g):
    return enkel(
        [li(r'\(\angle ACB\) är en randvinkel som står på diametern \(AB\)',
            fig_thales(110, label='Diametern AB och den räta vinkeln vid C')),
         li(r'Thales sats: en randvinkel på en diameter är \(90^\circ\)',
            p(r'Diametern ger medelpunktsvinkeln \(180^\circ\), och randvinkeln är hälften av den.'))],
        r'\(\angle ACB=90^\circ\)')


def u_3_41(g):
    return enkel(
        [li(r'Bågarna \(b\) och \(360^\circ-b\) ligger mitt emot \(A\) och \(C\)', fig_kordafyrhorning(),
            p(r'Fyrhörningen är \(ABCD\). Bågen \(BCD\) ligger mitt emot \(A\), och dess medelpunktsvinkel kallas \(b\). '
              r'Bågen \(DAB\) ligger mitt emot \(C\). Tillsammans är bågarna ett helt varv.')),
         li(r'Randvinkelsatsen: \(\angle A=\frac{b}{2}\) och \(\angle C=\frac{360^\circ-b}{2}\)',
            p('En randvinkel är hälften av medelpunktsvinkeln på samma båge.')),
         li(r'Lägg ihop: \(\angle A+\angle C\)', mt(r'\angle A+\angle C=\frac{b}{2}+\frac{360^\circ-b}{2}'),
            mt(r'\angle A+\angle C=\frac{360^\circ}{2}=180^\circ')),
         li(r'Samma resonemang ger \(\angle B+\angle D=180^\circ\)',
            p('Bågarna mitt emot \\(B\\) och \\(D\\) är också ett helt varv tillsammans.'))],
        r'Summan av två motstående vinklar är \(180^\circ\).')


def u_3_42(g):
    a = [li(r'Randvinkelsatsen: \(\angle AMB=2\cdot\angle ACB\)', p(r'Båda vinklarna står på bågen \(AB\).'),
            mt(r'\angle AMB=2\cdot62^\circ'), mt(r'\angle AMB=124^\circ'))]
    b = [li(r'\(\angle ADB\) och \(\angle ACB\) står på samma båge \(AB\)',
            p('Randvinklar på samma båge är lika stora.'), mt(r'\angle ADB=\angle ACB=62^\circ'))]
    return delfl(g, (a, r'\(124^\circ\)', 'Medelpunktsvinkeln är dubbelt så stor som randvinkeln på samma båge.'),
                 (b, r'\(62^\circ\)', r'Vilken båge står \(\angle ADB\) och \(\angle ACB\) på?'),
                ledtrad=r'Jämför vinklarna som står på bågen \(AB\): medelpunktsvinkeln och de två randvinklarna.')


def u_3_47(g):
    return enkel(
        [li(r'Både \(x\) och \(28^\circ\) står på bågen \(AB\)'),
         li(r'Randvinkelsatsen: \(x=2\cdot\angle ACB\)', mt(r'x=2\cdot28^\circ'), mt(r'x=56^\circ'))],
        r'\(x=56^\circ\)')


def u_3_56(g):
    return enkel(
        [li(r'\(\angle BAC\) och \(\angle BMC\) står på bågen \(BC\)',
            fig_thales(62, vA='31°', vM='?', rat=False,
                       label='Diametern AB, 31 grader vid A och den sökta medelpunktsvinkeln BMC')),
         li(r'Randvinkelsatsen: \(\angle BMC=2\cdot\angle BAC\)', mt(r'\angle BMC=2\cdot31^\circ'),
            mt(r'\angle BMC=62^\circ'))],
        r'\(\angle BMC=62^\circ\)',
        ledtrad=r'Vilken båge står \(\angle BAC\) på? Vilken medelpunktsvinkel står på samma båge?')


def u_3_61(g):
    return enkel(
        [li(r'Kordan \(PQ\): båda ändpunkterna ligger på cirkeln', fig_cirkel('korda')),
         li(r'Randvinkeln \(u\) har spetsen \(C\) på cirkeln, medelpunktsvinkeln \(v\) har spetsen i \(O\)',
            fig_rand_medel()),
         li('Alla tre beskrivningarna stämmer med definitionerna')],
        'Alla tre beskrivningarna är korrekta.',
        ledtrad='Var ligger vinkelns spets? Var ligger kordans ändpunkter?')


def u_3_67(g):
    return enkel(
        [li(r'Randvinkelsatsen: \(\angle AMB=2x\)', p(r'Randvinkeln \(x\) står på bågen \(AB\).')),
         li(r'\(MA=MB\), så triangeln \(AMB\) är likbent', mt(r'\angle MBA=\frac{180^\circ-2x}{2}'),
            mt(r'\angle MBA=90^\circ-x')),
         li(r'Sidovinklar vid \(B\): \(\angle MBD=180^\circ-\angle MBA\)',
            p(r'\(BD\) är förlängningen av \(AB\).'), mt(r'\angle MBD=180^\circ-(90^\circ-x)'),
            mt(r'\angle MBD=90^\circ+x')),
         li(r'\(MB=BD\), så triangeln \(MBD\) är likbent med två vinklar \(y\)',
            p(r'Båda sträckorna är lika långa som radien.'), mt(r'2y+(90^\circ+x)=180^\circ'), mt(r'2y=90^\circ-x'),
            mt(r'y=45^\circ-\frac{x}{2}'))],
        r'\(y=45^\circ-\frac{x}{2}\)',
        ledtrad=r'Randvinkeln ger medelpunktsvinkeln \(2x\). Använd sedan två likbenta trianglar och sidovinklar.')


def u_3_78(g):
    a = [li(r'Thales sats: \(\angle ACB=90^\circ\)', fig_thales(68, label='Diametern AB och den räta vinkeln vid C'),
            p(r'Vinkeln vid \(C\) står på diametern \(AB\).'))]
    b = [li(r'\(\angle BAC\) och \(\angle BMC\) står på bågen \(BC\)',
            fig_thales(68, vA='34°', vM='?', rat=False,
                       label='Diametern AB, 34 grader vid A och den sökta medelpunktsvinkeln BMC')),
         li(r'Randvinkelsatsen: \(\angle BMC=2\cdot\angle BAC\)', mt(r'\angle BMC=2\cdot34^\circ'),
            mt(r'\angle BMC=68^\circ'))]
    return delfl(g, (a, r'\(\angle ACB=90^\circ\)', r'\(AB\) är en diameter. Vad säger Thales sats?'),
                 (b, r'\(\angle BMC=68^\circ\)', r'Vilken båge står \(\angle BAC\) på?'),
                ledtrad=r'\(AB\) är en diameter. Vilken båge står \(\angle BAC\) på?')


def u_3_87(g):
    return enkel(
        [li(r'Randvinkeln \(u=52^\circ\) och medelpunktsvinkeln \(v\) står på samma båge', fig_rand_medel()),
         li(r'Randvinkelsatsen: \(v=2u\)', mt(r'v=2\cdot52^\circ'), mt(r'v=104^\circ'))],
        r'\(104^\circ\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
