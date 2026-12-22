r"""Kvalitetslyft fas 5, Ma2c: yttervinkelsatsen, femte delen 3.2053–3.2165 (16 uppgifter, 2026-12-22).

Förut:
- Påfyllnaden hade stegfacit, men med problem.
- Rubrikerna saknade matematik, till exempel ”Yttervinkelsatsen”, ”Lös”, ”Kontroll” och ”Allmänt”.
- Det fanns ⇒-kedjor och rader med \quad.

Nu:
- Satsen står i rubriken med uppgiftens vinklar, till exempel ”Yttervinkelsatsen: \(x=\angle A+\angle B\)”.
- Varje räkning står på en egen rad, och prövningen heter ”Pröva …”.
- 3.2060 och 3.2061 får `fig_yttervinkel` i facit.
- 3.2065 visar den allmänna summan \(3\cdot180^\circ-180^\circ\) som en egen rad.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-yttervinkelsatsen-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402
from fas5_geo_hjalp import fig_yttervinkel  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'yttervinkelsatsen'


def u_3_2053(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)', mt(r'x=52^\circ+71^\circ'),
            mt(r'x=123^\circ'))],
        r'\(123^\circ\)')


def u_3_2054(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(140^\circ=\angle A+\angle B\)', mt(r'58^\circ+x=140^\circ')),
         li(r'Ta bort \(58^\circ\) från båda leden', mt(r'x=140^\circ-58^\circ'), mt(r'x=82^\circ'))],
        r'\(82^\circ\)',
        ledtrad=r'Yttervinkeln är summan av vinklarna vid \(A\) och \(B\).')


def u_3_2055(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(x=\angle A+\angle B\)', mt(r'x=44^\circ+47^\circ'), mt(r'x=91^\circ'))],
        r'\(91^\circ\)',
        ledtrad=r'Yttervinkeln vid \(C\) är summan av de inre vinklarna vid \(A\) och \(B\).')


def u_3_2056(g):
    return enkel(
        [li(r'Sidovinklar: \(x+58^\circ=180^\circ\)',
            p('Yttervinkeln och den inre vinkeln i samma hörn ligger längs en rät linje.'),
            mt(r'x=180^\circ-58^\circ'), mt(r'x=122^\circ'))],
        r'\(122^\circ\)')


def u_3_2057(g):
    return enkel(
        [li(r'Basvinklarna: \(\angle A=\angle B\) eftersom \(AC=BC\)', mt(r'\angle A=\frac{180^\circ-28^\circ}{2}'),
            mt(r'\angle A=76^\circ')),
         li(r'Yttervinkelsatsen: yttervinkeln vid \(B\) är \(\angle A+\angle C\)', mt(r'x=76^\circ+28^\circ'),
            mt(r'x=104^\circ'))],
        r'\(104^\circ\)',
        ledtrad=r'Bestäm basvinkeln vid \(A\). Vilka inre vinklar ligger mitt emot yttervinkeln vid \(B\)?')


def u_3_2058(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(5x=(2x+12)+(x+30)\)', mt(r'5x=3x+42'), mt(r'2x=42'), mt(r'x=21')),
         li(r'Pröva: vinklarna \(54^\circ\) och \(51^\circ\) och yttervinkeln \(105^\circ\)',
            mt(r'54^\circ+51^\circ=105^\circ'))],
        r'\(x=21\)',
        ledtrad='Vilka två inre vinklar ligger mitt emot yttervinkeln? Ställ upp en ekvation.')


def u_3_2059(g):
    return enkel(
        [li(r'\(\angle ADC\) är en yttervinkel till triangeln \(ABD\)', p(r'Sidan \(BD\) fortsätter till \(C\).')),
         li(r'Yttervinkelsatsen: \(x=\angle B+\angle BAD\)', mt(r'x=42^\circ+29^\circ'), mt(r'x=71^\circ'))],
        r'\(71^\circ\)',
        ledtrad=r'Vinkeln \(ADC\) är en yttervinkel till en av de små trianglarna. Vilken?')


def u_3_2060(g):
    return enkel(
        [li(r'Kalla vinklarna \(2v\) och \(3v\)',
            fig_yttervinkel('2v', '3v', '135°', label='Triangel med de motstående inre vinklarna 2v och 3v och '
                                                      'yttervinkeln 135 grader')),
         li(r'Yttervinkelsatsen: \(2v+3v=135^\circ\)', mt(r'5v=135^\circ'), mt(r'v=27^\circ')),
         li(r'Den större vinkeln är \(3v\)', mt(r'3\cdot27^\circ=81^\circ'))],
        r'\(81^\circ\)',
        ledtrad=r'Skriv vinklarna som \(2v\) och \(3v\). Deras summa är lika med yttervinkeln.')


def u_3_2061(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(y=u+w\)',
            fig_yttervinkel('u', 'w', 'y', label='Triangel med de motstående inre vinklarna u och w och yttervinkeln y')),
         li(r'\(u\gt0^\circ\) och \(w\gt0^\circ\), så \(y\gt u\) och \(y\gt w\)',
            p('En summa av två positiva tal är större än vart och ett av talen.'))],
        'Nej, den är alltid större än var och en av dem.')


def u_3_2062(g):
    return enkel(
        [li(r'Sidovinklar vid \(A\): \(\angle A=180^\circ-128^\circ\)', mt(r'\angle A=52^\circ')),
         li(r'\(AB=BC\) ger \(\angle C=\angle A=52^\circ\)'),
         li(r'Yttervinkelsatsen: yttervinkeln vid \(A\) är \(\angle B+\angle C\)', mt(r'x+52^\circ=128^\circ'),
            mt(r'x=76^\circ'))],
        r'\(76^\circ\)',
        ledtrad=r'Vilka vinklar är lika stora i en likbent triangel med \(AB=BC\)?')


def u_3_2063(g):
    return enkel(
        [li(r'Likbelägna vinklar: \(CE\parallel BA\) och \(BD\) skär båda',
            p(r'Vinklarna \(B\) och \(ECD\) ligger på samma sätt vid de två parallella linjerna, så de är lika stora.')),
         li(r'Alternatvinklar: \(\angle ACE=\angle A\)', p(r'Här är det \(AC\) som skär de parallella linjerna.')),
         li(r'Yttervinkeln \(\angle ACD=\angle ACE+\angle ECD\)', mt(r'\angle ACD=\angle A+\angle B'))],
        'De är likbelägna vinklar vid parallella linjer.',
        ledtrad=r'Vilken linje skär de två parallella linjerna \(CE\) och \(BA\)? Hur ligger vinklarna i förhållande '
                'till varandra?')


def u_3_2064(g):
    return enkel(
        [li(r'Svängen är yttervinkeln vid \(C\)',
            p(r'Bilisten skulle annars ha fortsatt rakt fram längs \(AC\). Svängen är vinkeln mellan förlängningen av '
              r'\(AC\) och vägen \(CB\).')),
         li(r'Yttervinkelsatsen: \(x=\angle A+\angle B\)', mt(r'x=48^\circ+77^\circ'), mt(r'x=125^\circ'))],
        r'\(125^\circ\)')


def u_3_2065(g):
    return enkel(
        [li(r'Sidovinklar: yttervinkeln \(=180^\circ-\) den inre vinkeln', mt(r'180^\circ-50^\circ=130^\circ'),
            mt(r'180^\circ-60^\circ=120^\circ'), mt(r'180^\circ-70^\circ=110^\circ')),
         li(r'Lägg ihop yttervinklarna', mt(r'130^\circ+120^\circ+110^\circ=360^\circ')),
         li(r'Summan är alltid \(3\cdot180^\circ-180^\circ\)',
            p(r'Tre sidovinkelpar ger \(3\cdot180^\circ\), och de inre vinklarna tar bort \(180^\circ\).'),
            mt(r'540^\circ-180^\circ=360^\circ'))],
        r'\(360^\circ\)')


def u_3_2066(g):
    return enkel(
        [li(r'Sidovinklar: de inre vinklarna vid \(A\) och \(B\)', mt(r'\angle A=180^\circ-112^\circ=68^\circ'),
            mt(r'\angle B=180^\circ-136^\circ=44^\circ')),
         li(r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)', mt(r'68^\circ+44^\circ=112^\circ')),
         li(r'Pröva: yttervinklarnas summa är \(360^\circ\)', mt(r'112^\circ+136^\circ+112^\circ=360^\circ'))],
        r'\(112^\circ\)',
        ledtrad=r'Räkna ut de inre vinklarna vid \(A\) och \(B\) först.')


def u_3_2067(g):
    return enkel(
        [li(r'Yttervinkelsatsen i triangeln \(ABD\): \(\angle BDC=\angle A+\angle ABD\)',
            mt(r'\angle BDC=54^\circ+22^\circ'), mt(r'\angle BDC=76^\circ')),
         li(r'Yttervinkelsatsen i triangeln \(PDC\): \(x=\angle PDC+\angle PCD\)',
            p(r'\(\angle PCD=\angle ACE=27^\circ\), och \(BP\) fortsätter förbi \(P\) till \(D\).'),
            mt(r'x=76^\circ+27^\circ'), mt(r'x=103^\circ'))],
        r'\(103^\circ\)',
        ledtrad=r'Börja med vinkeln \(BDC\) i triangeln \(ABD\). Använd sedan yttervinkelsatsen en gång till.')


def u_3_2165(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(4v=u+v\)', p(r'\(u\) och \(v\) är de motstående inre vinklarna.')),
         li(r'Ta bort \(v\) från båda leden', mt(r'u=3v'))],
        r'\(u=3v\)',
        ledtrad=r'Vilka två inre vinklar ligger mitt emot yttervinkeln \(4v\)?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
