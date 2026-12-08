"""Påfyllnad Ma2 mer_om_andragradsekvationer (8 december 2026), omgång 7 i den löpande Ma2-påfyllnaden.

Området hade 39 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
antal lösningar (flerval och rotuttrycket), lösning med tabell och graf, en känd rot ger en parameter, ekvation från
givna rötter, x⁴ = a, nollproduktmetoden med fler faktorer, substitution (t = x², t = 2x − 1, t = √x, t = x² − 2x),
ekvationer med x i nämnaren, skärning mellan parabel och linje, villkor för två, en eller ingen lösning (olikheter),
rektangel, fontän, hage längs en vägg och två rötter där den ena är dubbelt så stor. pq-formeln används genomgående.
Alla svar räknas om här. Logg: agent/MA2_MER_ANDRAGRAD_2026-12-08.md.

  python tools/bygg-ma2-mer-andragrad-2026-12-08.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, svg, rekt, tt, linje, ORA, ROD, GRA, INK, BLA  # noqa: E402

G = Omgang('mer_om_andragradsekvationer', 2, K2ABC, 'ma2 mer andragrad 2026-12-08')
K = G.K
P, S, A = ('Parametrar och villkor på rötterna', 'Sammansatta andragradsekvationer',
           'Antal lösningar och tillämpningar med grafer')
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'
ROTU = r'Rotuttrycket \(\left(\frac p2\right)^2-q\)'
NOLL = r'Nollproduktmetoden: \(A\cdot B=0\) ger \(A=0\) eller \(B=0\)'


def los(f, kand):
    """Kontroll: varje kandidat ska satisfiera ekvationen f(x) = 0."""
    for x in kand:
        assert abs(f(x)) < 1e-9, (x, f(x))
    return sorted(kand)


def olikhet(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='intervall')
    return q


def bygg():
    # ================================================================== nivå 1
    r = 'Exakt en lösning'
    K(A, 1, p(r'Hur många reella lösningar har ekvationen \(x^2+6x+9=0\)?'),
      [li(r'Normalform med \(p=6\) och \(q=9\)', p('Ekvationen står redan på formen \\(x^2+px+q=0\\).')),
       li(ROTU, mt(r'3^2-9=0')),
       li('Rotuttrycket är 0', p(r'Då blir \(\pm\sqrt0=0\), så de två rötterna sammanfaller: \(x=-3\). Det syns också av att '
                                 r'\(x^2+6x+9=(x+3)^2\).'))],
      r, r'Räkna ut \(\left(\frac p2\right)^2-q\). Är det positivt, noll eller negativt?', r, fmt='text', formaga=('begrepp',),
      alt=[('Inga reella lösningar', 'Rotuttrycket är inte negativt. Det är 0, så det finns en lösning.'),
           ('Två lösningar', 'Det skulle kräva att rotuttrycket var positivt, men här är det 0.'),
           (r, None),
           ('Tre lösningar', 'En andragradsekvation kan ha högst två lösningar.')])

    T = tabell([r'\(x\)', '−2', '−1', '0', '1', '2', '3', '4'],
               [[r'\(f(x)\)', '5', '0', '−3', '−4', '−3', '0', '5']])
    for x, y in zip(range(-2, 5), (5, 0, -3, -4, -3, 0, 5)):
        assert x * x - 2 * x - 3 == y
    K(A, 1, p(r'Tabellen visar några värden för funktionen \(f(x)=x^2-2x-3\).') + T
      + p(r'Lös ekvationen \(f(x)=0\) med hjälp av tabellen.'),
      [li(r'Leta efter \(f(x)=0\) i tabellen', p(r'Funktionsvärdet är 0 när \(x=-1\) och när \(x=3\).')),
       li(r'En andragradsekvation har högst två lösningar', p('Därför finns det inga fler lösningar än de två i tabellen.')),
       li(r'Kontroll med \(x=3\)', mt(r'3^2-2\cdot3-3=9-6-3=0'))],
      r'\(x=-1\) och \(x=3\).', r'Vilka \(x\)-värden ger funktionsvärdet 0 i tabellen?', los(lambda x: x * x - 2 * x - 3, [-1, 3]),
      mangd='x')

    Pl = Plot(-1.6, 5.6, -2.5, 5.5, W=380, H=290).axlar(xt=range(-1, 6), yt=range(-2, 6))
    Pl.kurva(lambda x: -x * x + 4 * x, -0.5, 4.5)
    Pl.text(4.45, 1.8, 'y = f(x)', BLA, 14, 'start')
    K(A, 1, p(r'Figuren visar grafen till \(f(x)=-x^2+4x\).')
      + Pl.svg('Grafen till f(x) = −x² + 4x, en parabel som öppnar sig nedåt och har sin högsta punkt i (2, 4)')
      + p(r'För vilket värde på \(k\) har ekvationen \(f(x)=k\) exakt en lösning?'),
      [li(r'Lösningarna till \(f(x)=k\) är skärningspunkterna med linjen \(y=k\)',
          p('En linje parallell med \\(x\\)-axeln skär parabeln i två punkter om den ligger under toppen.')),
       li('Exakt en skärningspunkt', p(r'Linjen nuddar parabeln bara i maximipunkten \((2,\ 4)\), så \(k=4\).')),
       li(r'Kontroll: \(-x^2+4x=4\)', mt(r'x^2-4x+4=0\quad\Leftrightarrow\quad(x-2)^2=0'))],
      r'\(k=4\)', r'Tänk dig linjen \(y=k\) i figuren. Var ska den ligga för att bara nudda parabeln?', 4,
      formaga=('begrepp', 'procedur'))

    assert 3 ** 2 + (-2) * 3 - 3 == 0
    K(P, 1, p(r'Ekvationen \(x^2+kx-3=0\) har lösningen \(x=3\). Bestäm konstanten \(k\).'),
      [li(r'Sätt in \(x=3\) i ekvationen', al(r'3^2+k\cdot3-3=0', r'9+3k-3=0')),
       li(r'Lös ut \(k\)', al(r'3k=-6', r'k=-2')),
       li('Kontroll', p(r'\(3^2-2\cdot3-3=0\).'))],
      r'\(k=-2\)', r'En lösning gör vänsterledet till 0. Sätt in \(x=3\) och lös ekvationen för \(k\).', -2)

    assert 2 ** 2 - 5 * 2 + 6 == 0
    K(P, 1, p(r'Talet 2 är en lösning till ekvationen \(x^2-5x+q=0\). Vad är \(q\)?'),
      [li(r'Sätt in \(x=2\)', al(r'2^2-5\cdot2+q=0', r'4-10+q=0')),
       li(r'Lös ut \(q\)', mt(r'q=6')),
       li(r'Kontroll med \(x^2-5x+6=(x-2)(x-3)\)', p('Lösningarna är 2 och 3, så 2 är en lösning.'))],
      r'\(q=6\)', r'Om 2 är en lösning blir vänsterledet 0 när du sätter in \(x=2\).', 6)

    K(S, 1, p(r'Lös ekvationen \(x^4=16\).'),
      [li(r'Skriv \(x^4\) som \((x^2)^2\)', mt(r'(x^2)^2=16\quad\Rightarrow\quad x^2=4\ \text{eller}\ x^2=-4')),
       li(r'\(x^2=-4\) saknar lösning', p('En kvadrat kan inte vara negativ.')),
       li(r'Lös \(x^2=4\)', mt(r'x=\pm2'))],
      r'\(x=-2\) och \(x=2\).', r'Vilket tal har kvadraten 16? Det talet är \(x^2\).', los(lambda x: x ** 4 - 16, [-2, 2]), mangd='x')

    K(S, 1, p(r'Lös ekvationen \((x^2-1)(x+5)=0\).'),
      [li(NOLL, mt(r'x^2-1=0\quad\text{eller}\quad x+5=0')),
       li(r'Första faktorn: \(x^2=1\)', mt(r'x=\pm1')),
       li('Andra faktorn', mt(r'x=-5'))],
      r'\(x=-5\), \(x=-1\) och \(x=1\).', r'En produkt är 0 när någon av faktorerna är 0. Hur många lösningar ger \(x^2-1=0\)?',
      los(lambda x: (x * x - 1) * (x + 5), [-5, -1, 1]), mangd='x')

    K(A, 1, p('Om man tar ett tal i kvadrat och subtraherar talet självt får man 12. Vilket kan talet vara?'),
      [li(r'Kalla talet \(x\)', mt(r'x^2-x=12\quad\Leftrightarrow\quad x^2-x-12=0')),
       li(PQ, al(r'x=\frac12\pm\sqrt{\frac14+12}', r'x=\frac12\pm\sqrt{\frac{49}4}=\frac12\pm\frac72')),
       li('Två tal', p(r'\(x=4\) eller \(x=-3\).')),
       li('Kontroll', p(r'\(4^2-4=12\) och \((-3)^2-(-3)=9+3=12\).'))],
      r'Talet är \(-3\) eller \(4\).', r'Kalla talet \(x\) och skriv meningen som en ekvation. Samla allt i vänsterledet.',
      los(lambda x: x * x - x - 12, [-3, 4]), mangd='x', formaga=('procedur', 'problemlösning'))

    r = 'Den saknar reella lösningar.'
    K(A, 1, p(r'När Elsa löser ekvationen \(x^2+px+q=0\) med pq-formeln får hon \(\left(\frac p2\right)^2-q=-3\).')
      + p('Vad gäller för ekvationen?'),
      [li(r'Rotuttrycket står under rottecknet i pq-formeln', mt(r'x=-\frac p2\pm\sqrt{-3}')),
       li(r'\(\sqrt{-3}\) är inte ett reellt tal', p('Inget reellt tal i kvadrat blir negativt, så ekvationen saknar reella lösningar.'))],
      r, r'Vad händer när du ska dra roten ur ett negativt tal?', r, fmt='text', formaga=('begrepp',),
      alt=[('Den har två lösningar.', 'Två lösningar får man när rotuttrycket är positivt, inte negativt.'),
           ('Den har exakt en lösning.', 'Exakt en lösning får man när rotuttrycket är 0.'),
           (r, None),
           ('Lösningarna är negativa.', 'Tecknet på rotuttrycket säger hur många lösningar det finns, inte om de är negativa.')])

    K(S, 1, p(r'Lös ekvationen \(x^2(x+7)=0\).'),
      [li(NOLL, mt(r'x^2=0\quad\text{eller}\quad x+7=0')),
       li('Lös båda', mt(r'x=0\quad\text{eller}\quad x=-7'))],
      r'\(x=-7\) och \(x=0\).', r'Produkten är 0 när någon faktor är 0. Vilket tal gör \(x^2\) till 0?',
      los(lambda x: x * x * (x + 7), [-7, 0]), mangd='x')

    r = r'\(x^2-3x-10=0\)'
    K(P, 1, p(r'Vilken av ekvationerna har lösningarna \(x=-2\) och \(x=5\)?'),
      [li(r'Faktorer som ger rötterna', p(r'Ekvationen \((x+2)(x-5)=0\) har lösningarna \(-2\) och 5.')),
       li(r'Utveckla \((x+2)(x-5)\)', mt(r'x^2-5x+2x-10=x^2-3x-10')),
       li('Kontroll', p(r'\((-2)^2-3(-2)-10=4+6-10=0\) och \(5^2-15-10=0\).'))],
      r, r'Ekvationen kan skrivas \((x+2)(x-5)=0\). Utveckla parenteserna.', r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[(r'\(x^2+3x-10=0\)', r'Den har lösningarna 2 och \(-5\). Tecknen är fel.'),
           (r'\(x^2-3x+10=0\)', r'Insättning av \(x=5\) ger \(25-15+10=20\), inte 0.'),
           (r, None),
           (r'\(x^2-7x+10=0\)', r'Den kommer från \((x-2)(x-5)\) och har lösningarna 2 och 5.')])

    Pl = Plot(-5.6, 3.6, -5, 8, W=380, H=300).axlar(xt=range(-5, 4), yt=range(-4, 9, 2))
    Pl.streck(-5.6, 5, 3.6, 5, ROD, 1.8, '7 5')
    Pl.kurva(lambda x: x * x + 2 * x - 3, -4.6, 2.6)
    Pl.text(-2.4, 5.6, 'y = 5', ROD, 14, 'middle')
    Pl.text(1.1, -2.6, 'y = f(x)', BLA, 14, 'start')
    K(A, 1, p(r'Figuren visar grafen till \(f(x)=x^2+2x-3\) och linjen \(y=5\).')
      + Pl.svg('Grafen till f(x) = x² + 2x − 3 och den streckade linjen y = 5, som skär parabeln där x = −4 och x = 2')
      + p(r'Lös ekvationen \(f(x)=5\) med hjälp av figuren.'),
      [li(r'Lösningarna är \(x\)-värdena där grafen och linjen \(y=5\) skär varandra',
          p(r'Skärningspunkterna är \((-4,\ 5)\) och \((2,\ 5)\).')),
       li(r'Kontroll: \(f(2)\) och \(f(-4)\)', al(r'f(2)=4+4-3=5', r'f(-4)=16-8-3=5'))],
      r'\(x=-4\) och \(x=2\).', r'Följ den röda linjen och läs av \(x\) där den skär parabeln.',
      los(lambda x: x * x + 2 * x - 3 - 5, [-4, 2]), mangd='x')

    # ================================================================== nivå 2
    K(P, 2, p(r'Bestäm \(c\) så att ekvationen \(x^2+12x+c=0\) har exakt en lösning.'),
      [li(r'Exakt en lösning när rotuttrycket är 0', mt(r'\left(\frac{12}2\right)^2-c=0')),
       li(r'Lös ut \(c\)', mt(r'36-c=0\quad\Rightarrow\quad c=36')),
       li('Kontroll', p(r'\(x^2+12x+36=(x+6)^2\), som bara är 0 när \(x=-6\).'))],
      r'\(c=36\)', r'Vad ska gälla för \(\left(\frac p2\right)^2-q\) när de två lösningarna blir en?', 36, formaga=('begrepp', 'procedur'))

    K(S, 2, p(r'Lös ekvationen \(x-4=\dfrac{12}{x}\), där \(x\ne0\).'),
      [li(r'Multiplicera båda leden med \(x\)', mt(r'x^2-4x=12')),
       li('Normalform', mt(r'x^2-4x-12=0')),
       li(PQ, mt(r'x=2\pm\sqrt{4+12}=2\pm4')),
       li('Lösningarna', p(r'\(x=6\) eller \(x=-2\). Ingen av dem är 0, så båda gäller.'))],
      r'\(x=-2\) och \(x=6\).', r'Bli av med nämnaren genom att multiplicera hela ekvationen med \(x\).',
      los(lambda x: x - 4 - 12 / x, [-2, 6]), mangd='x')

    K(S, 2, p(r'Lös ekvationen \(x^4-10x^2+9=0\).'),
      [li(r'Sätt \(t=x^2\)', mt(r't^2-10t+9=0')),
       li(PQ.replace('x=', 't='), mt(r't=5\pm\sqrt{25-9}=5\pm4')),
       li(r'Gå tillbaka till \(x\)', al(r'x^2=9\quad\Rightarrow\quad x=\pm3', r'x^2=1\quad\Rightarrow\quad x=\pm1'))],
      r'\(x=-3\), \(x=-1\), \(x=1\) och \(x=3\).', r'Ekvationen innehåller bara \(x^4\) och \(x^2\). Vad blir den om du kallar \(x^2\) för \(t\)?',
      los(lambda x: x ** 4 - 10 * x * x + 9, [-3, -1, 1, 3]), mangd='x')

    K(S, 2, p(r'Lös ekvationen \((2x-1)^2-4(2x-1)-5=0\).'),
      [li(r'Sätt \(t=2x-1\)', mt(r't^2-4t-5=0')),
       li(PQ.replace('x=', 't='), mt(r't=2\pm\sqrt{4+5}=2\pm3')),
       li(r'\(t=5\) eller \(t=-1\)', al(r'2x-1=5\quad\Rightarrow\quad x=3', r'2x-1=-1\quad\Rightarrow\quad x=0'))],
      r'\(x=0\) och \(x=3\).', r'Samma uttryck \(2x-1\) förekommer två gånger. Ge det ett eget namn och lös först för det.',
      los(lambda x: (2 * x - 1) ** 2 - 4 * (2 * x - 1) - 5, [0, 3]), mangd='x', formaga=('procedur',))

    def rum():
        b = rekt(110, 30, 180, 112, '#e8f1f8', INK, 2, 0)
        b += tt(200, 92, 'Area 40 m²', 15) + tt(200, 166, 'Omkrets 26 m', 15)
        return svg(400, 180, b, 'En rektangel med arean 40 kvadratmeter och omkretsen 26 meter')
    q = K(A, 2, p('Ett rektangulärt rum har omkretsen 26 m och arean 40 m².') + rum() + p('Hur långa är rummets sidor?'),
          [li(r'Kalla ena sidan \(x\)', p(r'Två sidor tillsammans är halva omkretsen, 13 m, så den andra sidan är \(13-x\).')),
           li(r'Arean: \(x(13-x)=40\)', al(r'13x-x^2=40', r'x^2-13x+40=0')),
           li(PQ, al(r'x=\frac{13}2\pm\sqrt{\frac{169}4-40}', r'x=6{,}5\pm\sqrt{2{,}25}=6{,}5\pm1{,}5')),
           li('Tolka', p(r'\(x=8\) ger den andra sidan 5, och \(x=5\) ger den andra sidan 8. Rummet är 5 m gånger 8 m.'))],
          'Sidorna är 5 m och 8 m.', r'Om ena sidan är \(x\), hur lång är den andra när halva omkretsen är 13 m?', [5, 8],
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [5, 8], ['Kortaste sidan', 'Längsta sidan'], enhet='m')

    h = lambda x: -0.25 * x * x + 2 * x + 1  # noqa: E731
    assert h(2) == 4 and h(6) == 4
    x0 = 4 + math.sqrt(20)
    Pl = Plot(-0.6, 9.4, -0.8, 6.2, W=380, H=260).axlar(siffror=False, xlabel='x', ylabel='h')
    Pl.kurva(h, 0, x0)
    Pl.streck(-0.6, 4, 9.4, 4, ROD, 1.8, '7 5')
    Pl.text(8.9, 4.4, '4 m', ROD, 14, 'end')
    Pl.punkt(0, 1, 'munstycke', 8, 18, ORA)
    K(A, 2, p(r'Vattenstrålen från en fontän har höjden \(h(x)=-0{,}25x^2+2x+1\) meter, där \(x\) är avståndet i meter från '
              'munstycket längs marken.') + Pl.svg('Vattenstrålens bana från munstycket och en streckad linje på höjden 4 m, utan skala')
      + p('På vilka avstånd från munstycket är strålen 4 m hög?'),
      [li(r'Sätt \(h(x)=4\)', al(r'-0{,}25x^2+2x+1=4', r'-0{,}25x^2+2x-3=0')),
       li(r'Dividera med \(-0{,}25\) för att få normalform', mt(r'x^2-8x+12=0')),
       li(PQ, mt(r'x=4\pm\sqrt{16-12}=4\pm2')),
       li('Två avstånd', p('Strålen är 4 m hög på väg upp, 2 m från munstycket, och på väg ner, 6 m från munstycket.'))],
      'Strålen är 4 m hög 2 m och 6 m från munstycket.', r'Sätt \(h(x)=4\). Normalformen kräver att koefficienten framför \(x^2\) är 1.',
      [2, 6], formaga=('procedur', 'problemlösning'))
    ordnad(G.U[-1], [2, 6], ['Närmast munstycket', 'Längst bort'], enhet='m')

    assert (-2) ** 2 + 8 * (-2) + 12 == 0
    K(P, 2, p(r'Ekvationen \(x^2+ax+12=0\) har lösningen \(x=-2\). Bestäm \(a\).'),
      [li(r'Sätt in \(x=-2\)', al(r'(-2)^2+a\cdot(-2)+12=0', r'4-2a+12=0')),
       li(r'Lös ut \(a\)', al(r'2a=16', r'a=8')),
       li(r'Kontroll: \(x^2+8x+12=(x+2)(x+6)\)', p(r'Lösningarna är \(-2\) och \(-6\).'))],
      r'\(a=8\)', r'Tänk på att \((-2)^2=4\) och att \(a\cdot(-2)=-2a\).', 8)

    K(A, 2, p(r'Graferna till \(y=x^2\) och \(y=x+6\) skär varandra i två punkter. Bestäm skärningspunkternas \(x\)-koordinater.'),
      [li(r'I en skärningspunkt är \(y\)-värdena lika', mt(r'x^2=x+6\quad\Leftrightarrow\quad x^2-x-6=0')),
       li(PQ, mt(r'x=\frac12\pm\sqrt{\frac14+6}=\frac12\pm\frac52')),
       li('Två lösningar', p(r'\(x=3\) eller \(x=-2\). Punkterna är \((3,\ 9)\) och \((-2,\ 4)\).'))],
      r'\(x=-2\) och \(x=3\).', r'Sätt uttrycken lika med varandra och lös andragradsekvationen.',
      los(lambda x: x * x - x - 6, [-2, 3]), mangd='x', formaga=('procedur', 'begrepp'))

    K(S, 2, p(r'Lös ekvationen \(x^3-4x^2-5x=0\).'),
      [li(r'Bryt ut \(x\)', mt(r'x(x^2-4x-5)=0')),
       li(NOLL, p(r'\(x=0\) eller \(x^2-4x-5=0\).')),
       li(PQ, mt(r'x=2\pm\sqrt{4+5}=2\pm3')),
       li('Alla lösningar', p(r'\(x=-1\), \(x=0\) och \(x=5\).'))],
      r'\(x=-1\), \(x=0\) och \(x=5\).', r'Alla termer innehåller \(x\). Bryt ut det och använd nollproduktmetoden.',
      los(lambda x: x ** 3 - 4 * x * x - 5 * x, [-1, 0, 5]), mangd='x')

    assert 9 + 3 * (-10) + 21 == 0 and 49 - 70 + 21 == 0
    K(P, 2, p(r'Ekvationen \(x^2+bx+21=0\) har lösningen \(x=3\). Vilken är den andra lösningen?'),
      [li(r'Sätt in \(x=3\) för att bestämma \(b\)', al(r'9+3b+21=0', r'b=-10')),
       li(r'Lös \(x^2-10x+21=0\) med pq-formeln', mt(r'x=5\pm\sqrt{25-21}=5\pm2')),
       li('Den andra lösningen', p(r'Lösningarna är 3 och 7, så den andra är \(x=7\).'))],
      r'\(x=7\)', r'Bestäm först \(b\) genom att sätta in den kända lösningen. Lös sedan hela ekvationen.', 7,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 3
    q = K(P, 3, p(r'För vilka värden på \(k\) har ekvationen \(x^2+4x+k=0\) två olika reella lösningar?'),
          [li(r'Två olika lösningar när rotuttrycket är positivt', mt(r'\left(\frac42\right)^2-k\gt0')),
           li(r'Lös olikheten', mt(r'4-k\gt0\quad\Leftrightarrow\quad k\lt4')),
           li(r'Kontroll med \(k=3\) och \(k=5\)', p(r'\(k=3\): \(x^2+4x+3=0\) har lösningarna \(-1\) och \(-3\). '
                                                    r'\(k=5\): rotuttrycket blir \(-1\), ingen reell lösning.'))],
          r'\(k\lt4\)', r'Vilket tecken ska \(\left(\frac p2\right)^2-q\) ha för att det ska bli två olika lösningar?', 'k<4',
          fmt='text', formaga=('begrepp', 'procedur'), kg='Skriv svaret som en olikhet, till exempel k<2.')
    olikhet(q, 'k<4')

    for k in (-1, 4):
        assert k * k - (3 * k + 4) == 0
    K(P, 3, p(r'Bestäm alla värden på \(k\) så att ekvationen \(x^2-2kx+3k+4=0\) har exakt en lösning.'),
      [li(r'Här är \(p=-2k\) och \(q=3k+4\)', mt(r'\left(\frac p2\right)^2-q=k^2-(3k+4)')),
       li('Exakt en lösning när rotuttrycket är 0', al(r'k^2-3k-4=0', r'k=\frac32\pm\sqrt{\frac94+4}=\frac32\pm\frac52')),
       li(r'\(k=4\) eller \(k=-1\)', p(r'Kontroll: \(k=4\) ger \(x^2-8x+16=(x-4)^2\), och \(k=-1\) ger \(x^2+2x+1=(x+1)^2\).'))],
      r'\(k=-1\) eller \(k=4\).', r'Ställ upp rotuttrycket med \(p=-2k\) och \(q=3k+4\). Det ger en ny andragradsekvation i \(k\).',
      [-1, 4], mangd='k', formaga=('procedur', 'problemlösning'))

    K(S, 3, p(r'Lös ekvationen \(x-5\sqrt x+6=0\).'),
      [li(r'Sätt \(t=\sqrt x\), då är \(x=t^2\)', mt(r't^2-5t+6=0')),
       li(PQ.replace('x=', 't='), mt(r't=\frac52\pm\sqrt{\frac{25}4-6}=\frac52\pm\frac12')),
       li(r'\(t=3\) eller \(t=2\)', al(r'\sqrt x=3\quad\Rightarrow\quad x=9', r'\sqrt x=2\quad\Rightarrow\quad x=4')),
       li('Kontroll', p(r'\(9-5\cdot3+6=0\) och \(4-5\cdot2+6=0\).'))],
      r'\(x=4\) och \(x=9\).', r'Om du kallar \(\sqrt x\) för \(t\), vad blir då \(x\) uttryckt i \(t\)?',
      los(lambda x: x - 5 * math.sqrt(x) + 6, [4, 9]), mangd='x', formaga=('procedur', 'problemlösning'))

    K(A, 3, p(r'Linjen \(y=2x+m\) och parabeln \(y=x^2\) har exakt en gemensam punkt. Bestäm \(m\).'),
      [li(r'Sätt uttrycken lika', mt(r'x^2=2x+m\quad\Leftrightarrow\quad x^2-2x-m=0')),
       li(r'Exakt en lösning när rotuttrycket är 0', mt(r'(-1)^2-(-m)=1+m=0')),
       li(r'\(m=-1\)', p(r'Då blir ekvationen \(x^2-2x+1=(x-1)^2=0\), och linjen nuddar parabeln i \((1,\ 1)\).'))],
      r'\(m=-1\)', r'En gemensam punkt motsvarar en lösning till ekvationen du får när du sätter uttrycken lika.', -1,
      formaga=('begrepp', 'procedur'))

    def hage():
        b = linje(60, 34, 340, 34, INK, 5) + tt(200, 24, 'vägg', 14)
        b += f'<polyline points="120,34 120,140 280,140 280,34" fill="#eaf4e4" stroke="{INK}" stroke-width="2.4"/>'
        b += tt(110, 92, 'x', 16, 'end', italic=True) + tt(290, 92, 'x', 16, 'start', italic=True)
        b += tt(200, 92, 'hage', 15, fill=GRA)
        return svg(400, 160, b, 'En rektangulär hage mot en vägg, med två sidor x och en sida parallell med väggen')
    for x in (5, 10):
        assert x * (30 - 2 * x) == 100 and 30 - 2 * x > 0
    K(A, 3, p('Med 30 m stängsel ska man bygga en rektangulär hage mot en vägg. Väggen behöver inget stängsel. '
              'Hagen ska ha arean 100 m².') + hage() + p(r'Hur långt ut från väggen ska hagen gå? Det finns två möjligheter.'),
      [li(r'Sidan längs väggen är \(30-2x\)', p('Stängslet räcker till två sidor \\(x\\) och en sida mittemot väggen.')),
       li(r'Arean: \(x(30-2x)=100\)', al(r'30x-2x^2=100', r'x^2-15x+50=0')),
       li(PQ, mt(r'x=7{,}5\pm\sqrt{56{,}25-50}=7{,}5\pm2{,}5')),
       li('Båda går', p(r'\(x=5\) ger hagen 5 m gånger 20 m och \(x=10\) ger 10 m gånger 10 m.'))],
      'Hagen ska gå 5 m eller 10 m ut från väggen.', r'Om hagen går \(x\) m ut från väggen, hur mycket stängsel blir kvar till sidan mittemot väggen?',
      [5, 10], mangd='x', enhet='m', formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    K(S, 4, p(r'Lös ekvationen \((x^2-2x)^2-11(x^2-2x)+24=0\).'),
      [li(r'Sätt \(t=x^2-2x\)', al(r't^2-11t+24=0', r't=\frac{11}2\pm\sqrt{\frac{121}4-24}=\frac{11}2\pm\frac52')),
       li(r'\(t=8\): \(x^2-2x-8=0\)', mt(r'x=1\pm\sqrt{1+8}=1\pm3')),
       li(r'\(t=3\): \(x^2-2x-3=0\)', mt(r'x=1\pm\sqrt{1+3}=1\pm2')),
       li('Alla lösningar', p(r'\(x=-2\), \(x=-1\), \(x=3\) och \(x=4\).'))],
      r'\(x=-2\), \(x=-1\), \(x=3\) och \(x=4\).', r'Utveckla inte. Kalla \(x^2-2x\) för \(t\) och lös först en andragradsekvation i \(t\).',
      los(lambda x: (x * x - 2 * x) ** 2 - 11 * (x * x - 2 * x) + 24, [-2, -1, 3, 4]), mangd='x', formaga=('procedur', 'problemlösning'))

    q = K(P, 4, p(r'För vilka värden på \(k\) saknar ekvationen \(x^2+kx+9=0\) reella lösningar?'),
          [li(r'Inga reella lösningar när rotuttrycket är negativt', mt(r'\left(\frac k2\right)^2-9\lt0')),
           li(r'Lös olikheten', al(r'\frac{k^2}4\lt9', r'k^2\lt36')),
           li(r'\(k^2\lt36\) när \(k\) ligger mellan \(-6\) och 6', p(r'Till exempel \(k=7\) ger \(k^2=49\gt36\), men \(k=-5\) ger \(25\lt36\).')),
           li('Gränsfallen', p(r'\(k=\pm6\) ger \((x\pm3)^2=0\) med exakt en lösning, så gränserna ingår inte.'))],
          r'\(-6\lt k\lt6\)', r'Rotuttrycket ska vara negativt. Tänk på att både positiva och negativa \(k\) kan ge ett stort \(k^2\).',
          '-6<k<6', fmt='text', formaga=('begrepp', 'resonemang'), kg='Skriv svaret som en olikhet, till exempel -2&lt;k&lt;2.')
    olikhet(q, '-6<k<6')

    for k in (-8, 8):
        assert (k / 2) ** 2 - 16 == 0
    K(A, 4, p(r'Linjen \(y=kx-9\) och parabeln \(y=x^2+7\) ska ha exakt en gemensam punkt. Bestäm alla möjliga värden på \(k\).'),
      [li(r'Sätt uttrycken lika', al(r'x^2+7=kx-9', r'x^2-kx+16=0')),
       li(r'Exakt en lösning när rotuttrycket är 0', al(r'\left(\frac k2\right)^2-16=0', r'k^2=64')),
       li(r'\(k=8\) eller \(k=-8\)', p(r'Kontroll: \(k=8\) ger \(x^2-8x+16=(x-4)^2\), och \(k=-8\) ger \((x+4)^2\).'))],
      r'\(k=-8\) eller \(k=8\).', r'Sätt uttrycken lika och samla allt i ena ledet. När har ekvationen exakt en lösning?',
      [-8, 8], mangd='k', formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 5
    d = 1.5
    assert (4.5 + d) == 2 * (4.5 - d) and 20.25 - 18 == d * d
    K(P, 5, p(r'Ekvationen \(x^2-9x+q=0\) har två lösningar, och den ena är dubbelt så stor som den andra. Bestäm \(q\).'),
      [li(r'Lösningarna enligt pq-formeln', mt(r'x=4{,}5\pm\sqrt{20{,}25-q}')),
       li(r'Kalla roten \(r=\sqrt{20{,}25-q}\)', p(r'Lösningarna är \(4{,}5-r\) och \(4{,}5+r\), och den större är dubbelt så stor.')),
       li(r'Ekvationen för \(r\)', al(r'4{,}5+r=2(4{,}5-r)', r'3r=4{,}5', r'r=1{,}5')),
       li(r'Bestäm \(q\)', al(r'20{,}25-q=1{,}5^2=2{,}25', r'q=18')),
       li('Kontroll', p(r'\(x^2-9x+18=(x-3)(x-6)\), och 6 är dubbelt så stort som 3.'))],
      r'\(q=18\)', r'Skriv lösningarna med pq-formeln som \(4{,}5-r\) och \(4{,}5+r\). Vilket samband ska gälla mellan dem?', 18,
      formaga=('problemlösning', 'resonemang'))

    f = lambda x: x * x - 4 * x + 7  # noqa: E731
    assert f(-1) == 12 and f(5) == 12
    Pl = Plot(-3.2, 7.2, -1, 16, W=380, H=270).axlar(siffror=False)
    Pl.kurva(f, -2.2, 6.2)
    Pl.streck(-3.2, 12, 7.2, 12, ROD, 1.8, '7 5')
    Pl.text(6.9, 12.7, 'y = k', ROD, 14, 'end')
    Pl.punkt(-1, 12, '', color=ORA).punkt(5, 12, '', color=ORA)
    Pl.text(2, 13.2, '6 enheter', INK, 14)
    K(A, 5, p(r'Figuren visar parabeln \(y=x^2-4x+7\) och linjen \(y=k\). Avståndet mellan skärningspunkterna är 6 enheter.')
      + Pl.svg('Parabeln y = x² − 4x + 7 och en streckad linje y = k som skär den i två punkter 6 enheter från varandra, utan skala')
      + p(r'Bestäm \(k\).'),
      [li(r'Skärningspunkter: \(x^2-4x+7=k\)', mt(r'x^2-4x+(7-k)=0')),
       li(PQ, mt(r'x=2\pm\sqrt{4-(7-k)}=2\pm\sqrt{k-3}')),
       li(r'Avståndet mellan lösningarna är \(2\sqrt{k-3}\)', al(r'2\sqrt{k-3}=6', r'\sqrt{k-3}=3', r'k-3=9')),
       li(r'\(k=12\)', p(r'Kontroll: skärningspunkterna är \(x=-1\) och \(x=5\), och \(5-(-1)=6\).'))],
      r'\(k=12\)', r'Lös \(x^2-4x+7=k\) med pq-formeln. Hur långt ifrån varandra ligger de två lösningarna?', 12,
      formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
