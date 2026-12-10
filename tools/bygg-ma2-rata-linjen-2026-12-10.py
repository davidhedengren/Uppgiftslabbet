r"""Påfyllnad Ma2 räta linjens ekvation (10 december 2026), omgång 25 i den löpande Ma2-påfyllnaden.

Området hade 50 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): läsa av
\(k\) och \(m\) i grafer och tabeller, linjens ekvation ur två punkter, sammanhang (gym, ljus, taxi, vattentorn, abonnemang),
parallella och vinkelräta linjer, skärningspunkter, parametrar, en triangels area och en linje genom en punkt som bildar en
triangel med given area. Inga svar upprepar ett annat kort i området. Alla svar räknas om här.
Användaren vill ha två omgångar på området (2026-12-10). Logg: agent/MA2_RATA_LINJEN_2026-12-10.md.

  python tools/bygg-ma2-rata-linjen-2026-12-10.py [--skriv]
"""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, tt, tal, BLA, ORA, ROD, GRA  # noqa: E402

G = Omgang('rata_linjens_ekvation', 1, K2ABC, 'ma2 räta linjen 2026-12-10')
K = G.K
TK, SP, LF = ('Tolka och använda y = kx + m', 'Skärningspunkter, parallella och vinkelräta linjer',
              'Linjer i figurer och sammanhang')
KF = r'Riktningskoefficienten: \(k=\dfrac{\Delta y}{\Delta x}=\dfrac{y_2-y_1}{x_2-x_1}\)'
RL = r'Räta linjens ekvation: \(y=kx+m\)'
MM = r'Räta linjens ekvation \(y=kx+m\), där \(m\) är \(y\)-värdet där linjen skär \(y\)-axeln'
PAR = r'Parallella linjer har samma riktningskoefficient: \(k_1=k_2\)'
VR = r'Vinkelräta linjer: \(k_1\cdot k_2=-1\)'
SKP = r'I skärningspunkten har linjerna samma \(y\)-värde: \(k_1x+m_1=k_2x+m_2\)'
XAX = r'Linjen skär \(x\)-axeln där \(y=0\)'


def r_(a, b, s):
    return [round(a + i * s, 6) for i in range(int(round((b - a) / s)) + 1)]


def gr(kurvor, x0, x1, y0, y1, xt, yt, label, punkter=(), texter=(), streck=(), xl='x', yl='y', W=380, H=290, ml=46, fyll=None):
    """Graf där talen på axlarna aldrig täcks av en linje (samma som i bygg-ma2-exponentialgraf-2026-12-10.py)."""
    Pl = Plot(x0, x1, y0, y1, W=W, H=H, ml=ml).axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl, siffror=False)
    del Pl.ut[-2:]
    ax = Pl.Y(0) if y0 <= 0 <= y1 else Pl.Y(y0)
    ay = Pl.X(0) if x0 <= 0 <= x1 else Pl.X(x0)
    inne = ay > Pl.X(x0) + 1
    pts = []
    for fk, _, ka, kb in kurvor:
        for i in range(801):
            x = ka + (kb - ka) * i / 800
            y = fk(x)
            if y0 <= y <= y1:
                pts.append((Pl.X(x), Pl.Y(y)))

    def fri(xa, xb, ya, yb):
        return not any(xa - 3 <= px <= xb + 3 and ya - 3 <= py <= yb + 3 for px, py in pts)

    etiketter = []
    for v in yt:
        if v == 0:
            continue
        w = 7.5 * len(tal(v))
        yy = Pl.Y(v)
        vanster = fri(ay - 8 - w, ay - 8, yy - 6, yy + 6)
        hoger = fri(ay + 8, ay + 8 + w, yy - 6, yy + 6)
        if not (vanster or hoger):
            continue
        if vanster:
            xr, xt_, anc = ay - 10 - w, ay - 8, 'end'
        else:
            xr, xt_, anc = ay + 6, ay + 8, 'start'
        if inne:
            Pl.ut.append(f'<rect x="{xr:.1f}" y="{yy - 8:.1f}" width="{w + 4:.1f}" height="16" fill="#fff"/>')
        etiketter.append(tt(xt_, yy + 4.5, tal(v), 13, anc, halo=True))
    if fyll:
        Pl.ut.append(f'<polygon points="{" ".join(f"{Pl.X(x):.1f},{Pl.Y(y):.1f}" for x, y in fyll)}" fill="{ORA}" fill-opacity="0.18" stroke="none"/>')
    for st in streck:
        Pl.streck(*st)
    for fk, color, ka, kb in kurvor:
        Pl.kurva(fk, ka, kb, color)
    for x, y, t, dx, dy, anc in punkter:
        Pl.punkt(x, y, t, dx, dy, ORA, anc)
    for x, y, t, color in texter:
        Pl.text(x, y, t, color, bold=True)
    xlab = []
    for v in xt:
        if v == 0:
            continue
        xx = Pl.X(v)
        nere = fri(xx - 8, xx + 8, ax + 6, ax + 22)
        if not nere and not fri(xx - 8, xx + 8, ax - 22, ax - 6):
            continue
        yy = ax + 18 if nere else ax - 9
        if inne or y0 < 0:
            Pl.ut.append(f'<rect x="{xx - 4 * len(tal(v)) - 2:.1f}" y="{yy - 12:.1f}" width="{8 * len(tal(v)) + 4:.1f}" height="16" fill="#fff"/>')
        xlab.append(tt(xx, yy, tal(v), 13, halo=True))
    Pl.ut += xlab
    Pl.ut += etiketter
    Pl.ut.append(tt(Pl.X(x1) + 8, ax - 9, xl, 14, 'end', italic=len(xl) == 1, halo=True))
    Pl.ut.append(tt(ay + 9, Pl.Y(y1) - 2, yl, 14, 'start', italic=len(yl) == 1, halo=True))
    return Pl.svg(label)


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def linje(k, m):
    return lambda x: k * x + m  # noqa: E731


