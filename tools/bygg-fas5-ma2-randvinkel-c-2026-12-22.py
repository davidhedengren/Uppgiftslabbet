r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, tredje delen 3.293–3.369 (14 uppgifter, 2026-12-22).

Förut:
- Påfyllnadsuppgifterna hade stegfacit och egna figurer, men rubrikerna saknade matematik.
- Exempel på rubriker: ”Randvinkeln är hälften” och ”Se vilken båge vinklarna står på”.

Nu:
- Rubrikerna namnger vinklarna och satsen, till exempel ”Randvinkelsatsen: \(x=\frac12\cdot\angle AMB\)” och
  ”\(x\) och \(\angle ACB\) står på samma båge \(AB\)”.
- Varje räkning står på en egen rad.
- 3.307, 3.332 och 3.345 saknade figur och får en facitfigur.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_rand_medel, fig_thales  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'


def u_3_293(g):
    return enkel(
        [li(r'\(x\) och \(\angle AMB=100^\circ\) står på bågen \(AB\)'),
         li(r'Randvinkelsatsen: \(x=\frac12\cdot\angle AMB\)', mt(r'x=\frac{100^\circ}{2}'), mt(r'x=50^\circ'))],
        r'\(x=50^\circ\)')


def u_3_307(g):
    return enkel(
        [li(r'Randvinkeln \(u=35^\circ\) och medelpunktsvinkeln \(v\) står på samma båge', fig_rand_medel()),
         li(r'Randvinkelsatsen: \(v=2u\)', mt(r'v=2\cdot35^\circ'), mt(r'v=70^\circ'))],
        r'\(70^\circ\)',
        ledtrad='Medelpunktsvinkeln är dubbelt så stor som randvinkeln på samma båge.')


def u_3_308(g):
    return enkel(
        [li(r'Diametern \(AB\) ger medelpunktsvinkeln \(180^\circ\)',
            p(r'Diametern går genom medelpunkten, så vinkeln vid medelpunkten är en rak vinkel.')),
         li(r'Thales sats: \(\angle ACB=\frac12\cdot180^\circ\)', mt(r'\angle ACB=90^\circ'))],
        r'\(90^\circ\)')


def u_3_331(g):
    return enkel(
        [li(r'\(\angle ACB\) och \(\angle AMB=154^\circ\) står på bågen \(AB\)',
            p(r'Vinkeln vid \(C\) har spetsen på kanten, så den är en randvinkel.')),
         li(r'Randvinkelsatsen: \(\angle ACB=\frac12\cdot\angle AMB\)', mt(r'\angle ACB=\frac{154^\circ}{2}'),
            mt(r'\angle ACB=77^\circ'))],
        r'\(77^\circ\)',
        ledtrad=r'Vinkeln vid \(M\) är en medelpunktsvinkel. Hur stor är randvinkeln på samma båge?')


def u_3_332(g):
    return enkel(
        [li(r'Diametern \(AB\) är en sida, och vinkeln mitt emot den ligger vid \(C\)',
            fig_thales(110, label='Triangeln ABC i en cirkel där sidan AB är en diameter och vinkeln vid C är rät')),
         li(r'Thales sats: \(\angle ACB=\frac12\cdot180^\circ\)', mt(r'\angle ACB=90^\circ'))],
        r'\(90^\circ\)')


def u_3_345(g):
    return enkel(
        [li(r'Randvinkeln \(u=44^\circ\) och medelpunktsvinkeln \(v\) står på samma båge', fig_rand_medel()),
         li(r'Randvinkelsatsen: \(v=2u\)', mt(r'v=2\cdot44^\circ'), mt(r'v=88^\circ'))],
        r'\(88^\circ\)')


def u_3_361(g):
    return enkel(
        [li(r'Diametern \(AB\) ger medelpunktsvinkeln \(\angle AOB=180^\circ\)',
            p(r'Diametern går genom \(O\), så \(\angle AOB\) är en rak vinkel.')),
         li(r'Thales sats: varje randvinkel på \(AB\) är \(\frac12\cdot180^\circ\)', mt(r'\frac{180^\circ}{2}=90^\circ'),
            p(r'\(C\), \(D\) och \(E\) ligger alla på cirkeln, så alla tre vinklarna är räta.'))],
        r'\(90^\circ\) för alla tre')


