r"""Påfyllnad Ma2 linjär regression (10 december 2026), omgång 40 i den löpande Ma2-påfyllnaden.

Området hade 57 kort. Här läggs 32 handskrivna, självrättande kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2): värden och tolkning av k och m i givna modeller, avläsning av regressionslinjer i punktdiagram,
korrelationskoefficientens tecken och styrka, korrelation och orsak, r = 0 vid ett samband som inte är linjärt,
avvikande mätvärden, linjär regression och r i GeoGebra (fyra kort med skärmbilder), modellens giltighetsområde,
två modeller som ger samma värde, byte av enhet i en modell, vinstgräns ur en kostnadsregression och en hemgjord
termometerskala. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_LINJAR_REGRESSION_2026-12-10.md.

  python tools/bygg-ma2-linjar-regression-2026-12-10.py [--skriv] [--geogebra]
"""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from ma2_omgang_hjalp import Omgang, K2BC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, cirkel, BLA, ORA  # noqa: E402

# Hjälpfunktionerna (lin, tl, img, gg, punktfig, alt4) från omgång 37, utan dess kort.
_src = (HERE / 'bygg-ma2-regression-modeller-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_src = _src.replace("G = Omgang(", "_G0 = (").replace("K = G.K", "")
_ns = {'__file__': str(HERE / 'bygg-ma2-regression-modeller-2026-12-10.py'), '__name__': 'reg37'}
exec(compile(_src, 'reg37', 'exec'), _ns)
lin, tl, img, gg, punktfig, alt4, GGJOBB = (_ns[n] for n in ('lin', 'tl', 'img', 'gg', 'punktfig', 'alt4', 'GGJOBB'))

ROOT = HERE.parent
G = Omgang('linjar_regression', 4, K2BC, 'ma2 linjär regression 2026-12-10')
K = G.K
BA, TO, KO = 'Bestämma och använda regressionsmodellen', 'Tolka regressionsmodellen', 'Korrelation och avvikande värden'


def r_(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)))


def d(v, n=2):
    """Avrundat tal med decimalkomma i LaTeX."""
    return f'{v:.{n}f}'.replace('.', '{,}')


def tx(v, n=2):
    """Avrundat tal med decimalkomma i text."""
    return f'{v:.{n}f}'.replace('.', ',').replace('-', '−')


def UT(*a, svar, **kw):
    q = K(*a, svar, **kw)
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=0, svarFormat='uttryck')
    return q


def rad(xn, yn, xs, ys, bredd=420):
    return tabell([xn] + [tl(v) for v in xs], [[yn] + [tl(v) for v in ys]], bredd)


def ggsteg(slug, xs, ys, beskr, xn, yn, k, m, rbild=False):
    """GeoGebra-stegen med skärmbilder och ekvationen som GeoGebra visar (två decimaler)."""
    g4 = lambda v: f'{v:.4f}'.rstrip('0').rstrip('.')  # noqa: E731  (som GeoGebra: fyra decimaler utan nollor sist)
    ekv = f'y = {g4(k)}x {"+" if m >= 0 else "−"} {g4(abs(m))}'
    steg = gg(slug, xs, ys, beskr, xn, yn, 'Linjär', ekv, f'Välj Linjär och läs av modellen för {beskr}')
    GGJOBB[-1]['r'] = rbild
    if rbild:
        steg.append(li(r'Läs av korrelationskoefficienten \(r\)',
                       p('Klicka på knappen Σx (3 i bilden ovan). Då visas en tabell med statistik, och korrelationskoefficienten står på raden r.'),
                       img(f'geogebra-{slug}-r.png', f'Statistiktabellen för {beskr} med raden r inringad.', 300)))
    return steg


