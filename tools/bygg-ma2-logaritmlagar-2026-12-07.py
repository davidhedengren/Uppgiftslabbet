"""Påfyllnad Ma2 logaritmlagar (7 december 2026).

Området hade 50 uppgifter men bara 7 på nivå 1 och 11 på nivå 2 (19 på nivå 3). Här läggs 35 handskrivna kort till
med egna sammanhang och representationer (formel, graf, tabell, ljudnivå, pH, jordskalv, flerval):

  Förenkla med logaritmlagarna 12    Lösa logaritmekvationer 10    Tillämpa logaritmlagarna 13
  nivå 1: 12, nivå 2: 18, nivå 3: 5

Bara tiologaritmen (Ma2b/2c). Andragradsekvationerna löses med pq-formeln (Ma2-undantaget i FACITMALL).
Alla svar räknas om här. Logg: agent/MA2_LOGARITMLAGAR_2026-12-07.md.

  python tools/bygg-ma2-logaritmlagar-2026-12-07.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA, GRA  # noqa: E402

TILLAGD = 'ma2 logaritmlagar 2026-12-07'
OMR = 'logaritmlagar'
K2 = ['2b', '2c']
FF, FL, FT = 'Förenkla med logaritmlagarna', 'Lösa logaritmekvationer', 'Tillämpa logaritmlagarna'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
PROD = r'\(\lg a+\lg b=\lg(ab)\)'
KVOT = r'\(\lg a-\lg b=\lg\frac{a}{b}\)'
POT = r'\(p\lg a=\lg a^p\)'
lg = math.log10


def pq(p_, q_):
    d = (p_ / 2) ** 2 - q_
    assert d >= 0
    return -p_ / 2 - math.sqrt(d), -p_ / 2 + math.sqrt(d)


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:340px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def lggraf(xp, label):
    """Grafen till y = lg x med rutnät var 0,1 och en markerad punkt vid x = xp."""
    Pl = Plot(0, 10.5, -0.5, 1.2, W=400, H=300)
    Pl.axlar(xt=range(0, 11), yt=[round(-0.5 + 0.1 * i, 1) for i in range(18)], xlabel='x', ylabel='y', siffror=False)
    for v in (2, 4, 6, 8, 10):
        Pl.ut.append(H.tt(Pl.X(v), Pl.Y(0) + 18, str(v), 13, halo=True))
    for v in (-0.4, -0.2, 0.2, 0.4, 0.6, 0.8, 1.0):
        Pl.ut.append(H.tt(Pl.X(0) - 8, Pl.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    Pl.kurva(lg, 0.3, 10.5).text(6.2, 1.0, 'y = lg x', BLA, 14)
    Pl.streck(xp, 0, xp, lg(xp)).streck(0, lg(xp), xp, lg(xp)).punkt(xp, lg(xp))
    return Pl.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, K2, fam, tn, t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        U.append(q)
        return q

    def en_log(q, latex):
        q.update(svarstyp='uttryck', rättSvar=latex, tolerans=None, svarFormat='en_logaritm')

    def uttr(q, svar):
        q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck')

    # ============================================================ Förenkla med logaritmlagarna
    # F1 nivå 1
    assert 3 * 7 == 21
    en_log(K(FF, 1, p(r'Skriv \(\lg3+\lg7\) som en logaritm.'),
             [li(r'Summan blir logaritmen av produkten: ' + PROD, mt(r'\lg3+\lg7=\lg(3\cdot7)=\lg21'))],
             r'\(\lg21\)', 'Två logaritmer som adderas kan slås ihop till logaritmen av en produkt.', None), r'\(\lg21\)')

    # F2 nivå 1
    en_log(K(FF, 1, p(r'Skriv \(\lg36-\lg4\) som en enda logaritm.'),
             [li(r'En differens blir logaritmen av en kvot: ' + KVOT, mt(r'\lg36-\lg4=\lg\frac{36}{4}=\lg9'))],
             r'\(\lg9\)', 'När två logaritmer subtraheras divideras talen innanför.', None), r'\(\lg9\)')

    # F3 nivå 1
    en_log(K(FF, 1, p(r'Skriv \(3\lg2\) som logaritmen av ett tal.'),
             [li(r'Faktorn framför blir en exponent: ' + POT, mt(r'3\lg2=\lg2^3=\lg8'))],
             r'\(\lg8\)', 'Talet framför logaritmen kan flyttas upp som exponent.', None), r'\(\lg8\)')

    # F4 nivå 1
    assert abs(lg(500) + lg(2) - 3) < 1e-12
    K(FF, 1, p(r'Beräkna \(\lg500+\lg2\) utan räknare.'),
      [li(r'Slå ihop med produktlagen ' + PROD, mt(r'\lg500+\lg2=\lg(500\cdot2)=\lg1000')),
       li(r'\(1000=10^3\), och logaritmen är exponenten', mt(r'\lg1000=\lg10^3=3'))],
      r'\(3\)', 'Slå ihop till en logaritm. Vilket tal får du innanför, och vilken tiopotens är det?', 3)

    # F5 nivå 1
    assert abs(lg(4000) - lg(40) - 2) < 1e-12
    K(FF, 1, p(r'Beräkna \(\lg4000-\lg40\).'),
      [li(r'Kvotlagen: ' + KVOT, mt(r'\lg4000-\lg40=\lg\frac{4000}{40}=\lg100')),
       li(r'\(100=10^2\)', mt(r'\lg100=2'))],
      r'\(2\)', 'Hur många gånger går 40 i 4000?', 2)

    # F7 nivå 1: tre termer
    en_log(K(FF, 1, p(r'Skriv \(\lg2+\lg3+\lg5\) som en enda logaritm.'),
             [li(r'Alla tre termerna slås ihop: \(\lg a+\lg b+\lg c=\lg(abc)\)', mt(r'\lg2+\lg3+\lg5=\lg(2\cdot3\cdot5)=\lg30'))],
             r'\(\lg30\)', 'Produktlagen fungerar även när det är tre termer.', None), r'\(\lg30\)')

    # F8 nivå 1: decimaltal
    assert abs(lg(0.5) + lg(20) - 1) < 1e-12
    K(FF, 1, p(r'Beräkna \(\lg0{,}5+\lg20\).'),
      [li(r'Produktlagen: \(\lg0{,}5+\lg20=\lg(0{,}5\cdot20)\)', mt(r'\lg(0{,}5\cdot20)=\lg10')),
       li(r'\(\lg10=1\), eftersom \(10^1=10\)', mt(r'\lg10=1'))],
      r'\(1\)', 'Slå ihop till en logaritm. Vad blir 0,5 · 20?', 1)

    # F10 nivå 2
    assert abs(lg(8) + 3 * lg(5) - 3) < 1e-12
    K(FF, 2, p(r'Beräkna \(\lg8+3\lg5\) utan räknare.'),
      [li(r'Flytta upp faktorn 3 som exponent: ' + POT, mt(r'3\lg5=\lg5^3=\lg125')),
       li(r'Produktlagen: ' + PROD, mt(r'\lg8+\lg125=\lg(8\cdot125)=\lg1000=3'))],
      r'\(3\)', r'Börja med att skriva \(3\lg5\) som logaritmen av ett tal.', 3)

    # F11 nivå 2
    en_log(K(FF, 2, p(r'Skriv \(2\lg6-\lg4\) som en enda logaritm.'),
             [li(r'Först potenslagen: ' + POT, mt(r'2\lg6=\lg6^2=\lg36')),
              li(r'Sedan kvotlagen: ' + KVOT, mt(r'\lg36-\lg4=\lg\frac{36}{4}=\lg9'))],
             r'\(\lg9\)', 'Talet 2 framför logaritmen kan bli en exponent. Vad blir sedan kvoten?', None), r'\(\lg9\)')

    # F12 nivå 2: med x
    en_log(K(FF, 2, p(r'Antag att \(x>0\). Skriv \(\lg(6x^2)-\lg(2x)\) som en enda logaritm.'),
             [li(r'Kvotlagen: ' + KVOT, mt(r'\lg(6x^2)-\lg(2x)=\lg\frac{6x^2}{2x}')),
              li(r'Förkorta bråket med \(2x\)', mt(r'\frac{6x^2}{2x}=3x'))],
             r'\(\lg(3x)\)', 'Dividera uttrycken innanför logaritmerna och förkorta.', None), r'\(\lg(3x)\)')

    # F13 nivå 2: x tar ut sig
    K(FF, 2, p(r'Antag att \(x>0\). Förenkla \(\lg(5x)+\lg\frac{20}{x}\).'),
      [li(r'Produktlagen: ' + PROD, mt(r'\lg(5x)+\lg\frac{20}{x}=\lg\left(5x\cdot\frac{20}{x}\right)')),
       li(r'\(x\) förkortas bort och \(5\cdot20=100\)', mt(r'\lg100=2'))],
      r'\(2\)', 'Slå ihop till en logaritm. Vad händer med x när du multiplicerar?', 2)

    # F14 nivå 2: halv faktor
    en_log(K(FF, 2, p(r'Skriv \(\frac12\lg49\) som logaritmen av ett heltal.'),
             [li(r'Faktorn blir en exponent: ' + POT, al(r'\frac12\lg49=\lg49^{1/2}', r'=\lg\sqrt{49}=\lg7'))],
             r'\(\lg7\)', 'Att upphöja till en halv är samma sak som att dra kvadratroten.', None), r'\(\lg7\)')

    # ============================================================ Lösa logaritmekvationer
    # E1 nivå 1
    K(FL, 1, p(r'Lös ekvationen \(\lg x+\lg4=\lg20\).'),
      [li(r'Slå ihop vänsterledet med ' + PROD, mt(r'\lg(4x)=\lg20')),
       li('Lika logaritmer har lika tal innanför', al('4x=20', 'x=5'))],
      r'\(x=5\)', 'Skriv vänsterledet som en enda logaritm. Vad måste då gälla för talen innanför?', 5)

    # E2 nivå 1
    K(FL, 1, p(r'Lös ekvationen \(\lg x-\lg2=\lg9\).'),
      [li(r'Kvotlagen: ' + KVOT, mt(r'\lg\frac{x}{2}=\lg9')),
       li('Talen innanför logaritmerna är lika', al(r'\frac{x}{2}=9', 'x=18'))],
      r'\(x=18\)', 'Slå ihop vänsterledet till logaritmen av en kvot.', 18)

    # F6 nivå 1: saknat tal
    K(FL, 1, p(r'Vilket tal \(a\) gör att \(\lg2+\lg a=\lg6\)?'),
      [li(r'Produktlagen: \(\lg2+\lg a=\lg(2a)\)', mt(r'\lg(2a)=\lg6')),
       li('Talen innanför måste vara lika', al('2a=6', 'a=3'))],
      r'\(a=3\)', r'Vad blir \(\lg2+\lg a\) skrivet som en enda logaritm?', 3)

    # E3 nivå 2
    K(FL, 2, p(r'Lös ekvationen \(\lg x+\lg5=2\).'),
      [li(r'Produktlagen: ' + PROD, mt(r'\lg(5x)=2')),
       li(r'Logaritmens definition: \(\lg y=2\) betyder \(y=10^2\)', al('5x=100', 'x=20'))],
      r'\(x=20\)', 'Slå ihop vänsterledet. Vilket tal har logaritmen 2?', 20)

    # E4 nivå 2
    assert abs(lg(4 * 50) - lg(2) - 2) < 1e-12
    K(FL, 2, p(r'Lös ekvationen \(\lg(4x)-\lg2=2\).'),
      [li(r'Kvotlagen: \(\lg(4x)-\lg2=\lg\frac{4x}{2}=\lg(2x)\)', mt(r'\lg(2x)=2')),
       li(r'\(\lg(2x)=2\) betyder \(2x=10^2\)', al('2x=100', 'x=50'))],
      r'\(x=50\)', 'Förenkla kvoten innanför logaritmen först.', 50)

    # E5 nivå 2: x² och definitionsmängd
    assert abs(lg(5) + lg(20) - 2) < 1e-12
    K(FL, 2, p(r'Lös ekvationen \(\lg x+\lg(4x)=2\).'),
      [li(r'Produktlagen: \(\lg x+\lg(4x)=\lg(4x^2)\)', mt(r'\lg(4x^2)=2')),
       li(r'\(\lg(4x^2)=2\) betyder \(4x^2=10^2\)', al('4x^2=100', 'x^2=25', r'x=\pm5')),
       li(r'\(\lg x\) finns bara för \(x>0\)', p(r'\(x=-5\) är ingen lösning. Kontroll: \(\lg5+\lg20=\lg100=2\).'))],
      r'\(x=5\)', 'Slå ihop till en logaritm och lös ut x². Vilka x går att sätta in i lg x?', 5)

    # H6 nivå 2: vilka rötter duger (flerval)
    x1, x2 = pq(3, -10)
    assert (x1, x2) == (-5, 2) and abs(lg(2) + lg(5) - 1) < 1e-12
    ratt6 = r'Bara \(x=2\)'
    K(FL, 2, p(r'Elin löser ekvationen \(\lg x+\lg(x+3)=1\). Hon får andragradsekvationen \(x^2+3x-10=0\) med lösningarna '
               r'\(x=2\) och \(x=-5\).') + p('Vilket eller vilka av värdena löser Elins ursprungliga ekvation?'),
      [li(r'Pröva \(x=2\) i \(\lg x+\lg(x+3)=1\)', mt(r'\lg2+\lg5=\lg10=1')),
       li(r'Pröva \(x=-5\): \(\lg(-5)\) finns inte', p('Logaritmen är bara definierad för positiva tal, så x = −5 är ingen lösning.'))],
      ratt6, 'Sätt in värdena i den ursprungliga ekvationen. Vilka tal går det att ta logaritmen av?', ratt6,
      formaga=('begrepp', 'resonemang'),
      alt=[(ratt6, None),
           (r'Bara \(x=-5\)', r'\(x=-5\) ger \(\lg(-5)\), som inte finns. \(x=2\) fungerar däremot.'),
           (r'Både \(x=2\) och \(x=-5\)', r'\(x=-5\) ger \(\lg(-5)\), som inte är definierat.'),
           ('Inget av dem', r'\(x=2\) ger \(\lg2+\lg5=\lg10=1\), så det värdet stämmer.')])

    # H1 nivå 3
    a1, b1 = pq(1, -12)
    assert (a1, b1) == (-4, 3) and abs(lg(5) + lg(2) - 1) < 1e-12
    K(FL, 3, p(r'Lös ekvationen \(\lg(x+2)+\lg(x-1)=1\).'),
      [li(r'Produktlagen: ' + PROD, mt(r'\lg\big((x+2)(x-1)\big)=1')),
       li(r'\(\lg y=1\) betyder \(y=10\)', al(r'(x+2)(x-1)=10', r'x^2+x-2=10', r'x^2+x-12=0')),
       li(PQ, al(r'x=-\frac12\pm\sqrt{\frac14+12}=-\frac12\pm\frac72', r'x_1=3,\quad x_2=-4')),
       li(r'Båda logaritmerna kräver \(x>1\)', p(r'\(x=-4\) ger \(\lg(-2)\), som inte finns. Kontroll: \(\lg5+\lg2=\lg10=1\).'))],
      r'\(x=3\)', 'Skriv vänsterledet som en logaritm. Pröva sedan lösningarna i den ursprungliga ekvationen.', 3,
      formaga=('procedur', 'begrepp'))

    # H2 nivå 3
    assert abs(lg(4 + 6) - lg(4 - 3) - 1) < 1e-12
    K(FL, 3, p(r'Lös ekvationen \(\lg(x+6)-\lg(x-3)=1\).'),
      [li(r'Kvotlagen: ' + KVOT, mt(r'\lg\frac{x+6}{x-3}=1')),
       li(r'\(\lg y=1\) betyder \(y=10\). Multiplicera sedan med \(x-3\)', al(r'\frac{x+6}{x-3}=10', r'x+6=10x-30', r'36=9x', 'x=4')),
       li(r'Kontroll: logaritmerna kräver \(x>3\)', mt(r'\lg10-\lg1=1-0=1'))],
      r'\(x=4\)', 'Slå ihop vänsterledet till logaritmen av en kvot. Vilket tal har logaritmen 1?', 4,
      formaga=('procedur', 'begrepp'))

    # H3 nivå 3
    a3, b3 = pq(-3, -10)
    assert (a3, b3) == (-2, 5) and abs(2 * lg(4) - lg(16)) < 1e-12
    K(FL, 3, p(r'Lös ekvationen \(2\lg(x-1)=\lg(x+11)\).'),
      [li(r'Potenslagen: ' + POT, mt(r'\lg(x-1)^2=\lg(x+11)')),
       li('Talen innanför är lika', al(r'(x-1)^2=x+11', r'x^2-2x+1=x+11', r'x^2-3x-10=0')),
       li(PQ, al(r'x=\frac32\pm\sqrt{\frac94+10}=\frac32\pm\frac72', r'x_1=5,\quad x_2=-2')),
       li(r'\(\lg(x-1)\) kräver \(x>1\)', p(r'\(x=-2\) är ingen lösning. Kontroll: \(2\lg4=\lg16\) och \(\lg(5+11)=\lg16\).'))],
      r'\(x=5\)', 'Flytta upp 2 som exponent. Glöm inte att pröva lösningarna.', 5, formaga=('procedur', 'begrepp'))

    # ============================================================ Tillämpa logaritmlagarna
    # T1 nivå 1
    assert abs(lg(20) - 1.301) < 0.0005
    K(FT, 1, p(r'Det gäller att \(\lg2\approx0{,}301\).') + p(r'Bestäm \(\lg20\) utan räknare.'),
      [li(r'\(20=2\cdot10\), så produktlagen ger \(\lg20=\lg2+\lg10\)', mt(r'\lg20\approx0{,}301+1=1{,}301'))],
      r'\(\lg20\approx1{,}301\)', 'Skriv 20 som en produkt där den ena faktorn är 10.', 1.301, tol=0.0005)

    tab = tabell([r'\(x\)', '2', '3', '7'], [[r'\(\lg x\)', '0,301', '0,477', '0,845']])
    # F9 nivå 1: tabell
    assert abs(0.477 + 0.845 - 1.322) < 1e-12 and abs(lg(21) - 1.322) < 0.0005
    K(FT, 1, p('Tabellen visar några logaritmer.') + tab + p(r'Bestäm \(\lg21\) med hjälp av tabellen.'),
      [li(r'\(21=3\cdot7\), och produktlagen ger \(\lg21=\lg3+\lg7\)', mt(r'\lg21\approx0{,}477+0{,}845=1{,}322'))],
      r'\(\lg21\approx1{,}322\)', 'Skriv 21 som en produkt av två tal som finns i tabellen.', 1.322, tol=0.0005)

    # Tab2 nivå 2: kvot
    assert abs(lg(3.5) - 0.544) < 0.0005
    K(FT, 2, p('I tabellen står logaritmerna för tre tal.') + tab + p(r'Bestäm \(\lg3{,}5\).'),
      [li(r'\(3{,}5=\frac{7}{2}\), och kvotlagen ger \(\lg3{,}5=\lg7-\lg2\)', mt(r'\lg3{,}5\approx0{,}845-0{,}301=0{,}544'))],
      r'\(\lg3{,}5\approx0{,}544\)', 'Skriv 3,5 som en kvot av två tal i tabellen.', 0.544, tol=0.0005)

    # G1 nivå 2: graf, lg 8
    svg1 = lggraf(2, 'Grafen till y = lg x för x mellan 0 och 10, med punkten där x = 2 markerad')
    assert abs(3 * 0.3 - 0.9) < 1e-12 and abs(lg(8) - 0.9) < 0.01
    K(FT, 2, p(r'Figuren visar grafen till \(y=\lg x\).') + svg1
      + p(r'Läs av \(\lg2\) i figuren och bestäm sedan \(\lg8\) med en logaritmlag.'),
      [li('Läs av i figuren', p(r'\(\lg2\approx0{,}3\)')),
       li(r'\(8=2^3\), och potenslagen ger \(\lg8=3\lg2\)', mt(r'\lg8\approx3\cdot0{,}3=0{,}9')),
       li('Kontroll i figuren', p(r'Grafen ligger nära \(y=0{,}9\) när \(x=8\).'))],
      r'\(\lg8\approx0{,}9\)', 'Vilken potens av 2 är 8?', 0.9, tol=0.05, formaga=('procedur', 'begrepp'))

    # G2 nivå 2: graf, lg 300
    svg2 = lggraf(3, 'Grafen till y = lg x för x mellan 0 och 10, med punkten där x = 3 markerad')
    assert abs(lg(300) - 2.48) < 0.005
    K(FT, 2, p(r'I figuren är grafen till \(y=\lg x\) ritad.') + svg2 + p(r'Använd figuren för att bestämma \(\lg300\).'),
      [li(r'Läs av \(\lg3\) i figuren', p(r'\(\lg3\approx0{,}48\)')),
       li(r'\(300=3\cdot100\), så produktlagen ger \(\lg300=\lg3+\lg100\)', mt(r'\lg300\approx0{,}48+2=2{,}48'))],
      r'\(\lg300\approx2{,}48\)', 'Skriv 300 som en produkt med en tiopotens. Vilken av faktorerna kan du läsa av i figuren?',
      2.48, tol=0.05, formaga=('procedur', 'begrepp'))

    # A1 nivå 2
    assert abs(2 * lg(2) + lg(3) - lg(12)) < 1e-12
    uttr(K(FT, 2, p(r'Sätt \(a=\lg2\) och \(b=\lg3\).') + p(r'Skriv \(\lg12\) med hjälp av \(a\) och \(b\).'),
           [li(r'\(12=2\cdot2\cdot3\), så \(\lg12=\lg2+\lg2+\lg3\)', mt(r'\lg12=a+a+b=2a+b'))],
           r'\(\lg12=2a+b\)', 'Dela upp 12 i faktorer som bara är tvåor och treor.', None), '2a+b')

    # A2 nivå 2
    assert abs(lg(3) - lg(2) - lg(1.5)) < 1e-12
    uttr(K(FT, 2, p(r'Låt \(a=\lg2\) och \(b=\lg3\). Uttryck \(\lg1{,}5\) i \(a\) och \(b\).'),
           [li(r'\(1{,}5=\frac{3}{2}\), och kvotlagen ger \(\lg1{,}5=\lg3-\lg2\)', mt(r'\lg1{,}5=b-a'))],
           r'\(\lg1{,}5=b-a\)', 'Skriv 1,5 som ett bråk med heltal i täljare och nämnare.', None), 'b-a')

    # D1 nivå 2: decibel, 100 gånger
    K(FT, 2, p(r'Ljudnivån i decibel ges av \(L=10\lg\frac{I}{I_0}\), där \(I\) är ljudets intensitet och \(I_0\) är en '
               'konstant.') + p('Hur mycket ökar ljudnivån när intensiteten blir 100 gånger så stor?'),
      [li(r'Intensiteten \(100I\) och produktlagen ' + PROD,
          al(r'L_{\text{ny}}=10\lg\frac{100I}{I_0}=10\left(\lg100+\lg\frac{I}{I_0}\right)', r'=10\cdot2+10\lg\frac{I}{I_0}=20+L'))],
      'Med 20 dB.', r'Skriv \(\lg\frac{100I}{I_0}\) som en summa av två logaritmer.', 20, enhet='dB',
      formaga=('procedur', 'modellering'))

    # D3 nivå 2: decibel, hur många gånger
    K(FT, 2, p(r'För ljudnivån gäller \(L=10\lg\frac{I}{I_0}\) dB, där \(I\) är intensiteten.')
      + p(r'Hur många gånger större måste intensiteten bli för att ljudnivån ska öka med 30 dB?'),
      [li(r'Intensiteten blir \(k\) gånger så stor. Produktlagen ' + PROD,
          al(r'10\lg\frac{kI}{I_0}=10\lg k+10\lg\frac{I}{I_0}', r'\text{ökningen är }10\lg k')),
       li(r'Lös \(10\lg k=30\)', al(r'\lg k=3', r'k=10^3=1000'))],
      '1000 gånger större.', r'Skriv ljudnivån för intensiteten \(kI\) med produktlagen. Vilken term är ökningen?', 1000,
      formaga=('procedur', 'modellering'))

    # D2 nivå 2: pH
    K(FT, 2, p(r'pH-värdet i en lösning är \(\text{pH}=-\lg c\), där \(c\) är koncentrationen av vätejoner i mol/dm³.')
      + p('I lösning A är koncentrationen 1000 gånger så stor som i lösning B. Hur mycket lägre pH har lösning A?'),
      [li(r'Koncentrationen i A är \(1000c\), där \(c\) är koncentrationen i B. Produktlagen ' + PROD,
          al(r'\text{pH}_A=-\lg(1000c)=-(\lg1000+\lg c)', r'=-3-\lg c=\text{pH}_B-3'))],
      'pH är 3 lägre i lösning A.', r'Skriv \(\lg(1000c)\) som en summa av två logaritmer.', 3,
      formaga=('procedur', 'modellering'))

    # R1 nivå 2: jordskalv
    K(FT, 2, p(r'Ett jordskalvs magnitud beräknas med \(M=\lg\frac{A}{A_0}\), där \(A\) är det största utslaget på en '
               r'seismograf och \(A_0\) är ett jämförelseutslag.')
      + p('Ett skalv har magnituden 4,6. Vid ett annat skalv blir utslaget 10 gånger så stort. Vilken magnitud har det '
          'skalvet?'),
      [li(r'Utslaget blir \(10A\). Produktlagen ' + PROD,
          al(r'M_{\text{ny}}=\lg\frac{10A}{A_0}=\lg10+\lg\frac{A}{A_0}', r'=1+4{,}6=5{,}6'))],
      'Magnituden 5,6.', r'Utslaget blir tio gånger så stort. Vad är \(\lg10\)?', 5.6, tol=0.001,
      formaga=('procedur', 'modellering'))

    # H4 nivå 3
    assert abs(1 - lg(2) - lg(5)) < 1e-12
    uttr(K(FT, 3, p(r'Det gäller att \(\lg2=a\).') + p(r'Skriv \(\lg5\) med hjälp av \(a\).'),
           [li(r'\(5=\frac{10}{2}\), och kvotlagen ger \(\lg5=\lg10-\lg2\)', mt(r'\lg5=1-a'))],
           r'\(\lg5=1-a\)', 'Talet 5 är inte en produkt av tvåor. Vilken kvot med 2 i nämnaren blir 5?', None,
           formaga=('procedur', 'problemlösning')), '1-a')

    # H5 nivå 3: två högtalare
    assert abs(10 * 0.30 + 70 - 73) < 1e-12
    K(FT, 3, p(r'Ljudnivån i decibel är \(L=10\lg\frac{I}{I_0}\), där \(I\) är intensiteten och \(I_0\) en konstant.')
      + p(r'En högtalare ger ljudnivån 70 dB vid en viss plats. Två likadana högtalare ger dubbelt så stor intensitet där. '
          r'Hur hög blir ljudnivån med två högtalare? Det gäller att \(\lg2\approx0{,}30\).'),
      [li(r'Dubbla intensiteten. Produktlagen ' + PROD,
          al(r'L_2=10\lg\frac{2I}{I_0}=10\lg2+10\lg\frac{I}{I_0}', r'\approx10\cdot0{,}30+70=73'))],
      '73 dB.', 'Intensiteten fördubblas. Skriv den nya ljudnivån som en summa där den ena termen är 70 dB.', 73, tol=0.2,
      enhet='dB', formaga=('modellering', 'problemlösning'))
    return U


def main():
    src, bank = H.las('uppgifterma2.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['familj'][:12], q['svarstyp'], q['rättSvar'], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgifterma2.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
