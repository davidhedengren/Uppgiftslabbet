r"""Påfyllnad Ma2 korrelationskoefficient (10 december 2026), omgång 42 i den löpande Ma2-påfyllnaden.

Området hade 59 kort. Här läggs 32 handskrivna, självrättande kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2): uppskatta r ur punktdiagram (ett, två eller tre diagram), r:s tecken och styrka i sammanhang,
r = 1 för en exakt linje, svagast och starkast samband, korrelation och orsak (brandmän), r är inte lutningen,
byte av axlar och skala, samband som inte är linjära (boll, bakterier, båge), begränsad variation (ålder och längd
i en årskurs), r i GeoGebra (fem kort med skärmbilder), felavläst mätvärde, två varor mot samma temperatur, två
grupper som tillsammans ger motsatt tecken, punkter på en linje, växthusets temperatur, okänt värde som ger r = 1
och r = 0 och vilken mätning som ska tas bort. Inga svar upprepar ett annat kort i området.
Logg: agent/MA2_KORRELATION_2026-12-10.md.

  python tools/bygg-ma2-korrelation-2026-12-10.py [--skriv] [--geogebra]
"""
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from ma2_omgang_hjalp import Omgang, K2BC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, cirkel, tt, BLA  # noqa: E402
from a_uppgifter_hjalp import svg as mksvg  # noqa: E402

# Hjälpfunktionerna (lin, tl, img, gg, alt4) från omgång 37, utan dess kort.
_src = (HERE / 'bygg-ma2-regression-modeller-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_src = _src.replace("G = Omgang(", "_G0 = (").replace("K = G.K", "")
_ns = {'__file__': str(HERE / 'bygg-ma2-regression-modeller-2026-12-10.py'), '__name__': 'reg37'}
exec(compile(_src, 'reg37', 'exec'), _ns)
lin, tl, img, gg, alt4, GGJOBB = (_ns[n] for n in ('lin', 'tl', 'img', 'gg', 'alt4', 'GGJOBB'))

ROOT = HERE.parent
G = Omgang('korrelation_koefficient', 4, K2BC, 'ma2 korrelation 2026-12-10')
K = G.K
UP, TO, DV = 'Uppskatta r från diagram', 'Tolka och jämföra korrelationskoefficienter', 'Korrelation i mätdata med digitala verktyg'
RG = r'Korrelationskoefficienten: \(-1\le r\le1\)'
RGT = 'Nära 1: starkt positivt samband. Nära −1: starkt negativt samband. Nära 0: inget linjärt samband.'
GGTXT = li('Gör en linjär regression i GeoGebra och visa statistiken',
           p('Skriv x-värdena i kolumn A och y-värdena i kolumn B i kalkylbladet. Dra över cellerna, välj '
             '<strong>Tvåvariabels regressionsanalys</strong> och modellen <strong>Linjär</strong>. Klicka på Σx. '
             'Korrelationskoefficienten står på raden r.'))


def r_(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
            / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)))


def d(v, n=4):
    return f'{v:.{n}f}'.replace('.', '{,}')


def tx(v, n=4):
    return f'{v:.{n}f}'.replace('.', ',').replace('-', '−')


def rad(xn, yn, xs, ys, bredd=420):
    return tabell([xn] + [tl(v) for v in xs], [[yn] + [tl(v) for v in ys]], bredd)


def ggsteg(slug, xs, ys, beskr, xn, yn):
    """GeoGebra-stegen med skärmbilder, ekvationen som GeoGebra visar och statistiktabellen med r."""
    k, m = lin(xs, ys)
    g4 = lambda v: f'{v:.4f}'.rstrip('0').rstrip('.')  # noqa: E731
    ekv = f'y = {g4(k)}x {"+" if m >= 0 else "−"} {g4(abs(m))}'
    steg = gg(slug, xs, ys, beskr, xn, yn, 'Linjär', ekv, 'Välj Linjär som regressionsmodell')
    GGJOBB[-1]['r'] = True
    steg.append(li(r'Läs av korrelationskoefficienten \(r\)',
                   p('Klicka på knappen Σx (3 i bilden ovan). Då visas en tabell med statistik, och korrelationskoefficienten står på raden r.'),
                   img(f'geogebra-{slug}-r.png', f'Statistiktabellen för {beskr} med raden r inringad.', 300)))
    return steg


def pfig(pts, x0, x1, y0, y1, xt, yt, xl, yl, label, W=420, H=290):
    P = Plot(x0, x1, y0, y1, W=W, H=H, ml=52, mb=40, mr=40)
    P.axlar(xt, yt, xl, yl)
    for x, y in pts:
        P.ut.append(cirkel(P.X(x), P.Y(y), 5, BLA, '#fff', 1.2))
    return P.svg(label)


def paneler(diagram, label, W1=230, H=215, siffror=False):
    """Flera punktdiagram bredvid varandra. diagram: (rubrik, punkter, x0, x1, y0, y1, xt, yt)."""
    ut = []
    for i, (rub, pts, x0, x1, y0, y1, xt, yt) in enumerate(diagram):
        ml = (46 if siffror else 28) + W1 * i
        P = Plot(x0, x1, y0, y1, W=W1 * (i + 1), H=H, ml=ml, mr=22, mo=34, mb=40 if siffror else 26)
        P.axlar(xt, yt, 'x', 'y', siffror=siffror)
        for x, y in pts:
            P.ut.append(cirkel(P.X(x), P.Y(y), 4.5, BLA, '#fff', 1.2))
        ut += P.ut
        ut.append(tt((P.X(x0) + P.X(x1)) / 2, 17, rub, 15, 'middle', bold=True))
    return mksvg(W1 * len(diagram), H, ''.join(ut), label)


# ------------------------------------------------------------------ data
SOL = [(8.3, 28.2), (5.5, 20.2), (1.5, 8.1), (9.1, 32.9), (6.3, 19.9), (4.3, 15.1), (9.6, 28.8), (8.0, 24.9), (2.0, 6.2),
       (0.9, 7.1), (3.8, 10.4), (2.2, 12.6)]
FODD = list(zip([3, 5, 7, 10, 12, 14, 15, 18, 20, 21, 24, 26, 27, 29], [11, 23, 24, 15, 22, 27, 25, 12, 18, 20, 14, 17, 29, 16]))
SPEL = [(a, round(b)) for a, b in [(8.8, 11.3), (0.9, 37.7), (5.6, 22.2), (1.1, 36.1), (9.4, 5.7), (8.3, 22.7), (9.9, 9.1),
                                   (8.8, 14.3), (6.5, 19.3), (4.4, 28.6), (4.7, 24.4), (7.3, 18.0)]]
GIT = [(a, round(b)) for a, b in [(4.7, 18.0), (1.1, 15.2), (4.1, 8.1), (2.3, 13.3), (5.5, 20.8), (8.8, 14.4), (7.9, 22.9),
                                  (9.4, 21.4), (9.6, 17.7), (6.8, 16.2), (0.1, 7.5), (5.3, 14.7), (0.2, 10.3), (1.9, 5.6)]]
