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
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=p(ledtrad))
from fas5_geo_hjalp import fig_cirkel, fig_rand_medel, fig_thales, fig_kordafyrhorning  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'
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
