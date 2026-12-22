r"""Kvalitetslyft fas 5, Ma2c: samband_roter_koefficienter, andra delen 2.792–2.1035 (18 uppgifter, 2026-12-22).

Sex facit (2.792–2.797) var stycken utan steglista. 2.1033 och 2.1035 hade formelrader utan rubriker, och sex
facit (2.1028–2.1032, 2.1034) inledde med samma allmänna rubrik om både summa och produkt, också när bara den ena
behövs. Fyra facit (2.1024–2.1026, 2.1031) hade rubriken ”Multiplicera varje term …” ordagrant. Nu har varje steg en
rubrik för just den uppgiften, och bara det samband som används står i rubriken. Teckenresonemangen i 2.795 och
2.1035 står steg för steg. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-samband-b-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'samband_roter_koefficienter'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_792(g):
    return en(
        [li(r'Läs av nollställena: \(x_1=-1\) och \(x_2=4\)', p(r'Grafen skär \(x\)-axeln i de två punkterna.')),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=-1+4=3'), mt(r'p=-3')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=(-1)\cdot4=-4')),
         li(r'Kontroll: grafen skär \(y\)-axeln i \(q=-4\)', mt(r'(x+1)(x-4)=x^2-3x-4'))],
        r'\(p=-3\) och \(q=-4\).')


def u_2_793(g):
    return en(
        [li(r'Skärningen med \(y\)-axeln är \(q\)', p(r'När \(x=0\) är \(y=q\), så \(q=5\).')),
         li(r'Rötternas produkt är \(q\): \(1\cdot x_2=5\)', mt(r'x_2=5')),
         li(r'Kontroll: \((x-1)(x-5)=x^2-6x+5\)', p(r'Konstanttermen är 5, som i figuren.'))],
        r'\(x=5\).')


def u_2_794(g):
    return en(
        [li(r'Rötternas summa är \(-p\)', p(r'Här är \(p=-10\).'), mt(r'x_1+x_2=10')),
         li(r'Symmetrilinjen ligger i rötternas medelvärde', mt(r'x=\frac{x_1+x_2}{2}=\frac{10}{2}=5')),
         li(r'Kontroll: \(x^2-10x+21=(x-3)(x-7)\)', mt(r'\frac{3+7}{2}=5'))],
        r'\(x=5\).')


def u_2_795(g):
    return en(
        [li(r'Rötternas produkt \(q=10\) är positiv', p('Två tal med positiv produkt har samma tecken: båda positiva eller båda negativa.')),
         li(r'Rötternas summa \(-p=-7\) är negativ', p('Två positiva tal kan inte ha negativ summa, så båda rötterna är negativa.')),
         li(r'Kontroll: \(x^2+7x+10=(x+2)(x+5)\)', p(r'Rötterna är \(-2\) och \(-5\).'))],
        'Båda rötterna är negativa.')


def u_2_796(g):
    return en(
        [li(r'Den streckade parabelns nollställen är 2 och 4', p(r'Produkten av nollställena är \(q\).')),
         li(r'Rötternas produkt: \(q=2\cdot4\)', mt(r'q=8')),
         li(r'Samma \(p=-6\) ger samma summa och symmetrilinje', mt(r'2+4=6'), mt(r'1+5=6'),
            p(r'Båda parablerna har symmetrilinjen \(x=3\). Den streckade är bara förskjuten uppåt.'))],
        r'\(q=8\).')


def u_2_797(g):
    return en(
        [li(r'Rötternas summa är \(-p\): \(\sqrt3\) och \(-\sqrt3\) tar ut varandra',
            mt(r'(2+\sqrt3)+(2-\sqrt3)=4'), mt(r'p=-4')),
         li(r'Konjugatregeln: \((a+b)(a-b)=a^2-b^2\)', mt(r'(2+\sqrt3)(2-\sqrt3)=2^2-(\sqrt3)^2'), mt(r'=4-3=1')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=1'), p(r'Ekvationen är \(x^2-4x+1=0\).'))],
        r'\(p=-4\) och \(q=1\).')


def u_2_1024(g):
    return en(
        [li(r'Roten 2 ger faktorn \(x-2\) och roten 3 faktorn \(x-3\)', mt(r'(x-2)(x-3)=0')),
         li(r'Multiplicera ut \((x-2)(x-3)\)', mt(r'x^2-3x-2x+6=0'), mt(r'x^2-5x+6=0'))],
        r'\(x^2-5x+6=0\)')


def u_2_1025(g):
    return en(
        [li(r'Roten \(-1\) ger faktorn \(x+1\), eftersom \(x-(-1)=x+1\)', mt(r'(x+1)(x-4)=0')),
         li(r'Multiplicera ut och håll reda på tecknen', mt(r'x^2-4x+x-4=0'), mt(r'x^2-3x-4=0')),
         li(r'Kontroll: summan \(-1+4=3=-p\) och produkten \(-1\cdot4=-4=q\)', mt(r'p=-3'), mt(r'q=-4'))],
        r'\(x^2-3x-4=0\)')


def u_2_1026(g):
    return en(
        [li(r'Roten 0 ger faktorn \(x-0=x\)', mt(r'x(x-6)=0')),
         li(r'Multiplicera in \(x\) i parentesen', mt(r'x^2-6x=0'),
            p(r'Här är \(p=-6\) och \(q=0\). Konstanttermen saknas, eftersom produkten \(0\cdot6\) är 0.'))],
        r'\(x^2-6x=0\)')


def u_2_1027(g):
    return en(
        [li(r'En dubbelrot ger samma faktor två gånger', mt(r'(x-3)(x-3)=(x-3)^2=0')),
         li(r'Andra kvadreringsregeln: \((a-b)^2=a^2-2ab+b^2\)', mt(r'(x-3)^2=x^2-2\cdot3x+3^2'), mt(r'=x^2-6x+9'))],
        r'\(x^2-6x+9=0\)')


def u_2_1028(g):
    return en(
        [li(r'Rötternas produkt: \(x_1x_2=q\)', p(r'Ekvationen står på formen \(x^2+px+q=0\) med \(q=-10\).'), mt(r'x_1x_2=-10')),
         li(r'Kontroll: \(x^2+3x-10=(x+5)(x-2)\)', mt(r'(-5)\cdot2=-10'))],
        r'\(-10\)')


def u_2_1029(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p\)', p(r'Här är \(p=5\).'), mt(r'x_1+x_2=-5')),
         li('Rötterna behöver inte vara heltal', p(r'Pq-formeln ger \(x=-2{,}5\pm\sqrt{4{,}25}\). I summan tar termerna med rottecken ut varandra, och den blir \(-5\).'))],
        r'\(-5\)')


def u_2_1030(g):
    return en(
        [li(r'Konstanttermen är rötternas produkt: \(x_1x_2=q\)', mt(r'x_1x_2=24')),
         li(r'Kontroll med pq-formeln: \(x=5{,}5\pm\sqrt{30{,}25-24}\)', mt(r'x=5{,}5\pm2{,}5'), mt(r'3\cdot8=24'))],
        '24')


def u_2_1031(g):
    return en(
        [li(r'Rötterna \(-2\) och \(-5\) ger faktorerna \(x+2\) och \(x+5\)', mt(r'(x+2)(x+5)=0')),
         li(r'Multiplicera ut \((x+2)(x+5)\)', mt(r'x^2+5x+2x+10=0'), mt(r'x^2+7x+10=0')),
         li(r'Kontroll: summan \(-7=-p\) och produkten \(10=q\)', p(r'Två negativa rötter ger positiva \(p\) och \(q\).'))],
        r'\(x^2+7x+10=0\)')


def u_2_1032(g):
    return en(
        [li(r'Rötternas summa: \(x_1+x_2=-p\)', mt(r'x_1+x_2=-(-10)=10')),
         li(r'Lös ut den andra roten ur \(3+x_2=10\)', mt(r'x_2=10-3=7')),
         li(r'Kontroll: \(q=3\cdot7=21\)', mt(r'x^2-10x+21=(x-3)(x-7)'))],
        '7')


def u_2_1033(g):
    return en(
        [li(r'Läs av nollställena: \(-1\) och 3', p(r'Grafen skär \(x\)-axeln i de två punkterna.')),
         li(r'Rötternas summa är \(-p\)', mt(r'-p=-1+3=2'), mt(r'p=-2')),
         li(r'Rötternas produkt är \(q\)', mt(r'q=(-1)\cdot3=-3'), p(r'Grafen skär \(y\)-axeln i \(-3\), som stämmer.'))],
        r'\(p=-2\) och \(q=-3\)')


def u_2_1034(g):
    return en(
        [li(r'Nollställenas produkt är \(q\)', mt(r'q=1\cdot6=6')),
         li(r'Kontroll: grafen skär \(y\)-axeln i \(y=q\)', mt(r'(x-1)(x-6)=x^2-7x+6'), p(r'Konstanttermen är 6.'))],
        r'\(q=6\)')


def u_2_1035(g):
    return en(
        [li(r'Rötternas produkt: \(x_1x_2=q=-12\)', mt(r'x_1x_2=-12\lt0')),
         li('En negativ produkt kräver olika tecken', p('Två positiva eller två negativa tal har positiv produkt. Därför är en rot positiv och en negativ.')),
         li(r'Kontroll: \(x^2-4x-12=(x-6)(x+2)\)', p(r'Rötterna är 6 och \(-2\).'))],
        'En rot är positiv och en är negativ.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
