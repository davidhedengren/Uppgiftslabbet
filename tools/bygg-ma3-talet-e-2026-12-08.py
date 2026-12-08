"""Påfyllnad Ma3c/Ma3b talet_e (8 december 2026), omgång 17 i den löpande Ma3c-påfyllnaden.

Området hade 48 kort: bara 3 på nivå 1, och nivå 2 var nästan bara mallen ”Bestäm f′(0) då f(x) = C · e^(kx)”.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): derivera e^(kx) med olika
koefficienter och tecken, potenslagar och kvadreringsregeln före derivering, lösa eˣ = 3 i en graf, vilken linje som
är tangent till eˣ, lutning där grafen skär y-axeln, tangentens ekvation, bakterier, läkemedel, en dryck som svalnar,
ett kärl som fylls, tangent som skär x-axeln, produkten av lutningarna för eˣ och e^(−x), linjen y = kx som tangerar
eˣ, två bakteriekulturer och tangent med given skärning med y-axeln.

  Derivera e^kx 12    Tangenter och lutning för e^kx 10    Talet e i grafer och modeller 10

Kurs 1b och 1c. Räknare bara där svaret är ett närmevärde. Alla svar räknas om här.
Logg: agent/MA3_TALET_E_2026-12-08.md.

  python tools/bygg-ma3-talet-e-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, tt, ORA, BLA, GRON, ROD, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 talet_e 2026-12-08'
OMR = 'talet_e'
KURS = ['1b', '1c']
FD, FT, FG = 'Derivera e^kx', 'Tangenter och lutning för e^kx', 'Talet e i grafer och modeller'
DEKX = r'Derivatan av \(e^{kx}\): \(D(e^{kx})=ke^{kx}\)'
DEX = r'Derivatan av \(e^x\): \(D(e^x)=e^x\)'
TANG = r'Tangentens ekvation: \(y-f(a)=f^{\prime}(a)(x-a)\)'
E = math.e
EXP, LN = math.exp, math.log


def utr(q, svar, kg=None):
    return PF.uttryck(q, svar, kg)


def fig(s):
    return f'<span class="fig">{s}</span>'


def diagram(x0, x1, y0, y1, kurvor, xt, yt, xn, yn, label, linjer=(), texter=(), pkt=(), W=380, H_=300):
    """Graf med flera kurvor [(f, färg)], streckade linjer, etiketter (x, y, text, färg, anchor) och punkter."""
    P = H.Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xt, yt=yt, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2.2, dash)
    for f, col in kurvor:
        P.kurva(f, color=col)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xn:
        P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yn:
        P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, s, col, anc) in texter:
        P.ut.append(tt(P.X(x), P.Y(y), s, 14, anc, col, bold=True, halo=True))
    for (x, y) in pkt:
        P.punkt(x, y)
    return P.svg(label)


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
    utr(K(FD, 1, p(r'Derivera \(f(x)=e^{4x}\).'),
          [li(DEKX, mt(r'f^{\prime}(x)=4e^{4x}')),
           li(r'Här är \(k=4\)', p('Faktorn 4 från exponenten hamnar framför. Exponenten står kvar som den är.'))],
          r'\(f^{\prime}(x)=4e^{4x}\)', 'Vilket tal står framför x i exponenten?', '4e^(4x)'), '4e^(4x)')

    utr(K(FD, 1, p(r'Derivera \(g(x)=e^x+x^3\).'),
          [li(DEX, mt(r'D(e^x)=e^x')),
           li(r'Potensregeln: \(D(x^n)=nx^{n-1}\)', mt(r'D(x^3)=3x^2')),
           li('Derivera term för term', mt(r'g^{\prime}(x)=e^x+3x^2'))],
          r'\(g^{\prime}(x)=e^x+3x^2\)', 'Derivera de två termerna var för sig.', 'e^x+3x^2'), 'e^x+3x^2')

    utr(K(FD, 1, p(r'Derivera \(h(x)=2e^{-3x}\).'),
          [li(DEKX + r' med \(k=-3\)', mt(r'D(e^{-3x})=-3e^{-3x}')),
           li('Faktorn 2 följer med', mt(r'h^{\prime}(x)=2\cdot(-3)e^{-3x}=-6e^{-3x}'))],
          r'\(h^{\prime}(x)=-6e^{-3x}\)', 'Tänk på minustecknet i exponenten.', '-6e^(-3x)'), '-6e^(-3x)')

    r4 = r'\(5e^{5x}\)'
    K(FD, 1, p(r'Vilken är derivatan av \(f(x)=e^{5x}\)?'),
      [li(DEKX, mt(r'f^{\prime}(x)=5e^{5x}')),
       li('Exponenten ändras inte', p(r'Bara faktorn 5 tillkommer. Potensregeln gäller inte, eftersom \(x\) står i exponenten.'))],
      r4, 'Vilken faktor tillkommer när exponenten är 5x?', r4,
      alt=[(r'\(e^{5x}\)', r'Faktorn 5 från exponenten saknas. Bara \(e^x\) är sin egen derivata.'),
           (r'\(5xe^{5x-1}\)', r'Potensregeln gäller för \(x^n\), inte när \(x\) står i exponenten.'),
           (r4, None),
           (r'\(5e^x\)', 'Exponenten ska stå kvar som 5x.')])

    K(FT, 1, p(r'Bestäm lutningen för grafen till \(y=e^{-2x}\) i den punkt där grafen skär \(y\)-axeln.'),
      [li(r'Grafen skär \(y\)-axeln där \(x=0\)', p(r'Lutningen är derivatans värde för \(x=0\).')),
       li(DEKX, mt(r'y^{\prime}=-2e^{-2x}')),
       li(r'Sätt in \(x=0\) och använd \(e^0=1\)', mt(r'y^{\prime}(0)=-2\cdot1=-2'))],
      r'\(-2\)', r'Vilket värde har \(x\) där grafen skär \(y\)-axeln?', -2)

    K(FG, 1, p(r'Grafen visar \(y=e^x\) och den räta linjen \(y=3\).')
           + fig(diagram(-1, 2, 0, 7, [(EXP, BLA)], [-1 + 0.25 * i for i in range(13)], range(0, 8), (-1, 1, 2), range(1, 8),
                         'Grafen till y = e upphöjt till x för x mellan −1 och 2 och linjen y = 3. Rutnätet har steget 0,25 i x-led.',
                         linjer=((-1, 3, 2, 3, ORA, '7 5'),), texter=((1.95, 3.35, 'y = 3', ORA, 'end'),)))
           + p(r'Använd grafen för att lösa ekvationen \(e^x=3\).'),
           [li(r'Lösningen är \(x\)-värdet där \(y=e^x\) skär linjen \(y=3\)', p('Kurvan och linjen skär varandra strax till höger om 1.')),
            li(r'Avläsning: \(x\approx1{,}1\)', p(r'Kontroll med räknare: \(e^{1{,}1}\approx3{,}0\). Exakt är \(x=\ln3\approx1{,}10\).'))],
           r'\(x\approx1{,}1\)', 'Var skär kurvan den streckade linjen?', 1.1, tol=0.1, kg='Svara med en decimal.',
           formaga=('begrepp', 'procedur'))

    utr(K(FG, 1, p(r'Antalet bakterier i en odling är \(N(t)=400e^{0{,}2t}\), där \(t\) är tiden i timmar.')
          + p(r'Bestäm \(N^{\prime}(t)\).'),
          [li(DEKX + r' med \(k=0{,}2\)', mt(r'N^{\prime}(t)=400\cdot0{,}2e^{0{,}2t}=80e^{0{,}2t}')),
           li(r'Vad \(N^{\prime}(t)\) betyder', p('Derivatan anger hur många bakterier per timme som antalet ökar med vid tiden t.'))],
          r'\(N^{\prime}(t)=80e^{0{,}2t}\)', 'Multiplicera 400 med talet framför t i exponenten.', '80e^(0.2t)'), '80e^(0.2t)')

    utr(K(FD, 1, p(r'Derivera \(f(x)=6e^{0{,}5x}\).'),
          [li(DEKX + r' med \(k=0{,}5\)', mt(r'f^{\prime}(x)=6\cdot0{,}5e^{0{,}5x}=3e^{0{,}5x}'))],
          r'\(f^{\prime}(x)=3e^{0{,}5x}\)', 'Talet framför x i exponenten blir en faktor. Vad blir 6 gånger 0,5?', '3e^(0.5x)'), '3e^(0.5x)')

    r9 = r'\(f\) är avtagande för alla \(x\)'
    K(FG, 1, p(r'För funktionen \(f\) gäller att \(f(x)=e^{-x}\).') + p('Vilket påstående stämmer?'),
      [li(DEKX + r' med \(k=-1\)', mt(r'f^{\prime}(x)=-e^{-x}')),
       li(r'\(e^{-x}\gt0\) för alla \(x\)', p(r'Därför är \(f^{\prime}(x)\lt0\) för alla \(x\), och \(f\) är avtagande överallt.'))],
      r9, 'Vilket tecken har derivatan?', r9,
      alt=[(r'\(f\) är växande för alla \(x\)', r'Derivatan är \(-e^{-x}\), som alltid är negativ.'),
           (r'\(f^{\prime}(0)=1\)', r'\(f^{\prime}(0)=-e^{0}=-1\). Minustecknet från exponenten följer med.'),
           (r9, None),
           (r'\(f\) har en minimipunkt där \(x=0\)', r'Derivatan blir aldrig 0, så grafen har ingen vändpunkt.')],
      formaga=('begrepp',))

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=e^x+5\).') + p(r'Bestäm \(f(x)-f^{\prime}(x)\).'),
      [li(DEX + r' och konstanten 5 har derivatan 0', mt(r'f^{\prime}(x)=e^x')),
       li('Subtrahera', mt(r'f(x)-f^{\prime}(x)=e^x+5-e^x=5'))],
      '5', 'Vad händer med konstanten 5 när du deriverar?', 5, formaga=('begrepp', 'procedur'))

    K(FT, 1, p(r'Bestäm lutningen för tangenten till kurvan \(y=3e^x\) i punkten \((0,\,3)\).'),
      [li(DEX + r', och faktorn 3 följer med', mt(r'y^{\prime}=3e^x')),
       li(r'Sätt in \(x=0\)', mt(r'y^{\prime}(0)=3e^0=3'))],
      '3', r'Derivera och sätt in \(x=0\). Vad är \(e^0\)?', 3)

    K(FG, 1, p(r'En nykokt dryck har temperaturen \(T(t)=20+70e^{-0{,}05t}\) °C efter \(t\) minuter.')
      + p('Vilken temperatur har drycken från början?'),
      [li(r'Från början är \(t=0\)', mt(r'T(0)=20+70e^{0}')),
       li(r'\(e^0=1\)', mt(r'T(0)=20+70=90'))],
      '90 °C', r'Sätt in \(t=0\). Vad är \(e^0\)?', 90, enhet='°C')

    # ================================================================== nivå 2
    K(FT, 2, p(r'Bestäm lutningen för grafen till \(y=e^x\) i den punkt där \(x=\ln5\).'),
      [li(DEX, mt(r'y^{\prime}=e^x')),
       li(r'Definitionen av \(\ln\): \(e^{\ln5}=5\)', mt(r'y^{\prime}(\ln5)=e^{\ln5}=5'))],
      '5', r'Derivera och sätt in \(x=\ln5\). Vad betyder \(\ln5\)?', 5, formaga=('begrepp', 'procedur'))

    utr(K(FD, 2, p(r'Derivera \(f(x)=e^x-e^{-x}\).'),
          [li(DEKX, al(r'D(e^x)=e^x', r'D(e^{-x})=-e^{-x}')),
           li('Två minustecken blir plus', mt(r'f^{\prime}(x)=e^x-(-e^{-x})=e^x+e^{-x}'))],
          r'\(f^{\prime}(x)=e^x+e^{-x}\)', r'Derivera \(e^{-x}\) först. Vilket tecken får den?', 'e^x+e^(-x)'), 'e^x+e^(-x)')

    utr(K(FT, 2, p(r'Bestäm tangentens ekvation till kurvan \(y=e^{2x}\) i punkten där \(x=0\).'),
          [li('Tangeringspunkten', mt(r'y(0)=e^0=1')),
           li(DEKX, al(r'y^{\prime}=2e^{2x}', r'y^{\prime}(0)=2')),
           li(r'Räta linjens ekvation: \(y=kx+m\)', p(r'Lutningen är \(k=2\), och linjen skär \(y\)-axeln i \((0,\,1)\), så \(m=1\).')),
           li('Tangentens ekvation', mt(r'y=2x+1'))],
          r'\(y=2x+1\)', 'Du behöver punkten (0, y(0)) och lutningen i den punkten.', 'y=2x+1'), 'y=2x+1')

    v15 = 60 * EXP(1.5)
    K(FG, 2, p(r'Antalet bakterier i en odling är \(N(t)=200e^{0{,}3t}\), där \(t\) är tiden i timmar.')
      + p('Hur snabbt ökar antalet bakterier efter 5 timmar?'),
      [li(DEKX, mt(r'N^{\prime}(t)=200\cdot0{,}3e^{0{,}3t}=60e^{0{,}3t}')),
       li(r'Sätt in \(t=5\)', mt(r'N^{\prime}(5)=60e^{1{,}5}\approx269')),
       li('Tolkning', p('Efter 5 timmar ökar antalet med cirka 269 bakterier per timme.'))],
      'Cirka 269 bakterier per timme', 'Ökningstakten är derivatan. Derivera och sätt in t = 5.', round(v15), mr=True,
      enhet='bakterier/h', kg='Svara med ett heltal.')

    utr(K(FD, 2, p(r'Derivera \(f(x)=(e^x+1)^2\).'),
          [li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'f(x)=(e^x)^2+2e^x+1=e^{2x}+2e^x+1')),
           li(DEKX, mt(r'f^{\prime}(x)=2e^{2x}+2e^x'))],
          r'\(f^{\prime}(x)=2e^{2x}+2e^x\)', 'Utveckla parentesen först. Vad är (eˣ)²?', '2e^(2x)+2e^x'), '2e^(2x)+2e^x')

    utr(K(FD, 2, p(r'Derivera \(f(x)=\dfrac{e^{3x}}{e^x}\).'),
          [li(r'Potenslagen \(\dfrac{a^m}{a^n}=a^{m-n}\)', mt(r'f(x)=e^{3x-x}=e^{2x}')),
           li(DEKX, mt(r'f^{\prime}(x)=2e^{2x}'))],
          r'\(f^{\prime}(x)=2e^{2x}\)', 'Förenkla kvoten med en potenslag innan du deriverar.', '2e^(2x)'), '2e^(2x)')

    K(FT, 2, p(r'I vilken punkt har grafen till \(y=e^{2x}\) lutningen \(2e\)? Ange \(x\)-koordinaten.'),
      [li(DEKX, mt(r'y^{\prime}=2e^{2x}')),
       li(r'Sätt \(2e^{2x}=2e\) och dividera med 2', mt(r'e^{2x}=e^1')),
       li('Samma bas, så exponenterna är lika', mt(r'2x=1\quad\Rightarrow\quad x=0{,}5'))],
      r'\(x=0{,}5\)', 'Skriv 2e som 2e¹. Vilka exponenter ska vara lika?', 0.5, formaga=('procedur', 'begrepp'))

    v20 = -16 * EXP(-0.6)
    K(FG, 2, p(r'Mängden läkemedel i en patients blod är \(M(t)=80e^{-0{,}2t}\) mg efter \(t\) timmar.')
      + p(r'Bestäm \(M^{\prime}(3)\).'),
      [li(DEKX, mt(r'M^{\prime}(t)=80\cdot(-0{,}2)e^{-0{,}2t}=-16e^{-0{,}2t}')),
       li(r'Sätt in \(t=3\)', mt(r'M^{\prime}(3)=-16e^{-0{,}6}\approx-8{,}78')),
       li('Tolkning', p('Efter 3 timmar minskar mängden läkemedel med cirka 8,8 mg per timme.'))],
      r'\(M^{\prime}(3)\approx-8{,}78\) mg/h', 'Derivera och sätt in t = 3. Vilket tecken bör svaret få?', round(v20, 2), tol=0.005,
      mr=True, enhet='mg/h', kg='Svara med två decimaler.')

    r21 = r'\(k=-3\)'
    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f(x)=e^{kx}\) och \(f^{\prime}(0)=-3\).') + p('Vilket påstående stämmer?'),
      [li(DEKX, mt(r'f^{\prime}(0)=ke^{0}=k')),
       li(r'\(f^{\prime}(0)=-3\)', p(r'Därför är \(k=-3\), och \(f\) är avtagande eftersom \(-3e^{-3x}\lt0\).'))],
      r21, r'Derivera och sätt in \(x=0\). Vad blir kvar?', r21,
      alt=[(r'\(k=3\)', r'\(f^{\prime}(0)=k\), så tecknet måste vara detsamma som för \(-3\).'),
           (r'\(f(0)=-3\)', r'\(f(0)=e^0=1\). Det är derivatan som är \(-3\).'),
           (r21, None),
           (r'\(f\) är växande', r'Derivatan är negativ, så \(f\) är avtagande.')],
      formaga=('begrepp',))

    utr(K(FD, 2, p(r'Derivera \(f(x)=e^{x+2}\).'),
          [li(r'Potenslagen \(a^{m+n}=a^m\cdot a^n\)', mt(r'f(x)=e^2\cdot e^x')),
           li(r'\(e^2\) är en konstant faktor', mt(r'f^{\prime}(x)=e^2\cdot e^x=e^{x+2}')),
           li('Funktionen är sin egen derivata', p(r'Precis som för \(e^x\).'))],
          r'\(f^{\prime}(x)=e^{x+2}\)', 'Skriv om med en potenslag så att eˣ står för sig.', 'e^(x+2)'), 'e^(x+2)')

    r23 = 'Linje B'
    q23 = K(FG, 2, p(r'Figuren visar grafen till \(y=e^x\) och tre räta linjer A, B och C genom punkten \((0,\,1)\).')
            + fig(diagram(-2, 2, -1, 6, [(EXP, BLA)], range(-2, 3), range(-1, 7), (-2, -1, 1, 2), range(1, 7),
                          'Grafen till y = e upphöjt till x och tre linjer genom (0, 1): A med lutningen 0,5, B med lutningen 1 och C med lutningen 2.',
                          linjer=((-2, 0, 2, 2, GRON, None), (-2, -1, 2, 3, ROD, None), (-1, -1, 2, 5, ORA, None)),
                          texter=((1.9, 1.45, 'A', GRON, 'end'), (1.95, 2.45, 'B', ROD, 'end'), (1.6, 4.65, 'C', ORA, 'end')),
                          pkt=((0, 1),), W=380, H_=320))
            + p(r'Vilken av linjerna är tangent till \(y=e^x\) i punkten \((0,\,1)\)?'),
            [li(DEX, mt(r'y^{\prime}(0)=e^0=1')),
             li('Läs av linjernas lutning', p('A ökar 1 enhet på 2 steg, B ökar 1 enhet per steg och C ökar 2 enheter per steg.')),
             li('Tangenten har lutningen 1', p('Linje B har lutningen 1 och går genom (0, 1), så den är tangent.'))],
            r23, r'Vilken lutning har \(y=e^x\) där \(x=0\)?', r23,
            alt=[('Linje A', 'A har lutningen 0,5. Kurvan är brantare än så i (0, 1).'),
                 ('Linje C', 'C har lutningen 2, men kurvans lutning i (0, 1) är 1.'),
                 (r23, None),
                 ('Ingen av linjerna', 'En av linjerna har lutningen 1, som är samma som kurvans lutning i (0, 1).')],
            formaga=('begrepp',))

    # ================================================================== nivå 3
    K(FT, 3, p(r'Tangenten till kurvan \(y=e^x\) i punkten där \(x=2\) skär \(x\)-axeln.') + p(r'Bestäm \(x\)-koordinaten för skärningspunkten.'),
      [li(r'Tangeringspunkt och lutning: \(y(2)=y^{\prime}(2)=e^2\)', p(r'För \(e^x\) är funktionsvärdet och lutningen lika.')),
       li(TANG, mt(r'y-e^2=e^2(x-2)')),
       li(r'Sätt \(y=0\) och dividera med \(e^2\)', al(r'-e^2=e^2(x-2)', r'-1=x-2', r'x=1'))],
      r'\(x=1\)', 'Skriv tangentens ekvation och sätt y = 0.', 1, formaga=('problemlösning', 'procedur'))

    K(FG, 3, p(r'Antalet bakterier i en odling är \(N(t)=500e^{0{,}4t}\), där \(t\) är tiden i timmar.')
      + p('Hur många bakterier finns det när antalet ökar med 1 000 bakterier per timme?'),
      [li(DEKX, mt(r'N^{\prime}(t)=500\cdot0{,}4e^{0{,}4t}=0{,}4\cdot N(t)')),
       li('Ökningstakten är 1 000 per timme', mt(r'0{,}4\cdot N(t)=1000')),
       li(r'Lös ut \(N(t)\)', mt(r'N(t)=\frac{1000}{0{,}4}=2500'))],
      '2 500 bakterier', 'Jämför uttrycket för N′(t) med N(t). Du behöver inte bestämma t.', 2500,
      formaga=('problemlösning', 'modellering'))

    utr(K(FD, 3, p(r'Grafen till \(f(x)=e^{2x}-18x\) har en horisontell tangent i en punkt.') + p(r'Bestäm punktens \(x\)-koordinat exakt.'),
          [li(DEKX, mt(r'f^{\prime}(x)=2e^{2x}-18')),
           li(r'Horisontell tangent: \(f^{\prime}(x)=0\)', al(r'2e^{2x}=18', r'e^{2x}=9')),
           li(r'Logaritmera: \(2x=\ln9\)', mt(r'x=\frac{\ln9}{2}=\frac{2\ln3}{2}=\ln3'))],
          r'\(x=\ln3\)', 'En horisontell tangent har lutningen 0.', 'ln(3)'), 'ln(3)')

    K(FT, 3, p(r'I punkterna där \(x=a\) dras tangenter till graferna \(y=e^x\) och \(y=e^{-x}\).')
      + p('Bestäm produkten av tangenternas lutningar.'),
      [li(DEKX, al(r'D(e^x)=e^x', r'D(e^{-x})=-e^{-x}')),
       li(r'Lutningarna där \(x=a\)', al(r'k_1=e^a', r'k_2=-e^{-a}')),
       li(r'Potenslagen: \(e^a\cdot e^{-a}=e^0=1\)', mt(r'k_1\cdot k_2=-e^a\cdot e^{-a}=-1')),
       li('Tolkning', p(r'Produkten är \(-1\) för alla \(a\), så tangenterna är alltid vinkelräta mot varandra.'))],
      r'\(-1\)', r'Skriv båda lutningarna med \(a\) och multiplicera.', -1, formaga=('problemlösning', 'resonemang'))

    K(FG, 3, p(r'Ett kärl fylls med vatten. Efter \(t\) minuter innehåller det \(V(t)=60(1-e^{-0{,}5t})\) liter.')
      + p('Hur snabbt ökar volymen när kärlet innehåller 45 liter?'),
      [li('Skriv om och derivera', al(r'V(t)=60-60e^{-0{,}5t}', r'V^{\prime}(t)=-60\cdot(-0{,}5)e^{-0{,}5t}=30e^{-0{,}5t}')),
       li(r'Volymen är 45 liter', al(r'60-60e^{-0{,}5t}=45', r'e^{-0{,}5t}=\frac{15}{60}=0{,}25')),
       li(r'Sätt in \(e^{-0{,}5t}=0{,}25\) i derivatan', mt(r'V^{\prime}(t)=30\cdot0{,}25=7{,}5'))],
      r'\(7{,}5\) liter/min', 'Du behöver inte bestämma t. Vad är e^(−0,5t) när volymen är 45 liter?', 7.5, enhet='liter/min',
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    utr(K(FT, 4, p(r'Linjen \(y=kx\) är tangent till kurvan \(y=e^x\).') + p(r'Bestäm \(k\).'),
          [li(r'Tangeringspunkten \((a,\,e^a)\)', p(r'I punkten har kurvan lutningen \(e^a\), som måste vara lika med \(k\).')),
           li(r'Punkten ligger också på linjen \(y=kx\)', mt(r'e^a=k\cdot a=e^a\cdot a')),
           li(r'Dividera med \(e^a\gt0\)', mt(r'a=1')),
           li(r'Lutningen i \(x=1\)', mt(r'k=e^1=e'))],
          r'\(k=e\)', r'Kalla tangeringspunkten \((a,\,e^a)\). Vilka två villkor måste gälla där?', 'e',
          formaga=('problemlösning', 'resonemang')), 'e')

    q30 = K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=ae^{2x}+be^x\), där \(a\) och \(b\) är konstanter.')
            + p(r'Det gäller att \(f(0)=1\) och \(f^{\prime}(0)=5\). Bestäm \(a\) och \(b\).'),
            [li(r'Sätt in \(x=0\) i \(f(x)\)', mt(r'f(0)=a+b=1')),
             li(DEKX, al(r'f^{\prime}(x)=2ae^{2x}+be^x', r'f^{\prime}(0)=2a+b=5')),
             li('Subtrahera den första ekvationen från den andra', al(r'a=4', r'b=1-4=-3')),
             li(r'Prövning: \(f^{\prime}(0)=2\cdot4-3=5\)', p('Det stämmer.'))],
            r'\(a=4\) och \(b=-3\)', 'Ställ upp en ekvation för f(0) och en för f′(0).', [4, -3], tol=0,
            formaga=('problemlösning', 'procedur'))
    PF.ordnad(q30, [4, -3], ['a', 'b'])

    v31 = 5 * LN(4 / 3)
    K(FG, 4, p(r'Två bakteriekulturer växer enligt \(A(t)=100e^{0{,}3t}\) och \(B(t)=400e^{0{,}1t}\), där \(t\) är tiden i timmar.')
      + p('Efter hur lång tid växer de två kulturerna lika snabbt?'),
      [li(DEKX, al(r'A^{\prime}(t)=30e^{0{,}3t}', r'B^{\prime}(t)=40e^{0{,}1t}')),
       li('Sätt derivatorna lika', al(r'30e^{0{,}3t}=40e^{0{,}1t}', r'e^{0{,}2t}=\frac43')),
       li(r'Logaritmera: \(0{,}2t=\ln\frac43\)', mt(r't=5\ln\frac43\approx1{,}44')),
       li('Tolkning', p('Efter cirka 1,44 timmar ökar båda kulturerna lika många bakterier per timme, fast B fortfarande är större.'))],
      r'Efter cirka \(1{,}44\) timmar', 'Det är ökningstakterna, det vill säga derivatorna, som ska vara lika.', round(v31, 2), tol=0.005,
      mr=True, enhet='h', kg='Svara med två decimaler.', formaga=('problemlösning', 'modellering'))

    K(FT, 4, p(r'Tangenten till kurvan \(y=e^x\) i punkten där \(x=a\) skär \(y\)-axeln i \((0,\,-e^2)\).') + p(r'Bestäm \(a\).'),
      [li(TANG, mt(r'y=e^a+e^a(x-a)')),
       li(r'Sätt \(x=0\)', mt(r'y=e^a(1-a)')),
       li(r'Skärningen är \(-e^2\)', mt(r'e^a(1-a)=-e^2')),
       li(r'Pröva \(a=2\)', mt(r'e^2(1-2)=-e^2')),
       li('Bara en lösning', p(r'För \(a\gt0\) minskar \(e^a(1-a)\) hela tiden, och för \(a\le0\) är uttrycket positivt. Därför är \(a=2\) den enda lösningen.'))],
      r'\(a=2\)', 'Skriv tangentens ekvation med a och sätt x = 0. Jämför sedan med −e².', 2,
      formaga=('problemlösning', 'resonemang'))

    assert round(v15) == 269 and abs(v20 + 8.781) < 1e-3 and abs(v31 - 1.4384) < 1e-4
    assert abs(2 * EXP(2 * LN(3)) - 18) < 1e-9 and abs(EXP(2) * (1 - 2) + EXP(2)) < 1e-12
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
