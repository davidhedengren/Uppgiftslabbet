r"""Kvalitetslyft fas 5, Ma2c: andragradsekvationer_tillampningar, tredje delen 2.1073–2.1084 (12 uppgifter, 2026-12-22).

Åtta facit var nakna formelrader utan rubriker, och ”förkastas” stod i en parentes på samma rad som roten. De
övriga hade ⇒ och \quad i en enda rad. Nu står modellen, lösningen och prövningen av roten i egna steg.
Metoderna varierar: kvadratrotsmetoden (2.1073, 2.1075, 2.1077, 2.1084), kvadratkomplettering (2.1074),
nollproduktmetoden (2.1080, 2.1083) och pq-formeln (2.1076, 2.1078, 2.1081, 2.1082). Ledtrådarna skriver
matematik i matematikläge. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-tillampningar-c-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsekvationer_tillampningar'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1073(g):
    return en(
        [li(r'Kvadratens area: \(x^2=81\)', p(r'Kalla sidan \(x\) m.')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{81}=\pm9\)',
            p(r'En sida kan inte vara negativ, så \(x=9\). Kontroll: \(9\cdot9=81\).'))],
        '9 m', ledtrad=r'Kalla sidan \(x\). Vilket positivt tal har kvadraten 81?')


def u_2_1074(g):
    return en(
        [li(r'Rektangelns area: \(x(x+2)=63\)', mt(r'x^2+2x=63')),
         li(r'Kvadratkomplettering: lägg till \(1\) i båda leden', mt(r'x^2+2x+1=64'), mt(r'(x+1)^2=64')),
         li(r'Två fall: \(x+1=8\) eller \(x+1=-8\)', mt(r'x=7'), mt(r'x=-9'),
            p(r'\(x=-9\) ger negativa sidor. Med \(x=7\) är sidorna 7 cm och 9 cm, och \(7\cdot9=63\).'))],
        r'\(x=7\)')


def u_2_1075(g):
    return en(
        [li(r'Kalla talet \(x\): \(x^2=81\)', p('Både ett positivt och ett negativt tal har positiv kvadrat.')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{81}\)', mt(r'x=\pm9'), mt(r'(-9)^2=81'))],
        r'\(9\) eller \(-9\)', ledtrad=r'Kalla talet \(x\) och lös \(x^2=81\). Både ett positivt och ett negativt tal ger positiv kvadrat.')


def u_2_1076(g):
    return en(
        [li(r'Talet \(x\) och talet plus 3: \(x(x+3)=40\)', mt(r'x^2+3x-40=0')),
         li(PQR, p(r'Här är \(p=3\) och \(q=-40\).'), mt(r'x=-1{,}5\pm\sqrt{2{,}25+40}'), mt(r'x=-1{,}5\pm6{,}5')),
         li(r'Båda rötterna fungerar, även \(x=-8\)',
            p(r'Talet behöver inte vara positivt: \((-8)\cdot(-5)=40\) och \(5\cdot8=40\).'))],
        r'5 eller \(-8\)', ledtrad=r'Kalla talet \(x\). Det andra talet är \(x+3\).')


def u_2_1077(g):
    return en(
        [li(r'Cirkelns area: \(A=\pi r^2\)', mt(r'\pi r^2=36\pi')),
         li(r'Dela båda leden med \(\pi\)', mt(r'r^2=36')),
         li(r'Kvadratrotsmetoden: \(r=\pm6\)', p(r'En radie är positiv, så \(r=6\).'))],
        '6 cm', ledtrad=r'Arean är \(\pi r^2\). Dela båda leden med \(\pi\).')


def u_2_1078(g):
    return en(
        [li(r'Pythagoras sats: \(x^2+(x+1)^2=29^2\)', mt(r'x^2+x^2+2x+1=841'), mt(r'2x^2+2x-840=0')),
         li(r'Dela med 2 så att \(x^2\) får koefficienten 1', mt(r'x^2+x-420=0')),
         li(PQR, p(r'Här är \(p=1\) och \(q=-420\).'), mt(r'x=-0{,}5\pm\sqrt{0{,}25+420}'),
            mt(r'x=-0{,}5\pm20{,}5')),
         li(r'Två fall: \(x=20\) och \(x=-21\)',
            p(r'En katet kan inte vara negativ. Kontroll: \(20^2+21^2=400+441=841=29^2\).'))],
        r'\(x=20\)', ledtrad=r'Pythagoras sats ger \(x^2+(x+1)^2=29^2\). Förenkla till en andragradsekvation.')


def u_2_1079(g):
    return en(
        [li(r'Summan 10: det andra talet är \(10-x\)', p(r'Talen ska tillsammans bli 10, så det andra är \(10-x\).')),
         li(r'Produkten 21: \(x(10-x)=21\)',
            p(r'Ekvationen \(x(10-x)=21\) har lösningarna 3 och 7. De har summan 10 och produkten 21.'))],
        r'\(x(10-x)=21\)', ledtrad=r'Det ena talet är \(x\). Hur skriver du det andra med hjälp av summan 10?')


def u_2_1080(g):
    return en(
        [li(r'Halva omkretsen: sidorna är \(x\) och \(10-x\)', mt(r'x(10-x)=24'), mt(r'x^2-10x+24=0')),
         li(r'Faktorisera: två tal med summan \(-10\) och produkten \(24\)', mt(r'(x-4)(x-6)=0')),
         li(r'Nollproduktmetoden: \(x=4\) eller \(x=6\)',
            p(r'Båda rötterna ger samma rektangel. Kontroll: \(4\cdot6=24\) och \(2\cdot(4+6)=20\).'))],
        '4 cm och 6 cm', ledtrad=r'Halva omkretsen är 10 cm. Kalla den ena sidan \(x\).')


def u_2_1081(g):
    return en(
        [li(r'Kvadraten minus tre gånger talet: \(x^2-3x=10\)', mt(r'x^2-3x-10=0')),
         li(PQR, p(r'Här är \(p=-3\) och \(q=-10\).'), mt(r'x=1{,}5\pm\sqrt{2{,}25+10}'), mt(r'x=1{,}5\pm3{,}5')),
         li(r'Båda rötterna stämmer', mt(r'5^2-3\cdot5=10'), mt(r'(-2)^2-3\cdot(-2)=4+6=10'))],
        r'5 eller \(-2\)', ledtrad=r'Kalla talet \(x\). ”Kvadraten av talet” är \(x^2\) och ”tre gånger talet” är \(3x\).')


def u_2_1082(g):
    return en(
        [li(r'Nya altanen: \(x\) m bred och \(x+2\) m lång', mt(r'x(x+2)=120'), mt(r'x^2+2x-120=0')),
         li(PQR, p(r'Här är \(p=2\) och \(q=-120\).'), mt(r'x=-1\pm\sqrt{1+120}'), mt(r'x=-1\pm11')),
         li(r'Två fall: \(x=10\) och \(x=-12\)',
            p(r'En sida kan inte vara negativ. Kontroll: \(10\cdot12=120\).'))],
        '10 m', ledtrad=r'Kalla den ursprungliga sidan \(x\). Den nya altanen är \(x\) m bred och \(x+2\) m lång.')


def u_2_1083(g):
    return en(
        [li(r'Heltal i följd: \(x\) och \(x+1\)', mt(r'x(x+1)=56'), mt(r'x^2+x-56=0')),
         li(r'Faktorisera: två tal med summan \(1\) och produkten \(-56\)', mt(r'(x+8)(x-7)=0')),
         li(r'Nollproduktmetoden: \(x=7\) eller \(x=-8\)',
            p(r'En sida kan inte vara negativ. Sidorna är 7 cm och 8 cm, och \(7\cdot8=56\).'))],
        '7 cm och 8 cm', ledtrad=r'Kalla den kortare sidan \(x\). Den längre är \(x+1\).')


def u_2_1084(g):
    return en(
        [li(r'Kvadratens area: \(x^2=2{,}25\)', p(r'Kalla sidan \(x\) m.')),
         li(r'Kvadratrotsmetoden: \(x=\pm\sqrt{2{,}25}=\pm1{,}5\)',
            p(r'En sida är positiv, så \(x=1{,}5\). Kontroll: \(1{,}5\cdot1{,}5=2{,}25\).'))],
        '1,5 m', ledtrad=r'Kalla sidan \(x\). Lös \(x^2=2{,}25\). Sidan måste vara positiv.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
