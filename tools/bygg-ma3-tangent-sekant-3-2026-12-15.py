r"""Påfyllnad Ma3c tangent_sekant, tredje omgången (15 december 2026), omgång 52 i den löpande påfyllnaden.

Användaren 2026-12-15: ”ska vi kanske lägga till lite fler uppgifter i ma3 på gränsvärde, sekanter och tangenter”.
Området hade 106 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
sekanter och tangenter i grafer (sju figurer: luftballong, mobilbatteri, bakterieodling m.m.), tabeller med
medelförändring (biljettförsäljning, sprinter), vad sekantens lutning betyder i en sträcka–tidgraf, sekantlutningar
som närmar sig tangentens lutning, tangentens ekvation ur punkt och lutning, tangentens lutning som gränsvärde och
villkor på sekanter och tangenter. Ingen deriveringsregel används (lektionen kommer före derivatan). Inga svar
upprepar ett annat kort i området. Logg: agent/MA3_TANGENT_SEKANT_3_2026-12-15.md.

  python tools/bygg-ma3-tangent-sekant-3-2026-12-15.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr = _bl.gr

G = Omgang('tangent_sekant', 1, ['1b', '1c'], 'ma3 tangent_sekant 3 2026-12-15', fil='uppgiftermato1.js')
K = G.K
FS, FL = 'Sekant, tangent och gränsvärde', 'Läsa av sekanter och tangenter i grafer'
SEK = r'Sekantens lutning: \(k=\dfrac{f(b)-f(a)}{b-a}\)'
LUT = r'Lutningen genom två punkter: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)'
MED = r'Medelförändring: \(\dfrac{\Delta y}{\Delta x}\)'
TANG = r'Tangentens lutning är ett gränsvärde: \(k=\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}\)'
RL = r'Räta linjens ekvation: \(y=kx+m\)'


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def lin(k, m):
    return lambda x: k * x + m  # noqa: E731


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def sek(f, a, b):
    return (f(b) - f(a)) / (b - a)


def tang(f, a, h=1e-6):
    return (f(a + h) - f(a - h)) / (2 * h)


def bygg():
    # ================================================================== nivå 1
    f = lambda x: -0.3 * x * x + 0.9 * x + 4.4  # noqa: E731
    nara(f(-3), -1)
    nara(f(2), 5)
    nara(sek(f, -3, 2), 1.2)
    fig = gr([(f, BLA, -3.9, 4), (lin(1.2, 2.6), ORA, -3.6, 2.8)], -4, 4, -4, 6, range(-4, 5), range(-4, 7),
             'Grafen till f med en orange sekant genom punkterna A = (−3, −1) och B = (2, 5)',
             punkter=[(-3, -1, 'A', 10, 6, 'start'), (2, 5, 'B', 8, 18, 'start')], H=320)
    K(FL, 1, p(r'Figuren visar grafen till \(f\) och en sekant genom punkterna \(A\) och \(B\).') + fig
      + p('Hur stor är sekantens lutning?'),
      [li('Läs av punkterna i rutnätet', p(r'\(A=(-3,\,-1)\) och \(B=(2,\,5)\)')),
       li(LUT, mt(r'k=\frac{5-(-1)}{2-(-3)}=\frac{6}{5}=1{,}2'))],
      'Sekantens lutning är 1,2.', 'Hur mycket ökar y, och hur mycket ökar x, när du går från A till B?', 1.2)

    nara((1500 - 400) / (15 - 5), 110)
    K(FL, 1, p('Biljetterna till en konsert släpps. Tabellen visar hur många biljetter som har sålts totalt efter olika antal dagar.')
      + tabell(['Dag', '0', '5', '10', '15', '20'], [['Sålda biljetter', '0', '400', '1 100', '1 500', '1 700']])
      + p('Hur många biljetter per dag såldes i genomsnitt mellan dag 5 och dag 15?'),
      [li(MED + ' mellan dag 5 och dag 15', mt(r'\frac{1\,500-400}{15-5}=\frac{1\,100}{10}=110')),
       li('Tolkning', p('Det är lutningen för sekanten mellan punkterna (5, 400) och (15, 1 500) i en graf över försäljningen.'))],
      'I genomsnitt såldes 110 biljetter per dag.', 'Hur många biljetter såldes mellan dag 5 och dag 15, och på hur många dagar?',
      110, enhet='biljetter per dag')

    f = lambda x: x * x - 3  # noqa: E731
    nara(sek(f, 3, 6), 9)
    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-3\).')
      + p(r'Beräkna lutningen för sekanten mellan \(x=3\) och \(x=6\).'),
      [li('Beräkna funktionsvärdena', mt(r'f(3)=9-3=6\qquad f(6)=36-3=33')),
       li(SEK, mt(r'k=\frac{33-6}{6-3}=\frac{27}{3}=9'))],
      'Sekantens lutning är 9.', 'Räkna först ut f(3) och f(6).', 9)

    f = lambda x: -0.4 * x + 2.2 + 0.3 * (x - 3) ** 2  # noqa: E731
    nara(f(3), 1)
    fig = gr([(f, BLA, -0.45, 6), (lin(-0.4, 2.2), ROD, -2.8, 6.4)], -3, 6.5, -1, 6.5, range(-3, 7), range(-1, 7),
             'Grafen till f och en röd tangent i punkten P = (3, 1). Tangenten går genom rutkryssen (−2, 3) och (3, 1).',
             punkter=[(3, 1, 'P', 4, 20, 'middle')], W=400)
    K(FL, 1, p(r'Den röda linjen är tangent till grafen till \(f\) i punkten \(P\).') + fig
      + p('Vilken lutning har tangenten?'),
      [li('Hitta två rutkryss som tangenten går rakt igenom', p(r'Till exempel \((-2,\,3)\) och \(P=(3,\,1)\).')),
       li(LUT, mt(r'k=\frac{1-3}{3-(-2)}=\frac{-2}{5}=-0{,}4')),
       li('Tolkning', p('Lutningen är negativ eftersom tangenten går nedåt åt höger.'))],
      'Tangentens lutning är −0,4.', 'Följ den röda linjen åt vänster från P tills den går genom ett rutkryss.', -0.4)

    K(FL, 1, p(r'En graf visar sträckan \(s(t)\) meter som en löpare har sprungit efter \(t\) sekunder.')
      + p(r'Vad anger lutningen för sekanten mellan \(t=10\) och \(t=20\)?'),
      [li(MED + r', här \(\dfrac{\Delta s}{\Delta t}\)', p('Sekantens lutning är sträckan löparen sprang mellan t = 10 och t = 20 delad med tiden, 10 sekunder.')),
       li('Sträcka delad med tid är medelhastighet', p('Lutningen anger löparens medelhastighet mellan t = 10 och t = 20, i m/s.'))],
      'Lutningen anger löparens medelhastighet mellan t = 10 och t = 20.',
      'Sekantens lutning är Δs/Δt. Vad får man när man delar en sträcka med en tid?',
      'Medelhastigheten mellan t = 10 och t = 20',
      alt=[('Farten exakt när t = 20', 'Farten i ett enda ögonblick är lutningen för tangenten, inte för en sekant.'),
           ('Medelhastigheten mellan t = 10 och t = 20', None),
           ('Sträckan mellan t = 10 och t = 20', 'Sträckan är skillnaden Δs. Lutningen är Δs delat med Δt.'),
           ('Hur mycket farten ökade mellan t = 10 och t = 20', 'Lutningen i en graf över sträcka och tid anger hastighet, inte hur hastigheten ändras.')],
      formaga=('begrepp',))

    K(FS, 1, p(r'Linjen \(y=3x+5\) är tangent till grafen till \(f\) i punkten där \(x=4\).')
      + p(r'Vad är \(f(4)\)?'),
      [li('Tangenten och grafen har punkten där x = 4 gemensam', p(r'Därför är \(f(4)\) lika med tangentens \(y\)-värde när \(x=4\).')),
       li(r'Sätt in \(x=4\) i tangentens ekvation \(y=3x+5\)', mt(r'y=3\cdot4+5=17'))],
      r'\(f(4)=17\)', 'Tangenten nuddar grafen i punkten där x = 4. Vilket y-värde har tangenten där?', 17, formaga=('begrepp',))

    f = lambda x: 12 / x  # noqa: E731
    nara(sek(f, 1, 2), -6)
    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{12}{x}\).')
      + p(r'Beräkna lutningen för sekanten mellan \(x=1\) och \(x=2\).'),
      [li('Beräkna funktionsvärdena', mt(r'f(1)=\frac{12}{1}=12\qquad f(2)=\frac{12}{2}=6')),
       li(SEK, mt(r'k=\frac{6-12}{2-1}=\frac{-6}{1}=-6'))],
      'Sekantens lutning är −6.', 'Räkna ut f(1) och f(2). Minskar eller ökar funktionen?', -6)

    s = lambda t: 2.5 * t * t + 15 * t  # noqa: E731
    nara(s(2), 40)
    nara(s(6), 180)
    fig = gr([(s, BLA, 0, 8)], 0, 8, 0, 300, range(0, 9), range(0, 301, 20),
             'Grafen visar luftballongens höjd s i meter efter t minuter, med punkterna A = (2, 40) och B = (6, 180)',
             punkter=[(2, 40, 'A', -10, -8, 'end'), (6, 180, 'B', -10, -8, 'end')], xl='t (min)', yl='s (m)', W=400, H=360)
    K(FL, 1, p('En luftballong lyfter från marken. Grafen visar hur högt ballongen är efter olika antal minuter.') + fig
      + p(r'Hur många meter per minut stiger ballongen i genomsnitt mellan \(t=2\) och \(t=6\)?'),
      [li('Läs av höjderna i grafen', p(r'\(A=(2,\,40)\) och \(B=(6,\,180)\)')),
       li(MED + r', här \(\dfrac{\Delta s}{\Delta t}\)', mt(r'\frac{180-40}{6-2}=\frac{140}{4}=35'))],
      'Ballongen stiger i genomsnitt 35 m per minut.', 'Hur många meter stiger ballongen mellan A och B, och på hur många minuter?',
      35, enhet='m/min')

    N = lambda t: 200 * 2 ** t  # noqa: E731
    nara(sek(N, 1, 3), 600)
    K(FS, 1, p(r'Antalet bakterier i en odling är \(N(t)=200\cdot2^t\), där \(t\) är tiden i timmar.')
      + p(r'Med hur många bakterier per timme ökar antalet i genomsnitt mellan \(t=1\) och \(t=3\)?'),
      [li('Beräkna antalet vid de två tidpunkterna', mt(r'N(1)=200\cdot2=400\qquad N(3)=200\cdot8=1\,600')),
       li(MED, mt(r'\frac{N(3)-N(1)}{3-1}=\frac{1\,600-400}{2}=\frac{1\,200}{2}=600'))],
      'Antalet ökar i genomsnitt med 600 bakterier per timme.', 'Räkna ut N(1) och N(3). Vad är 2³?', 600,
      enhet='bakterier per timme', formaga=('procedur', 'modellering'))

    B = lambda t: 100 - 29 / 3 * t - t * t / 3  # noqa: E731
    nara(B(1), 90)
    nara(B(6), 30)
    fig = gr([(B, BLA, 0, 7)], 0, 7, 0, 100, range(0, 8), range(0, 101, 10),
             'Grafen visar mobilens laddning B i procent efter t timmar, med punkterna A = (1, 90) och B = (6, 30)',
             punkter=[(1, 90, 'A', 8, -8, 'start'), (6, 30, 'B', 8, -8, 'start')], xl='t (h)', yl='Laddning (%)', W=400)
    K(FL, 1, p('Grafen visar hur mobilens batteri laddas ur under en dag med mycket filmtittande.') + fig
      + p(r'Beräkna batteriets medelförändring i procentenheter per timme mellan \(t=1\) och \(t=6\).'),
      [li('Läs av laddningen vid de två tidpunkterna', p(r'\(A=(1,\,90)\) och \(B=(6,\,30)\)')),
       li(MED, mt(r'\frac{30-90}{6-1}=\frac{-60}{5}=-12')),
       li('Tolkning', p('Minustecknet visar att laddningen minskar, i genomsnitt med 12 procentenheter per timme.'))],
      'Medelförändringen är −12 procentenheter per timme.', 'Läs av laddningen när t = 1 och när t = 6. Blir förändringen positiv eller negativ?',
      -12, enhet='procentenheter per timme')

    f = lambda x: 20 - x * x  # noqa: E731
    nara(sek(f, 2, 6), -8)
    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=20-x^2\).')
      + p(r'Hur stor är lutningen för sekanten mellan \(x=2\) och \(x=6\)?'),
      [li('Beräkna funktionsvärdena', mt(r'f(2)=20-4=16\qquad f(6)=20-36=-16')),
       li(SEK, mt(r'k=\frac{-16-16}{6-2}=\frac{-32}{4}=-8'))],
      'Sekantens lutning är −8.', 'Vad blir f(6)? Tänk på att 6² är större än 20.', -8)

    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(2)=3\). Sekanten mellan \(x=2\) och \(x=6\) har lutningen 4.')
      + p(r'Vad är \(f(6)\)?'),
      [li(SEK, mt(r'4=\frac{f(6)-3}{6-2}=\frac{f(6)-3}{4}')),
       li(r'Multiplicera med 4 och lös ut \(f(6)\)', al(r'f(6)-3=16', r'f(6)=19'))],
      r'\(f(6)=19\)', 'Lutningen 4 betyder att y ökar 4 för varje steg i x. Hur många steg är det från x = 2 till x = 6?', 19)

    # ================================================================== nivå 2
    s = lambda t: 1.5 * t * t + 1.5 * t  # noqa: E731
    nara(s(2.9), 16.965)
    nara(s(3.1), 19.065)
    nara(sek(s, 2.9, 3.1), 10.5)
    K(FL, 2, p('En sprinter mäts med en laser. Tabellen visar hur långt sprintern har sprungit efter några olika tider.')
      + tabell(['Tid (s)', '2,9', '3,0', '3,1'], [['Sträcka (m)', '16,965', '18,000', '19,065']])
      + p(r'Uppskatta sprinterns hastighet när \(t=3\) med hjälp av sekanten mellan \(t=2{,}9\) och \(t=3{,}1\).'),
      [li(MED + r' i ett litet intervall runt \(t=3\)', mt(r'\frac{19{,}065-16{,}965}{3{,}1-2{,}9}=\frac{2{,}1}{0{,}2}=10{,}5')),
       li('Tolkning', p('Intervallet är så kort att medelhastigheten ligger nära hastigheten i ögonblicket t = 3.'))],
      'Hastigheten är cirka 10,5 m/s.', 'Använd tiderna på var sin sida om t = 3. Hur långt springer sprintern på 0,2 sekunder?',
      10.5, enhet='m/s', mr=True)

    f = lambda x: -1.5 * x + 4 + 0.5 * (x - 2) ** 2  # noqa: E731
    nara(f(2), 1)
    fig = gr([(f, BLA, -0.45, 5.6), (lin(-1.5, 4), ROD, -0.6, 4)], -1, 6, -2, 8, range(-1, 7), range(-2, 9),
             'Grafen till f och en röd tangent i punkten P = (2, 1). Tangenten skär y-axeln i (0, 4).',
             punkter=[(2, 1, 'P', 4, 20, 'middle')], texter=[(-0.32, 3.85, '4', '#333')], H=330)
    UT(FL, 2, p(r'Den röda linjen tangerar grafen till \(f\) i punkten \(P\).') + fig + p('Ange tangentens ekvation.'),
       [li(RL, p(r'Tangenten skär \(y\)-axeln i \((0,\,4)\), så \(m=4\).')),
        li(LUT + r' med \((0,\,4)\) och \(P=(2,\,1)\)', mt(r'k=\frac{1-4}{2-0}=\frac{-3}{2}=-1{,}5')),
        li('Sätt in k och m', mt(r'y=-1{,}5x+4'))],
       r'\(y=-1{,}5x+4\)', 'Var skär tangenten y-axeln? Den punkten och P ger lutningen.', svar='y=-1.5x+4')

    f = lambda x: x * x - 5 * x  # noqa: E731
    nara(sek(f, 3, 3.3), 1.3)
    UT(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-5x\).')
       + p(r'Förenkla uttrycket för lutningen hos sekanten mellan \(x=3\) och \(x=3+h\), där \(h\ne0\).'),
       [li(SEK, mt(r'k=\frac{f(3+h)-f(3)}{h}')),
        li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)',
           al(r'f(3+h)=9+6h+h^2-15-5h=h^2+h-6', r'f(3)=9-15=-6')),
        li('Ta bort −6 mot −6 och förkorta med h', mt(r'k=\frac{h^2+h-6-(-6)}{h}=\frac{h^2+h}{h}=h+1'))],
       r'\(h+1\)', 'Skriv ut f(3 + h) och räkna ut f(3). Vilka termer tar ut varandra i täljaren?', svar='h+1')

    s = lambda t: 4.9 * t * t  # noqa: E731
    nara(sek(s, 0.5, 1), 7.35)
    K(FS, 2, p(r'Ett äpple faller från ett träd. Efter \(t\) sekunder har det fallit \(s(t)=4{,}9t^2\) meter.')
      + p(r'Beräkna äpplets medelhastighet mellan \(t=0{,}5\) och \(t=1\).'),
      [li('Hur långt äpplet har fallit vid de två tidpunkterna', mt(r's(0{,}5)=4{,}9\cdot0{,}25=1{,}225\qquad s(1)=4{,}9')),
       li(MED + r', här \(\dfrac{\Delta s}{\Delta t}\)', mt(r'\frac{4{,}9-1{,}225}{1-0{,}5}=\frac{3{,}675}{0{,}5}=7{,}35'))],
      'Medelhastigheten är 7,35 m/s.', 'Räkna ut s(0,5) och s(1). Hur lång tid går det mellan dem?', 7.35, enhet='m/s', mr=True)

    a = 0.4
    nara(sek(lambda x: a * 2 ** x, 1, 3), 1.2)
    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=a\cdot2^x\), där \(a\) är en konstant. Sekanten mellan \(x=1\) och \(x=3\) har lutningen 1,2.')
      + p(r'Bestäm \(a\).'),
      [li('Uttryck funktionsvärdena med a', mt(r'f(1)=2a\qquad f(3)=8a')),
       li(SEK, mt(r'k=\frac{8a-2a}{3-1}=\frac{6a}{2}=3a')),
       li('Lutningen är 1,2', al(r'3a=1{,}2', r'a=0{,}4'))],
      r'\(a=0{,}4\)', 'Skriv f(1) och f(3) med a. Vad blir sekantens lutning uttryckt i a?', 0.4)

    N = lambda t: 30 * math.exp(0.25 * (t - 6))  # noqa: E731
    nara(N(6), 30)
    nara(tang(N, 6), 7.5, 1e-6)
    fig = gr([(N, BLA, 0, 10), (lin(7.5, -15), ROD, 2, 10)], 0, 10, 0, 90, range(0, 11), range(0, 91, 10),
             'Grafen visar antalet bakterier N i tusental efter t timmar. Den röda tangenten i t = 6 går genom (2, 0), (6, 30) och (10, 60).',
             punkter=[(6, 30, 'P', -10, -6, 'end')], xl='t (h)', yl='N (tusental)', W=400, H=320)
    K(FL, 2, p('Grafen visar hur antalet bakterier i en odling växer. Den röda linjen är tangent till grafen i punkten där \\(t=6\\).') + fig
      + p(r'Hur många tusen bakterier per timme ökar antalet med när \(t=6\)?'),
      [li('Tangentens lutning anger hur snabbt antalet ökar just när t = 6', p(r'Tangenten går genom rutkryssen \((2,\,0)\) och \((10,\,60)\).')),
       li(LUT, mt(r'k=\frac{60-0}{10-2}=\frac{60}{8}=7{,}5')),
       li('Tolkning', p('När t = 6 ökar antalet med 7,5 tusen bakterier per timme, det vill säga 7 500 bakterier per timme.'))],
      'Antalet ökar med 7,5 tusen bakterier per timme.', 'Det är tangentens lutning som söks. Var går den röda linjen genom rutkryss?',
      7.5, formaga=('procedur', 'modellering'))

    UT(FS, 2, p(r'Tangenten till grafen till \(f\) i punkten \((4,\,3)\) har lutningen 0,5.')
       + p('Ange tangentens ekvation.'),
       [li(RL + r' med \(k=0{,}5\)', mt(r'y=0{,}5x+m')),
        li(r'Tangenten går genom \((4,\,3)\)', al(r'3=0{,}5\cdot4+m', r'm=3-2=1')),
        li('Sätt in m', mt(r'y=0{,}5x+1'))],
       r'\(y=0{,}5x+1\)', 'Du känner till lutningen. Sätt in punkten (4, 3) i y = kx + m för att få m.', svar='y=0.5x+1')

    rad = [(math.sqrt(9 + h) - 3) / h for h in (0.1, 0.01, 0.001)]
    assert [round(v, 5) for v in rad] == [0.16621, 0.16662, 0.16666], rad
    K(FS, 2, p(r'För \(f(x)=\sqrt{x}\) har sekanten mellan \(x=9\) och \(x=9+h\) de här lutningarna.')
      + tabell([r'\(h\)', '0,1', '0,01', '0,001'], [['Lutning', '0,16621', '0,16662', '0,16666']])
      + p(r'Uppskatta tangentens lutning i punkten \((9,\,3)\).'),
      [li(TANG, p('När h blir mindre närmar sig sekanten tangenten i (9, 3).')),
       li('Läs av vad lutningarna närmar sig', p('0,16621 → 0,16662 → 0,16666. Värdena kommer allt närmare 0,1666…'),
          mt(r'k\approx0{,}167')),
       li('Jämför med ett bråk', p(r'0,1666… är \(\dfrac16\), så tangentens lutning är troligen exakt \(\dfrac16\).'))],
      r'Tangentens lutning är \(\dfrac16\approx0{,}167\).', 'Vilka siffror ändras inte längre när h blir mindre?', 1 / 6, tol=0.001)

    K(FS, 2, p(r'För en funktion \(f\) har sekanten mellan \(x=1\) och \(x=3\) lutningen 4.')
      + p('Vilket påstående stämmer säkert?'),
      [li(SEK, mt(r'4=\frac{f(3)-f(1)}{3-1}=\frac{f(3)-f(1)}{2}')),
       li('Multiplicera med 2', mt(r'f(3)-f(1)=8')),
       li('Det övriga vet man inte', p('Sekanten bestäms bara av de två punkterna. Grafen kan gå upp och ner mellan dem, och tangenten i x = 2 kan ha en annan lutning.'))],
      r'\(f(3)-f(1)=8\)', 'Skriv upp formeln för sekantens lutning med x = 1 och x = 3. Vad får du veta om skillnaden f(3) − f(1)?',
      r'\(f(3)-f(1)=8\)',
      alt=[(r'\(f(3)=4\)', 'Lutningen 4 säger hur mycket f ändras per steg i x, inte vilket värde f(3) har.'),
           (r'Tangenten i \(x=2\) har lutningen 4', 'Det gäller för andragradsfunktioner, men inte säkert för andra funktioner.'),
           (r'\(f(3)-f(1)=8\)', None),
           (r'\(f(x)\) ökar hela vägen från \(x=1\) till \(x=3\)', 'Grafen kan gå både upp och ner mellan punkterna. Bara ändpunkterna avgör sekanten.')],
      formaga=('begrepp', 'resonemang'))

    Kx = lambda x: 0.03 * x * x + 6 * x + 400  # noqa: E731
    nara(sek(Kx, 100, 300), 18)
    K(FS, 2, p(r'Ett företag tillverkar \(x\) cykelhjälmar per vecka. Kostnaden är \(K(x)=0{,}03x^2+6x+400\) kronor.')
      + p('Hur mycket ökar kostnaden i genomsnitt per hjälm när produktionen ökar från 100 till 300 hjälmar per vecka?'),
      [li('Kostnaderna för 100 och 300 hjälmar', al(r'K(100)=300+600+400=1\,300', r'K(300)=2\,700+1\,800+400=4\,900')),
       li(MED, mt(r'\frac{K(300)-K(100)}{300-100}=\frac{4\,900-1\,300}{200}=\frac{3\,600}{200}=18')),
       li('Tolkning', p('Varje extra hjälm kostar i genomsnitt 18 kr när produktionen ökar från 100 till 300 hjälmar.'))],
      'Kostnaden ökar i genomsnitt med 18 kr per hjälm.', 'Räkna ut K(100) och K(300). Hur många fler hjälmar är det?',
      18, enhet='kr per hjälm', mr=True, formaga=('procedur', 'modellering'))

    # ================================================================== nivå 3
    f = lambda x: 2 * x * x + x  # noqa: E731
    nara(f(-2), 6)
    nara(tang(f, -2), -7, 1e-6)
    K(FS, 3, p(r'För funktionen \(f\) gäller att \(f(x)=2x^2+x\).')
      + p(r'Bestäm tangentens lutning i punkten där \(x=-2\) genom att förenkla sekantens lutning mellan \(x=-2\) och \(x=-2+h\).'),
      [li('Funktionsvärdena', al(r'f(-2)=8-2=6', r'f(-2+h)=2(4-4h+h^2)-2+h=6-7h+2h^2')),
       li(SEK, mt(r'k=\frac{6-7h+2h^2-6}{h}=\frac{-7h+2h^2}{h}=-7+2h')),
       li(TANG, mt(r'\lim_{h\to0}(-7+2h)=-7'))],
      'Tangentens lutning är −7.', 'Utveckla (−2 + h)² med kvadreringsregeln. Vad blir kvar när h går mot 0?', -7)

    nara(0.5 * 10 * 5, 25)
    K(FS, 3, p(r'Tangenten till grafen till \(f\) i punkten \((2,\,6)\) har lutningen \(-2\). Tangenten och de två koordinataxlarna bildar en triangel.')
      + p('Beräkna triangelns area.'),
      [li(RL + r' med \(k=-2\) genom \((2,\,6)\)', al(r'6=-2\cdot2+m', r'm=10'), p(r'Tangenten är \(y=-2x+10\).')),
       li(r'Skärning med axlarna: sätt \(x=0\) och \(y=0\)', p(r'Med \(x=0\) blir \(y=10\). Med \(y=0\) blir \(0=-2x+10\), så \(x=5\).')),
       li(r'Triangelns area: \(A=\dfrac{b\cdot h}{2}\)', mt(r'A=\frac{5\cdot10}{2}=25'))],
      'Triangelns area är 25 areaenheter.', 'Ta fram tangentens ekvation först. Var skär den x-axeln och y-axeln?', 25,
      formaga=('procedur', 'problemlösning'))

    s = lambda t: 25 * t - t * t  # noqa: E731
    nara(tang(s, 2), 21, 1e-6)
    K(FS, 3, p(r'En bil bromsar in mot ett rödljus. Sträckan efter \(t\) sekunder är \(s(t)=25t-t^2\) meter.')
      + p(r'Beräkna bilens hastighet när \(t=2\) genom att förenkla medelhastigheten mellan \(t=2\) och \(t=2+h\).'),
      [li(r'Medelhastighet: \(\dfrac{s(2+h)-s(2)}{h}\)', al(r's(2)=50-4=46', r's(2+h)=50+25h-(4+4h+h^2)=46+21h-h^2')),
       li('Ta bort 46 mot 46 och förkorta med h', mt(r'\frac{46+21h-h^2-46}{h}=\frac{21h-h^2}{h}=21-h')),
       li(r'Hastigheten i ögonblicket: låt \(h\to0\)', mt(r'\lim_{h\to0}(21-h)=21'))],
      'Hastigheten är 21 m/s när t = 2.', 'Ställ upp medelhastigheten mellan t = 2 och t = 2 + h. Vad händer när h blir mycket litet?',
      21, enhet='m/s', formaga=('procedur', 'modellering'))

    f = lambda x: x * x - 4 * x  # noqa: E731
    nara(sek(f, 1, 8.5), 5.5)
    K(FS, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4x\). Sekanten mellan \(x=1\) och \(x=b\), där \(b\ne1\), har lutningen 5,5.')
      + p(r'Bestäm \(b\).'),
      [li(SEK, p(r'Här är \(f(1)=1-4=-3\).'), mt(r'k=\frac{b^2-4b-(-3)}{b-1}=\frac{b^2-4b+3}{b-1}')),
       li(r'Faktorisera täljaren: \(b^2-4b+3=(b-1)(b-3)\)', mt(r'k=\frac{(b-1)(b-3)}{b-1}=b-3')),
       li('Lutningen är 5,5', al(r'b-3=5{,}5', r'b=8{,}5'))],
      r'\(b=8{,}5\)', 'Räkna ut f(1). Täljaren blir noll när b = 1, så (b − 1) är en faktor.', 8.5)

    f = lambda x: -0.25 * x * x + 3 * x  # noqa: E731
    nara(f(1), 2.75)
    nara(f(5), 8.75)
    assert tang(f, 1) > sek(f, 1, 5) > tang(f, 5)
    fig = gr([(f, BLA, 0, 7), (lin(1.5, 1.25), ORA, 0, 6.4)], 0, 7, 0, 11, range(0, 8), range(0, 12),
             'Grafen till f stiger allt långsammare. En orange sekant går genom punkterna A vid x = 1 och B vid x = 5.',
             punkter=[(1, 2.75, 'A', 8, 14, 'start'), (5, 8.75, 'B', 8, 16, 'start')], H=320)
    K(FL, 3, p(r'Figuren visar grafen till \(f\) och sekanten genom punkterna \(A\) och \(B\). Jämför sekantens lutning \(k_{AB}\) med lutningarna \(k_A\) och \(k_B\) för tangenterna i \(A\) och \(B\).') + fig
      + p('Vilket påstående stämmer?'),
      [li(r'Tangentens lutning anger hur brant grafen är i punkten: \(k=\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}\)',
          p('Grafen stiger hela tiden men blir flackare åt höger. I A är den brantare än sekanten och i B flackare.')),
       li('Sekanten är ett medelvärde av brantheten mellan A och B', mt(r'k_A>k_{AB}>k_B'))],
      r'\(k_A>k_{AB}>k_B\)', 'Lägg en linjal som nuddar grafen i A och sedan i B. Vilken linje är brantast, och var ligger sekanten?',
      r'\(k_A>k_{AB}>k_B\)',
      alt=[(r'\(k_{AB}>k_A>k_B\)', 'Sekanten kan inte vara brantare än grafen i A, eftersom grafen blir flackare hela vägen från A till B.'),
           (r'\(k_A=k_{AB}=k_B\)', 'Lutningarna är bara lika om grafen är en rät linje. Här böjer grafen av.'),
           (r'\(k_A>k_{AB}>k_B\)', None),
           (r'\(k_B>k_{AB}>k_A\)', 'Grafen är flackast i B, inte brantast. Den stiger allt långsammare åt höger.')],
      formaga=('begrepp', 'resonemang'))

    # ================================================================== nivå 4
    s = lambda t: 1.5 + 14 * t - 4.9 * t * t  # noqa: E731
    pp, qq = -14 / 4.9, 8.5 / 4.9
    t2 = -pp / 2 + math.sqrt((pp / 2) ** 2 - qq)
    nara(s(t2), 10, 1e-9)
    v = 14 - 9.8 * t2
    nara(v, tang(s, t2), 1e-6)
    assert abs(abs(v) - 5.42) < 0.005, v
    K(FS, 4, p(r'En boll kastas rakt upp. Höjden över marken efter \(t\) sekunder är \(s(t)=1{,}5+14t-4{,}9t^2\) meter.')
      + p('Med vilken fart rör sig bollen när den är 10 m över marken på väg nedåt?'),
      [li(r'Bollens hastighet i ögonblicket \(t\): \(v=\lim\limits_{h\to0}\dfrac{s(t+h)-s(t)}{h}\)',
          mt(r's(t+h)-s(t)=14h-9{,}8th-4{,}9h^2'),
          mt(r'\frac{14h-9{,}8th-4{,}9h^2}{h}=14-9{,}8t-4{,}9h\to14-9{,}8t')),
       li(r'När är bollen 10 m upp? pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)',
          al(r'1{,}5+14t-4{,}9t^2=10', r't^2-2{,}857t+1{,}735=0', r't=1{,}429\pm\sqrt{2{,}041-1{,}735}=1{,}429\pm0{,}553')),
       li('På väg nedåt är det den senare tidpunkten', mt(r't\approx1{,}982')),
       li('Sätt in tiden', mt(r'v=14-9{,}8\cdot1{,}982\approx-5{,}42'),
          p('Minustecknet visar att bollen rör sig nedåt. Farten är 5,42 m/s.'))],
      'Farten är cirka 5,42 m/s.', 'Ta fram ett uttryck för hastigheten med ett gränsvärde. Lös sedan s(t) = 10 och välj rätt tidpunkt.',
      5.42, tol=0.02, enhet='m/s', mr=True, formaga=('procedur', 'problemlösning'))

    a = 2 * math.sqrt(2)
    nara(sek(lambda x: x ** 3, a - 1, a + 1), 25, 1e-9)
    K(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\). Sekanten mellan \(x=a-1\) och \(x=a+1\), där \(a\gt0\), har lutningen 25.')
      + p(r'Bestäm \(a\).'),
      [li(r'Kubregeln: \((a\pm1)^3=a^3\pm3a^2+3a\pm1\)', al(r'(a+1)^3=a^3+3a^2+3a+1', r'(a-1)^3=a^3-3a^2+3a-1')),
       li(SEK, mt(r'k=\frac{(a+1)^3-(a-1)^3}{(a+1)-(a-1)}=\frac{6a^2+2}{2}=3a^2+1')),
       li('Lutningen är 25', al(r'3a^2+1=25', r'a^2=8', r'a=\sqrt8\approx2{,}83'), p(r'Lösningen \(a=-\sqrt8\) gäller inte eftersom \(a>0\).'))],
      r'\(a=\sqrt8\approx2{,}83\)', 'Skriv ut (a + 1)³ och (a − 1)³. Vilka termer tar ut varandra när du subtraherar?',
      a, tol=0.01, mr=True, formaga=('procedur', 'problemlösning'))

    V = lambda t: 2000 + 120 * t - 3 * t * t  # noqa: E731
    nara(sek(V, 5, 22), 39)
    nara(tang(V, 13.5), 39, 1e-6)
    ordnad(K(FS, 4, p(r'Volymen vatten i ett magasin är \(V(t)=2\,000+120t-3t^2\) kubikmeter, där \(t\) är tiden i timmar och \(0\le t\le30\).')
             + p(r'Beräkna medelförändringen av volymen mellan \(t=5\) och \(t=22\). Vid vilken tidpunkt är förändringshastigheten lika stor som medelförändringen?'),
             [li(MED, al(r'V(5)=2\,000+600-75=2\,525', r'V(22)=2\,000+2\,640-1\,452=3\,188',
                         r'\frac{3\,188-2\,525}{22-5}=\frac{663}{17}=39')),
              li(r'Förändringshastigheten i ögonblicket: \(\lim\limits_{h\to0}\dfrac{V(t+h)-V(t)}{h}\)',
                 mt(r'\frac{120h-6th-3h^2}{h}=120-6t-3h\to120-6t')),
              li('Sätt den lika med medelförändringen', al(r'120-6t=39', r't=13{,}5'))],
             r'Medelförändringen är 39 m³/h. Förändringshastigheten är lika stor när \(t=13{,}5\).',
             'Beräkna V(5) och V(22) först. Ta sedan fram förändringshastigheten med ett gränsvärde.', [39, 13.5],
             mr=True, formaga=('procedur', 'modellering')),
           [39, 13.5], ['medelförändring (m³/h)', 'tidpunkt t (h)'])

    # ================================================================== nivå 5
    rotter = sorted([1.5 - math.sqrt(2.25 + 10), 1.5 + math.sqrt(2.25 + 10)])
    assert rotter == [-2, 5]
    nara(sek(lambda x: x * x, -2, 5), 3)
    nara(tang(lambda x: x * x, 1.5), 3, 1e-6)
    nara(25 - 3 * 5, 10)
    K(FS, 5, p(r'En sekant till grafen till \(f(x)=x^2\) skär \(y\)-axeln i punkten \((0,\,10)\). Sekanten är parallell med tangenten i den punkt på grafen där \(x=1{,}5\).')
      + p(r'Bestäm \(x\)-koordinaterna för de två punkter där sekanten skär grafen.'),
      [li(TANG + r' med \(a=1{,}5\)', mt(r'\frac{(1{,}5+h)^2-1{,}5^2}{h}=\frac{3h+h^2}{h}=3+h\to3')),
       li('Parallella linjer har samma lutning', p(r'Sekanten har lutningen 3 och skär \(y\)-axeln i \((0,\,10)\), så den är \(y=3x+10\).')),
       li('Sekanten och grafen har samma y-värde i skärningspunkterna', al(r'x^2=3x+10', r'x^2-3x-10=0')),
       li(r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', mt(r'x=1{,}5\pm\sqrt{2{,}25+10}=1{,}5\pm3{,}5')),
       li('Kontroll', p(r'\(x=-2\) ger \((-2,\,4)\) och \(x=5\) ger \((5,\,25)\). Lutningen är \(\dfrac{25-4}{5-(-2)}=\dfrac{21}{7}=3\).'))],
      r'\(x=-2\) och \(x=5\)', 'Ta först fram tangentens lutning i x = 1,5 med ett gränsvärde. Då vet du sekantens lutning och kan skriva dess ekvation.',
      [-2, 5], mangd='x-koordinat', formaga=('problemlösning', 'resonemang'))

    for a in (3, -1):
        nara(2 * a * (1 - a) + a * a, -3)
    K(FS, 5, p(r'Två tangenter till grafen till \(f(x)=x^2\) går genom punkten \((1,\,-3)\), som ligger under grafen.')
      + p('Bestäm de två tangenternas lutningar.'),
      [li(TANG, mt(r'\frac{(a+h)^2-a^2}{h}=\frac{2ah+h^2}{h}=2a+h\to2a'), p(r'I punkten \((a,\,a^2)\) har tangenten lutningen \(2a\).')),
       li(RL + r' genom \((a,\,a^2)\)', mt(r'y=2a(x-a)+a^2=2ax-a^2')),
       li(r'Tangenten ska gå genom \((1,\,-3)\)', al(r'-3=2a\cdot1-a^2', r'a^2-2a-3=0')),
       li(r'pq-formeln: \(a=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)', mt(r'a=1\pm\sqrt{1+3}=1\pm2'), p(r'\(a=3\) eller \(a=-1\).')),
       li(r'Lutningarna är \(2a\)', mt(r'2\cdot3=6\qquad2\cdot(-1)=-2'))],
      'Tangenternas lutningar är 6 och −2.', 'Ta fram tangentens lutning i punkten (a, a²) som ett gränsvärde. Vilken ekvation får a om tangenten ska gå genom (1, −3)?',
      [-2, 6], mangd='lutning', formaga=('problemlösning', 'resonemang'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
