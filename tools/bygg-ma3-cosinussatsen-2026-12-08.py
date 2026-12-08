"""Påfyllnad Ma3c cosinussatsen (8 december 2026), omgång 25 i den löpande Ma3c-påfyllnaden.

Området hade 59 kort men bara 5 på nivå 1 och 3 på nivå 4, och många nivå 2-kort var samma mall ”Två sidor … och
vinkeln mellan dem … Bestäm den tredje sidan.”. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11,
nivå 3: 5, nivå 4: 4): sidor och vinklar i figurer, med bokstäver och i sammanhang (vägar, mål, gräsmatta, drönare,
cirkel), när cosinussatsen ska användas, trubbig vinkel och tecknet på cos, parallellogram och romb, koordinater,
en sida ur en andragradsekvation, diagonaler i en rektangel, två steg i rad, två möjliga trianglar, båtar som
lämnar en hamn och en median.

  Använda cosinussatsen 16    Cosinussatsen – samband och problemlösning 16

Kurs 1c (Ma3b saknar trigonometri). Alla svar räknas om här.
Logg: agent/MA3_COSINUSSATSEN_2026-12-08.md.

  python tools/bygg-ma3-cosinussatsen-2026-12-08.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _mod(namn, fil):
    s = importlib.util.spec_from_file_location(namn, HERE / fil)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


O = _mod('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
TT = _mod('tt3', 'bygg-ma3-trig-tillampningar-2026-12-07.py')
SS = _mod('ss', 'bygg-ma3-sinussatsen-2026-12-08.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, tt, linje, ORA, GRA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 cosinussatsen 2026-12-08'
OMR = 'cosinussatsen'
K1C = ['1c']
FA, FS = 'Använda cosinussatsen', 'Cosinussatsen – samband och problemlösning'
COS = r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)'
DEC = 'Svara med en decimal.'
C_ = lambda v: math.cos(math.radians(v))  # noqa: E731
S_ = lambda v: math.sin(math.radians(v))  # noqa: E731
AC_ = lambda x: math.degrees(math.acos(x))  # noqa: E731


def r1(x):
    return round(x + 1e-9, 1)


def passa(pts, W, H_, m=34):
    """Skalar modellkoordinater (y uppåt) till pixlar inom W × H_ med marginalen m och centrerar figuren."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    s = min((W - 2 * m) / (max(xs) - min(xs)), (H_ - 2 * m) / (max(ys) - min(ys)))
    ox = (W - s * (max(xs) - min(xs))) / 2 - s * min(xs)
    oy = (H_ + s * (max(ys) - min(ys))) / 2 + s * min(ys)
    return [(ox + s * x, oy - s * y) for x, y in pts]


def tri(c, b, A):
    """Modellhörn för triangeln med AB = c längs x-axeln, AC = b och vinkeln A i origo."""
    return [(0, 0), (c, 0), (b * C_(A), b * S_(A))]


