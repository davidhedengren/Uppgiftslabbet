r"""Kvalitetslyft fas 5, Ma2c: exponentialekvationer, andra delen 2.378–2.622 (16 uppgifter, 2026-12-22).

Samma mönster som i första delen:
- Potensen isoleras och logaritmeras, och rubriken visar \(\lg a^x=x\lg a\).
- Uppgifterna på nivå 1–2 med heltalssvar skriver båda leden som potenser med samma bas, utan ⇒-kedja.
- Ekvationerna med potenser i båda leden (2.440, 2.508, 2.510 och 2.622 b) samlar potenserna till en kvot
  \(\left(\frac{a}{b}\right)^x\).
- Kaffeuppgiften 2.622 har ett delat facit utan ”Idé” och ⇔. GeoGebra står som sista steg. De två modellerna
  står på var sin rad i uppgiftstexten, eftersom raden med \qquad blev för bred på mobil.
- Ledtrådarna i 2.379 och 2.441 talade om ”digitalt verktyg”, ”med avseende på x” och avrundning. Nu säger de
  vad man gör först.

Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-exponentialekvationer-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, har, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'exponentialekvationer'


def logsteg(bas, hl, x='x'):
    return li(rf'Logaritmera: \(\lg{bas}^{x}={x}\lg{bas}\)', mt(rf'{x}\lg{bas}=\lg{hl}'),
              mt(rf'{x}=\frac{{\lg{hl}}}{{\lg{bas}}}'))


def sammabas(ekv, tal, bas, exp, svar):
    """Nivå 1: skriv högerledet som en potens med samma bas."""
    return [li(rf'Skriv {tal} som en potens med basen {bas}: \({tal}={bas}^{exp}\)', mt(ekv), mt(rf'{bas}^x={bas}^{exp}')),
            li(r'Samma bas ger samma exponent', mt(rf'x={svar}'))]


def u_2_378(g):
    return enkel(
        [li('Dela båda leden med 3', mt(r'1{,}4^x=\frac{20}{3}')),
         logsteg(r'1{,}4', r'\frac{20}{3}'),
         li('Räkna ut kvoten', mt(r'x\approx5{,}64'), p(r'Pröva: \(3\cdot1{,}4^{5{,}64}\approx20\).'))],
        r'\(x\approx5{,}64\).')


def u_2_379(g):
    return enkel(
        [li('Dela båda leden med 250', mt(r'1{,}08^x=\frac{400}{250}'), mt(r'1{,}08^x=1{,}6')),
         logsteg(r'1{,}08', r'1{,}6'),
         li('Räkna ut kvoten', mt(r'x\approx6{,}11')),
         li('Samma lösning i GeoGebra', p(r'Skriv <code>NLös(250*1.08^x=400)</code> i CAS-fönstret.'))],
        r'\(x\approx6{,}1\)',
        ledtrad=r'Dela båda leden med 250 och logaritmera, eller lös ekvationen i GeoGebra.')


def u_2_440(g):
    return enkel(
        [li(r'Skriv om båda leden: \(2^{x-1}=\frac{2^x}{2}\) och \(3^{x+1}=3\cdot3^x\)',
            mt(r'\frac{5}{2}\cdot2^x=3\cdot3^x')),
         li(r'Dela med \(3\cdot2^x\): potenserna blir en kvot', mt(r'\frac{5}{6}=\frac{3^x}{2^x}'),
            mt(r'\left(\frac{3}{2}\right)^x=\frac{5}{6}')),
         li(r'Logaritmera: \(\lg\left(\frac{3}{2}\right)^x=x\lg\frac{3}{2}\)', mt(r'x\lg\frac{3}{2}=\lg\frac{5}{6}'),
            mt(r'x=\frac{\lg(5/6)}{\lg(3/2)}\approx-0{,}45')),
         li(r'\(\left(\frac{3}{2}\right)^x\) är växande: högst en lösning',
            p(r'Basen \(\frac{3}{2}\) är större än 1, så funktionen växer hela tiden. Den antar värdet \(\frac{5}{6}\) '
              r'högst en gång, och omskrivningarna ändrar inte vilka \(x\) som löser ekvationen.'))],
        r'\(x=\frac{\lg(5/6)}{\lg(3/2)}\), och det är den enda lösningen.')


def u_2_441(g):
    return enkel(
        [li('Dela båda leden med 250', mt(r'0{,}85^t=\frac{100}{250}'), mt(r'0{,}85^t=0{,}4')),
         logsteg(r'0{,}85', r'0{,}4', 't'),
         li('Båda logaritmerna är negativa, så kvoten är positiv', mt(r't\approx5{,}64')),
         li('Samma lösning i GeoGebra', p(r'Skriv <code>NLös(250*0.85^t=100)</code> i CAS-fönstret.'))],
        r'\(t\approx5{,}6\).',
        ledtrad=r'Dela båda leden med 250 så att potensen står ensam. Logaritmera sedan, eller lös ekvationen i GeoGebra.')


def u_2_442(g):
    return enkel(
        [li(r'Kvadrera \(a^u=2\)', mt(r'a^{2u}=(a^u)^2'), mt(r'=2^2=4'),
            p(r'Så \(x=2u\) är en lösning till \(a^x=4\).')),
         li(r'Ekvationen \(a^x=4\) har bara en lösning',
            p(r'Funktionen \(a^x\) är växande om \(a\gt1\) och avtagande om \(0\lt a\lt1\). Den antar därför värdet 4 '
              'högst en gång.'))],
        r'Lösningen är \(x=2u\).')


def u_2_443(g):
    return enkel(
        [li('Dela båda leden med 3', mt(r'1{,}2^x=3')),
         logsteg(r'1{,}2', '3'),
         li('Räkna ut kvoten', mt(r'x\approx6{,}03'))],
        r'\(x\approx6{,}0\).')


def u_2_508(g):
    return enkel(
        [li(r'Dela med \(5\cdot1{,}1^x\): potenserna blir en kvot', mt(r'\frac{1{,}4^x}{1{,}1^x}=\frac{12}{5}'),
            mt(r'\left(\frac{14}{11}\right)^x=2{,}4')),
         li(r'Logaritmera: \(\lg\left(\frac{14}{11}\right)^x=x\lg\frac{14}{11}\)', mt(r'x=\frac{\lg2{,}4}{\lg(14/11)}'),
            mt(r'x\approx3{,}63'))],
        r'\(x\approx3{,}63\).')


def u_2_509(g):
    return enkel(
        [li('Dela båda leden med 5', mt(r'2^x=8')),
         li(r'Skriv 8 som en tvåpotens: \(8=2^3\)', mt(r'2^x=2^3'), mt(r'x=3'))],
        r'\(x=3\)')


def u_2_510(g):
    return enkel(
        [li(r'Gränsen: \(A(t)=B(t)\)', mt(r'180\cdot1{,}05^t=120\cdot1{,}09^t')),
         li(r'Dela med \(120\cdot1{,}05^t\): potenserna blir en kvot', mt(r'\frac{180}{120}=\frac{1{,}09^t}{1{,}05^t}'),
            mt(r'\left(\frac{1{,}09}{1{,}05}\right)^t=1{,}5')),
         li(r'Logaritmera: \(t\lg\frac{1{,}09}{1{,}05}=\lg1{,}5\)', mt(r't=\frac{\lg1{,}5}{\lg(1{,}09/1{,}05)}'),
            mt(r't\approx10{,}8')),
         li(r'Pröva hela år: \(t=10\) och \(t=11\)', mt(r'A(10)\approx293'), mt(r'B(10)\approx284'),
            mt(r'A(11)\approx308'), mt(r'B(11)\approx310'),
            p(r'B växer snabbare (\(1{,}09\gt1{,}05\)), så efter skärningen är \(B(t)\gt A(t)\) hela tiden.'))],
        'Efter 11 år.')


def u_2_542(g):
    return enkel(sammabas(r'2^x=32', 32, 2, 5, 5), r'\(x=5\)')


def u_2_552(g):
    return enkel(
        [li('Dela båda leden med 5', mt(r'3^x=27')),
         li(r'Skriv 27 som en tre-potens: \(27=3^3\)', mt(r'3^x=3^3'), mt(r'x=3'))],
        r'\(x=3\)')


def u_2_576(g):
    return enkel(sammabas(r'2^x=8', 8, 2, 3, 3), r'\(x=3\)')


def u_2_586(g):
    return enkel(
        [li(r'Dubbla 2 tills du når 32: \(2\cdot2\cdot2\cdot2\cdot2=32\)', mt(r'32=2^5'), mt(r'2^x=2^5')),
         li(r'Samma bas ger samma exponent', mt(r'x=5'))],
        r'\(x=5\)')


def u_2_588(g):
    return enkel(sammabas(r'10^x=1\,000', r'1\,000', 10, 3, 3), r'\(x=3\)')


def u_2_611(g):
    return enkel(sammabas(r'3^x=27', 27, 3, 3, 3), r'\(x=3\)')


def u_2_622(g):
    a = [li(r'Sätt \(T_A(t)=60\) och dra bort rumstemperaturen', mt(r'20+60\cdot0{,}95^t=60'), mt(r'60\cdot0{,}95^t=40'),
            mt(r'0{,}95^t=\frac{2}{3}')),
         li(r'Logaritmera: \(t\lg0{,}95=\lg\frac{2}{3}\)', mt(r't=\frac{\lg(2/3)}{\lg0{,}95}'), mt(r't\approx7{,}90'),
            p(r'Båda logaritmerna är negativa, så \(t\) blir positivt.'))]
    b = [li(r'Samma temperatur: \(T_A(t)=T_B(t)\)', mt(r'60\cdot0{,}95^t=75\cdot0{,}88^t')),
         li(r'Dela med \(60\cdot0{,}88^t\): potenserna blir en kvot', mt(r'\left(\frac{0{,}95}{0{,}88}\right)^t=\frac{75}{60}'),
            mt(r'\left(\frac{0{,}95}{0{,}88}\right)^t=1{,}25')),
         li(r'Logaritmera: \(t\lg\frac{0{,}95}{0{,}88}=\lg1{,}25\)', mt(r't=\frac{\lg1{,}25}{\lg(0{,}95/0{,}88)}'),
            mt(r't\approx2{,}915')),
         li(r'Temperaturen: \(T_A(2{,}915)\)', mt(r'20+60\cdot0{,}95^{2{,}915}\approx71{,}7'),
            p(r'\(T_B(2{,}915)\) ger samma värde. Efter den tiden är kopp A varmast, eftersom \(0{,}95\) är närmare 1.'))]
    c = [li(r'Kopp B: \(T_B(t)=60\)', mt(r'75\cdot0{,}88^t=40'), mt(r'0{,}88^t=\frac{8}{15}'),
            mt(r't=\frac{\lg(8/15)}{\lg0{,}88}'), mt(r't\approx4{,}92')),
         li(r'Skillnaden i väntetid: \(7{,}90-4{,}92\)', mt(r'7{,}90-4{,}92\approx2{,}99'),
            p('Kopp B ska hällas upp cirka 3,0 minuter efter kopp A.')),
         li(r'I GeoGebra: kurvorna och linjen \(y=60\)',
            p('Skärning mellan varje kurva och linjen ger tiderna i a) och c). Skärningen mellan kurvorna ger b).'))]
    gammal = r'<p>\[T_A(t)=20+60\cdot0{,}95^t\qquad\text{och}\qquad T_B(t)=20+75\cdot0{,}88^t.\]</p>'
    har(g, gammal)
    ny = r'<p>\[T_A(t)=20+60\cdot0{,}95^t\]</p><p>och</p><p>\[T_B(t)=20+75\cdot0{,}88^t.\]</p>'
    ut = delf(g, (a, '7,9 min.'), (b, '2,9 min, 72 °C.'), (c, '3,0 min.'))
    ut['t'] = g['t'].replace(gammal, ny)
    return ut


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
