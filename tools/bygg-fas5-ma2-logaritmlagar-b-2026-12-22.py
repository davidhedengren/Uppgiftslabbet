r"""Kvalitetslyft fas 5, Ma2c: logaritmlagar, andra delen 2.616–2.641 (14 uppgifter, 2026-12-22).

De svåra uppgifterna på nivå 3–5 hade löptext utan rubriker, en ”Idé” i fetstil, ⇔ i långa rader och ”alltså”.
Andragradsekvationer löstes på tre olika sätt: faktorisering i 2.640, en kvadrat i 2.634 och kvadratkomplettering i
2.637. Alla tre använder nu pq-formeln. 2.636 och 2.637 hade \(x\), \(y\), \(u\) och \(v\) som vanlig text.

Nu har varje facit numrerade steg, och rubriken namnger lagen eller villkoret, till exempel ”Definitionsvillkor:
\(x\gt3\)”, ”Kvotlagen: \(\lg\frac{48}{k}-\lg\frac{k}{3}=\lg\frac{144}{k^2}\)” eller ”Ett tal med \(n\) siffror:
\(n-1\le\lg N\lt n\)”. Uppgifterna med flera delar utan delkort (2.616, 2.617, 2.621, 2.626) har delade facit.
I 2.638 och 2.639 stod ekvationen i uppgiftstexten som en
fristående formel som blev för bred på mobil. Nu står den i löptext, där den kan radbrytas. Övriga uppgiftstexter,
ledtrådarna och svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-logaritmlagar-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'logaritmlagar'


def u_2_616(g):
    a = [li(r'Skriv 5 med 10 och 2: \(5=\frac{10}{2}\)', mt(r'\lg5=\lg10-\lg2'), mt(r'=1-a')),
         li(r'\(15=3\cdot5\) och produktlagen', mt(r'\lg15=\lg3+\lg5'), mt(r'=b+1-a'))]
    b = [li(r'Dela upp talet: \(0{,}24=\frac{2^3\cdot3}{10^2}\)', mt(r'\lg0{,}24=3\lg2+\lg3-2\lg10'), mt(r'=3a+b-2')),
         li(r'Roten är exponenten \(\frac{1}{2}\): \(\lg\sqrt{c}=\frac{1}{2}\lg c\)', mt(r'\lg\sqrt{0{,}24}=\frac{3a+b-2}{2}'))]
    c = [li(r'Logaritmera: \(\lg2^x=x\lg2\)', mt(r'x\lg2=\lg45'), mt(r'x=\frac{\lg45}{a}')),
         li(r'\(45=3^2\cdot\frac{10}{2}\)', mt(r'\lg45=2b+1-a'), mt(r'x=\frac{1-a+2b}{a}')),
         li(r'Pröva med \(a\approx0{,}3010\) och \(b\approx0{,}4771\)', mt(r'x\approx5{,}49'),
            p(r'\(2^{5{,}49}\approx45\). Uttrycket i a) ger 1,1761, samma som \(\lg15\).'))]
    return delf(g, (a, r'\(1-a+b\).'), (b, r'\(\frac{3a+b-2}{2}\).'), (c, r'\(x=\frac{1-a+2b}{a}\).'))


def u_2_617(g):
    a = [li(r'Ett tal med \(n\) siffror: \(n-1\le\lg N\lt n\)',
            p(r'Antalet siffror är heltalsdelen av \(\lg N\) plus 1. Exempel: \(\lg500\approx2{,}70\) och 500 har 3 siffror.')),
         li(r'\(\lg2^{100}=100\lg2\)', mt(r'100\cdot0{,}3010\approx30{,}10'), mt(r'10^{30}\le2^{100}\lt10^{31}'),
            p(r'Talet har \(30+1=31\) siffror. Avrundningen i \(\lg2\) spelar ingen roll, eftersom 30,10 ligger långt från '
              'ett heltal.'))]
    b = [li(r'Skriv 5 som \(\frac{10}{2}\)', mt(r'\lg5=1-\lg2'), mt(r'\approx0{,}6990')),
         li(r'\(\lg5^{100}=100\lg5\)', mt(r'\approx69{,}90'), p(r'Talet har \(69+1=70\) siffror.')),
         li(r'Rimligt: \(2^{100}\cdot5^{100}=10^{100}\) har 101 siffror',
            p('Ett tal med 31 siffror gånger ett tal med 70 siffror har 100 eller 101 siffror.'))]
    c = [li(r'Para ihop 2:or och 5:or till 10:or: \(8^{40}=2^{120}\)', mt(r'8^{40}\cdot5^{117}=2^3\cdot2^{117}\cdot5^{117}'),
            mt(r'=8\cdot10^{117}')),
         li(r'En 8:a följd av 117 nollor', p(r'Talet har \(1+117=118\) siffror.'))]
    return delf(g, (a, '31.'), (b, '70.'), (c, '118.'))


def u_2_621(g):
    a = [li(r'Sätt \(f(x)=g(x)\) och multiplicera med \(2^x\)', mt(r'3\cdot2^x=48\cdot2^{-x}'), mt(r'3\cdot2^{2x}=48'),
            mt(r'2^{2x}=16=2^4'), mt(r'x=2')),
         li(r'\(y\)-koordinaten: \(f(2)\)', mt(r'f(2)=3\cdot2^2=12'))]
    b = [li(r'\(A\): \(3\cdot2^x=6\)', mt(r'2^x=2'), mt(r'x_A=1')),
         li(r'\(B\): \(48\cdot2^{-x}=6\)', mt(r'2^x=8'), mt(r'x_B=3'), mt(r'AB=3-1=2'))]
    c = [li(r'Lös samma ekvationer med \(k\) kvar', mt(r'2^{x_A}=\frac{k}{3}'), mt(r'x_A=\frac{\lg\frac{k}{3}}{\lg2}'),
            mt(r'2^{x_B}=\frac{48}{k}'), mt(r'x_B=\frac{\lg\frac{48}{k}}{\lg2}')),
         li(r'Kvotlagen: \(\lg\frac{48}{k}-\lg\frac{k}{3}=\lg\frac{144}{k^2}\)',
            p(r'\(k\lt12\), så \(A\) ligger till vänster om \(P\) och \(B\) till höger.'),
            mt(r'AB=x_B-x_A=\frac{\lg\frac{144}{k^2}}{\lg2}')),
         li(r'\(AB=5\) ger \(\lg\frac{144}{k^2}=5\lg2=\lg32\)', mt(r'\frac{144}{k^2}=32'), mt(r'k^2=4{,}5'),
            mt(r'k=\frac{3}{\sqrt2}=\frac{3\sqrt2}{2}\approx2{,}12'))]
    d = [li(r'I skärningspunkten är \(3\cdot2^x=15\)', mt(r'2^x=5')),
         li(r'Punkten ligger också på \(h\): \(c\cdot2^{-x}=15\)', mt(r'c=15\cdot2^x'), mt(r'=15\cdot5=75'))]
    return delf(g, (a, r'\((2,\,12)\).'), (b, '2.'), (c, r'\(k=\frac{3\sqrt2}{2}\approx2{,}12\).'), (d, r'\(c=75\).'))


def u_2_626(g):
    a = [li(r'\(n\) likadana källor: \(L_n=L_1+10\lg n\)', mt(r'L_n=10\lg\frac{nI}{I_0}'), mt(r'=10\lg n+10\lg\frac{I}{I_0}')),
         li(r'Lös \(72+10\lg n\ge80\)', mt(r'\lg n\ge0{,}8'), mt(r'n\ge10^{0{,}8}\approx6{,}31')),
         li('6 högtalare räcker inte, 7 gör det', mt(r'72+10\lg6\approx79{,}8'), mt(r'72+10\lg7\approx80{,}5'))]
    b = [li(r'Intensiteterna ur nivåerna: \(I=10^{L/10}I_0\)', mt(r'I_1=10^7I_0'), mt(r'I_2=10^{7{,}6}I_0')),
         li(r'Intensiteterna adderas, inte decibeln', mt(r'L=10\lg\left(10^7+10^{7{,}6}\right)'),
            mt(r'=70+10\lg\left(1+10^{0{,}6}\right)'), mt(r'\approx77{,}0'),
            p('Rimligt: den starkare maskinen dominerar, så nivån blir bara cirka 1 dB högre än 76 dB.'))]
    c = [li(r'\(k\) gånger längre bort ger intensiteten \(\frac{I}{k^2}\)', mt(r'10\lg\frac{I}{k^2I_0}=L-20\lg k')),
         li(r'Lös \(20\lg k=15\)', mt(r'\lg k=0{,}75'), mt(r'k=10^{0{,}75}\approx5{,}62'))]
    return delf(g, (a, '7 högtalare.'), (b, '77,0 dB.'), (c, '5,62 gånger längre bort.'))


def u_2_632(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt3\)', p(r'Båda logaritmerna kräver \(x+3\gt0\) och \(x-3\gt0\).')),
         li(r'Produktlagen och konjugatregeln', mt(r'\lg\big((x+3)(x-3)\big)=2'), mt(r'\lg(x^2-9)=2')),
         li(r'\(\lg(x^2-9)=2\) betyder \(x^2-9=100\)', mt(r'x^2=109'), mt(r'x=\pm\sqrt{109}')),
         li(r'\(x\gt3\) utesluter den negativa roten', mt(r'x=\sqrt{109}\approx10{,}4'))],
        r'\(x=\sqrt{109}\approx10{,}4\).')


def u_2_633(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt4\)', p(r'\(\lg(x-4)\) kräver \(x-4\gt0\).')),
         li(r'Konjugatregeln: \(x^2-16=(x-4)(x+4)\)', mt(r'\lg\big((x-4)(x+4)\big)-\lg(x-4)')),
         li(r'Kvotlagen: \(x-4\) förkortas bort', mt(r'=\lg(x+4)'), mt(r'\lg(x+4)=1')),
         li(r'\(\lg(x+4)=1\) betyder \(x+4=10\)', mt(r'x=6'), p(r'Det uppfyller \(x\gt4\).'))],
        r'\(x=6\).')


def u_2_634(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt1\)', p(r'\(\lg(x-1)\) kräver \(x-1\gt0\).')),
         li(r'Potens- och kvotlagen: \(\lg\frac{(x+1)^2}{x-1}=\lg8\)', mt(r'(x+1)^2=8(x-1)'), mt(r'x^2+2x+1=8x-8'),
            mt(r'x^2-6x+9=0')),
         li(r'pq-formeln med \(p=-6\) och \(q=9\)', mt(r'x=3\pm\sqrt{9-9}'), mt(r'x=3'),
            p(r'En enda lösning, och den uppfyller \(x\gt1\).'))],
        r'\(x=3\).')


def u_2_635(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt1\)', p('Alla tre logaritmerna måste vara definierade.')),
         li(r'Produkt- och potenslagen', mt(r'\lg\big((x-1)(x+1)\big)-\lg(x^2)=\lg\frac{3}{4}')),
         li(r'Konjugatregeln och kvotlagen', mt(r'\lg\frac{x^2-1}{x^2}=\lg\frac{3}{4}'), mt(r'\frac{x^2-1}{x^2}=\frac{3}{4}')),
         li(r'Multiplicera med \(4x^2\)', mt(r'4x^2-4=3x^2'), mt(r'x^2=4'), mt(r'x=\pm2'),
            p(r'Bara \(x=2\) uppfyller \(x\gt1\).'))],
        r'\(x=2\).')


def u_2_636(g):
    return enkel(
        [li(r'Produktlagen: \(\lg(xy)=2\)', mt(r'xy=10^2=100')),
         li(r'Kvotlagen: \(\lg\frac{x}{y}=\lg4\)', mt(r'\frac{x}{y}=4'), mt(r'x=4y')),
         li(r'Sätt in \(x=4y\) i \(xy=100\)', mt(r'4y^2=100'), mt(r'y^2=25'),
            p(r'\(y\gt0\), så \(y=5\). Då är \(x=4\cdot5=20\).')),
         li(r'Pröva: \(20\cdot5=100\) och \(\frac{20}{5}=4\)', p('Båda talen är positiva, så logaritmerna är definierade.'))],
        r'\(x=20\) och \(y=5\).')


def u_2_637(g):
    return enkel(
        [li(r'Sätt \(u=\lg x\) och \(v=\lg y\)', mt(r'u+v=2'), mt(r'u^2+v^2=5')),
         li(r'Sätt in \(v=2-u\)', mt(r'u^2+(2-u)^2=5'), mt(r'2u^2-4u-1=0'), mt(r'u^2-2u-\frac{1}{2}=0')),
         li(r'pq-formeln med \(p=-2\) och \(q=-\frac{1}{2}\)', mt(r'u=1\pm\sqrt{1+\frac{1}{2}}'), mt(r'=1\pm\frac{\sqrt6}{2}'),
            p(r'Eftersom \(v=2-u\) får \(v\) motsatt tecken framför roten.')),
         li(r'Tillbaka till \(x=10^u\) och \(y=10^v\)', mt(r'x=10^{1+\sqrt6/2}'), mt(r'y=10^{1-\sqrt6/2}'),
            p(r'Den andra lösningen fås genom att byta plats på \(x\) och \(y\). Båda är positiva, eftersom de är '
              'tiopotenser.')),
         li(r'Pröva med \(r=\frac{\sqrt6}{2}\), där \(r^2=\frac{3}{2}\)', mt(r'(1+r)+(1-r)=2'),
            mt(r'(1+r)^2+(1-r)^2=2+2r^2'), mt(r'=2+3=5'))],
        r'\((x,y)=(10^{1+\sqrt6/2},\,10^{1-\sqrt6/2})\) eller paret i omvänd ordning.')


def u_2_638(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt2\)', p(r'\(\lg(x-2)\) kräver \(x\gt2\), och då är också \(x+2\) och \(x-1\) positiva.')),
         li(r'Vänsterledet med produktlagen', mt(r'\lg\big((x+2)(x-2)\big)=\lg(x^2-4)')),
         li(r'Högerledet med potens- och kvotlagen', mt(r'\lg\big((x-1)^2\big)-\lg2=\lg\frac{(x-1)^2}{2}')),
         li(r'Sätt argumenten lika och multiplicera med 2', mt(r'2x^2-8=x^2-2x+1'), mt(r'x^2+2x-9=0')),
         li(r'pq-formeln med \(p=2\) och \(q=-9\)', mt(r'x=-1\pm\sqrt{1+9}'), mt(r'=-1\pm\sqrt{10}'),
            p(r'\(-1-\sqrt{10}\) är negativt. \(-1+\sqrt{10}\approx2{,}16\) uppfyller \(x\gt2\).'))],
        r'\(x=-1+\sqrt{10}\).',
        t=g['t'].replace(r'<p>Lös ekvationen</p><p>\[\lg(x+2)+\lg(x-2)=2\lg(x-1)-\lg2.\]</p>',
                         r'<p>Lös ekvationen \(\lg(x+2)+\lg(x-2)=2\lg(x-1)-\lg2\).</p>'))


def u_2_639(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt3\)', p(r'\(\lg(x-3)\) kräver \(x\gt3\), och då är de andra argumenten positiva.')),
         li(r'Produktlagen på båda leden', p('Vänsterledet blir'), mt(r'\lg\big((x+1)(x-1)\big)=\lg(x^2-1)'),
            p('och högerledet'), mt(r'\lg\big((3x+1)(x-3)\big)'), mt(r'=\lg(3x^2-8x-3)')),
         li(r'Sätt argumenten lika: \(x^2-1=3x^2-8x-3\)', mt(r'2x^2-8x-2=0'), mt(r'x^2-4x-1=0')),
         li(r'pq-formeln med \(p=-4\) och \(q=-1\)', mt(r'x=2\pm\sqrt{4+1}'), mt(r'=2\pm\sqrt5'),
            p(r'\(2-\sqrt5\) är negativt. \(2+\sqrt5\approx4{,}24\) uppfyller \(x\gt3\).'))],
        r'\(x=2+\sqrt5\).',
        t=g['t'].replace(r'<p>Lös ekvationen</p><p>\[\lg(x+1)+\lg(x-1)=\lg(3x+1)+\lg(x-3).\]</p>',
                         r'<p>Lös ekvationen \(\lg(x+1)+\lg(x-1)=\lg(3x+1)+\lg(x-3)\).</p>'))


def u_2_640(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt1\)', p(r'Både \(x\) och \(x-1\) måste vara positiva.')),
         li(r'Produktlagen: \(\lg\big(x(x-1)\big)=\lg12\)', mt(r'x(x-1)=12'), mt(r'x^2-x-12=0')),
         li(r'pq-formeln med \(p=-1\) och \(q=-12\)', mt(r'x=0{,}5\pm\sqrt{0{,}25+12}'), mt(r'=0{,}5\pm3{,}5'),
            mt(r'x=4'), p('eller'), mt(r'x=-3')),
         li(r'\(x\gt1\) utesluter \(-3\)', p(r'Pröva: \(\lg4+\lg3=\lg12\).'))],
        r'\(x=4\).')


def u_2_641(g):
    return enkel(
        [li(r'Definitionsvillkor: \(x\gt1\)', p(r'\(\lg(x-1)\) kräver \(x-1\gt0\).')),
         li(r'Kvotlagen: \(\lg\frac{2x}{x-1}=\lg3\)', mt(r'\frac{2x}{x-1}=3')),
         li(r'Multiplicera med \(x-1\)', mt(r'2x=3x-3'), mt(r'x=3'), p(r'Det uppfyller \(x\gt1\).'))],
        r'\(x=3\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
