r"""Kvalitetslyft fas 5, Ma2c: randvinkel_medelpunkt, fjärde delen 3.370–3.382 (13 uppgifter, 2026-12-22).

Förut:
- Påfyllnadsuppgifterna hade stegfacit och egna figurer, men rubrikerna saknade matematik.
- 3.375–3.377 hade ⇒-kedjor, \quad och gathered.

Nu:
- Rubrikerna namnger vinklarna och bågen, till exempel ”\(x\) och \(\angle BAC\) har benen mot \(B\) och \(C\)”.
- Ekvationerna löses en rad i taget, och prövningen heter ”Pröva …”.
- I uppgifterna med en vinkel som inte behövs (3.373, 3.374 och 3.378) står det i en egen rubrik vilken båge den
  vinkeln står på.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-randvinkel-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'randvinkel_medelpunkt'


def u_3_370(g):
    return enkel(
        [li(r'\(\angle APB\), \(\angle AQB\) och \(\angle ARB\) står på bågen \(AB\)',
            p(r'Spetsarna \(P\), \(Q\) och \(R\) ligger på cirkeln och på samma sida om kordan \(AB\).')),
         li(r'Randvinklar på samma båge: \(x=y=\angle APB\)', mt(r'x=y=46^\circ')),
         li(r'Linas idé: avståndet till \(AB\) spelar ingen roll',
            p('Vinkeln är densamma så länge spetsen ligger på cirkeln och på samma sida om kordan. Den blir större '
              'först om spetsen flyttas in i cirkeln.'))],
        r'\(x=46^\circ\), \(y=46^\circ\)')


def u_3_371(g):
    return enkel(
        [li(r'\(x\), \(y\) och \(\angle AOB=130^\circ\) står på bågen \(AB\)',
            p('Vinkeln mellan två radier är en medelpunktsvinkel.')),
         li(r'Randvinkelsatsen: \(x=y=\frac12\cdot\angle AOB\)', mt(r'x=y=\frac{130^\circ}{2}'), mt(r'x=y=65^\circ'))],
        r'\(x=65^\circ\), \(y=65^\circ\)')


def u_3_372(g):
    return enkel(
        [li(r'\(x\) och \(\angle ACB\) står på bågen \(AB\)', mt(r'x=\angle ACB=32^\circ')),
         li(r'Randvinkelsatsen: \(y=2\cdot\angle ACB\)', mt(r'y=2\cdot32^\circ'), mt(r'y=64^\circ')),
         li(r'Kims fel: \(y=\frac{32^\circ}{2}\) är halverat i stället för dubblat',
            p(r'Det är randvinkeln som är hälften av medelpunktsvinkeln, inte tvärtom. I figuren syns också att \(y\) '
              r'är större än \(x\).'))],
        r'\(x=32^\circ\), \(y=64^\circ\). Kim halverade i stället för att dubbla.')


def u_3_373(g):
    return enkel(
        [li(r'\(\angle ACB\), \(\angle ADB\) och \(\angle AOB\) står på bågen \(AB\)'),
         li(r'\(\angle CAD=31^\circ\) står på bågen \(CD\) och behövs inte'),
         li(r'Randvinklar på samma båge: \(x=\angle ACB\)', mt(r'x=43^\circ')),
         li(r'Randvinkelsatsen: \(y=2\cdot\angle ACB\)', mt(r'y=2\cdot43^\circ'), mt(r'y=86^\circ'))],
        r'\(x=43^\circ\), \(y=86^\circ\)',
        ledtrad=r'Vilken båge står \(x\) på? Leta upp en känd vinkel som står på samma båge.')


def u_3_374(g):
    return enkel(
        [li(r'\(x\), \(y\) och \(\angle AOB=96^\circ\) står på bågen \(AB\)'),
         li(r'\(\angle PAQ=35^\circ\) står på bågen \(PQ\) och behövs inte'),
         li(r'Randvinkelsatsen: \(x=y=\frac12\cdot\angle AOB\)', mt(r'x=y=\frac{96^\circ}{2}'), mt(r'x=y=48^\circ'))],
        r'\(x=48^\circ\), \(y=48^\circ\)',
        ledtrad=r'Alla givna vinklar behövs inte. Vilken given vinkel står på samma båge som \(x\) och \(y\)?')


def u_3_375(g):
    return enkel(
        [li(r'\(x\) och vinkeln \(36^\circ\) vid \(C\) står på samma båge', mt(r'x=36^\circ')),
         li(r'Randvinkelsatsen: \(2y+8=2\cdot36\)', mt(r'2y+8=72'), mt(r'2y=64'), mt(r'y=32')),
         li(r'Pröva: \(2\cdot32+8=72\) och \(72^\circ=2\cdot36^\circ\)')],
        r'\(x=36^\circ\), \(y=32\)')


def u_3_376(g):
    return enkel(
        [li(r'Randvinkelsatsen: \(4x+10=2(x+20)\)', mt(r'4x+10=2x+40'), mt(r'2x=30'), mt(r'x=15')),
         li(r'Pröva: medelpunktsvinkeln \(70^\circ\) och randvinkeln \(35^\circ\)', mt(r'4\cdot15+10=70'),
            mt(r'15+20=35'), mt(r'70=2\cdot35'))],
        r'\(x=15\)')


def u_3_377(g):
    return enkel(
        [li(r'Randvinklar på samma båge: \(3x+4=5x-20\)', mt(r'24=2x'), mt(r'x=12')),
         li(r'Randvinkeln \(\angle ACB\) med \(x=12\)', mt(r'3\cdot12+4=40'),
            p(r'Den andra vinkeln ger samma värde, \(5\cdot12-20=40\).')),
         li(r'Randvinkelsatsen: \(y=2\cdot40^\circ\)', mt(r'y=80^\circ'))],
        r'\(x=12\), \(y=80^\circ\)')


def u_3_378(g):
    return enkel(
        [li(r'\(x\) vid \(D\) och \(29^\circ\) vid \(C\) står på bågen \(AB\)',
            p('Båda handlar om husen \\(A\\) och \\(B\\).'), mt(r'x=29^\circ')),
         li(r'\(47^\circ\) vid \(A\) står på bågen \(CD\) och behövs inte'),
         li(r'Randvinkelsatsen: ön \(O\) är medelpunkten, så \(y=2\cdot29^\circ\)', mt(r'y=58^\circ'))],
        r'\(x=29^\circ\), \(y=58^\circ\)')


def u_3_379(g):
    return enkel(
        [li(r'\(x=\angle BDC\) och \(\angle BAC\) har benen mot \(B\) och \(C\)',
            p(r'Båda står på bågen \(BC\), så de är lika stora.'), mt(r'x=35^\circ')),
         li(r'\(y=\angle ABD\) och \(\angle ACD\) har benen mot \(A\) och \(D\)',
            p(r'Båda står på bågen \(AD\).'), mt(r'y=48^\circ'))],
        r'\(x=35^\circ\), \(y=48^\circ\)')


def u_3_380(g):
    return enkel(
        [li(r'Synvinklarna från \(C\) och \(D\) är randvinklar på bågen \(AB\)', mt(r'x=31^\circ')),
         li(r'Randvinkelsatsen: \(y=2\cdot31^\circ\)', mt(r'y=62^\circ'))],
        r'\(x=31^\circ\), \(y=62^\circ\)')


def u_3_381(g):
    return enkel(
        [li(r'\(x=\angle ADB\) och \(\angle ACB\) har benen mot \(A\) och \(B\)',
            p(r'Båda står på bågen \(AB\).'), mt(r'x=42^\circ')),
         li(r'\(y=\angle CBD\) och \(\angle CAD\) har benen mot \(C\) och \(D\)',
            p(r'Båda står på bågen \(CD\).'), mt(r'y=42^\circ'))],
        r'\(x=42^\circ\), \(y=42^\circ\)',
        ledtrad=r'Vilka två punkter går benen till för \(x\)? Och för \(y\)?')


def u_3_382(g):
    return enkel(
        [li(r'Randvinklar på bågen \(AB\): \(x=y=\angle ACB\)', mt(r'x=y=37^\circ')),
         li(r'Randvinkelsatsen: \(z=2\cdot\angle ACB\)', mt(r'z=2\cdot37^\circ'), mt(r'z=74^\circ'))],
        r'\(x=37^\circ\), \(y=37^\circ\), \(z=74^\circ\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