def u_3_363(g):
    return enkel(
        [li(r'\(\angle ACB\), \(\angle ADB\) och \(\angle AOB\) står på bågen \(AB\)'),
         li(r'Randvinklar på samma båge: \(x=\angle ACB\)', mt(r'x=34^\circ')),
         li(r'Randvinkelsatsen: \(y=2\cdot\angle ACB\)', mt(r'y=2\cdot34^\circ'), mt(r'y=68^\circ'))],
        r'\(x=34^\circ\), \(y=68^\circ\)',
        ledtrad=r'Vilken båge står vinkeln vid \(C\) på? Vilka andra markerade vinklar står på samma båge?')


def u_3_364(g):
    return enkel(
        [li(r'Vinklarna vid \(P\), \(Q\) och \(R\) står på bågen \(AB\)',
            p('Alla tre fotograferna står vid kanten och på samma sida om bryggan, så vinklarna är randvinklar.')),
         li(r'Randvinklar på samma båge är lika stora: \(x=y=41^\circ\)')],
        r'\(x=41^\circ\), \(y=41^\circ\)')


def u_3_365(g):
    return enkel(
        [li(r'Randvinkelsatsen: \(x=\frac12\cdot\angle AOB\)', p(r'\(x\) står på samma båge \(AB\) som \(116^\circ\).'),
            mt(r'x=\frac{116^\circ}{2}'), mt(r'x=58^\circ')),
         li(r'\(x\) och \(y\) står på samma båge, så \(y=x\)', mt(r'y=58^\circ'))],
        r'\(x=58^\circ\), \(y=58^\circ\)')


def u_3_366(g):
    return enkel(
        [li(r'\(x\) och vinkeln \(27^\circ\) vid \(C\) står på bågen \(AB\)',
            p(r'Spetsen \(D\) ligger på cirkeln, så \(x\) är en randvinkel. Randvinklar på samma båge är lika stora.'),
            mt(r'x=27^\circ')),
         li(r'Randvinkelsatsen: \(y\) har spetsen i \(O\), så \(y=2\cdot27^\circ\)', mt(r'y=54^\circ'))],
        r'\(x=27^\circ\), \(y=54^\circ\)')


def u_3_367(g):
    return enkel(
        [li(r'\(\angle ACB\), \(\angle ADB\) och \(\angle AEB\) står på bågen \(AB\)',
            p(r'Spetsarna \(C\), \(D\) och \(E\) ligger på cirkeln och på samma sida om kordan \(AB\).')),
         li(r'Randvinklar på samma båge: \(x=y=\angle ADB\)', mt(r'x=y=52^\circ'))],
        r'\(x=52^\circ\), \(y=52^\circ\)')


def u_3_368(g):
    return enkel(
        [li(r'\(x\), \(y\) och \(\angle AOB=74^\circ\) står på bågen \(AB\)'),
         li(r'Randvinkelsatsen: \(x=y=\frac12\cdot\angle AOB\)', mt(r'x=y=\frac{74^\circ}{2}'), mt(r'x=y=37^\circ'))],
        r'\(x=37^\circ\), \(y=37^\circ\)',
        ledtrad=r'Vilken båge står \(x\) och \(y\) på? Jämför med vinkeln vid \(O\).')


def u_3_369(g):
    return enkel(
        [li(r'Vinklarna vid \(C\) och \(D\) är randvinklar på bågen \(AB\)',
            p(r'Både \(C\) och \(D\) ligger på parkens kant. Randvinklar på samma båge är lika stora.'), mt(r'x=38^\circ')),
         li(r'Randvinkelsatsen: fontänen \(O\) ger \(y=2\cdot38^\circ\)', mt(r'y=76^\circ'))],
        r'\(x=38^\circ\), \(y=76^\circ\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
