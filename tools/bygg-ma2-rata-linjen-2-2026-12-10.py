r"""Påfyllnad Ma2 räta linjens ekvation, andra omgången (10 december 2026), omgång 26 i den löpande Ma2-påfyllnaden.

Området hade 82 kort efter omgång 25. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3,
nivå 5: 2): skärning med axlarna i grafer, brantast och avtagande linje, linjer genom origo och parallella med \(x\)-axeln,
tabeller, Celsius och Fahrenheit, batteri, temperatur och höjd, husvagn, ljus, intäkter och kostnader, parametrar, en
triangel i koordinatsystemet, mittpunkt på en sträcka och två linjer som ger samma triangelarea. Inga svar upprepar ett
annat kort i området. Alla svar räknas om här. Logg: agent/MA2_RATA_LINJEN_2_2026-12-10.md.

  python tools/bygg-ma2-rata-linjen-2-2026-12-10.py [--skriv]
"""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, tt, tal, BLA, ORA, ROD, GRA  # noqa: E402

G = Omgang('rata_linjens_ekvation', 1, K2ABC, 'ma2 räta linjen 2 2026-12-10')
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
    f = linje(0.5, -5)
    assert f(0) == -5 and f(10) == 0 and f(4) == -3
    K(TK, 1, p('Grafen visar en rät linje.')
      + gr([(f, BLA, -1.5, 11.5)], -2, 12, -7, 2, r_(-2, 12, 2), r_(-6, 2, 1), 'En växande rät linje som skär y-axeln i (0, −5)',
           punkter=[(0, -5, '', 0, 0, 'start')])
      + p(r'I vilken punkt skär linjen \(y\)-axeln? Ange \(y\)-koordinaten.'),
      [li(MM, p(r'Skärningen med \(y\)-axeln är punkten där \(x=0\).')),
       li('Läs av i grafen', p(r'Linjen skär \(y\)-axeln i \((0,\ -5)\), så \(m=-5\).'))],
      r'Linjen skär \(y\)-axeln där \(y=-5\).', 'Följ y-axeln nedåt till punkten där linjen korsar den.', -5,
      formaga=('begrepp',))

    r = r'\(y=4x-1\)'
    K(TK, 1, p('Vilken av linjerna är brantast?'),
      [li(MM, p(r'Hur brant linjen är beror på riktningskoefficienten \(k\), inte på \(m\).')),
       li(r'Jämför riktningskoefficienterna', p(r'\(k\) är 3, \(-0{,}5\), 4 och 1. Linjen \(y=4x-1\) har störst \(k\) och stiger 4 steg för varje steg åt höger.'))],
      r, r'Titta bara på talet framför x.', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=3x+10\)', r'Talet 10 säger var linjen skär \(y\)-axeln. Riktningskoefficienten 3 är mindre än 4.'),
           (r'\(y=-0{,}5x+2\)', r'Linjen lutar svagt nedåt. Den ändras bara 0,5 för varje steg i \(x\).'),
           (r, None),
           (r'\(y=x+20\)', r'Talet 20 påverkar inte lutningen. Riktningskoefficienten är 1.')])

    r = r'\(y=-x+5\)'
    K(TK, 1, p(r'Vilken av linjerna är avtagande, det vill säga lutar nedåt när \(x\) ökar?'),
      [li(MM, p(r'En linje är avtagande när \(k\lt0\).')),
       li('Leta efter negativ riktningskoefficient', p(r'Bara \(y=-x+5\) har negativ riktningskoefficient, \(k=-1\).'))],
      r, r'Vilket tecken har k för en linje som lutar nedåt?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=2x-3\)', r'Här är \(k=2\), så linjen stiger. Talet \(-3\) är \(m\).'),
           (r, None),
           (r'\(y=0{,}5x\)', r'Riktningskoefficienten 0,5 är positiv, så linjen stiger.'),
           (r'\(y=3\)', r'Linjen har \(k=0\). Den är parallell med \(x\)-axeln och varken stiger eller sjunker.')])

    K(TK, 1, p(r'För vilket \(x\)-värde är \(y=-33\) på linjen \(y=5x+2\)?'),
      [li(r'Sätt \(y=-33\) i \(y=5x+2\)', mt(r'-33=5x+2')),
       li(r'Lös ut \(x\)', mt(r'5x=-35\quad\Rightarrow\quad x=-7'))],
      r'\(x=-7\)', 'Sätt in y-värdet och lös ekvationen.', -7)

    UT(TK, 1, p(r'En rät linje går genom origo och genom punkten \((2,\ 7)\). Bestäm linjens ekvation.'),
       [li(KF, mt(r'k=\frac{7-0}{2-0}=3{,}5')),
        li(r'Linjen går genom origo, så \(m=0\)', mt(r'y=3{,}5x'))],
       r'\(y=3{,}5x\)', r'Origo är punkten (0, 0). Räkna ut k med de två punkterna.', svar='y=3.5x')

    UT(LF, 1, p(r'Bestäm ekvationen för linjen genom punkterna \((-1,\ -6)\) och \((5,\ -6)\).'),
       [li(KF, mt(r'k=\frac{-6-(-6)}{5-(-1)}=\frac06=0')),
        li(r'Med \(k=0\) blir \(y=m\). Alla punkter på linjen har \(y=-6\)', mt(r'y=-6'))],
       r'\(y=-6\)', 'Jämför punkternas y-koordinater. Vad har punkterna på linjen gemensamt?', svar='y=-6',
       formaga=('begrepp',))

    K(LF, 1, p(r'En mobil laddas. Batterinivån \(y\) procent efter \(x\) minuter är \(y=1{,}5x+22\). '
               r'Hur många procent var batteriet laddat när laddningen började?'),
      [li(MM, p(r'När laddningen börjar är \(x=0\).')),
       li(r'Sätt in \(x=0\)', mt(r'y=1{,}5\cdot0+22=22'))],
      'Batteriet var laddat till 22 %.', 'Vilket värde har x när laddningen börjar?', 22, enhet='%', formaga=('begrepp', 'modellering'))

    K(TK, 1, p(r'Bestäm riktningskoefficienten för linjen genom punkterna \((0,\ 5)\) och \((5,\ 2)\).'),
      [li(KF, mt(r'k=\frac{2-5}{5-0}=\frac{-3}{5}=-0{,}6'))],
      r'\(k=-0{,}6\)', r'Räkna ändringen i y delat med ändringen i x, i samma ordning.', -0.6)

    UT(TK, 1, p('Tabellen visar några punkter på en rät linje.')
       + tabell([r'\(x\)', '−1', '0', '1', '2'], [[r'\(y\)', '9', '5', '1', '−3']])
       + p('Bestäm linjens ekvation.'),
       [li(MM, p(r'Punkten \((0,\ 5)\) finns i tabellen, så \(m=5\).')),
        li(r'\(y\) minskar med 4 när \(x\) ökar med 1, så \(k=-4\)', mt(r'y=-4x+5')),
        li(r'Kontroll med \(x=2\)', mt(r'-4\cdot2+5=-3'))],
       r'\(y=-4x+5\)', r'Läs av y när x = 0. Ökar eller minskar y när x ökar?', svar='y=-4x+5', formaga=('begrepp',))

    K(SP, 1, p(r'En linje är parallell med linjen \(5y=2x+10\). Vilken riktningskoefficient har den?'),
      [li(r'Skriv om till formen \(y=kx+m\)', mt(r'5y=2x+10\quad\Rightarrow\quad y=0{,}4x+2')),
       li(PAR, mt(r'k=0{,}4'))],
      r'\(k=0{,}4\)', r'Dela båda leden med 5 så att y står ensamt.', 0.4)

    f = linje(0.5, 7)
    assert f(-14) == 0 and f(0) == 7
    K(SP, 1, p('Grafen visar en rät linje.')
      + gr([(f, BLA, -16, 3)], -16.5, 4, -2, 10, r_(-16, 4, 2), r_(-2, 10, 2), 'En växande rät linje som skär x-axeln i (−14, 0)',
           punkter=[(-14, 0, '', 0, 0, 'start')])
      + p(r'I vilken punkt skär linjen \(x\)-axeln? Ange \(x\)-koordinaten.'),
      [li(XAX, p(r'Linjen korsar \(x\)-axeln i \((-14,\ 0)\).')),
       li(r'Kontroll med ekvationen \(y=0{,}5x+7\), som har \(m=7\) och \(k=0{,}5\)', mt(r'0{,}5\cdot(-14)+7=0'))],
      r'Linjen skär \(x\)-axeln där \(x=-14\).', 'Leta upp punkten där linjen korsar x-axeln och läs av skalan noga.', -14,
      formaga=('begrepp',))

    K(LF, 1, p(r'Sambandet mellan temperaturen i grader Celsius \(C\) och i grader Fahrenheit \(F\) är \(F=1{,}8C+32\). '
               r'Hur många grader Fahrenheit är \(25\ ^\circ\mathrm{C}\)?'),
      [li(RL + r', här med \(k=1{,}8\) och \(m=32\)', p(r'Sätt in \(C=25\).')),
       li('Räkna', mt(r'F=1{,}8\cdot25+32=45+32=77'))],
      r'\(25\ ^\circ\mathrm{C}\) är \(77\) grader Fahrenheit.', 'Sätt in C = 25 i formeln.', 77, formaga=('modellering',))

    # ================================================================== nivå 2
    UT(TK, 2, p(r'En rät linje går genom punkterna \((-4,\ -1)\) och \((2,\ 2)\). Bestäm linjens ekvation.'),
       [li(KF, mt(r'k=\frac{2-(-1)}{2-(-4)}=\frac36=0{,}5')),
        li(r'Sätt in \((2,\ 2)\) i \(y=0{,}5x+m\)', mt(r'2=0{,}5\cdot2+m=1+m\quad\Rightarrow\quad m=1')),
        li(r'Kontroll med \((-4,\ -1)\)', mt(r'0{,}5\cdot(-4)+1=-1'))],
       r'\(y=0{,}5x+1\)', r'Var noga med minustecknen när du räknar ut k.', svar='y=0.5x+1')

    UT(SP, 2, p(r'Bestäm ekvationen för den linje som är vinkelrät mot \(y=-\dfrac13x+2\) och går genom punkten \((1,\ 1)\).'),
       [li(VR, mt(r'-\frac13\cdot k=-1\quad\Rightarrow\quad k=3')),
        li(r'Sätt in \((1,\ 1)\) i \(y=3x+m\)', mt(r'1=3+m\quad\Rightarrow\quad m=-2'))],
       r'\(y=3x-2\)', r'Vilket tal ger produkten −1 tillsammans med −1/3?', svar='y=3x-2')

    q = K(SP, 2, p(r'Linjen \(2x-5y=10\) skär \(x\)-axeln och \(y\)-axeln. Bestäm skärningspunkterna.'),
          [li(XAX, mt(r'2x-5\cdot0=10\quad\Rightarrow\quad x=5')),
           li(r'Linjen skär \(y\)-axeln där \(x=0\)', mt(r'2\cdot0-5y=10\quad\Rightarrow\quad y=-2'))],
          r'Linjen skär \(x\)-axeln i \((5,\ 0)\) och \(y\)-axeln i \((0,\ -2)\).', r'På x-axeln är y = 0 och på y-axeln är x = 0.',
          [5, -2])
    ordnad(q, [5, -2], [r'x-koordinat på x-axeln', r'y-koordinat på y-axeln'])

    K(LF, 2, p(r'Vid havsytan är temperaturen \(14\ ^\circ\mathrm{C}\). Temperaturen sjunker med \(0{,}6\ ^\circ\mathrm{C}\) för varje 100 meter '
               r'uppåt. På vilken höjd är temperaturen \(-4\ ^\circ\mathrm{C}\)?'),
      [li(RL + r', med \(x\) i hundratals meter', mt(r'y=-0{,}6x+14')),
       li(r'Sätt \(y=-4\)', mt(r'-4=-0{,}6x+14\quad\Rightarrow\quad 0{,}6x=18\quad\Rightarrow\quad x=30')),
       li('Omvandla till meter', mt(r'30\cdot100\text{ m}=3000\text{ m}'))],
      r'Temperaturen är \(-4\ ^\circ\mathrm{C}\) på 3000 meters höjd.', 'Hur många grader ska temperaturen sjunka? Hur många hundratals meter motsvarar det?',
      3000, enhet='m', formaga=('modellering', 'procedur'))

    K(TK, 2, p(r'Linjen \(y=kx-3\) går genom punkten \((-4,\ 7)\). Bestäm \(k\).'),
      [li(r'Sätt in punkten i \(y=kx-3\)', mt(r'7=k\cdot(-4)-3')),
       li(r'Lös ut \(k\)', mt(r'-4k=10\quad\Rightarrow\quad k=-2{,}5'))],
      r'\(k=-2{,}5\)', r'Sätt in x = −4 och y = 7 och lös ut k.', -2.5)

    q = K(SP, 2, p(r'Bestäm skärningspunkten mellan linjerna \(y=3x-1\) och \(y=-x+4\).'),
          [li(SKP, mt(r'3x-1=-x+4\quad\Rightarrow\quad 4x=5\quad\Rightarrow\quad x=1{,}25')),
           li(r'Sätt in \(x=1{,}25\)', mt(r'y=-1{,}25+4=2{,}75')),
           li('Kontroll i den andra ekvationen', mt(r'3\cdot1{,}25-1=3{,}75-1=2{,}75'))],
          r'Skärningspunkten är \((1{,}25,\ 2{,}75)\).', 'Sätt högerleden lika. Skärningspunkten behöver inte ha heltalskoordinater.',
          [1.25, 2.75])
    ordnad(q, [1.25, 2.75], ['x', 'y'])

    r = r'\(y=-\dfrac23x+4\)'
    K(TK, 2, p(r'Linjen \(L\) går genom punkterna \((0,\ 4)\) och \((6,\ 0)\). Vilken ekvation har \(L\)?'),
      [li(KF, mt(r'k=\frac{0-4}{6-0}=-\frac46=-\frac23')),
       li(MM, p(r'Linjen går genom \((0,\ 4)\), så \(m=4\).') + mt(r'y=-\frac23x+4'))],
      r, r'Räkna ut k. Var skär linjen y-axeln?', r, fmt='text', formaga=('begrepp', 'procedur'),
      alt=[(r'\(y=-\dfrac32x+4\)', r'Här är \(\Delta x\) delat med \(\Delta y\). Riktningskoefficienten är \(\dfrac{\Delta y}{\Delta x}\).'),
           (r'\(y=\dfrac23x+4\)', r'\(y\) minskar från 4 till 0 när \(x\) ökar, så \(k\) är negativ.'),
           (r, None),
           (r'\(y=-\dfrac23x+6\)', r'Talet 6 är där linjen skär \(x\)-axeln. \(m\) är där linjen skär \(y\)-axeln.')])

    K(TK, 2, p(r'För linjen \(y=-1{,}5x+1\) ökar \(x\) från \(-2\) till \(4\). Hur mycket ändras \(y\)? Ange ändringen \(\Delta y\).'),
      [li(r'Riktningskoefficienten: \(\Delta y=k\cdot\Delta x\)', mt(r'\Delta x=4-(-2)=6')),
       li('Räkna', mt(r'\Delta y=-1{,}5\cdot6=-9')),
       li(r'Kontroll med \(y\)-värdena', mt(r'y(-2)=4,\quad y(4)=-5,\quad -5-4=-9'))],
      r'\(\Delta y=-9\), \(y\) minskar med 9.', r'Hur mycket ökar x? Hur mycket ändras y för varje steg i x?', -9)

    K(LF, 2, p(r'Kostnaden för att hyra en husvagn är en fast avgift plus ett pris per dag. Två dagar kostar 700 kr och fem dagar '
               r'kostar 1300 kr. Vad kostar åtta dagar?'),
      [li(KF + ', priset per dag', mt(r'k=\frac{1300-700}{5-2}=\frac{600}{3}=200')),
       li(r'Sätt in \((2,\ 700)\) i \(y=200x+m\)', mt(r'700=400+m\quad\Rightarrow\quad m=300')),
       li(r'Sätt in \(x=8\)', mt(r'y=200\cdot8+300=1900'))],
      'Åtta dagar kostar 1900 kr.', 'Hur mycket kostar varje extra dag? Hur stor är den fasta avgiften?', 1900, enhet='kr',
      formaga=('modellering', 'procedur'))

    UT(TK, 2, p(r'Skriv linjen \(\dfrac{x}{4}+\dfrac{y}{2}=1\) på formen \(y=kx+m\).'),
       [li(r'Multiplicera båda leden med 2', mt(r'\frac x2+y=2')),
        li(r'Lös ut \(y\)', mt(r'y=-\frac x2+2=-0{,}5x+2')),
        li(r'Kontroll: \(x=4\) ger \(y=0\)', mt(r'\frac44+\frac02=1'))],
       r'\(y=-0{,}5x+2\)', r'Multiplicera så att y står utan nämnare. Lös sedan ut y.', svar='y=-0.5x+2')

    # ================================================================== nivå 3
    K(SP, 3, p(r'Linjen \(y=(a+1)x+3\) är vinkelrät mot linjen \(y=0{,}2x-4\). Bestäm \(a\).'),
      [li(VR, mt(r'(a+1)\cdot0{,}2=-1')),
       li(r'Lös ut \(a\)', mt(r'a+1=-5\quad\Rightarrow\quad a=-6')),
       li('Kontroll', mt(r'(-6+1)\cdot0{,}2=-5\cdot0{,}2=-1'))],
      r'\(a=-6\)', 'Riktningskoefficienten för den första linjen är a + 1. Använd villkoret för vinkelräta linjer.', -6)

    f, g = linje(2, 0), linje(-1, 6)
    assert f(2) == g(2) == 4 and g(6) == 0
    UT(LF, 3, p(r'Figuren visar triangeln \(ABC\). Linjen \(L\) går genom \(C\) och är vinkelrät mot sidan \(BC\). Bestäm ekvationen för \(L\).')
       + gr([(f, BLA, 0, 2), (g, BLA, 2, 6)], -1, 7, -1, 5, r_(-1, 7, 1), r_(-1, 5, 1), 'Triangeln ABC med A (0, 0), B (6, 0) och C (2, 4)',
            punkter=[(0, 0, 'A', -8, -8, 'end'), (6, 0, 'B', 9, -11, 'start'), (2, 4, 'C', 0, -12, 'middle')]),
       [li(r'Läs av punkterna', p(r'\(B=(6,\ 0)\) och \(C=(2,\ 4)\).')),
        li(KF + r' för \(BC\)', mt(r'k_{BC}=\frac{0-4}{6-2}=-1')),
        li(VR, mt(r'-1\cdot k=-1\quad\Rightarrow\quad k=1')),
        li(r'Sätt in \(C=(2,\ 4)\) i \(y=x+m\)', mt(r'4=2+m\quad\Rightarrow\quad m=2'))],
       r'\(y=x+2\)', r'Bestäm först riktningskoefficienten för BC. Vilken riktningskoefficient har en linje som är vinkelrät mot den?',
       svar='y=x+2', formaga=('procedur', 'problemlösning'))

    K(LF, 3, p(r'Ett företag säljer en produkt för 45 kr styck. Intäkterna är \(I=45x\) kr och kostnaderna är \(K=15x+2400\) kr, '
               r'där \(x\) är antalet sålda produkter. Hur många produkter måste säljas för att intäkterna ska bli lika stora som kostnaderna?'),
      [li(SKP, mt(r'45x=15x+2400')),
       li(r'Lös ut \(x\)', mt(r'30x=2400\quad\Rightarrow\quad x=80')),
       li('Kontroll', mt(r'45\cdot80=3600\quad\text{och}\quad15\cdot80+2400=3600'))],
      'Företaget måste sälja 80 produkter.', 'Sätt intäkterna lika med kostnaderna.', 80, formaga=('modellering', 'procedur'))

    K(TK, 3, p(r'Punkterna \((-2,\ 1)\), \((1,\ 7)\) och \((a,\ 20)\) ligger på samma räta linje. Bestäm \(a\).'),
      [li(KF + ' med de två första punkterna', mt(r'k=\frac{7-1}{1-(-2)}=\frac63=2')),
       li(r'Samma \(k\) från \((1,\ 7)\) till \((a,\ 20)\)', al(r'\frac{20-7}{a-1}=2', r'13=2(a-1)', r'a=7{,}5'))],
      r'\(a=7{,}5\)', 'Punkterna ligger på samma linje, så k blir lika stort för alla par av punkter.', 7.5,
      formaga=('procedur', 'problemlösning'))

    K(SP, 3, p(r'Linjerna \(y=2x+m\) och \(y=-x+8\) skär varandra i en punkt där \(x=-2\). Bestäm \(m\).'),
      [li(r'Skärningspunkten ligger på \(y=-x+8\)', mt(r'y=-(-2)+8=10')),
       li(r'Punkten \((-2,\ 10)\) ligger också på \(y=2x+m\)', mt(r'10=2\cdot(-2)+m\quad\Rightarrow\quad m=14'))],
      r'\(m=14\)', 'Bestäm först y-koordinaten för skärningspunkten med den linje som är helt känd.', 14)

    # ================================================================== nivå 4
    k = -0.2
    assert 6 * 5 / 2 == 15 and k * 5 + 6 == 5
    UT(LF, 4, p(r'En rät linje går genom punkten \((0,\ 6)\) och skär linjen \(y=x\) i en punkt \(P\) i första kvadranten. '
                r'Linjen, \(y=x\) och \(y\)-axeln bildar en triangel med arean 15 areaenheter. Bestäm linjens ekvation.'),
       [li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', p(r'Basen ligger på \(y\)-axeln från \((0,\ 0)\) till \((0,\ 6)\), så \(b=6\). '
                                                              r'Höjden är avståndet från \(y\)-axeln till \(P\), som är \(x\)-koordinaten för \(P\).')
           + mt(r'\frac{6\cdot h}{2}=15\quad\Rightarrow\quad h=5')),
        li(r'\(P\) ligger på \(y=x\)', mt(r'P=(5,\ 5)')),
        li(KF + r' med \((0,\ 6)\) och \((5,\ 5)\)', mt(r'k=\frac{5-6}{5-0}=-0{,}2')),
        li(MM, mt(r'y=-0{,}2x+6'))],
       r'\(y=-0{,}2x+6\)', 'Rita en skiss. Lägg basen längs y-axeln. Vad betyder höjden för punkten P?', svar='y=-0.2x+6',
       formaga=('problemlösning', 'procedur'))

    q = K(LF, 4, p(r'Två ljus tänds samtidigt. Ljus A är 30 cm högt och brinner ner 2,5 cm per timme. Ljus B är 20 cm högt och brinner '
                   r'ner 1,5 cm per timme. Efter hur lång tid är ljusen lika höga, och hur höga är de då?'),
          [li(RL, p(r'A: \(h=-2{,}5t+30\) och B: \(h=-1{,}5t+20\).')),
           li(SKP, mt(r'-2{,}5t+30=-1{,}5t+20\quad\Rightarrow\quad t=10')),
           li(r'Sätt in \(t=10\)', mt(r'h=-1{,}5\cdot10+20=5')),
           li('Kontroll med ljus A', mt(r'-2{,}5\cdot10+30=5'))],
          'Ljusen är lika höga efter 10 timmar, och då är de 5 cm höga.', 'Skriv en ekvation för höjden för varje ljus. När är höjderna lika?',
          [10, 5], formaga=('modellering', 'problemlösning'))
    ordnad(q, [10, 5], ['t (h)', 'h (cm)'])

    for kk in (-2, 3):
        assert kk == kk ** 2 - 6
    q = K(SP, 4, p(r'För vilka värden på \(k\) är linjerna \(y=kx+1\) och \(y=(k^2-6)x+5\) parallella?'),
          [li(PAR, al(r'k=k^2-6', r'k^2-k-6=0')),
           li(r'pq-formeln: \(k=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', mt(r'k=0{,}5\pm\sqrt{0{,}25+6}=0{,}5\pm2{,}5') + p(r'\(k_1=-2\) och \(k_2=3\).')),
           li('Kontroll', p(r'\(k=3\): \(3^2-6=3\). \(k=-2\): \((-2)^2-6=-2\). Linjerna har olika \(m\), så de sammanfaller inte.'))],
          r'\(k=-2\) eller \(k=3\)', 'Sätt riktningskoefficienterna lika. Du får en andragradsekvation.', [-2, 3],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [-2, 3], ['k (det minsta)', 'k (det största)'])

    # ================================================================== nivå 5
    UT(LF, 5, p(r'En rät linje skär \(x\)-axeln i punkten \(A\) och \(y\)-axeln i punkten \(B\). Punkten \((1,\ 4)\) ligger mitt emellan '
                r'\(A\) och \(B\) på sträckan \(AB\). Bestäm linjens ekvation.'),
       [li(r'Kalla punkterna \(A=(a,\ 0)\) och \(B=(0,\ b)\)', p(r'Mitt emellan två punkter ligger medelvärdet av koordinaterna.')
           + mt(r'\frac{a+0}{2}=1,\qquad \frac{0+b}{2}=4')),
        li('Lös ut', mt(r'a=2,\qquad b=8') + p(r'\(A=(2,\ 0)\) och \(B=(0,\ 8)\).')),
        li(KF, mt(r'k=\frac{8-0}{0-2}=-4')),
        li(MM, mt(r'y=-4x+8')),
        li(r'Kontroll med \((1,\ 4)\)', mt(r'-4\cdot1+8=4'))],
       r'\(y=-4x+8\)', 'Skriv A och B med okända koordinater. Hur hänger mittpunktens koordinater ihop med dem?', svar='y=-4x+8',
       formaga=('problemlösning', 'resonemang'))

    for kk, mm in ((-1, 6), (-0.25, 3)):
        assert mm == 2 - 4 * kk and abs(mm * (-mm / kk) / 2 - 18) < 1e-12
    q = K(LF, 5, p(r'En rät linje går genom punkten \((4,\ 2)\) och bildar tillsammans med de positiva koordinataxlarna en triangel med '
                   r'arean 18 areaenheter. Det finns två sådana linjer. Bestäm deras riktningskoefficienter.'),
          [li(r'Punkten \((4,\ 2)\) ligger på \(y=kx+m\)', mt(r'm=2-4k')),
           li(XAX, mt(r'x=-\frac mk') + p(r'Triangelns sidor längs axlarna är \(m\) och \(-\dfrac mk\).')),
           li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', al(r'\frac{m\cdot\left(-\frac mk\right)}{2}=18', r'm^2=-36k', r'(2-4k)^2=-36k')),
           li('Utveckla med kvadreringsregeln och förenkla', al(r'4-16k+16k^2+36k=0', r'16k^2+20k+4=0', r'k^2+1{,}25k+0{,}25=0')),
           li(r'pq-formeln: \(k=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)',
              mt(r'k=-0{,}625\pm\sqrt{0{,}390625-0{,}25}=-0{,}625\pm0{,}375') + p(r'\(k_1=-1\) och \(k_2=-0{,}25\).')),
           li('Kontroll', p(r'\(k=-1\) ger \(y=-x+6\) med triangeln \(\dfrac{6\cdot6}{2}=18\). '
                             r'\(k=-0{,}25\) ger \(y=-0{,}25x+3\) med triangeln \(\dfrac{12\cdot3}{2}=18\).'))],
          r'\(k=-1\) eller \(k=-0{,}25\)', 'Skriv m med hjälp av k. Uttryck triangelns sidor längs axlarna med k och m.',
          [-1, -0.25], mr=True, formaga=('problemlösning', 'procedur'))
    ordnad(q, [-1, -0.25], ['k (det minsta)', 'k (det största)'])


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
