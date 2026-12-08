"""Påfyllnad Ma2 samband_roter_koefficienter (8 december 2026), omgång 2 i den löpande Ma2-påfyllnaden.

Området hade 36 kort, de flesta utan sammanhang och många med samma mall (rötterna a och b ger (x − a)(x − b) = 0). Här
läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): summa och produkt direkt ur
ekvationen, ekvation ur rötter (även bråk, rötter och dubbelrot), grafer där ett nollställe eller symmetrilinjen är
given, normalformen först (2x² − 8x + 6 = 0), rektangel med given omkrets och area, tecken på rötterna, uttryck i
x₁ och x₂ och ekvationer med nya rötter. Kurs 2b och 2c. Alla svar räknas om här.
Logg: agent/MA2_SAMBAND_ROTTER_2026-12-08.md.

  python tools/bygg-ma2-samband-rotter-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2BC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA, ROD  # noqa: E402

G = Omgang('samband_roter_koefficienter', 2, K2BC, 'ma2 samband rötter 2026-12-08')
K = G.K
FE, FS, FG = 'Från rötter till ekvation', 'Rötternas summa och produkt', 'Rötter och koefficienter i grafer'
VS = r'Rötternas summa och produkt: \(x_1+x_2=-p\) och \(x_1\cdot x_2=q\)'
FAK = r'Varje rot \(r\) ger en faktor \(x-r\)'


def rotter(p_, q_):
    d = (p_ / 2) ** 2 - q_
    assert d >= 0, (p_, q_)
    return sorted([-p_ / 2 - math.sqrt(d), -p_ / 2 + math.sqrt(d)])


def nara(a, b):
    return all(abs(x - y) < 1e-9 for x, y in zip(a, b)) and len(a) == len(b)


def ekv(q, svar):
    q.update(svarstyp='ekvation', svarFormat='uttryck', rättSvar=svar, tolerans=0,
             kgInstruktion=r'Svara på formen \(x^2+px+q=0\), till exempel x^2-3x+2=0.')
    return q


def graf(f, x0, x1, y0, y1, xt, yt, a, b, label, sym=None, etikett=None):
    Pl = Plot(x0, x1, y0, y1, W=380, H=290).axlar(xt=xt, yt=yt)
    if sym is not None:
        Pl.streck(sym, y0, sym, y1, ROD, 1.8, '7 5')
        Pl.text(sym + 0.03 * (x1 - x0), y1 - 0.07 * (y1 - y0), etikett, ROD, 14, 'start')
    Pl.kurva(f, a, b)
    return Pl.svg(label)


def bygg():
    # ================================================================== nivå 1
    assert nara(rotter(-13, 5), sorted(rotter(-13, 5))) and abs(sum(rotter(-13, 5)) - 13) < 1e-9
    K(FS, 1, p(r'Bestäm summan av rötterna till ekvationen \(x^2-13x+5=0\) utan att lösa den.'),
      [li(VS, p(r'Här är \(p=-13\) och \(q=5\).')),
       li(r'Summan är \(-p\)', mt(r'x_1+x_2=-(-13)=13'))],
      'Summan av rötterna är 13.', r'Ekvationen står på formen \(x^2+px+q=0\). Vilket värde har \(p\), och hur hänger det ihop med summan?', 13)

    r_ = rotter(4, -21)
    assert nara(r_, [-7, 3])
    K(FS, 1, p(r'Ekvationen \(x^2+4x-21=0\) har två rötter.') + p('Bestäm rötternas produkt utan att lösa ekvationen.'),
      [li(VS, p(r'Här är \(q=-21\).')),
       li(r'Produkten är \(q\)', mt(r'x_1\cdot x_2=-21')),
       li('Kontroll', p(r'Rötterna är \(-7\) och \(3\), och \(-7\cdot3=-21\).'))],
      r'Produkten är \(-21\).', r'Produkten av rötterna är konstanttermen \(q\) när ekvationen står på formen \(x^2+px+q=0\).', -21)

    r = r'\(x^2-6x-7=0\)'
    assert nara(rotter(-6, -7), [-1, 7])
    K(FS, 1, p(r'Vilken ekvation har två rötter med summan 6 och produkten \(-7\)?'),
      [li(VS, p(r'Summan 6 ger \(-p=6\), det vill säga \(p=-6\). Produkten ger \(q=-7\).')),
       li(r'Ekvationen blir \(x^2-6x-7=0\)', p(r'Rötterna är \(7\) och \(-1\): \(7+(-1)=6\) och \(7\cdot(-1)=-7\).'))],
      r, r'Summan av rötterna är \(-p\) och produkten är \(q\). Se upp med tecknet på \(p\).', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(x^2+6x-7=0\)', r'Här är \(p=6\), så summan blir \(-6\). Summan är \(-p\), inte \(p\).'),
           (r'\(x^2-6x+7=0\)', r'Här är produkten \(q=7\), men den ska vara \(-7\).'),
           (r'\(x^2-7x+6=0\)', r'Summan och produkten har bytt plats: summan blir 7 och produkten 6.'),
           (r, None)])

    q = K(FE, 1, p(r'Ekvationen \(x^2+px+q=0\) har rötterna 4 och 7.') + p(r'Bestäm \(p\) och \(q\).'),
          [li(VS, al(r'x_1+x_2=4+7=11\quad\Rightarrow\quad p=-11', r'x_1\cdot x_2=4\cdot7=28\quad\Rightarrow\quad q=28')),
           li(r'Kontroll med faktorerna \((x-4)(x-7)\)', mt(r'(x-4)(x-7)=x^2-7x-4x+28=x^2-11x+28'))],
          r'\(p=-11\) och \(q=28\).', r'Räkna ut rötternas summa och produkt. Summan är \(-p\) och produkten är \(q\).', None)
    ordnad(q, [-11, 28], ['p', 'q'])

    q = K(FE, 1, p(r'En andragradsekvation har rötterna \(-3\) och \(-6\).') + p(r'Skriv ekvationen på formen \(x^2+px+q=0\).'),
          [li(FAK, p(r'\(x=-3\) ger faktorn \(x+3\) och \(x=-6\) ger faktorn \(x+6\).')),
           li('Multiplicera faktorerna', al(r'(x+3)(x+6)=0', r'x^2+6x+3x+18=0', r'x^2+9x+18=0'))],
          r'\(x^2+9x+18=0\)', r'Roten \(-3\) ger faktorn \(x+3\). Multiplicera ihop de två faktorerna.', None)
    ekv(q, 'x^2+9*x+18=0')

    q = K(FE, 1, p(r'En andragradsekvation har rötterna \(5\) och \(-5\).') + p(r'Skriv ekvationen på formen \(x^2+px+q=0\).'),
          [li(VS, al(r'x_1+x_2=5+(-5)=0\quad\Rightarrow\quad p=0', r'x_1\cdot x_2=5\cdot(-5)=-25\quad\Rightarrow\quad q=-25')),
           li(r'Ekvationen saknar \(x\)-term', mt(r'x^2-25=0')),
           li(r'Kontroll med konjugatregeln', mt(r'(x+5)(x-5)=x^2-25'))],
          r'\(x^2-25=0\)', r'Vad blir summan av rötterna? Då vet du hur stor \(x\)-termen är.', None)
    ekv(q, 'x^2-25=0')

    f7 = lambda x: (x + 4) * (x - 1)  # noqa: E731
    svg7 = graf(f7, -5.6, 2.6, -7, 5, range(-5, 3), range(-6, 5, 2), -5.3, 2.3,
                'Grafen till y = x² + px + q, en parabel som skär x-axeln där x = −4 och x = 1')
    K(FG, 1, p(r'Figuren visar grafen till \(y=x^2+px+q\).') + svg7 + p(r'Bestäm \(q\) med hjälp av nollställena.'),
      [li('Läs av nollställena', p(r'Grafen skär \(x\)-axeln där \(x=-4\) och \(x=1\).')),
       li(r'Produkten av rötterna är \(q\)', mt(r'q=-4\cdot1=-4')),
       li('Kontroll', p(r'Grafen skär \(y\)-axeln där \(y=-4\), och det är \(q\) eftersom \(y(0)=q\).'))],
      r'\(q=-4\)', r'Läs av var grafen skär \(x\)-axeln. Vad blir produkten av de två talen?', -4, formaga=('begrepp',))

    assert nara(rotter(-21, 9 * 12), [9, 12])
    K(FS, 1, p(r'Ekvationen \(x^2-21x+q=0\) har roten \(x=9\).') + p('Bestäm den andra roten med hjälp av rötternas summa.'),
      [li(VS, mt(r'x_1+x_2=-(-21)=21')),
       li('Den andra roten', al(r'9+x_2=21', r'x_2=12'))],
      r'Den andra roten är \(x=12\).', r'Summan av rötterna är \(-p=21\). Vad ska läggas till 9 för att få 21?', 12)

    assert nara(rotter(-17, 30), [2, 15])
    K(FS, 1, p(r'Ekvationen \(x^2+px+30=0\) har roten \(x=2\).') + p('Bestäm den andra roten med hjälp av rötternas produkt.'),
      [li(VS, mt(r'x_1\cdot x_2=30')),
       li('Den andra roten', al(r'2\cdot x_2=30', r'x_2=15'))],
      r'Den andra roten är \(x=15\).', r'Produkten av rötterna är \(q=30\). Vilket tal gånger 2 blir 30?', 15)

    assert nara(rotter(-8, 15), [3, 5])
    q = K(FS, 1, p(r'Ekvationen \(x^2-8x+15=0\) har rötterna \(x_1=3\) och \(x_2=5\).')
          + tabell(['', r'\(x_1+x_2\)', r'\(x_1\cdot x_2\)'], [['Värde', '?', '?']], 300)
          + p(r'Beräkna \(x_1+x_2\) och \(x_1\cdot x_2\). Jämför med talen i ekvationen.'),
          [li('Räkna med rötterna', al(r'x_1+x_2=3+5=8', r'x_1\cdot x_2=3\cdot5=15')),
           li(VS, p(r'I ekvationen är \(p=-8\) och \(q=15\). Summan är \(-p=8\) och produkten är \(q=15\).'))],
          r'\(x_1+x_2=8\) och \(x_1\cdot x_2=15\).', r'Addera rötterna och multiplicera dem. Titta sedan på koefficienterna \(-8\) och \(15\).',
          None, formaga=('begrepp',))
    ordnad(q, [8, 15], [r'x₁ + x₂', r'x₁ · x₂'])

    f11 = lambda x: (x - 2) * (x - 6)  # noqa: E731
    svg11 = graf(f11, -0.6, 8.6, -5, 6, range(0, 9), range(-4, 7, 2), 4 - math.sqrt(10) + 0.02, 4 + math.sqrt(10) - 0.02,
                 'Grafen till y = x² + px + q, en parabel som skär x-axeln där x = 2 och x = 6')
    K(FG, 1, p(r'Figuren visar grafen till \(y=x^2+px+q\).') + svg11 + p(r'Bestäm \(p\).'),
      [li('Läs av nollställena', p(r'Grafen skär \(x\)-axeln där \(x=2\) och \(x=6\).')),
       li(r'Summan av rötterna är \(-p\)', al(r'2+6=8', r'-p=8', r'p=-8'))],
      r'\(p=-8\)', r'Läs av nollställena och addera dem. Summan är lika med \(-p\), så tänk på tecknet.', -8, formaga=('begrepp',))

    r = r'\(x^2+7x-18=0\)'
    assert nara(rotter(7, -18), [-9, 2])
    K(FE, 1, p(r'Vilken ekvation har rötterna \(x=2\) och \(x=-9\)?'),
      [li(VS, al(r'x_1+x_2=2+(-9)=-7\quad\Rightarrow\quad p=7', r'x_1\cdot x_2=2\cdot(-9)=-18\quad\Rightarrow\quad q=-18')),
       li(r'Kontroll med faktorerna \((x-2)(x+9)\)', mt(r'(x-2)(x+9)=x^2+9x-2x-18=x^2+7x-18'))],
      r, r'Roten 2 ger faktorn \(x-2\) och roten \(-9\) ger faktorn \(x+9\). Multiplicera dem.', r, fmt='text',
      alt=[(r'\(x^2-7x-18=0\)', r'Den ekvationen har rötterna \(-2\) och \(9\). Tecknet på \(p\) är fel.'),
           (r, None),
           (r'\(x^2+7x+18=0\)', r'Produkten av rötterna ska vara \(2\cdot(-9)=-18\), inte \(18\).'),
           (r'\(x^2-11x+18=0\)', r'Den ekvationen har rötterna \(2\) och \(9\). Roten \(-9\) ger faktorn \(x+9\).')])

    # ================================================================== nivå 2
    assert nara(rotter(-4.5, 2), [0.5, 4])
    q = K(FE, 2, p(r'Ekvationen \(x^2+px+q=0\) har rötterna \(\frac12\) och \(4\).') + p(r'Bestäm \(p\) och \(q\).'),
          [li(VS, al(r'x_1+x_2=\frac12+4=4{,}5\quad\Rightarrow\quad p=-4{,}5', r'x_1\cdot x_2=\frac12\cdot4=2\quad\Rightarrow\quad q=2')),
           li(r'Kontroll med faktorerna \(\left(x-\frac12\right)(x-4)\)', mt(r'x^2-4x-\frac12x+2=x^2-4{,}5x+2'))],
          r'\(p=-4{,}5\) och \(q=2\).', r'Räkna ut summan \(\frac12+4\) och produkten \(\frac12\cdot4\). Summan är \(-p\).', None)
    ordnad(q, [-4.5, 2], ['p', 'q'])

    assert nara(rotter(5, -24), [-8, 3])
    q = K(FS, 2, p(r'Ekvationen \(x^2+px-24=0\) har roten \(x=-8\).') + p(r'Bestäm den andra roten och \(p\).'),
          [li(r'Produkten av rötterna är \(q=-24\)', al(r'-8\cdot x_2=-24', r'x_2=3')),
           li(r'Summan av rötterna är \(-p\)', al(r'-8+3=-5', r'-p=-5', r'p=5')),
           li('Kontroll', mt(r'(-8)^2+5\cdot(-8)-24=64-40-24=0'))],
          r'Den andra roten är \(x=3\) och \(p=5\).', r'Börja med produkten: \(q=-24\) och den ena roten är \(-8\). Använd sedan summan för att få \(p\).', None)
    ordnad(q, [3, 5], ['andra roten x', 'p'])

    assert abs(sum(rotter(-11, 3)) / 2 - 5.5) < 1e-9
    K(FS, 2, p(r'Bestäm medelvärdet av de två rötterna till \(x^2-11x+3=0\) utan att lösa ekvationen.'),
      [li(VS, mt(r'x_1+x_2=-(-11)=11')),
       li(r'Medelvärdet är summan delat med 2: \(\frac{x_1+x_2}{2}\)', mt(r'\frac{11}{2}=5{,}5')),
       li('Tolkning', p(r'Medelvärdet av rötterna är \(x\)-koordinaten för parabelns symmetrilinje, \(x=5{,}5\).'))],
      'Medelvärdet är 5,5.', r'Du behöver inte rötterna var för sig. Vad är deras summa? Dela den med 2.', 5.5)

    f4 = lambda x: (x + 2) * (x - 3)  # noqa: E731
    svg4 = graf(f4, -4.4, 1.6, -8, 6, range(-4, 2), range(-6, 7, 2), -3.6, 1.6,
                'Del av grafen till y = x² + px + q. Grafen skär x-axeln där x = −2 och y-axeln där y = −6. Det andra nollstället syns inte')
    K(FG, 2, p(r'Figuren visar en del av grafen till \(y=x^2+px+q\). Det ena nollstället syns inte i figuren.') + svg4
      + p('Bestäm det nollstället.'),
      [li(r'Läs av \(q\) och ett nollställe', p(r'Grafen skär \(y\)-axeln där \(y=-6\), så \(q=-6\). Ett nollställe är \(x=-2\).')),
       li(r'Produkten av rötterna är \(q\)', al(r'-2\cdot x_2=-6', r'x_2=3'))],
      r'Det andra nollstället är \(x=3\).', r'Var skär grafen \(y\)-axeln? Det värdet är \(q\), som också är produkten av nollställena.', 3,
      formaga=('begrepp', 'procedur'))

    assert nara(rotter(-10, 21), [3, 7])
    K(FE, 2, p('Två tal har summan 10 och produkten 21.') + p('Bestäm talen genom att ställa upp en andragradsekvation som har talen som rötter.'),
      [li(VS, p(r'Summan 10 ger \(p=-10\) och produkten 21 ger \(q=21\).')),
       li('Ekvationen och dess lösningar', al(r'x^2-10x+21=0', r'(x-3)(x-7)=0', r'x=3\quad\text{eller}\quad x=7')),
       li('Kontroll', p(r'\(3+7=10\) och \(3\cdot7=21\).'))],
      'Talen är 3 och 7.', r'Talen är rötter till \(x^2+px+q=0\) med \(-p=10\) och \(q=21\). Lös den ekvationen.', [3, 7],
      mangd='tal', formaga=('modellering', 'procedur'))

    f6 = lambda x: (x - 1) * (x + 7)  # noqa: E731
    svg6 = graf(f6, -4.6, 2.6, -18, 6, range(-4, 3), range(-16, 7, 4), -4.6, 2.3,
                'Del av grafen till y = x² + px + q med symmetrilinjen x = −3 streckad. Grafen skär x-axeln där x = 1',
                sym=-3, etikett='x = −3')
    q = K(FG, 2, p(r'Figuren visar en del av grafen till \(y=x^2+px+q\) och grafens symmetrilinje \(x=-3\).') + svg6
          + p(r'Bestäm \(p\) och \(q\).'),
          [li(r'Symmetrilinjen ligger mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)', al(r'\frac{1+x_2}{2}=-3', r'x_2=-7')),
           li(VS, al(r'x_1+x_2=1+(-7)=-6\quad\Rightarrow\quad p=6', r'x_1\cdot x_2=1\cdot(-7)=-7\quad\Rightarrow\quad q=-7')),
           li('Kontroll', p(r'\(y(0)=q=-7\) stämmer med var grafen skär \(y\)-axeln.'))],
          r'\(p=6\) och \(q=-7\).', r'Det andra nollstället ligger lika långt från symmetrilinjen som \(x=1\), fast på andra sidan.', None,
          formaga=('begrepp', 'procedur'))
    ordnad(q, [6, -7], ['p', 'q'])

    r = r'\(p\lt 0\) och \(q\gt 0\)'
    K(FS, 2, p(r'Ekvationen \(x^2+px+q=0\) har två rötter som båda är positiva.') + p(r'Vad gäller då för \(p\) och \(q\)?'),
      [li(VS, p(r'Summan av rötterna är \(-p\) och produkten är \(q\).')),
       li('Två positiva tal har positiv summa och positiv produkt', al(r'-p\gt0\quad\Rightarrow\quad p\lt0', r'q\gt0'))],
      r, r'Om båda rötterna är positiva, vilket tecken har då deras summa och deras produkt?', r, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(p\gt 0\) och \(q\gt 0\)', r'Om \(p\gt0\) är summan \(-p\) negativ. Då kan inte båda rötterna vara positiva.'),
           (r'\(p\lt 0\) och \(q\lt 0\)', r'Om \(q\lt0\) är produkten negativ, och då har rötterna olika tecken.'),
           (r, None),
           (r'\(p\gt 0\) och \(q\lt 0\)', r'Negativ produkt betyder olika tecken på rötterna, och summan \(-p\) blir negativ.')])

    q = K(FE, 2, p(r'Ekvationen \(x^2+px+q=0\) har rötterna \(\sqrt5\) och \(-\sqrt5\).') + p(r'Bestäm \(p\) och \(q\).'),
          [li(VS, al(r'x_1+x_2=\sqrt5+(-\sqrt5)=0\quad\Rightarrow\quad p=0',
                     r'x_1\cdot x_2=\sqrt5\cdot(-\sqrt5)=-5\quad\Rightarrow\quad q=-5')),
           li('Kontroll', p(r'\(x^2-5=0\) ger \(x^2=5\) och \(x=\pm\sqrt5\).'))],
          r'\(p=0\) och \(q=-5\).', r'Rötterna är lika stora men har olika tecken. Vad blir summan? Och vad blir \(\sqrt5\cdot\sqrt5\)?', None)
    ordnad(q, [0, -5], ['p', 'q'])

    assert nara(rotter(-4, 3), [1, 3])
    q = K(FS, 2, p(r'Bestäm summan och produkten av rötterna till ekvationen \(2x^2-8x+6=0\) utan att lösa den.'),
          [li(r'Skriv ekvationen på formen \(x^2+px+q=0\) först. Dela med 2', mt(r'x^2-4x+3=0')),
           li(VS, al(r'x_1+x_2=-(-4)=4', r'x_1\cdot x_2=3')),
           li('Kontroll', p(r'Rötterna är 1 och 3: \(1+3=4\) och \(1\cdot3=3\).'))],
          'Summan är 4 och produkten är 3.', r'Sambandet gäller när koefficienten framför \(x^2\) är 1. Vad ska du göra först?', None,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [4, 3], ['summa', 'produkt'])

    assert nara(rotter(-9, 20), [4, 5])
    q = K(FE, 2, p('En rektangel har omkretsen 18 cm och arean 20 cm². Rektangelns sidor är rötter till en ekvation '
                   r'\(x^2+px+q=0\).') + p(r'Bestäm \(p\) och \(q\).'),
          [li('Omkretsen ger summan av sidorna', al(r'2(a+b)=18', r'a+b=9')),
           li('Arean ger produkten av sidorna', mt(r'a\cdot b=20')),
           li(VS, p(r'\(-p=9\) och \(q=20\), så \(p=-9\) och \(q=20\).')),
           li('Kontroll', p(r'\(x^2-9x+20=(x-4)(x-5)\). Sidorna är 4 cm och 5 cm: omkretsen \(2(4+5)=18\) och arean \(4\cdot5=20\).'))],
          r'\(p=-9\) och \(q=20\).', 'Omkretsen är två gånger summan av sidorna. Vad blir summan och produkten av sidorna?', None,
          formaga=('modellering', 'procedur'))
    ordnad(q, [-9, 20], ['p', 'q'])

    # ================================================================== nivå 3
    assert nara(rotter(-9, 18), [3, 6])
    K(FS, 3, p(r'Ekvationen \(x^2-9x+q=0\) har två rötter, och den ena roten är dubbelt så stor som den andra.') + p(r'Bestäm \(q\).'),
      [li(r'Kalla rötterna \(r\) och \(2r\)', p('Den ena är dubbelt så stor som den andra.')),
       li(r'Summan är \(-p=9\)', al(r'r+2r=9', r'3r=9', r'r=3')),
       li(r'Produkten är \(q\)', mt(r'q=3\cdot6=18')),
       li('Kontroll', p(r'\(x^2-9x+18=(x-3)(x-6)\), och 6 är dubbelt så stort som 3.'))],
      r'\(q=18\)', r'Kalla rötterna \(r\) och \(2r\). Summan av dem är känd, så du kan bestämma \(r\).', 18, formaga=('problemlösning', 'procedur'))

    r1, r2 = rotter(3, -10)
    assert abs(r1 * r1 * r2 + r1 * r2 * r2 - 30) < 1e-9
    K(FS, 3, p(r'Ekvationen \(x^2+3x-10=0\) har rötterna \(x_1\) och \(x_2\).')
      + p(r'Bestäm värdet av \(x_1^2x_2+x_1x_2^2\) utan att lösa ekvationen.'),
      [li(r'Bryt ut \(x_1x_2\)', mt(r'x_1^2x_2+x_1x_2^2=x_1x_2(x_1+x_2)')),
       li(VS, p(r'\(x_1+x_2=-3\) och \(x_1x_2=-10\).')),
       li('Sätt in', mt(r'x_1x_2(x_1+x_2)=-10\cdot(-3)=30')),
       li('Kontroll med rötterna 2 och −5', mt(r'2^2\cdot(-5)+2\cdot(-5)^2=-20+50=30'))],
      'Värdet är 30.', r'Bryt ut en gemensam faktor ur uttrycket. Då ingår bara summan och produkten av rötterna.', 30,
      formaga=('problemlösning', 'procedur'))

    K(FE, 3, p(r'Ekvationen \(x^2+ax+9=0\) har en dubbelrot, det vill säga bara en lösning.') + p(r'Bestäm alla möjliga värden på \(a\).'),
      [li(r'En dubbelrot \(r\) betyder att båda rötterna är \(r\)', p(r'Ekvationen är \((x-r)^2=0\).')),
       li(r'Produkten av rötterna är \(q=9\)', al(r'r\cdot r=9', r'r=3\quad\text{eller}\quad r=-3')),
       li(r'Summan av rötterna är \(-a\)', al(r'r=3:\ -a=6,\ a=-6', r'r=-3:\ -a=-6,\ a=6')),
       li('Kontroll', p(r'\(x^2-6x+9=(x-3)^2\) och \(x^2+6x+9=(x+3)^2\).'))],
      r'\(a=6\) eller \(a=-6\).', r'Om dubbelroten är \(r\) är produkten \(r\cdot r=9\). Vilka tal \(r\) finns? Använd sedan summan.',
      [6, -6], mangd='a', formaga=('problemlösning', 'begrepp'))

    f3 = lambda x: (x + 1) * (x - 6)  # noqa: E731
    svg3 = graf(f3, -2.4, 3.6, -14, 4, range(-2, 4), range(-12, 5, 4), -2.2, 3.6,
                'Del av grafen till y = x² + px + q med symmetrilinjen x = 2,5 streckad. Grafen skär x-axeln där x = −1',
                sym=2.5, etikett='x = 2,5')
    q = K(FG, 3, p(r'Figuren visar en del av grafen till \(y=x^2+px+q\) och symmetrilinjen \(x=2{,}5\). Det andra nollstället '
                   'syns inte.') + svg3 + p(r'Bestäm \(p\) och \(q\).'),
          [li(r'Nollstället \(x=-1\) ligger \(3{,}5\) till vänster om symmetrilinjen', p(r'Det andra ligger \(3{,}5\) till höger: \(2{,}5+3{,}5=6\).')),
           li(VS, al(r'x_1+x_2=-1+6=5\quad\Rightarrow\quad p=-5', r'x_1\cdot x_2=-1\cdot6=-6\quad\Rightarrow\quad q=-6')),
           li('Kontroll', p(r'\(y(0)=q=-6\) stämmer med figuren.'))],
          r'\(p=-5\) och \(q=-6\).', r'Hur långt från symmetrilinjen ligger nollstället \(x=-1\)? Det andra ligger lika långt bort på andra sidan.',
          None, formaga=('begrepp', 'problemlösning'))
    ordnad(q, [-5, -6], ['p', 'q'])

    r1, r2 = rotter(6, 4)
    assert abs((r1 + 1) * (r2 + 1) + 1) < 1e-9
    K(FS, 3, p(r'Ekvationen \(x^2+6x+4=0\) har rötterna \(x_1\) och \(x_2\).')
      + p(r'Bestäm \((x_1+1)(x_2+1)\) utan att lösa ekvationen.'),
      [li('Multiplicera ut parenteserna', mt(r'(x_1+1)(x_2+1)=x_1x_2+x_1+x_2+1')),
       li(VS, p(r'\(x_1+x_2=-6\) och \(x_1x_2=4\).')),
       li('Sätt in', mt(r'4+(-6)+1=-1'))],
      r'\((x_1+1)(x_2+1)=-1\)', r'Multiplicera ut parenteserna. Vilka delar av uttrycket är summan och produkten av rötterna?', -1,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    r1, r2 = rotter(-5, 3)
    assert abs(2 * r1 + 2 * r2 - 10) < 1e-9 and abs(4 * r1 * r2 - 12) < 1e-9
    q = K(FE, 4, p(r'Ekvationen \(x^2-5x+3=0\) har rötterna \(x_1\) och \(x_2\).')
          + p(r'Bestäm \(p\) och \(q\) så att ekvationen \(x^2+px+q=0\) har rötterna \(2x_1\) och \(2x_2\).'),
          [li(VS + ' i den första ekvationen', p(r'\(x_1+x_2=5\) och \(x_1x_2=3\).')),
           li('Summan och produkten av de nya rötterna', al(r'2x_1+2x_2=2(x_1+x_2)=2\cdot5=10', r'2x_1\cdot2x_2=4x_1x_2=4\cdot3=12')),
           li('Den nya ekvationen', p(r'\(-p=10\) och \(q=12\), så \(p=-10\) och \(q=12\): \(x^2-10x+12=0\).'))],
          r'\(p=-10\) och \(q=12\).', r'Bestäm \(x_1+x_2\) och \(x_1x_2\) ur den första ekvationen. Vad blir \(2x_1+2x_2\) och \(2x_1\cdot2x_2\)?',
          None, formaga=('problemlösning', 'procedur'))
    ordnad(q, [-10, 12], ['p', 'q'])

    r1, r2 = rotter(-7, 10)
    assert abs(r1 * r1 + r2 * r2 - 29) < 1e-9
    K(FS, 4, p(r'Ekvationen \(x^2-7x+q=0\) har rötterna \(x_1\) och \(x_2\), och \(x_1^2+x_2^2=29\).') + p(r'Bestäm \(q\).'),
      [li(r'Kvadreringsregeln: \((x_1+x_2)^2=x_1^2+2x_1x_2+x_2^2\)', mt(r'x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2')),
       li(VS, p(r'\(x_1+x_2=7\) och \(x_1x_2=q\).')),
       li(r'Lös ut \(q\)', al(r'29=7^2-2q', r'29=49-2q', r'2q=20', r'q=10')),
       li('Kontroll', p(r'\(x^2-7x+10=(x-2)(x-5)\) och \(2^2+5^2=4+25=29\).'))],
      r'\(q=10\)', r'Skriv \(x_1^2+x_2^2\) med hjälp av \((x_1+x_2)^2\). Då ingår bara summan och produkten.', 10,
      formaga=('problemlösning', 'procedur'))

    r = 'Nej, produkten av rötterna är negativ, så rötterna har olika tecken.'
    K(FS, 4, p(r'Kan ekvationen \(x^2+px+q=0\) ha två positiva rötter om \(q\lt0\)?'),
      [li(VS, p(r'Produkten av rötterna är \(q\).')),
       li(r'Tecknet på produkten när \(q\lt0\)', p('En produkt av två tal är negativ bara om talen har olika tecken. Den ena roten är '
                                                     'positiv och den andra negativ.')),
       li(r'Det finns alltid två rötter när \(q\lt0\)', p(r'\(\left(\frac p2\right)^2-q\gt0\) eftersom \(-q\gt0\). '
                                                             'Ekvationen har två rötter, men de kan aldrig båda vara positiva.'))],
      r, r'Vad säger tecknet på \(q\) om rötterna? Tänk på vad som gäller för en produkt av två positiva tal.', r, fmt='text',
      formaga=('resonemang', 'begrepp'),
      alt=[(r'Ja, om \(p\) är negativt.', r'Ett negativt \(p\) ger positiv summa, men produkten \(q\) är fortfarande negativ.'),
           ('Nej, ekvationen saknar då reella rötter.', r'När \(q\lt0\) är \(\left(\frac p2\right)^2-q\gt0\), så det finns alltid två rötter.'),
           (r, None),
           (r'Ja, om \(p\) är tillräckligt stort.', r'Hur stort \(p\) än är blir produkten av rötterna \(q\), som är negativ.')])

    # ================================================================== nivå 5
    par = [(1, 12), (2, 6), (3, 4)]
    pv = sorted({-(a + b) for a, b in par} | {a + b for a, b in par})
    assert pv == [-13, -8, -7, 7, 8, 13]
    for v in pv:
        rr = rotter(v, 12)
        assert all(abs(x - round(x)) < 1e-9 for x in rr)
    K(FE, 5, p(r'Ekvationen \(x^2+px+12=0\) har två heltalsrötter.') + p(r'Bestäm alla möjliga värden på \(p\).'),
      [li(VS, p(r'Rötterna är heltal med produkten 12, och \(p\) är minus deras summa.')),
       li('Positiva heltalspar med produkten 12', al(r'1\cdot12:\ p=-13', r'2\cdot6:\ p=-8', r'3\cdot4:\ p=-7')),
       li('Negativa heltalspar med produkten 12', al(r'(-1)(-12):\ p=13', r'(-2)(-6):\ p=8', r'(-3)(-4):\ p=7')),
       li('Slutsats', p(r'Sex möjliga värden: \(p=\pm7\), \(p=\pm8\) och \(p=\pm13\). Till exempel ger \(p=-8\) ekvationen '
                        r'\((x-2)(x-6)=0\).'))],
      r'\(p=-13,\ -8,\ -7,\ 7,\ 8\) eller \(13\).',
      'Lista alla par av heltal vars produkt är 12. Glöm inte att två negativa tal också har positiv produkt.', pv, mangd='p',
      formaga=('problemlösning', 'resonemang'))

    r1, r2 = rotter(-3, -1)
    assert abs(r1 ** 2 + r2 ** 2 - 11) < 1e-9 and abs((r1 * r2) ** 2 - 1) < 1e-9
    q = K(FE, 5, p(r'Ekvationen \(x^2-3x-1=0\) har rötterna \(x_1\) och \(x_2\).')
          + p(r'Bestäm \(p\) och \(q\) så att ekvationen \(x^2+px+q=0\) har rötterna \(x_1^2\) och \(x_2^2\).'),
          [li(VS + ' i den första ekvationen', p(r'\(x_1+x_2=3\) och \(x_1x_2=-1\).')),
           li(r'Summan av de nya rötterna: \(x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2\)', mt(r'3^2-2\cdot(-1)=9+2=11')),
           li('Produkten av de nya rötterna', mt(r'x_1^2\cdot x_2^2=(x_1x_2)^2=(-1)^2=1')),
           li('Den nya ekvationen', p(r'\(-p=11\) och \(q=1\), så \(p=-11\) och \(q=1\): \(x^2-11x+1=0\).'))],
          r'\(p=-11\) och \(q=1\).', r'Du behöver summan \(x_1^2+x_2^2\) och produkten \(x_1^2x_2^2\). Skriv båda med \(x_1+x_2\) och \(x_1x_2\).',
          None, formaga=('problemlösning', 'resonemang'))
    ordnad(q, [-11, 1], ['p', 'q'])
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
