"""Ma4, Grafiska metoder. Åtta uppgifter på träningsnivå 1–2 (2026-12-04).

Området hade mest ”beräkna arean under linjen …”. Här: vatten som rinner in i en pool (flödesgraf), en integral ur
givna areor ovanför och under x-axeln, energin från solceller med trapetsmetoden ur en tabell, om en rektangelsumma
blir för stor eller för liten (flerval), den övre gränsen när arean är känd, att dela upp en integral, en hiss som
åker upp och ner (area med tecken) och skillnaden mellan geometrisk area och integral.
"""
from .figurer import BLA, INK, ROD, graf, linje, text
from .hjalp import Alt, M, Num, P, S, U, nara
from .ma4_areor_mellan_kurvor import integral, med_skugga

BANK, KAP, KURS, OMR = 'uppgiftermato2.js', 4, ['2c'], 'grafiska_metoder'
GEO = 'Geometrisk area och area från graf med integral'
GRAF = 'Areor och integraler ur grafer'


def flode(t):
    return 30 if t <= 4 else 30 - 5 * (t - 4)


K1, K2 = 15 / 32, 1.5


def fb(x):
    return K1 * x * (4 - x) if x <= 4 else -K2 * (x - 4) * (6 - x)


def fadd(x):
    return 2.7 - x / 15


