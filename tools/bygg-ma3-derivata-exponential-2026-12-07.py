"""Påfyllnad Ma3 derivata_exponential (7 december 2026).

Momentet ”Derivatan av exponentialfunktioner” är introduktionen före talet e: derivatan av en exponentialfunktion är
proportionell mot funktionsvärdet, f'(x) = k · f(x). Området hade 34 uppgifter men bara 7 på nivå 1 och 13 på nivå 2.
Här läggs 28 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5) med egna sammanhang och representationer
(text, tabell, graf med tangent, flerval, differenskvot). Inga ln-räkningar, eftersom de kommer senare i kapitlet.

  Derivatan är proportionell mot funktionsvärdet 18    Proportionalitet i grafer och tabeller 10

Alla svar räknas om här. Logg: agent/MA3_DERIVATA_EXPONENTIAL_2026-12-07.md.

  python tools/bygg-ma3-derivata-exponential-2026-12-07.py [--skriv]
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

TILLAGD = 'ma3 derivata exponential 2026-12-07'
OMR = 'derivata_exponential'
K3 = ['1b', '1c']
FP, FG = 'Derivatan är proportionell mot funktionsvärdet', 'Proportionalitet i grafer och tabeller'
PROP = r'\(f^{\prime}(x)=k\cdot f(x)\)'
D = r'^{\prime}'


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:360px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def ordnad(q, a, b, etik, tol=1e-9):
    q.update(svarstyp='flera_delar', rättSvar=[a, b], tolerans=[tol, tol], svarFormat=['numeriskt', 'numeriskt'],
             svarsstruktur='ordnad', svarEtiketter=list(etik), självrättning=[True, True])
    return q


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, K3, fam, tn, t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        U.append(q)
        return q

    # ============================================================ nivå 1
    # A1: 2^x
    assert abs(0.69 * 8 - 5.52) < 1e-12
    K(FP, 1, p(r'För funktionen \(f(x)=2^x\) gäller att \(f' + D + r'(x)\approx0{,}69\cdot f(x)\).') + p(r'Bestäm \(f' + D + r'(3)\).'),
      [li(r'Derivatan är \(0{,}69\) gånger funktionsvärdet: \(f' + D + r'(3)\approx0{,}69\cdot f(3)\)', mt(r'f(3)=2^3=8')),
       li('Multiplicera', mt(r'f' + D + r'(3)\approx0{,}69\cdot8=5{,}52'))],
      r'\(f' + D + r'(3)\approx5{,}52\)', 'Räkna först ut f(3). Derivatan är 0,69 gånger så stor.', 5.52, tol=0.01, mr=True)

    # A2: 4^x i x = 0
    K(FP, 1, p(r'Funktionen \(f(x)=4^x\) uppfyller \(f' + D + r'(x)\approx1{,}39\cdot f(x)\).')
      + p(r'Hur stor är lutningen för tangenten till grafen där \(x=0\)?'),
      [li(r'Tangentens lutning är \(f' + D + r'(0)\approx1{,}39\cdot f(0)\)', mt(r'f(0)=4^0=1')),
       li(r'Multiplicera 1,39 med \(f(0)=1\)', mt(r'f' + D + r'(0)\approx1{,}39\cdot1=1{,}39'))],
      r'Lutningen är \(1{,}39\).', r'Tangentens lutning är derivatans värde. Räkna först ut \(f(0)=4^0\).', 1.39, tol=0.005)

    # A3: bakterier
    K(FP, 1, p(r'Antalet bakterier \(N(t)\) i en odling ökar så att \(N' + D + r'(t)=0{,}3\cdot N(t)\), där \(t\) är tiden i timmar.')
      + p('Hur snabbt ökar antalet när det finns 500 bakterier?'),
      [li(r'Ökningstakten är proportionell mot antalet: \(N' + D + r'(t)=0{,}3\cdot N(t)\)', mt(r'N' + D + r'=0{,}3\cdot500=150'))],
      '150 bakterier per timme.', 'Ökningstakten är 0,3 gånger antalet bakterier just då.', 150)

    # A4: sparkonto
    K(FP, 1, p(r'Pengarna \(S(t)\) kronor på ett sparkonto växer så att \(S' + D + r'(t)=0{,}02\cdot S(t)\), där \(t\) är tiden i år.')
      + p('Med hur många kronor per år ökar beloppet när det finns 40 000 kr på kontot?'),
      [li(r'\(S' + D + r'(t)=0{,}02\cdot S(t)\) med \(S=40\,000\)', mt(r'S' + D + r'=0{,}02\cdot40\,000=800'))],
      '800 kr per år.', 'Ökningen per år är 2 % av beloppet just då.', 800, enhet='kr')

    # A5: koffein
    assert abs(0.14 * 150 - 21) < 1e-12
    K(FP, 1, p(r'Mängden koffein \(K(t)\) mg i blodet minskar så att \(K' + D + r'(t)=-0{,}14\cdot K(t)\), där \(t\) är tiden i '
               'timmar efter en kopp kaffe.') + p('Med hur många milligram per timme minskar mängden när det finns 150 mg i blodet?'),
      [li(r'Sätt in \(K=150\) i \(K' + D + r'(t)=-0{,}14\cdot K(t)\)', mt(r'K' + D + r'=-0{,}14\cdot150=-21')),
       li('Tolka tecknet', p(r'Derivatan \(-21\) betyder att mängden minskar med 21 mg per timme.'))],
      '21 mg per timme.', 'Räkna ut derivatan. Minustecknet visar att mängden minskar.', 21, enhet='mg', mr=True)

    # A6: bestäm k ur ett värdepar
    K(FP, 1, p(r'En funktion uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Det gäller att \(f(5)=48\) och \(f' + D + r'(5)=12\).')
      + p(r'Bestäm \(k\).'),
      [li(r'Lös ut \(k\) ur \(f' + D + r'(5)=k\cdot f(5)\)', al(r'12=k\cdot48', r'k=\frac{12}{48}=0{,}25'))],
      r'\(k=0{,}25\)', 'Sätt in båda värdena i sambandet och dividera.', 0.25)

    # A7: flerval, grafens form
    ratt7 = 'Grafen är växande och blir brantare när funktionsvärdet ökar.'
    K(FP, 1, p(r'För en funktion gäller att \(f' + D + r'(x)=0{,}3\cdot f(x)\) och att \(f(x)>0\).') + p('Vad gäller för grafen till \\(f\\)?'),
      [li(r'Derivatans tecken: \(f' + D + r'(x)=0{,}3\cdot f(x)>0\)', p('Derivatan är positiv, så grafen är växande.')),
       li(r'Lutningen \(0{,}3\cdot f(x)\) växer med \(f(x)\)', p('När funktionsvärdet blir större blir också lutningen större.'))],
      ratt7, 'Är derivatan positiv eller negativ? Vad händer med derivatan när f(x) blir större?', ratt7,
      formaga=('begrepp',),
      alt=[(ratt7, None),
           ('Grafen är växande med den konstanta lutningen 0,3.', 'Lutningen är 0,3 · f(x), och den ändras när f(x) ändras.'),
           ('Grafen är avtagande.', 'Både 0,3 och f(x) är positiva, så derivatan är positiv.'),
           ('Grafen är växande men blir flackare.', 'Ett större funktionsvärde ger en större derivata, så grafen blir brantare.')])

    # A8: tabell
    t8 = tabell([r'\(x\)', '1', '2', '3'], [[r'\(f(x)\)', '4', '8', '16'], [r'\(f' + D + r'(x)\)', '2', '4', '?']])
    K(FG, 1, p(r'Funktionen \(f\) uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Tabellen visar några värden.') + t8
      + p(r'Bestäm \(f' + D + r'(3)\).'),
      [li(r'Bestäm \(k\) ur en kolumn: \(k=\frac{f' + D + r'(x)}{f(x)}\)', mt(r'k=\frac{2}{4}=0{,}5')),
       li(r'\(f' + D + r'(3)=k\cdot f(3)\)', mt(r'f' + D + r'(3)=0{,}5\cdot16=8'))],
      r'\(f' + D + r'(3)=8\)', 'Hur många gånger så stort är f′(x) som f(x) i de kolumner som är ifyllda?', 8)

    # A9: graf, växande
    f9 = lambda x: 2 * math.exp(0.5 * x)
    x9 = 2 * math.log(3)
    assert abs(f9(x9) - 6) < 1e-12
    P9 = Plot(0, 4.4, 0, 16, W=360, H=300).axlar(xt=range(0, 5), yt=range(0, 17, 2), xlabel='x', ylabel='y')
    P9.kurva(f9, 0, 4.4).streck(0, 6, x9, 6).punkt(x9, 6, 'P', dx=-18, dy=-10).text(1.5, 12, 'y = f(x)', BLA, 14)
    svg9 = P9.svg('Växande graf till f med punkten P där y är 6')
    K(FG, 1, p(r'Figuren visar grafen till en funktion som uppfyller \(f' + D + r'(x)=0{,}5\cdot f(x)\).') + svg9
      + p('Bestäm tangentens lutning i punkten \\(P\\).'),
      [li('Läs av funktionsvärdet i P', p(r'\(f(x)=6\) i punkten \(P\).')),
       li(r'Tangentens lutning är \(f' + D + r'(x)=0{,}5\cdot f(x)\)', mt(r'0{,}5\cdot6=3'))],
      'Lutningen är 3.', 'Du behöver bara y-koordinaten för P. Derivatan är hälften så stor.', 3)

    # A10: kaniner, bestäm k ur tabell
    t10 = tabell(['Antal kaniner \\(N\\)', '200', '240', '300'], [['Ökning \\(N' + D + '\\) (per år)', '30', '36', '45']])
    assert 30 / 200 == 36 / 240 == 45 / 300 == 0.15
    K(FG, 1, p(r'Tabellen visar antalet kaniner \(N\) på en ö vid tre tillfällen och hur snabbt antalet ökade just då. '
               r'Ökningen är proportionell mot antalet, \(N' + D + r'=k\cdot N\).') + t10 + p(r'Bestäm \(k\).'),
      [li(r'\(k=\frac{N' + D + r'}{N}\) för en kolumn', mt(r'k=\frac{30}{200}=0{,}15')),
       li('Kontroll med en annan kolumn', mt(r'\frac{45}{300}=0{,}15'))],
      r'\(k=0{,}15\)', 'Dividera ökningen med antalet kaniner.', 0.15)

    # A11: graf, avtagande
    f11 = lambda x: 12 * math.exp(-0.25 * x)
    x11 = 4 * math.log(1.5)
    assert abs(f11(x11) - 8) < 1e-12
    P11 = Plot(0, 6.4, 0, 14, W=360, H=280).axlar(xt=range(0, 7), yt=range(0, 15, 2), xlabel='x', ylabel='y')
    P11.kurva(f11, 0, 6.4).streck(0, 8, x11, 8).punkt(x11, 8, 'P', dx=8, dy=-10).text(4.6, 6.6, 'y = f(x)', BLA, 14)
    svg11 = P11.svg('Avtagande graf till f med punkten P där y är 8')
    K(FG, 1, p(r'Grafen visar en funktion med \(f' + D + r'(x)=-0{,}25\cdot f(x)\).') + svg11
      + p('Hur stor är tangentens lutning i \\(P\\)?'),
      [li('Läs av y-koordinaten för P', p(r'\(f(x)=8\).')),
       li(r'\(f' + D + r'(x)=-0{,}25\cdot f(x)\)', mt(r'-0{,}25\cdot8=-2'))],
      r'Lutningen är \(-2\).', 'Läs av funktionsvärdet i P. Vad blir −0,25 gånger det?', -2)

    # A12: population, bestäm k
    K(FP, 1, p('En population har 2400 djur och växer just nu med 120 djur per år. Tillväxthastigheten är proportionell '
               r'mot populationens storlek, \(P' + D + r'(t)=k\cdot P(t)\).') + p(r'Bestäm \(k\).'),
      [li(r'Lös ut \(k\) ur \(P' + D + r'(t)=k\cdot P(t)\)', al(r'120=k\cdot2400', r'k=\frac{120}{2400}=0{,}05'))],
      r'\(k=0{,}05\)', 'Tillväxthastigheten är 120 och storleken är 2400. Vilket tal ska 2400 multipliceras med?', 0.05)

    # ============================================================ nivå 2
    # B1: baklänges
    K(FP, 2, p(r'En bakteriekultur växer så att \(N' + D + r'(t)=0{,}3\cdot N(t)\), där \(t\) är tiden i timmar.')
      + p('Hur många bakterier finns när antalet ökar med 600 per timme?'),
      [li(r'Sätt \(N' + D + r'=600\) i \(N' + D + r'(t)=0{,}3\cdot N(t)\)', al(r'600=0{,}3\cdot N', r'N=\frac{600}{0{,}3}=2000'))],
      '2000 bakterier.', 'Nu är derivatan känd och antalet sökt. Lös ekvationen.', 2000)

    # B2: graf med tangent, bestäm k
    f2 = lambda x: 3 * math.exp(0.5 * (x - 1))
    P2 = Plot(0, 4.4, 0, 10, W=360, H=300).axlar(xt=range(0, 5), yt=range(0, 11), xlabel='x', ylabel='y')
    P2.kurva(f2, 0, 4.4).kurva(lambda x: 3 + 1.5 * (x - 1), 0, 4.4, ORA, 2.2)
    P2.punkt(1, 3, 'P', dx=10, dy=16).punkt(3, 6, '', color=ORA).text(3.9, 9.3, 'y = f(x)', BLA, 14).text(4.0, 6.2, 'tangent', ORA, 13)
    svg2 = P2.svg('Graf till f och tangenten i P = (1, 3). Tangenten går också genom (3, 6).')
    K(FG, 2, p(r'Funktionen \(f\) uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Figuren visar grafen och tangenten i punkten \(P\).')
      + svg2 + p(r'Bestäm \(k\).'),
      [li(r'Tangentens lutning genom \((1,\ 3)\) och \((3,\ 6)\): \(\frac{\Delta y}{\Delta x}\)', mt(r'f' + D + r'(1)=\frac{6-3}{3-1}=1{,}5')),
       li(r'\(k=\frac{f' + D + r'(1)}{f(1)}\)', mt(r'k=\frac{1{,}5}{3}=0{,}5'))],
      r'\(k=0{,}5\)', 'Läs av tangentens lutning och funktionsvärdet i P.', 0.5, formaga=('procedur', 'begrepp'))

    # B3: tabell, 5·1,2^x
    fb = lambda x: 5 * 1.2 ** x
    assert abs(fb(2) - 7.2) < 1e-12 and abs(5 * math.log(1.2) - 0.91) < 0.005
    svar3 = 0.91 * 7.2 / 5
    assert abs(svar3 - 7.2 * math.log(1.2)) < 0.005
    t3 = tabell([r'\(x\)', '0', '1', '2'], [[r'\(f(x)\)', '5', '6', '7,2'], [r'\(f' + D + r'(x)\)', '0,91', '?', '?']])
    K(FG, 2, p(r'Tabellen visar värden för exponentialfunktionen \(f(x)=5\cdot1{,}2^x\) och dess derivata.') + t3
      + p(r'Bestäm \(f' + D + r'(2)\).'),
      [li(r'Derivatan är proportionell mot funktionsvärdet: \(f' + D + r'(x)=k\cdot f(x)\)', mt(r'k\approx\frac{0{,}91}{5}=0{,}182')),
       li(r'\(f' + D + r'(2)=k\cdot f(2)\)', mt(r'f' + D + r'(2)\approx0{,}182\cdot7{,}2\approx1{,}31'))],
      r'\(f' + D + r'(2)\approx1{,}31\)', 'Derivatan av en exponentialfunktion är proportionell mot funktionsvärdet. Bestäm '
      'proportionalitetskonstanten ur kolumnen där båda värdena finns.', round(svar3, 2), tol=0.01, mr=True)

    # B4: negativt k
    K(FP, 2, p(r'För en funktion gäller \(f' + D + r'(x)=k\cdot f(x)\), \(f(1)=20\) och \(f' + D + r'(1)=-4\).')
      + p(r'Bestäm \(f' + D + r'(x)\) i den punkt där \(f(x)=5\).'),
      [li(r'Bestäm \(k\) ur \(f' + D + r'(1)=k\cdot f(1)\)', al(r'-4=k\cdot20', r'k=-0{,}2')),
       li(r'\(f' + D + r'(x)=-0{,}2\cdot f(x)\) med \(f(x)=5\)', mt(r'-0{,}2\cdot5=-1'))],
      r'\(f' + D + r'(x)=-1\)', 'Bestäm först k. Använd sedan sambandet med det nya funktionsvärdet.', -1)

    # B5: badvatten
    K(FP, 2, p(r'Skillnaden \(D(t)\) mellan badvattnets och rummets temperatur minskar så att \(D' + D + r'(t)=-0{,}02\cdot D(t)\) '
               r'°C per minut.') + p('Badvattnet är 45 °C och rummet 20 °C. Med hur många grader per minut sjunker vattnets '
                                     'temperatur just då?'),
      [li(r'Temperaturskillnaden är \(D=45-20\)', mt('D=25')),
       li(r'\(D' + D + r'(t)=-0{,}02\cdot D(t)\)', mt(r'D' + D + r'=-0{,}02\cdot25=-0{,}5')),
       li('Rummets temperatur är konstant', p('Skillnaden minskar lika snabbt som vattnets temperatur sjunker.'))],
      '0,5 °C per minut.', 'D är skillnaden mellan temperaturerna, inte vattnets temperatur.', 0.5,
      formaga=('modellering', 'procedur'))

    # B6: flerval g = 5f
    ratt6 = r'\(g' + D + r'(x)=k\cdot g(x)\)'
    K(FP, 2, p(r'Funktionen \(f\) uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Funktionen \(g\) är \(g(x)=5f(x)\).')
      + p(r'Vilket samband gäller för \(g\)?'),
      [li(r'Derivera: \(g' + D + r'(x)=5f' + D + r'(x)\)', mt(r'g' + D + r'(x)=5\cdot k\cdot f(x)')),
       li(r'\(5f(x)\) är \(g(x)\)', mt(r'g' + D + r'(x)=k\cdot5f(x)=k\cdot g(x)'))],
      ratt6, 'Derivera 5f(x). Kan du sedan skriva resultatet med g(x)?', ratt6, formaga=('begrepp', 'resonemang'),
      alt=[(ratt6, None),
           (r'\(g' + D + r'(x)=5k\cdot g(x)\)', r'Faktorn 5 finns redan i \(g(x)\): \(g' + D + r'(x)=5k\cdot f(x)=k\cdot g(x)\).'),
           (r'\(g' + D + r'(x)=\frac{k}{5}\cdot g(x)\)', r'\(g' + D + r'(x)=5f' + D + r'(x)\), så derivatan blir större, inte mindre.'),
           (r'\(g' + D + r'(x)=k\cdot f(x)\)', r'Derivatan av \(5f(x)\) är \(5f' + D + r'(x)\), det vill säga fem gånger \(k\cdot f(x)\).')])

    # B7: graf, A och B
    f7 = lambda x: math.exp(0.4 * x)
    xa, xb = math.log(2) / 0.4, math.log(6) / 0.4
    P7 = Plot(0, 5.6, 0, 10, W=360, H=300).axlar(xt=range(0, 6), yt=range(0, 11), xlabel='x', ylabel='y')
    P7.kurva(f7, 0, 5.6).streck(0, 2, xa, 2).streck(0, 6, xb, 6)
    P7.punkt(xa, 2, 'A', dx=-4, dy=-12).punkt(xb, 6, 'B', dx=-20, dy=-6).text(4.2, 9.3, 'y = f(x)', BLA, 14)
    svg7 = P7.svg('Graf till f med punkten A där y är 2 och punkten B där y är 6')
    K(FG, 2, p(r'Figuren visar grafen till en funktion med \(f' + D + r'(x)=0{,}4\cdot f(x)\).') + svg7
      + p('Hur många gånger så stor är tangentens lutning i \\(B\\) som i \\(A\\)?'),
      [li(r'Lutningarna: \(f' + D + r'(x)=0{,}4\cdot f(x)\)', al(r'\text{i }A:\ 0{,}4\cdot2=0{,}8', r'\text{i }B:\ 0{,}4\cdot6=2{,}4')),
       li('Jämför', mt(r'\frac{2{,}4}{0{,}8}=3')),
       li('Samma som kvoten mellan funktionsvärdena', p('Derivatan är proportionell mot funktionsvärdet, så 6/2 = 3 ger svaret direkt.'))],
      '3 gånger så stor.', 'Läs av y-koordinaterna. Hur hänger lutningen ihop med y-värdet?', 3, formaga=('begrepp', 'procedur'))

    # B8: differenskvot för 2^x
    h = 0.001
    d3 = (2 ** (3 + h) - 2 ** 3) / h
    assert abs(d3 - 5.547) < 0.0005 and abs(d3 / 8 - 0.693) < 0.0005
    ordnad(K(FP, 2, p(r'För funktionen \(f(x)=2^x\) ska \(f' + D + r'(3)\) uppskattas med differenskvoten '
                      r'\(\dfrac{f(3+h)-f(3)}{h}\) och \(h=0{,}001\).')
             + p(r'a) Bestäm differenskvoten.') + p(r'b) Hur många gånger så stort är \(f' + D + r'(3)\) som \(f(3)\)?'),
             [li(r'a) Differenskvot med \(h=0{,}001\)', mt(r'\frac{2^{3{,}001}-2^3}{0{,}001}\approx5{,}547')),
              li(r'b) Kvoten \(\frac{f' + D + r'(3)}{f(3)}\)', mt(r'\frac{5{,}547}{8}\approx0{,}693'))],
             r'a) \(f' + D + r'(3)\approx5{,}55\) &nbsp; b) \(0{,}693\) gånger', 'Räkna 2 upphöjt till 3,001 på räknaren. Dela '
             'sedan med f(3) = 8.', None, mr=True), round(d3, 3), round(d3 / 8, 3), ['a', 'b'], tol=0.005)

    # B9: 5^x
    assert abs(8.05 * 25 - 201.25) < 1e-12 and abs(125 * math.log(5) - 201.2) < 0.1
    K(FP, 2, p(r'För \(f(x)=5^x\) har en räknare gett \(f' + D + r'(1)\approx8{,}05\).') + p(r'Bestäm \(f' + D + r'(3)\).'),
      [li(r'Derivatan är proportionell mot funktionsvärdet: \(\frac{f' + D + r'(3)}{f' + D + r'(1)}=\frac{f(3)}{f(1)}\)',
          mt(r'\frac{f(3)}{f(1)}=\frac{125}{5}=25')),
       li('Derivatan blir 25 gånger så stor', mt(r'f' + D + r'(3)\approx25\cdot8{,}05\approx201'))],
      r'\(f' + D + r'(3)\approx201\)', 'Hur många gånger så stort är f(3) som f(1)? Derivatan ändras på samma sätt.', 201.25,
      tol=0.3, mr=True, formaga=('procedur', 'begrepp'))

    # B10: tabell med två luckor
    t10b = tabell([r'\(f(x)\)', '2', '8', '\\(b\\)'], [[r'\(f' + D + r'(x)\)', '0,6', '\\(a\\)', '9']])
    assert abs(0.3 * 8 - 2.4) < 1e-12 and abs(9 / 0.3 - 30) < 1e-12
    ordnad(K(FG, 2, p(r'Funktionen \(f\) uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Tabellen visar funktionsvärden och '
                      'derivatans värden i tre punkter.') + t10b + p(r'Bestäm \(a\) och \(b\).'),
             [li(r'\(k=\frac{f' + D + r'(x)}{f(x)}\) ur första kolumnen', mt(r'k=\frac{0{,}6}{2}=0{,}3')),
              li(r'\(a=k\cdot8\)', mt(r'a=0{,}3\cdot8=2{,}4')),
              li(r'\(9=k\cdot b\)', mt(r'b=\frac{9}{0{,}3}=30'))],
             r'\(a=2{,}4\) och \(b=30\)', 'Bestäm k ur kolumnen där båda värdena finns.', None), 2.4, 30, ['a', 'b'])

    # B11: x² är inte proportionell
    ratt11 = r'Nej, kvoten \(f' + D + r'(x)/f(x)\) är 2 när \(x=1\) men 1 när \(x=2\).'
    K(FP, 2, p(r'För \(f(x)=x^2\) gäller \(f(1)=1\), \(f' + D + r'(1)=2\), \(f(2)=4\) och \(f' + D + r'(2)=4\).')
      + p('Är derivatan proportionell mot funktionsvärdet?'),
      [li(r'Proportionalitet betyder att \(\frac{f' + D + r'(x)}{f(x)}\) är konstant', al(r'x=1:\ \frac{2}{1}=2', r'x=2:\ \frac{4}{4}=1')),
       li('Kvoterna är olika', p('Derivatan är inte proportionell mot funktionsvärdet.'))],
      ratt11, 'Räkna ut kvoten f′(x)/f(x) i båda punkterna.', ratt11, formaga=('begrepp', 'resonemang'),
      alt=[(ratt11, None),
           ('Ja, derivatan ökar när funktionsvärdet ökar.', 'Att båda ökar räcker inte. Proportionalitet betyder att kvoten är densamma.'),
           (r'Ja, med \(k=2\).', r'Kvoten är 2 bara när \(x=1\). När \(x=2\) är den \(4/4=1\).'),
           ('Det går inte att avgöra med två punkter.', 'Två olika kvoter räcker för att visa att kvoten inte är konstant.')])

    # ============================================================ nivå 3
    # C1: bestäm basen
    assert 48 / 6 == 8 == 2 ** 3
    K(FP, 3, p(r'Funktionen \(f(x)=C\cdot a^x\), där \(a>0\), har \(f' + D + r'(2)=6\) och \(f' + D + r'(5)=48\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Derivatan är proportionell mot funktionsvärdet: \(\frac{f' + D + r'(5)}{f' + D + r'(2)}=\frac{f(5)}{f(2)}\)',
          mt(r'\frac{48}{6}=8')),
       li(r'\(\frac{f(5)}{f(2)}=\frac{C\cdot a^5}{C\cdot a^2}=a^3\)', al(r'a^3=8', r'a=2'))],
      r'\(a=2\)', 'Jämför derivatans värden. Kvoten mellan funktionsvärdena är lika stor.', 2,
      formaga=('problemlösning', 'begrepp'))

    # C2: fördubbling
    assert abs(0.69 * 1600 - 1104) < 1e-9
    K(FP, 3, p(r'En bakteriekultur fördubblas varje timme och har från början 200 bakterier. Antalet \(N(t)\) efter \(t\) timmar '
               r'uppfyller \(N' + D + r'(t)\approx0{,}69\cdot N(t)\).') + p('Hur snabbt ökar antalet efter 3 timmar?'),
      [li(r'Antalet efter 3 fördubblingar: \(N(t)=200\cdot2^t\)', mt(r'N(3)=200\cdot2^3=1600')),
       li(r'\(N' + D + r'(3)\approx0{,}69\cdot N(3)\)', mt(r'0{,}69\cdot1600\approx1100'))],
      r'\(\approx1100\) bakterier per timme.', 'Räkna först ut hur många bakterier som finns efter 3 timmar.', 1104,
      tol=10, mr=True, formaga=('modellering', 'procedur'))

    # C3: alger
    assert abs(6 / 0.12 - 50) < 1e-12 and abs(0.12 * 75 - 9) < 1e-12
    K(FP, 3, p(r'Mängden alger \(A(t)\) ton i en sjö växer så att \(A' + D + r'(t)=0{,}12\cdot A(t)\) ton per vecka. Just nu '
               'växer algerna med 6 ton per vecka.')
      + p('Hur snabbt växer algerna när mängden har ökat med 25 ton?'),
      [li(r'Mängden just nu ur \(A' + D + r'(t)=0{,}12\cdot A(t)\)', al(r'6=0{,}12\cdot A', 'A=50')),
       li('Ny mängd och ny tillväxt', al('A=50+25=75', r'A' + D + r'=0{,}12\cdot75=9'))],
      '9 ton per vecka.', 'Bestäm först hur mycket alger det finns just nu.', 9, formaga=('problemlösning', 'modellering'))

    # C4: tangenten skär x-axeln
    K(FG, 3, p(r'En funktion uppfyller \(f' + D + r'(x)=0{,}5\cdot f(x)\). Grafen går genom punkten \(P=(3,\ 4)\).')
      + p(r'Var skär tangenten i \(P\) \(x\)-axeln?'),
      [li(r'Tangentens lutning: \(f' + D + r'(3)=0{,}5\cdot f(3)\)', mt(r'f' + D + r'(3)=0{,}5\cdot4=2')),
       li(r'Tangentens ekvation: \(y-y_1=k(x-x_1)\)', mt(r'y-4=2(x-3)')),
       li(r'Sätt \(y=0\)', al(r'-4=2(x-3)', r'x-3=-2', 'x=1'))],
      r'I \(x=1\).', 'Bestäm tangentens lutning med sambandet. Skriv sedan tangentens ekvation.', 1,
      formaga=('problemlösning', 'procedur'))

    # C5: tangenten genom origo
    K(FG, 3, p(r'Funktionen \(f\) uppfyller \(f' + D + r'(x)=k\cdot f(x)\). Tangenten till grafen i punkten \((4,\ 6)\) går '
               'genom origo.') + p(r'Bestäm \(k\).'),
      [li(r'Tangentens lutning genom \((0,\ 0)\) och \((4,\ 6)\)', mt(r'f' + D + r'(4)=\frac{6-0}{4-0}=1{,}5')),
       li(r'\(k=\frac{f' + D + r'(4)}{f(4)}\)', mt(r'k=\frac{1{,}5}{6}=0{,}25'))],
      r'\(k=0{,}25\)', 'Tangenten går genom två kända punkter. Vilken lutning har den?', 0.25,
      formaga=('problemlösning', 'begrepp'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['familj'][:14], q['svarstyp'], q['rättSvar'], q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
