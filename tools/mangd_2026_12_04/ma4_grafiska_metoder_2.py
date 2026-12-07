"""Ma4, Grafiska metoder, andra omgången. Tio uppgifter på träningsnivå 1–2 (2026-12-07).

Området hade 21 kort på nivå 1–2. Här: energin när en elbil laddas (trappstegsgraf), en integral som blir negativ
(triangel under x-axeln), en rät linje och en kvartscirkel, en integral som en parallelltrapets, farten ur en
accelerationsgraf, att räkna rutor under en kurva, en jämn funktion, vilken integral som är störst (flerval),
vattennivån i en damm och ett tåg som bromsar in.
"""
import math

from .figurer import BLA, GRON, INK, ROD, linje, text
from .hjalp import Alt, M, Num, P, S, U, nara
from .ma4_areor_mellan_kurvor import integral, med_skugga

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 4, ['2c'], 'grafiska_metoder'
GEO = 'Geometrisk area och area från graf med integral'
GRAF = 'Areor och integraler ur grafer'
GRA = '#4a5b6a'


def ladd(t):
    return 3 if t < 2 else (1.2 if t < 3.5 else 0.4)


def kvart(x):
    return 2 if x <= 2 else math.sqrt(max(4 - (x - 2) ** 2, 0))


def acc(t):
    return 2 if t <= 4 else (2 - 2 * (t - 4) / 3 if t <= 7 else 0)


def styck(pts):
    def f(x):
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= x <= b:
                return va + (vb - va) * (x - a) / (b - a)
        return None
    return f


FFL = styck([(0, 0), (1.5, 2), (3, 0), (4, -2), (5, 0), (6, 1)])


def damm(t):
    return 2 if t <= 3 else 2 - (t - 3)


def tag(t):
    return 120 if t <= 1.5 else max(120 - 480 * (t - 1.5), 0)


JAMN = lambda x: 2 - 0.2 * x * x  # noqa: E731

# ------------------------------------------------------------------ kontroller
nara(integral(ladd, 0, 4.5), 8.2, 1e-3)
nara(integral(lambda x: x - 3, 0, 3), -4.5, 1e-9)
nara(integral(kvart, 0, 4), 4 + math.pi, 1e-4)
nara(integral(lambda x: 0.5 * x + 1, 0, 3), 5.25, 1e-9)
nara(5 + integral(acc, 0, 7), 16, 1e-6)
nara(integral(lambda x: 0.25 * x * x + 1, 0, 4), 28 / 3, 1e-6)
nara(integral(JAMN, 0, 3), 4.2, 1e-6)
nara(integral(JAMN, -3, 3), 8.4, 1e-6)
DEL = {(0, 3): 3, (0, 5): 1, (0, 6): 1.5, (3, 5): -2}
for (a, b), v in DEL.items():
    nara(integral(FFL, a, b), v, 1e-6)
assert max(DEL.values()) == DEL[(0, 3)]
nara(integral(damm, 0, 8), 3.5, 1e-6)
nara(integral(tag, 0, 1.75), 195, 1e-3)


# ------------------------------------------------------------------ figurer
def xmarken(X, Y, varden, y=0):
    return ''.join(linje((X(v), Y(y) - 4), (X(v), Y(y) + 4), INK, 1.4) + text(X(v), Y(y) + 18, s, 13, 'middle', GRA)
                   for v, s in varden)


def xmark2(X, Y, varden, y=0):
    """x-värden med små streck. pos 'u' = under axeln, 'o' = ovanför; dx flyttar texten i x-led."""
    return ''.join(linje((X(v), Y(y) - 4), (X(v), Y(y) + 4), INK, 1.4)
                   + text(X(v + dx), Y(y) + (18 if pos == 'u' else -8), s, 13, 'middle', GRA) for v, s, pos, dx in varden)


def ymark(X, Y, varden, x=0):
    """y-värden med små streck vid y-axeln, utan stödlinjer."""
    return ''.join(linje((X(x) - 4, Y(v)), (X(x) + 4, Y(v)), INK, 1.4) + text(X(x) - 7, Y(v) + 4, s, 13, 'end', GRA)
                   for v, s in varden)


