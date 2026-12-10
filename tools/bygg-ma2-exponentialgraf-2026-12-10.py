r"""Påfyllnad Ma2 exponentialgraf (10 december 2026), omgång 23 i den löpande Ma2-påfyllnaden.

Området hade 49 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): läsa av
värden och förändringsfaktor i grafer, negativa \(x\), flerval om formel, graf och tabell, fördubblings- och halveringstid,
procentuell förändring ur två punkter, formel ur graf, grafen som närmar sig \(x\)-axeln, sparande, abonnenter, sönderfall,
Lisas felaktiga mittpunktsgissning, skärningspunkt mellan en växande och en avtagande graf och konstanten \(D\) ur en
skärningspunkt. Inga svar upprepar ett annat kort i området. Alla svar räknas om här.
Logg: agent/MA2_EXPONENTIALGRAF_2026-12-10.md.

  python tools/bygg-ma2-exponentialgraf-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, tt, tal, BLA, ORA, ROD, GRA  # noqa: E402

G = Omgang('exponentialgraf', 2, K2ABC, 'ma2 exponentialgraf 2026-12-10')
K = G.K
TT, AV, JF = 'Tolka tillväxt och avtagande', 'Avläsa exponentialgrafer', 'Jämföra och tolka exponentialgrafer'
EXP = r'Exponentialfunktion: \(f(x)=C\cdot a^x\), där \(C=f(0)\) är startvärdet och \(a\) är förändringsfaktorn'
FAK = r'Förändringsfaktorn: \(a=\dfrac{f(x+1)}{f(x)}\)'
PROC = r'Förändringsfaktor och procent: \(a=1+\dfrac{p}{100}\) vid ökning och \(a=1-\dfrac{p}{100}\) vid minskning'


def r_(a, b, s):
    return [round(a + i * s, 6) for i in range(int(round((b - a) / s)) + 1)]


def gr(kurvor, x0, x1, y0, y1, xt, yt, label, punkter=(), texter=(), streck=(), xl='x', yl='y', W=380, H=290, ml=46):
    """Graf där talen på axlarna aldrig täcks av en kurva.

    Står y-axeln inne i bilden får varje tal en vit ruta bakom sig (ritad före kurvorna), så att rutnätet inte ser ut som
    ett minustecken, och talet placeras på den sida av axeln där ingen kurva går. Där kurvan korsar axeln vid ett
    tal utelämnas det talet."""
    Pl = Plot(x0, x1, y0, y1, W=W, H=H, ml=ml).axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl, siffror=False)
    del Pl.ut[-2:]  # axeltexterna ritas sist med vit kant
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
        if not (vanster or hoger):  # kurvan korsar axeln just där: talet utelämnas, grannarna visar skalan
            continue
        if vanster:
            xr, xt_, anc = ay - 10 - w, ay - 8, 'end'
        else:
            xr, xt_, anc = ay + 6, ay + 8, 'start'
        if inne:
            Pl.ut.append(f'<rect x="{xr:.1f}" y="{yy - 8:.1f}" width="{w + 4:.1f}" height="16" fill="#fff"/>')
        etiketter.append(tt(xt_, yy + 4.5, tal(v), 13, anc, halo=True))
    for st in streck:
        Pl.streck(*st)
    for fk, color, ka, kb in kurvor:
        Pl.kurva(fk, ka, kb, color)
    for x, y, t, dx, dy, anc in punkter:
        Pl.punkt(x, y, t, dx, dy, ORA, anc)
    for x, y, t, color in texter:
        Pl.text(x, y, t, color, bold=True)
    Pl.ut += [tt(Pl.X(v), ax + 18, tal(v), 13, halo=True) for v in xt if v != 0]
    Pl.ut += etiketter
    Pl.ut.append(tt(Pl.X(x1) + 8, ax - 9, xl, 14, 'end', italic=len(xl) == 1, halo=True))
    Pl.ut.append(tt(ay + 9, Pl.Y(y1) - 2, yl, 14, 'start', italic=len(yl) == 1, halo=True))
    return Pl.svg(label)


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def ok(f, *par):
    for x, y in par:
        assert abs(f(x) - y) < 1e-9, (x, f(x), y)


def bygg():
    # ================================================================== nivå 1
    f = lambda x: 5 * 2 ** x  # noqa: E731
    ok(f, (0, 5), (3, 40))
    K(AV, 1, p(r'Grafen visar hur antalet celler i en odling växer. Antalet anges i tusental och tiden \(x\) i timmar.')
      + gr([(f, BLA, 0, 3.4)], 0, 3.6, 0, 52, r_(0, 3, 1), r_(0, 50, 10), 'En växande exponentialgraf som börjar i 5 och går genom (3, 40)',
           xl='x (h)', yl='tusental')
      + p('Hur många tusen celler finns det efter 3 timmar?'),
      [li(r'Läs av grafen där \(x=3\)', p(r'Gå upp från \(x=3\) till grafen och vidare åt vänster till \(y\)-axeln.')),
       li(r'Kontroll med \(f(x)=5\cdot2^x\), som har startvärdet 5 och fördubblas varje timme', mt(r'f(3)=5\cdot2^3=5\cdot8=40'))],
      'Det finns 40 tusen celler efter 3 timmar.', r'Leta upp \(x=3\) på \(x\)-axeln och gå rakt upp till grafen.',
      40, formaga=('begrepp',))

    f = lambda x: 25 * 0.4 ** x  # noqa: E731
    ok(f, (0, 25), (1, 10), (2, 4))
    K(TT, 1, p(r'Grafen visar en exponentialfunktion \(f(x)=C\cdot a^x\). Tre punkter på grafen är utritade.')
      + gr([(f, BLA, 0, 3.4)], 0, 3.6, 0, 28, r_(0, 3, 1), r_(0, 25, 5), 'En avtagande exponentialgraf genom (0, 25), (1, 10) och (2, 4)',
           punkter=[(0, 25, '(0, 25)', 10, 4, 'start'), (1, 10, '(1, 10)', 8, -8, 'start'), (2, 4, '(2, 4)', 6, -10, 'start')])
      + p(r'Med vilket tal multipliceras \(y\)-värdet när \(x\) ökar med 1?'),
      [li(FAK, mt(r'a=\frac{f(1)}{f(0)}=\frac{10}{25}=0{,}4')),
       li('Kontroll med nästa steg', mt(r'\frac{f(2)}{f(1)}=\frac{4}{10}=0{,}4'))],
      r'\(y\)-värdet multipliceras med 0,4.', 'Dividera ett y-värde med y-värdet steget innan.', 0.4, formaga=('begrepp',))

    r = r'\(f(x)=4\cdot0{,}95^x\)'
    K(TT, 1, p('Vilken av funktionerna har en avtagande graf?'),
      [li(EXP, p(r'Grafen är avtagande när förändringsfaktorn \(a\) ligger mellan 0 och 1. Startvärdet \(C\) avgör inte det.')),
       li(r'Jämför förändringsfaktorerna', p(r'Bara \(f(x)=4\cdot0{,}95^x\) har \(a\lt1\). De andra har \(a=1{,}05\), \(a=2\) och \(a=1{,}1\).'))],
      r, 'Titta på talet som står i basen, inte på talet framför.', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(f(x)=0{,}5\cdot2^x\)', r'Talet 0,5 är startvärdet. Förändringsfaktorn är 2, så grafen växer.'),
           (r'\(f(x)=3\cdot1{,}05^x\)', r'Förändringsfaktorn 1,05 är större än 1, så funktionen ökar med 5 % per steg.'),
           (r, None),
           (r'\(f(x)=0{,}9\cdot1{,}1^x\)', r'Startvärdet 0,9 är mindre än 1, men förändringsfaktorn 1,1 gör att grafen växer.')])

    K(AV, 1, p(r'Värdet av en tavla \(t\) år efter att den köptes är \(V(t)=12\,000\cdot1{,}04^t\) kronor. '
               r'Grafen till \(V\) ritas. I vilken punkt skär grafen \(V\)-axeln? Ange \(V\)-värdet.'),
      [li(r'Grafen skär \(V\)-axeln där \(t=0\)', mt(r'V(0)=12\,000\cdot1{,}04^0=12\,000\cdot1')),
       li(EXP, p(r'Skärningen med \(V\)-axeln är startvärdet \(C=12\,000\).'))],
      r'Grafen skär \(V\)-axeln där \(V=12\,000\).', r'Vilket \(t\)-värde har alla punkter på \(V\)-axeln? Vad blir \(1{,}04^0\)?',
      12000, formaga=('begrepp',))

    fa, fb, fc = (lambda x: 4 * 1.3 ** x), (lambda x: 4 * 0.8 ** x), (lambda x: 4 * 1.6 ** x)  # noqa: E731
    r = 'Graf C'
    K(JF, 1, p(r'Figuren visar graferna till \(f(x)=4\cdot1{,}3^x\), \(g(x)=4\cdot1{,}6^x\) och \(h(x)=4\cdot0{,}8^x\). '
               r'Alla tre har startvärdet 4.')
      + gr([(fa, BLA, 0, 4), (fb, ROD, 0, 4), (fc, ORA, 0, 3.4)], 0, 4.4, 0, 22, r_(0, 4, 1), r_(0, 20, 5),
           'Tre exponentialgrafer som alla börjar i 4: A växer långsamt, B avtar och C växer snabbast',
           texter=[(4.15, fa(4) + 2.4, 'A', BLA), (4.15, fb(4) + 2.2, 'B', ROD), (3.62, 19.6, 'C', ORA)])
      + p(r'Vilken graf hör till \(g\)?'),
      [li(EXP, p(r'Startvärdet är lika, så det är förändringsfaktorn som skiljer graferna åt.')),
       li(r'Störst förändringsfaktor ger brantast graf', p(r'\(g\) har \(a=1{,}6\), den största faktorn. Graf C växer snabbast, så den hör till \(g\).'))],
      r'Graf C hör till \(g\).', 'Alla börjar i samma punkt. Vilken funktion växer snabbast?', r, fmt='text', formaga=('begrepp',),
      alt=[('Graf A', r'Graf A växer, men långsammare än C. Den hör till \(f\) med faktorn 1,3.'),
           ('Graf B', r'Graf B avtar. Den hör till \(h\), som har förändringsfaktorn 0,8.'),
           (r, None)])

    K(TT, 1, p(r'Grafen till \(f(x)=50\cdot1{,}35^x\) är växande. Med hur många procent ökar funktionsvärdet när \(x\) ökar med 1?'),
      [li(PROC, mt(r'1{,}35=1+0{,}35')),
       li('Skriv ökningen i procent', mt(r'0{,}35=35\,\%'))],
      'Funktionsvärdet ökar med 35 %.', r'Förändringsfaktorn är 1,35. Hur mycket mer än 1 är det?', 35, enhet='%', formaga=('begrepp',))

    f = lambda x: 6 * 0.5 ** x  # noqa: E731
    r = r'\(y=6\cdot0{,}5^x\)'
    K(AV, 1, p('Figuren visar grafen till en exponentialfunktion.')
      + gr([(f, BLA, 0, 4)], 0, 4.4, 0, 7.5, r_(0, 4, 1), r_(0, 7, 1), 'En avtagande exponentialgraf genom (0, 6), (1, 3) och (2, 1,5)')
      + p('Vilken formel hör till grafen?'),
      [li(EXP, p(r'Grafen skär \(y\)-axeln i 6, så \(C=6\).')),
       li(FAK, mt(r'a=\frac{3}{6}=0{,}5'))],
      r, r'Var skär grafen \(y\)-axeln? Vad händer med \(y\) när \(x\) ökar från 0 till 1?', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(y=6\cdot1{,}5^x\)', r'Med faktorn 1,5 skulle grafen växa, men den avtar.'),
           (r'\(y=0{,}5\cdot6^x\)', r'Den här grafen börjar i 0,5 och växer snabbt. Startvärdet och faktorn har bytt plats.'),
           (r, None),
           (r'\(y=3\cdot0{,}5^x\)', r'Grafen går genom \((1,\ 3)\), men startvärdet är \(y\)-värdet där \(x=0\), och det är 6.')])

    f = lambda x: 4 * 2 ** x  # noqa: E731
    ok(f, (-2, 1), (1, 8))
    K(AV, 1, p(r'Grafen visar \(f(x)=4\cdot2^x\) för \(-3\le x\le1\).')
      + gr([(f, BLA, -3, 1.05)], -3.4, 1.6, 0, 8.6, r_(-3, 1, 1), r_(0, 8, 1), 'En växande exponentialgraf genom (−2, 1), (0, 4) och (1, 8)')
      + p(r'Läs av \(f(-2)\).'),
      [li(r'Läs av grafen där \(x=-2\)', p(r'Grafen går genom \((-2,\ 1)\).')),
       li(r'Kontroll: \(2^{-2}=\dfrac1{2^2}\)', mt(r'f(-2)=4\cdot\frac14=1'))],
      r'\(f(-2)=1\)', r'Exponentialfunktioner finns också för negativa \(x\). Leta upp \(x=-2\) till vänster om \(y\)-axeln.', 1,
      formaga=('begrepp',))

    f = lambda x: 64 * 0.5 ** x  # noqa: E731
    K(TT, 1, p('Grafen visar hur massan av ett radioaktivt ämne minskar. Massan halveras varje dygn.')
      + gr([(f, BLA, 0, 4)], 0, 4.8, 0, 70, r_(0, 4, 1), r_(0, 64, 8), 'En avtagande exponentialgraf som börjar i 64 och halveras för varje steg',
           xl='dygn', yl='massa (g)')
      + p('Hur många gram finns kvar efter ett dygn?'),
      [li(r'Läs av grafen där \(x=1\)', p('Grafen går genom \\((1,\\ 32)\\).')),
       li(r'Kontroll med halvering: \(m(x)=64\cdot0{,}5^x\)', mt(r'm(1)=64\cdot0{,}5=32'))],
      'Efter ett dygn finns 32 g kvar.', 'Massan i början står där grafen skär den vänstra axeln. Vad är hälften av den?',
      32, enhet='g', formaga=('begrepp',))

    f = lambda x: 2 * 3 ** x  # noqa: E731
    ok(f, (2, 18))
    K(AV, 1, p(r'Grafen visar \(f(x)=2\cdot3^x\). Punkten \(P\) ligger på grafen och har \(x\)-koordinaten 2.')
      + gr([(f, BLA, 0, 2.6)], 0, 2.8, 0, 22, r_(0, 2, 1), r_(0, 20, 2), 'En växande exponentialgraf med punkten P där x = 2',
           punkter=[(2, 18, 'P', -14, -6, 'end')])
      + p(r'Bestäm \(y\)-koordinaten för \(P\).'),
      [li(r'Sätt in \(x=2\) i \(f(x)=2\cdot3^x\)', mt(r'f(2)=2\cdot3^2=2\cdot9=18')),
       li('Jämför med figuren', p(r'Punkten \(P\) ligger vid \(y=18\) på \(y\)-axeln.'))],
      r'\(P\) har \(y\)-koordinaten 18.', r'Beräkna \(f(2)\). Kvadrera först, multiplicera med 2 sedan.', 18)

    K(TT, 1, p(r'Grafen till en exponentialfunktion skär \(y\)-axeln i 60. Förändringsfaktorn är 0,95. Bestäm \(f(1)\).'),
      [li(EXP, mt(r'f(x)=60\cdot0{,}95^x')),
       li(r'Sätt in \(x=1\)', mt(r'f(1)=60\cdot0{,}95=57'))],
      r'\(f(1)=57\)', r'Skriv först funktionen. Startvärdet är där grafen skär \(y\)-axeln.', 57)

    r = r'\(2,\ 4,\ 8,\ 16\)'
    K(TT, 1, p(r'Fyra tabeller visar \(y\)-värdena för \(x=0,\ 1,\ 2\) och 3. Vilken tabell kan höra till en exponentialfunktion?'),
      [li(FAK, p(r'Hos en exponentialfunktion är kvoten mellan två \(y\)-värden i följd alltid densamma.')),
       li('Kontrollera kvoterna', mt(r'\frac42=\frac84=\frac{16}8=2'))],
      r'Tabellen med \(y\)-värdena \(2,\ 4,\ 8,\ 16\).', 'Undersök om y-värdet multipliceras med samma tal i varje steg.', r, fmt='text',
      formaga=('begrepp',),
      alt=[(r'\(1,\ 3,\ 5,\ 7\)', r'Här ökar \(y\) med 2 i varje steg. Det är en linjär funktion.'),
           (r'\(1,\ 4,\ 9,\ 16\)', r'Det är kvadrattalen \((x+1)^2\). Kvoterna 4, 2,25 och 1,8 är olika.'),
           (r, None),
           (r'\(10,\ 8,\ 6,\ 4\)', r'Här minskar \(y\) med 2 i varje steg. Det är en linjär funktion.')])

    # ================================================================== nivå 2
    f = lambda x: 120 * 2 ** (x / 50)  # noqa: E731
    ok(f, (50, 240), (100, 480), (150, 960))
    K(TT, 2, p('Grafen visar hur antalet bakterier i ett prov växer exponentiellt. Tiden anges i minuter.')
      + gr([(f, BLA, 0, 156)], 0, 165, 0, 1010, r_(0, 150, 25), r_(0, 960, 120), 'En växande exponentialgraf som börjar i 120 och går genom (50, 240), (100, 480) och (150, 960)',
           xl='min', yl='antal', ml=50)
      + p('Bestäm fördubblingstiden.'),
      [li(r'Fördubblingstiden är tiden det tar att gå från \(y\) till \(2y\)', p('I början finns 120 bakterier. Sök när antalet är 240.')),
       li('Läs av', p(r'Grafen går genom \((50,\ 240)\). Kontroll: \((100,\ 480)\) ger ännu en fördubbling på 50 minuter.'))],
      'Fördubblingstiden är 50 minuter.', 'Läs av startvärdet. När är antalet dubbelt så stort?', 50, enhet='min',
      formaga=('begrepp', 'procedur'))

    f = lambda x: 120 * 0.75 ** x  # noqa: E731
    K(TT, 2, p('Grafen visar en storhet som minskar exponentiellt.')
      + gr([(f, BLA, 0, 4.2)], 0, 4.4, 0, 135, r_(0, 4, 1), r_(0, 135, 15), 'En avtagande exponentialgraf genom (0, 120) och (1, 90)')
      + p(r'Med hur många procent minskar storheten när \(x\) ökar med 1?'),
      [li(FAK, mt(r'a=\frac{90}{120}=0{,}75')),
       li(PROC, mt(r'1-0{,}75=0{,}25=25\,\%'))],
      'Storheten minskar med 25 % per steg.', r'Läs av \(y\) där \(x=0\) och \(x=1\). Vilket tal multipliceras \(y\) med?', 25, enhet='%')

    f = lambda x: 40 * 0.5 ** x  # noqa: E731
    UT(AV, 2, p(r'Figuren visar grafen till en funktion \(f(x)=C\cdot a^x\).')
       + gr([(f, BLA, 0, 4.2)], 0, 4.4, 0, 46, r_(0, 4, 1), r_(0, 45, 5), 'En avtagande exponentialgraf genom (0, 40), (1, 20), (2, 10) och (3, 5)')
       + p(r'Bestäm \(C\) och \(a\) och skriv formeln.'),
       [li(EXP, p(r'Grafen skär \(y\)-axeln i 40, så \(C=40\).')),
        li(FAK, mt(r'a=\frac{f(1)}{f(0)}=\frac{20}{40}=0{,}5')),
        li('Skriv formeln', mt(r'f(x)=40\cdot0{,}5^x'))],
       r'\(f(x)=40\cdot0{,}5^x\)', r'Var skär grafen \(y\)-axeln? Vad händer med \(y\) när \(x\) ökar med ett steg?', svar='40*0,5^x')

    f = lambda x: 8 * 2 ** x  # noqa: E731
    K(TT, 2, p(r'Grafen visar \(f(x)=8\cdot2^x\) för \(-2\le x\le2\).')
      + gr([(f, BLA, -2, 2)], -2.4, 2.4, 0, 34, r_(-2, 2, 1), r_(0, 32, 4), 'En växande exponentialgraf genom (−2, 2), (0, 8) och (2, 32)')
      + p(r'För vilket \(x\) är \(f(x)=0{,}5\)? Punkten ligger utanför figuren.'),
      [li(r'När \(x\) minskar med 1 halveras funktionsvärdet', p(r'Grafen går genom \((-2,\ 2)\).')),
       li('Halvera tills värdet är 0,5', mt(r'f(-3)=1,\quad f(-4)=0{,}5')),
       li(r'Kontroll: \(2^{-4}=\dfrac1{16}\)', mt(r'8\cdot\frac1{16}=0{,}5'))],
      r'\(x=-4\)', r'Läs av \(f(-2)\). Vad händer med funktionsvärdet varje gång \(x\) minskar med 1?', -4, formaga=('procedur', 'resonemang'))

    f = lambda x: 2 * 1.5 ** x  # noqa: E731
    K(AV, 2, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((0,\ 2)\) och \((1,\ 3)\).')
      + gr([(f, BLA, 0, 2.6)], 0, 2.8, 0, 6.5, r_(0, 2, 1), r_(0, 6, 1), 'En växande exponentialgraf genom (0, 2) och (1, 3)',
           punkter=[(0, 2, '(0, 2)', 9, 14, 'start'), (1, 3, '(1, 3)', 9, 12, 'start')])
      + p(r'Bestäm \(f(2)\).'),
      [li(EXP, p(r'\(C=f(0)=2\).')),
       li(FAK, mt(r'a=\frac32=1{,}5')),
       li(r'Sätt in \(x=2\)', mt(r'f(2)=2\cdot1{,}5^2=2\cdot2{,}25=4{,}5'))],
      r'\(f(2)=4{,}5\)', 'Bestäm startvärdet och förändringsfaktorn först. Grafen växer inte lika mycket i varje steg.', 4.5)

    f = lambda x: 50 * 1.7 ** x  # noqa: E731
    K(TT, 2, p(r'Grafen visar en exponentialfunktion. Punkterna \((0,\ 50)\) och \((1,\ 85)\) ligger på grafen.')
      + gr([(f, BLA, 0, 2.3)], 0, 2.6, 0, 160, r_(0, 2, 1), r_(0, 150, 25), 'En växande exponentialgraf genom (0, 50) och (1, 85)',
           punkter=[(0, 50, '(0, 50)', 9, 16, 'start'), (1, 85, '(1, 85)', 9, 14, 'start')])
      + p(r'Med hur många procent ökar funktionsvärdet när \(x\) ökar med 1?'),
      [li(FAK, mt(r'a=\frac{85}{50}=1{,}7')),
       li(PROC, mt(r'1{,}7-1=0{,}7=70\,\%'))],
      'Funktionsvärdet ökar med 70 % per steg.', 'Bestäm förändringsfaktorn ur de två punkterna. Ökningen är skillnaden mellan faktorn och 1.',
      70, enhet='%')

    f = lambda x: 1000 * 1.2 ** x  # noqa: E731
    K(TT, 2, p('Grafen visar hur mycket pengar som finns på ett konto. Beloppet växer exponentiellt, och punkterna i figuren '
               'visar beloppet från början och efter ett år.')
      + gr([(f, BLA, 0, 2.6)], 0, 2.8, 0, 1800, r_(0, 2, 1), r_(0, 1800, 200), 'Ett exponentiellt växande belopp genom (0, 1 000) och (1, 1 200)',
           punkter=[(0, 1000, '(0, 1000)', 9, 18, 'start'), (1, 1200, '(1, 1200)', 9, 18, 'start')], xl='år', yl='kr', ml=52)
      + p('Hur mycket finns på kontot efter 5 år om beloppet fortsätter att växa på samma sätt?'),
      [li(FAK, mt(r'a=\frac{1200}{1000}=1{,}2')),
       li(EXP, mt(r'B(x)=1000\cdot1{,}2^x')),
       li(r'Sätt in \(x=5\)', mt(r'B(5)=1000\cdot1{,}2^5\approx2488'))],
      'Efter 5 år finns cirka 2 488 kr på kontot.', 'Läs av startvärdet och bestäm förändringsfaktorn. Ställ upp en formel.',
      round(1000 * 1.2 ** 5, 2), enhet='kr', mr=True, formaga=('procedur', 'modellering'))

    fa, fb = (lambda x: 80 * 0.5 ** (x / 2)), (lambda x: 80 * 0.5 ** (x / 5))  # noqa: E731
    r = 'Ämne A, eftersom dess massa halveras snabbast.'
    K(JF, 2, p('Graferna visar hur massan av två radioaktiva ämnen A och B minskar med tiden. Båda börjar med 80 g.')
      + gr([(fa, BLA, 0, 10), (fb, ROD, 0, 10)], 0, 10.6, 0, 88, r_(0, 10, 1), r_(0, 80, 10), 'Två avtagande grafer som båda börjar i 80: A sjunker snabbt och B långsammare',
           texter=[(2.6, 20, 'A', BLA), (4.6, 56, 'B', ROD)], xl='år', yl='g')
      + p('Vilket ämne har kortast halveringstid?'),
      [li(r'Halveringstiden är tiden tills massan är \(\dfrac{80}{2}=40\) g', p('Läs av där graferna når 40 g.')),
       li('Jämför', p('Graf A når 40 g efter 2 år och graf B efter 5 år. Ämne A har kortast halveringstid.'))],
      r, 'Hur lång tid tar det för varje ämne att gå från 80 g till hälften?', r, fmt='text', formaga=('begrepp',),
      alt=[('Ämne B, eftersom dess graf ligger överst.', 'Graf B ligger överst för att massan minskar långsammare. Då är halveringstiden längre.'),
           ('Ämnena har samma halveringstid, eftersom de börjar med samma massa.', 'Startmassan säger inget om hur snabbt massan halveras.'),
           (r, None),
           ('Det går inte att avgöra utan formler.', 'Halveringstiden kan läsas av: tiden tills grafen når hälften av 80 g.')])

    f = lambda x: 60 * 1.5 ** x  # noqa: E731
    ok(f, (1, 90), (2, 135))
    K(AV, 2, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((1,\ 90)\) och \((2,\ 135)\).')
      + gr([(f, BLA, 0.6, 2.4)], 0, 2.8, 0, 160, r_(0, 2, 1), r_(0, 150, 15), 'En växande exponentialgraf genom (1, 90) och (2, 135), ritad från x = 0,6',
           punkter=[(1, 90, '(1, 90)', 9, 16, 'start'), (2, 135, '(2, 135)', -10, -10, 'end')])
      + p(r'Bestäm \(f(0)\).'),
      [li(FAK, mt(r'a=\frac{135}{90}=1{,}5')),
       li(r'Gå ett steg bakåt: dividera med \(a\)', mt(r'f(0)=\frac{f(1)}{a}=\frac{90}{1{,}5}=60'))],
      r'\(f(0)=60\)', r'Bestäm förändringsfaktorn. Hur kommer du från \(f(1)\) till \(f(0)\)?', 60)

    f = lambda x: 5 * 0.8 ** x  # noqa: E731
    r = r'Grafen närmar sig \(x\)-axeln men skär den aldrig.'
    K(TT, 2, p(r'Figuren visar grafen till \(f(x)=5\cdot0{,}8^x\).')
      + gr([(f, BLA, 0, 12)], 0, 12.6, 0, 5.6, r_(0, 12, 2), r_(0, 5, 1), 'En avtagande exponentialgraf som börjar i 5 och närmar sig x-axeln')
      + p('Vilket påstående stämmer?'),
      [li(EXP, p(r'\(C=5\gt0\) och \(0\lt a\lt1\). Varje steg multipliceras funktionsvärdet med 0,8.')),
       li(r'En positiv faktor gånger ett positivt tal blir aldrig noll', p(r'\(f(x)\) blir mindre och mindre men alltid positivt. Grafen närmar sig \(x\)-axeln utan att nå den.'))],
      r, 'Kan ett positivt tal bli noll eller negativt om du multiplicerar det med 0,8?', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[(r'Grafen skär \(x\)-axeln när \(x\) är tillräckligt stort.', r'\(5\cdot0{,}8^x\) är alltid positivt, så grafen når aldrig \(x\)-axeln.'),
           (r'Funktionsvärdet minskar med 0,8 när \(x\) ökar med 1.', r'Funktionsvärdet multipliceras med 0,8. Det minskar med 20 %, inte med 0,8.'),
           (r, None),
           (r'Grafen blir negativ för stora \(x\).', r'Varje steg ger 80 % av förra värdet. Värdet blir mindre men aldrig negativt.')])

    # ================================================================== nivå 3
    f = lambda x: 96 * 0.5 ** x  # noqa: E731
    ok(f, (1, 48), (3, 12))
    UT(AV, 3, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((1,\ 48)\) och \((3,\ 12)\).')
       + gr([(f, BLA, 0.6, 4.2)], 0, 4.4, 0, 100, r_(0, 4, 1), r_(0, 96, 12), 'En avtagande exponentialgraf genom (1, 48) och (3, 12), ritad från x = 0,6',
            punkter=[(1, 48, '(1, 48)', 9, -8, 'start'), (3, 12, '(3, 12)', 6, -12, 'start')])
       + p(r'Bestäm en formel för \(f(x)\).'),
       [li(r'Från \(x=1\) till \(x=3\) multipliceras \(y\) med \(a\) två gånger', al(r'48\cdot a^2=12', r'a^2=0{,}25')),
        li(r'Förändringsfaktorn är positiv', mt(r'a=0{,}5')),
        li(r'Startvärdet: dividera \(f(1)\) med \(a\)', mt(r'C=\frac{48}{0{,}5}=96')),
        li('Formeln', mt(r'f(x)=96\cdot0{,}5^x'))],
       r'\(f(x)=96\cdot0{,}5^x\)', r'Hur många gånger multipliceras \(y\) med \(a\) när \(x\) går från 1 till 3?', svar='96*0,5^x',
       formaga=('procedur', 'problemlösning'))

    fa, fb = (lambda x: 1000 * 1.1 ** x), (lambda x: 2500 * 1.03 ** x)  # noqa: E731
    assert fa(13) < fb(13) and fa(14) > fb(14)
    K(JF, 3, p('Leo sätter in 1 000 kr på ett konto som växer med 10 % per år. Nora sätter in 2 500 kr på ett konto som växer med 3 % '
               'per år. Grafen visar de två beloppen.')
      + gr([(fa, BLA, 0, 20), (fb, ROD, 0, 20)], 0, 20.8, 0, 7000, r_(0, 20, 2), r_(0, 7000, 1000), 'Två växande grafer: Leos börjar i 1 000 och växer snabbare än Noras som börjar i 2 500. De skär varandra nära x = 14',
           texter=[(15.5, 6000, 'Leo', BLA), (18.4, 3300, 'Nora', ROD)], xl='år', yl='kr', ml=52)
      + p('Efter hur många hela år har Leo för första gången mer pengar än Nora?'),
      [li(EXP, al(r'L(x)=1000\cdot1{,}1^x', r'N(x)=2500\cdot1{,}03^x')),
       li('Grafen visar att de skär varandra mellan 13 och 14 år. Räkna på båda åren', al(r'L(13)\approx3452,\quad N(13)\approx3671', r'L(14)\approx3797,\quad N(14)\approx3781')),
       li('Jämför', p('Efter 13 år har Nora mer, efter 14 år har Leo mer.'))],
      'Efter 14 år har Leo för första gången mer pengar än Nora.', 'Läs av var graferna skär varandra. Räkna sedan med formlerna för heltalsåren runt skärningen.',
      14, enhet='år', mr=True, formaga=('modellering', 'procedur'))

    f = lambda x: 81 * (2 / 3) ** x  # noqa: E731
    ok(f, (2, 36), (4, 16), (1, 54))
    K(AV, 3, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((2,\ 36)\) och \((4,\ 16)\).')
      + gr([(f, BLA, 1.6, 5.2)], 0, 5.4, 0, 44, r_(0, 5, 1), r_(0, 40, 4), 'En avtagande exponentialgraf genom (2, 36) och (4, 16), ritad från x = 1,6',
           punkter=[(2, 36, '(2, 36)', 9, -6, 'start'), (4, 16, '(4, 16)', 6, -12, 'start')])
      + p(r'Bestäm \(f(1)\).'),
      [li(r'Två steg från \(x=2\) till \(x=4\)', al(r'36\cdot a^2=16', r'a^2=\frac{16}{36}=\frac49')),
       li(r'Förändringsfaktorn är positiv', mt(r'a=\frac23')),
       li(r'Ett steg bakåt från \(x=2\): dividera med \(a\)', mt(r'f(1)=\frac{36}{2/3}=36\cdot\frac32=54'))],
      r'\(f(1)=54\)', r'Bestäm förändringsfaktorn ur de två punkterna. Går du åt vänster ska du dividera med \(a\).', 54,
      formaga=('procedur', 'problemlösning'))

    f = lambda x: 4 * 4 ** x  # noqa: E731
    ok(f, (0, 4), (2, 64), (1, 16))
    K(JF, 3, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((0,\ 4)\) och \((2,\ 64)\). Lisa tror att \(f(1)=34\), '
               r'eftersom 34 ligger mitt emellan 4 och 64.')
      + gr([(f, BLA, 0, 2.15)], 0, 2.6, 0, 72, r_(0, 2, 1), r_(0, 70, 10), 'En växande exponentialgraf genom (0, 4) och (2, 64)',
           punkter=[(0, 4, '(0, 4)', -10, 5, 'end'), (2, 64, '(2, 64)', -10, -4, 'end')], ml=64)
      + p(r'Bestäm \(f(1)\).'),
      [li(EXP, mt(r'C=4,\qquad 4\cdot a^2=64')),
       li(r'Lös ut \(a\), som är positiv', al(r'a^2=16', r'a=4')),
       li(r'Sätt in \(x=1\)', mt(r'f(1)=4\cdot4=16')),
       li('Varför Lisa har fel', p(r'Mitt emellan gäller en rät linje. En exponentialfunktion multipliceras med samma tal i varje steg: \(4\to16\to64\).'))],
      r'\(f(1)=16\)', 'Exponentialfunktionen ökar inte med samma tal i varje steg. Vilket tal multipliceras y-värdet med i varje steg?', 16,
      formaga=('resonemang', 'procedur'))

    f = lambda x: 20 * 0.96 ** x  # noqa: E731
    assert f(16) > 10 > f(17)
    K(TT, 3, p('En tidning har 20 000 abonnenter. Antalet minskar med 4 % per år. Grafen visar antalet abonnenter i tusental.')
      + gr([(f, BLA, 0, 25)], 0, 26, 0, 22, r_(0, 25, 5), r_(0, 20, 2), 'En långsamt avtagande exponentialgraf som börjar i 20 och passerar 10 nära x = 17',
           streck=[(0, 10, 25, 10, GRA)], xl='år', yl='tusental')
      + p('Efter hur många hela år har antalet abonnenter för första gången blivit mindre än hälften?'),
      [li(PROC, mt(r'a=1-0{,}04=0{,}96,\qquad A(x)=20\,000\cdot0{,}96^x')),
       li('Grafen når 10 tusen nära 17 år. Räkna på åren runt den punkten', al(r'A(16)=20\,000\cdot0{,}96^{16}\approx10\,408', r'A(17)=20\,000\cdot0{,}96^{17}\approx9\,992')),
       li('Jämför med 10 000', p('Efter 16 år är det fler än 10 000 kvar, efter 17 år färre.'))],
      'Efter 17 år har antalet för första gången blivit mindre än hälften.', 'Hälften av 20 000 är 10 000. Läs av var grafen når den nivån och kontrollera med räkning.',
      17, enhet='år', mr=True, formaga=('modellering', 'procedur'))

    # ================================================================== nivå 4
    f = lambda x: 8 * 1.5 ** x  # noqa: E731
    ok(f, (1, 12), (3, 27))
    K(AV, 4, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((1,\ 12)\) och \((3,\ 27)\).')
      + gr([(f, BLA, -1.5, 3.3)], -1.6, 3.6, 0, 32, r_(-1, 3, 1), r_(0, 30, 3), 'En växande exponentialgraf genom (1, 12) och (3, 27)',
           punkter=[(1, 12, '(1, 12)', -10, -8, 'end'), (3, 27, '(3, 27)', -10, -6, 'end')])
      + p(r'Bestäm \(f(-1)\).'),
      [li(r'Två steg från \(x=1\) till \(x=3\)', al(r'12\cdot a^2=27', r'a^2=\frac{27}{12}=\frac94')),
       li(r'Förändringsfaktorn är positiv', mt(r'a=\frac32')),
       li(r'Två steg bakåt från \(x=1\): dividera med \(a\) två gånger', mt(r'f(-1)=\frac{12}{(3/2)^2}=12\cdot\frac49=\frac{16}3'))],
      r'\(f(-1)=\dfrac{16}{3}\approx5{,}33\)', r'Bestäm \(a\) först. Hur många steg är det från \(x=1\) till \(x=-1\)?', 16 / 3,
      formaga=('procedur', 'problemlösning'))

    fa, fb = (lambda x: 3 * 2 ** x), (lambda x: 192 * 0.5 ** x)  # noqa: E731
    ok(fa, (3, 24)); ok(fb, (3, 24))
    q = K(JF, 4, p(r'Figuren visar graferna till \(f(x)=3\cdot2^x\) och \(g(x)=192\cdot0{,}5^x\).')
          + gr([(fa, BLA, 0, 6), (fb, ROD, 0, 6)], 0, 6.4, 0, 205, r_(0, 6, 1), r_(0, 192, 24), 'En växande graf f och en avtagande graf g som skär varandra',
               texter=[(5.0, 140, 'f', BLA), (1.0, 120, 'g', ROD)])
          + p('Bestäm skärningspunktens koordinater med räkning.'),
          [li(r'Sätt funktionerna lika', mt(r'3\cdot2^x=192\cdot0{,}5^x')),
           li(r'\(0{,}5^x=\dfrac1{2^x}\). Multiplicera båda leden med \(2^x\) och dela med 3', al(r'2^x\cdot2^x=64', r'4^x=64')),
           li(r'\(64=4^3\)', mt(r'x=3')),
           li(r'Sätt in \(x=3\)', mt(r'f(3)=3\cdot2^3=24,\qquad g(3)=192\cdot0{,}5^3=24'))],
          r'Skärningspunkten är \((3,\ 24)\).', r'Sätt \(f(x)=g(x)\). Skriv \(0{,}5^x\) som \(\dfrac1{2^x}\).', [3, 24],
          formaga=('procedur', 'problemlösning'))
    ordnad(q, [3, 24], ['x', 'y'])

    f = lambda x: 200 * 0.5 ** (x / 5)  # noqa: E731
    K(TT, 4, p('Ett radioaktivt ämne har halveringstiden 5 dygn. Från början finns 200 g. Grafen visar massan.')
      + gr([(f, BLA, 0, 20)], 0, 23, 0, 210, r_(0, 20, 5), r_(0, 200, 25), 'En avtagande exponentialgraf som börjar i 200 och halveras var femte dygn',
           xl='dygn', yl='g')
      + p('Hur mycket finns kvar efter 12,5 dygn?'),
      [li(r'Antal halveringstider', mt(r'\frac{12{,}5}{5}=2{,}5')),
       li(r'Massan efter \(n\) halveringstider: \(m=200\cdot0{,}5^n\)', mt(r'm=200\cdot0{,}5^{2{,}5}\approx35{,}4')),
       li('Kontroll i grafen', p('Efter 10 dygn finns 50 g och efter 15 dygn 25 g. Värdet 35,4 g ligger mellan dem.'))],
      'Efter 12,5 dygn finns cirka 35 g kvar.', 'Hur många halveringstider är 12,5 dygn? Det behöver inte vara ett heltal.', 200 * 0.5 ** 2.5,
      enhet='g', mr=True, formaga=('modellering', 'procedur'))

    # ================================================================== nivå 5
    f = lambda x: 20 * 0.4 ** x  # noqa: E731
    ok(f, (-1, 50), (2, 3.2))
    q = K(AV, 5, p(r'Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((-1,\ 50)\) och \((2;\ 3{,}2)\).')
          + gr([(f, BLA, -1.2, 2.6)], -2.1, 2.8, 0, 56, r_(-2, 2, 1), r_(0, 55, 5), 'En avtagande exponentialgraf genom (−1, 50) och (2; 3,2)',
               punkter=[(-1, 50, '(−1, 50)', -10, 5, 'end'), (2, 3.2, '(2; 3,2)', 4, -14, 'start')])
          + p(r'Bestäm \(C\) och \(a\).'),
          [li(r'Från \(x=-1\) till \(x=2\) är det tre steg', al(r'50\cdot a^3=3{,}2', r'a^3=0{,}064')),
           li(r'\(0{,}4^3=0{,}064\)', mt(r'a=0{,}4')),
           li(r'\(C=f(0)\) ligger ett steg efter \(x=-1\)', mt(r'C=50\cdot0{,}4=20')),
           li('Kontroll', mt(r'f(2)=20\cdot0{,}4^2=20\cdot0{,}16=3{,}2'))],
          r'\(C=20\) och \(a=0{,}4\)', r'Hur många steg är det från \(x=-1\) till \(x=2\)? Vilket tal gånger sig själv tre gånger blir 0,064?', [20, 0.4],
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [20, 0.4], ['C', 'a'])

    fa, fb = (lambda x: 10 * 1.2 ** x), (lambda x: 33.75 * 0.8 ** x)  # noqa: E731
    assert abs(fa(3) - fb(3)) < 1e-9
    K(JF, 5, p(r'Graferna till \(f(x)=10\cdot1{,}2^x\) och \(g(x)=D\cdot0{,}8^x\) skär varandra där \(x=3\).')
      + gr([(fa, BLA, 0, 6), (fb, ROD, 0, 6)], 0, 6.4, 0, 36, r_(0, 6, 1), r_(0, 35, 5), 'En växande graf f och en avtagande graf g som skär varandra där x = 3',
           streck=[(3, 0, 3, fa(3), GRA)], texter=[(5.6, 33.5, 'f', BLA), (0.55, 24, 'g', ROD)])
      + p(r'Bestäm \(D\).'),
      [li(r'I skärningspunkten är \(f(3)=g(3)\)', mt(r'10\cdot1{,}2^3=D\cdot0{,}8^3')),
       li(r'Lös ut \(D\)', mt(r'D=10\cdot\frac{1{,}2^3}{0{,}8^3}=10\cdot\left(\frac{1{,}2}{0{,}8}\right)^3=10\cdot1{,}5^3')),
       li('Räkna', mt(r'D=10\cdot3{,}375=33{,}75'))],
      r'\(D=33{,}75\)', 'Graferna har samma y-värde där de skär varandra. Ställ upp en ekvation med D.', 33.75, mr=True,
      formaga=('problemlösning', 'resonemang'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
