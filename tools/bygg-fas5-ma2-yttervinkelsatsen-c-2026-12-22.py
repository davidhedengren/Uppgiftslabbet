r"""Kvalitetslyft fas 5, Ma2c: yttervinkelsatsen, tredje delen 3.383–3.392 (10 uppgifter, 2026-12-22).

Förut:
- Rubrikerna saknade matematik, till exempel ”Yttervinkelsatsen”, ”Lös ekvationen” och ”Kontrollera”.
- Det fanns gathered- och ⇒-kedjor och rader med \qquad.
- 3.385–3.392 hade samma långa mallledtråd: ”Använd yttervinkelsatsen: … I vissa uppgifter kan du också behöva
  använda …”.

Nu:
- Satsen står i rubriken med uppgiftens vinklar, till exempel ”Yttervinkelsatsen: yttervinkeln vid \(C\) är
  \(\angle A+\angle B\)”.
- Varje räkning står på en egen rad, och prövningen heter ”Pröva …”.
- Varje uppgift har en egen ledtråd som pekar på nästa tanke utan att ge ekvationen.
- I 3.389 motiveras triangelns sort med \(\angle B=90^\circ\) i rubriken.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-yttervinkelsatsen-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'yttervinkelsatsen'
YC = r'Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)'


def u_3_383(g):
    return enkel(
        [li(r'\(124^\circ\) är en yttervinkel vid \(B\)',
            p(r'Marken fortsätter förbi \(B\), så vinkeln utanför tältet är triangelns yttervinkel.')),
         li(r'Yttervinkelsatsen: \(124^\circ=\angle A+\angle C\)', mt(r'51^\circ+x=124^\circ')),
         li(r'Lös ut \(x\)', mt(r'x=124^\circ-51^\circ'), mt(r'x=73^\circ'))],
        r'\(x=73^\circ\)')


def u_3_384(g):
    return enkel(
        [li(r'Svängen \(x\) är yttervinkeln vid \(B\)',
            p(r'Båten skulle ha fortsatt rakt fram längs förlängningen av \(AB\). Vinkeln mellan rakt fram och den nya '
              r'riktningen mot \(C\) är yttervinkeln.')),
         li(r'Yttervinkelsatsen: \(x=\angle A+\angle C\)', mt(r'x=37^\circ+48^\circ'), mt(r'x=85^\circ'))],
        r'\(x=85^\circ\)')


def u_3_385(g):
    return enkel(
        [li(r'\(AC=BC\), så basvinklarna vid \(A\) och \(B\) är lika stora: båda är \(x\)'),
         li(YC, mt(r'x+x=96^\circ'), mt(r'2x=96^\circ'), mt(r'x=48^\circ'))],
        r'\(x=48^\circ\)',
        ledtrad='Vilka två inre vinklar ligger inte intill yttervinkeln vid toppen? Vad vet du om dem i en likbent '
                'triangel?')


def u_3_386(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(B\) är \(\angle A+\angle C\)', mt(r'28^\circ+x=113^\circ'),
            mt(r'x=113^\circ-28^\circ'), mt(r'x=85^\circ')),
         li(r'Sidovinklar: \(y=180^\circ-113^\circ\)', mt(r'y=67^\circ')),
         li(r'Pröva vinkelsumman', mt(r'28^\circ+85^\circ+67^\circ=180^\circ'))],
        r'\(x=85^\circ\), \(y=67^\circ\)',
        ledtrad=r'Vilka inre vinklar ligger inte intill yttervinkeln vid \(B\)? Vinkeln \(y\) ligger intill den.')


def u_3_387(g):
    return enkel(
        [li(r'Yttervinkelsatsen: \(x+33^\circ=101^\circ\)'),
         li(r'Ta bort \(33^\circ\) från båda leden', mt(r'x=101^\circ-33^\circ'), mt(r'x=68^\circ'))],
        r'\(x=68^\circ\)',
        ledtrad='Hur hänger yttervinkeln ihop med de två inre vinklar som inte ligger intill den?')


def u_3_388(g):
    return enkel(
        [li(YC, mt(r'(x+18)+(x+32)=130'), mt(r'2x+50=130'), mt(r'2x=80'), mt(r'x=40')),
         li(r'Pröva: vinklarna blir \(58^\circ\) och \(72^\circ\)', mt(r'58^\circ+72^\circ=130^\circ'))],
        r'\(x=40\)',
        ledtrad='Ställ upp en ekvation: summan av de två motstående inre vinklarna är lika med yttervinkeln.')


def u_3_389(g):
    return enkel(
        [li(YC, mt(r'4x-6=(x+12)+(2x+18)'), mt(r'4x-6=3x+30'), mt(r'x=36')),
         li(r'Yttervinkeln är \(4x-6\)', mt(r'4\cdot36-6=138^\circ')),
         li(r'\(\angle B=90^\circ\): triangeln är rätvinklig', mt(r'\angle B=2\cdot36+18=90^\circ'))],
        r'\(x=36\), yttervinkeln är \(138^\circ\). Triangeln är rätvinklig vid \(B\).',
        ledtrad=r'Ställ upp en ekvation med yttervinkelsatsen. Räkna sedan ut alla vinklar när du vet \(x\).')


def u_3_390(g):
    return enkel(
        [li(YC, p(r'Basvinklarna vid \(A\) och \(B\) är båda \((x+12)^\circ\).'), mt(r'(x+12)+(x+12)=84'),
            mt(r'2x+24=84'), mt(r'2x=60'), mt(r'x=30')),
         li(r'Pröva: basvinklarna \(42^\circ\) och toppvinkeln \(180^\circ-84^\circ=96^\circ\)',
            mt(r'42^\circ+42^\circ+96^\circ=180^\circ'))],
        r'\(x=30\)',
        ledtrad='Vilka två inre vinklar ligger inte intill yttervinkeln vid toppen?')


def u_3_391(g):
    return enkel(
        [li(r'Yttervinkelsatsen: yttervinkeln vid \(M\) är \(\angle K+\angle L\)', mt(r'(2x+7)+(x+14)=111'),
            mt(r'3x+21=111'), mt(r'3x=90'), mt(r'x=30')),
         li(r'Pröva: vinklarna blir \(67^\circ\) och \(44^\circ\)', mt(r'67^\circ+44^\circ=111^\circ'))],
        r'\(x=30\)',
        ledtrad=r'Vilka två inre vinklar ligger inte intill yttervinkeln vid \(M\)?')


def u_3_392(g):
    return enkel(
        [li(YC, mt(r'(x+10)+(x+20)=100'), mt(r'2x+30=100'), mt(r'2x=70'), mt(r'x=35')),
         li(r'Vinklarna vid \(A\) och \(B\)', mt(r'\angle A=35+10=45^\circ'), mt(r'\angle B=35+20=55^\circ')),
         li(r'Sidovinklar: \(\angle C=180^\circ-100^\circ\)', mt(r'\angle C=80^\circ'))],
        r'\(x=35\). Vinklarna är \(45^\circ\), \(55^\circ\) och \(80^\circ\).',
        ledtrad=r'Bestäm \(x\) med yttervinkelsatsen. Vinkeln vid \(C\) ligger intill yttervinkeln.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
