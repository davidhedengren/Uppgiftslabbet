r"""Påfyllnad Ma3c begreppet derivata, andra omgången (10 december 2026), omgång 48 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): begreppet derivata är lektionen 11/1, före numerisk derivering,
derivatans definition och deriveringsreglerna. Användaren vill ha fler kort på nivå 1–2 än vanligt och några försök på
nivå 5. Området hade 88 kort. Här läggs 32 handskrivna kort till (nivå 1: 13, nivå 2: 12, nivå 3: 3, nivå 4: 1,
nivå 5: 3) utan deriveringsregler: tangentens lutning ur graf och ekvation (fem figurer), derivatans tecken,
tolkning med enheter, uppskattning med f(a) och f′(a), momentan och genomsnittlig förändring, och på nivå 5 symmetri,
förskjutning och tangent genom origo. Inga svar upprepar ett annat kort i området.
Logg: agent/MA3_BEGREPPET_DERIVATA_2_2026-12-10.md.

  python tools/bygg-ma3-begreppet-derivata-2-2026-12-10.py [--skriv]
"""
import importlib.util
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

G = Omgang('begreppet_derivata', 2, ['1b', '1c'], 'ma3 begreppet derivata 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FT, FF = 'Derivata som tangentens lutning', 'Derivata som förändringshastighet'
ORA = '#c2410c'
TL = r'Derivatan är tangentens lutning: \(f^{\prime}(a)=k=\dfrac{\Delta y}{\Delta x}\)'
MOM = r'Derivatan är den momentana förändringshastigheten: \(f^{\prime}(a)\)'
UPP = r'Uppskattning med derivatan: \(f(a+h)\approx f(a)+f^{\prime}(a)\cdot h\)'


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def tangfig(f, a, k, x0, x1, y0, y1, ta, tb, label, P='P', W=340, H=300, extra=(), kurva=None, pl=(8, -10, 'start')):
    """Kurva (blå) och tangenten i x = a (orange)."""
    t = lambda x: f(a) + k * (x - a)  # noqa: E731
    nara((f(a + 1e-6) - f(a - 1e-6)) / 2e-6, k, 1e-5)
    ka, kb = kurva or (x0, x1)
    return gr([(f, BLA, ka, kb), (t, ORA, ta, tb)], x0, x1, y0, y1, range(int(x0), int(x1) + 1), range(int(y0), int(y1) + 1),
              label, punkter=[(a, f(a), P) + tuple(pl)] + list(extra), W=W, H=H)


def bygg():
    # ================================================================== nivå 1
    f1 = lambda x: 3 - 0.5 * (x - 2) - 0.25 * (x - 2) ** 2  # noqa: E731
    s = tangfig(f1, 2, -0.5, -1, 5, -1, 5, 0.4, 4.8,
                'Blå kurva y = f(x) och orange tangent i punkten P = (2, 3). Tangenten går också genom (4, 2).', kurva=(0.3, 4.6))
    K(FT, 1, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=2\).') + s + p(r'Bestäm \(f^{\prime}(2)\).'),
      [li(TL, p(r'Läs av två punkter på tangenten, till exempel \(P=(2,\,3)\) och \((4,\,2)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{2-3}{4-2}=\frac{-1}{2}=-0{,}5'))],
      r'\(f^{\prime}(2)=-0{,}5\)', 'Derivatan i x = 2 är lutningen för den orange linjen. Läs av två punkter där linjen går genom rutkryss.', -0.5,
      formaga=('begrepp', 'procedur'))

    K(FT, 1, p(r'Tangenten till grafen till \(f\) i punkten där \(x=-1\) har ekvationen \(y=-4x+2\). Bestäm \(f^{\prime}(-1)\).'),
      [li(TL, p(r'Tangenten \(y=kx+m\) har lutningen \(k=-4\).')),
       li('Derivatan är lika med lutningen', mt(r'f^{\prime}(-1)=-4'))],
      r'\(f^{\prime}(-1)=-4\)', 'Vilket tal i tangentens ekvation anger lutningen?', -4, formaga=('begrepp',))

    K(FF, 1, p(r'Antalet följare på ett konto är \(N(t)\), där \(t\) är tiden i dagar. Det gäller att \(N^{\prime}(10)=250\). Vad betyder det?'),
      [li(MOM, p(r'\(N^{\prime}(10)\) är hur snabbt antalet följare ändras just när \(t=10\). Enheten är följare per dag.')),
       li('Tolkning', p('Efter 10 dagar ökar antalet följare med 250 följare per dag.'))],
      'Efter 10 dagar ökar antalet följare med 250 per dag.', 'Derivatan är en förändringshastighet. Vilken enhet har den här?',
      'Efter 10 dagar ökar antalet följare med 250 per dag',
      alt=[('Efter 10 dagar har kontot 250 följare', 'Det är N(10) som är antalet följare. N′(10) är hur snabbt antalet ändras.'),
           ('Efter 10 dagar ökar antalet följare med 250 per dag', None),
           ('Under de första 10 dagarna ökade antalet med 250', 'Det skulle vara en total ökning. Derivatan gäller ett ögonblick och har enheten följare per dag.'),
           ('Det tar 10 dagar att få 250 följare', 'Talet 10 är tidpunkten, inte hur lång tid något tar.')],
      formaga=('begrepp', 'modellering'))

    K(FT, 1, p(r'För en funktion \(f\) gäller att \(f^{\prime}(3)=0\). Vad gäller för tangenten till grafen i punkten där \(x=3\)?'),
      [li(TL, p(r'Lutningen är 0, så tangenten varken stiger eller sjunker.')),
       li('Slutsats', p(r'Tangenten är parallell med \(x\)-axeln och har en ekvation av formen \(y=c\).'))],
      r'Tangenten är parallell med \(x\)-axeln.', 'Vilken lutning har en linje som varken stiger eller sjunker?', r'Tangenten är parallell med \(x\)-axeln',
      alt=[('Tangenten går genom origo', 'Lutningen säger inget om var linjen skär axlarna.'),
           (r'Tangenten är parallell med \(y\)-axeln', 'En sådan linje har ingen lutning alls. Lutningen 0 betyder att linjen inte stiger.'),
           (r'Tangenten är parallell med \(x\)-axeln', None),
           (r'Tangenten skär \(x\)-axeln i \(x=3\)', 'Det skulle betyda att f(3) = 0. Här är det derivatan som är 0.')],
      formaga=('begrepp',))

    K(FF, 1, p(r'En bil har kört \(s(t)\) meter efter \(t\) sekunder. Det gäller att \(s^{\prime}(4)=18\). Hur fort kör bilen när \(t=4\)?'),
      [li(MOM, p(r'Derivatan av sträckan är hastigheten. Enheten är meter per sekund.')),
       li('Tolkning', mt(r's^{\prime}(4)=18\ \text{m/s}'))],
      'Bilen kör 18 m/s.', 'Vad beskriver derivatan av sträckan?', 18, enhet='m/s', formaga=('begrepp', 'modellering'))

    K(FF, 1, p(r'Volymen vatten i en pool är \(V(t)\) liter, där \(t\) är tiden i minuter. Vilken enhet har \(V^{\prime}(t)\)?'),
      [li(r'Derivatan har enheten \(\dfrac{\text{enheten för }V}{\text{enheten för }t}\)', p('Derivatan säger hur många liter volymen ändras med per minut.'))],
      'Liter per minut.', 'Derivatan är en kvot mellan en ändring i V och en ändring i t.', 'liter per minut',
      alt=[('liter', 'Det är enheten för V(t), inte för förändringshastigheten.'), ('minuter per liter', 'Kvoten är upp och ned. Det är volymen som ändras per tidsenhet.'),
           ('liter per minut', None), ('liter · minut', 'Derivatan är en kvot, inte en produkt.')],
      formaga=('begrepp',))

    f7 = lambda x: 3 + 1.5 * (x - 1) + 0.5 * (x - 1) ** 2  # noqa: E731
    s = tangfig(f7, 1, 1.5, -2, 3, -2, 7, -2, 3.6,
                'Blå kurva y = f(x) och orange tangent i punkten P = (1, 3). Tangenten går genom (−1, 0) och (3, 6).', pl=(10, 16, 'start'))
    K(FT, 1, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=1\).') + s + p(r'Bestäm \(f^{\prime}(1)\).'),
      [li(TL, p(r'Läs av två punkter på tangenten, till exempel \((-1,\,0)\) och \((3,\,6)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{6-0}{3-(-1)}=\frac64=1{,}5'))],
      r'\(f^{\prime}(1)=1{,}5\)', 'Följ den orange linjen. Var går den genom rutkryss?', 1.5, formaga=('begrepp', 'procedur'))

    K(FF, 1, p(r'Temperaturen i ett rum är \(T(t)\) °C, där \(t\) är tiden i minuter. Det gäller att \(T^{\prime}(20)=-0{,}4\). Uppskatta hur mycket temperaturen sjunker under minuten efter \(t=20\).'),
      [li(MOM, p('Temperaturen sjunker med 0,4 °C per minut just när t = 20.')),
       li('Under en minut', p('Om hastigheten är nästan densamma under minuten sjunker temperaturen med 0,4 °C.'))],
      'Temperaturen sjunker med 0,4 °C.', 'Derivatan har enheten °C per minut. Vad blir det på en minut?', 0.4, enhet='°C',
      formaga=('begrepp', 'modellering'))

    K(FT, 1, p(r'Grafen till \(f\) är den räta linjen \(y=0{,}75x-4\). Bestäm \(f^{\prime}(7)\).'),
      [li(TL, p('För en rät linje är tangenten linjen själv, och lutningen är densamma överallt.')),
       li('Lutningen', mt(r'f^{\prime}(7)=0{,}75'))],
      r'\(f^{\prime}(7)=0{,}75\)', 'Vilken lutning har en rät linje i olika punkter?', 0.75, formaga=('begrepp',))

    K(FF, 1, p(r'Ett företags vinst är \(V(x)\) kronor när det säljer \(x\) varor. Det gäller att \(V^{\prime}(200)=-15\). Vilket påstående stämmer?'),
      [li(MOM, p('Vid 200 varor ändras vinsten med −15 kr per extra vara.')),
       li('Tolkning', p('Om företaget säljer en vara till minskar vinsten med cirka 15 kr. Det lönar sig inte att sälja fler.'))],
      'Vinsten minskar med cirka 15 kr för varje extra vara.', 'Vad betyder minustecknet för vinsten?',
      'Vinsten minskar med cirka 15 kr för varje extra vara',
      alt=[('Företaget går med 15 kr i förlust', 'Det är V(200) som är vinsten. Derivatan säger hur vinsten ändras.'),
           ('Vinsten ökar med 15 kr för varje extra vara', 'Minustecknet betyder att vinsten minskar.'),
           ('Vinsten minskar med cirka 15 kr för varje extra vara', None),
           ('Varje vara kostar 15 kr att tillverka', 'Derivatan av vinsten säger inget direkt om tillverkningskostnaden.')],
      formaga=('begrepp', 'modellering'))

    f11 = lambda x: 4 - 0.5 * (x - 2) ** 2  # noqa: E731
    s = gr([(f11, BLA, -0.5, 4.5)], -1, 5, -1, 5, range(-1, 6), range(-1, 6),
           'En kurva med högsta punkt B = (2, 4). Punkten A ligger till vänster där kurvan stiger, och C till höger där den sjunker.',
           punkter=[(0.5, f11(0.5), 'A', -8, -8, 'end'), (2, 4, 'B', 0, -12, 'middle'), (3.5, f11(3.5), 'C', 8, -8, 'start')], W=320, H=280)
    K(FT, 1, p(r'Figuren visar grafen till \(f\) med punkterna \(A\), \(B\) och \(C\).') + s + p('I vilken av punkterna är derivatan negativ?'),
      [li(r'Derivatans tecken: \(f^{\prime}(x)\lt0\) där grafen sjunker', p('Tänk dig tangenten i varje punkt. Den lutar nedåt bara i C.')),
       li('I de andra punkterna', p('I A stiger grafen, så derivatan är positiv. I B är tangenten parallell med x-axeln, så derivatan är 0.'))],
      'Derivatan är negativ i C.', 'Åt vilket håll lutar tangenten i varje punkt?', 'Punkten C',
      alt=[('Punkten A', 'I A stiger grafen, så derivatan är positiv.'), ('Punkten B', 'I B är tangenten parallell med x-axeln, så derivatan är 0.'),
           ('Punkten C', None), ('Ingen av punkterna', 'Grafen sjunker i C, och där är derivatan negativ.')],
      formaga=('begrepp',))

    K(FF, 1, p(r'En ballong stiger med samma hastighet hela tiden. Höjden är \(h(t)\) meter efter \(t\) sekunder, och \(h^{\prime}(t)=2{,}5\) för alla \(t\) mellan 0 och 10. Hur många meter stiger ballongen under de 10 sekunderna?'),
      [li(MOM, p('Ballongen stiger 2,5 m varje sekund hela tiden.')),
       li('Under 10 sekunder', mt(r'2{,}5\cdot10=25'))],
      'Ballongen stiger 25 m.', 'Hur mycket stiger ballongen på en sekund?', 25, enhet='m', formaga=('begrepp', 'modellering'))

    K(FT, 1, p(r'Tangenten till grafen till \(f\) i punkten där \(x=2\) går genom punkterna \((2,\,7)\) och \((6,\,9)\). Bestäm \(f^{\prime}(2)\).'),
      [li(TL, mt(r'k=\frac{9-7}{6-2}=\frac24=0{,}5'))],
      r'\(f^{\prime}(2)=0{,}5\)', 'Derivatan är lutningen för tangenten. Räkna ut lutningen mellan de två punkterna.', 0.5, formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 2
    f14 = lambda x: 3 - (2 / 3) * (x - 3) + 0.3 * (x - 3) ** 2  # noqa: E731
    s = tangfig(f14, 3, -2 / 3, 0, 6, 0, 8, 0, 6,
                'Blå kurva y = f(x) och orange tangent i punkten P = (3, 3). Tangenten går genom (0, 5) och (6, 1).')
    K(FT, 2, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=3\).') + s + p(r'Bestäm \(f^{\prime}(3)\).'),
      [li(TL, p(r'Läs av två punkter på tangenten, till exempel \((0,\,5)\) och \((6,\,1)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{1-5}{6-0}=\frac{-4}{6}=-\frac23\approx-0{,}67'))],
      r'\(f^{\prime}(3)=-\frac23\approx-0{,}67\)', 'Välj två punkter på den orange linjen som ligger långt ifrån varandra och på rutkryss.', -2 / 3,
      tol=0.005, formaga=('begrepp', 'procedur'))

    ordnad(K(FT, 2, p(r'Tangenten till grafen till \(f\) i punkten där \(x=2\) har ekvationen \(y=3x-1\). Bestäm \(f(2)\) och \(f^{\prime}(2)\).'),
             [li('Tangenten och grafen har punkten där x = 2 gemensam', mt(r'f(2)=3\cdot2-1=5')),
              li(TL, mt(r'f^{\prime}(2)=3'))],
             r'\(f(2)=5\) och \(f^{\prime}(2)=3\)', 'Tangenten rör grafen i punkten. Vilket y-värde har tangenten när x = 2?', [5, 3],
             formaga=('begrepp', 'procedur')), [5, 3], ['f(2)', "f′(2)"])

    K(FF, 2, p(r'Kostnaden för att tillverka \(x\) lampor är \(K(x)\) kronor. Det gäller att \(K^{\prime}(100)=37\). Uppskatta vad det kostar att tillverka lampa nummer 101.'),
      [li(MOM, p('Vid 100 lampor ökar kostnaden med 37 kr per extra lampa.')),
       li(UPP, mt(r'K(101)-K(100)\approx K^{\prime}(100)\cdot1=37'))],
      'Lampa nummer 101 kostar cirka 37 kr.', 'Derivatan säger hur mycket kostnaden ökar per extra lampa.', 37, enhet='kr',
      formaga=('begrepp', 'modellering'))

    K(FF, 2, p(r'Vattennivån i en sjö är \(h(t)\) cm över en markering, där \(t\) är tiden i timmar. Det gäller att \(h(6)=140\) och \(h^{\prime}(6)=-8\). Uppskatta \(h(6{,}5)\).'),
      [li(UPP, mt(r'h(6{,}5)\approx h(6)+h^{\prime}(6)\cdot0{,}5')),
       li('Sätt in', mt(r'140+(-8)\cdot0{,}5=140-4=136'))],
      r'\(h(6{,}5)\approx136\) cm', 'Nivån sjunker 8 cm per timme. Hur mycket sjunker den på en halvtimme?', 136, enhet='cm',
      formaga=('procedur', 'modellering'))

    f18 = lambda x: 0.5 * (x - 1) ** 2 + 1  # noqa: E731
    s = gr([(f18, BLA, -1.5, 4.5)], -2, 5, -1, 8, range(-2, 6), range(-1, 9),
           'En uppåtböjd kurva med lägsta punkt (1, 1). Punkten A ligger där x = −1 och punkten B där x = 4.',
           punkter=[(-1, f18(-1), 'A', -8, 16, 'end'), (4, f18(4), 'B', -10, -6, 'end')], W=320, H=320)
    K(FT, 2, p(r'Figuren visar grafen till \(f\). Punkten \(A\) ligger där \(x=-1\) och punkten \(B\) där \(x=4\).') + s
      + p('Vilket påstående stämmer?'),
      [li(r'Derivatans tecken: \(f^{\prime}(x)\gt0\) där grafen stiger och \(f^{\prime}(x)\lt0\) där den sjunker', p('I A sjunker grafen och i B stiger den.')),
       li('Jämför', p(r'\(f^{\prime}(-1)\) är negativ och \(f^{\prime}(4)\) är positiv, så \(f^{\prime}(4)\gt f^{\prime}(-1)\).'))],
      r'\(f^{\prime}(4)\gt f^{\prime}(-1)\)', 'Lutar tangenten uppåt eller nedåt i A? Och i B?', r'\(f^{\prime}(4)\gt f^{\prime}(-1)\)',
      alt=[(r'\(f^{\prime}(-1)\gt f^{\prime}(4)\)', 'I A sjunker grafen, så derivatan är negativ där.'),
           (r'\(f^{\prime}(-1)=f^{\prime}(4)\)', 'Lutningarna har olika tecken, så de kan inte vara lika.'),
           (r'\(f^{\prime}(4)\gt f^{\prime}(-1)\)', None),
           (r'\(f(-1)\gt f(4)\)', 'B ligger högre än A, så f(4) är större.')],
      formaga=('begrepp',))

    K(FF, 2, p(r'Temperaturen i en kopp te är \(T(t)\) °C, där \(t\) är tiden i minuter efter att teet hällts upp. Det gäller att \(T^{\prime}(t)\gt0\) för \(0\lt t\lt9\) och \(T^{\prime}(t)\lt0\) för \(t\gt9\). När är temperaturen högst?'),
      [li(r'Derivatans tecken: \(T^{\prime}(t)\gt0\) när temperaturen ökar', p('Temperaturen ökar fram till t = 9 och minskar sedan.')),
       li('Slutsats', p('Temperaturen är högst när t = 9 minuter.'))],
      r'Temperaturen är högst när \(t=9\) min.', 'Vad gör temperaturen före och efter t = 9?', 9, enhet='min', formaga=('begrepp', 'resonemang'))

    f20 = lambda x: (x ** 3 / 3 - x * x - 3 * x) / 2 + 2.5  # noqa: E731
    s = gr([(f20, BLA, -3, 5)], -3, 5, -3, 4, range(-3, 6), range(-3, 5),
           'En kurva som stiger till en topp där x = −1, sjunker till en botten där x = 3 och sedan stiger igen.', W=360, H=300)
    K(FT, 2, p(r'Figuren visar grafen till \(f\).') + s + p(r'För vilka \(x\) är \(f^{\prime}(x)\lt0\)?'),
      [li(r'Derivatans tecken: \(f^{\prime}(x)\lt0\) där grafen sjunker', p('Grafen sjunker från toppen där x = −1 till botten där x = 3.')),
       li('Slutsats', p(r'\(f^{\prime}(x)\lt0\) när \(-1\lt x\lt3\).'))],
      r'\(-1\lt x\lt3\)', 'Var lutar tangenterna nedåt? Det handlar om lutningen, inte om grafen ligger över eller under x-axeln.', r'\(-1\lt x\lt3\)',
      alt=[(r'\(x\lt-1\) eller \(x\gt3\)', 'Där stiger grafen, så derivatan är positiv.'),
           ('Där grafen ligger under x-axeln', 'Det gäller när f(x) är negativ. Derivatan beror på om grafen stiger eller sjunker.'),
           (r'\(-1\lt x\lt3\)', None),
           (r'\(x\gt3\)', 'Efter botten där x = 3 stiger grafen igen.')],
      formaga=('begrepp',))

    K(FF, 2, p(r'Antalet bakterier i en odling är \(N(t)\), där \(t\) är tiden i timmar. Det gäller att \(N(3)=8\,000\) och \(N^{\prime}(3)=1\,200\). Uppskatta \(N(3{,}25)\).'),
      [li(UPP, mt(r'N(3{,}25)\approx N(3)+N^{\prime}(3)\cdot0{,}25')),
       li('Sätt in', mt(r'8\,000+1\,200\cdot0{,}25=8\,000+300=8\,300'))],
      r'\(N(3{,}25)\approx8\,300\)', 'Hur mycket ökar antalet på en kvarts timme om ökningstakten är 1 200 per timme?', 8300,
      formaga=('procedur', 'modellering'))

    K(FF, 2, p('Vilket av följande är en momentan förändringshastighet?'),
      [li(MOM, p('En momentan förändringshastighet gäller ett ögonblick, inte ett tidsintervall.')),
       li('Hastighetsmätaren', p('Hastighetsmätaren visar farten just nu. De andra exemplen gäller hela intervall.'))],
      'Det hastighetsmätaren visar vid ett visst ögonblick.', 'Vilket av exemplen gäller ett enda ögonblick?',
      'Det hastighetsmätaren visar vid ett visst ögonblick',
      alt=[('Medelhastigheten under en bilresa', 'Medelhastigheten gäller hela resan, som är ett intervall.'),
           ('Det hastighetsmätaren visar vid ett visst ögonblick', None),
           ('Hur mycket priset ökade per år mellan 2020 och 2025', 'Det är en genomsnittlig förändring under fem år.'),
           ('Hur många meter en löpare sprang på en minut', 'Det är en sträcka under ett intervall, inte en hastighet i ett ögonblick.')],
      formaga=('begrepp',))

    K(FF, 2, p(r'Ett föremål rör sig längs en rak bana. Läget är \(s(t)\) meter efter \(t\) sekunder, och \(s^{\prime}(2)=6\) och \(s^{\prime}(8)=-2\). Vad betyder minustecknet i \(s^{\prime}(8)=-2\)?'),
      [li(r'Derivatan av läget är hastigheten: \(s^{\prime}(t)\)', p(r'Tecknet visar åt vilket håll föremålet rör sig.')),
       li('Tolkning', p('Vid t = 8 rör sig föremålet med 2 m/s åt motsatt håll mot vid t = 2.'))],
      'Föremålet rör sig åt motsatt håll, med farten 2 m/s.', 'Vad händer med läget s när derivatan är negativ?',
      'Föremålet rör sig åt motsatt håll, med farten 2 m/s',
      alt=[('Föremålet bromsar in', 'Inbromsning betyder att farten minskar. Tecknet på hastigheten visar riktningen.'),
           ('Föremålet befinner sig bakom startpunkten', 'Det skulle betyda att s(8) är negativt. Här är det derivatan som är negativ.'),
           ('Föremålet står still', 'Då vore derivatan 0.'),
           ('Föremålet rör sig åt motsatt håll, med farten 2 m/s', None)],
      formaga=('begrepp', 'modellering'))

    K(FT, 2, p(r'För en funktion \(f\) gäller att \(f(1)=3\) och \(f^{\prime}(1)=2\). Var skär tangenten i punkten där \(x=1\) \(y\)-axeln?'),
      [li(TL + r', här \(k=2\)', p(r'Tangenten är \(y=2x+m\) och går genom punkten \((1,\,3)\).')),
       li(r'Bestäm \(m\)', al(r'3=2\cdot1+m', r'm=1'))],
      r'Tangenten \(y=2x+1\) skär \(y\)-axeln i \(y=1\).', 'Tangenten går genom (1, 3) och har lutningen 2. Skriv den som y = kx + m.', 1,
      formaga=('begrepp', 'procedur'))

    K(FF, 2, p(r'Ett flygplan landar. Höjden är \(h(t)\) meter, där \(t\) är tiden i sekunder. Från höjden 900 m gäller att \(h^{\prime}(t)=-6\) hela vägen ned. Hur lång tid tar det att nå marken?'),
      [li(MOM, p('Planet sjunker 6 m varje sekund.')),
       li('Tiden', mt(r'\frac{900}{6}=150'))],
      'Det tar 150 s.', 'Hur många meter sjunker planet per sekund?', 150, enhet='s', formaga=('begrepp', 'modellering'))

    # ================================================================== nivå 3
    nara((0 - 6) / (6.5 - 2), -4 / 3)
    K(FT, 3, p(r'För en funktion \(f\) gäller att \(f(2)=6\). Tangenten i punkten där \(x=2\) skär \(x\)-axeln i \(x=6{,}5\). Bestäm \(f^{\prime}(2)\).'),
      [li(TL, p(r'Tangenten går genom \((2,\,6)\) och \((6{,}5,\,0)\).')),
       li('Räkna ut lutningen', mt(r'k=\frac{0-6}{6{,}5-2}=\frac{-6}{4{,}5}=-\frac43\approx-1{,}33'))],
      r'\(f^{\prime}(2)=-\frac43\approx-1{,}33\)', 'Vilka två punkter känner du på tangenten?', -4 / 3, tol=0.005, formaga=('begrepp', 'problemlösning'))

    K(FF, 3, p(r'En bil startar från stillastående. Läget är \(s(t)\) meter, och hastigheten \(s^{\prime}(t)\) ökar hela tiden. Medelhastigheten mellan \(t=0\) och \(t=10\) s är 8 m/s. Vilket påstående stämmer säkert?'),
      [li(r'Medelhastighet \(\dfrac{\Delta s}{\Delta t}\) och momentan hastighet \(s^{\prime}(t)\)', p('Hastigheten börjar på 0 och ökar hela tiden. Medelvärdet under intervallet är 8 m/s.')),
       li('Slutsats', p(r'Om hastigheten hela tiden var högst 8 m/s och bara 0 i början, skulle medelhastigheten bli mindre än 8. Därför är \(s^{\prime}(10)\gt8\).'))],
      r'\(s^{\prime}(10)\gt8\)', 'Hastigheten ökar från 0. Hur måste den vara i slutet för att medelvärdet ska bli 8?', r'\(s^{\prime}(10)\gt8\)',
      alt=[(r'\(s^{\prime}(10)=8\)', 'Då skulle hastigheten vara mindre än 8 m/s under hela resan, och medelhastigheten bli mindre än 8.'),
           (r'\(s^{\prime}(5)=8\)', 'Det gäller bara om hastigheten ökar lika mycket hela tiden. Det vet vi inte.'),
           (r'\(s^{\prime}(10)\gt8\)', None),
           ('Bilen har kört 8 m', 'Bilen har kört 8 · 10 = 80 m.')],
      formaga=('begrepp', 'resonemang'))

    K(FF, 3, p(r'En boll kastas uppåt. Höjden är \(h(t)\) meter efter \(t\) sekunder. Det gäller att \(h(4)=30\) och \(h^{\prime}(4)=-5\). Uppskatta när bollen är på höjden 27,5 m.'),
      [li(UPP, mt(r'h(4+\Delta t)\approx30-5\cdot\Delta t')),
       li('Sätt lika med 27,5', al(r'30-5\Delta t=27{,}5', r'\Delta t=0{,}5')),
       li('Tidpunkten', mt(r't\approx4+0{,}5=4{,}5'))],
      r'När \(t\approx4{,}5\) s.', 'Bollen sjunker 5 m per sekund. Hur lång tid tar det att sjunka 2,5 m?', 4.5, enhet='s', mr=True,
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    K(FT, 4, p(r'Linjen \(y=3x+b\) tangerar kurvan \(y=x^2+1\). Det betyder att linjen och kurvan bara har en gemensam punkt. Bestäm \(b\).'),
      [li('En tangent och en parabel har exakt en gemensam punkt', mt(r'x^2+1=3x+b\iff x^2-3x+1-b=0')),
       li(r'pq-formeln: en lösning när \(\left(\frac p2\right)^2-q=0\)', al(r'\left(\frac32\right)^2-(1-b)=0', r'2{,}25-1+b=0', r'b=-1{,}25')),
       li('Kontroll', p(r'\(x^2-3x+2{,}25=(x-1{,}5)^2=0\), så den enda gemensamma punkten har \(x=1{,}5\).'))],
      r'\(b=-1{,}25\)', 'Sätt uttrycken lika. Hur många lösningar ska ekvationen ha, och när har pq-formeln bara en lösning?', -1.25,
      formaga=('problemlösning', 'begrepp'))

    # ================================================================== nivå 5
    K(FT, 5, p(r'Grafen till \(f\) är symmetrisk kring \(y\)-axeln, det vill säga \(f(-x)=f(x)\) för alla \(x\). Det gäller att \(f^{\prime}(2)=1{,}6\). Bestäm \(f^{\prime}(-2)\) och motivera.'),
      [li('Spegla grafen i y-axeln', p('Delen av grafen till vänster om y-axeln är en spegelbild av delen till höger. När en linje speglas i y-axeln byter lutningen tecken.')),
       li(TL, p(r'Tangenten i \(x=2\) har lutningen 1,6. Dess spegelbild är tangenten i \(x=-2\) och har lutningen \(-1{,}6\).')),
       li('Kontroll med en känd funktion', p(r'För \(f(x)=0{,}4x^2\) är lutningen 1,6 i \(x=2\) och \(-1{,}6\) i \(x=-2\).'))],
      r'\(f^{\prime}(-2)=-1{,}6\)', 'Rita en kurva som är symmetrisk kring y-axeln, till exempel en parabel. Hur lutar tangenterna i x = 2 och x = −2?', -1.6,
      formaga=('resonemang', 'begrepp'))

    K(FT, 5, p(r'Funktionen \(g\) definieras av \(g(x)=f(x-2)\). Grafen till \(g\) är grafen till \(f\) förskjuten 2 enheter åt höger. Det gäller att \(f^{\prime}(1)=6{,}5\). Bestäm \(g^{\prime}(3)\) och motivera.'),
      [li('En förskjutning åt höger ändrar inte formen på grafen', p(r'Punkten där \(x=1\) på grafen till \(f\) flyttas till \(x=3\) på grafen till \(g\), eftersom \(g(3)=f(1)\).')),
       li(TL, p('Tangenten flyttas med, utan att vridas. Lutningen är därför densamma.'), mt(r'g^{\prime}(3)=f^{\prime}(1)=6{,}5'))],
      r'\(g^{\prime}(3)=6{,}5\)', 'Vilken punkt på grafen till f hamnar i x = 3 efter förskjutningen?', 6.5, formaga=('resonemang', 'begrepp'))

    nara(7 + 2 * (0 - 3.5), 0)
    K(FT, 5, p(r'För en funktion \(f\) gäller att \(f(a)=7\) och \(f^{\prime}(a)=2\), där \(a\) är ett okänt tal. Tangenten i punkten där \(x=a\) går genom origo. Bestäm \(a\).'),
      [li(TL + r', här \(k=2\)', p(r'Tangenten går genom \((a,\,7)\) och har lutningen 2.'), mt(r'y=7+2(x-a)')),
       li('Tangenten går genom origo', al(r'0=7+2(0-a)', r'2a=7', r'a=3{,}5')),
       li('Kontroll', p(r'Lutningen från origo till \((3{,}5,\,7)\) är \(\frac{7}{3{,}5}=2\).'))],
      r'\(a=3{,}5\)', 'Tangenten går genom både origo och punkten (a, 7). Vilken lutning har linjen mellan dem?', 3.5,
      formaga=('problemlösning', 'begrepp'))


bygg()
if __name__ == '__main__':
    G.main({1: 13, 2: 12, 3: 3, 4: 1, 5: 3})
