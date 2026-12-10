r"""Påfyllnad Ma2 avståndsformeln och mittpunktsformeln (10 december 2026), omgång 41 i den löpande Ma2-påfyllnaden.

Området hade 58 kort. Här läggs 32 handskrivna, självrättande kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2): mittpunkter och avstånd (även parallella med axlarna och med decimaler), rätt formel som
flerval, sammanhang (scouter, simtur, fotbollsplan, karta i skala), omkrets, närmaste punkt, ändpunkt ur mittpunkt,
cirkelns medelpunkt och radie ur en diameter, likbent och rätvinklig triangel, punkt på en cirkel, rektangelns
diagonal, okänd koordinat, parallellogrammets fjärde hörn, punkt på y-axeln lika långt från två punkter, mittpunkt
av mittpunkt, kvadratens area ur en diagonal, punkt på en linje lika långt från två punkter, triangelns area,
punkter på x-axeln på givet avstånd och en cirkel med medelpunkten på y-axeln. Inga svar upprepar ett annat kort
i området. Logg: agent/MA2_AVSTAND_MITTPUNKT_2026-12-10.md.

  python tools/bygg-ma2-avstand-mittpunkt-2026-12-10.py [--skriv]
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('avstandsformeln_mittpunktsformeln', 3, K2ABC, 'ma2 avstånd mittpunkt 2026-12-10')
K = G.K
AF, MF = 'Avståndsformeln och kombinerade problem', 'Mittpunktsformeln'
AV = r'Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)'
MP = r'Mittpunktsformeln: \(M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)'
XY = ['x-koordinat', 'y-koordinat']


def fig(pkt, x0, x1, y0, y1, label, seg=(), xt=None, yt=None, W=380, H=300):
    """Koordinatsystem med namngivna punkter och heldragna sträckor. pkt: (x, y, namn, dx, dy, anchor)."""
    xt = xt if xt is not None else range(math.ceil(x0), math.floor(x1) + 1)
    yt = yt if yt is not None else range(math.ceil(y0), math.floor(y1) + 1)
    kurvor = []
    for a, b, c, d in seg:
        if a == c:  # lodrät sträcka: brant funktion över ett smalt intervall (som omgång 35)
            e = 0.0045
            kurvor.append((lambda x, a=a, b=b, d=d, e=e: b + (d - b) * (x - (a - e)) / (2 * e), BLA, a - e, a + e))
        else:
            kurvor.append((lambda x, a=a, b=b, c=c, d=d: b + (d - b) * (x - a) / (c - a), BLA, min(a, c), max(a, c)))
    s = gr(kurvor, x0, x1, y0, y1, xt, yt, label, punkter=pkt, W=W, H=H)
    # Talet −1 på x-axeln hamnar på y-axelns tal vid origo: ta bort det (och dess vita ruta), rutnätet står kvar.
    m = re.search(r'<text x="([\d.]+)" y="[\d.]+"[^>]*text-anchor="middle"[^>]*>−1</text>', s)
    if m and x0 < 0 and y0 < 0:
        s = s.replace(m.group(0), '')
        s = re.sub(rf'<rect x="{float(m.group(1)) - 10:.1f}" y="[\d.]+" width="20.0" height="16" fill="#fff"/>', '', s, count=1)
    return s


def d2(a, b):
    return (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2


def bygg():
    # ================================================================== nivå 1
    f = fig([(3, -4, 'A', 8, 14, 'start'), (9, 2, 'B', -8, -8, 'end')], -1.5, 11.5, -6.5, 4.5,
            'Koordinatsystem med punkterna A i (3, −4) och B i (9, 2) och sträckan AB', seg=[(3, -4, 9, 2)])
    q = K(MF, 1, p(r'Punkterna är \(A=(3,\ -4)\) och \(B=(9,\ 2)\).') + f + p('Bestäm mittpunkten på sträckan \\(AB\\).'),
          [li(MP, p('Mittpunkten har medelvärdet av x-koordinaterna och medelvärdet av y-koordinaterna.')),
           li(r'Sätt in \(A=(3,\ -4)\) och \(B=(9,\ 2)\)', mt(r'x=\frac{3+9}{2}=6,\qquad y=\frac{-4+2}{2}=-1'))],
          r'Mittpunkten är \((6,\ -1)\).', 'Ta medelvärdet av x-koordinaterna och av y-koordinaterna.', [6, -1], mr=False)
    ordnad(q, [6, -1], XY)

    f = fig([(-5, -3, 'A', 8, 5, 'start'), (-5, 6, 'B', 8, 5, 'start')], -7.5, 2.5, -4.5, 7.5,
            'Koordinatsystem med punkterna A i (−5, −3) och B i (−5, 6) på en linje parallell med y-axeln', seg=[(-5, -3, -5, 6)])
    K(AF, 1, p(r'Punkterna är \(A=(-5,\ -3)\) och \(B=(-5,\ 6)\).') + f + p('Bestäm avståndet \\(AB\\).'),
      [li(r'Samma \(x\)-koordinat: sträckan är parallell med \(y\)-axeln', p('Då är avståndet skillnaden mellan y-koordinaterna.')),
       li(r'Avståndet \(d=|y_2-y_1|\)', mt(r'd=6-(-3)=9')),
       li(AV, p('Avståndsformeln ger samma sak:'), mt(r'd=\sqrt{0^2+9^2}=9'))],
      'Avståndet är 9 längdenheter.', 'Punkterna har samma x-koordinat. Räkna rutorna mellan dem.', 9, mr=False)

    K(AF, 1, p(r'Bestäm avståndet från origo till punkten \(P=(-20,\ 21)\).'),
      [li(AV, p(r'Origo är \((0,\ 0)\).')),
       li(r'Sätt in \((0,\ 0)\) och \((-20,\ 21)\)', mt(r'd=\sqrt{(-20-0)^2+(21-0)^2}=\sqrt{400+441}=\sqrt{841}=29'))],
      'Avståndet är 29 längdenheter.', 'Origo är punkten (0, 0). Kvadrera båda koordinaterna.', 29, mr=True)

    r = r'\(\dfrac{2+10}{2}\)'
    K(MF, 1, p(r'Punkterna är \(A=(2,\ 7)\) och \(B=(10,\ 3)\).') + p('Vilket uttryck ger \\(x\\)-koordinaten för mittpunkten på sträckan \\(AB\\)?'),
      [li(MP, p('x-koordinaten är medelvärdet av x-koordinaterna.')),
       li(r'Sätt in \(x_1=2\) och \(x_2=10\)', mt(r'\frac{2+10}{2}=6'))],
      r'\(\dfrac{2+10}{2}\) ger x-koordinaten, som är 6.', 'Mittpunkten ligger mitt emellan. Hur räknar man ut ett medelvärde?', r,
      fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(\dfrac{10-2}{2}\)', 'Det är halva avståndet i x-led, 4. Mittpunkten ligger 4 steg från A, vid 2 + 4.'),
           (r, None),
           (r'\(2+10\)', 'Summan måste delas med 2 för att ge medelvärdet.'),
           (r'\(\dfrac{7+3}{2}\)', 'Det är medelvärdet av y-koordinaterna, som ger mittpunktens y-koordinat.')])

    r = r'\(\sqrt{(4-1)^2+(6-2)^2}\)'
    K(AF, 1, p(r'Punkterna är \(A=(1,\ 2)\) och \(B=(4,\ 6)\).') + p('Vilken beräkning ger avståndet \\(AB\\)?'),
      [li(AV, p('Kvadrera skillnaderna i x-led och y-led, addera och dra roten ur.')),
       li(r'Sätt in punkterna', mt(r'\sqrt{(4-1)^2+(6-2)^2}=\sqrt{9+16}=\sqrt{25}=5'))],
      r'Rätt beräkning är \(\sqrt{(4-1)^2+(6-2)^2}\).', 'Avståndsformeln bygger på Pythagoras sats.', r, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=[(r'\((4-1)+(6-2)\)', 'Det är vägen längs rutnätet, 3 + 4 = 7. Det raka avståndet är kortare.'),
           (r'\(\sqrt{(4-1)+(6-2)}\)', 'Skillnaderna måste kvadreras innan de adderas.'),
           (r, None),
           (r'\(\sqrt{(4+1)^2+(6+2)^2}\)', 'Man ska subtrahera koordinaterna, inte addera dem.')])

    q = K(MF, 1, p(r'Två scouter står på en karta i punkterna \((-6,\ 3)\) och \((4,\ -5)\). De ska mötas mitt emellan sig.')
          + p('Bestäm koordinaterna för mötesplatsen.'),
          [li(MP, p('Mötesplatsen är mittpunkten på sträckan mellan scouterna.')),
           li(r'Sätt in \((-6,\ 3)\) och \((4,\ -5)\)', mt(r'x=\frac{-6+4}{2}=-1,\qquad y=\frac{3+(-5)}{2}=-1'))],
          r'Mötesplatsen är \((-1,\ -1)\).', 'Mitt emellan = mittpunkten. Ta medelvärdena.', [-1, -1], mr=False, formaga=('procedur', 'modellering'))
    ordnad(q, [-1, -1], XY)

    K(AF, 1, p(r'Lisa simmar rakt över en sjö från punkten \((2,\ 3)\) till punkten \((26,\ 13)\). Enheten är meter.')
      + p('Hur långt simmar hon?'),
      [li(AV, p('Sträckan är det raka avståndet mellan punkterna.')),
       li(r'Sätt in \((2,\ 3)\) och \((26,\ 13)\)', mt(r'd=\sqrt{(26-2)^2+(13-3)^2}=\sqrt{24^2+10^2}=\sqrt{576+100}=\sqrt{676}=26'))],
      'Lisa simmar 26 m.', 'Räkna skillnaden i x-led och i y-led först.', 26, mr=True, enhet='m', formaga=('procedur', 'modellering'))

    f = fig([(-3, 5, 'A', 8, 5, 'start'), (-3, -9, 'B', 8, 5, 'start')], -6.5, 2.5, -10.5, 7.5,
            'Koordinatsystem med punkterna A i (−3, 5) och B i (−3, −9) på en linje parallell med y-axeln',
            seg=[(-3, 5, -3, -9)], yt=range(-10, 8, 2))
    q = K(MF, 1, p(r'Punkterna är \(A=(-3,\ 5)\) och \(B=(-3,\ -9)\).') + f + p('Bestäm mittpunkten på sträckan \\(AB\\).'),
          [li(MP, p('Båda punkterna har x-koordinaten −3, så mittpunkten har det också.')),
           li(r'Medelvärdet av \(y\)-koordinaterna', mt(r'y=\frac{5+(-9)}{2}=\frac{-4}{2}=-2'))],
          r'Mittpunkten är \((-3,\ -2)\).', 'Vilken x-koordinat har punkterna? Ta medelvärdet av y-koordinaterna.', [-3, -2], mr=False)
    ordnad(q, [-3, -2], XY)

    f = fig([(-2, -1, 'A', -8, 16, 'end'), (4, 3, 'B', 8, -6, 'start')], -4.5, 6.5, -3.5, 5.5,
            'Koordinatsystem med punkterna A och B och sträckan mellan dem. A ligger i (−2, −1) och B i (4, 3).', seg=[(-2, -1, 4, 3)])
    K(AF, 1, p('Punkterna \\(A\\) och \\(B\\) finns i koordinatsystemet.') + f + p('Bestäm avståndet \\(AB\\).'),
      [li('Läs av koordinaterna', p(r'\(A=(-2,\ -1)\) och \(B=(4,\ 3)\).')),
       li(AV, mt(r'd=\sqrt{(4-(-2))^2+(3-(-1))^2}=\sqrt{6^2+4^2}=\sqrt{52}\approx7{,}21'))],
      'Avståndet är \\(\\sqrt{52}\\approx7{,}21\\) längdenheter.', 'Läs av punkterna. Hur långt är det i x-led och i y-led?',
      7.21, tol=0.01, mr=True)

    q = K(MF, 1, p(r'Bestäm mittpunkten på sträckan mellan \(A=(1,\ 4)\) och \(B=(6,\ -3)\).'),
          [li(MP, mt(r'x=\frac{1+6}{2}=\frac{7}{2}=3{,}5,\qquad y=\frac{4+(-3)}{2}=\frac{1}{2}=0{,}5')),
           li('Mittpunkten behöver inte ligga på ett rutkryss', p('Koordinaterna blir decimaltal när summan är udda.'))],
          'Mittpunkten har x-koordinaten 3,5 och y-koordinaten 0,5.', 'Ta medelvärdena. Det kan bli decimaltal.', [3.5, 0.5], mr=False)
    ordnad(q, [3.5, 0.5], XY)

    K(AF, 1, p(r'Bestäm avståndet mellan \(A=(-7,\ -2)\) och \(B=(5,\ -2)\).'),
      [li(r'Samma \(y\)-koordinat: avståndet är \(|x_2-x_1|\)', mt(r'd=5-(-7)=12')),
       li(AV, mt(r'd=\sqrt{12^2+0^2}=12'))],
      'Avståndet är 12 längdenheter.', 'Punkterna har samma y-koordinat.', 12, mr=False)

    f = fig([(0, 0, 'O', -6, 16, 'end'), (100, 64, 'H', -8, -8, 'end')], -12, 118, -10, 78,
            'En fotbollsplan som en rektangel med hörnen (0, 0) och (100, 64) och en diagonal',
            seg=[(0, 0, 100, 0), (100, 0, 100, 64), (100, 64, 0, 64), (0, 64, 0, 0), (0, 0, 100, 64)],
            xt=range(0, 111, 20), yt=range(0, 71, 20), W=420, H=300)
    q = K(MF, 1, p('En fotbollsplan ritas i ett koordinatsystem med enheten meter. Två motstående hörn ligger i '
                   '\\((0,\\ 0)\\) och \\((100,\\ 64)\\).') + f
          + p('Avsparken sker i planens mittpunkt. Bestäm mittpunktens koordinater.'),
          [li('Planens mittpunkt är mittpunkten på diagonalen', p('Diagonalen går från (0, 0) till (100, 64).')),
           li(MP, mt(r'x=\frac{0+100}{2}=50,\qquad y=\frac{0+64}{2}=32'))],
          r'Mittpunkten är \((50,\ 32)\).', 'Mitten av en rektangel är mitt på diagonalen.', [50, 32], mr=False,
          formaga=('procedur', 'modellering'))
    ordnad(q, [50, 32], XY)

    # ================================================================== nivå 2
    f = fig([(0, 0, 'A', -8, -8, 'end'), (5, 0, 'B', 8, -8, 'start'), (5, 12, 'C', 8, 5, 'start')], -2.5, 8.5, -1.5, 13.5,
            'Triangel med hörnen A i (0, 0), B i (5, 0) och C i (5, 12)', seg=[(0, 0, 5, 0), (5, 0, 5, 12), (5, 12, 0, 0)],
            yt=range(0, 14, 2))
    K(AF, 2, p(r'En triangel har hörnen \(A=(0,\ 0)\), \(B=(5,\ 0)\) och \(C=(5,\ 12)\).') + f + p('Bestäm triangelns omkrets.'),
      [li(r'Sidorna längs axlarnas riktningar: \(AB\) och \(BC\)', mt(r'AB=5,\qquad BC=12')),
       li(r'Sidan \(AC\) med avståndsformeln \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'AC=\sqrt{5^2+12^2}=\sqrt{169}=13')),
       li('Omkretsen är summan av sidorna', mt(r'5+12+13=30'))],
      'Omkretsen är 30 längdenheter.', 'Två sidor kan räknas med rutorna. Den sneda sidan behöver avståndsformeln.', 30, mr=False)

    r = r'\(P=(6,\ 3)\)'
    K(AF, 2, p('Vilken av punkterna ligger närmast origo?'),
      [li(r'Avståndet till origo: \(d=\sqrt{x^2+y^2}\)', p('Det räcker att jämföra \\(x^2+y^2\\), eftersom den största summan ger det största avståndet.')),
       li('Jämför punkterna', mt(r'P:\ 36+9=45,\quad Q:\ 4+49=53,\quad R:\ 25+25=50,\quad S:\ 49+0=49')),
       li(r'Minst för \(P\)', mt(r'\sqrt{45}\approx6{,}71'))],
      r'\(P=(6,\ 3)\) ligger närmast origo.', 'Räkna x² + y² för varje punkt och jämför.', r, fmt='text', mr=False,
      alt=[(r'\(S=(-7,\ 0)\)', 'S ligger 7 från origo, men P ligger bara √45 ≈ 6,71 bort.'),
           (r'\(R=(5,\ -5)\)', 'Båda koordinaterna är små, men 25 + 25 = 50 är mer än 36 + 9 = 45.'),
           (r, None),
           (r'\(Q=(-2,\ 7)\)', 'Q ligger √53 ≈ 7,28 från origo, längst bort av punkterna.')])

    f = fig([(-3, 6, 'A', 8, 5, 'start'), (1, 2, 'M', 8, 5, 'start')], -5.5, 7.5, -4.5, 8.5,
            'Koordinatsystem med punkten A i (−3, 6) och mittpunkten M i (1, 2)', seg=[(-3, 6, 1, 2)])
    q = K(MF, 2, p(r'Punkten \(M=(1,\ 2)\) är mittpunkt på sträckan \(AB\), där \(A=(-3,\ 6)\).') + f + p('Bestäm koordinaterna för \\(B\\).'),
          [li(r'Steget från \(A\) till \(M\)', mt(r'x:\ -3\to1\ (+4),\qquad y:\ 6\to2\ (-4)')),
           li(r'Lika stort steg från \(M\) till \(B\)', mt(r'B=(1+4,\ 2-4)=(5,\ -2)')),
           li(MP, p('Kontroll:'), mt(r'\frac{-3+5}{2}=1,\qquad \frac{6+(-2)}{2}=2'))],
          r'\(B=(5,\ -2)\).', 'Gå lika långt från M som från A till M.', [5, -2], mr=False)
    ordnad(q, [5, -2], XY)

    q = K(MF, 2, p(r'Sträckan mellan \(A=(-1,\ -4)\) och \(B=(7,\ 2)\) är en diameter i en cirkel.')
          + p('Bestäm cirkelns medelpunkt och radie.'),
          [li(r'Medelpunkten är mittpunkten på diametern med \(M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)',
              mt(r'M=\left(\frac{-1+7}{2},\ \frac{-4+2}{2}\right)=(3,\ -1)')),
           li(AV, mt(r'AB=\sqrt{8^2+6^2}=\sqrt{100}=10')),
           li('Radien är halva diametern', mt(r'r=\frac{10}{2}=5'))],
          r'Medelpunkten är \((3,\ -1)\) och radien är 5.', 'Medelpunkten ligger mitt på diametern.', [3, -1, 5], mr=False,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [3, -1, 5], ['x-koordinat', 'y-koordinat', 'radie'])

    f = fig([(-2, 0, 'A', -8, -8, 'end'), (4, 0, 'B', 8, -8, 'start'), (1, 5, 'C', 8, -4, 'start')], -3.5, 6.5, -1.5, 6.5,
            'Triangel med hörnen A i (−2, 0), B i (4, 0) och C i (1, 5)', seg=[(-2, 0, 4, 0), (4, 0, 1, 5), (1, 5, -2, 0)])
    q = K(AF, 2, p(r'En triangel har hörnen \(A=(-2,\ 0)\), \(B=(4,\ 0)\) och \(C=(1,\ 5)\).') + f
          + p('Visa att triangeln är likbent genom att bestämma längderna \\(AC\\) och \\(BC\\).'),
          [li(AV, mt(r'AC=\sqrt{(1-(-2))^2+(5-0)^2}=\sqrt{9+25}=\sqrt{34}\approx5{,}83')),
           li(r'Samma formel för \(BC\)', mt(r'BC=\sqrt{(1-4)^2+(5-0)^2}=\sqrt{9+25}=\sqrt{34}\approx5{,}83')),
           li('Två lika långa sidor', p('AC = BC, så triangeln är likbent.'))],
          r'\(AC=BC=\sqrt{34}\approx5{,}83\), så triangeln är likbent.', 'Räkna ut båda sidorna med avståndsformeln och jämför.',
          [5.83, 5.83], mr=True, formaga=('procedur', 'resonemang'))
    ordnad(q, [5.83, 5.83], ['AC', 'BC'], tol=0.01)

    K(AF, 2, p('På en karta motsvarar en ruta 50 m i verkligheten. En stig går rakt från rutan \\((2,\\ 1)\\) till rutan \\((10,\\ 7)\\).')
      + p('Hur lång är stigen i verkligheten?'),
      [li(AV, mt(r'd=\sqrt{(10-2)^2+(7-1)^2}=\sqrt{64+36}=10\ \text{rutor}')),
       li(r'Skala: \(1\) ruta \(=50\) m', mt(r'10\cdot50=500\ \text{m}'))],
      'Stigen är 500 m lång.', 'Räkna först avståndet i rutor och sedan i meter.', 500, mr=False, enhet='m',
      formaga=('procedur', 'modellering'))

    f = fig([(-4, -2, 'A', -8, 16, 'end'), (6, 4, 'B', 8, -4, 'start'), (6, 3, 'C', 8, 14, 'start')], -5.5, 8.5, -3.5, 6.5,
            'Koordinatsystem med sträckan AB från (−4, −2) till (6, 4) och punkten C i (6, 3)', seg=[(-4, -2, 6, 4)])
    K(AF, 2, p(r'Punkterna är \(A=(-4,\ -2)\), \(B=(6,\ 4)\) och \(C=(6,\ 3)\). \(M\) är mittpunkten på sträckan \(AB\).') + f
      + p('Bestäm avståndet från \\(M\\) till \\(C\\).'),
      [li(MP, mt(r'M=\left(\frac{-4+6}{2},\ \frac{-2+4}{2}\right)=(1,\ 1)')),
       li(AV, mt(r'MC=\sqrt{(6-1)^2+(3-1)^2}=\sqrt{25+4}=\sqrt{29}\approx5{,}39'))],
      'Avståndet är \\(\\sqrt{29}\\approx5{,}39\\) längdenheter.', 'Bestäm först M. Använd sedan avståndsformeln.', 5.39, tol=0.01, mr=True)

    K(AF, 2, p(r'En rektangel har hörnen \((-1,\ -2)\), \((7,\ -2)\), \((7,\ 3)\) och \((-1,\ 3)\).')
      + p('Bestäm längden av rektangelns diagonal.'),
      [li('Sidornas längder', mt(r'7-(-1)=8,\qquad 3-(-2)=5')),
       li(r'Diagonalen från \((-1,\ -2)\) till \((7,\ 3)\) med \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)',
          mt(r'd=\sqrt{8^2+5^2}=\sqrt{89}\approx9{,}43'))],
      'Diagonalen är \\(\\sqrt{89}\\approx9{,}43\\) längdenheter.', 'Diagonalen går mellan två motstående hörn.', 9.43, tol=0.01, mr=True)

    q = K(MF, 2, p(r'Sträckan \(AB\) har mittpunkten \(M=(2,\ 0)\) på \(x\)-axeln. Ändpunkten \(A\) är \((-5,\ 3)\).')
          + p('Bestäm koordinaterna för \\(B\\).'),
          [li(MP, mt(r'\frac{-5+x_B}{2}=2,\qquad \frac{3+y_B}{2}=0')),
           li(r'Lös ut \(x_B\) och \(y_B\)', al(r'-5+x_B=4\ \Rightarrow\ x_B=9', r'3+y_B=0\ \Rightarrow\ y_B=-3'))],
          r'\(B=(9,\ -3)\).', 'Sätt upp mittpunktsformeln med B okänd.', [9, -3], mr=False)
    ordnad(q, [9, -3], XY)

    r = r'\((4,\ 6)\)'
    K(AF, 2, p(r'En cirkel har medelpunkten \((1,\ 2)\) och radien 5.') + p('Vilken av punkterna ligger på cirkeln?'),
      [li(r'En punkt ligger på cirkeln om avståndet till medelpunkten är radien \(5\)',
          p('Använd avståndsformeln för varje punkt.')),
       li(AV, mt(r'(4,\ 6):\ \sqrt{3^2+4^2}=\sqrt{25}=5')),
       li('De andra punkterna', mt(r'(5,\ 6):\ \sqrt{32},\quad (3,\ 7):\ \sqrt{29},\quad (6,\ 3):\ \sqrt{26}'))],
      r'\((4,\ 6)\) ligger på cirkeln.', 'Vilken punkt ligger exakt 5 från medelpunkten?', r, fmt='text', mr=False,
      formaga=('begrepp', 'procedur'),
      alt=[(r'\((6,\ 3)\)', 'Avståndet är √(25 + 1) = √26 ≈ 5,1, lite för långt.'),
           (r'\((5,\ 6)\)', 'Avståndet är √(16 + 16) = √32 ≈ 5,7.'),
           (r, None),
           (r'\((3,\ 7)\)', 'Avståndet är √(4 + 25) = √29 ≈ 5,4.')])

    # ================================================================== nivå 3
    K(AF, 3, p(r'Avståndet mellan punkterna \((1,\ -2)\) och \((7,\ y)\) är 10, och \(y<0\).')
      + p('Bestäm \\(y\\).'),
      [li(AV, mt(r'\sqrt{(7-1)^2+(y-(-2))^2}=10')),
       li('Kvadrera båda leden', al(r'36+(y+2)^2=100', r'(y+2)^2=64')),
       li(r'\(y+2=8\) eller \(y+2=-8\)', mt(r'y=6\quad\text{eller}\quad y=-10')),
       li(r'Villkoret \(y<0\)', p('Bara y = −10 är negativt.'))],
      r'\(y=-10\).', 'Ställ upp avståndsformeln med y okänd och kvadrera.', -10, mr=False)

    f = fig([(1, 1, 'A', -8, 16, 'end'), (6, 2, 'B', 8, 14, 'start'), (9, 7, 'C', 8, -4, 'start')], -0.5, 10.5, -0.5, 8.5,
            'Tre hörn A i (1, 1), B i (6, 2) och C i (9, 7) i en parallellogram ABCD. Hörnet D saknas.',
            seg=[(1, 1, 6, 2), (6, 2, 9, 7)])
    q = K(MF, 3, p(r'Punkterna \(A=(1,\ 1)\), \(B=(6,\ 2)\) och \(C=(9,\ 7)\) är tre hörn i parallellogrammen \(ABCD\).') + f
          + p('Bestäm koordinaterna för hörnet \\(D\\).'),
          [li('Diagonalerna i en parallellogram delar varandra mitt itu', p('AC och BD har samma mittpunkt.')),
           li(r'Mittpunkten på \(AC\) med \(M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)', mt(r'M=\left(\frac{1+9}{2},\ \frac{1+7}{2}\right)=(5,\ 4)')),
           li(r'\(M\) är också mittpunkt på \(BD\)', al(r'\frac{6+x_D}{2}=5\ \Rightarrow\ x_D=4', r'\frac{2+y_D}{2}=4\ \Rightarrow\ y_D=6')),
           li('Kontroll med sidorna', p('Från B till C: +3 i x och +5 i y. Från A till D: +3 i x och +5 i y. AD är parallell med BC.'))],
          r'\(D=(4,\ 6)\).', 'Diagonalerna i en parallellogram har samma mittpunkt.', [4, 6], mr=False, formaga=('problemlösning', 'begrepp'))
    ordnad(q, [4, 6], XY)

    K(AF, 3, p(r'Punkten \(P\) ligger på \(y\)-axeln och är lika långt från \(A=(4,\ 1)\) som från \(B=(-2,\ 5)\).')
      + p('Bestäm \\(P\\):s \\(y\\)-koordinat.'),
      [li(r'\(P=(0,\ p)\) och \(PA=PB\)', p('Kvadrera avstånden, då försvinner rötterna.'),
          mt(r'(4-0)^2+(1-p)^2=(-2-0)^2+(5-p)^2')),
       li('Utveckla kvadraterna', al(r'16+1-2p+p^2=4+25-10p+p^2', r'17-2p=29-10p')),
       li(r'Lös ut \(p\)', al(r'8p=12', r'p=1{,}5')),
       li('Kontroll', mt(r'PA^2=16+0{,}25=16{,}25,\qquad PB^2=4+12{,}25=16{,}25'))],
      r'\(P\):s y-koordinat är 1,5.',
      'Kalla punkten (0, p) och sätt avstånden lika. Kvadrera båda leden.', 1.5, mr=False, formaga=('problemlösning',))

    r = r'Vid \(B\)'
    f = fig([(1, 1, 'A', -8, 16, 'end'), (5, 3, 'B', 8, 14, 'start'), (3, 7, 'C', 8, -4, 'start')], -0.5, 7.5, -0.5, 8.5,
            'Triangel med hörnen A i (1, 1), B i (5, 3) och C i (3, 7)', seg=[(1, 1, 5, 3), (5, 3, 3, 7), (3, 7, 1, 1)])
    K(AF, 3, p(r'En triangel har hörnen \(A=(1,\ 1)\), \(B=(5,\ 3)\) och \(C=(3,\ 7)\).') + f
      + p('Triangeln är rätvinklig. Vid vilket hörn är vinkeln rät?'),
      [li(r'Sidornas kvadrater med \(d^2=(x_2-x_1)^2+(y_2-y_1)^2\)', mt(r'AB^2=4^2+2^2=20,\quad BC^2=2^2+4^2=20,\quad AC^2=2^2+6^2=40')),
       li(r'Pythagoras sats: \(AB^2+BC^2=AC^2\)', mt(r'20+20=40')),
       li('Den räta vinkeln ligger mitt emot den längsta sidan', p('AC är hypotenusa, så vinkeln vid B är rät.'))],
      r'Vinkeln vid \(B\) är rät.', 'Räkna ut alla sidors kvadrater. Vilken sida är längst?', r, fmt='text', mr=False,
      formaga=('resonemang', 'procedur'),
      alt=[(r'Vid \(A\)', 'Då skulle BC vara längst, men BC² = 20 och AC² = 40.'),
           (r, None),
           (r'Vid \(C\)', 'Då skulle AB vara längst, men AB² = 20 är mindre än AC² = 40.'),
           ('Det går inte att avgöra utan att mäta vinklarna.', 'Sidornas längder räcker: om a² + b² = c² är vinkeln mitt emot c rät.')])

    q = K(MF, 3, p(r'Punkterna är \(A=(-4,\ 8)\) och \(B=(12,\ 0)\). \(M\) är mittpunkten på \(AB\), och \(N\) är mittpunkten på \(AM\).')
          + p('Bestäm koordinaterna för \\(N\\).'),
          [li(r'Mittpunkten \(M\) på \(AB\) med \(M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)',
              mt(r'M=\left(\frac{-4+12}{2},\ \frac{8+0}{2}\right)=(4,\ 4)')),
           li(r'Mittpunkten \(N\) på \(AM\)', mt(r'N=\left(\frac{-4+4}{2},\ \frac{8+4}{2}\right)=(0,\ 6)')),
           li('Kontroll', p('N ligger en fjärdedel av vägen från A till B: −4 + 16/4 = 0 och 8 − 8/4 = 6.'))],
          r'\(N=(0,\ 6)\).', 'Bestäm M först. N ligger mitt emellan A och M.', [0, 6], mr=False)
    ordnad(q, [0, 6], XY)

    # ================================================================== nivå 4
    K(AF, 4, p(r'I kvadraten \(ABCD\) är \(A=(1,\ 2)\) och \(C=(9,\ 6)\) motstående hörn.') + p('Bestäm kvadratens area.'),
      [li(r'Diagonalen \(AC\) med \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'AC=\sqrt{8^2+4^2}=\sqrt{80}')),
       li(r'Sidan \(s\): diagonalen är hypotenusa, så \(s^2+s^2=AC^2\)', al(r'2s^2=80', r's^2=40')),
       li(r'Arean är \(s^2\)', mt(r'A=40'))],
      'Kvadratens area är 40 areaenheter.', 'Diagonalen och två sidor bildar en rätvinklig triangel.', 40, mr=False,
      formaga=('problemlösning',))

    q = K(AF, 4, p(r'Punkten \(P\) ligger på linjen \(y=2x\) och är lika långt från \(A=(-1,\ 3)\) som från \(B=(5,\ -1)\).')
          + p('Bestäm koordinaterna för \\(P\\).'),
          [li(r'Punkter på linjen: \(P=(t,\ 2t)\). Sätt \(PA^2=PB^2\)', mt(r'(t+1)^2+(2t-3)^2=(t-5)^2+(2t+1)^2')),
           li('Utveckla båda leden', al(r't^2+2t+1+4t^2-12t+9=t^2-10t+25+4t^2+4t+1', r'5t^2-10t+10=5t^2-6t+26')),
           li(r'Lös ut \(t\)', al(r'-4t=16', r't=-4')),
           li(r'\(P=(t,\ 2t)\)', mt(r'P=(-4,\ -8)'), p('Kontroll: PA² = 9 + 121 = 130 och PB² = 81 + 49 = 130.'))],
          r'\(P=(-4,\ -8)\).', 'Skriv P som (t, 2t) och sätt de kvadrerade avstånden lika.', [-4, -8], mr=False,
          formaga=('problemlösning',))
    ordnad(q, [-4, -8], XY)

    f = fig([(-3, -1, 'A', -8, 16, 'end'), (5, -1, 'B', 8, 16, 'start'), (1, 5, 'C', 8, -4, 'start')], -4.5, 7.5, -2.5, 6.5,
            'Triangel med hörnen A i (−3, −1), B i (5, −1) och C i (1, 5)', seg=[(-3, -1, 5, -1), (5, -1, 1, 5), (1, 5, -3, -1)])
    K(AF, 4, p(r'En triangel har hörnen \(A=(-3,\ -1)\), \(B=(5,\ -1)\) och \(C=(1,\ 5)\).') + f
      + p('Triangeln är likbent. Bestäm triangelns area med hjälp av mittpunkten på \\(AB\\).'),
      [li(r'Likbent: \(AC=BC\)', mt(r'AC=\sqrt{4^2+6^2}=\sqrt{52},\qquad BC=\sqrt{4^2+6^2}=\sqrt{52}')),
       li(r'Mittpunkten \(M\) på basen \(AB\) med \(M=\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)',
          mt(r'M=\left(\frac{-3+5}{2},\ \frac{-1+(-1)}{2}\right)=(1,\ -1)'),
          p('I en likbent triangel är sträckan från toppen till basens mittpunkt höjden.')),
       li(r'Basen och höjden med \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'AB=8,\qquad h=MC=\sqrt{0^2+6^2}=6')),
       li(r'Arean \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\frac{8\cdot6}{2}=24'))],
      'Arean är 24 areaenheter.', 'Höjden i en likbent triangel går från toppen till basens mittpunkt.', 24, mr=False,
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 5
    K(AF, 5, p(r'Punkterna \(P\) och \(Q\) ligger på \(x\)-axeln och har båda avståndet 10 till punkten \(A=(3,\ 6)\).')
      + p('Bestäm arean av triangeln \\(APQ\\).'),
      [li(r'Punkter på \(x\)-axeln: \((x,\ 0)\). Avståndet till \(A\) är \(10\)', mt(r'\sqrt{(x-3)^2+(0-6)^2}=10')),
       li('Kvadrera och lös', al(r'(x-3)^2+36=100', r'(x-3)^2=64', r'x-3=\pm8')),
       li('Två punkter', mt(r'P=(-5,\ 0),\qquad Q=(11,\ 0)')),
       li(r'Basen \(PQ\) och höjden från \(A\) till \(x\)-axeln', mt(r'PQ=11-(-5)=16,\qquad h=6')),
       li(r'Arean \(\dfrac{b\cdot h}{2}\)', mt(r'\frac{16\cdot6}{2}=48'))],
      'Triangelns area är 48 areaenheter.', 'Kalla punkterna (x, 0) och använd avståndsformeln. Det finns två lösningar.', 48, mr=False,
      formaga=('problemlösning',))

    q = K(AF, 5, p(r'En cirkel har sin medelpunkt på \(y\)-axeln och går genom punkterna \(A=(2,\ 7)\) och \(B=(6,\ 3)\).')
          + p('Bestäm medelpunktens \\(y\\)-koordinat och cirkelns radie.'),
          [li(r'Medelpunkten \(M=(0,\ c)\) ligger lika långt från \(A\) och \(B\)', mt(r'(2-0)^2+(7-c)^2=(6-0)^2+(3-c)^2')),
           li('Utveckla', al(r'4+49-14c+c^2=36+9-6c+c^2', r'53-14c=45-6c')),
           li(r'Lös ut \(c\)', al(r'8=8c', r'c=1')),
           li(r'Radien \(r=MA\) med \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)', mt(r'r=\sqrt{2^2+6^2}=\sqrt{40}\approx6{,}32'),
              p('Kontroll: MB = √(36 + 4) = √40.'))],
          r'Medelpunkten är \((0,\ 1)\) och radien är \(\sqrt{40}\approx6{,}32\).',
          'Kalla medelpunkten (0, c). Den ligger lika långt från A och B.', [1, 6.32], mr=True, formaga=('problemlösning',))
    ordnad(q, [1, 6.32], ['y-koordinat', 'radie'], tol=0.01)


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