SIM = [(round(a * 3), round(b * 10)) for a, b in [(7.0, 24.6), (2.8, 23.3), (9.8, 23.2), (0.2, 23.6), (4.2, 27.7), (9.0, 18.3),
                                                  (2.4, 32.6), (3.1, 28.8), (7.4, 19.1), (2.6, 27.2), (2.7, 23.8), (0.9, 23.8)]]
SVAG = [(2.0, 9.9), (1.5, 8.4), (7.8, 13.8), (2.8, 4.5), (4.8, 9.9), (7.7, 8.2), (7.7, 6.7), (2.7, 13.0), (9.3, 19.3),
        (3.3, 15.1), (3.1, 11.3), (1.1, 12.0), (5.5, 6.6), (0.5, 4.3)]
NEG60 = [(6.3, 19.7), (4.7, 18.5), (9.3, 21.8), (7.3, 22.1), (9.7, 7.8), (7.2, 19.2), (1.3, 20.4), (3.7, 26.1), (7.4, 16.9),
         (5.6, 22.1), (3.0, 30.5), (5.7, 23.7), (7.2, 19.6), (4.4, 31.5)]
LINJE = list(zip(range(1, 11), [28, 26, 22, 21, 17, 16, 12, 11, 7, 5]))
BULLE = ([15, 18, 20, 22, 25, 28, 30, 35], [210, 190, 185, 160, 150, 120, 115, 90])
BOLL = [(round(0.2 * i, 1), round(1.5 + 8 * 0.2 * i - 4.9 * (0.2 * i) ** 2, 1)) for i in range(10)]
BAKT = [(x, round(2 * 1.35 ** x, 1)) for x in range(11)]
AN_A = list(zip(range(4, 15), [4.3, 5.7, 7.2, 4.8, 6.9, 8.8, 8.0, 8.3, 10.8, 7.6, 9.9]))
AN_B = list(zip(range(4, 15), [3.1, 4.7, 6.1, 7.3, 8.1, 8.8, 9.1, 9.3, 9.1, 8.7, 8.1]))
SKALA = list(zip(range(1, 8), [10, 14, 13, 18, 21, 20, 25]))
rr = lambda pts: r_([a for a, _ in pts], [b for _, b in pts])  # noqa: E731
for namn, pts, a, b in [('SOL', SOL, 0.95, 0.99), ('FODD', FODD, -0.05, 0.05), ('SPEL', SPEL, -0.97, -0.92), ('GIT', GIT, 0.65, 0.75),
                        ('SIM', SIM, -0.55, -0.45), ('SVAG', SVAG, 0.3, 0.4), ('NEG60', NEG60, -0.65, -0.55), ('LINJE', LINJE, -1, -0.98),
                        ('BOLL', BOLL, -0.4, 0.4), ('BAKT', BAKT, 0.9, 0.95), ('AN_A', AN_A, 0.8, 0.84), ('AN_B', AN_B, 0.8, 0.84),
                        ('SKALA', SKALA, 0.94, 0.98)]:
    assert a <= rr(pts) <= b, (namn, rr(pts))


