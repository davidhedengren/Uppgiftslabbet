r"""Påfyllnad Ma3c numerisk derivering, andra omgången (10 december 2026), omgång 49 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): numerisk derivering är lektionen 12/1. Området hade 79 kort, varav
bara fyra på nivå 1. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
framåt-, bakåt- och symmetriska differenskvoter ur värden och tabeller, tangenter ritade med digitalt verktyg (två
figurer), derivatan med räknare eller GeoGebra i sammanhang, felet i differenskvoter och funktioner som eleven inte kan
derivera med regler. Inga svar upprepar ett annat kort i området. Logg: agent/MA3_NUMERISK_DERIVERING_2_2026-12-10.md.

  python tools/bygg-ma3-numerisk-derivering-2-2026-12-10.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('numerisk_derivering', 2, ['1b', '1c'], 'ma3 numerisk derivering 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FN, FA = 'Numerisk derivering och tangenter med digitalt verktyg', 'Analysera funktioner med digitalt verktyg'
ORA = '#c2410c'
SYM = r'Symmetrisk differenskvot: \(f^{\prime}(a)\approx\dfrac{f(a+h)-f(a-h)}{2h}\)'
FRAM = r'Framåtkvot: \(f^{\prime}(a)\approx\dfrac{f(a+h)-f(a)}{h}\)'
BAK = r'Bakåtkvot: \(f^{\prime}(a)\approx\dfrac{f(a)-f(a-h)}{h}\)'
TL = r'Derivatan är tangentens lutning: \(f^{\prime}(a)=k=\dfrac{\Delta y}{\Delta x}\)'
VERK = r'Derivatan i en punkt med digitalt verktyg: \(f^{\prime}(a)\)'


def d(f, a, h=1e-6):
    return (f(a + h) - f(a - h)) / (2 * h)


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def tab(rad1, rad2, n1, n2, w=360):
    h = ''.join(f'<th scope="col" style="text-align:center">{x}</th>' for x in rad1)
    c = ''.join(f'<td style="text-align:center">{y}</td>' for y in rad2)
    return (f'<table class="data" style="width:100%;max-width:{w}px"><thead><tr><th scope="col">{n1}</th>{h}</tr></thead>'
            f'<tbody><tr><td>{n2}</td>{c}</tr></tbody></table>')


def tangfig(f, a, k, x0, x1, y0, y1, ta, tb, label, kurva, pl=(8, -10, 'start'), W=340, H=300):
    t = lambda x: f(a) + k * (x - a)  # noqa: E731
    nara(d(f, a), k, 1e-5)
    return gr([(f, BLA, kurva[0], kurva[1]), (t, ORA, ta, tb)], x0, x1, y0, y1, range(x0, x1 + 1), range(y0, y1 + 1), label,
              punkter=[(a, f(a), 'P') + tuple(pl)], W=W, H=H)


def bygg():
    # ================================================================== nivå 1
    nara((5.58 - 5.22) / 0.2, 1.8)
    K(FN, 1, p(r'För en funktion \(f\) gäller att \(f(1{,}9)=5{,}22\) och \(f(2{,}1)=5{,}58\). Uppskatta \(f^{\prime}(2)\) med en symmetrisk differenskvot.'),
      [li(SYM + r', här \(a=2\) och \(h=0{,}1\)', mt(r'f^{\prime}(2)\approx\frac{f(2{,}1)-f(1{,}9)}{2\cdot0{,}1}')),
       li('Sätt in', mt(r'\frac{5{,}58-5{,}22}{0{,}2}=\frac{0{,}36}{0{,}2}=1{,}8'))],
      r'\(f^{\prime}(2)\approx1{,}8\)', 'Punkterna ligger 0,1 på var sida om x = 2. Hur långt är det mellan dem?', 1.8)

    nara((16.81 - 16) / 0.1, 8.1)
    K(FN, 1, p(r'För en funktion \(f\) gäller att \(f(4)=16\) och \(f(4{,}1)=16{,}81\). Uppskatta \(f^{\prime}(4)\) med en framåtkvot.'),
      [li(FRAM + r', här \(h=0{,}1\)', mt(r'f^{\prime}(4)\approx\frac{16{,}81-16}{0{,}1}=\frac{0{,}81}{0{,}1}=8{,}1'))],
      r'\(f^{\prime}(4)\approx8{,}1\)', 'Hur mycket ändras f när x ökar med 0,1? Dela med 0,1.', 8.1)

    s3 = lambda t: 0.4 * t * t + 3 * t  # noqa: E731
    nara(s3(4.9), 24.304); nara(s3(5.1), 25.704); nara((s3(5.1) - s3(4.9)) / 0.2, 7)
    K(FN, 1, p('En leksaksbil rullar längs ett golv. Tabellen visar hur långt bilen har rullat vid tre tidpunkter.')
      + tab(['4,9', '5,0', '5,1'], ['24,304', '25,000', '25,704'], 't (s)', 's (m)')
      + p(r'Uppskatta bilens hastighet när \(t=5\) s.'),
      [li(SYM + r', här \(h=0{,}1\)', mt(r's^{\prime}(5)\approx\frac{s(5{,}1)-s(4{,}9)}{0{,}2}')),
       li('Sätt in', mt(r'\frac{25{,}704-24{,}304}{0{,}2}=\frac{1{,}4}{0{,}2}=7'))],
      'Hastigheten är cirka 7 m/s.', 'Använd värdena på var sida om t = 5.', 7, enhet='m/s', formaga=('procedur', 'modellering'))

    nara((10 - 9.41) / 0.1, 5.9)
    K(FN, 1, p(r'För en funktion \(f\) gäller att \(f(3)=10\) och \(f(2{,}9)=9{,}41\). Uppskatta \(f^{\prime}(3)\) med en bakåtkvot.'),
      [li(BAK + r', här \(h=0{,}1\)', mt(r'f^{\prime}(3)\approx\frac{10-9{,}41}{0{,}1}=\frac{0{,}59}{0{,}1}=5{,}9'))],
      r'\(f^{\prime}(3)\approx5{,}9\)', 'Hur mycket ändras f från x = 2,9 till x = 3?', 5.9)

    nara((6.01 ** 2 - 5.99 ** 2) / 0.02, 12)
    K(FN, 1, p(r'Uppskatta \(f^{\prime}(6)\) för \(f(x)=x^2\) med en symmetrisk differenskvot där \(h=0{,}01\).'),
      [li(SYM + r', här \(h=0{,}01\)', al(r'f(6{,}01)=36{,}1201', r'f(5{,}99)=35{,}8801')),
       li('Sätt in', mt(r'\frac{36{,}1201-35{,}8801}{0{,}02}=\frac{0{,}24}{0{,}02}=12'))],
      r'\(f^{\prime}(6)\approx12\)', 'Räkna ut f(6,01) och f(5,99) med räknaren.', 12, mr=True)

    K(FN, 1, p(r'Temperaturen i en kopp är \(T(t)\) °C, där \(t\) är tiden i minuter. Räknaren ger \(T^{\prime}(15)\approx-1{,}2\). Hur snabbt sjunker temperaturen när \(t=15\)?'),
      [li(VERK, p('Derivatan är −1,2 °C per minut. Minustecknet betyder att temperaturen sjunker.'))],
      'Temperaturen sjunker med 1,2 °C per minut.', 'Vad betyder minustecknet? Vilken enhet har derivatan?', 1.2, enhet='°C/min',
      formaga=('begrepp', 'modellering'))

    f7 = lambda x: -0.25 * x * x + 2 * x + 1.25  # noqa: E731
    s = tangfig(f7, 3, 0.5, -1, 7, -1, 7, -0.5, 7, 'Blå kurva y = f(x) och orange tangent ritad med digitalt verktyg i P = (3, 5). Tangenten går genom (1, 4) och (5, 6).',
                kurva=(-0.5, 7), pl=(8, 18, 'start'))
    K(FN, 1, p(r'Ett digitalt verktyg har ritat grafen till \(f\) och tangenten i punkten \(P\), där \(x=3\).') + s + p(r'Bestäm \(f^{\prime}(3)\).'),
      [li(TL, p(r'Läs av två punkter på tangenten, till exempel \((1,\,4)\) och \((5,\,6)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{6-4}{5-1}=\frac24=0{,}5'))],
      r'\(f^{\prime}(3)=0{,}5\)', 'Läs av två punkter där den orange linjen går genom rutkryss.', 0.5, formaga=('begrepp', 'procedur'))

    K(FA, 1, p(r'GeoGebra visar att tangenten till grafen till \(f\) i punkten där \(x=2\) har ekvationen \(y=-3x+8\). Bestäm \(f^{\prime}(2)\).'),
      [li(TL, p(r'Tangentens lutning är talet framför \(x\), här \(k=-3\).')),
       li('Derivatan', mt(r'f^{\prime}(2)=-3'))],
      r'\(f^{\prime}(2)=-3\)', 'Vilket tal i tangentens ekvation är lutningen?', -3, formaga=('begrepp',))

    nara((123.5 - 118.3) / 0.2, 26)
    K(FN, 1, p(r'En bils läge mäts med GPS. Läget är \(s(7{,}9)=118{,}3\) m och \(s(8{,}1)=123{,}5\) m. Uppskatta bilens hastighet när \(t=8\) s.'),
      [li(SYM + r', här \(h=0{,}1\)', mt(r's^{\prime}(8)\approx\frac{123{,}5-118{,}3}{0{,}2}=\frac{5{,}2}{0{,}2}=26'))],
      'Hastigheten är cirka 26 m/s.', 'Tidpunkterna ligger 0,1 s på var sida om t = 8.', 26, enhet='m/s', formaga=('procedur', 'modellering'))

    nara((81.4 - 84.6) / 2, -1.6)
    K(FN, 1, p(r'Vattennivån i en sjö är \(h(t)\) cm över en fast punkt efter \(t\) timmar. Det gäller att \(h(11)=84{,}6\) och \(h(13)=81{,}4\). Uppskatta \(h^{\prime}(12)\).'),
      [li(SYM + r', här \(a=12\) och \(h=1\)', mt(r'h^{\prime}(12)\approx\frac{81{,}4-84{,}6}{2}=\frac{-3{,}2}{2}=-1{,}6')),
       li('Tolkning', p('Nivån sjunker med cirka 1,6 cm per timme vid t = 12.'))],
      r'\(h^{\prime}(12)\approx-1{,}6\) cm/h', 'Värdena ligger en timme på var sida om t = 12.', -1.6, formaga=('procedur', 'modellering'))

    nara(d(math.sqrt, 4), 0.25, 1e-6)
    K(FN, 1, p(r'Bestäm \(f^{\prime}(4)\) för \(f(x)=\sqrt x\) med räknare eller digitalt verktyg.'),
      [li(VERK, p(r'Räknarens derivatafunktion eller GeoGebra ger värdet direkt, till exempel med kommandot f′(4).')),
       li('Kontroll med symmetrisk differenskvot', mt(r'\frac{\sqrt{4{,}01}-\sqrt{3{,}99}}{0{,}02}\approx0{,}25'))],
      r'\(f^{\prime}(4)=0{,}25\)', 'Räknaren har en funktion för derivatan i en punkt. Du kan också räkna en symmetrisk differenskvot.', 0.25,
      mr=True, gg=True)

    K(FN, 1, p(r'Varför kan man inte sätta \(h=0\) direkt i differenskvoten \(\dfrac{f(a+h)-f(a)}{h}\)?'),
      [li(FRAM, p(r'Med \(h=0\) blir nämnaren 0, och man kan inte dela med 0.')),
       li('Därför väljer man ett litet h', p('Ju mindre h är, desto närmare derivatan kommer kvoten, men h får inte vara 0.'))],
      'Då blir nämnaren 0.', 'Vad händer med nämnaren?', 'Då blir nämnaren 0',
      alt=[('Då blir kvoten för stor', 'Kvoten går inte att räkna ut alls, eftersom man inte kan dela med 0.'),
           ('Då blir nämnaren 0', None),
           ('Då blir svaret alltid 0', 'Täljaren blir 0, men nämnaren också. 0/0 är inte definierat.'),
           ('Det går bra, man får derivatan direkt', 'Division med 0 är inte definierad.')],
      formaga=('begrepp',))

    # ================================================================== nivå 2
    nara(d(lambda x: 2 ** x, 3), 8 * math.log(2), 1e-6)
    K(FN, 2, p(r'Bestäm \(f^{\prime}(3)\) för \(f(x)=2^x\) med räknare eller digitalt verktyg.'),
      [li(VERK, mt(r'f^{\prime}(3)\approx5{,}545')),
       li('Kontroll med symmetrisk differenskvot', mt(r'\frac{2^{3{,}001}-2^{2{,}999}}{0{,}002}\approx5{,}545'))],
      r'\(f^{\prime}(3)\approx5{,}55\)', 'Använd räknarens derivatafunktion, eller räkna en symmetrisk differenskvot med litet h.',
      8 * math.log(2), tol=0.01, mr=True, gg=True)

    nara((1.1 ** 3 - 1) / 0.1 - 3, 0.31)
    K(FN, 2, p(r'För \(f(x)=x^3\) är \(f^{\prime}(1)=3\). Hur mycket skiljer sig framåtkvoten med \(h=0{,}1\) från det värdet?'),
      [li(FRAM + r', här \(h=0{,}1\)', mt(r'\frac{1{,}1^3-1^3}{0{,}1}=\frac{1{,}331-1}{0{,}1}=3{,}31')),
       li('Skillnaden', mt(r'3{,}31-3=0{,}31')),
       li('Jämför med symmetrisk kvot', mt(r'\frac{1{,}1^3-0{,}9^3}{0{,}2}=\frac{1{,}331-0{,}729}{0{,}2}=3{,}01'), p('Den symmetriska kvoten ligger mycket närmare.'))],
      'Framåtkvoten blir 3,31, som är 0,31 för mycket.', 'Räkna ut framåtkvoten och jämför med 3.', 0.31,
      formaga=('procedur', 'begrepp'))

    a16 = 1.5
    k16 = 2.25 * math.log(a16)
    m16 = 2.25 - 2 * k16
    K(FN, 2, p(r'För \(f(x)=1{,}5^x\) är \(f(2)=2{,}25\), och räknaren ger \(f^{\prime}(2)\approx0{,}912\). Var skär tangenten i punkten där \(x=2\) \(y\)-axeln?'),
      [li(TL + r', här \(k\approx0{,}912\)', p(r'Tangenten är \(y=0{,}912x+m\) och går genom \((2;\;2{,}25)\).')),
       li(r'Bestäm \(m\)', al(r'2{,}25=0{,}912\cdot2+m', r'm\approx2{,}25-1{,}824=0{,}426'))],
      r'Tangenten skär \(y\)-axeln där \(y\approx0{,}43\).', 'Skriv tangenten som y = kx + m och sätt in punkten (2; 2,25).', m16, tol=0.01, mr=True)

    nara(d(lambda x: x ** 3 - 6 * x + 1, math.sqrt(2)), 0, 1e-6)
    K(FA, 2, p(r'Rita grafen till \(f(x)=x^3-6x+1\). Grafen har en punkt med \(x\gt0\) där tangenten är parallell med \(x\)-axeln. Bestäm \(x\).'),
      [li(r'Tangenten är parallell med \(x\)-axeln där \(f^{\prime}(x)=0\)', p('Det är grafens lokala minimipunkt till höger om y-axeln.')),
       li('Med digitalt verktyg', p(r'Kommandot Extrempunkt eller Min i GeoGebra ger punkten \((1{,}414;\;-4{,}66)\).'), mt(r'x\approx1{,}41'))],
      r'\(x\approx1{,}41\)', 'Var på grafen lutar tangenten varken uppåt eller nedåt?', math.sqrt(2), tol=0.005, mr=True, gg=True,
      formaga=('procedur', 'begrepp'))

    c18 = lambda t: 40 * 0.85 ** t  # noqa: E731
    K(FN, 2, p(r'Koncentrationen av ett läkemedel i blodet är \(c(t)=40\cdot0{,}85^t\) mg/l, där \(t\) är tiden i timmar. Bestäm \(c^{\prime}(3)\) med räknare eller digitalt verktyg och tolka svaret.'),
      [li(VERK, mt(r'c^{\prime}(3)\approx-3{,}99')),
       li('Tolkning', p('Efter 3 timmar minskar koncentrationen med cirka 4,0 mg/l per timme.'))],
      r'\(c^{\prime}(3)\approx-3{,}99\) mg/l per timme', 'Derivera med räknaren. Vad betyder tecknet?', d(c18, 3), tol=0.01, mr=True, gg=True,
      formaga=('procedur', 'modellering'))

    f19 = lambda x: 0.25 * (x + 1) ** 2 - 2.5 * (x + 1) + 3  # noqa: E731
    s = tangfig(f19, -1, -2.5, -3, 4, -4, 8, -2.2, 1.6, 'Blå kurva y = f(x) och orange tangent ritad med digitalt verktyg i P = (−1, 3). Tangenten går genom (1, −2).',
                kurva=(-3, 4), pl=(10, -6, 'start'), H=340)
    K(FN, 2, p(r'Ett digitalt verktyg har ritat grafen till \(f\) och tangenten i punkten \(P\), där \(x=-1\).') + s + p(r'Bestäm \(f^{\prime}(-1)\).'),
      [li(TL, p(r'Läs av två punkter på tangenten, till exempel \(P=(-1,\,3)\) och \((1,\,-2)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{-2-3}{1-(-1)}=\frac{-5}{2}=-2{,}5'))],
      r'\(f^{\prime}(-1)=-2{,}5\)', 'Tangenten går genom P och ett rutkryss längre ned till höger.', -2.5, formaga=('begrepp', 'procedur'))

    ordnad(K(FN, 2, p('Tabellen visar hur långt en löpare har sprungit vid tre tidpunkter.')
             + tab(['1,9', '2,0', '2,1'], ['7,22', '8,00', '8,86'], 't (s)', 's (m)')
             + p(r'Uppskatta \(s^{\prime}(2)\) både med en framåtkvot och med en bakåtkvot, där \(h=0{,}1\).'),
             [li(FRAM, mt(r'\frac{8{,}86-8{,}00}{0{,}1}=8{,}6')),
              li(BAK, mt(r'\frac{8{,}00-7{,}22}{0{,}1}=7{,}8')),
              li('Den symmetriska kvoten är medelvärdet', mt(r'\frac{8{,}86-7{,}22}{0{,}2}=8{,}2=\frac{8{,}6+7{,}8}{2}'))],
             'Framåtkvoten ger 8,6 m/s och bakåtkvoten 7,8 m/s.', 'Framåtkvoten använder t = 2,1 och bakåtkvoten t = 1,9.', [8.6, 7.8],
             formaga=('procedur',)), [8.6, 7.8], ['framåtkvot', 'bakåtkvot'])

    nara(d(lambda x: x ** 4 - 4 * x + 3, 1), 0, 1e-6)
    K(FA, 2, p(r'Rita grafen till \(f(x)=x^4-4x+3\). Bestäm funktionens minsta värde.'),
      [li(r'Minsta värdet finns där \(f^{\prime}(x)=0\) och grafen vänder', p('Grafen har en enda minimipunkt.')),
       li('Med digitalt verktyg', p(r'Kommandot Extrempunkt ger \((1,\,0)\).'), mt(r'f(1)=1-4+3=0'))],
      'Det minsta värdet är 0.', 'Var vänder grafen? Läs av y-värdet där.', 0, gg=True, mr=True, formaga=('procedur', 'begrepp'))

    nara(d(lambda x: 5000 + 30 * x + 0.02 * x * x, 400), 46, 1e-5)
    K(FN, 2, p(r'Kostnaden för att tillverka \(x\) cyklar är \(K(x)=5\,000+30x+0{,}02x^2\) kronor. Bestäm \(K^{\prime}(400)\) med digitalt verktyg och tolka svaret.'),
      [li(VERK, mt(r'K^{\prime}(400)=46')),
       li('Tolkning', p('När 400 cyklar tillverkas ökar kostnaden med cirka 46 kr för varje extra cykel.'))],
      r'\(K^{\prime}(400)=46\) kr per cykel', 'Derivera i punkten x = 400 med verktyget. Vilken enhet får svaret?', 46, enhet='kr', mr=True, gg=True,
      formaga=('procedur', 'modellering'))

    p23 = lambda t: 2000 * math.exp(0.03 * t)  # noqa: E731
    K(FN, 2, p(r'Antalet invånare i en stad är \(P(t)=2\,000\cdot e^{0{,}03t}\), där \(t\) är tiden i år. Bestäm \(P^{\prime}(10)\) med räknare eller digitalt verktyg.'),
      [li(VERK, mt(r'P^{\prime}(10)\approx81{,}0')),
       li('Tolkning', p('Efter 10 år ökar antalet invånare med cirka 81 per år.'))],
      r'\(P^{\prime}(10)\approx81\) invånare per år', 'Använd räknarens derivatafunktion i t = 10.', d(p23, 10), tol=0.1, mr=True, gg=True,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    nara(((2.1 ** 3) - (1.9 ** 3)) / 0.2, 12.01)
    K(FN, 3, p(r'För \(f(x)=x^3\) blir den symmetriska differenskvoten i \(x=2\) lika med \(12+h^2\). Det exakta värdet är \(f^{\prime}(2)=12\). Hur stort är \(h\) när felet är 0,01?'),
      [li(SYM, mt(r'\frac{(2+h)^3-(2-h)^3}{2h}=\frac{24h+2h^3}{2h}=12+h^2')),
       li('Felet är h²', al(r'h^2=0{,}01', r'h=0{,}1\quad(h\gt0)')),
       li('Kontroll', mt(r'\frac{2{,}1^3-1{,}9^3}{0{,}2}=\frac{9{,}261-6{,}859}{0{,}2}=12{,}01'))],
      r'\(h=0{,}1\)', 'Felet är skillnaden mellan 12 + h² och 12.', 0.1, formaga=('procedur', 'resonemang'))

    f25 = lambda x: x * 0.8 ** x  # noqa: E731
    x25 = -1 / math.log(0.8)
    nara(d(f25, x25), 0, 1e-6)
    K(FA, 3, p(r'Ett medel verkar i kroppen enligt \(f(x)=x\cdot0{,}8^x\), där \(x\) är tiden i timmar. Rita grafen och bestäm när verkan är störst.'),
      [li(r'Störst verkan där \(f^{\prime}(x)=0\) och grafen vänder', p('Grafen stiger först och sjunker sedan.')),
       li('Med digitalt verktyg', p(r'Kommandot Extrempunkt ger maximipunkten \((4{,}48;\;1{,}65)\).'))],
      'Verkan är störst efter cirka 4,5 timmar.', 'Rita grafen för x ≥ 0 och sök den högsta punkten.', x25, tol=0.01, enhet='h', mr=True, gg=True,
      formaga=('procedur', 'modellering'))

    f26 = lambda x: math.exp(0.25 * x)  # noqa: E731
    xs = 2 - f26(2) / d(f26, 2)
    nara(xs, -2, 1e-6)
    K(FN, 3, p(r'Bestäm var tangenten till \(f(x)=e^{0{,}25x}\) i punkten där \(x=2\) skär \(x\)-axeln. Använd räknare eller digitalt verktyg.'),
      [li(VERK, al(r'f(2)=e^{0{,}5}\approx1{,}649', r'f^{\prime}(2)\approx0{,}412')),
       li(TL, mt(r'y=1{,}649+0{,}412(x-2)')),
       li(r'Tangenten skär \(x\)-axeln där \(y=0\)', al(r'0{,}412(x-2)=-1{,}649', r'x-2\approx-4{,}0', r'x\approx-2'))],
      r'Tangenten skär \(x\)-axeln i \(x=-2\).', 'Bestäm f(2) och f′(2) och skriv tangentens ekvation. Sätt sedan y = 0.', -2, tol=0.02, mr=True, gg=True,
      formaga=('procedur', 'problemlösning'))

    K(FA, 3, p(r'Rita grafen till \(f(x)=x^3-2x\). I vilka punkter har tangenten lutningen 4? Ange \(x\)-värdena.'),
      [li(TL + r', här \(k=4\)', p(r'Sök de \(x\) där \(f^{\prime}(x)=4\).')),
       li('Med digitalt verktyg', p(r'Rita derivatan och linjen \(y=4\) och läs av skärningarna, eller lös \(f^{\prime}(x)=4\) med verktyget.'), mt(r'x\approx\pm1{,}41'))],
      r'\(x\approx-1{,}41\) och \(x\approx1{,}41\)', 'Rita grafen till derivatan och linjen y = 4. Var skär de varandra?', [-math.sqrt(2), math.sqrt(2)],
      mangd='x', tol=0.005, mr=True, gg=True, formaga=('procedur', 'problemlösning'))

    nara(400 + (384 - 412) / 2 * 0.5, 393)
    K(FN, 3, p('Tabellen visar volymen vatten i en tank som töms.')
      + tab(['9', '10', '11'], ['412', '400', '384'], 't (min)', 'V (liter)')
      + p(r'Uppskatta \(V^{\prime}(10)\) och använd den för att uppskatta volymen när \(t=10{,}5\).'),
      [li(SYM + r', här \(h=1\)', mt(r'V^{\prime}(10)\approx\frac{384-412}{2}=-14')),
       li(r'Uppskattning med derivatan: \(V(a+h)\approx V(a)+V^{\prime}(a)\cdot h\)', mt(r'V(10{,}5)\approx400+(-14)\cdot0{,}5=393'))],
      r'\(V(10{,}5)\approx393\) liter', 'Använd värdena vid t = 9 och t = 11. Hur mycket minskar volymen på en halv minut?', 393, enhet='l',
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 4
    ordnad(K(FN, 4, p(r'För \(f(x)=ax^2+bx\) ger den symmetriska differenskvoten exakt \(f^{\prime}(x)=2ax+b\) för alla \(h\). Med \(h=0{,}5\) blir kvoten 7 i \(x=1\) och 15 i \(x=3\). Bestäm \(a\) och \(b\).'),
             [li(SYM, mt(r'\frac{a(x+h)^2+b(x+h)-a(x-h)^2-b(x-h)}{2h}=\frac{4axh+2bh}{2h}=2ax+b')),
              li('Två villkor', al(r'2a+b=7', r'6a+b=15')),
              li('Lös ekvationssystemet', al(r'4a=8,\quad a=2', r'b=7-4=3'))],
             r'\(a=2\) och \(b=3\)', 'Kvoten är 2ax + b. Sätt in x = 1 och x = 3.', [2, 3], formaga=('procedur', 'problemlösning')),
           [2, 3], ['a', 'b'])

    f30 = lambda x: x ** 3 - 5 * x * x + 3 * x + 4  # noqa: E731
    nara(f30(3), -5); nara(f30(5), 19)
    ordnad(K(FA, 4, p(r'Rita grafen till \(f(x)=x^3-5x^2+3x+4\) för \(0\le x\le5\). Bestäm funktionens största och minsta värde i intervallet.'),
             [li(r'Största och minsta värde finns där \(f^{\prime}(x)=0\) eller i intervallets ändpunkter', p('Läs av extrempunkterna och räkna ut värdena i ändpunkterna.')),
              li('Extrempunkter med digitalt verktyg', al(r'\text{max: }(0{,}33;\;4{,}48)', r'\text{min: }(3,\,-5)')),
              li('Ändpunkter', al(r'f(0)=4', r'f(5)=125-125+15+4=19')),
              li('Jämför', p('Största värdet är 19 (i x = 5) och minsta värdet är −5 (i x = 3).'))],
             'Största värdet är 19 och minsta värdet är −5.', 'Glöm inte ändpunkterna x = 0 och x = 5.', [19, -5], mr=True, gg=True,
             formaga=('procedur', 'problemlösning')), [19, -5], ['största värde', 'minsta värde'])

    f31 = lambda x: x ** x  # noqa: E731
    v31 = d(f31, 2)
    nara(v31, 4 * (math.log(2) + 1), 1e-6)
    K(FN, 4, p(r'Funktionen \(f(x)=x^x\) kan du inte derivera med reglerna i kursen. Uppskatta \(f^{\prime}(2)\) med en symmetrisk differenskvot med \(h=0{,}001\).'),
      [li(SYM + r', här \(h=0{,}001\)', al(r'f(2{,}001)=2{,}001^{2{,}001}\approx4{,}006777', r'f(1{,}999)=1{,}999^{1{,}999}\approx3{,}993232')),
       li('Sätt in', mt(r'\frac{4{,}006777-3{,}993232}{0{,}002}\approx6{,}77')),
       li('Numerisk derivering fungerar för alla funktioner', p('Metoden kräver bara att man kan räkna ut funktionsvärden.'))],
      r'\(f^{\prime}(2)\approx6{,}77\)', 'Räkna ut f(2,001) och f(1,999) med räknaren och behåll alla siffror i mellanleden.', v31, tol=0.01, mr=True,
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    nara(math.sqrt(27.04 - 27), 0.2, 1e-9)
    K(FN, 5, p(r'För \(f(x)=x^3\) beräknar Ella \(f^{\prime}(3)\) med en symmetrisk differenskvot och får 27,04. Det exakta värdet är 27. Visa att kvoten alltid är \(27+h^2\) och bestäm vilket \(h\) Ella använde.'),
      [li(SYM, mt(r'\frac{(3+h)^3-(3-h)^3}{2h}')),
       li(r'Kuben av en summa: \((a+b)^3=a^3+3a^2b+3ab^2+b^3\)', al(r'(3+h)^3=27+27h+9h^2+h^3', r'(3-h)^3=27-27h+9h^2-h^3')),
       li('Förenkla', mt(r'\frac{54h+2h^3}{2h}=27+h^2')),
       li('Bestäm h', al(r'27+h^2=27{,}04', r'h^2=0{,}04', r'h=0{,}2\quad(h\gt0)'))],
      r'\(h=0{,}2\)', 'Utveckla (3 + h)³ och (3 − h)³. Vilka termer tar ut varandra?', 0.2, formaga=('resonemang', 'problemlösning'))

    # f(x) = 3x³ + bx² + cx + d med f'(1) = 11: symmetrisk kvot = f'(1) + 3h²
    q = lambda h: 11 + 3 * h * h  # noqa: E731
    nara(q(1), 14); nara(q(2), 23)
    ordnad(K(FN, 5, p(r'För ett tredjegradspolynom \(f(x)=ax^3+bx^2+cx+d\) är den symmetriska differenskvoten i en punkt lika med \(f^{\prime}(x)+ah^2\). I en viss punkt blir kvoten 14 med \(h=1\) och 23 med \(h=2\). Bestäm det exakta värdet av derivatan i punkten och konstanten \(a\).'),
             [li(SYM + r' för ett tredjegradspolynom: \(f^{\prime}(x)+ah^2\)', al(r'h=1:\ f^{\prime}(x)+a=14', r'h=2:\ f^{\prime}(x)+4a=23')),
              li('Subtrahera ekvationerna', al(r'3a=9', r'a=3')),
              li('Derivatan', mt(r'f^{\prime}(x)=14-3=11')),
              li('Tolkning', p('Felet i den symmetriska kvoten växer som h². Med två olika h kan man räkna bort felet och få det exakta värdet.'))],
             r'Derivatan är 11 och \(a=3\).', 'Skriv en ekvation för varje h. Vad är skillnaden mellan ekvationerna?', [11, 3],
             formaga=('problemlösning', 'resonemang')), [11, 3], ['derivatan', 'a'])


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
