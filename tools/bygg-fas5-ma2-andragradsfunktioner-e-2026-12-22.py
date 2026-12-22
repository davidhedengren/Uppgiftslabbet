r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner, femte delen 2.1662–2.1677 (14 av 16 kort ändrade, 2026-12-22).

Korten från påfyllnaden 2026-12-09 har steg, men de flesta hade ⇒-kedjor med flera led på samma rad, aligned-block
med pq-räkningen och mallrubriker som ”Kontroll”, ”Svar”, ”Utveckla” och ”Skärningspunkterna”. Nu har de en räkning
per rad, och varje kontroll säger i rubriken vad som kontrolleras. 2.1666 och 2.1667 var redan bra och är orörda. I figuren till 2.1663
täckte etiketten (5, 0) axelns x; den står nu till vänster om punkten.
Ledtrådarna och svaren är oförändrade. Därmed är hela området omskrivet.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktioner-e-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
FAKT = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'


def byt(text, gammal, ny):
    assert text.count(gammal) == 1, gammal
    return text.replace(gammal, ny)


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_1662(g):
    return en(
        [li(FAKT, mt(r'f(x)=a(x-1)(x-9)')),
         li(r'Bestäm \(a\) med \(f(0)=18\)', mt(r'a\cdot(-1)\cdot(-9)=18'), mt(r'9a=18'), mt(r'a=2')),
         li(r'Beräkna \(f(5)\)', mt(r'f(5)=2\cdot4\cdot(-4)'), mt(r'=-32'))],
        r'\(f(5)=-32\)')


def u_2_1663(g):
    return en(
        [li(r'Grafen går genom \((0,\ 5)\)', mt(r'f(0)=a\cdot(0+1)(0-5)'), mt(r'=-5a')),
         li(r'Lös \(-5a=5\)', mt(r'a=-1')),
         li(r'Kontroll: \(a\lt0\) ger en nedåtvänd parabel', p('Det stämmer med figuren.'))],
        r'\(a=-1\)',
        t=byt(g['t'], '<text x="313.0" y="209.5" fill="#b25c17" font-family="Arial,sans-serif" font-size="14" '
                      'text-anchor="start"', '<text x="296.0" y="209.5" fill="#b25c17" font-family="Arial,sans-serif" '
                                             'font-size="14" text-anchor="end"'))


def u_2_1664(g):
    return en(
        [li(r'Ett nollställe ger \(f(2)=0\)', mt(r'2^2-6\cdot2+c=0'), mt(r'4-12+c=0')),
         li(r'Lös ut \(c\)', mt(r'c=8')),
         li(r'Kontroll: \(x^2-6x+8=(x-2)(x-4)\)', p(r'Faktorn \((x-2)\) ger nollstället 2.'))],
        r'\(c=8\)')


def u_2_1665(g):
    return en(
        [li(r'Sätt in \(x=2\) och \(f(x)=-13\)', mt(r'k\cdot2^2+3=-13'), mt(r'4k+3=-13')),
         li(r'Lös ut \(k\)', mt(r'4k=-16'), mt(r'k=-4'))],
        r'\(k=-4\)')


def u_2_1668(g):
    return en(
        [li(r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)', mt(r'x=\frac{2+6}{2}=4')),
         li(r'Största värdet är \(f(4)=8\)', mt(r'a\cdot2\cdot(-2)=8'), mt(r'-4a=8'), mt(r'a=-2')),
         li(r'Beräkna \(f(0)\)', mt(r'f(0)=-2\cdot(-2)\cdot(-6)'), mt(r'=-24'))],
        r'\(a=-2\) och \(f(0)=-24\).')


def u_2_1669(g):
    return en(
        [li(r'Skärningspunkterna har samma \(y\)-värde: \(f(x)=g(x)\)', mt(r'x^2-2x-3=x+1'), mt(r'x^2-3x-4=0')),
         li(PQR, p(r'Här är \(p=-3\) och \(q=-4\).'), mt(r'x=1{,}5\pm\sqrt{2{,}25+4}'), mt(r'x=1{,}5\pm2{,}5')),
         li(r'Skärningspunkterna med \(g(x)=x+1\)', mt(r'g(-1)=0'), mt(r'g(4)=5'),
            p(r'Punkterna är \((-1,\ 0)\) och \((4,\ 5)\).'))],
        r'\(x=-1\) och \(x=4\).')


def u_2_1670(g):
    return en(
        [li(PQR, p(r'I \(x^2-8x+c=0\) är \(p=-8\) och \(q=c\).'), mt(r'x=4\pm\sqrt{16-c}')),
         li('Inga nollställen när talet under roten är negativt', mt(r'16-c\lt0'), mt(r'c\gt16')),
         li(r'Gränsfallet \(c=16\)', p(r'Då är \(f(x)=(x-4)^2\), som har nollstället \(x=4\). Därför ingår inte 16.'))],
        r'\(c\gt16\)')


