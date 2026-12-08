"""Påfyllnad Ma3c areasatsen (8 december 2026), omgång 18 i den löpande Ma3c-påfyllnaden.

Området hade 46 kort, bara 6 på nivå 1, och nivå 2 var till stor del samma mall ”Två sidor i en triangel är … och
vinkeln mellan dem är … Bestäm arean.”. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5,
nivå 4: 4): areasatsen i figurer, med bokstäver och i sammanhang (rabatt, tygstycke, skylt, tomt), vilka uppgifter
som behövs, vad som händer när sidor eller vinkel ändras, sin C ur arean, spetsig och trubbig vinkel ur arean, en
sida ur arean, romb och parallellogram, höjden ur areasatsen, en fyrhörning delad av en diagonal, cosinussatsen före
areasatsen, delar av en triangel, tolvhörning, två möjliga tredje sidor, en fyrhörning med diagonalerna,
bisektrisens längd och en 100-hörning jämförd med π.

  Areasatsen 16    Areasatsen i sammansatta figurer och omvända problem 16

Kurs 1c (Ma3b saknar trigonometri). Räknare där sinusvärdena inte är exakta. Alla svar räknas om här.
Logg: agent/MA3_AREASATSEN_2026-12-08.md.

  python tools/bygg-ma3-areasatsen-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, tt, linje, BLA, ORA, GRA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 areasatsen 2026-12-08'
OMR = 'areasatsen'
K1C = ['1c']
FA, FS = 'Areasatsen', 'Areasatsen i sammansatta figurer och omvända problem'
AREA = r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\)'
COS = r'Cosinussatsen: \(c^2=a^2+b^2-2ab\cos C\)'
DEC = 'Svara med en decimal.'
S = lambda v: math.sin(math.radians(v))  # noqa: E731
AS = lambda x: math.degrees(math.asin(x))  # noqa: E731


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
    """Modellhörn för triangeln ABC med AB = c längs x-axeln, AC = b och vinkeln A i origo."""
    return [(0, 0), (c, 0), (b * math.cos(math.radians(A)), b * math.sin(math.radians(A)))]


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
    v = 7 * 10 * S(35) / 2
    K(FA, 1, p(r'Bestäm arean av triangeln \(ABC\).')
      + triangel(7, 10, 35, [(0, 1, '7,0 cm'), (0, 2, '10,0 cm')], [(0, '35°', 30)],
                 label='Triangeln ABC där AB är 7,0 cm, AC är 10,0 cm och vinkeln A mellan dem är 35 grader'),
      [li(AREA, p(r'Sidorna 7,0 cm och 10,0 cm möts i hörnet \(A\), så vinkeln mellan dem är \(35^\circ\).')),
       li('Sätt in de två sidorna och vinkeln', mt(r'T=\frac{7{,}0\cdot10{,}0\cdot\sin35^\circ}{2}\approx20{,}08'))],
      'Arean är 20,1 cm².', 'Vilken vinkel ligger mellan de två sidor som är givna?', r1(v), tol=0.05, kg=DEC, enhet='cm²')

    r2 = 'Två sidor och vinkeln mellan dem'
    K(FA, 1, p('Vilka uppgifter om en triangel behövs för att direkt beräkna arean med areasatsen?'),
      [li(AREA, p(r'I formeln finns två sidor \(a\) och \(b\) och vinkeln \(C\), som ligger mellan just de sidorna.')),
       li('Andra uppgifter kräver ett steg till', p('Med andra kombinationer måste man först bestämma en vinkel eller sida med sinussatsen eller cosinussatsen.'))],
      r2, 'Titta på vilka mått som ingår i formeln och hur de ligger i triangeln.', r2, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=[('Två sidor och en vinkel som inte ligger mellan dem', 'Vinkeln måste ligga mellan sidorna. Annars behöver du först bestämma den vinkeln.'),
           ('Tre vinklar', 'Utan någon längd går arean inte att bestämma. Trianglar med samma vinklar kan vara olika stora.'),
           (r2, None),
           ('En sida och två vinklar', 'Då behövs först sinussatsen för att få en sida till.')])

    K(FA, 1, p(r'Två sidor i en triangel är 6 cm och 8 cm, och vinkeln mellan dem är \(150^\circ\).') + p('Bestäm triangelns area.'),
      [li(AREA, mt(r'T=\frac{6\cdot8\cdot\sin150^\circ}{2}')),
       li(r'\(\sin150^\circ=\sin30^\circ=0{,}5\)', mt(r'T=\frac{48\cdot0{,}5}{2}=12'))],
      'Arean är 12 cm².', 'Vinkeln är trubbig, men areasatsen fungerar på samma sätt.', 12, tol=0.05, enhet='cm²')

    v = 3.2 * 4.5 * S(75) / 2
    K(FA, 1, p('En trekantig blomrabatt har två kanter som är 3,2 m och 4,5 m. Vinkeln mellan kanterna är 75°.')
      + p('Hur stor är rabattens area?'),
      [li(AREA, mt(r'T=\frac{3{,}2\cdot4{,}5\cdot\sin75^\circ}{2}\approx6{,}95'))],
      'Rabatten är 7,0 m².', 'Kanterna är två sidor, och vinkeln ligger mellan dem.', r1(v), tol=0.05, kg=DEC, enhet='m²',
      formaga=('procedur', 'modellering'))

    K(FS, 1, p('En triangel har arean 20 cm². Båda sidorna kring en av vinklarna görs dubbelt så långa, men vinkeln är densamma.')
      + p('Hur stor blir den nya triangelns area?'),
      [li(AREA, p(r'Arean är proportionell mot produkten \(ab\).')),
       li('Båda faktorerna fördubblas', mt(r'\frac{(2a)(2b)\sin C}{2}=4\cdot\frac{ab\sin C}{2}')),
       li('Den nya arean', mt(r'4\cdot20=80'))],
      'Den nya arean är 80 cm².', r'Hur påverkas produkten \(ab\) när båda faktorerna fördubblas?', 80, tol=0, mr=False, enhet='cm²',
      formaga=('begrepp', 'resonemang'))

    v = 12 * 12 * S(60) / 2
    K(FA, 1, p('En liksidig triangel har sidan 12 cm.') + p('Bestäm triangelns area.'),
      [li('I en liksidig triangel är alla vinklar 60°', p('Två sidor är 12 cm och vinkeln mellan dem är 60°.')),
       li(AREA, mt(r'T=\frac{12\cdot12\cdot\sin60^\circ}{2}=36\sqrt3\approx62{,}35'))],
      'Arean är 62,4 cm².', 'Hur stora är vinklarna i en liksidig triangel?', r1(v), tol=0.05, kg=DEC, enhet='cm²')

    K(FS, 1, p(r'En triangel har arean 15 cm². Två av sidorna är 6 cm och 10 cm, och \(C\) är vinkeln mellan dem.') + p(r'Bestäm \(\sin C\).'),
      [li(AREA, mt(r'15=\frac{6\cdot10\cdot\sin C}{2}=30\sin C')),
       li(r'Dividera med 30', mt(r'\sin C=\frac{15}{30}=0{,}5'))],
      r'\(\sin C=0{,}5\)', r'Sätt in det du vet i areasatsen och lös ut \(\sin C\).', 0.5, tol=0, mr=False,
      formaga=('procedur', 'begrepp'))

    v = 8.4 * 5.6 * S(48) / 2
    K(FA, 1, p('Figuren visar en trekantig tomt.')
      + triangel(8.4, 5.6, 48, [(0, 1, '8,4 m'), (0, 2, '5,6 m')], [(0, '48°', 30)], namn=('P', 'Q', 'R'),
                 label='Triangeln PQR där PQ är 8,4 m, PR är 5,6 m och vinkeln P är 48 grader')
      + p('Bestäm tomtens area.'),
      [li(AREA, p(r'Sidorna \(PQ\) och \(PR\) möts i \(P\), där vinkeln är \(48^\circ\).')),
       li('Sätt in tomtens mått', mt(r'T=\frac{8{,}4\cdot5{,}6\cdot\sin48^\circ}{2}\approx17{,}48'))],
      'Tomtens area är 17,5 m².', 'Areasatsen fungerar med vilka bokstäver som helst.', r1(v), tol=0.05, kg=DEC, enhet='m²')

    v = 4 * 7 * S(115) / 2
    K(FA, 1, p(r'I triangeln \(ABC\) är \(a=4{,}0\) cm, \(b=7{,}0\) cm och \(C=115^\circ\).') + p('Bestäm triangelns area.'),
      [li(AREA, p(r'Sidorna \(a\) och \(b\) möts i hörnet \(C\).')),
       li(r'Sätt in \(a\), \(b\) och den trubbiga vinkeln \(C\)', mt(r'T=\frac{4{,}0\cdot7{,}0\cdot\sin115^\circ}{2}\approx12{,}69'))],
      'Arean är 12,7 cm².', r'Sidan \(a\) ligger mitt emot \(A\) och sidan \(b\) mitt emot \(B\). Vilket hörn har de gemensamt?', r1(v), tol=0.05,
      kg=DEC, enhet='cm²')

    K(FA, 1, p('Ett trekantigt tygstycke har två kanter som är 40 cm och 25 cm. Vinkeln mellan kanterna är 30°.')
      + p('Bestäm tygstyckets area.'),
      [li(AREA, mt(r'T=\frac{40\cdot25\cdot\sin30^\circ}{2}')),
       li(r'Exakt värde: \(\sin30^\circ=0{,}5\)', mt(r'T=\frac{1000\cdot0{,}5}{2}=250'))],
      'Tygstycket är 250 cm².', r'Vilket exakt värde har \(\sin30^\circ\)?', 250, tol=0.5, mr=False, enhet='cm²')

    K(FS, 1, p('Två trianglar har båda sidorna 5 cm och 8 cm. I triangel I är vinkeln mellan sidorna 30°, och i triangel II är den 90°.')
      + p('Hur många gånger så stor är arean av triangel II som arean av triangel I?'),
      [li(AREA, p(r'Sidorna är lika, så areorna förhåller sig som sinusvärdena.')),
       li(r'Jämför \(\sin90^\circ\) och \(\sin30^\circ\)', mt(r'\frac{\sin90^\circ}{\sin30^\circ}=\frac{1}{0{,}5}=2'))],
      'Arean av triangel II är 2 gånger så stor.', 'Bara vinkeln skiljer. Jämför sinusvärdena.', 2, tol=0, mr=False,
      formaga=('begrepp', 'resonemang'))

    v = 5 * 6.5 * S(128) / 2
    K(FA, 1, p('En skylt har formen av en triangel. Två av kanterna är 5,0 dm och 6,5 dm, och vinkeln mellan dem är 128°.')
      + triangel(5, 6.5, 128, [(0, 1, '5,0 dm'), (0, 2, '6,5 dm')], [(0, '128°', 26)], namn=('', '', ''),
                 label='Trubbvinklig triangel med sidorna 5,0 dm och 6,5 dm och vinkeln 128 grader mellan dem')
      + p('Bestäm skyltens area.'),
      [li(AREA, mt(r'T=\frac{5{,}0\cdot6{,}5\cdot\sin128^\circ}{2}\approx12{,}81')),
       li(r'Trubbig vinkel: \(\sin128^\circ=\sin52^\circ\)', p('Sinusvärdet är positivt, så arean blir positiv.'))],
      'Skyltens area är 12,8 dm².', 'Använd vinkeln mellan de två kanterna, även om den är trubbig.', r1(v), tol=0.05, kg=DEC,
      enhet='dm²')

    # ================================================================== nivå 2
    v = 6 * 6 * S(70)
    K(FS, 2, p('En romb har sidan 6 cm och en vinkel som är 70°.') + p('Bestäm rombens area.'),
      [li('En diagonal delar romben i två likadana trianglar', p('Varje triangel har sidorna 6 cm och 6 cm med vinkeln 70° mellan dem.')),
       li(AREA, mt(r'T=\frac{6\cdot6\cdot\sin70^\circ}{2}\approx16{,}91')),
       li('Två trianglar', mt(r'2\cdot16{,}91\approx33{,}8'))],
      'Rombens area är 33,8 cm².', 'Dra en diagonal. Vilka trianglar får du?', r1(v), tol=0.05, kg=DEC, enhet='cm²',
      formaga=('procedur', 'problemlösning'))

    v = AS(36 / 45)
    K(FS, 2, p(r'En triangel har arean 18 cm². Två av sidorna är 5 cm och 9 cm, och vinkeln \(C\) mellan dem är spetsig.') + p(r'Bestäm \(C\).'),
      [li(AREA, mt(r'18=\frac{5\cdot9\cdot\sin C}{2}')),
       li(r'Lös ut \(\sin C\)', mt(r'\sin C=\frac{36}{45}=0{,}8')),
       li(r'Spetsig vinkel: \(C=\sin^{-1}0{,}8\)', mt(r'C\approx53{,}13^\circ'))],
      r'\(C\approx53{,}1^\circ\)', r'Sätt in arean och sidorna i areasatsen och lös ut \(\sin C\) först.', r1(v), fmt='grader', tol=0.05, kg=DEC, enhet='°')

    v = 50 / (8 * S(50))
    K(FS, 2, p(r'En triangel har arean 25 cm². En sida är 8,0 cm, och vinkeln mellan den sidan och sidan \(x\) är \(50^\circ\).')
      + p(r'Bestäm \(x\).'),
      [li(AREA, mt(r'25=\frac{8{,}0\cdot x\cdot\sin50^\circ}{2}')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{50}{8{,}0\sin50^\circ}\approx8{,}16'))],
      r'\(x\approx8{,}2\) cm', r'Sätt in arean och de kända måtten i areasatsen och lös ut \(x\).', r1(v), tol=0.05, kg=DEC, enhet='cm')

    v = 4.5 * 6 * S(52) / 2
    K(FA, 2, p('Två sidor i en triangel är 45 mm och 60 mm, och vinkeln mellan dem är 52°.') + p('Bestäm triangelns area i cm².'),
      [li('Gör om till cm', al(r'45\ \text{mm}=4{,}5\ \text{cm}', r'60\ \text{mm}=6{,}0\ \text{cm}')),
       li(AREA, mt(r'T=\frac{4{,}5\cdot6{,}0\cdot\sin52^\circ}{2}\approx10{,}64'))],
      'Arean är 10,6 cm².', 'Gör om sidorna till cm innan du räknar.', r1(v), tol=0.05, kg=DEC, enhet='cm²')

    v = 7 * 9 * S(60) / 2
    K(FS, 2, p(r'I triangeln \(ABC\) är \(AB=7\) cm, \(AC=9\) cm, \(B=70^\circ\) och \(C=50^\circ\).') + p('Bestäm triangelns area.'),
      [li(r'Sidorna \(AB\) och \(AC\) möts i \(A\). Vinkelsumman: \(A+B+C=180^\circ\)', mt(r'A=180^\circ-70^\circ-50^\circ=60^\circ')),
       li(AREA, mt(r'T=\frac{7\cdot9\cdot\sin60^\circ}{2}\approx27{,}28'))],
      'Arean är 27,3 cm².', r'Vilken vinkel ligger mellan \(AB\) och \(AC\)? Den är inte given direkt.', r1(v), tol=0.05, kg=DEC,
      enhet='cm²', formaga=('procedur', 'problemlösning'))

    # fyrhörning ABCD delad av diagonalen BD
    v20 = 6 * 10 * S(40) / 2 + 7 * 10 * S(55) / 2
    M = [(0, 0), (6 * math.cos(math.radians(40)), 6 * S(40)), (10, 0), (7 * math.cos(math.radians(55)), -7 * S(55))]
    P = passa(M, 360, 260)
    ex = (linje(*P[0], *P[2], GRA, 2, '6 4')
          + tt(P[0][0] + 58, P[0][1] - 12, '40°', 14, 'middle', ORA, True, True)
          + tt(P[0][0] + 50, P[0][1] + 26, '55°', 14, 'middle', ORA, True, True)
          + tt((P[0][0] + P[2][0]) / 2 + 22, P[0][1] - 8, '10 cm', 14, 'middle', GRA, True, True))
    K(FS, 2, p(r'Fyrhörningen \(ABCD\) delas av diagonalen \(BD\) i två trianglar.')
      + TT.tri(P, ('B', 'A', 'D', 'C'), [SS.sida(P, 0, 1, '6 cm'), SS.sida(P, 3, 0, '7 cm')], (), W=360, H_=260,
               label='Fyrhörning med diagonalen BD som är 10 cm. AB är 6 cm och bildar vinkeln 40 grader med BD. BC är 7 cm och bildar vinkeln 55 grader med BD',
               extra=ex)
      + p('Bestäm fyrhörningens area.'),
      [li(r'Triangeln \(ABD\): sidorna 6 cm och 10 cm med vinkeln \(40^\circ\)', mt(r'T_1=\frac{6\cdot10\cdot\sin40^\circ}{2}\approx19{,}28')),
       li(r'Triangeln \(CBD\): sidorna 7 cm och 10 cm med vinkeln \(55^\circ\)', mt(r'T_2=\frac{7\cdot10\cdot\sin55^\circ}{2}\approx28{,}67')),
       li('Lägg ihop de två trianglarnas areor', mt(r'T_1+T_2\approx47{,}95'))],
      'Fyrhörningens area är 48,0 cm².', 'Beräkna arean av de två trianglarna var för sig.', r1(v20), tol=0.05, kg=DEC, enhet='cm²',
      formaga=('procedur', 'problemlösning'))

    v = S(60) / S(30)
    K(FA, 2, p('I en triangel ändras vinkeln mellan två sidor från 30° till 60°. Sidorna har samma längd som förut.')
      + p('Hur många gånger så stor blir arean?'),
      [li(AREA, p(r'Sidorna är oförändrade, så arean ändras med faktorn \(\dfrac{\sin60^\circ}{\sin30^\circ}\).')),
       li('Exakta värden', mt(r'\frac{\sin60^\circ}{\sin30^\circ}=\frac{\sqrt3/2}{1/2}=\sqrt3\approx1{,}73')),
       li('Arean fördubblas inte', p('Vinkeln fördubblas, men sinusvärdet blir inte dubbelt så stort.'))],
      r'Arean blir \(\sqrt3\approx1{,}73\) gånger så stor.', 'Jämför sinusvärdena för de två vinklarna.', round(v, 2), tol=0.005,
      kg='Svara med två decimaler.', formaga=('begrepp', 'resonemang'))

    v = 9 * S(40)
    hx = 9 * math.cos(math.radians(40))
    Q = passa(tri(12, 9, 40), 340, 220)
    s_ = (Q[1][0] - Q[0][0]) / 12
    fot = (Q[0][0] + hx * s_, Q[0][1])
    ex = linje(Q[2][0], Q[2][1], fot[0], fot[1], ORA, 2, '6 4') + tt(fot[0] + 12, (Q[2][1] + fot[1]) / 2 + 5, 'h', 15, 'start', ORA, True, True)
    K(FA, 2, p(r'I triangeln \(ABC\) är \(AB=12\) cm, \(AC=9{,}0\) cm och \(A=40^\circ\).')
      + TT.tri(Q, ('A', 'B', 'C'), [SS.sida(Q, 0, 1, '12 cm'), SS.sida(Q, 0, 2, '9,0 cm')], [(0, '40°', 30)], W=340, H_=220,
               label='Triangeln ABC med AB 12 cm, AC 9,0 cm och vinkeln A 40 grader. Höjden h från C mot AB är streckad', extra=ex)
      + p(r'Bestäm höjden \(h\) från \(C\) mot \(AB\).'),
      [li(r'Sinus i den rätvinkliga triangeln: \(\sin A=\dfrac{h}{AC}\)', mt(r'h=9{,}0\cdot\sin40^\circ\approx5{,}79')),
       li(r'Samma höjd finns i areasatsen: \(T=\dfrac{AB\cdot h}{2}=\dfrac{AB\cdot AC\cdot\sin A}{2}\)', p('Det är därför areasatsen fungerar.'))],
      r'\(h\approx5{,}8\) cm', r'Höjden och \(AC\) ingår i en rätvinklig triangel med vinkeln \(A\).', r1(v), tol=0.05, kg=DEC, enhet='cm',
      formaga=('begrepp', 'procedur'))

    K(FS, 2, p(r'En triangel har arean 12 cm². Två av sidorna är 6 cm och 8 cm, och vinkeln \(v\) mellan dem är trubbig.') + p(r'Bestäm \(v\).'),
      [li(AREA, mt(r'12=\frac{6\cdot8\cdot\sin v}{2}=24\sin v')),
       li(r'Lös ut \(\sin v\)', mt(r'\sin v=0{,}5')),
       li(r'Två vinklar har \(\sin v=0{,}5\): \(30^\circ\) och \(180^\circ-30^\circ\)', mt(r'v=150^\circ')),
       li('Den trubbiga vinkeln', p('30° är spetsig, så den söks inte.'))],
      r'\(v=150^\circ\)', r'Vilka två vinklar mellan 0° och 180° har \(\sin v=0{,}5\)?', 150, fmt='grader', tol=0.05, mr=False,
      enhet='°', formaga=('procedur', 'begrepp'))

    v = 8 * 6 * S(72) / 2
    K(FA, 2, p(r'I triangeln \(ABC\) är \(AB=8{,}0\) cm, \(BC=6{,}0\) cm och \(B=72^\circ\).') + p('Bestäm triangelns area.'),
      [li(r'Sidorna \(AB\) och \(BC\) möts i hörnet \(B\)', p(r'Vinkeln mellan dem är \(B=72^\circ\).')),
       li(AREA, mt(r'T=\frac{8{,}0\cdot6{,}0\cdot\sin72^\circ}{2}\approx22{,}83'))],
      'Arean är 22,8 cm².', r'Vilket hörn har sidorna \(AB\) och \(BC\) gemensamt?', r1(v), tol=0.05, kg=DEC, enhet='cm²')

    v = AS(40 / 48)
    K(FS, 2, p(r'Parallellogrammen \(ABCD\) har arean 40 cm². Sidorna är \(AB=8{,}0\) cm och \(AD=6{,}0\) cm.') + p(r'Bestäm den spetsiga vinkeln \(A\).'),
      [li(r'Diagonalen \(BD\) delar parallellogrammen i två likadana trianglar', mt(r'T_{ABD}=\frac{40}{2}=20')),
       li(AREA, mt(r'20=\frac{8{,}0\cdot6{,}0\cdot\sin A}{2}\quad\Rightarrow\quad\sin A=\frac{40}{48}\approx0{,}833')),
       li(r'Spetsig vinkel: \(A=\sin^{-1}0{,}833\)', mt(r'A\approx56{,}44^\circ'))],
      r'\(A\approx56{,}4^\circ\)', 'Parallellogrammens area är dubbelt så stor som en av trianglarna.', r1(v), fmt='grader', tol=0.05,
      kg=DEC, enhet='°', formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 3
    v27 = 5 * 8 * S(60) / 2
    K(FS, 3, p('En triangel har sidorna 5,0 cm, 7,0 cm och 8,0 cm.') + p('Bestäm triangelns area.'),
      [li(COS + r' med vinkeln \(C\) mitt emot sidan 7,0 cm', mt(r'7^2=5^2+8^2-2\cdot5\cdot8\cos C')),
       li(r'Lös ut \(\cos C\)', al(r'49=89-80\cos C', r'\cos C=0{,}5\quad\Rightarrow\quad C=60^\circ')),
       li(AREA + r' med sidorna 5,0 och 8,0 cm kring \(C\)', mt(r'T=\frac{5\cdot8\cdot\sin60^\circ}{2}=10\sqrt3\approx17{,}32'))],
      'Arean är 17,3 cm².', 'Ingen vinkel är given. Bestäm först en vinkel med cosinussatsen.', r1(v27), tol=0.05, kg=DEC,
      enhet='cm²', formaga=('problemlösning', 'procedur'))

    R = passa(tri(10, 8, 55), 340, 230)
    D_ = (R[0][0] + 0.4 * (R[1][0] - R[0][0]), R[0][1] + 0.4 * (R[1][1] - R[0][1]))
    E_ = (R[0][0] + 0.5 * (R[2][0] - R[0][0]), R[0][1] + 0.5 * (R[2][1] - R[0][1]))
    ex = (H.polygon([R[0], D_, E_], fill=ORA, stroke='none', w=0, opacity=0.25) + linje(*D_, *E_, ORA, 2.2)
          + H.cirkel(*D_, 4, INK, '#fff') + H.cirkel(*E_, 4, INK, '#fff')
          + tt(D_[0], D_[1] + 22, 'D', 15, 'middle', INK, True, True) + tt(E_[0] - 16, E_[1] - 2, 'E', 15, 'middle', INK, True, True))
    K(FS, 3, p(r'Triangeln \(ABC\) har arean 30 cm². Punkten \(D\) ligger på \(AB\) så att \(AD=\frac25AB\), och punkten \(E\) är mittpunkt på \(AC\).')
      + TT.tri(R, ('A', 'B', 'C'), (), (), W=340, H_=230, extra=ex,
               label='Triangeln ABC med punkten D på AB och punkten E mitt på AC. Triangeln ADE är markerad')
      + p(r'Bestäm arean av triangeln \(ADE\).'),
      [li(AREA + r' för båda trianglarna med vinkeln \(A\)', al(r'T_{ABC}=\frac{AB\cdot AC\cdot\sin A}{2}=30',
                                                                  r'T_{ADE}=\frac{AD\cdot AE\cdot\sin A}{2}')),
       li(r'Sätt in \(AD=\frac25AB\) och \(AE=\frac12AC\)', mt(r'T_{ADE}=\frac25\cdot\frac12\cdot\frac{AB\cdot AC\cdot\sin A}{2}=\frac15\cdot30=6'))],
      'Triangeln ADE har arean 6 cm².', r'Skriv båda areorna med vinkeln \(A\). Vad skiljer dem åt?', 6, tol=0, mr=False, enhet='cm²',
      formaga=('problemlösning', 'resonemang'))

    K(FA, 3, p('En regelbunden tolvhörning är inskriven i en cirkel med radien 10 cm.') + p('Bestäm tolvhörningens area.'),
      [li('Dela i tolv likadana trianglar från cirkelns mittpunkt', p('Varje triangel har två sidor som är radier, 10 cm.')),
       li('Vinkeln vid mittpunkten', mt(r'\frac{360^\circ}{12}=30^\circ')),
       li(AREA, mt(r'T=\frac{10\cdot10\cdot\sin30^\circ}{2}=25')),
       li('Tolv trianglar', mt(r'12\cdot25=300'))],
      'Tolvhörningens area är 300 cm².', 'Dela figuren i trianglar med ett hörn i cirkelns mittpunkt.', 300, tol=0.5, mr=False,
      enhet='cm²', formaga=('problemlösning', 'procedur'))

    v30 = math.sqrt(50)
    K(FS, 3, p(r'I en triangel är en sida dubbelt så lång som en annan sida. Vinkeln mellan dessa sidor är \(30^\circ\), och arean är 25 cm².')
      + p('Bestäm den kortare sidans längd.'),
      [li(r'Kalla sidorna \(x\) och \(2x\). ' + AREA, mt(r'25=\frac{x\cdot2x\cdot\sin30^\circ}{2}')),
       li(r'\(\sin30^\circ=0{,}5\)', mt(r'25=\frac{2x^2\cdot0{,}5}{2}=\frac{x^2}{2}')),
       li(r'Lös ut \(x\) (\(x\gt0\))', mt(r'x^2=50\quad\Rightarrow\quad x=\sqrt{50}\approx7{,}07'))],
      r'Den kortare sidan är \(\sqrt{50}\approx7{,}1\) cm.', r'Kalla den kortare sidan \(x\). Hur lång är då den andra sidan?', r1(v30), tol=0.05,
      kg=DEC, enhet='cm', formaga=('problemlösning', 'procedur'))

    K(FS, 3, p(r'En triangel har två sidor som är 6 cm och 10 cm. Arean är \(15\sqrt2\) cm².')
      + p('Bestäm alla möjliga värden på vinkeln mellan de två sidorna.'),
      [li(AREA, mt(r'15\sqrt2=\frac{6\cdot10\cdot\sin v}{2}=30\sin v')),
       li(r'Lös ut \(\sin v\)', mt(r'\sin v=\frac{\sqrt2}{2}')),
       li(r'Två vinklar mellan \(0^\circ\) och \(180^\circ\)', al(r'v_1=45^\circ', r'v_2=180^\circ-45^\circ=135^\circ')),
       li('Båda trianglarna finns', p('Med vinkeln 45° blir triangeln spetsig, och med 135° blir den trubbig. Arean är densamma.'))],
      r'\(45^\circ\) eller \(135^\circ\)', 'Vilka två vinklar har samma sinusvärde?', [45, 135], fmt='grader', tol=0.05, mr=False,
      enhet='°', mangd='Vinkel', kg='Skriv en vinkel i varje svarsfält. Ordningen spelar ingen roll.',
      formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 4
    c1, c2 = math.sqrt(52), math.sqrt(148)
    K(FS, 4, p(r'En triangel har två sidor som är 6 cm och 8 cm. Arean är \(12\sqrt3\) cm².') + p('Bestäm den tredje sidans längd. Det finns två möjligheter.'),
      [li(AREA, mt(r'12\sqrt3=\frac{6\cdot8\cdot\sin v}{2}\quad\Rightarrow\quad\sin v=\frac{\sqrt3}{2}')),
       li('Två möjliga vinklar', al(r'v=60^\circ', r'v=120^\circ')),
       li(COS + r' med \(v=60^\circ\)', mt(r'c^2=36+64-96\cdot0{,}5=52\quad\Rightarrow\quad c\approx7{,}21')),
       li(COS + r' med \(v=120^\circ\)', mt(r'c^2=36+64-96\cdot(-0{,}5)=148\quad\Rightarrow\quad c\approx12{,}17'))],
      r'\(\sqrt{52}\approx7{,}21\) cm eller \(\sqrt{148}\approx12{,}17\) cm', 'Bestäm först de möjliga vinklarna med areasatsen.',
      [round(c1, 2), round(c2, 2)], tol=0.005, enhet='cm', mangd='Sida',
      kg='Svara med två decimaler. Skriv en längd i varje svarsfält. Ordningen spelar ingen roll.',
      formaga=('problemlösning', 'procedur'))

    v33 = 9 * 12 * S(70) / 2
    pq = [(-4, 0), (5, 0)]
    ang = math.radians(70)
    rs = [(-5 * math.cos(ang), -5 * math.sin(ang)), (7 * math.cos(ang), 7 * math.sin(ang))]
    P = passa([pq[0], rs[0], pq[1], rs[1]], 360, 260)
    O_ = passa([pq[0], rs[0], pq[1], rs[1], (0, 0)], 360, 260)[4]
    ex = (linje(*P[0], *P[2], GRA, 2, '6 4') + linje(*P[1], *P[3], GRA, 2, '6 4')
          + tt(O_[0] + 30, O_[1] - 6, '70°', 14, 'middle', ORA, True, True))
    K(FS, 4, p(r'Diagonalerna i fyrhörningen \(ABCD\) är \(AC=9\) cm och \(BD=12\) cm. De skär varandra under vinkeln \(70^\circ\), men de delar inte varandra mitt itu.')
      + TT.tri(P, ('A', 'B', 'C', 'D'), (), (), W=360, H_=260, extra=ex,
               label='Fyrhörningen ABCD med diagonalerna AC och BD streckade. Diagonalerna skär varandra under vinkeln 70 grader')
      + p('Bestäm fyrhörningens area.'),
      [li(r'Diagonalernas delar: \(AC=p+q\) och \(BD=r+s\)', p(r'Diagonalerna delar fyrhörningen i fyra trianglar med hörn i skärningspunkten. Vinklarna där är 70° eller 110°, och \(\sin110^\circ=\sin70^\circ\).')),
       li(AREA + ' för de fyra trianglarna', mt(r'T=\frac{\sin70^\circ}{2}(pr+ps+qr+qs)=\frac{\sin70^\circ}{2}(p+q)(r+s)')),
       li(r'Sätt in \(p+q=9\) och \(r+s=12\)', mt(r'T=\frac{9\cdot12\cdot\sin70^\circ}{2}\approx50{,}74')),
       li('Var diagonalerna skär varandra spelar ingen roll', p('Bara diagonalernas längder och vinkeln mellan dem påverkar arean.'))],
      'Fyrhörningens area är 50,7 cm².', 'Dela fyrhörningen i fyra trianglar med hörn i diagonalernas skärningspunkt.', r1(v33),
      tol=0.05, kg=DEC, enhet='cm²', formaga=('problemlösning', 'resonemang'))

    v34 = (8 * 5 * S(60) / 2) / ((8 + 5) * S(30) / 2)
    T = passa(tri(8, 5, 60), 340, 230)
    k = 8 / 13  # bisektrissatsen: BD:DC = AB:AC = 8:5, så D ligger 8/13 av vägen från B till C
    Dp = (T[1][0] + k * (T[2][0] - T[1][0]), T[1][1] + k * (T[2][1] - T[1][1]))
    ex = (linje(*T[0], *Dp, ORA, 2.4) + H.cirkel(*Dp, 4, INK, '#fff') + tt(Dp[0] + 16, Dp[1] - 2, 'D', 15, 'middle', INK, True, True)
          + tt(T[0][0] + 44, T[0][1] - 8, '30°', 13, 'middle', ORA, True, True) + tt(T[0][0] + 30, T[0][1] - 30, '30°', 13, 'middle', ORA, True, True))
    K(FA, 4, p(r'I triangeln \(ABC\) är \(AB=8\) cm, \(AC=5\) cm och \(A=60^\circ\). Linjen \(AD\) delar vinkeln \(A\) mitt itu, och \(D\) ligger på \(BC\).')
      + TT.tri(T, ('A', 'B', 'C'), [SS.sida(T, 0, 1, '8 cm'), SS.sida(T, 0, 2, '5 cm')], (), W=340, H_=230, extra=ex,
               label='Triangeln ABC med AB 8 cm, AC 5 cm och vinkeln A 60 grader. Linjen AD delar vinkeln A i två vinklar på 30 grader')
      + p(r'Bestäm längden av \(AD\).'),
      [li(r'Trianglarna \(ABD\) och \(ADC\) bildar tillsammans triangeln \(ABC\)', mt(r'T_{ABD}+T_{ADC}=T_{ABC}')),
       li(AREA + r' i alla tre trianglarna. Kalla \(AD=x\)', mt(r'\frac{8x\sin30^\circ}{2}+\frac{5x\sin30^\circ}{2}=\frac{8\cdot5\cdot\sin60^\circ}{2}')),
       li(r'Förenkla med \(\sin30^\circ=\frac12\) och \(\sin60^\circ=\frac{\sqrt3}{2}\)', mt(r'2x+\frac{5x}{4}=10\sqrt3\quad\Rightarrow\quad\frac{13x}{4}=10\sqrt3')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{40\sqrt3}{13}\approx5{,}33'))],
      r'\(AD=\dfrac{40\sqrt3}{13}\approx5{,}33\) cm', 'Arean av hela triangeln är summan av de två mindre trianglarnas areor.',
      round(v34, 2), tol=0.005, kg='Svara med två decimaler.', enhet='cm', formaga=('problemlösning', 'resonemang'))

    v35 = 100 * S(3.6) / 2
    K(FA, 4, p('En regelbunden 100-hörning är inskriven i en cirkel med radien 1.')
      + p('Bestäm 100-hörningens area och jämför med cirkelns area.'),
      [li('Hundra likadana trianglar från mittpunkten', mt(r'\text{vinkeln vid mittpunkten}=\frac{360^\circ}{100}=3{,}6^\circ')),
       li(AREA + ' med två radier som sidor', mt(r'T=100\cdot\frac{1\cdot1\cdot\sin3{,}6^\circ}{2}=50\sin3{,}6^\circ\approx3{,}1395')),
       li(r'Cirkelns area: \(\pi r^2=\pi\approx3{,}1416\)', p('100-hörningen fyller nästan hela cirkeln. Ju fler hörn, desto närmare π kommer arean.'))],
      r'Arean är cirka \(3{,}140\), nästan lika med cirkelns area \(\pi\approx3{,}142\).', 'Dela 100-hörningen i trianglar med ett hörn i mittpunkten.',
      round(v35, 3), tol=0.0006, kg='Svara med tre decimaler.', formaga=('problemlösning', 'resonemang'))

    assert abs(v20 - 47.95) < 0.01 and abs(v27 - 17.32) < 0.01 and abs(v34 - 40 * math.sqrt(3) / 13) < 1e-9
    assert abs(v33 - 50.74) < 0.01 and abs(c1 - 7.211) < 1e-3 and abs(v35 - 3.1395) < 1e-4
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
