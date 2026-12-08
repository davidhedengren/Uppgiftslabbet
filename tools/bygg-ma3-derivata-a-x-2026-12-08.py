"""Påfyllnad Ma3c/Ma3b derivata_a_x (8 december 2026), omgång 15 i den löpande Ma3c-påfyllnaden.

Området hade 39 kort: 6 på nivå 1 (nästan bara ”Derivera c · aˣ”) och 1 på nivå 4, och många kort på nivå 2 var samma
mall ”Skriv om … på formen e^(kx). Bestäm k.”. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5,
nivå 4: 4): derivera aˣ och c · aˣ, f′(0) exakt, vilken bas som ger aˣ som derivata, skriva om mellan aˣ och e^(kx),
tillväxthastighet i bakterier och tavlans värde, hitta felet, potenslagar före derivering, tangent i en graf,
lutning 1, samma derivata, halveringstid, tangent genom origo och jämförelse av två räntemodeller.

  Skriva a^x med basen e 9    Derivera a^x 23

Kurs 1b och 1c. Räknare bara där svaret är ett närmevärde. Alla svar räknas om här.
Logg: agent/MA3_DERIVATA_A_X_2026-12-08.md.

  python tools/bygg-ma3-derivata-a-x-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, ORA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivata_a_x 2026-12-08'
OMR = 'derivata_a_x'
KURS = ['1b', '1c']
FS, FD = 'Skriva a^x med basen e', 'Derivera a^x'
DAX = r'Derivatan av en exponentialfunktion: \(D(a^x)=a^x\ln a\)'
DCAX = r'Derivatan av \(C\cdot a^x\): \(D(C\cdot a^x)=C\cdot a^x\ln a\)'
BASE = r'Basbyte: \(a=e^{\ln a}\), så \(a^x=e^{x\ln a}\)'
LN = math.log


def r(v, d):
    return round(v + 0.0, d)


def utr(q, svar, kg=None):
    return PF.uttryck(q, svar, kg)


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
    utr(K(FD, 1, p(r'Derivera \(f(x)=6^x\).'),
          [li(DAX, mt(r'f^{\prime}(x)=6^x\ln6')),
           li(r'\(\ln6\) är en konstant', p(r'Derivatan är funktionen själv gånger talet \(\ln6\approx1{,}79\).'))],
          r'\(f^{\prime}(x)=6^x\ln6\)', 'Vilken regel gäller när x står i exponenten?', '6^x*ln(6)'), '6^x*ln(6)')

    utr(K(FD, 1, p(r'Derivera \(g(x)=7\cdot4^x\).'),
          [li(DCAX, mt(r'g^{\prime}(x)=7\cdot4^x\ln4')),
           li('Konstanten 7 står kvar som faktor', p(r'En konstant faktor följer med vid deriveringen.'))],
          r'\(g^{\prime}(x)=7\cdot4^x\ln4\)', 'Derivera 4ˣ och behåll faktorn 7.', '7*4^x*ln(4)'), '7*4^x*ln(4)')

    r3 = r'\(5^x\ln5\)'
    K(FD, 1, p(r'Vilken är derivatan av \(f(x)=5^x\)?'),
      [li(DAX, mt(r'f^{\prime}(x)=5^x\ln5')),
       li('Potensregeln gäller inte här', p(r'I \(x^5\) är x basen, men i \(5^x\) står x i exponenten.'))],
      r3, 'Står x i basen eller i exponenten?', r3, formaga=('begrepp', 'procedur'),
      alt=[(r'\(x\cdot5^{x-1}\)', 'Det är potensregeln, som gäller när x är basen, till exempel x⁵.'),
           (r'\(5^x\)', 'Bara eˣ har sig själv som derivata. För basen 5 tillkommer faktorn ln 5.'), (r3, None),
           (r'\(\dfrac{5^x}{\ln5}\)', 'Man multiplicerar med ln 5, man dividerar inte.')])

    utr(K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=8^x\).') + p(r'Bestäm \(f^{\prime}(0)\) exakt.'),
          [li(DAX, mt(r'f^{\prime}(x)=8^x\ln8')),
           li(r'Sätt in \(x=0\) och använd \(8^0=1\)', mt(r'f^{\prime}(0)=1\cdot\ln8=\ln8'))],
          r'\(f^{\prime}(0)=\ln8\)', 'Derivera och sätt in x = 0. Vad är 8⁰?', 'ln(8)'), 'ln(8)')

    utr(K(FS, 1, p(r'Skriv \(10^x\) som en potens med basen \(e\).'),
          [li(r'\(10=e^{\ln10}\) eftersom \(\ln10\) är det tal som \(e\) ska upphöjas till för att ge 10', mt(r'10^x=\left(e^{\ln10}\right)^x')),
           li(r'Potenslagen \((a^b)^c=a^{bc}\)', mt(r'10^x=e^{x\ln10}'))],
          r'\(10^x=e^{x\ln10}\)', 'Skriv först talet 10 som en potens av e.', 'e^(x*ln(10))'), 'e^(x*ln(10))')

    K(FS, 1, p(r'Funktionen \(f(x)=e^{x\ln2}\) kan skrivas \(f(x)=a^x\).') + p(r'Bestäm \(a\).'),
      [li(r'Potenslagen baklänges: \(e^{x\ln2}=\left(e^{\ln2}\right)^x\)', mt(r'e^{\ln2}=2')),
       li(r'Basen blir 2', mt(r'f(x)=2^x\quad\Rightarrow\quad a=2'))],
      r'\(a=2\)', 'Vilket tal är e upphöjt till ln 2?', 2, tol=0)

    utr(K(FS, 1, p(r'Skriv \(f(x)=4e^{x\ln3}\) på formen \(f(x)=C\cdot a^x\).'),
          [li(r'Potenslagen baklänges: \(e^{x\ln3}=\left(e^{\ln3}\right)^x\)', mt(r'e^{\ln3}=3\quad\Rightarrow\quad e^{x\ln3}=3^x')),
           li('Faktorn 4 står kvar', mt(r'f(x)=4\cdot3^x'))],
          r'\(f(x)=4\cdot3^x\)', 'Vad är e upphöjt till ln 3?', '4*3^x'), '4*3^x')

    v8 = 8 * LN(2)
    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=2^x\).') + p(r'Beräkna \(f^{\prime}(3)\).'),
      [li(DAX, mt(r'f^{\prime}(x)=2^x\ln2')),
       li(r'Sätt in \(x=3\)', mt(r'f^{\prime}(3)=2^3\ln2=8\ln2\approx5{,}55'))],
      r'\(f^{\prime}(3)=8\ln2\approx5{,}55\)', 'Derivera först. Sätt sedan in x = 3.', r(v8, 2), tol=0.005, mr=True,
      kg='Svara med två decimaler.')

    r9 = r'\(a=e\)'
    K(FD, 1, p(r'För vilken bas \(a\) är derivatan av \(a^x\) lika med \(a^x\)?'),
      [li(DAX, p(r'Derivatan är \(a^x\) bara om faktorn \(\ln a\) är 1.')),
       li(r'\(\ln a=1\) ger \(a=e\)', mt(r'D(e^x)=e^x\ln e=e^x'))],
      r9, 'När är ln a lika med 1?', r9, formaga=('begrepp',),
      alt=[(r'\(a=1\)', '1ˣ = 1 är konstant och har derivatan 0.'), (r'\(a=2\)', 'Derivatan av 2ˣ är 2ˣ · ln 2, och ln 2 ≈ 0,69.'),
           (r9, None), (r'\(a=10\)', 'Derivatan av 10ˣ är 10ˣ · ln 10, och ln 10 ≈ 2,30.')])

    v10 = 200 * LN(2)
    K(FD, 1, p(r'Antalet bakterier i en odling är \(N(t)=200\cdot2^t\), där \(t\) är tiden i timmar.')
      + p(r'Hur snabbt ökar antalet bakterier när \(t=0\)?'),
      [li(DCAX, mt(r'N^{\prime}(t)=200\cdot2^t\ln2')),
       li(r'Sätt in \(t=0\)', mt(r'N^{\prime}(0)=200\ln2\approx139'))],
      'Antalet ökar med cirka 139 bakterier per timme.', 'Tillväxthastigheten är derivatan. Vad är 2⁰?', round(v10), tol=0.5,
      mr=True, enhet='bakterier per timme', kg='Svara i hela bakterier per timme.', formaga=('procedur', 'modellering'))

    r11 = r'\(e^{x\ln2}\)'
    K(FS, 1, p(r'Vilket uttryck är lika med \(2^x\)?'),
      [li(BASE, mt(r'2^x=\left(e^{\ln2}\right)^x=e^{x\ln2}')),
       li(r'\(e^{x\ln2}\) är inte samma sak som \(e^{2x}\)', p(r'\(e^{2x}=(e^2)^x\approx7{,}39^x\), som växer mycket snabbare än \(2^x\).'))],
      r11, 'Skriv talet 2 som en potens av e.', r11, formaga=('begrepp',),
      alt=[(r'\(e^{2x}\)', 'e²ˣ = (e²)ˣ ≈ 7,39ˣ, inte 2ˣ.'), (r'\(2e^x\)', 'Det är två gånger eˣ. För x = 2 är det cirka 14,8 och inte 4.'),
           (r11, None), (r'\(e^x\ln2\)', 'Det är derivatan av en annan funktion. ln 2 ska stå i exponenten.')])

    utr(K(FD, 1, p(r'Derivera \(f(x)=0{,}5^x\).'),
          [li(DAX, mt(r'f^{\prime}(x)=0{,}5^x\ln0{,}5')),
           li(r'\(\ln0{,}5\lt0\), så derivatan är negativ', p(r'Funktionen \(0{,}5^x\) avtar, och det stämmer med att \(\ln0{,}5\approx-0{,}69\).'))],
          r'\(f^{\prime}(x)=0{,}5^x\ln0{,}5\)', 'Samma regel gäller när basen är mindre än 1.', '0.5^x*ln(0.5)'), '0.5^x*ln(0.5)')

    # ================================================================== nivå 2
    utr(K(FD, 2, p(r'Derivera \(f(x)=3\cdot2^x+x^2\).'),
          [li(DCAX, mt(r'D(3\cdot2^x)=3\cdot2^x\ln2')),
           li(r'Potensregeln: \(D(x^n)=nx^{n-1}\)', mt(r'D(x^2)=2x')),
           li('Derivera term för term', mt(r'f^{\prime}(x)=3\cdot2^x\ln2+2x'))],
          r'\(f^{\prime}(x)=3\cdot2^x\ln2+2x\)', 'Derivera varje term för sig. Vilken regel gäller för respektive term?', '3*2^x*ln(2)+2x'),
        '3*2^x*ln(2)+2x')

    utr(K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=5^x\).') + p(r'Bestäm \(f^{\prime}(2)\) exakt.'),
          [li(DAX, mt(r'f^{\prime}(x)=5^x\ln5')),
           li(r'Sätt in \(x=2\)', mt(r'f^{\prime}(2)=5^2\ln5=25\ln5'))],
          r'\(f^{\prime}(2)=25\ln5\)', 'Derivera och sätt in x = 2. Låt ln 5 stå kvar.', '25*ln(5)'), '25*ln(5)')

    v15 = 80000 * 1.05 ** 8 * LN(1.05)
    K(FD, 2, p(r'Värdet av en tavla är \(V(t)=80\,000\cdot1{,}05^t\) kr, där \(t\) är antalet år efter köpet.')
      + p('Hur snabbt ökar värdet 8 år efter köpet?'),
      [li(DCAX, mt(r'V^{\prime}(t)=80\,000\cdot1{,}05^t\ln1{,}05')),
       li(r'Sätt in \(t=8\)', mt(r'V^{\prime}(8)=80\,000\cdot1{,}05^8\ln1{,}05\approx5\,770'))],
      'Värdet ökar med cirka 5 770 kr per år.', 'Tillväxthastigheten är derivatan. Sätt in t = 8.', int(round(v15, -1)), tol=10, mr=True,
      enhet='kr per år', kg='Svara i kr per år, avrundat till tiotal kronor.', formaga=('procedur', 'modellering'))

    v16 = (math.exp(0.095) - 1) * 100
    K(FS, 2, p(r'Antalet medlemmar i en förening beskrivs av \(N(t)=1\,200e^{0{,}095t}\), där \(t\) är tiden i år.')
      + p('Med hur många procent ökar antalet medlemmar per år?'),
      [li(r'Förändringsfaktorn per år: \(e^{kt}=\left(e^k\right)^t\)', mt(r'N(t)=1\,200\cdot\left(e^{0{,}095}\right)^t\approx1\,200\cdot1{,}0997^t')),
       li(r'Förändringsfaktorn \(1{,}0997\) betyder en ökning med \(9{,}97\) %', mt(r'1{,}0997-1=0{,}0997'))],
      r'Antalet ökar med cirka \(10{,}0\) % per år.', 'Beräkna e upphöjt till 0,095. Det är förändringsfaktorn per år.', r(v16, 1), tol=0.05, mr=True,
      enhet='%', kg='Svara med en decimal.', formaga=('begrepp', 'modellering'))

    utr(K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=2^x\).') + p(r'Visa att kvoten \(\dfrac{f^{\prime}(x)}{f(x)}\) är konstant och bestäm den.'),
          [li(DAX, mt(r'f^{\prime}(x)=2^x\ln2')),
           li(r'Dividera med \(f(x)=2^x\)', mt(r'\frac{f^{\prime}(x)}{f(x)}=\frac{2^x\ln2}{2^x}=\ln2')),
           li(r'Kvoten beror inte på \(x\)', p(r'Tillväxthastigheten är alltid \(\ln2\approx0{,}69\) gånger funktionsvärdet.'))],
          r'Kvoten är \(\ln2\) för alla \(x\).', 'Derivera och dividera. Vad tar ut varandra?', 'ln(2)', formaga=('resonemang', 'begrepp')), 'ln(2)')

    r18 = r'Potensregeln gäller bara när x är basen. Det ska vara \(3^x\ln3\).'
    K(FD, 2, p(r'Joel deriverar \(f(x)=3^x\) och får \(f^{\prime}(x)=x\cdot3^{x-1}\).') + p('Vilken kommentar är rätt?'),
      [li(r'Potensregeln \(D(x^n)=nx^{n-1}\) gäller när exponenten är ett fast tal', p(r'I \(3^x\) är basen fast och exponenten varierar.')),
       li(DAX, mt(r'f^{\prime}(x)=3^x\ln3'))],
      r18, 'Är det basen eller exponenten som är x?', r18, formaga=('begrepp', 'resonemang'),
      alt=[('Joel har rätt.', 'Pröva x = 0: Joels uttryck ger 0, men grafen till 3ˣ lutar uppåt där.'),
           (r'Det ska vara \(3^x\).', 'Bara eˣ är sin egen derivata. För basen 3 tillkommer faktorn ln 3.'), (r18, None),
           (r'Det ska vara \(x\cdot3^x\ln3\).', 'Faktorn x ska inte vara med. Derivatan är 3ˣ · ln 3.')])

    utr(K(FD, 2, p(r'Derivera \(f(x)=3^{x+1}\).'),
          [li(r'Potenslagen \(a^{b+c}=a^b\cdot a^c\)', mt(r'3^{x+1}=3\cdot3^x')),
           li(DCAX, mt(r'f^{\prime}(x)=3\cdot3^x\ln3=3^{x+1}\ln3'))],
          r'\(f^{\prime}(x)=3^{x+1}\ln3\)', 'Skriv 3ˣ⁺¹ som en konstant gånger 3ˣ.', '3^(x+1)*ln(3)'), '3^(x+1)*ln(3)')

    utr(K(FS, 2, p(r'Funktionen \(f(x)=3\cdot2^x\) kan skrivas med basen \(e\).') + p(r'Skriv om \(f(x)\) med basen \(e\) och bestäm sedan \(f^{\prime}(x)\).'),
          [li(BASE, mt(r'f(x)=3e^{x\ln2}')),
           li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\), här med \(k=\ln2\)', mt(r'f^{\prime}(x)=3\ln2\cdot e^{x\ln2}=3\ln2\cdot2^x'))],
          r'\(f(x)=3e^{x\ln2}\) och \(f^{\prime}(x)=3\ln2\cdot e^{x\ln2}=3\cdot2^x\ln2\)', 'Skriv 2 som e upphöjt till ln 2. Vad är k?',
          '3*ln(2)*2^x', formaga=('procedur', 'begrepp')), '3*ln(2)*2^x')

    g21 = PF.graf(-2, 3, -1, 8, lambda x: 2 ** x, [-1, 1, 2], [2, 4, 6],
                  'Grafen till y = 2 upphöjt till x och tangenten i punkten (0, 1)', -2, 3,
                  pkt=((0, 1, '(0, 1)', 10, 20),), linjer=((-2, 1 - 2 * LN(2), 3, 1 + 3 * LN(2), ORA, None),))
    utr(K(FD, 2, p(r'Figuren visar grafen till \(y=2^x\) och tangenten i punkten \((0,\,1)\).') + g21
          + p('Bestäm tangentens lutning exakt.'),
          [li(DAX, mt(r'y^{\prime}=2^x\ln2')),
           li(r'Lutningen i \(x=0\)', mt(r'y^{\prime}(0)=2^0\ln2=\ln2\approx0{,}69'))],
          r'Lutningen är \(\ln2\).', 'Tangentens lutning är derivatan i x = 0.', 'ln(2)', formaga=('begrepp', 'procedur')), 'ln(2)')

    utr(K(FD, 2, p(r'Derivera \(f(x)=2^x\cdot2^x\).'),
          [li(r'Potenslagen \(a^b\cdot a^c=a^{b+c}\)', mt(r'2^x\cdot2^x=2^{2x}=(2^2)^x=4^x')),
           li(DAX, mt(r'f^{\prime}(x)=4^x\ln4'))],
          r'\(f^{\prime}(x)=4^x\ln4\)', 'Skriv produkten som en enda potens först.', '4^x*ln(4)'), '4^x*ln(4)')

    utr(K(FS, 2, p(r'Bestäm talet \(a\) så att \(a^x=e^{3x}\) för alla \(x\).'),
          [li(r'Potenslagen \((a^b)^c=a^{bc}\)', mt(r'e^{3x}=\left(e^3\right)^x')),
           li('Jämför baserna', mt(r'a=e^3\approx20{,}1'))],
          r'\(a=e^3\)', 'Skriv e³ˣ som en potens med exponenten x.', 'e^3'), 'e^3')

    # ================================================================== nivå 3
    v24 = -LN(LN(2)) / LN(2)
    K(FD, 3, p(r'I vilken punkt har grafen till \(y=2^x\) lutningen 1? Ange \(x\)-koordinaten.'),
      [li(DAX, mt(r'y^{\prime}=2^x\ln2=1')),
       li(r'Lös ut \(2^x\)', mt(r'2^x=\frac{1}{\ln2}\approx1{,}4427')),
       li(r'Logaritmera: \(x=\frac{\ln(1/\ln2)}{\ln2}\)', mt(r'x=\frac{\ln1{,}4427}{\ln2}\approx0{,}53'))],
      r'\(x\approx0{,}53\)', 'Sätt derivatan lika med 1 och lös ut 2ˣ först.', r(v24, 2), tol=0.005, mr=True,
      kg='Svara med två decimaler.', formaga=('procedur', 'problemlösning'))

    v25 = LN(2 / LN(3)) / LN(3)
    K(FD, 3, p(r'Antalet bakterier i en odling är \(N(t)=500\cdot3^t\), där \(t\) är tiden i timmar.')
      + p('Vid vilken tidpunkt ökar antalet med 1 000 bakterier per timme?'),
      [li(DCAX, mt(r'N^{\prime}(t)=500\cdot3^t\ln3=1\,000')),
       li(r'Lös ut \(3^t\)', mt(r'3^t=\frac{2}{\ln3}\approx1{,}8205')),
       li(r'Logaritmera: \(t=\frac{\ln1{,}8205}{\ln3}\)', mt(r't\approx0{,}55'))],
      r'Efter cirka \(0{,}55\) timmar, det vill säga cirka 33 minuter.',
      'Sätt derivatan lika med 1 000 och lös ut potensen med basen 3.', r(v25, 2), tol=0.005, mr=True, enhet='h', kg='Svara i timmar med två decimaler.',
      formaga=('modellering', 'problemlösning'))

    K(FD, 3, p(r'För vilket \(x\) har \(f(x)=4^x\) och \(g(x)=2\cdot2^x\) samma derivata?'),
      [li(DAX, al(r'f^{\prime}(x)=4^x\ln4=4^x\cdot2\ln2', r'g^{\prime}(x)=2\cdot2^x\ln2')),
       li(r'Sätt derivatorna lika och dividera med \(2\ln2\)', mt(r'4^x=2^x')),
       li(r'\(4^x=(2^x)^2\), så \(2^x\cdot2^x=2^x\)', mt(r'2^x=1\quad\Rightarrow\quad x=0'))],
      r'\(x=0\)', 'Skriv ln 4 som 2 ln 2. Då kan du förkorta bort ln 2.', 0, tol=0, formaga=('problemlösning', 'procedur'))

    v27 = LN(0.5) / 8
    K(FS, 3, p(r'Mängden av ett radioaktivt ämne är \(M(t)=M_0\cdot0{,}5^{t/8}\), där \(t\) är tiden i dygn.')
      + p(r'Skriv modellen på formen \(M(t)=M_0e^{kt}\) och bestäm \(k\).'),
      [li(BASE + r', här med \(a=0{,}5\)', mt(r'0{,}5^{t/8}=e^{\frac{t}{8}\ln0{,}5}')),
       li(r'Jämför exponenterna: \(kt=\frac{\ln0{,}5}{8}\,t\)', mt(r'k=\frac{\ln0{,}5}{8}\approx-0{,}0866'))],
      r'\(k=\dfrac{\ln0{,}5}{8}\approx-0{,}0866\)', 'Skriv 0,5 som e upphöjt till ln 0,5.', r(v27, 4), tol=0.00005, mr=True,
      kg='Svara med fyra decimaler.', formaga=('procedur', 'begrepp'))

    q28 = K(FD, 3, p(r'För funktionen \(f(x)=C\cdot a^x\) gäller att \(f(0)=5\) och \(f^{\prime}(0)=5\ln3\).') + p(r'Bestäm \(C\) och \(a\).'),
            [li(r'Sätt in \(x=0\) i \(f(x)\): \(a^0=1\)', mt(r'f(0)=C=5')),
             li(DCAX, mt(r'f^{\prime}(0)=C\ln a=5\ln a')),
             li(r'\(5\ln a=5\ln3\)', mt(r'\ln a=\ln3\quad\Rightarrow\quad a=3'))],
            r'\(C=5\) och \(a=3\)', 'Börja med f(0). Vad är a⁰?', [5, 3], tol=0, formaga=('problemlösning', 'begrepp'))
    PF.ordnad(q28, [5, 3], ['C', 'a'])

    # ================================================================== nivå 4
    v29 = 1 / LN(2)
    K(FD, 4, p(r'Tangenten till kurvan \(y=2^x\) i punkten där \(x=a\) går genom origo.') + p(r'Bestäm \(a\).'),
      [li(r'Tangentens ekvation: \(y=f(a)+f^{\prime}(a)(x-a)\)', mt(r'y=2^a+2^a\ln2\,(x-a)')),
       li(r'Origo ligger på tangenten: sätt in \((0,\,0)\)', al(r'0=2^a-a\cdot2^a\ln2', r'0=2^a(1-a\ln2)')),
       li(r'\(2^a\gt0\), så \(1-a\ln2=0\)', mt(r'a=\frac{1}{\ln2}\approx1{,}44'))],
      r'\(a=\dfrac{1}{\ln2}\approx1{,}44\)', 'Skriv tangentens ekvation i punkten där x = a och sätt in origo.', r(v29, 2), tol=0.005,
      mr=True, kg='Svara med två decimaler.', formaga=('problemlösning', 'resonemang'))

    v30 = LN(4 / LN(3)) / LN(3)
    K(FD, 4, p(r'Vid vilket \(x\) har graferna till \(g(x)=3^x\) och \(h(x)=4x\) samma lutning?'),
      [li(DAX + r' och \(D(4x)=4\)', mt(r'3^x\ln3=4')),
       li(r'Lös ut \(3^x\)', mt(r'3^x=\frac{4}{\ln3}\approx3{,}641')),
       li(r'Logaritmera: \(x=\frac{\ln3{,}641}{\ln3}\)', mt(r'x\approx1{,}18'))],
      r'\(x\approx1{,}18\)', 'Lutningen är derivatan. Den räta linjen har samma lutning överallt.', r(v30, 2), tol=0.005, mr=True,
      kg='Svara med två decimaler.', formaga=('problemlösning', 'procedur'))

    va, vb = 7 * math.exp(0.7), 100 * 1.07 ** 10 * LN(1.07)
    K(FS, 4, p(r'Två sparkonton har värdet \(A(t)=100e^{0{,}07t}\) kr och \(B(t)=100\cdot1{,}07^t\) kr efter \(t\) år.')
      + p('Hur mycket snabbare ökar värdet på konto A än på konto B efter 10 år?'),
      [li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r'A^{\prime}(10)=100\cdot0{,}07e^{0{,}7}\approx14{,}10')),
       li(DCAX, mt(r'B^{\prime}(10)=100\cdot1{,}07^{10}\ln1{,}07\approx13{,}31')),
       li('Skillnaden i ökningstakt', mt(r'14{,}10-13{,}31\approx0{,}79')),
       li(r'Konto A växer snabbare eftersom \(e^{0{,}07}\approx1{,}0725\gt1{,}07\)', p('A har förändringsfaktorn 1,0725 per år.'))],
      r'Konto A ökar cirka \(0{,}79\) kr per år snabbare.', 'Derivera båda funktionerna och sätt in t = 10.', r(va - vb, 2), tol=0.005,
      mr=True, enhet='kr per år', kg='Svara i kr per år med två decimaler.', formaga=('modellering', 'problemlösning'))

    utr(K(FD, 4, p(r'Tangenten till kurvan \(y=a^x\), där \(a\gt1\), har lutningen \(2a\) i punkten där \(x=1\).') + p(r'Bestäm \(a\).'),
          [li(DAX, mt(r'y^{\prime}(1)=a^1\ln a=a\ln a')),
           li(r'Sätt \(a\ln a=2a\) och dividera med \(a\gt0\)', mt(r'\ln a=2')),
           li(r'Definitionen av \(\ln\): \(\ln a=2\) betyder \(a=e^2\)', mt(r'a=e^2\approx7{,}39'))],
          r'\(a=e^2\)', 'Derivera aˣ och sätt in x = 1. Vilken ekvation får du?', 'e^2', formaga=('problemlösning', 'begrepp')), 'e^2')

    assert abs(v8 - 5.545) < 1e-3 and round(v10) == 139 and abs(v15 - 5766.8) < 0.1 and abs(v16 - 9.966) < 1e-3
    assert abs(v24 - 0.5288) < 1e-4 and abs(v25 - 0.5453) < 1e-4 and abs(v27 + 0.08664) < 1e-5
    assert abs(v29 - 1.4427) < 1e-4 and abs(v30 - 1.1763) < 1e-4 and abs(va - vb - 0.7868) < 1e-4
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