def fig_ladd():
    return med_skugga(420, 240, 0, 5.4, 0, 3.8, [(lambda t: ladd(t) if t <= 4.5 else None, BLA)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(1.2, '1,2'), (3, '3')],
                      ladd, lambda t: 0, 0, 4.5,
                      'Laddeffekten som funktion av tiden. Den är 3 kilowatt de första 2 timmarna, 1,2 kilowatt mellan 2 och 3,5 '
                      'timmar och 0,4 kilowatt mellan 3,5 och 4,5 timmar.',
                      xnamn='t (h)', ynamn='P (kW)', marg=(48, 26, 24, 34),
                      extra2=lambda X, Y: ymark(X, Y, [(0.4, '0,4')]))


def fig_under():
    return med_skugga(400, 230, -0.6, 4.6, -3.6, 1.8, [(lambda x: x - 3 if x >= 0 else None, BLA)], [], [(-3, '−3'), (-2, '−2'), (-1, '−1'), (1, '1')],
                      lambda x: x - 3, lambda x: 0, 0, 3,
                      'Linjen y = x − 3. Området mellan linjen och x-axeln från x = 0 till x = 3 ligger under x-axeln och är skuggat.',
                      extra2=lambda X, Y: xmarken(X, Y, [(1, '1'), (2, '2'), (4, '4')]) + text(X(2.8), Y(0) - 8, '3', 13, 'middle', GRA)
                      + text(X(0.55), Y(1.3), 'y = x − 3', 14, 'start', BLA, True))


def fig_kvart():
    def extra(X, Y):
        r = linje((X(2), Y(0)), (X(2 + 2 * math.cos(math.radians(40))), Y(2 * math.sin(math.radians(40)))), ROD, 1.6, '5 4')
        return (r + text(X(1.9), Y(0.3), 'r = 2', 14, 'end', ROD, True)
                + f'<circle cx="{X(2):.1f}" cy="{Y(0):.1f}" r="3.5" fill="{ROD}"/>')
    return med_skugga(400, 220, 0, 4.8, 0, 2.7, [(lambda x: kvart(x) if x <= 4 else None, BLA)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(1, '1'), (2, '2')],
                      kvart, lambda x: 0, 0, 4,
                      'Grafen till f. Från x = 0 till x = 2 är den en rät linje på höjden 2. Från x = 2 till x = 4 är den en '
                      'kvartscirkel med medelpunkten (2, 0) och radien 2.',
                      extra2=extra)


def fig_trapets():
    def extra(X, Y):
        return (linje((X(3), Y(0)), (X(3), Y(2.5)), INK, 1.4, '4 4') + text(X(1.06), Y(2.4), 'y = 0,5x + 1', 14, 'start', BLA, True))
    return med_skugga(400, 230, 0, 4, 0, 3.3, [(lambda x: 0.5 * x + 1, BLA)], [(1, '1'), (2, '2'), (3, '3')],
                      [(1, '1'), (2, '2'), (3, '3')], lambda x: 0.5 * x + 1, lambda x: 0, 0, 3,
                      'Linjen y = 0,5x + 1. Området under linjen från x = 0 till x = 3 är en parallelltrapets.', extra2=extra)


def fig_acc():
    return med_skugga(420, 220, 0, 8.4, 0, 2.7, [(acc, BLA)], [],
                      [(1, '1'), (2, '2')], acc, lambda t: 0, 0, 7,
                      'Bilens acceleration. Den är 2 meter per sekundkvadrat de första 4 sekunderna och minskar sedan jämnt till 0 '
                      'vid 7 sekunder.',
                      xnamn='t (s)', ynamn='a (m/s²)', marg=(48, 26, 24, 34),
                      extra2=lambda X, Y: xmarken(X, Y, [(k, str(k)) for k in range(1, 8)]))


def fig_rutor():
    f = lambda x: 0.25 * x * x + 1  # noqa: E731
    return med_skugga(360, 300, 0, 4.7, 0, 5.6, [(lambda x: f(x) if x <= 4.4 else None, BLA)],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      f, lambda x: 0, 0, 4,
                      'Kurvan y = 0,25x² + 1 i ett rutnät där varje ruta är 1 gånger 1. Området under kurvan från x = 0 till x = 4 '
                      'är skuggat.',
                      marg=(40, 22, 22, 34))


