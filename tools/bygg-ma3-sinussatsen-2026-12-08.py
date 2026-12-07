"""Påfyllnad Ma3c sinussatsen (8 december 2026), omgång 10 i den löpande Ma3c-påfyllnaden.

Området hade bara 4 kort på nivå 1, och nästan alla 21 kort på nivå 2 var samma mall: ”I en triangel gäller a = …,
A = … och B = …. Bestäm sidan b.” Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4):
vinkel ur sinusvärdet, vilka uppgifter som räcker, kvoten a/sin A, karta, segel, brandtorn, tunnel, takstol,
likbent triangel, trubbig vinkel, exakta svar, åns bredd, staket, fyr från båt, flaggstång i slänt, fyrhörning,
flygplan mellan två stationer och exakt area.

  Använda sinussatsen 14    Sinussatsen – samband och problemlösning 18

Bara kurs 1c. Alla svar räknas om här. Logg: agent/MA3_SINUSSATSEN_2026-12-08.md.

  python tools/bygg-ma3-sinussatsen-2026-12-08.py [--skriv]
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
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
TT = _mod('tt3', 'bygg-ma3-trig-tillampningar-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, GRA, INK, tt, linje, polygon  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 sinussatsen 2026-12-08'
OMR = 'sinussatsen'
K1C = ['1c']
FA, FS = 'Använda sinussatsen', 'Sinussatsen – samband och problemlösning'
SIN = r'Sinussatsen: \(\frac{a}{\sin A}=\frac{b}{\sin B}\)'
SINV = r'Sinussatsen med sinus i täljaren: \(\frac{\sin A}{a}=\frac{\sin B}{b}\)'
VS = r'Vinkelsumman: \(A+B+C=180^\circ\)'
DEC = 'Svara med en decimal.'
EX = 'Svara exakt.'
S = lambda v: math.sin(math.radians(v))
AS = lambda x: math.degrees(math.asin(x))


def r1(x):
    return round(x + 1e-9, 1)


def hornen(A, B, bas, x0=50, y0=200):
    """Triangel med vinkeln A i vänstra hörnet, B i högra och basen bas pixlar. Returnerar [A, B, C] i pixlar."""
    C = 180 - A - B
    AC = bas * S(B) / S(C)
    return [(x0, y0), (x0 + bas, y0), (x0 + AC * math.cos(math.radians(A)), y0 - AC * math.sin(math.radians(A)))]


def sida(P, i, j, text, d=18):
    """Sidetikett vid mitten av sidan P[i]P[j], flyttad d pixlar utåt från tyngdpunkten."""
    (x1, y1), (x2, y2) = P[i], P[j]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    gx, gy = sum(q[0] for q in P) / len(P), sum(q[1] for q in P) / len(P)
    nx, ny = -(y2 - y1), x2 - x1
    L = math.hypot(nx, ny)
    if (mx - gx) * nx + (my - gy) * ny < 0:
        nx, ny = -nx, -ny
    return (i, j, text, d * nx / L, d * ny / L + 5)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 4, K1C, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    P = hornen(40, 75, 250)
    v = 9 * S(75) / S(40)
    K(FA, 1, p('I triangeln är två vinklar och en sida kända.')
      + TT.tri(P, (), [sida(P, 1, 2, '9 cm'), sida(P, 0, 2, 'x')], [(0, '40°', 34), (1, '75°', 30)], W=340, H_=220,
               label='Triangel med vinklarna 40 grader och 75 grader. Sidan 9 cm ligger mitt emot 40 grader och sidan x mitt emot 75 grader')
      + p(r'Bestäm sidan \(x\).'),
      [li(SIN, p('Sidan 9 cm ligger mitt emot 40°, och x ligger mitt emot 75°.')),
       li(r'Sätt in paren \(9\) och \(40^\circ\), \(x\) och \(75^\circ\)', mt(r'\frac{x}{\sin75^\circ}=\frac{9}{\sin40^\circ}\quad\Rightarrow\quad x=\frac{9\sin75^\circ}{\sin40^\circ}\approx13{,}52'))],
      r'\(x\approx13{,}5\) cm', 'Para ihop varje sida med vinkeln mitt emot den.', r1(v), tol=0.05, kg=DEC, enhet='cm')

    v = 6 * S(55) / S(35)
    K(FA, 1, p(r'I triangeln \(PQR\) är \(P=35^\circ\), \(Q=55^\circ\) och sidan \(p=6{,}0\) cm. Sidan \(p\) ligger mitt emot \(P\) och sidan \(q\) mitt emot \(Q\).')
      + p(r'Hur lång är sidan \(q\)?'),
      [li(r'Sinussatsen med triangelns egna bokstäver: \(\frac{p}{\sin P}=\frac{q}{\sin Q}\)', mt(r'\frac{q}{\sin55^\circ}=\frac{6{,}0}{\sin35^\circ}')),
       li(r'Multiplicera med \(\sin55^\circ\)', mt(r'q=\frac{6{,}0\sin55^\circ}{\sin35^\circ}\approx8{,}57'))],
      r'\(q\approx8{,}6\) cm', 'Sinussatsen fungerar med vilka bokstäver som helst. Para ihop p med P och q med Q.', r1(v),
      tol=0.05, kg=DEC, enhet='cm')

    K(FA, 1, p(r'I en triangel är \(A=48^\circ\) och \(B=77^\circ\). Sidan \(c\) är 10 cm, och man vill använda sinussatsen för att bestämma sidan \(a\).')
      + p(r'Hur stor är vinkeln \(C\) mitt emot sidan \(c\)?'),
      [li(VS, mt(r'C=180^\circ-48^\circ-77^\circ=55^\circ')),
       li(r'Nu finns ett par: sidan \(c\) och vinkeln \(C\)', mt(r'\frac{a}{\sin48^\circ}=\frac{10}{\sin55^\circ}'))],
      r'\(C=55^\circ\)', 'Vinkelsumman i en triangel är 180°.', 55, fmt='grader', tol=0, mr=False, formaga=('procedur', 'begrepp'))

    r4 = 'Två vinklar och en sida'
    K(FS, 1, p('Vilka uppgifter om en triangel räcker för att direkt bestämma en sida med sinussatsen?'),
      [li(SIN, p('Formeln kräver ett par med en känd sida och vinkeln mitt emot den.')),
       li(r'Med två vinklar är den tredje också känd', p('Då har den kända sidan alltid sin motstående vinkel, och sinussatsen ger de andra sidorna.'))],
      r4, 'Sinussatsen behöver en sida och vinkeln mitt emot den.', r4, fmt='text', mr=False, formaga=('begrepp',),
      alt=[('Tre sidor', 'Med tre sidor saknas alla vinklar. Då behövs cosinussatsen först.'),
           ('Två sidor och vinkeln mellan dem', 'Ingen av sidorna har sin motstående vinkel. Då passar cosinussatsen.'),
           (r4, None),
           ('Tre vinklar', 'Utan någon sida går det inte att bestämma längder. Trianglar med samma vinklar kan vara olika stora.')])

    K(FS, 1, p(r'I en triangel är \(a=10\) cm, \(A=30^\circ\) och \(b=8\) cm.') + p(r'Bestäm \(\sin B\).'),
      [li(SINV, mt(r'\frac{\sin B}{8}=\frac{\sin30^\circ}{10}')),
       li(r'Exakt värde: \(\sin30^\circ=0{,}5\)', mt(r'\sin B=\frac{8\cdot0{,}5}{10}=0{,}4'))],
      r'\(\sin B=0{,}4\)', 'Ställ upp sinussatsen så att sin B står i täljaren.', 0.4, tol=0, mr=False, formaga=('procedur', 'begrepp'))

    v = 4 * S(48) / S(62)
    K(FA, 1, p(r'Ett segel har formen av en triangel. Sidan längs masten är 4,0 m och ligger mitt emot en vinkel på \(62^\circ\). Sidan längs bommen ligger mitt emot en vinkel på \(48^\circ\).')
      + p('Hur lång är seglets sida längs bommen?'),
      [li(SIN, mt(r'\frac{x}{\sin48^\circ}=\frac{4{,}0}{\sin62^\circ}')),
       li(r'Multiplicera med \(\sin48^\circ\)', mt(r'x=\frac{4{,}0\sin48^\circ}{\sin62^\circ}\approx3{,}37'))],
      r'Sidan längs bommen är \(3{,}4\) m.', 'Vilken vinkel ligger mitt emot sidan längs bommen?', r1(v), tol=0.05, kg=DEC, enhet='m',
      formaga=('procedur', 'modellering'))

    v = 7 / S(40)
    K(FS, 1, p(r'I en triangel är \(a=7{,}0\) cm och \(A=40^\circ\).') + p(r'Beräkna kvoten \(\dfrac{a}{\sin A}\).'),
      [li(r'Kvoten är densamma för alla tre paren i sinussatsen: \(\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}\)', p('Det räcker att räkna ut den för ett par.')),
       li(r'Sätt in \(a=7{,}0\) och \(A=40^\circ\)', mt(r'\frac{7{,}0}{\sin40^\circ}\approx10{,}89'))],
      r'\(\dfrac{a}{\sin A}\approx10{,}9\) cm', 'Dela sidan med sinus för vinkeln mitt emot.', r1(v), tol=0.05, kg=DEC, enhet='cm',
      formaga=('begrepp', 'procedur'))

    vv = AS(7 * S(50) / 9)
    P = hornen(vv, 50, 250, 50, 140)
    r8 = r'\(\dfrac{\sin v}{7}=\dfrac{\sin50^\circ}{9}\)'
    K(FA, 1, p(r'I triangeln är vinkeln \(v\) okänd.')
      + TT.tri(P, (), [sida(P, 1, 2, '7 cm'), sida(P, 0, 2, '9 cm')], [(0, 'v', 40), (1, '50°', 30)], W=340, H_=165,
               label='Triangel med vinkeln v och vinkeln 50 grader. Sidan 7 cm ligger mitt emot v och sidan 9 cm mitt emot 50 grader')
      + p(r'Vilken ekvation ger vinkeln \(v\)?'),
      [li(SINV, p('Sidan 7 cm ligger mitt emot v, och sidan 9 cm ligger mitt emot 50°.')),
       li(r'Lös ut \(\sin v\) och använd \(\sin^{-1}\)', mt(r'\sin v=\frac{7\sin50^\circ}{9}\approx0{,}596\quad\Rightarrow\quad v\approx36{,}6^\circ'))],
      r8, 'Vilken sida ligger mitt emot v?', r8, fmt='text', mr=False, formaga=('begrepp', 'procedur'),
      alt=[(r'\(\dfrac{\sin v}{9}=\dfrac{\sin50^\circ}{7}\)', 'Här är sidorna ombytta. Sidan 9 cm ligger mitt emot 50°, inte mitt emot v.'),
           (r8, None),
           (r'\(\dfrac{7}{\sin50^\circ}=\dfrac{9}{\sin v}\)', 'Båda paren är fel. Varje sida ska stå med vinkeln mitt emot sig.'),
           (r'\(\sin v=\dfrac{7}{9}\)', 'Det gäller bara i en rätvinklig triangel med hypotenusan 9 cm.')])

    P = hornen(34, 52, 260, 50, 150)
    v = 11 * S(52) / S(34)
    K(FA, 1, p('En triangelformad park har en gångväg längs varje sida. Två av hörnens vinklar och en gångväg är kända.')
      + TT.tri(P, ('A', 'B', 'C'), [sida(P, 1, 2, '11 m'), sida(P, 0, 2, 'x')], [(0, '34°', 36), (1, '52°', 30)], W=360, H_=180,
               label='Triangelformad park ABC med vinkeln 34 grader vid A och 52 grader vid B. Gångvägen BC är 11 m och gångvägen AC är x', fyll='#3c9a5f')
      + p(r'Hur lång är gångvägen \(x\)?'),
      [li(SIN, p('BC = 11 m ligger mitt emot A = 34°, och x = AC ligger mitt emot B = 52°.')),
       li(r'Sätt in och multiplicera med \(\sin52^\circ\)', mt(r'x=\frac{11\sin52^\circ}{\sin34^\circ}\approx15{,}50'))],
      r'Gångvägen är \(15{,}5\) m.', 'Vilken vinkel ligger mitt emot gångvägen x?', r1(v), tol=0.05, kg=DEC, enhet='m',
      formaga=('procedur', 'modellering'))

    K(FS, 1, p(r'I triangeln \(ABC\) är \(A=90^\circ\), \(a=8\) cm och \(b=4\) cm.') + p(r'Bestäm vinkeln \(B\) med sinussatsen.'),
      [li(SINV, mt(r'\frac{\sin B}{4}=\frac{\sin90^\circ}{8}=\frac18')),
       li(r'\(\sin B=\frac12\) och \(B\) är spetsig', mt(r'B=30^\circ'))],
      r'\(B=30^\circ\)', 'Ställ upp sinussatsen med sin B i täljaren. Vad är sin 90°?', 30, fmt='grader', tol=0, mr=False, formaga=('procedur', 'begrepp'))

    v = 12 * S(50) / S(65)
    K(FA, 1, p(r'På en karta bildar tre orter \(A\), \(B\) och \(C\) en triangel. Avståndet \(AB\) är 12 km. Vinkeln vid \(A\) är \(50^\circ\) och vinkeln vid \(C\) är \(65^\circ\).')
      + p(r'Hur långt är det mellan \(B\) och \(C\)?'),
      [li(SIN, p('AB ligger mitt emot C, och BC ligger mitt emot A.')),
       li(r'Sätt in \(AB=12\), \(C=65^\circ\) och \(A=50^\circ\)', mt(r'BC=\frac{12\sin50^\circ}{\sin65^\circ}\approx10{,}14'))],
      r'Avståndet är \(10{,}1\) km.', 'Rita triangeln och skriv ut vinklarna. Vilken vinkel ligger mitt emot AB?', r1(v), tol=0.05, kg=DEC,
      enhet='km', formaga=('procedur', 'modellering'))

    v = 5 * S(45) / S(30)
    K(FA, 1, p(r'I en triangel är \(b=5{,}0\) cm, \(B=30^\circ\) och \(C=45^\circ\).') + p(r'Bestäm sidan \(c\).'),
      [li(r'Sinussatsen med paren \(b,B\) och \(c,C\): \(\frac{c}{\sin C}=\frac{b}{\sin B}\)', mt(r'\frac{c}{\sin45^\circ}=\frac{5{,}0}{\sin30^\circ}')),
       li(r'Multiplicera med \(\sin45^\circ\)', mt(r'c=\frac{5{,}0\sin45^\circ}{\sin30^\circ}\approx7{,}07'))],
      r'\(c\approx7{,}1\) cm', 'Sidan b hör ihop med vinkeln B och sidan c med vinkeln C.', r1(v), tol=0.05, kg=DEC, enhet='cm')

    # ================================================================== nivå 2
    v = 10 * S(40) / S(75)
    K(FA, 2, p(r'I en triangel är \(A=40^\circ\), \(B=65^\circ\) och \(c=10\) cm.') + p(r'Bestäm sidan \(a\).'),
      [li(VS, mt(r'C=180^\circ-40^\circ-65^\circ=75^\circ')),
       li(r'Sinussatsen med paret \(c\) och \(C\): \(\frac{a}{\sin A}=\frac{c}{\sin C}\)', mt(r'a=\frac{10\sin40^\circ}{\sin75^\circ}\approx6{,}65'))],
      r'\(a\approx6{,}7\) cm', 'Sidan c har ingen känd vinkel mitt emot sig. Vilken vinkel saknas?', r1(v), tol=0.05, kg=DEC, enhet='cm')

    v = AS(10 * S(70) / 15)
    K(FA, 2, p(r'I en triangel är \(a=15\) cm, \(A=70^\circ\) och \(b=10\) cm.') + p(r'Hur stor är vinkeln \(B\)?'),
      [li(SINV, mt(r'\sin B=\frac{10\sin70^\circ}{15}\approx0{,}6265')),
       li(r'\(B\) är spetsig eftersom \(b\lt a\)', mt(r'B=\sin^{-1}0{,}6265\approx38{,}8^\circ'))],
      r'\(B\approx38{,}8^\circ\)', 'Sätt sinus i täljaren. Kan B vara trubbig när b är kortare än a?', r1(v), fmt='grader', tol=0.05, kg=DEC)

    v = 8 * S(61) / S(67)
    K(FS, 2, p(r'Två brandtorn \(A\) och \(B\) ligger 8,0 km från varandra. En brand syns från \(A\) i en riktning som bildar \(52^\circ\) med linjen \(AB\), och från \(B\) i en riktning som bildar \(61^\circ\) med linjen \(AB\).')
      + p('Hur långt från torn A är branden?'),
      [li(VS, mt(r'\text{vinkeln vid branden}=180^\circ-52^\circ-61^\circ=67^\circ')),
       li(r'Sträckan från \(A\) ligger mitt emot \(61^\circ\), och \(AB\) mitt emot \(67^\circ\)', mt(r'\frac{x}{\sin61^\circ}=\frac{8{,}0}{\sin67^\circ}\quad\Rightarrow\quad x\approx7{,}60'))],
      r'Branden är \(7{,}6\) km från torn A.', 'Rita triangeln med branden i tredje hörnet. Vilken vinkel ligger mitt emot avståndet AB?', r1(v),
      tol=0.05, kg=DEC, enhet='km', formaga=('procedur', 'modellering'))

    v = 350 * S(48) / S(58)
    K(FS, 2, p(r'En tunnel ska byggas rakt genom ett berg från \(A\) till \(B\). Från en punkt \(C\) mäter man \(CA=350\) m och vinklarna \(C=48^\circ\) och \(A=74^\circ\) i triangeln \(ABC\).')
      + p('Hur lång blir tunneln?'),
      [li(VS, mt(r'B=180^\circ-48^\circ-74^\circ=58^\circ')),
       li(r'\(CA\) ligger mitt emot \(B\), och tunneln \(AB\) ligger mitt emot \(C\)', mt(r'AB=\frac{350\sin48^\circ}{\sin58^\circ}\approx306{,}7\text{ m}'))],
      'Tunneln blir 307 m lång.', 'Vilken vinkel ligger mitt emot den kända sträckan CA?', 307, tol=0.5, kg='Svara i hela meter.', enhet='m',
      formaga=('procedur', 'modellering'))

    r5 = r'Sidan 10 cm ligger mitt emot \(C\), så han behöver först \(C=75^\circ\).'
    K(FS, 2, p(r'I en triangel är \(A=40^\circ\), \(B=65^\circ\) och \(c=10\) cm. Sam ska bestämma sidan \(a\) och skriver \[\frac{a}{\sin40^\circ}=\frac{10}{\sin65^\circ}.\]')
      + p('Vad är fel?'),
      [li(SIN, p(r'Varje sida ska stå med vinkeln mitt emot sig. Sidan \(c\) hör ihop med \(C\), inte med \(B\).')),
       li(r'Rätt: \(C=75^\circ\) och \(\frac{a}{\sin40^\circ}=\frac{10}{\sin75^\circ}\)', mt(r'a=\frac{10\sin40^\circ}{\sin75^\circ}'))],
      r5, 'Vilken vinkel ligger mitt emot sidan c?', r5, fmt='text', mr=False, formaga=('resonemang', 'begrepp'),
      alt=[('Han ska använda cosinussatsen i stället.', 'Två vinklar och en sida räcker för sinussatsen när man tar fram den tredje vinkeln.'),
           ('Han har bytt plats på a och 10.', 'Det spelar ingen roll vilken sida av likhetstecknet ett par står på.'),
           (r5, None),
           ('Inget, uträkningen stämmer.', r'Sidan 10 cm och vinkeln \(65^\circ\) ligger inte mitt emot varandra.')])

    v = 5 * S(83) / S(35)
    K(FS, 2, p(r'En triangel har vinklarna \(35^\circ\) och \(62^\circ\). Den kortaste sidan är 5,0 cm.') + p('Hur lång är den längsta sidan?'),
      [li('Den kortaste sidan ligger mitt emot den minsta vinkeln', mt(r'\text{tredje vinkeln}=180^\circ-35^\circ-62^\circ=83^\circ')),
       li(r'Den längsta sidan ligger mitt emot \(83^\circ\)', mt(r'\frac{x}{\sin83^\circ}=\frac{5{,}0}{\sin35^\circ}\quad\Rightarrow\quad x\approx8{,}65'))],
      r'Den längsta sidan är \(8{,}7\) cm.', 'Bestäm alla tre vinklarna. Den största vinkeln ligger mitt emot den längsta sidan.', r1(v),
      tol=0.05, kg=DEC, enhet='cm', formaga=('procedur', 'resonemang'))

    v = 6 * S(72) / S(36)
    K(FA, 2, p(r'En likbent triangel har basen 6,0 cm och basvinklarna \(72^\circ\).') + p('Hur långa är de två lika långa sidorna?'),
      [li(r'Toppvinkeln mitt emot basen ur vinkelsumman: \(A+B+C=180^\circ\)', mt(r'180^\circ-2\cdot72^\circ=36^\circ')),
       li(r'Varje ben ligger mitt emot en basvinkel', mt(r'\frac{x}{\sin72^\circ}=\frac{6{,}0}{\sin36^\circ}\quad\Rightarrow\quad x\approx9{,}71'))],
      r'Sidorna är \(9{,}7\) cm.', 'Bestäm toppvinkeln. Vilken vinkel ligger mitt emot basen?', r1(v), tol=0.05, kg=DEC, enhet='cm')

    P = hornen(35, 50, 270, 40, 170)
    v = 9 * S(50) / S(95)
    K(FS, 2, p(r'En takstol är 9,0 m bred. Taket lutar \(35^\circ\) på ena sidan och \(50^\circ\) på den andra.')
      + TT.tri(P, (), [sida(P, 0, 1, '9,0 m')], [(0, '35°', 40), (1, '50°', 32)], W=350, H_=200,
               label='Takstol som en triangel med bredden 9,0 m och lutningarna 35 grader och 50 grader')
      + p('Hur lång är den längre takbjälken?'),
      [li(VS, mt(r'\text{vinkeln i nocken}=180^\circ-35^\circ-50^\circ=95^\circ')),
       li(r'Den längre bjälken ligger mitt emot den större vinkeln \(50^\circ\)', mt(r'\frac{x}{\sin50^\circ}=\frac{9{,}0}{\sin95^\circ}\quad\Rightarrow\quad x\approx6{,}92'))],
      r'Den längre takbjälken är \(6{,}9\) m.', 'Bredden ligger mitt emot vinkeln i nocken.', r1(v), tol=0.05, kg=DEC, enhet='m',
      formaga=('procedur', 'modellering'))

    q = K(FA, 2, p(r'I en triangel är \(a=6\) cm, \(A=45^\circ\) och \(B=60^\circ\).') + p(r'Bestäm sidan \(b\) exakt.'),
          [li(SIN, mt(r'b=\frac{6\sin60^\circ}{\sin45^\circ}')),
           li(r'Exakta värden: \(\sin60^\circ=\frac{\sqrt3}{2}\) och \(\sin45^\circ=\frac{\sqrt2}{2}\)', mt(r'b=\frac{6\sqrt3}{\sqrt2}=\frac{6\sqrt6}{2}=3\sqrt6'))],
          r'\(b=3\sqrt6\) cm', 'Sätt in de exakta värdena och förläng med √2.', '3*sqrt(6)', mr=False)
    PF.uttryck(q, '3*sqrt(6)', EX)

    K(FA, 2, p(r'I en triangel är \(a=4\) cm, \(A=30^\circ\) och \(b=4\sqrt2\) cm. Vinkeln \(B\) är spetsig.') + p(r'Hur stor är vinkeln \(B\)?'),
      [li(SINV, mt(r'\sin B=\frac{4\sqrt2\cdot\sin30^\circ}{4}=\frac{4\sqrt2\cdot\frac12}{4}=\frac{\sqrt2}{2}')),
       li(r'Exakt värde: \(\sin45^\circ=\frac{\sqrt2}{2}\)', mt(r'B=45^\circ'))],
      r'\(B=45^\circ\)', 'Räkna ut sin B exakt. Vilken spetsig vinkel har det sinusvärdet?', 45, fmt='grader', tol=0, mr=False,
      formaga=('procedur', 'begrepp'))

    v = 12 * S(30) / S(110)
    K(FA, 2, p(r'I en triangel är \(A=110^\circ\), \(B=30^\circ\) och \(a=12\) cm.') + p(r'Bestäm sidan \(b\).'),
      [li(SIN, mt(r'\frac{b}{\sin30^\circ}=\frac{12}{\sin110^\circ}')),
       li(r'Sinus för en trubbig vinkel: \(\sin110^\circ=\sin70^\circ\approx0{,}940\)', mt(r'b=\frac{12\cdot0{,}5}{\sin110^\circ}\approx6{,}39'))],
      r'\(b\approx6{,}4\) cm', 'Sinussatsen gäller även när en vinkel är trubbig.', r1(v), tol=0.05, kg=DEC, enhet='cm')

    # ================================================================== nivå 3
    ac = 40 * S(65) / S(60)
    br = ac * S(55)
    P = hornen(55, 65, 180, 90, 200)
    extra = (polygon([(10, P[2][1] - 14), (360, P[2][1] - 14), (360, 200), (10, 200)], '#bcdcf0', 'none', 0, 0.45)
             + linje(10, 200, 360, 200, INK, 1.6) + linje(10, P[2][1], 360, P[2][1], INK, 1.6)
             + linje(P[2][0], P[2][1], P[2][0], 200, GRA, 1.4, '6 4'))
    K(FS, 3, p(r'Två punkter \(A\) och \(B\) på samma sida av en å ligger 40 m från varandra. Ett träd \(C\) står vid andra stranden. Vinklarna i triangeln är \(A=55^\circ\) och \(B=65^\circ\).')
      + TT.tri(P, ('A', 'B', 'C'), [sida(P, 0, 1, '40 m')], [(0, '55°', 34), (1, '65°', 30)], W=370, H_=230,
                                          label='Å med punkterna A och B 40 m isär på ena stranden och trädet C på andra stranden. Vinklarna 55 grader vid A och 65 grader vid B',
                                          extra=extra)
      + p('Hur bred är ån?'),
      [li(r'Vinkeln vid trädet: \(C=180^\circ-55^\circ-65^\circ=60^\circ\)', mt(r'AC=\frac{40\sin65^\circ}{\sin60^\circ}\approx41{,}86\text{ m}')),
       li(r'Bredden är höjden från \(C\) mot stranden, i den rätvinkliga triangeln med hypotenusan \(AC\)', mt(r'\text{bredd}=AC\sin55^\circ\approx34{,}3\text{ m}'))],
      r'Ån är \(34{,}3\) m bred.', 'Bestäm först sträckan AC. Bredden är det vinkelräta avståndet till stranden.', r1(br), tol=0.05, kg=DEC,
      enhet='m', formaga=('problemlösning', 'modellering'))

    b_ = 9 * S(50) / S(70)
    T_ = 9 * b_ * S(60) / 2
    K(FS, 3, p(r'I en triangel är \(a=9{,}0\) cm, \(B=50^\circ\) och \(C=60^\circ\).') + p('Bestäm triangelns area.'),
      [li(r'Vinkeln \(A=70^\circ\) och sinussatsen ger \(b\)', mt(r'b=\frac{9{,}0\sin50^\circ}{\sin70^\circ}\approx7{,}337\text{ cm}')),
       li(r'Areasatsen med \(a\), \(b\) och vinkeln \(C\) mellan dem: \(T=\frac{ab\sin C}{2}\)', mt(r'T=\frac{9{,}0\cdot7{,}337\cdot\sin60^\circ}{2}\approx28{,}6\text{ cm}^2'))],
      r'Arean är \(28{,}6\) cm².', 'Areasatsen behöver två sidor och vinkeln mellan dem. Vilken sida saknas?', r1(T_), tol=0.05, kg=DEC,
      enhet='cm²', formaga=('problemlösning', 'procedur'))

    q = K(FS, 3, p(r'I en triangel är \(A=30^\circ\) och \(B=60^\circ\).') + p(r'Hur många gånger längre än sidan \(a\) är sidan \(b\)?'),
          [li(SIN, mt(r'\frac{b}{a}=\frac{\sin60^\circ}{\sin30^\circ}')),
           li(r'Exakta värden: \(\sin60^\circ=\frac{\sqrt3}{2}\) och \(\sin30^\circ=\frac12\)', mt(r'\frac{b}{a}=\frac{\sqrt3/2}{1/2}=\sqrt3'))],
          r'Sidan \(b\) är \(\sqrt3\) gånger så lång som \(a\).', 'Skriv sinussatsen som en kvot b/a.', 'sqrt(3)', mr=False,
          formaga=('problemlösning', 'resonemang'))
    PF.uttryck(q, 'sqrt(3)', EX)

    v = 4 * S(35) / S(25)
    K(FS, 3, p(r'En båt kör rakt fram. När den är i punkten \(A\) syns en fyr i en riktning som bildar \(35^\circ\) med kursen. Efter 4,0 km, i punkten \(B\), bildar riktningen till fyren \(60^\circ\) med kursen.')
      + p('Hur långt från fyren är båten i punkten B?'),
      [li(r'Vinkeln vid \(B\) inne i triangeln är \(180^\circ-60^\circ=120^\circ\)', mt(r'\text{vinkeln vid fyren}=180^\circ-35^\circ-120^\circ=25^\circ')),
       li(r'Sträckan \(BF\) ligger mitt emot \(35^\circ\), och \(AB\) mitt emot \(25^\circ\)', mt(r'BF=\frac{4{,}0\sin35^\circ}{\sin25^\circ}\approx5{,}43\text{ km}'))],
      r'Båten är \(5{,}4\) km från fyren.', 'Rita kursen och fyren. Vinkeln 60° ligger utanför triangeln.', r1(v), tol=0.05, kg=DEC, enhet='km',
      formaga=('problemlösning', 'modellering'))

    a_ = 48 * S(62) / S(47)
    b2 = 48 * S(71) / S(47)
    omk = 48 + a_ + b2
    assert round(omk) == 168
    K(FS, 3, p(r'En triangelformad tomt \(ABC\) har sidan \(AB=48\) m. Vinklarna vid \(A\) och \(B\) är \(62^\circ\) och \(71^\circ\). Hela tomten ska få ett staket.')
      + p('Hur långt blir staketet?'),
      [li(VS, mt(r'C=180^\circ-62^\circ-71^\circ=47^\circ')),
       li(r'Sinussatsen med paret \(AB\) och \(C\)', al(r'BC=\frac{48\sin62^\circ}{\sin47^\circ}\approx57{,}95\text{ m}', r'AC=\frac{48\sin71^\circ}{\sin47^\circ}\approx62{,}06\text{ m}')),
       li('Staketet går runt hela tomten', mt(r'48+57{,}95+62{,}06\approx168\text{ m}'))],
      'Staketet blir 168 m långt.', 'Staketet är tomtens omkrets. Vilka två sidor saknas?', 168, tol=0.5, kg='Svara i hela meter.', enhet='m',
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    v = 20 * S(28) / S(50)
    o = (40, 200)
    pp = (40 + 230 * math.cos(math.radians(12)), 200 - 230 * math.sin(math.radians(12)))
    tp = (pp[0], pp[1] - 230 * v / 20)
    b = (linje(10, 200 + 30 * math.tan(math.radians(12)), pp[0] + 40, pp[1] - 40 * math.tan(math.radians(12)), INK, 2)
         + linje(o[0], o[1], pp[0] + 30, o[1], GRA, 1.4, '6 4') + linje(*pp, *tp, BLA, 3.5) + linje(*o, *tp, ORA, 2)
         + O.vinkelbage(o[0], o[1], 95, 0, 12) + O.vinkelbage(o[0], o[1], 70, 0, 40)
         + tt(o[0] + 104, o[1] - 5, '12°', 13, 'start') + tt(o[0] + 78, o[1] - 34, '40°', 13, 'start')
         + tt(175, 160, '20 m', 14, 'middle', BLA, True)
         + tt(tp[0] + 10, (pp[1] + tp[1]) / 2, 'flaggstång', 14, 'start'))
    K(FS, 4, p(r'En flaggstång står i en slänt som lutar \(12^\circ\). Från en punkt 20 m nedanför stången, mätt längs slänten, ser man toppen under vinkeln \(40^\circ\) mot horisontalplanet.')
      + H.svg(360, 230, b, 'Slänt som lutar 12 grader. Från en punkt 20 m nedanför flaggstången längs slänten syns toppen under 40 grader')
      + p('Hur hög är flaggstången?'),
      [li(r'Vinkeln vid observatören mellan slänten och siktlinjen', mt(r'40^\circ-12^\circ=28^\circ')),
       li(r'Vinkeln vid stångens fot mellan slänten nedåt och stången', mt(r'90^\circ+12^\circ=102^\circ\quad\Rightarrow\quad\text{vinkeln vid toppen}=180^\circ-28^\circ-102^\circ=50^\circ')),
       li(SIN, mt(r'h=\frac{20\sin28^\circ}{\sin50^\circ}\approx12{,}3\text{ m}'))],
      r'Flaggstången är \(12{,}3\) m hög.', 'Rita triangeln mellan dig, stångens fot och toppen. Bestäm dess tre vinklar.', r1(v),
      tol=0.05, kg=DEC, enhet='m', formaga=('problemlösning', 'modellering'))

    BD = 8 * S(70) / S(65)
    CD = BD * S(50) / S(80)
    sk = 30
    pt = lambda x, y: (40 + sk * x, 236 - sk * y)
    Ad = 8 * S(45) / S(65)
    A_, B_, D_ = (0, 0), (8, 0), (Ad * math.cos(math.radians(70)), Ad * math.sin(math.radians(70)))
    C_ = (8 + CD * math.cos(math.radians(85)), CD * math.sin(math.radians(85)))
    Pq = [pt(*A_), pt(*B_), pt(*C_), pt(*D_)]
    extra = (linje(*Pq[1], *Pq[3], INK, 1.8)
             + O.vinkelbage(*Pq[1], 30, 135, 180) + O.vinkelbage(*Pq[1], 44, 85, 135) + O.vinkelbage(*Pq[2], 28, 185, 265)
             + tt(Pq[1][0] - 46, Pq[1][1] - 12, '45°', 13, 'middle', ORA, True, True)
             + tt(Pq[1][0] - 10, Pq[1][1] - 56, '50°', 13, 'middle', ORA, True, True)
             + tt(Pq[2][0] - 40, Pq[2][1] + 32, '80°', 13, 'middle', ORA, True, True))
    K(FS, 4, p(r'I fyrhörningen \(ABCD\) är \(AB=8{,}0\) cm och vinkeln \(A=70^\circ\). Diagonalen \(BD\) delar vinkeln \(B\) i \(45^\circ\) och \(50^\circ\), och vinkeln \(C=80^\circ\).')
      + TT.tri(Pq, ('A', 'B', 'C', 'D'), [sida(Pq, 0, 1, '8,0 cm'), sida(Pq, 2, 3, 'x')], [(0, '70°', 30)], W=360, H_=260,
               label='Fyrhörning ABCD med AB 8,0 cm, vinkeln A 70 grader, diagonalen BD som delar vinkeln B i 45 och 50 grader, vinkeln C 80 grader och sidan CD lika med x',
               extra=extra)
      + p(r'Bestäm sidan \(x=CD\).'),
      [li(r'Triangeln \(ABD\): vinkeln vid \(D\) är \(180^\circ-70^\circ-45^\circ=65^\circ\)', mt(r'BD=\frac{8{,}0\sin70^\circ}{\sin65^\circ}\approx8{,}295\text{ cm}')),
       li(r'Triangeln \(BCD\): \(CD\) ligger mitt emot \(50^\circ\) och \(BD\) mitt emot \(80^\circ\)', mt(r'x=\frac{8{,}295\sin50^\circ}{\sin80^\circ}\approx6{,}5\text{ cm}'))],
      r'\(x\approx6{,}5\) cm', 'Diagonalen BD är gemensam för de två trianglarna. Bestäm den först.', r1(CD), tol=0.05, kg=DEC, enhet='cm',
      formaga=('problemlösning', 'procedur'))

    AP = 10 * S(45) / S(105)
    h = AP * S(30)
    K(FS, 4, p(r'Två mätstationer \(A\) och \(B\) ligger 10 km från varandra. Ett flygplan flyger mellan dem, rakt ovanför linjen \(AB\). Från \(A\) syns planet under höjdvinkeln \(30^\circ\) och från \(B\) under höjdvinkeln \(45^\circ\).')
      + p('På vilken höjd flyger planet?'),
      [li(r'Vinkeln vid planet ur vinkelsumman i triangeln \(ABP\)', mt(r'180^\circ-30^\circ-45^\circ=105^\circ')),
       li(r'Avståndet från \(A\) till planet ligger mitt emot \(45^\circ\)', mt(r'AP=\frac{10\sin45^\circ}{\sin105^\circ}\approx7{,}32\text{ km}')),
       li(r'Höjden i den rätvinkliga triangeln: \(h=AP\sin30^\circ\)', mt(r'h\approx7{,}32\cdot0{,}5\approx3{,}7\text{ km}'))],
      r'Planet flyger på höjden \(3{,}7\) km.', 'Rita triangeln A, B och planet. Höjden är en katet i en rätvinklig triangel.', r1(h), tol=0.05,
      kg=DEC, enhet='km', formaga=('problemlösning', 'modellering'))

    q = K(FS, 4, p(r'I en triangel är \(A=30^\circ\), \(B=120^\circ\) och \(a=4\) cm.') + p('Bestäm triangelns area exakt.'),
          [li(r'Sinussatsen med exakta värden: \(\frac{b}{\sin120^\circ}=\frac{4}{\sin30^\circ}\)', mt(r'b=\frac{4\cdot\frac{\sqrt3}{2}}{\frac12}=4\sqrt3')),
           li(r'Vinkeln \(C=30^\circ\) ligger mellan \(a\) och \(b\). Areasatsen: \(T=\frac{ab\sin C}{2}\)', mt(r'T=\frac{4\cdot4\sqrt3\cdot\frac12}{2}=4\sqrt3'))],
          r'Arean är \(4\sqrt3\) cm².', 'Bestäm b med sinussatsen och använd sedan areasatsen. Vad är sin 120°?', '4*sqrt(3)', mr=False,
          formaga=('problemlösning', 'procedur'))
    PF.uttryck(q, '4*sqrt(3)', EX)
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('tolerans'), q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
