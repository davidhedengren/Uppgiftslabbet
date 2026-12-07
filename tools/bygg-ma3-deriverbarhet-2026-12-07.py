"""Påfyllnad Ma3 deriverbarhet (7 december 2026).

Området hade 34 uppgifter men bara 9 på nivå 1 och 10 på nivå 2. Här läggs 25 handskrivna kort till (nivå 1: 9,
nivå 2: 10, nivå 3: 6) med egna sammanhang och representationer: grafer med hörn och hopp, grafen till f',
styckvis definierade funktioner, differenskvoter i tabell, vardagsgrafer (löpare, bassäng, frakt, rutschkana) och flerval.

  Deriverbarhet 11    Deriverbarhet i grafer, tabeller och tillämpningar 14

Ma3b saknar absolutbelopp (ämnesplanen), så bara ett kort använder |x| och har då kursen 1c. Alla svar räknas om här.
Logg: agent/MA3_DERIVERBARHET_2026-12-07.md.

  python tools/bygg-ma3-deriverbarhet-2026-12-07.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, BLA, ORA  # noqa: E402

TILLAGD = 'ma3 deriverbarhet 2026-12-07'
OMR = 'deriverbarhet'
K3 = ['1b', '1c']
FD, FG = 'Deriverbarhet', 'Deriverbarhet i grafer, tabeller och tillämpningar'
D = r'^{\prime}'
KLUT = r'\(k=\frac{\Delta y}{\Delta x}\)'
FYLLD = 'Den ifyllda punkten hör till grafen, den ofyllda gör det inte.'


def ring(Pl, x, y, fylld):
    fill = BLA if fylld else '#fff'
    Pl.ut.append(f'<circle cx="{Pl.X(x):.1f}" cy="{Pl.Y(y):.1f}" r="5" fill="{fill}" stroke="{BLA}" stroke-width="2"/>')
    return Pl


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:400px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def ordnad(q, a, b, etik, tol=1e-9, enhet=None):
    q.update(svarstyp='flera_delar', rättSvar=[a, b], tolerans=[tol, tol], svarFormat=['numeriskt', 'numeriskt'],
             svarsstruktur='ordnad', svarEtiketter=list(etik), självrättning=[True, True])
    if enhet:
        q['svarEnhet'] = [enhet, enhet]
    return q


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        kurs = kw.pop('kurs', K3)
        q = O.kort(OMR, 3, kurs, fam, tn, t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        U.append(q)
        return q

    # ============================================================ nivå 1
    # A1: hörn i x = 3
    P1 = Plot(0, 6.4, 0, 5, W=360, H=260).axlar(xt=range(0, 7), yt=range(0, 6), xlabel='x', ylabel='y')
    P1.kurva(lambda x: x + 1 if x <= 3 else 7 - x, 0, 6.4)
    svg1 = P1.svg('Grafen till f består av två räta sträckor som möts i punkten (3, 4)')
    K(FG, 1, p(r'Figuren visar grafen till en funktion \(f\).') + svg1 + p(r'För vilket \(x\) är \(f\) inte deriverbar?'),
      [li(r'Grafen har ett hörn där \(x=3\)', p('Där möts två räta sträckor som lutar åt olika håll.')),
       li(r'Lutningen \(k=\frac{\Delta y}{\Delta x}\) är olika på de två sidorna',
          al(r'\text{vänster: }k=1', r'\text{höger: }k=-1')),
       li('Ingen tangent i hörnet', p('Lutningen hoppar från 1 till −1, så derivatan finns inte där.'))],
      r'\(x=3\)', 'Leta efter en punkt där grafen inte är jämn och mjuk.', 3, formaga=('begrepp',))

    # A2: hopp i x = 2
    P2 = Plot(0, 5.4, 0, 5, W=360, H=260).axlar(xt=range(0, 6), yt=range(0, 6), xlabel='x', ylabel='y')
    P2.kurva(lambda x: 0.5 * x + 1, 0, 2).kurva(lambda x: 0.5 * x + 2, 2, 5.4)
    ring(P2, 2, 2, False)
    ring(P2, 2, 3, True)
    svg2 = P2.svg('Grafen till f gör ett hopp där x är 2: ofylld punkt i (2, 2) och ifylld punkt i (2, 3)')
    K(FG, 1, p(r'Figuren visar grafen till \(f\). ' + FYLLD) + svg2 + p(r'För vilket \(x\) är \(f\) inte deriverbar?'),
      [li(r'Grafen hoppar där \(x=2\)', p(r'Strax till vänster är \(y\) nära 2, men \(f(2)=3\).')),
       li(r'En funktion måste vara kontinuerlig för att vara deriverbar, \(f(2)=3\)',
          p('Där grafen hoppar går det inte att dra någon tangent.'))],
      r'\(x=2\)', 'Var hänger grafen inte ihop?', 2, formaga=('begrepp',))

    # A3: löpare
    P3 = Plot(0, 21, 0, 110, W=380, H=280).axlar(xt=range(0, 21, 5), yt=range(0, 101, 20), xlabel='t (s)', ylabel='s (m)')
    P3.kurva(lambda t: 4 * t if t <= 10 else 40 + 6 * (t - 10), 0, 20)
    ring(P3, 10, 40, True)
    svg3 = P3.svg('Sträckan s meter efter t sekunder: rät linje från (0, 0) till (10, 40) och sedan till (20, 100)')
    K(FG, 1, p(r'Grafen visar sträckan \(s(t)\) meter som en löpare har sprungit efter \(t\) sekunder.') + svg3
      + p(r'Bestäm \(s' + D + r'(15)\).'),
      [li(r'\(t=15\) ligger på den andra sträckan. Lutning: ' + KLUT, mt(r's' + D + r'(15)=\frac{100-40}{20-10}=6')),
       li('Tolka', p('Löparen springer 6 m/s mellan 10 s och 20 s.'))],
      r'\(s' + D + r'(15)=6\) m/s', 'Derivatan är lutningen. Vilken sträcka gäller när t = 15?', 6, enhet='m/s',
      formaga=('begrepp', 'procedur'))

    # A4: rätt del av en styckvis funktion
    K(FD, 1, p(r'Funktionen \(f\) är \(f(x)=x^2\) för \(x<1\) och \(f(x)=2x-1\) för \(x\ge1\).') + p(r'Bestäm \(f' + D + r'(3)\).'),
      [li(r'\(x=3\) ligger där \(f(x)=2x-1\)', p(r'Bara den delen gäller när \(x=3\).')),
       li(r'Derivatan av \(2x-1\) är \(2\)', mt(r'f' + D + r'(3)=2'))],
      r'\(f' + D + r'(3)=2\)', 'Vilken av de två formlerna gäller när x = 3?', 2)

    # A5: flerval, vad gör en funktion icke deriverbar
    ratt5 = 'Grafen har ett hörn i punkten.'
    K(FD, 1, p('Vilken egenskap hos grafen gör att en funktion inte är deriverbar i en punkt?'),
      [li(r'Deriverbar i \(x=a\) betyder att grafen har en tangent där', p(r'Lutningen \(f' + D + r'(a)\) ska vara densamma från båda håll.')),
       li('I ett hörn ändras lutningen tvärt', p('Då finns ingen tangent, och funktionen är inte deriverbar där.'))],
      ratt5, 'I vilken sorts punkt går det inte att lägga en tangent mot grafen?', ratt5, formaga=('begrepp',),
      alt=[(ratt5, None),
           ('Grafen har en maximipunkt där.', r'En jämn maximipunkt har en horisontell tangent, \(f' + D + r'(a)=0\).'),
           ('Funktionsvärdet är 0 där.', 'Funktionsvärdet säger inget om lutningen. Grafen kan ha en tangent där.'),
           ('Grafen skär x-axeln där.', 'Grafen kan skära x-axeln med en vanlig tangent, till exempel y = 2x i origo.')])

    # A6: punkterna A, B, C
    g6 = lambda x: -(x - 1) ** 2 + 3 if x <= 2 else x
    P6 = Plot(0, 4.6, 0, 5, W=360, H=260).axlar(xt=range(0, 5), yt=range(0, 6), xlabel='x', ylabel='y')
    P6.kurva(g6, 0, 4.6).punkt(1, 3, 'A', dx=-4, dy=-12).punkt(2, 2, 'B', dx=4, dy=20).punkt(3, 3, 'C', dx=10, dy=6)
    svg6 = P6.svg('Grafen till f med tre punkter: A är en jämn topp, B ett hörn och C en punkt på en rät sträcka')
    ratt6 = 'Punkten B'
    K(FG, 1, p(r'Figuren visar grafen till \(f\) med punkterna \(A\), \(B\) och \(C\).') + svg6
      + p(r'I vilken av punkterna är \(f\) inte deriverbar?'),
      [li(r'I \(A\) är grafen jämn, \(f' + D + r'=0\)', p('Toppen har en horisontell tangent.')),
       li(r'I \(B\) har grafen ett hörn', p('Lutningen ändras tvärt, så det finns ingen tangent där.')),
       li(r'I \(C\) ligger punkten på en rät sträcka, \(k=1\)', p('Där är derivatan lutningen 1.'))],
      ratt6, 'Var ändrar grafen riktning tvärt?', ratt6, formaga=('begrepp',),
      alt=[(ratt6, None),
           ('Punkten A', r'Toppen i A är jämn och har den horisontella tangenten \(f' + D + r'=0\).'),
           ('Punkten C', 'C ligger mitt på en rät sträcka, där lutningen är 1.'),
           ('I alla tre punkterna', 'Bara i B ändras lutningen tvärt.')])

    # A7: differenskvoter i tabell
    t7 = tabell([r'\(h\)', r'\(-0{,}1\)', r'\(-0{,}01\)', r'\(0{,}01\)', r'\(0{,}1\)'],
                [[r'\(\frac{f(3+h)-f(3)}{h}\)', '5,9', '5,99', '6,01', '6,1']])
    K(FG, 1, p(r'Tabellen visar differenskvoten för en funktion \(f\) i punkten där \(x=3\), för några små värden på \(h\).')
      + t7 + p(r'Bestäm \(f' + D + r'(3)\).'),
      [li(r'Derivatan är gränsvärdet \(\lim_{h\to0}\frac{f(3+h)-f(3)}{h}\)', p('Kvoterna närmar sig 6 både när h är negativt och positivt.')),
       li('Samma värde från båda hållen', mt(r'f' + D + r'(3)=6'))],
      r'\(f' + D + r'(3)=6\)', 'Vilket tal närmar sig kvoterna när h kommer närmare 0?', 6)

    # A8: bassäng
    P8 = Plot(0, 42, 0, 32, W=380, H=280).axlar(xt=range(0, 41, 10), yt=range(0, 31, 5), xlabel='t (min)', ylabel='h (cm)')
    P8.kurva(lambda t: 0.4 * t if t <= 20 else 8 + (t - 20), 0, 40)
    ring(P8, 20, 8, True)
    svg8 = P8.svg('Vattennivån h cm efter t minuter: rät linje från (0, 0) till (20, 8) och sedan till (40, 28)')
    K(FG, 1, p('En bassäng fylls med en slang. Efter 20 minuter kopplas en slang till på. Grafen visar vattennivån '
               r'\(h(t)\) cm efter \(t\) minuter.') + svg8 + p(r'Bestäm \(h' + D + r'(30)\).'),
      [li(r'\(t=30\) ligger på den andra sträckan. Lutning: ' + KLUT, mt(r'h' + D + r'(30)=\frac{28-8}{40-20}=1')),
       li('Tolka', p('Vattennivån stiger 1 cm per minut när båda slangarna är på.'))],
      r'\(h' + D + r'(30)=1\) cm/min', 'Derivatan är lutningen. Läs av två punkter på den sträcka där t = 30.', 1,
      formaga=('begrepp', 'procedur'))

    # A9: flerval, vilken graf har ett hörn
    ratt9 = r'\(f(x)=x\) för \(x<0\) och \(f(x)=2x\) för \(x\ge0\)'
    K(FD, 1, p('Vilken av funktionerna har ett hörn i grafen?'),
      [li(r'Lutningen hos \(x\) och \(2x\): ' + KLUT, p(r'Till vänster om \(x=0\) är lutningen 1, till höger 2.')),
       li('Lutningen ändras tvärt där delarna möts', p(r'Grafen har ett hörn i origo, och funktionen är inte deriverbar där.'))],
      ratt9, 'Vilken funktion byter lutning tvärt någonstans?', ratt9, formaga=('begrepp',),
      alt=[(ratt9, None),
           (r'\(f(x)=x^2\)', 'Parabeln är jämn överallt och har en tangent i varje punkt.'),
           (r'\(f(x)=2x+3\)', 'En rät linje har samma lutning överallt.'),
           (r'\(f(x)=x^3\)', r'Grafen är jämn. I origo är tangenten horisontell, \(f' + D + r'(0)=0\).')])

    # ============================================================ nivå 2
    # B1: räkna punkter
    def g11(x):
        if x <= 2:
            return x + 1
        if x < 4:
            return -(x - 3) ** 2 + 4
        return 1 + 0.5 * (x - 4)
    P11 = Plot(0, 7.4, 0, 5, W=380, H=260).axlar(xt=range(0, 8), yt=range(0, 6), xlabel='x', ylabel='y')
    P11.kurva(g11, 0, 3.999).kurva(g11, 4, 7.4)
    ring(P11, 4, 3, False)
    ring(P11, 4, 1, True)
    svg11 = P11.svg('Grafen till f: rät sträcka till (2, 3), en jämn topp i (3, 4) och ett hopp där x är 4')
    K(FG, 2, p(r'Figuren visar grafen till \(f\) för \(0<x<7\). ' + FYLLD) + svg11
      + p(r'I hur många punkter är \(f\) inte deriverbar?'),
      [li(r'Hörn där \(x=2\)', p('Den räta sträckan har lutningen 1, men bågen börjar brantare.')),
       li(r'Toppen där \(x=3\) är jämn, \(f' + D + r'(3)=0\)', p('Där finns en horisontell tangent.')),
       li(r'Hopp där \(x=4\)', p('Grafen hänger inte ihop, så det finns ingen tangent.'))],
      '2 punkter.', 'Leta efter hörn och hopp. Är toppen ett hörn eller en jämn topp?', 2, formaga=('begrepp',))

    # B2: kontinuerlig men inte deriverbar
    ratt12 = 'Kontinuerlig men inte deriverbar'
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=3x+1\) för \(x<2\) och \(f(x)=x^2+3\) för \(x\ge2\).')
      + p(r'Vad gäller för \(f\) där \(x=2\)?'),
      [li(r'Kontinuitet: båda delarna ger samma värde i \(x=2\)', al(r'3\cdot2+1=7', r'2^2+3=7')),
       li(r'Lutningar: \(\frac{d}{dx}(3x+1)=3\) och \(\frac{d}{dx}(x^2+3)=2x\)', al(r'\text{vänster: }3', r'\text{höger: }2\cdot2=4')),
       li('Olika lutningar ger ett hörn', p('Funktionen är kontinuerlig men inte deriverbar där x = 2.'))],
      ratt12, 'Jämför först värdena i x = 2 och sedan lutningarna från de två delarna.', ratt12, formaga=('begrepp', 'procedur'),
      alt=[(ratt12, None),
           ('Kontinuerlig och deriverbar', 'Lutningen är 3 till vänster men 4 till höger, så grafen har ett hörn.'),
           ('Varken kontinuerlig eller deriverbar', 'Båda delarna ger värdet 7 i x = 2, så grafen hänger ihop.'),
           ('Deriverbar men inte kontinuerlig', 'En funktion som är deriverbar i en punkt är alltid kontinuerlig där.')])

    # B3: bestäm a för kontinuitet
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=ax\) för \(x<3\) och \(f(x)=x^2-3\) för \(x\ge3\).')
      + p(r'Bestäm \(a\) så att \(f\) blir kontinuerlig.'),
      [li(r'Delarna ska ge samma värde i \(x=3\): \(a\cdot3=3^2-3\)', al(r'3a=6', 'a=2')),
       li('Kontroll av lutningarna', p(r'Med \(a=2\) är lutningen 2 till vänster och \(2\cdot3=6\) till höger, så f är kontinuerlig men '
                                       'inte deriverbar där.'))],
      r'\(a=2\)', 'Sätt in x = 3 i båda formlerna och sätt dem lika.', 2)

    # B4: bestäm k så att grafen saknar hörn
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\) för \(x\le3\) och \(f(x)=kx-9\) för \(x>3\).')
      + p(r'Bestäm \(k\) så att \(f\) blir deriverbar i \(x=3\).'),
      [li(r'Lika lutning: \(\frac{d}{dx}(x^2)=2x\) ska vara \(k\) när \(x=3\)', mt(r'k=2\cdot3=6')),
       li('Kontroll av kontinuiteten', al(r'3^2=9', r'6\cdot3-9=9'))],
      r'\(k=6\)', 'Lutningen från parabeln och linjen måste vara lika i x = 3. Kontrollera också att värdena stämmer.', 6)

    # B5: grafen till f' gör ett hopp
    P15 = Plot(0, 4.4, -2, 3, W=360, H=260).axlar(xt=range(0, 5), yt=range(-2, 4), xlabel='x', ylabel='y')
    P15.kurva(lambda x: 2, 0, 1).kurva(lambda x: -1, 1, 4.4).text(2.8, 1.0, "y = f′(x)", BLA, 14)
    ring(P15, 1, 2, False)
    ring(P15, 1, -1, False)
    svg15 = P15.svg('Grafen till derivatan: värdet 2 när x är mindre än 1 och värdet minus 1 när x är större än 1')
    ratt15 = r'Grafen till \(f\) har ett hörn där \(x=1\).'
    K(FG, 2, p(r'Figuren visar grafen till derivatan \(f' + D + r'\) för en kontinuerlig funktion \(f\).') + svg15
      + p(r'Vad gäller för grafen till \(f\) där \(x=1\)?'),
      [li(r'Lutningen hos \(f\) är \(f' + D + r'(x)\)', p(r'Till vänster lutar grafen till \(f\) med 2, till höger med −1.')),
       li('Lutningen ändras tvärt', p(r'Grafen till \(f\) hänger ihop men har ett hörn där \(x=1\).'))],
      ratt15, 'Derivatan är grafens lutning. Vad händer med lutningen hos f när x passerar 1?', ratt15, formaga=('begrepp',),
      alt=[(ratt15, None),
           (r'Grafen till \(f\) gör ett hopp där \(x=1\).', 'f är kontinuerlig. Det är derivatan som hoppar, inte f.'),
           (r'Grafen till \(f\) är en rät linje.', 'Lutningen är 2 på ena sidan och −1 på andra, så det är två olika linjer.'),
           (r'\(f' + D + r'(1)=0{,}5\)', 'Derivatan finns inte i ett hörn. Medelvärdet av lutningarna är ingen derivata.')])

    # B6: frakt, lutning före och efter
    assert 60 + 12 * 5 == 90 + 6 * 5 == 120
    ordnad(K(FG, 2, p(r'Att skicka ett paket som väger \(x\) kg kostar \(K(x)=60+12x\) kronor om \(x\le5\) och '
                      r'\(K(x)=90+6x\) kronor om \(x>5\).')
             + p(r'Bestäm \(K' + D + r'(x)\) när \(x=3\) och när \(x=8\).'),
             [li(r'\(x=3\) ligger i den första delen: \(\frac{d}{dx}(60+12x)=12\)', mt(r'K' + D + r'(3)=12')),
              li(r'\(x=8\) ligger i den andra delen: \(\frac{d}{dx}(90+6x)=6\)', mt(r'K' + D + r'(8)=6')),
              li(r'Vid \(x=5\) ger båda formlerna 120 kr', p('Priset hänger ihop men har ett hörn, så K är inte deriverbar vid 5 kg.'))],
             r'\(K' + D + r'(3)=12\) kr/kg och \(K' + D + r'(8)=6\) kr/kg',
             'Vilken formel gäller för varje vikt? Derivatan av en linje är dess lutning.', None),
           12, 6, [r'\(K' + D + r'(3)\)', r'\(K' + D + r'(8)\)'])

    # B7: parabel och linje som möts mjukt
    g17 = lambda x: -x * x + 4 * x + 1 if x <= 3 else -2 * x + 10
    assert g17(3) == 4 and -2 * 3 + 4 == -2
    P17 = Plot(0, 5.4, -1, 6, W=360, H=280).axlar(xt=range(0, 6), yt=range(-1, 7), xlabel='x', ylabel='y')
    P17.kurva(g17, 0, 5.4).punkt(3, 4, 'P', dx=10, dy=-8)
    svg17 = P17.svg('Grafen till f: en parabel för x högst 3 och en rät linje för x större än 3, som möts i P = (3, 4)')
    ratt17 = r'Ja, båda delarna har lutningen \(-2\) där \(x=3\), och grafen hänger ihop.'
    K(FG, 2, p(r'För funktionen \(f\) gäller att \(f(x)=-x^2+4x+1\) för \(x\le3\) och \(f(x)=-2x+10\) för \(x>3\). Figuren '
               r'visar grafen, där delarna möts i \(P\).') + svg17 + p(r'Är \(f\) deriverbar i \(x=3\)?'),
      [li(r'Kontinuitet: \(-9+12+1=4\) och \(-6+10=4\)', p('Grafen hänger ihop i P.')),
       li(r'Lutningar: \(\frac{d}{dx}(-x^2+4x+1)=-2x+4\) och \(\frac{d}{dx}(-2x+10)=-2\)',
          al(r'\text{vänster: }-2\cdot3+4=-2', r'\text{höger: }-2')),
       li('Samma lutning från båda hållen', p(r'Linjen är tangent till parabeln i P, så \(f' + D + r'(3)=-2\).'))],
      ratt17, 'Kontrollera både att delarna möts och att de har samma lutning i x = 3.', ratt17, formaga=('begrepp', 'procedur'),
      alt=[(ratt17, None),
           ('Nej, eftersom funktionen byter formel där x = 3.', 'Ett formelbyte gör inget hörn om värdena och lutningarna är lika.'),
           ('Nej, en parabel och en rät linje kan inte bilda en deriverbar funktion.', 'Linjen kan vara tangent till parabeln, och då blir övergången mjuk.'),
           ('Ja, eftersom grafen hänger ihop.', 'Det räcker inte att grafen hänger ihop. Lutningarna måste också vara lika.')])

    # B8: läs av lutning på båda sidor
    P18 = Plot(0, 6.4, 0, 6, W=360, H=260).axlar(xt=range(0, 7), yt=range(0, 7), xlabel='x', ylabel='y')
    P18.kurva(lambda x: 1 + 2 * x if x <= 2 else 5 - (x - 2), 0, 6)
    ring(P18, 2, 5, True)
    svg18 = P18.svg('Grafen till f: rät sträcka från (0, 1) till (2, 5) och sedan till (6, 1)')
    ordnad(K(FG, 2, p(r'Grafen till \(f\) består av två räta sträckor.') + svg18
             + p(r'Bestäm \(f' + D + r'(1)\) och \(f' + D + r'(4)\).'),
             [li(r'Första sträckan genom \((0,\ 1)\) och \((2,\ 5)\): ' + KLUT, mt(r'f' + D + r'(1)=\frac{5-1}{2-0}=2')),
              li(r'Andra sträckan genom \((2,\ 5)\) och \((6,\ 1)\)', mt(r'f' + D + r'(4)=\frac{1-5}{6-2}=-1')),
              li(r'Där \(x=2\) möts sträckorna i ett hörn', p(r'Där är \(f\) inte deriverbar.'))],
             r'\(f' + D + r'(1)=2\) och \(f' + D + r'(4)=-1\)', 'Derivatan på en rät sträcka är sträckans lutning.', None),
           2, -1, [r'\(f' + D + r'(1)\)', r'\(f' + D + r'(4)\)'])

    # B9: bestäm c för kontinuitet
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=0{,}5x^2\) för \(x\le2\) och \(f(x)=2x+c\) för \(x>2\).')
      + p(r'Bestäm \(c\) så att \(f\) blir kontinuerlig. Är \(f\) då också deriverbar i \(x=2\)?'),
      [li(r'Samma värde i \(x=2\): \(0{,}5\cdot2^2=2\cdot2+c\)', al('2=4+c', 'c=-2')),
       li(r'Lutningar: \(\frac{d}{dx}(0{,}5x^2)=x\) och \(\frac{d}{dx}(2x+c)=2\)', p(r'Båda är 2 när \(x=2\), så \(f\) är också deriverbar där.'))],
      r'\(c=-2\). Då är \(f\) också deriverbar i \(x=2\).', 'Sätt in x = 2 i båda formlerna. Jämför sedan lutningarna.', -2,
      kg='Svara med värdet på c.')

    # B10: rutschkana
    h20 = lambda x: -0.5 * x + 3 if x <= 4 else 0.25 * (x - 6) ** 2
    assert h20(4) == 1 and abs(0.25 * 4 - 1) < 1e-12
    ratt20 = 'Rutschkanan har ett knyck där x = 4.'
    K(FG, 2, p(r'En rutschkanas profil är \(h(x)=-0{,}5x+3\) för \(0\le x\le4\) och \(h(x)=0{,}25(x-6)^2\) för \(4<x\le6\), '
               r'där \(x\) och \(h\) är i meter.') + p(r'Är övergången där \(x=4\) mjuk?'),
      [li(r'Kontinuitet: \(-0{,}5\cdot4+3=1\) och \(0{,}25(4-6)^2=1\)', p('Delarna möts.')),
       li(r'Lutningar: \(-0{,}5\) och \(\frac{d}{dx}\,0{,}25(x-6)^2=0{,}5(x-6)\)', al(r'\text{vänster: }-0{,}5', r'\text{höger: }0{,}5(4-6)=-1')),
       li('Olika lutningar', p('Profilen har ett knyck där x = 4, och h är inte deriverbar där.'))],
      ratt20, 'Jämför värdena och lutningarna från de två delarna i x = 4.', ratt20, formaga=('modellering', 'begrepp'),
      alt=[(ratt20, None),
           ('Övergången är mjuk.', 'Lutningen är −0,5 före x = 4 men −1 efter, så det blir ett knyck.'),
           ('Delarna möts inte där x = 4.', 'Båda delarna ger höjden 1 m där x = 4.'),
           ('Det går inte att avgöra utan en figur.', 'Det räcker att jämföra värdena och derivatorna från formlerna.')])

    # ============================================================ nivå 3
    # C1: a och b så att f blir deriverbar
    assert 2 * 2 + (-1) == 3 and 4 + (-1) * 2 == 3 * 2 + (-4)
    ordnad(K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+ax\) för \(x\le2\) och \(f(x)=3x+b\) för \(x>2\).')
             + p(r'Bestäm \(a\) och \(b\) så att \(f\) blir deriverbar i \(x=2\).'),
             [li(r'Lika lutning: \(\frac{d}{dx}(x^2+ax)=2x+a\) ska vara 3 när \(x=2\)', al(r'4+a=3', r'a=-1')),
              li(r'Lika värde: \(2^2+a\cdot2=3\cdot2+b\)', al(r'4-2=6+b', r'b=-4'))],
             r'\(a=-1\) och \(b=-4\)', 'Ett villkor för lutningen och ett för värdet. Bestäm a först.', None,
             formaga=('problemlösning', 'procedur')),
           -1, -4, ['a', 'b'])

    # C2: x³ och x² i origo
    ratt22 = r'Ja, \(f' + D + r'(0)=0\).'
    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\) för \(x<0\) och \(f(x)=x^2\) för \(x\ge0\).')
      + p(r'Är \(f\) deriverbar i \(x=0\)?'),
      [li(r'Kontinuitet: \(0^3=0\) och \(0^2=0\)', p('Delarna möts i origo.')),
       li(r'Lutningar: \(\frac{d}{dx}x^3=3x^2\) och \(\frac{d}{dx}x^2=2x\)', al(r'3\cdot0^2=0', r'2\cdot0=0')),
       li('Samma lutning från båda hållen', p(r'Grafen har en horisontell tangent i origo, \(f' + D + r'(0)=0\).'))],
      ratt22, 'Jämför värdena och derivatorna från båda delarna när x = 0.', ratt22, formaga=('begrepp', 'resonemang'),
      alt=[(ratt22, None),
           ('Nej, eftersom funktionen byter formel där x = 0.', 'Formelbytet gör inget hörn, eftersom både värdena och lutningarna är lika.'),
           (r'Ja, \(f' + D + r'(0)=1\).', r'Båda derivatorna är 0 när \(x=0\).'),
           ('Nej, grafen gör ett hopp i origo.', 'Båda delarna ger värdet 0, så grafen hänger ihop.')])

    # C3: grafen till f', bestäm f(5)
    P23 = Plot(0, 6.4, 0, 4, W=360, H=240).axlar(xt=range(0, 7), yt=range(0, 5), xlabel='x', ylabel='y')
    P23.kurva(lambda x: 1, 0, 2).kurva(lambda x: 3, 2, 6.4).text(4.6, 3.5, "y = f′(x)", BLA, 14)
    ring(P23, 2, 1, False)
    ring(P23, 2, 3, False)
    svg23 = P23.svg('Grafen till derivatan: värdet 1 när x är mindre än 2 och värdet 3 när x är större än 2')
    assert 4 + 3 * (5 - 2) == 13
    K(FG, 3, p(r'Figuren visar grafen till \(f' + D + r'\) för en kontinuerlig funktion \(f\). Det gäller att \(f(2)=4\).') + svg23
      + p(r'Bestäm \(f(5)\).'),
      [li(r'För \(x>2\) är \(f' + D + r'(x)=3\)', p(r'Grafen till \(f\) är där en rät linje med lutningen 3.')),
       li(r'Från \(x=2\) till \(x=5\): \(\Delta y=k\cdot\Delta x\)', al(r'\Delta y=3\cdot(5-2)=9', r'f(5)=4+9=13'))],
      r'\(f(5)=13\)', 'f′ är lutningen hos f. Hur mycket ökar f när x går från 2 till 5?', 13,
      formaga=('problemlösning', 'begrepp'))

    # C4: kulbana
    assert abs(0.1 * 25 - (5 - 2.5)) < 1e-12 and abs(0.2 * 5 - 1) < 1e-12
    K(FG, 3, p(r'En kulbana har profilen \(h(x)=0{,}1x^2\) för \(0\le x\le5\) och \(h(x)=x+d\) för \(x>5\), där \(x\) och \(h\) '
               'är i decimeter.') + p(r'Bestäm \(d\) så att banan hänger ihop. Har banan då ett knyck där \(x=5\)?'),
      [li(r'Samma höjd där \(x=5\): \(0{,}1\cdot5^2=5+d\)', al(r'2{,}5=5+d', r'd=-2{,}5')),
       li(r'Lutningar: \(\frac{d}{dx}(0{,}1x^2)=0{,}2x\) och \(\frac{d}{dx}(x+d)=1\)', al(r'0{,}2\cdot5=1', r'1')),
       li('Samma lutning', p('Banan har inget knyck. Linjen är tangent till parabeln där x = 5.'))],
      r'\(d=-2{,}5\). Banan har inget knyck.', 'Sätt höjderna lika där x = 5. Jämför sedan lutningarna.', -2.5,
      kg='Svara med värdet på d.', formaga=('modellering', 'problemlösning'))

    # C5: |x² − 4x| (bara 1c)
    O_kort_mangd = K(FD, 3, p(r'För vilka \(x\) är funktionen \(f(x)=|x^2-4x|\) inte deriverbar?'),
                     [li(r'Nollställen till \(x^2-4x=x(x-4)\)', mt(r'x=0\quad\text{eller}\quad x=4')),
                      li('Absolutbeloppet viker upp grafen där uttrycket byter tecken',
                         p(r'Parabeln har lutningen \(2x-4\), som är \(-4\) och \(4\) i nollställena, inte 0. Därför blir det hörn.')),
                      li('Mellan nollställena är grafen en jämn båge', p(r'Toppen där \(x=2\) är jämn, \(f' + D + r'(2)=0\).'))],
                     r'\(x=0\) och \(x=4\)', 'Var byter uttrycket innanför absolutbeloppet tecken? Har parabeln lutningen 0 där?',
                     [0, 4], mangd='x', kurs=['1c'], formaga=('begrepp', 'problemlösning'))
    assert O_kort_mangd['kurs'] == ['1c']

    # C6: deriverbar ⇒ kontinuerlig
    ratt26 = 'En funktion som är deriverbar i en punkt är också kontinuerlig där.'
    K(FD, 3, p('Vilket påstående är sant?'),
      [li(r'Deriverbar i \(x=a\) betyder att grafen har en tangent där', p('Då måste grafen hänga ihop i punkten.')),
       li('Det omvända gäller inte', p('En graf med ett hörn hänger ihop men saknar tangent i hörnet.'))],
      ratt26, 'Tänk på en graf med ett hörn och en graf med ett hopp.', ratt26, formaga=('begrepp', 'resonemang'),
      alt=[(ratt26, None),
           ('En funktion som är kontinuerlig i en punkt är också deriverbar där.', 'En graf med ett hörn hänger ihop men saknar tangent i hörnet.'),
           ('En funktion kan vara deriverbar i en punkt där grafen gör ett hopp.', 'Där grafen hoppar finns ingen tangent.'),
           (r'En funktion är inte deriverbar där \(f' + D + r'(x)=0\).', r'\(f' + D + r'(x)=0\) betyder en horisontell tangent, och då är funktionen deriverbar.')])
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 3, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['familj'][:14], q['svarstyp'], str(q['rättSvar'])[:40], q.get('svarEnhet'), q['kurs'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
