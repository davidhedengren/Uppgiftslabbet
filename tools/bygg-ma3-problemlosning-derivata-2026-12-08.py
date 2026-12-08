"""Påfyllnad Ma3c/Ma3b problemlösning med derivata (8 december 2026), omgång 22 i den löpande Ma3c-påfyllnaden.

Området hade 51 kort men bara tre på nivå 1, och många nivå 2-kort var samma sak i ny förpackning (”Bestäm f′(a) och
tolka”). Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): tolka V′(20) = 15 och
f′(30) = 0,6 (flerval), läsa av tangentens lutning i en graf, fart och acceleration ur s(t) och v(t), uppskatta en
ändring med derivatan, tangenter parallella med x-axeln, tangentens skärning med y-axeln, när en hastighet har ett
visst värde (pq-formeln), andraderivata som acceleration, största intäkt, största area för en hage och för en
rektangel under en parabel, tangenter genom origo, var en tangent skär kurvan igen och total sträcka fram och
tillbaka.

  Rörelse och hastighet 10    Tangenter och bevis 11    Tolka derivata i modeller 11

Kurs 1b och 1c. Inga kort kräver räknare. Alla svar räknas om här.
Logg: agent/MA3_PROBLEMLOSNING_DERIVATA_2026-12-08.md.

  python tools/bygg-ma3-problemlosning-derivata-2026-12-08.py [--skriv]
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
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, tt, linje, ORA, BLA, GRA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 problemlosning_derivata 2026-12-08'
OMR = 'problemlosning_derivata'
KURS = ['1b', '1c']
FR, FG, FT = 'Rörelse och hastighet', 'Tangenter och bevis', 'Tolka derivata i modeller'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def fig(s):
    return f'<span class="fig">{s}</span>'


def ordnad(q, ratt, etiketter):
    q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=['numeriskt'] * len(ratt), tolerans=[1e-9] * len(ratt),
             svarsstruktur='ordnad', svarEtiketter=list(etiketter), antalSvar=len(ratt))
    return q


def graf(x0, x1, y0, y1, kurvor, label, rut=True, xn=None, yn=None, linjer=(), pkt=(), xl='x', yl='y', W=360, H_=300):
    """Graf med heltalsrutnät (rut=True) eller bara axlar. kurvor = [(f, färg, dash)], pkt = [(x, y, text, dx, dy, anchor)]."""
    xs = list(range(int(x0), int(x1) + 1))
    ys = list(range(int(y0), int(y1) + 1))
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xs if rut else (), yt=ys if rut else (), xlabel=xl, ylabel=yl,
                                                 siffror=False, rut=rut)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2.2, dash)
    for f, col, dash in kurvor:
        P.kurva(f, color=col, dash=dash)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in (xs if xn is None else xn):
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in (ys if yn is None else yn):
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, e, dx, dy, anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc)
    return P.svg(label)


def hage():
    b = (linje(40, 40, 320, 40, GRA, 7) + tt(180, 28, 'vägg', 14, 'middle', GRA, True)
         + linje(100, 40, 100, 150, BLA, 3) + linje(100, 150, 260, 150, BLA, 3) + linje(260, 40, 260, 150, BLA, 3)
         + tt(88, 100, 'x', 16, 'end', INK, False, True, True) + tt(272, 100, 'x', 16, 'start', INK, False, True, True)
         + tt(180, 174, '40 − 2x', 15, 'middle', INK, False, True) + tt(180, 100, 'hage', 14, 'middle', GRA))
    return H.svg(360, 190, b, 'En rektangulär hage längs en vägg. De två sidorna vinkelräta mot väggen är x meter och sidan '
                 'mitt emot väggen är 40 minus 2x meter')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 3, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    r1 = 'Efter 20 minuter ökar volymen med 15 cm³ per minut.'
    K(FT, 1, p(r'En deg jäser. Efter \(t\) minuter är degens volym \(V(t)\) cm³. Det gäller att \(V^{\prime}(20)=15\).')
      + p(r'Vad betyder \(V^{\prime}(20)=15\)?'),
      [li(r'\(V^{\prime}(t)\) anger hur snabbt volymen ändras', p(r'Enheten är cm³ per minut, eftersom \(V\) mäts i cm³ och \(t\) i minuter.')),
       li(r'\(V^{\prime}(20)=15\) gäller vid \(t=20\)', p('Just när degen har jäst i 20 minuter växer den med 15 cm³ per minut.'))],
      r1, r'\(V(20)\) är volymen. Vad beskriver då derivatan \(V^{\prime}(20)\)?', r1,
      alt=[('Efter 20 minuter har degen volymen 15 cm³.', r'Det skulle vara \(V(20)=15\). Derivatan anger hur snabbt volymen ändras.'),
           ('Volymen ökar med 20 cm³ på 15 minuter.', 'Talen har bytt plats. 20 är tiden i minuter och 15 är ökningen per minut.'),
           (r1, None),
           ('Efter 15 minuter har volymen ökat med 20 cm³.', 'Derivatan gäller vid tiden 20 minuter, inte 15 minuter.')],
      formaga=('begrepp',))

    assert 20 - 4 * 0 == 20
    K(FR, 1, p(r'En bil börjar bromsa. Efter \(t\) sekunder har den kört \(s(t)=20t-2t^2\) meter.')
      + p('Vilken fart har bilen när den börjar bromsa?'),
      [li(r'Farten är derivatan av sträckan: \(v(t)=s^{\prime}(t)\)', mt(r's^{\prime}(t)=20-4t')),
       li(r'Bromsningen börjar vid \(t=0\)', mt(r's^{\prime}(0)=20-4\cdot0=20'))],
      '20 m/s', r'Farten är \(s^{\prime}(t)\). Vilket värde har \(t\) när bromsningen börjar?', 20, enhet='m/s')

    h13 = lambda t: t * t / 2 + 2
    assert h13(2) == 4 and abs((h13(2.001) - h13(1.999)) / 0.002 - 2) < 1e-9
    K(FT, 1, p(r'Figuren visar vattennivån \(h(t)\) cm i en regntunna \(t\) timmar efter att regnet började. '
               r'Tangenten i punkten där \(t=2\) är ritad streckad.')
      + fig(graf(0, 5, 0, 12, [(h13, BLA, None)], 'Grafen till vattennivån h som funktion av t med en streckad tangent i '
                 'punkten (2, 4). Tangenten går genom origo och punkten (4, 8)', xn=range(1, 6), yn=range(2, 13, 2),
                 linjer=[(0, 0, 5, 10, ORA, '7 5')], pkt=[(2, 4, '', 0, 0, 'start')], xl='t', yl='h'))
      + p(r'Hur snabbt stiger vattennivån när \(t=2\)?'),
      [li(r'Förändringshastigheten är tangentens lutning: \(k=\frac{\Delta h}{\Delta t}\)',
          p('Tangenten går genom rutnätets hörn (0, 0) och (4, 8).'), mt(r'k=\frac{8-0}{4-0}=2')),
       li('Lutningens enhet är cm per timme', p(r'När \(t=2\) stiger nivån med 2 cm per timme.'))],
      '2 cm per timme', 'Välj två punkter där tangenten går genom rutnätets hörn och beräkna dess lutning.', 2, enhet='cm/h',
      formaga=('begrepp',))

    K(FG, 1, p(r'Grafen till \(f(x)=x^2-6x\) har en tangent som är parallell med \(x\)-axeln.')
      + p('Bestäm \\(x\\)-koordinaten för punkten där tangenten nuddar grafen.'),
      [li(r'En tangent parallell med \(x\)-axeln har lutningen 0: \(f^{\prime}(x)=0\)', mt(r'f^{\prime}(x)=2x-6')),
       li(r'Lös \(2x-6=0\)', mt(r'x=3'))],
      r'\(x=3\)', r'Vilken lutning har en linje som är parallell med \(x\)-axeln?', 3)

    K(FR, 1, p(r'En vagn rullar nedför en backe. Efter \(t\) sekunder är vagnens hastighet \(v(t)=4t+1\) m/s.')
      + p('Bestäm vagnens acceleration.'),
      [li(r'Accelerationen är derivatan av hastigheten: \(a(t)=v^{\prime}(t)\)', mt(r'v^{\prime}(t)=4')),
       li('Accelerationen är densamma hela tiden', p(r'Derivatan beror inte på \(t\), så accelerationen är 4 m/s² under hela färden.'))],
      '4 m/s²', r'Accelerationen beskriver hur snabbt hastigheten ändras. Vad blir \(v^{\prime}(t)\)?', 4, enhet='m/s²')

    K(FT, 1, p(r'En butik ger rabatt vid stora köp. Kostnaden för \(x\) kg kaffe är \(K(x)\) kr, och \(K^{\prime}(10)=180\).')
      + p('Uppskatta hur mycket mer 11 kg kaffe kostar än 10 kg.'),
      [li(r'\(K^{\prime}(10)\) är kostnadsökningen per kg när \(x=10\)', p('Runt 10 kg ökar kostnaden med 180 kr för varje extra kg.')),
       li(r'Ett kg till: \(\Delta K\approx K^{\prime}(10)\cdot\Delta x\)', mt(r'\Delta K\approx180\cdot1=180'))],
      'Omkring 180 kr mer.', r'\(K^{\prime}(10)\) anger hur många kronor kostnaden ökar per kg runt 10 kg.', 180, enhet='kr',
      formaga=('begrepp',))

    f17 = lambda x: -(x - 1) ** 2 + 4
    r7 = 'I punkten C'
    K(FG, 1, p(r'Figuren visar grafen till funktionen \(f\) och tre punkter \(A\), \(B\) och \(C\) på grafen.')
      + fig(graf(-1, 4, -1, 5, [(f17, BLA, None)], 'En bergformad graf. Punkten A ligger där grafen stiger, B i toppen '
                 'och C där grafen sjunker', xn=range(-1, 5), yn=range(1, 6),
                 pkt=[(-0.5, 1.75, 'A', -10, -6, 'end'), (1, 4, 'B', 0, -12, 'middle'), (2.5, 1.75, 'C', 10, -6, 'start')]))
      + p('I vilken av punkterna är derivatan negativ?'),
      [li(r'Derivatans tecken följer grafen: \(f^{\prime}(x)\lt0\) där grafen sjunker',
          p('Gå längs grafen åt höger och se om den går uppåt eller nedåt.')),
       li('Jämför punkterna', p(r'I \(A\) stiger grafen (\(f^{\prime}\gt0\)), i \(B\) vänder den (\(f^{\prime}=0\)) och i \(C\) sjunker den (\(f^{\prime}\lt0\)).'))],
      'I punkten \\(C\\).', 'Följ grafen åt höger. I vilken punkt är den på väg nedåt?', r7,
      alt=[('I punkten A', 'Grafen stiger i A, så derivatan är positiv där.'),
           ('I punkten B', 'I toppen B är tangenten parallell med x-axeln, så derivatan är 0.'),
           (r7, None),
           ('I ingen av punkterna', 'Grafen sjunker i C, och där är derivatan negativ.')],
      formaga=('begrepp',))

    assert abs(2 * 4.9 * 2 - 19.6) < 1e-12
    K(FR, 1, p(r'En sten släpps från en bro. Efter \(t\) sekunder har den fallit \(s(t)=4{,}9t^2\) meter.')
      + p('Hur stor är stenens fart efter 2 sekunder?'),
      [li(r'Farten är \(s^{\prime}(t)\)', mt(r's^{\prime}(t)=2\cdot4{,}9t=9{,}8t')),
       li(r'Sätt in \(t=2\)', mt(r's^{\prime}(2)=9{,}8\cdot2=19{,}6'))],
      '19,6 m/s', r'Derivera \(s(t)\). Faktorn \(4{,}9\) står kvar när du deriverar \(t^2\).', 19.6, tol=0.05, enhet='m/s')

    K(FT, 1, p(r'Ett badkar töms. Efter \(t\) minuter är vattenvolymen \(V(t)\) liter. Under hela tömningen är \(V^{\prime}(t)=-12\).')
      + p('Hur många liter rinner ut på 5 minuter?'),
      [li(r'\(V^{\prime}(t)=-12\): volymen minskar med 12 liter per minut', p('Minustecknet visar att volymen minskar.')),
       li('Samma minskning varje minut i fem minuter', mt(r'12\cdot5=60'))],
      '60 liter', r'Vad betyder minustecknet i \(V^{\prime}(t)=-12\)? Hur mycket rinner ut på en minut?', 60, formaga=('begrepp',))

    K(FG, 1, p(r'Tangenten till grafen för \(f\) i punkten \((2,\,5)\) har ekvationen \(y=3x-1\).') + p(r'Bestäm \(f^{\prime}(2)\).'),
      [li(r'\(f^{\prime}(2)\) är tangentens lutning i punkten där \(x=2\)', p('Tangenten har samma lutning som grafen i tangeringspunkten.')),
       li(r'Riktningskoefficienten är \(k\) i \(y=kx+m\)', mt(r'k=3\quad\Rightarrow\quad f^{\prime}(2)=3'))],
      r'\(f^{\prime}(2)=3\)', 'Vilket tal i tangentens ekvation anger hur brant linjen lutar?', 3, formaga=('begrepp',))

    K(FR, 1, p(r'En boll släpps från ett fönster. Efter \(t\) sekunder är bollens höjd över marken \(h(t)=30-5t^2\) meter.')
      + p(r'Bestäm \(h^{\prime}(1)\).'),
      [li(r'Derivera \(h(t)\): konstanten 30 försvinner', mt(r'h^{\prime}(t)=-10t')),
       li(r'Sätt in \(t=1\)', mt(r'h^{\prime}(1)=-10')),
       li('Tolka', p('Efter en sekund minskar höjden med 10 m per sekund. Bollen faller med farten 10 m/s.'))],
      r'\(h^{\prime}(1)=-10\)', r'Derivera \(h(t)=30-5t^2\). Vad händer med konstanten 30?', -10)

    r12 = 'När bilen har kört 30 mil förbrukar den 0,6 liter per mil.'
    K(FT, 1, p(r'\(f(x)\) är antalet liter bensin som en bil har förbrukat när den har kört \(x\) mil.')
      + p(r'Vad betyder \(f^{\prime}(30)=0{,}6\)?'),
      [li(r'Derivatans enhet är \(\frac{\text{liter}}{\text{mil}}\)', p(r'\(f\) mäts i liter och \(x\) i mil.')),
       li(r'\(f^{\prime}(30)\) gäller när \(x=30\)', p('Efter 30 mil förbrukar bilen 0,6 liter per mil.'))],
      r12, r'Vilken enhet har derivatan när \(f\) mäts i liter och \(x\) i mil?', r12,
      alt=[('Bilen har förbrukat 0,6 liter när den har kört 30 mil.', r'Det skulle vara \(f(30)=0{,}6\). Derivatan anger förbrukningen per mil.'),
           ('Bilen förbrukar 30 liter per 0,6 mil.', 'Talen har bytt roller. 30 är antalet mil och 0,6 är liter per mil.'),
           ('Bilen kan köra 30 mil på 0,6 liter.', 'Enheten stämmer inte. Med 0,6 liter per mil räcker 0,6 liter bara till en mil, inte till 30 mil.'),
           (r12, None)],
      formaga=('begrepp',))

    # ================================================================== nivå 2
    assert 3 * 9 - 6 * 3 == 9
    K(FR, 2, p(r'En partikel rör sig längs en linje. Efter \(t\) sekunder är läget \(s(t)=t^3-3t^2\) meter, där \(t\ge0\).')
      + p('När är hastigheten 9 m/s?'),
      [li(r'Hastigheten är \(v(t)=s^{\prime}(t)\)', mt(r's^{\prime}(t)=3t^2-6t')),
       li(r'Sätt \(3t^2-6t=9\) och dela med 3', mt(r't^2-2t-3=0')),
       li(PQ, mt(r't=1\pm\sqrt{1+3}=1\pm2')),
       li(r'Bara \(t\ge0\) är möjligt', p(r'\(t=-1\) förkastas, så \(t=3\).'))],
      'Efter 3 s.', r'Derivera \(s(t)\) och sätt derivatan lika med 9.', 3, enhet='s')

    assert abs(12 - 10 * 0.8 - 4) < 1e-12
    K(FR, 2, p(r'En boll kastas rakt uppåt. Efter \(t\) sekunder är höjden \(h(t)=1{,}5+12t-5t^2\) meter.')
      + p('När är bollens hastighet uppåt 4 m/s?'),
      [li(r'Hastigheten uppåt är \(h^{\prime}(t)\)', mt(r'h^{\prime}(t)=12-10t')),
       li(r'Lös \(12-10t=4\)', al(r'10t&=8', r't&=0{,}8'))],
      'Efter 0,8 s.', r'Bestäm \(h^{\prime}(t)\). För vilket \(t\) är den lika med 4?', 0.8, enhet='s')

    v23 = lambda t: 3 * t - 0.25 * t * t
    assert v23(4) == 8 and abs((v23(4.001) - v23(3.999)) / 0.002 - 1) < 1e-9
    K(FR, 2, p(r'Figuren visar en cyklists hastighet \(v(t)\) m/s, \(t\) sekunder efter starten. Tangenten i punkten där '
               r'\(t=4\) är ritad streckad.')
      + fig(graf(0, 8, 0, 13, [(v23, BLA, None)], 'Grafen till hastigheten v som funktion av t. En streckad tangent i punkten '
                 '(4, 8) går genom punkterna (0, 4) och (8, 12)', xn=range(1, 9), yn=range(2, 13, 2),
                 linjer=[(0, 4, 8, 12, ORA, '7 5')], pkt=[(4, 8, '', 0, 0, 'start')], xl='t', yl='v'))
      + p(r'Bestäm cyklistens acceleration när \(t=4\).'),
      [li(r'Accelerationen är \(v^{\prime}(4)\), tangentens lutning', p('Tangenten går genom (0, 4) och (8, 12).')),
       li(r'Lutningen: \(k=\frac{\Delta v}{\Delta t}\)', mt(r'k=\frac{12-4}{8-0}=1'))],
      '1 m/s²', r'Accelerationen är \(v^{\prime}(4)\), som är tangentens lutning i figuren.', 1, enhet='m/s²')

    assert 12 * 2 + 2 == 26
    K(FR, 2, p(r'En raket skjuts upp. Efter \(t\) sekunder har den stigit \(s(t)=2t^3+t^2\) meter.')
      + p(r'Bestäm raketens acceleration när \(t=2\).'),
      [li(r'Hastigheten är \(s^{\prime}(t)\) och accelerationen är \(s^{\prime\prime}(t)\)', mt(r's^{\prime}(t)=6t^2+2t')),
       li('Derivera en gång till', mt(r's^{\prime\prime}(t)=12t+2')),
       li(r'Sätt in \(t=2\)', mt(r's^{\prime\prime}(2)=12\cdot2+2=26'))],
      '26 m/s²', r'Accelerationen är derivatan av hastigheten. Hur många gånger ska \(s(t)\) deriveras?', 26, enhet='m/s²')

    assert 4 == 16 - 12 and 4 - 5 * 4 == -16
    K(FG, 2, p(r'Tangenten till kurvan \(y=x^2-3x\) i punkten där \(x=4\) skär \(y\)-axeln.')
      + p(r'Bestäm \(y\)-koordinaten för skärningspunkten.'),
      [li(r'Tangentens lutning är \(y^{\prime}(4)\)', mt(r'y^{\prime}=2x-3,\qquad y^{\prime}(4)=5')),
       li('Tangeringspunkten', mt(r'y(4)=16-12=4')),
       li(r'Sätt in punkten \((4,\,4)\) i \(y=5x+m\)', mt(r'4=5\cdot4+m\quad\Rightarrow\quad m=-16')),
       li(r'Linjen skär \(y\)-axeln där \(x=0\)', p(r'Skärningspunkten är \((0,\,-16)\).'))],
      r'\(y=-16\)', r'Bestäm lutningen och punkten där \(x=4\). Skriv sedan tangenten som \(y=kx+m\).', -16)

    assert 3 * 4 - 12 == 0 and 8 - 24 == -16
    q = K(FG, 2, p(r'Kurvan \(y=x^3-12x\) har en tangent som är parallell med \(x\)-axeln i en punkt där \(x\gt0\).')
          + p('Bestäm punktens koordinater.'),
          [li(r'Tangenten har lutningen 0: \(y^{\prime}=0\)', al(r'3x^2-12&=0', r'x^2&=4', r'x&=\pm2')),
           li(r'Välj \(x\gt0\) och beräkna \(y\)', mt(r'y=2^3-12\cdot2=8-24=-16'))],
          r'\((2,\,-16)\)', r'Derivera och sätt \(y^{\prime}=0\). Vilken av lösningarna har \(x\gt0\)?', None)
    ordnad(q, [2, -16], ['x', 'y'])

    assert 2 * 2 * 3 + 2 == 14
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax^2+2x\). Grafen har lutningen 14 i punkten där \(x=3\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Derivera med \(a\) som en konstant', mt(r'f^{\prime}(x)=2ax+2')),
       li(r'Lutningen 14 när \(x=3\): \(f^{\prime}(3)=14\)', al(r'6a+2&=14', r'6a&=12', r'a&=2'))],
      r'\(a=2\)', r'Derivera \(f(x)\) och låt \(a\) stå kvar som ett tal. Vad ska \(f^{\prime}(3)\) vara?', 2)

    r28 = r'\(y=2x-1\)'
    K(FG, 2, p(r'Vilken av linjerna är tangent till kurvan \(y=x^2\) i punkten \((1,\,1)\)?'),
      [li(r'Tangentens lutning är \(y^{\prime}(1)\)', mt(r'y^{\prime}=2x,\qquad y^{\prime}(1)=2')),
       li(r'Linjen ska ha lutningen 2 och gå genom \((1,\,1)\)', mt(r'y=2x+m:\quad 1=2\cdot1+m\quad\Rightarrow\quad m=-1'))],
      r'\(y=2x-1\)', r'Tangenten ska ha samma lutning som kurvan, \(y^{\prime}(1)\), och gå genom punkten \((1,\,1)\).', r28,
      alt=[(r'\(y=x\)', r'Linjen går genom \((1,\,1)\) men har lutningen 1. Kurvans lutning där är \(y^{\prime}(1)=2\).'),
           (r'\(y=2x+1\)', r'Lutningen är rätt, men linjen går inte genom \((1,\,1)\): \(2\cdot1+1=3\).'),
           (r28, None),
           (r'\(y=2x\)', r'Lutningen är rätt, men linjen går genom \((1,\,2)\) och inte genom \((1,\,1)\).')],
      formaga=('begrepp',))

    assert 3 - 0.5 * 8 == -1
    K(FT, 2, p(r'En vårdag är temperaturen \(T(t)=4+3t-0{,}25t^2\) °C, där \(t\) är antalet timmar efter kl. 06.')
      + p('Hur många timmar efter kl. 06 sjunker temperaturen med 1 °C per timme?'),
      [li(r'Temperaturen sjunker med 1 °C per timme: \(T^{\prime}(t)=-1\)', mt(r'T^{\prime}(t)=3-0{,}5t')),
       li(r'Lös \(3-0{,}5t=-1\)', al(r'0{,}5t&=4', r't&=8')),
       li('Klockslaget', p('8 timmar efter kl. 06 är klockan 14.'))],
      'Efter 8 timmar (kl. 14).', r'Vilket värde ska \(T^{\prime}(t)\) ha när temperaturen sjunker med 1 °C per timme?', 8)

    assert 40 + 6 * 10 == 100
    K(FT, 2, p(r'Antalet bakterier i en odling är \(N(t)=500+40t+3t^2\), där \(t\) är tiden i timmar.')
      + p('Efter hur många timmar ökar antalet bakterier med 100 per timme?'),
      [li(r'Ökningen per timme är \(N^{\prime}(t)\)', mt(r'N^{\prime}(t)=40+6t')),
       li(r'Lös \(40+6t=100\)', al(r'6t&=60', r't&=10'))],
      'Efter 10 timmar.', r'Ökningen per timme är \(N^{\prime}(t)\). När är den 100?', 10, enhet='h')

    assert -4 * 10 + 40 == 0
    K(FT, 2, p(r'Antalet besökare i en nöjespark \(t\) timmar efter kl. 08 är \(B(t)=-2t^2+40t+100\), där \(0\le t\le12\).')
      + p('Vid vilket klockslag är antalet besökare störst?'),
      [li(r'Störst antal där \(B^{\prime}(t)=0\)', al(r'B^{\prime}(t)&=-4t+40', r'-4t+40&=0', r't&=10')),
       li('Kontrollera att det är ett maximum', p(r'\(B^{\prime}(t)\gt0\) före \(t=10\) och \(B^{\prime}(t)\lt0\) efter, så antalet ökar och sedan minskar.')),
       li('Klockslaget', p('10 timmar efter kl. 08 är klockan 18.'))],
      'Kl. 18.', r'Bestäm var \(B^{\prime}(t)=0\). Hur många timmar efter kl. 08 är det?', 18,
      kg='Svara med klockslaget i hela timmar, till exempel 13.')

    # ================================================================== nivå 3
    assert 3 * 3 + 2 - 18 == -7
    K(FG, 3, p(r'Linjen \(y=6x+k\) tangerar kurvan \(y=x^2+2\).') + p(r'Bestäm \(k\).'),
      [li(r'I tangeringspunkten har kurvan lutningen 6: \(y^{\prime}=6\)', al(r'2x&=6', r'x&=3')),
       li('Tangeringspunkten ligger på kurvan', mt(r'y=3^2+2=11')),
       li(r'Punkten \((3,\,11)\) ligger också på linjen', mt(r'11=6\cdot3+k\quad\Rightarrow\quad k=-7'))],
      r'\(k=-7\)', 'Var på kurvan är lutningen 6? Den punkten måste också ligga på linjen.', -7,
      formaga=('problemlösning',))

    assert 15 + 30 - 45 == 0 and 10 - 30 == -20
    K(FR, 3, p(r'En boll kastas uppåt från ett tak. Efter \(t\) sekunder är bollens höjd över marken \(h(t)=15+10t-5t^2\) meter.')
      + p('Med vilken fart slår bollen i marken?'),
      [li(r'Bollen slår i marken när \(h(t)=0\)', al(r'15+10t-5t^2&=0', r't^2-2t-3&=0')),
       li(PQ, mt(r't=1\pm\sqrt{1+3}=1\pm2')),
       li(r'Bara \(t\gt0\) är möjligt', p(r'Bollen slår i marken när \(t=3\).')),
       li(r'Hastigheten är \(h^{\prime}(t)\)', mt(r'h^{\prime}(t)=10-10t,\qquad h^{\prime}(3)=-20')),
       li('Farten är hastighetens belopp', p('Minustecknet betyder att bollen rör sig nedåt. Farten är 20 m/s.'))],
      '20 m/s', 'Bestäm först när bollen slår i marken. Vilken hastighet har den då?', 20, enhet='m/s',
      formaga=('problemlösning',))

    assert 40 * 10 - 2 * 100 == 200
    K(FT, 3, p('Lisa ska hägna in en rektangulär hage längs en lång vägg. Väggen bildar en sida, och till de tre andra sidorna '
               'har hon 40 m stängsel.')
      + fig(hage()) + p('Hur stor kan hagens area bli som störst?'),
      [li(r'Arean som funktion av \(x\)', mt(r'A(x)=x(40-2x)=40x-2x^2')),
       li(r'Störst area där \(A^{\prime}(x)=0\)', al(r'A^{\prime}(x)&=40-4x', r'40-4x&=0', r'x&=10')),
       li('Kontrollera att det är ett maximum', p(r'\(A^{\prime}(x)\gt0\) för \(x\lt10\) och \(A^{\prime}(x)\lt0\) för \(x\gt10\).')),
       li('Beräkna arean', mt(r'A(10)=10\cdot(40-20)=200'))],
      '200 m²', r'Skriv arean som en funktion av \(x\). Var är derivatan noll?', 200, enhet='m²', formaga=('problemlösning',))

    assert -2 * 1 == -2 and 4 - 1 == 3 and 5 * 2.5 / 2 == 6.25
    K(FG, 3, p(r'Tangenten till kurvan \(y=4-x^2\) i punkten där \(x=1\) bildar en triangel tillsammans med koordinataxlarna.')
      + p('Bestäm triangelns area.'),
      [li('Tangentens lutning och tangeringspunkt', mt(r'y^{\prime}=-2x,\quad y^{\prime}(1)=-2,\quad y(1)=3')),
       li(r'Tangenten genom \((1,\,3)\) med lutningen \(-2\)', mt(r'y=-2x+m:\quad3=-2+m\quad\Rightarrow\quad y=-2x+5')),
       li('Skärning med axlarna', p(r'\(x=0\) ger \(y=5\). \(y=0\) ger \(x=2{,}5\).')),
       li(r'Triangelns area: \(\frac{bh}{2}\)', mt(r'\frac{2{,}5\cdot5}{2}=6{,}25'))],
      'Arean är 6,25 areaenheter.', r'Bestäm tangentens ekvation. Var skär den \(x\)-axeln och \(y\)-axeln?', 6.25,
      formaga=('problemlösning',))

    assert 300 - 4 * 75 == 0
    K(FT, 3, p(r'En biograf tar \(p\) kr per biljett. Intäkten för en föreställning är då \(I(p)=p(300-2p)\) kr.')
      + p('Vilket biljettpris ger störst intäkt?'),
      [li('Multiplicera in', mt(r'I(p)=300p-2p^2')),
       li(r'Störst intäkt där \(I^{\prime}(p)=0\)', al(r'I^{\prime}(p)&=300-4p', r'300-4p&=0', r'p&=75')),
       li('Kontrollera att det är ett maximum', p(r'\(I^{\prime}(p)\) byter tecken från plus till minus vid \(p=75\).'))],
      '75 kr', r'Multiplicera in \(p\) och derivera. Var är derivatan noll?', 75, enhet='kr', formaga=('problemlösning',))

    # ================================================================== nivå 4
    assert (-2) ** 3 - 3 * (-2) + 2 == 0
    K(FG, 4, p(r'Tangenten till kurvan \(y=x^3\) i punkten där \(x=1\) skär kurvan i ytterligare en punkt.')
      + p(r'Bestäm \(x\)-koordinaten för den punkten.'),
      [li(r'Tangenten i \((1,\,1)\)', mt(r'y^{\prime}=3x^2,\quad y^{\prime}(1)=3,\quad y=3x-2')),
       li('Skärning mellan tangenten och kurvan', mt(r'x^3=3x-2\quad\Leftrightarrow\quad x^3-3x+2=0')),
       li(r'Tangenten nuddar i \(x=1\), så \((x-1)^2\) är en faktor', mt(r'x^3-3x+2=(x-1)^2(x+2)')),
       li(r'Kontroll: \((x^2-2x+1)(x+2)\)', mt(r'x^3+2x^2-2x^2-4x+x+2=x^3-3x+2')),
       li('Den andra skärningspunkten', mt(r'x+2=0\quad\Rightarrow\quad x=-2'))],
      r'\(x=-2\)', r'Bestäm tangentens ekvation och sätt den lika med \(x^3\). Du vet redan en lösning.', -2,
      formaga=('problemlösning',))

    assert 2 ** 2 + 4 == 2 * 2 * 2
    K(FG, 4, p(r'Linjen \(y=mx\), där \(m\gt0\), tangerar kurvan \(y=x^2+4\).') + p(r'Bestäm \(m\).'),
      [li(r'Kalla tangeringspunktens \(x\)-koordinat \(a\)', p(r'Där har kurvan höjden \(a^2+4\) och lutningen \(2a\).')),
       li(r'Linjen går genom origo, så lutningen är \(\frac{y}{x}\)', mt(r'2a=\frac{a^2+4}{a}')),
       li(r'Lös ut \(a\)', al(r'2a^2&=a^2+4', r'a^2&=4'), p(r'\(m\gt0\) ger \(a\gt0\), så \(a=2\).')),
       li('Lutningen', mt(r'm=2a=4'))],
      r'\(m=4\)', r'Kalla tangeringspunkten \((a,\,a^2+4)\). Vilken lutning har kurvan där, och vilken har en linje genom origo?', 4,
      formaga=('problemlösning',))

    s43 = lambda t: t ** 3 - 9 * t ** 2 + 24 * t
    assert (s43(2), s43(4), s43(5)) == (20, 16, 20)
    K(FR, 4, p(r'En partikel rör sig fram och tillbaka längs en linje. Efter \(t\) sekunder är läget \(s(t)=t^3-9t^2+24t\) meter.')
      + p('Hur lång sträcka har partikeln gått totalt under de fem första sekunderna?'),
      [li(r'Partikeln vänder där \(s^{\prime}(t)=0\)', mt(r's^{\prime}(t)=3t^2-18t+24=3(t^2-6t+8)'), mt(r't^2-6t+8=0')),
       li(PQ, mt(r't=3\pm\sqrt{9-8}=3\pm1,\qquad t=2\ \text{eller}\ t=4')),
       li('Läget vid start, vändpunkterna och slutet', mt(r's(0)=0,\quad s(2)=20,\quad s(4)=16,\quad s(5)=20')),
       li('Lägg ihop sträckorna i varje riktning', mt(r'20+4+4=28'))],
      '28 m', 'Var vänder partikeln? Räkna sträckan fram och tillbaka var för sig.', 28, enhet='m',
      formaga=('problemlösning',))

    A44 = lambda x: 2 * x * (12 - x * x)
    assert A44(2) == 32 and A44(1.99) < 32 and A44(2.01) < 32
    K(FT, 4, p(r'En rektangel har två hörn på \(x\)-axeln och två hörn på parabeln \(y=12-x^2\). Rektangeln ligger '
               r'symmetriskt kring \(y\)-axeln.')
      + fig(graf(-4, 4, -1, 13, [(lambda x: 12 - x * x, BLA, None)], 'Parabeln y = 12 minus x i kvadrat och en rektangel '
                 'under den med två hörn på x-axeln och två hörn på parabeln', rut=False, xn=(), yn=(),
                 linjer=[(-1.5, 0, -1.5, 9.75, ORA, None), (1.5, 0, 1.5, 9.75, ORA, None), (-1.5, 9.75, 1.5, 9.75, ORA, None)],
                 pkt=[(1.5, 9.75, '(x, 12 − x²)', 10, -4, 'start')]))
      + p('Hur stor area kan rektangeln få som störst?'),
      [li(r'Rektangeln har bredden \(2x\) och höjden \(12-x^2\)', mt(r'A(x)=2x(12-x^2)=24x-2x^3,\qquad x\gt0')),
       li(r'Störst area där \(A^{\prime}(x)=0\)', al(r'A^{\prime}(x)&=24-6x^2', r'x^2&=4', r'x&=2')),
       li('Kontrollera att det är ett maximum', p(r'\(A^{\prime}(x)\gt0\) för \(0\lt x\lt2\) och \(A^{\prime}(x)\lt0\) för \(x\gt2\).')),
       li('Beräkna arean', mt(r'A(2)=4\cdot(12-4)=32'))],
      'Arean är 32 areaenheter.', r'Uttryck bredden och höjden med hörnets \(x\)-koordinat. Var är \(A^{\prime}(x)=0\)?', 32,
      formaga=('problemlösning',))

    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
