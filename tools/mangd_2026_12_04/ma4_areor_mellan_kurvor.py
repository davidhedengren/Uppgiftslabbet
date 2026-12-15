"""Ma4, Area mellan kurvor. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området bestod nästan bara av ”Bestäm arean mellan kurvorna …” utan sammanhang. Här: välja rätt integral till ett
skuggat område (flerval), en kurva som ligger ovanför en vågrät linje, en triangel som kontrolleras med
areaformeln, två bilars hastighetsgrafer (försprånget), vattnet i en tank med till- och utflöde, roten ur x mot en
linje, x³ mot en linje i första kvadranten och en gräsmatta mellan en gång och en rabatt.
"""
from .figurer import BLA, GRON, INK, ROD, graf, kant, text
from .hjalp import Alt, M, Num, P, S, U, nara

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 4, ['2c'], 'areor_mellan_kurvor'
F = 'Area mellan kurvor med integral'
AREA = 'Area mellan kurvor: \\(A=\\displaystyle\\int_a^b\\big(f(x)-g(x)\\big)\\,dx\\) där \\(f(x)\\ge g(x)\\)'


def integral(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


nara(integral(lambda x: x + 2 - x * x, -1, 2), 4.5, 1e-6)
nara(integral(lambda x: x * x + 2 - 1, 0, 3), 12, 1e-6)
nara(integral(lambda x: (6 - x) - x, 0, 3), 9, 1e-6)
nara(integral(lambda t: 10 - 2 * t, 0, 5), 25, 1e-6)
nara(integral(lambda t: 8 - 2 * t, 0, 4), 16, 1e-6)
nara(integral(lambda x: x ** 0.5 - x / 2, 0, 4), 4 / 3, 1e-5)
nara(integral(lambda x: 4 * x - x ** 3, 0, 2), 4, 1e-6)
GRAS = integral(lambda x: 20 - 0.05 * x * x, -20, 20)
nara(GRAS, 1600 / 3, 1e-4)


# ------------------------------------------------------------------ figurer
def skugga(f, g, a, b, farg='#cfe0f2', n=120):
    def extra(X, Y):
        ovre = [(a + (b - a) * i / n) for i in range(n + 1)]
        pts = [f'{X(x):.1f},{Y(f(x)):.1f}' for x in ovre] + [f'{X(x):.1f},{Y(g(x)):.1f}' for x in reversed(ovre)]
        return f'<polygon points="{" ".join(pts)}" fill="{farg}" fill-opacity="0.85" stroke="none"/>'
    return extra


def med_skugga(w, h, x0, x1, y0, y1, kurvor, xt, yt, f, g, a, b, etikett, xnamn='x', ynamn='y', extra2=None, marg=(44, 24, 22, 34)):
    s = skugga(f, g, a, b)
    # Skuggan ritas först i en egen graf utan kurvor, sedan läggs kurvorna ovanpå via extra.
    bas = graf(w, h, x0, x1, y0, y1, kurvor, xt, yt, xnamn=xnamn, ynamn=ynamn, marg=marg, etikett=etikett,
               extra=lambda X, Y: s(X, Y) + (extra2(X, Y) if extra2 else ''))
    # Lägg skuggan under kurvorna: flytta polygonen först i svg-innehållet.
    i = bas.index('<polygon')
    j = bas.index('/>', i) + 2
    poly = bas[i:j]
    bas = bas[:i] + bas[j:]
    k = bas.index('</rect>') if '</rect>' in bas else bas.index('/>', bas.index('<rect')) + 2
    return bas[:k] + poly + bas[k:]


def fig_val():
    return med_skugga(400, 240, -2, 3, -1, 5, [(lambda x: x + 2, BLA), (lambda x: x * x, ROD)],
                      [(-1, '−1'), (1, '1'), (2, '2')], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                      lambda x: x + 2, lambda x: x * x, -1, 2,
                      'Det skuggade området mellan linjen y = x + 2 och parabeln y = x² från x = −1 till x = 2.',
                      extra2=lambda X, Y: text(X(2.95), Y(3.4), 'y = x + 2', 14, 'end', BLA, True)
                      + text(X(-1.95), Y(4.5), 'y = x²', 14, 'start', ROD, True))


def fig_parabel_linje():
    return med_skugga(400, 240, -0.5, 3.5, -0.5, 12, [(lambda x: x * x + 2, BLA), (lambda x: 1, ROD)],
                      [(1, '1'), (2, '2'), (3, '3')], [(5, '5'), (10, '10')],
                      lambda x: x * x + 2, lambda x: 1, 0, 3,
                      'Området mellan kurvan y = x² + 2 och linjen y = 1 från x = 0 till x = 3.',
                      extra2=lambda X, Y: text(X(2.2), Y(10.5), 'y = x² + 2', 14, 'end', BLA, True)
                      + text(X(3.4), Y(1) - 7, 'y = 1', 14, 'end', ROD, True))


def fig_triangel():
    return med_skugga(400, 240, -0.5, 6.5, -0.5, 6.5, [(lambda x: 6 - x, BLA), (lambda x: x, ROD)],
                      [(1, '1'), (3, '3'), (5, '5')], [(1, '1'), (3, '3'), (5, '5')],
                      lambda x: 6 - x, lambda x: x, 0, 3,
                      'Ett triangulärt område som begränsas av y-axeln och linjerna y = 6 − x och y = x.',
                      extra2=lambda X, Y: text(X(5.2), Y(1.2) - 8, 'y = 6 − x', 14, 'start', BLA, True)
                      + text(X(5.2), Y(5.6), 'y = x', 14, 'end', ROD, True))


def fig_bilar():
    return med_skugga(420, 240, 0, 6, 0, 14, [(lambda t: 10, BLA), (lambda t: 2 * t, ROD)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')], [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10'), (12, '12')],
                      lambda t: 10, lambda t: 2 * t, 0, 5,
                      'Hastighetsgrafer för två bilar. Bil B har konstant fart 10 meter per sekund och bil A farten 2t.',
                      xnamn='t (s)', ynamn='v (m/s)',
                      extra2=lambda X, Y: text(X(0.3), Y(10) - 8, 'bil B', 14, 'start', BLA, True)
                      + text(X(5.9), Y(12) + 4, 'bil A', 14, 'end', ROD, True), marg=(48, 24, 22, 34))


