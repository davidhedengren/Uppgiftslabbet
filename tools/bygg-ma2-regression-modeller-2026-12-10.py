r"""Påfyllnad Ma2 regressionsanalys med olika modeller (10 december 2026), omgång 37 i den löpande Ma2-påfyllnaden.

Området hade 55 kort, nästan alla med öppna resonemang. Här läggs 32 handskrivna, självrättande kort till (nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2): känna igen linjär, exponentiell, andragrads- och potensmodell ur tabeller,
punktdiagram och sammanhang, tolka k, m och förändringsfaktorn, förklaringsgraden R², modellens giltighetsområde,
regression i GeoGebra (linjär, exponentiell, potens och andragrad) med prognoser, jämförelse mellan modeller långt fram,
fördubblingstid, modeller genom två punkter, Keplers tredje lag och en kastparabel genom tre punkter.
Facit till regressionerna visar GeoGebra steg för steg med skärmbilder (tools/geogebra-regression-bilder.js,
spec i tools/ma2-regression-modeller-2026-12-10-geogebra.json). Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_REGRESSION_MODELLER_2026-12-10.md.

  python tools/bygg-ma2-regression-modeller-2026-12-10.py [--skriv]
"""
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2BC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, cirkel, BLA, ORA  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
G = Omgang('regressionsanalys_olika_modeller', 2, K2BC, 'ma2 regression modeller 2026-12-10')
K = G.K
VR, JM = 'Välja regressionsmodell', 'Jämföra modeller och modellkvalitet'
LINJ = r'Linjär modell \(y=kx+m\): \(y\) ändras lika mycket i varje steg'
EXPO = r'Exponentialmodell \(y=C\cdot a^x\): \(y\) multipliceras med samma faktor \(a\) i varje steg'


