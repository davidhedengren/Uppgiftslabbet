"""Påfyllnad Ma3c trig_tillampningar (7 december 2026), omgång 3 i den löpande Ma3c-påfyllnaden.

Området hade 19 kort på nivå 1–2, flera nästan likadana (bilar från en korsning, observationspunkter mot en boj).
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4) med egna sammanhang: klockans
visare, karusell, takstolar, segel, fotbollsmål, orientering, mobilmaster, gavel, sexhörning och NP-uppgifterna
”Beräkna tomtens area” (tre sidor) och ”Bestäm den spetsiga vinkeln v så att triangeln får arean 24,0 cm²”.

  Avstånd och triangulering 13    Areor i tillämpningar 12    Välja metod 7

Bara kurs 1c (Ma3b saknar trigonometri). Miniräknare på alla kort som kräver trigonometriska värden.
Alla svar räknas om här. Logg: agent/MA3_TRIG_TILLAMPNINGAR_2026-12-07.md.

  python tools/bygg-ma3-trig-tillampningar-2026-12-07.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRA, GRON, INK, tt, linje, cirkel, polygon  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 trig_tillampningar 2026-12-07'
OMR = 'trig_tillampningar'
K3C = ['1c']
FA, FY, FM = 'Avstånd och triangulering', 'Areor i tillämpningar', 'Välja metod'
COS = r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)'
SIN = r'Sinussatsen: \(\frac{a}{\sin A}=\frac{b}{\sin B}\)'
AREA = r'Areasatsen: \(T=\frac{ab\sin C}{2}\)'
R = math.radians
sin, cos = (lambda v: math.sin(R(v))), (lambda v: math.cos(R(v)))
acos = lambda x: math.degrees(math.acos(x))
asin = lambda x: math.degrees(math.asin(x))


def c(v, d=1):
    """Tal med decimalkomma för LaTeX."""
    return H.tx(v, d)


def cs(a, b, v):
    return math.sqrt(a * a + b * b - 2 * a * b * cos(v))


def tri(P, namn=(), sidor=(), vinklar=(), W=380, H_=240, label='', extra='', fyll=None):
    """Triangel eller fyrhörning med hörn P (pixlar). sidor: (i, j, text, dx, dy). vinklar: (i, text, r)."""
    n = len(P)
    ut = []
    if fyll:
        ut.append(polygon(P, fill=fyll, stroke='none', w=0, opacity=0.18))
    for i in range(n):
        ut.append(linje(*P[i], *P[(i + 1) % n], INK, 2.4))
    for (i, text, r) in vinklar:
        a, b, cc = P[i], P[(i - 1) % n], P[(i + 1) % n]
        v1 = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        v2 = math.atan2(-(cc[1] - a[1]), cc[0] - a[0])
        d = (v2 - v1) % (2 * math.pi)
        if d > math.pi:
            v1, v2, d = v2, v1, 2 * math.pi - d
        pts = [(a[0] + r * math.cos(v1 + d * k / 30), a[1] - r * math.sin(v1 + d * k / 30)) for k in range(31)]
        ut.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{ORA}" stroke-width="1.8"/>')
        mv = v1 + d / 2
        ut.append(tt(a[0] + (r + 16) * math.cos(mv), a[1] - (r + 16) * math.sin(mv) + 5, text, 14, 'middle', ORA, True, True))
    for (i, j, text, dx, dy) in sidor:
        (x1, y1), (x2, y2) = P[i], P[j]
        ut.append(tt((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, text, 14, 'middle', BLA, True, True))
    ut.append(extra)
    for k, nm in enumerate(namn):
        if nm:
            x, y = P[k]
            ut.append(cirkel(x, y, 4, INK, '#fff'))
            cx_, cy_ = sum(q[0] for q in P) / n, sum(q[1] for q in P) / n
            L = math.hypot(x - cx_, y - cy_) or 1
            ut.append(tt(x + 18 * (x - cx_) / L, y + 18 * (y - cy_) / L + 5, nm, 15, 'middle', INK, True, True))
    return H.svg(W, H_, ''.join(ut), label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')  # c() ger LaTeX-komma, svarsraden är vanlig text
        q =O.kort(OMR, 4, K3C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    v1 = 0.5 * 6 * 4.5 * sin(40)
    K(FY, 1, p('Ett trädgårdsland har formen av en triangel. Två av sidorna är 6,0 m och 4,5 m, och vinkeln mellan dem är 40°.')
      + tri([(40, 200), (340, 200), (40 + 225 * cos(40), 200 - 225 * sin(40))], (), [(0, 1, '6,0 m', 0, 22), (0, 2, '4,5 m', -34, 0)],
            [(0, '40°', 34)], label='Triangelformat trädgårdsland med sidorna 6,0 m och 4,5 m och vinkeln 40° mellan dem', fyll=GRON)
      + p('Hur stor är landets area?'),
      [li(AREA, p('Två sidor och vinkeln mellan dem är kända.')),
       li('Sätt in sidorna 6,0 m och 4,5 m och vinkeln 40°', mt(r'T=\frac{6{,}0\cdot4{,}5\cdot\sin40^\circ}{2}\approx' + c(v1, 2)))],
      f'Arean är cirka {c(v1)} m².', 'Du känner till två sidor och vinkeln mellan dem. Vilken areaformel passar?', round(v1, 2),
      tol=0.01, enhet='m²')

    v2 = cs(8, 12, 60)
    K(FA, 1, p('På en klocka är timvisaren 8,0 cm och minutvisaren 12 cm lång. Klockan är två.')
      + p('Hur långt är det mellan visarnas spetsar?'),
      [li('Vinkeln mellan visarna', p(r'Mellan två timmar på urtavlan är det \(360^\circ/12=30^\circ\). Klockan två är vinkeln \(2\cdot30^\circ=60^\circ\).')),
       li(COS, al(r'c^2=8{,}0^2+12^2-2\cdot8{,}0\cdot12\cdot\cos60^\circ=112', r'c=\sqrt{112}\approx' + c(v2, 2)))],
      f'Avståndet är cirka {c(v2)} cm.', 'Hur stor vinkel är det mellan två timmar på urtavlan? Använd sedan cosinussatsen.', round(v2, 2),
      tol=0.01, enhet='cm')
    assert abs(v2 ** 2 - 112) < 1e-9

    r3 = 'Cosinussatsen'
    K(FM, 1, p('I triangeln är alla tre sidorna kända. Du vill bestämma vinkeln \\(v\\).')
      + tri([(40, 200), (330, 200), (210, 50)], (), [(0, 1, '9,0 cm', 0, 22), (1, 2, '6,5 cm', 30, 0), (0, 2, '7,0 cm', -30, -6)],
            [(0, 'v', 34)], label='Triangel med sidorna 9,0, 6,5 och 7,0 cm och den sökta vinkeln v')
      + p('Vilken sats använder du?'),
      [li(r'Tre sidor och ingen vinkel: ' + COS, p('Cosinussatsen kopplar ihop alla tre sidorna med en av vinklarna.')),
       li('Sinussatsen och areasatsen behöver en känd vinkel', p('Här är ingen vinkel känd, så de kan inte användas först.'))],
      r3, 'Hur många vinklar är kända? Vilken sats klarar sig utan känd vinkel?', r3, formaga=('begrepp',), mr=False,
      alt=[('Sinussatsen', 'Sinussatsen kräver en känd vinkel och sidan mittemot. Här är ingen vinkel känd.'),
           (r3, None),
           ('Areasatsen', 'Areasatsen ger arean och kräver en känd vinkel.'),
           ('Pythagoras sats', 'Triangeln är inte rätvinklig, eftersom 7,0² + 6,5² ≠ 9,0².')])

    v4 = 0.5 * 30 * 45 * sin(120)
    K(FY, 1, p('Figuren visar en tomt som har formen av en triangel.')
      + tri([(150, 200), (360, 200), (150 + 140 * cos(120), 200 - 140 * sin(120))], (), [(0, 1, '45 m', 0, 22), (0, 2, '30 m', 28, 0)],
            [(0, '120°', 26)], label='Triangelformad tomt med sidorna 30 m och 45 m och vinkeln 120° mellan dem', fyll=ORA)
      + p('Beräkna tomtens area.'),
      [li(AREA, p('Vinkeln 120° ligger mellan sidorna 30 m och 45 m.')),
       li('Sätt in sidorna 30 m och 45 m och vinkeln 120°', mt(r'T=\frac{30\cdot45\cdot\sin120^\circ}{2}\approx' + c(v4, 0)))],
      f'Tomtens area är cirka {c(v4, 0)} m².', 'Vilken vinkel ligger mellan de två kända sidorna?', round(v4, 1), tol=0.5, enhet='m²')

    v5 = cs(3, 3, 100)
    K(FA, 1, p('Två barn sitter på en karusell, båda 3,0 m från mitten. Vinkeln mellan deras platser, räknat från mitten, är 100°.')
      + p('Hur långt är det mellan barnen?'),
      [li('Triangeln mitten–barn–barn', p('Två sidor är 3,0 m och vinkeln mellan dem är 100°.')),
       li(COS, al(r'c^2=3{,}0^2+3{,}0^2-2\cdot3{,}0\cdot3{,}0\cdot\cos100^\circ\approx' + c(v5 ** 2, 2), r'c\approx' + c(v5, 2)))],
      f'Avståndet är cirka {c(v5)} m.', 'Rita triangeln mellan mitten och barnen. Vilka delar känner du till?', round(v5, 2), tol=0.01, enhet='m')

    v7 = 0.5 * 4.2 * 6.0 * sin(75)
    K(FY, 1, p('Ett segel har formen av en triangel. Seglets kanter längs masten och bommen är 6,0 m respektive 4,2 m, och vinkeln mellan masten och bommen är 75°.')
      + p('Hur stor är seglets area?'),
      [li(AREA, p('Vinkeln 75° ligger mellan kanterna 6,0 m och 4,2 m.')),
       li('Sätt in kanterna 6,0 m och 4,2 m och vinkeln 75°', mt(r'T=\frac{6{,}0\cdot4{,}2\cdot\sin75^\circ}{2}\approx' + c(v7, 2)))],
      f'Seglets area är cirka {c(v7)} m².', 'Använd de två kanterna och vinkeln mellan dem.', round(v7, 2), tol=0.01, enhet='m²')

    v8 = 50 * sin(40) / sin(75)
    K(FA, 1, p('För att mäta avståndet över en sjö mäter Elsa upp sträckan AB = 50 m längs stranden. Vinkeln vid A är 40° och vinkeln vid C är 75°.')
      + tri([(40, 200), (300, 200), (220, 60)], ('A', 'B', 'C'), [(0, 1, '50 m', 0, 22)], [(0, '40°', 34), (2, '75°', 26)],
            label='Triangel ABC där AB är 50 m, vinkeln vid A är 40° och vinkeln vid C är 75°')
      + p('Bestäm avståndet BC.'),
      [li(SIN, p('Sidan BC står mittemot vinkeln A, och AB mittemot vinkeln C.') + mt(r'\frac{BC}{\sin40^\circ}=\frac{50}{\sin75^\circ}')),
       li('Lös ut BC', mt(r'BC=\frac{50\cdot\sin40^\circ}{\sin75^\circ}\approx' + c(v8, 1)))],
      f'Avståndet BC är cirka {c(v8, 0)} m.', 'Vilken sida står mittemot vinkeln 40°? Och mittemot 75°?', round(v8, 1), tol=0.1, enhet='m')

    r9 = r'\(\frac{40\cdot55\cdot\sin65^\circ}{2}\)'
    K(FM, 1, p('En triangel har två sidor som är 40 m och 55 m. Vinkeln mellan sidorna är 65°.') + p('Vilket uttryck ger triangelns area?'),
      [li(AREA, p('Det är sinus för vinkeln mellan sidorna, och produkten delas med två.')),
       li('Sätt in sidorna och vinkeln', mt(r'T=\frac{40\cdot55\cdot\sin65^\circ}{2}'))],
      r9, 'Areasatsen innehåller sinus för vinkeln mellan sidorna.', r9, formaga=('begrepp',), mr=False,
      alt=[(r'\(40\cdot55\cdot\sin65^\circ\)', 'Produkten ska delas med två, precis som i formeln bas · höjd / 2.'),
           (r'\(\frac{40\cdot55\cdot\cos65^\circ}{2}\)', 'Areasatsen använder sinus, inte cosinus. Höjden är 40 · sin 65°.'),
           (r9, None),
           (r'\(\frac{40\cdot55}{2}\)', 'Det gäller bara när vinkeln är rät. Här är vinkeln 65°.')])

    v12 = cs(4, 4, 110)
    K(FA, 1, p('Två takbjälkar som är 4,0 m långa möts i nocken med vinkeln 110°. Bjälkarnas nedre ändar vilar på husets ytterväggar.')
      + tri([(40, 170), (340, 170), (190, 170 - 150 / math.tan(R(55)))], (), [(0, 2, '4,0 m', -26, -6), (1, 2, '4,0 m', 26, -6), (0, 1, 'husets bredd', 0, 22)],
            [(2, '110°', 22)], H_=200, label='Två takbjälkar på 4,0 m som möts med vinkeln 110°')
      + p('Hur brett är huset?'),
      [li('Bredden är tredje sidan i triangeln', p('Två sidor är 4,0 m och vinkeln mellan dem är 110°.')),
       li(COS, al(r'c^2=4{,}0^2+4{,}0^2-2\cdot4{,}0\cdot4{,}0\cdot\cos110^\circ\approx' + c(v12 ** 2, 1), r'c\approx' + c(v12, 2)))],
      f'Huset är cirka {c(v12)} m brett.', 'Takbjälkarna och husets bredd bildar en triangel. Vilken vinkel ligger mellan bjälkarna?',
      round(v12, 2), tol=0.01, enhet='m')

    r13 = 'Sinussatsen'
    K(FM, 1, p('I triangeln är två vinklar och sidan \\(a\\) kända. Du vill bestämma sidan \\(b\\).')
      + tri([(40, 200), (330, 200), (230, 60)], ('A', 'B', 'C'), [(1, 2, 'a = 8,0 cm', 52, -4), (0, 2, 'b', -12, -10)],
            [(0, '35°', 34), (1, '62°', 30)], label='Triangel ABC med vinkeln A 35°, vinkeln B 62° och sidan a 8,0 cm')
      + p('Vilken sats ger \\(b\\) direkt?'),
      [li(r'Sidan \(a\) och vinkeln \(A\) mittemot är kända', p(r'Vinkeln \(B\) står mittemot den sökta sidan \(b\).')),
       li(SIN, mt(r'\frac{b}{\sin62^\circ}=\frac{8{,}0}{\sin35^\circ}'))],
      r13, 'Finns det en sida och en vinkel mittemot varandra som båda är kända?', r13, formaga=('begrepp',), mr=False,
      alt=[(r13, None),
           ('Cosinussatsen', 'Cosinussatsen behöver två sidor. Här är bara en sida känd.'),
           ('Areasatsen', 'Areasatsen ger arean, inte en sida, och behöver två sidor.'),
           ('Det går inte utan fler mått', 'En sida och två vinklar bestämmer triangeln helt.')])

    K(FY, 1, p('En triangel har arean 20 cm². Två av sidorna är 8,0 cm och 10 cm, och \\(v\\) är vinkeln mellan dem.')
      + p(r'Bestäm \(\sin v\).'),
      [li(AREA, mt(r'20=\frac{8{,}0\cdot10\cdot\sin v}{2}=40\sin v')),
       li(r'Lös ut \(\sin v\)', mt(r'\sin v=\frac{20}{40}=0{,}5'))],
      r'\(\sin v=0{,}5\)', 'Sätt in arean och sidorna i areasatsen.', 0.5, mr=False)

    v15 = cs(16, 17, 25)
    K(FA, 1, p('En fotbollsspelare står 16 m från den ena målstolpen och 17 m från den andra. Vinkeln mellan siktlinjerna mot stolparna är 25°.')
      + p('Hur brett är målet?'),
      [li('Spelaren och stolparna bildar en triangel', p('Två sidor är 16 m och 17 m, och vinkeln mellan dem är 25°.')),
       li(COS, al(r'c^2=16^2+17^2-2\cdot16\cdot17\cdot\cos25^\circ\approx' + c(v15 ** 2, 1), r'c\approx' + c(v15, 2)))],
      f'Målet är cirka {c(v15)} m brett.', 'Målets bredd är sidan mittemot vinkeln 25°.', round(v15, 2), tol=0.01, enhet='m')

    # ================================================================== nivå 2
    v16 = asin(24 / 40)
    K(FY, 2, p('Två sidor i en triangel är 8,0 cm och 10 cm. Bestäm den spetsiga vinkeln \\(v\\) mellan sidorna så att triangeln får arean 24,0 cm².'),
      [li(AREA, al(r'24{,}0=\frac{8{,}0\cdot10\cdot\sin v}{2}', r'\sin v=\frac{24{,}0}{40}=0{,}6')),
       li('Den spetsiga vinkeln', mt(r'v=\sin^{-1}0{,}6\approx' + c(v16, 1) + r'^\circ'))],
      f'Vinkeln är cirka {c(v16)}°.', 'Ställ upp areasatsen med v som okänd och lös ut sin v.', round(v16, 2), tol=0.05, enhet='°')

    v17 = acos((11 ** 2 + 13 ** 2 - 7.32 ** 2) / (2 * 11 * 13))
    K(FA, 2, p('Ett fotbollsmål är 7,32 m brett. En spelare står 11 m från den ena stolpen och 13 m från den andra.')
      + p('Hur stor är vinkeln mellan spelarens siktlinjer mot stolparna?'),
      [li(COS + ', löst för vinkeln', mt(r'\cos v=\frac{11^2+13^2-7{,}32^2}{2\cdot11\cdot13}\approx' + c((11 ** 2 + 13 ** 2 - 7.32 ** 2) / 286, 4))),
       li('Vinkeln', mt(r'v\approx' + c(v17, 1) + r'^\circ'))],
      f'Vinkeln är cirka {c(v17)}°.', 'Alla tre sidor är kända. Målets bredd står mittemot den sökta vinkeln.', round(v17, 2), tol=0.05, enhet='°')

    v21 = 5 * 8 * sin(65)
    K(FY, 2, p('En parallellogram har sidorna 5,0 cm och 8,0 cm. Den spetsiga vinkeln mellan sidorna är 65°.') + p('Bestäm parallellogrammens area.'),
      [li('En diagonal delar parallellogrammen i två lika stora trianglar', p('Varje triangel har sidorna 5,0 cm och 8,0 cm med vinkeln 65° mellan.')),
       li(AREA + r', två gånger', mt(r'A=2\cdot\frac{5{,}0\cdot8{,}0\cdot\sin65^\circ}{2}=40\sin65^\circ\approx' + c(v21, 1)))],
      f'Arean är cirka {c(v21)} cm².', 'Dra en diagonal. Vilka två trianglar får du?', round(v21, 2), tol=0.01, enhet='cm²')

    v22 = cs(400, 300, 110)
    def fig22():
        A, B = (40, 190), (40 + 0.5 * 400, 190)
        Cx, Cy = B[0] + 0.5 * 300 * cos(70), B[1] - 0.5 * 300 * sin(70)
        ex = linje(B[0], B[1], B[0] + 60, B[1], GRA, 1.6, '6 4') + linje(A[0], A[1], Cx, Cy, '#fff', 3.6) + linje(A[0], A[1], Cx, Cy, ROD, 2.2, '7 5')
        return tri([A, B, (Cx, Cy)], ('Start', '', 'Mål'), [(0, 1, '400 m', 0, 22), (1, 2, '300 m', 36, 0)], [], W=360, H_=230, extra=ex
                   + tt(B[0] + 34, B[1] - 10, '70°', 14, 'start', ORA, True, True),
                   label='Löparen springer 400 m, svänger 70° och springer 300 m. Den streckade linjen är avståndet till starten.')
    K(FA, 2, p('En orienterare springer 400 m rakt fram. Där svänger hon 70° åt vänster och springer 300 m till.') + fig22()
      + p('Hur långt från starten är hon då?'),
      [li('Vinkeln i triangeln', p(r'Hon svänger 70° från den gamla riktningen. Vinkeln i triangeln vid svängen är därför \(180^\circ-70^\circ=110^\circ\).')),
       li(COS, al(r'c^2=400^2+300^2-2\cdot400\cdot300\cdot\cos110^\circ\approx' + c(v22 ** 2, 0), r'c\approx' + c(v22, 0)))],
      f'Hon är cirka {c(v22, 0)} m från starten.', 'Svängen är inte vinkeln i triangeln. Hur stor är vinkeln mellan de två sträckorna?',
      round(v22, 1), tol=0.5, enhet='m', formaga=('modellering', 'problemlösning'))

    r23 = 'Tre vinklar'
    K(FM, 2, p('Vilka uppgifter räcker inte för att bestämma alla sidor i en triangel?'),
      [li('Tre vinklar bestämmer bara triangelns form', p('En triangel med vinklarna 50°, 60° och 70° kan vara stor eller liten. Alla sådana trianglar är likformiga.')),
       li(r'De andra fallen bestäms av ' + COS + ' eller sinussatsen', p('Tre sidor, två sidor med vinkeln mellan, och en sida med två vinklar ger alltid en enda triangel.'))],
      r23, 'Vilka uppgifter säger något om triangelns storlek?', r23, formaga=('begrepp',), mr=False,
      alt=[('Tre sidor', 'Tre sidor bestämmer triangeln. Vinklarna fås med cosinussatsen.'),
           ('Två sidor och vinkeln mellan dem', 'Den tredje sidan fås direkt med cosinussatsen.'),
           (r23, None),
           ('En sida och två vinklar', 'Den tredje vinkeln är 180° minus de två andra, och sidorna fås med sinussatsen.')])

    v24 = 6 * 0.5 * 4 * 4 * sin(60)
    hex_ = [(190 + 90 * math.cos(R(60 * k)), 120 - 90 * math.sin(R(60 * k))) for k in range(6)]
    ex24 = ''.join(linje(190, 120, x, y, GRA, 1.4, '5 4') for x, y in hex_) + cirkel(190, 120, 3.5, INK)
    K(FY, 2, p('En regelbunden sexhörning har sidan 4,0 cm. Den kan delas i sex likadana trianglar med ett hörn i mitten.')
      + tri(hex_, (), [(0, 1, '4,0 cm', 22, -6)], [], W=380, H_=240, extra=ex24, label='Regelbunden sexhörning uppdelad i sex trianglar från mitten')
      + p('Bestäm sexhörningens area.'),
      [li(r'Vinkeln i mitten: \(360^\circ/6=60^\circ\)', p('Varje triangel har två sidor 4,0 cm (från mitten till hörnen) och vinkeln 60° mellan dem.')),
       li(AREA + ', sex gånger', mt(r'A=6\cdot\frac{4{,}0\cdot4{,}0\cdot\sin60^\circ}{2}=48\sin60^\circ\approx' + c(v24, 1)))],
      f'Arean är cirka {c(v24)} cm².', 'Hur stor är vinkeln i mitten för varje triangel? Hur långt är det från mitten till ett hörn?',
      round(v24, 2), tol=0.01, enhet='cm²', formaga=('problemlösning',))

    v25 = 40 * sin(58) / sin(50)
    K(FA, 2, p('Lina står vid A och ser ett träd T på andra sidan ån. Hon går 40 m längs ån till B. Vinkeln TAB är 72° och vinkeln TBA är 58°.')
      + p('Hur långt är det från A till trädet?'),
      [li('Vinkeln vid trädet', mt(r'T=180^\circ-72^\circ-58^\circ=50^\circ')),
       li(SIN, p('Sidan AT står mittemot vinkeln B, och AB mittemot vinkeln T.') + mt(r'AT=\frac{40\cdot\sin58^\circ}{\sin50^\circ}\approx' + c(v25, 1)))],
      f'Det är cirka {c(v25, 0)} m till trädet.', 'Bestäm först vinkeln vid trädet. Vilken sida står mittemot vilken vinkel?', round(v25, 1),
      tol=0.1, enhet='m')

    v26 = 2 * 0.5 / (1.2 * sin(50))
    K(FY, 2, p('En triangelformad skylt ska ha arean 0,50 m². Två av kanterna bildar vinkeln 50° med varandra. Den ena kanten är 1,2 m.')
      + p('Hur lång ska den andra kanten vara?'),
      [li(AREA + r' med den okända kanten \(x\)', mt(r'0{,}50=\frac{1{,}2\cdot x\cdot\sin50^\circ}{2}')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{2\cdot0{,}50}{1{,}2\cdot\sin50^\circ}\approx' + c(v26, 2)))],
      f'Kanten ska vara cirka {c(v26, 2)} m.', 'Ställ upp areasatsen med den okända kanten som x.', round(v26, 3), tol=0.005, enhet='m')

    v27 = 0.5 * 5 * 5 * sin(120)
    K(FY, 2, p('En husgavel har formen av en triangel. De två takkanterna är 5,0 m långa och bildar vinkeln 120° med varandra. Gaveln ska målas.')
      + p('Hur stor yta ska målas?'),
      [li(AREA, p('Gaveln är en triangel med två sidor 5,0 m och vinkeln 120° mellan dem.')),
       li('Sätt in takkanterna 5,0 m och vinkeln 120°', mt(r'T=\frac{5{,}0\cdot5{,}0\cdot\sin120^\circ}{2}\approx' + c(v27, 2)))],
      f'Ytan är cirka {c(v27)} m².', 'Takkanterna är två sidor i triangeln. Vilken vinkel ligger mellan dem?', round(v27, 2), tol=0.01, enhet='m²')

    v28 = acos((3.2 ** 2 + 2.1 ** 2 - 2.6 ** 2) / (2 * 3.2 * 2.1))
    K(FA, 2, p('Två mobilmaster A och B står 3,2 km från varandra. En telefon är 2,1 km från mast A och 2,6 km från mast B.')
      + p('Hur stor vinkel bildar riktningen från A mot telefonen med riktningen från A mot B?'),
      [li('Triangeln A–B–telefon', p('Alla tre sidor är kända. Den sökta vinkeln vid A står mittemot sidan 2,6 km.')),
       li(COS + ', löst för vinkeln', al(r'\cos A=\frac{3{,}2^2+2{,}1^2-2{,}6^2}{2\cdot3{,}2\cdot2{,}1}\approx' + c((3.2 ** 2 + 2.1 ** 2 - 2.6 ** 2) / 13.44, 4),
                                          r'A\approx' + c(v28, 1) + r'^\circ'))],
      f'Vinkeln är cirka {c(v28)}°.', 'Vilken sida står mittemot vinkeln vid A?', round(v28, 2), tol=0.05, enhet='°')

    r29 = 'Hon har använt cosinus i stället för sinus.'
    K(FM, 2, p(r'Kim ska räkna ut arean av en triangel med sidorna 7 cm och 9 cm och vinkeln 50° mellan dem. Hon skriver \(T=\frac{7\cdot9\cdot\cos50^\circ}{2}\).')
      + p('Vilket fel har Kim gjort?'),
      [li(AREA, p(r'Triangelns höjd mot sidan 9 cm är \(7\sin50^\circ\), inte \(7\cos50^\circ\).')),
       li('Rätt uträkning', mt(r'T=\frac{7\cdot9\cdot\sin50^\circ}{2}\approx' + c(0.5 * 63 * sin(50), 1)))],
      r29, 'Jämför Kims uttryck med areasatsen.', r29, formaga=('begrepp', 'resonemang'), mr=False,
      alt=[(r29, None),
           ('Hon ska inte dela med 2.', 'Areasatsen har faktorn 1/2, precis som bas · höjd / 2.'),
           ('Hon ska använda vinkeln 130°.', 'Vinkeln mellan sidorna är 50°. Sinus för 130° är lika med sinus för 50°, så det ändrar ingenting.'),
           ('Hon har inte gjort något fel.', 'cos 50° ≈ 0,64 och sin 50° ≈ 0,77, så hennes svar blir för litet.')])

    # ================================================================== nivå 3
    vinkel_a = acos((100 ** 2 + 85 ** 2 - 70 ** 2) / (2 * 100 * 85))
    v30 = 0.5 * 100 * 85 * sin(vinkel_a)
    K(FY, 3, p('I figuren visas en tomt som har sidlängderna 100 m, 70 m och 85 m.')
      + tri([(40, 200), (340, 200), (40 + 255 * cos(vinkel_a), 200 - 255 * sin(vinkel_a))], ('A', 'B', 'C'),
            [(0, 1, '100 m', 0, 22), (1, 2, '70 m', 30, 0), (0, 2, '85 m', -30, -6)], [], label='Triangelformad tomt med sidorna 100 m, 70 m och 85 m', fyll=GRON)
      + p('Beräkna tomtens area.'),
      [li(COS + ' ger en vinkel', al(r'\cos A=\frac{100^2+85^2-70^2}{2\cdot100\cdot85}\approx' + c(math.cos(R(vinkel_a)), 4), r'A\approx' + c(vinkel_a, 2) + r'^\circ')),
       li(AREA, mt(r'T=\frac{100\cdot85\cdot\sin' + c(vinkel_a, 2) + r'^\circ}{2}\approx' + c(v30, 0)))],
      f'Tomtens area är cirka {c(v30, 0)} m².', 'Ingen vinkel är känd. Bestäm en vinkel först och använd sedan areasatsen.',
      round(v30, 0), tol=5, enhet='m²', formaga=('problemlösning', 'procedur'))

    h31 = 50 * sin(32) / sin(16) * sin(48)
    def fig31():
        k = 2.2
        A, B = (40, 230), (40 + k * 50, 230)
        T = (B[0] + k * (50 * sin(32) / sin(16)) * cos(48), 230 - k * h31)
        bage = ''.join(f'{B[0] + 30 * math.cos(R(a)):.1f},{230 - 30 * math.sin(R(a)):.1f} ' for a in range(0, 49, 4))
        return tri([A, B, T], ('A', 'B', ''), [(0, 1, '50 m', 0, 22)], [(0, '32°', 40)], W=380, H_=270,
                   extra=linje(T[0], T[1], T[0], 230, INK, 4) + linje(B[0], B[1], T[0] + 30, 230, INK, 2.4)
                   + f'<polyline points="{bage.strip()}" fill="none" stroke="{ORA}" stroke-width="1.8"/>'
                   + tt(B[0] + 48, 218, '48°', 14, 'start', ORA, True, True) + tt(T[0] + 10, T[1] + 14, 'torn', 13, 'start', GRA),
                   label='Två punkter A och B, 50 m från varandra, i rak linje mot ett torn. Höjdvinklarna är 32° och 48°.')
    K(FA, 3, p('Från punkten A ser du toppen av ett torn under höjdvinkeln 32°. Du går 50 m rakt mot tornet till punkten B. Därifrån är höjdvinkeln 48°.')
      + fig31() + p('Hur högt är tornet?'),
      [li('Vinklarna i triangeln A–B–toppen', p(r'Vinkeln vid B är \(180^\circ-48^\circ=132^\circ\), och vinkeln vid toppen är \(180^\circ-32^\circ-132^\circ=16^\circ\).')),
       li(SIN + ' ger avståndet från B till toppen', mt(r'BT=\frac{50\cdot\sin32^\circ}{\sin16^\circ}\approx' + c(50 * sin(32) / sin(16), 1))),
       li(r'Höjden i den rätvinkliga triangeln: \(h=BT\cdot\sin48^\circ\)', mt(r'h\approx' + c(50 * sin(32) / sin(16), 1) + r'\cdot\sin48^\circ\approx' + c(h31, 1)))],
      f'Tornet är cirka {c(h31, 0)} m högt.', 'Använd triangeln A–B–tornets topp. Vilka vinklar har den?', round(h31, 1), tol=0.2, enhet='m',
      formaga=('problemlösning', 'modellering'))

    v32 = cs(8, 12, 45)
    K(FA, 3, p('På en klocka är timvisaren 8,0 cm och minutvisaren 12 cm lång. Klockan är halv fem.') + p('Hur långt är det mellan visarnas spetsar?'),
      [li('Vinkeln mellan visarna', p(r'Minutvisaren pekar på 6, det vill säga 180° från tolv. Timvisaren står mitt emellan 4 och 5: \(4{,}5\cdot30^\circ=135^\circ\). Vinkeln mellan visarna är \(180^\circ-135^\circ=45^\circ\).')),
       li(COS, al(r'c^2=8{,}0^2+12^2-2\cdot8{,}0\cdot12\cdot\cos45^\circ\approx' + c(v32 ** 2, 2), r'c\approx' + c(v32, 2)))],
      f'Avståndet är cirka {c(v32)} cm.', 'Var står timvisaren halv fem? Den har gått halvvägs mot nästa timme.', round(v32, 2), tol=0.01, enhet='cm',
      formaga=('problemlösning',))

    v33 = 180 - asin(24 / 40)
    K(FY, 3, p('Två sidor i en triangel är 8,0 cm och 10 cm. Triangelns area är 24,0 cm², och vinkeln \\(v\\) mellan sidorna är trubbig.') + p('Bestäm \\(v\\).'),
      [li(AREA, mt(r'\sin v=\frac{2\cdot24{,}0}{8{,}0\cdot10}=0{,}6')),
       li(r'Två vinklar har \(\sin v=0{,}6\): \(v\) och \(180^\circ-v\)', p(r'Den spetsiga är \(\sin^{-1}0{,}6\approx' + c(asin(0.6), 1) + r'^\circ\). Den trubbiga är \(180^\circ-' + c(asin(0.6), 1) + r'^\circ\approx' + c(v33, 1) + r'^\circ\).'))],
      f'Vinkeln är cirka {c(v33)}°.', 'Miniräknaren ger bara den spetsiga vinkeln. Vilken trubbig vinkel har samma sinusvärde?', round(v33, 2), tol=0.05,
      enhet='°', formaga=('begrepp', 'procedur'))

    bc = math.sqrt(49 + 64 - 2 * 7 * 8 * cos(60))
    vB = acos((49 + bc ** 2 - 64) / (2 * 7 * bc))
    K(FM, 3, p('I triangeln ABC är AB = 7,0 cm, AC = 8,0 cm och vinkeln A = 60°.') + p('Bestäm vinkeln B.'),
      [li(COS + ' ger BC', al(r'BC^2=7{,}0^2+8{,}0^2-2\cdot7{,}0\cdot8{,}0\cdot\cos60^\circ=57', r'BC=\sqrt{57}\approx' + c(bc, 2))),
       li(COS + ' igen, nu löst för vinkeln B', al(r'\cos B=\frac{7{,}0^2+57-8{,}0^2}{2\cdot7{,}0\cdot\sqrt{57}}\approx' + c(math.cos(R(vB)), 4), r'B\approx' + c(vB, 1) + r'^\circ')),
       li('Varför inte sinussatsen direkt?', p('Ingen sida mittemot en känd vinkel var känd från början. Först BC gör sinussatsen möjlig.'))],
      f'Vinkeln B är cirka {c(vB)}°.', 'Börja med den sida som står mittemot vinkeln 60°.', round(vB, 2), tol=0.05, enhet='°',
      formaga=('problemlösning', 'procedur'))
    assert abs(bc ** 2 - 57) < 1e-9

    # ================================================================== nivå 4
    ac = cs(40, 50, 80)
    vD = acos((30 ** 2 + 45 ** 2 - ac ** 2) / (2 * 30 * 45))
    v35 = 0.5 * 40 * 50 * sin(80) + 0.5 * 30 * 45 * sin(vD)
    K(FY, 4, p('En tomt har formen av fyrhörningen ABCD. Sidorna är AB = 40 m, BC = 50 m, CD = 30 m och DA = 45 m. Vinkeln B är 80°.')
      + p('Bestäm tomtens area.'),
      [li(r'Dela tomten längs diagonalen AC. ' + COS, al(r'AC^2=40^2+50^2-2\cdot40\cdot50\cdot\cos80^\circ\approx' + c(ac ** 2, 0), r'AC\approx' + c(ac, 2))),
       li(r'Vinkeln D i triangeln ACD med cosinussatsen', mt(r'\cos D=\frac{30^2+45^2-AC^2}{2\cdot30\cdot45}\quad\Rightarrow\quad D\approx' + c(vD, 1) + r'^\circ')),
       li(AREA + ' för båda trianglarna', mt(r'T=\frac{40\cdot50\cdot\sin80^\circ}{2}+\frac{30\cdot45\cdot\sin' + c(vD, 1) + r'^\circ}{2}\approx' + c(v35, 0)))],
      f'Tomtens area är cirka {c(v35, 0)} m².', 'Dela fyrhörningen i två trianglar med diagonalen AC.', round(v35, 0), tol=10, enhet='m²',
      formaga=('problemlösning',))

    d2 = 6 * sin(30) / sin(45)
    v36 = d2 * sin(75)
    K(FA, 4, p('En båt kör rakt norrut. Från båten syns en fyr 30° till höger om kursen. När båten har kört 6,0 km syns fyren 75° till höger om kursen.')
      + p('Hur nära fyren kommer båten, om den fortsätter rakt fram?'),
      [li('Triangeln första läget–andra läget–fyren', p(r'Vinkeln vid andra läget är \(180^\circ-75^\circ=105^\circ\) och vid fyren \(180^\circ-30^\circ-105^\circ=45^\circ\).')),
       li(SIN + ' ger avståndet från andra läget till fyren', mt(r'd=\frac{6{,}0\cdot\sin30^\circ}{\sin45^\circ}\approx' + c(d2, 2))),
       li(r'Kortaste avståndet är vinkelrätt mot kursen: \(d\cdot\sin75^\circ\)', mt(c(d2, 2) + r'\cdot\sin75^\circ\approx' + c(v36, 2)))],
      f'Båten kommer som närmast cirka {c(v36)} km från fyren.', 'Rita kursen som en rak linje och fyren vid sidan. Det kortaste avståndet är vinkelrätt mot kursen.',
      round(v36, 2), tol=0.01, enhet='km', formaga=('problemlösning', 'modellering'))

    c1, c2 = cs(10, 12, 30), cs(10, 12, 150)
    K(FY, 4, p('En triangel har arean 30 cm². Två av sidorna är 10 cm och 12 cm.') + p('Bestäm den tredje sidan. Det finns två möjligheter.'),
      [li(AREA, mt(r'30=\frac{10\cdot12\cdot\sin v}{2}\quad\Rightarrow\quad\sin v=0{,}5')),
       li(r'Två vinklar: \(v=30^\circ\) eller \(v=150^\circ\)', p('Båda ger arean 30 cm².')),
       li(COS + ' för båda', al(r'c^2=244-240\cos30^\circ\quad\Rightarrow\quad c\approx' + c(c1, 2), r'c^2=244-240\cos150^\circ\quad\Rightarrow\quad c\approx' + c(c2, 2)))],
      f'Den tredje sidan är cirka {c(c1)} cm eller {c(c2)} cm.', 'Bestäm sin v ur arean. Vilka två vinklar ger det sinusvärdet?',
      [round(c1, 2), round(c2, 2)], mangd='c', tol=0.01, formaga=('problemlösning', 'begrepp'))

    K(FA, 4, p('Ett 30 cm långt snöre formas till en triangel. En av vinklarna är 60°, och en av sidorna intill den vinkeln är 10 cm.')
      + p('Hur lång är den andra sidan intill vinkeln 60°?'),
      [li(r'Kalla den andra sidan intill vinkeln \(x\)', p(r'Den tredje sidan är \(30-10-x=20-x\).')),
       li(COS, al(r'(20-x)^2=10^2+x^2-2\cdot10\cdot x\cdot\cos60^\circ', r'400-40x+x^2=100+x^2-10x', r'300=30x', r'x=10')),
       li('Kontroll', p('Alla sidor blir 10 cm. Triangeln är liksidig, och alla vinklar är 60°.'))],
      'Den andra sidan är 10 cm.', 'Uttryck den tredje sidan med x och använd cosinussatsen. Termerna x² tar ut varandra.', 10, enhet='cm',
      mr=False, formaga=('problemlösning',))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:40], q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
