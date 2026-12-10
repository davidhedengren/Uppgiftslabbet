r"""Påfyllnad Ma2 ekvationssystem i tillämpningar (10 december 2026), omgång 38 i den löpande Ma2-påfyllnaden.

Området hade 56 kort, många med biljetter och kaféer. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10,
nivå 3: 5, nivå 4: 3, nivå 5: 2) med nya sammanhang: klätterhall, cykeluthyrning, planka, släpvagn (graf), godis,
basket, marknad, kanot, bondgård, pizza (kontroll), odling, bowling, luvtröjor, mjölk och grädde, flyg, simhall (graf),
tvåsiffrigt tal, kafeteria, loppis (lösning som inte är heltal), elräkning, äggkartonger, ålder, rea, cyklister,
löpning, Celsius och Fahrenheit, UF-företag (graf), kontantkort, saltlösning, cykling i vind, taxi och rulltrappa.
Inga svar upprepar ett annat kort i området. Logg: agent/MA2_EKVATIONSSYSTEM_TILLAMPNINGAR_2026-12-10.md.

  python tools/bygg-ma2-ekvationssystem-tillampningar-2026-12-10.py [--skriv]
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, ordnad, tabell  # noqa: E402
from a_uppgifter_hjalp import mt, p, li, BLA, ROD, GRON, ORA, INK, GRA, LJUS, svg, tt, linje, pil, rekt  # noqa: E402

_src = (Path(__file__).parent / 'bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py').read_text(encoding='utf-8')
_src = _src[:_src.index('\ndef bygg():')]
_bl = importlib.util.module_from_spec(importlib.util.spec_from_loader('bl', loader=None))
_bl.__file__ = __file__
exec(compile(_src.replace("G = Omgang(", "G = None and Omgang(").replace("K = G.K", "K = None"), 'bl', 'exec'), _bl.__dict__)
gr, r_ = _bl.gr, _bl.r_

G = Omgang('ekvationssystem_tillampningar', 1, K2ABC, 'ma2 ekvationssystem tillampningar 2026-12-10')
K = G.K
EK, BL, ST = 'Ekonomiska problem med ekvationssystem', 'Blandnings-, rörelse- och talproblem', 'Ställa upp ekvationssystem'
VATTEN = '#d7ecf7'


def sy(a, b):
    return r'\begin{cases}' + a + r'\\' + b + r'\end{cases}'


def SY(a, b):
    return p(r'\[' + sy(a, b) + r'\]')


def los(e1, e2):
    """Löser a1x+b1y=c1, a2x+b2y=c2 exakt (för kontroll)."""
    (a1, b1, c1), (a2, b2, c2) = e1, e2
    d = Fr(a1) * b2 - Fr(a2) * b1
    return (Fr(c1) * b2 - Fr(c2) * b1) / d, (Fr(a1) * c2 - Fr(a2) * c1) / d


def par(q, e1, e2, svar, lab, enhet=None):
    """Ordnat svar; kontrollerar att svaret löser systemet a1x+b1y=c1, a2x+b2y=c2."""
    if e1 is not None:
        assert los(e1, e2) == tuple(Fr(v).limit_denominator(1000) for v in svar), (los(e1, e2), svar)
    ordnad(q, list(svar), list(lab))
    if isinstance(enhet, (list, tuple)):
        q['svarEnhet'] = list(enhet)
    elif enhet:
        q['svarEnhet'] = [enhet] * len(svar)
    return q


def L(k, m):
    return lambda x: k * x + m  # noqa: E731


# ------------------------------------------------------------------ figurer
def fig_planka():
    W, H, x0, x1, xs = 440, 130, 30, 410, 30 + 380 * 19 / 31
    b = (rekt(x0, 62, xs - x0, 30, '#f1dcc0', INK, 2, 2) + rekt(xs, 62, x1 - xs, 30, '#f1dcc0', INK, 2, 2)
         + linje(xs, 52, xs, 102, ROD, 2, '5 4')
         + linje(x0, 32, x1, 32, INK, 1.5) + linje(x0, 26, x0, 38, INK, 1.5) + linje(x1, 26, x1, 38, INK, 1.5)
         + tt((x0 + x1) / 2, 24, '31 dm', 15, bold=True)
         + tt((x0 + xs) / 2, 82, 'längre del', 14) + tt((xs + x1) / 2, 82, 'kortare del', 14)
         + tt(xs, 120, 'sågsnitt', 13, fill=ROD))
    return svg(W, H, b, 'En planka som är 31 dm lång delas av ett sågsnitt i en längre och en kortare del.')


def fig_kanot():
    W, H = 440, 190
    b = rekt(0, 20, W, 150, VATTEN, 'none', 0, 0)
    for x in (40, 190, 340):
        b += pil(x, 95, x + 60, 95, GRA, 2, 9)
    b += tt(220, 116, 'strömmen', 13, fill=GRA)
    b += (pil(60, 55, 230, 55, BLA, 3) + tt(60, 44, 'med strömmen: 8 km/h', 15, 'start', BLA, bold=True)
          + pil(380, 145, 196, 145, ROD, 3) + tt(380, 164, 'mot strömmen: 4 km/h', 15, 'end', ROD, bold=True))
    return svg(W, H, b, 'En å där vattnet strömmar åt höger. Med strömmen är kanotens fart 8 km/h och mot strömmen 4 km/h.')


def fig_odling():
    W, H = 380, 210
    b = (rekt(70, 40, 240, 120, '#dcefd9', GRON, 2.5, 2)
         + tt(190, 30, 'längd', 15) + tt(62, 105, 'bredd', 15, 'end')
         + tt(190, 105, 'omkrets 42 m', 15, fill=GRON, bold=True)
         + tt(190, 190, 'Längden är 5 m större än bredden.', 14, fill=GRA))
    return svg(W, H, b, 'En rektangulär odling med omkretsen 42 m. Sidorna heter längd och bredd.')


def fig_blandning():
    W, H = 470, 190

    def kanna(x, w, h, fill, t1, t2):
        return (rekt(x, 150 - h, w, h, fill, INK, 2, 4) + tt(x + w / 2, 150 - h / 2 + 5, t1, 14, bold=True)
                + tt(x + w / 2, 174, t2, 14))

    b = (kanna(20, 100, 70, '#fbfaf3', 'x liter', 'mjölk, 3 % fett') + tt(140, 120, '+', 26, bold=True)
         + kanna(160, 100, 40, '#fff3dc', 'y liter', 'grädde, 15 % fett') + tt(285, 120, '=', 26, bold=True)
         + kanna(310, 140, 110, '#fdf7ea', '6 liter', 'blandning, 5 % fett'))
    return svg(W, H, b, 'x liter mjölk med 3 % fett och y liter grädde med 15 % fett blir 6 liter med 5 % fett.')


def fig_lopning():
    W, H, x0, x1 = 450, 120, 20, 430
    xs = x0 + (x1 - x0) * 9 / 12
    b = (rekt(x0, 50, xs - x0, 26, '#d7e9f5', BLA, 2, 2) + rekt(xs, 50, x1 - xs, 26, '#e3f1e0', GRON, 2, 2)
         + tt((x0 + xs) / 2, 68, 'springer: 10 km/h', 14, fill=BLA, bold=True)
         + tt((xs + x1) / 2, 68, 'går: 5 km/h', 14, fill=GRON, bold=True)
         + linje(x0, 28, x1, 28, INK, 1.5) + linje(x0, 22, x0, 34, INK, 1.5) + linje(x1, 22, x1, 34, INK, 1.5)
         + tt((x0 + x1) / 2, 20, '12 km på 1,5 timmar', 15, bold=True)
         + tt(x0, 100, 'start', 13, 'start', GRA) + tt(x1, 100, 'mål', 13, 'end', GRA))
    return svg(W, H, b, 'Johannas 12 km på 1,5 timmar: först springer hon med 10 km/h, sedan går hon med 5 km/h.')


def bygg():
    KON = r'Kontroll: sätt in värdena i båda ekvationerna'

    # ================================================================== nivå 1
    r = r'\(\begin{cases}x+y=12\\160x+110y=1\,620\end{cases}\)'
    K(ST, 1, p('En grupp på 12 personer går till en klätterhall. Inträdet kostar 160 kr för vuxna och 110 kr för '
               'ungdomar. Gruppen betalar 1 620 kr.')
      + p(r'Låt \(x\) vara antalet vuxna och \(y\) antalet ungdomar. Vilket ekvationssystem beskriver situationen?'),
      [li(r'Antalet personer: \(x+y=12\)', p('Vuxna och ungdomar är tillsammans 12 personer.')),
       li(r'Kostnaden: \(160x+110y=1\,620\)', p(r'\(x\) vuxna kostar \(160x\) kr och \(y\) ungdomar kostar \(110y\) kr.')),
       li(r'Kontroll med lösningen \(x=6\) och \(y=6\)', mt(r'6+6=12,\qquad 160\cdot6+110\cdot6=960+660=1\,620'))],
      r, 'En ekvation räknar personer och en räknar kronor. Vilket pris hör ihop med de vuxna?', r, fmt='text',
      formaga=('modellering', 'begrepp'),
      alt=[(r'\(\begin{cases}x+y=1\,620\\160x+110y=12\end{cases}\)', 'Antalet personer och beloppet har bytt plats.'),
           (r'\(\begin{cases}x+y=12\\110x+160y=1\,620\end{cases}\)', 'Priserna har bytt plats. Vuxna kostar 160 kr, så 160 hör ihop med x.'),
           (r, None),
           (r'\(\begin{cases}x\cdot y=12\\160x+110y=1\,620\end{cases}\)', 'Antalet personer är summan x + y, inte produkten.')])

    q = K(EK, 1, p('En cykeluthyrning tar en fast avgift och ett pris per timme. Att hyra en cykel i 2 timmar kostar '
                   '130 kr och i 5 timmar kostar det 250 kr.')
          + p('Bestäm priset per timme och den fasta avgiften.'),
          [li(r'Ställ upp ekvationerna med priset \(k\) kr per timme och avgiften \(m\) kr', mt(sy('m+2k=130', 'm+5k=250'))),
           li(r'Subtrahera: \(m\) tar ut varandra', mt(r'3k=120\quad\Rightarrow\quad k=40')),
           li(r'Sätt in \(k=40\) i \(m+2k=130\)', mt(r'm+80=130\quad\Rightarrow\quad m=50')),
           li(KON, mt(r'50+2\cdot40=130,\qquad 50+5\cdot40=250'))],
          'Priset är 40 kr per timme och den fasta avgiften är 50 kr.',
          'Skillnaden mellan hyrorna beror bara på de 3 extra timmarna.', [40, 50])
    par(q, (2, 1, 130), (5, 1, 250), [40, 50], ['pris per timme', 'fast avgift'], 'kr')

    q = K(BL, 1, p('En planka som är 31 dm lång sågas i två delar. Den ena delen ska bli 7 dm längre än den andra. '
                   'Hur långa blir delarna?') + fig_planka(),
          [li(r'Två villkor för den längre delen \(x\) och den kortare delen \(y\)', mt(sy('x+y=31', 'x-y=7'))),
           li(r'Addera ekvationerna: \(y\) och \(-y\) tar ut varandra', mt(r'2x=38\quad\Rightarrow\quad x=19')),
           li(r'Sätt in \(x=19\) i \(x+y=31\)', mt(r'19+y=31\quad\Rightarrow\quad y=12')),
           li(KON, mt(r'19+12=31,\qquad 19-12=7'))],
          'Delarna blir 19 dm och 12 dm.', 'Delarna är tillsammans 31 dm, och skillnaden mellan dem är 7 dm.', [19, 12])
    par(q, (1, 1, 31), (1, -1, 7), [19, 12], ['längre delen', 'kortare delen'], 'dm')

    f = gr([(L(10, 200), BLA, 0, 32.5), (L(15, 100), ROD, 0, 32.5)], 0, 32.5, 0, 650, r_(0, 30, 5), r_(0, 600, 100),
           'Kostnaden i kr för x mil: firma A (blå) y = 200 + 10x och firma B (röd) y = 100 + 15x.',
           texter=[(2.5, 272, 'A', BLA), (8, 165, 'B', ROD)], xl='mil', yl='kr', H=300, ml=50)
    q = K(EK, 1, p('Två firmor hyr ut släpvagnar. Firma A tar 200 kr plus 10 kr per mil och firma B tar 100 kr plus '
                   '15 kr per mil. I figuren visas kostnaden \\(y\\) kr för \\(x\\) mil hos båda firmorna.') + f
          + p('Vid hur många mil kostar firmorna lika mycket, och vad kostar hyran då?'),
          [li(r'Lika kostnad: skärningspunkten \((x,\ y)\) ligger på båda linjerna', p(r'Linjerna skär varandra i \((20,\ 400)\).')),
           li(r'Kontroll: \(200+10x=100+15x\)', mt(r'200+10\cdot20=400,\qquad 100+15\cdot20=400'))],
          'Firmorna kostar lika mycket vid 20 mil. Hyran är då 400 kr.',
          'Leta upp punkten där linjerna korsar varandra och läs av båda koordinaterna.', [20, 400])
    par(q, (-10, 1, 200), (-15, 1, 100), [20, 400], ['sträcka', 'kostnad'], ['mil', 'kr'])

    q = K(BL, 1, p('I en godispåse finns 60 bitar, sura och söta. Det finns fyra gånger så många söta bitar som sura. '
                   'Hur många sura och hur många söta bitar finns i påsen?'),
          [li(r'Två villkor för \(x\) sura och \(y\) söta bitar', mt(sy('x+y=60', 'y=4x'))),
           li(r'Substitutionsmetoden: ersätt \(y\) med \(4x\)', mt(r'x+4x=60\quad\Rightarrow\quad5x=60\quad\Rightarrow\quad x=12')),
           li(r'Sätt in \(x=12\) i \(y=4x\)', mt(r'y=4\cdot12=48')),
           li(KON, mt(r'12+48=60,\qquad 48=4\cdot12'))],
          'Det finns 12 sura och 48 söta bitar.', 'Skriv de söta bitarna med hjälp av de sura och sätt in i summan.', [12, 48])
    par(q, (1, 1, 60), (-4, 1, 0), [12, 48], ['sura', 'söta'])

    r = 'Laget fick 22 poäng på dessa korgar.'
    K(ST, 1, p(r'I en basketmatch gjorde ett lag \(x\) tvåpoängskorgar och \(y\) trepoängskorgar. Matchen beskrivs '
               r'av ekvationssystemet') + SY('x+y=9', '2x+3y=22') + p(r'Vad betyder ekvationen \(2x+3y=22\)?'),
      [li(r'\(2x\) är poängen från tvåpoängskorgarna', p(r'Varje tvåpoängskorg ger 2 poäng, så \(x\) korgar ger \(2x\) poäng.')),
       li(r'\(3y\) är poängen från trepoängskorgarna', p(r'På samma sätt ger \(y\) trepoängskorgar \(3y\) poäng.')),
       li(r'Summan \(2x+3y\) är poängen från alla korgar', p(r'Ekvationen \(x+y=9\) räknar korgar och \(2x+3y=22\) räknar poäng. '
                                                           r'Lösningen \(x=5\), \(y=4\) ger \(10+12=22\).'))],
      r, 'Vad får laget för varje tvåpoängskorg och varje trepoängskorg?', r, fmt='text', formaga=('begrepp', 'modellering'),
      alt=[('Laget gjorde 22 korgar.', 'Antalet korgar är x + y = 9. Uttrycket 2x + 3y räknar poäng.'),
           (r, None),
           ('Laget gjorde 2 tvåpoängskorgar och 3 trepoängskorgar.', 'Talen 2 och 3 är poängen för varje korg, inte antalet korgar.'),
           ('Laget fick 22 poäng mer än motståndarna.', 'Ekvationen säger inget om motståndarna. Den räknar lagets egna poäng.')])

    q = K(EK, 1, p('På en marknad kostar 2 kg potatis och 1 kg morötter 41 kr. Ett kilo potatis och ett kilo morötter '
                   'kostar 29 kr. Vad kostar ett kilo potatis och vad kostar ett kilo morötter?'),
          [li(r'Ställ upp ekvationerna med kilopriserna \(p\) och \(m\) kr', mt(sy('2p+m=41', 'p+m=29'))),
           li(r'Subtrahera: \(m\) tar ut varandra', mt(r'p=41-29=12')),
           li(r'Sätt in \(p=12\) i \(p+m=29\)', mt(r'12+m=29\quad\Rightarrow\quad m=17')),
           li(KON, mt(r'2\cdot12+17=41,\qquad 12+17=29'))],
          'Potatisen kostar 12 kr per kilo och morötterna 17 kr per kilo.',
          'Det första köpet innehåller ett kilo potatis mer än det andra. Vad kostar det kilot?', [12, 17])
    par(q, (2, 1, 41), (1, 1, 29), [12, 17], ['potatis', 'morötter'], 'kr')

    q = K(BL, 1, p('Kristin paddlar kanot på en å. Med strömmen har kanoten farten 8 km/h och mot strömmen 4 km/h. '
                   'Hur stor är kanotens fart i stilla vatten, och hur stor är strömmens fart?') + fig_kanot(),
          [li(r'Kanotens fart \(v\) och strömmens fart \(u\)', p('Med strömmen läggs farterna ihop, mot strömmen dras strömmen bort.')
              + mt(sy('v+u=8', 'v-u=4'))),
           li(r'Addera ekvationerna: \(u\) och \(-u\) tar ut varandra', mt(r'2v=12\quad\Rightarrow\quad v=6')),
           li(r'Sätt in \(v=6\) i \(v+u=8\)', mt(r'6+u=8\quad\Rightarrow\quad u=2'))],
          'Kanotens fart i stilla vatten är 6 km/h och strömmens fart är 2 km/h.',
          'Med strömmen hjälper strömmen till. Mot strömmen bromsar den.', [6, 2])
    par(q, (1, 1, 8), (1, -1, 4), [6, 2], ['kanoten', 'strömmen'], 'km/h')

    q = K(BL, 1, p('På en bondgård finns ankor och får. Djuren har tillsammans 18 huvuden och 50 ben. '
                   'Hur många ankor och hur många får finns det?'),
          [li(r'Huvuden och ben för \(a\) ankor och \(f\) får', p('En anka har 2 ben och ett får har 4 ben.') + mt(sy('a+f=18', '2a+4f=50'))),
           li(r'Multiplicera \(a+f=18\) med 2 och subtrahera', mt(r'(2a+4f)-(2a+2f)=50-36\quad\Rightarrow\quad 2f=14\quad\Rightarrow\quad f=7')),
           li(r'Sätt in \(f=7\) i \(a+f=18\)', mt(r'a=18-7=11')),
           li(KON, mt(r'11+7=18,\qquad 2\cdot11+4\cdot7=22+28=50'))],
          'Det finns 11 ankor och 7 får.', 'Varje djur har ett huvud. Hur många ben har en anka och ett får?', [11, 7])
    par(q, (1, 1, 18), (2, 4, 50), [11, 7], ['ankor', 'får'])

    r = 'Ja, priserna stämmer i båda villkoren.'
    K(EK, 1, p('Två pizzor och en sallad kostar 260 kr. En pizza och två sallader kostar 235 kr. Hugo tror att en '
               'pizza kostar 95 kr och en sallad 70 kr. Stämmer det?'),
      [li(r'Ekvationerna med pizzapriset \(p\) och salladspriset \(s\)', mt(sy('2p+s=260', 'p+2s=235'))),
       li(r'Sätt in \(p=95\) och \(s=70\) i båda ekvationerna', mt(r'2\cdot95+70=260,\qquad 95+2\cdot70=235')),
       li('Båda ekvationerna stämmer', p('Priserna löser ekvationssystemet, så Hugo har rätt.'))],
      r, 'Sätt in Hugos priser i båda villkoren. Det räcker inte att ett av dem stämmer.', r, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[('Nej, bara det första villkoret stämmer.', 'Kontrollera även det andra: 95 + 2 · 70 = 235. Det stämmer också.'),
           (r, None),
           ('Nej, inget av villkoren stämmer.', 'Det första villkoret stämmer: 2 · 95 + 70 = 260.'),
           ('Det går inte att avgöra utan att lösa systemet.', 'Det räcker att sätta in priserna i båda ekvationerna och se om de stämmer.')])

    q = K(BL, 1, p('En rektangulär odling har omkretsen 42 m. Längden är 5 m större än bredden. Bestäm längden och '
                   'bredden.') + fig_odling(),
          [li(r'Omkretsen och skillnaden för längden \(l\) och bredden \(b\)', mt(sy('2l+2b=42', 'l-b=5'))),
           li(r'Dela den första ekvationen med 2', mt(r'l+b=21')),
           li(r'Addera \(l+b=21\) och \(l-b=5\)', mt(r'2l=26\quad\Rightarrow\quad l=13,\qquad b=21-13=8')),
           li(KON, mt(r'2\cdot13+2\cdot8=42,\qquad 13-8=5'))],
          'Längden är 13 m och bredden är 8 m.', 'Omkretsen består av två längder och två bredder.', [13, 8])
    par(q, (2, 2, 42), (1, -1, 5), [13, 8], ['längd', 'bredd'], 'm')

    q = K(EK, 1, p('På en bowlinghall betalar man för skohyra och för varje serie. Ali hyr skor och spelar 2 serier för '
                   '170 kr. Bea hyr skor och spelar 3 serier för 235 kr. Vad kostar en serie och vad kostar skohyran?'),
          [li(r'Ekvationerna med seriepriset \(x\) kr och skohyran \(s\) kr', mt(sy('s+2x=170', 's+3x=235'))),
           li(r'Subtrahera: skohyran \(s\) tar ut varandra', mt(r'x=235-170=65')),
           li(r'Sätt in \(x=65\) i \(s+2x=170\)', mt(r's=170-130=40')),
           li(KON, mt(r'40+2\cdot65=170,\qquad 40+3\cdot65=235'))],
          'En serie kostar 65 kr och skohyran kostar 40 kr.', 'Bea betalar för en serie mer än Ali. Vad kostar den serien?', [65, 40])
    par(q, (2, 1, 170), (3, 1, 235), [65, 40], ['en serie', 'skohyra'], 'kr')

    # ================================================================== nivå 2
    q = K(EK, 2, p('En klass beställer 30 luvtröjor, några utan tryck och några med tryck. En tröja utan tryck kostar '
                   '120 kr och en med tryck kostar 180 kr. Beställningen kostar 4 560 kr. Hur många tröjor av varje '
                   'slag beställer klassen?'),
          [li(r'Antal och kostnad för \(x\) tröjor utan tryck och \(y\) med tryck', mt(sy('x+y=30', r'120x+180y=4\,560'))),
           li(r'Ersätt \(x\) med \(30-y\) i kostnadsekvationen', mt(r'120(30-y)+180y=4\,560\quad\Rightarrow\quad3\,600+60y=4\,560')),
           li(r'Lös ut \(y\)', mt(r'60y=960\quad\Rightarrow\quad y=16,\qquad x=30-16=14')),
           li(KON, mt(r'120\cdot14+180\cdot16=1\,680+2\,880=4\,560'))],
          'Klassen beställer 14 tröjor utan tryck och 16 tröjor med tryck.',
          'Skriv en ekvation för antalet tröjor och en för kostnaden.', [14, 16], mr=True)
    par(q, (1, 1, 30), (120, 180, 4560), [14, 16], ['utan tryck', 'med tryck'])

    q = K(BL, 2, p('Hampus blandar mjölk med 3 % fett och matlagningsgrädde med 15 % fett. Han vill få 6 liter '
                   'blandning med 5 % fett. Hur många liter mjölk och hur många liter grädde behövs?') + fig_blandning(),
          [li(r'Volymen och fettet för \(x\) liter mjölk och \(y\) liter grädde', p('Blandningen ska innehålla 5 % av 6 liter fett, det vill säga 0,3 liter.')
              + mt(sy('x+y=6', r'0{,}03x+0{,}15y=0{,}3'))),
           li(r'Ersätt \(x\) med \(6-y\)', mt(r'0{,}03(6-y)+0{,}15y=0{,}3\quad\Rightarrow\quad0{,}18+0{,}12y=0{,}3')),
           li(r'Lös ut \(y\)', mt(r'0{,}12y=0{,}12\quad\Rightarrow\quad y=1,\qquad x=6-1=5')),
           li(KON, mt(r'0{,}03\cdot5+0{,}15\cdot1=0{,}15+0{,}15=0{,}3'))],
          'Det behövs 5 liter mjölk och 1 liter grädde.',
          'En ekvation gäller volymen. Den andra gäller hur mycket fett som finns i blandningen.', [5, 1], mr=True)
    par(q, (1, 1, 6), (Fr(3, 100), Fr(15, 100), Fr(3, 10)), [5, 1], ['mjölk', 'grädde'], 'liter')

    q = K(BL, 2, p('Ett flygplan flyger 1 800 km med medvind på 2 timmar. Tillbaka samma sträcka mot vinden tar det '
                   '2,5 timmar. Bestäm planets fart i stilla luft och vindens fart.'),
          [li(r'Farterna med och mot vinden: \(\text{fart}=\dfrac{\text{sträcka}}{\text{tid}}\)',
              mt(r'\frac{1\,800}{2}=900\ \text{km/h},\qquad\frac{1\,800}{2{,}5}=720\ \text{km/h}')),
           li(r'Planets fart \(v\) och vindens fart \(u\)', mt(sy('v+u=900', 'v-u=720'))),
           li(r'Addera ekvationerna', mt(r'2v=1\,620\quad\Rightarrow\quad v=810,\qquad u=900-810=90'))],
          'Planets fart i stilla luft är 810 km/h och vindens fart är 90 km/h.',
          'Räkna först ut farten med vinden och farten mot vinden.', [810, 90], mr=True)
    par(q, (1, 1, 900), (1, -1, 720), [810, 90], ['planet', 'vinden'], 'km/h')

    f = gr([(L(50, 0), ROD, 0, 32.5), (L(20, 600), BLA, 0, 32.5)], 0, 32.5, 0, 1700, r_(0, 30, 5), r_(0, 1600, 200),
           'Kostnaden i kr för x besök: utan kort (röd) y = 50x och med årskort (blå) y = 600 + 20x.',
           texter=[(12.5, 330, 'utan kort', ROD), (6.5, 860, 'årskort', BLA)], xl='besök', yl='kr', H=310, ml=54)
    K(EK, 2, p('I simhallen kostar varje besök 50 kr om man inte har kort. Med årskort betalar man 600 kr för kortet '
               'och 20 kr per besök. I figuren visas kostnaden \\(y\\) kr för \\(x\\) besök på båda sätten.') + f
      + p('Hur många besök behövs för att årskortet ska bli billigare?'),
      [li(r'Lika kostnad: \(50x=600+20x\)', mt(r'30x=600\quad\Rightarrow\quad x=20') + p(r'Linjerna skär varandra i \((20,\ 1\,000)\).')),
       li('Efter skärningspunkten ligger årskortets linje lägst', p('Vid 20 besök kostar båda 1 000 kr. Vid fler besök är årskortet billigare.')),
       li(r'Kontroll med \(x=21\)', mt(r'50\cdot21=1\,050,\qquad 600+20\cdot21=1\,020'))],
      'Årskortet blir billigare från 21 besök.', 'Vid skärningspunkten kostar båda lika mycket. Vad händer efter den?', 21,
      formaga=('problemlösning', 'begrepp'))

    K(BL, 2, p('Ett tvåsiffrigt tal har siffersumman 11. Om man byter plats på siffrorna blir det nya talet 27 större '
               'än det ursprungliga talet. Vilket är talet?'),
      [li(r'Tiotalssiffran \(a\) och entalssiffran \(b\): talet är \(10a+b\)', p(r'Med siffrorna i omvänd ordning blir talet \(10b+a\).')),
       li('Ställ upp ekvationerna', mt(sy('a+b=11', '10b+a=10a+b+27'))),
       li(r'Förenkla den andra ekvationen', mt(r'9b-9a=27\quad\Rightarrow\quad b-a=3')),
       li(r'Addera \(a+b=11\) och \(b-a=3\)', mt(r'2b=14\quad\Rightarrow\quad b=7,\qquad a=11-7=4')),
       li('Kontroll', mt(r'74-47=27'))],
      'Talet är 47.', 'Ett tal med siffrorna a och b är värt 10a + b.', 47, formaga=('problemlösning', 'modellering'))

    q = K(EK, 2, p('Skolans kafeteria säljer smoothies för 35 kr och mellanmålsbars för 15 kr. En dag säljer de 64 '
                   'varor och får in 1 640 kr. Hur många smoothies och hur många bars säljer de?'),
          [li(r'Antal och intäkt för \(x\) smoothies och \(y\) bars', mt(sy('x+y=64', r'35x+15y=1\,640'))),
           li(r'Ersätt \(y\) med \(64-x\)', mt(r'35x+15(64-x)=1\,640\quad\Rightarrow\quad20x+960=1\,640')),
           li(r'Lös ut \(x\)', mt(r'20x=680\quad\Rightarrow\quad x=34,\qquad y=64-34=30')),
           li(KON, mt(r'35\cdot34+15\cdot30=1\,190+450=1\,640'))],
          'Kafeterian säljer 34 smoothies och 30 bars.', 'En ekvation räknar varor och en räknar kronor.', [34, 30], mr=True)
    par(q, (1, 1, 64), (35, 15, 1640), [34, 30], ['smoothies', 'bars'])

    r = 'Antalet måste vara ett heltal, så någon av uppgifterna stämmer inte.'
    K(ST, 2, p('Emma säljer tröjor för 40 kr och böcker för 15 kr på en loppis. Hon säljer 30 saker och får in 910 kr. '
               r'Hon ställer upp ett ekvationssystem och får lösningen \(x=18{,}4\) tröjor och \(y=11{,}6\) böcker.')
      + p('Vilken slutsats kan Emma dra?'),
      [li(r'Systemet: \(x+y=30\) och \(40x+15y=910\)', mt(r'40\cdot18{,}4+15\cdot11{,}6=736+174=910')
          + p('Lösningen stämmer i båda ekvationerna.')),
       li('Ett antal sålda saker är ett heltal', p('Emma kan inte ha sålt 18,4 tröjor. Om hon avrundar stämmer inte intäkten: '
                                                    '18 tröjor och 12 böcker ger 900 kr.')),
       li('Slutsats', p('Någon av uppgifterna, till exempel intäkten eller antalet saker, måste vara fel.'))],
      r, 'Kan man sälja en del av en tröja?', r, fmt='text', formaga=('resonemang', 'modellering'),
      alt=[('Hon sålde 18 tröjor och 12 böcker.', 'Då blir intäkten 40 · 18 + 15 · 12 = 900 kr, inte 910 kr.'),
           ('Hon sålde 18,4 tröjor.', 'Man kan inte sälja en del av en tröja.'),
           (r, None),
           ('Ekvationssystemet saknar lösning.', 'Systemet har en lösning, men den passar inte i sammanhanget.')])

    q = K(EK, 2, p('Ett elbolag tar en fast avgift per månad och ett pris per kWh. I tabellen visas två månadsräkningar.')
          + tabell(['Månad', 'Förbrukning (kWh)', 'Kostnad (kr)'], [['Oktober', '300', '640'], ['December', '450', '880']], 420)
          + p('Bestäm priset per kWh och den fasta avgiften.'),
          [li(r'Ekvationerna med priset \(k\) kr per kWh och avgiften \(m\) kr', mt(sy('m+300k=640', 'm+450k=880'))),
           li(r'Subtrahera: \(m\) tar ut varandra', mt(r'150k=240\quad\Rightarrow\quad k=1{,}6')),
           li(r'Sätt in \(k=1{,}6\) i \(m+300k=640\)', mt(r'm+480=640\quad\Rightarrow\quad m=160')),
           li(KON, mt(r'160+450\cdot1{,}6=160+720=880'))],
          'Priset är 1,60 kr per kWh och den fasta avgiften är 160 kr.',
          'Den fasta avgiften är lika stor båda månaderna. Vad kostar de extra 150 kWh?', [1.6, 160], mr=True)
    par(q, (300, 1, 640), (450, 1, 880), [1.6, 160], ['pris per kWh', 'fast avgift'], 'kr')

    q = K(ST, 2, p('Ett hönseri packar 150 ägg i 15 kartonger. En liten kartong rymmer 6 ägg och en stor kartong 12 ägg. '
                   'Alla kartonger blir fulla. Hur många små och hur många stora kartonger används?'),
          [li(r'Kartonger och ägg för \(x\) små och \(y\) stora kartonger', mt(sy('x+y=15', '6x+12y=150'))),
           li(r'Dela äggekvationen med 6', mt(r'x+2y=25')),
           li(r'Subtrahera \(x+y=15\) från \(x+2y=25\)', mt(r'y=10,\qquad x=15-10=5')),
           li(KON, mt(r'5+10=15,\qquad 6\cdot5+12\cdot10=30+120=150'))],
          'Det används 5 små och 10 stora kartonger.', 'Skriv en ekvation för antalet kartonger och en för antalet ägg.', [5, 10])
    par(q, (1, 1, 15), (6, 12, 150), [5, 10], ['små', 'stora'])

    q = K(BL, 2, p('För 5 år sedan var Saga fyra gånger så gammal som sin systerson Noah. Om 7 år är hon dubbelt så '
                   'gammal som han. Hur gamla är Noah och Saga nu?'),
          [li(r'Åldrarna nu: Noah \(n\) år och Saga \(s\) år', p(r'För 5 år sedan var de \(n-5\) och \(s-5\) år. Om 7 år är de \(n+7\) och \(s+7\) år.')
              + mt(sy('s-5=4(n-5)', 's+7=2(n+7)'))),
           li(r'Lös ut \(s\) ur båda ekvationerna', mt(r's=4n-15,\qquad s=2n+7')),
           li(r'Sätt uttrycken lika', mt(r'4n-15=2n+7\quad\Rightarrow\quad2n=22\quad\Rightarrow\quad n=11,\qquad s=29')),
           li('Kontroll', mt(r'24=4\cdot6,\qquad 36=2\cdot18'))],
          'Noah är 11 år och Saga är 29 år.', 'Hur gamla var de för 5 år sedan, och hur gamla är de om 7 år?', [11, 29])
    par(q, (-4, 1, -15), (-2, 1, 7), [11, 29], ['Noah', 'Saga'], 'år')

    # ================================================================== nivå 3
    q = K(EK, 3, p('Två t-shirts och en keps kostar 470 kr. På rean sänks priset på t-shirtarna med 20 % och priset på '
                   'kepsen med 10 %. Då kostar samma köp 387 kr. Vad kostade en t-shirt och en keps före rean?'),
          [li(r'Före rean: \(2t+k=470\)', p(r'\(t\) och \(k\) är priserna i kronor före rean.')),
           li(r'På rean: förändringsfaktorerna \(0{,}8\) och \(0{,}9\)', mt(r'2\cdot0{,}8t+0{,}9k=387\quad\Rightarrow\quad1{,}6t+0{,}9k=387')),
           li(r'Ersätt \(k\) med \(470-2t\)', mt(r'1{,}6t+0{,}9(470-2t)=387\quad\Rightarrow\quad-0{,}2t+423=387')),
           li(r'Lös ut \(t\) och \(k\)', mt(r't=\frac{36}{0{,}2}=180,\qquad k=470-360=110')),
           li(KON, mt(r'1{,}6\cdot180+0{,}9\cdot110=288+99=387'))],
          'Före rean kostade en t-shirt 180 kr och en keps 110 kr.',
          'En sänkning med 20 % betyder att man betalar 80 % av priset.', [180, 110], mr=True, formaga=('problemlösning', 'procedur'))
    par(q, (2, 1, 470), (Fr(8, 5), Fr(9, 10), 387), [180, 110], ['t-shirt', 'keps'], 'kr')

    q = K(BL, 3, p('På en skola går 540 elever i årskurs 1 och 2. Av eleverna i årskurs 1 cyklar 45 % till skolan, och '
                   'av eleverna i årskurs 2 cyklar 30 %. Det är 207 elever som cyklar. Hur många elever går i varje årskurs?'),
          [li(r'Elever och cyklister för \(x\) elever i årskurs 1 och \(y\) i årskurs 2', mt(sy('x+y=540', r'0{,}45x+0{,}30y=207'))),
           li(r'Ersätt \(y\) med \(540-x\)', mt(r'0{,}45x+0{,}30(540-x)=207\quad\Rightarrow\quad0{,}15x+162=207')),
           li(r'Lös ut \(x\)', mt(r'0{,}15x=45\quad\Rightarrow\quad x=300,\qquad y=540-300=240')),
           li(KON, mt(r'0{,}45\cdot300+0{,}30\cdot240=135+72=207'))],
          'Det går 300 elever i årskurs 1 och 240 elever i årskurs 2.',
          'Antalet cyklister i en årskurs är andelen gånger antalet elever där.', [300, 240], mr=True, formaga=('modellering', 'procedur'))
    par(q, (1, 1, 540), (Fr(45, 100), Fr(3, 10), 207), [300, 240], ['årskurs 1', 'årskurs 2'])

    q = K(BL, 3, p('Johanna tar sig 12 km på 1,5 timmar. En del av tiden springer hon med farten 10 km/h, och resten '
                   'av tiden går hon med farten 5 km/h. Hur många minuter springer hon och hur många minuter går hon?')
          + fig_lopning(),
          [li(r'Tiderna \(x\) h (springer) och \(y\) h (går): \(\text{sträcka}=\text{fart}\cdot\text{tid}\)', mt(sy(r'x+y=1{,}5', '10x+5y=12'))),
           li(r'Ersätt \(y\) med \(1{,}5-x\)', mt(r'10x+5(1{,}5-x)=12\quad\Rightarrow\quad5x+7{,}5=12\quad\Rightarrow\quad x=0{,}9')),
           li(r'Den andra tiden: \(y=1{,}5-0{,}9=0{,}6\) h', p('Gör om till minuter.') + mt(r'0{,}9\cdot60=54\ \text{min},\qquad0{,}6\cdot60=36\ \text{min}')),
           li(KON, mt(r'10\cdot0{,}9+5\cdot0{,}6=9+3=12\ \text{km}'))],
          'Johanna springer i 54 minuter och går i 36 minuter.',
          'Ställ upp en ekvation för tiden och en för sträckan. Räkna i timmar.', [54, 36], mr=True, formaga=('modellering', 'procedur'))
    par(q, None, None, [54, 36], ['springer', 'går'], 'min')

    K(ST, 3, p('Temperatur kan mätas i grader Celsius (°C) eller i grader Fahrenheit (°F). Vatten fryser vid 0 °C, '
               'som är 32 °F, och kokar vid 100 °C, som är 212 °F. Sambandet är linjärt: \\(F=kC+m\\).')
      + p('Vid vilken temperatur visar båda skalorna samma tal?'),
      [li(r'Två punkter ger \(k\) och \(m\)', mt(sy('0k+m=32', '100k+m=212'))
          + mt(r'm=32,\qquad100k=180\quad\Rightarrow\quad k=1{,}8')),
       li(r'Samma tal: sätt \(F=C\) i \(F=1{,}8C+32\)', mt(r'C=1{,}8C+32\quad\Rightarrow\quad-0{,}8C=32\quad\Rightarrow\quad C=-40')),
       li('Kontroll', mt(r'1{,}8\cdot(-40)+32=-72+32=-40'))],
      'Båda skalorna visar samma tal vid −40 °C, som också är −40 °F.',
      'Bestäm först sambandet. Vad gäller om F och C är lika?', -40, enhet='°C', mr=True, formaga=('problemlösning', 'modellering'))

    f = gr([(L(79, 0), GRON, 0, 42.5), (L(31, 1200), ROD, 0, 42.5)], 0, 42.5, 0, 3400, r_(0, 40, 5), r_(0, 3200, 400),
           'Intäkten y = 79x (grön) och kostnaden y = 1 200 + 31x (röd) i kr för x påsar.',
           texter=[(31, 2900, 'intäkt', GRON), (8, 1900, 'kostnad', ROD)], xl='påsar', yl='kr', H=310, ml=54)
    K(EK, 3, p('Ett UF-företag säljer tygpåsar för 79 kr styck. Företaget betalar 1 200 kr för en tryckram och 31 kr '
               'per påse. I figuren visas intäkten och kostnaden för \\(x\\) påsar.') + f
      + p('Hur många påsar måste företaget sälja för att gå med vinst?'),
      [li(r'Intäkt \(79x\) och kostnad \(1\,200+31x\)', p('Vinst betyder att intäkten är större än kostnaden.')),
       li(r'Lika stora vid skärningspunkten: \(79x=1\,200+31x\)', mt(r'48x=1\,200\quad\Rightarrow\quad x=25')
          + p('Vid 25 påsar är vinsten 0 kr.')),
       li(r'Kontroll med \(x=26\)', mt(r'79\cdot26=2\,054,\qquad 1\,200+31\cdot26=2\,006') + p('Intäkten är 48 kr större än kostnaden.'))],
      'Företaget måste sälja 26 påsar för att gå med vinst.',
      'Vid skärningspunkten går företaget jämnt upp. Hur många påsar behövs för vinst?', 26, mr=True,
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    q = K(EK, 4, p('Karin och Omar har samma kontantkort. Där betalar man ett pris per samtalsminut och ett pris per sms. '
                   'En månad ringer Karin 120 minuter, skickar 80 sms och betalar 196 kr. Omar ringer 90 minuter, skickar '
                   '150 sms och betalar 192 kr.')
          + p('a) Bestäm priset per minut och priset per sms.') + p('b) Vad kostar 60 minuter och 40 sms?'),
          [li(r'a) Ekvationerna med minutpriset \(a\) kr och sms-priset \(b\) kr', mt(sy('120a+80b=196', '90a+150b=192'))),
           li(r'Gör \(a\)-termerna lika: multiplicera med 3 och med 4', mt(sy('360a+240b=588', '360a+600b=768'))),
           li(r'Subtrahera och lös ut \(b\)', mt(r'360b=180\quad\Rightarrow\quad b=0{,}5')),
           li(r'Sätt in \(b=0{,}5\) i \(120a+80b=196\)', mt(r'120a+40=196\quad\Rightarrow\quad a=\frac{156}{120}=1{,}3')),
           li(r'b) Kostnaden \(60a+40b\)', mt(r'60\cdot1{,}3+40\cdot0{,}5=78+20=98'))],
          'a) Ett samtal kostar 1,30 kr per minut och ett sms 0,50 kr. b) 60 minuter och 40 sms kostar 98 kr.',
          'Multiplicera ekvationerna så att antingen minuterna eller sms:en får samma koefficient.', [1.3, 0.5, 98], mr=True,
          formaga=('procedur', 'problemlösning'))
    assert los((120, 80, 196), (90, 150, 192)) == (Fr(13, 10), Fr(1, 2))
    ordnad(q, [1.3, 0.5, 98], ['pris per minut', 'pris per sms', 'kostnad'], enhet='kr')

    K(BL, 4, p('Johan har saltlösningar med 5 % salt och med 20 % salt. Han vill blanda dem till en lösning med 15 % '
               'salt. Han har gott om lösningen med 5 % salt, men bara 1,5 liter av lösningen med 20 % salt.')
      + p('Hur många liter lösning med 15 % salt kan han göra som mest?'),
      [li('Använd hela lösningen med 20 % salt', p('Det är den starka lösningen som tar slut först. Därför används all den, '
                                                   'och den svaga lösningen fylls på tills halten är 15 %.')),
       li(r'Volymen \(V\) liter och mängden \(x\) liter av 5 %-lösningen', p('Saltet i blandningen är 15 % av hela volymen.')
          + mt(sy(r'x+1{,}5=V', r'0{,}05x+0{,}20\cdot1{,}5=0{,}15V'))),
       li(r'Ersätt \(V\) med \(x+1{,}5\)', mt(r'0{,}05x+0{,}3=0{,}15x+0{,}225\quad\Rightarrow\quad0{,}1x=0{,}075\quad\Rightarrow\quad x=0{,}75')),
       li(r'Volymen \(V=0{,}75+1{,}5\)', mt(r'V=2{,}25\ \text{liter}')),
       li('Kontroll av saltet', mt(r'0{,}05\cdot0{,}75+0{,}3=0{,}3375=0{,}15\cdot2{,}25'))],
      'Han kan göra 2,25 liter lösning med 15 % salt.',
      'Hela den starka lösningen ska användas. Hur mycket svag lösning behövs då?', 2.25, enhet='liter', mr=True,
      formaga=('problemlösning', 'modellering'))

    K(BL, 4, p('Eva cyklar 24 km till jobbet med medvind på 1 timme. Hem tar det 1,5 timmar i motvind. Eva trampar lika '
               'hårt hela tiden, och vinden är lika stark åt båda hållen.')
      + p('Hur många minuter hade turen till jobbet tagit utan vind?'),
      [li(r'Farterna med och mot vinden: \(\text{fart}=\dfrac{\text{sträcka}}{\text{tid}}\)',
          mt(r'\frac{24}{1}=24\ \text{km/h},\qquad\frac{24}{1{,}5}=16\ \text{km/h}')),
       li(r'Evas fart \(v\) och vindens fart \(u\)', mt(sy('v+u=24', 'v-u=16')) + mt(r'2v=40\quad\Rightarrow\quad v=20,\qquad u=4')),
       li(r'Tiden utan vind: \(\text{tid}=\dfrac{\text{sträcka}}{\text{fart}}\)', mt(r'\frac{24}{20}=1{,}2\ \text{h}=1{,}2\cdot60\ \text{min}=72\ \text{min}'))],
      'Utan vind hade turen tagit 72 minuter.', 'Bestäm först Evas egen fart med ett ekvationssystem.', 72, enhet='min', mr=True,
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 5
    q = K(EK, 5, p('Taxi A tar en grundavgift och ett pris per km. En resa på 6 km kostar 186 kr och en resa på 15 km '
                   'kostar 375 kr. Taxi B har 60 kr högre grundavgift än taxi A men tar 3 kr mindre per km.')
          + p('a) Vid vilken sträcka kostar taxibolagen lika mycket?')
          + p('b) Hur mycket billigare är det billigaste bolaget för en resa på 40 km?'),
          [li(r'Taxi A: priset \(k\) kr per km och grundavgiften \(m\) kr', mt(sy('m+6k=186', 'm+15k=375'))
              + mt(r'9k=189\quad\Rightarrow\quad k=21,\qquad m=186-126=60')),
           li('Taxi B: grundavgiften 120 kr och 18 kr per km', mt(r'A(x)=60+21x,\qquad B(x)=120+18x')),
           li(r'a) Lika kostnad: \(60+21x=120+18x\)', mt(r'3x=60\quad\Rightarrow\quad x=20\ \text{km}')),
           li(r'b) Jämför vid \(x=40\)', mt(r'A(40)=60+840=900,\qquad B(40)=120+720=840')
              + p('Efter 20 km är taxi B billigast, eftersom den har lägre pris per km.'))],
          'a) Bolagen kostar lika mycket vid 20 km. b) Taxi B är 60 kr billigare för 40 km.',
          'Bestäm taxi A:s pris först. Skriv sedan en formel för varje bolag.', [20, 60], mr=True, formaga=('problemlösning', 'modellering'))
    assert los((6, 1, 186), (15, 1, 375)) == (21, 60) and (120 + 18 * 40) - (60 + 21 * 40) == -60
    par(q, (3, 0, 60), (0, 1, 60), [20, 60], ['sträcka', 'skillnad'], ['km', 'kr'])

    q = K(BL, 5, p('Lina går uppför en rulltrappa som rör sig uppåt. Det tar 24 sekunder. När rulltrappan står still tar '
                   'det 40 sekunder för henne att gå upp i samma takt.')
          + p('a) Hur lång tid tar det om Lina står still i den rörliga trappan?')
          + p('b) En dag går Lina nedför samma rulltrappa medan den rör sig uppåt. Hur lång tid tar det om hon går i samma takt?'),
          [li(r'Farterna i trappans längd \(L\) per sekund', p(r'Linas fart \(v\) och trappans fart \(u\):')
              + mt(sy(r'v=\dfrac{L}{40}', r'v+u=\dfrac{L}{24}'))),
           li(r'Lös ut \(u\)', mt(r'u=\frac{L}{24}-\frac{L}{40}=\frac{5L-3L}{120}=\frac{L}{60}')),
           li(r'a) Stå still: \(\text{tid}=\dfrac{L}{u}\)', mt(r'\frac{L}{L/60}=60\ \text{s}')),
           li(r'b) Nedför mot trappan: farten \(v-u\)', mt(r'v-u=\frac{L}{40}-\frac{L}{60}=\frac{3L-2L}{120}=\frac{L}{120}\quad\Rightarrow\quad\text{tid}=120\ \text{s}')),
           li('Rimlighet', p('Trappan ensam tar 60 s. Mot trappan går det långsammare än när trappan står still.'))],
          'a) Det tar 60 sekunder. b) Det tar 120 sekunder.',
          'Låt trappans längd vara L. Uttryck Linas fart och trappans fart i L.', [60, 120], mr=True,
          formaga=('problemlösning', 'resonemang'))
    par(q, None, None, [60, 120], ['står still', 'nedför'], 's')


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
