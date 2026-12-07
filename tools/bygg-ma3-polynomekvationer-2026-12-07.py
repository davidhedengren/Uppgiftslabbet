"""Påfyllnad Ma3c polynomekvationer (7 december 2026), omgång 2 i den löpande Ma3c-påfyllnaden.

Området hade 18 kort på nivå 1–2 och få varierade kort på nivå 3–4. Här läggs 31 handskrivna kort till (nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 4) med uppgiftstyper från NP Ma3c och lärarens prov: ”Lös ekvationen x³ + x² − 2x = 0”
(prov 2016), ”Bestäm samtliga lösningar till ekvationen … ” med digitalt verktyg (prov HT2023), lådan med kvadratisk
botten, grafer, tabell och flerval.

  Lösa polynomekvationer 19    Parameter och antal lösningar 12

Metoder enligt kursen: nollproduktmetoden, bryta ut x, pq-formeln, substitution och ansats med jämförda koefficienter.
Ingen polynomdivision. Alla svar räknas om här. Logg: agent/MA3_POLYNOMEKVATIONER_2026-12-07.md.

  python tools/bygg-ma3-polynomekvationer-2026-12-07.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRON  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 polynomekvationer 2026-12-07'
OMR = 'polynomekvationer'
K3 = ['1b', '1c']
FL, FP = 'Lösa polynomekvationer', 'Parameter och antal lösningar'
PQ = r'pq-formeln: \(x=-\tfrac p2\pm\sqrt{\left(\tfrac p2\right)^2-q}\)'
NOLL = r'Nollproduktmetoden: \(a\cdot b=0\) när \(a=0\) eller \(b=0\)'
graf, ordnad = PF.graf, PF.ordnad


def siffror(P, xt, yt):
    """Axelsiffror ovanpå kurvorna, med vit kant."""
    ax = P.Y(0) if P.y0 <= 0 <= P.y1 else P.Y(P.y0)
    ay = P.X(0) if P.x0 <= 0 <= P.x1 else P.X(P.x0)
    for v in xt:
        if v:
            P.ut.append(H.tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yt:
        if v:
            P.ut.append(H.tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FL, 1, p('Lös ekvationen') + mt(r'x(x-5)(x+1)=0'),
      [li(NOLL, p('Produkten är noll när någon av de tre faktorerna är noll.')),
       li('En lösning för varje faktor', al(r'x=0', r'x-5=0\quad\Rightarrow\quad x=5', r'x+1=0\quad\Rightarrow\quad x=-1'))],
      r'\(x_1=-1\), \(x_2=0\) och \(x_3=5\)', 'Vilka värden på x gör någon av faktorerna lika med noll?', [-1, 0, 5], mangd='x')

    K(FL, 1, p('Lös ekvationen') + mt(r'x^2(x-3)=0'),
      [li(NOLL, al(r'x^2=0\quad\Rightarrow\quad x=0', r'x-3=0\quad\Rightarrow\quad x=3')),
       li(r'Faktorn \(x^2\) ger bara en lösning', p(r'\(x=0\) är en dubbelrot, men det är fortfarande en enda lösning.'))],
      r'\(x_1=0\) och \(x_2=3\)', 'Sätt varje faktor lika med noll. Hur många lösningar ger x² = 0?', [0, 3], mangd='x')

    K(FL, 1, p('Lös ekvationen') + mt(r'2x^3=54'),
      [li('Dela båda leden med 2', mt(r'x^3=27')),
       li(r'Tredjeroten: \(x=\sqrt[3]{27}\)', mt(r'x=3') + p(r'Kontroll: \(2\cdot3^3=2\cdot27=54\).'))],
      r'\(x=3\)', 'Få x³ ensamt först. Vilket tal gånger sig självt tre gånger blir 27?', 3)

    f4 = lambda x: 0.5 * (x + 3) * (x + 1) * (x - 2)
    K(FL, 1, p(r'Figuren visar grafen till polynomfunktionen \(p\).')
      + graf(-4, 3, -5, 4, f4, range(-4, 4), range(-5, 5), 'Tredjegradskurva som skär x-axeln i x = −3, x = −1 och x = 2', -3.6, 2.7)
      + p(r'Lös ekvationen \(p(x)=0\) med hjälp av figuren.'),
      [li(r'Lösningarna till \(p(x)=0\) är grafens skärningspunkter med x-axeln', p('Där är funktionsvärdet noll.')),
       li('Läs av', p(r'Grafen skär x-axeln där \(x=-3\), \(x=-1\) och \(x=2\).'))],
      r'\(x_1=-3\), \(x_2=-1\) och \(x_3=2\)', 'Var på grafen är y-värdet noll?', [-3, -1, 2], mangd='x',
      formaga=('begrepp',))
    assert f4(-3) == f4(-1) == f4(2) == 0

    r5 = r'\((x+2)(x-3)=0\)'
    K(FL, 1, p(r'Vilken av ekvationerna har lösningarna \(x=-2\) och \(x=3\), och inga andra lösningar?'),
      [li(NOLL, p(r'Lösningen \(x=-2\) kommer från faktorn \((x+2)\) och \(x=3\) från faktorn \((x-3)\).')),
       li(r'Bara \((x+2)(x-3)=0\) har precis de två lösningarna', p('Kontroll: (−2 + 2)(−2 − 3) = 0 och (3 + 2)(3 − 3) = 0.'))],
      r5, 'Vilken faktor blir noll när x = −2? När x = 3?', r5, formaga=('begrepp',),
      alt=[(r'\((x-2)(x+3)=0\)', 'Den ekvationen har lösningarna x = 2 och x = −3. Tecknen är omvända.'),
           (r'\((x+2)(x+3)=0\)', 'Faktorn (x + 3) ger lösningen x = −3, inte x = 3.'),
           (r5, None),
           (r'\(x(x+2)(x-3)=0\)', 'Faktorn x ger en tredje lösning, x = 0.')])

    tab6 = O.tabell([r'\(x\)', '0', '1', '2', '3', '4'], [[r'\(p(x)\)', '−6', '0', '0', '0', '6']])
    K(FL, 1, p(r'Tabellen visar några värden för polynomet \(p(x)=x^3-6x^2+11x-6\).') + tab6
      + p(r'Vilka lösningar till ekvationen \(p(x)=0\) kan du läsa av i tabellen?'),
      [li(r'Lösningarna är de \(x\) där \(p(x)=0\)', p(r'I tabellen är \(p(1)=p(2)=p(3)=0\).')),
       li('Ett tredjegradspolynom har högst tre nollställen', p('Därför finns inga fler lösningar.'))],
      r'\(x_1=1\), \(x_2=2\) och \(x_3=3\)', 'Leta efter de x-värden där p(x) är noll.', [1, 2, 3], mangd='x',
      formaga=('begrepp',))
    assert [x ** 3 - 6 * x * x + 11 * x - 6 for x in range(5)] == [-6, 0, 0, 0, 6]

    K(FL, 1, p('Lös ekvationen') + mt(r'x^4=16'),
      [li(r'Jämn exponent: \(x^4=a\) har lösningarna \(x=\pm\sqrt[4]{a}\)', mt(r'x=\pm\sqrt[4]{16}=\pm2')),
       li('Kontroll', mt(r'2^4=16\quad\text{och}\quad(-2)^4=16'))],
      r'\(x_1=-2\) och \(x_2=2\)', 'Glöm inte den negativa lösningen. Vad blir (−2)⁴?', [-2, 2], mangd='x')

    K(FP, 1, p(r'Hur många lösningar har ekvationen \(x^2+9=0\)? Motivera ditt svar.'),
      [li(r'Skriv om: \(x^2=-9\)', p(r'Ett tal i kvadrat är aldrig negativt, så \(x^2=-9\) går inte.')),
       li('Grafiskt', p(r'Grafen till \(y=x^2+9\) ligger hela tiden ovanför x-axeln, minst på höjden 9.'))],
      'Ekvationen saknar lösningar.', 'Lös ut x². Kan ett tal i kvadrat vara negativt?', 0, formaga=('begrepp', 'resonemang'))

    def fig9():
        P = H.Plot(-3, 4, -2, 6, W=360, H=280).axlar(xt=range(-3, 5), yt=range(-2, 7), siffror=False)
        P.kurva(lambda x: (x - 1) ** 2 - 1, -1.3, 3.3, BLA).kurva(lambda x: (x + 1) ** 2, -3, 1.4, ROD).kurva(lambda x: (x - 2) ** 2 + 1, 0.4, 4, GRON)
        siffror(P, range(-3, 5), range(-2, 7))
        P.text(-1.6, 4.4, 'f', BLA, 15, bold=True).text(-2.7, 4.6, 'g', ROD, 15, bold=True).text(3.7, 5.5, 'h', GRON, 15, bold=True)
        return P.svg('Tre parabler: f skär x-axeln två gånger, g nuddar x-axeln i x = −1 och h ligger ovanför x-axeln')
    r9 = r'\(g(x)=0\)'
    K(FP, 1, p(r'Figuren visar graferna till andragradsfunktionerna \(f\), \(g\) och \(h\).') + fig9()
      + p('Vilken av ekvationerna har exakt en lösning?'),
      [li(r'Lösningarna till \(f(x)=0\) är grafens skärningspunkter med x-axeln', p('Räkna skärningspunkterna för varje graf.')),
       li(r'Grafen till \(g\) nuddar x-axeln i en punkt', p(r'\(f\) skär x-axeln två gånger och \(h\) inte alls. Bara \(g(x)=0\) har exakt en lösning, \(x=-1\).'))],
      r9, 'Hur många gånger träffar varje graf x-axeln?', r9, formaga=('begrepp',),
      alt=[(r'\(f(x)=0\)', 'Grafen till f skär x-axeln två gånger, så ekvationen har två lösningar.'),
           (r9, None),
           (r'\(h(x)=0\)', 'Grafen till h ligger ovanför x-axeln. Ekvationen saknar lösningar.'),
           ('Ingen av dem', 'Grafen till g nuddar x-axeln i en punkt. Den ekvationen har en lösning.')])

    K(FL, 1, p('En kub har volymen 64 cm³.') + p('Hur lång är kubens sida?'),
      [li(r'Volymen av en kub: \(V=x^3\)', mt(r'x^3=64')),
       li('Tredjeroten', mt(r'x=\sqrt[3]{64}=4') + p(r'Kontroll: \(4\cdot4\cdot4=64\).'))],
      'Sidan är 4 cm.', 'Kalla sidan x. Hur räknar man ut en kubs volym?', 4, enhet='cm', formaga=('modellering',))

    K(FP, 1, p(r'Hur många olika lösningar har ekvationen \((x-3)^2(x+1)=0\)?'),
      [li(NOLL, al(r'(x-3)^2=0\quad\Rightarrow\quad x=3', r'x+1=0\quad\Rightarrow\quad x=-1')),
       li(r'\(x=3\) är en dubbelrot', p('Den räknas bara en gång bland de olika lösningarna.'))],
      'Ekvationen har två olika lösningar.', 'Vilka x gör faktorerna noll? Ger (x − 3)² två olika lösningar?', 2,
      formaga=('begrepp',))

    K(FL, 1, p('Lös ekvationen') + mt(r'x^3+5x^2=0'),
      [li(r'Bryt ut \(x^2\)', mt(r'x^2(x+5)=0')),
       li(NOLL, al(r'x^2=0\quad\Rightarrow\quad x=0', r'x+5=0\quad\Rightarrow\quad x=-5'))],
      r'\(x_1=-5\) och \(x_2=0\)', 'Båda termerna innehåller x². Bryt ut det.', [-5, 0], mangd='x')

    # ================================================================== nivå 2
    K(FL, 2, p('Lös ekvationen') + mt(r'(x-1)(x^2-9)=0'),
      [li(r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)', mt(r'(x-1)(x+3)(x-3)=0')),
       li(NOLL, al(r'x=1', r'x=-3', r'x=3'))],
      r'\(x_1=-3\), \(x_2=1\) och \(x_3=3\)', 'Faktorn x² − 9 kan faktoriseras vidare. Eller: när är x² − 9 = 0?', [-3, 1, 3], mangd='x')

    K(FL, 2, p('Lös ekvationen') + mt(r'x^3+x^2-2x=0'),
      [li(r'Bryt ut \(x\)', mt(r'x(x^2+x-2)=0') + p(r'Nollproduktmetoden ger \(x=0\) eller \(x^2+x-2=0\).')),
       li(PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+2}=-0{,}5\pm1{,}5')),
       li('Alla tre lösningarna', p(r'\(x=0\), \(x=1\) och \(x=-2\).'))],
      r'\(x_1=-2\), \(x_2=0\) och \(x_3=1\)', 'Alla termer innehåller x. Bryt ut x och lös andragradsekvationen som blir kvar.',
      [-2, 0, 1], mangd='x')

    K(FL, 2, p('Lös ekvationen') + mt(r'x^3=4x^2'),
      [li('Samla allt i ett led och bryt ut', al(r'x^3-4x^2=0', r'x^2(x-4)=0')),
       li(NOLL, p(r'\(x=0\) eller \(x=4\). Den som delar båda leden med \(x^2\) tappar lösningen \(x=0\).'))],
      r'\(x_1=0\) och \(x_2=4\)', 'Dela inte med x². Flytta över allt till ena ledet och bryt ut.', [0, 4], mangd='x')

    f16, g16 = (lambda x: x ** 3), (lambda x: 4 * x)
    def fig16():
        P = H.Plot(-3, 3, -9, 9, W=340, H=300).axlar(xt=range(-3, 4), yt=range(-8, 9, 2), siffror=False)
        P.kurva(f16, -2.15, 2.15, BLA).kurva(g16, -2.3, 2.3, ORA)
        siffror(P, range(-3, 4), range(-8, 9, 2))
        for i, (s_, col) in enumerate([('y = x³', BLA), ('y = 4x', ORA)]):
            P.streck(-2.85, 7.6 - 1.7 * i, -2.35, 7.6 - 1.7 * i, col, 2.6, None)
            P.ut.append(H.tt(P.X(-2.25), P.Y(7.6 - 1.7 * i) + 5, s_, 14, 'start', col, halo=True))
        return P.svg('Graferna till y = x upphöjt till 3 och y = 4x, som skär varandra i tre punkter')
    K(FL, 2, p(r'Figuren visar graferna till \(f(x)=x^3\) och \(g(x)=4x\).') + fig16()
      + p('Bestäm x-koordinaterna för grafernas skärningspunkter algebraiskt.'),
      [li(r'I skärningspunkterna är \(f(x)=g(x)\)', al(r'x^3=4x', r'x^3-4x=0', r'x(x^2-4)=0')),
       li(NOLL + ' och konjugatregeln', al(r'x(x+2)(x-2)=0', r'x=0,\quad x=-2,\quad x=2')),
       li('Kontroll i figuren', p('Graferna skär varandra i origo och i två punkter till, symmetriskt kring origo.'))],
      r'\(x_1=-2\), \(x_2=0\) och \(x_3=2\)', 'Sätt x³ = 4x. Flytta över allt till ena ledet och bryt ut x.', [-2, 0, 2],
      mangd='x')

    f17 = lambda x: x ** 3 - x
    K(FP, 2, p(r'Figuren visar grafen till \(y=x^3-x\).')
      + graf(-2, 2, -3, 3, f17, range(-2, 3), range(-3, 4), 'Grafen till y = x upphöjt till 3 minus x', -1.7, 1.7)
      + p(r'Hur många lösningar har ekvationen \(x^3-x=-1\)?'),
      [li(r'Lösningarna är skärningspunkterna mellan grafen och linjen \(y=-1\)', p('Rita linjen y = −1 i figuren.')),
       li('Linjen ligger under grafens lägsta punkt mellan toppen och dalen', p(r'Dalen ligger nära höjden −0,4. Linjen \(y=-1\) skär därför bara grafens vänstra gren, en gång.'))],
      'Ekvationen har en lösning.', 'Dra linjen y = −1. Hur många gånger skär den grafen?', 1, formaga=('begrepp',))
    assert min(f17(x / 1000) for x in range(0, 1000)) > -0.39

    K(FP, 2, p(r'Ekvationen \((x-a)(x-2)=0\) har bara en lösning.') + p(r'Bestäm \(a\).'),
      [li(NOLL, p(r'Lösningarna är \(x=a\) och \(x=2\).')),
       li('Bara en lösning om de två är samma tal', mt(r'a=2') + p(r'Då är ekvationen \((x-2)^2=0\) med dubbelroten \(x=2\).'))],
      r'\(a=2\)', 'Vilka två lösningar får ekvationen? När blir de samma?', 2, formaga=('begrepp',))

    r19 = '1, 2 eller 3'
    K(FP, 2, p('Hur många reella lösningar kan en tredjegradsekvation ha?'),
      [li('Grafen till ett tredjegradspolynom går från ett oändligt stort negativt värde till ett oändligt stort positivt, eller tvärtom', p('Därför skär grafen x-axeln minst en gång.')),
       li(r'Exempel: \(x^3=0\), \(x^2(x-1)=0\) och \(x(x-1)(x+1)=0\)', p('Ekvationerna har en, två respektive tre lösningar. Grafen kan skära x-axeln en, två eller tre gånger.'))],
      r19, 'Rita några tredjegradskurvor. Kan grafen undvika x-axeln helt?', r19, formaga=('begrepp', 'resonemang'),
      alt=[('Exakt 3', 'En tredjegradsekvation kan ha färre lösningar, till exempel har x³ = 0 bara lösningen x = 0.'),
           (r19, None),
           ('0, 1, 2 eller 3', 'Grafen går nedåt åt ena hållet och uppåt åt andra, så den skär alltid x-axeln minst en gång.'),
           ('Högst 2', 'Ekvationen x(x − 1)(x + 1) = 0 har tre lösningar.')])

    rot20 = [2 * math.cos(math.radians(a)) for a in (40, 80, 160)]
    q = K(FL, 2, p('Bestäm samtliga lösningar till ekvationen') + mt(r'x^3-3x+1=0'),
          [li(r'Rita \(y=x^3-3x+1\) i ett digitalt verktyg', p('Lösningarna är grafens skärningspunkter med x-axeln. Grafen skär x-axeln tre gånger.')),
           li('Läs av nollställena', p(r'\(x_1\approx-1{,}879\), \(x_2\approx0{,}347\) och \(x_3\approx1{,}532\).'))],
          r'\(x_1\approx-1{,}879\), \(x_2\approx0{,}347\), \(x_3\approx1{,}532\)', 'Rita grafen och leta efter nollställena. Hur många är de?',
          sorted(round(r, 3) for r in rot20), mangd='x', tol=0.0015, mr=True, gg=True, kg='Svara med tre decimaler.')
    for r in rot20:
        assert abs(r ** 3 - 3 * r + 1) < 1e-9

    K(FL, 2, p('Lös ekvationen') + mt(r'(x^2-4)(x^2-1)=0'),
      [li(NOLL, al(r'x^2-4=0\quad\Rightarrow\quad x^2=4', r'x^2-1=0\quad\Rightarrow\quad x^2=1')),
       li(r'Rötter: \(x^2=a\) ger \(x=\pm\sqrt a\)', al(r'x=\pm2', r'x=\pm1'))],
      r'\(x=\pm1\) och \(x=\pm2\)', 'Sätt varje parentes lika med noll. Glöm inte de negativa lösningarna.', [-2, -1, 1, 2], mangd='x')

    K(FP, 2, p(r'Hur många lösningar har ekvationen \(x^2-4x+5=0\)?'),
      [li(PQ, mt(r'x=2\pm\sqrt{4-5}=2\pm\sqrt{-1}')),
       li('Uttrycket under rottecknet är negativt', p(r'Det finns inget reellt tal vars kvadrat är \(-1\), så ekvationen saknar lösningar. Grafen till \(y=x^2-4x+5\) har sin lägsta punkt i \((2,\ 1)\), ovanför x-axeln.'))],
      'Ekvationen saknar lösningar.', 'Använd pq-formeln. Vad händer under rottecknet?', 0, formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    K(FL, 3, p('Lös ekvationen') + mt(r'x^4-8x^2-9=0'),
      [li(r'Substitution: sätt \(u=x^2\)', mt(r'u^2-8u-9=0')),
       li(PQ.replace('x=', 'u='), mt(r'u=4\pm\sqrt{16+9}=4\pm5') + p(r'\(u=9\) eller \(u=-1\).')),
       li(r'Tillbaka till \(x\): \(x^2=9\) eller \(x^2=-1\)', p(r'\(x^2=9\) ger \(x=\pm3\). \(x^2=-1\) saknar lösning, eftersom en kvadrat inte kan vara negativ.'))],
      r'\(x_1=-3\) och \(x_2=3\)', 'Sätt u = x². Kan alla värden på u ge en lösning x?', [-3, 3], mangd='x')

    K(FL, 3, p('Sidan i en kub ökas med 1 cm. Då ökar kubens volym med 37 cm³.') + p('Hur lång var sidan från början?'),
      [li(r'Teckna ökningen med sidan \(x\) cm', al(r'(x+1)^3-x^3=37', r'x^3+3x^2+3x+1-x^3=37', r'3x^2+3x-36=0', r'x^2+x-12=0')),
       li(PQ, mt(r'x=-0{,}5\pm\sqrt{0{,}25+12}=-0{,}5\pm3{,}5') + p(r'\(x=3\) eller \(x=-4\). En sida kan inte vara negativ.')),
       li('Kontroll', mt(r'4^3-3^3=64-27=37'))],
      'Sidan var 3 cm.', 'Kalla sidan x. Teckna volymen före och efter. Kuberna x³ tar ut varandra.', 3, enhet='cm',
      formaga=('modellering', 'problemlösning'))

    K(FL, 3, p(r'En låda med kvadratisk botten har sidan \(x\) dm och höjden \(x+1\) dm. Lådans volym är 12 dm³.') + p(r'Bestäm \(x\).'),
      [li(r'Volymen: \(V=x\cdot x\cdot(x+1)\)', al(r'x^2(x+1)=12', r'x^3+x^2-12=0')),
       li(r'Pröva heltal: \(x=2\)', mt(r'2^3+2^2-12=8+4-12=0')),
       li('Inga andra positiva lösningar', p(r'När \(x\) växer, växer både \(x^3\) och \(x^2\). Volymen \(x^2(x+1)\) ökar hela tiden för positiva \(x\), och värdet 12 nås bara en gång.'))],
      r'\(x=2\)', 'Teckna volymen och pröva några heltal. Vilka mått ger 12 dm³?', 2, formaga=('modellering', 'problemlösning'))

    K(FP, 3, p(r'Bestäm det största heltal \(a\) för vilket ekvationen \(x^2+4x+a=0\) har två olika lösningar.'),
      [li(PQ, mt(r'x=-2\pm\sqrt{4-a}')),
       li('Två olika lösningar när uttrycket under rottecknet är positivt', al(r'4-a>0', r'a<4')),
       li('Det största heltalet', p(r'\(a=3\). Kontroll: \(x^2+4x+3=0\) ger \(x=-2\pm1\), två lösningar. Med \(a=4\) blir det en dubbelrot.'))],
      r'\(a=3\)', 'Lös ekvationen med pq-formeln. När blir det två lösningar?', 3, formaga=('begrepp', 'problemlösning'))

    f27 = lambda x: x ** 3 - 3 * x
    K(FP, 3, p(r'Figuren visar grafen till \(f(x)=x^3-3x\).')
      + graf(-2.4, 2.4, -3, 3, f27, range(-2, 3), range(-3, 4), 'Tredjegradskurva med en topp i (−1, 2) och en dal i (1, −2)', -2.2, 2.2,
             pkt=[(-1, 2, '(−1, 2)', -8, -10, 'end'), (1, -2, '(1, −2)', 8, 20)])
      + p(r'För vilka värden på \(c\) har ekvationen \(f(x)=c\) exakt två lösningar?'),
      [li(r'Lösningarna är skärningspunkterna mellan grafen och linjen \(y=c\)', p('En linje genom toppen eller dalen nuddar grafen där och skär den en gång till.')),
       li('Exakt två skärningspunkter', p(r'Linjen \(y=2\) går genom toppen \((-1,\ 2)\) och linjen \(y=-2\) genom dalen \((1,\ -2)\). Alla andra linjer ger en eller tre skärningspunkter.'))],
      r'\(c=-2\) och \(c=2\)', 'Föreställ dig en horisontell linje y = c som flyttas uppåt. När träffar den grafen precis två gånger?',
      [-2, 2], mangd='c', formaga=('begrepp', 'problemlösning'))
    assert f27(-1) == 2 and f27(1) == -2

    # ================================================================== nivå 4
    K(FL, 4, p('Lös ekvationen') + mt(r'x^3-2x^2-5x+6=0'),
      [li(r'Pröva \(x=1\)', mt(r'1-2-5+6=0') + p(r'Då är \((x-1)\) en faktor.')),
       li(r'Ansats: \(x^3-2x^2-5x+6=(x-1)(x^2+bx+c)\)', al(r'(x-1)(x^2+bx+c)=x^3+(b-1)x^2+(c-b)x-c', r'b-1=-2\ \text{ och }\ -c=6', r'b=-1,\quad c=-6')),
       li(PQ + r' på \(x^2-x-6=0\)', mt(r'x=0{,}5\pm\sqrt{0{,}25+6}=0{,}5\pm2{,}5') + p(r'\(x=3\) eller \(x=-2\).'))],
      r'\(x_1=-2\), \(x_2=1\) och \(x_3=3\)', 'Pröva små heltal som x = 1. Skriv sedan polynomet som (x − 1) gånger en andragradsfaktor.',
      [-2, 1, 3], mangd='x', formaga=('problemlösning', 'procedur'))

    K(FP, 4, p(r'Ekvationen \(x^3-ax=0\) har tre lösningar. Avståndet mellan den största och den minsta lösningen är 6.') + p(r'Bestäm \(a\).'),
      [li(r'Bryt ut \(x\)', al(r'x(x^2-a)=0', r'x=0\quad\text{eller}\quad x=\pm\sqrt a')),
       li(r'Avståndet mellan \(-\sqrt a\) och \(\sqrt a\) är \(2\sqrt a\)', al(r'2\sqrt a=6', r'\sqrt a=3', r'a=9')),
       li('Kontroll', p(r'\(x^3-9x=0\) har lösningarna \(-3\), 0 och 3. Avståndet mellan \(-3\) och 3 är 6.'))],
      r'\(a=9\)', 'Lös ekvationen uttryckt i a. Vilka är den största och den minsta lösningen?', 9, formaga=('problemlösning', 'begrepp'))

    K(FL, 4, p('Lös ekvationen') + mt(r'(x^2-2x)^2-2(x^2-2x)-3=0'),
      [li(r'Substitution: sätt \(u=x^2-2x\)', al(r'u^2-2u-3=0', r'u=1\pm\sqrt{1+3}=1\pm2') + p(r'\(u=3\) eller \(u=-1\).')),
       li(r'\(x^2-2x=3\) med ' + PQ, al(r'x^2-2x-3=0', r'x=1\pm2') + p(r'\(x=3\) eller \(x=-1\).')),
       li(r'\(x^2-2x=-1\)', al(r'x^2-2x+1=0', r'(x-1)^2=0') + p(r'\(x=1\) (dubbelrot).'))],
      r'\(x_1=-1\), \(x_2=1\) och \(x_3=3\)', 'Samma uttryck x² − 2x finns på två ställen. Ersätt det med en ny variabel.',
      [-1, 1, 3], mangd='x', formaga=('problemlösning', 'procedur'))
    for x in (-1, 1, 3):
        assert (x * x - 2 * x) ** 2 - 2 * (x * x - 2 * x) - 3 == 0

    q = K(FP, 4, p(r'Bestäm \(a\) och \(b\) så att ekvationen \(x^3+ax^2+bx=0\) har lösningarna \(x=0\) och \(x=2\), där \(x=2\) är en dubbelrot.'),
          [li(r'Faktorform: \(x=0\) ger faktorn \(x\), dubbelroten ger \((x-2)^2\)', mt(r'x(x-2)^2=0')),
           li('Utveckla med kvadreringsregeln', al(r'x(x^2-4x+4)=x^3-4x^2+4x')),
           li(r'Jämför med \(x^3+ax^2+bx\)', p(r'\(a=-4\) och \(b=4\).'))],
          r'\(a=-4\) och \(b=4\)', 'Skriv vänsterledet i faktorform. Hur många gånger finns faktorn (x − 2)?', 0,
          formaga=('problemlösning', 'begrepp'))
    ordnad(q, [-4, 4], ['a', 'b'])
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['poang'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:40], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
