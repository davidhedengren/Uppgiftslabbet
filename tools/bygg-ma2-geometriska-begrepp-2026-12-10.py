r"""Påfyllnad Ma2 geometriska_begrepp_definitioner (10 december 2026), omgång 24 i den löpande Ma2-påfyllnaden.

Området hade 49 kort, nästan bara på nivå 1. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): sidovinklar, vertikalvinklar, likbelägna vinklar och vinklar mellan parallella linjer, komplement- och
supplementvinklar, vinkeltyper, triangel- och fyrhörningstyper, cirkelns begrepp, bisektris, vinkelsumman i trianglar,
fyrhörningar och månghörningar, regelbundna månghörningar, vinkel med två parallella linjer och en brutet linje, linje
parallell med en triangelsida, bisektris mellan parallella linjer, likbenta trianglar i kedja och bisektriser i en triangel.
Figurerna ritas här med egna vinkelbågar. Inga svar upprepar ett annat kort i området. Alla svar räknas om här.
Logg: agent/MA2_GEOMETRISKA_BEGREPP_2026-12-10.md.

  python tools/bygg-ma2-geometriska-begrepp-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2BC  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, svg, tt, linje, polygon, INK, BLA, ORA  # noqa: E402

G = Omgang('geometriska_begrepp_definitioner', 3, K2BC, 'ma2 geometriska begrepp 2026-12-10')
K = G.K
GB, VC = 'Geometriska grundbegrepp', 'Vinkelregler och cirklar'
SIDO = r'Sidovinklar: \(u+v=180^\circ\)'
VERT = r'Vertikalvinklar är lika stora: \(u=v\)'
TRI = r'Vinkelsumman i en triangel: \(A+B+C=180^\circ\)'
NHORN = r'Vinkelsumman i en månghörning med \(n\) hörn: \((n-2)\cdot180^\circ\)'
KOMP = r'Komplementvinklar: \(u+v=90^\circ\)'
SUPP = r'Supplementvinklar: \(u+v=180^\circ\)'
LIKB = r'Likbelägna vinklar vid parallella linjer är lika stora: \(u=v\)'
ALT = r'Alternatvinklar vid parallella linjer är lika stora: \(u=v\)'


# ---------------------------------------------------------------- figurhjälp
def P(q, a, L):
    """Punkten på avståndet L från q i riktningen a grader (matematisk riktning, y uppåt)."""
    return (q[0] + L * math.cos(math.radians(a)), q[1] - L * math.sin(math.radians(a)))


def lin(q, a, L1, L2=None, color=INK, w=2, dash=None):
    """Linje genom q i riktningen a: L1 framåt och L2 bakåt."""
    s = P(q, a + 180, L1 if L2 is None else L2)
    e = P(q, a, L1)
    return linje(s[0], s[1], e[0], e[1], color, w, dash)


def seg(a, b, color=INK, w=2, dash=None):
    return linje(a[0], a[1], b[0], b[1], color, w, dash)


def bage(q, a1, a2, r, txt='', d=15, la=None, color=ORA, size=14, italic=False):
    """Vinkelbåge från riktningen a1 moturs till a2, med text vid bågens mitt (eller i riktningen la)."""
    s, e = P(q, a1, r), P(q, a2, r)
    stor = 1 if (a2 - a1) % 360 > 180 else 0
    ut = f'<path d="M {s[0]:.1f} {s[1]:.1f} A {r} {r} 0 {stor} 0 {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{color}" stroke-width="1.8"/>'
    if txt:
        m = P(q, (a1 + a2) / 2 if la is None else la, r + d)
        ut += tt(m[0], m[1] + 5, txt, size, 'middle', color, bold=not italic, halo=True, italic=italic)
    return ut


def ratvinkel(q, a1, a2, s=12):
    b, c = P(q, a1, s), P(q, a2, s)
    d = (b[0] + c[0] - q[0], b[1] + c[1] - q[1])
    return f'<polyline points="{b[0]:.1f},{b[1]:.1f} {d[0]:.1f},{d[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'


def streck(a, b, n=1):
    """Lika långa sidor: n små tvärstreck mitt på sträckan ab."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    ut = ''
    for i in range(n):
        o = (i - (n - 1) / 2) * 5
        cx, cy = mx + ux * o, my + uy * o
        ut += linje(cx - uy * 7, cy + ux * 7, cx + uy * 7, cy - ux * 7, INK, 1.6)
    return ut


def namn(q, s, dx, dy):
    return tt(q[0] + dx, q[1] + dy, s, 15, 'middle', INK, italic=True, halo=True)


def skarning(A, a, B, b):
    """Skärningen mellan linjen genom A i riktningen a och linjen genom B i riktningen b."""
    ca, sa, cb, sb = math.cos(math.radians(a)), -math.sin(math.radians(a)), math.cos(math.radians(b)), -math.sin(math.radians(b))
    det = ca * (-sb) - sa * (-cb)
    t = ((B[0] - A[0]) * (-sb) - (B[1] - A[1]) * (-cb)) / det
    return (A[0] + t * ca, A[1] + t * sa)


def riktning(a, b):
    return math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0])) % 360