def hiss(t):
    pts = [(0, 0), (2, 2), (8, 2), (10, 0), (11, 0), (12, -1.5), (15, -1.5), (16, 0)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if a <= t <= b:
            return va + (vb - va) * (t - a) / (b - a)
    return 0


SOL = [(7, 0.4), (8, 1.6), (9, 3.0), (10, 4.2), (11, 5.0), (12, 5.4)]
TRAPETS = sum((p + q) / 2 for (_, p), (_, q) in zip(SOL, SOL[1:]))

nara(integral(flode, 0, 10), 210, 1e-3)
nara(integral(fb, 0, 4), 5, 1e-6)
nara(integral(fb, 4, 6), -2, 1e-6)
nara(integral(fadd, 2, 4), 5, 1e-6)
nara(integral(fadd, 2, 7), 12, 1e-6)
nara(integral(hiss, 0, 16, 64000), 10, 1e-3)
nara(TRAPETS, 16.7, 1e-9)
nara(integral(lambda x: x, 0, 5), 12.5, 1e-9)
nara(integral(lambda x: abs(2 - x), 0, 5), 6.5, 1e-6)
nara(integral(lambda x: 2 - x, 0, 5), -2.5, 1e-6)


# ------------------------------------------------------------------ figurer
def fig_pool():
    return med_skugga(400, 240, 0, 11, 0, 40, [(lambda t: max(flode(t), 0), BLA)], [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10')],
                      [(10, '10'), (20, '20'), (30, '30')], lambda t: flode(min(t, 10)), lambda t: 0, 0, 10,
                      'Flödet in i poolen i liter per minut. Det är 30 liter per minut de första 4 minuterna och minskar sedan jämnt till 0 vid 10 minuter.',
                      xnamn='t (min)', ynamn='liter/min', marg=(48, 30, 26, 34))


def fig_givna():
    def extra(X, Y):
        return text(X(2), Y(0.75), '5', 17, fill=INK, bold=True) + text(X(5), Y(-0.55), '2', 17, fill=INK, bold=True)
    return med_skugga(400, 240, 0, 6.3, -2, 2.4, [(fb, BLA)], [(2, '2'), (4, '4'), (6, '6')], [(-1, '−1'), (1, '1'), (2, '2')],
                      fb, lambda x: 0, 0, 6, 'Grafen till f ligger ovanför x-axeln från 0 till 4, där området har arean 5, och under x-axeln från 4 till 6, där området har arean 2.',
                      extra2=extra, marg=(44, 26, 22, 34))


def fig_sol():
    def extra(X, Y):
        ut = ''.join(linje((X(t), Y(0)), (X(t), Y(p)), BLA, 1.2, '4 3') for t, p in SOL)
        ut += ''.join(linje((X(a), Y(p)), (X(b), Y(q)), BLA, 2.4) for (a, p), (b, q) in zip(SOL, SOL[1:]))
        ut += ''.join(f'<circle cx="{X(t):.1f}" cy="{Y(p):.1f}" r="4" fill="{ROD}"/>' for t, p in SOL)
        return ut

    def poly(t):
        for (a, p), (b, q) in zip(SOL, SOL[1:]):
            if a <= t <= b:
                return p + (q - p) * (t - a) / (b - a)
        return 0
    return med_skugga(400, 240, 6.5, 12.6, 0, 6, [], [(7, '7'), (8, '8'), (9, '9'), (10, '10'), (11, '11'), (12, '12')],
                      [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')], poly, lambda t: 0, 7, 12,
                      'Mätvärdena för effekten är punkter som binds ihop med raka linjer. Området under linjerna består av fem trapets med bredden en timme.',
                      xnamn='klockan', ynamn='P (kW)', extra2=extra, marg=(44, 34, 24, 34))


def fig_rektanglar():
    f = lambda x: 4 - x * x / 4  # noqa: E731

    def extra(X, Y):
        return ''.join(f'<rect x="{X(i):.1f}" y="{Y(f(i)):.1f}" width="{X(i + 1) - X(i):.1f}" height="{Y(0) - Y(f(i)):.1f}" '
                       f'fill="#f6d5cf" fill-opacity="0.55" stroke="{ROD}" stroke-width="1.6"/>' for i in range(4))
    def ovanpa(X, Y):
        # Grafen ritas igen ovanpå rektanglarna.
        pts = ' '.join(f'{X(4 * i / 80):.1f},{Y(f(4 * i / 80)):.1f}' for i in range(81))
        return extra(X, Y) + f'<polyline points="{pts}" fill="none" stroke="{BLA}" stroke-width="2.6"/>'
    return graf(400, 240, 0, 4.6, 0, 4.6, [(lambda x: max(f(x), 0), BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4')], [(1, '1'), (2, '2'), (3, '3'), (4, '4')],
                etikett='En avtagande funktion med fyra rektanglar av bredden 1. Varje rektangels höjd är funktionsvärdet i rektangelns vänstra kant.',
                extra=ovanpa, marg=(44, 26, 22, 34))


def fig_ovre_grans():
    def extra(X, Y):
        return (linje((X(5), Y(0)), (X(5), Y(5)), ROD, 1.4, '5 4') + text(X(5), Y(0) + 18, 'b', 15, fill=ROD, bold=True)
                + text(X(3.4), Y(1.1), 'A = 12,5', 15, fill=INK, bold=True) + text(X(6.3), Y(6.6), 'y = x', 14, 'end', BLA, True))
    return med_skugga(400, 240, 0, 7, 0, 7, [(lambda x: x, BLA)], [], [],
                      lambda x: x, lambda x: 0, 0, 5, 'Triangeln under linjen y = x från x = 0 till x = b har arean 12,5. Figuren saknar skala.', extra2=extra)


def fig_dela():
    def extra(X, Y):
        return (linje((X(4), Y(0)), (X(4), Y(fadd(4))), ROD, 1.6) + text(X(3), Y(1.1), '5', 17, fill=INK, bold=True)
                + text(X(5.5), Y(1.1), '?', 17, fill=ROD, bold=True))
    return med_skugga(400, 230, 0, 8, 0, 3.6, [(fadd, BLA)], [(2, '2'), (4, '4'), (7, '7')], [(1, '1'), (2, '2'), (3, '3')],
                      fadd, lambda x: 0, 2, 7, 'Området under grafen till f från x = 2 till x = 7 är delat vid x = 4. Den vänstra delen har arean 5.',
                      extra2=extra)


def fig_hiss():
    return med_skugga(400, 250, 0, 17, -2, 2.6, [(hiss, BLA)], [(2, '2'), (4, '4'), (6, '6'), (8, '8'), (10, '10'), (12, '12'), (14, '14'), (16, '16')],
                      [(-1.5, '−1,5'), (1, '1'), (2, '2')], hiss, lambda t: 0, 0, 16,
                      'Hissens hastighet, positiv uppåt. Den är 2 meter per sekund uppåt mellan 2 och 8 sekunder och 1,5 meter per sekund nedåt mellan 12 och 15 sekunder.',
                      xnamn='t (s)', ynamn='v (m/s)', marg=(48, 30, 24, 34))


def fig_tecken():
    def extra(X, Y):
        return text(X(4.9), Y(-3.4), 'y = 2 − x', 14, 'end', BLA, True)
    return med_skugga(400, 240, 0, 5.6, -3.6, 2.6, [(lambda x: 2 - x, BLA)], [(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
                      [(-3, '−3'), (-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')], lambda x: 2 - x, lambda x: 0, 0, 5,
                      'Linjen y = 2 − x från x = 0 till x = 5. Den skär x-axeln i x = 2. Området mellan linjen och x-axeln är skuggat på båda sidor.',
                      extra2=extra)


SOLTAB = ('<table class="data" style="width:100%;max-width:420px;text-align:center"><thead><tr><th scope="col">Klockan</th>'
          + ''.join(f'<th scope="col">{t}</th>' for t, _ in SOL) + '</tr></thead><tbody><tr><td>Effekt (kW)</td>'
          + ''.join(f'<td>{str(p).replace(".", ",")}</td>' for _, p in SOL) + '</tr></tbody></table>')

# ------------------------------------------------------------------ uppgifter
UPPG = [
    U('vatten som rinner in i en pool', GRAF,
      '<p>När en pool fylls mäts hur många liter vatten per minut som rinner in. Grafen visar flödet under de första 10 minuterna.</p>{FIG}'
      '<p>Hur mycket vatten har runnit in efter 10 minuter?</p>',
      Num(210, 'liter'),
      [S('Vattenmängden är arean under flödesgrafen: \\(V=\\displaystyle\\int_0^{10}r(t)\\,dt\\)',
         P('Flödet är liter per minut och tiden är minuter, så arean blir liter. Dela området i en rektangel och en triangel.')),
       S('Rektangeln för \\(0\\le t\\le4\\): \\(A=bh\\)', M('A_1=4\\cdot30=120')),
       S('Triangeln för \\(4\\le t\\le10\\): \\(A=\\dfrac{bh}{2}\\)', M('A_2=\\frac{6\\cdot30}{2}=90')),
       S('Lägg ihop delarna', M('V=120+90=210'))],
      'Det har runnit in 210 liter.', 'Vad betyder arean under en graf som visar liter per minut?', 1,
      fig_pool(), raknare=False, formaga=('procedur', 'modellering')),
    U('integralen ur givna areor ovanför och under x-axeln', GEO,
      '<p>Figuren visar grafen till \\(f\\). Talen i de skuggade områdena är områdenas areor.</p>{FIG}'
      '<p>Bestäm \\(\\displaystyle\\int_0^6 f(x)\\,dx\\).</p>',
      Num(3),
      [S('Dela upp integralen vid \\(x=4\\): \\(\\displaystyle\\int_0^6 f(x)\\,dx=\\int_0^4 f(x)\\,dx+\\int_4^6 f(x)\\,dx\\)',
         P('Där grafen ligger ovanför x-axeln är integralen lika med arean. Där den ligger under är integralen minus arean.'),
         M('\\int_0^4 f(x)\\,dx=5'), M('\\int_4^6 f(x)\\,dx=-2')),
       S('Lägg ihop med tecken', M('\\int_0^6 f(x)\\,dx=5+(-2)=3'), P('Den geometriska arean är däremot \\(5+2=7\\).'))],
      'Integralen är 3.', 'Hur räknas ett område under x-axeln i en integral?', 1,
      fig_givna(), raknare=False, formaga=('begrepp',)),
    U('energin från solceller med trapetsmetoden', GRAF,
      '<p>Effekten från en solcellsanläggning mäts varje hel timme en förmiddag.</p>' + SOLTAB + '{FIG}'
      '<p>Uppskatta med trapetsmetoden hur mycket energi anläggningen ger mellan klockan 7 och 12.</p>',
      Num(16.7, 'kWh'),
      [S('Energin är arean under effektgrafen: \\(E=\\displaystyle\\int_7^{12}P(t)\\,dt\\)',
         P('Trapetsmetoden binder ihop mätpunkterna med raka linjer. Området blir fem trapets med bredden 1 h.')),
       S('Trapetsets area: \\(A=\\dfrac{h(a+b)}{2}\\)',
         M('E\\approx\\frac{0{,}4+1{,}6}{2}+\\frac{1{,}6+3{,}0}{2}+\\frac{3{,}0+4{,}2}{2}'), M('\\quad+\\frac{4{,}2+5{,}0}{2}+\\frac{5{,}0+5{,}4}{2}'),
         P('Bredden är 1 h i alla trapets, så varje term multipliceras med 1.')),
       S('Summera trapetsen', M('E\\approx1{,}0+2{,}3+3{,}6+4{,}6+5{,}2=16{,}7'))],
      'Anläggningen ger ungefär 16,7 kWh.', 'Vad blir arean under en graf som visar kW mot tid i timmar? Vilken form har området mellan två mätpunkter?', 2,
      fig_sol(), raknare=True, formaga=('procedur', 'modellering'), kg='Svara i kWh.'),
    U('för stor eller för liten rektangelsumma', GEO,
      '<p>Figuren visar en avtagande funktion \\(f\\). Arean under grafen mellan \\(x=0\\) och \\(x=4\\) uppskattas med fyra rektanglar. '
      'Varje rektangels höjd är funktionsvärdet i rektangelns vänstra kant.</p>{FIG}<p>Blir uppskattningen för stor eller för liten?</p>',
      Alt([('Den blir för stor.', True, 'Funktionen avtar, så varje rektangel sticker upp ovanför grafen.'),
           ('Den blir för liten.', False, 'Det gäller när funktionen växer och höjden tas i vänstra kanten.'),
           ('Den blir exakt rätt.', False, 'Rektanglarna har raka övre kanter, men grafen sjunker inom varje delintervall.'),
           ('Det går inte att avgöra utan funktionens formel.', False, 'Det räcker att veta att funktionen är avtagande.')]),
      [S('Rektangelsumma med vänstra kanten: \\(A\\approx f(0)+f(1)+f(2)+f(3)\\)',
         P('Alla rektanglar har bredden 1, så arean av varje rektangel är lika med höjden.')),
       S('Avtagande funktion: \\(f(x)\\) är störst i vänstra kanten',
         P('På varje delintervall är funktionsvärdet i vänstra kanten det största. Rektangeln räcker därför upp ovanför grafen, som figuren visar.'),
         P('Rektanglarna täcker hela området och lite till, så summan blir större än arean.'))],
      'Uppskattningen blir för stor.', 'Jämför rektanglarnas övre kanter med grafen. Ligger de ovanför eller under?', 1,
      fig_rektanglar(), raknare=False, formaga=('begrepp',)),
    U('den övre gränsen när arean är känd', GEO,
      '<p>Området under linjen \\(y=x\\) mellan \\(x=0\\) och \\(x=b\\) har arean 12,5 areaenheter.</p>{FIG}<p>Bestäm \\(b\\).</p>',
      Num(5),
      [S('Området är en triangel: \\(A=\\dfrac{bh}{2}\\)',
         P('Basen är \\(b\\). Höjden är linjens värde i \\(x=b\\), alltså också \\(b\\).'), M('\\frac{b\\cdot b}{2}=12{,}5')),
       S('Lös ut \\(b\\)', M('b^2=25\\ \\Rightarrow\\ b=5'), P('Lösningen \\(b=-5\\) passar inte, eftersom gränsen ligger till höger om 0.')),
       S('Kontroll med integralen \\(\\displaystyle\\int_0^5x\\,dx\\)', M('\\int_0^5x\\,dx=\\left[\\frac{x^2}{2}\\right]_0^5=\\frac{25}{2}=12{,}5'))],
      '\\(b=5\\)', 'Vilken geometrisk figur är området? Uttryck dess area med \\(b\\).', 2,
      fig_ovre_grans(), raknare=False, formaga=('procedur', 'problemlösning')),
    U('dela upp en integral i två delar', GEO,
      '<p>Grafen till \\(f\\) ligger över x-axeln. Det gäller att \\(\\displaystyle\\int_2^7 f(x)\\,dx=12\\) och '
      '\\(\\displaystyle\\int_2^4 f(x)\\,dx=5\\).</p>{FIG}<p>Bestäm \\(\\displaystyle\\int_4^7 f(x)\\,dx\\).</p>',
      Num(7),
      [S('Integralen kan delas upp: \\(\\displaystyle\\int_2^7 f(x)\\,dx=\\int_2^4 f(x)\\,dx+\\int_4^7 f(x)\\,dx\\)',
         P('Hela området från 2 till 7 består av delen från 2 till 4 och delen från 4 till 7.'), M('12=5+\\int_4^7 f(x)\\,dx')),
       S('Lös ut den sökta integralen', M('\\int_4^7 f(x)\\,dx=12-5=7'))],
      'Integralen är 7.', 'Hur hänger de tre områdena ihop i figuren?', 1,
      fig_dela(), raknare=False, formaga=('begrepp',)),
    U('en hiss som åker upp och ner', GRAF,
      '<p>Grafen visar hastigheten för en hiss under 16 sekunder. Positiv hastighet betyder att hissen åker uppåt.</p>{FIG}'
      '<p>Hur långt ovanför startläget är hissen efter 16 sekunder?</p>',
      Num(10, 'm'),
      [S('Förflyttningen är arean under hastighetsgrafen, med tecken: \\(s=\\displaystyle\\int_0^{16}v(t)\\,dt\\)',
         P('Area ovanför t-axeln är rörelse uppåt, och area under t-axeln är rörelse nedåt.')),
       S('Uppåt för \\(0\\le t\\le10\\), ett trapets: \\(A=\\dfrac{h(a+b)}{2}\\)',
         P('De parallella sidorna är 10 s och 6 s, och höjden är 2 m/s.'), M('A_1=\\frac{2\\cdot(10+6)}{2}=16'), P('Hissen åker 16 m uppåt.')),
       S('Nedåt för \\(11\\le t\\le16\\), också ett trapets',
         P('De parallella sidorna är 5 s och 3 s, och höjden är 1,5 m/s.'), M('A_2=\\frac{1{,}5\\cdot(5+3)}{2}=6'), P('Hissen åker 6 m nedåt.')),
       S('Lägg ihop med tecken', M('s=16-6=10'))],
      'Hissen är 10 m ovanför startläget.', 'Vad betyder ett område under t-axeln i en hastighetsgraf?', 2,
      fig_hiss(), raknare=False, formaga=('procedur', 'modellering')),
    U('geometrisk area när grafen går under x-axeln', GEO,
      '<p>Bestäm den geometriska arean mellan linjen \\(y=2-x\\) och x-axeln för \\(0\\le x\\le5\\).</p>{FIG}',
      Num(6.5),
      [S('Linjen skär x-axeln där \\(2-x=0\\)', M('x=2')),
       S('Två trianglar: \\(A=\\dfrac{bh}{2}\\)',
         P('Ovanför x-axeln, \\(0\\le x\\le2\\): basen 2 och höjden 2.'), M('A_1=\\frac{2\\cdot2}{2}=2'),
         P('Under x-axeln, \\(2\\le x\\le5\\): basen 3 och höjden 3, eftersom \\(y(5)=-3\\).'), M('A_2=\\frac{3\\cdot3}{2}=4{,}5')),
       S('Den geometriska arean räknar båda delarna som positiva', M('A=2+4{,}5=6{,}5'),
         P('Integralen \\(\\displaystyle\\int_0^5(2-x)\\,dx\\) blir i stället \\(2-4{,}5=-2{,}5\\), eftersom området under x-axeln räknas negativt.'))],
      'Arean är 6,5 areaenheter.', 'Var skär linjen x-axeln? Räkna areorna på var sida för sig.', 2,
      fig_tecken(), raknare=False, formaga=('procedur', 'begrepp')),
]
