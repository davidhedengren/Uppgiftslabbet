r"""Kvalitetslyft fas 5, Ma2c: geometriska begrepp och definitioner, första delen 3.01–3.224 (24 uppgifter, 2026-12-22).

Förut:
- Facit var en eller två meningar utan rubriker, eller en rubrik som bara upprepade regeln (”Vertikalvinklar är lika
  stora”).
- Ingen definitionsuppgift hade en figur.
- Flera ledtrådar var svaret, till exempel 3.93, 3.94, 3.210, 3.219 och 3.31 (”En transversal skär andra linjer.”).
  Ledtrådarna i 3.220–3.224 var mallen ”Identifiera först vilken vinkelregel som gäller.”
- I 3.31 började svarsraden med ”Rätt svar:”.

Nu:
- Varje facit har en egen figur som visar begreppet: diagonal, bisektris, höjd, transversal, alternatvinklar,
  likbelägna vinklar, sidovinklar, vertikalvinklar, korda, radie och diameter, randvinkel och medelpunktsvinkel,
  sträcka och stråle, och likbent triangel. Rubriken säger vad figuren visar, med figurens beteckningar.
- Ledtrådarna pekar mot nästa tanke utan att ge svaret.
- 3.189 och 3.190: huvudfacit förklarar begreppen, och delkorten, som frågar efter begreppets namn, har egna facit.

Figurerna står bara i facit. Uppgifterna prövar om eleven känner begreppen, och en figur i uppgiften skulle visa
dem. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-geometriska-begrepp-a-2026-12-22.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import (mt, p, li, facit, delad, svg, tt, linje, pil, polygon, cirkel,  # noqa: E402
                               INK, BLA, ORA, GRA)
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'geometriska_begrepp_definitioner'


# ---------------------------------------------------------------- figurhjälp

def pkt(cx, cy, r, a):
    """Punkt på avståndet r från (cx, cy) i riktningen a grader (moturs, y uppåt)."""
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def bage(cx, cy, r, a1, a2, color=ORA, w=2.2):
    x1, y1 = pkt(cx, cy, r, a1)
    x2, y2 = pkt(cx, cy, r, a2)
    stor = 1 if (a2 - a1) % 360 > 180 else 0
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {stor} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{w}"/>')


def btext(cx, cy, r, a1, a2, s, color=ORA, size=15):
    x, y = pkt(cx, cy, r, (a1 + a2) / 2)
    return tt(x, y + 5, s, size, fill=color, bold=True, halo=True)


def prick(x, y):
    return cirkel(x, y, 3.8, fill=INK, stroke='none')


def streck_mitt(x1, y1, x2, y2, n=1):
    """Markering för lika långa sträckor: n korta tvärstreck mitt på sträckan."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy * 7, ux * 7
    ut = ''
    for k in range(n):
        o = (k - (n - 1) / 2) * 6
        cx, cy = mx + ux * o, my + uy * o
        ut += linje(cx - nx, cy - ny, cx + nx, cy + ny, INK, 2)
    return ut


def ratvinkel(x, y, a, s=12):
    """Ruta för rät vinkel i hörnet (x, y) mellan riktningarna a och a + 90 grader."""
    p1 = pkt(x, y, s, a)
    p3 = pkt(x, y, s, a + 90)
    p2 = (p1[0] + p3[0] - x, p1[1] + p3[1] - y)
    return f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" ' \
           f'stroke="{INK}" stroke-width="1.6"/>'


def fig_parallella(t, marks, label):
    """Två parallella linjer och en transversal med vinkeln t mot linjerna. marks: (P1/P2, a1, a2, text, färg)."""
    w, h = 320, 200
    d = 40 / math.tan(math.radians(t))
    P = {'P1': (160 + d, 60), 'P2': (160 - d, 140)}
    ux, uy = math.cos(math.radians(t)), -math.sin(math.radians(t))
    b = [linje(15, 60, 305, 60, INK, 2.4), linje(15, 140, 305, 140, INK, 2.4),
         linje(P['P2'][0] - 62 * ux, 140 - 62 * uy, P['P1'][0] + 62 * ux, 60 + 62 * uy, BLA, 2.4),
         tt(300, 52, 'L₁', 14, 'end', GRA), tt(300, 132, 'L₂', 14, 'end', GRA)]
    for nyckel, a1, a2, s, farg in marks:
        x, y = P[nyckel]
        b.append(bage(x, y, 20, a1, a2, farg))
        b.append(btext(x, y, 38, a1, a2, s, farg))
    b += [prick(*P['P1']), prick(*P['P2'])]
    return svg(w, h, ''.join(b), label)


