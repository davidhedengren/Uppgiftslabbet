r"""Kvalitetslyft fas 5, Ma2c: rotekvationer, fjärde delen 2.1850–2.1869 (20 uppgifter, 2026-12-22). Området klart.

Samma mallrubrik ”Kvadrera båda leden: \(\sqrt{A}=B\ \Rightarrow\ A=B^2\)” stod i nästan varje facit. Räkningarna
låg i aligned-block med flera led i samma ruta, och prövningen saknades i tio av de enklare uppgifterna. Nu har
varje facit egna steg för att isolera roten, kvadrera, lösa och pröva med siffror. Rubrikerna beskriver steget i
just den uppgiften. 2.1866 löses med kvadratrotsmetoden, 2.1865 och 2.1867 med variabelbyte. Kraven i
`ma2-rotekvationer-2026-12-09` står kvar: minst en rubrik med formel och ”pq-formeln” i 2.1860, 2.1867 och 2.1869.
Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-rotekvationer-d-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'rotekvationer'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1850(g):
    return en(
        [li(r'Addera 2 så att \(\sqrt{4x+9}\) står ensam', mt(r'\sqrt{4x+9}=9')),
         li('Kvadrera båda leden', mt(r'4x+9=81'), mt(r'4x=72'), mt(r'x=18')),
         li(r'Pröva: \(\sqrt{4\cdot18+9}-2=\sqrt{81}-2=7\)', p('Lösningen stämmer.'))],
        r'\(x=18\)')


def u_2_1851(g):
    return en(
        [li(r'Dela med 4 så att \(\sqrt{x+3}\) står ensam', mt(r'\sqrt{x+3}=5')),
         li(r'Kvadrera: \(x+3=25\)', mt(r'x=22')),
         li(r'Pröva: \(4\sqrt{22+3}=4\cdot5=20\)', p('Lösningen stämmer.'))],
        r'\(x=22\)')


def u_2_1852(g):
    return en(
        [li(r'Kvadrera båda leden: \(x^2+7=16\)', mt(r'x^2=9')),
         li(r'Kvadratrotsmetoden: \(x=\pm3\)', p(r'Både 3 och \(-3\) har kvadraten 9.')),
         li(r'Pröva: \(\sqrt{(\pm3)^2+7}=\sqrt{16}=4\)', p('Båda rötterna stämmer.'))],
        r'\(x=-3\) eller \(x=3\)')


def u_2_1853(g):
    return en(
        [li(r'Addera \(\sqrt{x+1}\) och subtrahera 4 i båda leden', mt(r'10-4=\sqrt{x+1}'), mt(r'\sqrt{x+1}=6')),
         li(r'Kvadrera: \(x+1=36\)', mt(r'x=35')),
         li(r'Pröva: \(10-\sqrt{36}=10-6=4\)', p('Lösningen stämmer.'))],
        r'\(x=35\)')


def u_2_1854(g):
    return en(
        [li(r'Kvadrera båda leden: \(\frac{x}{3}=4^2\)', mt(r'\frac{x}{3}=16')),
         li('Multiplicera med 3', mt(r'x=48')),
         li(r'Pröva: \(\sqrt{\frac{48}{3}}=\sqrt{16}=4\)', p('Lösningen stämmer.'))],
        r'\(x=48\)')


def u_2_1855(g):
    return en(
        [li(r'Sätt in \(v=90\) i \(v=\sqrt{150s}\)', mt(r'\sqrt{150s}=90')),
         li(r'Kvadrera: \(90^2=8\,100\)', mt(r'150s=8\,100')),
         li('Dela med 150', mt(r's=54'), p(r'Kontroll: \(\sqrt{150\cdot54}=\sqrt{8\,100}=90\).'))],
        'Bromsspåret är 54 m.')


def u_2_1856(g):
    return en(
        [li(r'Kvadrera båda leden: \(\left(2\sqrt{x}\right)^2=4x\)', mt(r'x+45=4x')),
         li(r'Lös ut \(x\)', mt(r'45=3x'), mt(r'x=15')),
         li(r'Pröva: båda leden blir \(\sqrt{60}\)', mt(r'\sqrt{15+45}=\sqrt{60}'), mt(r'2\sqrt{15}=\sqrt{4\cdot15}=\sqrt{60}'))],
        r'\(x=15\)')


def u_2_1857(g):
    return en(
        [li(r'Kvadrera båda leden: \(0{,}5^2=0{,}25\)', mt(r'x-3=0{,}25')),
         li('Addera 3', mt(r'x=3{,}25')),
         li(r'Pröva: \(\sqrt{3{,}25-3}=\sqrt{0{,}25}=0{,}5\)', p('Lösningen stämmer.'))],
        r'\(x=3{,}25\)')


def u_2_1858(g):
    return en(
        [li(r'Sätt in \(d=10\) i \(d=\sqrt{2A}\)', mt(r'\sqrt{2A}=10')),
         li(r'Kvadrera: \(2A=100\)', mt(r'A=50')),
         li(r'Kontroll: \(\sqrt{2\cdot50}=\sqrt{100}=10\)', p('Arean stämmer med diagonalen.'))],
        'Arean är 50 cm².')


def u_2_1859(g):
    return en(
        [li(r'Samla rötterna: \(2\sqrt{x+4}-\sqrt{x+4}=\sqrt{x+4}\)', mt(r'\sqrt{x+4}=6')),
         li(r'Kvadrera: \(x+4=36\)', mt(r'x=32')),
         li(r'Pröva: \(2\cdot6=6+6\)', p(r'Med \(x=32\) är \(\sqrt{36}=6\), och båda leden blir 12.'))],
        r'\(x=32\)')


def u_2_1860(g):
    return en(
        [li(r'Kvadrera båda leden: \(4x+21=x^2\)', mt(r'x^2-4x-21=0'),
            p('Ekvationen står på normalform och kan lösas med pq-formeln.')),
         li(PQR, p(r'Här är \(p=-4\) och \(q=-21\).'), mt(r'x=2\pm\sqrt{4+21}'), mt(r'x=2\pm5')),
         li(r'Pröva \(x=7\) och \(x=-3\)', mt(r'x=7\colon\ \sqrt{49}=7'), mt(r'x=-3\colon\ \sqrt{9}=3\ne-3'),
            p(r'En kvadratrot är aldrig negativ, så \(x=-3\) är en falsk rot.'))],
        r'\(x=7\)')


def u_2_1861(g):
    return en(
        [li(r'Subtrahera 1 så att roten står ensam', mt(r'\sqrt{12x+1}=x-1')),
         li(r'Kvadrera: \((x-1)^2=x^2-2x+1\)', mt(r'12x+1=x^2-2x+1'), mt(r'x^2-14x=0')),
         li(r'Bryt ut \(x\): \(x(x-14)=0\)', p(r'Nollproduktmetoden ger \(x=0\) eller \(x=14\).')),
         li(r'Pröva \(x=14\) och \(x=0\)', mt(r'x=14\colon\ \sqrt{169}+1=14'), mt(r'x=0\colon\ \sqrt{1}+1=2\ne0'),
            p(r'\(x=0\) är en falsk rot.'))],
        r'\(x=14\)')


def u_2_1862(g):
    return en(
        [li(r'Kvadrera högerledet med kvadreringsregeln: \(\left(\sqrt{x}+1\right)^2=x+2\sqrt{x}+1\)',
            mt(r'x+1=x+2\sqrt{x}+1')),
         li(r'\(x+1\) finns i båda leden och tar ut varandra', mt(r'2\sqrt{x}=0'), mt(r'x=0')),
         li(r'Pröva: \(\sqrt{0+1}=1\) och \(\sqrt{0}+1=1\)', p('Lösningen stämmer.'))],
        r'\(x=0\)')


def u_2_1863(g):
    return en(
        [li(r'Från 25 m: \(d=3{,}6\sqrt{25}\)', mt(r'd=3{,}6\cdot5=18'), p('Dubbelt så långt är 36 km.')),
         li(r'Ekvationen \(3{,}6\sqrt{h}=36\)', mt(r'\sqrt{h}=10')),
         li(r'Kvadrera: \(h=10^2=100\)', p(r'Kontroll: \(3{,}6\sqrt{100}=36\).'))],
        'Man måste stå på 100 m höjd.')


def u_2_1864(g):
    return en(
        [li(r'Sätt in \(x=6\): \(\sqrt{6+a}=6-1\)', mt(r'\sqrt{6+a}=5')),
         li(r'Kvadrera: \(6+a=25\)', mt(r'a=19')),
         li(r'Med \(a=19\) ger kvadreringen också roten \(x=-3\)', mt(r'x+19=x^2-2x+1'), mt(r'x^2-3x-18=0'),
            mt(r'(x-6)(x+3)=0'),
            p(r'\(\sqrt{-3+19}=4\), men högerledet är \(-4\). Roten \(x=-3\) är falsk, så \(x=6\) är den enda lösningen.'))],
        r'\(a=19\)')


def u_2_1865(g):
    return en(
        [li(r'Isolera \(\sqrt{2x+3}\) och kvadrera', mt(r'\sqrt{2x+3}=1+\sqrt{x+1}'), mt(r'2x+3=1+2\sqrt{x+1}+x+1')),
         li(r'Samla så att \(\sqrt{x+1}\) står ensam', mt(r'x+1=2\sqrt{x+1}')),
         li(r'Byt variabel: \(u=\sqrt{x+1}\ge0\), så \(u^2=x+1\)', mt(r'u^2=2u'), mt(r'u(u-2)=0'),
            p(r'\(u=0\) eller \(u=2\).')),
         li(r'Tillbaka till \(x\): \(x+1=u^2\)', mt(r'x=-1'), mt(r'x=3')),
         li('Pröva båda rötterna', mt(r'x=-1\colon\ \sqrt{1}-\sqrt{0}=1'), mt(r'x=3\colon\ \sqrt{9}-\sqrt{4}=1'),
            p('Båda stämmer.'))],
        r'\(x=-1\) eller \(x=3\)')


def u_2_1866(g):
    return en(
        [li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'\sqrt{(x-6)^2+(0-8)^2}=10')),
         li('Kvadrera båda leden', mt(r'(x-6)^2+64=100'), mt(r'(x-6)^2=36')),
         li(r'Kvadratrotsmetoden: \(x-6=\pm6\)', mt(r'x=12'), mt(r'x=0'),
            p(r'Kontroll: \(\sqrt{36+64}=10\) för båda punkterna.'))],
        r'\(x=0\) eller \(x=12\)')


def u_2_1867(g):
    return en(
        [li(r'Byt variabel: \(t=\sqrt{x}\ge0\), så \(x=t^2\)', mt(r't^2-5t+6=0'),
            p(r'Ekvationen i \(t\) löses med pq-formeln.')),
         li(r'Pq-formeln med \(t\) som obekant, \(p=-5\) och \(q=6\)', mt(r't=2{,}5\pm\sqrt{6{,}25-6}'),
            mt(r't=2{,}5\pm0{,}5'), p(r'\(t=3\) eller \(t=2\). Båda är positiva.')),
         li(r'Tillbaka till \(x=t^2\)', mt(r'x=9'), mt(r'x=4')),
         li('Pröva båda rötterna', mt(r'9-5\cdot3+6=0'), mt(r'4-5\cdot2+6=0'))],
        r'\(x=4\) eller \(x=9\)')


def u_2_1868(g):
    return en(
        [li(r'Isolera \(\sqrt{x+13}\) och kvadrera', mt(r'\sqrt{x+13}=13-\sqrt{x}'), mt(r'x+13=169-26\sqrt{x}+x')),
         li(r'\(x\) tar ut varandra; få \(\sqrt{x}\) ensam', mt(r'26\sqrt{x}=156'), mt(r'\sqrt{x}=6')),
         li(r'Kvadrera: \(x=36\)', mt(r'\sqrt{49}+\sqrt{36}=7+6=13'), p('Lösningen stämmer.'))],
        r'\(x=36\)')


def u_2_1869(g):
    return en(
        [li(r'Kvadrera vänsterledet med kvadreringsregeln', mt(r'x+3+2\sqrt{(x+3)(2x-1)}'), mt(r'+2x-1=7x+2')),
         li('Få roten ensam och dela med 2', mt(r'2\sqrt{(x+3)(2x-1)}=4x'), mt(r'\sqrt{2x^2+5x-3}=2x')),
         li(r'Kvadrera igen och dela med \(-2\)', mt(r'2x^2+5x-3=4x^2'), mt(r'x^2-2{,}5x+1{,}5=0'),
            p('Normalformen löses med pq-formeln.')),
         li(PQR, p(r'Här är \(p=-2{,}5\) och \(q=1{,}5\).'), mt(r'x=1{,}25\pm\sqrt{1{,}5625-1{,}5}'),
            mt(r'x=1{,}25\pm0{,}25')),
         li(r'Pröva \(x=1\) och \(x=1{,}5\)', mt(r'x=1\colon\ \sqrt{4}+\sqrt{1}=3=\sqrt{9}'),
            mt(r'x=1{,}5\colon\ \sqrt{4{,}5}+\sqrt{2}\approx3{,}54'), mt(r'\sqrt{12{,}5}\approx3{,}54'),
            p('Båda rötterna stämmer.'))],
        r'\(x=1\) eller \(x=1{,}5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
