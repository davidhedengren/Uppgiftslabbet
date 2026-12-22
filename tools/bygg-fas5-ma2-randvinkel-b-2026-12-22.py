r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, andra delen 3.91–3.208 (11 uppgifter, 2026-12-22).

Förut:
- Facit var ofta löpande text, eller hade rubriker utan matematik.
- Ledtråden i 3.158 handlade om medelpunktsvinkeln fast uppgiften gäller Thales sats.

Nu:
- Stegfacit med satsen i rubriken.
- Begreppsuppgifterna 3.91, 3.92 och 3.95 visar kordan, diametern och bisektrisen med figurer.
- 3.113 får en figur med två randvinklar på samma båge.
- 3.114 får figuren med bågarna \(b\) och \(360^\circ-b\).
- 3.158 och 3.180 får Thales-figuren.
- Delkorten i 3.132 och 3.180 får egna delfacit och ledtrådar med beteckningar i matematikläge.
- 3.208 behåller lösningsfiguren med den markerade bågen.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-b-2026-12-22.py [--skriv]
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402
from fas5_geo_hjalp import (fig_cirkel, fig_bisektris, fig_rand_medel, fig_thales, fig_kordafyrhorning,  # noqa: E402
                            fig_tva_randvinklar)

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'


def delfl(g, *delar, ledtrad):
    return dict(delf(g, *delar), ledtrad=p(ledtrad))


def u_3_91(g):
    return enkel(
        [li(r'Diametern \(AB\) är en korda som går genom medelpunkten \(O\)', fig_cirkel('radie'),
            p(r'En korda är en sträcka mellan två punkter på cirkeln. Diametern är den korda som går genom medelpunkten, '
              r'och den är dubbelt så lång som radien \(r\).')),
         li(r'Radien \(r\) går bara från \(O\) till randen',
            p('En sträcka från medelpunkten till randen är en radie, och en linje som bara nuddar cirkeln är en '
              'tangent.'))],
        'En korda som går genom cirkelns medelpunkt.')


def u_3_92(g):
    return enkel(
        [li(r'Diametern \(AB\) är en korda genom medelpunkten \(O\)', fig_cirkel('radie'),
            p('Diameter och korda hör till cirkeln.')),
         li(r'En bisektris delar en vinkel i två lika stora delar', fig_bisektris(r'35°'),
            p(r'Här delas vinkeln \(70^\circ\) i två vinklar på \(35^\circ\). Bisektrisen hör till en vinkel, inte '
              r'till cirkeln.'))],
        'En diameter är en korda genom medelpunkten och en bisektris delar en vinkel i två lika delar.')


def u_3_95(g):
    return enkel(
        [li(r'Kordan \(PQ\) har båda ändpunkterna på cirkeln', fig_cirkel('korda')),
         li(r'En sträcka från \(O\) till randen är en radie',
            p('En linje som bara nuddar cirkeln är en tangent, och en båge är en del av själva cirkeln.'))],
        'En sträcka vars båda ändpunkter ligger på cirkelns rand.')


def u_3_113(g):
    return enkel(
        [li(r'\(u\) och \(v\) står på samma båge \(AB\)', fig_tva_randvinklar('u', 'v')),
         li(r'Randvinkelsatsen: randvinklar på samma båge är lika stora, \(v=u\)',
            p(r'Båda är hälften av medelpunktsvinkeln på bågen \(AB\).'), mt(r'v=37^\circ'))],
        r'\(v=37^\circ\)')


def u_3_114(g):
    return enkel(
        [li(r'Bågarna \(b\) och \(360^\circ-b\) ligger mitt emot \(A\) och \(C\)', fig_kordafyrhorning(),
            p(r'Bågen \(BCD\) ligger mitt emot \(A\), och dess medelpunktsvinkel kallas \(b\). Bågen \(DAB\) ligger mitt '
              r'emot \(C\). Tillsammans är bågarna hela cirkeln.')),
         li(r'Randvinkelsatsen: \(\angle DAB=\frac{b}{2}\) och \(\angle BCD=\frac{360^\circ-b}{2}\)',
            p('En randvinkel är hälften av medelpunktsvinkeln på samma båge.')),
         li(r'Lägg ihop: \(\angle DAB+\angle BCD\)', mt(r'\angle DAB+\angle BCD=\frac{b}{2}+\frac{360^\circ-b}{2}'),
            mt(r'\angle DAB+\angle BCD=\frac{360^\circ}{2}=180^\circ')),
         li(r'Samma resonemang ger \(\angle ABC+\angle CDA=180^\circ\)',
            p(r'Bågarna mitt emot \(B\) och \(D\) är också hela cirkeln tillsammans.'))],
        r'Två motstående vinklar har summan \(180^\circ\).',
        ledtrad=r'De två motstående randvinklarna står på två bågar som tillsammans är \(360^\circ\).')


