r"""Figurhjälp för geometriuppgifterna i fas 5 (Ma2c kapitel 3, 2026-12-22).

Vinklar anges i grader moturs med y uppåt, som i matematiken. Funktionerna räknar om till SVG:s koordinater, där y
växer nedåt. Figurerna byggs med `a_uppgifter_hjalp.svg`, med vit bakgrund och etiketter med vit kant.
"""
import math

from a_uppgifter_hjalp import svg, tt, linje, pil, polygon, cirkel, INK, BLA, ORA, GRA  # noqa: F401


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


def parallellmarke(x1, y1, x2, y2, n=1, color=INK):
    """n små vinklar (>) mitt på sträckan, i riktningen från (x1, y1) mot (x2, y2): markerar parallella sidor."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    ut = ''
    for k in range(n):
        o = (k - (n - 1) / 2) * 7
        sx, sy = mx + ux * (o + 4), my + uy * (o + 4)
        ut += (f'<polyline points="{sx - ux * 7 + nx * 5:.1f},{sy - uy * 7 + ny * 5:.1f} {sx:.1f},{sy:.1f} '
               f'{sx - ux * 7 - nx * 5:.1f},{sy - uy * 7 - ny * 5:.1f}" fill="none" stroke="{color}" stroke-width="2"/>')
    return ut


def fig_median():
    A, B, C = (150, 30), (25, 165), (255, 165)
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    b = [polygon([A, B, C], fill='#edf4f8'), linje(*A, *M, BLA, 2.8), streck_mitt(*B, *M), streck_mitt(*M, *C),
         prick(*M), tt(A[0], A[1] - 10, 'A', 15), tt(B[0] - 12, B[1] + 6, 'B', 15), tt(C[0] + 12, C[1] + 6, 'C', 15),
         tt(M[0], M[1] + 20, 'M', 15)]
    return svg(280, 195, ''.join(b), 'Triangeln ABC med medianen AM till mittpunkten M på BC')


def fig_fyrhorning(sort):
    if sort == 'parallellogram':
        P = [(30, 150), (200, 150), (250, 50), (80, 50)]
        par = [((0, 1), 1), ((3, 2), 1), ((0, 3), 2), ((1, 2), 2)]
        label = 'Parallellogrammet ABCD med två par parallella sidor'
    else:
        P = [(25, 150), (255, 150), (190, 55), (75, 55)]
        par = [((0, 1), 1), ((3, 2), 1)]
        label = 'Parallelltrapetset ABCD där bara AB och DC är parallella'
    b = [polygon(P, fill='#edf4f8')]
    for (i, j), n in par:
        b.append(parallellmarke(*P[i], *P[j], n, BLA))
    for namn, (x, y), (dx, dy) in zip('ABCD', P, [(-12, 8), (12, 8), (12, -4), (-12, -4)]):
        b.append(tt(x + dx, y + dy, namn, 15))
    return svg(280, 180, ''.join(b), label)


def fig_klocka(tim, minut):
    """Urtavla med visarna. Vinkeln mellan visarna markeras med en båge."""
    O, R = (130, 115), 92
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{R}" fill="#edf4f8" stroke="{INK}" stroke-width="2.4"/>']
    for k in range(12):
        x1, y1 = pkt(*O, R - 2, 90 - 30 * k)
        x2, y2 = pkt(*O, R - 10, 90 - 30 * k)
        b.append(linje(x1, y1, x2, y2, INK, 2))
    for k, s in ((0, '12'), (3, '3'), (6, '6'), (9, '9')):
        x, y = pkt(*O, R - 24, 90 - 30 * k)
        b.append(tt(x, y + 6, s, 16))
    am = 90 - 6 * minut
    at = 90 - (30 * tim + 0.5 * minut)
    b += [bage(*O, 30, am % 360, at % 360), linje(*O, *pkt(*O, 74, am), BLA, 3.2),
          linje(*O, *pkt(*O, 50, at), INK, 4.5), prick(*O)]
    return svg(260, 230, ''.join(b), f'Urtavla när klockan är {tim}.{minut:02d}')


def fig_komplement(given, okand):
    V = (40, 170)
    b = [linje(*V, 280, 170, INK, 2.4), linje(*V, 40, 20, INK, 2.4), linje(*V, *pkt(*V, 220, given), BLA, 2.4),
         ratvinkel(*V, 0, 14),
         bage(*V, 56, 0, given, BLA), btext(*V, 78, 0, given, f'{given}°', BLA),
         bage(*V, 64, given, 90), btext(*V, 86, given, 90, okand), prick(*V)]
    return svg(300, 190, ''.join(b), f'En rät vinkel delad i {given} grader och {okand}')


def fig_regelbunden(n, diagonaler=False, vinkeltext=None):
    O = (130, 108) if n == 5 else (130, 100)
    r = 82
    start = 90 if n == 5 else 0
    H = [pkt(*O, r, start + 360 / n * k) for k in range(n)]
    b = []
    if diagonaler:
        farger = ['#dbe9f3', '#f6e3d3', '#dcefe2']
        for k in range(n - 2):
            b.append(polygon([H[0], H[k + 1], H[k + 2]], fill=farger[k % 3], stroke='none'))
        b.append(polygon(H))
        for k in range(2, n - 1):
            b.append(linje(*H[0], *H[k], BLA, 2.4, '7 5'))
    else:
        b.append(polygon(H, fill='#edf4f8'))
    if vinkeltext:
        a_in = (start + 360 / n + 180) % 360
        a_ut = (start - 360 / n + 180) % 360
        b += [bage(*H[0], 22, a_ut, a_in), btext(*H[0], 42, a_ut, a_in, vinkeltext)]
    for k, (x, y) in enumerate(H):
        lx, ly = pkt(*O, r + 16, start + 360 / n * k)
        b.append(tt(lx, ly + 5, 'ABCDEF'[k], 15))
    namn = {5: 'Femhörningen ABCDE', 6: 'Den regelbundna sexhörningen ABCDEF'}[n]
    if diagonaler:
        namn += ' med diagonalerna från A, som delar den i tre trianglar'
    return svg(260, 215, ''.join(b), namn)


def fig_triangel_bisektris(vA, vB, etiketter):
    """Triangel med vinklarna vA vid A och vB vid B på en vågrät bas, och bisektrisen från C till D på AB."""
    A, L = (25, 170), 290
    tA, tB = math.tan(math.radians(vA)), math.tan(math.radians(vB))
    h = L / (1 / tA + 1 / tB)
    C = (A[0] + h / tA, A[1] - h)
    B = (A[0] + L, A[1])
    aCA = math.degrees(math.atan2(-(A[1] - C[1]), A[0] - C[0])) % 360
    aCB = math.degrees(math.atan2(-(B[1] - C[1]), B[0] - C[0])) % 360
    halv = (aCA + aCB) / 2
    t = h / math.sin(math.radians(360 - halv))
    D = pkt(*C, t, halv)
    b = [polygon([A, B, C], fill='#edf4f8'), linje(*C, *D, BLA, 2.6, '7 5'), prick(*D),
         tt(A[0] - 10, A[1] + 6, 'A', 15), tt(B[0] + 12, B[1] + 6, 'B', 15), tt(C[0], C[1] - 10, 'C', 15),
         tt(D[0], D[1] + 20, 'D', 15),
         bage(*A, 30, 0, vA), btext(*A, 74, 0, vA, etiketter['A']),
         bage(*B, 30, 180 - vB, 180), btext(*B, 54, 180 - vB, 180, etiketter['B']),
         bage(*C, 26, aCA, halv, BLA), bage(*C, 32, halv, aCB, BLA)]
    if etiketter.get('D'):
        b += [bage(*D, 22, 0, halv - 180, ORA), btext(*D, 44, 0, halv - 180, etiketter['D'])]
    return svg(340, 200, ''.join(b), 'Triangeln ABC med bisektrisen CD från den största vinkeln C')


def fig_romb():
    """Romb med vinklarna 60° och 120°: alla sidor lika långa men inga räta vinklar."""
    A, s = (40, 150), 130
    B = (A[0] + s, A[1])
    D = pkt(*A, s, 60)
    C = (D[0] + s, D[1])
    b = [polygon([A, B, C, D], fill='#edf4f8'), streck_mitt(*A, *B), streck_mitt(*B, *C), streck_mitt(*C, *D),
         streck_mitt(*D, *A), bage(*A, 24, 0, 60), btext(*A, 44, 0, 60, '60°'),
         bage(*B, 20, 60, 180, BLA), btext(*B, 40, 60, 180, '120°', BLA),
         tt(A[0] - 12, A[1] + 6, 'A', 15), tt(B[0] + 10, B[1] + 14, 'B', 15), tt(C[0] + 12, C[1] - 2, 'C', 15),
         tt(D[0] - 12, D[1] - 2, 'D', 15)]
    return svg(320, 175, ''.join(b), 'Romb ABCD med fyra lika långa sidor och vinklarna 60 och 120 grader')


def fig_trapets_diagonaler():
    """Likbent parallelltrapets: diagonalerna är lika långa men vinklarna är inte räta."""
    A, B, C, D = (25, 155), (275, 155), (205, 50), (95, 50)
    b = [polygon([A, B, C, D], fill='#edf4f8'), linje(*A, *C, BLA, 2.4), linje(*B, *D, BLA, 2.4),
         streck_mitt(*A, *D), streck_mitt(*B, *C),
         parallellmarke(*A, *B, 1, GRA), parallellmarke(*D, *C, 1, GRA),
         tt(A[0] - 12, A[1] + 6, 'A', 15), tt(B[0] + 12, B[1] + 6, 'B', 15), tt(C[0] + 12, C[1] - 4, 'C', 15),
         tt(D[0] - 12, D[1] - 4, 'D', 15)]
    return svg(300, 180, ''.join(b), 'Likbent parallelltrapets ABCD med de lika långa diagonalerna AC och BD')


def fig_yttervinkel(vA, vB, ytter, inre=None, label='Triangel ABC där sidan BC är förlängd förbi C'):
    """Triangel ABC med BC förlängd förbi C. vA och vB står vid de motstående inre vinklarna, ytter vid yttervinkeln
    och inre (om den finns) vid den inre vinkeln i C. Tom text ger ingen båge."""
    A, B, C = (120, 40), (30, 155), (200, 155)
    aB = math.degrees(math.atan2(B[1] - A[1], A[0] - B[0]))          # B mot A
    aAB = math.degrees(math.atan2(A[1] - B[1], B[0] - A[0])) % 360   # A mot B
    aAC = math.degrees(math.atan2(A[1] - C[1], C[0] - A[0])) % 360   # A mot C
    aCA = math.degrees(math.atan2(C[1] - A[1], A[0] - C[0]))          # C mot A
    b = [polygon([A, B, C], fill='#edf4f8'), linje(*C, 300, 155, INK, 2.2, dash='6 5')]
    if vB:
        b += [bage(*B, 26, 0, aB, BLA), btext(*B, 50 + 5 * max(0, len(vB) - 4), 0, aB, vB, BLA)]
    if vA:
        b += [bage(*A, 22, aAB, aAC, BLA), btext(*A, 44, aAB, aAC, vA, BLA)]
    if ytter:
        b += [bage(*C, 24, 0, aCA, ORA), btext(*C, 48, 0, aCA, ytter, ORA)]
    if inre:
        b += [bage(*C, 18, aCA, 180, GRA), btext(*C, 38, aCA, 180, inre, GRA)]
    b += [tt(A[0], A[1] - 10, 'A', 15), tt(B[0] - 4, B[1] + 20, 'B', 15), tt(C[0], C[1] + 20, 'C', 15)]
    return svg(320, 185, ''.join(b), label)


GRO = '#2f855a'


def rikt(P, Q):
    return math.degrees(math.atan2(-(Q[1] - P[1]), Q[0] - P[0])) % 360


def vbage(V, P1, P2, r, farg):
    a1, a2 = rikt(V, P1), rikt(V, P2)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    a2 = a1 + (a2 - a1) % 360  # så att mitten (a1 + a2) / 2 hamnar inne i vinkeln
    return a1, a2, bage(*V, r, a1, a2, farg, 2.4)


def fig_thales(phi, vA=None, vB=None, vM=None, rat=True, label=''):
    """Cirkel med diametern AB, medelpunkten M och C på cirkeln (medelpunktsvinkeln BMC = phi grader)."""
    O, r = (150, 126), 95
    A, B, C = pkt(*O, r, 180), pkt(*O, r, 0), pkt(*O, r, phi)
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#edf4f8" stroke="{INK}" stroke-width="2.2"/>',
         polygon([A, B, C], fill='#d9e8f5', stroke=INK, w=2.4)]
    if vM:
        b.append(linje(*O, *C, ORA, 2.4))
        a1, a2, s = vbage(O, B, C, 20, ORA)
        b += [s, btext(*O, 36, a1, a2, vM, ORA)]
    if vA:
        a1, a2, s = vbage(A, B, C, 44, BLA)
        b += [s, btext(*A, 60, a1, a2, vA, BLA)]
    if vB:
        a1, a2, s = vbage(B, A, C, 34, GRO)
        b += [s, btext(*B, 56, a1, a2, vB, GRO)]
    if rat:
        rCA, rCB = rikt(C, A), rikt(C, B)
        b.append(ratvinkel(*C, rCB if (rCA - rCB) % 360 == 90 or abs((rCA - rCB) % 360 - 90) < 1 else rCA, 13))
    b += [prick(*A), prick(*B), prick(*C), prick(*O),
          tt(A[0] - 14, A[1] + 5, 'A', 16), tt(B[0] + 14, B[1] + 5, 'B', 16),
          tt(*pkt(*O, r + 16, phi), 'C', 16), tt(O[0], O[1] + 20, 'M', 15)]
    return svg(300, 245, ''.join(b), label or 'Cirkel med diametern AB och medelpunkten M. Punkten C ligger på cirkeln')


def fig_kordafyrhorning():
    O, r = (178, 125), 92
    A, B, C, D = (pkt(*O, r, a) for a in (210, 280, 20, 120))
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#f6f9fb" stroke="{INK}" stroke-width="1.6"/>',
         bage(*O, r, 280, 120, BLA, 5), bage(*O, r, 120, 280, ORA, 5),
         polygon([A, B, C, D], fill='#edf4f8', stroke=INK, w=2.4)]
    a1, a2, s = vbage(A, B, D, 30, BLA)
    b.append(s)
    a1, a2, s = vbage(C, B, D, 30, ORA)
    b.append(s)
    b += [prick(*A), prick(*B), prick(*C), prick(*D),
          tt(*pkt(*O, r + 16, 210), 'A', 16, fill=BLA, bold=True), tt(*pkt(*O, r + 22, 280), 'B', 16),
          tt(*pkt(*O, r + 16, 20), 'C', 16, fill=ORA, bold=True), tt(*pkt(*O, r + 16, 120), 'D', 16),
          tt(*pkt(*O, r + 22, 340), 'b', 17, fill=BLA, bold=True, italic=True, halo=True),
          tt(*pkt(*O, r + 34, 165), '360° − b', 15, fill=ORA, bold=True, halo=True)]
    return svg(345, 262, ''.join(b), 'Fyrhörningen ABCD inskriven i en cirkel. Bågen BCD (b) ligger mitt emot A och '
                                     'bågen DAB (360° − b) mitt emot C')


def fig_tva_randvinklar(u, v, label='Två randvinklar u och v som står på samma båge AB'):
    """Cirkel med kordan AB nedtill och två randvinklar, u vid C och v vid D, som står på samma båge AB."""
    O, r = (150, 120), 95
    A, B, C, D = (pkt(*O, r, a) for a in (215, 325, 120, 60))
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#edf4f8" stroke="{INK}" stroke-width="2.2"/>',
         bage(*O, r, 215, 325, ORA, 5),
         linje(*C, *A, BLA, 2.4), linje(*C, *B, BLA, 2.4), linje(*D, *A, GRO, 2.4), linje(*D, *B, GRO, 2.4)]
    a1, a2, s = vbage(C, A, B, 34, BLA)
    b += [s, btext(*C, 54, a1, a2, u, BLA)]
    a1, a2, s = vbage(D, A, B, 34, GRO)
    b += [s, btext(*D, 54, a1, a2, v, GRO)]
    b += [prick(*A), prick(*B), prick(*C), prick(*D),
          tt(*pkt(*O, r + 16, 215), 'A', 16), tt(*pkt(*O, r + 16, 325), 'B', 16),
          tt(*pkt(*O, r + 16, 120), 'C', 16), tt(*pkt(*O, r + 16, 60), 'D', 16)]
    return svg(300, 240, ''.join(b), label)


def fig_rattri(a, b, ta, tb, tc, okand=None, label='Rätvinklig triangel'):
    """Rätvinklig triangel med den räta vinkeln nere till vänster. a är den lodräta kateten och b den vågräta, i
    samma enhet (för skalan). ta, tb och tc är etiketterna, och okand ('a', 'b' eller 'c') blir orange."""
    s = min(220 / b, 150 / a)
    C = (60, 25 + a * s)
    A, B = (60, 25), (60 + b * s, 25 + a * s)
    f = {k: (ORA if k == okand else INK) for k in 'abc'}
    n = math.hypot(b, a)
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    d = [polygon([A, B, C], fill='#edf4f8', stroke=INK, w=2.4), ratvinkel(*C, 0, 13),
         tt(C[0] - 9, (A[1] + C[1]) / 2 + 5, ta, 15, 'end', f['a'], True, True),
         tt((C[0] + B[0]) / 2, C[1] + 22, tb, 15, 'middle', f['b'], True, True),
         tt(mx + 12 * a / n + 4, my - 12 * b / n + 5, tc, 15, 'start', f['c'], True, True)]
    return svg(round(B[0] + 70), round(C[1] + 34), ''.join(d), label)


def fig_rekt_diag(b, h, tb, th, td, okand=None, label='Rektangel med en diagonal'):
    """Rektangel med diagonalen från nedre vänstra till övre högra hörnet. b och h ger skalan."""
    s = min(230 / b, 140 / h)
    x0, y0 = 30, 20
    P = [(x0, y0 + h * s), (x0 + b * s, y0 + h * s), (x0 + b * s, y0), (x0, y0)]
    f = {k: (ORA if k == okand else INK) for k in 'bhd'}
    n = math.hypot(b, h)
    mx, my = (P[0][0] + P[2][0]) / 2, (P[0][1] + P[2][1]) / 2
    d = [polygon(P, fill='#edf4f8', stroke=INK, w=2.4), linje(*P[0], *P[2], BLA, 2.6), ratvinkel(*P[1], 90, 13),
         tt(mx, P[0][1] + 22, tb, 15, 'middle', f['b'], True, True),
         tt(P[1][0] + 9, my + 5, th, 15, 'start', f['h'], True, True),
         tt(mx - 12 * h / n, my - 12 * b / n + 4, td, 15, 'end', f['d'], True, True)]
    return svg(round(P[1][0] + 70), round(P[0][1] + 34), ''.join(d), label)


def fig_kordor(tPA, tPB, tPC, tPD, label='Två kordor AB och CD som skär varandra i P', vinklar=(12, 112),
               forskj=(-22, 12), namn=True, farg=None, mitt=None, medel=None):
    """Två kordor AB och CD som skär varandra i P (schematisk, inte skalenlig). tPA … tPD är etiketterna på delarna.
    farg kan ge en egen färg per del, till exempel {'PD': ORA} för den okända delen.
    medel=True markerar medelpunkten O; en text (till exempel '8 cm') skrivs dessutom över sträckan PO."""
    O, r = (175, 132), 98
    P = (O[0] + forskj[0], O[1] + forskj[1])
    if mitt:  # P mitt på kordan AB eller CD: P ligger på normalen till kordan genom O
        a = math.radians(vinklar[0] if mitt == 'AB' else vinklar[1])
        n = (math.sin(a), math.cos(a))
        d = (P[0] - O[0]) * n[0] + (P[1] - O[1]) * n[1]
        P = (O[0] + d * n[0], O[1] + d * n[1])
    farg = farg or {}

    def ander(a):
        ux, uy = math.cos(math.radians(a)), -math.sin(math.radians(a))
        dx, dy = P[0] - O[0], P[1] - O[1]
        b = dx * ux + dy * uy
        c = dx * dx + dy * dy - r * r
        t1, t2 = -b - math.sqrt(b * b - c), -b + math.sqrt(b * b - c)
        return (P[0] + t1 * ux, P[1] + t1 * uy), (P[0] + t2 * ux, P[1] + t2 * uy), (ux, uy)

    A, B, uAB = ander(vinklar[0])
    C, D, uCD = ander(vinklar[1])
    # A och C ska ligga till vänster respektive nere, B och D motsatt
    if A[0] > B[0]:
        A, B = B, A
    if C[1] < D[1]:
        C, D = D, C
    delar = {'PA': (A, tPA, uAB), 'PB': (B, tPB, uAB), 'PC': (C, tPC, uCD), 'PD': (D, tPD, uCD)}
    mitt = {k: ((P[0] + X[0]) / 2, (P[1] + X[1]) / 2) for k, (X, _, _) in delar.items()}
    b = [f'<circle cx="{O[0]}" cy="{O[1]}" r="{r}" fill="#f6f9fb" stroke="{INK}" stroke-width="1.6"/>',
         linje(*A, *B, BLA, 2.6), linje(*C, *D, ORA, 2.6)]
    for k, (X, txt, u) in delar.items():
        if not txt:
            continue
        M = mitt[k]
        n = (-u[1], u[0])
        d = 4.4 * len(txt) * abs(n[0]) + 6 * abs(n[1]) + 5  # textrutan ska gå fri från kordan
        kand = [(M[0] + s * d * n[0], M[1] + s * d * n[1]) for s in (1, -1)]
        andra = [m for kk, m in mitt.items() if kk != k] + [P]
        bast = max(kand, key=lambda q: min(math.hypot(q[0] - m[0], q[1] - m[1]) for m in andra))
        b.append(tt(bast[0], bast[1] + 5, txt, 15, fill=farg.get(k, INK), bold=True, halo=True, italic=txt.isalpha() and len(txt) == 1))
    b += [prick(*X) for X in (A, B, C, D, P)]
    if medel:
        b += [prick(*O), tt(O[0] + 4, O[1] + 22, 'O', 15, halo=True)]
        if isinstance(medel, str):
            b.append(tt((P[0] + O[0]) / 2, (P[1] + O[1]) / 2 - 10, medel, 15, bold=True, halo=True))
    if namn:
        for X, s in ((A, 'A'), (B, 'B'), (C, 'C'), (D, 'D')):
            v = math.atan2(-(X[1] - O[1]), X[0] - O[0])
            b.append(tt(O[0] + (r + 20) * math.cos(v), O[1] - (r + 20) * math.sin(v) + 6, s, 16))
        vx = (A[0] - P[0]) / math.hypot(A[0] - P[0], A[1] - P[1]) + (C[0] - P[0]) / math.hypot(C[0] - P[0], C[1] - P[1])
        vy = (A[1] - P[1]) / math.hypot(A[0] - P[0], A[1] - P[1]) + (C[1] - P[1]) / math.hypot(C[0] - P[0], C[1] - P[1])
        lv = math.hypot(vx, vy)
        b.append(tt(P[0] + 17 * vx / lv, P[1] + 17 * vy / lv + 5, 'P', 15, halo=True))
    return svg(350, 266, ''.join(b), label)


def koordfig(xr, yr, punkter, label, linjer=(), u=28, ytor=(), xtal_nere=False):
    """Rutnät med axlar. punkter: (x, y, text, dx, dy) i koordinater respektive pixlar.
    linjer: (x1, y1, x2, y2, färg, streckning). ytor: (lista med hörn, färg). Bredden står som max-width i px.
    xtal_nere: talen på x-axeln står under rutnätet i stället för under axeln (när figuren går under axeln)."""
    xmin, xmax = xr
    ymin, ymax = yr
    X = lambda x: 30 + (x - xmin) * u  # noqa: E731
    Y = lambda y: 18 + (ymax - y) * u  # noqa: E731
    W, H = X(xmax) + 24, Y(ymin) + 26
    kropp = ''.join(linje(X(x), Y(ymin), X(x), Y(ymax), '#A29EA8', 1.2) for x in range(xmin, xmax + 1))  # mörkt rutnät, syns på papper (felrapport 2026-12-01)
    kropp += ''.join(linje(X(xmin), Y(y), X(xmax), Y(y), '#A29EA8', 1.2) for y in range(ymin, ymax + 1))
    kropp += pil(X(xmin), Y(0), X(xmax) + 16, Y(0), INK, 1.5, 8) + pil(X(0), Y(ymin), X(0), Y(ymax) - 12, INK, 1.5, 8)
    kropp += tt(X(xmax) + 14, Y(0) - 8, 'x', 13, italic=True) + tt(X(0) + 10, Y(ymax) - 4, 'y', 13, italic=True)
    for x in range(xmin, xmax + 1):
        if x:
            kropp += tt(X(x), (Y(ymin) if xtal_nere else Y(0)) + 15, str(x).replace('-', '−'), 11, fill=GRA, halo=True)
    for y in range(ymin, ymax + 1):
        if y:
            kropp += tt(X(0) - 6, Y(y) + 4, str(y).replace('-', '−'), 11, 'end', fill=GRA, halo=True)
    for hörn, färg in ytor:
        kropp += polygon([(X(a), Y(b)) for a, b in hörn], fill=färg, stroke=färg, w=2, opacity=0.12)
    for x1, y1, x2, y2, färg, streck in linjer:
        kropp += linje(X(x1), Y(y1), X(x2), Y(y2), färg, 2.2, streck)
    for x, y, text, dx, dy in punkter:
        bredd = 6.6 * len(text) + 8  # vit platta bakom etiketten, så att rutnätet inte går genom texten
        kropp += prick(X(x), Y(y)) + (f'<rect x="{X(x) + dx - bredd / 2:.1f}" y="{Y(y) + dy - 13:.1f}" '
                                      f'width="{bredd:.1f}" height="18" rx="3" fill="#fff"/>')
        kropp += tt(X(x) + dx, Y(y) + dy, text, 13, bold=True)
    return svg(round(W), round(H), kropp, label).replace('style="max-width:100%;height:auto"',
                                                          f'style="width:100%;max-width:{round(W)}px;height:auto"')
