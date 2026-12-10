r"""Påfyllnad Ma2 grafisk lösning av ekvationssystem (10 december 2026), omgång 35 i den löpande Ma2-påfyllnaden.

Området hade 53 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
avläsning av skärningspunkter i grafer (positiva och negativa koordinater, linjer parallella med axlarna, rutnät med steget
0,5, ekvationer på formen ax + by = c, tre linjer), värdetabell, ekvationer som löses med två grafer, f(x) = g(x),
sammanhang (taxi, Anna och Bo, laddstationer, två orter, tre gymkort), vad man läser av, linjen genom origo,
exakt skärning ur linjernas ekvationer, parallella linjer, triangelareor, parabel och linje (skärning och tangering)
och GeoGebra för skärningar som inte går att läsa av. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_GRAFISK_LOSNING_2026-12-10.md.

  python tools/bygg-ma2-grafisk-losning-2026-12-10.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, BLA, ROD, GRON  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr, r_ = _bl.gr, _bl.r_

G = Omgang('grafisk_losning_ekvationssystem', 1, K2ABC, 'ma2 grafisk lösning 2026-12-10')
K = G.K
AV, TO, DIG = 'Avläsa skärningspunkt', 'Tolka grafisk lösning', 'Grafisk lösning med digitalt verktyg'
SK = r'Lösningen är skärningspunkten \((x,\ y)\), som ligger på båda linjerna'
PQ = r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)'


def sy(a, b):
    return r'\begin{cases}' + a + r'\\' + b + r'\end{cases}'


def SY(a, b):
    return p(r'\[' + sy(a, b) + r'\]')


def L(k, m):
    return lambda x: k * x + m  # noqa: E731


def par(q, svar, lab=('x', 'y'), tol=1e-9):
    ordnad(q, list(svar), list(lab), tol)
    return q


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def bygg():
    # ================================================================== nivå 1
    f = gr([(L(1, 2), BLA, -1, 5), (L(-2, 8), ROD, -1, 5)], -1, 5, -1, 10, r_(-1, 5, 1), r_(-1, 10, 1),
           'Linjerna y = x + 2 och y = −2x + 8', texter=[(3.6, 7.3, 'y = x + 2', BLA), (1.6, 7.6, 'y = −2x + 8', ROD)], H=320)
    par(K(AV, 1, p('Läs av lösningen till ekvationssystemet i figuren.') + SY('y=x+2', 'y=-2x+8') + f,
          [li(SK, p(r'Linjerna skär varandra i \((2,\ 4)\).')),
           li(r'Kontroll: sätt in \(x=2\) i båda ekvationerna', mt(r'2+2=4,\qquad -2\cdot2+8=4'))],
          r'\(x=2\) och \(y=4\)', 'Leta upp punkten där linjerna korsar varandra och läs av båda koordinaterna.', [2, 4]), [2, 4])

    f = gr([(L(1, -2), BLA, -1, 5), (L(-2, 7), ROD, -1, 5)], -1, 5, -3, 7, r_(-1, 5, 1), r_(-3, 7, 1),
           'Linjerna y = x − 2 och y = −2x + 7', texter=[(4.3, 3.8, 'y = x − 2', BLA), (1.9, 6.2, 'y = −2x + 7', ROD)])
    par(K(AV, 1, p('Figuren visar linjerna i ekvationssystemet. Bestäm lösningen.') + SY('y=x-2', 'y=-2x+7') + f,
          [li(SK, p(r'Linjerna skär varandra i \((3,\ 1)\).')),
           li(r'Kontroll med \(x=3\)', mt(r'3-2=1,\qquad -2\cdot3+7=1'))],
          r'\(x=3\) och \(y=1\)', 'Lösningen är punkten som ligger på båda linjerna.', [3, 1]), [3, 1])

    f = gr([(L(1, 4), BLA, -5, 2), (L(-1, 0), ROD, -5, 2)], -5, 2, -2, 5, r_(-5, 2, 1), r_(-2, 5, 1),
           'Linjerna y = x + 4 och y = −x', texter=[(1.0, 3.3, 'y = x + 4', BLA), (-4.2, 3.0, 'y = −x', ROD)])
    par(K(AV, 1, p(r'Linjerna \(y=x+4\) och \(y=-x\) är ritade i figuren. Läs av ekvationssystemets lösning.') + f,
          [li(SK, p(r'Linjerna skär varandra i \((-2,\ 2)\).')),
           li(r'Kontroll med \(x=-2\)', mt(r'-2+4=2,\qquad -(-2)=2'))],
          r'\(x=-2\) och \(y=2\)', 'Skärningspunkten ligger till vänster om y-axeln, så x är negativt.', [-2, 2]), [-2, 2])

    f = gr([(L(0, -3), BLA, -4, 2), (L(2, 1), ROD, -4, 2)], -4, 2, -5, 4, r_(-4, 2, 1), r_(-5, 4, 1),
           'Linjen y = −3, parallell med x-axeln, och linjen y = 2x + 1', texter=[(1.0, -3.6, 'y = −3', BLA), (-1.9, 2.6, 'y = 2x + 1', ROD)])
    par(K(AV, 1, p('Figuren visar linjerna i ekvationssystemet. Vilken lösning har systemet?') + SY('y=-3', 'y=2x+1') + f,
          [li(SK, p(r'Den röda linjen korsar linjen \(y=-3\) i \((-2,\ -3)\).')),
           li(r'Kontroll: sätt in \(x=-2\) i \(y=2x+1\)', mt(r'2\cdot(-2)+1=-3'))],
          r'\(x=-2\) och \(y=-3\)', 'På den blå linjen är y alltid −3. Var korsar den röda linjen den?', [-2, -3]), [-2, -3])

    f = gr([(L(2, 1), BLA, -1, 5), (L(-1, 4), ROD, -1, 5)], -1, 5.5, -2, 6, r_(-1, 5, 1), r_(-2, 6, 1),
           'Linjerna y = 2x + 1 och y = −x + 4', texter=[(2.9, 4.7, 'y = 2x + 1', BLA), (4.0, 1.6, 'y = −x + 4', ROD)])
    r = r'\((1,\ 3)\)'
    K(TO, 1, p('Vilken punkt uppfyller båda ekvationerna i systemet?') + SY('y=2x+1', 'y=-x+4') + f,
      [li(SK, p(r'Linjerna skär varandra i \((1,\ 3)\).')),
       li(r'Kontroll med \(x=1\)', mt(r'2\cdot1+1=3,\qquad -1+4=3'))],
      r, 'Bara en punkt ligger på båda linjerna.', r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[(r'\((0,\ 1)\)', r'Där skär \(y=2x+1\) \(y\)-axeln. Punkten ligger inte på \(y=-x+4\).'),
           (r, None),
           (r'\((4,\ 0)\)', r'Där skär \(y=-x+4\) \(x\)-axeln. Punkten ligger inte på \(y=2x+1\).'),
           (r'\((0,\ 4)\)', r'Där skär \(y=-x+4\) \(y\)-axeln. Punkten ligger inte på \(y=2x+1\).')])

    tb = tabell([r'\(x\)', '0', '1', '2', '3', '4'],
                [[r'\(y=3x-2\)', '−2', '1', '4', '7', '10'], [r'\(y=x+4\)', '4', '5', '6', '7', '8']])
    par(K(AV, 1, p('Mira har gjort en värdetabell för båda ekvationerna i systemet. Vilken lösning har systemet?')
          + SY('y=3x-2', 'y=x+4') + tb,
          [li(r'Lösningen är det \(x\) där båda ekvationerna ger samma \(y\)', p(r'För \(x=3\) ger båda raderna \(y=7\).')),
           li(r'Kontroll med \(x=3\)', mt(r'3\cdot3-2=7,\qquad 3+4=7'))],
          r'\(x=3\) och \(y=7\)', 'Leta efter kolumnen där de två raderna har samma värde.', [3, 7]), [3, 7])

    f = gr([(L(8, 100), BLA, 0, 25), (L(12, 40), ROD, 0, 25)], 0, 25, 0, 400, r_(0, 25, 5), r_(0, 400, 50),
           'Taxikostnad för bolag A och B', texter=[(23, 250, 'A', BLA), (20.5, 335, 'B', ROD)], xl='km', yl='kr', H=320)
    K(TO, 1, p('Graferna visar vad en taxiresa kostar hos två bolag, A och B. Hur lång är en resa som kostar lika mycket hos båda bolagen?') + f,
      [li(r'Lika kostnad där graferna skär varandra: läs av \(x\)-koordinaten', p('Graferna skär varandra vid 15 km och 220 kr.')),
       li(r'Kontroll med graferna \(y=100+8x\) och \(y=40+12x\)', mt(r'100+8\cdot15=220,\qquad 40+12\cdot15=220'))],
      'En resa på 15 km kostar lika mycket hos båda bolagen.', 'Var har graferna samma höjd? Läs av på x-axeln.', 15,
      enhet='km', formaga=('begrepp', 'modellering'))

    f = gr([(L(1, 1), BLA, -1, 7), (L(-1, 7), ROD, -1, 7), (L(2, -5), GRON, -1, 7)], -1, 7, -3, 9, r_(-1, 7, 1), r_(-3, 9, 1),
           'Tre linjer L₁, L₂ och L₃', texter=[(0.3, 2.3, 'L₁', BLA), (1.3, 7.6, 'L₂', ROD), (2.6, -1.5, 'L₃', GRON)], H=340)
    par(K(AV, 1, p(r'I koordinatsystemet finns tre linjer. Ett ekvationssystem består av \(L_1\) och \(L_2\). Läs av dess lösning.') + f,
          [li(r'Lösningen är skärningspunkten mellan \(L_1\) och \(L_2\). \(L_3\) ingår inte', p(r'\(L_1\) och \(L_2\) skär varandra i \((3,\ 4)\).')),
           li(r'Kontroll med \(L_1:\ y=x+1\) och \(L_2:\ y=-x+7\)', mt(r'3+1=4,\qquad -3+7=4'))],
          r'\(x=3\) och \(y=4\)', 'Titta bara på den blå och den röda linjen.', [3, 4]), [3, 4])

    f = gr([(L(0.5, 1), BLA, -1, 8), (L(0, 4), ROD, -1, 8)], -1, 8, -1, 6, r_(-1, 8, 1), r_(-1, 6, 1),
           'Linjerna y = 0,5x + 1 och y = 4', texter=[(5.0, 1.6, 'y = 0,5x + 1', BLA), (1.4, 4.5, 'y = 4', ROD)])
    K(TO, 1, p(r'Figuren visar linjerna \(y=0{,}5x+1\) och \(y=4\). Lös ekvationen \(0{,}5x+1=4\) med hjälp av figuren.') + f,
      [li(r'Ekvationen \(0{,}5x+1=4\) gäller där linjerna har samma \(y\)', p(r'Linjerna skär varandra i \((6,\ 4)\). Lösningen är \(x\)-koordinaten.')),
       li(r'Kontroll med \(x=6\)', mt(r'0{,}5\cdot6+1=4'))],
      r'\(x=6\)', 'Vänsterledet är den lutande linjen och högerledet linjen y = 4. Var möts de?', 6, formaga=('begrepp', 'procedur'))

    f = gr([(L(-1, 5), BLA, -1, 6), (L(1, -1), ROD, -1, 6)], -1, 6.5, -2, 6, r_(-1, 6, 1), r_(-2, 6, 1),
           'Linjerna x + y = 5 och x − y = 1', texter=[(2.0, 5.4, 'x + y = 5', BLA), (5.0, 2.6, 'x − y = 1', ROD)])
    par(K(AV, 1, p('Ekvationerna i systemet är ritade som linjer i figuren. Bestäm lösningen.') + SY('x+y=5', 'x-y=1') + f,
          [li(SK, p(r'Linjerna skär varandra i \((3,\ 2)\).')),
           li(r'Kontroll med \(x=3\) och \(y=2\)', mt(r'3+2=5,\qquad 3-2=1'))],
          r'\(x=3\) och \(y=2\)', 'Det spelar ingen roll hur ekvationerna är skrivna. Lösningen är skärningspunkten.', [3, 2]), [3, 2])

    f = gr([(L(2, -5), BLA, -1, 8), (L(-1, 10), ROD, -1, 8)], -1, 8, -4, 12, r_(-1, 8, 1), r_(-4, 12, 2),
           'Graferna till f och g', texter=[(7.4, 6.0, 'y = f(x)', BLA), (1.6, 10.4, 'y = g(x)', ROD)], H=320)
    K(TO, 1, p(r'Figuren visar graferna till två funktioner \(f\) och \(g\). För vilket \(x\) är \(f(x)=g(x)\)?') + f,
      [li(r'\(f(x)=g(x)\) där graferna skär varandra', p(r'Graferna skär varandra i \((5,\ 5)\), så \(x=5\).')),
       li(r'Kontroll med \(f(x)=2x-5\) och \(g(x)=-x+10\)', mt(r'f(5)=5,\qquad g(5)=5'))],
      r'\(x=5\)', 'Där graferna korsar varandra har funktionerna samma värde.', 5, formaga=('begrepp', 'procedur'))

    par(K(DIG, 1, p(r'Bestäm skärningspunkten mellan linjerna \(y=1{,}2x+0{,}4\) och \(y=-0{,}8x+5{,}4\).'),
          [li(r'Rita båda linjerna och använd kommandot \(\text{Skärning}(f,\ g)\)', p(r'GeoGebra ger punkten \(A=(2{,}5;\ 3{,}4)\).')),
           li(r'Kontroll med \(x=2{,}5\)', mt(r'1{,}2\cdot2{,}5+0{,}4=3{,}4,\qquad -0{,}8\cdot2{,}5+5{,}4=3{,}4'))],
          r'Skärningspunkten är \((2{,}5;\ 3{,}4)\).', 'Skriv in båda ekvationerna och låt programmet hitta skärningen.', [2.5, 3.4],
          mr=True, gg=True, formaga=('procedur',)), [2.5, 3.4])

    # ================================================================== nivå 2
    f = gr([(L(1, 0.5), BLA, -1, 4), (L(-1, 3.5), ROD, -1, 4)], -1, 4.5, -1, 4, r_(-1, 4, 0.5), r_(-1, 4, 0.5),
           'Linjerna y = x + 0,5 och y = −x + 3,5 i ett rutnät med steget 0,5', W=420, H=360)
    par(K(AV, 2, p(r'Linjerna \(y=x+0{,}5\) och \(y=-x+3{,}5\) är ritade i figuren. Läs av skärningspunkten.') + f,
          [li(SK, p(r'Varje ruta är 0,5 bred. Linjerna skär varandra i \((1{,}5;\ 2)\).')),
           li(r'Kontroll med \(x=1{,}5\)', mt(r'1{,}5+0{,}5=2,\qquad -1{,}5+3{,}5=2'))],
          r'\(x=1{,}5\) och \(y=2\)', 'Titta noga på talen vid axlarna. Varje ruta är inte 1.', [1.5, 2]), [1.5, 2])

    f = gr([(L(4, 0), BLA, 0, 5), (L(-2, 12), ROD, 0, 5)], 0, 5, 0, 14, r_(0, 5, 1), r_(0, 14, 2),
           'Avståndet från skolan för Anna och Bo', texter=[(1.6, 9.6, 'Anna', BLA), (4.0, 6.2, 'Bo', ROD)], xl='t (h)', yl='s (km)', H=320)
    par(K(TO, 2, p('Anna går från skolan mot Bos hus. Samtidigt går Bo från sitt hus mot skolan. Graferna visar hur långt från skolan de är. '
                   'När möts de, och hur långt från skolan är de då?') + f,
          [li(r'De möts där graferna skär varandra: samma tid \(t\) och samma avstånd \(s\)', p(r'Graferna skär varandra i \((2,\ 8)\).')),
           li(r'Kontroll med graferna \(s=4t\) och \(s=12-2t\)', mt(r'4\cdot2=8,\qquad 12-2\cdot2=8'))],
          'De möts efter 2 h, 8 km från skolan.', 'Att mötas betyder att vara på samma ställe vid samma tid.', [2, 8],
          formaga=('modellering', 'begrepp')), [2, 8], ('t (h)', 's (km)'))

    r = r'Skärningspunktens \(x\)-koordinat'
    K(TO, 2, p(r'Erik ska lösa ekvationen \(3x-2=x+4\) grafiskt. Han ritar linjerna \(y=3x-2\) och \(y=x+4\). Vad ska han läsa av?'),
      [li(r'Ekvationen \(3x-2=x+4\) gäller där linjerna har samma \(y\)', p(r'Det är i skärningspunkten \((3,\ 7)\).')),
       li(r'Ekvationens obekanta är \(x\)', p(r'Lösningen är skärningspunktens \(x\)-koordinat, \(x=3\).') + mt(r'3\cdot3-2=7=3+4'))],
      r, 'Vilken bokstav är den obekanta i ekvationen?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'Skärningspunktens \(y\)-koordinat', r'\(y=7\) är värdet som båda leden får. Ekvationen frågar efter \(x\).'),
           (r'Där \(y=3x-2\) skär \(x\)-axeln', r'Den punkten löser \(3x-2=0\), inte ekvationen i uppgiften.'),
           (r, None),
           (r'Där linjerna skär \(y\)-axeln', r'Där är \(x=0\), och linjerna har olika \(y\).')])

    f = gr([(L(-2, -5), BLA, -5, 2), (L(1, 1), ROD, -5, 2)], -5, 2, -5, 4, r_(-5, 2, 1), r_(-5, 4, 1),
           'Linjerna y = −2x − 5 och y = x + 1', texter=[(-2.6, 3.4, 'y = −2x − 5', BLA), (1.0, -1.6, 'y = x + 1', ROD)])
    par(K(AV, 2, p('Lös ekvationssystemet grafiskt med hjälp av figuren.') + SY('y=-2x-5', 'y=x+1') + f,
          [li(SK, p(r'Linjerna skär varandra i \((-2,\ -1)\).')),
           li(r'Kontroll med \(x=-2\)', mt(r'-2\cdot(-2)-5=-1,\qquad -2+1=-1'))],
          r'\(x=-2\) och \(y=-1\)', 'Båda koordinaterna är negativa. Räkna rutorna från origo.', [-2, -1]), [-2, -1])

    K(DIG, 2, p('Laddstation A tar 15 kr i startavgift och 3,20 kr per kWh. Laddstation B tar ingen startavgift men 3,80 kr per kWh. '
                'Vid hur många kWh kostar laddningen lika mycket?'),
      [li(r'Kostnaderna: \(y=15+3{,}2x\) och \(y=3{,}8x\)', p(r'Rita båda linjerna och använd \(\text{Skärning}\). GeoGebra ger \((25,\ 95)\).')),
       li(r'Kontroll med \(x=25\)', mt(r'15+3{,}2\cdot25=95,\qquad 3{,}8\cdot25=95'))],
      'Laddningen kostar lika mycket vid 25 kWh.', 'Skriv kostnaden för varje station som en linje och sök skärningen.', 25,
      enhet='kWh', mr=True, gg=True, formaga=('modellering', 'procedur'))

    UT(TO, 2, p(r'Två linjer skär varandra där \(x=2\). Den ena linjen är \(y=4x-2\) och den andra går genom origo. Bestäm ekvationen för linjen genom origo.'),
       [li(r'Skärningspunkten ligger på \(y=4x-2\)', mt(r'y=4\cdot2-2=6\quad\Rightarrow\quad(2,\ 6)')),
        li(r'Linjen genom origo har formen \(y=kx\)', mt(r'6=k\cdot2\quad\Rightarrow\quad k=3'))],
       r'\(y=3x\)', 'Bestäm först skärningspunktens y-koordinat. En linje genom origo har m = 0.',
       formaga=('begrepp', 'problemlösning'), svar='y=3x')

    f = gr([(L(-0.5, 1), BLA, -1, 6), (L(3, -13), ROD, -1, 6)], -1, 6, -5, 3, r_(-1, 6, 1), r_(-5, 3, 1),
           'Linjerna x + 2y = 2 och 3x − y = 13', texter=[(0.9, 2.2, 'x + 2y = 2', BLA), (3.9, 2.4, '3x − y = 13', ROD)])
    par(K(AV, 2, p('Linjerna i figuren hör till ekvationssystemet. Läs av lösningen och kontrollera den genom insättning.') + SY('x+2y=2', '3x-y=13') + f,
          [li(SK, p(r'Linjerna skär varandra i \((4,\ -1)\).')),
           li(r'Kontroll: sätt in \(x=4\) och \(y=-1\) i båda ekvationerna', mt(r'4+2\cdot(-1)=2,\qquad 3\cdot4-(-1)=13'))],
          r'\(x=4\) och \(y=-1\)', 'Läs av skärningspunkten. Sätt sedan in den i båda ekvationerna.', [4, -1]), [4, -1])

    f = gr([(lambda x: x * x, BLA, -3, 3), (L(1, 2), ROD, -3, 3)], -3, 3, -1, 9, r_(-3, 3, 1), r_(-1, 9, 1),
           'Kurvan y = x² och linjen y = x + 2', texter=[(1.6, 7.6, 'y = x²', BLA), (-2.2, 1.0, 'y = x + 2', ROD)], H=320)
    K(TO, 2, p(r'Figuren visar kurvan \(y=x^2\) och linjen \(y=x+2\). Lös ekvationen \(x^2=x+2\) med hjälp av figuren.') + f,
      [li(r'\(x^2=x+2\) gäller där kurvan och linjen skär varandra', p(r'De skär varandra i \((-1,\ 1)\) och \((2,\ 4)\). Lösningarna är \(x\)-koordinaterna.')),
       li('Kontroll', mt(r'(-1)^2=1=-1+2,\qquad 2^2=4=2+2')),
       li('Alternativ med ' + PQ, mt(r'x^2-x-2=0\quad\Rightarrow\quad x=\frac12\pm\sqrt{\frac14+2}=\frac12\pm\frac32'))],
      r'\(x=-1\) och \(x=2\)', 'Kurvan och linjen skär varandra i två punkter. Läs av x i båda.', [-1, 2],
      mangd='x', formaga=('begrepp', 'procedur'))

    par(K(DIG, 2, p('Lös ekvationssystemet grafiskt.') + SY('3x+2y=12', '5x-4y=7'),
          [li(r'Skriv in båda ekvationerna och använd \(\text{Skärning}\)', p(r'GeoGebra ger skärningspunkten \((2{,}82;\ 1{,}77)\).')),
           li(r'Kontroll i \(3x+2y=12\)', mt(r'3\cdot2{,}82+2\cdot1{,}77=12{,}0')),
           li('Exakt värde', p(r'Additionsmetoden ger \(x=\frac{31}{11}\) och \(y=\frac{39}{22}\).'))],
          r'\(x\approx2{,}82\) och \(y\approx1{,}77\)', 'Ekvationerna kan skrivas in som de står. Skärningen går inte att läsa av exakt för hand.',
          [2.82, 1.77], mr=True, gg=True, formaga=('procedur',)), [2.82, 1.77], tol=0.01)

    f = gr([(L(2, 5), BLA, -4, 3), (lambda x: 1000 * (x + 1) + 3, ROD, -1.0045, -0.9955)], -4, 3, -2, 7, r_(-4, 3, 1), r_(-2, 7, 1),
           'Linjen x = −1, parallell med y-axeln, och linjen y = 2x + 5', texter=[(-2.1, 6.0, 'x = −1', ROD), (1.6, 5.2, 'y = 2x + 5', BLA)])
    par(K(AV, 2, p('Figuren visar linjerna i ekvationssystemet. Bestäm lösningen.') + SY('x=-1', 'y=2x+5') + f,
          [li(r'På linjen \(x=-1\) är \(x\) alltid \(-1\)', p(r'Den blå linjen korsar den i \((-1,\ 3)\).')),
           li(r'Kontroll: sätt in \(x=-1\) i \(y=2x+5\)', mt(r'2\cdot(-1)+5=3'))],
          r'\(x=-1\) och \(y=3\)', 'Linjen x = −1 är parallell med y-axeln. Var korsar den blå linjen den?', [-1, 3]), [-1, 3])

    # ================================================================== nivå 3
    f = gr([(L(1.5, 1), BLA, -1, 6), (L(-1, 5), ROD, -1, 6)], -1, 6, -1, 7, r_(-1, 6, 1), r_(-1, 7, 1),
           'Linjen L₁ genom (0, 1) och (2, 4) och linjen L₂ genom (0, 5) och (5, 0)',
           punkter=[(0, 1, '', 0, 0, 'start'), (2, 4, '', 0, 0, 'start'), (0, 5, '', 0, 0, 'start'), (5, 0, '', 0, 0, 'start')],
           texter=[(3.6, 5.4, 'L₁', BLA), (4.6, 1.4, 'L₂', ROD)], H=320)
    par(K(TO, 3, p('Bestäm ekvationerna för de två linjerna i figuren och beräkna sedan exakt var de skär varandra.') + f,
          [li(r'\(L_1\) genom \((0,\ 1)\) och \((2,\ 4)\): \(k=\dfrac{4-1}{2-0}=1{,}5\)', mt(r'L_1:\ y=1{,}5x+1')),
           li(r'\(L_2\) genom \((0,\ 5)\) och \((5,\ 0)\): \(k=\dfrac{0-5}{5-0}=-1\)', mt(r'L_2:\ y=-x+5')),
           li(r'Sätt \(y\)-uttrycken lika', mt(r'1{,}5x+1=-x+5\quad\Rightarrow\quad 2{,}5x=4\quad\Rightarrow\quad x=1{,}6')),
           li(r'Sätt in \(x=1{,}6\) i \(y=-x+5\)', mt(r'y=3{,}4'))],
          r'Linjerna skär varandra i \((1{,}6;\ 3{,}4)\).', 'Läs av två tydliga punkter på varje linje och bestäm k och m.', [1.6, 3.4],
          formaga=('procedur', 'problemlösning')), [1.6, 3.4])

    K(TO, 3, p(r'Bestäm \(a\) så att linjerna i ekvationssystemet aldrig skär varandra.') + SY('y=ax+2', '4x+2y=7'),
      [li(r'Skriv den andra ekvationen på formen \(y=kx+m\)', mt(r'2y=-4x+7\quad\Rightarrow\quad y=-2x+3{,}5')),
       li('Linjer som aldrig skär varandra är parallella och har samma k', p(r'Med \(a=-2\) har båda linjerna \(k=-2\). De har olika \(m\) (2 och 3,5), så de är inte samma linje.'))],
      r'\(a=-2\)', 'Lös ut y ur den andra ekvationen. Vad gäller för k hos parallella linjer?', -2, formaga=('begrepp', 'problemlösning'))

    nb = ' '
    par(K(DIG, 3, p(f'Ort A har 12{nb}400 invånare och ökar med 150 invånare per år. Ort B har 15{nb}100 invånare och minskar med 120 invånare per år. '
                    'Efter hur många år har orterna lika många invånare, och hur många invånare har de då?'),
          [li(r'Modeller: \(y=12\,400+150x\) och \(y=15\,100-120x\)', p(r'Rita båda linjerna och använd \(\text{Skärning}\). GeoGebra ger \((10;\ 13\,900)\).')),
           li(r'Kontroll med \(x=10\)', mt(r'12\,400+150\cdot10=13\,900,\qquad 15\,100-120\cdot10=13\,900'))],
          r'Efter 10 år har båda orterna 13 900 invånare.', 'Skriv invånarantalet i varje ort som en linjär modell och sök skärningen.',
          [10, 13900], mr=True, gg=True, formaga=('modellering', 'procedur')), [10, 13900], ('tid (år)', 'invånare'))

    f = gr([(L(1, 1), BLA, -1, 5), (L(-1, 5), ROD, -1, 5)], -1, 5, -1, 6, r_(-1, 5, 1), r_(-1, 6, 1),
           'Triangeln mellan y-axeln och linjerna y = x + 1 och y = −x + 5', fyll=[(0, 1), (2, 3), (0, 5)],
           texter=[(4.2, 3.3, 'y = x + 1', BLA), (2.6, 0.5, 'y = −x + 5', ROD)])
    K(TO, 3, p(r'Triangeln i figuren begränsas av \(y\)-axeln och linjerna \(y=x+1\) och \(y=-x+5\). Hur stor area har triangeln?') + f,
      [li(r'Hörnet till höger är skärningspunkten: \(x+1=-x+5\)', mt(r'2x=4\quad\Rightarrow\quad x=2,\qquad y=3')),
       li(r'Basen ligger på \(y\)-axeln, mellan \(y=1\) och \(y=5\)', mt(r'b=5-1=4')),
       li(r'Höjden är avståndet från \(y\)-axeln till hörnet, och \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\frac{4\cdot2}{2}=4'))],
      'Triangeln har arean 4 areaenheter.', 'Använd sidan längs y-axeln som bas. Höjden är skärningspunktens x-koordinat.', 4,
      formaga=('problemlösning', 'procedur'))

    f = gr([(lambda x: x * x - 3, BLA, -4, 5), (L(2, 5), ROD, -4, 5)], -4, 5, -4, 14, r_(-4, 5, 1), r_(-4, 14, 2),
           'Kurvan y = x² − 3 och linjen y = 2x + 5', texter=[(-2.0, 9.5, 'y = x² − 3', BLA), (2.2, 12.6, 'y = 2x + 5', ROD)], H=340)
    K(TO, 3, p(r'Lös ekvationssystemet grafiskt. Ange lösningarnas \(x\)-värden.') + SY('y=x^2-3', 'y=2x+5') + f,
      [li(r'Lösningarna är skärningspunkterna mellan kurvan och linjen', p(r'De skär varandra i \((-2,\ 1)\) och \((4,\ 13)\).')),
       li('Kontroll', mt(r'(-2)^2-3=1=2\cdot(-2)+5,\qquad 4^2-3=13=2\cdot4+5')),
       li('Alternativ med ' + PQ, mt(r'x^2-3=2x+5\quad\Rightarrow\quad x^2-2x-8=0\quad\Rightarrow\quad x=1\pm\sqrt{1+8}=1\pm3'))],
      r'\(x=-2\) och \(x=4\). Lösningarna är \((-2,\ 1)\) och \((4,\ 13)\).', 'Systemet har två lösningar, en för varje skärningspunkt.',
      [-2, 4], mangd='x', formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 4
    K(DIG, 4, p(r'Linjerna \(y=x+2\), \(y=-2x+8\) och \(y=0{,}5x-1\) bildar en triangel. Bestäm triangelns area.'),
      [li(r'Hörnen är linjernas skärningspunkter, till exempel \(x+2=-2x+8\)', p(r'Med \(\text{Skärning}\) parvis får man \(A=(2,\ 4)\), \(B=(-6,\ -4)\) och \(C=(3{,}6;\ 0{,}8)\).')),
       li(r'Kontroll av \(B\): \(x+2=0{,}5x-1\)', mt(r'0{,}5x=-3\quad\Rightarrow\quad x=-6,\qquad y=-4')),
       li(r'Rita triangeln med \(\text{Polygon}(A,\ B,\ C)\)', p('GeoGebra visar arean 19,2.'))],
      'Triangeln har arean 19,2 areaenheter.', 'Hörnen är punkterna där två av linjerna skär varandra. Det finns tre sådana punkter.',
      19.2, mr=True, gg=True, formaga=('problemlösning', 'procedur'))

    f = gr([(L(20, 400), BLA, 0, 16), (L(45, 150), ROD, 0, 16), (L(0, 650), GRON, 0, 16)], 0, 16, 0, 1000, r_(0, 16, 2), r_(0, 1000, 100),
           'Månadskostnad för gymkort A, B och C', texter=[(3.0, 540, 'A', BLA), (14, 900, 'B', ROD), (2.5, 690, 'C', GRON)],
           xl='besök', yl='kr', H=360, ml=52)
    K(TO, 4, p('Ett gym har tre kort. A kostar 400 kr i månaden och 20 kr per besök. B kostar 150 kr i månaden och 45 kr per besök. '
               'C kostar 650 kr i månaden utan avgift per besök. Hur många besök i månaden måste man minst göra för att C ska vara billigast?') + f,
      [li(r'Kostnader: \(A=400+20x\), \(B=150+45x\), \(C=650\)', p('C är billigast där dess linje ligger under båda de andra.')),
       li(r'C under B: \(150+45x>650\)', mt(r'45x>500\quad\Rightarrow\quad x>11{,}1')),
       li(r'C under A: \(400+20x>650\)', mt(r'20x>250\quad\Rightarrow\quad x>12{,}5')),
       li('Båda villkoren gäller från 13 besök', mt(r'x=13:\quad A=660,\quad B=735,\quad C=650'))],
      'C är billigast från 13 besök i månaden.', 'C måste vara billigare än både A och B. Vilken linje skär C sist?', 13,
      formaga=('modellering', 'problemlösning'))

    K(TO, 4, p(r'Bestäm \(m\) så att linjen \(y=2x+m\) och kurvan \(y=x^2\) har exakt en gemensam punkt.'),
      [li(r'Gemensamma punkter: \(x^2=2x+m\)', mt(r'x^2-2x-m=0')),
       li(PQ, mt(r'x=1\pm\sqrt{1+m}')),
       li('Exakt en lösning när talet under rottecknet är 0', mt(r'1+m=0\quad\Rightarrow\quad m=-1')),
       li('Kontroll', mt(r'x^2-2x+1=(x-1)^2=0,\qquad\text{punkten }(1,\ 1)') + p('Linjen tangerar kurvan.'))],
      r'\(m=-1\)', 'Sätt uttrycken lika. Hur många lösningar har en andragradsekvation när rottecknet blir 0?', -1,
      formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 5
    par(K(TO, 5, p(r'Linjen \(y=kx\), där \(k>0\), tangerar kurvan \(y=x^2+4\). Bestäm \(k\) och tangeringspunkten.'),
          [li(r'Gemensamma punkter: \(x^2+4=kx\)', mt(r'x^2-kx+4=0')),
           li(PQ + '. Exakt en lösning när talet under rottecknet är 0', mt(r'\left(\frac k2\right)^2-4=0\quad\Rightarrow\quad k=\pm4')),
           li(r'\(k>0\) ger \(k=4\) och \(x=\dfrac k2\)', mt(r'x=2,\qquad y=4\cdot2=8')),
           li('Kontroll', mt(r'2^2+4=8'))],
          r'\(k=4\) och tangeringspunkten är \((2,\ 8)\).', 'Tangering betyder exakt en gemensam punkt.', [4, 2, 8],
          formaga=('problemlösning', 'resonemang')), [4, 2, 8], ('k', 'x', 'y'))

    K(TO, 5, p(r'Linjerna \(y=ax+1\) och \(y=-x+7\) bildar tillsammans med \(y\)-axeln en triangel med arean 9. Bestäm alla möjliga värden på \(a\).'),
      [li(r'Basen ligger på \(y\)-axeln mellan \(y=1\) och \(y=7\)', mt(r'b=7-1=6')),
       li(r'Höjden är \(|x|\) för skärningspunkten: \(\dfrac{6\cdot|x|}{2}=9\)', mt(r'|x|=3\quad\Rightarrow\quad x=3\ \text{eller}\ x=-3')),
       li(r'Skärningspunkten: \(ax+1=-x+7\)', mt(r'x=\frac{6}{a+1}')),
       li(r'Lös \(\dfrac{6}{a+1}=\pm3\)', mt(r'a+1=2\ \Rightarrow\ a=1,\qquad a+1=-2\ \Rightarrow\ a=-3')),
       li('Kontroll', p(r'\(a=1\): \(x+1=-x+7\) ger \(x=3\). \(a=-3\): \(-3x+1=-x+7\) ger \(x=-3\).'))],
      r'\(a=-3\) och \(a=1\)', 'Sidan längs y-axeln är basen. Skärningspunkten kan ligga på båda sidor om y-axeln.', [-3, 1],
      mangd='a', formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
