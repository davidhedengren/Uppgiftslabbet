"""Påfyllnad Ma2 andragradsfunktioner (9 december 2026), omgång 11 i den löpande Ma2-påfyllnaden.

Området hade 42 kort (Ma2a, Ma2b och Ma2c). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2): läsa av nollställen och maximipunkt i en graf, största eller minsta värde, funktionsvärden,
skärning med y-axeln, symmetrilinjen ur nollställen, minsta värde ur en tabell, vilken punkt som ligger på grafen,
parametern c och förskjutning, extrempunkt via nollställen och pq-formeln, funktion ur nollställen och en punkt,
a ur graf, villkor på c för inga nollställen, kastbana, bro formad som en parabel, tangent och parameterfamiljer.
Alla svar räknas om här. Logg: agent/MA2_ANDRAGRADSFUNKTIONER_2026-12-09.md.

  python tools/bygg-ma2-andragradsfunktioner-2026-12-09.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, ORA, BLA, GRA, INK  # noqa: E402

G = Omgang('andragradsfunktioner', 2, K2ABC, 'ma2 andragradsfunktioner 2026-12-09')
K = G.K
E, N, P = 'Egenskaper och funktionsvärden', 'Bestämma andragradsfunktion från nollställen', 'Parameterfamiljer av andragradsfunktioner'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
SYM = r'Symmetrilinjen ligger mitt mellan nollställena: \(x=\frac{x_1+x_2}{2}\)'
FAK = r'Nollställena \(x_1\) och \(x_2\) ger \(f(x)=a(x-x_1)(x-x_2)\)'


def los(f, kand):
    for x in kand:
        assert abs(f(x)) < 1e-9, (x, f(x))
    return sorted(kand)


def poly(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='förenklat_polynom')
    return q


def lika(f, g):
    for x in (-3.7, -1, 0, 0.5, 2, 6.1):
        assert abs(f(x) - g(x)) < 1e-9, (x, f(x), g(x))


def bygg():
    # ================================================================== nivå 1
    f = lambda x: x * x + 2 * x - 8  # noqa: E731
    Pl = Plot(-5.5, 3.5, -10, 8, W=380, H=340).axlar(xt=range(-5, 4), yt=range(-10, 9, 2))
    Pl.kurva(f, -5.5, 3.5, BLA)
    fig = Pl.svg('Grafen till en uppåtvänd parabel som skär x-axeln i två punkter')
    K(E, 1, p(r'Figuren visar grafen till \(f(x)=x^2+2x-8\).') + fig + p('Läs av funktionens nollställen.'),
      [li(r'Nollställena är där grafen skär \(x\)-axeln', p(r'Grafen skär \(x\)-axeln när \(x=-4\) och \(x=2\).')),
       li(r'Kontroll: \(f(-4)\) och \(f(2)\)', mt(r'f(-4)=16-8-8=0,\qquad f(2)=4+4-8=0'))],
      r'Nollställena är \(x=-4\) och \(x=2\).', r'Nollställena är de \(x\)-värden där \(f(x)=0\). Var skär grafen \(x\)-axeln?',
      los(f, [-4, 2]), mangd='x', formaga=('begrepp',))

    f = lambda x: -x * x + 4 * x + 1  # noqa: E731
    Pl = Plot(-1.5, 5.5, -5, 7, W=380, H=320).axlar(xt=range(-1, 6), yt=range(-4, 7))
    Pl.kurva(f, -1.3, 5.3, BLA)
    fig = Pl.svg('Grafen till en nedåtvänd parabel med en maximipunkt')
    assert f(2) == 5
    q = K(E, 1, p(r'Figuren visar grafen till funktionen \(f\).') + fig + p('Bestäm koordinaterna för grafens maximipunkt.'),
          [li('Maximipunkten är grafens högsta punkt', p(r'Den ligger där \(x=2\) och \(y=5\).')),
           li(r'Kontroll med \(f(x)=-x^2+4x+1\)', mt(r'f(2)=-4+8+1=5'))],
          r'Maximipunkten är \((2,\ 5)\).', r'Leta upp grafens högsta punkt. Läs av \(x\) och \(y\) där.', [2, 5], formaga=('begrepp',))
    ordnad(q, [2, 5], [r'\(x\)', r'\(y\)'])

    r = 'Ett största värde'
    K(E, 1, p(r'Har funktionen \(f(x)=5-2x^2\) ett största eller ett minsta värde?'),
      [li(r'Koefficienten framför \(x^2\) är \(-2\)', p('Den är negativ, så parabeln är nedåtvänd.')),
       li('En nedåtvänd parabel har en högsta punkt', p(r'Funktionen har ett största värde, \(f(0)=5\), men inget minsta värde.'))],
      'Funktionen har ett största värde.', r'Är koefficienten framför \(x^2\) positiv eller negativ? Hur ser parabeln då ut?', r, fmt='text',
      formaga=('begrepp',),
      alt=[('Ett minsta värde', r'Koefficienten framför \(x^2\) är \(-2\). Parabeln är nedåtvänd och har ingen lägsta punkt.'),
           ('Både ett största och ett minsta värde', 'En parabel har bara en vändpunkt. Den nedåtvända fortsätter nedåt åt båda hållen.'),
           (r, None),
           ('Inget av dem', r'Parabeln är nedåtvänd, så den har en högsta punkt. Största värdet är \(f(0)=5\).')])

    assert 2 * 4 + 10 + 1 == 19
    K(E, 1, p(r'Funktionen är \(f(x)=2x^2-5x+1\). Bestäm \(f(-2)\).'),
      [li(r'Sätt in \(x=-2\) med parentes', mt(r'f(-2)=2\cdot(-2)^2-5\cdot(-2)+1')),
       li(r'\((-2)^2=4\) och \(-5\cdot(-2)=10\)', mt(r'f(-2)=8+10+1=19'))],
      r'\(f(-2)=19\)', r'Sätt in \(-2\) inom parentes. Vad blir \((-2)^2\) och \(-5\cdot(-2)\)?', 19)

    K(E, 1, p(r'Var skär grafen till \(f(x)=(x+3)(x-4)\) \(y\)-axeln? Ange \(y\)-värdet.'),
      [li(r'På \(y\)-axeln är \(x=0\)', mt(r'f(0)=(0+3)(0-4)')),
       li('Beräkna', mt(r'f(0)=3\cdot(-4)=-12'))],
      r'Grafen skär \(y\)-axeln i \(y=-12\).', r'Vilket \(x\)-värde har alla punkter på \(y\)-axeln? Sätt in det i funktionen.', -12)

    K(E, 1, p(r'En andragradsfunktion har nollställena \(x=-3\) och \(x=7\). Bestäm symmetrilinjen.'),
      [li(SYM, mt(r'x=\frac{-3+7}{2}=\frac42=2')),
       li('Tolka', p(r'Grafen är spegelsymmetrisk kring linjen \(x=2\).'))],
      r'Symmetrilinjen är \(x=2\).', r'Symmetrilinjen ligger mitt emellan nollställena. Vilket tal ligger mitt emellan \(-3\) och 7?', 2,
      kg=r'Ange \(x\)-värdet.')

    f = lambda x: 3 * (x + 4) * (x - 1.5)  # noqa: E731
    K(N, 1, p(r'Funktionen är \(f(x)=3(x+4)(x-1{,}5)\). Ange nollställena.'),
      [li(r'Nollproduktmetoden: \(a\cdot b=0\) när \(a=0\) eller \(b=0\)', mt(r'x+4=0\quad\text{eller}\quad x-1{,}5=0')),
       li('Lös båda', mt(r'x=-4\quad\text{eller}\quad x=1{,}5')),
       li('Faktorn 3', p('Faktorn 3 kan aldrig bli 0 och påverkar inte nollställena.'))],
      r'Nollställena är \(x=-4\) och \(x=1{,}5\).', r'När är en produkt lika med noll? Sätt varje parentes lika med noll.',
      los(f, [-4, 1.5]), mangd='x')

    r = r'\(f(x)=(x-2)(x+5)\)'
    K(N, 1, p(r'Vilken funktion har nollställena \(x=2\) och \(x=-5\)?'),
      [li(FAK, p(r'Med \(x_1=2\) och \(x_2=-5\) blir faktorerna \(x-2\) och \(x-(-5)=x+5\).')),
       li('Kontroll', mt(r'f(2)=0\cdot7=0,\qquad f(-5)=(-7)\cdot0=0'))],
      r, r'Vilken faktor blir noll när \(x=2\)? Vilken blir noll när \(x=-5\)?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=(x+2)(x-5)\)', r'Den har nollställena \(x=-2\) och \(x=5\). Tecknen i parenteserna ska vara de motsatta.'),
           (r'\(f(x)=(x-2)(x-5)\)', r'\(x-5=0\) ger \(x=5\), inte \(x=-5\).'),
           (r, None),
           (r'\(f(x)=x^2-10\)', r'\(f(2)=4-10=-6\), så \(x=2\) är inget nollställe.')])

    f = lambda x: x * x - 6 * x + 4  # noqa: E731
    Tb = tabell([r'\(x\)', '1', '2', '3', '4', '5'], [[r'\(f(x)\)'] + [str(f(x)) for x in range(1, 6)]])
    assert [f(x) for x in range(1, 6)] == [-1, -4, -5, -4, -1]
    K(E, 1, p(r'Tabellen visar några värden för andragradsfunktionen \(f\).') + Tb + p('Bestäm funktionens minsta värde.'),
      [li(r'Värdena är symmetriska kring \(x=3\)', p(r'\(f(2)=f(4)=-4\) och \(f(1)=f(5)=-1\). Symmetrilinjen är \(x=3\).')),
       li(r'Minsta värdet finns på symmetrilinjen', mt(r'f(3)=-5'))],
      r'Det minsta värdet är \(-5\).', r'Vilka \(x\)-värden ger samma funktionsvärde? Var ligger då symmetrilinjen?', -5)

    r = r'\((2,\ -2)\)'
    assert 4 - 6 == -2 and 1 - 3 != 2 and 9 - 9 != 9 and 1 + 3 != -2
    K(E, 1, p(r'Vilken av punkterna ligger på grafen till \(y=x^2-3x\)?'),
      [li(r'En punkt \((a,\ b)\) ligger på grafen om \(b=a^2-3a\)', p(r'Sätt in punktens \(x\)-koordinat och jämför med \(y\)-koordinaten.')),
       li(r'Pröva \((2,\ -2)\)', mt(r'2^2-3\cdot2=4-6=-2'))],
      r'Punkten \((2,\ -2)\) ligger på grafen.', r'Sätt in punktens \(x\)-koordinat i \(x^2-3x\). Blir det punktens \(y\)-koordinat?', r,
      fmt='text', formaga=('begrepp',),
      alt=[(r'\((1,\ 2)\)', r'\(1^2-3\cdot1=-2\), inte 2.'),
           (r'\((3,\ 9)\)', r'\(3^2-3\cdot3=0\), inte 9.'),
           (r, None),
           (r'\((-1,\ -2)\)', r'\((-1)^2-3\cdot(-1)=1+3=4\), inte \(-2\).')])

    K(P, 1, p(r'Grafen till \(f(x)=x^2+c\) går genom punkten \((4,\ 6)\). Bestäm \(c\).'),
      [li(r'Sätt in \(x=4\) och \(f(x)=6\)', mt(r'4^2+c=6')),
       li(r'Lös ut \(c\)', mt(r'16+c=6\quad\Rightarrow\quad c=-10'))],
      r'\(c=-10\)', r'Sätt in punktens koordinater i \(f(x)=x^2+c\) och lös ut \(c\).', -10)

    r = 'Grafen flyttas uppåt'
    K(P, 1, p(r'Hur ändras grafen till \(y=x^2+c\) när \(c\) ökar?'),
      [li(r'\(c\) läggs till varje funktionsvärde', p(r'Om \(c\) ökar med 1 blir varje \(y\)-värde 1 större.')),
       li('Formen är densamma', p(r'Koefficienten framför \(x^2\) är fortfarande 1. Hela parabeln flyttas uppåt längs \(y\)-axeln.'))],
      'Grafen flyttas uppåt.', r'Vad händer med \(y\)-värdet för ett visst \(x\) när \(c\) blir större?', r, fmt='text', formaga=('begrepp',),
      alt=[('Grafen blir smalare', r'Det är koefficienten framför \(x^2\) som avgör hur smal parabeln är. \(c\) ändrar inte formen.'),
           ('Grafen flyttas åt höger', r'Symmetrilinjen är \(x=0\) för alla \(c\), så grafen flyttas inte i sidled.'),
           (r, None),
           ('Grafen blir nedåtvänd', r'Koefficienten framför \(x^2\) är 1, så parabeln är alltid uppåtvänd.')])

    # ================================================================== nivå 2
    f = lambda x: x * x - 10 * x + 21  # noqa: E731
    assert los(f, [3, 7]) == [3, 7] and f(5) == -4
    q = K(E, 2, p(r'Bestäm koordinaterna för minimipunkten till \(f(x)=x^2-10x+21\).'),
          [li(PQ, al(r'x=5\pm\sqrt{25-21}=5\pm2', r'x_1=3,\qquad x_2=7')),
           li(SYM, mt(r'x=\frac{3+7}{2}=5')),
           li(r'Minsta värdet \(f(5)\)', mt(r'f(5)=25-50+21=-4'))],
          r'Minimipunkten är \((5,\ -4)\).', r'Bestäm nollställena med pq-formeln. Minimipunkten ligger mitt emellan dem.', [5, -4])
    ordnad(q, [5, -4], [r'\(x\)', r'\(y\)'])

    f = lambda x: -x * x + 4 * x + 12  # noqa: E731
    assert los(f, [-2, 6]) == [-2, 6] and f(2) == 16
    K(E, 2, p(r'Bestäm det största värdet av \(f(x)=-x^2+4x+12\).'),
      [li(r'Nollställen: \(-x^2+4x+12=0\) ger \(x^2-4x-12=0\)', al(r'x=2\pm\sqrt{4+12}=2\pm4', r'x_1=-2,\qquad x_2=6')),
       li(SYM, mt(r'x=\frac{-2+6}{2}=2')),
       li(r'Största värdet \(f(2)\)', mt(r'f(2)=-4+8+12=16'))],
      'Det största värdet är 16.', r'Multiplicera med \(-1\) och lös \(f(x)=0\) med pq-formeln. Var mellan nollställena finns det största värdet?', 16)

    f = lambda x: x * x + 3 * x - 18  # noqa: E731
    K(E, 2, p(r'För vilka \(x\) har \(f(x)=x^2+3x-4\) värdet 14?'),
      [li(r'Sätt \(f(x)=14\) och samla allt i ett led', mt(r'x^2+3x-4=14\quad\Rightarrow\quad x^2+3x-18=0')),
       li(PQ, al(r'x=-1{,}5\pm\sqrt{2{,}25+18}=-1{,}5\pm4{,}5', r'x_1=-6,\qquad x_2=3')),
       li(r'Kontroll med \(x=3\)', mt(r'9+9-4=14'))],
      r'\(x=-6\) och \(x=3\).', r'Sätt \(x^2+3x-4=14\) och flytta över 14 så att högerledet blir 0.', los(f, [-6, 3]), mangd='x')

    lika(lambda x: -2 * (x + 2) * (x - 3), lambda x: -2 * x * x + 2 * x + 12)
    q = K(N, 2, p(r'En andragradsfunktion har nollställena \(x=-2\) och \(x=3\), och grafen går genom \((0,\ 12)\). '
                  r'Skriv funktionen på formen \(f(x)=ax^2+bx+c\).'),
          [li(FAK, mt(r'f(x)=a(x+2)(x-3)')),
           li(r'Bestäm \(a\) med \(f(0)=12\)', mt(r'a\cdot2\cdot(-3)=12\quad\Rightarrow\quad-6a=12\quad\Rightarrow\quad a=-2')),
           li('Utveckla', al(r'f(x)=-2(x^2-3x+2x-6)', r'=-2(x^2-x-6)=-2x^2+2x+12'))],
          r'\(f(x)=-2x^2+2x+12\)', r'Börja med \(f(x)=a(x+2)(x-3)\). Sätt in \(x=0\) för att bestämma \(a\).', '-2x^2+2x+12', fmt='text',
          formaga=('procedur',))
    poly(q, '-2x^2+2x+12')

    f = lambda x: 2 * (x - 1) * (x - 9)  # noqa: E731
    assert f(0) == 18 and f(5) == -32
    K(N, 2, p(r'En andragradsfunktion har nollställena 1 och 9, och \(f(0)=18\). Bestäm \(f(5)\).'),
      [li(FAK, mt(r'f(x)=a(x-1)(x-9)')),
       li(r'Bestäm \(a\) med \(f(0)=18\)', mt(r'a\cdot(-1)\cdot(-9)=18\quad\Rightarrow\quad9a=18\quad\Rightarrow\quad a=2')),
       li(r'Beräkna \(f(5)\)', mt(r'f(5)=2\cdot4\cdot(-4)=-32'))],
      r'\(f(5)=-32\)', r'Skriv funktionen som \(a(x-1)(x-9)\). Bestäm \(a\) med det givna funktionsvärdet.', -32)

    f = lambda x: -(x + 1) * (x - 5)  # noqa: E731
    Pl = Plot(-2, 6, -3, 10, W=360, H=320).axlar(xt=range(-2, 7), yt=range(-2, 11), siffror=False)
    Pl.kurva(f, -1.7, 5.7, BLA).punkt(-1, 0, '(−1, 0)', -6, -10, anchor='end').punkt(5, 0, '(5, 0)', 8, -10)
    Pl.punkt(0, 5, '(0, 5)', -8, -6, anchor='end')
    fig = Pl.svg('Grafen till en nedåtvänd parabel genom punkterna (−1, 0), (5, 0) och (0, 5)')
    K(N, 2, p(r'Figuren visar grafen till \(f(x)=a(x+1)(x-5)\).') + fig + p(r'Bestäm \(a\).'),
      [li(r'Grafen går genom \((0,\ 5)\)', mt(r'f(0)=a\cdot(0+1)(0-5)=-5a')),
       li(r'Lös \(-5a=5\)', mt(r'a=-1')),
       li('Kontroll', p(r'\(a\lt0\) stämmer med att parabeln är nedåtvänd.'))],
      r'\(a=-1\)', r'Vilken punkt i figuren är inte ett nollställe? Sätt in den i \(a(x+1)(x-5)\).', -1)

    K(P, 2, p(r'Funktionen \(f(x)=x^2-6x+c\) har nollstället \(x=2\). Bestäm \(c\).'),
      [li(r'Ett nollställe ger \(f(2)=0\)', mt(r'2^2-6\cdot2+c=0')),
       li(r'Lös ut \(c\)', mt(r'4-12+c=0\quad\Rightarrow\quad c=8')),
       li('Kontroll', p(r'\(x^2-6x+8=(x-2)(x-4)\) har nollstället 2.'))],
      r'\(c=8\)', r'Vad är \(f(x)\) i ett nollställe? Sätt in \(x=2\).', 8)

    K(P, 2, p(r'Grafen till \(f(x)=kx^2+3\) går genom punkten \((2,\ -13)\). Bestäm \(k\).'),
      [li(r'Sätt in \(x=2\) och \(f(x)=-13\)', mt(r'k\cdot2^2+3=-13')),
       li(r'Lös ut \(k\)', mt(r'4k=-16\quad\Rightarrow\quad k=-4'))],
      r'\(k=-4\)', r'Sätt in punktens koordinater i \(kx^2+3\) och lös ekvationen.', -4)

    r = r'\(f(x)=(x-1)(x-5)\)'
    K(E, 2, p(r'Vilken av funktionerna har symmetrilinjen \(x=3\)?'),
      [li(SYM, p(r'För \((x-1)(x-5)\) är nollställena 1 och 5, så \(x=\frac{1+5}{2}=3\).')),
       li('Jämför med de andra', p(r'\((x+1)(x-5)\) har \(x=2\), och \(x^2-3\) och \((x-3)(x+3)\) har \(x=0\).'))],
      r, r'Bestäm nollställena för varje funktion. Ligger 3 mitt emellan dem?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=(x+1)(x-5)\)', r'Nollställena är \(-1\) och 5, så symmetrilinjen är \(x=2\).'),
           (r'\(f(x)=x^2-3\)', r'Grafen är symmetrisk kring \(y\)-axeln, \(x=0\). Talet 3 flyttar grafen nedåt.'),
           (r, None),
           (r'\(f(x)=(x-3)(x+3)\)', r'Nollställena är \(-3\) och 3. Mitt emellan ligger \(x=0\).')])

    K(P, 2, p(r'Grafen till \(f(x)=x^2+bx+c\) har symmetrilinjen \(x=4\). Bestäm \(b\).'),
      [li(r'Symmetrilinjen för \(x^2+bx+c\) är \(x=-\frac b2\)', p(r'Det är samma \(x\)-värde som \(-\frac p2\) i pq-formeln.')),
       li(r'Lös \(-\frac b2=4\)', mt(r'b=-8'))],
      r'\(b=-8\)', r'I pq-formeln står \(-\frac p2\) först. Vilken betydelse har det värdet för grafen?', -8, formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    f = lambda x: -2 * (x - 2) * (x - 6)  # noqa: E731
    assert f(4) == 8 and f(0) == -24
    q = K(N, 3, p(r'En andragradsfunktion har nollställena 2 och 6 och det största värdet 8. Bestäm \(a\) i \(f(x)=a(x-2)(x-6)\) och \(f(0)\).'),
          [li(SYM, mt(r'x=\frac{2+6}{2}=4')),
           li(r'Största värdet är \(f(4)=8\)', mt(r'a\cdot2\cdot(-2)=8\quad\Rightarrow\quad-4a=8\quad\Rightarrow\quad a=-2')),
           li(r'Beräkna \(f(0)\)', mt(r'f(0)=-2\cdot(-2)\cdot(-6)=-24'))],
          r'\(a=-2\) och \(f(0)=-24\).', r'Var ligger symmetrilinjen? Där antas det största värdet. Sätt in det \(x\)-värdet.', [-2, -24],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [-2, -24], [r'\(a\)', r'\(f(0)\)'])

    f = lambda x: x * x - 2 * x - 3  # noqa: E731
    Pl = Plot(-2.5, 5, -5, 8, W=360, H=320).axlar(xt=range(-2, 6), yt=range(-4, 9), siffror=False)
    Pl.kurva(f, -2.3, 4.6, BLA).kurva(lambda x: x + 1, -2.5, 5, ORA)
    Pl.text(4.75, 4.6, 'g', ORA, 15, 'start').text(4.35, 7.4, 'f', BLA, 15, 'end')
    fig = Pl.svg('Grafen till en uppåtvänd parabel f och en rät linje g som skär varandra i två punkter')
    K(E, 3, p(r'Figuren visar graferna till \(f(x)=x^2-2x-3\) och \(g(x)=x+1\).') + fig
      + p(r'Bestäm \(x\)-koordinaterna för grafernas skärningspunkter.'),
      [li(r'Skärningspunkterna har samma \(y\)-värde: \(f(x)=g(x)\)', mt(r'x^2-2x-3=x+1\quad\Rightarrow\quad x^2-3x-4=0')),
       li(PQ, al(r'x=1{,}5\pm\sqrt{2{,}25+4}=1{,}5\pm2{,}5', r'x_1=-1,\qquad x_2=4')),
       li('Skärningspunkterna', p(r'\((-1,\ 0)\) och \((4,\ 5)\), eftersom \(g(-1)=0\) och \(g(4)=5\).'))],
      r'\(x=-1\) och \(x=4\).', r'Sätt \(f(x)=g(x)\) och samla alla termer i ett led. Lös sedan med pq-formeln.',
      los(lambda x: f(x) - (x + 1), [-1, 4]), mangd='x', formaga=('procedur',))

    q = K(P, 3, p(r'För vilka värden på \(c\) saknar \(f(x)=x^2-8x+c\) nollställen?'),
          [li(PQ, mt(r'x=4\pm\sqrt{16-c}')),
           li(r'Inga nollställen när talet under roten är negativt', mt(r'16-c\lt0\quad\Rightarrow\quad c\gt16')),
           li(r'Gränsfallet \(c=16\)', p(r'Då är \(f(x)=(x-4)^2\), som har nollstället \(x=4\). Därför ingår inte 16.'))],
          r'\(c\gt16\)', r'Använd pq-formeln med \(c\) kvar. När saknar ekvationen \(f(x)=0\) lösningar?', 'c>16', fmt='text',
          formaga=('resonemang', 'procedur'), kg='Skriv svaret som en olikhet, till exempel c<2.')
    q.update(svarstyp='uttryck', rättSvar='c>16', tolerans=0, svarFormat='intervall')

    h = lambda t: -5 * t * t + 20 * t + 1.5  # noqa: E731
    assert los(lambda t: t * t - 4 * t, [0, 4]) == [0, 4] and h(2) == 21.5
    K(E, 3, p(r'En boll kastas uppåt. Höjden över marken är \(h(t)=-5t^2+20t+1{,}5\) meter, där \(t\) är tiden i sekunder. '
              'Hur högt når bollen som högst?'),
      [li(r'Grafen är symmetrisk: \(h(0)=h(4)=1{,}5\)', mt(r'-5t^2+20t=0\quad\Rightarrow\quad-5t(t-4)=0\quad\Rightarrow\quad t=0\ \text{eller}\ t=4')),
       li('Symmetrilinjen ligger mitt emellan', mt(r't=\frac{0+4}{2}=2')),
       li(r'Största höjden \(h(2)\)', mt(r'h(2)=-20+40+1{,}5=21{,}5'))],
      'Bollen når som högst 21,5 m.', r'Vid vilka två tider är höjden 1,5 m? Det högsta läget ligger mitt emellan dem.', 21.5, enhet='m',
      formaga=('modellering', 'problemlösning'))

    f = lambda x: (x + 3) * (x - 5)  # noqa: E731
    lika(f, lambda x: x * x - 2 * x - 15)
    q = K(N, 3, p(r'En andragradsfunktion har symmetrilinjen \(x=1\) och nollstället \(x=-3\). Grafen går genom \((0,\ -15)\). '
                  r'Skriv funktionen på formen \(f(x)=ax^2+bx+c\).'),
          [li(r'Det andra nollstället ligger lika långt från \(x=1\)', p(r'\(-3\) ligger 4 steg till vänster om 1, så det andra nollstället är \(1+4=5\).')),
           li(FAK, mt(r'f(x)=a(x+3)(x-5)')),
           li(r'Bestäm \(a\) med \(f(0)=-15\)', mt(r'a\cdot3\cdot(-5)=-15\quad\Rightarrow\quad a=1')),
           li('Utveckla', mt(r'f(x)=x^2-5x+3x-15=x^2-2x-15'))],
          r'\(f(x)=x^2-2x-15\)', r'Nollställena ligger symmetriskt kring symmetrilinjen. Var ligger det andra nollstället?', 'x^2-2x-15',
          fmt='text', formaga=('problemlösning', 'procedur'))
    poly(q, 'x^2-2x-15')

    # ================================================================== nivå 4
    for k in (-2, 6):
        assert (k / 2) ** 2 - (k + 3) == 0
    K(P, 4, p(r'För vilka värden på \(k\) har \(f(x)=x^2+kx+k+3\) exakt ett nollställe?'),
      [li(PQ, mt(r'x=-\frac k2\pm\sqrt{\frac{k^2}{4}-(k+3)}')),
       li('Exakt ett nollställe när roten är 0', al(r'\frac{k^2}{4}-k-3=0', r'k^2-4k-12=0')),
       li(PQ, al(r'k=2\pm\sqrt{4+12}=2\pm4', r'k_1=-2,\qquad k_2=6')),
       li('Kontroll', p(r'\(k=6\) ger \(x^2+6x+9=(x+3)^2\) och \(k=-2\) ger \(x^2-2x+1=(x-1)^2\).'))],
      r'\(k=-2\) och \(k=6\).', r'Använd pq-formeln med \(p=k\) och \(q=k+3\). När finns det bara en lösning?',
      los(lambda k: k * k - 4 * k - 12, [-2, 6]), mangd='k', formaga=('problemlösning', 'procedur'))

    f = lambda x: -x * (x - 40) / 40  # noqa: E731
    assert f(20) == 10 and f(5) == 4.375
    Pl = Plot(-3, 43, -5.5, 13, W=400, H=270, ml=20, mr=20)
    Pl.streck(-2, 0, 42, 0, INK, 2, None).kurva(f, 0, 40, BLA, 3).streck(20, 0, 20, 10, GRA).streck(5, 0, 5, f(5), ORA)
    for x0, x1, y in ((0, 5, -1.2), (0, 40, -3.4)):  # måttlinjer under marken
        Pl.streck(x0, y, x1, y, GRA, 1.3, None).streck(x0, y - 0.5, x0, y + 0.5, GRA, 1.3, None).streck(x1, y - 0.5, x1, y + 0.5, GRA, 1.3, None)
    Pl.text(21, 5, '10 m', size=14, anchor='start').text(20, -4.9, '40 m', size=14).text(5.8, -1.9, '5 m', size=13, anchor='start')
    Pl.text(6, 2.2, '?', ORA, 16, 'start', bold=True)
    fig = Pl.svg('En parabelformad bro som är 40 m bred vid marken och 10 m hög på mitten. En streckad linje 5 m från ena fästet visar höjden som söks.')
    K(N, 4, p('En bro har formen av en parabel. Bågen är 40 m bred vid marken och 10 m hög på mitten.') + fig
      + p('Hur hög är bågen 5 m från det ena fästet?'),
      [li(r'Lägg fästena i \(x=0\) och \(x=40\)', p(r'Då är 0 och 40 nollställen, och mitten är \(x=20\).')),
       li(FAK, mt(r'f(x)=a\cdot x(x-40)')),
       li(r'Bestäm \(a\) med \(f(20)=10\)', mt(r'a\cdot20\cdot(-20)=10\quad\Rightarrow\quad a=-\frac{10}{400}=-\frac1{40}')),
       li(r'Beräkna \(f(5)\)', mt(r'f(5)=-\frac1{40}\cdot5\cdot(-35)=\frac{175}{40}=4{,}375'))],
      'Bågen är 4,375 m hög, cirka 4,4 m.', r'Lägg in ett koordinatsystem med fästena som nollställen. Använd mittpunkten för att bestämma \(a\).',
      4.375, enhet='m', mr=True, formaga=('modellering', 'problemlösning'))

    assert (6 / 2) ** 2 - (7 - (-2)) == 0
    K(P, 4, p(r'Linjen \(y=2x+c\) tangerar parabeln \(y=x^2-4x+7\). Bestäm \(c\).'),
      [li(r'Skärning: \(x^2-4x+7=2x+c\)', mt(r'x^2-6x+7-c=0')),
       li('Tangering betyder exakt en gemensam punkt', p('Ekvationen ska ha exakt en lösning, så talet under roten i pq-formeln är 0.')),
       li(PQ, mt(r'x=3\pm\sqrt{9-(7-c)}=3\pm\sqrt{2+c}')),
       li(r'Lös \(2+c=0\)', mt(r'c=-2')),
       li('Kontroll', p(r'\(x^2-6x+9=(x-3)^2\), så tangeringspunkten är \((3,\ 4)\).'))],
      r'\(c=-2\)', r'Sätt uttrycken lika. Hur många lösningar ska ekvationen ha när linjen tangerar parabeln?', -2,
      formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 5
    for a in (1, 3, 5):
        lika(lambda x: x * x - 2 * a * x + 2 * a * a - 6 * a, lambda x: (x - a) ** 2 + a * a - 6 * a)
    assert min(a * a - 6 * a for a in range(-10, 20)) == -9
    K(P, 5, p(r'För varje tal \(a\) är \(f_a(x)=x^2-2ax+2a^2-6a\). Det minsta värdet av \(f_a\) beror på \(a\). '
              r'Bestäm det minsta värde som funktionens minsta värde kan ha när \(a\) varierar.'),
      [li(r'Kvadratkomplettera i \(x\)', mt(r'f_a(x)=(x-a)^2-a^2+2a^2-6a=(x-a)^2+a^2-6a')),
       li(r'Minsta värdet för ett visst \(a\)', p(r'\((x-a)^2\ge0\), så det minsta värdet är \(m(a)=a^2-6a\), när \(x=a\).')),
       li(r'Kvadratkomplettera \(m(a)\)', mt(r'm(a)=(a-3)^2-9')),
       li('Svar', p(r'\(m(a)\) är minst \(-9\), när \(a=3\). Då är \(f_3(x)=(x-3)^2-9\).'))],
      r'Det minsta möjliga värdet är \(-9\).', r'Skriv först \(f_a\) med kvadratkomplettering. Det minsta värdet blir ett uttryck i \(a\). När är det uttrycket minst?',
      -9, formaga=('problemlösning', 'resonemang'))

    k = 5
    x1, x2 = 3 - math.sqrt(4 + k), 3 + math.sqrt(4 + k)
    assert (x1, x2) == (0, 6) and x1 * x1 - 6 * x1 + 5 == k
    K(P, 5, p(r'Linjen \(y=k\) skär parabeln \(y=x^2-6x+5\) i två punkter som ligger 6 enheter från varandra. Bestäm \(k\).'),
      [li(r'Skärning: \(x^2-6x+5=k\)', mt(r'x^2-6x+5-k=0')),
       li(PQ, mt(r'x=3\pm\sqrt{9-(5-k)}=3\pm\sqrt{4+k}')),
       li(r'Avståndet mellan punkterna är \(2\sqrt{4+k}\)', mt(r'2\sqrt{4+k}=6\quad\Rightarrow\quad\sqrt{4+k}=3\quad\Rightarrow\quad k=5')),
       li('Kontroll', p(r'\(x^2-6x=0\) ger \(x=0\) och \(x=6\), och båda punkterna har \(y=5\).'))],
      r'\(k=5\)', r'Lös \(x^2-6x+5=k\) med pq-formeln och låt \(k\) stå kvar. Hur långt är det mellan de två lösningarna?', 5,
      formaga=('problemlösning', 'procedur'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
