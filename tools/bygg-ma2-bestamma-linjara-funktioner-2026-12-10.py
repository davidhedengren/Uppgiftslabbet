r"""Påfyllnad Ma2 bestämma linjära funktioner (10 december 2026), omgång 29 i den löpande Ma2-påfyllnaden.

Området hade 51 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): linjer
genom två punkter, ur en graf och en tabell, med givet k, parallella och vinkelräta linjer, funktionsvärden som villkor,
modeller ur två mätningar (pool, släp, fjäder, flygplan, bensintank, tank som töms, ljus, taxi), en triangel som bildas med
axlarna, tre punkter på samma linje, en funktionalekvation och en linje som halverar en triangels area. Inga svar upprepar ett
annat kort i området. Logg: agent/MA2_BESTAMMA_LINJARA_FUNKTIONER_2026-12-10.md.

  python tools/bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py [--skriv]
"""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, tt, tal, BLA, ORA, ROD, GRA  # noqa: E402

G = Omgang('bestamma_linjara_funktioner', 1, K2ABC, 'ma2 bestämma linjära funktioner 2026-12-10')
K = G.K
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
    VIL, TP, MOD = 'Linjär funktion från villkor', 'Linjär funktion från två punkter', 'Linjära modeller ur två mätningar'
    LM = r'Linjär modell: \(y=kx+m\), där \(k\) är ändringen per enhet och \(m\) är startvärdet'

    # ================================================================== nivå 1
    UT(TP, 1, p(r'Bestäm ekvationen för den räta linjen genom \((1,\ 1)\) och \((3,\ 7)\).'),
       [li(KF, mt(r'k=\frac{7-1}{3-1}=\frac62=3')),
        li(r'Sätt in punkten \((1,\ 1)\) i \(y=kx+m\) och lös ut \(m\)', mt(r'1=3\cdot1+m\quad\Rightarrow\quad m=-2')),
        li('Kontroll med den andra punkten', mt(r'3\cdot3-2=7'))],
       r'\(y=3x-2\)', 'Räkna först ut k med de två punkterna. Sätt sedan in en av punkterna för att få m.', svar='y=3x-2')

    UT(TP, 1, p(r'En rät linje går genom \((0,\ 6)\) och \((2,\ 0)\). Bestäm linjens ekvation.'),
       [li(MM, p(r'Punkten \((0,\ 6)\) ligger på \(y\)-axeln, så \(m=6\).')),
        li(KF, mt(r'k=\frac{0-6}{2-0}=-3'))],
       r'\(y=-3x+6\)', 'En av punkterna ligger på y-axeln. Vad säger den om m?', svar='y=-3x+6')

    UT(VIL, 1, p(r'En rät linje har riktningskoefficienten \(-4\) och går genom punkten \((2,\ 1)\). Bestäm linjens ekvation.'),
       [li(RL, mt(r'y=-4x+m')),
        li(r'Sätt in punkten \((2,\ 1)\) och lös ut \(m\)', mt(r'1=-4\cdot2+m\quad\Rightarrow\quad m=9'))],
       r'\(y=-4x+9\)', 'Sätt in k = −4 och punktens koordinater i y = kx + m.', svar='y=-4x+9')

    UT(VIL, 1, p(r'En linjär funktion har \(f(0)=7\) och \(f(2)=13\). Bestäm \(f(x)\).'),
       [li(MM, p(r'\(f(0)=7\) ger \(m=7\).')),
        li(KF, mt(r'k=\frac{13-7}{2-0}=3'))],
       r'\(f(x)=3x+7\)', 'f(0) är värdet där grafen skär y-axeln.', svar='f(x)=3x+7')

    f = linje(2, -3)
    UT(TP, 1, p('En rät linje går genom två punkter med heltalskoordinater.')
       + gr([(f, BLA, -1, 4)], -2, 4, -5, 5, r_(-2, 4, 1), r_(-5, 5, 1), 'En rät linje genom (0, −3) och (2, 1)',
            punkter=[(0, -3, '', 0, 0, 'start'), (2, 1, '', 0, 0, 'start')])
       + p('Bestäm ekvationen för linjen i figuren.'),
       [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ -3)\), så \(m=-3\).')),
        li(KF + r', med punkterna \((0,\ -3)\) och \((2,\ 1)\)', mt(r'k=\frac{1-(-3)}{2-0}=\frac42=2'))],
       r'\(y=2x-3\)', 'Läs av var linjen skär y-axeln. Hur mycket ökar y när x ökar med 1?', svar='y=2x-3')

    UT(MOD, 1, p(r'Ett gym kostar 200 kr i medlemsavgift och 40 kr per träningspass. Skriv en funktion för kostnaden \(K(x)\) kr för \(x\) pass.'),
       [li(LM, p(r'Kostnaden ökar med 40 kr per pass, så \(k=40\). Den fasta avgiften är 200 kr, så \(m=200\).')),
        li('Skriv funktionen', mt(r'K(x)=40x+200'))],
       r'\(K(x)=40x+200\)', 'Vilket belopp ökar för varje pass, och vilket belopp betalar man alltid?', svar='K(x)=40x+200')

    K(MOD, 1, p('En pool fylls med vatten lika fort hela tiden. Efter 2 timmar är vattendjupet 28 cm och efter 5 timmar 64 cm. Hur många cm stiger vattnet per timme?'),
      [li(KF, mt(r'k=\frac{64-28}{5-2}=\frac{36}{3}=12')),
       li('Tolkning', p('Vattnet stiger 12 cm per timme.'))],
      r'Vattnet stiger 12 cm per timme.', 'Hur mycket stiger vattnet på de 3 timmarna mellan mätningarna?', 12)

    K(TP, 1, p(r'En rät linje går genom \((-2,\ 9)\) och \((2,\ -3)\). Bestäm riktningskoefficienten \(k\).'),
      [li(KF, mt(r'k=\frac{-3-9}{2-(-2)}=\frac{-12}{4}=-3'))],
      r'\(k=-3\)', 'Dela ändringen i y med ändringen i x. Var noga med tecknen.', -3)

    UT(VIL, 1, p(r'Bestäm ekvationen för den linje som är parallell med \(y=-x+4\) och går genom origo.'),
       [li(PAR, p(r'Linjen \(y=-x+4\) har \(k=-1\), så den nya linjen har också \(k=-1\).')),
        li(MM, p(r'Linjen går genom origo, så \(m=0\).') + mt(r'y=-x'))],
       r'\(y=-x\)', 'Vad har parallella linjer gemensamt? Vad är m för en linje genom origo?', svar='y=-x')

    r = r'\(y=-2x+4\)'
    K(TP, 1, p(r'Vilken linje går genom både \((0,\ 4)\) och \((2,\ 0)\)?'),
      [li(MM, p(r'Punkten \((0,\ 4)\) ger \(m=4\).')),
       li(KF, mt(r'k=\frac{0-4}{2-0}=-2'))],
      r, 'Vilket m ger punkten på y-axeln? Är linjen växande eller avtagande?', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\(y=2x+4\)', r'Den linjen är växande. Med \(x=2\) blir \(y=8\), inte 0.'),
           (r'\(y=-0{,}5x+4\)', r'Med \(x=2\) blir \(y=3\). Riktningskoefficienten är \(\frac{\Delta y}{\Delta x}\), inte \(\frac{\Delta x}{\Delta y}\).'),
           (r, None),
           (r'\(y=4x-2\)', r'Här har \(k\) och \(m\) bytt plats. Med \(x=0\) blir \(y=-2\), inte 4.')])

    UT(MOD, 1, p('Tabellen visar ett linjärt samband.')
       + tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(y\)', '5', '8', '11', '14']])
       + p('Bestäm sambandets formel.'),
       [li(MM, p(r'När \(x=0\) är \(y=5\), så \(m=5\).')),
        li(KF, p(r'\(y\) ökar med 3 när \(x\) ökar med 1.') + mt(r'k=\frac{8-5}{1-0}=3'))],
       r'\(y=3x+5\)', 'Vilket y-värde hör till x = 0? Hur mycket ökar y för varje steg?', svar='y=3x+5')

    K(MOD, 1, p('Ett släp kostar 150 kr att hyra i en dag och 250 kr i två dagar. Priset ökar lika mycket för varje dag. Vad kostar det att hyra släpet i tre dagar?'),
      [li(KF, mt(r'k=\frac{250-150}{2-1}=100') + p('Priset ökar med 100 kr per dag.')),
       li('Lägg till en dag', mt(r'250+100=350'))],
      r'Tre dagar kostar 350 kr.', 'Hur mycket dyrare blir det för varje extra dag?', 350, enhet='kr')

    # ================================================================== nivå 2
    UT(TP, 2, p(r'Bestäm ekvationen för linjen genom \((-2,\ 2)\) och \((4,\ 5)\).'),
       [li(KF, mt(r'k=\frac{5-2}{4-(-2)}=\frac36=0{,}5')),
        li(r'Sätt in \((4,\ 5)\) och lös ut \(m\)', mt(r'5=0{,}5\cdot4+m\quad\Rightarrow\quad m=3')),
        li(r'Kontroll med \((-2,\ 2)\)', mt(r'0{,}5\cdot(-2)+3=2'))],
       r'\(y=0{,}5x+3\)', 'Räkna ut k. Sätt sedan in den punkt som ger enklast räkning.', svar='y=0.5x+3')

    UT(TP, 2, p(r'En rät linje går genom \((2,\ -1)\) och \((5,\ -7)\). Bestäm linjens ekvation.'),
       [li(KF, mt(r'k=\frac{-7-(-1)}{5-2}=\frac{-6}{3}=-2')),
        li(r'Sätt in \((2,\ -1)\) och lös ut \(m\)', mt(r'-1=-2\cdot2+m\quad\Rightarrow\quad m=3')),
        li(r'Kontroll med \((5,\ -7)\)', mt(r'-2\cdot5+3=-7'))],
       r'\(y=-2x+3\)', r'Var noga med minustecknen när du räknar Δy.', svar='y=-2x+3')

    UT(VIL, 2, p(r'En linjär funktion har \(f(-2)=-1\) och \(f(2)=5\). Bestäm \(f(x)\).'),
       [li(KF, p(r'Punkterna är \((-2,\ -1)\) och \((2,\ 5)\).') + mt(r'k=\frac{5-(-1)}{2-(-2)}=\frac64=1{,}5')),
        li(r'Sätt in \((2,\ 5)\) och lös ut \(m\)', mt(r'5=1{,}5\cdot2+m\quad\Rightarrow\quad m=2'))],
       r'\(f(x)=1{,}5x+2\)', r'f(−2) = −1 betyder att punkten (−2, −1) ligger på grafen.', svar='f(x)=1.5x+2')

    UT(VIL, 2, p(r'Bestäm ekvationen för den linje som är vinkelrät mot \(y=3x+1\) och går genom \((3,\ 2)\).'),
       [li(VR, mt(r'3\cdot k=-1\quad\Rightarrow\quad k=-\frac13')),
        li(r'Sätt in \((3,\ 2)\) och lös ut \(m\)', mt(r'2=-\frac13\cdot3+m\quad\Rightarrow\quad m=3'))],
       r'\(y=-\dfrac13x+3\)', 'Produkten av riktningskoefficienterna för två vinkelräta linjer är −1.', svar='y=-1/3*x+3')

    f = linje(-15, 120)
    UT(MOD, 2, p(r'En tank töms lika fort hela tiden. Grafen visar volymen \(V\) liter vatten i tanken \(t\) minuter efter att tömningen började.')
       + gr([(f, BLA, 0, 8)], 0, 9, 0, 140, r_(0, 9, 1), r_(0, 140, 20), 'En avtagande rät linje från (0, 120) till (8, 0)',
            xl='t (min)', yl='V (liter)', punkter=[(0, 120, '', 0, 0, 'start'), (8, 0, '', 0, 0, 'start')])
       + p(r'Bestäm en formel för \(V(t)\).'),
       [li(MM, p(r'Vid \(t=0\) är volymen 120 liter, så \(m=120\).')),
        li(KF, p(r'Tanken är tom efter 8 minuter.') + mt(r'k=\frac{0-120}{8-0}=-15')),
        li('Tolkning', p('Tanken töms med 15 liter per minut.') + mt(r'V(t)=-15t+120'))],
       r'\(V(t)=-15t+120\)', 'Läs av startvolymen och när tanken är tom.', svar='V(t)=-15t+120', formaga=('modellering', 'procedur'))

    K(MOD, 2, p('En fjäder är 25 cm lång när en vikt på 3 kg hänger i den och 33 cm lång med 7 kg. Längden ökar linjärt med vikten. Hur lång är fjädern utan vikt?'),
      [li(KF, mt(r'k=\frac{33-25}{7-3}=2') + p('Fjädern blir 2 cm längre för varje kg.')),
       li(r'Sätt in \((3,\ 25)\) i \(y=kx+m\)', mt(r'25=2\cdot3+m\quad\Rightarrow\quad m=19')),
       li('Tolkning', p(r'\(m\) är längden när vikten är 0 kg.'))],
      r'Fjädern är 19 cm lång utan vikt.', 'Hur mycket längre blir fjädern per kg? Räkna sedan bakåt till 0 kg.', 19, enhet='cm')

    K(MOD, 2, p('Ett flygplan stiger lika fort hela tiden. 2 minuter efter att mätningen startade är höjden 1 500 m, och efter 6 minuter är den 3 900 m. Vilken höjd hade planet när mätningen startade?'),
      [li(KF, mt(r'k=\frac{3900-1500}{6-2}=600') + p('Planet stiger 600 m per minut.')),
       li(r'Räkna bakåt 2 minuter från \(t=2\)', mt(r'1500-2\cdot600=300'))],
      r'Höjden var 300 m.', 'Hur många meter stiger planet per minut? Gå sedan tillbaka till tiden 0.', 300, enhet='m')

    UT(TP, 2, p(r'En rät linje skär \(x\)-axeln där \(x=6\) och \(y\)-axeln där \(y=-3\). Bestäm linjens ekvation.'),
       [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ -3)\), så \(m=-3\).')),
        li(KF + r', med \((0,\ -3)\) och \((6,\ 0)\)', mt(r'k=\frac{0-(-3)}{6-0}=\frac36=0{,}5'))],
       r'\(y=0{,}5x-3\)', 'Skriv skärningarna med axlarna som två punkter.', svar='y=0.5x-3')

    K(VIL, 2, p(r'Linjen \(y=kx+5\) går genom punkten \((4,\ -3)\). Bestäm \(k\).'),
      [li(r'Sätt in punkten i \(y=kx+m\) med \(m=5\)', mt(r'-3=k\cdot4+5')),
       li(r'Lös ut \(k\)', mt(r'4k=-8\quad\Rightarrow\quad k=-2'))],
      r'\(k=-2\)', 'Sätt in x = 4 och y = −3 i ekvationen.', -2)

    r = r'\(K(x)=0{,}5x+99\)'
    K(MOD, 2, p(r'Ett abonnemang kostar 99 kr per månad plus 0,50 kr per sms. Vilken funktion beskriver månadskostnaden \(K(x)\) kr när man skickar \(x\) sms?'),
      [li(LM, p(r'Kostnaden ökar med 0,50 kr per sms, så \(k=0{,}5\). Den fasta avgiften är 99 kr, så \(m=99\).'))],
      r, 'Vilket tal hör ihop med x, och vilket betalar man även utan sms?', r, fmt='text', formaga=('modellering', 'begrepp'),
      alt=[(r'\(K(x)=99x+0{,}5\)', 'Här har talen bytt plats. Då skulle varje sms kosta 99 kr.'),
           (r'\(K(x)=99{,}5x\)', 'Den fasta avgiften betalas en gång i månaden, inte för varje sms.'),
           (r, None),
           (r'\(K(x)=0{,}5x-99\)', 'Den fasta avgiften ska läggas till, inte dras bort.')])

    # ================================================================== nivå 3
    UT(VIL, 3, p(r'En linjär funktion \(f(x)=kx+m\) uppfyller \(f(1)+f(3)=2\) och \(f(5)=10\). Bestäm \(f(x)\).'),
       [li(r'Skriv villkoren med \(f(x)=kx+m\)', mt(r'(k+m)+(3k+m)=2\quad\Rightarrow\quad 4k+2m=2\quad\Rightarrow\quad 2k+m=1') + mt(r'5k+m=10')),
        li(r'Subtrahera den första ekvationen från den andra', mt(r'3k=9\quad\Rightarrow\quad k=3')),
        li(r'Lös ut \(m\)', mt(r'2\cdot3+m=1\quad\Rightarrow\quad m=-5')),
        li('Kontroll', mt(r'f(1)+f(3)=-2+4=2,\qquad f(5)=15-5=10'))],
       r'\(f(x)=3x-5\)', 'Skriv f(1), f(3) och f(5) med k och m. Då får du ett ekvationssystem.', svar='f(x)=3x-5',
       formaga=('procedur', 'problemlösning'))

    K(MOD, 3, p('En bil startar med full tank. Efter 100 km finns 38 liter bensin kvar och efter 250 km 26 liter. Förbrukningen är lika stor hela tiden. Hur långt kan bilen köra på en full tank?'),
      [li(KF, mt(r'k=\frac{26-38}{250-100}=\frac{-12}{150}=-0{,}08') + p('Bilen gör av med 0,08 liter per km.')),
       li(LM + r'. Bestäm \(m\) med \((100,\ 38)\)', mt(r'38=-0{,}08\cdot100+m\quad\Rightarrow\quad m=46') + p('En full tank rymmer 46 liter.')),
       li(r'Tanken är tom när \(y=0\)', mt(r'-0{,}08x+46=0\quad\Rightarrow\quad x=\frac{46}{0{,}08}=575'))],
      r'Bilen kan köra 575 km.', 'Räkna ut förbrukningen per km och hur mycket som fanns i tanken från början.', 575, enhet='km',
      formaga=('modellering', 'problemlösning'))

    K(TP, 3, p(r'Punkterna \((-1,\ 2)\), \((3,\ 10)\) och \((5,\ t)\) ligger på samma räta linje. Bestäm \(t\).'),
      [li(KF, mt(r'k=\frac{10-2}{3-(-1)}=2')),
       li(r'Sätt in \((3,\ 10)\) och lös ut \(m\)', mt(r'10=2\cdot3+m\quad\Rightarrow\quad m=4')),
       li(r'Sätt in \(x=5\)', mt(r't=2\cdot5+4=14'))],
      r'\(t=14\)', 'Bestäm linjen genom de två kända punkterna.', 14, formaga=('procedur', 'problemlösning'))

    UT(VIL, 3, p(r'Bestäm ekvationen för den linje som går genom \((4,\ 1)\) och är vinkelrät mot linjen genom \((0,\ 0)\) och \((2,\ 4)\).'),
       [li(KF + ' för den givna linjen', mt(r'k_1=\frac{4-0}{2-0}=2')),
        li(VR, mt(r'2\cdot k=-1\quad\Rightarrow\quad k=-0{,}5')),
        li(r'Sätt in \((4,\ 1)\) och lös ut \(m\)', mt(r'1=-0{,}5\cdot4+m\quad\Rightarrow\quad m=3'))],
       r'\(y=-0{,}5x+3\)', 'Räkna först ut k för linjen genom origo. Vilket k har en linje som är vinkelrät mot den?', svar='y=-0.5x+3',
       formaga=('procedur', 'problemlösning'))

    K(MOD, 3, p(r'Taxi A kostar 50 kr plus 15 kr per km. Taxi B kostar 95 kr plus 12 kr per km. För vilken sträcka kostar resorna lika mycket?'),
      [li(LM, mt(r'A(x)=15x+50,\qquad B(x)=12x+95')),
       li(SKP, mt(r'15x+50=12x+95\quad\Rightarrow\quad 3x=45\quad\Rightarrow\quad x=15')),
       li('Kontroll', mt(r'A(15)=275,\qquad B(15)=275'))],
      r'Resorna kostar lika mycket för 15 km.', 'Skriv en funktion för varje taxi och sätt dem lika.', 15, enhet='km',
      formaga=('modellering', 'procedur'))

    # ================================================================== nivå 4
    K(VIL, 4, p(r'Linjen \(y=kx+6\) bildar tillsammans med de positiva koordinataxlarna en triangel med arean 12 areaenheter. Bestäm \(k\).'),
      [li(MM, p(r'Linjen skär \(y\)-axeln i \((0,\ 6)\). Triangelns höjd är 6.')),
       li(XAX, mt(r'kx+6=0\quad\Rightarrow\quad x=-\frac6k') + p(r'Skärningen ska ligga på den positiva \(x\)-axeln, så \(k<0\).')),
       li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'\frac{1}{2}\cdot\left(-\frac6k\right)\cdot6=12\quad\Rightarrow\quad -\frac{18}{k}=12\quad\Rightarrow\quad k=-1{,}5')),
       li('Kontroll', p(r'\(y=-1{,}5x+6\) skär \(x\)-axeln i \(x=4\), och arean är \(\frac{4\cdot6}{2}=12\).'))],
      r'\(k=-1{,}5\)', 'Var skär linjen x-axeln? Uttryck triangelns bas med k.', -1.5, formaga=('problemlösning', 'procedur'))

    K(MOD, 4, p('Ljus A är 26 cm långt och brinner ner 2 cm per timme. Ljus B tänds samtidigt. Efter 1 timme är det 27 cm och efter 3 timmar 21 cm. Efter hur lång tid är ljusen lika långa?'),
      [li(KF + ' för ljus B', mt(r'k=\frac{21-27}{3-1}=-3')),
       li(r'Sätt in \((1,\ 27)\) och lös ut \(m\)', mt(r'27=-3\cdot1+m\quad\Rightarrow\quad m=30') + mt(r'A(t)=-2t+26,\qquad B(t)=-3t+30')),
       li(SKP, mt(r'-2t+26=-3t+30\quad\Rightarrow\quad t=4')),
       li('Kontroll', mt(r'A(4)=18,\qquad B(4)=18'))],
      r'Ljusen är lika långa efter 4 timmar.', 'Bestäm en formel för ljus B. När har ljusen samma längd?', 4, enhet='h',
      formaga=('modellering', 'problemlösning'))

    K(TP, 4, p(r'Linjen genom punkterna \((2,\ a)\) och \((a,\ 8)\) har riktningskoefficienten 3. Bestäm \(a\).'),
      [li(KF, mt(r'\frac{8-a}{a-2}=3')),
       li(r'Lös ut \(a\)', mt(r'8-a=3(a-2)\quad\Rightarrow\quad 8-a=3a-6\quad\Rightarrow\quad 4a=14\quad\Rightarrow\quad a=3{,}5')),
       li('Kontroll', mt(r'\frac{8-3{,}5}{3{,}5-2}=\frac{4{,}5}{1{,}5}=3'))],
      r'\(a=3{,}5\)', 'Ställ upp k med båda punkterna och sätt uttrycket lika med 3.', 3.5, formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    UT(VIL, 5, p(r'En linjär funktion \(f(x)=kx+m\) uppfyller \(f(2x)=2f(x)+5\) för alla \(x\) och \(f(1)=1\). Bestäm \(f(x)\).'),
       [li(r'Skriv båda leden med \(f(x)=kx+m\)', mt(r'f(2x)=2kx+m,\qquad 2f(x)+5=2kx+2m+5')),
        li(r'Leden är lika för alla \(x\), så konstanttermerna är lika', mt(r'm=2m+5\quad\Rightarrow\quad m=-5')),
        li(r'Använd \(f(1)=1\)', mt(r'k-5=1\quad\Rightarrow\quad k=6')),
        li('Kontroll', mt(r'f(2x)=12x-5,\qquad 2f(x)+5=12x-10+5=12x-5'))],
       r'\(f(x)=6x-5\)', 'Skriv f(2x) och 2f(x) + 5 med k och m. Vad måste gälla för att de ska vara lika för alla x?', svar='f(x)=6x-5',
       formaga=('problemlösning', 'resonemang'))

    f, g = linje(2, 1), linje(-1, 7)
    UT(VIL, 5, p(r'Linjerna \(y=2x+1\) och \(y=-x+7\) bildar tillsammans med \(y\)-axeln en triangel.')
       + gr([(f, BLA, -0.5, 3.5), (g, BLA, -0.5, 5.5)], -0.8, 6, -0.8, 9, r_(0, 6, 1), r_(0, 8, 1),
            'Triangeln mellan linjerna y = 2x + 1, y = −x + 7 och y-axeln', fyll=[(0, 1), (0, 7), (2, 5)],
            texter=[(4.4, 8.4, 'y = 2x + 1', BLA), (5.0, 3.5, 'y = −x + 7', BLA)])
       + p('En rät linje genom det hörn där de två linjerna skär varandra delar triangeln i två delar med lika stor area. Bestäm ekvationen för den linjen.'),
       [li(SKP, mt(r'2x+1=-x+7\quad\Rightarrow\quad x=2,\ y=5') + p(r'Hörnen är \((0,\ 1)\), \((0,\ 7)\) och \((2,\ 5)\).')),
        li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', p(r'Med sidan på \(y\)-axeln som bas är höjden avståndet 2 från \(y\)-axeln till hörnet \((2,\ 5)\). '
                                                          r'Två trianglar med samma höjd har lika stor area om baserna är lika långa. '
                                                          r'Linjen ska därför gå genom mittpunkten på sidan mellan \((0,\ 1)\) och \((0,\ 7)\).')),
        li(r'Mittpunktsformeln: \(\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2}\right)\)', mt(r'\left(\frac{0+0}{2},\ \frac{1+7}{2}\right)=(0,\ 4)')),
        li(KF + r', genom \((0,\ 4)\) och \((2,\ 5)\)', mt(r'k=\frac{5-4}{2-0}=0{,}5') + mt(r'y=0{,}5x+4'))],
       r'\(y=0{,}5x+4\)', 'Bestäm hörnen. Var på sidan längs y-axeln ska linjen träffa för att de två delarna ska få samma area?',
       svar='y=0.5x+4', formaga=('problemlösning', 'resonemang'))


bygg()
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
