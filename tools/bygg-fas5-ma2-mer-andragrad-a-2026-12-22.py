r"""Kvalitetslyft fas 5, Ma2c: mer_om_andragradsekvationer, första delen 2.30–2.486 (13 uppgifter, 2026-12-22).

Nio facit (2.30, 2.103, 2.131, 2.153, 2.159, 2.168, 2.246, 2.450, 2.486) var lösa stycken utan rubriker, och flera
slutade innan värdet räknats ut: 2.103 visade två kvadrater men aldrig \(a\), 2.159 aldrig \(a=12\). 2.164 och 2.485
hade aligned-block med ⇒. Fyra uppgifter om exakt en lösning hade nästan samma facit; nu används tre vägar:
kvadratregeln (2.103), pq-formelns rotuttryck (2.131, 2.246, 2.450) och kvadratkomplettering (2.168, 2.486).
2.62 och 2.451 har samma faktorpar men olika kontroll. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-mer-andragrad-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'mer_om_andragradsekvationer'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def u_2_30(g):
    return en(
        [li(r'Roten 2 passar för alla \(a\)', mt(r'2^2-(a+2)\cdot2+2a'), mt(r'=4-2a-4+2a=0'),
            p(r'Därför är \(x-2\) en faktor.')),
         li(r'Faktorisera: \(x^2-(a+2)x+2a=(x-2)(x-a)\)', mt(r'(x-2)(x-a)'), mt(r'=x^2-ax-2x+2a'), mt(r'=x^2-(a+2)x+2a')),
         li(r'Rötterna är 2 och \(a\)', p(r'Båda rötterna är heltal precis när \(a\) är ett heltal.')),
         li(r'Två olika rötter kräver \(a\ne2\)', p(r'Om \(a=2\) blir ekvationen \((x-2)^2=0\), som bara har roten 2.'))],
        r'Alla heltal \(a\neq2\).')


def u_2_62(g):
    return en(
        [li(r'Rötterna \(r\) och \(s\) ger \(x^2+kx+12=(x-r)(x-s)\)', mt(r'(x-r)(x-s)'), mt(r'=x^2-(r+s)x+rs'),
            p(r'Då är \(rs=12\) och \(k=-(r+s)\).')),
         li('Positiva heltalspar med produkten 12', p('1 och 12, 2 och 6, 3 och 4.')),
         li(r'Varje par ger \(k=-(r+s)\)', *rader(r'k=-(1+12)=-13', r'k=-(2+6)=-8', r'k=-(3+4)=-7')),
         li(r'Kontroll med \(k=-7\)', mt(r'x^2-7x+12=(x-3)(x-4)'))],
        r'\(k=-13\), \(k=-8\) eller \(k=-7\).')


def u_2_103(g):
    return en(
        [li(r'En enda lösning: vänsterledet är en kvadrat \((x+c)^2=x^2+2cx+c^2\)',
            p(r'Konstanttermen 16 ger \(c^2=16\), alltså \(c=4\) eller \(c=-4\).')),
         li(r'Koefficienten framför \(x\) är \(a=2c\)', mt(r'(x+4)^2=x^2+8x+16'), mt(r'(x-4)^2=x^2-8x+16')),
         li(r'Jämför med \(x^2+ax+16\)', p(r'Det ger \(a=8\) eller \(a=-8\). Lösningen är då \(x=-4\) respektive \(x=4\).'))],
        r'\(a=8\) eller \(a=-8\).')


def u_2_131(g):
    return en(
        [li(r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-9}\)',
            p('Det blir en enda lösning när talet under rottecknet är 0.')),
         li(r'Lös \(\left(\frac{p}{2}\right)^2-9=0\)', *rader(r'\left(\frac{p}{2}\right)^2=9', r'\frac{p}{2}=\pm3', r'p=\pm6')),
         li(r'Kontroll: \(p=6\) ger en kvadrat', mt(r'x^2+6x+9=(x+3)^2'), p(r'\(p=-6\) ger på samma sätt \((x-3)^2\).'))],
        r'\(p=6\) eller \(p=-6\).')


def u_2_153(g):
    return en(
        [li(r'Faktorisera: \(x^2-(a+2)x+2a=(x-2)(x-a)\)', mt(r'(x-2)(x-a)'), mt(r'=x^2-ax-2x+2a'), mt(r'=x^2-(a+2)x+2a')),
         li(r'Rötterna är 2 och \(a\)', p('Roten 2 är redan positiv.')),
         li(r'Villkoren: \(a\gt0\) för positiv rot och \(a\ne2\) för olika rötter',
            p(r'Med \(a=2\) blir båda rötterna 2.'))],
        r'\(a\gt0\) och \(a\ne2\).')


def u_2_159(g):
    return en(
        [li(r'Rötterna 3 och 4 ger faktorerna \(x-3\) och \(x-4\)', mt(r'(x-3)(x-4)'), mt(r'=x^2-4x-3x+12'), mt(r'=x^2-7x+12')),
         li(r'Jämför med \(x^2-7x+a\)', mt(r'a=12')),
         li(r'Kontroll med \(x=3\)', mt(r'9-21+12=0'))],
        r'\(a=12\).')


def u_2_164(g):
    return en(
        [li(r'Låt rötterna vara \(r_1\lt r_2\)', mt(r'r_2-r_1=5'), mt(r'r_1r_2=36')),
         li(r'Kvadreringsreglerna: \((r_1+r_2)^2=(r_2-r_1)^2+4r_1r_2\)', mt(r'(r_1+r_2)^2=5^2+4\cdot36'),
            mt(r'=25+144=169'), mt(r'r_1+r_2=\pm13')),
         li(r'Rötter och koefficienter: \(p=-(r_1+r_2)\) och \(q=r_1r_2\)', p(r'\(q=36\) i båda fallen.')),
         li(r'Summan 13: rötterna 4 och 9', mt(r'r_2=\frac{13+5}{2}=9'), mt(r'r_1=9-5=4'), p(r'Då är \(p=-13\).')),
         li(r'Summan \(-13\): rötterna \(-9\) och \(-4\)', mt(r'r_2=\frac{-13+5}{2}=-4'), mt(r'r_1=-4-5=-9'),
            p(r'Då är \(p=13\).'))],
        r'\(p=-13\) eller \(p=13\), och \(q=36\).')


def u_2_168(g):
    return en(
        [li(r'Kvadratkomplettera: \((x-3)^2=x^2-6x+9\)', mt(r'x^2-6x+a=(x-3)^2-9+a')),
         li(r'Ekvationen blir \((x-3)^2=9-a\)', p(r'En kvadrat är 0 för ett enda \(x\), men ett positivt tal för två.')),
         li(r'En lösning när \(9-a=0\)', mt(r'a=9'), p(r'Då är \((x-3)^2=0\), med den enda lösningen \(x=3\).'))],
        r'\(a=9\).')


def u_2_246(g):
    return en(
        [li(r'Pq-formeln med \(p=-6\) och \(q=k\)', mt(r'x=3\pm\sqrt{9-k}')),
         li('En enda lösning när talet under rottecknet är 0', mt(r'9-k=0'), mt(r'k=9')),
         li(r'Lösningen är \(-\frac{p}{2}\)', mt(r'x=3\pm\sqrt0=3'), p(r'Kontroll: \(x^2-6x+9=(x-3)^2\).'))],
        r'\(k=9\) och lösningen är \(x=3\).')


def u_2_450(g):
    return en(
        [li(r'Pq-formeln med \(p=a\) och \(q=25\)', mt(r'x=-\frac{a}{2}\pm\sqrt{\left(\frac{a}{2}\right)^2-25}')),
         li('En enda lösning när talet under rottecknet är 0', *rader(r'\frac{a^2}{4}-25=0', r'a^2=100', r'a=\pm10')),
         li(r'Kontroll med \(a=-10\)', mt(r'x^2-10x+25=(x-5)^2'))],
        r'\(a=10\) eller \(a=-10\).')


def u_2_451(g):
    return en(
        [li(r'Rötterna \(r\) och \(s\) ger \(x^2-kx+12=(x-r)(x-s)\)', mt(r'(x-r)(x-s)'), mt(r'=x^2-(r+s)x+rs'),
            p(r'Då är \(rs=12\) och \(k=r+s\).')),
         li('Positiva heltalspar med produkten 12', p('1 och 12, 2 och 6, 3 och 4.')),
         li(r'Varje par ger \(k=r+s\)', *rader(r'k=1+12=13', r'k=2+6=8', r'k=3+4=7')),
         li(r'Kontroll med pq-formeln för \(k=8\)', mt(r'x^2-8x+12=0'), mt(r'x=4\pm\sqrt{16-12}=4\pm2'),
            p(r'Rötterna 6 och 2 är positiva heltal.'))],
        r'\(k=7\), \(k=8\) eller \(k=13\).')


def u_2_485(g):
    return en(
        [li(r'Sätt \(u=x^2\), så att \(x^4=u^2\)', mt(r'u^2-13u+36=0')),
         li(r'Pq-formeln: \(u=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', p(r'Här är \(p=-13\) och \(q=36\).')),
         li(r'Sätt in p och q: \(-\frac{p}{2}=6{,}5\)', mt(r'u=6{,}5\pm\sqrt{42{,}25-36}'), mt(r'u=6{,}5\pm\sqrt{6{,}25}'),
            mt(r'u=6{,}5\pm2{,}5'), p(r'Det ger \(u=9\) eller \(u=4\).')),
         li(r'Tillbaka till \(x\): \(x^2=9\) eller \(x^2=4\)', p(r'Båda värdena är positiva och ger två \(x\) var.'),
            mt(r'x=\pm3'), mt(r'x=\pm2')),
         li(r'Kontroll med \(x=2\)', mt(r'2^4-13\cdot2^2+36'), mt(r'=16-52+36=0'))],
        r'\(x=-3\), \(x=-2\), \(x=2\) eller \(x=3\).')


def u_2_486(g):
    return en(
        [li(r'Kvadratkomplettera: \((x+3)^2=x^2+6x+9\)', mt(r'x^2+6x+k=(x+3)^2-9+k')),
         li(r'Ekvationen blir \((x+3)^2=9-k\)', p('Den har exakt en lösning när högerledet är 0.')),
         li(r'Lös \(9-k=0\)', mt(r'k=9'), p(r'Då är \((x+3)^2=0\), med den enda lösningen \(x=-3\).'))],
        r'\(k=9\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
