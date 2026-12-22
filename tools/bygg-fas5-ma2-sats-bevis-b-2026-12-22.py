r"""Kvalitetslyft fas 5, Ma2c: sats och bevis, bevis med vinklar, andra delen 3.225–3.239 (15 uppgifter, 2026-12-22).

Förut:
- Facit saknade rubriker.
- Räknekedjor med ⇒ och \quad (3.226, 3.232, 3.234) stod på en rad.
- Ord som ”Alltså” och ”Därför gäller” bar resonemanget i stället för rubrikerna.
- 3.237 använde inte vinkeln \(y\) från figuren.
- I 3.229 och 3.233 stod inte vilken vinkel som är känd i facit.

Nu:
- Varje facit har stegrubriker som säger vilken sats som används, med sambandet utskrivet, till exempel
  ”Vinkelsumman i en triangel: \(u+v+z=180^\circ\)” och ”Sidovinklar: \(u+z=180^\circ\)”.
- Varje räkning står på en egen rad.
- Bevisen 3.238 och 3.239 följer samma mönster: två ekvationer med samma vinkel \(z\), sätt dem lika och ta bort
  \(z\).
- Ledtrådarna har matematik i matematikläge, och 3.227 och 3.233 nämner alternatvinklar och likbelägna vinklar.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-sats-bevis-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'sats_bevis'
VS = r'Vinkelsumman i en triangel: \(A+B+C=180^\circ\)'


def u_3_225(g):
    return enkel(
        [li(VS, mt(r'x+55^\circ+70^\circ=180^\circ')),
         li(r'Ta bort \(125^\circ\) från båda leden', mt(r'x=180^\circ-125^\circ'), mt(r'x=55^\circ'))],
        r'\(x=55^\circ\)')


def u_3_226(g):
    return enkel(
        [li(r'Basvinklarna i en likbent triangel är lika stora: båda är \(x\)'),
         li(VS, mt(r'x+x+46^\circ=180^\circ'), mt(r'2x=134^\circ'), mt(r'x=67^\circ'))],
        r'\(x=67^\circ\)')


def u_3_227(g):
    return enkel(
        [li(r'\(x\) och \(132^\circ\) är alternatvinklar',
            p('Vinklarna ligger mellan de parallella linjerna, på var sin sida om transversalen.')),
         li(r'Alternatvinklar vid parallella linjer är lika stora', mt(r'x=132^\circ'))],
        r'\(x=132^\circ\)',
        ledtrad='De två vinklarna ligger mellan de parallella linjerna på var sin sida om transversalen. Vad kallas '
                'sådana vinklar?')


def u_3_228(g):
    return enkel(
        [li(VS, mt(r'x+52^\circ+63^\circ=180^\circ')),
         li(r'Ta bort \(115^\circ\) från båda leden', mt(r'x=180^\circ-115^\circ'), mt(r'x=65^\circ'))],
        r'\(x=65^\circ\)')


def u_3_229(g):
    return enkel(
        [li(r'Bisektrisen delar vinkeln vid \(C\) i två lika delar på \(32^\circ\)',
            p(r'I triangeln \(ACD\) är vinklarna vid \(A\) och \(C\) kända: \(58^\circ\) och \(32^\circ\).')),
         li(r'Vinkelsumman i triangeln \(ACD\) ger \(\angle ADC\)', mt(r'\angle ADC=180^\circ-58^\circ-32^\circ'),
            mt(r'\angle ADC=90^\circ')),
         li(r'Sidovinklar vid \(D\): \(\angle ADC+\angle CDB=180^\circ\)', mt(r'\angle CDB=180^\circ-90^\circ'),
            mt(r'\angle CDB=90^\circ'))],
        r'\(\angle CDB=90^\circ\)')


def u_3_230(g):
    return enkel(
        [li(r'Vinkelsumman i en fyrhörning är \(360^\circ\)', mt(r'x+75^\circ+110^\circ+90^\circ=360^\circ'),
            mt(r'x+275^\circ=360^\circ')),
         li(r'Ta bort \(275^\circ\) från båda leden', mt(r'x=85^\circ'))],
        r'\(x=85^\circ\)')


def u_3_231(g):
    return enkel(
        [li(r'Rätvinklig: en vinkel är \(90^\circ\)', p(r'De två andra vinklarna har då summan \(90^\circ\).')),
         li(r'Likbent: de två andra vinklarna är lika stora', mt(r'90^\circ/2=45^\circ'),
            p(r'Vinklarna blir \(90^\circ\), \(45^\circ\) och \(45^\circ\). Bara ”likbent” eller bara ”rätvinklig” '
              'räcker inte, eftersom vinklarna då kan väljas på många sätt.'))],
        'Triangeln är rätvinklig och likbent.')


def u_3_232(g):
    return enkel(
        [li(VS, mt(r'4x+5x+6x=180^\circ'), mt(r'15x=180^\circ'), mt(r'x=12^\circ')),
         li(r'Den minsta vinkeln är \(4x\)', mt(r'4\cdot12^\circ=48^\circ'))],
        r'\(48^\circ\)')


def u_3_233(g):
    return enkel(
        [li(r'Likbelägna vinklar: \(\angle B=\angle ADE=70^\circ\)',
            p(r'Eftersom \(DE\parallel BC\) är vinklarna vid \(D\) och \(B\) lika stora.')),
         li(r'Vinkelsumman i triangeln \(ABC\)', mt(r'x+70^\circ+70^\circ=180^\circ'), mt(r'x=40^\circ'))],
        r'\(x=40^\circ\)',
        ledtrad=r'Vinkeln vid \(D\) och vinkeln vid \(B\) är likbelägna vinklar vid de parallella linjerna \(DE\) och '
                r'\(BC\).')


def u_3_234(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln är summan av de två motstående inre vinklarna'),
         li(r'De två inre vinklarna är lika stora: båda är \(x\)', mt(r'x+x=124^\circ'), mt(r'2x=124^\circ'),
            mt(r'x=62^\circ'))],
        r'\(x=62^\circ\)')


def u_3_235(g):
    return enkel(
        [li(r'\(AC=BC\), så basvinklarna vid \(A\) och \(B\) är lika stora', mt(r'x=68^\circ')),
         li(r'Vinkelsumman ger toppvinkeln \(y\)', mt(r'y=180^\circ-68^\circ-68^\circ'), mt(r'y=44^\circ'))],
        r'\(x=68^\circ\), \(y=44^\circ\)')


def u_3_236(g):
    return enkel(
        [li(VS, p('De tre inre vinklarna i varje triangel har tillsammans 180°.'),
            mt(r'180^\circ-46^\circ-73^\circ=61^\circ'))],
        r'Triangelns vinkelsumma är \(180^\circ\).')


def u_3_237(g):
    return enkel(
        [li(r'Vinkelsumman ger den tredje vinkeln \(y\)', mt(r'y=180^\circ-x-(x-12^\circ)'), mt(r'y=192^\circ-2x')),
         li(r'Vinkeln \(x-12^\circ\) ska vara positiv', mt(r'x-12\gt0'), mt(r'x\gt12')),
         li(r'Vinkeln \(y=192^\circ-2x\) ska vara positiv', mt(r'192-2x\gt0'), mt(r'x\lt96')),
         li(r'Heltal mellan \(12\) och \(96\)', p(r'Då är också \(x\) själv positiv.'))],
        r'\(x=13,\,14,\,\ldots,\,95\)',
        ledtrad=r'Skriv den tredje vinkeln \(y\) med hjälp av vinkelsumman. Alla tre vinklarna måste vara större än '
                r'\(0^\circ\).')


def u_3_238(g):
    return enkel(
        [li(r'Sidovinklar: \(u+z=180^\circ\)', p(r'\(u\) och \(z\) ligger bredvid varandra på samma linje.')),
         li(r'Sidovinklar: \(v+z=180^\circ\)', p(r'Även \(v\) och \(z\) ligger på samma linje.')),
         li(r'Båda summorna är \(180^\circ\)', mt(r'u+z=v+z')),
         li(r'Ta bort \(z\) från båda leden', mt(r'u=v'), p('Vertikalvinklar är lika stora.'))],
        r'\(u+z=180^\circ\) och \(v+z=180^\circ\), så \(u=v\).')


def u_3_239(g):
    return enkel(
        [li(r'Sidovinklar: \(z+w=180^\circ\)', p(r'Kalla den inre vinkeln bredvid \(w\) för \(z\).')),
         li(r'Vinkelsumman i triangeln: \(u+v+z=180^\circ\)'),
         li(r'Båda summorna är \(180^\circ\)', mt(r'z+w=u+v+z')),
         li(r'Ta bort \(z\) från båda leden', mt(r'w=u+v'), p('Det är yttervinkelsatsen.'))],
        r'\(z+w=180^\circ\) och \(u+v+z=180^\circ\), så \(w=u+v\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
