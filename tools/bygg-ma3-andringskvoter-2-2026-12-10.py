r"""Påfyllnad Ma3c ändringskvoter, andra omgången (10 december 2026), omgång 47 i den löpande påfyllnaden.

Lektionsordning efter NP (Planering Ma2c-3c 2627): ändringskvoter är lektionen 21/12. Området hade 77 kort. Här läggs
32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): förändringskvoter ur formler,
punkter, tabeller och grafer (tre figurer), genomsnittlig förändringshastighet i vardagliga sammanhang, tolkning,
medelhastighet och okända gränser eller parametrar. Inga svar upprepar ett annat kort i området.
Logg: agent/MA3_ANDRINGSKVOTER_2_2026-12-10.md.

  python tools/bygg-ma3-andringskvoter-2-2026-12-10.py [--skriv]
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

G = Omgang('andringskvoter', 2, ['1b', '1c'], 'ma3 andringskvoter 2 2026-12-10', fil='uppgiftermato1.js')
K = G.K
FS = 'Genomsnittlig förändringshastighet i sammanhang'
FK = 'Förändringskvot och sekantens lutning'
FG = 'Förändring ur grafer, tabeller och sammanhang'
KV = r'Förändringskvoten: \(\dfrac{\Delta y}{\Delta x}=\dfrac{f(b)-f(a)}{b-a}\)'
MH = r'Medelhastighet: \(\dfrac{\Delta s}{\Delta t}\)'
ORA = '#c2410c'


def kvot(f, a, b):
    return (f(b) - f(a)) / (b - a)


def nara(a, b, e=1e-9):
    assert abs(a - b) < e, (a, b)


def bygg():
    # ================================================================== nivå 1
    f = lambda x: 7 - 0.5 * x  # noqa: E731
    nara(kvot(f, 1, 4), -0.5)
    K(FK, 1, p(r'Bestäm förändringskvoten för \(f(x)=7-0{,}5x\) mellan \(x=1\) och \(x=4\).'),
      [li(KV, al(r'f(1)=7-0{,}5=6{,}5', r'f(4)=7-2=5')),
       li('Sätt in', mt(r'\frac{5-6{,}5}{4-1}=\frac{-1{,}5}{3}=-0{,}5')),
       li('Kontroll: för en rät linje är förändringskvoten lika med k-värdet', mt(r'k=-0{,}5'))],
      r'Förändringskvoten är \(-0{,}5\).', 'Räkna ut f(1) och f(4). Hur mycket ändras f när x ökar med 3?', -0.5)

    nara((7800 - 1200) / 12, 550)
    K(FS, 1, p('Ett flygplan stiger från 1 200 m till 7 800 m höjd på 12 minuter. Hur många meter per minut stiger planet i genomsnitt?'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta h}{\Delta t}\)', mt(r'\frac{7\,800-1\,200}{12}=\frac{6\,600}{12}=550'))],
      'Planet stiger i genomsnitt 550 m per minut.', 'Hur många meter stiger planet totalt? Dela med tiden.', 550, enhet='m/min',
      formaga=('procedur', 'modellering'))

    f3 = lambda x: 0.24 * x * x + 0.2 * x - 1  # noqa: E731
    nara(f3(0), -1); nara(f3(5), 6)
    s = gr([(f3, BLA, -1, 5.6)], -1, 6, -2, 8, range(-1, 7), range(-2, 9),
           'Grafen till f, en uppåtböjd kurva. Punkten P = (0, −1) och punkten Q = (5, 6) ligger på grafen.',
           punkter=[(0, -1, 'P', 8, 16, 'start'), (5, 6, 'Q', -10, -8, 'end')], W=340, H=320)
    K(FG, 1, p(r'Figuren visar grafen till funktionen \(f\). Punkterna \(P\) och \(Q\) ligger på grafen.') + s
      + p(r'Bestäm lutningen för sekanten genom \(P\) och \(Q\).'),
      [li(r'Sekantens lutning är förändringskvoten: \(k=\dfrac{\Delta y}{\Delta x}\)', p(r'Läs av: \(P=(0,\,-1)\) och \(Q=(5,\,6)\).')),
       li('Sätt in', mt(r'k=\frac{6-(-1)}{5-0}=\frac75=1{,}4'))],
      r'Sekantens lutning är 1,4.', 'Läs av koordinaterna för P och Q. Hur mycket ökar y när x ökar från 0 till 5?', 1.4,
      formaga=('procedur', 'begrepp'))

    nara((46 - 100) / 6, -9)
    K(FS, 1, p('En mobil är fulladdad, 100 %, klockan 08.00. Klockan 14.00 visar den 46 %. Bestäm den genomsnittliga förändringshastigheten för laddningen i procentenheter per timme.'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta y}{\Delta t}\)', p('Tiden är 6 timmar och laddningen ändras med 46 − 100 = −54 procentenheter.')),
       li('Dela', mt(r'\frac{-54}{6}=-9')),
       li('Tolkning', p('Minustecknet visar att laddningen minskar, i genomsnitt 9 procentenheter per timme.'))],
      'Förändringshastigheten är −9 procentenheter per timme.', 'Hur många timmar har gått? Glöm inte tecknet när laddningen minskar.', -9,
      formaga=('procedur', 'modellering'))

    tab = ('<table class="data" style="width:100%;max-width:300px"><thead><tr><th scope="col">\\(x\\)</th>'
           '<th scope="col" style="text-align:center">1</th><th scope="col" style="text-align:center">3</th>'
           '<th scope="col" style="text-align:center">6</th></tr></thead><tbody><tr><td>\\(f(x)\\)</td>'
           '<td style="text-align:center">10</td><td style="text-align:center">4</td><td style="text-align:center">46</td></tr></tbody></table>')
    nara((46 - 4) / 3, 14)
    K(FG, 1, p(r'Tabellen visar några värden för funktionen \(f\).') + tab
      + p(r'Bestäm förändringskvoten mellan \(x=3\) och \(x=6\).'),
      [li(KV, p(r'Ur tabellen: \(f(3)=4\) och \(f(6)=46\).')),
       li('Sätt in', mt(r'\frac{46-4}{6-3}=\frac{42}{3}=14'))],
      'Förändringskvoten är 14.', 'Använd bara de två kolumnerna där x = 3 och x = 6.', 14)

    f6 = lambda x: 0.5 * x * x  # noqa: E731
    nara(kvot(f6, 2, 5), 3.5)
    K(FK, 1, p(r'Beräkna \(\dfrac{f(5)-f(2)}{5-2}\) för \(f(x)=0{,}5x^2\).'),
      [li(r'Räkna ut funktionsvärdena: \(f(x)=0{,}5x^2\)', al(r'f(5)=0{,}5\cdot25=12{,}5', r'f(2)=0{,}5\cdot4=2')),
       li('Sätt in', mt(r'\frac{12{,}5-2}{5-2}=\frac{10{,}5}{3}=3{,}5'))],
      r'\(\dfrac{f(5)-f(2)}{5-2}=3{,}5\)', 'Kvadrera x först och multiplicera sedan med 0,5.', 3.5)

    K(FS, 1, p(r'Kostnaden för att trycka \(x\) tröjor är \(K(x)\) kronor. Det gäller att')
      + mt(r'\frac{K(20)-K(10)}{20-10}=35')
      + p('Vad betyder det?'),
      [li(r'Förändringskvoten har enheten \(\dfrac{\text{kronor}}{\text{tröjor}}\)', p('Täljaren är hur mycket kostnaden ökar, och nämnaren är hur många fler tröjor det blir.')),
       li('Tolkning', p('När antalet tröjor ökar från 10 till 20 ökar kostnaden i genomsnitt med 35 kr per extra tröja.'))],
      'Kostnaden ökar i genomsnitt med 35 kr per tröja när antalet ökar från 10 till 20.', 'Vad står i täljaren och vad står i nämnaren?',
      'Kostnaden ökar i genomsnitt med 35 kr per tröja när antalet ökar från 10 till 20',
      alt=[('20 tröjor kostar 35 kr', 'K(20) är kostnaden för 20 tröjor. Kvoten säger hur mycket kostnaden ökar per tröja.'),
           ('Kostnaden ökar i genomsnitt med 35 kr per tröja när antalet ökar från 10 till 20', None),
           ('Kostnaden ökar med 35 kr när antalet ökar från 10 till 20', 'Ökningen är 35 kr per tröja. Totalt ökar kostnaden med 350 kr.'),
           ('Varje tröja kostar 35 kr', 'Kvoten gäller bara ökningen från 10 till 20 tröjor. Den säger inget om vad de första 10 tröjorna kostar.')],
      formaga=('begrepp', 'modellering'))

    fs8 = lambda t: (5 * t * t + 55 * t) / 3  # noqa: E731
    nara(fs8(1), 20); nara(fs8(3), 70)
    s = gr([(fs8, BLA, 0, 3.5)], 0, 4, 0, 90, range(0, 5), range(0, 91, 10),
           'Sträckan s i km som funktion av tiden t i timmar. Kurvan börjar i origo och går genom (1, 20) och (3, 70).',
           xl='t (h)', yl='s (km)', W=340, H=320)
    K(FG, 1, p('Grafen visar hur långt en cyklist har cyklat under en tävling.') + s
      + p(r'Bestäm cyklistens medelhastighet mellan \(t=1\) h och \(t=3\) h.'),
      [li(MH, p(r'Läs av: \(s(1)=20\) km och \(s(3)=70\) km.')),
       li('Sätt in', mt(r'\frac{70-20}{3-1}=\frac{50}{2}=25'))],
      'Medelhastigheten är 25 km/h.', 'Läs av sträckan vid t = 1 och t = 3. Hur långt cyklar cyklisten på de två timmarna?', 25, enhet='km/h',
      formaga=('procedur', 'begrepp'))

    nara((2210 - 2450) / 8, -30)
    K(FS, 1, p('I en by bodde 2 450 personer år 2016. År 2024 bodde där 2 210 personer. Bestäm den genomsnittliga förändringshastigheten för antalet invånare.'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta N}{\Delta t}\)', mt(r'\frac{2\,210-2\,450}{2024-2016}=\frac{-240}{8}=-30')),
       li('Tolkning', p('Antalet invånare minskade i genomsnitt med 30 personer per år.'))],
      'Förändringshastigheten är −30 invånare per år.', 'Räkna ändringen i antal och dela med antalet år. Vilket tecken får svaret?', -30,
      formaga=('procedur', 'modellering'))

    nara((12 - (-6)) / (5 - 1), 4.5)
    K(FK, 1, p(r'Punkterna \((1,\,-6)\) och \((5,\,12)\) ligger på grafen till funktionen \(f\). Bestäm lutningen för sekanten genom punkterna.'),
      [li(r'Sekantens lutning: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\frac{12-(-6)}{5-1}=\frac{18}{4}=4{,}5'))],
      'Sekantens lutning är 4,5.', 'Dra y-värdena från varandra och dela med skillnaden i x. Tänk på minustecknet.', 4.5)

    K(FK, 1, p(r'För en funktion \(f\) är förändringskvoten mellan \(x=a\) och \(x=b\), där \(a\lt b\), positiv. Vilket påstående stämmer säkert?'),
      [li(KV, p(r'Nämnaren \(b-a\) är positiv. För att kvoten ska vara positiv måste täljaren \(f(b)-f(a)\) också vara positiv.')),
       li('Slutsats', p(r'\(f(b)\gt f(a)\). Funktionen kan ändå minska en bit på vägen.'))],
      r'\(f(b)\gt f(a)\)', 'Vilket tecken har nämnaren b − a? Vad måste då gälla för täljaren?', r'\(f(b)\gt f(a)\)',
      alt=[(r'\(f\) ökar hela tiden mellan \(a\) och \(b\)', 'Kvoten jämför bara ändpunkterna. Funktionen kan minska en bit på vägen.'),
           (r'\(f(b)\gt f(a)\)', None),
           (r'\(f(a)\) och \(f(b)\) är positiva', 'Funktionsvärdena kan vara negativa. Det är skillnaden som måste vara positiv.'),
           (r'\(f(b)\lt f(a)\)', 'Då blir täljaren negativ, och kvoten blir negativ.')],
      formaga=('begrepp', 'resonemang'))

    nara(340 / 25, 13.6)
    K(FS, 1, p('En glaciär har dragit sig tillbaka 340 m på 25 år. Hur många meter per år har den i genomsnitt dragit sig tillbaka?'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta s}{\Delta t}\)', mt(r'\frac{340}{25}=13{,}6'))],
      'Glaciären har i genomsnitt dragit sig tillbaka 13,6 m per år.', 'Dela sträckan med antalet år.', 13.6, enhet='m/år', mr=True,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    f13 = lambda x: x ** 3 + 1  # noqa: E731
    nara(kvot(f13, 1, 3), 13)
    K(FK, 2, p(r'Bestäm förändringskvoten för \(f(x)=x^3+1\) mellan \(x=1\) och \(x=3\).'),
      [li(r'Räkna ut funktionsvärdena: \(f(x)=x^3+1\)', al(r'f(3)=27+1=28', r'f(1)=1+1=2')),
       li(KV, mt(r'\frac{28-2}{3-1}=\frac{26}{2}=13'))],
      'Förändringskvoten är 13.', 'Räkna ut f(1) och f(3) först.', 13)

    f14 = lambda x: 36 / x  # noqa: E731
    nara(kvot(f14, 2, 3), -6)
    K(FK, 2, p(r'Bestäm förändringskvoten för \(f(x)=\dfrac{36}{x}\) mellan \(x=2\) och \(x=3\).'),
      [li(r'Räkna ut funktionsvärdena: \(f(x)=\dfrac{36}{x}\)', al(r'f(2)=\frac{36}{2}=18', r'f(3)=\frac{36}{3}=12')),
       li(KV, mt(r'\frac{12-18}{3-2}=-6'))],
      'Förändringskvoten är −6.', 'Funktionen minskar när x ökar. Vilket tecken får kvoten?', -6)

    f15 = lambda x: 2 ** x  # noqa: E731
    nara(kvot(f15, 1, 4), 14 / 3)
    K(FK, 2, p(r'Bestäm den genomsnittliga förändringshastigheten för \(f(x)=2^x\) i intervallet \(1\le x\le4\).'),
      [li(r'Räkna ut funktionsvärdena: \(f(x)=2^x\)', al(r'f(4)=2^4=16', r'f(1)=2^1=2')),
       li(KV, mt(r'\frac{16-2}{4-1}=\frac{14}{3}\approx4{,}67'))],
      r'Förändringshastigheten är \(\frac{14}{3}\approx4{,}67\).', 'Räkna ut 2⁴ och 2¹. Hur stor är skillnaden i x?', 14 / 3, tol=0.005)

    s16 = lambda t: 0.8 * t * t  # noqa: E731
    nara(kvot(s16, 5, 10), 12)
    K(FS, 2, p(r'Ett tåg startar från en station. Efter \(t\) sekunder har det kört \(s(t)=0{,}8t^2\) meter. Bestäm tågets medelhastighet mellan \(t=5\) s och \(t=10\) s.'),
      [li(MH, al(r's(10)=0{,}8\cdot100=80', r's(5)=0{,}8\cdot25=20')),
       li('Sätt in', mt(r'\frac{80-20}{10-5}=\frac{60}{5}=12'))],
      'Medelhastigheten är 12 m/s.', 'Hur långt har tåget kört vid t = 5 och vid t = 10?', 12, enhet='m/s', formaga=('procedur', 'modellering'))

    tab = ('<table class="data" style="width:100%;max-width:360px"><thead><tr><th scope="col">År</th>'
           '<th scope="col" style="text-align:center">2019</th><th scope="col" style="text-align:center">2022</th>'
           '<th scope="col" style="text-align:center">2025</th></tr></thead><tbody><tr><td>Antal elbilar</td>'
           '<td style="text-align:center">420</td><td style="text-align:center">1 380</td><td style="text-align:center">3 060</td></tr></tbody></table>')
    nara((1380 - 420) / 3, 320); nara((3060 - 1380) / 3, 560)
    ordnad(K(FG, 2, p('Tabellen visar antalet elbilar i en kommun.') + tab
             + p('Bestäm den genomsnittliga förändringshastigheten för antalet elbilar mellan 2019 och 2022 och mellan 2022 och 2025.'),
             [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta N}{\Delta t}\), 2019–2022', mt(r'\frac{1\,380-420}{3}=\frac{960}{3}=320')),
              li('2022–2025', mt(r'\frac{3\,060-1\,380}{3}=\frac{1\,680}{3}=560')),
              li('Tolkning', p('Antalet elbilar ökade snabbare under den senare perioden.'))],
             '320 elbilar per år mellan 2019 och 2022 och 560 elbilar per år mellan 2022 och 2025.',
             'Båda perioderna är tre år långa. Räkna ökningen i varje period.', [320, 560], formaga=('procedur', 'modellering')),
           [320, 560], ['2019–2022', '2022–2025'])

    h18 = lambda t: 20 * t - 5 * t * t  # noqa: E731
    nara(kvot(h18, 2, 3.5), -7.5)
    K(FS, 2, p(r'En boll kastas rakt upp. Efter \(t\) sekunder är bollen \(h(t)=20t-5t^2\) meter över marken. Bestäm bollens medelhastighet mellan \(t=2\) s och \(t=3{,}5\) s.'),
      [li(r'Medelhastighet: \(\dfrac{\Delta h}{\Delta t}\)', al(r'h(3{,}5)=70-61{,}25=8{,}75', r'h(2)=40-20=20')),
       li('Sätt in', mt(r'\frac{8{,}75-20}{3{,}5-2}=\frac{-11{,}25}{1{,}5}=-7{,}5')),
       li('Tolkning', p('Minustecknet visar att bollen i genomsnitt är på väg nedåt under tidsintervallet.'))],
      'Medelhastigheten är −7,5 m/s.', 'Räkna ut höjden vid t = 2 och t = 3,5. Är bollen på väg upp eller ned?', -7.5, enhet='m/s', mr=True)

    v19 = lambda t: 10 + 1.875 * t * t  # noqa: E731
    nara(v19(4), 40); nara(kvot(v19, 0, 4), 7.5)
    s = gr([(v19, BLA, 0, 5)], 0, 6, 0, 60, range(0, 7), range(0, 61, 10),
           'Volymen V i liter som funktion av tiden t i minuter. Kurvan börjar i (0, 10), går genom (4, 40) och blir allt brantare.',
           xl='t (min)', yl='V (l)', W=340, H=300)
    K(FG, 2, p('Grafen visar hur mycket vatten det finns i en tank som fylls.') + s
      + p(r'Med hur många liter per minut ökar volymen i genomsnitt under de fyra första minuterna?'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta V}{\Delta t}\)', p(r'Läs av: \(V(0)=10\) liter och \(V(4)=40\) liter.')),
       li('Sätt in', mt(r'\frac{40-10}{4-0}=\frac{30}{4}=7{,}5'))],
      'Volymen ökar i genomsnitt med 7,5 liter per minut.', 'De fyra första minuterna är från t = 0 till t = 4. Läs av V där.', 7.5,
      enhet='l/min', formaga=('procedur', 'begrepp'))

    f20 = lambda x: x * x - 4 * x  # noqa: E731
    nara(kvot(f20, 0.5, 2), -1.5)
    K(FK, 2, p(r'Bestäm lutningen för sekanten till kurvan \(y=x^2-4x\) mellan \(x=0{,}5\) och \(x=2\).'),
      [li(r'Räkna ut y-värdena: \(y=x^2-4x\)', al(r'x=0{,}5:\ 0{,}25-2=-1{,}75', r'x=2:\ 4-8=-4')),
       li(r'Sekantens lutning: \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'k=\frac{-4-(-1{,}75)}{2-0{,}5}=\frac{-2{,}25}{1{,}5}=-1{,}5'))],
      'Sekantens lutning är −1,5.', 'Räkna ut y för x = 0,5 och x = 2. Var noga med minustecknen.', -1.5)

    n21 = lambda t: 500 * 1.2 ** t  # noqa: E731
    nara(kvot(n21, 0, 3), 364 / 3)
    K(FS, 2, p(r'Antalet besökare per dag på en webbplats beskrivs av \(N(t)=500\cdot1{,}2^t\), där \(t\) är tiden i månader. Bestäm den genomsnittliga förändringshastigheten under de tre första månaderna.'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{\Delta N}{\Delta t}\)', al(r'N(3)=500\cdot1{,}2^3=864', r'N(0)=500')),
       li('Sätt in', mt(r'\frac{864-500}{3-0}=\frac{364}{3}\approx121')),
       li('Tolkning', p('Antalet besökare per dag ökar i genomsnitt med cirka 121 per månad.'))],
      'Förändringshastigheten är cirka 121 besökare per dag och månad.', 'De tre första månaderna är från t = 0 till t = 3.', 364 / 3,
      tol=0.5, mr=True, formaga=('procedur', 'modellering'))

    K(FS, 2, p('En bil kör en sträcka på 3 timmar. Medelhastigheten är 80 km/h. Vilket påstående stämmer säkert?'),
      [li(r'Medelhastighet: \(\dfrac{\Delta s}{\Delta t}\)', p('Medelhastigheten säger hur lång sträckan blir på hela tiden, men inte hur farten varierar.')),
       li('Sträckan', mt(r'\Delta s=80\cdot3=240'))],
      'Bilen körde 240 km.', 'Vad säger medelhastigheten om hela resan, och vad säger den inte?', 'Bilen körde 240 km',
      alt=[('Bilen körde 80 km/h hela tiden', 'Farten kan variera. Medelhastigheten säger bara något om hela resan.'),
           ('Bilen körde någon gång fortare än 80 km/h', 'Om bilen körde exakt 80 km/h hela tiden stämmer det inte. Därför är det inte säkert.'),
           ('Bilen körde 240 km', None),
           ('Bilen stod aldrig still', 'Bilen kan ha stått still en stund och kört fortare resten av tiden.')],
      formaga=('begrepp', 'resonemang'))

    # ================================================================== nivå 3
    f23 = lambda x: x ** 3  # noqa: E731
    nara(kvot(f23, 1, 1.5), 4.75)
    K(FK, 3, p(r'För \(f(x)=x^3\) är förändringskvoten mellan \(x=1\) och \(x=1+h\), där \(h\gt0\), lika med 4,75. Bestäm \(h\).'),
      [li(r'Kuben av en summa: \((1+h)^3=1+3h+3h^2+h^3\)', mt(r'\frac{(1+h)^3-1}{h}=\frac{3h+3h^2+h^3}{h}=3+3h+h^2')),
       li('Sätt lika med 4,75 och lös med pq-formeln', al(r'h^2+3h-1{,}75=0', r'h=-1{,}5\pm\sqrt{2{,}25+1{,}75}=-1{,}5\pm2')),
       li(r'Välj \(h\gt0\)', mt(r'h=0{,}5'))],
      r'\(h=0{,}5\)', 'Skriv kvoten som ett uttryck i h och förenkla. Då får du en andragradsekvation.', 0.5,
      formaga=('procedur', 'problemlösning'))

    t24 = lambda t: 4 + 6 * t - 0.5 * t * t  # noqa: E731
    nara(kvot(t24, 0, 11), 0.5)
    K(FS, 3, p(r'Temperaturen i ett växthus är \(T(t)=4+6t-0{,}5t^2\) °C, där \(t\) är tiden i timmar efter soluppgången. Efter hur många timmar är den genomsnittliga förändringshastigheten sedan soluppgången 0,5 °C/h?'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{T(a)-T(0)}{a-0}\)', mt(r'\frac{(4+6a-0{,}5a^2)-4}{a}=6-0{,}5a')),
       li('Sätt lika med 0,5', al(r'6-0{,}5a=0{,}5', r'0{,}5a=5{,}5', r'a=11'))],
      'Efter 11 timmar.', 'Ställ upp kvoten mellan t = 0 och t = a och förenkla den.', 11, enhet='h', formaga=('procedur', 'problemlösning'))

    tab = ('<table class="data" style="width:100%;max-width:360px"><thead><tr><th scope="col">År</th>'
           '<th scope="col" style="text-align:center">2015</th><th scope="col" style="text-align:center">2018</th>'
           '<th scope="col" style="text-align:center">2024</th></tr></thead><tbody><tr><td>Antal elever</td>'
           '<td style="text-align:center">500</td><td style="text-align:center">?</td><td style="text-align:center">?</td></tr></tbody></table>')
    nara(500 + 3 * 40 + 6 * (-15), 530)
    K(FG, 3, p('Tabellen visar antalet elever på en skola, men två värden saknas.') + tab
      + p('Mellan 2015 och 2018 ökade antalet i genomsnitt med 40 elever per år. Mellan 2018 och 2024 var den genomsnittliga förändringshastigheten −15 elever per år. Hur många elever gick på skolan 2024?'),
      [li(r'Förändringen \(=\) förändringshastigheten \(\cdot\) tiden, 2015–2018', mt(r'500+40\cdot3=620')),
       li('2018–2024', mt(r'620+(-15)\cdot6=620-90=530'))],
      '530 elever gick på skolan 2024.', 'Räkna först ut antalet 2018. Hur många år är det mellan 2018 och 2024?', 530,
      formaga=('procedur', 'problemlösning'))

    f26 = lambda x: 1 / x  # noqa: E731
    nara(kvot(f26, 1.25, 2.5), -0.32)
    K(FK, 3, p(r'För \(f(x)=\dfrac1x\) är förändringskvoten mellan \(x=a\) och \(x=2a\), där \(a\gt0\), lika med \(-0{,}32\). Bestäm \(a\).'),
      [li(KV, mt(r'\frac{\frac1{2a}-\frac1a}{2a-a}=\frac{-\frac1{2a}}{a}=-\frac1{2a^2}')),
       li(r'Sätt lika med \(-0{,}32\)', al(r'\frac1{2a^2}=0{,}32', r'a^2=\frac1{0{,}64}=1{,}5625', r'a=1{,}25\quad(a\gt0)'))],
      r'\(a=1{,}25\)', 'Skriv f(2a) − f(a) på gemensamt bråkstreck och dela med 2a − a.', 1.25, formaga=('procedur', 'problemlösning'))

    h27 = lambda t: 1 + 12.25 * t - 4.9 * t * t  # noqa: E731
    nara(kvot(h27, 0, 2.5), 0)
    K(FS, 3, p(r'En boll kastas uppåt. Efter \(t\) sekunder är den \(h(t)=1+12{,}25t-4{,}9t^2\) meter över marken. Bollens medelhastighet mellan \(t=0\) och \(t=T\) är 0. Bestäm \(T\).'),
      [li(r'Medelhastigheten är noll när \(h(T)=h(0)\)', mt(r'\frac{h(T)-h(0)}{T}=0')),
       li('Lös ekvationen', al(r'12{,}25T-4{,}9T^2=0', r'T(12{,}25-4{,}9T)=0', r'T=\frac{12{,}25}{4{,}9}=2{,}5\quad(T\gt0)')),
       li('Tolkning', p('Efter 2,5 s är bollen tillbaka på samma höjd som när den kastades.'))],
      r'\(T=2{,}5\) s', 'När är medelhastigheten noll? Jämför höjden i början och i slutet.', 2.5, enhet='s', mr=True,
      formaga=('problemlösning', 'resonemang'))

    # ================================================================== nivå 4
    ordnad(K(FK, 4, p(r'För \(f(x)=ax^2+b\) är förändringskvoten mellan \(x=1\) och \(x=3\) lika med 12, och \(f(3)=25\). Bestäm \(a\) och \(b\).'),
             [li(KV, mt(r'\frac{(9a+b)-(a+b)}{3-1}=\frac{8a}{2}=4a')),
              li('Sätt lika med 12', mt(r'4a=12,\quad a=3')),
              li(r'Använd \(f(3)=25\)', al(r'9\cdot3+b=25', r'b=-2'))],
             r'\(a=3\) och \(b=-2\)', 'Konstanten b tar ut sig själv i täljaren. Vad blir kvar?', [3, -2],
             formaga=('procedur', 'problemlösning')), [3, -2], ['a', 'b'])

    nara((150 - 60 * 1.2) / 0.8, 97.5)
    K(FS, 4, p('En bilresa tar 2 timmar och medelhastigheten är 75 km/h. Under de första 1,2 timmarna är medelhastigheten 60 km/h. Bestäm medelhastigheten under resten av resan.'),
      [li(r'Sträckan \(=\) medelhastigheten \(\cdot\) tiden', al(r'\text{hela resan: } 75\cdot2=150\ \text{km}', r'\text{början: } 60\cdot1{,}2=72\ \text{km}')),
       li('Resten av resan', p('Sträckan är 150 − 72 = 78 km och tiden 2 − 1,2 = 0,8 h.')),
       li(MH, mt(r'\frac{78}{0{,}8}=97{,}5'))],
      'Medelhastigheten är 97,5 km/h.', 'Räkna ut hela sträckan och sträckan under de första 1,2 timmarna.', 97.5, enhet='km/h',
      formaga=('problemlösning', 'modellering'))

    n30 = lambda t: 800 * 1.25 ** t  # noqa: E731
    assert kvot(n30, 0, 8) < 500 < kvot(n30, 0, 9)
    K(FS, 4, p(r'Antalet fåglar i en koloni beskrivs av \(N(t)=800\cdot1{,}25^t\), där \(t\) är tiden i år. Efter hur många hela år är den genomsnittliga förändringshastigheten från \(t=0\) för första gången större än 500 fåglar per år?'),
      [li(r'Genomsnittlig förändringshastighet: \(\dfrac{N(n)-N(0)}{n}\)', p('Pröva olika värden på n med räknaren.')),
       li(r'\(n=8\)', mt(r'\frac{800\cdot1{,}25^8-800}{8}\approx\frac{4\,768-800}{8}\approx496')),
       li(r'\(n=9\)', mt(r'\frac{800\cdot1{,}25^9-800}{9}\approx\frac{5\,960-800}{9}\approx573'))],
      'Efter 9 år.', 'Ställ upp kvoten från t = 0 till t = n och pröva några värden på n.', 9, mr=True,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    ordnad(K(FK, 5, p(r'För \(f(x)=x^2\) är förändringskvoten mellan \(x=a\) och \(x=b\) lika med 7, och intervallet är 3 enheter långt. Bestäm \(a\) och \(b\), där \(a\lt b\).'),
             [li(r'Konjugatregeln: \(b^2-a^2=(b-a)(b+a)\)', mt(r'\frac{b^2-a^2}{b-a}=\frac{(b-a)(b+a)}{b-a}=a+b')),
              li('Två villkor', al(r'a+b=7', r'b-a=3')),
              li('Lös ekvationssystemet', al(r'2b=10,\quad b=5', r'a=7-5=2'))],
             r'\(a=2\) och \(b=5\)', 'Skriv b² − a² som en produkt. Vad blir kvoten då?', [2, 5],
             formaga=('problemlösning', 'resonemang')), [2, 5], ['a', 'b'])

    f32 = lambda x: x ** 3  # noqa: E731
    nara(kvot(f32, 2, 3), 19); nara(kvot(f32, -3, -2), 19)
    K(FK, 5, p(r'För \(f(x)=x^3\) är förändringskvoten mellan \(x=a\) och \(x=a+1\) lika med 19. Bestäm alla möjliga värden på \(a\).'),
      [li(r'Kuben av en summa: \((a+1)^3=a^3+3a^2+3a+1\)', mt(r'\frac{(a+1)^3-a^3}{1}=3a^2+3a+1')),
       li('Sätt lika med 19 och lös med pq-formeln', al(r'3a^2+3a-18=0', r'a^2+a-6=0', r'a=-\frac12\pm\sqrt{\frac14+6}=-\frac12\pm\frac52')),
       li('Två lösningar', p(r'\(a=2\) eller \(a=-3\). Kontroll: \(3^3-2^3=19\) och \((-2)^3-(-3)^3=-8+27=19\).'))],
      r'\(a=2\) eller \(a=-3\)', 'Utveckla (a + 1)³ och förenkla kvoten. Hur många lösningar kan en andragradsekvation ha?', [-3, 2], mangd='a',
      formaga=('problemlösning', 'resonemang'))


bygg()
if __name__ == '__main__':
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
