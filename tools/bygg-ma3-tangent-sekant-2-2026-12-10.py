r"""Påfyllnad Ma3c tangent_sekant, andra omgången (10 december 2026), omgång 44 i den löpande påfyllnaden.

Användaren vill fylla på Ma3c i lektionsordning efter NP; tangent och sekant är första lektionen (14/12, s. 55–57).
Området hade 74 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
sekanter och tangenter i grafer (sju figurer), tabeller med medelförändring i sammanhang (följare, hiss, försäljning),
sekantlutningar som närmar sig tangentens lutning, förenklade sekantuttryck, tangentens lutning som gränsvärde,
tangentens ekvation och villkor på sekanter. Ingen deriveringsregel används. Inga svar upprepar ett annat kort i
området. Logg: agent/MA3_TANGENT_SEKANT_2_2026-12-10.md.

  python tools/bygg-ma3-tangent-sekant-2-2026-12-10.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('tangent_sekant', 1, ['1b', '1c'], 'ma3 tangent_sekant 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FS, FL = 'Sekant, tangent och gränsvärde', 'Läsa av sekanter och tangenter i grafer'
SEK = r'Sekantens lutning: \(k=\dfrac{f(b)-f(a)}{b-a}\)'
LUT = r'Lutningen genom två punkter: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
MED = r'Medelförändring: \(\dfrac{\Delta y}{\Delta x}\)'
TANG = r'Tangentens lutning är ett gränsvärde: \(k=\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}\)'


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def lin(k, m):
    return lambda x: k * x + m  # noqa: E731


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    f = lambda x: 4 - x * x  # noqa: E731
    nara((f(3) - f(1)) / (3 - 1), -4)
    fig = gr([(f, BLA, -3, 3.3), (lin(-4, 7), ORA, 0.55, 3.2)], -3, 4, -6, 5, range(-3, 5), range(-6, 6),
             'Grafen till f med en orange sekant genom punkterna A = (1, 3) och B = (3, −5)',
             punkter=[(1, 3, 'A', 10, -6, 'start'), (3, -5, 'B', 10, 4, 'start')])
    K(FL, 1, p(r'Figuren visar grafen till \(f\) och en sekant genom punkterna \(A\) och \(B\) på grafen.') + fig
      + p('Bestäm sekantens lutning.'),
      [li('Läs av punkterna i rutnätet', p(r'\(A=(1,\,3)\) och \(B=(3,\,-5)\)')),
       li(LUT, mt(r'k=\frac{-5-3}{3-1}=\frac{-8}{2}=-4'))],
      'Sekantens lutning är −4.', 'Läs av koordinaterna för A och B. Hur mycket ändras y när x ökar från 1 till 3?', -4)

    K(FL, 1, p('Tabellen visar hur många följare ett konto i sociala medier har efter olika antal veckor.')
      + tabell(['Vecka', '0', '2', '4', '6', '8'], [['Följare', '120', '180', '270', '390', '450']])
      + p('Hur många följare per vecka ökade kontot i genomsnitt mellan vecka 2 och vecka 8?'),
      [li(MED + ' mellan vecka 2 och vecka 8', mt(r'\frac{450-180}{8-2}=\frac{270}{6}=45')),
       li('Tolkning', p('Det är lutningen för sekanten mellan punkterna (2, 180) och (8, 450).'))],
      'Kontot ökade i genomsnitt med 45 följare per vecka.', 'Hur många nya följare blev det, och på hur många veckor?',
      45, enhet='följare per vecka')

    k0 = (2 / 7) ** (1 / 20)
    T = lambda t: 20 + 70 * k0 ** t  # noqa: E731
    nara(T(20), 40)
    fig = gr([(T, BLA, 0, 30)], 0, 30, 0, 100, range(0, 31, 5), range(0, 101, 10),
             'Grafen visar kaffets temperatur T i grader Celsius efter t minuter, med punkterna (0, 90) och (20, 40)',
             punkter=[(0, 90, 'A', 8, -8, 'start'), (20, 40, 'B', 6, -10, 'start')], xl='t (min)', yl='T (°C)', W=400)
    K(FL, 1, p('Grafen visar hur temperaturen hos en kopp kaffe sjunker när den står på ett bord.') + fig
      + p('Med hur många grader per minut ändras temperaturen i genomsnitt under de första 20 minuterna?'),
      [li('Läs av temperaturen vid start och efter 20 minuter', p(r'\(A=(0,\,90)\) och \(B=(20,\,40)\)')),
       li(MED, mt(r'\frac{\Delta T}{\Delta t}=\frac{40-90}{20-0}=\frac{-50}{20}=-2{,}5')),
       li('Tolkning', p('Minustecknet betyder att temperaturen sjunker, i genomsnitt 2,5 grader per minut.'))],
      'Temperaturen ändras i genomsnitt med −2,5 °C per minut.', 'Läs av temperaturen vid t = 0 och t = 20. Blir ändringen positiv eller negativ?',
      -2.5, enhet='°C/min')

    nara((27 - 1) / 2, 13)
    K(FS, 1, p(r'En sekant dras till kurvan \(y=x^3\) genom kurvans punkter där \(x=1\) och \(x=3\).')
      + p('Hur stor är sekantens lutning?'),
      [li('Beräkna funktionsvärdena', mt(r'f(1)=1^3=1\qquad f(3)=3^3=27')),
       li(SEK, mt(r'k=\frac{27-1}{3-1}=\frac{26}{2}=13'))],
      'Sekantens lutning är 13.', 'Räkna först ut y-koordinaterna för de två punkterna.', 13)

    f = lambda x: 1.5 * x - 0.5 + 0.5 * (x - 3) ** 2  # noqa: E731
    nara(f(3), 4)
    fig = gr([(f, BLA, -1.65, 4.6), (lin(1.5, -0.5), ROD, -2.3, 5)], -3, 5, -4, 8, range(-3, 6), range(-4, 9),
             'Grafen till f och en röd tangent i punkten P = (3, 4). Tangenten går genom rutkryssen (−1, −2) och (3, 4).',
             punkter=[(3, 4, 'P', 10, 16, 'start')], H=340)
    K(FL, 1, p(r'Den röda linjen är tangent till grafen till \(f\) i punkten \(P\).') + fig + p('Bestäm tangentens lutning.'),
      [li('Välj två punkter på tangenten där den går genom rutkryss', p(r'Till exempel \((-1,\,-2)\) och \((3,\,4)\).')),
       li(LUT, mt(r'k=\frac{4-(-2)}{3-(-1)}=\frac{6}{4}=1{,}5'))],
      'Tangentens lutning är 1,5.', 'Leta upp två rutkryss som den röda linjen går rakt igenom.', 1.5)

    f = lambda x: x ** 3 / 6 - x  # noqa: E731
    fig = gr([(f, BLA, -3.35, 3.3)], -3.5, 3.5, -3, 3, range(-3, 4), range(-3, 4),
             'Grafen till f med punkterna A vid x = −3, B vid x = −1, C vid x = 1 och D vid x = 2',
             punkter=[(-3, f(-3), 'A', 10, 4, 'start'), (-1, f(-1), 'B', -4, -12, 'middle'),
                      (1, f(1), 'C', 2, 20, 'middle'), (2, f(2), 'D', 10, 6, 'start')])
    K(FL, 1, p(r'Figuren visar grafen till \(f\) och fyra punkter \(A\), \(B\), \(C\) och \(D\) på grafen.') + fig
      + p('I vilken av punkterna har tangenten störst lutning?'),
      [li(r'Tangentens lutning: \(k>0\) när grafen stiger', p('I B och C sjunker grafen, så där är lutningen negativ.')),
       li('Jämför punkterna där grafen stiger', p('Grafen stiger både i A och i D, men den är mycket brantare i A.'))],
      'Tangenten har störst lutning i punkten A.', 'Tänk dig en linje som nuddar grafen i varje punkt. Var stiger linjen brantast?',
      'Punkten A', alt=[('Punkten D', 'Grafen stiger i D, men mindre brant än i A.'), ('Punkten A', None),
                        ('Punkten B', 'Grafen sjunker i B, så tangentens lutning är negativ.'),
                        ('Punkten C', 'Grafen sjunker i C, så tangentens lutning är negativ.')], formaga=('begrepp',))

    K(FS, 1, p('En rät linje skär en kurva i två punkter. Vad kallas linjen?'),
      [li(r'En sekant går genom två punkter på kurvan: \(k=\dfrac{f(b)-f(a)}{b-a}\)',
          p('En tangent nuddar kurvan i en punkt och har samma lutning som kurvan där.'))],
      'Linjen kallas en sekant.', 'Vilket av orden betyder en linje genom två punkter på kurvan?', 'En sekant',
      alt=[('En tangent', 'En tangent nuddar kurvan i en punkt och har samma lutning som kurvan där.'), ('En sekant', None),
           ('En asymptot', 'En asymptot är en linje som kurvan närmar sig men aldrig når.'),
           ('En symmetrilinje', 'En symmetrilinje delar en graf i två spegelvända halvor.')], formaga=('begrepp',))

    nara((math.sqrt(4) - math.sqrt(0)) / 4, 0.5)
    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\sqrt{x}\).')
      + p(r'Bestäm lutningen för sekanten mellan \(x=0\) och \(x=4\).'),
      [li('Beräkna funktionsvärdena', mt(r'f(0)=\sqrt0=0\qquad f(4)=\sqrt4=2')),
       li(SEK, mt(r'k=\frac{2-0}{4-0}=\frac{2}{4}=0{,}5'))],
      'Sekantens lutning är 0,5.', 'Vilka y-värden har grafen när x = 0 och x = 4?', 0.5)

    K(FL, 1, p('En hiss åker uppåt i ett höghus. Tabellen visar hur högt hissen är efter olika antal sekunder.')
      + tabell(['Tid (s)', '0', '4', '8', '12'], [['Höjd (m)', '0', '10', '22', '30']])
      + p('Bestäm hissens medelhastighet under de första 8 sekunderna.'),
      [li(MED + r', som här är \(\dfrac{\Delta s}{\Delta t}\)', mt(r'\frac{22-0}{8-0}=\frac{22}{8}=2{,}75')),
       li('Tolkning', p('Hissen åker i genomsnitt 2,75 meter uppåt varje sekund.'))],
      'Hissens medelhastighet är 2,75 m/s.', 'Hur långt åker hissen, och på hur lång tid?', 2.75, enhet='m/s', mr=True)

    K(FS, 1, p(r'Linjen \(y=5-0{,}6x\) är tangent till grafen till \(f\) i punkten där \(x=3\).')
      + p('Bestäm tangentens lutning.'),
      [li(r'Räta linjens ekvation: \(y=kx+m\)', mt(r'y=5-0{,}6x=-0{,}6x+5')),
       li('Lutningen är talet framför x', mt(r'k=-0{,}6'))],
      'Tangentens lutning är −0,6.', 'Skriv linjen som y = kx + m. Vilket tal står framför x?', -0.6, formaga=('begrepp',))

    f = lambda x: 6 - x / 2  # noqa: E731
    nara((f(6) - f(-2)) / 8, -0.5)
    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=6-\dfrac{x}{2}\).')
      + p(r'Bestäm lutningen för sekanten mellan \(x=-2\) och \(x=6\).'),
      [li('Beräkna funktionsvärdena', mt(r'f(-2)=6+1=7\qquad f(6)=6-3=3')),
       li(SEK, mt(r'k=\frac{3-7}{6-(-2)}=\frac{-4}{8}=-0{,}5')),
       li('Grafen är en rät linje', p('Alla sekanter till en rät linje har samma lutning som linjen själv, här −0,5.'))],
      'Sekantens lutning är −0,5.', 'Räkna ut f(−2) och f(6) först. Vad blir det när du sätter in x = −2?', -0.5)

    s = lambda t: 1.25 * t * t + 2.5 * t  # noqa: E731
    nara(s(2), 10)
    nara(s(6), 60)
    fig = gr([(s, BLA, 0, 8)], 0, 8, 0, 100, range(0, 9), range(0, 101, 10),
             'Grafen visar sträckan s i meter som en bil har kört efter t sekunder, med punkterna (2, 10) och (6, 60)',
             punkter=[(2, 10, 'A', -10, -10, 'end'), (6, 60, 'B', -8, -8, 'end')], xl='t (s)', yl='s (m)', W=400)
    K(FL, 1, p('En bil startar vid ett trafikljus. Grafen visar hur långt bilen har kört efter olika antal sekunder.') + fig
      + p('Bestäm bilens medelhastighet mellan \\(t=2\\) och \\(t=6\\).'),
      [li('Läs av sträckorna i grafen', p(r'\(A=(2,\,10)\) och \(B=(6,\,60)\)')),
       li(MED + r', som här är \(\dfrac{\Delta s}{\Delta t}\)', mt(r'\frac{60-10}{6-2}=\frac{50}{4}=12{,}5'))],
      'Bilens medelhastighet är 12,5 m/s.', 'Läs av hur långt bilen har kört vid t = 2 och vid t = 6.', 12.5, enhet='m/s', mr=True)

    # ================================================================== nivå 2
    f = lambda x: x * x + 4 * x  # noqa: E731
    nara((f(1.01) - f(1)) / 0.01, 6.01, 1e-9)
    K(FS, 2, p(r'Punkten \(P=(1,\,5)\) ligger på grafen till \(f(x)=x^2+4x\). Punkten \(Q\) på grafen har \(x\)-koordinaten 1,01.')
      + p(r'Bestäm lutningen för sekanten genom \(P\) och \(Q\).'),
      [li('Beräkna y-koordinaten för Q', mt(r'f(1{,}01)=1{,}01^2+4\cdot1{,}01=1{,}0201+4{,}04=5{,}0601')),
       li(SEK, mt(r'k=\frac{5{,}0601-5}{1{,}01-1}=\frac{0{,}0601}{0{,}01}=6{,}01')),
       li('Tolkning', p('Q ligger mycket nära P, så sekanten är nästan samma linje som tangenten i P.'))],
      'Sekantens lutning är 6,01.', 'Räkna ut f(1,01) noga med alla decimaler innan du dividerar.', 6.01, mr=True)

    rad = [(h, (2 ** h - 1) / h) for h in (0.1, 0.01, 0.001)]
    nara(rad[2][1], 0.69339, 1e-5)
    K(FS, 2, p(r'För \(f(x)=2^x\) har sekanten mellan \(x=0\) och \(x=h\) de här lutningarna.')
      + tabell([r'\(h\)', '0,1', '0,01', '0,001'], [['Lutning', '0,7177', '0,6956', '0,6934']])
      + p(r'Uppskatta tangentens lutning i punkten \((0,\,1)\).'),
      [li(TANG, p('När h blir mindre närmar sig sekanten tangenten i (0, 1).')),
       li('Läs av vad lutningarna närmar sig', p('0,7177 → 0,6956 → 0,6934. De två sista värdena skiljer sig bara i tredje decimalen.'),
          mt(r'k\approx0{,}69'))],
      'Tangentens lutning är cirka 0,69.', 'Vilket tal kommer lutningarna närmare när h blir mindre?', 0.69, tol=0.01)

    f = lambda x: 0.5 * x * x - 1  # noqa: E731
    nara(f(2), 1)
    fig = gr([(f, BLA, -3.3, 3.3), (lin(2, -3), ROD, -0.5, 4)], -3, 4, -4, 5, range(-3, 5), range(-4, 6),
             'Grafen till f och en röd tangent i punkten P = (2, 1). Tangenten skär y-axeln i (0, −3).',
             punkter=[(2, 1, 'P', 10, 8, 'start')])
    UT(FL, 2, p(r'Den röda linjen är tangent till grafen till \(f\) i punkten \(P\).') + fig + p('Bestäm tangentens ekvation.'),
       [li(r'Räta linjens ekvation: \(y=kx+m\)', p(r'Tangenten skär \(y\)-axeln i \((0,\,-3)\), så \(m=-3\).')),
        li(LUT + r' med \((0,\,-3)\) och \(P=(2,\,1)\)', mt(r'k=\frac{1-(-3)}{2-0}=\frac{4}{2}=2')),
        li('Sätt in k och m', mt(r'y=2x-3'))],
       r'\(y=2x-3\)', 'Var skär tangenten y-axeln? Använd den punkten och P för att få lutningen.', svar='y=2x-3')

    h = lambda t: 25 * t - 5 * t * t  # noqa: E731
    nara(h(1) - h(0), 20)
    K(FS, 2, p(r'En boll sparkas rakt upp. Höjden över marken efter \(t\) sekunder är \(h(t)=25t-5t^2\) meter.')
      + p('Bestäm bollens medelhastighet under den första sekunden.'),
      [li('Höjden vid start och efter en sekund', mt(r'h(0)=0\qquad h(1)=25-5=20')),
       li(MED + r', som här är \(\dfrac{\Delta h}{\Delta t}\)', mt(r'\frac{h(1)-h(0)}{1-0}=\frac{20-0}{1}=20'))],
      'Medelhastigheten under den första sekunden är 20 m/s.', 'Den första sekunden är tiden från t = 0 till t = 1.',
      20, enhet='m/s')

    f = lambda x: x * x - 8 * x  # noqa: E731
    nara(f(6), f(2))
    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-8x\). Sekanten mellan \(x=2\) och \(x=b\), där \(b\ne2\), är horisontell.')
      + p(r'Bestäm \(b\).'),
      [li(r'En horisontell sekant har lutningen 0, så \(f(b)=f(2)\)', mt(r'f(2)=4-16=-12')),
       li(r'Lös \(b^2-8b=-12\) med pq-formeln', al(r'b^2-8b+12=0', r'b=4\pm\sqrt{16-12}=4\pm2')),
       li('Välj lösningen som inte är 2', mt(r'b=6'))],
      r'\(b=6\)', 'När är en sekant horisontell? Vilket villkor ger det för funktionsvärdena?', 6)

    f = lambda x: 3 - 2 * x / 3 - 0.25 * x * x  # noqa: E731
    fig = gr([(f, BLA, -4, 3.7), (lin(-2 / 3, 3), ROD, -4, 3.6)], -4, 4, -3, 6, range(-4, 5), range(-3, 7),
             'Grafen till f och en röd tangent i punkten P = (0, 3). Tangenten går genom rutkryssen (−3, 5) och (3, 1).',
             punkter=[(0, 3, 'P', 8, -10, 'start')])
    K(FL, 2, p(r'Den röda linjen tangerar grafen till \(f\) i punkten \(P\).') + fig + p('Hur stor är tangentens lutning?'),
      [li('Hitta två rutkryss på tangenten', p(r'Linjen går genom \((-3,\,5)\) och \((3,\,1)\).')),
       li(LUT, mt(r'k=\frac{1-5}{3-(-3)}=\frac{-4}{6}=-\frac23\approx-0{,}67'))],
      r'Tangentens lutning är \(-\frac23\approx-0{,}67\).', 'Följ linjen åt båda hållen tills den träffar ett rutkryss.',
      -2 / 3, tol=0.01)

    nara((2 * (-1 + 0.3) ** 2 - 2) / 0.3, 2 * 0.3 - 4)
    UT(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=2x^2\).')
       + p(r'Förenkla uttrycket för sekantens lutning mellan \(x=-1\) och \(x=-1+h\), där \(h\ne0\).'),
       [li(SEK, mt(r'k=\frac{f(-1+h)-f(-1)}{h}')),
        li('Utveckla kvadraten', al(r'f(-1+h)=2(1-2h+h^2)=2-4h+2h^2', r'f(-1)=2')),
        li('Förkorta med h', mt(r'k=\frac{2-4h+2h^2-2}{h}=\frac{-4h+2h^2}{h}=-4+2h'))],
       r'\(2h-4\)', 'Skriv ut f(−1 + h) med kvadreringsregeln och ta bort det som tar ut varandra.', svar='2h-4')

    K(FL, 2, p('Tabellen visar ett företags försäljning olika månader under ett år.')
      + tabell(['Månad', '1', '3', '5', '7', '9'], [['Försäljning (tkr)', '260', '300', '350', '420', '480']])
      + p('Bestäm den genomsnittliga förändringen i försäljning per månad från månad 3 till månad 9.'),
      [li(MED + ' mellan månad 3 och månad 9', mt(r'\frac{480-300}{9-3}=\frac{180}{6}=30')),
       li('Tolkning', p('Försäljningen ökade i genomsnitt med 30 tkr per månad.'))],
      'Den genomsnittliga förändringen är 30 tkr per månad.', 'Hur mycket ökade försäljningen, och på hur många månader?',
      30, enhet='tkr per månad')

    f = lambda x: x ** 3 - x  # noqa: E731
    nara((f(4) - f(2)) / 2, 27)
    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-x\).')
      + p(r'Bestäm lutningen för sekanten mellan \(x=2\) och \(x=4\).'),
      [li('Beräkna funktionsvärdena', mt(r'f(2)=8-2=6\qquad f(4)=64-4=60')),
       li(SEK, mt(r'k=\frac{60-6}{4-2}=\frac{54}{2}=27'))],
      'Sekantens lutning är 27.', 'Börja med att räkna ut f(2) och f(4).', 27)

    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2\). Sekanten mellan \(x=1\) och \(x=3\) har lutningen 14.')
      + p(r'Bestäm \(a\).'),
      [li(SEK, mt(r'k=\frac{f(3)-f(1)}{3-1}=\frac{9a-a}{2}=\frac{8a}{2}=4a')),
       li('Sätt lutningen lika med 14', al(r'4a=14', r'a=3{,}5'))],
      r'\(a=3{,}5\)', 'Skriv f(3) och f(1) med a kvar. Vad blir sekantens lutning uttryckt i a?', 3.5)

    # ================================================================== nivå 3
    f = lambda x: x * x + 3 * x  # noqa: E731
    nara((f(2.001) - f(2)) / 0.001, 7.001, 1e-6)
    K(FS, 3, p(r'Punkten \((2,\,10)\) ligger på grafen till \(f(x)=x^2+3x\).')
      + p(r'Bestäm tangentens lutning i punkten genom att förenkla sekantens lutning mellan \(x=2\) och \(x=2+h\) och sedan låta \(h\) gå mot 0.'),
      [li(SEK, mt(r'k=\frac{f(2+h)-f(2)}{h}')),
       li(r'Utveckla \(f(2+h)\)', mt(r'f(2+h)=(2+h)^2+3(2+h)=4+4h+h^2+6+3h=10+7h+h^2')),
       li('Förkorta med h', mt(r'k=\frac{10+7h+h^2-10}{h}=\frac{7h+h^2}{h}=7+h')),
       li(TANG, mt(r'\lim_{h\to0}(7+h)=7'))],
      'Tangentens lutning är 7.', 'Skriv ut f(2 + h) och förenkla täljaren innan du låter h gå mot 0.', 7)

    nara(4 - (-2) * 3, 10)
    K(FS, 3, p(r'Tangenten till grafen till \(f\) i punkten där \(x=3\) har lutningen −2. Funktionsvärdet \(f(3)\) är 4.')
      + p(r'I vilken punkt skär tangenten \(y\)-axeln? Ange \(y\)-koordinaten.'),
      [li(r'Räta linjens ekvation: \(y=kx+m\) med \(k=-2\)', p(r'Tangenten går genom \((3,\,4)\), eftersom \(f(3)=4\).')),
       li('Sätt in punkten och lös ut m', al(r'4=-2\cdot3+m', r'm=10')),
       li('Skärningen med y-axeln', p(r'Tangenten är \(y=-2x+10\) och skär \(y\)-axeln i \((0,\,10)\).'))],
      r'Tangenten skär \(y\)-axeln i \((0,\,10)\).', 'Vilken punkt vet du att tangenten går genom? Använd den och lutningen.', 10)

    s = lambda t: 1.4 * t * t  # noqa: E731
    nara((s(5.001) - s(5)) / 0.001, 14.0014, 1e-6)
    K(FS, 3, p(r'Ett tåg lämnar en station. Efter \(t\) sekunder har det kört \(s(t)=1{,}4t^2\) meter.')
      + p(r'Bestäm tågets hastighet när \(t=5\) genom att låta tidsintervallet från \(t=5\) till \(t=5+h\) bli allt kortare.'),
      [li(MED + r' från \(t=5\) till \(t=5+h\)', mt(r'\frac{s(5+h)-s(5)}{h}=\frac{1{,}4(25+10h+h^2)-35}{h}')),
       li('Förenkla', mt(r'\frac{35+14h+1{,}4h^2-35}{h}=\frac{14h+1{,}4h^2}{h}=14+1{,}4h')),
       li(TANG + ' (här hastigheten)', mt(r'\lim_{h\to0}(14+1{,}4h)=14'))],
      'Tågets hastighet är 14 m/s när t = 5.', 'Ställ upp medelhastigheten från t = 5 till t = 5 + h och förenkla.', 14,
      enhet='m/s', mr=True)

    K(FS, 3, p(r'För \(f(x)=x^2\) dras sekanten genom punkterna på grafen där \(x=1\) och \(x=8\).')
      + p('I vilken punkt har grafen en tangent som är parallell med sekanten? Ange x-koordinaten.'),
      [li(SEK, mt(r'k=\frac{64-1}{8-1}=\frac{63}{7}=9')),
       li(TANG + r' i punkten där \(x=a\)', mt(r'\frac{(a+h)^2-a^2}{h}=\frac{2ah+h^2}{h}=2a+h\ \to\ 2a')),
       li('Parallella linjer har samma lutning', al(r'2a=9', r'a=4{,}5'))],
      r'Tangenten i punkten där \(x=4{,}5\) är parallell med sekanten.',
      'Räkna ut sekantens lutning. Vilken lutning har tangenten till x² i en punkt där x = a?', 4.5)

    f = lambda x: x ** 3 - 6 * x  # noqa: E731
    a = math.sqrt(6)
    nara(f(a), f(-a), 1e-9)
    K(FS, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-6x\). Sekanten mellan \(x=-a\) och \(x=a\), där \(a>0\), är horisontell.')
      + p(r'Bestäm \(a\).'),
      [li(SEK, mt(r'k=\frac{f(a)-f(-a)}{a-(-a)}=\frac{(a^3-6a)-(-a^3+6a)}{2a}=\frac{2a^3-12a}{2a}=a^2-6')),
       li('Horisontell sekant: lutningen är 0', al(r'a^2-6=0', r'a=\sqrt6\approx2{,}45'))],
      r'\(a=\sqrt6\approx2{,}45\)', 'Ställ upp sekantens lutning med a och förkorta. När är lutningen 0?', a, tol=0.01, mr=True)

    # ================================================================== nivå 4
    UT(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\).')
       + p(r'Bestäm ekvationen för tangenten i punkten där \(x=2\). Bestäm lutningen som ett gränsvärde av sekanternas lutning.'),
       [li(SEK + r' mellan \(x=2\) och \(x=2+h\)', mt(r'k=\frac{(2+h)^3-8}{h}')),
        li(r'Utveckla \((2+h)^3=(2+h)(4+4h+h^2)\)', mt(r'(2+h)^3=8+12h+6h^2+h^3')),
        li(TANG, mt(r'\frac{12h+6h^2+h^3}{h}=12+6h+h^2\ \to\ 12')),
        li(r'Räta linjens ekvation genom \((2,\,8)\): \(y=kx+m\)', al(r'8=12\cdot2+m', r'm=-16')),
        li('Tangentens ekvation', mt(r'y=12x-16'))],
       r'\(y=12x-16\)', 'Utveckla (2 + h)³ som (2 + h)(2 + h)². Vilken punkt på grafen går tangenten genom?',
       svar='y=12x-16', formaga=('procedur', 'problemlösning'))

    N = lambda t: 60 * t - 4 * t * t  # noqa: E731
    nara((N(4.001) - N(4)) / 0.001, 28 - 0.004, 1e-6)
    K(FS, 4, p(r'Antalet besökare i en nöjespark \(t\) timmar efter öppningen kan beskrivas med \(N(t)=60t-4t^2\).')
      + p(r'Hur snabbt ökar antalet besökare när \(t=4\)? Bestäm förändringshastigheten som ett gränsvärde.'),
      [li(MED + r' från \(t=4\) till \(t=4+h\)', mt(r'\frac{N(4+h)-N(4)}{h}')),
       li('Beräkna funktionsvärdena', al(r'N(4)=240-64=176',
                                          r'N(4+h)=240+60h-4(16+8h+h^2)=176+28h-4h^2')),
       li('Förkorta med h', mt(r'\frac{28h-4h^2}{h}=28-4h')),
       li(TANG, mt(r'\lim_{h\to0}(28-4h)=28'))],
      'Antalet besökare ökar med 28 personer per timme när t = 4.',
      'Ställ upp ändringskvoten från t = 4 till t = 4 + h och förenkla innan h går mot 0.', 28, enhet='personer per timme',
      formaga=('procedur', 'modellering'))

    f = lambda x: x * x - 3 * x + 2  # noqa: E731
    nara((f(4) - f(0)) / 4, 1)
    K(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+bx+2\), där \(b\) är en konstant. Sekanten mellan \(x=0\) och \(x=4\) har lutningen 1.')
      + p(r'Bestäm lutningen för tangenten i punkten där \(x=-1\).'),
      [li(SEK, mt(r'k=\frac{f(4)-f(0)}{4-0}=\frac{(16+4b+2)-2}{4}=4+b')),
       li('Lutningen är 1', al(r'4+b=1', r'b=-3')),
       li(TANG + r' med \(f(x)=x^2-3x+2\)',
          al(r'\frac{f(-1+h)-f(-1)}{h}=\frac{(1-2h+h^2)+3-3h+2-6}{h}', r'=\frac{-5h+h^2}{h}=-5+h\ \to\ -5'))],
      'Tangentens lutning är −5.', 'Bestäm först b med hjälp av sekanten. Ställ sedan upp sekanten från x = −1 till x = −1 + h.',
      -5, formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 5
    f = lambda x: x * x - 4 * x  # noqa: E731
    nara((f(11) - f(-1)) / 12, 6)
    K(FS, 5, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4x\). Sekanten mellan \(x=-1\) och \(x=b\), där \(b>-1\), är parallell med tangenten i punkten där \(x=5\).')
      + p(r'Bestäm \(b\).'),
      [li(TANG + r' i punkten där \(x=5\)',
          al(r'\frac{f(5+h)-f(5)}{h}=\frac{(25+10h+h^2-20-4h)-5}{h}', r'=\frac{6h+h^2}{h}=6+h\ \to\ 6')),
       li(SEK + r' mellan \(x=-1\) och \(x=b\)', mt(r'k=\frac{(b^2-4b)-5}{b+1}=\frac{(b-5)(b+1)}{b+1}=b-5')),
       li('Parallella linjer har samma lutning', al(r'b-5=6', r'b=11')),
       li('Kontroll', mt(r'\frac{f(11)-f(-1)}{12}=\frac{77-5}{12}=6'))],
      r'\(b=11\)', 'Bestäm tangentens lutning i x = 5 som ett gränsvärde. Faktorisera sedan täljaren i sekantens lutning.',
      11, formaga=('problemlösning', 'resonemang'))

    a = math.sqrt(7 / 3)
    nara(3 * a * a, (27 + 1) / 4)
    K(FS, 5, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\). Sekanten dras mellan punkterna på grafen där \(x=-1\) och \(x=3\).')
      + p('Någonstans mellan punkterna har grafen en tangent som är parallell med sekanten. Bestäm x-koordinaten för den punkten.'),
      [li(SEK, mt(r'k=\frac{27-(-1)}{3-(-1)}=\frac{28}{4}=7')),
       li(TANG + r' i punkten där \(x=a\)',
          al(r'\frac{(a+h)^3-a^3}{h}=\frac{3a^2h+3ah^2+h^3}{h}', r'=3a^2+3ah+h^2\ \to\ 3a^2')),
       li('Samma lutning som sekanten', al(r'3a^2=7', r'a=\pm\sqrt{\tfrac73}\approx\pm1{,}53')),
       li('Välj punkten mellan x = −1 och x = 3', p(r'\(-1{,}53\) ligger utanför intervallet, så \(a=\sqrt{7/3}\approx1{,}53\).'))],
      r'Punkten har \(x=\sqrt{7/3}\approx1{,}53\).',
      'Ställ upp tangentens lutning i x = a som ett gränsvärde. Vilket a ger samma lutning som sekanten?', a, tol=0.01,
      mr=True, formaga=('problemlösning', 'resonemang'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