def u_2_1671(g):
    return en(
        [li(r'Höjden 1,5 m: \(h(t)=1{,}5\)', mt(r'-5t^2+20t=0'), mt(r'-5t(t-4)=0'), mt(r't=0\ \text{eller}\ t=4')),
         li('Det högsta läget ligger mitt emellan', mt(r't=\frac{0+4}{2}=2')),
         li(r'Största höjden \(h(2)\)', mt(r'h(2)=-5\cdot4+40+1{,}5'), mt(r'=21{,}5'))],
        'Bollen når som högst 21,5 m.')


def u_2_1672(g):
    return en(
        [li(r'Det andra nollstället ligger lika långt från \(x=1\)',
            p(r'\(-3\) ligger 4 steg till vänster om 1, så det andra nollstället är \(1+4=5\).')),
         li(FAKT, mt(r'f(x)=a(x+3)(x-5)')),
         li(r'Bestäm \(a\) med \(f(0)=-15\)', mt(r'a\cdot3\cdot(-5)=-15'), mt(r'-15a=-15'), mt(r'a=1')),
         li(r'Multiplicera \((x+3)(x-5)\)', mt(r'f(x)=x^2-5x+3x-15'), mt(r'=x^2-2x-15'))],
        r'\(f(x)=x^2-2x-15\)')


def u_2_1673(g):
    return en(
        [li(PQR, p(r'Här är \(p=k\) och \(q=k+3\).'), mt(r'x=-\frac{k}{2}\pm\sqrt{\frac{k^2}{4}-(k+3)}')),
         li('Exakt ett nollställe när talet under roten är 0', mt(r'\frac{k^2}{4}-k-3=0'),
            p(r'Multiplicera med 4.'), mt(r'k^2-4k-12=0')),
         li(r'Pq-formeln igen, nu med \(p=-4\) och \(q=-12\)', mt(r'k=2\pm\sqrt{4+12}'), mt(r'k=2\pm4')),
         li(r'Kontroll: båda uttrycken är en kvadrat', mt(r'k=6\ \text{ger}\ x^2+6x+9=(x+3)^2'),
            mt(r'k=-2\ \text{ger}\ x^2-2x+1=(x-1)^2'))],
        r'\(k=-2\) och \(k=6\).')


def u_2_1674(g):
    return en(
        [li(r'Lägg fästena i \(x=0\) och \(x=40\)', p(r'Då är 0 och 40 nollställen, och mitten är \(x=20\).')),
         li(FAKT, mt(r'f(x)=a\cdot x(x-40)')),
         li(r'Bestäm \(a\) med \(f(20)=10\)', mt(r'a\cdot20\cdot(-20)=10'), mt(r'-400a=10'), mt(r'a=-\frac{1}{40}')),
         li(r'Beräkna \(f(5)\)', mt(r'f(5)=-\frac{1}{40}\cdot5\cdot(-35)'), mt(r'=\frac{175}{40}=4{,}375'))],
        'Bågen är 4,375 m hög, cirka 4,4 m.')


def u_2_1675(g):
    return en(
        [li(r'Gemensamma punkter: \(x^2-4x+7=2x+c\)', mt(r'x^2-6x+7-c=0')),
         li('Tangering betyder exakt en gemensam punkt', p('Ekvationen ska ha exakt en lösning, så talet under roten i '
                                                           'pq-formeln är 0.')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=7-c\).'), mt(r'x=3\pm\sqrt{9-(7-c)}'), mt(r'x=3\pm\sqrt{2+c}')),
         li(r'Lös \(2+c=0\)', mt(r'c=-2')),
         li(r'Kontroll: \(x^2-6x+9=(x-3)^2\)', p(r'Bara \(x=3\) är gemensam, och tangeringspunkten är \((3,\ 4)\).'))],
        r'\(c=-2\)')


def u_2_1676(g):
    return en(
        [li(r'Kvadratkomplettera i \(x\): \((x-a)^2=x^2-2ax+a^2\)', mt(r'f_a(x)=(x-a)^2-a^2+2a^2-6a'),
            mt(r'=(x-a)^2+a^2-6a')),
         li(r'Minsta värdet för ett visst \(a\)', p(r'\((x-a)^2\ge0\), så det minsta värdet är \(m(a)=a^2-6a\), när \(x=a\).')),
         li(r'Kvadratkomplettera \(m(a)\)', mt(r'm(a)=(a-3)^2-9')),
         li(r'\(m(a)\) är minst när \(a=3\)', p(r'Då är \(m(3)=-9\) och \(f_3(x)=(x-3)^2-9\).'))],
        r'Det minsta möjliga värdet är \(-9\).')


def u_2_1677(g):
    return en(
        [li(r'Skärning: \(x^2-6x+5=k\)', mt(r'x^2-6x+5-k=0')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=5-k\).'), mt(r'x=3\pm\sqrt{9-(5-k)}'), mt(r'x=3\pm\sqrt{4+k}')),
         li(r'Avståndet mellan punkterna är \(2\sqrt{4+k}\)', mt(r'2\sqrt{4+k}=6'), mt(r'\sqrt{4+k}=3'), mt(r'4+k=9'),
            mt(r'k=5')),
         li(r'Kontroll: \(x^2-6x+5=5\)', p(r'Det ger \(x(x-6)=0\), så \(x=0\) och \(x=6\). Avståndet är 6.'))],
        r'\(k=5\)')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