def fig_sidovinklar():
    V = (160, 140)
    b = [linje(20, 140, 300, 140, INK, 2.4), linje(*V, *pkt(*V, 115, 112), BLA, 2.4),
         bage(*V, 24, 0, 112), btext(*V, 44, 0, 112, 'v'),
         bage(*V, 32, 112, 180, BLA), btext(*V, 52, 112, 180, '68°', BLA), prick(*V)]
    return svg(320, 165, ''.join(b), 'Sidovinklarna v och 68 grader på en rät linje')


def fig_vertikal():
    V = (160, 100)
    b = [linje(20, 100, 300, 100, INK, 2.4), linje(*pkt(*V, 130, 227), *pkt(*V, 130, 47), INK, 2.4),
         bage(*V, 26, 0, 47, BLA), btext(*V, 48, 0, 47, '47°', BLA),
         bage(*V, 26, 180, 227), btext(*V, 48, 180, 227, 'v'), prick(*V)]
    return svg(320, 200, ''.join(b), 'Två linjer som skär varandra, vertikalvinklarna 47 grader och v')


def fig_likbent(topp, vanster, hoger, label):
    A, B, C = (40, 175), (240, 175), (140, 40)
    vA = math.degrees(math.atan2(A[1] - C[1], C[0] - A[0]))
    b = [polygon([A, B, C], fill='#edf4f8'), streck_mitt(*A, *C), streck_mitt(*B, *C),
         tt(A[0] - 12, A[1] + 6, 'A', 15), tt(B[0] + 12, B[1] + 6, 'B', 15), tt(C[0], C[1] - 10, 'C', 15)]
    if vanster:
        b += [bage(*A, 26, 0, vA), btext(*A, 46, 0, vA, vanster)]
    if hoger:
        b += [bage(*B, 26, 180 - vA, 180), btext(*B, 46, 180 - vA, 180, hoger)]
    if topp:
        b += [bage(*C, 24, 180 + vA, 360 - vA, BLA), btext(*C, 44, 180 + vA, 360 - vA, topp, BLA)]
    return svg(280, 200, ''.join(b), label)


def fig_bisektris(halva, total=70):
    V = (30, 150)
    b = [linje(*V, 260, 150, INK, 2.4), linje(*V, *pkt(*V, 140, total), INK, 2.4),
         linje(*V, *pkt(*V, 215, total / 2), BLA, 2.4, '7 5'),
         bage(*V, 52, 0, total / 2), bage(*V, 60, total / 2, total),
         btext(*V, 80, 0, total / 2, halva), btext(*V, 86, total / 2, total, halva), prick(*V),
         tt(*pkt(*V, 190, total / 2 - 8), 'bisektris', 14, 'start', BLA)]
    return svg(280, 170, ''.join(b), 'En vinkel som delas av en bisektris i två lika stora vinklar')


def fig_diagonal():
    O = (130, 98)
    H = [pkt(*O, 72, 90 + 72 * k) for k in range(5)]
    b = [polygon(H, fill='#edf4f8'), linje(*H[0], *H[2], BLA, 3)]
    for namn, k in zip('ABCDE', range(5)):
        x, y = pkt(*O, 88, 90 + 72 * k)
        b.append(tt(x, y + 5, namn, 15))
    return svg(260, 190, ''.join(b), 'Femhörningen ABCDE med diagonalen AC')


def fig_hojd():
    A, B, C, H = (25, 160), (235, 160), (160, 35), (160, 160)
    b = [polygon([A, B, C], fill='#edf4f8'), linje(*C, *H, BLA, 2.6, '7 5'), ratvinkel(*H, 90),
         tt(168, 105, 'h', 16, 'start', BLA, bold=True, italic=True),
         tt(A[0] - 10, A[1] + 6, 'A', 15), tt(B[0] + 12, B[1] + 6, 'B', 15), tt(C[0], C[1] - 10, 'C', 15),
         tt(H[0], H[1] + 20, 'H', 15)]
    return svg(260, 190, ''.join(b), 'Triangeln ABC med höjden h från C vinkelrätt mot AB')