def fig_tank():
    return med_skugga(420, 240, 0, 5, 0, 10, [(lambda t: 8, BLA), (lambda t: 2 * t, ROD)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(2, '2'), (4, '4'), (6, '6'), (8, '8')],
                      lambda t: 8, lambda t: 2 * t, 0, 4,
                      'Tillflödet 8 liter per minut och utflödet 2t liter per minut som funktioner av tiden.',
                      xnamn='t (min)', ynamn='liter/min',
                      extra2=lambda X, Y: text(X(0.2), Y(8) - 8, 'in: 8', 14, 'start', BLA, True)
                      + text(X(4.9), Y(9.6), 'ut: 2t', 14, 'end', ROD, True), marg=(48, 24, 22, 34))


def fig_rot():
    return med_skugga(400, 230, -0.3, 5, -0.3, 2.6, [(lambda x: x ** 0.5 if x >= 0 else None, BLA), (lambda x: x / 2, ROD)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(1, '1'), (2, '2')],
                      lambda x: x ** 0.5, lambda x: x / 2, 0, 4,
                      'Området mellan kurvan y = roten ur x och linjen y = x/2.',
                      extra2=lambda X, Y: text(X(1.1), Y(1.75), 'y = √x', 14, 'end', BLA, True)
                      + text(X(4.9), Y(1.85), 'y = x/2', 14, 'end', ROD, True))


