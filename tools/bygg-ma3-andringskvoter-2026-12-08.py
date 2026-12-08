"""Påfyllnad Ma3c/Ma3b andringskvoter (8 december 2026), omgång 16 i den löpande Ma3c-påfyllnaden.

Området hade 45 kort (nivå 1: 11, nivå 2: 21, nivå 3: 11, nivå 4: 1), och många kort på nivå 2 var samma mall
”För f(x)=x², bestäm den genomsnittliga förändringshastigheten …”. Här läggs 32 handskrivna kort till (nivå 1: 12,
nivå 2: 11, nivå 3: 5, nivå 4: 4): vikt, snödjup, batteri och kaffe, avläsning i grafer över besökare och en buss,
tabeller med bilpris och badkar, vad förändringskvoten 0 betyder, vilket intervall som har störst kvot, fallande sten,
kastad boll, medelhastighet för två sträckor, en sekant som träffar grafen igen, vinst, ett varv på löparbanan och
tillväxt år för år.

  Förändring ur grafer, tabeller och sammanhang 8
  Förändringskvot och sekantens lutning 13
  Genomsnittlig förändringshastighet i sammanhang 11

Kurs 1b och 1c. Räknare bara där talen kräver det. Alla svar räknas om här.
Logg: agent/MA3_ANDRINGSKVOTER_2026-12-08.md.

  python tools/bygg-ma3-andringskvoter-2026-12-08.py [--skriv]
"""
import importlib.util
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))


def _mod(namn, fil):
    s = importlib.util.spec_from_file_location(namn, HERE / fil)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


O = _mod('omg1', 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, tt, ORA, BLA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 andringskvoter 2026-12-08'
OMR = 'andringskvoter'
KURS = ['1b', '1c']
FG = 'Förändring ur grafer, tabeller och sammanhang'
FK = 'Förändringskvot och sekantens lutning'
FS = 'Genomsnittlig förändringshastighet i sammanhang'
KVOT = r'Förändringskvoten: \(\dfrac{\Delta y}{\Delta x}=\dfrac{f(b)-f(a)}{b-a}\)'
MEDEL = r'Medelhastighet: \(\dfrac{\Delta s}{\Delta t}\)'


def diagram(x0, x1, y0, y1, f, xt, yt, xn, yn, xl, yl, label, pkt=(), linjer=(), W=380, H_=300):
    """Graf med axelnamn. f är en funktion eller en lista med hörnpunkter. Rutnät vid xt/yt, siffror vid xn/yn."""
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_, ml=50).axlar(xt=xt, yt=yt, xlabel=xl, ylabel=yl, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2, dash)
    if callable(f):
        P.kurva(f)
    else:
        P.ut.append(f'<polyline points="{" ".join(f"{P.X(x):.1f},{P.Y(y):.1f}" for x, y in f)}" fill="none" stroke="{BLA}" '
                    f'stroke-width="2.6" stroke-linejoin="round"/>')
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xn:
        P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yn:
        if v != 0 or x0 != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, e, dx, dy, *anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc[0] if anc else 'start')
    return P.svg(label)


