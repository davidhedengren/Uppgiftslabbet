r"""Kvalitetslyft fas 5, Ma2c: potensfunktioner, andra delen 2.462–2.1182 (15 uppgifter, 2026-12-22).

Facit var stycken eller steg med ⇒ och \quad, med x, y, k och s som vanlig text i rubriker och ledtrådar, ”alltså” och
allmänna rubriker som ”Sätt in x-värdet i funktionsuttrycket”. A-uppgifterna 2.737 och 2.758 hade hela lösningen i
en lång rad. Nu skriver rubrikerna ut det som används: \(x=1\) ger \(a\), kvoten mellan två punkter tar bort \(a\),
och \((kx)^n=k^n x^n\). Ledtrådar utan matematikläge har fått det, utom de som testet ma2-potensfunktioner
(2026-12-09) redan godkänt. Uppgiftstexterna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-potensfunktioner-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'potensfunktioner'
X1 = r'När \(x=1\) är \(1^n=1\), så \(y=a\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_462(g):
    a = [li(X1, mt(r'5=a\cdot1^n'), mt(r'a=5')),
         li(r'\(x\) fördubblas från 1 till 2: \(5\cdot2^n=20\)', mt(r'2^n=4'), mt(r'n=2')),
         li(r'Pröva punkten \((4,\ 80)\)', mt(r'5\cdot4^2=80'), p('Även den tredje punkten följer modellen.'))]
    b = [li(r'Sätt in \(x=8\) i \(y=5x^2\)', mt(r'y=5\cdot8^2'), mt(r'=5\cdot64=320'))]
    return delf(g, (a, r'\(y=5x^2\).', r'Punkten med \(x=1\) ger faktorn framför potensen. Jämför sedan vad som '
                                         r'händer med \(y\) när \(x\) fördubblas.'),
                (b, r'Tabellvärdet ska vara \(320\).', r'Sätt in \(x=8\) i modellen och beräkna kvadraten först.'))


def u_2_463(g):
    a = [li(r'Kvoten mellan massorna tar bort \(C\)', mt(r'\frac{144}{18}=\frac{C\cdot4^a}{C\cdot2^a}'),
            mt(r'8=\left(\frac{4}{2}\right)^a=2^a')),
         li(r'\(8=2^3\)', mt(r'a=3'))]
    b = [li(r'Sätt in \(s=2\) och \(m=18\)', mt(r'18=C\cdot2^3=8C'), mt(r'C=\frac{18}{8}=2{,}25'))]
    c = [li(r'Sätt \(m(s)=80\)', mt(r'2{,}25s^3=80'), mt(r's^3=\frac{80}{2{,}25}')),
         li(r'Udda exponent: \(s=\sqrt[3]{\frac{80}{2{,}25}}\)', mt(r's\approx3{,}2883'))]
    return delf(g, (a, r'\(a=3\).', r'Dividera massorna med varandra. Då försvinner konstanten \(C\), och bara '
                                     'skalförhållandet och exponenten återstår.'),
                (b, r'\(C=2{,}25\).'),
                (c, r'\(s\approx3{,}29\).', r'Sätt massan lika med 80 och isolera \(s^3\). Vilken rot behövs för att '
                                             r'få \(s\)?'))


def u_2_464(g):
    a = [li(r'Sätt in \(x=2\) i \(f(x)=2{,}5x^3\)', mt(r'f(2)=2{,}5\cdot2^3'), mt(r'=2{,}5\cdot8=20'))]
    b = [li(r'Fördubbla \(x\): \((2x)^3=2^3\cdot x^3\)', mt(r'f(2x)=2{,}5\cdot(2x)^3'), mt(r'=2{,}5\cdot8x^3'),
            mt(r'=8\cdot f(x)'), p(r'Koefficienten 2,5 påverkar inte faktorn.'))]
    return delf(g, (a, r'\(f(2)=20\).'),
                (b, r'Funktionsvärdet multipliceras med \(8\).', r'Jämför \(f(x)\) och \(f(2x)\). Hur påverkas en '
                                                                   'tredje potens av att talet fördubblas?'))


def u_2_465(g):
    return en(
        [li('Punkterna ger två ekvationer', mt(r'24=a\cdot2^n'), mt(r'216=a\cdot6^n')),
         li(r'Dela den andra med den första: \(\frac{6^n}{2^n}=\left(\frac{6}{2}\right)^n\)', mt(r'\frac{216}{24}=3^n'),
            mt(r'9=3^n'), mt(r'n=2')),
         li(r'Sätt in \(n=2\) i den första ekvationen', mt(r'24=4a'), mt(r'a=6'))],
        r'\(a=6\) och \(n=2\).',
        ledtrad=r'Dividera ekvationerna för de två punkterna. Då försvinner konstanten \(a\).')


def u_2_518(g):
    return en(
        [li('Punkterna ger två ekvationer', mt(r'12=a\cdot3^n'), mt(r'48=a\cdot6^n')),
         li(r'Dela den andra med den första: \(\frac{6^n}{3^n}=2^n\)', mt(r'4=2^n'), mt(r'n=2')),
         li(r'Sätt in \(n=2\) i den första ekvationen', mt(r'12=9a'), mt(r'a=\frac{4}{3}'))],
        r'\(y=\frac43x^2\).')


def u_2_573(g):
    return en([li(r'Sätt in \(x=3\) i \(f(x)=2x^3\)', mt(r'f(3)=2\cdot3^3'), mt(r'=2\cdot27=54'))], '54')


def u_2_606(g):
    return en([li(r'Sätt in \(x=4\) i \(y=3x^2\)', mt(r'y=3\cdot4^2'), mt(r'=3\cdot16=48'))], '48')


def u_2_737(g):
    a = [li(r'Dela kattens puls med musens så att \(k\) försvinner', mt(r'\frac{f_{\text{katt}}}{f_{\text{mus}}}=\left(\frac{4\,000}{25}\right)^{-0{,}25}'),
            mt(r'=160^{-0{,}25}\approx0{,}2812'), p(r'Kattens massa är \(4{,}0\text{ kg}=4\,000\text{ g}\), samma enhet som musens.')),
         li('Kattens vilopuls', mt(r'f_{\text{katt}}\approx600\cdot0{,}2812'), mt(r'\approx169'))]
    b = [li(r'Halva pulsen: \(\left(\frac{m}{m_{\text{mus}}}\right)^{-0{,}25}=\frac{1}{2}\)',
            p(r'Upphöj båda leden till \(-4\), eftersom \((-0{,}25)\cdot(-4)=1\).'),
            mt(r'\frac{m}{m_{\text{mus}}}=\left(\frac{1}{2}\right)^{-4}'), mt(r'=2^4=16'))]
    return delf(g, (a, 'Cirka 169 slag/min.'), (b, '16 gånger tyngre.'))


def u_2_758(g):
    a = [li(r'Dela hästens ämnesomsättning med kattens så att \(c\) försvinner',
            mt(r'\frac{P_{\text{häst}}}{P_{\text{katt}}}=\frac{c\cdot500^{0{,}75}}{c\cdot4^{0{,}75}}'),
            mt(r'=\left(\frac{500}{4}\right)^{0{,}75}=125^{0{,}75}'), mt(r'\approx37{,}4'))]
    b = [li(r'Per kilogram: \(\frac{P}{m}=c\cdot m^{0{,}75-1}=c\cdot m^{-0{,}25}\)',
            mt(r'\frac{c\cdot4^{-0{,}25}}{c\cdot500^{-0{,}25}}=\left(\frac{500}{4}\right)^{0{,}25}'),
            mt(r'=125^{0{,}25}\approx3{,}34'),
            p('Små djur har en mycket högre ämnesomsättning per kilogram än stora djur.'))]
    return delf(g, (a, 'Cirka 37,4 gånger.'), (b, 'Cirka 3,34 gånger.'))


def u_2_1171(g):
    return en([li(r'Sätt in \(x=3\): kvadrera först, multiplicera sedan med 5', mt(r'f(3)=5\cdot3^2'),
                  mt(r'=5\cdot9=45'))], '45')


def u_2_1173(g):
    return en(
        [li(r'En potensfunktion har formen \(y=ax^n\)',
            p(r'Variabeln \(x\) står i basen, och exponenten är ett konstant tal. Det stämmer för \(y=4x^3\).'))],
        r'\(y=4x^3\)')


def u_2_1175(g):
    return en(
        [li(r'Sätt \(f(x)=50\)', mt(r'2x^2=50'), mt(r'x^2=25')),
         li(r'Kvadratrotsmetoden: \(x=\pm5\), och \(x\gt0\)', mt(r'x=5'))],
        r'\(x=5\)')


def u_2_1179(g):
    return en(
        [li(X1, mt(r'a=0{,}5')),
         li(r'Sätt in \(x=2\) och lös ut \(n\)', mt(r'0{,}5\cdot2^n=4'), mt(r'2^n=8'), mt(r'n=3')),
         li(r'Pröva \(x=3\) i \(y=0{,}5x^3\)', mt(r'0{,}5\cdot3^3=13{,}5'))],
        r'\(a=0{,}5\), \(n=3\)',
        ledtrad=r'Vad är \(y\) när \(x=1\)? Jämför sedan \(x=1\) och \(x=2\).')


def u_2_1180(g):
    return en(
        [li(r'Dela sträckan efter 5 s med sträckan efter 2 s: konstanten 4,9 försvinner och kvar blir \(\frac{5^2}{2^2}\)', mt(r'\frac{4{,}9\cdot5^2}{4{,}9\cdot2^2}=\frac{25}{4}'),
            mt(r'=6{,}25'))],
        '6,25 gånger')


def u_2_1182(g):
    return en(
        [li(r'Dela de två punkternas ekvationer så att \(a\) försvinner', mt(r'\frac{a\cdot4^n}{a\cdot2^n}=\frac{192}{24}'),
            mt(r'2^n=8'), mt(r'n=3')),
         li(r'Sätt in \(n=3\) och punkten \((2,\ 24)\)', mt(r'24=a\cdot2^3'), mt(r'a=3'))],
        r'\(a=3\), \(n=3\)',
        ledtrad=r'Dela den ena ekvationen med den andra så försvinner \(a\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
