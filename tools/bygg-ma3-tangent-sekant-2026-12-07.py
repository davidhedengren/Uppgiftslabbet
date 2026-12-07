"""Påfyllnad Ma3c tangent_sekant (7 december 2026), omgång 4 i den löpande Ma3c-påfyllnaden.

Området hade 21 kort på nivå 1–2 och åtta nästan likadana ändringskvotskort på nivå 3 (1.1070–1.1077).
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): avläsning av sekanter och
tangenter i grafer, tabeller med förändringshastighet i sammanhang (växt, vattentank, befolkning, temperatur),
ändringskvoter som förenklas och gränsvärden för sekantens lutning. Ingen deriveringsregel används; tangentens
lutning bestäms ur grafen eller som gränsvärde.

  Sekant, tangent och gränsvärde 16    Läsa av sekanter och tangenter i grafer 16

Alla svar räknas om här. Logg: agent/MA3_TANGENT_SEKANT_2026-12-07.md.

  python tools/bygg-ma3-tangent-sekant-2026-12-07.py [--skriv]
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
spec2 = importlib.util.spec_from_file_location('pf', HERE / 'bygg-ma3-polynomfunktioner-2026-12-07.py')
PF = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(PF)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRA, GRON, INK, tt, Plot  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 tangent_sekant 2026-12-07'
OMR = 'tangent_sekant'
K3 = ['1b', '1c']
FS, FL = 'Sekant, tangent och gränsvärde', 'Läsa av sekanter och tangenter i grafer'
SEK = r'Sekantens lutning: \(k=\frac{\Delta y}{\Delta x}=\frac{y_2-y_1}{x_2-x_1}\)'
FKV = r'Förändringshastighet: \(\frac{\Delta y}{\Delta x}\)'


def c(v, d=1):
    return H.tx(v, d)


def graf(x0, x1, y0, y1, f, xt, yt, label, a=None, b=None, W=360, H_=280, pkt=(), linjer=(), texter=(), xl='x', yl='y'):
    """Som PF.graf, plus texter=((x, y, s, färg, anchor),) i koordinater och egna axelnamn."""
    P = Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2.2, dash)
    if f:
        P.kurva(f, a, b)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xt:
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yt:
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, e, dx, dy, *anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc[0] if anc else 'start')
    for (x, y, s, col, anc) in texter:
        P.text(x, y, s, col, 14, anc, True)
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 1, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    R = range(-10, 11)
    # ================================================================== nivå 1
    f1 = lambda x: 0.5 * x * x + 1.5
    K(FL, 1, p(r'Figuren visar grafen till funktionen \(f\). Punkterna \(A\) och \(B\) ligger på grafen.')
      + graf(-1, 4, 0, 10, f1, [1, 2, 3], [2, 4, 6, 8], 'Parabel med punkterna A (1, 2) och B (3, 6) och sekanten genom dem',
             pkt=((1, 2, 'A', -10, -8, 'end'), (3, 6, 'B', 10, 4)), linjer=((0, 0, 4.5, 9, ORA, None),))
      + p(r'Bestäm lutningen för sekanten genom \(A\) och \(B\).'),
      [li('Läs av punkterna', p(r'\(A=(1,\,2)\) och \(B=(3,\,6)\).')),
       li(SEK, mt(r'k=\frac{6-2}{3-1}=\frac{4}{2}=2'))],
      'Sekantens lutning är 2.', 'Läs av koordinaterna för A och B. Hur mycket ökar y när x ökar från 1 till 3?', 2)

    K(FL, 1, p('Tabellen visar hur hög en solrosplanta är efter olika antal dygn.')
      + O.tabell(['Tid (dygn)', '5', '10', '15', '20'], [['Höjd (cm)', '12', '19', '32', '50']])
      + p('Hur många centimeter per dygn växer plantan i genomsnitt mellan dygn 5 och dygn 15?'),
      [li('Avläs höjderna', p('Efter 5 dygn är plantan 12 cm och efter 15 dygn 32 cm.')),
       li(FKV, mt(r'\frac{32-12}{15-5}=\frac{20}{10}=2'))],
      'Plantan växer i genomsnitt 2 cm per dygn.', 'Hur mycket växer plantan, och under hur många dygn?', 2, enhet='cm/dygn')

    g3 = lambda x: -0.5 * (x - 2) ** 2 + 5
    rS = 'Linjen B'
    K(FL, 1, p('Figuren visar en kurva och tre linjer A, B och C.')
      + graf(-1, 5, 0, 7, g3, [1, 2, 3, 4], [2, 4, 6], 'Kurva med tre linjer: A rör kurvan i toppen, B skär kurvan i två punkter och C går ovanför kurvan.',
             linjer=((-1, 5, 5, 5, ROD, None), (-1, 1.5, 5, 4.5, ORA, None), (-1, 6.6, 5, 6.0, GRON, '7 5')),
             texter=((-0.7, 5.3, 'A', ROD, 'middle'), (4.75, 4.0, 'B', ORA, 'middle'), (4.6, 6.4, 'C', GRON, 'middle')))
      + p('Vilken av linjerna är en sekant till kurvan?'),
      [li(r'En sekant går genom två punkter på kurvan och har lutningen \(k=\frac{\Delta y}{\Delta x}\) mellan dem', p('Linjen B skär kurvan i två punkter.')),
       li('En tangent rör kurvan i en punkt', p('Linjen A rör kurvan i toppen. Linjen C möter inte kurvan alls.'))],
      rS, 'Hur många punkter har linjen gemensamt med kurvan?', rS, formaga=('begrepp',),
      alt=[('Linjen A', 'Linjen A rör kurvan i en enda punkt utan att skära den. Den är en tangent.'), (rS, None),
           ('Linjen C', 'Linjen C möter inte kurvan alls.'), ('Ingen av dem', 'Linjen B går genom två punkter på kurvan.')])

    f4 = lambda x: 0.25 * x * x + 1
    K(FL, 1, p(r'Den streckade linjen är tangent till grafen till \(f\) i punkten \(P\).')
      + graf(-1, 5, -1, 6, f4, [1, 2, 3, 4], [1, 2, 3, 4, 5], 'Parabel med tangenten i P (2, 2). Tangenten går genom (0, 0) och (4, 4).',
             pkt=((2, 2, 'P', -10, -6, 'end'), (0, 0, '', 0, 0), (4, 4, '', 0, 0)), linjer=((-0.8, -0.8, 5, 5, ORA, '7 5'),))
      + p('Bestäm tangentens lutning.'),
      [li('Två punkter på tangenten', p(r'Tangenten går genom \((0,\,0)\) och \((4,\,4)\).')),
       li(SEK.replace('Sekantens', 'Linjens'), mt(r'k=\frac{4-0}{4-0}=1'))],
      'Tangentens lutning är 1.', 'Välj två punkter på den streckade linjen där den går genom rutnätets hörn.', 1)

    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\).') + p(r'Bestäm lutningen för sekanten genom punkterna på grafen där \(x=1\) och \(x=4\).'),
      [li('Punkternas y-koordinater', mt(r'f(1)=1,\quad f(4)=16')),
       li(SEK, mt(r'k=\frac{16-1}{4-1}=\frac{15}{3}=5'))],
      'Sekantens lutning är 5.', 'Räkna ut f(1) och f(4) först.', 5)

    K(FL, 1, p('Grafen visar hur långt Moa har cyklat efter olika tider.')
      + graf(0, 50, 0, 14, lambda x: 0.004 * x * x + 0.12 * x, [10, 20, 30, 40], [2, 4, 6, 8, 10, 12],
             'Graf över sträcka i km mot tid i minuter. Kurvan går genom (10, 1,6) och (30, 7,2).', a=0, b=48, W=380,
             pkt=((10, 1.6, '', 0, 0), (30, 7.2, '', 0, 0)), linjer=((10, 0, 10, 1.6, GRA, '4 4'), (30, 0, 30, 7.2, GRA, '4 4'),
                                                                    (0, 1.6, 10, 1.6, GRA, '4 4'), (0, 7.2, 30, 7.2, GRA, '4 4')),
             texter=((6, 2.6, '1,6', INK, 'middle'), (26, 8.2, '7,2', INK, 'middle')), xl='t (min)', yl='s (km)')
      + p('Hur många kilometer per minut cyklar Moa i genomsnitt mellan minut 10 och minut 30?'),
      [li('Avläs sträckorna', p('Efter 10 minuter har hon cyklat 1,6 km och efter 30 minuter 7,2 km.')),
       li(FKV, mt(r'\frac{7{,}2-1{,}6}{30-10}=\frac{5{,}6}{20}=0{,}28'))],
      'Hon cyklar i genomsnitt 0,28 km per minut.', 'Hur långt cyklar hon mellan de två tiderna, och hur lång tid tar det?', 0.28, enhet='km/min')

    g7 = lambda x: -(x - 2) ** 2 + 4
    K(FL, 1, p(r'Figuren visar grafen till \(f\). Punkten \(P\) är grafens högsta punkt.')
      + graf(-1, 5, -2, 5, g7, [1, 2, 3, 4], [-1, 1, 2, 3, 4], 'Parabel med högsta punkten P (2, 4)', pkt=((2, 4, 'P', 10, -6),))
      + p(r'Vilken lutning har tangenten till grafen i \(P\)?'),
      [li('Tangenten i den högsta punkten är horisontell', p('Grafen slutar stiga och börjar sjunka just i P. Tangenten där varken stiger eller sjunker.')),
       li(r'En horisontell linje har lutningen \(k=\frac{\Delta y}{\Delta x}=\frac{0}{\Delta x}=0\)', p('y ändras inte längs linjen.'))],
      'Tangentens lutning är 0.', 'Rita tangenten i den högsta punkten. Hur ser den ut?', 0, formaga=('begrepp',))

    K(FS, 1, p(r'Grafen till funktionen \(f\) går genom punkterna \((-2,\,7)\) och \((1,\,-2)\).') + p('Bestäm lutningen för sekanten genom punkterna.'),
      [li(SEK, mt(r'k=\frac{-2-7}{1-(-2)}=\frac{-9}{3}=-3')),
       li('Tolka tecknet', p('Lutningen är negativ, så sekanten sjunker åt höger.'))],
      'Sekantens lutning är −3.', 'Var noga med tecknen när du subtraherar.', -3)

    g9 = lambda x: 0.2 * x ** 3 - 1.2 * x * x + 3
    rN = 'Negativ'
    K(FL, 1, p(r'Figuren visar grafen till \(f\) och punkten \(P\).')
      + graf(-1, 6, -4, 4, g9, [1, 2, 3, 4, 5], [-3, -2, -1, 1, 2, 3], 'Graf till en tredjegradsfunktion. Punkten P ligger där grafen sjunker.',
             pkt=((1.5, g9(1.5), 'P', 8, -10),))
      + p(r'Vilket tecken har tangentens lutning i \(P\)?'),
      [li('Grafen sjunker i P', p('Om man går åt höger längs grafen genom P blir y-värdena mindre.')),
       li(r'Tangenten har samma lutning som grafen i \(P\): \(k=\frac{\Delta y}{\Delta x}\lt 0\)', p('När x ökar minskar y.'))],
      rN, 'Stiger eller sjunker grafen när du passerar P åt höger?', rN, formaga=('begrepp',),
      alt=[('Positiv', 'Grafen sjunker i P, så tangenten lutar nedåt åt höger.'), (rN, None),
           ('Noll', 'Lutningen är noll bara där grafen vänder, i en topp eller en botten.'),
           ('Det går inte att avgöra', 'Det räcker att se om grafen stiger eller sjunker i P.')])

    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=3x+2\).') + p(r'Bestäm lutningen för sekanten genom punkterna på grafen där \(x=0\) och \(x=5\).'),
      [li('Punkternas y-koordinater', mt(r'f(0)=2,\quad f(5)=17')),
       li(SEK, mt(r'k=\frac{17-2}{5-0}=\frac{15}{5}=3')),
       li('Grafen är en rät linje med lutningen 3', p('Alla sekanter sammanfaller med linjen och har samma lutning.'))],
      'Sekantens lutning är 3.', 'Grafen är en rät linje. Vad blir då lutningen mellan två punkter på den?', 3)

    K(FL, 1, p('En vattentank töms. Tabellen visar hur mycket vatten som finns kvar.')
      + O.tabell(['Tid (min)', '0', '4', '8', '12'], [['Volym (liter)', '200', '140', '95', '60']])
      + p('Bestäm volymens förändringshastighet i genomsnitt under de första fyra minuterna.'),
      [li('Avläs volymerna', p('Vid start finns 200 liter och efter 4 minuter 140 liter.')),
       li(FKV, mt(r'\frac{140-200}{4-0}=\frac{-60}{4}=-15'))],
      'Förändringshastigheten är −15 liter per minut.', 'Volymen minskar. Vilket tecken får förändringshastigheten då?', -15, enhet='liter/min')

    K(FS, 1, p(r'För funktionen \(f\) gäller att \(f(x)=2^x\).') + p(r'Bestäm lutningen för sekanten genom punkterna på grafen där \(x=1\) och \(x=3\).'),
      [li('Punkternas y-koordinater', mt(r'f(1)=2^1=2,\quad f(3)=2^3=8')),
       li(SEK, mt(r'k=\frac{8-2}{3-1}=\frac{6}{2}=3'))],
      'Sekantens lutning är 3.', 'Beräkna 2¹ och 2³ och sätt in punkterna i formeln för sekantens lutning.', 3)

    # ================================================================== nivå 2
    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-2x\).') + p(r'Bestäm lutningen för sekanten mellan \(x=-1\) och \(x=3\). Vad betyder resultatet för sekanten?'),
      [li('Punkternas y-koordinater', mt(r'f(-1)=1+2=3,\quad f(3)=9-6=3')),
       li(SEK, mt(r'k=\frac{3-3}{3-(-1)}=\frac{0}{4}=0')),
       li('Lutningen 0 betyder en horisontell sekant', p('Punkterna har samma y-koordinat.'))],
      'Sekantens lutning är 0, så sekanten är horisontell.', 'Räkna ut f(−1) och f(3). Vad händer när y-värdena är lika?', 0, formaga=('procedur', 'begrepp'))

    f14 = lambda x: x * x / 4 + 1
    K(FL, 2, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\). Bestäm tangentens lutning.')
      + graf(-1, 6, -2, 9, f14, [1, 2, 3, 4, 5], [-1, 2, 4, 6, 8], 'Parabel med tangenten i P (4, 5). Tangenten går genom (2, 1) och (5, 7).',
             pkt=((4, 5, 'P', -10, -6, 'end'),), linjer=((1, -1, 5.8, 8.6, ORA, '7 5'),)),
      [li('Två punkter på tangenten', p(r'Tangenten går genom rutnätspunkterna \((2,\,1)\) och \((5,\,7)\).')),
       li(SEK.replace('Sekantens', 'Linjens'), mt(r'k=\frac{7-1}{5-2}=\frac{6}{3}=2'))],
      'Tangentens lutning är 2.', 'Leta efter två punkter där tangenten går precis genom rutnätets hörn.', 2)

    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\).') + p(r'Bestäm lutningen för sekanten mellan \(x=3\) och \(x=3{,}1\). Vad säger det om tangentens lutning i punkten där \(x=3\)?'),
      [li('Punkternas y-koordinater', mt(r'f(3)=9,\quad f(3{,}1)=9{,}61')),
       li(SEK, mt(r'k=\frac{9{,}61-9}{3{,}1-3}=\frac{0{,}61}{0{,}1}=6{,}1')),
       li('Tangenten', p('Punkterna ligger mycket nära varandra, så tangentens lutning är nära 6,1. (Den är 6.)'))],
      'Sekantens lutning är 6,1.', 'Räkna ut f(3,1). Nämnaren blir 0,1.', 6.1, mr=True)

    g16 = lambda x: -0.15 * x * x + 0.6 * x + 4
    rAC = 'Sekanten AB'
    pA, pB, pC = (0, g16(0)), (2, g16(2)), (5, g16(5))
    K(FL, 2, p(r'Figuren visar grafen till \(f\) och punkterna \(A\), \(B\) och \(C\) på grafen.')
      + graf(-1, 6, 0, 6, g16, [1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 'Graf med punkterna A (0, 4), B (2, 4,6) och C (5, 3,25)',
             pkt=((0, pA[1], 'A', 10, 20), (2, pB[1], 'B', 0, -12, 'middle'), (5, pC[1], 'C', 10, -6)))
      + p('Vilken av sekanterna har störst lutning?'),
      [li(SEK, mt(r'k_{AB}=\frac{4{,}6-4}{2-0}=0{,}3,\quad k_{BC}=\frac{3{,}25-4{,}6}{5-2}=-0{,}45,\quad k_{AC}=\frac{3{,}25-4}{5-0}=-0{,}15')),
       li('Bara sekanten AB stiger', p('De andra två har negativ lutning, så AB har störst lutning.'))],
      rAC, 'Vilken sekant stiger? En sekant som sjunker har negativ lutning.', rAC, formaga=('begrepp',),
      alt=[('Sekanten BC', 'BC sjunker från B till C, så den har negativ lutning.'), (rAC, None),
           ('Sekanten AC', 'C ligger lägre än A, så AC har negativ lutning.'), ('De har samma lutning', 'Punkterna ligger inte på en rät linje.')])
    assert abs(pB[1] - 4.6) < 1e-9 and abs(pC[1] - 3.25) < 1e-9

    h17 = lambda t: 20 * t - 5 * t * t
    K(FS, 2, p(r'En boll kastas rakt upp. Höjden över marken efter \(t\) sekunder är \(h(t)=20t-5t^2\) meter.')
      + p(r'Bestäm bollens medelhastighet mellan \(t=1\) och \(t=3\). Förklara resultatet.'),
      [li('Höjderna', mt(r'h(1)=20-5=15,\quad h(3)=60-45=15')),
       li(r'Medelhastighet: \(\frac{\Delta h}{\Delta t}\)', mt(r'\frac{15-15}{3-1}=0')),
       li('Bollen är på samma höjd vid t = 1 och t = 3', p('Den har stigit och sedan fallit lika mycket.'))],
      'Medelhastigheten är 0 m/s.', 'Bestäm höjden vid båda tiderna.', 0, enhet='m/s', formaga=('procedur', 'begrepp'))
    assert h17(1) == h17(3) == 15

    K(FL, 2, p('Tabellen visar antalet invånare i en kommun.')
      + O.tabell(['År', '2005', '2010', '2015', '2020'], [['Invånare', '11 800', '12 400', '13 650', '14 900']])
      + p('Hur många invånare per år ökade kommunen i genomsnitt mellan 2010 och 2020?'),
      [li('Invånarantalet 2010 och 2020', p('År 2010 bodde 12 400 personer i kommunen och år 2020 14 900.')),
       li(FKV, mt(r'\frac{14\,900-12\,400}{2020-2010}=\frac{2500}{10}=250'))],
      'Kommunen ökade i genomsnitt med 250 invånare per år.', 'Ökningen delas med antalet år.', 250, enhet='invånare/år')

    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+ax\). Sekanten mellan \(x=0\) och \(x=2\) har lutningen 5.') + p(r'Bestäm \(a\).'),
      [li('Punkternas y-koordinater', mt(r'f(0)=0,\quad f(2)=4+2a')),
       li(SEK, al(r'\frac{4+2a-0}{2-0}=5', r'4+2a=10', r'a=3'))],
      r'\(a=3\)', 'Ställ upp sekantens lutning med a och sätt den lika med 5.', 3)

    f20 = lambda x: -0.5 * x * x + 4
    K(FL, 2, p(r'Figuren visar grafen till \(f\) och tangenten i punkten där \(x=2\).')
      + graf(-1, 5, -2, 6, f20, [1, 2, 3, 4], [-1, 1, 2, 3, 4, 5], 'Parabel med tangenten i punkten (2, 2). Tangenten går genom (1, 4) och (3, 0).',
             pkt=((2, 2, '', 0, 0),), linjer=((0.2, 5.6, 4, -2, ORA, '7 5'),))
      + p('Bestäm tangentens lutning.'),
      [li('Två punkter på tangenten', p(r'Tangenten går genom \((1,\,4)\) och \((3,\,0)\).')),
       li(SEK.replace('Sekantens', 'Linjens'), mt(r'k=\frac{0-4}{3-1}=-2'))],
      'Tangentens lutning är −2.', 'Välj två punkter på tangenten som ligger i rutnätets hörn. Tangenten lutar nedåt.', -2)

    r21 = 'Mellan kl. 2 och kl. 4'
    K(FL, 2, p('Tabellen visar temperaturen en morgon.')
      + O.tabell(['Klockan', '0', '2', '4', '6', '8'], [['Temperatur (°C)', '4', '7', '15', '20', '21']])
      + p('Under vilket av tidsintervallen ökar temperaturen snabbast i genomsnitt?'),
      [li(FKV + ' för varje intervall', mt(r'\frac{7-4}{2}=1{,}5,\quad\frac{15-7}{2}=4,\quad\frac{20-15}{2}=2{,}5,\quad\frac{21-20}{2}=0{,}5')),
       li('Störst ökning per timme mellan kl. 2 och kl. 4', p('Där ökar temperaturen 4 °C per timme.'))],
      r21, 'Alla intervall är två timmar. Var är ökningen störst?', r21,
      alt=[('Mellan kl. 0 och kl. 2', 'Där ökar temperaturen 3 °C på två timmar, 1,5 °C per timme.'), (r21, None),
           ('Mellan kl. 4 och kl. 6', 'Där ökar temperaturen 5 °C på två timmar, 2,5 °C per timme.'),
           ('Mellan kl. 6 och kl. 8', 'Där ökar temperaturen bara 1 °C.')])

    q22 = K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+3\).')
            + p(r'Förenkla uttrycket för sekantens lutning mellan \(x=1\) och \(x=1+h\), där \(h\ne0\).'),
            [li(SEK, mt(r'k=\frac{f(1+h)-f(1)}{h}')),
             li(r'Kvadreringsregeln: \((1+h)^2=1+2h+h^2\)', al(r'f(1+h)-f(1)=1+2h+h^2+3-4=2h+h^2', r'k=\frac{2h+h^2}{h}=2+h'))],
            r'\(2+h\)', 'Räkna ut f(1 + h) − f(1) och dela med h.', '2+h')
    PF.uttryck(q22, '2+h')

    K(FS, 2, p(r'För funktionen \(f\) gäller att \(f(x)=\sqrt{x}\).') + p(r'Bestäm lutningen för sekanten mellan \(x=1\) och \(x=9\).'),
      [li('Punkternas y-koordinater', mt(r'f(1)=\sqrt1=1,\quad f(9)=\sqrt9=3')),
       li(SEK, mt(r'k=\frac{3-1}{9-1}=\frac{2}{8}=0{,}25'))],
      'Sekantens lutning är 0,25.', 'Räkna ut √1 och √9. Dela skillnaden i y med skillnaden i x.', 0.25)

    # ================================================================== nivå 3
    K(FS, 3, p(r'En sten släpps från en bro. Efter \(t\) sekunder har den fallit \(s(t)=4{,}9t^2\) meter.')
      + p(r'Bestäm stenens hastighet när \(t=2\) genom att låta tidsintervallet mellan \(t=2\) och \(t=2+h\) krympa.'),
      [li(r'Medelhastighet: \(\frac{s(2+h)-s(2)}{h}\)', al(r's(2+h)=4{,}9(4+4h+h^2)=19{,}6+19{,}6h+4{,}9h^2',
                                                            r'\frac{s(2+h)-s(2)}{h}=\frac{19{,}6h+4{,}9h^2}{h}=19{,}6+4{,}9h')),
       li(r'Låt \(h\to0\)', mt(r'19{,}6+4{,}9h\to19{,}6'))],
      'Hastigheten är 19,6 m/s.', 'Förenkla medelhastigheten mellan t = 2 och t = 2 + h. Vad händer när h blir mycket litet?', 19.6, enhet='m/s', mr=True,
      formaga=('procedur', 'begrepp'))

    K(FL, 3, p(r'Tangenten till grafen till \(f\) i punkten där \(x=2\) går genom punkten \((0,\,-1)\). Funktionsvärdet \(f(2)\) är 5.')
      + p('Bestäm tangentens lutning.'),
      [li('Tangenten går genom tangeringspunkten', p(r'Punkten \((2,\,f(2))=(2,\,5)\) ligger både på grafen och på tangenten.')),
       li(SEK.replace('Sekantens', 'Linjens'), mt(r'k=\frac{5-(-1)}{2-0}=\frac{6}{2}=3'))],
      'Tangentens lutning är 3.', 'Vilken punkt har tangenten och grafen gemensamt?', 3, formaga=('begrepp', 'problemlösning'))

    K(FS, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4x\). Sekanten mellan \(x=1\) och \(x=1+h\) är horisontell.') + p(r'Bestäm \(h\).'),
      [li(SEK, al(r'f(1+h)-f(1)=(1+2h+h^2-4-4h)-(1-4)=h^2-2h', r'k=\frac{h^2-2h}{h}=h-2')),
       li(r'Horisontell sekant: \(k=0\)', mt(r'h-2=0\quad\Rightarrow\quad h=2')),
       li('Kontroll med f(1) och f(3)', p(r'\(f(1)=-3\) och \(f(3)=9-12=-3\). Punkterna har samma y-koordinat.'))],
      r'\(h=2\)', 'Förenkla sekantens lutning. Vilken lutning har en horisontell linje?', 2, formaga=('procedur', 'problemlösning'))

    K(FL, 3, p(r'En bil accelererar. Tabellen visar hur långt den har kört efter \(t\) sekunder.')
      + O.tabell(['t (s)', '2', '3', '4', '5', '6'], [['s (m)', '8', '18', '32', '50', '72']])
      + p(r'Uppskatta bilens hastighet när \(t=4\) med hjälp av en sekant mellan \(t=3\) och \(t=5\).'),
      [li('Sekanten mellan t = 3 och t = 5', p('Tiden t = 4 ligger mitt i intervallet, så sekanten lutar nästan som tangenten där.')),
       li(r'Medelhastighet: \(\frac{\Delta s}{\Delta t}\)', mt(r'\frac{50-18}{5-3}=\frac{32}{2}=16'))],
      'Hastigheten är cirka 16 m/s.', 'Ett intervall som ligger lika mycket före som efter t = 4 ger en bra uppskattning.', 16, enhet='m/s',
      formaga=('begrepp', 'procedur'))

    rL = r'\(f(a)=f(b)\)'
    K(FS, 3, p(r'Sekanten till grafen till \(f\) mellan \(x=a\) och \(x=b\) har lutningen 0.') + p('Vilket påstående stämmer säkert?'),
      [li(SEK, mt(r'\frac{f(b)-f(a)}{b-a}=0\quad\Rightarrow\quad f(b)-f(a)=0')),
       li('Bara ändpunkternas funktionsvärden behöver vara lika', p('Grafen kan göra vad som helst mellan dem.'))],
      rL, 'Vad betyder det att täljaren i lutningen är noll?', rL, formaga=('begrepp', 'resonemang'),
      alt=[(r'\(f\) är konstant', r'\(f(x)=x^2\) har sekanten mellan \(x=-1\) och \(x=1\) med lutningen 0 men är inte konstant.'), (rL, None),
           (r'\(f(a)=0\)', 'Funktionsvärdena ska vara lika, men de behöver inte vara noll.'),
           (r'Tangenten i \(x=a\) är horisontell', r'För \(f(x)=x^2\) mellan \(x=-1\) och \(x=1\) lutar tangenten i \(x=-1\).')])

    # ================================================================== nivå 4
    K(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+px\), där \(p\) är en konstant.')
      + p(r'Visa att sekanten mellan \(x=1\) och \(x=3\) är parallell med tangenten i punkten där \(x=2\), oavsett värdet på \(p\). Bestäm sekantens lutning när \(p=-1\).'),
      [li(SEK, al(r'f(3)-f(1)=(9+3p)-(1+p)=8+2p', r'k_{\text{sekant}}=\frac{8+2p}{2}=4+p')),
       li(r'Tangentens lutning som gränsvärde: \(\frac{f(2+h)-f(2)}{h}\)', al(r'f(2+h)-f(2)=4+4h+h^2+2p+ph-4-2p=4h+h^2+ph',
                                                                            r'\frac{4h+h^2+ph}{h}=4+h+p\to4+p')),
       li('Samma lutning för alla p', p(r'Båda lutningarna är \(4+p\). Med \(p=-1\) blir lutningen 3.'))],
      'Lutningen är 3.', 'Bestäm båda lutningarna uttryckta i p. Tangentens lutning är gränsvärdet när h går mot 0.', 3,
      formaga=('resonemang', 'procedur'))

    q30 = K(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2\). Sekanten mellan \(x=1\) och \(x=1+h\) har lutningen \(6+3h\).')
            + p(r'Bestäm \(a\) och tangentens lutning i punkten där \(x=1\).'),
            [li(SEK, al(r'f(1+h)-f(1)=a(1+2h+h^2)-a=a(2h+h^2)', r'k=\frac{a(2h+h^2)}{h}=2a+ah')),
             li(r'Jämför med \(6+3h\)', mt(r'2a+ah=6+3h\quad\Rightarrow\quad a=3')),
             li(r'Tangentens lutning: låt \(h\to0\)', mt(r'6+3h\to6'))],
            r'\(a=3\) och tangentens lutning är 6.', 'Förenkla sekantens lutning med a och jämför termerna med 6 + 3h.', [3, 6],
            formaga=('procedur', 'problemlösning'))
    PF.ordnad(q30, [3, 6], ['a', 'Tangentens lutning'])

    K(FS, 4, p(r'Ett vattentorn töms. Volymen efter \(t\) timmar är \(V(t)=500-40t+0{,}8t^2\) kubikmeter, där \(0\le t\le25\).')
      + p(r'Hur snabbt minskar volymen när \(t=10\)?'),
      [li(r'Förändringshastighet: \(\frac{V(10+h)-V(10)}{h}\)', al(r'V(10+h)-V(10)=-40h+0{,}8\big((10+h)^2-100\big)=-40h+16h+0{,}8h^2',
                                                                     r'\frac{-24h+0{,}8h^2}{h}=-24+0{,}8h')),
       li(r'Låt \(h\to0\)', mt(r'-24+0{,}8h\to-24')),
       li('Negativ förändringshastighet betyder att volymen minskar', p('Förändringshastigheten −24 m³ per timme betyder att volymen minskar med 24 m³ per timme.'))],
      'Volymen minskar med 24 m³ per timme.', 'Förenkla ändringskvoten mellan t = 10 och t = 10 + h och låt h gå mot 0.', 24, enhet='m³/h',
      formaga=('procedur', 'modellering'))

    h32 = -1.5 + math.sqrt(3.25)
    K(FS, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\).')
      + p(r'Sekanten genom punkterna där \(x=1\) och \(x=1+h\), där \(h\gt0\), ska ha lutningen 4. Bestäm \(h\).'),
      [li(SEK, al(r'(1+h)^3-1=3h+3h^2+h^3', r'k=\frac{3h+3h^2+h^3}{h}=3+3h+h^2')),
       li(r'pq-formeln för \(h^2+3h-1=0\)', al(r'3+3h+h^2=4', r'h^2+3h-1=0', r'h=-1{,}5\pm\sqrt{2{,}25+1}', r'h=-1{,}5+\sqrt{3{,}25}\approx' + c(h32, 3))),
       li(r'Villkoret \(h\gt0\)', p(r'Den andra roten är negativ och förkastas.'))],
      f'h ≈ {c(h32, 3)}', 'Förenkla sekantens lutning. Du får en andragradsekvation i h.', round(h32, 3), tol=0.0015, mr=True,
      formaga=('procedur', 'problemlösning'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
