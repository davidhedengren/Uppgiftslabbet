"""Påfyllnad Ma2 nollproduktmetoden (8 december 2026), första omgången i den löpande Ma2-påfyllnaden.

Området hade 34 kort (nivå 1–5: 10/7/8/2/2), och nästan alla var nakna ekvationer av samma slag. Här läggs 32
handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2) med tabell, graf, flerval, figur
och egna sammanhang (sten, vattenstråle, rabatter), konstanter som ska bestämmas och ekvationer där man inte får
dela med en faktor. Alla svar räknas om här. Logg: agent/MA2_NOLLPRODUKT_2026-12-08.md.

  python tools/bygg-ma2-nollprodukt-2026-12-08.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad, H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA, ORA, INK, GRON  # noqa: E402

G = Omgang('nollproduktmetoden', 2, K2ABC, 'ma2 nollproduktmetoden 2026-12-08')
K = G.K
FF, FL = 'Nollproduktmetoden i faktoriserad form', 'Faktorisera och lösa med nollproduktmetoden'
NP = r'Nollproduktmetoden: \(A\cdot B=0\) ger \(A=0\) eller \(B=0\)'


def losningar(f, a=-30, b=30, steg=0.5):
    """Alla lösningar med halvtalssteg i [a, b], för kontroll av svaren."""
    ut, x = [], a
    while x <= b:
        if abs(f(x)) < 1e-9:
            ut.append(x)
        x += steg
    return ut


def sett(lista):
    return sorted(lista)


def bygg():
    # ================================================================== nivå 1
    r = r'\((x-3)(x+4)=0\)'
    K(FF, 1, p(r'Vilken av ekvationerna har lösningarna \(x=3\) och \(x=-4\)?'),
      [li(NP, p(r'Varje lösning hör ihop med en faktor som blir 0. \(x=3\) ger faktorn \(x-3\) och \(x=-4\) ger faktorn \(x+4\).')),
       li(r'Kontrollera \((x-3)(x+4)=0\)', al(r'x=3:\ (3-3)(3+4)=0\cdot7=0', r'x=-4:\ (-4-3)(-4+4)=-7\cdot0=0'))],
      r, r'Vilken faktor blir 0 när \(x=3\)? Vilken blir 0 när \(x=-4\)?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\((x+3)(x-4)=0\)', r'Här blir faktorerna 0 när \(x=-3\) och \(x=4\), det vill säga tvärtom mot det som söks.'),
           (r, None),
           (r'\((x-3)(x-4)=0\)', r'Lösningarna blir \(x=3\) och \(x=4\). Faktorn för \(x=-4\) ska vara \(x+4\).'),
           (r'\((x+3)(x+4)=0\)', r'Lösningarna blir \(x=-3\) och \(x=-4\). Faktorn för \(x=3\) ska vara \(x-3\).')])

    f = lambda x: (x + 1) * (x - 2)  # noqa: E731
    xs = [-2, -1, 0, 1, 2, 3]
    assert [f(x) for x in xs] == [4, 0, -2, -2, 0, 4]
    K(FF, 1, p(r'Tabellen visar några värden för andragradsfunktionen \(f\).')
      + tabell([r'\(x\)'] + [str(x).replace('-', '−') for x in xs], [[r'\(f(x)\)'] + [str(f(x)).replace('-', '−') for x in xs]])
      + p(r'Vilka nollställen har \(f\)?'),
      [li(r'Ett nollställe är ett \(x\) där \(f(x)=0\)', p(r'I tabellen är \(f(-1)=0\) och \(f(2)=0\).')),
       li(r'En andragradsfunktion har högst två nollställen', p(r'Det är \(x=-1\) och \(x=2\), och funktionen kan skrivas \(f(x)=(x+1)(x-2)\).'))],
      r'\(x=-1\) och \(x=2\).', r'Leta upp de kolumner där \(f(x)=0\).', sett([-1, 2]), mangd='x', formaga=('begrepp',))

    assert sett(losningar(lambda x: -2 * (x + 7) * (x - 1))) == [-7, 1]
    K(FF, 1, p(r'Lös ekvationen \(-2(x+7)(x-1)=0\).'),
      [li(r'Faktorn \(-2\) kan aldrig bli 0', p('Bara parenteserna kan göra produkten lika med 0.')),
       li(NP, al(r'x+7=0\quad\Rightarrow\quad x=-7', r'x-1=0\quad\Rightarrow\quad x=1'))],
      r'\(x=-7\) och \(x=1\).', r'Talet \(-2\) är också en faktor. Kan den bli 0? Titta sedan på parenteserna.', [-7, 1],
      mangd='x')

    K(FF, 1, p(r'Lös ekvationen \((x+3)^2=0\).'),
      [li(r'Skriv kvadraten som en produkt: \((x+3)^2=(x+3)(x+3)\)', p('Båda faktorerna är likadana.')),
       li(NP, mt(r'x+3=0\quad\Rightarrow\quad x=-3')),
       li('Kontroll', mt(r'(-3+3)^2=0^2=0'))],
      r'\(x=-3\) (ekvationen har bara en lösning).', r'\((x+3)^2=(x+3)(x+3)\). När blir \(x+3\) lika med 0?', -3)

    assert sett(losningar(lambda x: 7 * x + x * x)) == [-7, 0]
    K(FL, 1, p(r'Lös ekvationen \(7x+x^2=0\).'),
      [li(r'Båda termerna innehåller \(x\). Bryt ut \(x\)', mt(r'x(7+x)=0')),
       li(NP, al(r'x=0', r'7+x=0\quad\Rightarrow\quad x=-7'))],
      r'\(x=0\) och \(x=-7\).', r'Båda termerna innehåller \(x\). Bryt ut \(x\) så att vänsterledet blir en produkt.',
      [0, -7], mangd='x')

    assert sett(losningar(lambda x: x * x - 8 * x)) == [0, 8]
    K(FL, 1, p('Om man kvadrerar ett visst tal får man lika mycket som när man multiplicerar talet med 8.')
      + p('Vilka tal kan det vara?'),
      [li(r'Kalla talet \(x\) och ställ upp ekvationen \(x^2=8x\)', p(r'Dela inte med \(x\), då försvinner lösningen \(x=0\).')),
       li(r'Flytta över och bryt ut \(x\)', al(r'x^2-8x=0', r'x(x-8)=0')),
       li(NP, p(r'\(x=0\) eller \(x=8\).')),
       li('Kontroll', p(r'\(8^2=64\) och \(8\cdot8=64\). \(0^2=0\) och \(8\cdot0=0\).'))],
      'Talet är 0 eller 8.', r'Kalla talet \(x\). Talet i kvadrat skrivs \(x^2\) och talet gånger 8 skrivs \(8x\).', [0, 8],
      mangd='tal', formaga=('modellering', 'procedur'))

    h = lambda t: 5 * t * (3 - t)  # noqa: E731
    assert h(3) == 0 and h(0) == 0 and h(1.5) > 0
    K(FF, 1, p(r'En sten kastas rakt upp från marken. Stenens höjd är \(h(t)=5t(3-t)\) meter efter \(t\) sekunder.')
      + p('Efter hur lång tid slår stenen i marken?'),
      [li(r'Stenen är på marken när \(h(t)=0\)', mt('5t(3-t)=0')),
       li(NP, al(r'5t=0\quad\Rightarrow\quad t=0', r'3-t=0\quad\Rightarrow\quad t=3')),
       li(r'Tolka lösningarna', p(r'\(t=0\) är när stenen kastas. Den slår i marken när \(t=3\).'))],
      'Efter 3 s.', r'Stenen är på marken när \(h(t)=0\). Två lösningar: vilken av dem är när den landar?', 3, enhet='s',
      formaga=('modellering', 'procedur'))

    r = r'\(4\)'
    assert (4 - 4) * (4 + 9) == 0
    K(FF, 1, p(r'Vilket av talen är en lösning till ekvationen \((x-4)(x+9)=0\)?'),
      [li(NP, p(r'Faktorn \(x-4\) är 0 när \(x=4\).')),
       li(r'Kontrollera \(x=4\)', mt(r'(4-4)(4+9)=0\cdot13=0'))],
      r'\(x=4\) (den andra lösningen, \(x=-9\), finns inte bland alternativen).',
      r'Sätt in talen ett i taget. Vilket tal gör att en av parenteserna blir 0?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(-4\)', r'\((-4-4)(-4+9)=-8\cdot5=-40\), inte 0. Tecknet är fel.'),
           (r, None),
           (r'\(9\)', r'\((9-4)(9+9)=5\cdot18=90\), inte 0. Lösningen från \(x+9\) är \(x=-9\).'),
           (r'\(36\)', r'36 är produkten av 4 och 9, men produkten av talen i parenteserna har inget med lösningen att göra.')])

    assert sett(losningar(lambda x: (x - 1.5) * (x + 2.5))) == [-2.5, 1.5]
    K(FF, 1, p(r'Bestäm nollställena till funktionen \(f(x)=(x-1{,}5)(x+2{,}5)\).'),
      [li(r'Nollställena är lösningarna till \(f(x)=0\)', mt(r'(x-1{,}5)(x+2{,}5)=0')),
       li(NP, al(r'x-1{,}5=0\quad\Rightarrow\quad x=1{,}5', r'x+2{,}5=0\quad\Rightarrow\quad x=-2{,}5'))],
      r'\(x=1{,}5\) och \(x=-2{,}5\).', r'Sätt \(f(x)=0\). Vilket \(x\) gör \(x-1{,}5\) till 0, och vilket gör \(x+2{,}5\) till 0?',
      [1.5, -2.5], mangd='x')

    assert sett(losningar(lambda x: (x - 5) * (x + 1) * (x + 3))) == [-3, -1, 5]
    K(FF, 1, p(r'Funktionen \(p\) är \(p(x)=(x-5)(x+1)(x+3)\).') + p(r'Bestäm funktionens nollställen.'),
      [li(r'Lös \(p(x)=0\). Här finns tre faktorer', mt('(x-5)(x+1)(x+3)=0')),
       li(NP + ', för varje faktor', al(r'x-5=0\quad\Rightarrow\quad x=5', r'x+1=0\quad\Rightarrow\quad x=-1',
                                         r'x+3=0\quad\Rightarrow\quad x=-3'))],
      r'\(x=5\), \(x=-1\) och \(x=-3\).', r'Produkten är 0 om någon av de tre parenteserna är 0. Varje parentes ger ett nollställe.',
      [5, -1, -3], mangd='x')

    assert sett(losningar(lambda x: (10 - 2 * x) * (x + 3))) == [-3, 5]
    K(FF, 1, p(r'Lös ekvationen \((10-2x)(x+3)=0\).'),
      [li(NP, al(r'10-2x=0', r'10=2x', r'x=5')),
       li(r'Den andra faktorn: \(x+3=0\)', mt('x=-3')),
       li('Kontroll', p(r'\((10-10)(5+3)=0\) och \((10+6)(-3+3)=0\).'))],
      r'\(x=5\) och \(x=-3\).', r'Sätt varje parentes lika med 0. I \(10-2x=0\) kan du först flytta över \(2x\).', [5, -3],
      mangd='x')

    assert sett(losningar(lambda x: x * x - 49)) == [-7, 7]
    K(FL, 1, p(r'Lös ekvationen \(x^2-49=0\) genom att faktorisera vänsterledet.'),
      [li(r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)', mt(r'x^2-49=x^2-7^2=(x+7)(x-7)')),
       li(NP, al(r'(x+7)(x-7)=0', r'x=-7\quad\text{eller}\quad x=7'))],
      r'\(x=-7\) och \(x=7\).', r'\(49=7^2\). Vänsterledet är en skillnad mellan två kvadrater, och då passar konjugatregeln.',
      [-7, 7], mangd='x')

    # ================================================================== nivå 2
    assert sett(losningar(lambda x: 4 * x * x - 20 * x)) == [0, 5]
    K(FL, 2, p(r'Lös ekvationen \(4x^2=20x\).'),
      [li(r'Samla allt i vänsterledet (dela inte med \(x\), då försvinner lösningen \(x=0\))', mt(r'4x^2-20x=0')),
       li(r'Bryt ut den gemensamma faktorn \(4x\)', mt(r'4x(x-5)=0')),
       li(NP, al(r'4x=0\quad\Rightarrow\quad x=0', r'x-5=0\quad\Rightarrow\quad x=5'))],
      r'\(x=0\) och \(x=5\).', r'Flytta \(20x\) till vänsterledet. Vilken är den största gemensamma faktorn i \(4x^2\) och \(20x\)?',
      [0, 5], mangd='x')

    assert sett(losningar(lambda x: x * (2 * x - 1) - 3 * x)) == [0, 2]
    K(FL, 2, p(r'Lös ekvationen \(x(2x-1)=3x\).'),
      [li(r'Multiplicera in \(x\) och samla allt i vänsterledet', al(r'2x^2-x=3x', r'2x^2-4x=0')),
       li(r'Bryt ut \(2x\)', mt(r'2x(x-2)=0')),
       li(NP, p(r'\(x=0\) eller \(x=2\).')),
       li('Kontroll', p(r'\(x=2\): vänsterledet \(2\cdot(4-1)=6\) och högerledet \(3\cdot2=6\). \(x=0\): \(0=0\).'))],
      r'\(x=0\) och \(x=2\).', r'Det är lockande att dela med \(x\), men då försvinner en lösning. Samla allt i vänsterledet i stället.',
      [0, 2], mangd='x')

    assert sett(losningar(lambda x: (x + 4) * (x - 1) - 6 * (x + 4))) == [-4, 7]
    K(FL, 2, p(r'Lös ekvationen \((x+4)(x-1)=6(x+4)\).'),
      [li(r'Flytta över utan att multiplicera ut. Båda termerna har faktorn \(x+4\)', mt(r'(x+4)(x-1)-6(x+4)=0')),
       li(r'Bryt ut \(x+4\)', al(r'(x+4)\bigl((x-1)-6\bigr)=0', r'(x+4)(x-7)=0')),
       li(NP, p(r'\(x=-4\) eller \(x=7\).'))],
      r'\(x=-4\) och \(x=7\).', r'Dela inte med \(x+4\). Flytta \(6(x+4)\) till vänsterledet och bryt ut \(x+4\).', [-4, 7],
      mangd='x')

    fg = lambda x: (x + 1) * (x - 3)  # noqa: E731
    Pl = Plot(-2.6, 4.6, -5, 6, W=380, H=290).axlar(xt=range(-2, 5), yt=range(-4, 7, 2))
    Pl.kurva(fg, 1 - 10 ** 0.5 + 0.02, 1 + 10 ** 0.5 - 0.02)
    svg_g = Pl.svg('Grafen till en andragradsfunktion som skär x-axeln där x = −1 och x = 3 och y-axeln där y = −3')
    r = r'\(y=(x+1)(x-3)\)'
    K(FF, 2, p('Figuren visar grafen till en andragradsfunktion.') + svg_g + p('Vilken funktion har grafen?'),
      [li('Läs av nollställena', p(r'Grafen skär \(x\)-axeln där \(x=-1\) och \(x=3\).')),
       li(NP + ', baklänges', p(r'\(x=-1\) ger faktorn \(x+1\) och \(x=3\) ger faktorn \(x-3\).')),
       li(r'Kontrollera skärningen med \(y\)-axeln', mt(r'y(0)=(0+1)(0-3)=-3'))],
      r, r'Var skär grafen \(x\)-axeln? Vilka faktorer blir 0 just där?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=(x-1)(x+3)\)', r'Den grafen skär \(x\)-axeln där \(x=1\) och \(x=-3\). Tecknen i parenteserna är omvända.'),
           (r'\(y=(x+1)(x+3)\)', r'Den grafen skär \(x\)-axeln där \(x=-1\) och \(x=-3\), båda till vänster om \(y\)-axeln.'),
           (r, None),
           (r'\(y=x(x-3)\)', r'Den grafen går genom origo, eftersom \(x=0\) gör produkten 0. Grafen i figuren gör inte det.')])

    assert sett(losningar(lambda x: x ** 3 + 5 * x * x)) == [-5, 0]
    K(FL, 2, p(r'Lös ekvationen \(x^3+5x^2=0\).'),
      [li(r'Bryt ut den gemensamma faktorn \(x^2\)', mt(r'x^2(x+5)=0')),
       li(NP, al(r'x^2=0\quad\Rightarrow\quad x=0', r'x+5=0\quad\Rightarrow\quad x=-5'))],
      r'\(x=0\) och \(x=-5\).', r'Båda termerna innehåller \(x^2\). Bryt ut den största gemensamma faktorn.', [0, -5],
      mangd='x')

    y = lambda x: 0.5 * x - 0.05 * x * x  # noqa: E731
    assert abs(y(10)) < 1e-12 and y(5) > 0
    K(FL, 2, p(r'Vattnet från en trädgårdsslang följer kurvan \(y=0{,}5x-0{,}05x^2\), där \(x\) är avståndet längs marken '
               r'och \(y\) är höjden över marken, båda i meter. Slangen hålls vid marken.') + p('Hur långt bort landar vattnet?'),
      [li(r'Vattnet är vid marken när \(y=0\)', mt(r'0{,}5x-0{,}05x^2=0')),
       li(r'Bryt ut \(x\)', mt(r'x(0{,}5-0{,}05x)=0')),
       li(NP, al(r'x=0\quad\text{(vid slangen)}', r'0{,}5-0{,}05x=0', r'x=\frac{0{,}5}{0{,}05}=10'))],
      'Vattnet landar 10 m bort.', r'Vattnet är vid marken när \(y=0\). Bryt ut \(x\). Vilken lösning hör till slangen?', 10,
      enhet='m', formaga=('modellering', 'procedur'))

    def rabatter():
        from a_uppgifter_hjalp import svg, tt, polygon
        b = [polygon([(30, 40), (250, 40), (250, 100), (30, 100)], '#e8f4ea', GRON, 2),
             polygon([(30, 130), (250, 130), (250, 220), (30, 220)], '#fdeedd', ORA, 2),
             tt(140, 32, 'x m', 14, 'middle', INK, False, True), tt(258, 75, '3 m', 14, 'start', INK, False, True),
             tt(140, 122, 'x m', 14, 'middle', INK, False, True), tt(258, 180, '(x − 4) m', 14, 'start', INK, False, True),
             tt(140, 76, 'A', 15, 'middle', GRON, True), tt(140, 181, 'B', 15, 'middle', ORA, True)]
        return svg(340, 240, ''.join(b), 'Två rektangulära rabatter A och B med samma längd x m. A är 3 m bred och B är x − 4 m bred')
    assert sett(losningar(lambda x: x * (x - 4) - 3 * x)) == [0, 7]
    K(FL, 2, p('Två rektangulära rabatter A och B är lika långa. Rabatterna har lika stor area.') + rabatter()
      + p('Hur långa är rabatterna?'),
      [li(r'Rektangelns area är längden gånger bredden: \(\text{area}=lb\)', al(r'\text{A: }3x', r'\text{B: }x(x-4)', r'x(x-4)=3x')),
       li(r'Samla allt i vänsterledet och bryt ut \(x\)', al(r'x^2-4x-3x=0', r'x^2-7x=0', r'x(x-7)=0')),
       li(NP, p(r'\(x=0\) eller \(x=7\). En rabatt kan inte ha längden 0, så \(x=7\).')),
       li('Kontroll', p(r'A: \(3\cdot7=21\) m². B: \(7\cdot3=21\) m².'))],
      'Rabatterna är 7 m långa.', r'Skriv areorna med \(x\) och sätt dem lika. Dela inte med \(x\), utan bryt ut det.', 7,
      enhet='m', formaga=('modellering', 'procedur'))

    assert sett(losningar(lambda x: (x + 2) ** 2 - (x + 2))) == [-2, -1]
    K(FL, 2, p(r'Lös ekvationen \((x+2)^2=x+2\).'),
      [li(r'Flytta över. Båda termerna innehåller faktorn \(x+2\)', mt(r'(x+2)^2-(x+2)=0')),
       li(r'Bryt ut \(x+2\)', al(r'(x+2)\bigl((x+2)-1\bigr)=0', r'(x+2)(x+1)=0')),
       li(NP, p(r'\(x=-2\) eller \(x=-1\).')),
       li('Kontroll', p(r'\(x=-1\): \((-1+2)^2=1\) och \(-1+2=1\).'))],
      r'\(x=-2\) och \(x=-1\).', r'Tänk på \(x+2\) som en enda faktor. Flytta över allt och bryt ut \(x+2\).', [-2, -1],
      mangd='x')

    assert (2 * 3 - 6) * (3 + 1) == 0
    K(FF, 2, p(r'Ekvationen \((2x-a)(x+1)=0\), där \(a\) är en konstant, har lösningen \(x=3\).') + p(r'Bestäm \(a\).'),
      [li(r'Sätt in \(x=3\) i den andra faktorn: \(3+1=4\ne0\)', p(r'Då måste den första faktorn vara 0 när \(x=3\).')),
       li(r'Lös \(2\cdot3-a=0\)', al(r'6-a=0', r'a=6')),
       li('Kontroll', mt(r'(2\cdot3-6)(3+1)=0\cdot4=0'))],
      r'\(a=6\).', r'Sätt in \(x=3\). Vilken av faktorerna måste då vara 0?', 6, formaga=('begrepp', 'procedur'))

    r = r'\(x=0\)'
    K(FL, 2, p(r'Ola löser ekvationen \(x^2=6x\) genom att dela båda leden med \(x\). Han får \(x=6\).')
      + p('Vilken lösning har han missat?'),
      [li(r'Rätt metod: samla allt och bryt ut \(x\)', al(r'x^2-6x=0', r'x(x-6)=0')),
       li(NP, p(r'\(x=0\) eller \(x=6\).')),
       li(r'Varför försvinner \(x=0\)?', p(r'Man får inte dela med 0. När Ola delar med \(x\) antar han att \(x\ne0\).'))],
      r, r'Pröva att sätta in \(x=0\) i \(x^2=6x\). Varför får man inte dela med \(x\)?', r, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(x=-6\)', r'\((-6)^2=36\) men \(6\cdot(-6)=-36\). Talet \(-6\) är ingen lösning.'),
           (r'\(x=1\)', r'\(1^2=1\) men \(6\cdot1=6\). Talet 1 är ingen lösning.'),
           (r, None),
           ('Ingen, ekvationen har bara lösningen \\(x=6\\)', r'Även \(x=0\) fungerar: \(0^2=0\) och \(6\cdot0=0\).')])

    # ================================================================== nivå 3
    assert sett(losningar(lambda x: x ** 4 - 16 * x * x)) == [-4, 0, 4]
    K(FL, 3, p(r'Lös ekvationen \(x^4-16x^2=0\).'),
      [li(r'Bryt ut den gemensamma faktorn \(x^2\)', mt(r'x^2(x^2-16)=0')),
       li(r'Konjugatregeln: \(x^2-16=(x+4)(x-4)\)', mt(r'x^2(x+4)(x-4)=0')),
       li(NP, al(r'x^2=0\quad\Rightarrow\quad x=0', r'x+4=0\quad\Rightarrow\quad x=-4', r'x-4=0\quad\Rightarrow\quad x=4'))],
      r'\(x=0\), \(x=-4\) och \(x=4\).', r'Bryt först ut \(x^2\). Kan den andra faktorn faktoriseras vidare?', [0, -4, 4],
      mangd='x', formaga=('procedur',))

    f3 = lambda x: (x - 3) * (x + 1)  # noqa: E731
    g3 = lambda x: x - 3  # noqa: E731
    assert sett(losningar(lambda x: f3(x) - g3(x))) == [0, 3]
    Pl = Plot(-2.6, 5.4, -5, 6, W=390, H=300).axlar(xt=range(-2, 6), yt=range(-4, 7, 2))
    Pl.kurva(f3, 1 - 10 ** 0.5 + 0.02, 1 + 10 ** 0.5 - 0.02).kurva(g3, -2, 5.4, color=ORA)
    Pl.text(-0.9, 5.2, 'y = f(x)', BLA, 14).text(4.5, -1.7, 'y = g(x)', ORA, 14)
    svg3 = Pl.svg('Graferna till f(x) = (x − 3)(x + 1), en parabel, och g(x) = x − 3, en rät linje, som skär varandra i två punkter')
    K(FL, 3, p(r'Figuren visar graferna till \(f(x)=(x-3)(x+1)\) och \(g(x)=x-3\).') + svg3
      + p(r'Bestäm algebraiskt \(x\)-koordinaterna för grafernas skärningspunkter.'),
      [li(r'Graferna skär varandra där \(f(x)=g(x)\)', mt(r'(x-3)(x+1)=x-3')),
       li(r'Flytta över och bryt ut \(x-3\)', al(r'(x-3)(x+1)-(x-3)=0', r'(x-3)\bigl((x+1)-1\bigr)=0', r'(x-3)\cdot x=0')),
       li(NP, p(r'\(x=0\) eller \(x=3\). Det stämmer med figuren.'))],
      r'\(x=0\) och \(x=3\).', r'Sätt \(f(x)=g(x)\). Båda leden innehåller faktorn \(x-3\), så dela inte med den.', [0, 3],
      mangd='x', formaga=('procedur', 'begrepp'))

    K(FF, 3, p(r'Ekvationen \((x-2)(x+k)=0\), där \(k\) är en konstant, har bara en lösning.') + p(r'Bestäm \(k\).'),
      [li(NP, p(r'Lösningarna är \(x=2\) och \(x=-k\).')),
       li('Bara en lösning betyder att de två lösningarna är samma tal', al(r'-k=2', r'k=-2')),
       li('Kontroll', p(r'\((x-2)(x-2)=(x-2)^2=0\) har bara lösningen \(x=2\).'))],
      r'\(k=-2\).', r'Vilka två lösningar får man med nollproduktmetoden? När blir de lika?', -2, formaga=('begrepp', 'resonemang'))

    assert 36 - 6 * 6 == 0 and sett(losningar(lambda x: x * x + 6 * x)) == [-6, 0]
    q = K(FL, 3, p(r'Ekvationen \(x^2+kx=0\), där \(k\) är en konstant, har lösningen \(x=-6\).')
          + p(r'Bestäm \(k\) och ekvationens andra lösning.'),
          [li(r'Sätt in \(x=-6\)', al(r'(-6)^2+k\cdot(-6)=0', r'36-6k=0', r'k=6')),
           li(r'Bryt ut \(x\) i \(x^2+6x=0\)', mt(r'x(x+6)=0')),
           li(NP, p(r'\(x=0\) eller \(x=-6\). Den andra lösningen är \(x=0\).'))],
          r'\(k=6\), och den andra lösningen är \(x=0\).',
          r'Sätt in \(x=-6\) och lös ut \(k\). Bryt sedan ut \(x\). Vilken lösning har alla ekvationer av formen \(x^2+kx=0\)?',
          None, formaga=('procedur', 'begrepp'))
    ordnad(q, [6, 0], ['k =', 'andra lösningen x ='])

    assert sett(losningar(lambda x: (2 * x - 1) ** 2 - (2 * x - 1) * (x + 3))) == [0.5, 4]
    K(FL, 3, p(r'Lös ekvationen \((2x-1)^2=(2x-1)(x+3)\).'),
      [li(r'Flytta över utan att multiplicera ut', mt(r'(2x-1)^2-(2x-1)(x+3)=0')),
       li(r'Bryt ut \(2x-1\)', al(r'(2x-1)\bigl((2x-1)-(x+3)\bigr)=0', r'(2x-1)(x-4)=0')),
       li(NP, al(r'2x-1=0\quad\Rightarrow\quad x=0{,}5', r'x-4=0\quad\Rightarrow\quad x=4'))],
      r'\(x=0{,}5\) och \(x=4\).', r'Båda leden innehåller faktorn \(2x-1\). Flytta över allt och bryt ut den. Se upp med tecknen.',
      [0.5, 4], mangd='x')

    # ================================================================== nivå 4
    v = lambda x: (x - 1) * (x + 2) - (x - 1) * (x + 2) * (x - 4)  # noqa: E731
    assert sett(losningar(v)) == [-2, 1, 5]
    K(FF, 4, p(r'Lös ekvationen') + p(r'\[(x-1)(x+2)=(x-1)(x+2)(x-4).\]'),
      [li(r'Flytta över. Båda termerna har faktorn \((x-1)(x+2)\)', mt(r'(x-1)(x+2)-(x-1)(x+2)(x-4)=0')),
       li(r'Bryt ut \((x-1)(x+2)\)', al(r'(x-1)(x+2)\bigl(1-(x-4)\bigr)=0', r'(x-1)(x+2)(5-x)=0')),
       li(NP + ', tre faktorer', p(r'\(x=1\), \(x=-2\) eller \(x=5\).')),
       li('Kontroll', p(r'\(x=5\): vänsterledet \(4\cdot7=28\) och högerledet \(4\cdot7\cdot1=28\).'))],
      r'\(x=1\), \(x=-2\) och \(x=5\).',
      r'Om du delar med \((x-1)(x+2)\) försvinner två lösningar. Flytta över allt och bryt ut den gemensamma produkten.',
      [1, -2, 5], mangd='x', formaga=('procedur', 'resonemang'))

    assert 5 ** 3 - 25 * 5 == 0 and sett(losningar(lambda x: x ** 3 - 25 * x)) == [-5, 0, 5]
    K(FL, 4, p(r'Ekvationen \(x^3-ax=0\), där \(a\) är en konstant, har lösningen \(x=5\).') + p('Lös ekvationen.'),
      [li(r'Sätt in \(x=5\) och bestäm \(a\)', al(r'5^3-a\cdot5=0', r'125=5a', r'a=25')),
       li(r'Bryt ut \(x\) och använd konjugatregeln: \(x^2-25=(x+5)(x-5)\)', al(r'x^3-25x=0', r'x(x^2-25)=0', r'x(x+5)(x-5)=0')),
       li(NP, p(r'\(x=0\), \(x=-5\) eller \(x=5\).'))],
      r'\(x=0\), \(x=-5\) och \(x=5\).', r'Bestäm först \(a\) genom att sätta in \(x=5\). Bryt sedan ut \(x\).', [0, -5, 5],
      mangd='x', formaga=('procedur', 'problemlösning'))

    assert sett(losningar(lambda x: x * x * (x - 3) - 4 * (x - 3))) == [-2, 2, 3]
    K(FL, 4, p(r'Lös ekvationen \(x^2(x-3)=4(x-3)\).'),
      [li(r'Flytta över och bryt ut \(x-3\)', al(r'x^2(x-3)-4(x-3)=0', r'(x-3)(x^2-4)=0')),
       li(r'Konjugatregeln: \(x^2-4=(x+2)(x-2)\)', mt(r'(x-3)(x+2)(x-2)=0')),
       li(NP, p(r'\(x=3\), \(x=-2\) eller \(x=2\).'))],
      r'\(x=3\), \(x=-2\) och \(x=2\).',
      r'Om du delar med \(x-3\) tappar du en lösning. Bryt ut \(x-3\) och se om den andra faktorn går att faktorisera.',
      [3, -2, 2], mangd='x', formaga=('procedur', 'resonemang'))

    # ================================================================== nivå 5
    def antal(a):
        s = {3.0}
        if a > 0:
            s |= {a ** 0.5, -a ** 0.5}
        elif a == 0:
            s |= {0.0}
        return len(s)
    assert [antal(a) for a in (-4, 0, 4, 9, 10)] == [1, 2, 3, 2, 3]
    r = r'\(a\gt 0\) och \(a\ne 9\)'
    K(FF, 5, p(r'Ekvationen \((x^2-a)(x-3)=0\), där \(a\) är en konstant, ska ha exakt tre olika lösningar.')
      + p(r'För vilka värden på \(a\) gäller det?'),
      [li(NP, p(r'Faktorn \(x-3\) ger alltid lösningen \(x=3\). Faktorn \(x^2-a\) ger lösningarna till \(x^2=a\).')),
       li(r'Antal lösningar till \(x^2=a\)', p(r'Om \(a\gt0\) finns två lösningar, \(x=\pm\sqrt a\). Om \(a=0\) finns bara \(x=0\). '
                                             r'Om \(a\lt0\) finns inga lösningar.')),
       li(r'Ingen av \(\pm\sqrt a\) får vara 3', p(r'Om \(a=9\) blir lösningarna \(\pm3\), och \(x=3\) finns redan. Då finns bara två olika lösningar.')),
       li('Slutsats', p(r'Tre olika lösningar när \(a\gt0\) och \(a\ne9\).'))],
      r, r'Hur många lösningar har \(x^2=a\) för olika \(a\)? Kan någon av dem sammanfalla med \(x=3\)?', r, fmt='text',
      formaga=('resonemang', 'problemlösning'),
      alt=[(r'\(a\gt 0\)', r'Om \(a=9\) blir lösningarna \(-3\), \(3\) och \(3\), det vill säga bara två olika lösningar.'),
           (r'\(a\ge 0\)', r'Om \(a=0\) ger \(x^2=0\) bara \(x=0\), så ekvationen får två lösningar. \(a=9\) fungerar inte heller.'),
           (r, None),
           (r'\(a\ne 0\) och \(a\ne 9\)', r'Om \(a\lt0\) saknar \(x^2=a\) lösningar, och då finns bara lösningen \(x=3\).')])

    w = lambda x: (x - 2) * (x - 3) - (x - 2) * (2 * x - 5)  # noqa: E731
    assert sett(losningar(w)) == [2]
    assert sett(losningar(lambda x: (x - 1) * (x - 3) - (x - 1) * (2 * x - 5))) == [1, 2]
    K(FF, 5, p(r'Ekvationen \((x-a)(x-3)=(x-a)(2x-5)\), där \(a\) är en konstant, har bara en lösning.') + p(r'Bestäm \(a\).'),
      [li(r'Flytta över och bryt ut \(x-a\)', al(r'(x-a)\bigl((x-3)-(2x-5)\bigr)=0', r'(x-a)(2-x)=0')),
       li(NP, p(r'Lösningarna är \(x=a\) och \(x=2\).')),
       li('Bara en lösning: de två lösningarna sammanfaller', p(r'\(a=2\). Då blir ekvationen \((x-2)(2-x)=0\) med bara lösningen \(x=2\).')),
       li(r'Jämför med ett annat \(a\), till exempel \(a=1\)', p(r'Då finns två lösningar, \(x=1\) och \(x=2\).'))],
      r'\(a=2\).', r'Flytta över allt och bryt ut \(x-a\). Vilka två lösningar får du, och när är de samma tal?', 2,
      formaga=('resonemang', 'problemlösning'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