def fig_cirkel(vad):
    O = (130, 100)
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="72" fill="#edf4f8" stroke="{INK}" stroke-width="2.4"/>', prick(*O),
         tt(O[0] - 4, O[1] + 20, 'O', 15)]
    if vad == 'korda':
        P, Q = pkt(*O, 72, 205), pkt(*O, 72, 330)
        b += [linje(*P, *Q, BLA, 3), prick(*P), prick(*Q), tt(P[0] - 12, P[1] + 8, 'P', 15),
              tt(Q[0] + 12, Q[1] + 8, 'Q', 15)]
    else:
        R = pkt(*O, 72, 50)
        D1, D2 = pkt(*O, 72, 165), pkt(*O, 72, 345)
        b += [linje(*O, *R, ORA, 3), linje(*D1, *D2, BLA, 3), prick(*R), prick(*D1), prick(*D2),
              tt(*pkt(*O, 50, 68), 'r', 16, fill=ORA, bold=True, italic=True),
              tt(D1[0] - 12, D1[1] - 6, 'A', 15), tt(D2[0] + 12, D2[1] + 14, 'B', 15)]
    return svg(260, 200, ''.join(b), {'korda': 'Cirkel med medelpunkten O och kordan PQ',
                                      'radie': 'Cirkel med radien r och diametern AB genom O'}[vad])


def fig_rand_medel():
    O = (130, 112)
    A, B, C = pkt(*O, 82, 220), pkt(*O, 82, 320), pkt(*O, 82, 90)
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="82" fill="#edf4f8" stroke="{INK}" stroke-width="2.4"/>',
         linje(*C, *A, BLA, 2.6), linje(*C, *B, BLA, 2.6), linje(*O, *A, ORA, 2.6), linje(*O, *B, ORA, 2.6)]
    a1 = math.degrees(math.atan2(-(A[1] - C[1]), A[0] - C[0])) % 360
    a2 = math.degrees(math.atan2(-(B[1] - C[1]), B[0] - C[0])) % 360
    b += [bage(*C, 26, a1, a2, BLA), btext(*C, 46, a1, a2, 'u', BLA),
          bage(*O, 22, 220, 320), btext(*O, 40, 220, 320, 'v'),
          prick(*A), prick(*B), prick(*C), prick(*O),
          tt(A[0] - 12, A[1] + 12, 'A', 15), tt(B[0] + 12, B[1] + 12, 'B', 15), tt(C[0], C[1] - 10, 'C', 15),
          tt(O[0] - 14, O[1] - 6, 'O', 15)]
    return svg(260, 215, ''.join(b), 'Randvinkeln u vid C och medelpunktsvinkeln v vid O över samma båge AB')


def fig_linjer(markerad):
    farg = {k: (BLA if k == markerad else GRA) for k in ('linje', 'sträcka', 'stråle')}
    b = [pil(130, 35, 20, 35, farg['linje'], 2.6, 10), pil(130, 35, 240, 35, farg['linje'], 2.6, 10),
         tt(255, 40, 'linje', 15, 'start', farg['linje'], bold=markerad == 'linje'),
         linje(40, 90, 210, 90, farg['sträcka'], 2.6), prick(40, 90), prick(210, 90),
         tt(40, 78, 'A', 14), tt(210, 78, 'B', 14),
         tt(255, 95, 'sträcka', 15, 'start', farg['sträcka'], bold=markerad == 'sträcka'),
         pil(40, 145, 240, 145, farg['stråle'], 2.6, 10), prick(40, 145), tt(40, 133, 'A', 14),
         tt(255, 150, 'stråle', 15, 'start', farg['stråle'], bold=markerad == 'stråle')]
    return svg(330, 170, ''.join(b), 'En linje, en sträcka AB och en stråle från A')


# ---------------------------------------------------------------- uppgifterna

def u_3_01(g):
    a = [li(r'Diagonalen \(AC\) binder ihop två hörn som inte är grannar', fig_diagonal(),
            p('Hörnen A och C ligger inte bredvid varandra. En sträcka mellan grannhörn, till exempel AB, är en sida.'))]
    b = [li('Bisektrisen delar vinkeln i två lika stora delar', fig_bisektris('35°'),
            p('Vinkeln är 70°, och bisektrisen delar den i två vinklar på 35°.'))]
    c = [li(r'Höjden \(h\) går från ett hörn vinkelrätt mot motstående sida', fig_hojd(),
            p('Höjden från C går till H på sidan AB och bildar en rät vinkel där. Ibland hamnar H på förlängningen av '
              'sidan.'))]
    return delf(g, (a, 'En sträcka mellan två hörn som inte ligger bredvid varandra.'),
                (b, 'En stråle som delar en vinkel i två lika stora delar.'),
                (c, 'En sträcka från ett hörn vinkelrätt mot motstående sida.'))