def fig_kub():
    return med_skugga(400, 240, -0.3, 2.6, -0.5, 9.5, [(lambda x: x ** 3, ROD), (lambda x: 4 * x, BLA)],
                      [(1, '1'), (2, '2')], [(2, '2'), (4, '4'), (6, '6'), (8, '8')],
                      lambda x: 4 * x, lambda x: x ** 3, 0, 2,
                      'Området i första kvadranten mellan linjen y = 4x och kurvan y = x³.',
                      extra2=lambda X, Y: text(X(1.2), Y(6.5), 'y = 4x', 14, 'end', BLA, True)
                      + text(X(2.2), Y(7.0), 'y = x³', 14, 'start', ROD, True))


def _fig_gras():
    return med_skugga(420, 230, -25, 25, -2, 26, [(lambda x: 20, INK), (lambda x: 0.05 * x * x, GRON)],
                      [(-20, '−20'), (-10, '−10'), (10, '10'), (20, '20')], [(10, '10')],
                      lambda x: 20, lambda x: 0.05 * x * x, -20, 20,
                      'En gräsmatta mellan en rak gång längs y = 20 och en rabattkant y = 0,05x². Måtten är i meter.',
                      xnamn='x (m)', ynamn='y (m)',
                      extra2=lambda X, Y: text(X(-10), Y(20) - 8, 'gång y = 20', 14, fill=INK, bold=True)
                      + text(X(0), Y(6), 'gräs', 15, fill=GRON, bold=True) + text(X(13), Y(7), 'rabattkant', 13, 'start', GRON))