def bygg():
    # ================================================================== nivå 1
    f = linje(-3, 6)
    assert f(0) == 6 and f(2) == 0
    K(TK, 1, p('Grafen visar en rät linje.')
      + gr([(f, BLA, -0.6, 3.2)], -1, 3.5, -3, 8, r_(-1, 3, 1), r_(-2, 8, 2), 'En avtagande rät linje genom (0, 6) och (2, 0)',
           punkter=[(0, 6, '', 0, 0, 'start'), (2, 0, '', 0, 0, 'start')])
      + p(r'Bestäm linjens riktningskoefficient \(k\).'),
      [li(r'Läs av två punkter på linjen', p(r'Linjen går genom \((0,\ 6)\) och \((2,\ 0)\).')),
       li(KF, mt(r'k=\frac{0-6}{2-0}=\frac{-6}{2}=-3'))],
      r'\(k=-3\)', r'Välj två punkter där linjen går genom rutkryss. Hur mycket ändras y när x ökar med 1?', -3,
      formaga=('begrepp',))

    UT(TK, 1, p('Tabellen visar några punkter på en rät linje.')
       + tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(y\)', '7', '9', '11', '13']])
       + p('Bestäm linjens ekvation.'),
       [li(MM, p(r'Linjen går genom \((0,\ 7)\), så \(m=7\).')),
        li(r'\(y\) ökar med 2 när \(x\) ökar med 1, så \(k=\dfrac{2}{1}=2\)', mt(r'y=2x+7')),
        li(r'Kontroll med \(x=3\)', mt(r'2\cdot3+7=13'))],
       r'\(y=2x+7\)', r'Vilket y-värde har linjen när x = 0? Hur mycket ökar y för varje steg i x?', formaga=('begrepp',),
       svar='y=2x+7')

    UT(LF, 1, p(r'Ett gymkort kostar 250 kr i startavgift och sedan 300 kr per månad. '
                r'Skriv en ekvation för kostnaden \(y\) kr efter \(x\) månader.'),
       [li(RL, p(r'Kostnaden ökar med 300 kr för varje månad, så \(k=300\).')),
        li(r'Startavgiften betalas en gång, även när \(x=0\), så \(m=250\)', mt(r'y=300x+250'))],
       r'\(y=300x+250\)', 'Vilken del av kostnaden ökar varje månad och vilken del betalas bara en gång?',
       formaga=('modellering',), svar='y=300x+250')

    K(TK, 1, p(r'Punkten \((4,\ y)\) ligger på linjen \(y=4x-7\). Bestäm \(y\).'),
      [li(r'Punkten ligger på linjen, så koordinaterna uppfyller \(y=4x-7\)', p(r'Sätt in \(x=4\).')),
       li('Räkna', mt(r'y=4\cdot4-7=16-7=9'))],
      r'\(y=9\)', r'Sätt in x-koordinaten i ekvationen.', 9)

    r = r'\(y=-0{,}5x+3\)'
    K(SP, 1, p(r'Vilken linje är vinkelrät mot \(y=2x+1\)?'),
      [li(VR, mt(r'2\cdot k_2=-1\quad\Rightarrow\quad k_2=-0{,}5')),
       li(r'Välj linjen med riktningskoefficienten \(-0{,}5\)', p(r'Det är \(y=-0{,}5x+3\). Talet \(m\) spelar ingen roll.'))],
      r, r'Vilket tal ska riktningskoefficienten 2 multipliceras med för att produkten ska bli −1?', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(y=-2x+1\)', r'Produkten blir \(2\cdot(-2)=-4\), inte \(-1\). Det räcker inte att byta tecken.'),
           (r'\(y=0{,}5x-4\)', r'Produkten blir \(2\cdot0{,}5=1\). Tecknet måste också bytas.'),
           (r, None),
           (r'\(y=2x-1\)', r'Samma riktningskoefficient betyder att linjerna är parallella.')])

    r = r'\(y=3x\)'
    K(TK, 1, p('Vilken av linjerna går genom origo?'),
      [li(MM, p(r'En linje går genom origo \((0,\ 0)\) när \(y=0\) för \(x=0\). Det gäller när \(m=0\).')),
       li('Pröva origo i varje ekvation', p(r'Bara \(y=3x\) ger \(y=0\) när \(x=0\).'))],
      r, r'Sätt in x = 0. Vilken linje får då y = 0?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=x+3\)', r'När \(x=0\) blir \(y=3\). Linjen skär \(y\)-axeln i \((0,\ 3)\).'),
           (r, None),
           (r'\(y=3\)', r'Linjen är parallell med \(x\)-axeln och har alltid \(y=3\), så den går inte genom origo.'),
           (r'\(x=3\)', r'Linjen är parallell med \(y\)-axeln och har alltid \(x=3\), så den går inte genom origo.')])

    K(TK, 1, p(r'En linje har riktningskoefficienten \(-2\) och går genom punkten \((1,\ 5)\). Bestäm \(m\).'),
      [li(RL, mt(r'y=-2x+m')),
       li(r'Sätt in punkten \((1,\ 5)\) och lös ut \(m\)', mt(r'5=-2\cdot1+m\quad\Rightarrow\quad m=7'))],
      r'\(m=7\)', r'Skriv y = −2x + m och sätt in x = 1 och y = 5.', 7)

    r = 'Ljuset blir 2 cm kortare varje timme.'
    K(LF, 1, p(r'Ett ljus brinner. Ljusets höjd \(h\) cm efter \(t\) timmar är \(h=-2t+24\). Vad betyder talet \(-2\)?'),
      [li(RL, p(r'Här är \(k=-2\) och \(m=24\).')),
       li(r'Riktningskoefficienten är förändringen per timme', p(r'Höjden minskar med 2 cm för varje timme. Talet 24 är höjden från början.'))],
      r, 'Vad händer med h när t ökar med 1?', r, fmt='text', formaga=('begrepp', 'modellering'),
      alt=[('Ljuset är 2 cm högt från början.', r'Höjden från början är \(m=24\) cm, som är värdet när \(t=0\).'),
           ('Ljuset brinner ut efter 2 timmar.', r'Efter 2 timmar är höjden \(-2\cdot2+24=20\) cm.'),
           (r, None),
           ('Ljuset blir 2 cm längre varje timme.', 'Tecknet är negativt, så höjden minskar.')])

    K(TK, 1, p(r'Bestäm riktningskoefficienten för linjen \(y-6x=2\).'),
      [li(r'Skriv om till formen \(y=kx+m\)', mt(r'y-6x=2\quad\Rightarrow\quad y=6x+2')),
       li(r'Riktningskoefficienten är talet framför \(x\) i \(y=kx+m\)', mt(r'k=6'))],
      r'\(k=6\)', r'Lös ut y först, så att ekvationen får formen y = kx + m.', 6)

    f, g = linje(1, 3), linje(-2, 0)
    assert f(-1) == g(-1) == 2
    q = K(SP, 1, p(r'Figuren visar linjerna \(y=x+3\) och \(y=-2x\).')
          + gr([(f, BLA, -4, 2), (g, ORA, -2.5, 2)], -4, 2.5, -4, 6, r_(-4, 2, 1), r_(-4, 6, 2),
               'Linjerna y = x + 3 och y = −2x som skär varandra i (−1, 2)',
               texter=[(-2.6, 2.3, 'y = x + 3', BLA), (-1.3, -3.0, 'y = −2x', ORA)])
          + p('Läs av skärningspunkten.'),
          [li('Skärningspunkten är punkten där linjerna korsar varandra', p(r'Linjerna korsar varandra i \((-1,\ 2)\).')),
           li(SKP, mt(r'x+3=-2x\quad\Rightarrow\quad 3x=-3\quad\Rightarrow\quad x=-1,\qquad y=-1+3=2'))],
          r'Skärningspunkten är \((-1,\ 2)\).', 'Leta upp punkten där linjerna korsar varandra och läs av x och y.', [-1, 2],
          formaga=('begrepp',))
    ordnad(q, [-1, 2], ['x', 'y'])

    UT(SP, 1, p(r'Linjen \(L\) är parallell med \(y=-3x+2\) och skär \(y\)-axeln i \((0,\ 4)\). Skriv ekvationen för \(L\).'),
       [li(PAR, p(r'\(L\) har \(k=-3\).')),
        li(MM, p(r'\(L\) skär \(y\)-axeln i \((0,\ 4)\), så \(m=4\).') + mt(r'y=-3x+4'))],
       r'\(y=-3x+4\)', 'Vilken riktningskoefficient har parallella linjer? Var skär L y-axeln?', svar='y=-3x+4')

    K(SP, 1, p(r'Linjen \(y=-2x+5\) skär \(x\)-axeln. Vilken \(x\)-koordinat har skärningspunkten?'),
      [li(XAX, mt(r'0=-2x+5')),
       li(r'Lös ut \(x\)', mt(r'2x=5\quad\Rightarrow\quad x=2{,}5'))],
      r'\(x=2{,}5\)', 'Vilket y-värde har alla punkter på x-axeln?', 2.5)

    # ================================================================== nivå 2
    f = linje(F(2, 3), 1)
    assert f(0) == 1 and f(3) == 3 and f(-3) == -1
    K(TK, 2, p('Linjen i figuren går genom några rutkryss.')
      + gr([(lambda x: 2 * x / 3 + 1, BLA, -4.2, 4.8)], -4.5, 5, -3, 5, r_(-4, 5, 1), r_(-3, 5, 1),
           'En växande rät linje genom (−3, −1), (0, 1) och (3, 3)', punkter=[(-3, -1, '', 0, 0, 'start'), (0, 1, '', 0, 0, 'start'), (3, 3, '', 0, 0, 'start')])
      + p(r'Bestäm linjens riktningskoefficient \(k\).'),
      [li(r'Läs av två punkter där linjen går genom rutkryss', p(r'Till exempel \((0,\ 1)\) och \((3,\ 3)\).')),
       li(KF, mt(r'k=\frac{3-1}{3-0}=\frac23')),
       li(r'Kontroll med \((-3,\ -1)\) och \((0,\ 1)\)', mt(r'\frac{1-(-1)}{0-(-3)}=\frac23'))],
      r'\(k=\dfrac23\)', 'Linjen går inte genom ett rutkryss för varje steg i x. Leta upp två punkter som ligger exakt på rutkryss.',
      2 / 3, formaga=('begrepp',))

    UT(TK, 2, p(r'En rät linje går genom punkterna \((-1,\ 4)\) och \((3,\ -4)\). Bestäm linjens ekvation.'),
       [li(KF, mt(r'k=\frac{-4-4}{3-(-1)}=\frac{-8}{4}=-2')),
        li(r'Sätt in \((-1,\ 4)\) i \(y=-2x+m\)', mt(r'4=-2\cdot(-1)+m=2+m\quad\Rightarrow\quad m=2')),
        li(r'Kontroll med \((3,\ -4)\)', mt(r'-2\cdot3+2=-4'))],
       r'\(y=-2x+2\)', r'Räkna först ut k. Sätt sedan in en av punkterna i y = kx + m.', svar='y=-2x+2')

    UT(TK, 2, p('Tabellen visar några punkter på en rät linje.')
       + tabell([r'\(x\)', '0', '2', '4', '6'], [[r'\(y\)', '3', '8', '13', '18']])
       + p('Bestäm linjens ekvation.'),
       [li(KF, mt(r'k=\frac{8-3}{2-0}=\frac52=2{,}5')),
        li(MM, p(r'Punkten \((0,\ 3)\) finns i tabellen, så \(m=3\).') + mt(r'y=2{,}5x+3')),
        li(r'Kontroll med \(x=6\)', mt(r'2{,}5\cdot6+3=18'))],
       r'\(y=2{,}5x+3\)', r'x ökar med 2 mellan kolumnerna. Hur mycket ökar y när x ökar med 1?', svar='y=2.5x+3',
       formaga=('begrepp',))

    K(LF, 2, p('Priset för en taxiresa är en startavgift plus ett fast pris per kilometer. '
               'En resa på 10 km kostar 420 kr och en resa på 20 km kostar 660 kr. Hur stor är startavgiften?'),
      [li(KF + r', priset per kilometer', mt(r'k=\frac{660-420}{20-10}=\frac{240}{10}=24\text{ kr/km}')),
       li(r'Startavgiften är \(m\) i \(y=24x+m\). Sätt in \((10,\ 420)\)', mt(r'420=24\cdot10+m\quad\Rightarrow\quad m=420-240=180')),
       li(r'Kontroll med \((20,\ 660)\)', mt(r'24\cdot20+180=660'))],
      'Startavgiften är 180 kr.', 'Hur mycket dyrare blir resan för de 10 extra kilometerna? Vad kostar då en kilometer?', 180,
      enhet='kr', formaga=('modellering', 'procedur'))

    UT(SP, 2, p(r'Bestäm ekvationen för den linje som är vinkelrät mot \(y=2x-1\) och går genom punkten \((2,\ 5)\).'),
       [li(VR, mt(r'2\cdot k=-1\quad\Rightarrow\quad k=-0{,}5')),
        li(r'Sätt in \((2,\ 5)\) i \(y=-0{,}5x+m\)', mt(r'5=-0{,}5\cdot2+m=-1+m\quad\Rightarrow\quad m=6'))],
       r'\(y=-0{,}5x+6\)', r'Bestäm först k med villkoret för vinkelräta linjer. Sätt sedan in punkten.', svar='y=-0.5x+6')

    q = K(SP, 2, p(r'Bestäm skärningspunkten mellan linjerna \(y=4x-3\) och \(y=-2x+9\).'),
          [li(SKP, mt(r'4x-3=-2x+9')),
           li(r'Lös ut \(x\)', mt(r'6x=12\quad\Rightarrow\quad x=2')),
           li(r'Sätt in \(x=2\) i en av ekvationerna', mt(r'y=4\cdot2-3=5')),
           li(r'Kontroll i den andra ekvationen', mt(r'-2\cdot2+9=5'))],
          r'Skärningspunkten är \((2,\ 5)\).', r'Sätt högerleden lika med varandra och lös ut x.', [2, 5])
    ordnad(q, [2, 5], ['x', 'y'])

    K(TK, 2, p(r'Punkten \((-2,\ b)\) ligger på linjen \(y=-3x+4\). Bestäm \(b\).'),
      [li(r'Punkten ligger på linjen, så \(y=b\) när \(x=-2\)', mt(r'b=-3\cdot(-2)+4')),
       li('Räkna med teckenregeln', mt(r'b=6+4=10'))],
      r'\(b=10\)', r'Sätt in x = −2. Minus gånger minus blir plus.', 10)

    K(TK, 2, p(r'Var skär linjen \(6x+3y=24\) \(y\)-axeln? Ange \(y\)-koordinaten.'),
      [li(r'Skriv om till formen \(y=kx+m\)', al(r'3y=-6x+24', r'y=-2x+8')),
       li(MM, mt(r'm=8')),
       li(r'Kontroll: sätt \(x=0\) i den givna ekvationen', mt(r'3y=24\quad\Rightarrow\quad y=8'))],
      r'Linjen skär \(y\)-axeln i \((0,\ 8)\).', r'På y-axeln är x = 0. Du kan också lösa ut y först.', 8)

    K(LF, 2, p('Punkterna i tabellen ligger på en rät linje. Bestäm det tal som fattas.')
      + tabell([r'\(x\)', '1', '3', '5', '9'], [[r'\(y\)', '4', '10', '16', '?']]),
      [li(KF, mt(r'k=\frac{10-4}{3-1}=\frac62=3')),
       li(r'Från \(x=5\) till \(x=9\) ökar \(x\) med 4, så \(y\) ökar med \(4\cdot3=12\)', mt(r'y=16+12=28')),
       li(r'Kontroll med ekvationen \(y=3x+1\)', mt(r'3\cdot9+1=28'))],
      r'Talet som fattas är 28.', 'Hur mycket ökar y för varje steg på 1 i x? Lägg märke till att x inte ökar lika mycket hela tiden.', 28,
      formaga=('begrepp',))

    r = 'Linjerna är vinkelräta.'
    K(SP, 2, p(r'Linjerna \(y=0{,}25x-1\) och \(y=-4x+2\) är givna. Vilket påstående stämmer?'),
      [li(VR, mt(r'0{,}25\cdot(-4)=-1')),
       li('Jämför med de andra påståendena', p(r'Riktningskoefficienterna är olika, så linjerna är inte parallella. '
                                                r'De skär \(y\)-axeln i olika punkter, \(-1\) och \(2\).'))],
      r, 'Multiplicera riktningskoefficienterna med varandra.', r, fmt='text', formaga=('begrepp',),
      alt=[('Linjerna är parallella.', 'Parallella linjer har samma riktningskoefficient, men här är den 0,25 och −4.'),
           ('Linjerna skär varandra på y-axeln.', r'Linjerna skär \(y\)-axeln i \((0,\ -1)\) och \((0,\ 2)\), som är olika punkter.'),
           (r, None),
           ('Linjerna skär aldrig varandra.', 'Linjer med olika riktningskoefficient skär alltid varandra i en punkt.')])

    # ================================================================== nivå 3
    K(SP, 3, p(r'Linjen \(y=kx+4\) skär \(x\)-axeln i punkten \((-8,\ 0)\). Bestäm \(k\).'),
      [li(r'Punkten \((-8,\ 0)\) ligger på linjen, så den uppfyller \(y=kx+4\)', mt(r'0=k\cdot(-8)+4')),
       li(r'Lös ut \(k\)', mt(r'8k=4\quad\Rightarrow\quad k=0{,}5')),
       li(KF + r', med \((0,\ 4)\) och \((-8,\ 0)\)', mt(r'k=\frac{4-0}{0-(-8)}=\frac48=0{,}5'))],
      r'\(k=0{,}5\)', r'Sätt in punktens koordinater i ekvationen och lös ut k.', 0.5)

    a = 11
    assert 3 * a - 1 == a + 21
    K(SP, 3, p(r'Linjerna \(y=(3a-1)x+2\) och \(y=(a+21)x-5\) är parallella. Bestäm \(a\).'),
      [li(PAR, mt(r'3a-1=a+21')),
       li(r'Lös ut \(a\)', mt(r'2a=22\quad\Rightarrow\quad a=11')),
       li('Kontroll', mt(r'3\cdot11-1=32\quad\text{och}\quad 11+21=32'))],
      r'\(a=11\)', 'Vilka delar av ekvationerna måste vara lika när linjerna är parallella?', 11)

    K(SP, 3, p(r'Linjen genom punkterna \((1,\ 2)\) och \((5,\ a)\) är vinkelrät mot linjen \(y=2x-7\). Bestäm \(a\).'),
      [li(VR, mt(r'2\cdot k=-1\quad\Rightarrow\quad k=-\frac12')),
       li(KF, mt(r'\frac{a-2}{5-1}=-\frac12\quad\Rightarrow\quad a-2=-2\quad\Rightarrow\quad a=0'))],
      r'\(a=0\)', 'Bestäm först vilken riktningskoefficient den nya linjen måste ha. Ställ sedan upp k med de två punkterna.', 0,
      formaga=('procedur', 'problemlösning'))

    f = linje(-80, 1000)
    assert f(2) == 840 and f(5) == 600 and f(12.5) == 0
    K(LF, 3, p(r'Vattnet i en tank töms med jämn fart. Efter 2 timmar finns 840 m³ kvar och efter 5 timmar finns 600 m³ kvar. '
               r'Efter hur många timmar är tanken tom?')
      + gr([(f, BLA, 0, 12.5)], 0, 14, 0, 1100, r_(0, 14, 2), r_(0, 1000, 200),
           'Vattenmängden som en rät linje genom (2, 840) och (5, 600)', punkter=[(2, 840, '(2, 840)', 8, -8, 'start'), (5, 600, '(5, 600)', 8, -8, 'start')],
           xl='t (h)', yl='V (m³)', ml=52),
      [li(KF + r', vattnet per timme', mt(r'k=\frac{600-840}{5-2}=\frac{-240}{3}=-80')),
       li(r'Sätt in \((2,\ 840)\) i \(V=-80t+m\)', mt(r'840=-80\cdot2+m\quad\Rightarrow\quad m=1000')),
       li(r'Tanken är tom när \(V=0\)', mt(r'0=-80t+1000\quad\Rightarrow\quad t=\frac{1000}{80}=12{,}5'))],
      'Tanken är tom efter 12,5 timmar.', 'Hur mycket vatten töms per timme? Hur mycket fanns från början?', 12.5, enhet='h',
      formaga=('modellering', 'problemlösning'))

    f = linje(0.5, 4)
    assert f(-4) == 2 and f(2) == 5
    UT(LF, 3, p(r'Linjen \(L\) går genom punkterna \(A\) och \(B\) i figuren.')
       + gr([(f, BLA, -6.5, 3.5)], -7, 4, -1, 7, r_(-7, 4, 1), r_(0, 7, 1), 'Linjen L genom A (−4, 2) och B (2, 5)',
            punkter=[(-4, 2, 'A', -8, -8, 'end'), (2, 5, 'B', 6, -10, 'end')], texter=[(-6.4, 2.0, 'L', BLA)])
       + p(r'Bestäm ekvationen för \(L\).'),
       [li(r'Läs av punkterna', p(r'\(A=(-4,\ 2)\) och \(B=(2,\ 5)\).')),
        li(KF, mt(r'k=\frac{5-2}{2-(-4)}=\frac36=0{,}5')),
        li(r'Sätt in \(B=(2,\ 5)\) i \(y=0{,}5x+m\)', mt(r'5=0{,}5\cdot2+m=1+m\quad\Rightarrow\quad m=4')),
        li('Kontroll i figuren', p(r'Linjen skär \(y\)-axeln i \((0,\ 4)\), så \(m=4\) stämmer.'))],
       r'\(y=0{,}5x+4\)', 'Läs av koordinaterna för A och B. Räkna först ut k.', svar='y=0.5x+4', formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 4
    f, g = linje(2, 4), linje(-1, 7)
    assert f(1) == g(1) == 6 and f(-2) == 0 and g(7) == 0
    K(LF, 4, p(r'Linjerna \(y=2x+4\) och \(y=-x+7\) bildar tillsammans med \(x\)-axeln en triangel. Beräkna triangelns area.')
      + gr([(f, BLA, -2.6, 2.4), (g, ORA, -0.5, 7.5)], -3, 8, -1, 8, r_(-3, 8, 1), r_(0, 8, 1),
           'Linjerna y = 2x + 4 och y = −x + 7 och den skuggade triangeln mellan dem och x-axeln', fyll=[(-2, 0), (1, 6), (7, 0)],
           texter=[(3.6, 7.3, 'y = 2x + 4', BLA), (5.6, 3.4, 'y = −x + 7', ORA)]),
      [li(XAX, mt(r'2x+4=0\Rightarrow x=-2,\qquad -x+7=0\Rightarrow x=7')),
       li(SKP, mt(r'2x+4=-x+7\quad\Rightarrow\quad 3x=3\quad\Rightarrow\quad x=1,\quad y=6')),
       li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\), med basen från \(-2\) till \(7\) och höjden 6',
          mt(r'b=7-(-2)=9,\qquad A=\frac{9\cdot6}{2}=27'))],
      'Arean är 27 areaenheter.', 'Basen ligger på x-axeln. Var skär linjerna x-axeln? Höjden är y-värdet i skärningspunkten.', 27,
      enhet='a.e.', formaga=('procedur', 'problemlösning'))

    K(LF, 4, p('Två mobilabonnemang jämförs. Kostnaden för abonnemang A är en rät linje. Det kostar 149 kr för 100 samtalsminuter '
               'och 199 kr för 200 samtalsminuter. Abonnemang B har ingen fast avgift och kostar 1,25 kr per minut. '
               'För hur många samtalsminuter kostar abonnemangen lika mycket?'),
      [li(KF + ' för abonnemang A', mt(r'k=\frac{199-149}{200-100}=\frac{50}{100}=0{,}5')),
       li(r'Sätt in \((100,\ 149)\) i \(y=0{,}5x+m\)', mt(r'149=50+m\quad\Rightarrow\quad m=99') + p(r'A: \(y=0{,}5x+99\), B: \(y=1{,}25x\)')),
       li(SKP, mt(r'1{,}25x=0{,}5x+99\quad\Rightarrow\quad 0{,}75x=99\quad\Rightarrow\quad x=132')),
       li('Kontroll', mt(r'0{,}5\cdot132+99=165\quad\text{och}\quad1{,}25\cdot132=165'))],
      'Abonnemangen kostar lika mycket för 132 minuter.', 'Ta fram en ekvation för A först. Sätt sedan de två kostnaderna lika.', 132,
      enhet='min', mr=True, formaga=('modellering', 'problemlösning'))

    f, g = linje(2, 0), linje(-0.5, 2.5)
    assert f(1) == g(1) == 2 and g(5) == 0
    q = K(SP, 4, p(r'Linjen \(L\) går genom punkten \((5,\ 0)\) och är vinkelrät mot linjen \(y=2x\). Bestäm skärningspunkten mellan '
                   r'\(L\) och \(y=2x\).')
          + gr([(f, BLA, -0.5, 2.9), (g, ORA, -0.8, 6.3)], -1, 6.7, -1, 5, r_(-1, 6, 1), r_(-1, 5, 1),
               'Linjen y = 2x och en vinkelrät linje L genom (5, 0)', punkter=[(5, 0, '', 0, 0, 'middle')],
               texter=[(3.3, 4.4, 'y = 2x', BLA), (4.3, 1.3, 'L', ORA)]),
          [li(VR, mt(r'2\cdot k=-1\quad\Rightarrow\quad k=-0{,}5')),
           li(r'Sätt in \((5,\ 0)\) i \(y=-0{,}5x+m\)', mt(r'0=-2{,}5+m\quad\Rightarrow\quad m=2{,}5') + p(r'\(L\): \(y=-0{,}5x+2{,}5\)')),
           li(SKP, mt(r'2x=-0{,}5x+2{,}5\quad\Rightarrow\quad 2{,}5x=2{,}5\quad\Rightarrow\quad x=1,\quad y=2'))],
          r'Skärningspunkten är \((1,\ 2)\).', r'Bestäm först ekvationen för L. Sätt sedan uttrycken för y lika.', [1, 2],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [1, 2], ['x', 'y'])

    # ================================================================== nivå 5
    for a in (1, -7):
        x = F(5 + a, 3)
        assert a * x + 1 == -x + 5 == 2 * x - a
    q = K(SP, 5, p(r'För vilka värden på \(a\) går de tre linjerna \(y=ax+1\), \(y=2x-a\) och \(y=-x+5\) genom samma punkt?'),
          [li(SKP + r', för \(y=2x-a\) och \(y=-x+5\)', al(r'2x-a=-x+5', r'3x=5+a', r'x=\frac{5+a}{3}') + p(r'Sätt in i \(y=-x+5\):') + mt(r'y=5-\frac{5+a}{3}=\frac{10-a}{3}')),
           li(r'Punkten ska också ligga på \(y=ax+1\)', al(r'\frac{10-a}{3}=a\cdot\frac{5+a}{3}+1', r'10-a=5a+a^2+3', r'a^2+6a-7=0')),
           li(r'pq-formeln: \(a=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', mt(r'a=-3\pm\sqrt{9+7}=-3\pm4') + p(r'\(a_1=-7\) och \(a_2=1\).')),
           li(r'Kontroll med \(a=1\)', p(r'\(y=2x-1\) och \(y=-x+5\) skär varandra i \((2,\ 3)\), och \(1\cdot2+1=3\).'))],
          r'\(a=-7\) eller \(a=1\)', 'Bestäm skärningspunkten mellan de två linjer där a bara finns i m. Sätt in den i den tredje ekvationen.',
          [-7, 1], formaga=('problemlösning', 'procedur'))
    ordnad(q, [-7, 1], ['a (det minsta)', 'a (det största)'])

    k, m = -1.5, 6
    assert m == 3 - 2 * k and m * (-m / k) / 2 == 12
    UT(LF, 5, p(r'En rät linje går genom punkten \((2,\ 3)\). Linjen bildar tillsammans med de positiva koordinataxlarna en triangel '
                r'med arean 12 areaenheter. Bestäm linjens ekvation.'),
       [li(r'Punkten \((2,\ 3)\) ligger på \(y=kx+m\)', mt(r'3=2k+m\quad\Rightarrow\quad m=3-2k')),
        li(XAX + r'. Triangelns sidor längs axlarna är \(m\) och \(-\dfrac mk\)', mt(r'kx+m=0\quad\Rightarrow\quad x=-\frac mk')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', al(r'\frac{m\cdot\left(-\frac mk\right)}{2}=12', r'm^2=-24k', r'(3-2k)^2=-24k')),
        li(r'Utveckla med kvadreringsregeln och lös', al(r'9-12k+4k^2+24k=0', r'4k^2+12k+9=0', r'k^2+3k+2{,}25=0')
           + mt(r'k=-1{,}5\pm\sqrt{2{,}25-2{,}25}=-1{,}5') + p('Ekvationen har bara en lösning.')),
        li(r'Bestäm \(m\)', mt(r'm=3-2\cdot(-1{,}5)=6')),
        li('Kontroll', p(r'Linjen \(y=-1{,}5x+6\) skär axlarna i \((0,\ 6)\) och \((4,\ 0)\), och \(\dfrac{4\cdot6}{2}=12\).'))],
       r'\(y=-1{,}5x+6\)', r'Skriv m med hjälp av k. Uttryck sedan triangelns två sidor längs axlarna med k och m.',
       svar='y=-1.5x+6', formaga=('problemlösning', 'procedur'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