def u_3_31(g):
    return enkel(
        [li(r'Transversalen skär linjerna \(L_1\) och \(L_2\)',
            fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'),
            p('Den blå linjen går tvärs över de två svarta linjerna och skär dem i var sin punkt. De andra linjerna '
              'behöver inte vara parallella.'))],
        'En linje som skär två eller flera andra linjer.',
        ledtrad='Ordet kommer från latinets <em>trans</em>, som betyder tvärs över. Vad gör linjen med de andra '
                'linjerna?')


def u_3_93(g):
    return enkel(
        [li(r'\(u\) och \(v\) har samma läge: ovanför linjen och till höger om transversalen',
            fig_parallella(62, [('P1', 0, 62, 'u', ORA), ('P2', 0, 62, 'v', ORA)],
                           'Likbelägna vinklar u och v vid två parallella linjer'),
            p('Vinklarna u och v ligger på samma sätt vid var sin skärningspunkt. När linjerna är parallella är '
              'likbelägna vinklar lika stora.'))],
        'De ligger i motsvarande läge vid de två skärningspunkterna.',
        ledtrad='Rita två parallella linjer och en linje som skär dem. Jämför vinklarna vid de två skärningspunkterna.')


def u_3_94(g):
    return enkel(
        [li(r'Mellan \(L_1\) och \(L_2\), på var sin sida om transversalen',
            fig_parallella(62, [('P1', 180, 242, 'u', ORA), ('P2', 0, 62, 'v', ORA)],
                           'Alternatvinklar u och v mellan två parallella linjer'),
            p('Vinkeln u ligger till vänster om transversalen och v till höger, båda mellan de parallella linjerna. '
              'Alternatvinklar vid parallella linjer är lika stora.'))],
        'De ligger mellan de parallella linjerna och på varsin sida om transversalen.',
        ledtrad='Alternat betyder växelvis. Var ligger vinklarna i förhållande till de parallella linjerna och till den '
                'skärande linjen?')


def u_3_96(g):
    return enkel(
        [li(r'Samma form: motsvarande vinklar är lika stora', p('Figurerna kan vara olika stora och vridna, men vinklarna '
                                                               'stämmer parvis.')),
         li(r'Samma skala \(k\) för alla motsvarande sidor',
            p('Är en sida dubbelt så lång i den ena figuren, är alla sidor dubbelt så långa. Kvoten mellan motsvarande '
              'sidor är densamma.'))],
        'Motsvarande vinklar är lika och motsvarande längder har samma skalfaktor.',
        ledtrad='Tänk på en förstoring av ett foto. Vad ändras och vad är oförändrat?')


