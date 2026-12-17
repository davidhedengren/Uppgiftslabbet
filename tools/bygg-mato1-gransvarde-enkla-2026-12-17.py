r"""Gränsvärde i Ma3c: tolv raka kort på nivå 1 och 2 (2026-12-17).

Användaren 2026-12-17: ”Många nivå 1 är lite svåra och vi behöver några rakt på enkla” och ”gäller även nivå 2”.
Körs efter tools/mato1-gransvarde-nivaer-2026-12-17.py, som flyttar de svåra korten uppåt och korten med ensidiga
gränsvärden till deriverbarhet.

Nivå 1 (8): insättning i polynom, potenser och kvoter, c/x → 0 när x växer och en flervalsfråga om 5/x.
Nivå 2 (4): bryt ut x och förkorta, bryt ut en faktor och använd konjugatregeln, och två rationella uttryck när x växer.
Inga svar upprepar ett annat kort i området (kontrolleras av Omgang.main).

  python -X utf8 tools/bygg-mato1-gransvarde-enkla-2026-12-17.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang  # noqa: E402
from a_uppgifter_hjalp import mt, p, li  # noqa: E402

G = Omgang('gransvarde', 1, ['1b', '1c'], 'ma3 gransvarde enkla 2026-12-17', fil='uppgiftermato1.js')
K = G.K
FB, FO = 'Beräkna gränsvärden', 'Gränsvärden när x växer obegränsat och i modeller'
INS = r'Ett polynom är kontinuerligt: \(\lim\limits_{x\to a}f(x)=f(a)\)'
KVOT = r'Nämnaren är inte noll, så sätt in direkt: \(\lim\limits_{x\to a}\dfrac{p(x)}{q(x)}=\dfrac{p(a)}{q(a)}\)'
TILLX = r'Ett tal delat med ett allt större tal går mot noll: \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'
OO = r'Dividera med högsta potensen av \(x\): \(\dfrac{c}{x}\to0\) när \(x\to\infty\)'


def lim(f, a, h=1e-7):
    return (f(a - h) + f(a + h)) / 2


def nara(a, b, e=1e-5):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    nara(8 * 5 - 3, 37)
    K(FB, 1, p(r'Bestäm \(\displaystyle\lim_{x\to5}\,(8x-3)\).'),
      [li(INS, mt(r'\lim_{x\to5}(8x-3)=8\cdot5-3=40-3=37'))],
      r'\(\displaystyle\lim_{x\to5}(8x-3)=37\)', 'Uttrycket är ett polynom. Sätt in x = 5.', 37)

    nara((-2) ** 3 - 7, -15)
    K(FB, 1, p(r'Bestäm \(\displaystyle\lim_{x\to-2}\,(x^3-7)\).'),
      [li(INS, mt(r'\lim_{x\to-2}(x^3-7)=(-2)^3-7=-8-7=-15'))],
      r'\(\displaystyle\lim_{x\to-2}(x^3-7)=-15\)', 'Sätt in x = −2. Vad blir (−2)³?', -15)

    nara(4 ** 2 + 2 * 4 + 2, 26)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to4}\,(x^2+2x+2)\).'),
      [li(INS, mt(r'\lim_{x\to4}(x^2+2x+2)=4^2+2\cdot4+2=16+8+2=26'))],
      r'\(\displaystyle\lim_{x\to4}(x^2+2x+2)=26\)', 'Sätt in x = 4 i varje term.', 26)

    nara(5 ** 2 + 2 ** 2, 29)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to2}\,(5^x+2^x)\).'),
      [li(r'Funktionen är kontinuerlig, så sätt in \(x=2\): \(\lim\limits_{x\to a}f(x)=f(a)\)', mt(r'\lim_{x\to2}(5^x+2^x)=5^2+2^2=25+4=29'))],
      r'\(\displaystyle\lim_{x\to2}(5^x+2^x)=29\)', 'Det finns inget som gör insättning omöjlig. Vad är 5² och 2²?', 29)

    nara(lim(lambda x: (x + 6) / (x + 4), 1), 1.4)
    K(FB, 1, p(r'Bestäm \(\displaystyle\lim_{x\to1}\frac{x+6}{x+4}\).'),
      [li(KVOT, mt(r'\lim_{x\to1}\frac{x+6}{x+4}=\frac{1+6}{1+4}=\frac75=1{,}4'))],
      r'\(\displaystyle\lim_{x\to1}\frac{x+6}{x+4}=1{,}4\)', 'Blir nämnaren noll om du sätter in x = 1?', 1.4)

    nara(lim(lambda x: (x + 7) / (x + 3), 2), 1.8)
    K(FB, 1, p(r'Beräkna \(\displaystyle\lim_{x\to2}\frac{x+7}{x+3}\).'),
      [li(KVOT, mt(r'\lim_{x\to2}\frac{x+7}{x+3}=\frac{2+7}{2+3}=\frac95=1{,}8'))],
      r'\(\displaystyle\lim_{x\to2}\frac{x+7}{x+3}=1{,}8\)', 'Sätt in x = 2 i täljaren och i nämnaren.', 1.8)

    nara(31 - 4 / 1e9, 31)
    K(FO, 1, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\left(31-\frac{4}{x}\right)\).'),
      [li(TILLX, mt(r'\frac4x\to0')),
       li('Bara konstanten blir kvar', mt(r'\lim_{x\to\infty}\left(31-\frac4x\right)=31-0=31'))],
      r'\(\displaystyle\lim_{x\to\infty}\left(31-\frac{4}{x}\right)=31\)', 'Vad händer med 4/x när x blir mycket stort?', 31)

    K(FO, 1, p(r'Vad händer med \(\dfrac{5}{x}\) när \(x\) växer obegränsat?'),
      [li(TILLX, p(r'För \(x=10\) är \(\dfrac5x=0{,}5\), för \(x=1000\) är \(\dfrac5x=0{,}005\) och för \(x=1\,000\,000\) är \(\dfrac5x=0{,}000005\).')),
       li('Kvoten blir mindre och mindre men är alltid positiv', p(r'Den kommer allt närmare 0: \(\lim\limits_{x\to\infty}\dfrac5x=0\).'))],
      r'\(\dfrac5x\) närmar sig 0.', 'Pröva x = 10, x = 1000 och x = 1 000 000.', r'Kvoten närmar sig 0',
      alt=[(r'Kvoten närmar sig 5', 'Täljaren är 5, men nämnaren växer. Pröva x = 1000.'),
           (r'Kvoten närmar sig 0', None),
           (r'Kvoten växer obegränsat', 'Nämnaren växer, inte täljaren. Då blir kvoten mindre.'),
           (r'Kvoten närmar sig 1', 'Kvoten blir 1 bara när x = 5. Sedan fortsätter den att minska.')],
      formaga=('begrepp',))

    # ================================================================== nivå 2
    nara(lim(lambda x: (x * x + 6 * x) / (x + 6), -6), -6)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to-6}\frac{x^2+6x}{x+6}\).'),
      [li(r'Insättning ger \(\dfrac00\). Bryt ut \(x\) i täljaren: \(x^2+6x=x(x+6)\)', mt(r'\frac{x(x+6)}{x+6}=x\quad(x\ne-6)')),
       li('Sätt in x = −6', mt(r'\lim_{x\to-6}x=-6'))],
      r'\(\displaystyle\lim_{x\to-6}\frac{x^2+6x}{x+6}=-6\)', 'Båda termerna i täljaren innehåller x. Bryt ut x och förkorta.', -6)

    nara(lim(lambda x: (4 * x * x - 36) / (x - 3), 3), 24)
    K(FB, 2, p(r'Beräkna \(\displaystyle\lim_{x\to3}\frac{4x^2-36}{x-3}\).'),
      [li(r'Insättning ger \(\dfrac00\). Bryt ut 4 och använd konjugatregeln: \(a^2-b^2=(a-b)(a+b)\)',
          mt(r'4x^2-36=4(x^2-9)=4(x-3)(x+3)')),
       li(r'Förkorta med \(x-3\)', mt(r'\frac{4(x-3)(x+3)}{x-3}=4(x+3)\quad(x\ne3)')),
       li('Sätt in x = 3', mt(r'\lim_{x\to3}4(x+3)=4\cdot6=24'))],
      r'\(\displaystyle\lim_{x\to3}\frac{4x^2-36}{x-3}=24\)', 'Bryt först ut 4 ur täljaren. Känner du igen x² − 9?', 24)

    nara((1e9 + 3) / 5e9, 0.2)
    K(FO, 2, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{x+3}{5x}\).'),
      [li(r'Dela upp bråket: \(\dfrac{a+b}{c}=\dfrac ac+\dfrac bc\)', mt(r'\frac{x+3}{5x}=\frac{x}{5x}+\frac{3}{5x}=\frac15+\frac{3}{5x}')),
       li(TILLX, mt(r'\lim_{x\to\infty}\left(0{,}2+\frac{3}{5x}\right)=0{,}2+0=0{,}2'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{x+3}{5x}=0{,}2\)', 'Dela upp bråket i två bråk. Vad blir x/(5x)?', 0.2)

    nara((7e9 + 4) / (4e9 - 1), 1.75)
    K(FO, 2, p(r'Beräkna \(\displaystyle\lim_{x\to\infty}\frac{7x+4}{4x-1}\).'),
      [li(OO, mt(r'\frac{7x+4}{4x-1}=\frac{7+\frac4x}{4-\frac1x}')),
       li('Gränsvärdet', mt(r'\lim_{x\to\infty}\frac{7+\frac4x}{4-\frac1x}=\frac{7+0}{4-0}=\frac74=1{,}75'))],
      r'\(\displaystyle\lim_{x\to\infty}\frac{7x+4}{4x-1}=1{,}75\)', 'Dividera täljare och nämnare med x. Vilka termer går mot 0?', 1.75)


bygg()
if __name__ == '__main__':
    G.main({1: 8, 2: 4})