def fig_gras():
    # Vit kant: kurvan eller linjen går genom etiketterna (kvalitetsrapporten 2026-12-15).
    return kant(_fig_gras(), ['gräs'])


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('välj integralen till ett skuggat område', F,
      '<p>Figuren visar ett skuggat område mellan linjen \\(y=x+2\\) och parabeln \\(y=x^2\\).</p>{FIG}'
      '<p>Vilken integral ger områdets area?</p>',
      Alt([('\\(\\displaystyle\\int_{-1}^{2}\\big(x+2-x^2\\big)\\,dx\\)', True, 'Linjen ligger överst mellan skärningspunkterna \\(x=-1\\) och \\(x=2\\).'),
           ('\\(\\displaystyle\\int_{-1}^{2}\\big(x^2-x-2\\big)\\,dx\\)', False, 'Här dras linjen från parabeln. Integralen blir negativ, eftersom parabeln ligger underst.'),
           ('\\(\\displaystyle\\int_{0}^{2}\\big(x+2-x^2\\big)\\,dx\\)', False, 'Området börjar vid skärningspunkten \\(x=-1\\), inte vid y-axeln.'),
           ('\\(\\displaystyle\\int_{-1}^{2}\\big(x+2\\big)\\,dx\\)', False, 'Det är arean under linjen ned till x-axeln. Arean under parabeln måste dras bort.')]),
      [S(AREA, P('I figuren ligger linjen \\(y=x+2\\) överst och parabeln \\(y=x^2\\) underst.')),
       S('Gränserna är skärningspunkterna: \\(x^2=x+2\\)', M('x^2-x-2=0'), M('(x+1)(x-2)=0\\ \\Rightarrow\\ x=-1\\ \\text{eller}\\ x=2'),
         P('Det stämmer med figuren.'))],
      'Arean är \\(\\displaystyle\\int_{-1}^{2}\\big(x+2-x^2\\big)\\,dx\\).', 'Vilken kurva ligger överst, och var börjar och slutar området?', 1,
      fig_val(), raknare=False, formaga=('begrepp',)),
    U('kurva ovanför en vågrät linje', F,
      '<p>Bestäm arean av området mellan kurvan \\(y=x^2+2\\) och linjen \\(y=1\\) för \\(0\\le x\\le3\\).</p>{FIG}',
      Num(12),
      [S(AREA, P('Kurvan ligger hela tiden ovanför linjen, eftersom \\(x^2+2\\ge2&gt;1\\).'),
         M('A=\\int_0^3\\big((x^2+2)-1\\big)\\,dx'), M('A=\\int_0^3\\big(x^2+1\\big)\\,dx')),
       S('Primitiv funktion: \\(\\dfrac{x^3}{3}+x\\)', M('A=\\left[\\frac{x^3}{3}+x\\right]_0^3=\\frac{27}{3}+3-0=12'))],
      'Arean är 12 areaenheter.', 'Vilken av graferna ligger överst? Dra den undre från den övre.', 1,
      fig_parabel_linje(), raknare=False, formaga=('procedur',)),
    U('en triangel som kontrolleras med areaformeln', F,
      '<p>Ett område begränsas av y-axeln och linjerna \\(y=6-x\\) och \\(y=x\\).</p>{FIG}'
      '<p>Bestäm områdets area med en integral.</p>',
      Num(9),
      [S('Linjerna skär varandra där \\(6-x=x\\)', M('x=3')),
       S(AREA, M('A=\\int_0^3\\big((6-x)-x\\big)\\,dx=\\int_0^3\\big(6-2x\\big)\\,dx')),
       S('Primitiv funktion: \\(6x-x^2\\)', M('A=\\big[6x-x^2\\big]_0^3=18-9=9')),
       S('Kontroll med triangelns area: \\(A=\\dfrac{bh}{2}\\)', P('Triangeln har hörnen \\((0,0)\\), \\((0,6)\\) och \\((3,3)\\). Sidan på y-axeln är 6 och höjden mot den är 3.'),
         M('A=\\frac{6\\cdot3}{2}=9'))],
      'Arean är 9 areaenheter.', 'Var skär linjerna varandra? Det är den övre gränsen.', 1,
      fig_triangel(), raknare=False, formaga=('procedur',)),
    U('försprånget mellan två bilar ur hastighetsgrafer', F,
      '<p>Två bilar startar samtidigt från samma plats. Bil B kör hela tiden med farten 10 m/s. Bil A startar från stillastående, '
      'och dess fart är \\(v=2t\\) m/s, där \\(t\\) är tiden i sekunder.</p>{FIG}<p>Hur långt före bil A är bil B efter 5,0 s?</p>',
      Num(25, 'm'),
      [S('Sträckan är arean under hastighetsgrafen: \\(s=\\displaystyle\\int_0^5 v\\,dt\\)', P('Skillnaden i sträcka är då arean mellan graferna.')),
       S(AREA, P('Bil B:s graf ligger överst för \\(0\\le t\\le5\\).'), M('\\Delta s=\\int_0^5\\big(10-2t\\big)\\,dt')),
       S('Primitiv funktion: \\(10t-t^2\\)', M('\\Delta s=\\big[10t-t^2\\big]_0^5=50-25=25'))],
      'Bil B är 25 m före bil A.', 'Vad betyder arean under en hastighetsgraf? Vad betyder då arean mellan två hastighetsgrafer?', 2,
      fig_bilar(), raknare=False, formaga=('procedur', 'modellering')),
    U('vattnet i en tank med till- och utflöde', F,
      '<p>Vatten rinner in i en tank med 8 liter per minut. Samtidigt rinner vatten ut med \\(2t\\) liter per minut, där \\(t\\) är '
      'tiden i minuter.</p>{FIG}<p>Hur mycket ökar vattenmängden i tanken under de första 4 minuterna?</p>',
      Num(16, 'liter'),
      [S('Mängden är arean under flödesgrafen', P('Arean under tillflödet är vattnet in, och arean under utflödet är vattnet ut. Ökningen är skillnaden.')),
       S(AREA, P('Tillflödet ligger överst för \\(0\\le t\\le4\\). Där är \\(2t=8\\), så graferna möts vid \\(t=4\\).'),
         M('\\Delta V=\\int_0^4\\big(8-2t\\big)\\,dt')),
       S('Primitiv funktion: \\(8t-t^2\\)', M('\\Delta V=\\big[8t-t^2\\big]_0^4=32-16=16'))],
      'Vattenmängden ökar med 16 liter.', 'Vattnet in under en tid är arean under tillflödets graf. Hur räknar du då med vattnet som rinner ut?', 2,
      fig_tank(), raknare=False, formaga=('procedur', 'modellering')),
    U('roten ur x och en rät linje', F,
      '<p>Kurvan \\(y=\\sqrt x\\) och linjen \\(y=\\dfrac x2\\) begränsar ett område.</p>{FIG}<p>Bestäm områdets area.</p>',
      Num('4/3'),
      [S('Skärningspunkter: \\(\\sqrt x=\\dfrac x2\\)', P('Kvadrera båda leden.'), M('x=\\frac{x^2}{4}\\ \\Rightarrow\\ x(x-4)=0'), M('x=0\\ \\text{eller}\\ x=4')),
       S(AREA, P('Kurvan ligger överst, till exempel är \\(\\sqrt1=1&gt;\\tfrac12\\).'), M('A=\\int_0^4\\left(x^{1/2}-\\frac x2\\right)dx')),
       S('Primitiv funktion: \\(\\dfrac{2}{3}x^{3/2}-\\dfrac{x^2}{4}\\)', M('A=\\frac23\\cdot4^{3/2}-\\frac{4^2}{4}=\\frac{16}{3}-4=\\frac43'))],
      'Arean är \\(\\dfrac43\\) areaenheter.', 'Skriv \\(\\sqrt x\\) som en potens av \\(x\\) innan du tar fram en primitiv funktion.', 2,
      fig_rot(), raknare=False, formaga=('procedur',)),
    U('x³ och en linje i första kvadranten', F,
      '<p>Bestäm arean av området i första kvadranten mellan linjen \\(y=4x\\) och kurvan \\(y=x^3\\).</p>{FIG}',
      Num(4),
      [S('Skärningspunkter: \\(x^3=4x\\)', M('x(x^2-4)=0\\ \\Rightarrow\\ x=0,\\ x=\\pm2'), P('I första kvadranten gäller \\(0\\le x\\le2\\).')),
       S(AREA, P('Linjen ligger överst, till exempel är \\(4\\cdot1=4&gt;1^3\\).'), M('A=\\int_0^2\\big(4x-x^3\\big)\\,dx')),
       S('Primitiv funktion: \\(2x^2-\\dfrac{x^4}{4}\\)', M('A=\\left[2x^2-\\frac{x^4}{4}\\right]_0^2=8-4=4'))],
      'Arean är 4 areaenheter.', 'Var skär graferna varandra när \\(x\\ge0\\)?', 2,
      fig_kub(), raknare=False, formaga=('procedur',)),
    U('gräsmattan mellan en gång och en rabatt', F,
      '<p>En gräsmatta ligger mellan en rak gång och en böjd rabattkant. I ett koordinatsystem med enheten meter går gången längs '
      'linjen \\(y=20\\) och rabattkanten längs kurvan \\(y=0{,}05x^2\\).</p>{FIG}<p>Bestäm gräsmattans area.</p>',
      Num(GRAS, 'm²', 0.05),
      [S('Skärningspunkter: \\(0{,}05x^2=20\\)', M('x^2=400\\ \\Rightarrow\\ x=\\pm20')),
       S(AREA, P('Gången ligger överst.'), M('A=\\int_{-20}^{20}\\big(20-0{,}05x^2\\big)\\,dx')),
       S('Primitiv funktion: \\(20x-\\dfrac{0{,}05x^3}{3}\\)',
         M('A=\\left[20x-\\frac{0{,}05x^3}{3}\\right]_{-20}^{20}'), M('A=2\\left(400-\\frac{400}{3}\\right)=\\frac{1600}{3}\\approx533')),
       S('Rimlighet', P('Rektangeln mellan \\(x=-20\\) och \\(x=20\\) under gången har arean \\(40\\cdot20=800\\) m². Gräset är ungefär två tredjedelar av den.'))],
      'Gräsmattan är ungefär 533 m².', 'Var möter rabattkanten gången? Det ger integrationsgränserna.', 2,
      fig_gras(), raknare=True, formaga=('procedur', 'modellering')),
]