# ---------------------------------------------------------------- figurer
def fig_skarande(given, rx, ry, gtxt, xtxt, label, forsta=0, oa=300):
    """Två linjer som skär varandra i O: den ena i riktningen forsta, den andra i riktningen given."""
    O = (190, 120)
    b = lin(O, forsta, 155 if forsta == 0 else 120) + lin(O, given, 120, color=BLA)
    b += bage(O, *rx, 34, xtxt, 18, italic=True) + bage(O, *ry, 46, gtxt, 18)
    o = P(O, oa, 20)
    b += tt(o[0], o[1] + 5, 'O', 15, 'middle', INK, italic=True, halo=True)
    return svg(380, 240, b, label)


def fig_parallella(vinkel, nedre, ovre, label, gtxt, ytop=80, ybot=170):
    B = (165, ybot)
    A = skarning(B, vinkel, (0, ytop), 0)
    b = linje(30, ytop, 350, ytop) + linje(30, ybot, 350, ybot) + lin(B, vinkel, (ybot - 20) / math.sin(math.radians(vinkel)), 60, color=BLA)
    b += bage(B, *nedre, 30, gtxt, 18) + bage(A, *ovre, 30, 'x', 16, italic=True)
    return svg(380, 240, b, label)


def bygg():
    # ================================================================== nivå 1
    K(VC, 1, p(r'Två linjer skär varandra i punkten \(O\). Bestäm vinkeln \(x\).')
      + fig_skarande(38, (38, 180), (0, 38), '38°', 'x', 'Två linjer som skär varandra i O. Den ena vinkeln är 38 grader och vinkeln x ligger bredvid den.'),
      [li(SIDO, p(r'Vinkeln \(x\) och vinkeln \(38^\circ\) ligger bredvid varandra på samma linje.')),
       li(r'Lös ut \(x\)', mt(r'x=180^\circ-38^\circ=142^\circ'))],
      r'\(x=142^\circ\)', r'Vinklarna \(x\) och \(38^\circ\) bildar tillsammans en rak vinkel. Hur stor är en rak vinkel?', 142, enhet='°',
      formaga=('begrepp',))

    K(VC, 1, p(r'De två linjerna är parallella och skärs av en transversal. Bestäm vinkeln \(x\).')
      + fig_parallella(64, (0, 64), (0, 64), 'Två parallella linjer skärs av en transversal. Vid den nedre linjen är vinkeln 64 grader, och vid den övre linjen är vinkeln x i samma läge.', '64°'),
      [li(LIKB, p(r'Vinkeln \(x\) ligger i samma läge vid den övre linjen som vinkeln \(64^\circ\) vid den nedre.')),
       li('Därför är vinklarna lika stora', mt(r'x=64^\circ'))],
      r'\(x=64^\circ\)', 'Jämför lägena: ligger vinklarna på samma sida om transversalen och på samma sida om sin linje?', 64, enhet='°',
      formaga=('begrepp',))

    r = 'Trubbig vinkel'
    K(GB, 1, p(r'En vinkel är \(135^\circ\). Vad kallas en sådan vinkel?'),
      [li(r'Trubbig vinkel: \(90^\circ\lt v\lt180^\circ\)', p(r'Vinkeln \(135^\circ\) är större än en rät vinkel men mindre än en rak vinkel.')),
       li('Jämför med de andra vinkeltyperna', p(r'Spetsig: \(v\lt90^\circ\). Rät: \(v=90^\circ\). Rak: \(v=180^\circ\).'))],
      r, r'Jämför \(135^\circ\) med en rät vinkel och en rak vinkel.', r, fmt='text', formaga=('begrepp',),
      alt=[('Spetsig vinkel', r'En spetsig vinkel är mindre än \(90^\circ\).'),
           ('Rät vinkel', r'En rät vinkel är exakt \(90^\circ\).'),
           (r, None),
           ('Rak vinkel', r'En rak vinkel är \(180^\circ\), som en rät linje.')])

    K(GB, 1, p(r'Bestäm komplementvinkeln till \(27^\circ\).'),
      [li(KOMP, p(r'Komplementvinkeln är den vinkel som tillsammans med \(27^\circ\) blir en rät vinkel.')),
       li('Räkna', mt(r'v=90^\circ-27^\circ=63^\circ'))],
      r'Komplementvinkeln är \(63^\circ\).', 'Komplementvinklar bildar tillsammans en rät vinkel.', 63, enhet='°', formaga=('begrepp',))

    K(GB, 1, p(r'Bestäm supplementvinkeln till \(49^\circ\).'),
      [li(SUPP, p(r'Supplementvinkeln är den vinkel som tillsammans med \(49^\circ\) blir en rak vinkel.')),
       li('Räkna', mt(r'v=180^\circ-49^\circ=131^\circ'))],
      r'Supplementvinkeln är \(131^\circ\).', 'Supplementvinklar bildar tillsammans en rak vinkel.', 131, enhet='°', formaga=('begrepp',))

    C, B = (80, 205), (320, 205)
    A = (80, 205 - 240 * math.tan(math.radians(37)))
    f = (polygon([A, B, C]) + ratvinkel(C, 0, 90) + bage(B, 180 - 37, 180, 46, '37°', 20) + bage(A, 270, 270 + 53, 34, 'x', 16, italic=True)
         + namn(A, 'A', -14, 4) + namn(B, 'B', 12, 6) + namn(C, 'C', -12, 14))
    K(VC, 1, p(r'Triangeln \(ABC\) har en rät vinkel vid \(C\). Bestäm vinkeln \(x\).')
      + svg(380, 230, f, 'En rätvinklig triangel ABC med den räta vinkeln vid C. Vinkeln vid B är 37 grader och vinkeln x är vid A.'),
      [li(TRI, mt(r'x+90^\circ+37^\circ=180^\circ')),
       li(r'Lös ut \(x\)', mt(r'x=180^\circ-127^\circ=53^\circ'))],
      r'\(x=53^\circ\)', 'Hur stor är den räta vinkeln? Vad blir vinkelsumman i en triangel?', 53, enhet='°')

    A, B = (70, 175), (230, 175)
    D, Cp = P(A, 52, 160), P(B, 52, 160)
    f = polygon([A, B, Cp, D]) + streck(A, B) + streck(B, Cp) + streck(Cp, D) + streck(D, A)
    r = 'Romb'
    K(GB, 1, p('Figuren visar en fyrhörning där alla fyra sidor är lika långa. Ingen av vinklarna är rät.')
      + svg(380, 210, f, 'En fyrhörning med fyra lika långa sidor och utan räta vinklar. Varje sida har ett litet tvärstreck.')
      + p('Vad kallas fyrhörningen?'),
      [li(r'Romb: fyra lika långa sidor, \(AB=BC=CD=DA\)', p('Fyrhörningen har fyra lika långa sidor.')),
       li('Uteslut kvadraten', p('En kvadrat har också fyra lika långa sidor, men den har fyra räta vinklar. Här finns ingen rät vinkel.'))],
      'Fyrhörningen är en romb.', 'Vilken fyrhörning har fyra lika långa sidor men behöver inte ha räta vinklar?', r, fmt='text',
      formaga=('begrepp',),
      alt=[('Kvadrat', r'En kvadrat har fyra räta vinklar. Den här fyrhörningen har inga räta vinklar.'),
           ('Rektangel', r'En rektangel har fyra räta vinklar, och sidorna behöver inte vara lika långa.'),
           (r, None),
           ('Parallelltrapets', r'En parallelltrapets har bara ett par parallella sidor. Sidorna behöver inte vara lika långa.')])

    O, R = (175, 125), 88
    Ap, Bp, Cc, Dd, Ee = P(O, 150, R), P(O, 228, R), P(O, 318, R), P(O, 20, R), P(O, 200, R)
    f = (f'<circle cx="{O[0]}" cy="{O[1]}" r="{R}" fill="none" stroke="{INK}" stroke-width="2"/>'
         + seg(O, Ap, BLA) + seg(Bp, Cc, BLA) + seg(Dd, Ee, BLA) + linje(85, O[1] - R, 265, O[1] - R, BLA)
         + ''.join(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="3" fill="{INK}"/>' for q in (O, Ap, Bp, Cc, Dd, Ee))
         + namn(O, 'O', 4, 18) + namn(Ap, 'A', -12, -2) + namn(Bp, 'B', -10, 14) + namn(Cc, 'C', 10, 14) + namn(Dd, 'D', 12, -2)
         + namn(Ee, 'E', -13, 8) + namn((272, O[1] - R), 't', 6, 5))
    r = r'\(BC\)'
    K(VC, 1, p(r'Figuren visar en cirkel med medelpunkten \(O\). Linjen \(t\) rör cirkeln i en punkt.')
      + svg(360, 230, f, 'En cirkel med medelpunkten O, sträckorna OA, BC och DE och linjen t som rör cirkeln överst.')
      + p('Vilken av sträckorna är en korda men inte en diameter?'),
      [li(r'Korda: en sträcka mellan två punkter på cirkeln. Diameter: en korda genom medelpunkten, \(d=2r\)', p(r'\(BC\) och \(DE\) går mellan två punkter på cirkeln.')),
       li(r'Vilken går inte genom \(O\)?', p(r'\(DE\) går genom medelpunkten och är en diameter. \(BC\) går inte genom \(O\).'))],
      r'\(BC\) är en korda men inte en diameter.', 'En korda har båda ändpunkterna på cirkeln. Vilken av dem går inte genom medelpunkten?', r,
      fmt='text', formaga=('begrepp',),
      alt=[(r'\(OA\)', r'\(OA\) går från medelpunkten till cirkeln. Den är en radie.'),
           (r'\(DE\)', r'\(DE\) är en korda, men den går genom medelpunkten och är en diameter.'),
           (r, None),
           (r'Linjen \(t\)', r'\(t\) rör cirkeln i en enda punkt. Den är en tangent, inte en sträcka mellan två punkter på cirkeln.')])

    A, B, Cp, D = (70, 205), (310, 205), (310, 43), (70, 43)
    assert abs(math.degrees(math.atan2(162, 240)) - 34) < 0.1
    f = (polygon([A, B, Cp, D]) + seg(A, Cp, BLA) + ratvinkel(B, 90, 180) + ratvinkel(Cp, 180, 270) + ratvinkel(D, 270, 360)
         + bage(A, 0, 34, 54, '34°', 22) + bage(A, 34, 90, 34, 'x', 16, italic=True)
         + namn(A, 'A', -12, 14) + namn(B, 'B', 12, 14) + namn(Cp, 'C', 12, -2) + namn(D, 'D', -12, -2))
    K(GB, 1, p(r'\(ABCD\) är en rektangel. Diagonalen \(AC\) bildar vinkeln \(34^\circ\) med sidan \(AB\). Bestäm vinkeln \(x\) mellan '
               r'diagonalen och sidan \(AD\).')
      + svg(380, 230, f, 'Rektangeln ABCD med diagonalen AC. Vid A är vinkeln mot AB 34 grader och vinkeln x mot AD.'),
      [li(r'Vinkeln vid \(A\) i en rektangel är rät: \(34^\circ+x=90^\circ\)', p('Diagonalen delar den räta vinkeln vid A i två delar.')),
       li(r'Lös ut \(x\)', mt(r'x=90^\circ-34^\circ=56^\circ'))],
      r'\(x=56^\circ\)', 'Hur stor är vinkeln vid A i en rektangel? Diagonalen delar den i två delar.', 56, enhet='°', formaga=('begrepp',))

    K(VC, 1, p(r'Två räta linjer korsar varandra i \(O\). Hur stor är vinkeln \(x\)?')
      + fig_skarande(127, (233, 307), (53, 127), '74°', 'x', 'Två linjer som skär varandra i O. Vinkeln mellan dem uppåt är 74 grader och vinkeln x ligger mitt emot, nedåt.', forsta=53, oa=180),
      [li(VERT, p(r'Vinkeln \(x\) ligger mitt emot vinkeln \(74^\circ\).')),
       li('Därför är vinklarna lika stora', mt(r'x=74^\circ'))],
      r'\(x=74^\circ\)', 'Vinkeln x och den givna vinkeln har bara spetsen gemensam. Vad kallas sådana vinklar?', 74, enhet='°', formaga=('begrepp',))

    r = 'Trubbvinklig'
    K(GB, 1, p(r'Två av vinklarna i en triangel är \(25^\circ\) och \(40^\circ\). Är triangeln spetsvinklig, rätvinklig eller trubbvinklig?'),
      [li(TRI, mt(r'C=180^\circ-25^\circ-40^\circ=115^\circ')),
       li(r'Trubbvinklig triangel: en vinkel är större än \(90^\circ\)', p(r'Den tredje vinkeln \(115^\circ\) är trubbig, så triangeln är trubbvinklig.'))],
      'Triangeln är trubbvinklig.', 'Räkna ut den tredje vinkeln först. Är någon vinkel större än 90°?', r, fmt='text', formaga=('begrepp',),
      alt=[('Spetsvinklig', r'Båda de givna vinklarna är spetsiga, men den tredje vinkeln är \(115^\circ\).'),
           ('Rätvinklig', r'Då måste en vinkel vara \(90^\circ\). Den tredje vinkeln är \(115^\circ\).'),
           (r, None)])

    V = (130, 200)
    f = (lin(V, 0, 225, 0) + lin(V, 118, 165, 0) + lin(V, 59, 195, 0, color=BLA, dash='7 5')
         + bage(V, 0, 118, 30, '118°', 18, la=22) + bage(V, 59, 118, 62, 'x', 16, italic=True))
    K(GB, 1, p(r'Vinkeln \(118^\circ\) delas av en bisektris (streckad). Bestäm vinkeln \(x\).')
      + svg(380, 230, f, 'En vinkel på 118 grader med en streckad bisektris. Vinkeln x ligger mellan bisektrisen och vinkelns ena ben.'),
      [li(r'En bisektris delar vinkeln i två lika stora delar: \(x=\dfrac{v}{2}\)', mt(r'x=\frac{118^\circ}{2}')),
       li('Räkna', mt(r'x=59^\circ'))],
      r'\(x=59^\circ\)', 'Vad gör en bisektris med en vinkel?', 59, enhet='°', formaga=('begrepp',))

    # ================================================================== nivå 2
    K(VC, 2, p(r'Linjerna är parallella. Bestäm vinkeln \(x\) mellan transversalen och den övre linjen.')
      + fig_parallella(71, (0, 71), (251, 360), 'Två parallella linjer skärs av en transversal. Vid den nedre linjen är vinkeln 71 grader och vid den övre linjen ligger vinkeln x på samma sida, mellan linjerna.', '71°'),
      [li(LIKB, p(r'Vinkeln vid den övre linjen i samma läge som \(71^\circ\) är också \(71^\circ\). Den ligger ovanför linjen, bredvid \(x\).')),
       li(SIDO, mt(r'x=180^\circ-71^\circ=109^\circ'))],
      r'\(x=109^\circ\)', 'Hitta först vinkeln vid den övre linjen som ligger i samma läge som 71°. Hur hänger den ihop med x?', 109,
      enhet='°', formaga=('begrepp', 'procedur'))

    O = (190, 170)
    f = (lin(O, 0, 160) + lin(O, 72, 150, 0, color=BLA) + bage(O, 0, 72, 44, '(2x + 16)°', 32) + bage(O, 72, 180, 34, '(4x − 4)°', 34))
    K(VC, 2, p('Vinklarna i figuren är sidovinklar. Bestäm \\(x\\).')
      + svg(380, 210, f, 'Två sidovinklar vid en rät linje: (2x + 16) grader till höger och (4x − 4) grader till vänster.'),
      [li(SIDO, mt(r'(2x+16)+(4x-4)=180')),
       li(r'Förenkla och lös ut \(x\)', al(r'6x+12=180', r'6x=168', r'x=28')),
       li('Kontroll', mt(r'2\cdot28+16=72^\circ,\quad 4\cdot28-4=108^\circ,\quad 72^\circ+108^\circ=180^\circ'))],
      r'\(x=28\)', 'Sidovinklar bildar tillsammans en rak vinkel. Ställ upp en ekvation.', 28, formaga=('procedur',))

    K(VC, 2, p('I en likbent triangel är toppvinkeln dubbelt så stor som en av basvinklarna. Hur stor är en basvinkel?'),
      [li(r'Basvinklarna i en likbent triangel är lika stora. Kalla en basvinkel \(v\)', p(r'Toppvinkeln är \(2v\).')),
       li(TRI, al(r'v+v+2v=180^\circ', r'4v=180^\circ', r'v=45^\circ'))],
      r'En basvinkel är \(45^\circ\).', 'Kalla en basvinkel v. Hur stora är de tre vinklarna uttryckta i v?', 45, enhet='°',
      formaga=('procedur', 'begrepp'))

    K(VC, 2, p('Hur stor är varje vinkel i en regelbunden åttahörning?'),
      [li(NHORN, mt(r'(8-2)\cdot180^\circ=1080^\circ')),
       li('Alla åtta vinklar är lika stora i en regelbunden åttahörning', mt(r'\frac{1080^\circ}{8}=135^\circ'))],
      r'Varje vinkel är \(135^\circ\).', 'Bestäm först vinkelsumman. I en regelbunden månghörning är alla vinklar lika stora.', 135, enhet='°')

    K(VC, 2, p('Bestäm vinkelsumman i en tiohörning.'),
      [li(NHORN, p(r'En tiohörning har \(n=10\).')),
       li('Räkna', mt(r'(10-2)\cdot180^\circ=8\cdot180^\circ=1440^\circ'))],
      r'Vinkelsumman är \(1440^\circ\).', 'Från ett hörn kan tiohörningen delas i trianglar. Hur många?', 1440, enhet='°')

    A, B = (60, 185), (250, 185)
    D, Cp = P(A, 63, 140), P(B, 63, 140)
    f = (polygon([A, B, Cp, D]) + bage(A, 0, 63, 34, '63°', 20) + bage(B, 63, 180, 30, 'x', 16, italic=True)
         + namn(A, 'A', -10, 16) + namn(B, 'B', 10, 16) + namn(Cp, 'C', 12, -2) + namn(D, 'D', -12, -2))
    K(VC, 2, p(r'\(ABCD\) är en parallellogram. Vinkeln vid \(A\) är \(63^\circ\). Bestäm vinkeln \(x\) vid \(B\).')
      + svg(380, 210, f, 'Parallellogrammen ABCD med vinkeln 63 grader vid A och vinkeln x vid B.'),
      [li(r'\(AD\parallel BC\) och \(AB\) är en transversal: vinklarna vid \(A\) och \(B\) mellan de parallella sidorna är supplementvinklar, \(u+v=180^\circ\)',
          mt(r'63^\circ+x=180^\circ')),
       li(r'Lös ut \(x\)', mt(r'x=117^\circ'))],
      r'\(x=117^\circ\)', 'Två intilliggande vinklar i en parallellogram ligger mellan två parallella sidor. Vad blir deras summa?', 117,
      enhet='°', formaga=('begrepp', 'procedur'))

    K(GB, 2, p(r'En vinkels supplementvinkel är \(40^\circ\) större än vinkeln. Bestäm vinkeln.'),
      [li(SUPP + r'. Kalla vinkeln \(v\)', mt(r'v+(v+40^\circ)=180^\circ')),
       li(r'Lös ut \(v\)', al(r'2v=140^\circ', r'v=70^\circ')),
       li('Kontroll', mt(r'70^\circ+110^\circ=180^\circ'))],
      r'Vinkeln är \(70^\circ\).', 'Kalla vinkeln v. Hur skriver du supplementvinkeln med v?', 70, enhet='°', formaga=('procedur',))

    K(VC, 2, p(r'Vinklarna i en triangel är \(x\), \(2x\) och \(3x\). Bestäm \(x\).'),
      [li(TRI, mt(r'x+2x+3x=180^\circ')),
       li(r'Lös ut \(x\)', al(r'6x=180^\circ', r'x=30^\circ')),
       li('Kontroll', mt(r'30^\circ+60^\circ+90^\circ=180^\circ'))],
      r'\(x=30^\circ\)', 'Summan av vinklarna är känd. Lägg ihop uttrycken och ställ upp en ekvation.', 30, enhet='°', formaga=('procedur',))

    Pp = (240, 130)
    A2 = (Pp[0] - 70 / math.tan(math.radians(32)), 60)
    C2 = (Pp[0] - 70 / math.tan(math.radians(46)), 200)
    assert abs(riktning(A2, Pp) - 328) < 1e-6 and abs(riktning(C2, Pp) - 46) < 1e-6
    f = (linje(30, 60, 350, 60) + linje(30, 200, 350, 200) + seg(A2, Pp, BLA) + seg(Pp, C2, BLA)
         + bage(A2, 328, 360, 52, '32°', 20) + bage(C2, 0, 46, 44, '46°', 20) + bage(Pp, 148, 226, 30, 'x', 16, italic=True))
    K(VC, 2, p(r'De två linjerna är parallella. En bruten linje går från den övre linjen till den nedre. Bestäm vinkeln \(x\).')
      + svg(380, 260, f, 'Två parallella linjer och en bruten linje mellan dem. Vid den övre linjen är vinkeln 32 grader, vid den nedre 46 grader, och vinkeln x är i brytpunkten.'),
      [li(r'Hjälplinje genom brytpunkten, parallell med de två linjerna. ' + ALT,
          p(r'Hjälplinjen delar \(x\) i två delar. Den övre delen är alternatvinkel till \(32^\circ\) och den nedre till \(46^\circ\).')),
       li('Lägg ihop delarna', mt(r'x=32^\circ+46^\circ=78^\circ'))],
      r'\(x=78^\circ\)', 'Dra en linje genom brytpunkten som är parallell med de andra två. Vilka vinklar blir då lika stora?', 78,
      enhet='°', formaga=('problemlösning', 'begrepp'))

    r = 'En kvadrat är alltid en romb.'
    K(GB, 2, p('Vilket påstående om fyrhörningar är sant?'),
      [li(r'Romb: fyra lika långa sidor. Kvadrat: fyra lika långa sidor och fyra räta vinklar \(90^\circ\)', p('En kvadrat uppfyller kravet för en romb.')),
       li('Pröva de andra', p('En romb behöver inte ha räta vinklar, en parallelltrapets har bara ett par parallella sidor och en rektangel behöver inte ha lika långa sidor.'))],
      r, 'Skriv upp vad som krävs för varje fyrhörning. Uppfyller den ena alltid kraven för den andra?', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('En romb är alltid en kvadrat.', 'En romb behöver inte ha räta vinklar, så den är inte alltid en kvadrat.'),
           ('En parallelltrapets har två par parallella sidor.', 'En parallelltrapets har exakt ett par parallella sidor.'),
           (r, None),
           ('En rektangel har alltid fyra lika långa sidor.', 'En rektangel har fyra räta vinklar, men bara motstående sidor behöver vara lika långa.')])

    # ================================================================== nivå 3
    K(VC, 3, p(r'I en regelbunden månghörning är varje vinkel \(156^\circ\). Hur många hörn har månghörningen?'),
      [li(NHORN + r'. Alla \(n\) vinklar är lika stora', mt(r'(n-2)\cdot180=156n')),
       li(r'Lös ut \(n\)', al(r'180n-360=156n', r'24n=360', r'n=15')),
       li('Kontroll', mt(r'\frac{13\cdot180^\circ}{15}=156^\circ'))],
      'Månghörningen har 15 hörn.', 'Skriv vinkelsumman på två sätt: med formeln och som antalet hörn gånger 156°.', 15, formaga=('procedur', 'problemlösning'))

    A, B = (80, 215), (290, 215)
    Cp = skarning(A, 52, B, 180 - 61)
    assert Cp[1] > 40
    assert abs(riktning(Cp, B) - riktning(Cp, A) - 67) < 1e-6
    f = (polygon([A, B, Cp]) + linje(40, Cp[1], 340, Cp[1], BLA) + bage(A, 0, 52, 40, '52°', 20) + bage(B, 119, 180, 40, '61°', 20)
         + bage(Cp, riktning(Cp, A), riktning(Cp, B), 30, 'x', 16, italic=True)
         + namn(A, 'A', -10, 16) + namn(B, 'B', 10, 16) + namn(Cp, 'C', 0, -12))
    K(VC, 3, p(r'Linjen genom \(C\) är parallell med \(AB\). Bestäm vinkeln \(x\) med hjälp av alternatvinklar.')
      + svg(380, 240, f, 'Triangeln ABC med vinkeln 52 grader vid A och 61 grader vid B. Genom C går en linje parallell med AB. Vinkeln x är vid C.'),
      [li(ALT, p(r'Vid \(C\) är vinkeln mellan linjen och \(CA\) lika med \(52^\circ\), och vinkeln mellan linjen och \(CB\) lika med \(61^\circ\).')),
       li(r'De tre vinklarna vid \(C\) bildar en rak vinkel: \(52^\circ+x+61^\circ=180^\circ\)', mt(r'x=180^\circ-113^\circ=67^\circ'))],
      r'\(x=67^\circ\)', 'Leta efter alternatvinklar till vinklarna vid A och B uppe vid C. Vad blir summan av vinklarna längs linjen?', 67,
      enhet='°', formaga=('resonemang', 'begrepp'))

    K(GB, 3, p(r'Summan av en vinkels komplementvinkel och supplementvinkel är \(200^\circ\). Bestäm vinkeln.'),
      [li(KOMP + ' och ' + SUPP[0].lower() + SUPP[1:], p(r'Med vinkeln \(v\) är komplementvinkeln \(90^\circ-v\) och supplementvinkeln \(180^\circ-v\).')),
       li('Ställ upp ekvationen', al(r'(90-v)+(180-v)=200', r'270-2v=200', r'v=35')),
       li('Kontroll', mt(r'55^\circ+145^\circ=200^\circ'))],
      r'Vinkeln är \(35^\circ\).', 'Kalla vinkeln v och skriv både komplementvinkeln och supplementvinkeln med v.', 35, enhet='°',
      formaga=('procedur', 'begrepp'))

    K(VC, 3, p(r'Vinklarna i en fyrhörning förhåller sig som \(2:3:4:6\). Bestäm den största vinkeln.'),
      [li(r'Vinkelsumman i en fyrhörning: \((4-2)\cdot180^\circ=360^\circ\)', p(r'Kalla vinklarna \(2k\), \(3k\), \(4k\) och \(6k\).')),
       li(r'Lös ut \(k\)', al(r'2k+3k+4k+6k=360^\circ', r'15k=360^\circ', r'k=24^\circ')),
       li('Den största vinkeln', mt(r'6k=6\cdot24^\circ=144^\circ'))],
      r'Den största vinkeln är \(144^\circ\).', 'Kalla vinklarna 2k, 3k, 4k och 6k. Vad är vinkelsumman i en fyrhörning?', 144, enhet='°',
      formaga=('procedur', 'problemlösning'))

    Bq = (130, 190)
    Aq = skarning(Bq, 80, (0, 70), 0)
    Cq = skarning(Aq, 310, (0, 190), 0)
    assert abs(riktning(Cq, Aq) - 130) < 1e-6
    f = (linje(30, 70, 350, 70) + linje(30, 190, 350, 190) + lin(Bq, 80, 150, 40, color=BLA) + seg(Aq, Cq, BLA)
         + bage(Bq, 0, 80, 34, '80°', 18) + bage(Aq, 260, 310, 26) + bage(Aq, 310, 360, 30) + bage(Cq, 130, 180, 34, 'x', 16, italic=True)
         + namn(Aq, 'A', -16, -6) + namn(Bq, 'B', -12, 18) + namn(Cq, 'C', 8, 20))
    K(VC, 3, p(r'De två linjerna är parallella. Vinkeln vid \(B\) är \(80^\circ\). Sträckan \(AC\) delar vinkeln vid \(A\) mellan \(AB\) och den '
               r'övre linjen mitt itu. Bestäm vinkeln \(x\).')
      + svg(380, 240, f, 'Två parallella linjer. Transversalen AB bildar 80 grader med den nedre linjen vid B. Sträckan AC delar vinkeln vid A mitt itu och når den nedre linjen i C, där vinkeln x finns.'),
      [li(r'Vinklarna vid \(A\) och \(B\) mellan linjerna på samma sida om transversalen: \(u+v=180^\circ\)', mt(r'\angle A=180^\circ-80^\circ=100^\circ')),
       li(r'\(AC\) delar vinkeln mitt itu', mt(r'\frac{100^\circ}{2}=50^\circ')),
       li(ALT, p(r'Vinkeln \(x\) vid \(C\) är alternatvinkel till vinkeln \(50^\circ\) mellan \(AC\) och den övre linjen, så \(x=50^\circ\).'))],
      r'\(x=50^\circ\)', 'Bestäm först hela vinkeln vid A mellan AB och den övre linjen. Leta sedan efter alternatvinklar.', 50, enhet='°',
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 4
    A, B = (50, 205), (330, 205)
    Cp = skarning(A, 44, B, 130)
    f = (polygon([A, B, Cp]) + bage(A, 0, 44, 34, '(2x + 8)°', 48, la=18) + bage(B, 130, 180, 34, '(3x − 4)°', 48, la=160)
         + bage(Cp, riktning(Cp, A), riktning(Cp, B), 26, '(5x − 4)°', 30) + namn(A, 'A', -10, 16) + namn(B, 'B', 10, 16) + namn(Cp, 'C', 0, -10))
    K(VC, 4, p(r'Vinklarna i triangeln \(ABC\) är \((2x+8)^\circ\), \((3x-4)^\circ\) och \((5x-4)^\circ\). Bestäm den största vinkeln.')
      + svg(380, 230, f, 'Triangeln ABC med vinklarna (2x + 8) grader vid A, (3x − 4) grader vid B och (5x − 4) grader vid C.'),
      [li(TRI, mt(r'(2x+8)+(3x-4)+(5x-4)=180')),
       li(r'Lös ut \(x\)', al(r'10x=180', r'x=18')),
       li('Bestäm vinklarna', mt(r'2\cdot18+8=44^\circ,\quad 3\cdot18-4=50^\circ,\quad 5\cdot18-4=86^\circ')),
       li('Kontroll', mt(r'44^\circ+50^\circ+86^\circ=180^\circ'))],
      r'Den största vinkeln är \(86^\circ\).', 'Ställ upp vinkelsumman som en ekvation. Glöm inte att sätta in x för att få vinklarna.', 86,
      enhet='°', formaga=('procedur',))

    K(VC, 4, p(r'Två vinklar i en parallellogram skiljer sig med \(46^\circ\). Bestäm den största vinkeln i parallellogrammen.'),
      [li(r'I en parallellogram är två intilliggande vinklar supplementvinklar, \(u+v=180^\circ\), och motstående vinklar är lika stora',
          p(r'Två vinklar som skiljer sig måste vara intilliggande. Kalla den minsta \(v\).')),
       li('Ställ upp ekvationen', al(r'v+(v+46^\circ)=180^\circ', r'2v=134^\circ', r'v=67^\circ')),
       li('Den största vinkeln', mt(r'67^\circ+46^\circ=113^\circ'))],
      r'Den största vinkeln är \(113^\circ\).', 'Vilka vinklar i en parallellogram är lika stora, och vilka har summan 180°?', 113, enhet='°',
      formaga=('resonemang', 'procedur'))

    K(VC, 4, p(r'Vinkelsumman i en månghörning är \(3240^\circ\). Hur många hörn har den?'),
      [li(NHORN, mt(r'(n-2)\cdot180^\circ=3240^\circ')),
       li(r'Lös ut \(n\)', al(r'n-2=\frac{3240}{180}=18', r'n=20'))],
      'Månghörningen har 20 hörn.', 'Använd formeln för vinkelsumman och lös ut n.', 20, formaga=('procedur',))

    # ================================================================== nivå 5
    Aq = (190, 28)
    Bq, Cq = P(Aq, 252, 200), P(Aq, 288, 200)
    bas = math.dist(Bq, Cq)
    Dq = P(Aq, 288, bas)
    assert abs(math.dist(Bq, Dq) - bas) < 1e-6
    f = (polygon([Aq, Bq, Cq]) + seg(Bq, Dq, BLA) + streck(Aq, Dq) + streck(Bq, Dq) + streck(Bq, Cq) + streck(Aq, Bq, 2)
         + namn(Aq, 'A', 0, -8) + namn(Bq, 'B', -12, 10) + namn(Cq, 'C', 12, 10) + namn(Dq, 'D', 14, 2))
    K(VC, 5, p(r'I triangeln \(ABC\) är \(AB=AC\). Punkten \(D\) ligger på \(AC\) så att \(AD=BD=BC\). Bestäm vinkeln \(A\).')
      + svg(380, 245, f, 'Den likbenta triangeln ABC med AB = AC. Punkten D ligger på AC och sträckorna AD, BD och BC är lika långa.'),
      [li(r'Kalla vinkeln \(A\) för \(v\). Triangeln \(ABD\) är likbent eftersom \(AD=BD\). ' + TRI,
          al(r'\angle ABD=v', r'\angle ADB=180^\circ-2v')),
       li(SIDO, mt(r'\angle BDC=180^\circ-(180^\circ-2v)=2v')),
       li(r'Triangeln \(BCD\) är likbent eftersom \(BD=BC\)', mt(r'\angle C=\angle BDC=2v')),
       li(r'Triangeln \(ABC\) är likbent eftersom \(AB=AC\)', mt(r'\angle B=\angle C=2v')),
       li('Vinkelsumman i triangeln ABC', al(r'v+2v+2v=180^\circ', r'v=36^\circ'))],
      r'Vinkeln \(A\) är \(36^\circ\).', 'Kalla vinkeln A för v. Använd de likbenta trianglarna en i taget och uttryck vinklarna med v.', 36,
      enhet='°', formaga=('problemlösning', 'resonemang'))

    B, Cp = (55, 210), (335, 210)
    A = skarning(B, 60, Cp, 140)
    Iq = skarning(B, 30, Cp, 160)
    assert abs((riktning(Iq, Cp) - riktning(Iq, B)) % 360 - 130) < 1e-6
    f = (polygon([A, B, Cp]) + seg(B, Iq, BLA, dash='7 5') + seg(Cp, Iq, BLA, dash='7 5')
         + bage(B, 0, 30, 40) + bage(B, 30, 60, 46) + bage(Cp, 140, 160, 48) + bage(Cp, 160, 180, 54)
         + bage(Iq, riktning(Iq, B), riktning(Iq, Cp), 24, '130°', 16)
         + namn(A, 'A', 0, -10) + namn(B, 'B', -10, 16) + namn(Cp, 'C', 10, 16) + namn(Iq, 'I', 0, -12))
    K(VC, 5, p(r'I triangeln \(ABC\) skär bisektriserna (streckade) till vinklarna \(B\) och \(C\) varandra i punkten \(I\). Vinkeln '
               r'\(BIC\) är \(130^\circ\). Bestäm vinkeln \(A\).')
      + svg(380, 240, f, 'Triangeln ABC där de streckade bisektriserna från B och C möts i I. Vinkeln BIC är 130 grader.'),
      [li(r'Kalla vinklarna \(B=2b\) och \(C=2c\). Bisektriserna delar dem i \(b\) och \(c\). ' + TRI + r' för triangeln \(BIC\)',
          al(r'b+c+130^\circ=180^\circ', r'b+c=50^\circ')),
       li(r'Vinklarna \(B\) och \(C\) tillsammans', mt(r'2b+2c=100^\circ')),
       li('Vinkelsumman i triangeln ABC', mt(r'A=180^\circ-100^\circ=80^\circ'))],
      r'Vinkeln \(A\) är \(80^\circ\).', 'Använd vinkelsumman i triangeln BIC först. Hur hänger de halva vinklarna ihop med B och C?', 80,
      enhet='°', formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