def bygg():
    # ================================================================== nivå 1
    r = r'\(r=0{,}97\)'
    f = pfig(SOL, 0, 10.6, 0, 37, range(0, 11), range(0, 36, 5), 'g', 'cm',
             'Punktdiagram med tolv punkter som stiger åt höger och ligger nära en rät linje')
    K(UP, 1, p(r'Tolv solrosplantor fick olika mycket gödsel. Punktdiagrammet visar mängden gödsel \(x\) gram och plantans höjd \(y\) cm efter en månad.')
      + f + p(r'Vilket värde på korrelationskoefficienten \(r\) passar bäst?'),
      [li(RG, p(RGT)),
       li(r'Punkterna stiger och ligger nära en rät linje: \(r\) nära \(1\)', p('Sambandet är starkt och positivt. Av alternativen passar r = 0,97.'))],
      'r = 0,97 passar bäst.', 'Stiger eller faller punkterna? Hur nära en rät linje ligger de?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(r=-0{,}97\)', 'Punkterna stiger åt höger. Då är r positivt.'),
                   (r'\(r=0{,}25\)', 'Punkterna ligger nära en linje. Ett r nära 0 skulle betyda stor spridning utan mönster.'),
                   (r'\(r=9{,}7\)', 'r ligger alltid mellan −1 och 1.')]))

    r = r'\(r\approx0\)'
    f = pfig(FODD, 0, 32, 0, 32, range(0, 31, 5), range(0, 31, 5), 'dag', 'poäng',
             'Punktdiagram med fjorton punkter utspridda över hela diagrammet utan mönster')
    K(UP, 1, p(r'Fjorton elever har skrivit ett glosprov. Punktdiagrammet visar vilken dag i månaden \(x\) eleven fyller år och elevens resultat \(y\) poäng.')
      + f + p(r'Vilket värde på korrelationskoefficienten \(r\) passar bäst?'),
      [li(RG, p(RGT)),
       li(r'Punkterna saknar mönster: \(r\) nära \(0\)', p('Punkterna stiger inte och faller inte. Födelsedagen säger inget om provresultatet, så r ≈ 0.'))],
      'r ≈ 0 passar bäst.', 'Finns det någon riktning i punkterna?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(r\approx0{,}9\)', 'Då skulle punkterna ligga nära en stigande linje. Här är de utspridda.'),
                   (r'\(r\approx-0{,}9\)', 'Då skulle punkterna ligga nära en fallande linje. Här finns ingen riktning.'),
                   (r'\(r\approx0{,}5\)', 'Ett r på 0,5 kräver en tydlig, men svag, stigande tendens. Den finns inte här.')]))

    r = 'Ett starkt negativt samband'
    f = pfig(SPEL, 0, 10.6, 0, 42, range(0, 11), range(0, 41, 5), 'h', 'sidor',
             'Punktdiagram med tolv punkter som faller åt höger och ligger nära en rät linje')
    K(UP, 1, p(r'Punktdiagrammet visar hur många timmar \(x\) tolv elever spelade datorspel en viss vecka och hur många sidor \(y\) de läste i en bok samma vecka.')
      + f + p('Vilket påstående beskriver sambandet?'),
      [li(RG, p(RGT)),
       li(r'Punkterna faller och ligger nära en linje: \(r\) nära \(-1\)', p('De som spelade mer läste oftast färre sidor. Sambandet är starkt och negativt, r ≈ −0,95.')),
       li('Samband är inte orsak', p('Diagrammet visar inte att spelandet orsakar att eleverna läser mindre. Det kan finnas andra förklaringar.'))],
      'Sambandet är starkt och negativt.', 'Faller eller stiger punkterna? Hur nära en linje ligger de?', r, formaga=('begrepp',),
      alt=alt4(r, [('Ett starkt positivt samband', 'Punkterna faller åt höger. Då är sambandet negativt.'),
                   ('Ett svagt negativt samband', 'Punkterna ligger nära en fallande linje. Då är sambandet starkt.'),
                   ('Inget samband', 'Det finns en tydlig fallande riktning i punkterna.')]))

    K(TO, 1, p('Ett kilo äpplen kostar 25 kr. Sara räknar ut priset \\(y\\) kr för vikterna \\(x\\) = 0,5 kg, 1 kg, 2 kg och 3 kg och ritar punkterna i ett diagram.')
      + p(r'Vilket värde har korrelationskoefficienten \(r\)?'),
      [li(r'Priset är \(y=25x\)', rad(r'\(x\) (kg)', r'\(y\) (kr)', [0.5, 1, 2, 3], [12.5, 25, 50, 75], 320)),
       li(RG, p('Alla punkter ligger exakt på en stigande rät linje. Då är r = 1.'))],
      'Korrelationskoefficienten är r = 1.', 'Hur ligger punkterna när priset är 25 kr för varje kilo?', 1, formaga=('begrepp',))

    r = r'\(r=-0{,}08\)'
    K(TO, 1, p(r'Fyra undersökningar gav korrelationskoefficienterna \(r=0{,}64\), \(r=-0{,}08\), \(r=-0{,}77\) och \(r=0{,}35\).')
      + p('Vilket värde visar det svagaste linjära sambandet?'),
      [li(r'Ju närmare \(0\) värdet ligger, desto svagare samband', p('Tecknet visar bara om sambandet är positivt eller negativt.')),
       li('Jämför avstånden till 0', p('−0,08 ligger 0,08 från 0, och det är minst av de fyra värdena.'))],
      'r = −0,08 visar det svagaste sambandet.', 'Vilket värde ligger närmast 0?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(r=-0{,}77\)', 'Minustecknet visar riktningen, inte att sambandet är svagt. −0,77 ligger långt från 0.'),
                   (r'\(r=0{,}35\)', '0,35 ligger längre från 0 än −0,08.'),
                   (r'\(r=0{,}64\)', '0,64 ligger längre från 0 än −0,08.')]))

    r = 'Antalet sålda biljetter och intäkten från biljetterna'
    K(TO, 1, p('För vilket av paren kan man vänta sig en positiv korrelation?'),
      [li(r'Positiv korrelation, \(r>0\): båda storheterna ökar tillsammans', p('Om den ena ökar när den andra minskar är korrelationen negativ.')),
       li('Pröva paren', p('Ju fler biljetter som säljs, desto större blir intäkten. I de andra paren minskar den ena storheten när den andra ökar.'))],
      'Biljetterna och intäkten har en positiv korrelation.', 'Ökar båda storheterna tillsammans?', r, formaga=('begrepp',),
      alt=alt4(r, [('Utomhustemperaturen och elen som går åt för att värma ett hus', 'När det är varmare ute går det åt mindre el. Det ger en negativ korrelation.'),
                   ('Hur långt en bil har kört sedan tankningen och bensinen kvar i tanken', 'Ju längre bilen kör, desto mindre bensin finns kvar. Det är en negativ korrelation.'),
                   ('Hur länge ett stearinljus har brunnit och ljusets längd', 'Ljuset blir kortare ju längre det brinner. Det är en negativ korrelation.')]))

    r = 'Diagram B'
    f = paneler([('A', SVAG, 0, 10.5, 0, 21, range(0, 11, 2), range(0, 21, 5)),
                 ('B', LINJE, 0, 11, 0, 31, range(0, 11, 2), range(0, 31, 5))],
                'Två punktdiagram. A: punkter som stiger svagt med stor spridning. B: punkter som faller och ligger nära en rät linje.')
    K(UP, 1, p('Diagrammen A och B visar två olika undersökningar.') + f + p('I vilket diagram är det linjära sambandet starkast?'),
      [li(RG, p('Styrkan avgörs av hur nära −1 eller 1 värdet ligger. Tecknet visar bara riktningen.')),
       li('Jämför hur nära en linje punkterna ligger', p('I B ligger punkterna nästan på en fallande linje, så r ligger nära −1. I A är spridningen stor.'))],
      'Sambandet är starkast i diagram B.', 'Spelar det någon roll för styrkan om punkterna stiger eller faller?', r, formaga=('begrepp',),
      alt=alt4(r, [('Diagram A', 'A stiger, men punkterna är spridda. Ett starkt samband kräver att punkterna ligger nära en linje, oavsett riktning.'),
                   ('Lika starka i båda', 'Punkterna i B ligger mycket närmare en linje än punkterna i A.'),
                   ('Det går inte att avgöra, eftersom B har ett negativt samband', 'Ett negativt samband kan också vara starkt. Tecknet visar bara riktningen.')]))

    r = 'Långa hundar väger oftast mer än korta hundar.'
    K(TO, 1, p(r'Elias har mätt längden och vikten hos 30 hundar. Korrelationskoefficienten mellan längd och vikt är \(r=0{,}87\).')
      + p('Vad betyder det?'),
      [li(RG, p(RGT)),
       li(r'\(r=0{,}87\) är positivt och ligger nära \(1\)', p('Vikten ökar oftast när längden ökar, men det finns undantag eftersom r inte är exakt 1.'))],
      'Långa hundar väger oftast mer än korta hundar.', 'Är r positivt eller negativt? Är det exakt 1?', r, formaga=('begrepp',),
      alt=alt4(r, [('Alla långa hundar väger mer än alla korta hundar.', 'r = 0,87 är inte 1. Några punkter avviker, så det finns undantag.'),
                   ('87 % av hundarna är tunga.', 'r är ingen andel. Det beskriver hur nära en rät linje punkterna ligger.'),
                   ('Längre hundar väger mindre.', 'r är positivt, så vikten ökar oftast med längden.')]))

    r = r'\(r=0{,}7\)'
    f = pfig(GIT, 0, 10.6, 0, 26, range(0, 11), range(0, 26, 5), 'år', 'låtar',
             'Punktdiagram med fjorton punkter som stiger åt höger men är ganska utspridda')
    K(UP, 1, p(r'Punktdiagrammet visar hur många år \(x\) fjorton personer har spelat gitarr och hur många låtar \(y\) de kan spela utantill.')
      + f + p(r'Vilket värde på korrelationskoefficienten \(r\) passar bäst?'),
      [li(RG, p(RGT)),
       li(r'Punkterna stiger men är spridda: \(r\) mellan \(0\) och \(1\)', p('Det finns ett tydligt positivt samband med en hel del spridning. r = 0,7 passar.'))],
      'r = 0,7 passar bäst.', 'Stiger punkterna? Ligger de nära en linje eller är de spridda?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(r=-0{,}7\)', 'Punkterna stiger åt höger, så r är positivt.'),
                   (r'\(r=0{,}1\)', 'Punkterna följer tydligt en stigande riktning. Ett r nära 0 skulle betyda att riktningen saknas.'),
                   (r'\(r=1{,}7\)', 'r kan aldrig vara större än 1.')]))

    r = r'Ett svagt negativt samband, \(r\approx-0{,}5\)'
    f = pfig(SIM, 0, 31, 0, 350, range(0, 31, 5), range(0, 351, 50), '°C', 'besökare',
             'Punktdiagram med tolv punkter som faller svagt åt höger med stor spridning')
    K(UP, 1, p(r'Punktdiagrammet visar utomhustemperaturen \(x\) °C och antalet besökare \(y\) i en simhall inomhus under tolv dagar.')
      + f + p('Vilket påstående beskriver sambandet bäst?'),
      [li(RG, p(RGT)),
       li(r'Punkterna faller svagt med stor spridning: \(r\) mellan \(-1\) och \(0\)', p('Varma dagar kommer det oftast färre besökare, men spridningen är stor. Sambandet är svagt och negativt.'))],
      'Sambandet är svagt och negativt, r ≈ −0,5.', 'Åt vilket håll lutar punkterna? Ligger de nära en linje?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'Ett starkt negativt samband, \(r\approx-0{,}95\)', 'Punkterna är ganska spridda kring en fallande linje. Ett starkt samband kräver att de ligger nära linjen.'),
                   (r'Ett svagt positivt samband, \(r\approx0{,}5\)', 'Punkterna faller åt höger. Då är r negativt.'),
                   (r'Inget samband alls, \(r=0\)', 'Det finns en svag fallande tendens, så r är inte 0.')]))

    xs, ys = BULLE
    rv = r_(xs, ys)
    K(DV, 1, p('Ett kafé har prövat olika priser på kanelbullar. I tabellen visas priset \\(x\\) kr och hur många bullar \\(y\\) som såldes per dag.')
      + rad(r'\(x\) (kr)', r'\(y\) (st)', xs, ys)
      + p(r'Bestäm korrelationskoefficienten \(r\) för sambandet.'),
      ggsteg('kk-bulle', xs, ys, 'priset och de sålda bullarna', 'priserna', 'antalet bullar')
      + [li(rf'\(r\approx{d(rv)}\) ligger nära \(-1\)', p('Sambandet är starkt och negativt: när priset höjs säljs färre bullar.'))],
      f'Korrelationskoefficienten är r ≈ {tx(rv)}.', 'Gör en linjär regression i GeoGebra och visa statistiken med Σx.',
      round(rv, 3), tol=0.005, mr=True, gg=True, formaga=('procedur',))

    r = 'Diagram B'
    f = paneler([('A', FODD, 0, 31, 0, 31, range(0, 31, 6), range(0, 31, 6)),
                 ('B', NEG60, 0, 10.5, 0, 34, range(0, 11, 2), range(0, 34, 6)),
                 ('C', list(zip(BULLE[0], BULLE[1])), 10, 37, 60, 220, range(10, 37, 5), range(60, 221, 30))],
                'Tre punktdiagram. A: punkter utan mönster. B: punkter som faller med ganska stor spridning. C: punkter som faller och ligger nära en rät linje.',
                W1=210)
    K(UP, 1, p('Diagrammen A, B och C visar tre olika datamaterial.') + f + p(r'Vilket diagram passar till \(r\approx-0{,}6\)?'),
      [li(RG, p(RGT)),
       li(r'\(r\approx-0{,}6\): fallande punkter med märkbar spridning', p('A saknar mönster (r ≈ 0). C ligger nästan på en linje (r nära −1). B faller med spridning och passar r ≈ −0,6.'))],
      'Diagram B passar till r ≈ −0,6.', 'Ska punkterna stiga eller falla? Ska de ligga nära en linje?', r, formaga=('begrepp',),
      alt=alt4(r, [('Diagram A', 'Punkterna i A har inget mönster. Där är r nära 0.'),
                   ('Diagram C', 'Punkterna i C ligger mycket nära en fallande linje. Där är r nära −1.'),
                   ('Inget av diagrammen', 'B faller åt höger med en hel del spridning. Det passar r ≈ −0,6.')]))

    # ================================================================== nivå 2
    K(TO, 2, p(r'För eleverna i en klass är korrelationskoefficienten mellan längd \(x\) och skostorlek \(y\) lika med \(r=0{,}8\). '
               'Josef ritar diagrammet igen med skostorleken på x-axeln och längden på y-axeln.')
      + p(r'Vilket värde får \(r\) nu?'),
      [li(r'\(r\) mäter hur nära en rät linje punkterna ligger', p('När axlarna byter plats speglas punkterna i linjen y = x. De ligger lika nära en rät linje som förut.')),
       li('Riktningen är densamma', p('Längre elever har fortfarande oftast större skor, så sambandet är fortfarande positivt. r = 0,8.'))],
      'r är fortfarande 0,8.', 'Ändras hur nära en linje punkterna ligger när axlarna byter plats?', 0.8, formaga=('begrepp', 'resonemang'))

    r = 'Stora bränder ger stora skador och kräver fler brandmän.'
    K(TO, 2, p(r'Vid bränder i en stad är korrelationskoefficienten mellan antalet brandmän som kommer till branden och kostnaden för skadorna \(r=0{,}8\).')
      + p('Vilken förklaring är rimligast?'),
      [li(r'\(r\) visar ett samband, inte en orsak', p('r = 0,8 betyder att skadorna oftast är dyra när många brandmän kommer. Det säger inte vad som orsakar vad.')),
       li('Leta efter något som påverkar båda', p('En stor brand gör stora skador. Den kräver också många brandmän. Brandens storlek förklarar sambandet.'))],
      'Stora bränder ger stora skador och kräver fler brandmän.', 'Finns det något som påverkar både antalet brandmän och skadorna?', r,
      formaga=('resonemang',),
      alt=alt4(r, [('Brandmännen orsakar skadorna.', 'En korrelation visar inte orsak. Brandens storlek påverkar båda.'),
                   ('Färre brandmän skulle ge mindre skador.', 'Det skulle betyda att brandmännen orsakar skadorna. Det visar inte korrelationen.'),
                   ('Det är en slump, eftersom r = 0,8 är ett svagt samband.', 'r = 0,8 ligger nära 1. Det är ett ganska starkt samband.')]))

    xs, ys = [9, 12, 15, 18, 22, 25, 27, 30], [18, 20, 22, 26, 25, 31, 35, 38]
    assert sorted(zip(xs, ys)) == sorted(zip([12, 18, 25, 9, 30, 15, 22, 27], [20, 26, 31, 18, 38, 22, 25, 35]))
    rv = r_(xs, ys)
    K(DV, 2, p('Lina har antecknat hur många personer \\(x\\) som kom på åtta kalas och hur många liter dricka \\(y\\) som gick åt.')
      + rad(r'\(x\) (personer)', r'\(y\) (liter)', xs, ys)
      + p(r'Bestäm korrelationskoefficienten \(r\).'),
      ggsteg('kk-kalas', xs, ys, 'gästerna och drickan', 'antalet personer', 'antalet liter')
      + [li(rf'\(r\approx{d(rv)}\) ligger nära \(1\)', p('Sambandet är starkt och positivt: fler gäster hänger ihop med mer dricka.'))],
      f'Korrelationskoefficienten är r ≈ {tx(rv)}.', 'Gör en linjär regression i GeoGebra och visa statistiken med Σx.',
      round(rv, 3), tol=0.005, mr=True, gg=True, formaga=('procedur',))

    xs, ys = [160, 165, 170, 172, 175, 180, 185, 190], [163, 170, 168, 178, 172, 181, 179, 188]
    rv = r_(xs, ys)
    K(DV, 2, p('I tabellen visas längden \\(x\\) cm för åtta pappor och längden \\(y\\) cm för deras vuxna söner.')
      + rad(r'\(x\) (cm)', r'\(y\) (cm)', xs, ys)
      + p(r'Hur starkt är sambandet? Bestäm korrelationskoefficienten \(r\).'),
      ggsteg('kk-langd', xs, ys, 'pappornas och sönernas längder', 'pappornas längder', 'sönernas längder')
      + [li(rf'\(r\approx{d(rv)}\) ligger nära \(1\)', p('Sambandet är starkt och positivt: långa pappor har oftast långa söner, men det finns undantag.'))],
      f'Korrelationskoefficienten är r ≈ {tx(rv)}.', 'Gör en linjär regression i GeoGebra och visa statistiken med Σx.',
      round(rv, 3), tol=0.005, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    r = 'Elin har fel. Sambandet är starkt, och antalet fel minskar oftast när övningstiden ökar.'
    K(TO, 2, p(r'För tio elever är korrelationskoefficienten mellan antalet timmar \(x\) som de övade inför ett körprov och antalet fel \(y\) på provet \(r=-0{,}9\).')
      + p(r'Elin säger: ”Sambandet är svagt eftersom \(r\) är negativt.” Vilket påstående stämmer?'),
      [li(r'Styrkan avgörs av hur nära \(-1\) eller \(1\) värdet ligger', p('−0,9 ligger nära −1, så sambandet är starkt.')),
       li(r'Tecknet visar riktningen: \(r<0\)', p('När x ökar minskar y oftast. Den som övade mer gjorde oftast färre fel.'))],
      'Elin har fel: sambandet är starkt och negativt.', 'Vad visar tecknet, och vad visar avståndet till −1 eller 1?', r,
      formaga=('begrepp', 'resonemang'),
      alt=alt4(r, [('Elin har rätt. Ett negativt r betyder alltid ett svagt samband.', 'Styrkan avgörs av hur nära −1 eller 1 r ligger. −0,9 ligger nära −1.'),
                   ('Elin har fel. Sambandet är starkt, och fler övningstimmar ger fler fel.', 'Negativt r betyder att y minskar när x ökar: färre fel.'),
                   ('Det går inte att avgöra utan att se diagrammet.', 'r = −0,9 räcker för att se att sambandet är starkt och negativt.')]))

    r = 'r är lika stort i båda diagrammen.'
    f = paneler([('A', SKALA, 0, 7.6, 0, 30, range(0, 8), range(0, 31, 5)),
                 ('B', SKALA, 0, 7.6, 0, 120, range(0, 8), range(0, 121, 20))],
                'Två punktdiagram med samma sju punkter. I A går y-axeln till 30 och punkterna stiger brant. I B går y-axeln till 120 och punkterna ser nästan platta ut.',
                W1=250, siffror=True)
    K(UP, 2, p('Diagrammen A och B visar samma sju mätpunkter, men med olika skala på y-axeln.') + f
      + p(r'Vilket påstående om korrelationskoefficienten \(r\) stämmer?'),
      [li(r'\(r\) räknas från mätvärdena', p('Diagrammen visar samma tal. Skalan ändrar bara hur bilden ser ut.')),
       li(RG, p('Punkterna ligger lika nära en stigande linje i båda diagrammen, så r är detsamma, nära 1.'))],
      'r är lika stort i båda diagrammen.', 'Är det några andra tal i B än i A?', r, formaga=('begrepp',),
      alt=alt4(r, [('r är större i A, eftersom punkterna stiger brantare där.', 'Skalan ändrar bara bilden. Punkterna är desamma, så r är detsamma.'),
                   ('r är större i B, eftersom punkterna ligger tätare där.', 'Punkterna ser tätare ut bara för att y-axeln har en större skala.'),
                   ('r är nära 0 i B, eftersom punkterna nästan inte lutar där.', 'r beror inte på lutningen, bara på hur nära en linje punkterna ligger.')]))

    r = 'Punkterna ligger nära en stigande rät linje.'
    K(TO, 2, p(r'För sambandet mellan \(x\) och \(y\) är korrelationskoefficienten \(r=0{,}92\). Vilket påstående stämmer?'),
      [li(RG, p(RGT)),
       li(r'\(r\) är inte lutningen \(k\)', p('r = 0,92 säger att punkterna ligger nära en stigande linje. Linjen kan vara brant eller flack, r säger inget om hur mycket y ökar.'))],
      'Punkterna ligger nära en stigande rät linje.', 'Vad mäter r? Är det samma sak som lutningen?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(y\) ökar med 0,92 när \(x\) ökar med 1.', 'Det beskriver lutningen k i en modell y = kx + m, inte r.'),
                   ('Punkterna ligger exakt på en rät linje.', 'Då skulle r vara 1. Med r = 0,92 finns det en viss spridning.'),
                   ('92 % av punkterna ligger på en rät linje.', 'r är ingen andel av punkterna.')]))

    r = r'\(-0{,}82,\ 0{,}79,\ 0{,}45\)'
    K(TO, 2, p(r'Tre undersökningar gav korrelationskoefficienterna \(r=0{,}45\), \(r=-0{,}82\) och \(r=0{,}79\).')
      + p('Vilken ordning går från starkast till svagast linjärt samband?'),
      [li(r'Ju närmare \(-1\) eller \(1\), desto starkare samband', p('Jämför avstånden till 0: 0,82, 0,79 och 0,45.')),
       li('Ordna efter avståndet till 0', p('−0,82 visar det starkaste sambandet, sedan 0,79 och sist 0,45.'))],
      'Ordningen är −0,82, 0,79, 0,45.', 'Tecknet visar riktningen. Vilket värde ligger längst från 0?', r, formaga=('begrepp',),
      alt=alt4(r, [(r'\(0{,}79,\ 0{,}45,\ -0{,}82\)', 'Negativa värden kan också visa starka samband. −0,82 ligger längst från 0.'),
                   (r'\(0{,}45,\ 0{,}79,\ -0{,}82\)', 'Det är ordningen från svagast till starkast.'),
                   (r'\(0{,}79,\ -0{,}82,\ 0{,}45\)', '−0,82 ligger 0,82 från 0, längre än 0,79. Det visar det starkaste sambandet.')]))

    xs, ys = [1, 2, 3, 4, 5, 6, 7], [12, 20, 11, 22, 15, 24, 17]
    rv = r_(xs, ys)
    K(DV, 2, p('Sju elever har angett hur många böcker \\(x\\) de läste under sommarlovet. I tabellen visas också deras poäng \\(y\\) på ett läsprov i augusti.')
      + rad(r'\(x\) (böcker)', r'\(y\) (poäng)', xs, ys)
      + p(r'Bestäm korrelationskoefficienten \(r\) och beskriv sambandet.'),
      ggsteg('kk-bocker', xs, ys, 'böckerna och poängen', 'antalet böcker', 'poängen')
      + [li(rf'\(r\approx{d(rv)}\) ligger närmare \(0\) än \(1\)', p('Sambandet är svagt och positivt. De som läste fler böcker fick oftast lite fler poäng, men spridningen är stor.'))],
      f'r ≈ {tx(rv)}. Sambandet är svagt och positivt.', 'Gör en linjär regression i GeoGebra och visa statistiken med Σx.',
      round(rv, 3), tol=0.005, mr=True, gg=True, formaga=('procedur', 'begrepp'))

    rb = rr(BOLL)
    r = 'Det finns ett tydligt samband, men det är inte linjärt.'
    f = pfig(BOLL, 0, 1.95, 0, 5.4, [0.2 * i for i in range(10)], range(0, 6), 's', 'm',
             'Punktdiagram med tio punkter som först stiger och sedan faller i en båge')
    K(UP, 2, p(r'Punktdiagrammet visar höjden \(y\) m för en boll \(x\) s efter att den kastades uppåt. '
               rf'Korrelationskoefficienten är \(r\approx{d(rb, 2)}\).') + f + p('Vilket påstående stämmer?'),
      [li(r'\(r\) mäter bara linjära samband', p('r nära 0 betyder att punkterna inte ligger nära en rät linje. Det kan ändå finnas ett annat samband.')),
       li('Titta på diagrammet', p('Bollen stiger och faller. Höjden beror tydligt på tiden, men punkterna bildar en båge, inte en rät linje.'))],
      'Det finns ett tydligt samband som inte är linjärt.', 'Beror höjden på tiden? Ligger punkterna på en rät linje?', r,
      formaga=('begrepp', 'resonemang'),
      alt=alt4(r, [('Det finns inget samband mellan tiden och höjden.', 'Höjden beror tydligt på tiden. r mäter bara hur nära en rät linje punkterna ligger.'),
                   ('Sambandet är starkt och linjärt.', 'Punkterna bildar en båge, inte en rät linje.'),
                   ('Mätningen måste vara fel, eftersom r är nära 0.', 'Mätningen kan mycket väl stämma. Ett böjt samband kan ge r nära 0.')]))

    # ================================================================== nivå 3
    xs, ys = [2, 3, 4, 5, 6, 7, 8, 9], [45, 50, 58, 20, 66, 71, 77, 84]
    r1 = r_(xs, ys)
    r2 = r_([x for x in xs if x != 5], [y for x, y in zip(xs, ys) if x != 5])
    q = K(DV, 3, p('Lisa hänger vikter i en fjäder och mäter fjäderns längd. I tabellen visas vikten \\(x\\) hg och längden \\(y\\) mm. '
                   'Hon har läst av ett av värdena fel.')
          + rad(r'\(x\) (hg)', r'\(y\) (mm)', xs, ys)
          + p(r'Bestäm \(r\) för alla mätvärden. Bestäm sedan \(r\) när det felaktiga värdet är borttaget.'),
          ggsteg('kk-fjader', xs, ys, 'vikterna och längderna', 'vikterna', 'längderna')
          + [li(rf'Alla värden: \(r\approx{d(r1)}\)', p('Längden 20 mm vid 5 hg är kortare än vid 2 hg. Den punkten avviker mycket från de andra.')),
             li('Ta bort det felaktiga värdet', p('Ta bort raden med 5 och 20 i kalkylbladet och gör analysen igen.'),
                mt(rf'r\approx{d(r2)}')),
             li(r'Jämför: \(r\) ligger mycket närmare \(1\)', p('En enda felaktig punkt kan göra att r blir betydligt mindre.'))],
          f'Med alla värden är r ≈ {tx(r1)}, och utan det felaktiga är r ≈ {tx(r2)}.',
          'Vilken längd passar inte med de andra? Gör analysen med och utan den.', [round(r1, 3), round(r2, 3)], mr=True, gg=True,
          formaga=('procedur', 'resonemang'))
    ordnad(q, [round(r1, 3), round(r2, 3)], ['r med alla värden', 'r utan det felaktiga värdet'], tol=0.005)

    r = 'Joel har fel. Punkterna böjer uppåt, så en linjär modell passar dåligt trots att r är stort.'
    f = pfig(BAKT, 0, 10.6, 0, 45, range(0, 11), range(0, 46, 5), 'h', 'tusental',
             'Punktdiagram med elva punkter som först stiger långsamt och sedan allt brantare')
    K(UP, 3, p(r'Punktdiagrammet visar antalet bakterier \(y\) tusen i en odling \(x\) timmar efter starten. '
               r'Joel räknar ut \(r\approx0{,}93\) och säger att en linjär modell passar bra.') + f + p('Vilket påstående stämmer?'),
      [li(r'\(r\) mäter bara hur nära en rät linje punkterna ligger', p('Ett högt r kan komma från en kurva som stiger hela tiden.')),
       li('Titta på mönstret', p('Punkterna ligger över en rät linje i början och slutet och under den i mitten. De följer en kurva som blir allt brantare, så en exponentiell modell passar bättre.'))],
      'Joel har fel: punkterna böjer uppåt, så en linjär modell passar dåligt.', 'Ligger punkterna runt en rät linje, eller bildar de en kurva?', r,
      formaga=('resonemang', 'modellering'),
      alt=alt4(r, [('Joel har rätt, eftersom r ligger nära 1.', 'Ett högt r betyder inte att sambandet är linjärt. Punkterna bildar en kurva.'),
                   ('Joel har fel, eftersom r måste vara exakt 1 för att en linjär modell ska passa.', 'En linjär modell kan passa bra när punkterna är spridda runt en linje, även om r är mindre än 1.'),
                   ('Joel har fel, eftersom sambandet är negativt.', 'Punkterna stiger, så sambandet är positivt.')]))

    r = 'Diagram A'
    f = paneler([('A', AN_A, 3, 15, 0, 12, range(4, 15, 2), range(0, 13, 2)),
                 ('B', AN_B, 3, 15, 0, 12, range(4, 15, 2), range(0, 13, 2))],
                'Två punktdiagram. A: punkter spridda runt en stigande rät linje. B: punkter som stiger, planar ut och vänder neråt i en båge.', W1=250)
    K(UP, 3, p(r'I båda diagrammen är korrelationskoefficienten \(r\approx0{,}82\).') + f
      + p('I vilket diagram passar en linjär modell bäst?'),
      [li(r'Samma \(r\) kan komma från olika mönster', p('r säger hur nära en rät linje punkterna ligger, men inte om de följer en kurva.')),
       li('Jämför mönstren', p('I A är punkterna spridda åt båda hållen runt en stigande linje. I B bildar de en båge som planar ut och vänder neråt. En linjär modell passar bäst i A.'))],
      'En linjär modell passar bäst i diagram A.', 'Ligger punkterna slumpvis runt en linje, eller följer de en kurva?', r,
      formaga=('resonemang', 'modellering'),
      alt=alt4(r, [('Diagram B', 'Punkterna i B bildar en båge som vänder neråt. En rät linje följer inte bågen.'),
                   ('Lika bra i båda, eftersom r är lika stort', 'Samma r kan komma från helt olika mönster. Titta alltid på diagrammet.'),
                   ('I inget av dem, eftersom r är mindre än 0,9', 'Punkterna i A är spridda runt en rät linje utan något böjt mönster. Där passar en linjär modell.')]))

    r = 'I årskurs 9 är alla nästan lika gamla, så längden beror mest på annat än åldern.'
    K(TO, 3, p(r'Bland alla elever i årskurs 1–9 på en skola är korrelationen mellan ålder och längd stark, \(r=0{,}9\). '
               r'Bland bara eleverna i årskurs 9 är \(r=0{,}1\).') + p('Vilken förklaring är rimligast?'),
      [li(r'\(r\) beskriver sambandet i just de data man har', p('Om x varierar mycket lite kan resten av skillnaderna i y dominera.')),
       li('Jämför åldrarna', p('I årskurs 1–9 skiljer åldrarna åtta år, och längden ökar tydligt med åldern. I årskurs 9 skiljer åldrarna högst ett år, så skillnaderna i längd beror mest på annat.'))],
      'I årskurs 9 varierar åldern så lite att sambandet blir svagt.', 'Hur mycket skiljer åldrarna i årskurs 9?', r, formaga=('resonemang',),
      alt=alt4(r, [('Mätningen i årskurs 9 måste vara fel.', 'Båda värdena kan stämma. När åldrarna varierar lite blir sambandet med åldern svagt.'),
                   ('Elever i årskurs 9 har slutat växa.', 'Många växer fortfarande i årskurs 9. Förklaringen är att åldern varierar mycket lite inom en årskurs.'),
                   ('Längden orsakar inte åldern, så r blir mindre.', 'Orsak och verkan förklarar inte skillnaden. Det är att åldrarna ligger så nära varandra.')]))

    xs, gl, so = [14, 17, 20, 22, 25, 27, 30], [120, 150, 190, 210, 260, 280, 330], [95, 90, 70, 82, 60, 64, 50]
    rg, rs = r_(xs, gl), r_(xs, so)
    q = K(DV, 3, p('En kiosk antecknar dagens högsta temperatur \\(x\\) °C och hur många glassar och portioner soppa som säljs.')
          + tabell([r'\(x\) (°C)'] + [tl(v) for v in xs], [['Glass (st)'] + [tl(v) for v in gl], ['Soppa (portioner)'] + [tl(v) for v in so]], 440)
          + p(r'Bestäm \(r\) för sambandet mellan temperaturen och glassen och för sambandet mellan temperaturen och soppan. Vilken vara har starkast linjärt samband med temperaturen?'),
          [GGTXT,
           li(rf'Glass: \(r\approx{d(rg)}\)', p('Temperaturerna i kolumn A och glassarna i kolumn B.')),
           li(rf'Soppa: \(r\approx{d(rs)}\)', p('Byt kolumn B mot soppan och gör analysen igen.')),
           li(r'Jämför hur nära \(-1\) eller \(1\) värdena ligger', p(f'Avståndet från {tx(rg)} till 1 är mindre än avståndet från {tx(rs)} till −1. Glassen har det starkaste sambandet. Det är positivt, medan soppan säljer sämre när det är varmt.'))],
          f'Glass: r ≈ {tx(rg)}. Soppa: r ≈ {tx(rs)}. Glassen har det starkaste sambandet.',
          'Gör två analyser med samma x-värden. Jämför hur nära ±1 r-värdena ligger.', [round(rg, 3), round(rs, 3)], mr=True, gg=True,
          formaga=('procedur', 'begrepp'))
    ordnad(q, [round(rg, 3), round(rs, 3)], ['r för glass', 'r för soppa'], tol=0.005)

    # ================================================================== nivå 4
    xa, ya, xb, yb = [1, 2, 3, 4, 5], [8, 6, 5, 3, 2], [6, 7, 8, 9, 10], [14, 12, 11, 9, 8]
    ra, rt = r_(xa, ya), r_(xa + xb, ya + yb)
    q = K(DV, 4, p('Tio elever har angett hur många timmar \\(x\\) i veckan de är på sociala medier och hur många timmar \\(y\\) i veckan de gör läxor. '
                   'Grupp A går i årskurs 1 och grupp B i årskurs 3.')
          + tabell(['', r'\(x\) (h)', r'\(y\) (h)'], [['A'] + [', '.join(map(str, xa)), ', '.join(map(str, ya))],
                                                    ['B'] + [', '.join(map(str, xb)), ', '.join(map(str, yb))]], 380)
          + p(r'Bestäm \(r\) för grupp A och \(r\) för alla tio elever tillsammans. Förklara skillnaden.'),
          [GGTXT,
           li(rf'Grupp A: \(r\approx{d(ra)}\)', p('Inom gruppen gör de som är mer på sociala medier färre läxor. Grupp B ger samma värde.')),
           li(rf'Alla tio: \(r\approx{d(rt)}\)', p('Skriv alla tio elevernas värden i samma två kolumner.')),
           li(r'Varför byter \(r\) tecken?', p('Eleverna i årskurs 3 är både mer på sociala medier och gör mer läxor än eleverna i årskurs 1. '
                                              'Tillsammans bildar grupperna ett stigande mönster, fast sambandet är negativt inom varje grupp.'))],
          f'Grupp A: r ≈ {tx(ra)}. Alla tio: r ≈ {tx(rt)}. Inom grupperna är sambandet negativt, men årskurs 3 har mer av båda.',
          'Gör en analys för grupp A och en för alla tio. Jämför grupperna med varandra.', [round(ra, 3), round(rt, 3)], mr=True, gg=True,
          formaga=('procedur', 'resonemang'))
    ordnad(q, [round(ra, 3), round(rt, 3)], ['r för grupp A', 'r för alla tio'], tol=0.005)

    q = K(TO, 4, p(r'Punkterna \((1,\ 4)\), \((3,\ a)\), \((b,\ 16)\) och \((7,\ 22)\) har korrelationskoefficienten \(r=1\).')
          + p(r'Bestäm \(a\) och \(b\).'),
          [li(r'\(r=1\): alla punkter ligger på en stigande rät linje', p('Linjen går genom (1, 4) och (7, 22).')),
           li(r'Lutningen \(k=\dfrac{y_2-y_1}{x_2-x_1}\)', mt(r'k=\frac{22-4}{7-1}=\frac{18}{6}=3')),
           li(r'Linjens ekvation \(y=kx+m\)', al(r'4=3\cdot1+m', r'm=1', r'y=3x+1')),
           li(r'Sätt in \(x=3\) och \(y=16\)', al(r'a=3\cdot3+1=10', r'16=3b+1\ \Rightarrow\ b=5'))],
          'a = 10 och b = 5.', 'r = 1 betyder att alla punkter ligger på samma linje. Bestäm linjen med de två kända punkterna.', [10, 5],
          formaga=('problemlösning', 'begrepp'))
    ordnad(q, [10, 5], ['a', 'b'], tol=0)

    xs, ys = list(range(10)), [20.0, 22.1, 23.6, 26.0, 27.4, 29.5, 28.6, 26.1, 24.0, 22.5]
    ra, r6 = r_(xs, ys), r_(xs[:6], ys[:6])
    q = K(DV, 4, p('I tabellen visas temperaturen \\(y\\) °C i ett växthus \\(x\\) timmar efter kl. 8 en dag.')
          + rad(r'\(x\) (h)', r'\(y\) (°C)', xs, ys, 460)
          + p(r'Bestäm \(r\) för alla tio mätningarna och \(r\) för mätningarna kl. 8–13. Förklara skillnaden.'),
          [GGTXT,
           li(rf'Alla tio mätningarna: \(r\approx{d(ra)}\)', p('Temperaturen stiger fram till kl. 13 och sjunker sedan.')),
           li(rf'Kl. 8–13 (\(x=0\) till \(x=5\)): \(r\approx{d(r6)}\)', p('Ta bort de fyra sista raderna och gör analysen igen.')),
           li(r'Förklara skillnaden', p('Under förmiddagen stiger temperaturen nästan linjärt, så r ligger nära 1. Över hela dagen bildar punkterna en båge, och då ger en rät linje en dålig beskrivning.'))],
          f'Alla tio: r ≈ {tx(ra)}. Kl. 8–13: r ≈ {tx(r6)}. Under förmiddagen är ökningen nästan linjär.',
          'Gör en analys med alla tio mätningarna och en med de sex första.', [round(ra, 3), round(r6, 3)], mr=True, gg=True,
          formaga=('procedur', 'resonemang'))
    ordnad(q, [round(ra, 3), round(r6, 3)], ['r för alla tio', 'r för kl. 8–13'], tol=0.005)

    # ================================================================== nivå 5
    rp = {v: r_([1, 2, 3, 4, 5], [3, 5, 7, 9, v]) for v in (0, 1, 2)}
    assert abs(rp[1]) < 1e-12 and rp[0] < 0 < rp[2]
    q = K(DV, 5, p(r'Punkterna \((1,\ 3)\), \((2,\ 5)\), \((3,\ 7)\) och \((4,\ 9)\) ligger på en rät linje. En femte punkt \((5,\ p)\) läggs till.')
          + p(r'Bestäm \(p\) så att \(r=1\). Bestäm också \(p\) så att \(r=0\).'),
          [li(r'\(r=1\): punkten ska ligga på linjen \(y=2x+1\)', p('Linjen ökar med 2 för varje steg i x och går genom (1, 3).'),
              mt(r'p=2\cdot5+1=11')),
           li(r'\(r=0\): pröva olika \(p\) i GeoGebra', p('Skriv punkterna i kalkylbladet, med p i cell B5. Gör en tvåvariabels regressionsanalys, klicka på Σx och ändra värdet i B5. Analysen uppdateras direkt.'),
              tabell([r'\(p\)', r'\(r\)'], [['0', tx(rp[0])], ['1', '0'], ['2', tx(rp[2])]], 220)),
           li(r'\(r=0\) när \(p=1\)', p('Med p = 1 drar den sista punkten ner så mycket att punkterna inte längre lutar åt något håll. Regressionslinjen blir y = 5, utan lutning.'))],
          'r = 1 när p = 11 och r = 0 när p = 1.', 'För r = 1: vilken linje? För r = 0: pröva olika p i GeoGebra.', [11, 1], mr=True, gg=True,
          formaga=('problemlösning', 'begrepp'))
    ordnad(q, [11, 1], ['p för r = 1', 'p för r = 0'], tol=0)

    xs, ys = list(range(1, 9)), [5, 7, 10, 11, 15, 12, 19, 21]
    utan = {x: r_(xs[:i] + xs[i + 1:], ys[:i] + ys[i + 1:]) for i, x in enumerate(xs)}
    bast = max(utan, key=utan.get)
    assert bast == 6 and sorted(utan.values())[-2] < utan[6] - 0.03
    q = K(DV, 5, p('Ida mäter höjden \\(y\\) cm på en gurkplanta en gång i veckan under åtta veckor. Hon tror att en av mätningarna är fel.')
          + rad(r'\(x\) (vecka)', r'\(y\) (cm)', xs, ys)
          + p(r'Vilken mätning ska tas bort för att \(r\) ska bli så nära 1 som möjligt? Bestäm också \(r\) utan den mätningen.'),
          [li(rf'Alla mätningar: \(r\approx{d(r_(xs, ys))}\)', p('Gör en linjär regression i GeoGebra och klicka på Σx.')),
           li(r'Ta bort en mätning i taget och läs av \(r\)',
              tabell(['Borttagen vecka'] + [str(x) for x in xs], [[r'\(r\)'] + [tx(utan[x]) for x in xs]], 460)),
           li(rf'Störst \(r\) utan vecka 6: \(r\approx{d(utan[6])}\)', p('Vecka 6 är lägre än vecka 5, fast plantan borde ha vuxit. Utan den ligger punkterna nästan på en rät linje.'))],
          f'Mätningen vecka 6 ska tas bort. Då blir r ≈ {tx(utan[6])}.', 'Vilken höjd passar inte med de andra? Pröva att ta bort den i GeoGebra.',
          [6, round(utan[6], 3)], mr=True, gg=True, formaga=('problemlösning', 'procedur'))
    ordnad(q, [6, round(utan[6], 3)], ['vecka', 'r'], tol=0.005)
    q['tolerans'] = [0, 0.005]


bygg()
if '--geogebra' in sys.argv:
    (ROOT / 'tools' / 'ma2-korrelation-2026-12-10-geogebra.json').write_text(
        json.dumps({'jobs': GGJOBB}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(GGJOBB), 'GeoGebra-jobb')
G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