def triangel(c, b, A, sidor, vinklar, namn=('A', 'B', 'C'), label='', W=340, H_=220, extra=''):
    P = passa(tri(c, b, A), W, H_)
    return TT.tri(P, namn, [SS.sida(P, i, j, s) for i, j, s in sidor], vinklar, W=W, H_=H_, label=label, extra=extra)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 4, K1C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    v1 = math.sqrt(36 + 81 - 108 * C_(50))
    K(FA, 1, triangel(6, 9, 50, [(0, 1, '6,0 cm'), (0, 2, '9,0 cm'), (1, 2, '?')], [(0, '50°', 28)],
                      label='Triangeln ABC där AB är 6,0 cm, AC är 9,0 cm och vinkeln A är 50 grader. Sidan BC är okänd')
      + p(r'Bestäm längden av sidan \(BC\).'),
      [li(COS, p(r'Sidan \(BC\) ligger mitt emot vinkeln \(A\), och de kända sidorna \(AB\) och \(AC\) möts i \(A\).')),
       li('Sätt in sidorna och vinkeln', mt(r'BC^2=6{,}0^2+9{,}0^2-2\cdot6{,}0\cdot9{,}0\cdot\cos50^\circ\approx47{,}58')),
       li(r'Dra roten ur, \(BC\gt0\)', mt(r'BC\approx\sqrt{47{,}58}\approx6{,}90'))],
      r'\(BC\approx6{,}9\) cm', r'Vilken vinkel ligger mitt emot \(BC\)? Den vinkeln ska stå i \(\cos\)-termen.', r1(v1), tol=0.05, kg=DEC,
      enhet='cm')

    r2 = 'Tre sidor är kända och en vinkel söks.'
    K(FS, 1, p('I vilket av fallen ska man använda cosinussatsen?'),
      [li(r'Cosinussatsen binder ihop tre sidor och en vinkel: \(c^2=a^2+b^2-2ab\cos C\)',
          p('Om alla tre sidorna är kända finns bara en obekant, vinkeln, i formeln.')),
       li('De andra fallen', p('Två vinklar och en sida, eller två sidor och en vinkel mitt emot en av dem, löses med sinussatsen. '
                               'I en rätvinklig triangel räcker Pythagoras sats och sinus, cosinus och tangens.'))],
      r2, r'Vilka storheter finns med i \(c^2=a^2+b^2-2ab\cos C\)?', r2, fmt='text', mr=False, formaga=('begrepp',),
      alt=[('Två vinklar och en sida är kända och en annan sida söks.', 'Här finns en sida och vinkeln mitt emot den. Då passar sinussatsen.'),
           ('Triangeln är rätvinklig och en katet och hypotenusan är kända.', 'Pythagoras sats eller sinus och cosinus räcker i en rätvinklig triangel.'),
           (r2, None),
           ('Två sidor och vinkeln mitt emot den ena är kända och en annan vinkel söks.', 'Sidan och vinkeln mitt emot den bildar ett par. Då passar sinussatsen.')])

    K(FA, 1, p(r'Två sidor i en triangel är 5 cm och 8 cm, och vinkeln mellan dem är \(60^\circ\).') + p('Bestäm den tredje sidan.'),
      [li(COS, mt(r'c^2=5^2+8^2-2\cdot5\cdot8\cdot\cos60^\circ')),
       li(r'Exakt värde: \(\cos60^\circ=0{,}5\)', mt(r'c^2=25+64-40=49')),
       li(r'Dra roten ur, \(c\gt0\)', mt(r'c=7'))],
      'Den tredje sidan är 7 cm.', r'Vilket exakt värde har \(\cos60^\circ\)?', 7, tol=0, mr=False, enhet='cm')

    K(FA, 1, p('En triangel har sidorna 3 cm, 5 cm och 7 cm.') + p('Bestäm den största vinkeln.'),
      [li('Den största vinkeln ligger mitt emot den längsta sidan', p(r'Kalla vinkeln \(C\), mitt emot 7 cm.')),
       li(COS, mt(r'7^2=3^2+5^2-2\cdot3\cdot5\cdot\cos C')),
       li(r'Lös ut \(\cos C\)', al(r'49&=34-30\cos C', r'\cos C&=-\frac{15}{30}=-0{,}5')),
       li(r'Negativt \(\cos C\) ger en trubbig vinkel', mt(r'C=120^\circ'))],
      r'\(C=120^\circ\)', 'Den största vinkeln ligger mitt emot den längsta sidan.', 120, fmt='grader', tol=0.05, mr=False,
      enhet='°')

    K(FA, 1, p(r'I triangeln \(ABC\) är \(a=6\) cm, \(b=4\) cm och \(c=5\) cm.') + p(r'Bestäm \(\cos A\).'),
      [li(r'Cosinussatsen med vinkeln \(A\): \(a^2=b^2+c^2-2bc\cos A\)', mt(r'6^2=4^2+5^2-2\cdot4\cdot5\cdot\cos A')),
       li(r'Lös ut \(\cos A\)', al(r'36&=41-40\cos A', r'\cos A&=\frac{5}{40}=0{,}125'))],
      r'\(\cos A=0{,}125\)', r'Sidan \(a\) ligger mitt emot \(A\). Skriv cosinussatsen med \(a^2\) i vänsterledet.', 0.125, tol=0,
      mr=False)

    v6 = math.sqrt(4 + 3.5 ** 2 - 14 * C_(70))
    K(FS, 1, p('Två raka vägar går ut från en korsning med vinkeln 70° mellan sig. Elin har cyklat 2,0 km på den ena vägen '
               'och Omar 3,5 km på den andra.')
      + p('Hur långt är det fågelvägen mellan Elin och Omar?'),
      [li('Korsningen, Elin och Omar bildar en triangel', p(r'Sidorna 2,0 km och 3,5 km möts i korsningen, där vinkeln är \(70^\circ\).')),
       li(COS, mt(r'd^2=2{,}0^2+3{,}5^2-2\cdot2{,}0\cdot3{,}5\cdot\cos70^\circ\approx11{,}46')),
       li(r'Dra roten ur, \(d\gt0\)', mt(r'd\approx3{,}39'))],
      'Avståndet är 3,4 km.', 'Rita triangeln med korsningen i ett hörn. Vilken vinkel ligger mellan de kända sidorna?', r1(v6),
      tol=0.05, kg=DEC, enhet='km', formaga=('procedur', 'modellering'))

    v7 = math.sqrt(25 + 36 - 60 * C_(130))
    K(FA, 1, triangel(5, 6, 130, [(0, 1, '5 cm'), (0, 2, '6 cm'), (1, 2, 'x')], [(0, '130°', 24)], namn=('', '', ''),
                      label='Trubbvinklig triangel med sidorna 5 cm och 6 cm och vinkeln 130 grader mellan dem. Den tredje sidan är x')
      + p(r'Bestäm \(x\).'),
      [li(COS, mt(r'x^2=5^2+6^2-2\cdot5\cdot6\cdot\cos130^\circ')),
       li(r'\(\cos130^\circ\) är negativt', mt(r'x^2\approx61+38{,}57=99{,}57')),
       li(r'Dra roten ur, \(x\gt0\)', mt(r'x\approx9{,}98'))],
      r'\(x\approx10{,}0\) cm', r'Vinkeln är trubbig. Vilket tecken har \(\cos130^\circ\)?', r1(v7), tol=0.05, kg=DEC, enhet='cm')

    r8 = r'\(c^2\gt a^2+b^2\)'
    K(FS, 1, p(r'I triangeln \(ABC\) är vinkeln \(C\) trubbig.') + p('Vad gäller för sidorna?'),
      [li(COS, p(r'Jämför med Pythagoras sats \(c^2=a^2+b^2\). Skillnaden är termen \(-2ab\cos C\).')),
       li(r'Trubbig vinkel: \(\cos C\lt0\)', mt(r'-2ab\cos C\gt0\quad\Rightarrow\quad c^2\gt a^2+b^2'))],
      r8, r'Vilket tecken har \(\cos C\) när \(C\) är större än \(90^\circ\)?', r8, fmt='text', mr=False,
      formaga=('begrepp', 'resonemang'),
      alt=[(r'\(c^2\lt a^2+b^2\)', r'Det gäller när \(C\) är spetsig, för då är \(\cos C\gt0\).'),
           (r'\(c^2=a^2+b^2\)', r'Det gäller bara när \(C=90^\circ\).'),
           (r8, None),
           ('Det går inte att avgöra utan vinkelns storlek.', r'Tecknet på \(\cos C\) räcker, och det är negativt för alla trubbiga vinklar.')])

    v9 = math.sqrt(256 + 324 - 576 * C_(24))
    K(FS, 1, p('En fotbollsspelare står 16 m från den ena målstolpen och 18 m från den andra. Vinkeln mellan siktlinjerna till '
               'stolparna är 24°.')
      + p('Hur brett är målet?'),
      [li('Spelaren och stolparna bildar en triangel', p(r'Sidorna 16 m och 18 m möts vid spelaren, där vinkeln är \(24^\circ\).')),
       li(COS, mt(r'b^2=16^2+18^2-2\cdot16\cdot18\cdot\cos24^\circ\approx53{,}80')),
       li(r'Dra roten ur, \(b\gt0\)', mt(r'b\approx7{,}33'))],
      'Målet är 7,3 m brett.', 'Målets bredd är sidan mitt emot vinkeln vid spelaren.', r1(v9), tol=0.05, kg=DEC, enhet='m',
      formaga=('procedur', 'modellering'))

    v10 = math.sqrt(25 + 64 - 80 * C_(65))
    K(FA, 1, p(r'I triangeln \(PQR\) är \(PQ=5{,}0\) cm, \(QR=8{,}0\) cm och vinkeln \(Q=65^\circ\).') + p(r'Bestäm \(PR\).'),
      [li(COS + r' med vinkeln \(Q\)', p(r'Sidorna \(PQ\) och \(QR\) möts i \(Q\), och \(PR\) ligger mitt emot \(Q\).')),
       li('Sätt in sidorna och vinkeln', mt(r'PR^2=5{,}0^2+8{,}0^2-2\cdot5{,}0\cdot8{,}0\cdot\cos65^\circ\approx55{,}19')),
       li(r'Dra roten ur, \(PR\gt0\)', mt(r'PR\approx7{,}43'))],
      r'\(PR\approx7{,}4\) cm', r'Vilket hörn har sidorna \(PQ\) och \(QR\) gemensamt?', r1(v10), tol=0.05, kg=DEC, enhet='cm')

    v11 = AC_((16 + 36 - 64) / 48)
    K(FA, 1, p(r'Bestäm vinkeln \(v\) i triangeln.')
      + triangel(6, 4, v11, [(0, 1, '6 cm'), (0, 2, '4 cm'), (1, 2, '8 cm')], [(0, 'v', 24)], namn=('', '', ''),
                 label='Triangel med sidorna 4 cm, 6 cm och 8 cm. Vinkeln v ligger mellan sidorna 4 cm och 6 cm'),
      [li(r'Vinkeln \(v\) ligger mitt emot sidan 8 cm. ' + COS, mt(r'8^2=4^2+6^2-2\cdot4\cdot6\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'64&=52-48\cos v', r'\cos v&=-\frac{12}{48}=-0{,}25')),
       li(r'\(v=\cos^{-1}(-0{,}25)\)', mt(r'v\approx104{,}48^\circ'))],
      r'\(v\approx104{,}5^\circ\)', r'Vilken sida ligger mitt emot \(v\)? Den sidan står ensam i vänsterledet.', r1(v11), fmt='grader',
      tol=0.05, kg=DEC, enhet='°')

    v12 = AC_((100 + 121 - 81) / 220)
    K(FA, 1, p('En trekantig tomt har sidorna 9 m, 10 m och 11 m.') + p('Bestäm vinkeln mellan sidorna 10 m och 11 m.'),
      [li('Vinkeln ligger mitt emot sidan 9 m. ' + COS, mt(r'9^2=10^2+11^2-2\cdot10\cdot11\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'81&=221-220\cos v', r'\cos v&=\frac{140}{220}\approx0{,}636')),
       li(r'\(v=\cos^{-1}0{,}636\)', mt(r'v\approx50{,}48^\circ'))],
      r'\(v\approx50{,}5^\circ\)', 'Vinkeln mellan två sidor ligger mitt emot den tredje sidan.', r1(v12), fmt='grader', tol=0.05,
      kg=DEC, enhet='°')

    # ================================================================== nivå 2
    v13 = math.sqrt(49 + 100 - 140 * C_(55))
    M = [(0, 0), (10, 0), (10 + 7 * C_(55), 7 * S_(55)), (7 * C_(55), 7 * S_(55))]
    P = passa(M, 380, 220)
    K(FS, 2, p(r'Parallellogrammen \(ABCD\) har sidorna 10 cm och 7 cm, och den spetsiga vinkeln är \(55^\circ\).')
      + TT.tri(P, ('A', 'B', 'C', 'D'), [SS.sida(P, 0, 1, '10 cm'), SS.sida(P, 3, 0, '7 cm')], [(0, '55°', 26)], W=380, H_=220,
               extra=linje(*P[1], *P[3], GRA, 2, '6 4'),
               label='Parallellogrammen ABCD med AB 10 cm, AD 7 cm och vinkeln A 55 grader. Diagonalen BD är streckad')
      + p(r'Bestäm längden av den kortare diagonalen \(BD\).'),
      [li(r'Triangeln \(ABD\)', p(r'Diagonalen \(BD\) ligger mitt emot den spetsiga vinkeln \(A\).')),
       li(COS, mt(r'BD^2=10^2+7^2-2\cdot10\cdot7\cdot\cos55^\circ\approx68{,}70')),
       li(r'Dra roten ur, \(BD\gt0\)', mt(r'BD\approx8{,}29'))],
      r'\(BD\approx8{,}3\) cm', 'Diagonalen delar parallellogrammen i två trianglar. Vilken vinkel ligger mitt emot den kortare diagonalen?',
      r1(v13), tol=0.05, kg=DEC, enhet='cm', formaga=('procedur', 'problemlösning'))

    v15 = AC_((64 + 81 - 49) / 144)
    K(FA, 2, p('En triangel har sidorna 7 cm, 8 cm och 9 cm.') + p('Bestäm den minsta vinkeln.'),
      [li('Den minsta vinkeln ligger mitt emot den kortaste sidan', p(r'Kalla vinkeln \(v\), mitt emot 7 cm.')),
       li(COS, mt(r'7^2=8^2+9^2-2\cdot8\cdot9\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'49&=145-144\cos v', r'\cos v&=\frac{96}{144}\approx0{,}667')),
       li(r'\(v=\cos^{-1}0{,}667\)', mt(r'v\approx48{,}19^\circ'))],
      r'\(v\approx48{,}2^\circ\)', 'Vilken sida ligger mitt emot den minsta vinkeln?', r1(v15), fmt='grader', tol=0.05, kg=DEC, enhet='°')

    v16 = math.sqrt(144 + 64 - 192 * C_(140))
    K(FS, 2, p('En drönare flyger 12 km rakt fram. Sedan svänger den 40° åt höger och flyger 8 km till.')
      + p('Hur långt från startplatsen är drönaren då?'),
      [li('Vinkeln i triangeln där drönaren svänger', p(r'Drönaren ändrar riktning \(40^\circ\), så vinkeln mellan sträckorna är \(180^\circ-40^\circ=140^\circ\).')),
       li(COS, mt(r'd^2=12^2+8^2-2\cdot12\cdot8\cdot\cos140^\circ\approx355{,}1')),
       li(r'Dra roten ur, \(d\gt0\)', mt(r'd\approx18{,}84'))],
      'Drönaren är 18,8 km från startplatsen.', 'Rita färden. Vinkeln i triangeln där drönaren svänger är inte 40°.', r1(v16), tol=0.05,
      kg=DEC, enhet='km', formaga=('problemlösning', 'modellering'))

    v17 = AC_((100 + 100 - 49) / 200)
    K(FA, 2, p('En likbent triangel har två sidor som är 10 cm och en bas som är 7 cm.') + p('Bestäm toppvinkeln.'),
      [li('Toppvinkeln ligger mellan de lika långa sidorna, mitt emot basen. ' + COS, mt(r'7^2=10^2+10^2-2\cdot10\cdot10\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'49&=200-200\cos v', r'\cos v&=\frac{151}{200}=0{,}755')),
       li(r'\(v=\cos^{-1}0{,}755\)', mt(r'v\approx40{,}97^\circ'))],
      r'\(v\approx41{,}0^\circ\)', 'Toppvinkeln ligger mitt emot basen.', r1(v17), fmt='grader', tol=0.05, kg=DEC, enhet='°')

    v18 = math.sqrt(89) - 7
    K(FS, 2, p('Två sidor i en triangel är 5 cm och 8 cm. Vinkeln mellan dem ökas från 60° till 90°.')
      + p('Hur mycket längre blir den tredje sidan?'),
      [li(r'Vinkeln \(60^\circ\): ' + COS, mt(r'c_1^2=25+64-80\cdot0{,}5=49\quad\Rightarrow\quad c_1=7')),
       li(r'Vinkeln \(90^\circ\): \(\cos90^\circ=0\)', mt(r'c_2^2=25+64=89\quad\Rightarrow\quad c_2\approx9{,}43')),
       li('Skillnaden mellan sidorna', mt(r'c_2-c_1\approx9{,}43-7=2{,}43'))],
      'Den tredje sidan blir 2,4 cm längre.', 'Bestäm den tredje sidan för båda vinklarna och jämför.', r1(v18), tol=0.05, kg=DEC,
      enhet='cm', formaga=('procedur', 'resonemang'))

    v19 = AC_((25 + 25 - 64) / 50)
    K(FS, 2, p('En romb har sidan 5 cm. Den ena diagonalen är 8 cm.') + p('Bestäm rombens trubbiga vinkel.'),
      [li('Diagonalen delar romben i två likbenta trianglar', p(r'Triangeln har sidorna 5, 5 och 8 cm. Vinkeln \(v\) mitt emot diagonalen är en av rombens vinklar.')),
       li(COS, mt(r'8^2=5^2+5^2-2\cdot5\cdot5\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'64&=50-50\cos v', r'\cos v&=-\frac{14}{50}=-0{,}28')),
       li(r'Negativt \(\cos v\): trubbig vinkel', mt(r'v=\cos^{-1}(-0{,}28)\approx106{,}26^\circ'))],
      r'\(v\approx106{,}3^\circ\)', 'Diagonalen och två sidor bildar en triangel. Vilken vinkel ligger mitt emot diagonalen?', r1(v19),
      fmt='grader', tol=0.05, kg=DEC, enhet='°', formaga=('procedur', 'problemlösning'))

    v20 = AC_(24 / (12 * math.sqrt(20)))
    K(FS, 2, p(r'En triangel har hörnen \(A=(0,\,0)\), \(B=(6,\,0)\) och \(C=(2,\,4)\).') + p(r'Bestäm vinkeln \(A\).'),
      [li(r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)',
          al(r'AB&=6', r'AC&=\sqrt{2^2+4^2}=\sqrt{20}', r'BC&=\sqrt{4^2+4^2}=\sqrt{32}')),
       li(r'Cosinussatsen med \(BC\) mitt emot \(A\)', mt(r'32=36+20-2\cdot6\cdot\sqrt{20}\cdot\cos A')),
       li(r'Lös ut \(\cos A\)', mt(r'\cos A=\frac{24}{12\sqrt{20}}\approx0{,}447')),
       li(r'\(A=\cos^{-1}0{,}447\)', mt(r'A\approx63{,}43^\circ'))],
      r'\(A\approx63{,}4^\circ\)', 'Bestäm först sidornas längder med avståndsformeln.', r1(v20), fmt='grader', tol=0.05, kg=DEC,
      enhet='°', formaga=('procedur', 'problemlösning'))

    r21 = 'Trubbvinklig'
    K(FS, 2, p('En triangel har sidorna 6 cm, 7 cm och 10 cm.') + p('Är triangeln spetsvinklig, rätvinklig eller trubbvinklig?'),
      [li('Undersök den största vinkeln, mitt emot 10 cm. ' + COS, mt(r'10^2=6^2+7^2-2\cdot6\cdot7\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'100&=85-84\cos v', r'\cos v&=-\frac{15}{84}\lt0')),
       li(r'Negativt \(\cos v\)', p('Den största vinkeln är trubbig, så triangeln är trubbvinklig.'))],
      'Triangeln är trubbvinklig.', 'Det räcker att undersöka den största vinkeln. Vilket tecken får cosinusvärdet?', r21, fmt='text',
      mr=False, formaga=('begrepp', 'resonemang'),
      alt=[('Spetsvinklig', r'Då skulle \(10^2\) vara mindre än \(6^2+7^2=85\), men \(10^2=100\).'),
           (r21, None),
           ('Rätvinklig', r'Då skulle \(6^2+7^2=10^2\) gälla, men \(85\neq100\).')])

    c22 = math.sqrt(144 + 225 - 360 * C_(110))
    v22 = 12 + 15 + c22
    K(FS, 2, p('En trekantig gräsmatta har två kanter som är 12 m och 15 m. Vinkeln mellan dem är 110°. Hela gräsmattan ska ha ett staket runt om.')
      + p('Hur långt blir staketet?'),
      [li('Den tredje kanten. ' + COS, mt(r'c^2=12^2+15^2-2\cdot12\cdot15\cdot\cos110^\circ\approx492{,}1')),
       li(r'Dra roten ur, \(c\gt0\)', mt(r'c\approx22{,}18')),
       li('Lägg ihop de tre kanterna', mt(r'12+15+22{,}18\approx49{,}18'))],
      'Staketet blir 49,2 m.', 'Bestäm först den tredje kanten. Staketet går runt alla tre kanterna.', r1(v22), tol=0.05, kg=DEC,
      enhet='m', formaga=('procedur', 'modellering'))

    v23 = AC_((81 + 36 - 121) / 108)
    A23 = AC_((81 + 121 - 36) / 198)
    K(FA, 2, triangel(9, 11, A23, [(0, 1, '9 cm'), (1, 2, '6 cm'), (0, 2, '11 cm')], [(1, 'v', 24)],
                      label='Triangeln ABC med AB 9 cm, BC 6 cm och AC 11 cm. Vinkeln v ligger vid hörnet B')
      + p(r'Bestäm vinkeln \(v\).'),
      [li(r'Vinkeln \(v\) vid \(B\) ligger mitt emot \(AC=11\) cm. ' + COS, mt(r'11^2=9^2+6^2-2\cdot9\cdot6\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'121&=117-108\cos v', r'\cos v&=-\frac{4}{108}\approx-0{,}037')),
       li(r'\(v=\cos^{-1}(-0{,}037)\)', mt(r'v\approx92{,}12^\circ'))],
      r'\(v\approx92{,}1^\circ\)', r'Vilken sida ligger mitt emot hörnet \(B\)?', r1(v23), fmt='grader', tol=0.05, kg=DEC, enhet='°')

    v24 = math.sqrt(200 - 200 * C_(75))
    R0 = 90
    ox, oy = 170, 120
    a1, a2 = math.radians(-20), math.radians(55)
    PA = (ox + R0 * math.cos(a1), oy - R0 * math.sin(a1))
    PB = (ox + R0 * math.cos(a2), oy - R0 * math.sin(a2))
    ex = (H.cirkel(ox, oy, R0, 'none', GRA, 1.8) + linje(ox, oy, *PA, INK, 2.2) + linje(ox, oy, *PB, INK, 2.2)
          + linje(*PA, *PB, ORA, 2.6) + H.cirkel(ox, oy, 4, INK, '#fff') + H.cirkel(*PA, 4, INK, '#fff') + H.cirkel(*PB, 4, INK, '#fff')
          + tt(ox - 16, oy + 6, 'O', 15, 'middle', INK, True, True)
          + tt(ox + 32, oy - 2, '75°', 13, 'middle', ORA, True, True)
          + tt((ox + PB[0]) / 2 - 22, (oy + PB[1]) / 2 + 2, '10 cm', 13, 'middle', INK, True, True)
          + tt(PA[0] + 14, PA[1] + 14, 'A', 15, 'middle', INK, True, True) + tt(PB[0] + 4, PB[1] - 10, 'B', 15, 'middle', INK, True, True))
    K(FS, 2, p(r'En cirkel har medelpunkten \(O\) och radien 10 cm. Punkterna \(A\) och \(B\) ligger på cirkeln, och vinkeln \(AOB\) är \(75^\circ\).')
      + H.svg(340, 240, ex, 'Cirkel med medelpunkten O och radien 10 cm. Radierna OA och OB bildar vinkeln 75 grader. Kordan AB är dragen')
      + p(r'Bestäm längden av kordan \(AB\).'),
      [li(r'Triangeln \(AOB\) har två sidor som är radier', p(r'\(OA=OB=10\) cm och vinkeln mellan dem är \(75^\circ\).')),
       li(COS, mt(r'AB^2=10^2+10^2-2\cdot10\cdot10\cdot\cos75^\circ\approx148{,}2')),
       li(r'Dra roten ur, \(AB\gt0\)', mt(r'AB\approx12{,}18'))],
      r'\(AB\approx12{,}2\) cm', r'Vilka sidor i triangeln \(AOB\) känner du redan?', r1(v24), tol=0.05, kg=DEC, enhet='cm',
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 3
    K(FA, 3, p(r'I triangeln \(ABC\) är \(a=5\) cm, \(c=7\) cm och vinkeln \(C=60^\circ\).') + p(r'Bestäm \(b\).'),
      [li(r'Cosinussatsen med vinkeln \(C\), mitt emot \(c\)', mt(r'7^2=5^2+b^2-2\cdot5\cdot b\cdot\cos60^\circ')),
       li(r'\(\cos60^\circ=0{,}5\) ger en andragradsekvation i \(b\)', al(r'49&=25+b^2-5b', r'b^2-5b-24&=0')),
       li(r'pq-formeln: \(b=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)',
          mt(r'b=2{,}5\pm\sqrt{6{,}25+24}=2{,}5\pm5{,}5')),
       li('En sida måste vara positiv', p(r'\(b=8\) eller \(b=-3\). Roten \(b=-3\) förkastas.'))],
      r'\(b=8\) cm', r'Sidan \(b\) är okänd, men vinkeln \(C\) och sidan \(c\) mitt emot den är kända. Skriv cosinussatsen med \(c^2\) i vänsterledet.',
      8, tol=0, mr=False, enhet='cm', formaga=('problemlösning', 'procedur'))

    v26 = AC_((6.5 ** 2 * 2 - 25) / (2 * 6.5 ** 2))
    Rr = passa([(0, 0), (12, 0), (12, 5), (0, 5)], 360, 200)
    mx, my = (Rr[0][0] + Rr[2][0]) / 2, (Rr[0][1] + Rr[2][1]) / 2
    ex = (linje(*Rr[0], *Rr[2], GRA, 2, '6 4') + linje(*Rr[1], *Rr[3], GRA, 2, '6 4')
          + tt(mx + 34, my + 5, 'v', 15, 'middle', ORA, True, True))
    K(FS, 3, p('En rektangel är 12 cm lång och 5 cm bred.')
      + TT.tri(Rr, ('', '', '', ''), [SS.sida(Rr, 0, 1, '12 cm'), SS.sida(Rr, 1, 2, '5 cm')], (), W=360, H_=200, extra=ex,
               label='Rektangel som är 12 cm lång och 5 cm bred med båda diagonalerna streckade. Vinkeln v ligger mellan diagonalerna')
      + p(r'Bestäm den spetsiga vinkeln \(v\) mellan diagonalerna.'),
      [li(r'Pythagoras sats: \(d^2=12^2+5^2\)', mt(r'd=\sqrt{169}=13')),
       li('Diagonalerna delar varandra mitt itu', p('Diagonalernas halvor, 6,5 cm och 6,5 cm, bildar en triangel med kortsidan 5 cm. Den spetsiga vinkeln ligger mitt emot kortsidan.')),
       li(COS, mt(r'5^2=6{,}5^2+6{,}5^2-2\cdot6{,}5\cdot6{,}5\cdot\cos v')),
       li(r'Lös ut \(\cos v\)', al(r'\cos v&=\frac{84{,}5-25}{84{,}5}\approx0{,}704', r'v&\approx45{,}24^\circ'))],
      r'\(v\approx45{,}2^\circ\)', 'Hur långa är diagonalerna, och var skär de varandra?', r1(v26), fmt='grader', tol=0.05, kg=DEC,
      enhet='°', formaga=('problemlösning', 'procedur'))

    v27 = 7 * 8 * S_(120) / 2
    K(FS, 3, p('En triangel har sidorna 7 cm, 8 cm och 13 cm.') + p('Bestäm triangelns area.'),
      [li(COS + ' med vinkeln mitt emot 13 cm', mt(r'13^2=7^2+8^2-2\cdot7\cdot8\cdot\cos C')),
       li(r'Lös ut \(\cos C\)', al(r'169&=113-112\cos C', r'\cos C&=-0{,}5\quad\Rightarrow\quad C=120^\circ')),
       li(r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\)', mt(r'T=\frac{7\cdot8\cdot\sin120^\circ}{2}=14\sqrt3\approx24{,}25'))],
      'Arean är 24,2 cm².', 'Ingen vinkel är given. Bestäm först en vinkel med cosinussatsen och använd sedan areasatsen.', r1(v27),
      tol=0.05, kg=DEC, enhet='cm²', formaga=('problemlösning', 'procedur'))

    v28 = math.sqrt(100 / (2 - 2 * C_(40)))
    K(FA, 3, p('En likbent triangel har basen 10 cm och toppvinkeln 40°.') + p('Hur långa är de två lika långa sidorna?'),
      [li(r'Kalla de lika långa sidorna \(x\). ' + COS, mt(r'10^2=x^2+x^2-2\cdot x\cdot x\cdot\cos40^\circ')),
       li(r'Bryt ut \(x^2\)', mt(r'100=x^2(2-2\cos40^\circ)')),
       li(r'Lös ut \(x\), \(x\gt0\)', mt(r'x=\sqrt{\frac{100}{2-2\cos40^\circ}}\approx14{,}62'))],
      r'Sidorna är \(14{,}6\) cm.', r'Toppvinkeln ligger mitt emot basen. Kalla de lika långa sidorna \(x\).', r1(v28), tol=0.05, kg=DEC,
      enhet='cm', formaga=('problemlösning', 'procedur'))

    b29 = math.sqrt(149 - 140 * C_(50))
    v29 = AC_((100 + b29 ** 2 - 49) / (20 * b29))
    K(FA, 3, p(r'I triangeln \(ABC\) är \(AB=10\) cm, \(BC=7{,}0\) cm och vinkeln \(B=50^\circ\).') + p(r'Bestäm vinkeln \(A\).'),
      [li(r'Först sidan \(AC\), mitt emot \(B\). ' + COS, mt(r'AC^2=10^2+7^2-2\cdot10\cdot7\cdot\cos50^\circ\approx59{,}01\quad\Rightarrow\quad AC\approx7{,}68')),
       li(r'Sedan vinkeln \(A\), mitt emot \(BC\)', mt(r'7^2=10^2+7{,}68^2-2\cdot10\cdot7{,}68\cdot\cos A')),
       li(r'Lös ut \(\cos A\)', al(r'\cos A&=\frac{100+59{,}01-49}{2\cdot10\cdot7{,}68}\approx0{,}716', r'A&\approx44{,}27^\circ'))],
      r'\(A\approx44{,}3^\circ\)', r'Bestäm först sidan \(AC\). Sedan känner du alla tre sidorna.', r1(v29), fmt='grader', tol=0.05,
      kg=DEC, enhet='°', formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    pp = -18 * C_(40)
    rot = math.sqrt((pp / 2) ** 2 - 32)
    c30a, c30b = -pp / 2 + rot, -pp / 2 - rot
    K(FA, 4, p(r'I triangeln \(ABC\) är \(a=7{,}0\) cm, \(b=9{,}0\) cm och vinkeln \(A=40^\circ\).')
      + p(r'Bestäm sidan \(c\). Det finns två möjliga trianglar.'),
      [li(r'Cosinussatsen med vinkeln \(A\): \(a^2=b^2+c^2-2bc\cos A\)', mt(r'7^2=9^2+c^2-2\cdot9\cdot c\cdot\cos40^\circ')),
       li(r'En andragradsekvation i \(c\)', mt(r'c^2-13{,}789c+32=0')),
       li(r'pq-formeln: \(c=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)', mt(r'c=6{,}894\pm\sqrt{47{,}53-32}=6{,}894\pm3{,}941')),
       li('Båda rötterna är positiva', p(r'\(c\approx10{,}84\) cm eller \(c\approx2{,}95\) cm. Båda ger en triangel.'))],
      r'\(c\approx10{,}84\) cm eller \(c\approx2{,}95\) cm', r'Skriv cosinussatsen med den kända vinkeln \(A\). Då blir \(c\) obekant i en andragradsekvation.',
      [round(c30a, 2), round(c30b, 2)], tol=0.005, enhet='cm', mangd='Sida',
      kg='Svara med två decimaler. Skriv en längd i varje svarsfält. Ordningen spelar ingen roll.', formaga=('problemlösning', 'procedur'))

    v31 = math.sqrt(2 * (25 + 49) - 64)
    K(FS, 4, p('En parallellogram har sidorna 5 cm och 7 cm. Den ena diagonalen är 8 cm.') + p('Bestäm den andra diagonalen.'),
      [li(r'Diagonalen 8 cm ligger mitt emot vinkeln \(v\). ' + COS, al(r'8^2&=5^2+7^2-2\cdot5\cdot7\cdot\cos v', r'\cos v&=\frac{74-64}{70}=\frac17')),
       li(r'Den andra diagonalen ligger mitt emot grannvinkeln \(180^\circ-v\)', p(r'\(\cos(180^\circ-v)=-\cos v=-\frac17\)')),
       li(COS + ' för den andra diagonalen', mt(r'd^2=5^2+7^2-2\cdot5\cdot7\cdot\left(-\frac17\right)=74+10=84')),
       li(r'Dra roten ur, \(d\gt0\)', mt(r'd=\sqrt{84}\approx9{,}17'))],
      r'\(\sqrt{84}\approx9{,}17\) cm', 'Grannvinklarna i en parallellogram är tillsammans 180°. Hur hänger deras cosinusvärden ihop?',
      round(v31, 2), tol=0.005, kg='Svara med två decimaler.', enhet='cm', formaga=('problemlösning', 'resonemang'))

    K(FS, 4, p('Två båtar lämnar en hamn samtidigt. Den ena håller farten 10 km/h och den andra 16 km/h. Båda kör rakt fram, och '
               'vinkeln mellan deras färdriktningar är 60°.')
      + p('Efter hur lång tid är det 21 km mellan båtarna?'),
      [li(r'Efter \(t\) timmar har båtarna kört \(10t\) km och \(16t\) km. ' + COS, mt(r'21^2=(10t)^2+(16t)^2-2\cdot10t\cdot16t\cdot\cos60^\circ')),
       li(r'\(\cos60^\circ=0{,}5\)', mt(r'441=100t^2+256t^2-160t^2=196t^2')),
       li(r'Lös ut \(t\), \(t\gt0\)', mt(r't^2=\frac{441}{196}\quad\Rightarrow\quad t=\frac{21}{14}=1{,}5'))],
      'Efter 1,5 timmar.', r'Skriv båtarnas sträckor med tiden \(t\). Vilken triangel bildar hamnen och båtarna?', 1.5, tol=0.01,
      mr=False, enhet='h', formaga=('problemlösning', 'modellering'))

    v33 = math.sqrt(37)
    Tq = passa(tri(8, 6, 60), 340, 230)
    Mq = ((Tq[1][0] + Tq[2][0]) / 2, (Tq[1][1] + Tq[2][1]) / 2)
    ex = (linje(*Tq[0], *Mq, ORA, 2.4) + H.cirkel(*Mq, 4, INK, '#fff') + tt(Mq[0] + 16, Mq[1] - 4, 'M', 15, 'middle', INK, True, True)
          + tt(Tq[0][0] + 44 * math.cos(math.radians(50)), Tq[0][1] - 44 * math.sin(math.radians(50)) + 5, '60°', 14, 'middle', ORA, True, True))
    K(FA, 4, p(r'I triangeln \(ABC\) är \(AB=8\) cm, \(AC=6\) cm och \(A=60^\circ\). Punkten \(M\) är mittpunkt på \(BC\).')
      + TT.tri(Tq, ('A', 'B', 'C'), [SS.sida(Tq, 0, 1, '8 cm'), SS.sida(Tq, 0, 2, '6 cm')], [(0, '', 22)], W=340, H_=230, extra=ex,
               label='Triangeln ABC med AB 8 cm, AC 6 cm och vinkeln A 60 grader. Sträckan AM går till mittpunkten M på BC')
      + p(r'Bestäm längden av \(AM\).'),
      [li(r'Först \(BC\). ' + COS, mt(r'BC^2=8^2+6^2-2\cdot8\cdot6\cdot\cos60^\circ=52\quad\Rightarrow\quad BM=\frac{\sqrt{52}}{2}=\sqrt{13}')),
       li(r'Vinkeln \(B\) i triangeln \(ABC\)', mt(r'\cos B=\frac{8^2+52-6^2}{2\cdot8\cdot\sqrt{52}}=\frac{80}{16\sqrt{52}}=\frac{5}{\sqrt{52}}')),
       li(r'Cosinussatsen i triangeln \(ABM\)', mt(r'AM^2=8^2+13-2\cdot8\cdot\sqrt{13}\cdot\frac{5}{\sqrt{52}}=77-40=37')),
       li(r'Dra roten ur, \(AM\gt0\)', mt(r'AM=\sqrt{37}\approx6{,}08'))],
      r'\(AM=\sqrt{37}\approx6{,}08\) cm', r'Bestäm \(BC\) och vinkeln \(B\) först. Då känner du två sidor och vinkeln mellan dem i triangeln \(ABM\).',
      round(v33, 2), tol=0.005, kg='Svara med två decimaler.', enhet='cm', formaga=('problemlösning', 'procedur'))

    assert abs(v1 - 6.898) < 1e-3 and abs(v7 - 9.978) < 1e-3 and abs(v9 - 7.335) < 1e-3 and abs(v11 - 104.48) < 0.01
    assert abs(v13 - 8.288) < 1e-3 and abs(v16 - 18.844) < 1e-3 and abs(v20 - 63.435) < 1e-3 and abs(v23 - 92.12) < 0.01
    assert abs(v26 - 2 * math.degrees(math.atan(5 / 12))) < 1e-9 and abs(v28 - 5 / S_(20)) < 1e-9
    assert abs(v29 - math.degrees(math.asin(7 * S_(50) / b29))) < 1e-9
    for c_ in (c30a, c30b):  # båda rötterna ger 7² = 9² + c² − 18c cos 40°
        assert abs(81 + c_ ** 2 - 18 * c_ * C_(40) - 49) < 1e-9
    assert abs(round(c30a, 2) - 10.84) < 1e-9 and abs(round(c30b, 2) - 2.95) < 1e-9
    assert abs(64 + v31 ** 2 - 2 * (25 + 49)) < 1e-9 and 196 * 1.5 ** 2 == 441
    Mm = ((8 + 6 * C_(60)) / 2, 6 * S_(60) / 2)
    assert abs(math.hypot(*Mm) - v33) < 1e-9
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