def u_3_132(g):
    a = [li(r'Synvinkeln från \(C\) är randvinkeln \(\angle ACB\) på bågen \(AB\)',
            p(r'Vinkeln \(128^\circ\) vid \(M\) är medelpunktsvinkeln på samma båge.')),
         li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AMB\)', mt(r'\angle ACB=\frac{128^\circ}{2}'),
            mt(r'\angle ACB=64^\circ'))]
    b = [li(r'\(MA=MB\) är radier, så triangeln \(MAB\) är likbent',
            p(r'Basvinklarna \(\angle MAB\) och \(\angle MBA\) är lika stora.')),
         li(r'Basvinklarna delar på \(180^\circ-128^\circ\)', mt(r'\angle MAB=\frac{180^\circ-128^\circ}{2}'),
            mt(r'\angle MAB=\frac{52^\circ}{2}=26^\circ'))]
    return delfl(g, (a, r'\(64^\circ\)', r'Vinkeln vid \(M\) är en medelpunktsvinkel. Hur stor är randvinkeln på samma '
                                         'båge?'),
                 (b, r'\(26^\circ\)', r'\(MA\) och \(MB\) är radier. Vad betyder det för triangeln \(MAB\)?'),
                 ledtrad='I a) använder du randvinkelsatsen. I b) använder du att två radier ger en likbent triangel.')


def u_3_157(g):
    return enkel(
        [li(r'\(\angle ACB\) och \(\angle AMB=124^\circ\) står på bågen \(AB\)',
            p(r'Vinkeln vid \(C\) är en randvinkel och vinkeln vid \(M\) en medelpunktsvinkel.')),
         li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AMB\)', mt(r'\angle ACB=\frac{124^\circ}{2}'),
            mt(r'\angle ACB=62^\circ'))],
        r'\(62^\circ\)',
        ledtrad=r'Vinkeln vid \(M\) är en medelpunktsvinkel och vinkeln vid \(C\) en randvinkel på samma båge.')


def u_3_158(g):
    return enkel(
        [li(r'Thales sats: \(\angle ACB=90^\circ\)',
            fig_thales(68, vA='34°', vB='?', label='Diametern AB, 34 grader vid A, rät vinkel vid C och den sökta '
                                                   'vinkeln vid B'),
            p(r'Vinkeln vid \(C\) står på diametern \(AB\).')),
         li(r'Vinkelsumman i triangeln \(ABC\): \(\angle ABC=180^\circ-90^\circ-34^\circ\)', mt(r'\angle ABC=56^\circ'))],
        r'\(\angle ACB=90^\circ\) och \(\angle ABC=56^\circ\)',
        ledtrad=r'\(AB\) är en diameter. Vad säger Thales sats om \(\angle ACB\)?')


def u_3_159(g):
    return enkel(
        [li(r'Randvinkeln \(u=37^\circ\) och medelpunktsvinkeln \(v\) står på samma båge', fig_rand_medel()),
         li(r'Randvinkelsatsen: \(v=2u\)', mt(r'v=2\cdot37^\circ'), mt(r'v=74^\circ'))],
        r'\(74^\circ\)')


def u_3_180(g):
    a = [li(r'Thales sats: \(\angle ACB=90^\circ\)', fig_thales(54, label='Diametern AB och den räta vinkeln vid C'),
            p(r'Vinkeln vid \(C\) står på diametern \(AB\).'))]
    b = [li(r'\(\angle BAC\) och \(\angle BMC\) står på bågen \(BC\)',
            fig_thales(54, vA='27°', vM='?', rat=False,
                       label='Diametern AB, 27 grader vid A och den sökta medelpunktsvinkeln BMC')),
         li(r'Randvinkelsatsen: \(\angle BMC=2\cdot\angle BAC\)', mt(r'\angle BMC=2\cdot27^\circ'),
            mt(r'\angle BMC=54^\circ'))]
    return delfl(g, (a, r'\(\angle ACB=90^\circ\)', r'\(AB\) är en diameter. Vad säger Thales sats?'),
                 (b, r'\(\angle BMC=54^\circ\)', r'Vilken båge står \(\angle BAC\) på?'),
                 ledtrad='Använd först Thales sats och sedan sambandet mellan randvinkel och medelpunktsvinkel.')


def u_3_208(g):
    fig = re.search(r'<svg[\s\S]*?</svg>', g['s']).group(0)
    return enkel(
        [li(r'\(\angle ADC\) står på bågen från \(A\) till \(C\) som går genom \(B\)',
            p('Det är bågen som inte innehåller \\(D\\). Den är blåmarkerad i figuren.'), f'<span class="fig">{fig}</span>'),
         li(r'Medelpunktsvinkeln på bågen \(ABC\) är \(138^\circ+76^\circ\)', mt(r'138^\circ+76^\circ=214^\circ')),
         li(r'Randvinkelsatsen: \(\angle ADC=\frac12\cdot214^\circ\)', mt(r'\angle ADC=107^\circ'))],
        r'\(\angle ADC=107^\circ\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