# ====================================================================== egna regressioner (som GeoGebra)
def lin(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return k, my - k * mx


def exp_reg(xs, ys):
    k, m = lin(xs, [math.log(y) for y in ys])
    return math.exp(m), math.exp(k)


def pot_reg(xs, ys):
    k, m = lin([math.log(x) for x in xs], [math.log(y) for y in ys])
    return math.exp(m), k


def poly2(xs, ys):
    S = lambda q: sum(x ** q for x in xs)  # noqa: E731
    T = lambda q: sum(y * x ** q for x, y in zip(xs, ys))  # noqa: E731
    A, b = [[S(4), S(3), S(2)], [S(3), S(2), S(1)], [S(2), S(1), len(xs)]], [T(2), T(1), T(0)]

    def det(M):
        return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    D = det(A)
    ut = []
    for i in range(3):
        M = [r[:] for r in A]
        for r in range(3):
            M[r][i] = b[r]
        ut.append(det(M) / D)
    return ut


def r2(xs, ys, f):
    my = sum(ys) / len(ys)
    return 1 - sum((y - f(x)) ** 2 for x, y in zip(xs, ys)) / sum((y - my) ** 2 for y in ys)


# ====================================================================== GeoGebra-steg med skärmbilder
def tl(v):
    return ('%g' % v).replace('.', ',')


def img(fil, alt, maxw):
    return (f'<span class="fig"><img src="bilder/{fil}" alt="{alt}" loading="lazy" '
            f'style="width:100%;max-width:{maxw}px;height:auto"/></span>')


PERSP = img('geogebra-kalkylblad-perspektiv.png', 'GeoGebra Classic med menyn öppen. Inringat: 1 menyknappen, 2 Perspektiv, 3 Kalkylblad.', 340)
MENY = img('geogebra-tvavariabel-meny.png', 'Menyn under stapeldiagramknappen med Tvåvariabels regressionsanalys inringad.', 470)
GGJOBB = []   # skrivs till tools/ma2-regression-modeller-2026-12-10-geogebra.json


def gg(slug, xs, ys, beskr, xn, yn, modell, ekv, las, grad=None):
    """GeoGebra-stegen: kalkylblad, data, Tvåvariabels regressionsanalys, modell och ekvation (med skärmbilder)."""
    # Andragradsekvationen är lång och börjar efter gradlistan: bredare ring så att etiketten inte täcker slutet.
    GGJOBB.append(dict(slug=slug, x=xs, y=ys, modell=modell, **({'grad': grad, 'ekvBredd': 400} if grad else {})))
    n = len(xs)
    dec = ' Decimaltal kan skrivas med komma eller punkt; GeoGebra visar dem med punkt.' if any(v != int(v) for v in xs + ys) else ''
    if any(abs(v * 100 - round(v * 100)) > 1e-9 for v in xs + ys):
        dec += ' Kalkylbladet visar bara två decimaler, men GeoGebra räknar med alla decimaler du skrev.'
    val = f'<strong>{modell}</strong>'
    pot = (r' GeoGebra skriver potensmodellen som a•x^b. Det är samma modell som \(y=C\cdot x^a\): '
           r'GeoGebras a är \(C\) och GeoGebras b är exponenten \(a\).') if modell.startswith('Potens') else ''
    return [
        li(f'Öppna ett kalkylblad i GeoGebra för {beskr}',
           p('Gå till geogebra.org/classic. Klicka på menyknappen ☰ uppe till höger, välj <strong>Perspektiv</strong> och sedan <strong>Kalkylblad</strong>.'),
           PERSP),
        li(f'Skriv {beskr} i kolumnerna A och B',
           p(f'Skriv {xn} i kolumn A: {"; ".join(tl(v) for v in xs)}. Skriv {yn} i kolumn B på samma rader: {"; ".join(tl(v) for v in ys)}.{dec}'),
           p(f'Dra sedan med musen från A1 till B{n} så att båda kolumnerna blir blå.'),
           img(f'geogebra-{slug}-data.png', f'Kalkylbladet med {xn} i kolumn A och {yn} i kolumn B. A1–B{n} är blå och stapeldiagramknappen är inringad.', 380)),
        li('Välj Tvåvariabels regressionsanalys',
           p('Klicka på stapeldiagramknappen, den andra knappen i verktygsraden (1), och välj <strong>Tvåvariabels regressionsanalys</strong> (2).'),
           MENY),
        li(las, p(f'Välj {val} i listan Regressionsmodell (1){" och grad " + str(grad) + " i listan bredvid" if grad else ""}. GeoGebra ritar modellen bland punkterna och visar ekvationen (2): {ekv}.{pot}'),
           img(f'geogebra-{slug}-regression.png', f'Analysfönstret för {beskr} med modellen {modell}. Regressionsmodellen och ekvationen är inringade.', 690),
           img(f'geogebra-{slug}-ekvation.png', f'Listan Regressionsmodell med {modell} och ekvationen {ekv} inringade.', 640)),
    ]


def punktfig(pts, x0, x1, y0, y1, xt, yt, xl, yl, label, f=None):
    P = Plot(x0, x1, y0, y1, W=420, H=290, ml=52, mb=40, mr=40)
    P.axlar(xt, yt, xl, yl)
    if f:
        P.kurva(f, color=ORA, w=2)
    for x, y in pts:
        P.ut.append(cirkel(P.X(x), P.Y(y), 5, BLA, '#fff', 1.2))
    return P.svg(label)


def alt4(ratt, fel):
    """Flervalsalternativ där det rätta står på plats 2 eller 3 (aldrig först)."""
    ut = list(fel)
    ut.insert(1 if len(ratt) % 2 else 2, (ratt, None))
    return ut


# ====================================================================== korten
def bygg():
    # ------------------------------------------------------------------ nivå 1
    r = 'Linjär modell'
    K(VR, 1, p('Mira häller upp glas med saft från en dunk. I tabellen visas hur många deciliter saft som finns kvar efter \\(x\\) glas.')
      + tabell([r'\(x\) (glas)', '0', '1', '2', '3'], [['Saft kvar (dl)', '18', '15', '12', '9']], 360)
      + p('Vilken modelltyp passar exakt?'),
      [li('Räkna ändringen i varje steg', al('15-18=-3', '12-15=-3', '9-12=-3')),
       li(LINJ, p('Saften minskar med 3 dl för varje glas, så modellen är linjär: \\(y=-3x+18\\).'))],
      'En linjär modell passar exakt.', 'Minskar saften med lika mycket eller med lika stor andel för varje glas?', r, fmt='text',
      formaga=('begrepp',),
      alt=alt4(r, [('Exponentialmodell', 'Då skulle saften minska med samma andel. Men 15/18 och 9/12 är olika, medan minskningen alltid är 3 dl.'),
                   ('Andragradsmodell', 'Ändringen är redan lika stor i varje steg. Då behövs ingen andragradsterm.'),
                   ('Potensmodell', 'En potensmodell \\(y=Cx^a\\) ger \\(y=0\\) när \\(x=0\\). Här finns 18 dl från början.')]))

    r = 'Exponentialmodell'
    K(VR, 1, p('Ett läkemedel bryts ned i kroppen. I tabellen visas mängden läkemedel i blodet \\(x\\) timmar efter en dos.')
      + tabell([r'\(x\) (h)', '0', '1', '2', '3'], [['Mängd (mg)', '400', '200', '100', '50']], 360)
      + p('Vilken modelltyp passar exakt?'),
      [li('Jämför värdena med division', al(r'\frac{200}{400}=0{,}5', r'\frac{100}{200}=0{,}5', r'\frac{50}{100}=0{,}5')),
       li(EXPO, p('Mängden halveras varje timme: \\(y=400\\cdot0{,}5^x\\).'))],
      'En exponentialmodell passar exakt.', 'Dividera varje värde med värdet före. Vad ser du?', r, fmt='text', formaga=('begrepp',),
      alt=alt4(r, [('Linjär modell', 'Minskningen är 200, 100 och 50 mg och inte lika stor i varje steg.'),
                   ('Andragradsmodell', 'Värdena halveras i varje steg. Det är typiskt för en exponentialmodell, inte för en parabel.'),
                   ('Potensmodell', 'En potensmodell \\(y=Cx^a\\) kan inte ge 400 mg när \\(x=0\\).')]))

    K(JM, 1, p(r'Kostnaden \(y\) kr för att ladda en elbil i \(x\) minuter vid en snabbladdare beskrivs av modellen \(y=2{,}8x+15\).')
      + p('Beräkna kostnaden för 10 minuters laddning enligt modellen.'),
      [li(r'Sätt in \(x=10\) i \(y=2{,}8x+15\)', mt(r'y=2{,}8\cdot10+15=28+15=43'))],
      '10 minuters laddning kostar 43 kr.', 'Byt x mot 10 i modellen.', 43, enhet='kr', formaga=('procedur',))

    K(JM, 1, p(r'Antalet invånare i en ort \(x\) år efter 2020 beskrivs av modellen \(y=1\,500\cdot1{,}04^x\).')
      + p('Med hur många procent ökar antalet invånare per år enligt modellen?'),
      [li(r'Förändringsfaktorn är \(a=1{,}04\)', p('Antalet multipliceras med 1,04 varje år.')),
       li(r'\(1{,}04=1+0{,}04\)', p('Varje år tillkommer 0,04 = 4 % av förra årets antal.'))],
      'Antalet invånare ökar med 4 % per år.', 'Talet som upphöjs till x är förändringsfaktorn.', 4, enhet='%', formaga=('begrepp',))

    K(JM, 1, p(r'Snödjupet \(y\) cm \(x\) dagar efter den 1 mars beskrivs av modellen \(y=-0{,}6x+22\).')
      + p('Hur många centimeter minskar snödjupet per dag enligt modellen?'),
      [li(r'Riktningskoefficienten \(k=-0{,}6\) är ändringen per dag', p('Minustecknet betyder att snödjupet minskar.'))],
      'Snödjupet minskar med 0,6 cm per dag.', 'Vilket tal står framför x? Vad betyder tecknet?', 0.6, enhet='cm', formaga=('begrepp',))

    r = r'\(R^2=1\)'
    K(JM, 1, p(r'När GeoGebra anpassar en modell till mätpunkter visas förklaringsgraden \(R^2\).')
      + p('Vilket värde på förklaringsgraden betyder att alla punkter ligger exakt på modellens graf?'),
      [li(r'Förklaringsgraden ligger mellan \(0\) och \(1\)', p('Ju närmare 1, desto bättre följer modellen punkterna.')),
       li(r'\(R^2=1\) betyder perfekt anpassning', p('Alla punkter ligger då på grafen.'))],
      r'\(R^2=1\)', 'Förklaringsgraden är ett tal mellan 0 och 1.', r, fmt='text', formaga=('begrepp',),
      alt=[(r'\(R^2=0\)', 'Då förklarar modellen ingenting av hur punkterna varierar.'),
           (r'\(R^2=0{,}5\)', 'Då ligger punkterna en bra bit från grafen.'),
           (r, None),
           (r'\(R^2=100\)', 'Förklaringsgraden kan inte vara större än 1.')])

    pts = [(0, 70), (5, 51.4), (10, 37.7), (15, 27.7), (20, 20.3), (25, 14.9)]
    f = punktfig(pts, 0, 28, 0, 86, range(0, 29, 5), range(0, 81, 10), 'min', '°C',
                 'Punktdiagram: kaffets temperatur över rummets 70, 51, 38, 28, 20 och 15 grader efter 0 till 25 minuter')
    r = 'Exponentialmodell'
    K(VR, 1, p('I punktdiagrammet visas hur många grader varmare än rummet en kopp kaffe är \\(x\\) minuter efter att den hällts upp.') + f
      + p('Vilken modelltyp passar bäst?'),
      [li('Punkterna faller först snabbt och sedan allt långsammare', p('Kurvan planar ut mot noll utan att bli negativ.')),
       li(EXPO, mt(r'\frac{51{,}4}{70}\approx0{,}73,\qquad\frac{37{,}7}{51{,}4}\approx0{,}73'))],
      'En exponentialmodell passar bäst.', 'Minskar temperaturen lika mycket i varje steg, eller allt långsammare?', r, fmt='text',
      formaga=('begrepp',),
      alt=alt4(r, [('Linjär modell', 'Punkterna ligger inte på en rät linje: minskningen blir mindre och mindre.'),
                   ('Andragradsmodell', 'En parabel vänder och börjar öka igen. Kaffet blir inte varmare.'),
                   ('Potensmodell', 'En potensmodell \\(y=Cx^a\\) ger \\(y=0\\) eller ett oändligt värde vid \\(x=0\\). Här är värdet 70.')]))

    pts = [(10, 302), (15, 517), (20, 643), (25, 656), (30, 583), (35, 398)]
    f = punktfig(pts, 0, 43, 0, 860, range(0, 41, 5), range(0, 801, 100), 'kr', 'vinst',
                 'Punktdiagram: kioskens vinst per dag vid glasspriset 10 till 35 kr. Vinsten ökar först och minskar sedan')
    r = 'Andragradsmodell'
    K(VR, 1, p('En kiosk provar olika priser på en glass. I punktdiagrammet visas vinsten i kronor per dag för olika priser.') + f
      + p('Vilken modelltyp passar bäst?'),
      [li('Punkterna stiger, når ett högsta värde och sjunker igen', p('Punkterna bildar en båge.')),
       li(r'Andragradsmodell \(y=ax^2+bx+c\) med \(a<0\)', p('Grafen till en sådan modell är en parabel som vänder nedåt.'))],
      'En andragradsmodell passar bäst.', 'Hur ser formen ut? Fortsätter vinsten att öka?', r, fmt='text', formaga=('begrepp',),
      alt=alt4(r, [('Linjär modell', 'En linje kan inte både stiga och sjunka.'),
                   ('Exponentialmodell', 'En exponentialmodell antingen ökar hela tiden eller minskar hela tiden.'),
                   ('Potensmodell', 'En potensmodell \\(y=Cx^a\\) med \\(C>0\\) har inget högsta värde i mitten.')]))

    K(JM, 1, p(r'Antalet häger vid en sjö \(x\) år efter 2024 beskrivs av modellen \(y=200\cdot0{,}9^x\).')
      + p('Beräkna antalet häger 2026 enligt modellen.'),
      [li(r'2026 är \(x=2\). Sätt in i \(y=200\cdot0{,}9^x\)', mt(r'y=200\cdot0{,}9^2=200\cdot0{,}81=162'))],
      'Modellen ger 162 häger 2026.', 'Vilket värde har x år 2026?', 162, mr=True, formaga=('procedur',))

    r = 'Solrosen växer 4,5 cm per vecka.'
    K(JM, 1, p(r'Höjden \(y\) cm hos en solros \(x\) veckor efter sådden beskrivs av modellen \(y=4{,}5x+3\).')
      + p('Vad betyder talet 4,5 i modellen?'),
      [li(r'Riktningskoefficienten \(k=4{,}5\)', p('När \\(x\\) ökar med 1 ökar \\(y\\) med 4,5. Varje vecka blir solrosen 4,5 cm högre.')),
       li(r'Talet \(m=3\) är startvärdet', p('Solrosen var 3 cm när mätningarna började.'))],
      'Solrosen växer 4,5 cm per vecka.', 'Vad händer med y när x ökar med 1?', r, fmt='text', formaga=('begrepp',),
      alt=[('Solrosen var 4,5 cm när mätningarna började.', 'Startvärdet är talet 3, som står ensamt.'),
           (r, None),
           ('Solrosen växer 4,5 % per vecka.', 'En ökning i procent hör till en exponentialmodell. Här ökar höjden med lika många centimeter varje vecka.'),
           ('Solrosen blir 4,5 gånger högre varje vecka.', 'Då skulle 4,5 vara en förändringsfaktor i en exponentialmodell.')])

    r = 'Potensmodell'
    K(VR, 1, p(r'En kub har sidan \(x\) cm. Volymen \(y\) cm³ ska beskrivas som en funktion av \(x\).')
      + p('Vilken modelltyp beskriver sambandet?'),
      [li(r'Kubens volym: \(V=x\cdot x\cdot x=x^3\)', p('Sambandet är \\(y=x^3\\).')),
       li(r'Potensmodell \(y=C\cdot x^a\) med \(C=1\) och \(a=3\)', p('Variabeln står i basen och exponenten är fast.'))],
      'Sambandet är en potensmodell, \\(y=x^3\\).', 'Skriv volymen som en formel. Står x i basen eller i exponenten?', r, fmt='text',
      formaga=('begrepp', 'modellering'),
      alt=alt4(r, [('Linjär modell', 'Dubbelt så lång sida ger åtta gånger så stor volym, inte dubbelt så stor.'),
                   ('Exponentialmodell', 'I en exponentialmodell står x i exponenten, som i \\(2^x\\). Här står x i basen.'),
                   ('Andragradsmodell', 'Volymen innehåller \\(x^3\\), inte \\(x^2\\).')]))

    K(JM, 1, p(r'Linnea hänger vikter i en fjäder. Modellen \(y=3x+5\) beskriver fjäderns längd \(y\) cm när vikten är \(x\) hg. '
               r'Med vikten 4 hg mätte hon längden 19 cm.')
      + p('Hur mycket längre var den uppmätta längden än modellens värde?'),
      [li(r'Modellens värde: sätt in \(x=4\) i \(y=3x+5\)', mt(r'y=3\cdot4+5=17\ \text{cm}')),
       li(r'Skillnad: mätvärde \(-\) modellvärde', mt(r'19-17=2\ \text{cm}'))],
      'Den uppmätta längden var 2 cm längre än modellens värde.', 'Räkna först ut vad modellen ger för 4 hg.', 2,
      enhet='cm', formaga=('procedur',))

    # ------------------------------------------------------------------ nivå 2 (GeoGebra)
    xs, ys = [0, 1, 2, 3, 4, 5], [18.2, 24.9, 31.1, 38.0, 44.6, 50.8]
    k, m = lin(xs, ys)
    assert abs(k - 6.542857) < 1e-5 and abs(m - 18.242857) < 1e-5
    K(VR, 2, p('Emil värmer vatten i en kastrull och mäter temperaturen varje minut.')
      + tabell(['Tid (min)'] + [tl(v) for v in xs], [['Temperatur (°C)'] + [tl(v) for v in ys]], 440)
      + p('Gör en linjär regression. Med hur många grader ökar temperaturen per minut enligt modellen?'),
      gg('reg-vatten', xs, ys, 'Emils mätvärden', 'tiden', 'temperaturen', 'Linjär', 'y = 6.5429x + 18.2429',
         r'Välj Linjär och läs av \(k\) i \(y=kx+m\)')
      + [li(r'Riktningskoefficienten \(k\) är ökningen per minut', mt(r'k\approx6{,}54'))],
      'Temperaturen ökar med 6,54 °C per minut enligt modellen.', 'Ökningen per minut är riktningskoefficienten k.', 6.543,
      tol=0.005, mr=True, gg=True, formaga=('procedur', 'modellering'))

    xs, ys = [0, 1, 2, 3, 4, 5], [120, 97, 79, 63, 52, 41]
    a, b = exp_reg(xs, ys)
    assert abs(b - 0.80789) < 1e-4 and abs(a - 120.290) < 1e-2
    K(JM, 2, p('En kastrull med varm soppa svalnar. I tabellen visas hur många grader varmare än rummet soppan är.')
      + tabell(['Tid (min)'] + [tl(v) for v in xs], [['Grader över rummet'] + [tl(v) for v in ys]], 440)
      + p('Gör en exponentiell regression. Med hur många procent minskar temperaturskillnaden per minut enligt modellen?'),
      gg('reg-soppa', xs, ys, 'soppans temperaturer', 'tiden', 'temperaturskillnaden', 'Exponentiell C•a^x', 'y = 120.2903 · 0.8079^x',
         r'Välj Exponentiell och läs av förändringsfaktorn \(a\)')
      + [li(r'Förändringsfaktorn \(a\approx0{,}808\) ger minskningen \(1-a\)', mt(r'1-0{,}808=0{,}192=19{,}2\ \%'))],
      'Temperaturskillnaden minskar med 19,2 % per minut enligt modellen.', 'En förändringsfaktor under 1 betyder minskning. Hur mycket under 1 är den?',
      19.2, tol=0.05, enhet='%', mr=True, gg=True, formaga=('procedur', 'begrepp'))

    xs, ys = [1, 2, 3, 4, 5], [3.1, 12.2, 27.5, 48.6, 75.9]
    c, e = pot_reg(xs, ys)
    assert abs(e - 1.98757) < 1e-4
    K(VR, 2, p(r'Ett klot rullar nedför en lång ramp. I tabellen visas hur långt klotet har rullat efter \(x\) sekunder.')
      + tabell([r'\(x\) (s)'] + [tl(v) for v in xs], [['Sträcka (cm)'] + [tl(v) for v in ys]], 420)
      + p(r'Gör en potensregression \(y=C\cdot x^a\). Bestäm exponenten \(a\).'),
      gg('reg-klot', xs, ys, 'klotets sträckor', 'tiden', 'sträckan', 'Potensfunktion a•x^b', 'y = 3.0923x^1.9876', r'Välj Potensfunktion och läs av exponenten \(a\)')
      + [li(r'Potensmodell \(y=C\cdot x^a\) med \(a\approx1{,}99\)', p('Exponenten ligger nära 2. Sträckan växer nästan som kvadraten på tiden.'))],
      'Exponenten är \\(a\\approx1{,}99\\).', 'Exponenten är talet som x upphöjs till i GeoGebras ekvation.', 1.99,
      tol=0.01, mr=True, gg=True, formaga=('procedur',))

    xs, ys = [15, 18, 21, 24, 27, 30], [42, 55, 61, 74, 83, 95]
    k, m = lin(xs, ys)
    pro = k * 33 + m
    assert abs(pro - 104.533) < 1e-2
    K(JM, 2, p('En glasskiosk har noterat hur många glassar som säljs en eftermiddag vid olika temperaturer.')
      + tabell(['Temperatur (°C)'] + [tl(v) for v in xs], [['Sålda glassar'] + [tl(v) for v in ys]], 440)
      + p('Gör en linjär regression. Hur många glassar säljs vid 33 °C enligt modellen?'),
      gg('reg-glass', xs, ys, 'glasskioskens värden', 'temperaturen', 'antalet glassar', 'Linjär', 'y = 3.4476x − 9.2381',
         r'Välj Linjär och läs av \(y=kx+m\)')
      + [li(r'Sätt in \(x=33\) i \(y=3{,}4476x-9{,}2381\)', mt(r'y=3{,}4476\cdot33-9{,}2381\approx104{,}5')),
         li('Antalet glassar avrundas till ett heltal', p('Värdet 104,5 ligger mitt emellan 104 och 105 glassar.'))],
      'Modellen ger 104,5, det vill säga cirka 105 glassar vid 33 °C.', 'Bestäm modellen och sätt in x = 33.',
      104.53, tol=0.5, mr=True, gg=True, formaga=('procedur', 'modellering'))

    r = 'Andragradsmodell'
    K(VR, 2, p('I en turnering möter alla lag varandra en gång. I tabellen visas hur många matcher som spelas när \\(x\\) lag är med.')
      + tabell([r'\(x\) (lag)', '2', '3', '4', '5', '6'], [['Matcher', '1', '3', '6', '10', '15']], 380)
      + p('Vilken modelltyp passar exakt?'),
      [li('Första differenserna ökar', al('3-1=2', '6-3=3', '10-6=4', '15-10=5')),
       li('Andra differenserna är lika: \\(1\\) varje gång', p('Då passar en andragradsmodell exakt.')),
       li(r'Modellen: \(y=\dfrac{x(x-1)}{2}=0{,}5x^2-0{,}5x\)', mt(r'x=6:\ \frac{6\cdot5}{2}=15'))],
      'En andragradsmodell passar exakt.', 'Räkna differenserna mellan värdena, och sedan differenserna mellan dem.', r, fmt='text',
      formaga=('begrepp', 'resonemang'),
      alt=alt4(r, [('Linjär modell', 'Ökningen är 2, 3, 4 och 5. Den är inte lika stor i varje steg.'),
                   ('Exponentialmodell', 'Kvoterna 3, 2, 1,67 och 1,5 är inte lika.'),
                   ('Potensmodell', 'Ingen potens \\(Cx^a\\) ger exakt 1, 3, 6, 10 och 15.')]))

    K(VR, 2, p('Ett sparkonto ger samma ränta varje år. I tabellen visas saldot vid varje årsskifte.')
      + tabell(['År', '0', '1', '2', '3'], [['Saldo (kr)', '400', '440', '484', '532,40']], 380)
      + p('Med hur många procent ökar saldot per år?'),
      [li('Förändringsfaktorn: dividera med värdet året innan', al(r'\frac{440}{400}=1{,}1', r'\frac{484}{440}=1{,}1', r'\frac{532{,}40}{484}=1{,}1')),
       li(EXPO, p('Saldot multipliceras med 1,1 varje år. 1,1 = 1 + 0,10.'))],
      'Saldot ökar med 10 % per år.', 'Dividera ett års saldo med saldot året innan.', 10, enhet='%', mr=True, formaga=('procedur', 'begrepp'))

    K(JM, 2, p(r'Vattnet i en regntunna används till trädgården. Volymen \(y\) liter efter \(x\) dagar beskrivs av modellen \(y=-4{,}5x+171\).')
      + p('Efter hur många dagar är tunnan tom enligt modellen?'),
      [li(r'Tom tunna betyder \(y=0\)', mt(r'-4{,}5x+171=0')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{171}{4{,}5}=38'))],
      'Tunnan är tom efter 38 dagar.', 'Vilket värde har y när tunnan är tom?', 38, mr=True, formaga=('procedur', 'modellering'))

    K(JM, 2, p(r'Värdet \(y\) kr på en bil \(x\) år efter köpet beskrivs av modellen \(y=280\,000\cdot0{,}86^x\).')
      + p('Vad är bilen värd efter 3 år enligt modellen?'),
      [li(r'Sätt in \(x=3\) i \(y=280\,000\cdot0{,}86^x\)', mt(r'y=280\,000\cdot0{,}86^3\approx178\,096'))],
      'Bilen är värd 178' + ' ' + '096 kr efter 3 år.', 'Förändringsfaktorn 0,86 används en gång för varje år.', 178095.68,
      tol=1, enhet='kr', mr=True, formaga=('procedur',))

    xs, ys = [0, 1, 2, 3, 4, 5], [15, 21, 30, 42, 61, 85]
    kl, ml_ = lin(xs, ys)
    ae, be = exp_reg(xs, ys)
    rl, re_ = r2(xs, ys, lambda x: kl * x + ml_), r2(xs, ys, lambda x: ae * be ** x)
    assert re_ > rl and abs(rl - 0.94198) < 1e-4 and abs(re_ - 0.99972) < 1e-4
    r = 'Exponentialmodellen'
    K(JM, 2, p('En butik har sålt allt fler elcyklar. I tabellen visas antalet sålda elcyklar per år.')
      + tabell(['År', '0', '1', '2', '3', '4', '5'], [['Sålda elcyklar', '15', '21', '30', '42', '61', '85']], 420)
      + p('Gör en linjär och en exponentiell regression. Vilken modell följer värdena bäst?'),
      [li('Regressionerna i GeoGebra', p('Tvåvariabels regressionsanalys med de två modellerna ger:'),
          al(r'\text{Linjär: }y=13{,}77x+7{,}90,\quad R^2\approx0{,}942', r'\text{Exponentiell: }y=14{,}91\cdot1{,}417^x,\quad R^2\approx0{,}9997')),
       li(r'Jämför förklaringsgraden \(R^2\)', p('Exponentialmodellen har \\(R^2\\) närmast 1.')),
       li('Kontroll med kvoterna', mt(r'\frac{21}{15}=1{,}4,\quad\frac{30}{21}\approx1{,}43,\quad\frac{85}{61}\approx1{,}39') + p('Ökningen är nästan lika stor i procent varje år.'))],
      'Exponentialmodellen följer värdena bäst.', 'Jämför förklaringsgraden R² för modellerna.', r, fmt='text', mr=True, gg=True,
      formaga=('procedur', 'begrepp'),
      alt=[('Den linjära modellen', 'Ökningen blir större för varje år, så punkterna böjer uppåt bort från linjen. \\(R^2\\approx0{,}94\\).'),
           (r, None),
           ('Modellerna är lika bra', 'Förklaringsgraderna är 0,94 och 0,9997. Exponentialmodellen följer punkterna klart bättre.'),
           ('Det går inte att avgöra', 'Förklaringsgraden och kvoterna mellan värdena visar vilken modell som passar bäst.')])

    r = '15 år'
    K(JM, 2, p(r'Modellen \(y=6{,}5x-37\) beskriver vikten \(y\) kg hos en tonåring som funktion av åldern \(x\) år. '
               r'Modellen bygger på mätningar mellan 13 och 17 års ålder.')
      + p('För vilken ålder är det rimligt att använda modellen?'),
      [li(r'Modellen gäller där mätningarna gjordes: \(13\le x\le17\)', p('Utanför intervallet vet vi inte hur vikten ändras.')),
       li(r'Kontroll: \(x=2\) och \(x=40\)', al(r'6{,}5\cdot2-37=-24\ \text{kg}', r'6{,}5\cdot40-37=223\ \text{kg}') + p('Båda värdena är orimliga.'))],
      'Modellen är rimlig för 15 år.', 'Vilka åldrar bygger modellen på?', r, fmt='text', formaga=('resonemang', 'modellering'),
      alt=[('2 år', 'Modellen ger −24 kg. Den gäller bara för åldrarna i mätningarna.'),
           (r, None),
           ('40 år', 'Modellen ger 223 kg. En vuxen fortsätter inte att öka 6,5 kg per år.'),
           ('80 år', 'Långt utanför mätningarna. Modellen ger 483 kg.')])

    # ------------------------------------------------------------------ nivå 3
    xs, ys = [0, 1, 2, 3, 4, 5], [2.1, 3.0, 4.4, 6.2, 9.1, 13.0]
    a, b = exp_reg(xs, ys)
    x50 = math.log(50 / a) / math.log(b)
    assert abs(x50 - 8.682) < 1e-2
    K(JM, 3, p('En ny app laddas ned allt oftare. I tabellen visas antalet användare i tusental \\(x\\) månader efter lanseringen.')
      + tabell([r'\(x\) (månader)'] + [tl(v) for v in xs], [['Användare (tusental)'] + [tl(v) for v in ys]], 440)
      + p('Gör en exponentiell regression. Efter hur många månader har appen 50 000 användare enligt modellen?'),
      gg('reg-app', xs, ys, 'appens användare', 'månaderna', 'antalet användare', 'Exponentiell C•a^x', 'y = 2.0959 · 1.441^x',
         r'Välj Exponentiell och läs av \(y=C\cdot a^x\)')
      + [li(r'50 000 användare är \(y=50\) (tusental)', mt(r'2{,}0959\cdot1{,}441^x=50')),
         li('Lös ekvationen grafiskt i GeoGebra', p('Skriv <strong>f(x)=2.0959*1.441^x</strong> och <strong>y=50</strong> i inmatningsfältet och använd verktyget Skärning. '
                                                     'Skärningspunkten är \\((8{,}68;\\ 50)\\).'))],
      'Appen har 50' + ' ' + '000 användare efter 8,68 månader enligt modellen.', 'Användarna räknas i tusental. Vilket y-värde motsvarar 50 000?',
      8.68, tol=0.01, mr=True, gg=True, formaga=('procedur', 'modellering'))

    L15, E15 = 12 + 3 * 15, 11 * 1.2 ** 15
    K(JM, 3, p(r'Två modeller beskriver samma mätserie för \(0\le x\le5\): \(L(x)=12+3x\) och \(E(x)=11\cdot1{,}2^x\). '
               r'Inom mätningarna skiljer de sig lite.')
      + p(r'Hur stor är skillnaden mellan modellernas värden när \(x=15\)?'),
      [li('Sätt in \\(x=15\\) i båda modellerna', al(r'L(15)=12+3\cdot15=57', r'E(15)=11\cdot1{,}2^{15}\approx169{,}5')),
       li(r'Skillnad: \(E(15)-L(15)\)', mt(r'169{,}5-57=112{,}5')),
       li('Tolkning', p('Utanför mätningarna kan modeller som liknar varandra ge helt olika prognoser.'))],
      'Skillnaden är 112,5.', 'Räkna ut båda modellernas värden för x = 15.', round(E15 - L15, 2), tol=0.05, mr=True,
      formaga=('procedur', 'resonemang'))

    q = K(VR, 3, p(r'En potensmodell \(y=C\cdot x^a\) går genom punkterna \((1,\ 5)\) och \((2,\ 40)\).')
          + p(r'Bestäm \(C\) och \(a\).'),
          [li(r'Punkten \((1,\ 5)\): \(1^a=1\)', mt(r'C\cdot1^a=5\quad\Rightarrow\quad C=5')),
           li(r'Punkten \((2,\ 40)\) med \(C=5\)', al(r'5\cdot2^a=40', r'2^a=8=2^3', r'a=3')),
           li('Kontroll', mt(r'5\cdot2^3=40'))],
          r'\(C=5\) och \(a=3\), det vill säga \(y=5x^3\).', 'Börja med punkten där x = 1. Vad blir 1 upphöjt till något tal?',
          [5, 3], formaga=('procedur', 'begrepp'))
    ordnad(q, [5, 3], ['C', 'a'])

    xs, ys = [10, 15, 20, 25, 30, 35], [302, 517, 643, 656, 583, 398]
    A, B, C = poly2(xs, ys)
    xm = -B / (2 * A)
    assert abs(xm - 23.488) < 1e-2
    K(JM, 3, p('En kiosk har provat olika priser på en glass. I tabellen visas vinsten per dag.')
      + tabell(['Pris (kr)'] + [tl(v) for v in xs], [['Vinst (kr)'] + [tl(v) for v in ys]], 440)
      + p('Anpassa en andragradsmodell. Vilket pris ger störst vinst enligt modellen?'),
      gg('reg-kiosk', xs, ys, 'kioskens priser och vinster', 'priset', 'vinsten', 'Polynom', 'y = −1.9971x² + 93.82x − 437.7714',
         r'Välj Polynom av grad 2 och läs av \(y=ax^2+bx+c\)', grad=2)
      + [li(r'Symmetrilinjen \(x=-\dfrac{b}{2a}\) går genom maximipunkten', mt(r'x=-\frac{93{,}82}{2\cdot(-1{,}9971)}\approx23{,}5'))],
      'Priset 23,49 kr ger störst vinst enligt modellen. I kassan blir det 23,50 kr.', 'Den största vinsten finns där parabeln vänder.', round(xm, 2), tol=0.05,
      enhet='kr', mr=True, gg=True, formaga=('problemlösning', 'modellering'))

    td = math.log(2) / math.log(1.15)
    K(JM, 3, p(r'Antalet rådjur i ett skogsområde beskrivs av modellen \(y=250\cdot1{,}15^x\), där \(x\) är antalet år efter 2025.')
      + p('Hur många år tar det innan antalet rådjur har fördubblats enligt modellen?'),
      [li('Fördubbling: \\(y=2\\cdot250=500\\)', mt(r'250\cdot1{,}15^x=500\quad\Rightarrow\quad1{,}15^x=2')),
       li(r'Lös \(1{,}15^x=2\) med logaritmer eller grafiskt', mt(r'x=\frac{\lg2}{\lg1{,}15}\approx4{,}96')),
       li('Startvärdet påverkar inte fördubblingstiden', p('Samma förändringsfaktor ger fördubbling på 4,96 år oavsett startvärde.'))],
      'Antalet har fördubblats efter 4,96 år, knappt 5 år.',
      'Vilket tal ska 1,15 upphöjt till x bli för att antalet ska bli dubbelt så stort?', round(td, 2), tol=0.01,
      mr=True, gg=True, formaga=('procedur', 'modellering'))

    # ------------------------------------------------------------------ nivå 4
    xs, ys = [0, 1, 2, 3, 4, 5], [3.2, 4.4, 6.5, 9.4, 13.6, 19.5]
    a, b = exp_reg(xs, ys)
    kl, ml_ = lin(xs, ys)
    assert r2(xs, ys, lambda x: a * b ** x) > r2(xs, ys, lambda x: kl * x + ml_)
    y8 = a * b ** 8
    K(JM, 4, p('Antalet bakterier i en odling räknas varje timme. I tabellen visas antalet i tusental.')
      + tabell([r'\(x\) (h)'] + [tl(v) for v in xs], [['Bakterier (tusental)'] + [tl(v) for v in ys]], 440)
      + p('Gör en linjär och en exponentiell regression. Välj den modell som har högst förklaringsgrad. '
          'Hur många tusen bakterier förutsäger den modellen efter 8 timmar?'),
      [li('Två regressioner i GeoGebra', al(r'\text{Linjär: }y=%s x+%s,\quad R^2\approx%s' % (tl(round(kl, 3)).replace(',', '{,}'), tl(round(ml_, 3)).replace(',', '{,}'), tl(round(r2(xs, ys, lambda x: kl * x + ml_), 3)).replace(',', '{,}')),
                                               r'\text{Exponentiell: }y=%s\cdot%s^x,\quad R^2\approx%s' % (tl(round(a, 3)).replace(',', '{,}'), tl(round(b, 4)).replace(',', '{,}'), tl(round(r2(xs, ys, lambda x: a * b ** x), 4)).replace(',', '{,}')))),
       li(r'Exponentialmodellen har \(R^2\) närmast 1', p('Den väljs för prognosen.')),
       li(r'Sätt in \(x=8\)', mt(r'y=%s\cdot%s^8\approx%s' % (tl(round(a, 3)).replace(',', '{,}'), tl(round(b, 4)).replace(',', '{,}'), tl(round(y8, 1)).replace(',', '{,}')))),
       li('Rimlighet', p('8 timmar ligger tre timmar efter mätningarna. Prognosen bygger på att tillväxten fortsätter på samma sätt.'))],
      f'Exponentialmodellen förutsäger {tl(round(y8, 1))} tusen bakterier efter 8 timmar.',
      'Jämför R² för båda modellerna. Använd sedan den bästa modellen.', round(y8, 1), tol=0.5, mr=True, gg=True,
      formaga=('problemlösning', 'modellering'))

    q = K(VR, 4, p(r'En exponentialmodell \(y=C\cdot a^x\) ger \(y=72\) när \(x=2\) och \(y=243\) när \(x=5\).')
          + p(r'Bestäm \(C\) och \(a\).'),
          [li(r'Dividera värdena: \(C\) tar ut sig', mt(r'\frac{C\cdot a^5}{C\cdot a^2}=\frac{243}{72}\quad\Rightarrow\quad a^3=3{,}375')),
           li(r'Lös \(a^3=3{,}375\)', mt(r'a=\sqrt[3]{3{,}375}=1{,}5')),
           li(r'Sätt in \(a=1{,}5\) i \(C\cdot a^2=72\)', mt(r'C=\frac{72}{1{,}5^2}=\frac{72}{2{,}25}=32')),
           li('Kontroll', mt(r'32\cdot1{,}5^5=32\cdot7{,}59375=243'))],
          r'\(C=32\) och \(a=1{,}5\).', 'Dividera det ena uttrycket med det andra, så försvinner C.', [32, 1.5], mr=True,
          formaga=('problemlösning', 'procedur'))
    ordnad(q, [32, 1.5], ['C', 'a'])

    f = lambda x: 40 * 1.1 ** x - 40 - 6 * x  # noqa: E731
    lo, hi = 5.0, 15.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    xs_ = round(lo, 2)
    assert abs(xs_ - 8.89) < 1e-9
    K(JM, 4, p(r'Två modeller för antalet medlemmar i en förening \(x\) år efter starten är \(L(x)=40+6x\) och \(E(x)=40\cdot1{,}1^x\). '
               r'Båda ger 40 medlemmar vid starten.')
      + p('Efter hur många år ger modellerna samma antal medlemmar igen?'),
      [li(r'Sätt modellerna lika: \(40\cdot1{,}1^x=40+6x\)', p('Ekvationen går inte att lösa med de vanliga metoderna. Lös den grafiskt.')),
       li('Lös ekvationen grafiskt', p('Rita \\(L(x)\\) och \\(E(x)\\) i GeoGebra och använd verktyget Skärning. '
                                       'Graferna skär varandra i \\(x=0\\) och i \\(x\\approx8{,}89\\).')),
       li('Tolkning', p('Först ger den linjära modellen fler medlemmar. Efter 8,89 år går exponentialmodellen förbi.'))],
      'Modellerna ger samma antal igen efter 8,89 år.', 'Sätt modellerna lika och lös ekvationen grafiskt. En lösning är x = 0.', xs_,
      tol=0.01, mr=True, gg=True, formaga=('problemlösning', 'procedur'))

    # ------------------------------------------------------------------ nivå 5
    xs, ys = [0.387, 0.723, 1, 1.524, 5.203], [0.241, 0.615, 1, 1.881, 11.86]
    c, e = pot_reg(xs, ys)
    ts = c * 9.537 ** e
    assert abs(e - 1.49936) < 1e-4 and abs(ts - 29.42) < 0.05
    q = K(VR, 5, p(r'I tabellen visas medelavståndet \(x\) till solen (i astronomiska enheter, AU) och omloppstiden \(y\) (i år) för fem planeter.')
          + tabell(['Planet', 'Merkurius', 'Venus', 'Jorden', 'Mars', 'Jupiter'],
                   [[r'\(x\) (AU)', '0,387', '0,723', '1', '1,524', '5,203'], [r'\(y\) (år)', '0,241', '0,615', '1', '1,881', '11,86']], 460)
          + p(r'a) Gör en potensregression \(y=C\cdot x^a\). Bestäm \(a\).')
          + p('b) Saturnus medelavstånd till solen är 9,537 AU. Bestäm Saturnus omloppstid enligt modellen.'),
          gg('reg-kepler', xs, ys, 'planeternas avstånd och omloppstider', 'avstånden', 'omloppstiderna', 'Potensfunktion a•x^b', 'y = 1.0002x^1.4994',
             r'Välj Potensfunktion och läs av \(y=C\cdot x^a\)')
          + [li(r'a) Exponenten \(a\approx1{,}50\)', p('Omloppstiden växer som avståndet upphöjt till 1,5. Det är Keplers tredje lag.')),
             li(r'b) Sätt in \(x=9{,}537\)', mt(r'y=1{,}0002\cdot9{,}537^{1{,}4994}\approx29{,}4\ \text{år}'))],
          'a) \\(a\\approx1{,}50\\). b) Saturnus omloppstid är 29,4 år.', 'Avstånd och tid står i tabellen. Använd modellen för Saturnus avstånd.',
          [1.5, 29.4], mr=True, gg=True, formaga=('modellering', 'problemlösning'))
    ordnad(q, [1.5, 29.4], ['a', 'omloppstid'])
    q['tolerans'] = [0.01, 0.1]
    q['svarEnhet'] = [None, 'år']

    A2, B2, C2 = -0.25, 1.1, 1.8
    for x, y in [(0, 1.8), (2, 3.0), (4, 2.2)]:
        assert abs(A2 * x * x + B2 * x + C2 - y) < 1e-12
    xt = 2.2 + math.sqrt(2.2 ** 2 + 7.2)
    q = K(VR, 5, p(r'En boll kastas snett uppåt. Bollens höjd är 1,8 m när den lämnar handen, 3,0 m när den har kommit 2 m bort '
                   r'och 2,2 m när den har kommit 4 m bort. Höjden \(y\) m beskrivs av en andragradsmodell \(y=ax^2+bx+c\), '
                   r'där \(x\) m är avståndet längs marken.')
          + p('Bestäm bollens största höjd och hur långt bort bollen landar på marken.'),
          [li(r'Sätt in punkterna \((0;\ 1{,}8)\), \((2;\ 3{,}0)\) och \((4;\ 2{,}2)\)', al(r'c=1{,}8', r'4a+2b+1{,}8=3{,}0', r'16a+4b+1{,}8=2{,}2')),
           li('Lös ekvationssystemet', al(r'4a+2b=1{,}2\quad\Rightarrow\quad b=0{,}6-2a', r'16a+4(0{,}6-2a)=0{,}4', r'8a=-2\quad\Rightarrow\quad a=-0{,}25,\ b=1{,}1')),
           li(r'Största höjden på symmetrilinjen \(x=-\dfrac{b}{2a}\)', al(r'x=-\frac{1{,}1}{2\cdot(-0{,}25)}=2{,}2', r'y=-0{,}25\cdot2{,}2^2+1{,}1\cdot2{,}2+1{,}8=3{,}01')),
           li(r'Landning: \(-0{,}25x^2+1{,}1x+1{,}8=0\). Normalform \(x^2-4{,}4x-7{,}2=0\)',
              p(r'pq-formeln: \(x=-\dfrac p2\pm\sqrt{\left(\dfrac p2\right)^2-q}\)'),
              mt(r'x=2{,}2\pm\sqrt{2{,}2^2+7{,}2}=2{,}2\pm\sqrt{12{,}04}')),
           li(r'Bara den positiva roten gäller', mt(r'x=2{,}2+3{,}47\approx5{,}67') + p('Den negativa roten ligger bakom kastaren.'))],
          'Den största höjden är 3,01 m, och bollen landar 5,67 m bort.', 'Punkten där x = 0 ger c direkt. Sätt sedan in de två andra punkterna.',
          [3.01, round(xt, 2)], mr=True, formaga=('problemlösning', 'modellering'))
    ordnad(q, [3.01, round(xt, 2)], ['största höjd', 'landningsavstånd'])
    q['tolerans'] = [0.01, 0.01]
    q['svarEnhet'] = ['m', 'm']


bygg()
if '--geogebra' in sys.argv:
    import json
    (ROOT / 'tools' / 'ma2-regression-modeller-2026-12-10-geogebra.json').write_text(
        json.dumps({'jobs': GGJOBB}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(GGJOBB), 'GeoGebra-jobb')
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