def fig(s):
    return f'<span class="fig">{s}</span>'


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    f1 = lambda x: 12 - 3 * x  # noqa: E731
    K(FK, 1, p(r'Bestäm förändringskvoten för \(f(x)=12-3x\) mellan \(x=-2\) och \(x=2\).'),
      [li(r'Funktionsvärden i ändpunkterna', al(r'f(-2)=12-3\cdot(-2)=18', r'f(2)=12-3\cdot2=6')),
       li(KVOT, mt(r'\frac{6-18}{2-(-2)}=\frac{-12}{4}=-3')),
       li('Grafen är en rät linje', p(r'Förändringskvoten blir lutningen \(-3\) oavsett vilket intervall man väljer.'))],
      r'\(-3\)', r'Beräkna \(f(-2)\) och \(f(2)\). Hur långt är det från \(x=-2\) till \(x=2\)?', (f1(2) - f1(-2)) // 4)

    g2 = lambda x: x * x - 3 * x + 8  # noqa: E731
    K(FG, 1, p(r'Grafen visar funktionen \(f\). Två punkter på grafen är markerade.')
      + fig(diagram(0, 5, 0, 16, g2, range(0, 6), range(0, 17, 2), range(1, 6), range(2, 17, 2), 'x', 'y',
                    'Grafen till en andragradsfunktion f som först minskar och sedan ökar. Punkterna där x = 1 och x = 4 är markerade.',
                    pkt=((1, 6, '', 0, 0), (4, 12, '', 0, 0))))
      + p(r'Bestäm den genomsnittliga förändringshastigheten för \(f\) mellan \(x=1\) och \(x=4\).'),
      [li('Läs av de markerade punkterna', al(r'f(1)=6', r'f(4)=12')),
       li(KVOT, mt(r'\frac{12-6}{4-1}=\frac{6}{3}=2')),
       li('Tolkning', p(r'I genomsnitt ökar \(f\) med 2 för varje steg i \(x\), fast grafen först går nedåt en bit.'))],
      '2', r'Läs av \(y\)-värdena i de två markerade punkterna.', 2)

    K(FS, 1, p('Ett barn väger 3,6 kg när det föds och 6,0 kg när det är 12 veckor gammalt.')
      + p('Hur mycket ökade vikten i genomsnitt per vecka?'),
      [li('Viktökningen och tiden', al(r'\Delta m=6{,}0-3{,}6=2{,}4\ \text{kg}', r'\Delta t=12\ \text{veckor}')),
       li(r'Genomsnittlig ökning: \(\dfrac{\Delta m}{\Delta t}\)', mt(r'\frac{2{,}4}{12}=0{,}2\ \text{kg/vecka}'))],
      r'\(0{,}2\) kg per vecka', 'Hur mycket ökade vikten totalt, och på hur många veckor?', 0.2, enhet='kg/vecka')

    K(FS, 1, p('En snödriva är 85 cm djup klockan 10 och 61 cm djup klockan 16.')
      + p('Bestäm den genomsnittliga förändringshastigheten för snödjupet.'),
      [li('Förändringen i djup och tid', al(r'\Delta d=61-85=-24\ \text{cm}', r'\Delta t=16-10=6\ \text{h}')),
       li(r'Förändringshastighet: \(\dfrac{\Delta d}{\Delta t}\)', mt(r'\frac{-24}{6}=-4\ \text{cm/h}')),
       li('Minustecknet', p('Snödjupet minskar med i genomsnitt 4 cm per timme.'))],
      r'\(-4\) cm/h', 'Snödjupet minskar. Vilket tecken får förändringen?', -4, enhet='cm/h',
      kg='En minskning skrivs som ett negativt tal.')

    K(FG, 1, p(r'Tabellen visar några värden för funktionen \(f\).')
      + O.tabell([r'\(x\)', '0', '2', '5'], [[r'\(f(x)\)', '3', '7', '1']], 260)
      + p(r'Bestäm förändringskvoten mellan \(x=2\) och \(x=5\).'),
      [li('Hämta värdena i tabellen', al(r'f(2)=7', r'f(5)=1')),
       li(KVOT, mt(r'\frac{1-7}{5-2}=\frac{-6}{3}=-2'))],
      r'\(-2\)', r'Vilka två kolumner behövs? Värdet för \(x=0\) används inte.', -2)

    r6 = r'\(f(1)=f(3)\)'
    K(FK, 1, p(r'Den genomsnittliga förändringshastigheten för en funktion \(f\) i intervallet \(1\le x\le3\) är 0.')
      + p('Vilket påstående stämmer säkert?'),
      [li(r'Kvoten \(\frac{f(3)-f(1)}{3-1}\) är 0 bara när täljaren är 0', mt(r'\frac{f(3)-f(1)}{3-1}=0\quad\Rightarrow\quad f(3)-f(1)=0')),
       li('Bara ändpunkterna räknas', p(r'Funktionen kan gå upp och ner mellan \(x=1\) och \(x=3\). Det enda vi vet är att den har samma värde i ändpunkterna.'))],
      r6, 'Vad måste täljaren i förändringskvoten vara för att kvoten ska bli 0?', r6,
      alt=[(r'\(f\) är konstant i intervallet', 'Funktionen kan öka och sedan minska igen. Kvoten beror bara på ändpunkterna.'),
           (r'\(f(x)=0\) för alla \(x\) i intervallet', 'Värdena behöver inte vara 0, bara lika stora i ändpunkterna.'),
           (r6, None),
           (r'\(f(2)=0\)', r'Värdet i mitten påverkar inte förändringskvoten mellan \(x=1\) och \(x=3\).')],
      formaga=('begrepp',))

    K(FK, 1, p(r'Beräkna \(\dfrac{f(4)-f(1)}{4-1}\) för \(f(x)=2x^2\).'),
      [li(r'Funktionsvärdena för \(f(x)=2x^2\)', al(r'f(4)=2\cdot4^2=32', r'f(1)=2\cdot1^2=2')),
       li('Sätt in i kvoten', mt(r'\frac{32-2}{4-1}=\frac{30}{3}=10'))],
      '10', r'Kvadrera först och multiplicera sedan med 2.', 10)

    K(FS, 1, p('En elbils batteri är laddat till 80 % klockan 14.00. Klockan 17.00 är det laddat till 35 %.')
      + p('Hur snabbt minskar laddningen i genomsnitt?'),
      [li('Förändringen i laddning och tid', al(r'\Delta L=35-80=-45\ \text{procentenheter}', r'\Delta t=3\ \text{h}')),
       li(r'Förändringshastighet: \(\dfrac{\Delta L}{\Delta t}\)', mt(r'\frac{-45}{3}=-15\ \text{procentenheter per timme}')),
       li('Tolkning', p('Laddningen minskar i genomsnitt med 15 procentenheter per timme.'))],
      '15 procentenheter per timme', 'Hur många procentenheter minskar laddningen, och på hur lång tid?', 15,
      enhet='procentenheter per timme', kg='Svara med hur mycket laddningen minskar per timme, som ett positivt tal.')

    pts9 = [(8, 0), (10, 60), (13, 150), (16, 120), (20, 30)]
    K(FG, 1, p('Grafen visar antalet besökare i en simhall under en dag.')
      + fig(diagram(8, 20, 0, 160, pts9, range(8, 21), range(0, 161, 20), range(8, 21, 2), range(0, 161, 20), 'klockan', 'antal',
                    'Antalet besökare i en simhall från klockan 8 till 20. Kurvan består av raka bitar genom (8, 0), (10, 60), (13, 150), (16, 120) och (20, 30).',
                    pkt=((10, 60, '', 0, 0), (13, 150, '', 0, 0))))
      + p('Bestäm den genomsnittliga förändringshastigheten för antalet besökare mellan klockan 10 och klockan 13.'),
      [li('Läs av antalet besökare', al(r'\text{klockan 10: }60', r'\text{klockan 13: }150')),
       li(r'Förändringshastighet: \(\dfrac{\Delta N}{\Delta t}\)', mt(r'\frac{150-60}{13-10}=\frac{90}{3}=30')),
       li('Tolkning', p('Antalet besökare ökade i genomsnitt med 30 per timme.'))],
      '30 besökare per timme', 'Läs av antalet besökare klockan 10 och klockan 13.', 30, enhet='besökare/h')

    K(FK, 1, p(r'Punkterna \((-1,\,4)\) och \((3,\,-4)\) ligger på grafen till en funktion \(f\).')
      + p('Bestäm lutningen för sekanten genom punkterna.'),
      [li(r'Sekantens lutning: \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'k=\frac{-4-4}{3-(-1)}=\frac{-8}{4}=-2')),
       li('Tolkning', p(r'I genomsnitt minskar \(f\) med 2 per steg i \(x\) mellan punkterna.'))],
      r'\(-2\)', 'Ta y-värdena och x-värdena i samma ordning i täljare och nämnare.', -2)

    K(FS, 1, p('En kopp kaffe har temperaturen 92 °C. Efter 20 minuter har kaffet svalnat till 52 °C.')
      + p('Bestäm den genomsnittliga förändringshastigheten för temperaturen.'),
      [li('Förändringen i temperatur', mt(r'\Delta T=52-92=-40\ ^\circ\text{C}')),
       li(r'Förändringshastighet: \(\dfrac{\Delta T}{\Delta t}\)', mt(r'\frac{-40}{20}=-2\ ^\circ\text{C/min}')),
       li('Tolkning', p('Temperaturen sjunker med i genomsnitt 2 grader per minut.'))],
      r'\(-2\) °C/min', 'Kaffet svalnar. Vilket tecken får förändringen?', -2, enhet='°C/min',
      kg='En minskning skrivs som ett negativt tal.')

    pts12 = [(0, 2), (2, 5), (4, 4), (6, 6)]
    r12 = r'\(2\le x\le4\)'
    K(FG, 1, p(r'Grafen visar funktionen \(f\).')
      + fig(diagram(0, 6, 0, 7, pts12, range(0, 7), range(0, 8), range(1, 7), range(1, 8), 'x', 'y',
                    'Grafen till f består av raka bitar genom (0, 2), (2, 5), (4, 4) och (6, 6).'))
      + p('I vilket intervall är den genomsnittliga förändringshastigheten negativ?'),
      [li(r'Förändringen \(\Delta y\) i varje intervall', al(r'0\le x\le2:\ 5-2=3', r'2\le x\le4:\ 4-5=-1',
                                                       r'4\le x\le6:\ 6-4=2', r'0\le x\le6:\ 6-2=4')),
       li('Negativ kvot betyder lägre värde i slutet', p(r'Bara i \(2\le x\le4\) är \(f\) lägre i slutet än i början. Där är kvoten \(\frac{-1}{2}=-0{,}5\).'))],
      r12, r'Är \(f\) lägre i slutet av intervallet än i början?', r12,
      alt=[(r'\(0\le x\le2\)', r'Här ökar \(f\) från 2 till 5, så kvoten är positiv.'),
           (r'\(4\le x\le6\)', r'Här ökar \(f\) från 4 till 6, så kvoten är positiv.'),
           (r12, None),
           (r'\(0\le x\le6\)', r'\(f\) minskar en bit på vägen, men slutar på 6, som är högre än 2. Kvoten är positiv.')],
      formaga=('begrepp',))

    # ================================================================== nivå 2
    K(FK, 2, p(r'Bestäm den genomsnittliga förändringshastigheten för \(f(x)=x^3-2x\) i intervallet \(-1\le x\le2\).'),
      [li('Funktionsvärden i ändpunkterna', al(r'f(2)=8-4=4', r'f(-1)=-1+2=1')),
       li(KVOT, mt(r'\frac{4-1}{2-(-1)}=\frac{3}{3}=1'))],
      '1', r'Var försiktig med tecknen när du sätter in \(x=-1\).', 1)

    K(FK, 2, p(r'Bestäm förändringskvoten för \(f(x)=\dfrac{4}{x}\) mellan \(x=1\) och \(x=4\).'),
      [li(r'Funktionsvärden för \(f(x)=\frac{4}{x}\)', al(r'f(1)=\frac{4}{1}=4', r'f(4)=\frac{4}{4}=1')),
       li(KVOT, mt(r'\frac{1-4}{4-1}=\frac{-3}{3}=-1'))],
      r'\(-1\)', r'Beräkna \(f(1)\) och \(f(4)\) först.', -1)

    K(FK, 2, p(r'Bestäm den genomsnittliga förändringshastigheten för \(f(x)=\sqrt{x}\) från \(x=4\) till \(x=9\).'),
      [li(r'Funktionsvärden för \(f(x)=\sqrt{x}\)', al(r'f(4)=\sqrt4=2', r'f(9)=\sqrt9=3')),
       li(KVOT, mt(r'\frac{3-2}{9-4}=\frac{1}{5}=0{,}2'))],
      r'\(0{,}2\)', 'Båda talen är kvadrattal, så rötterna blir heltal.', 0.2)

    v16 = (4.9 * 4 - 4.9) / 1
    K(FS, 2, p(r'En sten släpps från en hög bro. Efter \(t\) sekunder har stenen fallit \(s(t)=4{,}9t^2\) meter.')
      + p('Bestäm stenens medelhastighet under den andra sekunden.'),
      [li(r'Den andra sekunden går från \(t=1\) till \(t=2\)', al(r's(1)=4{,}9\cdot1^2=4{,}9\ \text{m}', r's(2)=4{,}9\cdot2^2=19{,}6\ \text{m}')),
       li(MEDEL, mt(r'\frac{19{,}6-4{,}9}{2-1}=14{,}7\ \text{m/s}'))],
      r'\(14{,}7\) m/s', 'Vilket tidsintervall är den andra sekunden?', round(v16, 1), mr=True, enhet='m/s')

    P17 = lambda t: 1200 + 80 * t - 2 * t * t  # noqa: E731
    K(FS, 2, p(r'Antalet medlemmar i en förening beskrivs av \(N(t)=1200+80t-2t^2\), där \(t\) är antalet år efter 2020.')
      + p('Med hur många medlemmar per år ökade antalet i genomsnitt från 2025 till 2030?'),
      [li(r'År 2025 är \(t=5\) och år 2030 är \(t=10\)',
          al(r'N(5)=1200+400-50=1550', r'N(10)=1200+800-200=1800')),
       li(r'Förändringshastighet: \(\dfrac{\Delta N}{\Delta t}\)', mt(r'\frac{1800-1550}{10-5}=\frac{250}{5}=50')),
       li('Tolkning', p('Föreningen fick i genomsnitt 50 nya medlemmar per år under perioden.'))],
      '50 medlemmar per år', r'Vilka värden på \(t\) motsvarar 2025 och 2030?', (P17(10) - P17(5)) // 5, enhet='medlemmar/år')

    pts18 = [(0, 0), (10, 4), (15, 4), (40, 19), (50, 24)]
    K(FG, 2, p('Grafen visar hur långt en buss har kört från hållplatsen vid starten.')
      + fig(diagram(0, 50, 0, 24, pts18, range(0, 51, 5), range(0, 25, 2), range(10, 51, 10), range(4, 25, 4), 't (min)', 's (km)',
                    'Sträckan s km som en buss har kört efter t minuter. Grafen går genom (0, 0), (10, 4), (15, 4), (40, 19) och (50, 24). Mellan 10 och 15 minuter står bussen still.',
                    pkt=((10, 4, '', 0, 0), (40, 19, '', 0, 0))))
      + p(r'Bestäm bussens medelhastighet i km/h mellan \(t=10\) och \(t=40\) minuter.'),
      [li('Läs av sträckorna', al(r's(10)=4\ \text{km}', r's(40)=19\ \text{km}')),
       li(MEDEL, mt(r'\frac{19-4}{40-10}=\frac{15\ \text{km}}{30\ \text{min}}=0{,}5\ \text{km/min}')),
       li('En timme är 60 minuter', mt(r'0{,}5\cdot60=30\ \text{km/h}')),
       li('Stoppet räknas med', p('Bussen står still en stund, men medelhastigheten räknas över hela tiden.'))],
      '30 km/h', 'Räkna först ut km per minut och gör sedan om till km per timme.', 30, enhet='km/h')

    K(FK, 2, p(r'För en funktion \(f\) gäller att \(f(2)=7\). Den genomsnittliga förändringshastigheten från \(x=2\) till \(x=5\) är \(-3\).')
      + p(r'Bestäm \(f(5)\).'),
      [li(r'Skriv förändringskvoten med det okända värdet \(f(5)\)', mt(r'\frac{f(5)-7}{5-2}=-3')),
       li('Multiplicera med 3', al(r'f(5)-7=-9', r'f(5)=-2'))],
      r'\(f(5)=-2\)', 'Hur mycket ändras f på tre steg i x om den ändras med −3 per steg?', -2)

    f20 = lambda x: x * x - 4 * x  # noqa: E731
    r20 = r'\(2\le x\le5\)'
    K(FK, 2, p(r'I vilket av intervallen är den genomsnittliga förändringshastigheten för \(f(x)=x^2-4x\) störst?'),
      [li(r'Funktionsvärden för \(f(x)=x^2-4x\)', p(r'\(f(-1)=5,\ f(0)=0,\ f(1)=-3,\ f(2)=-4,\ f(4)=0,\ f(5)=5\)')),
       li('Förändringskvoten i varje intervall', al(r'-1\le x\le2:\ \frac{-4-5}{3}=-3', r'0\le x\le1:\ \frac{-3-0}{1}=-3',
                                                    r'1\le x\le4:\ \frac{0-(-3)}{3}=1', r'2\le x\le5:\ \frac{5-(-4)}{3}=3')),
       li('Störst kvot', p(r'Kvoten är störst, 3, i intervallet \(2\le x\le5\).'))],
      r20, 'Beräkna förändringskvoten för varje intervall och jämför.', r20,
      alt=[(r'\(0\le x\le1\)', r'Här minskar \(f\) från 0 till \(-3\), så kvoten är \(-3\).'),
           (r'\(1\le x\le4\)', r'Kvoten är 1. Jämför med de andra intervallen, som också är 3 steg långa.'),
           (r20, None),
           (r'\(-1\le x\le2\)', r'Här minskar \(f\) från 5 till \(-4\). Kvoten är \(-3\).')],
      formaga=('procedur', 'begrepp'))
    assert [f20(b) - f20(a) for a, b in ((-1, 2), (0, 1), (1, 4), (2, 5))] == [-9, -3, 3, 9]

    K(FG, 2, p('Tabellen visar vad en begagnad bil är värd.')
      + O.tabell(['Bilens ålder (år)', '0', '3', '7'], [['Värde (kr)', '240 000', '159 000', '100 000']], 380)
      + p('Bestäm den genomsnittliga förändringshastigheten för bilens värde under de sju åren.'),
      [li('Förändringen i värde', mt(r'100\,000-240\,000=-140\,000\ \text{kr}')),
       li(r'Förändringshastighet: \(\dfrac{\Delta V}{\Delta t}\)', mt(r'\frac{-140\,000}{7}=-20\,000\ \text{kr/år}')),
       li('Tolkning', p('Bilen minskar i värde med i genomsnitt 20 000 kr per år. Värdet efter 3 år behövs inte.'))],
      r'\(-20\,000\) kr/år', 'Vilka två värden i tabellen hör till början och slutet av de sju åren?', -20000, enhet='kr/år',
      kg='En minskning skrivs som ett negativt tal.')

    q22 = K(FG, 2, p('Ett badkar töms. Tabellen visar hur mycket vatten det finns kvar.')
            + O.tabell(['Tid (min)', '0', '4', '10'], [['Volym (liter)', '180', '140', '20']], 320)
            + p('Bestäm den genomsnittliga förändringshastigheten för volymen under de första 4 minuterna och under de följande 6 minuterna.'),
            [li(r'De första 4 minuterna: \(\dfrac{\Delta V}{\Delta t}\)', mt(r'\frac{140-180}{4-0}=\frac{-40}{4}=-10\ \text{liter/min}')),
             li('De följande 6 minuterna', mt(r'\frac{20-140}{10-4}=\frac{-120}{6}=-20\ \text{liter/min}')),
             li('Jämförelse', p('Volymen minskar dubbelt så snabbt under den andra perioden.'))],
            r'\(-10\) liter/min och \(-20\) liter/min', 'Perioderna är olika långa. Dela varje förändring med sin egen tid.', [-10, -20],
            kg='En minskning skrivs som ett negativt tal.')
    PF.ordnad(q22, [-10, -20], ['0–4 min (liter/min)', '4–10 min (liter/min)'])

    h23 = lambda t: 1.5 + 12 * t - 4.9 * t * t  # noqa: E731
    K(FS, 2, p(r'En boll kastas rakt upp. Bollens höjd över marken är \(h(t)=1{,}5+12t-4{,}9t^2\) meter efter \(t\) sekunder.')
      + p(r'Bestäm bollens medelhastighet mellan \(t=0\) och \(t=2\).'),
      [li('Höjden vid de två tidpunkterna', al(r'h(0)=1{,}5\ \text{m}', r'h(2)=1{,}5+24-19{,}6=5{,}9\ \text{m}')),
       li(MEDEL, mt(r'\frac{5{,}9-1{,}5}{2-0}=\frac{4{,}4}{2}=2{,}2\ \text{m/s}')),
       li('Tolkning', p('Bollen hinner vända på vägen, men i genomsnitt har den rört sig uppåt med 2,2 m/s.'))],
      r'\(2{,}2\) m/s', r'Beräkna \(h(0)\) och \(h(2)\).', round((h23(2) - h23(0)) / 2, 2), mr=True, enhet='m/s')

    # ================================================================== nivå 3
    K(FK, 3, p(r'För \(f(x)=x^2\) är den genomsnittliga förändringshastigheten mellan \(x=a\) och \(x=a+2\) lika med 10.')
      + p(r'Bestäm \(a\).'),
      [li(r'Skriv förändringskvoten med \(a\)', mt(r'\frac{(a+2)^2-a^2}{(a+2)-a}=10')),
       li(r'Kvadreringsregeln: \((a+2)^2=a^2+4a+4\)', mt(r'\frac{a^2+4a+4-a^2}{2}=\frac{4a+4}{2}=2a+2')),
       li(r'Lös ekvationen \(2a+2=10\)', mt(r'a=4')),
       li(r'Prövning: \(\frac{f(6)-f(4)}{2}=\frac{36-16}{2}=10\)', p('Det stämmer.'))],
      r'\(a=4\)', 'Skriv f(a + 2) − f(a) och förenkla innan du delar med 2.', 4, formaga=('problemlösning', 'procedur'))

    K(FS, 3, p('En bil kör 30 km med farten 60 km/h och sedan 30 km till med farten 90 km/h.')
      + p('Bestäm bilens medelhastighet för hela sträckan.'),
      [li(r'Tiden för varje del: \(t=\dfrac{s}{v}\)', al(r't_1=\frac{30}{60}=0{,}5\ \text{h}', r't_2=\frac{30}{90}=\frac13\ \text{h}')),
       li('Hela sträckan och hela tiden', al(r'\Delta s=60\ \text{km}', r'\Delta t=\frac12+\frac13=\frac56\ \text{h}')),
       li(MEDEL, mt(r'\frac{60}{5/6}=60\cdot\frac65=72\ \text{km/h}')),
       li('Medelvärdet av farterna är fel', p('Bilen kör längre tid med 60 km/h än med 90 km/h, så medelhastigheten blir lägre än 75 km/h.'))],
      '72 km/h', 'Hur lång tid tar varje del av resan?', 72, enhet='km/h', formaga=('problemlösning', 'resonemang'))

    g26 = lambda x: 16 - (x - 4) ** 2  # noqa: E731
    K(FG, 3, p(r'Grafen visar funktionen \(f\).')
      + fig(diagram(0, 8, 0, 17, g26, range(0, 9), range(0, 18), range(1, 9), range(2, 17, 2), 'x', 'y',
                    'Grafen till en andragradsfunktion f med maximipunkt i (4, 16). Grafen går genom (0, 0) och (8, 0). Punkten där x = 1 är markerad.',
                    pkt=((1, 7, '', 0, 0),), W=380, H_=340))
      + p(r'Förändringskvoten för \(f\) mellan \(x=1\) och \(x=b\), där \(b\gt1\), är 2. Bestäm \(b\).'),
      [li('Läs av startpunkten', mt(r'f(1)=7')),
       li(r'Förändringskvoten 2 betyder att \(f(b)=7+2(b-1)\)', p(r'Sekanten från \((1,\,7)\) med lutningen 2 går genom \((2,\,9)\), \((3,\,11)\), \((4,\,13)\) och \((5,\,15)\).')),
       li('Var träffar sekanten grafen igen?', p(r'Grafen går genom \((5,\,15)\), eftersom \(f(5)=15\). Där möter sekanten grafen.')),
       li(r'Prövning: \(\frac{f(5)-f(1)}{5-1}\)', mt(r'\frac{15-7}{4}=2'))],
      r'\(b=5\)', 'Rita en linje från punkten med lutningen 2. Var skär den grafen igen?', 5, formaga=('problemlösning', 'begrepp'))
    assert g26(1) == 7 and g26(5) == 15

    Pv = lambda x: -x * x + 40 * x - 100  # noqa: E731
    K(FS, 3, p(r'Ett företags vinst är \(V(x)=-x^2+40x-100\) tusen kronor när det säljer \(x\) hundra varor.')
      + p(r'När försäljningen ökar från \(x\) till \(x+5\) hundra varor är den genomsnittliga förändringshastigheten för vinsten 0. Bestäm \(x\).'),
      [li(r'Förändringskvoten mellan \(x\) och \(x+5\)', mt(r'\frac{V(x+5)-V(x)}{5}')),
       li('Förenkla täljaren', al(r'V(x+5)=-(x+5)^2+40(x+5)-100=-x^2+30x+75', r'V(x+5)-V(x)=-10x+175')),
       li('Kvoten ska vara 0', al(r'\frac{-10x+175}{5}=0', r'x=17{,}5')),
       li(r'Tolkning: \(V(17{,}5)=V(22{,}5)\)', p('Vinsten är lika stor vid 1 750 och 2 250 sålda varor, på var sin sida om 2 000.'))],
      r'\(x=17{,}5\)', 'Kvoten är 0 när vinsten är lika stor vid båda försäljningarna.', 17.5,
      formaga=('problemlösning', 'modellering'))
    assert Pv(17.5) == Pv(22.5)

    K(FK, 3, p(r'Sekanten till kurvan \(y=x^3\) genom punkterna där \(x=0\) och \(x=a\), där \(a\gt0\), har lutningen 9.')
      + p(r'Bestäm \(a\).'),
      [li(r'Sekantens lutning: \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'\frac{a^3-0^3}{a-0}=\frac{a^3}{a}=a^2')),
       li('Sätt lutningen lika med 9', mt(r'a^2=9\quad\Rightarrow\quad a=3\quad(a\gt0)'))],
      r'\(a=3\)', 'Skriv sekantens lutning med a och förenkla.', 3, formaga=('problemlösning',))

    # ================================================================== nivå 4
    q29 = K(FK, 4, p(r'För \(f(x)=x^2\) är förändringskvoten mellan \(x=a\) och \(x=b\) lika med 9. Mellan \(x=a\) och \(x=2b\) är den 15.')
            + p(r'Bestäm \(a\) och \(b\).'),
            [li(r'Förändringskvoten för \(x^2\) mellan \(x=a\) och \(x=b\)',
                mt(r'\frac{b^2-a^2}{b-a}=\frac{(b-a)(b+a)}{b-a}=a+b')),
             li(r'På samma sätt mellan \(x=a\) och \(x=2b\)', mt(r'\frac{(2b)^2-a^2}{2b-a}=a+2b')),
             li('Ekvationssystem', al(r'a+b=9', r'a+2b=15')),
             li('Subtrahera den första ekvationen från den andra', al(r'b=6', r'a=9-6=3')),
             li(r'Prövning: \(\frac{36-9}{6-3}=9\) och \(\frac{144-9}{12-3}=15\)', p('Det stämmer.'))],
            r'\(a=3\) och \(b=6\)', 'Faktorisera b² − a² med konjugatregeln. Vad blir kvoten då?', [3, 6], tol=0,
            formaga=('problemlösning', 'resonemang'))
    PF.ordnad(q29, [3, 6], ['a', 'b'])

    K(FS, 4, p('Lisa springer tre varv på en 400 m lång löparbana. Det första varvet tar 80 s och det andra 90 s.')
      + p('Hur snabbt måste hon springa det tredje varvet för att medelhastigheten för alla tre varven ska bli 4,8 m/s?'),
      [li(r'Hela tiden: \(t=\dfrac{s}{v}\)', mt(r't=\frac{1200}{4{,}8}=250\ \text{s}')),
       li('Tiden som blir kvar för det tredje varvet', mt(r'250-80-90=80\ \text{s}')),
       li(r'Farten på det tredje varvet: \(v=\dfrac{s}{t}\)', mt(r'v=\frac{400}{80}=5\ \text{m/s}')),
       li('Medelhastigheten räknas över hela tiden', p('Man kan inte ta medelvärdet av farterna på de tre varven.'))],
      r'\(5\) m/s', 'Hur lång tid får hela loppet ta om medelhastigheten ska vara 4,8 m/s?', 5, mr=True, enhet='m/s',
      formaga=('problemlösning', 'modellering'))

    f31 = lambda x: x * x - 6 * x + 11  # noqa: E731
    K(FK, 4, p(r'För \(f(x)=x^2-6x+11\) är förändringskvoten mellan \(x=a\) och \(x=a+2\) lika stor som förändringskvoten mellan \(x=1\) och \(x=7\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Förändringskvoten mellan \(x=1\) och \(x=7\)', mt(r'\frac{f(7)-f(1)}{7-1}=\frac{18-6}{6}=2')),
       li(r'Förändringskvoten mellan \(x=a\) och \(x=a+2\)',
          al(r'f(a+2)=(a+2)^2-6(a+2)+11=a^2-2a+3', r'\frac{f(a+2)-f(a)}{2}=\frac{(a^2-2a+3)-(a^2-6a+11)}{2}=\frac{4a-8}{2}=2a-4')),
       li('Sätt kvoterna lika', mt(r'2a-4=2\quad\Rightarrow\quad a=3')),
       li(r'Prövning: \(\frac{f(5)-f(3)}{2}=\frac{6-2}{2}=2\)', p('Det stämmer.'))],
      r'\(a=3\)', 'Beräkna först kvoten mellan x = 1 och x = 7. Skriv sedan den andra kvoten med a.', 3,
      formaga=('problemlösning', 'procedur'))
    assert (f31(7) - f31(1)) / 6 == 2 and (f31(5) - f31(3)) / 2 == 2

    n32 = math.log(10) / math.log(1.5)
    K(FS, 4, p(r'Antalet användare av en app är \(N(t)=200\cdot1{,}5^t\), där \(t\) är tiden i år.')
      + p(r'Under vilket år, från \(t=n\) till \(t=n+1\), ökar antalet användare för första gången med mer än 1 000? Bestäm heltalet \(n\).'),
      [li('Ökningen under ett år', mt(r'N(n+1)-N(n)=200\cdot1{,}5^{n}(1{,}5-1)=100\cdot1{,}5^n')),
       li('Ökningen ska vara större än 1 000', mt(r'100\cdot1{,}5^n\gt1000\quad\Rightarrow\quad1{,}5^n\gt10')),
       li(r'Logaritmera: \(n\gt\dfrac{\lg10}{\lg1{,}5}\)', mt(r'n\gt5{,}68')),
       li('Det första heltalet', p(r'\(n=6\), det vill säga året från \(t=6\) till \(t=7\). Kontroll: \(100\cdot1{,}5^5\approx759\) och \(100\cdot1{,}5^6\approx1139\).'))],
      r'\(n=6\)', r'Bryt ut \(200\cdot1{,}5^n\) ur skillnaden \(N(n+1)-N(n)\).', math.ceil(n32), mr=True,
      formaga=('problemlösning', 'modellering'))
    assert 100 * 1.5 ** 5 < 1000 < 100 * 1.5 ** 6
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
