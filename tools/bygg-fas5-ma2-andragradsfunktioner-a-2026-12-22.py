r"""Kvalitetslyft fas 5, Ma2c: andragradsfunktioner, första delen 2.05–2.296 (14 uppgifter, 2026-12-22).

Facit var löpande stycken utan rubriker (2.40, 2.74, 2.115, 2.147, 2.161, 2.165, 2.294, 2.295, 2.296), hade
aligned-block med flera led i samma ruta (2.05, 2.48, 2.148, 2.245) eller ⇒-kedjor och ”Alltså”. Delkorten 2.48c
och 2.148 saknade rubriker. Nu har varje facit steg med rubriker för uppgiften och en räkning per rad. Kraven i de
äldre testerna står kvar: pq-formeln med exakt \(p\) och \(q\) i 2.05 och 2.245, symmetrilinjen med
\(x=-\frac{b}{2a}\) i 2.05b, ingen pq-formel i 2.40 och 2.147 och ledtrådar i matematikläge i 2.48, 2.245, 2.295 och
2.296. Svaren är omräknade och oförändrade.

Kör: python3 tools/bygg-fas5-ma2-andragradsfunktioner-a-2026-12-22.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'andragradsfunktioner'
PQR = r'Pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def u_2_05(g):
    a = [li(r'Nollställen: lös \(-x^2+8x-12=0\)', p(r'Multiplicera med \(-1\), så att \(x^2\) får koefficienten 1.'),
            mt(r'x^2-8x+12=0')),
         li(PQR, p(r'Här är \(p=-8\) och \(q=12\).'), mt(r'x=4\pm\sqrt{16-12}'), mt(r'x=4\pm2')),
         li('Båda rötterna', mt(r'x_1=2'), mt(r'x_2=6'), p(r'Kontroll: \(-4+16-12=0\).'))]
    b = [li(r'Symmetrilinjen: \(x=-\frac{b}{2a}\)', p(r'Här är \(a=-1\) och \(b=8\).'), mt(r'x=-\frac{8}{2\cdot(-1)}=4'))]
    c = [li(r'Koefficienten för \(x^2\) är negativ', p('Parabeln öppnar sig nedåt, så den har ett största värde på '
                                                       'symmetrilinjen.')),
         li(r'Sätt in \(x=4\)', mt(r'g(4)=-16+32-12'), mt(r'=4'))]
    return delf(g, (a, r'\(x=2\) och \(x=6\)'), (b, r'\(x=4\)'), (c, '4'))


def u_2_40(g):
    a = [li(r'Nollställena \(-3\) och 5 ger faktorerna \((x+3)\) och \((x-5)\)', mt(r'f(x)=a(x+3)(x-5)')),
         li(r'Bestäm \(a\) med \(f(1)=-16\)', mt(r'a\cdot4\cdot(-4)=-16'), mt(r'-16a=-16'), mt(r'a=1'))]
    b = [li(r'Sätt in \(x=8\) i \(f(x)=(x+3)(x-5)\)', mt(r'f(8)=11\cdot3=33'))]
    return delf(g, (a, r'\(f(x)=(x+3)(x-5)\)'), (b, r'\(f(8)=33\)'))


def u_2_48(g):
    a = [li(r'Sätt in \(x=0\)', mt(r'f(0)=-0^2+6\cdot0+7'), mt(r'=7'))]
    b = [li(r'Sätt in \(x=3\): \(-3^2=-9\)', mt(r'f(3)=-9+18+7'), mt(r'=16'))]
    c = [li(r'Punkten \((7,0)\) ligger på grafen om \(f(7)=0\)', mt(r'f(7)=-49+42+7'), mt(r'=0'),
            p(r'Funktionsvärdet stämmer med punktens \(y\)-koordinat.'))]
    return delf(g, (a, r'\(f(0)=7\)', r'Sätt in \(x=0\). Alla termer med \(x\) blir 0.'),
                (b, r'\(f(3)=16\)', r'Sätt in \(x=3\). Observera att \(-3^2=-9\).'),
                (c, 'Ja', r'Räkna ut \(f(7)\). Punkten ligger på grafen om du får \(y\)-koordinaten 0.'))


def u_2_74(g):
    return en(
        [li(r'\(f(x)=f(10-x)\): symmetrilinjen mitt mellan \(x\) och \(10-x\)', mt(r'\frac{x+(10-x)}{2}=5'),
            p(r'Symmetrilinjen är \(x=5\).')),
         li(r'Minsta värdet \(-4\) ger vertexformen', mt(r'f(x)=a(x-5)^2-4')),
         li(r'Bestäm \(a\) med \(f(2)=12\)', mt(r'a(2-5)^2-4=12'), mt(r'9a=16'), mt(r'a=\frac{16}{9}')),
         li(r'Kontroll: \(a\gt0\)', p('Parabeln öppnar sig uppåt, så \\(-4\\) är verkligen det minsta värdet.'))],
        r'\(f(x)=\frac{16}{9}(x-5)^2-4\)')


def u_2_115(g):
    a = [li(r'Kvadratkomplettera: \(x^2-2px+p^2=(x-p)^2\)', mt(r'f_p(x)=(x-p)^2-4')),
         li(r'Nollställen: \((x-p)^2=4\)', mt(r'x-p=\pm2'), mt(r'x=p-2\ \text{eller}\ x=p+2')),
         li('Avståndet mellan nollställena', mt(r'(p+2)-(p-2)=4'), p(r'Talet \(p\) tar ut sig, så avståndet är alltid 4.'))]
    b = [li(r'\((x-p)^2\ge0\) är minst när \(x=p\)', p(r'Då är \(f_p(p)=0-4=-4\).'))]
    return delf(g, (a, 'Avståndet är alltid 4.'), (b, r'Minimipunkten är \((p,-4)\).'))


def u_2_137(g):
    a = [li(r'Varje nollställe ger en faktor: \(x=-4\) ger \((x+4)\)', p(r'\(x=3\) ger \((x-3)\), och \(a=1\).'),
            mt(r'f(x)=(x+4)(x-3)'))]
    b = [li('Multiplicera varje term med varje term', mt(r'(x+4)(x-3)'), mt(r'=x^2-3x+4x-12')),
         li(r'Samla \(x\)-termerna', mt(r'f(x)=x^2+x-12'))]
    return delf(g, (a, r'\(f(x)=(x+4)(x-3)\)'), (b, r'\(f(x)=x^2+x-12\)'))


def u_2_147(g):
    return en(
        [li(r'Nollställena \(-2\) och 4 ger faktorformen', mt(r'f(x)=a(x+2)(x-4)')),
         li(r'Bestäm \(a\) med \(f(0)=4\)', mt(r'a\cdot2\cdot(-4)=4'), mt(r'-8a=4'), mt(r'a=-\frac{1}{2}'),
            p(r'\(a\lt0\), så parabeln har en maximipunkt.')),
         li('Symmetrilinjen mitt mellan nollställena', mt(r'x=\frac{-2+4}{2}=1')),
         li(r'Beräkna \(f(1)\)', mt(r'f(1)=-\frac{1}{2}\cdot3\cdot(-3)'), mt(r'=\frac{9}{2}=4{,}5'))],
        r'Maximipunkten är \((1;4{,}5)\).')


def u_2_148(g):
    a = [li(r'Sätt in \(x=0\)', mt(r'f(0)=-0^2+2\cdot0+8'), mt(r'=8'))]
    b = [li(r'Sätt in \(x=3\): \(-3^2=-9\)', mt(r'f(3)=-9+6+8'), mt(r'=5'))]
    c = [li(r'Punkten \((4,0)\) ligger på grafen om \(f(4)=0\)', mt(r'f(4)=-16+8+8'), mt(r'=0'))]
    return delf(g, (a, r'\(f(0)=8\)', r'Sätt in \(x=0\). Alla termer med \(x\) blir 0.'),
                (b, r'\(f(3)=5\)', r'Sätt in \(x=3\). Observera att \(-3^2=-9\).'),
                (c, 'Ja', r'Räkna ut \(f(4)\). Punkten ligger på grafen om du får \(y\)-koordinaten 0.'))


def u_2_161(g):
    return en(
        [li(r'\(f(1)=f(7)\): symmetrilinjen mitt mellan 1 och 7', mt(r'x=\frac{1+7}{2}=4')),
         li(r'Minsta värdet \(-4\) på symmetrilinjen', p(r'Minimipunkten är \((4,-4)\).'), mt(r'f(x)=a(x-4)^2-4')),
         li(r'Bestäm \(a\) med \(f(1)=5\)', mt(r'a(1-4)^2-4=5'), mt(r'9a=9'), mt(r'a=1'))],
        r'Symmetrilinjen är \(x=4\), och \(f(x)=(x-4)^2-4\).')


def u_2_165(g):
    return en(
        [li(r'Kalla nollställena \(r\) och \(2r\)', p(r'I \(x^2-ax+12\) är rötternas produkt 12 och summan \(a\).')),
         li(r'Produkten: \(r\cdot2r=12\)', mt(r'2r^2=12'), mt(r'r^2=6'), mt(r'r=\pm\sqrt{6}')),
         li(r'Summan: \(a=r+2r=3r\)', mt(r'a=3\sqrt{6}\ \text{eller}\ a=-3\sqrt{6}')),
         li(r'Kontroll med \(r=\sqrt{6}\)', p(r'Rötterna \(\sqrt{6}\) och \(2\sqrt{6}\) har produkten \(2\cdot6=12\).'))],
        r'\(a=3\sqrt6\) eller \(a=-3\sqrt6\)')


def u_2_245(g):
    a = [li(r'Sätt in \(x=4\)', mt(r'f(4)=4^2-5\cdot4+6'), mt(r'=16-20+6=2'))]
    b = [li(r'Sätt \(x^2-5x+6=0\)', p('Ekvationen står redan på normalform.')),
         li(PQR, p(r'Här är \(p=-5\) och \(q=6\).'), mt(r'x=2{,}5\pm\sqrt{6{,}25-6}'), mt(r'x=2{,}5\pm0{,}5')),
         li('Båda rötterna', mt(r'x_1=2'), mt(r'x_2=3'), p(r'Kontroll: \(4-10+6=0\).'))]
    return delf(g, (a, r'\(f(4)=2\)', r'Sätt in \(x=4\) i \(x^2-5x+6\).'),
                (b, r'\(x=2\) och \(x=3\)', r'Sätt \(f(x)=0\) och lös ekvationen med pq-formeln.'))


def u_2_294(g):
    return en(
        [li(r'Nollställen: \((x-a)^2=4a\)', p(r'En kvadrat är aldrig negativ. Två olika rötter kräver \(4a\gt0\), '
                                                r'det vill säga \(a\gt0\).')),
         li(r'Rötterna: \(x-a=\pm2\sqrt{a}\)', mt(r'x=a-2\sqrt{a}'), mt(r'x=a+2\sqrt{a}'),
            p('Den större roten är positiv när \\(a\\gt0\\).')),
         li(r'Den mindre roten ska vara positiv', mt(r'a-2\sqrt{a}\gt0'), mt(r'\sqrt{a}\left(\sqrt{a}-2\right)\gt0'),
            p(r'\(\sqrt{a}\gt0\), så \(\sqrt{a}-2\gt0\). Det ger \(\sqrt{a}\gt2\) och \(a\gt4\).')),
         li(r'Kontroll med \(a=9\)', p(r'Rötterna är \(9\pm6\), det vill säga 3 och 15. Båda är positiva.'))],
        r'Två olika positiva nollställen fås precis när \(a\gt4\).')


def u_2_295(g):
    return en(
        [li(r'Sätt \(-x^2+6x-5=3\) och samla allt i ett led', mt(r'-x^2+6x-8=0'),
            p(r'Multiplicera med \(-1\).'), mt(r'x^2-6x+8=0')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=8\).'), mt(r'x=3\pm\sqrt{9-8}'), mt(r'x=3\pm1')),
         li(r'Kontroll med \(x=2\)', mt(r'g(2)=-4+12-5=3'))],
        r'\(x=2\) eller \(x=4\)',
        ledtrad=r'Sätt \(g(x)=3\), samla alla termer i ett led och se till att \(x^2\) får koefficienten 1.')


def u_2_296(g):
    return en(
        [li(r'Skärningspunkter: \(f(x)=g(x)\)', mt(r'x^2-4x+1=2x-5'), mt(r'x^2-6x+6=0')),
         li(PQR, p(r'Här är \(p=-6\) och \(q=6\).'), mt(r'x=3\pm\sqrt{9-6}'), mt(r'x=3\pm\sqrt{3}')),
         li(r'\(y\)-värdena med \(g(x)=2x-5\)', mt(r'y=2(3\pm\sqrt{3})-5'), mt(r'y=1\pm2\sqrt{3}'))],
        r'Skärningspunkterna är \((3-\sqrt3,\,1-2\sqrt3)\) och \((3+\sqrt3,\,1+2\sqrt3)\).',
        ledtrad=r'Lös \(f(x)=g(x)\) och sätt sedan in \(x\)-värdena i \(g(x)=2x-5\), som är enklast.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