def fig_jamn():
    def extra(X, Y):
        return (linje((X(0), Y(0)), (X(0), Y(2)), INK, 1.4) + text(X(1.4), Y(0.45), '4,2', 17, fill=INK, bold=True)
                + text(X(-1.4), Y(0.45), '?', 17, fill=ROD, bold=True)
                + xmarken(X, Y, [(-3, '−3'), (3, '3')]) + ymark(X, Y, [(1, '1')]))
    return med_skugga(400, 220, -3.8, 3.8, -0.3, 2.6, [(lambda x: JAMN(x) if abs(x) <= 3.15 else None, BLA)], [], [],
                      JAMN, lambda x: 0, -3, 3,
                      'Grafen till en funktion som är symmetrisk kring y-axeln. Området under grafen från x = 0 till x = 3 har '
                      'arean 4,2. Arean från x = −3 till x = 0 är okänd.',
                      extra2=extra)


def fig_flerval():
    def extra(X, Y):
        return xmark2(X, Y, [(1, '1', 'u', 0), (2, '2', 'u', 0), (3, '3', 'o', 0.18), (4, '4', 'u', 0), (5, '5', 'u', 0.18), (6, '6', 'u', 0)])
    return med_skugga(420, 240, -0.3, 6.6, -2.6, 2.6, [(FFL, BLA)], [], [(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')],
                      lambda x: FFL(x) if FFL(x) is not None else 0, lambda x: 0, 0, 6,
                      'Grafen till f består av raka linjer genom punkterna (0, 0), (1,5; 2), (3, 0), (4, −2), (5, 0) och (6, 1). '
                      'Områdena mellan grafen och x-axeln är skuggade.',
                      extra2=extra)


def fig_damm():
    return med_skugga(420, 240, 0, 9.9, -3.4, 2.7, [(lambda t: damm(t) if t <= 8 else None, BLA)], [],
                      [(-3, '−3'), (-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')], damm, lambda t: 0, 0, 8,
                      'Hur snabbt vattennivån i dammen ändras, i centimeter per dygn. Hastigheten är 2 de första 3 dygnen och '
                      'minskar sedan jämnt till −3 vid 8 dygn. Den är 0 vid 5 dygn.',
                      xnamn='t (dygn)', ynamn='cm/dygn',
                      extra2=lambda X, Y: xmark2(X, Y, [(1, '1', 'u', 0), (2, '2', 'u', 0), (3, '3', 'u', 0), (4, '4', 'u', 0), (5, '5', 'u', -0.2),
                                                    (6, '6', 'o', 0), (7, '7', 'o', 0), (8, '8', 'o', 0)]), marg=(48, 30, 24, 34))


def fig_tag():
    return med_skugga(420, 230, 0, 2.15, 0, 145, [(lambda t: tag(t) if t <= 1.75 else None, BLA)],
                      [(0.5, '0,5'), (1, '1,0'), (1.5, '1,5')], [(40, '40'), (80, '80'), (120, '120')],
                      tag, lambda t: 0, 0, 1.75,
                      'Tågets fart. Den är 120 kilometer i timmen i 1,5 timmar och minskar sedan jämnt till 0 vid 1,75 timmar.',
                      xnamn='t (h)', ynamn='v (km/h)',
                      extra2=lambda X, Y: xmarken(X, Y, [(1.75, '1,75')]), marg=(50, 34, 24, 34))


# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('energin när en elbil laddas', GRAF,
      '<p>En elbil laddas under en natt. Grafen visar laddeffekten under laddningen.</p>{FIG}'
      '<p>Hur mycket energi tar bilen emot?</p>',
      Num(8.2, 'kWh', 0.05),
      [S('Energin är arean under effektgrafen: \\(E=\\displaystyle\\int P\\,dt\\)',
         P('Effekten är i kW och tiden i timmar, så arean blir kWh. Området består av tre rektanglar.')),
       S('Rektanglarnas area: \\(A=bh\\)', M('A_1=2\\cdot3=6'), M('A_2=1{,}5\\cdot1{,}2=1{,}8'), M('A_3=1\\cdot0{,}4=0{,}4')),
       S('Lägg ihop rektanglarna', M('E=6+1{,}8+0{,}4=8{,}2'))],
      'Bilen tar emot 8,2 kWh.', 'Vad betyder arean under en graf som visar kW mot tid i timmar? Hur många rektanglar består området av?', 1,
      fig_ladd(), raknare=True, formaga=('procedur', 'modellering')),
    U('en integral som blir negativ', GEO,
      '<p>Figuren visar linjen \\(y=x-3\\).</p>{FIG}<p>Bestäm \\(\\displaystyle\\int_0^3(x-3)\\,dx\\) med hjälp av figuren.</p>',
      Num(-4.5, None, 0.05),
      [S('Området är en triangel: \\(A=\\dfrac{bh}{2}\\)', P('Basen går från 0 till 3 och höjden är \\(|y(0)|=3\\).'), M('A=\\frac{3\\cdot3}{2}=4{,}5')),
       S('Under x-axeln räknas arean negativt i integralen', M('\\int_0^3(x-3)\\,dx=-4{,}5')),
       S('Kontroll med primitiv funktion: \\(\\dfrac{x^2}{2}-3x\\)', M('\\left[\\frac{x^2}{2}-3x\\right]_0^3=\\frac92-9=-4{,}5'))],
      'Integralen är \\(-4{,}5\\).', 'Var ligger området, ovanför eller under x-axeln? Vad betyder det för integralens tecken?', 1,
      fig_under(), raknare=False, formaga=('begrepp',)),
    U('en rät linje och en kvartscirkel', GEO,
      '<p>Grafen till \\(f\\) består av en rät linje och en kvartscirkel med medelpunkten \\((2,\\ 0)\\).</p>{FIG}'
      '<p>Bestäm \\(\\displaystyle\\int_0^4 f(x)\\,dx\\).</p>',
      Num('4+pi', None, 0.005),
      [S('Dela upp integralen vid \\(x=2\\)', M('\\int_0^4 f(x)\\,dx=\\int_0^2 f(x)\\,dx+\\int_2^4 f(x)\\,dx')),
       S('Rektangeln från 0 till 2: \\(A=bh\\)', M('A_1=2\\cdot2=4')),
       S('Kvartscirkeln med radien 2: \\(A=\\dfrac{\\pi r^2}{4}\\)', M('A_2=\\frac{\\pi\\cdot2^2}{4}=\\pi')),
       S('Lägg ihop rektangeln och kvartscirkeln', M('\\int_0^4 f(x)\\,dx=4+\\pi\\approx7{,}14'))],
      'Integralen är \\(4+\\pi\\approx7{,}14\\).', 'Vilka två geometriska figurer består området av?', 2,
      fig_kvart(), raknare=True, formaga=('procedur', 'begrepp')),
    U('en integral som en parallelltrapets', GEO,
      '<p>Bestäm \\(\\displaystyle\\int_0^3(0{,}5x+1)\\,dx\\) genom att beräkna en area i figuren.</p>{FIG}',
      Num(5.25, None, 0.005),
      [S('De parallella sidorna är funktionsvärdena i gränserna', M('f(0)=1,\\qquad f(3)=0{,}5\\cdot3+1=2{,}5')),
       S('Parallelltrapetsens area: \\(A=\\dfrac{h(a+b)}{2}\\)', P('Höjden är bredden längs x-axeln, \\(h=3\\).'),
         M('A=\\frac{3\\cdot(1+2{,}5)}{2}=\\frac{10{,}5}{2}=5{,}25')),
       S('Integralen är lika med arean, eftersom linjen ligger ovanför x-axeln', M('\\int_0^3(0{,}5x+1)\\,dx=5{,}25'))],
      'Integralen är 5,25.', 'Vilken form har området under linjen? Vilka mått behöver du?', 1,
      fig_trapets(), raknare=False, formaga=('procedur',)),
    U('farten ur en accelerationsgraf', GRAF,
      '<p>En bil har farten 5 m/s när \\(t=0\\). Grafen visar bilens acceleration de följande sekunderna.</p>{FIG}'
      '<p>Vilken fart har bilen efter 7 s?</p>',
      Num(16, 'm/s', 0.05),
      [S('Givet och sökt', P('Startfart \\(v_0=5\\) m/s. Accelerationen ges av grafen. Sökt: farten när \\(t=7\\) s.')),
       S('Fartökningen är arean under accelerationsgrafen: \\(\\Delta v=\\displaystyle\\int_0^7a(t)\\,dt\\)',
         P('Accelerationen är i m/s² och tiden i s, så arean blir m/s.')),
       S('Rektangel och triangel: \\(A=bh\\) och \\(A=\\dfrac{bh}{2}\\)', M('A_1=4\\cdot2=8'), M('A_2=\\frac{3\\cdot2}{2}=3'), M('\\Delta v=8+3=11')),
       S('Lägg till startfarten: \\(v=v_0+\\Delta v\\)', M('v=5+11=16\\ \\text{m/s}'))],
      'Bilen har farten 16 m/s.', 'Arean under en accelerationsgraf är fartens ändring. Glöm inte startfarten.', 2,
      fig_acc(), raknare=False, formaga=('modellering', 'procedur')),
    U('räkna rutor under en kurva', GRAF,
      '<p>Figuren visar kurvan \\(y=0{,}25x^2+1\\) i ett rutnät där varje ruta har arean 1.</p>{FIG}'
      '<p>Uppskatta arean under kurvan från \\(x=0\\) till \\(x=4\\) genom att räkna rutor.</p>',
      Num(9.33, None, 1.0),
      [S('Räkna hela rutor under kurvan', P('Kolumnerna från vänster har 1, 1, 2 och 3 hela rutor.'), M('1+1+2+3=7')),
       S('Rutor som kurvan skär räknas som halva', P('Kurvan skär 1, 1, 2 och 2 rutor i kolumnerna, alltså 6 rutor.'), M('6\\cdot\\frac12=3')),
       S('Hela rutor plus halva rutor', M('A\\approx7+3=10')),
       S('Kontroll med integral: \\(\\displaystyle\\int_0^4\\big(0{,}25x^2+1\\big)\\,dx\\)',
         M('\\left[\\frac{0{,}25x^3}{3}+x\\right]_0^4=\\frac{16}{3}+4=\\frac{28}{3}\\approx9{,}3'),
         P('Uppskattningen ligger nära. Ett svar mellan ungefär 9 och 10 är rimligt.'))],
      'Arean är ungefär 9–10 areaenheter (exakt \\(\\frac{28}{3}\\approx9{,}3\\)).',
      'Räkna först de rutor som ligger helt under kurvan. Hur kan du räkna rutorna som kurvan går igenom?', 1,
      fig_rutor(), raknare=False, formaga=('procedur', 'begrepp')),
    U('en funktion som är symmetrisk kring y-axeln', GEO,
      '<p>Grafen till \\(f\\) är symmetrisk kring y-axeln. Det gäller att \\(\\displaystyle\\int_0^3 f(x)\\,dx=4{,}2\\).</p>{FIG}'
      '<p>Bestäm \\(\\displaystyle\\int_{-3}^{3} f(x)\\,dx\\).</p>',
      Num(8.4, None, 0.005),
      [S('Symmetri kring y-axeln: \\(f(-x)=f(x)\\)', P('Området från −3 till 0 är en spegelbild av området från 0 till 3, så de har samma area.'),
         M('\\int_{-3}^{0} f(x)\\,dx=\\int_0^3 f(x)\\,dx=4{,}2')),
       S('Dela upp integralen vid \\(x=0\\)', M('\\int_{-3}^{3} f(x)\\,dx=4{,}2+4{,}2=8{,}4'))],
      'Integralen är 8,4.', 'Hur stor är arean till vänster om y-axeln om grafen är symmetrisk?', 2,
      fig_jamn(), raknare=False, formaga=('begrepp',)),
    U('vilken integral som är störst', GRAF,
      '<p>Figuren visar grafen till \\(f\\).</p>{FIG}<p>Vilken av integralerna har störst värde?</p>',
      Alt([('\\(\\displaystyle\\int_0^3 f(x)\\,dx\\)', True, 'Hela området ligger ovanför x-axeln. Triangeln har arean \\(\\frac{3\\cdot2}{2}=3\\).'),
           ('\\(\\displaystyle\\int_0^6 f(x)\\,dx\\)', False, 'Området från 3 till 5 ligger under x-axeln och drar bort 2. Integralen blir \\(3-2+0{,}5=1{,}5\\).'),
           ('\\(\\displaystyle\\int_0^5 f(x)\\,dx\\)', False, 'Här tas triangeln under x-axeln med men inte den lilla delen till höger. Integralen blir \\(3-2=1\\).'),
           ('\\(\\displaystyle\\int_3^5 f(x)\\,dx\\)', False, 'Hela området ligger under x-axeln, så integralen är negativ, \\(-2\\).')]),
      [S('Integralen är arean ovanför x-axeln minus arean under x-axeln', P('Dela grafen i trianglar och räkna \\(A=\\dfrac{bh}{2}\\).')),
       S('Trianglarnas areor', M('0\\le x\\le3:\\ \\frac{3\\cdot2}{2}=3\\ \\text{(ovanför)}'), M('3\\le x\\le5:\\ \\frac{2\\cdot2}{2}=2\\ \\text{(under)}'),
         M('5\\le x\\le6:\\ \\frac{1\\cdot1}{2}=0{,}5\\ \\text{(ovanför)}')),
       S('Jämför integralerna', M('\\int_0^3f\\,dx=3,\\quad\\int_0^6f\\,dx=1{,}5'), M('\\int_0^5f\\,dx=1,\\quad\\int_3^5f\\,dx=-2'),
         P('Så fort intervallet tar med området under x-axeln minskar integralen. Den är störst från 0 till 3.'))],
      '\\(\\displaystyle\\int_0^3 f(x)\\,dx\\) är störst.', 'Vad händer med integralens värde när intervallet tar med ett område under x-axeln?', 2,
      fig_flerval(), raknare=False, formaga=('begrepp', 'resonemang')),
    U('vattennivån i en damm', GRAF,
      '<p>Grafen visar hur snabbt vattennivån i en damm ändras under 8 dygn. Positiva värden betyder att nivån stiger.</p>{FIG}'
      '<p>Hur mycket högre är vattennivån efter 8 dygn än vid start?</p>',
      Num(3.5, 'cm', 0.05),
      [S('Nivåns ändring är arean med tecken: \\(\\Delta h=\\displaystyle\\int_0^8 r(t)\\,dt\\)',
         P('Här är \\(r(t)\\) grafens värde i cm/dygn. Area ovanför t-axeln betyder att nivån stiger, och area under t-axeln att den sjunker.')),
       S('Nivån stiger för \\(0\\le t\\le5\\): rektangel och triangel', M('A_1=3\\cdot2=6'), M('A_2=\\frac{2\\cdot2}{2}=2')),
       S('Nivån sjunker för \\(5\\le t\\le8\\): en triangel', M('A_3=\\frac{3\\cdot3}{2}=4{,}5')),
       S('Det som steg minus det som sjönk', M('\\Delta h=6+2-4{,}5=3{,}5\\ \\text{cm}'))],
      'Vattennivån är 3,5 cm högre.', 'Dela upp området där grafen korsar t-axeln. Hur ska delen under axeln räknas?', 2,
      fig_damm(), raknare=False, formaga=('modellering', 'begrepp')),
    U('ett tåg som bromsar in', GRAF,
      '<p>Grafen visar farten för ett tåg som kör mellan två städer.</p>{FIG}<p>Hur långt är det mellan städerna?</p>',
      Num(195, 'km', 0.5),
      [S('Sträckan är arean under fartgrafen: \\(s=\\displaystyle\\int v\\,dt\\)', P('Farten är i km/h och tiden i h, så arean blir km.')),
       S('Rektangeln för \\(0\\le t\\le1{,}5\\): \\(A=bh\\)', M('A_1=1{,}5\\cdot120=180')),
       S('Triangeln när tåget bromsar: \\(A=\\dfrac{bh}{2}\\)', P('Inbromsningen tar \\(1{,}75-1{,}5=0{,}25\\) h.'), M('A_2=\\frac{0{,}25\\cdot120}{2}=15')),
       S('Lägg ihop rektangeln och triangeln', M('s=180+15=195\\ \\text{km}'))],
      'Det är 195 km mellan städerna.', 'Arean under en fartgraf är sträckan. Vilka figurer består området av?', 1,
      fig_tag(), raknare=True, formaga=('procedur', 'modellering')),
]