def bygg():
    # ================================================================== nivå 1
    K(BA, 1, p(r'Ett kafé har undersökt sambandet mellan dagens temperatur \(x\) °C och antalet sålda varma drycker \(y\). '
               r'En linjär regression gav modellen \(y=-4{,}2x+130\).')
      + p('Hur många varma drycker säljer kaféet en dag när det är 5 °C enligt modellen?'),
      [li(r'Sätt in \(x=5\) i \(y=-4{,}2x+130\)', mt(r'y=-4{,}2\cdot5+130=-21+130=109'))],
      'Kaféet säljer 109 varma drycker.', 'Byt x mot 5 i modellen.', 109, mr=False, enhet='drycker', formaga=('procedur',))

    K(TO, 1, p(r'Vikten \(y\) kg hos en hundvalp \(x\) veckor efter födseln beskrivs av regressionsmodellen '
               r'\(y=0{,}35x+0{,}9\) för \(2\le x\le12\).')
      + p('Hur många kilogram ökar valpens vikt per vecka enligt modellen?'),
      [li(r'Riktningskoefficienten i \(y=kx+m\) är ändringen per steg i \(x\)',
          p(r'Här är \(k=0{,}35\). När \(x\) ökar med 1 vecka ökar \(y\) med 0,35 kg.'))],
      'Valpens vikt ökar med 0,35 kg per vecka.', 'Vilket tal står framför x?', 0.35, mr=False, enhet='kg', formaga=('begrepp',))

    r = 'Vattennivån var 48 cm över det normala när mätningarna började.'
    K(TO, 1, p(r'Vattennivån \(y\) cm över det normala i en sjö \(x\) dagar efter ett skyfall beskrivs av regressionsmodellen '
               r'\(y=-1{,}5x+48\).')
      + p('Vad betyder talet 48?'),
      [li(r'Talet \(m\) i \(y=kx+m\) är värdet när \(x=0\)', mt(r'y=-1{,}5\cdot0+48=48')),
       li('Tolka i sammanhanget', p(r'\(x=0\) är dagen då mätningarna började. Då låg vattnet 48 cm över det normala.'))],
      r, 'Vad blir y när x = 0?', r, fmt='text', mr=False, formaga=('begrepp',),
      alt=alt4(r, [('Vattennivån sjunker med 48 cm per dag.', 'Det är talet −1,5 framför x som anger ändringen per dag.'),
                   ('Efter 48 dagar är vattennivån normal igen.', 'Vattnet är normalt när y = 0, och det händer när x = 32.'),
                   ('Det regnade 48 mm under skyfallet.', 'Modellen säger inget om regnmängden. Talet 48 är y när x = 0.')]))

    bil = [(1, 210), (2, 190), (3, 172), (4, 160), (5, 138), (6, 125), (7, 104), (8, 95)]
    f = punktfig(bil, 0, 9.6, 0, 270, range(0, 10), range(0, 241, 40), 'år', 'tkr',
                 'Punktdiagram: åtta punkter som faller nästan längs en rät linje från 210 vid 1 år till 95 vid 8 år')
    r = r'\(r=-0{,}98\)'
    K(KO, 1, p('I punktdiagrammet visas åldern \\(x\\) år och priset \\(y\\) tusen kronor för åtta begagnade bilar av samma modell.') + f
      + p('Vilken korrelationskoefficient passar bäst till diagrammet?'),
      [li(r'Tecknet på \(r\): punkterna faller', p(r'När åldern ökar minskar priset. Då är \(r\) negativ.')),
       li(r'Styrkan: punkterna ligger nära en rät linje, så \(r\) är nära \(-1\)',
          p(r'Av alternativen passar \(r=-0{,}98\). GeoGebra ger \(r\approx-0{,}998\) för punkterna.'))],
      r'\(r=-0{,}98\) passar bäst.', 'Faller eller stiger punkterna? Ligger de nära en rät linje?', r, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=alt4(r, [(r'\(r=0{,}98\)', 'Punkterna faller. Då är korrelationen negativ, inte positiv.'),
                   (r'\(r=-0{,}2\)', 'Punkterna ligger mycket nära en rät linje. Ett r nära 0 betyder ett svagt samband.'),
                   (r'\(r=0\)', 'r = 0 betyder att det inte finns något linjärt samband. Här finns ett tydligt.')]))

    r = 'Ett starkt negativt samband: mer tid med mobilen hänger ihop med mindre sömn.'
    K(KO, 1, p(r'En undersökning bland gymnasieelever gav korrelationskoefficienten \(r=-0{,}85\) mellan antalet timmar '
               'med mobilen på kvällen och antalet timmar sömn.')
      + p('Vilken beskrivning stämmer?'),
      [li(r'Tecknet: \(r<0\)', p('Ett negativt r betyder att sömnen minskar när mobiltiden ökar.')),
       li(r'Styrkan: \(r=-0{,}85\) ligger nära \(-1\)', p('Punkterna ligger ganska nära en fallande linje. Sambandet är starkt.'))],
      r, 'Vad säger tecknet på r? Hur nära −1 eller 1 är talet?', r, fmt='text', mr=False, formaga=('begrepp',),
      alt=alt4(r, [('Ett svagt negativt samband: mobiltiden påverkar sömnen lite.', '−0,85 ligger nära −1, så sambandet är starkt.'),
                   ('Ett starkt positivt samband: mer tid med mobilen hänger ihop med mer sömn.', 'r är negativ. Då minskar sömnen när mobiltiden ökar.'),
                   ('Inget samband, eftersom korrelationskoefficienten är negativ.', 'Ett negativt r betyder ett fallande samband, inte att sambandet saknas.')]))

    r = 'Äldre barn har både större fötter och läser bättre.'
    K(KO, 1, p('Bland barn mellan 6 och 12 år finns en stark positiv korrelation mellan skostorlek och resultat på ett läsprov.')
      + p('Vilken förklaring är rimligast?'),
      [li(r'Ett starkt \(r\) visar ett samband, inte en orsak', p('Korrelationen säger inget om att det ena orsakar det andra.')),
       li('Leta efter något som påverkar båda', p('Åldern: äldre barn har större fötter och har också läst längre.'))],
      r, 'Finns det något tredje som påverkar både skostorlek och läsförmåga?', r, fmt='text', mr=False, formaga=('resonemang',),
      alt=alt4(r, [('Stora fötter gör att barn läser bättre.', 'En korrelation visar inte att det ena orsakar det andra.'),
                   ('Barn som läser mycket får fötter som växer snabbare.', 'Det finns inget som tyder på att läsning påverkar fötterna.'),
                   ('Sambandet måste vara en slump eftersom korrelationen är positiv.', 'Ett positivt r betyder bara att båda värdena ökar samtidigt.')]))

    ov = [(1, 13), (2, 22), (3, 24), (4, 31), (5, 33), (6, 42), (7, 44), (9, 56)]
    f = punktfig(ov, 0, 10.6, 0, 69, range(0, 11), range(0, 61, 10), 'h', 'poäng',
                 'Punktdiagram med åtta punkter och en rät linje från 10 poäng vid 0 timmar till 60 poäng vid 10 timmar',
                 f=lambda x: 5 * x + 10)
    K(BA, 1, p('I punktdiagrammet visas hur många timmar \\(x\\) några elever övade inför ett prov och hur många poäng \\(y\\) de fick. '
               'Den räta linjen är regressionslinjen.') + f
      + p('Använd linjen för att bestämma poängen för en elev som övade 8 timmar.'),
      [li(r'Gå upp från \(x=8\) till linjen och läs av \(y\)', p('Linjen går genom rutkrysset där x = 8 och y = 50.')),
       li(r'Kontroll med linjens ekvation \(y=5x+10\)', p('Linjen går genom (0, 10) och stiger 5 poäng per timme.'),
          mt(r'y=5\cdot8+10=50'))],
      'Eleven får 50 poäng enligt linjen.', 'Läs av på linjen, inte vid närmaste punkt.', 50, mr=False, enhet='poäng',
      formaga=('procedur',))

    gu = [(0, 11), (2, 13), (4, 19), (6, 21), (8, 27), (10, 29)]
    f = punktfig(gu, 0, 11.6, 0, 40, range(0, 12), range(0, 36, 5), 'dagar', 'cm',
                 'Punktdiagram med sex punkter som stiger från 11 cm vid dag 0 till 29 cm vid dag 10, och en rät linje bland dem',
                 f=lambda x: 2 * x + 10)
    r = r'\(y=2x+10\)'
    K(TO, 1, p('I punktdiagrammet visas längden \\(y\\) cm hos en gurka \\(x\\) dagar efter att den började växa, tillsammans med regressionslinjen.') + f
      + p('Vilken ekvation har regressionslinjen?'),
      [li(r'\(m\) är linjens värde när \(x=0\)', p('Linjen skär y-axeln vid 10.')),
       li(r'\(k\) är ökningen per dag', mt(r'k=\frac{30-10}{10-0}=2'))],
      r'Regressionslinjen är \(y=2x+10\).', 'Var skär linjen y-axeln? Stiger eller faller den?', r, fmt='text', mr=False,
      formaga=('begrepp',),
      alt=alt4(r, [(r'\(y=-2x+30\)', 'Linjen stiger. Då är k positiv.'),
                   (r'\(y=10x+2\)', 'Här har k och m bytt plats. Linjen skär y-axeln vid 10, inte vid 2.'),
                   (r'\(y=2x+30\)', 'Linjen skär y-axeln vid 10. Värdet 30 nås först vid x = 10.')]))

    K(BA, 1, p(r'Antalet följare \(y\) på en ny kanal \(x\) dagar efter starten beskrivs av regressionsmodellen '
               r'\(y=35x+420\) för \(0\le x\le60\).')
      + p('Hur många följare har kanalen efter 30 dagar enligt modellen?'),
      [li(r'Sätt in \(x=30\) i \(y=35x+420\)', mt(r'y=35\cdot30+420=1\,050+420=1\,470'))],
      'Kanalen har 1 470 följare efter 30 dagar.', 'Byt x mot 30 i modellen.', 1470, mr=False, enhet='följare',
      formaga=('procedur',))

    r = '7 månader'
    K(TO, 1, p('En regressionsmodell för vikten hos en hund bygger på mätningar när hunden var mellan 2 och 12 månader gammal.')
      + p('För vilken ålder är modellens värde mest pålitligt?'),
      [li(r'Modellen bygger på mätningar för \(2\le x\le12\) månader', p('Inom det intervallet finns mätvärden som visar att linjen stämmer.')),
       li('Långt utanför mätningarna är modellen osäker', p('En hund växer inte lika mycket hela livet. 7 månader ligger mitt i intervallet.'))],
      'Modellen är mest pålitlig för 7 månader.', 'Vilka åldrar bygger modellen på?', r, fmt='text', mr=False, formaga=('resonemang',),
      alt=alt4(r, [('3 år', '3 år = 36 månader ligger långt utanför mätningarna. Hunden har slutat växa.'),
                   ('0 månader', 'Det finns inga mätningar för nyfödda valpar.'),
                   ('10 år', 'Modellen skulle ge en orimligt tung hund. Den gäller bara för 2–12 månader.')]))

    r = r'\(r=-0{,}91\)'
    K(KO, 1, p('Fyra undersökningar gav korrelationskoefficienterna nedan.')
      + p('Vilken visar det starkaste linjära sambandet?'),
      [li(r'Styrkan avgörs av hur nära \(r\) är \(1\) eller \(-1\)', p('Tecknet säger bara om sambandet stiger eller faller.')),
       li(r'Jämför avstånden till \(\pm1\)', p(r'\(-0{,}91\) ligger 0,09 från \(-1\). \(0{,}85\) ligger 0,15 från 1.'))],
      r'\(r=-0{,}91\) visar det starkaste sambandet.', 'Bortse från tecknet. Vilket tal ligger närmast 1?', r, fmt='text',
      mr=False, formaga=('begrepp',),
      alt=[(r'\(r=0{,}62\)', 'Ett måttligt samband. Både 0,85 och −0,91 ligger närmare ±1.'),
           (r'\(r=0{,}85\)', 'Starkt, men −0,91 ligger ännu närmare −1. Ett negativt tecken gör inte sambandet svagare.'),
           (r, None),
           (r'\(r=-0{,}30\)', 'Det är ett svagt samband, eftersom −0,30 ligger långt från −1.')])

    ba = [(1, 85), (2, 73), (3, 69), (4, 58), (5, 54), (6, 43), (7, 39), (8, 28), (9, 24)]
    # Linjen slutar vid x = 10 så att den inte når axeltiteln h (granska-svg).
    P = Plot(0, 10.6, 0, 108, W=420, H=290, ml=52, mb=40, mr=40)
    P.axlar(range(0, 11), range(0, 101, 10), 'h', '%')
    P.kurva(lambda x: 90 - 7.5 * x, 0, 10, color=ORA, w=2)
    for x, y in ba:
        P.ut.append(cirkel(P.X(x), P.Y(y), 5, BLA, '#fff', 1.2))
    f = P.svg('Punktdiagram med nio punkter och en fallande rät linje från 90 procent vid 0 timmar till 15 procent vid 10 timmar')
    K(BA, 1, p('I punktdiagrammet visas batterinivån \\(y\\) % i en mobil \\(x\\) timmar efter att den laddats full, tillsammans med regressionslinjen.') + f
      + p('Hur många procentenheter minskar batterinivån per timme enligt linjen?'),
      [li('Välj två punkter på linjen där den går genom rutkryss', p('Linjen går genom (0, 90) och (4, 60).')),
       li(r'Riktningskoefficienten \(k=\dfrac{\Delta y}{\Delta x}\)', mt(r'k=\frac{60-90}{4-0}=\frac{-30}{4}=-7{,}5')),
       li('Tolka minustecknet', p('Batterinivån minskar med 7,5 procentenheter per timme.'))],
      'Batterinivån minskar med 7,5 procentenheter per timme.', 'Läs av två punkter långt ifrån varandra på linjen.',
      7.5, mr=False, enhet='procentenheter', formaga=('procedur',))

    # ================================================================== nivå 2
    xs, ys = [2, 5, 8, 11, 14, 17], [3.1, 6.0, 8.6, 11.9, 14.3, 17.2]
    k, m = lin(xs, ys)
    q = K(BA, 2, p('I tabellen visas hur tjock isen var på en sjö \\(x\\) dagar efter att den började lägga sig.')
          + rad(r'\(x\) (dagar)', 'Is (cm)', xs, ys)
          + p('Bestäm en linjär regressionsmodell \\(y=kx+m\\) för istjockleken.'),
          ggsteg('lr-is', xs, ys, 'istjockleken', 'dagarna', 'istjockleken', k, m)
          + [li(r'Modellen \(y=kx+m\) med två decimaler', mt(rf'y={d(k)}x+{d(m)}'),
                p(r'Isen växer med cirka 0,94 cm per dag, och \(m\) är modellens värde vid \(x=0\).'))],
          rf'Modellen är \(y={d(k)}x+{d(m)}\).', 'Gör en linjär regression med dagarna som x och istjockleken som y.',
          [round(k, 2), round(m, 2)], mr=True, gg=True, formaga=('procedur', 'modellering'))
    ordnad(q, [round(k, 2), round(m, 2)], ['k', 'm'], tol=0.01)

    xs, ys = [16, 18, 20, 22, 24, 26], [92, 104, 117, 125, 140, 151]
    k, m = lin(xs, ys)
    v = k * 21 + m
    K(BA, 2, p('Syrsor gnisslar oftare när det är varmt. I tabellen visas hur många gånger per minut en syrsa gnisslade vid olika temperaturer.')
      + rad(r'Temperatur (°C)', 'Gnissel per minut', xs, ys)
      + p('Hur många gånger per minut gnisslar syrsan vid 21 °C enligt en linjär regressionsmodell?'),
      ggsteg('lr-syrsa', xs, ys, 'syrsans gnissel', 'temperaturerna', 'antalet gnissel', k, m)
      + [li(r'Sätt in \(x=21\) i modellen \(y=kx+m\)', mt(rf'y={d(k)}\cdot21{d(m) if m < 0 else "+" + d(m)}\approx{d(v, 1)}'),
            p('21 °C ligger inom de uppmätta temperaturerna, så modellens värde är rimligt.'))],
      f'Syrsan gnisslar cirka {tx(v, 1)} gånger per minut vid 21 °C.', 'Gör en linjär regression och sätt in x = 21.',
      round(v, 1), tol=0.6, mr=True, gg=True, enhet='gånger per minut', formaga=('procedur', 'modellering'))

    xs, ys = [1, 2, 3, 4, 5, 6, 7, 8], [9, 14, 12, 19, 17, 24, 22, 27]
    k, m = lin(xs, ys)
    rv = r_(xs, ys)
    K(KO, 2, p('I tabellen visas hur många timmar \\(x\\) åtta elever arbetade med läxor under en vecka och hur många poäng \\(y\\) de fick på ett test.')
      + rad(r'\(x\) (h)', r'\(y\) (poäng)', xs, ys)
      + p('Bestäm korrelationskoefficienten \\(r\\) för sambandet.'),
      ggsteg('lr-laxa', xs, ys, 'läxtimmarna och poängen', 'timmarna', 'poängen', k, m, rbild=True)
      + [li(rf'\(r\approx{d(rv, 3)}\) ligger nära \(1\)', p('Sambandet är starkt och positivt: fler läxtimmar hänger ihop med fler poäng. Punkterna ligger ändå inte exakt på en linje.'))],
      f'Korrelationskoefficienten är r ≈ {tx(rv, 3)}.', 'Gör en linjär regression i GeoGebra och visa statistiken med Σx.',
      round(rv, 3), tol=0.005, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    K(BA, 2, p(r'Mängden vatten \(y\) liter i en regntunna \(x\) dagar utan regn beskrivs av regressionsmodellen \(y=180-7{,}5x\).')
      + p('Efter hur många dagar utan regn finns det 120 liter kvar enligt modellen?'),
      [li(r'Sätt \(y=120\) i \(y=180-7{,}5x\)', mt(r'180-7{,}5x=120')),
       li(r'Lös ut \(x\)', al(r'-7{,}5x=120-180=-60', r'x=\frac{-60}{-7{,}5}=8'))],
      'Det finns 120 liter kvar efter 8 dagar.', 'Sätt modellen lika med 120 och lös ekvationen.', 8, mr=False,
      enhet='dagar', formaga=('procedur',))

    K(TO, 2, p(r'Två bambuplantor mäts varje dag. Längden \(y\) cm efter \(x\) dagar beskrivs av regressionsmodellerna')
      + mt(r'\text{A: } y=1{,}2x+8\qquad \text{B: } y=0{,}8x+10')
      + p('Efter hur många dagar är plantorna lika långa enligt modellerna?'),
      [li(r'Lika långa: sätt \(1{,}2x+8=0{,}8x+10\)', al(r'1{,}2x-0{,}8x=10-8', r'0{,}4x=2', r'x=5')),
       li(r'Kontroll: båda ger \(y=14\)', mt(r'1{,}2\cdot5+8=14,\qquad 0{,}8\cdot5+10=14'))],
      'Plantorna är lika långa efter 5 dagar.', 'Sätt uttrycken lika med varandra.', 5, mr=False, enhet='dagar',
      formaga=('procedur', 'modellering'))

    xs, ys = [1, 2, 3, 4, 5, 6], [7.2, 9.9, 13.1, 20.5, 19.0, 21.8]
    r = r'Mätvärdet för \(x=4\)'
    K(KO, 2, p('I tabellen visas sex mätvärden. En linjär regression utan det avvikande mätvärdet gav modellen \\(y=3x+4\\).')
      + rad(r'\(x\)', r'\(y\)', xs, ys, 380)
      + p('Vilket mätvärde avviker mest från modellen?'),
      [li(r'Beräkna modellens värden med \(y=3x+4\)', p('7, 10, 13, 16, 19 och 22.')),
       li('Jämför med mätvärdena', p('Skillnaderna är 0,2, −0,1, 0,1, 4,5, 0 och −0,2. Mätvärdet för x = 4 ligger 4,5 över modellen.'))],
      r'Mätvärdet för \(x=4\) avviker mest.', 'Räkna ut modellens värde för varje x och jämför.', r, fmt='text', mr=False,
      formaga=('procedur', 'begrepp'),
      alt=alt4(r, [(r'Mätvärdet för \(x=6\)', 'Det har störst y-värde, men modellen ger 22. Skillnaden är bara 0,2.'),
                   (r'Mätvärdet för \(x=5\)', 'Modellen ger 3 · 5 + 4 = 19, precis som mätvärdet.'),
                   (r'Mätvärdet för \(x=1\)', 'Modellen ger 7, så skillnaden är bara 0,2.')]))

    q = K(BA, 2, p(r'En regressionslinje \(y=kx+m\) går genom punkterna \((2,\ 13)\) och \((8,\ 31)\).')
          + p('Bestäm \\(k\\) och \\(m\\).'),
          [li(r'Riktningskoefficienten \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\frac{31-13}{8-2}=\frac{18}{6}=3')),
           li(r'Sätt in punkten \((2,\ 13)\) i \(y=3x+m\)', al(r'13=3\cdot2+m', r'm=13-6=7')),
           li(r'Kontroll med \((8,\ 31)\)', mt(r'3\cdot8+7=31'))],
          r'\(k=3\) och \(m=7\). Linjen är \(y=3x+7\).', 'Räkna först ut lutningen mellan punkterna.', [3, 7], mr=False,
          formaga=('procedur',))
    ordnad(q, [3, 7], ['k', 'm'])

    uf = [(x, (x - 4) ** 2 + 20) for x in range(9)]
    f = punktfig(uf, 0, 8.8, 0, 44, range(0, 9), range(0, 41, 5), 'tusen st', 'kr/st',
                 'Punktdiagram med nio punkter som först faller från 36 till 20 vid x = 4 och sedan stiger till 36 igen')
    r = 'Det finns ett tydligt samband, men det är inte linjärt.'
    K(KO, 2, p('I punktdiagrammet visas kostnaden per tillverkad lampa \\(y\\) kr när ett företag tillverkar \\(x\\) tusen lampor. '
               'GeoGebra ger korrelationskoefficienten \\(r=0\\). Elin drar slutsatsen att det inte finns något samband mellan \\(x\\) och \\(y\\).') + f
      + p('Vilket påstående stämmer?'),
      [li(r'\(r\) mäter bara hur nära punkterna ligger en rät linje', p('Ett r nära 0 betyder att det inte finns något linjärt samband.')),
       li('Titta på diagrammet', p('Punkterna ligger exakt på en kurva som först faller och sedan stiger. Sambandet är tydligt men inte linjärt.'))],
      r, 'Vad mäter korrelationskoefficienten? Ser punkterna slumpmässiga ut?', r, fmt='text', mr=False, formaga=('resonemang', 'begrepp'),
      alt=alt4(r, [('Elin har rätt: r = 0 betyder att det inte finns något samband alls.', 'r mäter bara linjära samband. Här följer punkterna en tydlig kurva.'),
                   ('r = 0 betyder att punkterna ligger på en linje parallell med x-axeln.', 'Då skulle alla y-värden vara lika. Här varierar de mellan 20 och 36.'),
                   ('GeoGebra har räknat fel, eftersom r aldrig kan vara 0.', 'r kan vara vilket tal som helst från −1 till 1, även 0.')]))

    K(BA, 2, p(r'Ett företag har gjort en linjär regression för sambandet mellan antalet sålda cyklar \(x\) och vinsten \(y\) kr '
               r'under en månad. Modellen är \(y=850x-12\,400\).')
      + p('Hur många cyklar måste företaget minst sälja för att vinsten ska bli minst 24 000 kr enligt modellen?'),
      [li(r'Sätt \(850x-12\,400=24\,000\)', al(r'850x=36\,400', r'x=\frac{36\,400}{850}\approx42{,}8')),
       li('Antalet cyklar måste vara ett heltal, så gå uppåt', p('42 cyklar ger 850 · 42 − 12 400 = 23 300 kr, vilket är för lite. 43 cyklar ger 24 150 kr.'))],
      'Företaget måste sälja minst 43 cyklar.', 'Lös ekvationen y = 24 000. Kan man sälja en del av en cykel?', 43, mr=True,
      enhet='cyklar', formaga=('procedur', 'modellering'))

    po = [(1, 21), (2, 26), (3, 27), (4, 29), (5, 33), (6, 34), (7, 39), (8, 39), (9, 44), (11, 48)]
    f = punktfig(po, 0, 12.6, 0, 60, range(0, 13), range(0, 56, 5), 'h', '°C',
                 'Punktdiagram med tio punkter och en stigande rät linje från 20 grader vid 0 timmar till 50 grader vid 12 timmar',
                 f=lambda x: 2.5 * x + 20)
    UT(TO, 2, p('I punktdiagrammet visas vattentemperaturen \\(y\\) °C i en pool \\(x\\) timmar efter att uppvärmningen startade, tillsammans med regressionslinjen.') + f
       + p('Bestäm regressionslinjens ekvation.'),
       [li(r'\(m\): linjen skär y-axeln vid \(20\)', p('Linjen går genom (0, 20).')),
        li(r'\(k=\dfrac{\Delta y}{\Delta x}\) med en punkt långt ut på linjen', p('Linjen går genom rutkrysset (10, 45).'),
           mt(r'k=\frac{45-20}{10-0}=2{,}5')),
        li(r'Ekvationen \(y=kx+m\)', mt(r'y=2{,}5x+20'))],
       r'Regressionslinjen är \(y=2{,}5x+20\).', 'Läs av var linjen skär y-axeln och en punkt långt ut på linjen.',
       svar='y=2.5x+20', mr=False, formaga=('procedur',))

    # ================================================================== nivå 3
    xs, ys = [0, 1, 2, 3, 4, 5], [12.4, 15.1, 18.3, 20.6, 24.0, 26.8]
    k, m = lin(xs, ys)
    x40 = (40 - m) / k
    K(BA, 3, p('I tabellen visas antalet användare av en app, i tusental, \\(x\\) år efter 2018.')
      + rad(r'\(x\) (år efter 2018)', 'Användare (tusental)', xs, ys)
      + p('Hur många år efter 2018 passerar antalet användare 40 000 enligt en linjär regressionsmodell?'),
      ggsteg('lr-app', xs, ys, 'appens användare', 'åren efter 2018', 'användarna i tusental', k, m)
      + [li(r'40 000 användare är \(y=40\), eftersom \(y\) är i tusental',
            mt(rf'{d(k)}x+{d(m)}=40\ \Rightarrow\ x=\frac{{40-{d(m)}}}{{{d(k)}}}\approx{d(x40, 1)}')),
         li(r'Kontroll: \(x=9\) ger färre och \(x=10\) fler än 40 000',
            mt(rf'x=9:\ y\approx{d(k * 9 + m, 1)},\qquad x=10:\ y\approx{d(k * 10 + m, 1)}')),
         li('Långt utanför mätningarna', p(f'{tx(x40, 1)} år efter 2018 ligger mer än fyra år efter sista mätningen, så prognosen är osäker.'))],
      f'Antalet användare passerar 40 000 cirka {tx(x40, 1)} år efter 2018.', 'Bestäm modellen och lös y = 40. Tänk på att y är i tusental.',
      round(x40, 1), tol=0.1, mr=True, gg=True, enhet='år', formaga=('procedur', 'modellering'))

    K(TO, 3, p(r'Två sorters tomatplantor mäts varje vecka. Längden \(y\) cm efter \(x\) veckor beskrivs av regressionsmodellerna')
      + mt(r'\text{A: } y=3{,}4x+12\qquad \text{B: } y=2{,}6x+16')
      + p(r'Modellerna bygger på mätningar för \(0\le x\le12\). Efter hur många veckor är sort A 3 cm längre än sort B enligt modellerna?'),
      [li(r'Skillnaden A − B ska vara \(3\)', mt(r'(3{,}4x+12)-(2{,}6x+16)=3')),
       li(r'Förenkla och lös ut \(x\)', al(r'0{,}8x-4=3', r'0{,}8x=7', r'x=8{,}75')),
       li(r'Kontroll och giltighet: \(x=8{,}75\) ligger i \(0\le x\le12\)', mt(r'3{,}4\cdot8{,}75+12=41{,}75,\qquad 2{,}6\cdot8{,}75+16=38{,}75'))],
      'Sort A är 3 cm längre än sort B efter 8,75 veckor.', 'Ställ upp ett uttryck för skillnaden i längd och sätt det lika med 3.',
      8.75, mr=False, enhet='veckor', formaga=('procedur', 'modellering'))

    xs, ys = [1, 2, 3, 4, 5, 6, 7], [5.1, 8.2, 8.0, 11.9, 3.0, 13.6, 17.4]
    xu, yu = xs[:4] + xs[5:], ys[:4] + ys[5:]
    ra, ru = r_(xs, ys), r_(xu, yu)
    q = K(KO, 3, p('I tabellen visas sju mätvärden. Mätvärdet för \\(x=5\\) avviker tydligt från de andra.')
          + rad(r'\(x\)', r'\(y\)', xs, ys, 400)
          + p('Bestäm korrelationskoefficienten \\(r\\) med alla sju mätvärden och utan mätvärdet för \\(x=5\\).'),
          [li(r'Alla sju mätvärden: linjär regression och \(r\) i GeoGebra',
              p('Skriv x-värdena i kolumn A och y-värdena i kolumn B, välj Tvåvariabels regressionsanalys och Linjär, och klicka på Σx.'),
              mt(rf'r\approx{d(ra, 2)}')),
           li(r'Ta bort raden med \(x=5\) och gör om regressionen', mt(rf'r\approx{d(ru, 2)}')),
           li(r'Jämför: ett enda avvikande värde sänker \(r\) mycket', p('Utan mätvärdet ligger punkterna nära en rät linje. Med det ser sambandet mycket svagare ut än det är.'))],
          f'Med alla mätvärden är r ≈ {tx(ra)}, utan mätvärdet för x = 5 är r ≈ {tx(ru)}.',
          'Gör två regressioner i GeoGebra. Visa r med knappen Σx.', [round(ra, 2), round(ru, 2)], mr=True, gg=True,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [round(ra, 2), round(ru, 2)], ['r med alla', 'r utan x = 5'], tol=0.01)

    lj = [(0.5, 26.5), (1, 25), (1.5, 25), (2, 23.5), (3, 22.5), (4, 20.5), (5, 20), (6, 17.5), (7, 16.8)]
    P = Plot(0, 20.4, 0, 33, W=420, H=290, ml=52, mb=40, mr=40)
    P.axlar(range(0, 21, 2), range(0, 31, 3), 'h', 'cm')
    P.kurva(lambda x: 27 - 1.5 * x, 0, 8, color=ORA, w=2)
    for x, y in lj:
        P.ut.append(cirkel(P.X(x), P.Y(y), 5, BLA, '#fff', 1.2))
    f = P.svg('Punktdiagram med nio punkter mellan 0,5 och 7 timmar och en fallande rät linje från 27 cm vid 0 timmar till 15 cm vid 8 timmar')
    K(BA, 3, p('Ett stearinljus brinner. I punktdiagrammet visas ljusets höjd \\(y\\) cm efter \\(x\\) timmar, tillsammans med regressionslinjen.') + f
      + p('Efter hur många timmar har ljuset brunnit ned helt enligt regressionslinjen?'),
      [li('Läs av två punkter på linjen där den går genom rutkryss', p('Linjen går genom (0, 27) och (6, 18).')),
       li(r'Linjens ekvation \(y=kx+m\)', mt(r'k=\frac{18-27}{6-0}=-1{,}5,\qquad m=27'), mt(r'y=-1{,}5x+27')),
       li(r'Nedbrunnet: sätt \(y=0\)', al(r'-1{,}5x+27=0', r'x=\frac{27}{1{,}5}=18'))],
      'Ljuset har brunnit ned efter 18 timmar enligt regressionslinjen.', 'Bestäm linjens ekvation och lös y = 0.', 18,
      mr=False, enhet='h', formaga=('procedur', 'modellering'))

    K(TO, 3, p(r'Medellivslängden \(y\) år i ett land beskrivs av regressionsmodellen \(y=0{,}21x+72{,}4\), där \(x\) är antalet år efter 1970. '
               'Modellen bygger på data från 1970 till 2020.')
      + p('Vilket år blir medellivslängden 85 år enligt modellen?'),
      [li(r'Sätt \(y=85\) i \(y=0{,}21x+72{,}4\)', al(r'0{,}21x+72{,}4=85', r'0{,}21x=12{,}6', r'x=\frac{12{,}6}{0{,}21}=60')),
       li(r'Översätt \(x=60\) till ett årtal', mt(r'1970+60=2030')),
       li('Rimlighet', p('2030 ligger tio år efter sista mätningen. Prognosen är osäkrare ju längre fram man går.'))],
      'Enligt modellen blir medellivslängden 85 år år 2030.', 'Lös y = 85. Vad betyder x?', 2030, mr=True,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 4
    xs = [0, 1, 2, 3, 4, 5]
    ya, yb = [52.0, 49.1, 46.8, 43.5, 41.2, 38.4], [21.5, 25.8, 29.6, 34.1, 37.9, 42.2]
    ka, ma = lin(xs, ya)
    kb, mb = lin(xs, yb)
    xl = (ma - mb) / (kb - ka)
    K(BA, 4, p('I tabellen visas hur många tusen bensinbilar och elbilar som såldes i ett land \\(x\\) år efter 2020.')
      + tabell([r'\(x\) (år efter 2020)'] + [tl(v) for v in xs],
               [['Bensinbilar (tusental)'] + [tl(v) for v in ya], ['Elbilar (tusental)'] + [tl(v) for v in yb]], 460)
      + p('Gör en linjär regression för varje biltyp. Efter hur många år säljs lika många bilar av båda typerna enligt modellerna?'),
      [li(r'Två linjära regressioner i GeoGebra', p('Skriv x-värdena i kolumn A och en biltyp i taget i kolumn B. Välj Tvåvariabels regressionsanalys och Linjär.'),
          mt(rf'\text{{Bensin: }}y={d(ka)}x+{d(ma)}'), mt(rf'\text{{El: }}y={d(kb)}x+{d(mb)}')),
       li(r'Lika många när \(y_{\text{bensin}}=y_{\text{el}}\)', mt(rf'{d(ka)}x+{d(ma)}={d(kb)}x+{d(mb)}'),
          mt(rf'x=\frac{{{d(ma)}-{d(mb)}}}{{{d(kb)}+{d(-ka)}}}\approx{d(xl, 1)}')),
       li('Tolka svaret', p(f'Efter cirka {tx(xl, 1)} år, det vill säga under 2024, säljs lika många bilar av båda typerna enligt modellerna. Båda biltyperna säljer då cirka {tx(kb * xl + mb, 0)} 000 bilar per år.'))],
      f'Efter cirka {tx(xl, 1)} år säljs lika många bilar av båda typerna.', 'Bestäm de två modellerna och sätt dem lika med varandra.',
      round(xl, 1), tol=0.1, mr=True, gg=True, enhet='år', formaga=('procedur', 'modellering'))

    xs, yf = [1, 2, 3, 4, 5, 6], [8.2, 11.1, 13.8, 61.0, 19.7, 22.4]
    yr = [8.2, 11.1, 13.8, 16.1, 19.7, 22.4]
    k1, m1 = lin(xs, yf)
    k2, m2 = lin(xs, yr)
    v1, v2 = k1 * 10 + m1, k2 * 10 + m2
    K(KO, 4, p('I tabellen visas sex mätvärden. Det fjärde mätvärdet skrevs in fel: det ska vara 16,1 i stället för 61.')
      + rad(r'\(x\)', r'\(y\)', xs, yf, 380)
      + p('Med hur mycket ändras en linjär modells prognos för \\(x=10\\) när felet rättas?'),
      [li(r'Regression med det felaktiga värdet', mt(rf'y={d(k1)}x+{d(m1)}'), mt(rf'x=10:\ y\approx{d(v1, 1)}')),
       li(r'Regression med \(16{,}1\) i stället för \(61\)', mt(rf'y={d(k2)}x+{d(m2)}'), mt(rf'x=10:\ y\approx{d(v2, 1)}')),
       li(r'Skillnaden mellan prognoserna', mt(rf'{d(v1, 1)}-{d(v2, 1)}\approx{d(v1 - v2, 1)}'),
          p('Ett enda felskrivet värde flyttar hela linjen och ger en mycket för hög prognos.'))],
      f'Prognosen för x = 10 minskar med cirka {tx(v1 - v2, 1)} när felet rättas.',
      'Gör regressionen två gånger, med det felaktiga och med det rätta värdet, och jämför värdena för x = 10.',
      round(v1 - v2, 1), tol=0.2, mr=True, gg=True, formaga=('procedur', 'resonemang'))

    UT(TO, 4, p(r'Vikten \(y\) kg hos en kalv \(x\) veckor efter födseln beskrivs av regressionsmodellen \(y=5{,}6x+40\).')
       + p('Skriv om modellen så att \\(x\\) i stället är antalet dagar efter födseln.'),
       [li(r'Ökningen per vecka är \(5{,}6\) kg', p('En vecka har 7 dagar.')),
        li(r'Ökningen per dag blir den nya riktningskoefficienten', mt(r'k=\frac{5{,}6}{7}=0{,}8')),
        li(r'Startvikten \(m=40\) ändras inte', p('Vid födseln är både antalet veckor och antalet dagar 0.'), mt(r'y=0{,}8x+40'))],
       r'Modellen blir \(y=0{,}8x+40\).', 'Hur mycket ökar vikten på en dag? Ändras vikten vid födseln?',
       svar='y=0.8x+40', mr=False, formaga=('begrepp', 'modellering'))

    # ================================================================== nivå 5
    xs, ys = [100, 200, 300, 400, 500], [9800, 13100, 16900, 20200, 23900]
    k, m = lin(xs, ys)
    xv = m / (62 - k)
    M, MT = r'6\,190', '6\u00a0190'
    assert abs(m - 6190) < 1e-6
    K(BA, 5, p('I tabellen visas ett bageris kostnad för att baka olika antal bullar under en dag.')
      + tabell(['Antal bullar'] + [str(v) for v in xs], [['Kostnad (kr)'] + [f'{v:,}'.replace(',', '\u00a0') for v in ys]], 440)
      + p('Varje bulle säljs för 62 kr. Hur många bullar måste bageriet minst sälja under en dag för att gå med vinst enligt en linjär regressionsmodell för kostnaden?'),
      [li(r'Linjär regression för kostnaden \(y=kx+m\)', p('Antalet bullar i kolumn A och kostnaden i kolumn B. GeoGebra ger'),
          mt(rf'y={d(k, 1)}x+{M}'), p(f'Varje bulle kostar {tx(k, 1)} kr att baka, och {MT} kr är fasta kostnader per dag.')),
       li(r'Intäkten är \(62x\) kr. Vinst när intäkten är större än kostnaden', mt(rf'62x>{d(k, 1)}x+{M}')),
       li(r'Lös ut \(x\)', al(rf'{d(62 - k, 1)}x>{M}', rf'x>\frac{{{M}}}{{{d(62 - k, 1)}}}\approx{d(xv, 1)}')),
       li('Antalet bullar måste vara ett heltal, så gå uppåt', p(f'Bageriet måste sälja minst {math.ceil(xv)} bullar.'))],
      f'Bageriet måste sälja minst {math.ceil(xv)} bullar under en dag.',
      'Gör en regression för kostnaden. När är intäkten, 62x kr, större än kostnaden?', math.ceil(xv), mr=True, gg=True,
      enhet='bullar', formaga=('problemlösning', 'modellering'))

    xs, ys = [0, 10, 20, 30, 40], [12.1, 30.2, 47.8, 66.1, 83.9]
    k, m = lin(xs, ys)
    xs_ = m / (1 - k)
    K(BA, 5, p('Alva har gjort en egen termometer med en egen skala. Hon jämför den med en vanlig termometer. '
               'I tabellen visas temperaturen \\(x\\) °C och hennes termometers värde \\(y\\).')
      + rad(r'\(x\) (°C)', r'\(y\) (Alvas skala)', xs, ys, 420)
      + p('Vid vilken temperatur visar de båda termometrarna samma tal enligt en linjär regressionsmodell?'),
      [li(r'Linjär regression \(y=kx+m\)', mt(rf'y={d(k, 3)}x+{d(m)}')),
       li(r'Samma tal på båda: sätt \(y=x\)', al(rf'x={d(k, 3)}x+{d(m)}', rf'x-{d(k, 3)}x={d(m)}', rf'{d(1 - k, 3)}x={d(m)}')),
       li(r'Lös ut \(x\)', mt(rf'x=\frac{{{d(m)}}}{{{d(1 - k, 3)}}}\approx{d(xs_, 1)}')),
       li('Kontroll', p(f'Alvas termometer visar då {tx(k * xs_ + m, 1)}, precis samma tal. Temperaturen ligger utanför mätningarna, så svaret förutsätter att skalan är linjär även under 0 °C.'))],
      f'Båda termometrarna visar samma tal vid cirka {tx(xs_, 1)} °C.',
      'Gör regressionen. Samma tal betyder att y = x.', round(xs_, 1), tol=0.2, mr=True, gg=True, enhet='°C',
      formaga=('problemlösning', 'modellering'))


bygg()
if '--geogebra' in sys.argv:
    (ROOT / 'tools' / 'ma2-linjar-regression-2026-12-10-geogebra.json').write_text(
        json.dumps({'jobs': GGJOBB}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(GGJOBB), 'GeoGebra-jobb')
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
