r"""Kvalitetslyft fas 5, Ma2c: potensfunktioner, första delen 2.243–2.358 (12 uppgifter, 2026-12-22).

Facit var korta stycken utan rubriker, eller steg med ⇒ och \quad, med ”alltså” och x som vanlig text. Svarsraden i
2.357 nämnde inte de procentsatser som rättas, och 2.358 kallade Alice för ”eleven”. Nu skriver rubrikerna ut det
som används: \(x=1\) ger \(a\) direkt, kvoten mellan två punkter tar bort \(a\), och om \(x\) multipliceras med
\(k\) multipliceras \(y\) med \(k^n\). Ledtrådarna i 2.351, 2.355, 2.356, 2.357 och 2.358 har fått \(x\) och
\(y\) i matematikläge. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensfunktioner-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensfunktioner'
SKALA = r'Om \(x\) multipliceras med \(k\) multipliceras \(y\) med \(k^n\)'
X1 = r'När \(x=1\) är \(1^n=1\), så \(y=a\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_243(g):
    return en(
        [li(SKALA, mt(r'C(4x)^{1{,}5}=4^{1{,}5}\cdot Cx^{1{,}5}')),
         li(r'Beräkna \(4^{1{,}5}=4^{3/2}\)', mt(r'4^{3/2}=\left(\sqrt{4}\right)^3'), mt(r'=2^3=8'))],
        r'\(y\) blir 8 gånger så stort.')


def u_2_277(g):
    return en(
        [li(X1, mt(r'a=4')),
         li(r'Punkten med \(x=2\) ger exponenten', mt(r'4\cdot2^n=16'), mt(r'2^n=4'), mt(r'n=2'))],
        r'\(n=2\) och funktionen är \(y=4x^2\).')


def u_2_346(g):
    return en(
        [li('Villkoren ger två ekvationer', mt(r'C\cdot2^a=12'), mt(r'C\cdot4^a=48')),
         li(r'Dela den andra med den första så att \(C\) försvinner', mt(r'\frac{4^a}{2^a}=\frac{48}{12}'),
            mt(r'2^a=4'), mt(r'a=2')),
         li(r'Sätt in \(a=2\) i den första ekvationen', mt(r'4C=12'), mt(r'C=3'))],
        r'\(f(x)=3x^2\)')


def u_2_347(g):
    a = [li(r'Punkten \((1,\ 5)\) ger \(C\): \(1^a=1\)', mt(r'5=C\cdot1^a'), mt(r'C=5')),
         li(r'Punkten \((4,\ 40)\) ger exponenten', mt(r'40=5\cdot4^a'), mt(r'4^a=8')),
         li(r'Skriv båda leden som potenser av 2', mt(r'(2^2)^a=2^3'), mt(r'2a=3'), mt(r'a=\frac{3}{2}'))]
    b = [li(r'Sätt in \(x=9\)', mt(r'f(9)=5\cdot9^{3/2}')),
         li(r'Exponenten \(\frac{3}{2}\): \(9^{3/2}=\left(\sqrt{9}\right)^3\)', mt(r'9^{3/2}=3^3=27'),
            mt(r'f(9)=5\cdot27=135'))]
    return delf(g, (a, r'\(f(x)=5x^{3/2}\).'), (b, r'\(f(9)=135\).'))


def u_2_351(g):
    return en(
        [li(r'Modellerna är lika: \(4x^{1{,}5}=x^2\)', p(r'Dela båda leden med \(x^{1{,}5}\), som inte är 0 för '
                                                          r'\(x\gt0\).'),
            mt(r'4=x^{0{,}5}=\sqrt{x}'), mt(r'x=4^2=16')),
         li(r'Störst exponent växer snabbast: \(x^2\) mot \(x^{1{,}5}\)',
            p(r'För \(x\gt16\) är \(\sqrt{x}\gt4\), så \(x^2=x^{1{,}5}\cdot\sqrt{x}\gt4x^{1{,}5}\).'))],
        r'De är lika vid \(x=16\). Därefter är \(g\) större.',
        ledtrad=r'Sätt modellerna lika och dividera med den lägsta potensen av \(x\).')


def u_2_352(g):
    return en(
        [li(r'Sätt in \(x=4\) i \(f(x)=3x^2\)', mt(r'f(4)=3\cdot4^2'), mt(r'=3\cdot16=48'),
            p(r'Bara 4 kvadreras, inte \(3\cdot4\).'))],
        '48')


def u_2_353(g):
    return en(
        [li('Punkterna ger två ekvationer', mt(r'12=a\cdot2^n'), mt(r'48=a\cdot4^n')),
         li(r'Dela den andra med den första: \(\frac{4^n}{2^n}=\left(\frac{4}{2}\right)^n\)', mt(r'4=2^n'), mt(r'n=2')),
         li(r'Sätt in \(n=2\) i den första ekvationen', mt(r'12=4a'), mt(r'a=3'))],
        r'\(y=3x^2\).')


def u_2_354(g):
    a = [li('De två punkterna ger varsin ekvation', mt(r'18=a\cdot2^n'), mt(r'288=a\cdot8^n')),
         li(r'Kvoten tar bort \(a\): \(\frac{a\cdot8^n}{a\cdot2^n}=\left(\frac{8}{2}\right)^n\)',
            mt(r'\frac{288}{18}=4^n'), mt(r'16=4^n'), mt(r'n=2')),
         li(r'Sätt in \(n=2\) i den första ekvationen', mt(r'18=a\cdot2^2=4a'), mt(r'a=\frac{18}{4}=4{,}5'))]
    b = [li(r'Sätt \(f(x)=72\)', mt(r'4{,}5x^2=72'), mt(r'x^2=\frac{72}{4{,}5}=16')),
         li(r'Kvadratrotsmetoden: \(x=\pm4\), och \(x\) ska vara positivt', mt(r'x=4'),
            mt(r'f(4)=4{,}5\cdot16=72'))]
    return delf(g, (a, r'\(f(x)=4{,}5x^2\).', r'Dividera funktionsvärdena så att faktorn \(a\) försvinner. Hur många '
                                                       r'gånger större är det ena \(x\)-värdet?'), (b, r'\(x=4\).',
                                                       r'Sätt modellens värde lika med 72. Isolera \(x^2\) och använd sedan att '
                                                       r'\(x\) ska vara positivt.'))


def u_2_355(g):
    return en(
        [li(r'\(x\) multipliceras med \(\frac{12}{4}=3\)', p(r'För en potensfunktion multipliceras \(y\) då med '
                                                              r'\(3^n\).')),
         li(r'\(y\) blir nio gånger så stort: \(3^n=9\)', mt(r'3^n=3^2'), mt(r'n=2'))],
        r'\(n=2\).',
        ledtrad=r'\(x\) multipliceras med 3. För en potensfunktion multipliceras \(y\) då med \(3^n\).')


def u_2_356(g):
    return en(
        [li(X1, mt(r'a=6')),
         li(r'\(x\) fördubblas från 1 till 2 och \(y\) fyrdubblas från 6 till 24', mt(r'2^n=4'), mt(r'n=2'))],
        r'\(y=6x^2\).',
        ledtrad=r'När \(x=1\) syns \(a\) direkt. Jämför sedan vad som händer med \(y\) när \(x\) fördubblas.')


def u_2_357(g):
    return en(
        [li(r'En ökning med 50 %: \(x\) multipliceras med 1,5', p(r'Arean \(x^2\) multipliceras med \(1{,}5^2\) och '
                                                                     r'volymen \(x^3\) med \(1{,}5^3\).')),
         li(r'Arean: \(1{,}5^2=2{,}25\)', p('Arean ökar med 125 %.')),
         li(r'Volymen: \(1{,}5^3=3{,}375\)', p('Volymen ökar med 237,5 %.'))],
        'Arean ökar med 125 % och volymen med 237,5 %. Volymen påverkas betydligt mer.',
        ledtrad=r'En ökning med 50 % betyder faktorn 1,5. Upphöj den till 2 för arean och till 3 för volymen.')


def u_2_358(g):
    return en(
        [li(r'Längderna fördubblas: \(Q\) multipliceras med \(2^n\)', mt(r'2^n=8'), mt(r'2^n=2^3'), mt(r'n=3')),
         li(r'Exponenten 3 hör till en volym', p('En area växer med kvadraten av längden, det vill säga med faktorn '
                                                 r'\(2^2=4\). Faktorn 8 är \(2^3\), som för en volym.'))],
        'Alices påstående är fel. Modellen har exponenten 3 och beter sig som en volym.',
        ledtrad=r'Om \(x\) fördubblas multipliceras \(Q\) med \(2^n\). Jämför med faktorn 8.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
