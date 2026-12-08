"""Påfyllnad Ma3c sinussatsen_tva_fall (8 december 2026), omgång 21 i den löpande Ma3c-påfyllnaden.

Området hade 48 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4):
supplementvinklar och sinusvärden (sin v = 1, sin B = 1,2, sin 140° mot sin 40°), höjden h = b · sin A, antal
trianglar i figur och text (även a = b och trubbig A), båda vinklarna B, vinkeln C och sidan c i ett av fallen,
en fyr och en lina i sammanhang, skillnaden mellan vinklarna, minsta heltalet a, hur många heltal a som ger två
trianglar, arean av den mindre triangeln, omkretsen, c₁ · c₂, a när de tredje sidorna skiljer sig 4 cm, kvoten
mellan areorna och den största vinkeln A som ger två trianglar.

  Sinussatsen med två fall 17    Antal möjliga trianglar 15

Kurs 1c. Räknare där sinusvärdena inte är exakta. Alla svar räknas om här.
Logg: agent/MA3_SINUSSATSEN_TVA_FALL_2026-12-08.md.

  python tools/bygg-ma3-sinussatsen-tva-fall-2026-12-08.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, tt, linje, INK, ORA, BLA, ROD, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 sinussatsen_tva_fall 2026-12-08'
OMR = 'sinussatsen_tva_fall'
KURS = ['1c']
FS, FA = 'Sinussatsen med två fall', 'Antal möjliga trianglar'
SIN = r'Sinussatsen: \(\dfrac{\sin A}{a}=\dfrac{\sin B}{b}\)'
SUPP = r'Samma sinusvärde: \(\sin v=\sin(180^\circ-v)\)'
HOJD = r'Höjden från \(C\): \(h=b\cdot\sin A\)'
AREA = r'Areasatsen: \(T=\dfrac{ab\sin C}{2}\)'
S = lambda v: math.sin(math.radians(v))  # noqa: E731
ASIN = lambda x: math.degrees(math.asin(x))  # noqa: E731
DEC = 'Svara med en decimal.'
GR = 'Svara i grader med en decimal.'
MANGD = 'Skriv ett värde i varje svarsfält. Ordningen spelar ingen roll.'


def c(v, d=1):
    return H.tx(v, d)


def r1(x):
    return round(x + 1e-12, 1)


def fig(s):
    return f'<span class="fig">{s}</span>'


def cirkelfig(A, b, a, sk, label, visa_B=(), h_streck=False, b_text=None, a_text=None, bage=True):
    """Strålen från A, sidan AC och en cirkelbåge med radien a kring C."""
    Ax, Ay = 30, 210
    Cx, Cy = Ax + sk * b * math.cos(math.radians(A)), Ay - sk * b * S(A)
    r = sk * a
    extra = ''
    if bage:
        extra += O.ringbit(Cx, Cy, r, 200, 340) if r < Ay - Cy else O.ringbit(Cx, Cy, r, 185, 355)
    extra += tt((Ax + Cx) / 2 - 12, (Ay + Cy) / 2 - 8, b_text or f'{c(b, 0)} cm', 14, 'middle', INK, True, True)
    if a_text:
        vx, vy = Cx + r * math.cos(math.radians(320)), Cy - r * math.sin(math.radians(320))
        extra += linje(Cx, Cy, vx, vy, GRA, 1.6, '4 3') + tt((Cx + vx) / 2 + 22, (Cy + vy) / 2, a_text, 14, 'middle', GRA, True, True)
    if h_streck:
        extra += linje(Cx, Cy, Cx, Ay, ORA, 2, '6 4') + tt(Cx + 10, (Cy + Ay) / 2 + 5, 'h', 15, 'start', ORA, True, True)
    s, _ = O.triangelfig(A, b, a, sk, visa_B=visa_B, extra=extra, W=420, H=250, label=label)
    return fig(s)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 4, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    K(FS, 1, p(r'Vilken trubbig vinkel har samma sinusvärde som \(72^\circ\)?'),
      [li(SUPP, mt(r'180^\circ-72^\circ=108^\circ')),
       li('Kontroll med räknaren', mt(r'\sin72^\circ\approx0{,}951\qquad\sin108^\circ\approx0{,}951'))],
      r'\(108^\circ\)', 'Vilken vinkel får du om du drar 72° från 180°?', 108, fmt='grader', enhet='°', formaga=('begrepp',))

    K(FS, 1, p(r'Hur många vinklar \(v\) mellan \(0^\circ\) och \(180^\circ\) uppfyller \(\sin v=1\)?'),
      [li(SUPP, mt(r'\sin90^\circ=1\quad\text{och}\quad180^\circ-90^\circ=90^\circ')),
       li('Båda ”lösningarna” är samma vinkel', p(r'Bara \(v=90^\circ\) ger sinusvärdet 1. Där är enhetscirkeln som högst.'))],
      'En vinkel.', r'Vad blir \(180^\circ-v\) när \(v=90^\circ\)?', 1, formaga=('begrepp',))

    K(FS, 1, p(r'Två vinklar har samma sinusvärde. Den ena vinkeln är \(100^\circ\) och den andra är spetsig.')
      + p('Hur stor är den spetsiga vinkeln?'),
      [li(SUPP, mt(r'180^\circ-100^\circ=80^\circ')),
       li('Kontroll', mt(r'\sin80^\circ\approx0{,}985\approx\sin100^\circ'))],
      r'\(80^\circ\)', 'Två vinklar med samma sinus har summan 180°.', 80, fmt='grader', enhet='°', formaga=('begrepp',))

    K(FS, 1, p(r'I triangeln \(ABC\) är \(A=40^\circ\). Vinkeln \(B\) är trubbig och \(\sin B=\sin48^\circ\).')
      + p(r'Bestäm vinkeln \(C\).'),
      [li(SUPP + r'. \(B\) är trubbig', mt(r'B=180^\circ-48^\circ=132^\circ')),
       li(r'Vinkelsumman: \(A+B+C=180^\circ\)', mt(r'C=180^\circ-40^\circ-132^\circ=8^\circ'))],
      r'\(C=8^\circ\)', r'Vilken trubbig vinkel har samma sinus som \(48^\circ\)?', 8, fmt='grader', enhet='°')

    h5 = 10 * S(35)
    assert h5 < 7 < 10
    K(FA, 1, p(r'Vinkeln \(A\) är \(35^\circ\) och \(AC=10\) cm. Kring \(C\) är en cirkelbåge med radien 7 cm ritad.')
      + cirkelfig(35, 10, 7, 25, 'Vinkeln A är 35 grader, AC är 10 cm och en cirkelbåge med radien 7 cm är ritad kring C', a_text='7 cm')
      + p(r'Hur många olika trianglar \(ABC\) finns med \(A=35^\circ\), \(AC=10\) cm och \(BC=7\) cm?'),
      [li('Varje skärning mellan bågen och strålen ger ett läge för B', p('Bågen skär strålen i två punkter.')),
       li(HOJD, mt(r'h=10\cdot\sin35^\circ\approx' + c(h5, 2) + r'\text{ cm}')),
       li(r'\(h\lt a\lt b\) ger två trianglar', mt(c(h5, 2) + r'\lt7\lt10'))],
      'Två trianglar.', 'Hur många gånger skär cirkelbågen strålen från A?', 2, mr=True, formaga=('begrepp',))

    K(FA, 1, p(r'Vinkeln \(A\) är \(30^\circ\) och \(AC=12\) cm. Sträckan \(h\) är det kortaste avståndet från \(C\) till strålen.')
      + cirkelfig(30, 12, 6, 20, 'Vinkeln A är 30 grader, AC är 12 cm och höjden h är ritad streckad från C ned till strålen',
                  visa_B=(), h_streck=True, bage=False)
      + p(r'Bestäm \(h\).'),
      [li(r'Höjden bildar en rätvinklig triangel med \(AC\) som hypotenusa', p(r'Vinkeln \(A\) står mitt emot \(h\).')),
       li(HOJD, mt(r'h=12\cdot\sin30^\circ=12\cdot0{,}5=6\text{ cm}'))],
      r'\(h=6\) cm', r'Vilken trigonometrisk kvot kopplar ihop \(h\), \(AC\) och vinkeln \(A\)?', 6, enhet='cm')

    r7 = r'\(a=5\) cm'
    K(FA, 1, p(r'I triangeln \(ABC\) är \(A=30^\circ\) och \(b=10\) cm. Sidan \(a\) står mitt emot vinkeln \(A\).')
      + p(r'Vilket värde på \(a\) ger exakt en triangel?'),
      [li(HOJD, mt(r'h=10\cdot\sin30^\circ=5\text{ cm}')),
       li(r'\(a=h\) ger en rätvinklig triangel', p(r'Om \(a=5\) når sidan precis ned till strålen. Då finns exakt en triangel.')),
       li('De andra värdena', p(r'\(a=4\) är kortare än \(h\) och ger ingen triangel. \(a=7\) och \(a=9\) ligger mellan \(h\) och \(b\) och ger två trianglar.'))],
      r7, 'Räkna ut höjden från C. Vad händer när a är exakt lika lång?', r7,
      alt=[(r'\(a=4\) cm', r'Höjden är \(10\sin30^\circ=5\) cm, så en sida som är 4 cm når inte ned till strålen.'),
           (r'\(a=7\) cm', r'7 cm ligger mellan höjden 5 cm och \(b=10\) cm. Då skär sidan strålen på två ställen.'),
           (r7, None),
           (r'\(a=9\) cm', r'9 cm är kortare än \(b=10\) cm men längre än höjden. Det ger två trianglar.')], formaga=('begrepp',))

    K(FS, 1, p(r'I triangeln \(ABC\) är \(A=30^\circ\), \(a=5\) cm och \(b=8\) cm.') + p(r'Bestäm \(\sin B\).'),
      [li(SIN, mt(r'\sin B=\frac{b\sin A}{a}')),
       li(r'Sätt in, \(\sin30^\circ=0{,}5\)', mt(r'\sin B=\frac{8\cdot0{,}5}{5}=0{,}8'))],
      r'\(\sin B=0{,}8\)', r'Ställ upp sinussatsen med \(A\), \(a\), \(B\) och \(b\) och lös ut \(\sin B\).', 0.8, tol=0.005)

    r9 = 'De är lika stora.'
    K(FS, 1, p(r'Jämför \(\sin140^\circ\) och \(\sin40^\circ\). Vilket påstående stämmer?'),
      [li(SUPP, mt(r'\sin140^\circ=\sin(180^\circ-40^\circ)=\sin40^\circ')),
       li('I enhetscirkeln', p('Vinklarna 40° och 140° ger punkter på samma höjd, en på var sida om y-axeln.'))],
      r9, r'Vad blir \(180^\circ-140^\circ\)?', r9,
      alt=[(r'\(\sin140^\circ\) är större.', 'Sinus är som störst vid 90° och minskar sedan igen. 140° ligger lika långt från 90° som 40°.'),
           (r'\(\sin140^\circ\) är negativt.', 'Sinus är positivt för alla vinklar mellan 0° och 180°.'),
           (r9, None),
           (r'\(\sin140^\circ\) är mindre.', r'\(\sin140^\circ=\sin40^\circ\), eftersom \(140^\circ=180^\circ-40^\circ\).')], formaga=('begrepp',))

    r10 = 'Det finns ingen sådan triangel.'
    K(FS, 1, p(r'När Leo använder sinussatsen på en triangel får han \(\sin B=1{,}2\).') + p('Vad betyder det?'),
      [li(r'Sinus för en vinkel ligger mellan \(-1\) och \(1\)', p(r'Det finns ingen vinkel \(B\) med \(\sin B=1{,}2\).')),
       li('Måtten går inte ihop', p(r'Sidan mitt emot \(A\) är för kort för att nå fram. Räknaren ger felmeddelande för \(\sin^{-1}1{,}2\).'))],
      r10, 'Vilket är det största värde som sinus kan ha?', r10,
      alt=[(r'\(B\) är trubbig.', r'Även trubbiga vinklar har \(\sin B\le1\).'),
           ('Det finns två trianglar.', r'Två trianglar får man när \(0\lt\sin B\lt1\), inte när \(\sin B\gt1\).'),
           (r10, None),
           (r'\(B=90^\circ\).', r'\(\sin90^\circ=1\), inte 1,2.')], formaga=('begrepp',))

    K(FA, 1, p(r'I triangeln \(ABC\) är \(A=60^\circ\), \(a=9\) cm och \(b=6\) cm.') + p('Hur många olika trianglar finns med de här måtten?'),
      [li(r'Sidan \(a\) mitt emot \(A\) är längre än \(b\)', p(r'När \(a\ge b\) och \(A\) är spetsig skär sidan \(a\) strålen bara en gång.')),
       li(SIN + ' ger en spetsig vinkel', mt(r'\sin B=\frac{6\sin60^\circ}{9}\approx0{,}577\quad\Rightarrow\quad B\approx35{,}3^\circ')),
       li('Den trubbiga vinkeln ryms inte', mt(r'60^\circ+144{,}7^\circ\gt180^\circ'))],
      'En triangel.', r'Jämför \(a\) med \(b\). Den största vinkeln står mot den längsta sidan.', 1, mr=True, formaga=('begrepp',))

    h12 = 10 * S(25)
    assert 3 < h12
    K(FA, 1, p(r'I triangeln \(ABC\) är \(A=25^\circ\), \(b=10\) cm och \(a=3\) cm.') + p('Hur många olika trianglar finns med de här måtten?'),
      [li(HOJD, mt(r'h=10\cdot\sin25^\circ\approx' + c(h12, 2) + r'\text{ cm}')),
       li(r'\(a\lt h\)', p(r'Sidan \(a=3\) cm är kortare än avståndet från \(C\) till strålen och når aldrig fram. Det finns ingen triangel.'))],
      'Ingen triangel.', r'Räkna ut det kortaste avståndet från \(C\) till strålen och jämför med \(a\).', 0, mr=True, formaga=('begrepp',))

    # ================================================================== nivå 2
    sB = 9 * S(40) / 7
    B1, B2 = ASIN(sB), 180 - ASIN(sB)
    assert 40 + B2 < 180
    K(FS, 2, p(r'I triangeln \(ABC\) är \(A=40^\circ\), \(a=7\) cm och \(b=9\) cm.') + p(r'Bestäm de två möjliga värdena på vinkeln \(B\).'),
      [li(SIN, mt(r'\sin B=\frac{9\sin40^\circ}{7}\approx' + c(sB, 4))),
       li('Två vinklar har det sinusvärdet', al(r'B_1\approx' + c(B1) + r'^\circ', r'B_2\approx180^\circ-' + c(B1) + r'^\circ=' + c(B2) + r'^\circ')),
       li(r'Vinkelsumman: båda ryms tillsammans med \(A\)', mt(r'40^\circ+' + c(B2) + r'^\circ=' + c(40 + B2) + r'^\circ\lt180^\circ'))],
      r'\(B\approx' + c(B1) + r'^\circ\) eller \(B\approx' + c(B2) + r'^\circ\)', r'Lös ut \(\sin B\). Vilken trubbig vinkel har samma sinusvärde?',
      [r1(B1), r1(B2)], fmt='grader', tol=0.05, mangd='B', enhet='°', kg=GR + ' ' + MANGD, mr=True)

    sB2 = 8 * S(50) / 10
    B = ASIN(sB2)
    assert 50 + 180 - B > 180
    K(FS, 2, p(r'I triangeln \(ABC\) är \(A=50^\circ\), \(a=10\) cm och \(b=8\) cm.') + p(r'Bestäm vinkeln \(B\).'),
      [li(SIN, mt(r'\sin B=\frac{8\sin50^\circ}{10}\approx' + c(sB2, 4) + r'\quad\Rightarrow\quad B\approx' + c(B) + r'^\circ')),
       li('Den trubbiga vinkeln ryms inte', mt(r'50^\circ+' + c(180 - B) + r'^\circ\gt180^\circ')),
       li(r'Kontroll: \(a\gt b\) ger \(A\gt B\)', p('Den längre sidan står mot den större vinkeln, så B måste vara mindre än 50°.'))],
      r'\(B\approx' + c(B) + r'^\circ\)', r'Får den trubbiga vinkeln plats tillsammans med \(50^\circ\)?', r1(B), fmt='grader', tol=0.05,
      enhet='°', kg=GR, mr=True)

    h3 = 10 * S(45)
    K(FA, 2, p(r'I triangeln \(ABC\) är \(A=45^\circ\) och \(b=10\) cm. Sidan \(a\) står mitt emot \(A\).')
      + p(r'Hur lång måste \(a\) minst vara för att det ska finnas en triangel?'),
      [li(HOJD, mt(r'h=10\cdot\sin45^\circ=10\cdot\frac{\sqrt2}{2}=5\sqrt2\approx' + c(h3, 2))),
       li(r'Sidan \(a\) måste nå ned till strålen', p(r'Det kortaste \(a\) är \(a=h\). Då blir triangeln rätvinklig vid \(B\).'))],
      r'\(a=5\sqrt2\approx7{,}1\) cm', 'Vilket är det kortaste avståndet från C till strålen?', r1(h3), tol=0.05, enhet='cm', kg=DEC, mr=True)

    K(FA, 2, p(r'I triangeln \(ABC\) är \(A=120^\circ\), \(a=6\) cm och \(b=9\) cm.') + p('Hur många olika trianglar finns med de här måtten?'),
      [li('En triangel har högst en trubbig vinkel', p(r'\(A=120^\circ\) är då den största vinkeln.')),
       li('Den största vinkeln står mot den längsta sidan', p(r'Då måste \(a\) vara längst. Men \(a=6\) cm är kortare än \(b=9\) cm.')),
       li(SIN + ' bekräftar', mt(r'\sin B=\frac{9\sin120^\circ}{6}\approx1{,}30\gt1'))],
      'Ingen triangel.', r'Vilken sida måste vara längst när \(A\) är trubbig?', 0, mr=True, formaga=('begrepp', 'resonemang'))

    h5b = 6.0 * S(28)
    assert h5b < 4.0 < 6.0
    K(FA, 2, p(r'En fyr \(C\) ligger 6,0 km från hamnen \(A\). En båt går rakt ut från hamnen i en riktning som bildar vinkeln '
               r'\(28^\circ\) med sträckan \(AC\). Fyrens ljus syns på högst 4,0 km avstånd.')
      + cirkelfig(28, 6, 4, 35, 'Hamnen A, fyren C 6,0 km bort och båtens kurs som en stråle från A. Vinkeln mellan kursen och AC är 28 grader',
                  b_text='6,0 km', a_text='4,0 km')
      + p('I hur många punkter på båtens kurs är avståndet till fyren exakt 4,0 km?'),
      [li('Avståndet från fyren till kursen som kortast', mt(r'h=6{,}0\cdot\sin28^\circ\approx' + c(h5b, 2) + r'\text{ km}')),
       li(r'\(h\lt4{,}0\lt6{,}0\)', p('Cirkeln med radien 4,0 km kring fyren skär kursen två gånger. Båten kommer in i ljuset och går ut ur det igen.'))],
      'I två punkter.', 'Hur nära fyren kommer båten som närmast?', 2, mr=True, formaga=('begrepp', 'modellering'))

    sB6 = 10 * S(35) / 7
    B6 = ASIN(sB6)
    K(FS, 2, p(r'I figuren är \(A=35^\circ\), \(AC=10\) cm och \(CB_1=CB_2=7\) cm.')
      + cirkelfig(35, 10, 7, 25, 'Två trianglar AB1C och AB2C med vinkeln A 35 grader, AC 10 cm och CB1 lika med CB2 lika med 7 cm',
                  visa_B=(1, 2), a_text='7 cm')
      + p(r'Bestäm vinkeln \(AB_2C\).'),
      [li(SIN + r' i triangeln \(AB_2C\)', mt(r'\sin B=\frac{10\sin35^\circ}{7}\approx' + c(sB6, 4))),
       li(r'Vinkeln vid \(B_2\) är spetsig', mt(r'\angle AB_2C\approx' + c(B6) + r'^\circ'),
          p(r'Vinkeln vid \(B_1\) är den trubbiga, \(180^\circ-' + c(B6) + r'^\circ\).'))],
      r'\(\angle AB_2C\approx' + c(B6) + r'^\circ\)', r'Är vinkeln vid \(B_2\) spetsig eller trubbig i figuren?', r1(B6), fmt='grader',
      tol=0.05, enhet='°', kg=GR, mr=True)

    sB7 = 10 * S(30) / 6
    B7 = 180 - ASIN(sB7)
    C7 = 180 - 30 - B7
    K(FS, 2, p(r'I triangeln \(ABC\) är \(A=30^\circ\), \(a=6\) cm och \(b=10\) cm. Vinkeln \(B\) är trubbig.') + p(r'Bestäm vinkeln \(C\).'),
      [li(SIN, mt(r'\sin B=\frac{10\cdot0{,}5}{6}\approx' + c(sB7, 4))),
       li(r'Den trubbiga vinkeln: ' + SUPP, mt(r'B\approx180^\circ-' + c(ASIN(sB7)) + r'^\circ=' + c(B7) + r'^\circ')),
       li('Vinkelsumman', mt(r'C\approx180^\circ-30^\circ-' + c(B7) + r'^\circ=' + c(C7) + r'^\circ'))],
      r'\(C\approx' + c(C7) + r'^\circ\)', r'Räknaren ger den spetsiga vinkeln. Hur får du den trubbiga?', r1(C7), fmt='grader', tol=0.05,
      enhet='°', kg=GR, mr=True)

    h8 = 10 * S(40)
    assert 6 < h8 < 7
    K(FA, 2, p(r'I triangeln \(ABC\) är \(A=40^\circ\) och \(b=10\) cm. Sidan \(a\) ska vara ett helt antal centimeter.')
      + p(r'Vilket är det minsta värdet på \(a\) som ger en triangel?'),
      [li(HOJD, mt(r'h=10\cdot\sin40^\circ\approx' + c(h8, 2) + r'\text{ cm}')),
       li(r'Sidan \(a\) måste vara minst \(h\)', p(r'Det minsta heltalet som är större än ' + c(h8, 2) + ' är 7.'))],
      r'\(a=7\) cm', 'Hur långt är det från C till strålen? Sidan a måste vara minst så lång.', 7, enhet='cm', mr=True)

    sB9 = 8 * S(35) / 6
    d9 = 180 - 2 * ASIN(sB9)
    K(FS, 2, p(r'I triangeln \(ABC\) är \(A=35^\circ\), \(a=6\) cm och \(b=8\) cm. Det finns två trianglar med de måtten.')
      + p(r'Hur mycket skiljer sig de två möjliga vinklarna \(B\) åt?'),
      [li(SIN, mt(r'\sin B=\frac{8\sin35^\circ}{6}\approx' + c(sB9, 4))),
       li('De två vinklarna', al(r'B_1\approx' + c(ASIN(sB9)) + r'^\circ', r'B_2\approx' + c(180 - ASIN(sB9)) + r'^\circ')),
       li(r'Skillnaden: \(B_2-B_1=180^\circ-2B_1\)', mt(r'180^\circ-2\cdot' + c(ASIN(sB9)) + r'^\circ\approx' + c(d9) + r'^\circ'))],
      r'Skillnaden är cirka \(' + c(d9) + r'^\circ\).', 'Bestäm båda vinklarna B och subtrahera.', r1(d9), fmt='grader', tol=0.05,
      enhet='°', kg=GR, mr=True)

    K(FA, 2, p(r'I triangeln \(ABC\) är \(A=50^\circ\) och \(a=b=7\) cm.') + p('Hur många olika trianglar finns med de här måtten?'),
      [li('Två lika långa sidor ger en likbent triangel', p(r'\(a=b\) betyder att \(B=A=50^\circ\).')),
       li(SIN, mt(r'\sin B=\frac{7\sin50^\circ}{7}=\sin50^\circ')),
       li(r'Den andra lösningen \(B=130^\circ\) ryms inte', mt(r'50^\circ+130^\circ=180^\circ'),
          p(r'Då blir \(C=0^\circ\), och det är ingen triangel.'))],
      'En triangel.', r'Vad gäller för vinklarna i en triangel med två lika långa sidor? Pröva den trubbiga vinkeln med vinkelsumman.',
      1, formaga=('begrepp', 'resonemang'))

    r11 = r'\(a=b\sin A\)'
    K(FA, 2, p(r'Vinkeln \(A\) är spetsig, och \(b\) är sidan \(AC\). En cirkelbåge kring \(C\) med radien \(a\) nuddar strålen från \(A\) i en enda punkt.')
      + p('Vilket samband gäller?'),
      [li(r'Bågen nuddar strålen där avståndet från \(C\) är kortast', p(r'Radien \(a\) är då lika med höjden från \(C\).')),
       li(HOJD, mt(r'a=h=b\sin A')),
       li('Triangeln blir rätvinklig', p(r'Vinkeln vid \(B\) blir \(90^\circ\).'))],
      r11, 'Vilken sträcka är det kortaste avståndet från C till strålen?', r11,
      alt=[(r'\(a=b\)', r'Då skär bågen strålen i \(A\) och i en punkt till. Den nuddar inte.'),
           (r'\(a=b\cos A\)', r'\(b\cos A\) är avståndet längs strålen från \(A\) till fotpunkten, inte höjden.'),
           (r11, None),
           (r'\(a\gt b\)', 'Då skär bågen strålen i en punkt och korsar den, men den nuddar inte.')], formaga=('begrepp',))

    # ================================================================== nivå 3
    sB31 = 10 * S(30) / 6
    B31 = ASIN(sB31)
    C31 = 180 - 30 - B31
    c31 = 6 * S(C31) / S(30)
    K(FS, 3, p(r'I triangeln \(ABC\) är \(A=30^\circ\), \(a=6\) cm och \(b=10\) cm. Vinkeln \(B\) är spetsig.') + p(r'Bestäm sidan \(c\).'),
      [li(SIN, mt(r'\sin B=\frac{10\cdot0{,}5}{6}\approx' + c(sB31, 4) + r'\quad\Rightarrow\quad B\approx' + c(B31, 2) + r'^\circ')),
       li('Vinkelsumman', mt(r'C\approx180^\circ-30^\circ-' + c(B31, 2) + r'^\circ=' + c(C31, 2) + r'^\circ')),
       li(r'Sinussatsen igen: \(\dfrac{c}{\sin C}=\dfrac{a}{\sin A}\)', mt(r'c=\frac{6\sin' + c(C31, 2) + r'^\circ}{\sin30^\circ}\approx' + c(c31, 2)))],
      r'\(c\approx' + c(c31) + r'\) cm', r'Bestäm \(B\), sedan \(C\) med vinkelsumman. Använd sinussatsen en gång till för \(c\).', r1(c31),
      tol=0.05, enhet='cm', kg=DEC, mr=True)

    sB32 = 7 * S(40) / 5
    B32 = [ASIN(sB32), 180 - ASIN(sB32)]
    AB32 = [5 * S(180 - 40 - b) / S(40) for b in B32]
    assert all(40 + b < 180 for b in B32)
    K(FS, 3, p(r'En rak räls går ut från punkten \(A\). Punkten \(C\) ligger 7,0 m från \(A\), och sträckan \(AC\) bildar vinkeln '
               r'\(40^\circ\) med rälsen. En 5,0 m lång lina är fäst i \(C\), och den andra änden ska fästas i en punkt \(B\) på rälsen.')
      + cirkelfig(40, 7, 5, 30, 'Rälsen som en stråle från A, punkten C 7,0 m från A och linans två möjliga lägen CB1 och CB2, båda 5,0 m',
                  visa_B=(1, 2), b_text='7,0 m', a_text='5,0 m')
      + p(r'Bestäm de två möjliga avstånden \(AB\).'),
      [li(SIN + r' i triangeln \(ABC\)', mt(r'\sin B=\frac{7{,}0\sin40^\circ}{5{,}0}\approx' + c(sB32, 4))),
       li('Två vinklar vid B', al(r'B_1\approx' + c(B32[1]) + r'^\circ\quad(\text{trubbig, närmast }A)', r'B_2\approx' + c(B32[0]) + r'^\circ')),
       li(r'Vinkeln vid \(C\): \(C=180^\circ-A-B\)', al(r'C_1\approx' + c(180 - 40 - B32[1]) + r'^\circ', r'C_2\approx' + c(180 - 40 - B32[0]) + r'^\circ')),
       li(r'Sinussatsen: \(AB=\dfrac{5{,}0\sin C}{\sin40^\circ}\)', al(r'AB_1\approx' + c(AB32[1], 2) + r'\text{ m}', r'AB_2\approx' + c(AB32[0], 2) + r'\text{ m}'))],
      r'\(AB\approx' + c(AB32[1]) + r'\) m eller \(AB\approx' + c(AB32[0]) + r'\) m', 'Bestäm de två möjliga vinklarna vid B först. Vilken vinkel får då C?',
      [r1(AB32[0]), r1(AB32[1])], tol=0.05, mangd='AB', enhet='m', kg=DEC + ' ' + MANGD, mr=True, formaga=('procedur', 'modellering'))

    sB33 = 8 * S(35) / 6
    C33 = 180 - 35 - (180 - ASIN(sB33))
    T33 = 6 * 8 * S(C33) / 2
    K(FS, 3, p(r'I triangeln \(ABC\) är \(A=35^\circ\), \(a=6\) cm och \(b=8\) cm. Det finns två trianglar med de måtten.')
      + p('Bestäm arean av den mindre triangeln.'),
      [li(SIN, mt(r'\sin B=\frac{8\sin35^\circ}{6}\approx' + c(sB33, 4))),
       li(r'Den mindre triangeln har den trubbiga vinkeln \(B\)', mt(r'B\approx' + c(180 - ASIN(sB33)) + r'^\circ\quad\Rightarrow\quad C\approx' + c(C33) + r'^\circ'),
          p(r'Vinkeln \(C\) mellan \(a\) och \(b\) blir då liten, och därmed också \(\sin C\).')),
       li(AREA, mt(r'T=\frac{6\cdot8\cdot\sin' + c(C33) + r'^\circ}{2}\approx' + c(T33, 2)))],
      r'Arean är cirka \(' + c(T33) + r'\) cm².', r'Areasatsen behöver vinkeln \(C\) mellan \(a\) och \(b\). Vilket av de två värdena på \(B\) ger det minsta \(C\)?',
      r1(T33), tol=0.05, enhet='cm²', kg=DEC, mr=True)

    K(FA, 3, p(r'I triangeln \(ABC\) är \(A=30^\circ\) och \(b=10\) cm. Sidan \(a\) mitt emot \(A\) ska vara ett helt antal centimeter.')
      + p(r'För hur många olika värden på \(a\) finns det två olika trianglar?'),
      [li(HOJD, mt(r'h=10\cdot\sin30^\circ=5\text{ cm}')),
       li(r'Två trianglar när \(h\lt a\lt b\)', mt(r'5\lt a\lt10')),
       li('Heltalen i intervallet', mt(r'a=6,\;7,\;8,\;9')),
       li('Gränsfallen', p(r'\(a=5\) ger en rätvinklig triangel och \(a=10\) en likbent. Båda ger bara en triangel.'))],
      'För fyra värden.', 'Mellan vilka två längder måste a ligga för att sidan ska skära strålen två gånger?', 4,
      formaga=('begrepp', 'resonemang'))

    sB35 = 9 * S(40) / 7
    B35 = 180 - ASIN(sB35)
    C35 = 180 - 40 - B35
    c35 = 7 * S(C35) / S(40)
    O35 = 7 + 9 + c35
    K(FS, 3, p(r'I triangeln \(ABC\) är \(A=40^\circ\), \(a=7\) cm och \(b=9\) cm. Vinkeln \(B\) är trubbig.') + p('Bestäm triangelns omkrets.'),
      [li(SIN, mt(r'\sin B=\frac{9\sin40^\circ}{7}\approx' + c(sB35, 4) + r'\quad\Rightarrow\quad B\approx' + c(B35, 2) + r'^\circ')),
       li('Vinkelsumman', mt(r'C\approx180^\circ-40^\circ-' + c(B35, 2) + r'^\circ=' + c(C35, 2) + r'^\circ')),
       li(r'Sinussatsen för \(c\): \(c=\dfrac{a\sin C}{\sin A}\)', mt(r'c\approx\frac{7\sin' + c(C35, 2) + r'^\circ}{\sin40^\circ}\approx' + c(c35, 2))),
       li('Omkretsen', mt(r'7+9+' + c(c35, 2) + r'\approx' + c(O35, 1)))],
      r'Omkretsen är cirka \(' + c(O35) + r'\) cm.', 'Du behöver den tredje sidan c. Bestäm först den trubbiga vinkeln B och sedan C.',
      O35, tol=0.06, enhet='cm', kg=DEC, mr=True)

    # ================================================================== nivå 4
    hh = 10 * S(30)
    dd = math.sqrt(36 - hh ** 2)
    c1, c2 = 10 * math.cos(math.radians(30)) + dd, 10 * math.cos(math.radians(30)) - dd
    assert abs(c1 * c2 - 64) < 1e-9
    K(FA, 4, p(r'I triangeln \(ABC\) är \(A=30^\circ\), \(a=6\) cm och \(b=10\) cm. De två möjliga trianglarna har tredje sidorna \(c_1\) och \(c_2\).')
      + p(r'Bestäm produkten \(c_1\cdot c_2\).'),
      [li(r'Fotpunkten för höjden delar strålen', mt(r'h=10\sin30^\circ=5\qquad AF=10\cos30^\circ=5\sqrt3')),
       li(r'Pythagoras sats i triangeln \(CFB\): \(FB^2=a^2-h^2\)', mt(r'FB=\sqrt{36-25}=\sqrt{11}')),
       li(r'\(c_1\) och \(c_2\) ligger lika långt från fotpunkten', mt(r'c_1=5\sqrt3+\sqrt{11}\qquad c_2=5\sqrt3-\sqrt{11}')),
       li(r'Konjugatregeln: \((x+y)(x-y)=x^2-y^2\)', mt(r'c_1c_2=75-11=64'))],
      r'\(c_1\cdot c_2=64\)', r'Dra höjden från \(C\). Hur långt från fotpunkten ligger de två lägena för \(B\)?', 64,
      formaga=('problemlösning', 'resonemang'))

    h42 = 10 * S(40)
    a42 = math.sqrt(h42 ** 2 + 4)
    K(FA, 4, p(r'I triangeln \(ABC\) är \(A=40^\circ\) och \(b=10\) cm. Sidan \(a\) väljs så att det finns två trianglar och deras tredje sidor skiljer sig med 4 cm.')
      + p(r'Bestäm \(a\).'),
      [li(HOJD, mt(r'h=10\sin40^\circ\approx' + c(h42, 3))),
       li(r'De två lägena för \(B\) ligger symmetriskt kring fotpunkten', p(r'Skillnaden mellan \(c_1\) och \(c_2\) är avståndet \(B_1B_2\), så varje läge ligger 2 cm från fotpunkten.')),
       li(r'Pythagoras sats: \(a^2=h^2+2^2\)', mt(r'a=\sqrt{' + c(h42 ** 2, 2) + r'+4}\approx' + c(a42, 2)))],
      r'\(a\approx' + c(a42) + r'\) cm', r'Var ligger \(B_1\) och \(B_2\) i förhållande till höjdens fotpunkt?', r1(a42), tol=0.05, enhet='cm',
      kg=DEC, mr=True, formaga=('problemlösning', 'resonemang'))

    h43 = 9 * S(35)
    d43 = math.sqrt(36 - h43 ** 2)
    cc = [9 * math.cos(math.radians(35)) + d43, 9 * math.cos(math.radians(35)) - d43]
    kv = cc[0] / cc[1]
    K(FS, 4, p(r'I triangeln \(ABC\) är \(A=35^\circ\), \(a=6\) cm och \(b=9\) cm. Det finns två trianglar med de måtten.')
      + p('Hur många gånger så stor är den större triangelns area som den mindre triangelns area?'),
      [li(r'Båda trianglarna har sidan \(AC\) och samma höjd mot strålen', p(r'Med \(AB\) som bas är arean \(\frac{c\cdot h}{2}\). Kvoten mellan areorna är \(\frac{c_1}{c_2}\).')),
       li(HOJD + r' och \(AF=b\cos A\)', mt(r'h\approx' + c(h43, 3) + r'\qquad AF\approx' + c(9 * math.cos(math.radians(35)), 3))),
       li(r'Pythagoras sats: \(FB=\sqrt{a^2-h^2}\)', mt(r'FB\approx' + c(d43, 3) + r'\quad\Rightarrow\quad c_1\approx' + c(cc[0], 2) + r',\;c_2\approx' + c(cc[1], 2))),
       li('Kvoten', mt(r'\frac{c_1}{c_2}\approx' + c(kv, 2)))],
      r'Cirka \(' + c(kv, 1) + r'\) gånger så stor.', 'Trianglarna har samma höjd från C. Vad skiljer då areorna åt?', r1(kv), tol=0.05,
      kg=DEC, mr=True, formaga=('problemlösning', 'resonemang'))

    A44 = ASIN(0.6)
    K(FA, 4, p(r'I en triangel är \(a=6\) cm och \(b=10\) cm, där \(a\) står mitt emot den spetsiga vinkeln \(A\).')
      + p(r'Det finns två olika trianglar bara om vinkeln \(A\) är mindre än ett visst gränsvärde. Bestäm gränsvärdet.'),
      [li(r'Två trianglar kräver \(h\lt a\lt b\)', p(r'\(a\lt b\) gäller redan. Villkoret är \(h=b\sin A\lt a\).')),
       li(r'Lös olikheten \(10\sin A\lt6\)', mt(r'\sin A\lt0{,}6\quad\Rightarrow\quad A\lt' + c(A44) + r'^\circ')),
       li('Gränsfallet', p(r'Vid \(A\approx' + c(A44) + r'^\circ\) är \(a=h\), och då finns bara en rätvinklig triangel.'))],
      r'Två trianglar när \(0^\circ\lt A\lt' + c(A44) + r'^\circ\).', r'Vilket villkor på höjden \(h=b\sin A\) ger två trianglar?', r1(A44),
      fmt='grader', tol=0.05, enhet='°', kg=GR, mr=True, formaga=('problemlösning', 'resonemang'))

    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 4, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