def u_3_189(g):
    huvud = [
        facit([li(r'Kordan \(PQ\): båda ändpunkterna ligger på cirkeln', fig_cirkel('korda'))],
              'En sträcka mellan två punkter på en cirkel.'),
        facit([li('Bisektrisen delar vinkeln i två lika stora delar', fig_bisektris('35°'))],
              'En stråle som delar en vinkel i två lika stora delar.'),
        facit([li(r'Transversalen skär linjerna \(L_1\) och \(L_2\)',
                  fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'))],
              'En linje som skär två andra linjer.'),
    ]
    delar = [
        dict(s=facit([li(r'Båda ändpunkterna \(P\) och \(Q\) ligger på cirkeln', fig_cirkel('korda'))], 'Korda.'),
             ledtrad=p('Sträckan börjar och slutar på cirkeln. Vad kallas en sådan sträcka?')),
        dict(s=facit([li('Två lika stora delar av vinkeln', fig_bisektris('35°'))], 'Bisektris.'),
             ledtrad=p('Förledet bi betyder två. Vad delar linjen i två delar?')),
        dict(s=facit([li(r'Linjen skär både \(L_1\) och \(L_2\)',
                         fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'))],
                     'Transversal.'),
             ledtrad=p('Ordet kommer från latinets <em>trans</em>, tvärs över.')),
    ]
    return dict(s=delad(huvud), delar=delar,
                ledtrad=p('Var ligger ändpunkterna, vad delas och vad skärs? Rita en liten figur för varje begrepp.'))


def u_3_190(g):
    fig = fig_rand_medel()
    huvud = [
        facit([li(r'Randvinkeln \(u\) har spetsen \(C\) på cirkeln', fig,
                  p('Vinkelbenen CA och CB går till två andra punkter på cirkeln.'))],
              'En vinkel med spetsen på cirkelns rand.'),
        facit([li(r'Medelpunktsvinkeln \(v\) har spetsen i medelpunkten \(O\)',
                  p('Vinkelbenen OA och OB är radier. I figuren står u och v på samma båge AB.'))],
              'En vinkel med spetsen i cirkelns medelpunkt.'),
    ]
    delar = [
        dict(s=facit([li(r'Spetsen \(C\) ligger på randen', fig)], 'Randvinkel.'),
             ledtrad=p('Var ligger vinkelns spets: på cirkeln eller i mitten?')),
        dict(s=facit([li(r'Spetsen \(O\) är cirkelns medelpunkt', fig)], 'Medelpunktsvinkel.'),
             ledtrad=p('Vad heter punkten mitt i cirkeln?')),
    ]
    return dict(s=delad(huvud), delar=delar, ledtrad=p('Titta på var vinkelns spets ligger.'))


def u_3_191(g):
    return enkel(
        [li(r'Radien \(r\) går från \(O\) till cirkeln', fig_cirkel('radie')),
         li(r'Diametern \(AB\) går genom \(O\): \(d=2r\)',
            p('Diametern består av två radier efter varandra, OA och OB.'))],
        'En diameter går genom medelpunkten och är dubbelt så lång som radien.')


def u_3_192(g):
    return enkel(
        [li(r'Diametern \(AB\) är en korda genom medelpunkten', fig_cirkel('radie'),
            p('Ju närmare medelpunkten en korda går, desto längre blir den. Den längsta går genom O.'))],
        'Diametern.')


def u_3_210(g):
    return enkel(
        [li(r'Sträckan \(AB\) har två ändpunkter', fig_linjer('sträcka'),
            p('En linje har ingen ändpunkt, en stråle har en och en sträcka har två.'))],
        'Sträcka',
        ledtrad='Vilket begrepp har ingen ändpunkt, en ändpunkt eller två ändpunkter?')


def u_3_211(g):
    return enkel(
        [li(r'Strålen börjar i \(A\) och fortsätter åt ett håll', fig_linjer('stråle'),
            p('En stråle har en ändpunkt, A. Pilen visar att den fortsätter obegränsat.'))],
        'Stråle',
        ledtrad='Tänk på ljuset från en ficklampa. Var börjar det och var slutar det?')


def u_3_212(g):
    return enkel(
        [li(r'Bisektrisen delar \(70^\circ\) i två vinklar på \(35^\circ\)', fig_bisektris('35°'))],
        'Delar en vinkel i två lika stora vinklar.')


def u_3_213(g):
    return enkel(
        [li(r'Diagonalen \(AC\) binder ihop hörn som inte är grannar', fig_diagonal(),
            p('A och C ligger inte bredvid varandra. Diagonalen går genom figurens inre.'))],
        'Den förbinder två hörn som inte ligger bredvid varandra.')


def u_3_214(g):
    return enkel(
        [li(r'Den blå linjen skär \(L_1\) och \(L_2\)',
            fig_parallella(62, [], 'Två linjer L1 och L2 och en transversal som skär båda'),
            p('En linje som skär två eller flera andra linjer kallas transversal.'))],
        'Transversal',
        ledtrad='Ordet kommer från latinets <em>trans</em>, som betyder tvärs över.')


def u_3_215(g):
    return enkel(
        [li(r'Sidovinklar: \(v+68^\circ=180^\circ\)', fig_sidovinklar(),
            p('Tillsammans bildar vinklarna en rät linje.'), mt(r'v=180^\circ-68^\circ'), mt(r'v=112^\circ'))],
        r'\(112^\circ\)')


def u_3_216(g):
    return enkel(
        [li(r'Vertikalvinkeln \(v\) ligger mitt emot \(47^\circ\)', fig_vertikal(),
            p(r'Båda är sidovinklar till samma vinkel, \(180^\circ-47^\circ=133^\circ\). Därför är de lika stora.'),
            mt(r'v=47^\circ'))],
        r'\(47^\circ\)',
        ledtrad='Rita två linjer som skär varandra. Vilken vinkel ligger mitt emot den givna?')


def u_3_217(g):
    return enkel(
        [li(r'Alternatvinkeln \(v\) ligger på andra sidan transversalen',
            fig_parallella(56, [('P2', 56, 180, '124°', BLA), ('P1', 236, 360, 'v', ORA)],
                           'Alternatvinklarna 124 grader och v vid två parallella linjer'),
            p('Båda vinklarna ligger mellan de parallella linjerna. Vid parallella linjer är alternatvinklar lika '
              'stora.'), mt(r'v=124^\circ'))],
        r'\(124^\circ\)',
        ledtrad='Rita figuren. Alternatvinkeln ligger mellan de parallella linjerna, på andra sidan den skärande linjen.')


def u_3_218(g):
    return enkel(
        [li(r'Den likbelägna vinkeln \(v\) har samma läge vid den andra linjen',
            fig_parallella(73, [('P1', 0, 73, '73°', BLA), ('P2', 0, 73, 'v', ORA)],
                           'Likbelägna vinklar 73 grader och v vid två parallella linjer'),
            p('Transversalen lutar lika mycket mot båda linjerna, eftersom de är parallella.'), mt(r'v=73^\circ'))],
        r'\(73^\circ\)',
        ledtrad='Likbelägna vinklar ligger i samma läge vid de två skärningspunkterna. Vad betyder det när linjerna är '
                'parallella?')


def u_3_219(g):
    return enkel(
        [li(r'Benen \(AC\) och \(BC\) är lika långa', fig_likbent('', 'v', 'v', 'Likbent triangel ABC med AC = BC och '
                                                                              'basvinklarna v'),
            p('Strecken visar de lika långa sidorna. Basvinklarna vid A och B blir då också lika stora.'))],
        'Minst två sidor är lika långa.',
        ledtrad='Vad kallas de två sidor som möts i toppen av triangeln?')


def u_3_220(g):
    return enkel(
        [li(r'Vinkelsumman i en triangel: \(48^\circ+67^\circ+v=180^\circ\)', mt(r'v=180^\circ-48^\circ-67^\circ'),
            mt(r'v=65^\circ'))],
        r'\(65^\circ\)',
        ledtrad='Vad är summan av vinklarna i en triangel?')


def u_3_221(g):
    return enkel(
        [li(r'Basvinklarna \(v\) är lika stora', fig_likbent('38°', 'v', 'v', 'Likbent triangel med toppvinkeln 38 '
                                                                            'grader och basvinklarna v')),
         li(r'Vinkelsumman: \(2v+38^\circ=180^\circ\)', mt(r'2v=142^\circ'), mt(r'v=71^\circ'))],
        r'\(71^\circ\)',
        ledtrad='De två basvinklarna är lika stora. Hur mycket av vinkelsumman är kvar när toppvinkeln är borträknad?')


def u_3_222(g):
    return enkel(
        [li(r'Båda basvinklarna är \(64^\circ\)', p('I en likbent triangel är vinklarna vid basen lika stora.')),
         li(r'Vinkelsumman: \(v+64^\circ+64^\circ=180^\circ\)', mt(r'v=180^\circ-128^\circ'), mt(r'v=52^\circ'))],
        'Toppvinkeln är 52°.')


def u_3_223(g):
    return enkel(
        [li(r'Vinkelsumman i en fyrhörning: \(360^\circ\)', mt(r'90^\circ+105^\circ+82^\circ=277^\circ')),
         li(r'Den fjärde vinkeln är det som saknas till \(360^\circ\)', mt(r'360^\circ-277^\circ=83^\circ'))],
        r'\(83^\circ\)',
        ledtrad='Hur stor del av vinkelsumman är redan använd av de tre kända vinklarna?')


def u_3_224(g):
    return enkel(
        [li(r'Bisektrisen delar \(86^\circ\) mitt itu', fig_bisektris('43°', 86), mt(r'\frac{86^\circ}{2}=43^\circ'))],
        r'\(43^\circ\)',
        ledtrad='Vad betyder det att en bisektris delar en vinkel?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
