"""Påfyllnad Ma3c derivatans_definition (7 december 2026), omgång 7 i den löpande Ma3c-påfyllnaden.

Området hade 22 kort på nivå 1–2. Flera av dem var nästan likadana (”Använd derivatans definition för att bestämma
f'(a) när …”), och sammanhang, tabeller och resonemang om närmevärden saknades nästan helt. Här läggs 32
handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): differenskvoter ur grafer och tabeller,
centrala differenskvoter som i NP, gränsvärden som ska tolkas i sammanhang, felsökning i en elevlösning och
derivatans definition för polynom, 2/x och cirkelns area. Frågorna följer NP:s ”Bestäm … med hjälp av
derivatans definition”.

  Derivatans definition 16    Tolka differenskvoter och gränsvärden 16

Alla svar räknas om här. Logg: agent/MA3_DERIVATANS_DEFINITION_2026-12-07.md.

  python tools/bygg-ma3-derivatans-definition-2026-12-07.py [--skriv]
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
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, ROD, GRA, INK, tt, Plot  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivatans_definition 2026-12-07'
OMR = 'derivatans_definition'
K3 = ['1b', '1c']
FD, FT = 'Derivatans definition', 'Tolka differenskvoter och gränsvärden'
DEF = r"Derivatans definition: \(f'(a)=\lim\limits_{h\to0}\frac{f(a+h)-f(a)}{h}\)"
KVOT = r'Differenskvot: \(\frac{\Delta y}{\Delta x}=\frac{f(b)-f(a)}{b-a}\)'
CENT = r'Central differenskvot: \(\frac{f(a+h)-f(a-h)}{2h}\)'
UH = r'Svara med ett uttryck i \(h\).'


def graf(x0, x1, y0, y1, f, xt, yt, label, W=360, H_=280, pkt=(), linjer=(), texter=()):
    """Graf med axelsiffror ovanpå kurvan, linjer=((xa, ya, xb, yb, färg, streckning),) och texter i koordinater."""
    P = Plot(x0, x1, y0, y1, W=W, H=H_).axlar(xt=xt, yt=yt, siffror=False)
    for (xa, ya, xb, yb, col, dash) in linjer:
        P.streck(xa, ya, xb, yb, col, 2.2, dash)
    if f:
        P.kurva(f)
    ax = P.Y(0) if y0 <= 0 <= y1 else P.Y(y0)
    ay = P.X(0) if x0 <= 0 <= x1 else P.X(x0)
    for v in xt:
        if v != 0:
            P.ut.append(tt(P.X(v), ax + 18, H.tal(v), 13, halo=True))
    for v in yt:
        if v != 0:
            P.ut.append(tt(ay - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    for (x, y, e, dx, dy, *anc) in pkt:
        P.punkt(x, y, e, dx, dy, anchor=anc[0] if anc else 'start')
    for (x, y, s, col, anc) in texter:
        P.text(x, y, s, col, 14, anc, True)
    return P.svg(label)


def nara(a, b):
    return abs(a - b) < 1e-9


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 2, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    f1 = lambda x: x * x + 1
    assert (f1(3) - f1(1)) / (3 - 1) == 4
    fig1 = graf(0, 4, 0, 12, f1, range(1, 5), range(2, 13, 2),
                'Grafen till f(x) = x² + 1 med punkterna (1, 2) och (3, 10) markerade',
                pkt=((1, 2, '(1, 2)', 10, 4), (3, 10, '(3, 10)', -10, -4, 'end')))
    K(FT, 1, p(r'Figuren visar grafen till \(f(x)=x^2+1\).') + fig1
      + p(r'Beräkna differenskvoten för \(f\) mellan \(x=1\) och \(x=3\).'),
      [li(r'Funktionsvärdena: \(f(1)=1^2+1\) och \(f(3)=3^2+1\)', mt(r'f(1)=2\qquad f(3)=10')),
       li(KVOT, mt(r'\frac{f(3)-f(1)}{3-1}=\frac{10-2}{2}=4')),
       li('Differenskvoten är sekantens lutning', p('Linjen genom de två markerade punkterna stiger 4 enheter per steg i x-led.'))],
      'Differenskvoten är 4.', 'Dela ändringen i y-led med ändringen i x-led.', 4)

    assert nara((11.62 - 11) / 0.1, 6.2)
    K(FT, 1, p(r'För en funktion \(f\) gäller att \(f(3)=11\) och \(f(3{,}1)=11{,}62\).')
      + p(r'Beräkna differenskvoten \(\dfrac{f(3{,}1)-f(3)}{0{,}1}\).'),
      [li(r'Täljaren är ändringen i funktionsvärde: \(f(3{,}1)-f(3)\)', mt(r'11{,}62-11=0{,}62')),
       li(r'Dela med \(h=0{,}1\)', mt(r'\frac{0{,}62}{0{,}1}=6{,}2'))],
      r'Differenskvoten är \(6{,}2\).', 'Räkna ut täljaren först. Att dela med 0,1 är samma sak som att multiplicera med 10.', 6.2,
      mr=True)

    f3 = lambda x: 0.4 * x * x + 0.5
    fig3 = graf(-0.4, 4, -0.6, 6.4, f3, (), (),
                'Grafen till en funktion med punkterna P vid x = a och Q vid x = a + h, sekanten genom P och Q och tangenten i P',
                pkt=((1, f3(1), 'P', -6, -10, 'end'), (3, f3(3), 'Q', -8, -6, 'end')),
                linjer=((-0.2, f3(1) + 1.6 * -1.2, 4, f3(1) + 1.6 * 3, GRA, '6 5'),
                        (-0.3, f3(1) + 0.8 * -1.3, 4, f3(1) + 0.8 * 3, ORA, None)),
                texter=((1, -0.45, 'a', INK, 'middle'), (3, -0.45, 'a + h', INK, 'middle'),
                        (3.95, 5.6, 'sekant', GRA, 'end'), (3.95, 2.55, 'tangent', ORA, 'end')))
    rt = r'Tangentens lutning i \(P\)'
    K(FT, 1, p(r'Figuren visar grafen till \(f\), sekanten genom \(P\) och \(Q\) och tangenten i \(P\).') + fig3
      + p(r'Vad betyder gränsvärdet \(\displaystyle\lim_{h\to0}\frac{f(a+h)-f(a)}{h}\) i figuren?'),
      [li(r'Kvoten \(\frac{f(a+h)-f(a)}{h}\) är sekantens lutning', p(r'Täljaren är höjdskillnaden mellan \(P\) och \(Q\), nämnaren är avståndet \(h\) i x-led.')),
       li(r'När \(h\to0\) glider \(Q\) mot \(P\)', p(r"Sekanten vrider sig och närmar sig tangenten i \(P\). Gränsvärdet är tangentens lutning, som är derivatan \(f'(a)\)."))],
      rt, 'Vad händer med punkten Q och med sekanten när h blir mycket litet?', rt, formaga=('begrepp',),
      alt=[(r'Sekantens lutning', r'Det är kvoten före gränsövergången. När \(h\to0\) blir sekanten en tangent.'),
           (rt, None),
           (r'Avståndet mellan \(P\) och \(Q\)', r'Täljaren är bara höjdskillnaden, och kvoten är en lutning, inte ett avstånd.'),
           (r'Funktionsvärdet i \(Q\)', r'Funktionsvärdet i \(Q\) är \(f(a+h)\), och det står bara i täljaren.')])

    assert (4 - 2 * (1 + 0.5)) - (4 - 2 * 1) == -2 * 0.5
    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=4-2x\).') + p(r"Bestäm \(f'(1)\) med hjälp av derivatans definition."),
      [li(DEF, p(r'Här är \(a=1\).')),
       li(r'Sätt in \(1+h\) och \(1\) i \(f(x)=4-2x\)', al(r'f(1+h)=4-2(1+h)=2-2h', r'f(1)=4-2=2')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(1)=\lim_{h\to0}\frac{2-2h-2}{h}=\lim_{h\to0}\frac{-2h}{h}=-2"))],
      r"\(f'(1)=-2\)", 'Ersätt x med 1 + h i 4 − 2x och dra sedan bort f(1).', -2)

    q5 = K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\).') + p(r'Skriv \(f(2+h)\) utan parenteser.'),
           [li(r'Ersätt \(x\) med \(2+h\)', mt(r'f(2+h)=(2+h)^2')),
            li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r'(2+h)^2=4+4h+h^2'))],
           r'\(f(2+h)=4+4h+h^2\)', 'Hela 2 + h ska kvadreras. Använd kvadreringsregeln.', '4+4h+h^2')
    PF.uttryck(q5, '4+4h+h^2', UH)

    assert (6 + 3 * 1e-9) - 6 < 1e-8
    K(FT, 1, p(r'Bestäm gränsvärdet \(\displaystyle\lim_{h\to0}\,(6+3h)\).'),
      [li(r'Termen \(3h\) går mot noll när \(h\to0\)', mt(r'h=0{,}1:\ 6{,}3\qquad h=0{,}01:\ 6{,}03\qquad h=0{,}001:\ 6{,}003')),
       li('Uttrycket närmar sig 6', mt(r'\lim_{h\to0}\,(6+3h)=6'))],
      'Gränsvärdet är 6.', 'Pröva med h = 0,1 och h = 0,01. Vilket tal närmar sig uttrycket?', 6, formaga=('begrepp',))

    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+4\).') + p(r"Bestäm \(f'(0)\) med hjälp av derivatans definition."),
      [li(DEF, p(r'Här är \(a=0\), så \(f(a+h)=f(h)\).')),
       li(r'Sätt in: \(f(h)=h^2+4\) och \(f(0)=4\)', mt(r'\frac{f(h)-f(0)}{h}=\frac{h^2+4-4}{h}=\frac{h^2}{h}=h')),
       li(r'Låt \(h\to0\)', mt(r"f'(0)=\lim_{h\to0}h=0")),
       li('Grafen har sin lägsta punkt i x = 0', p('Tangenten i botten av parabeln är parallell med x-axeln och har lutningen 0.'))],
      r"\(f'(0)=0\)", 'Med a = 0 blir f(a + h) bara f(h).', 0)

    assert (20 + 3 * (5 + 0.1)) - (20 + 3 * 5) - 3 * 0.1 < 1e-12
    K(FD, 1, p(r'Temperaturen i en ugn är \(T(t)=20+3t\) grader Celsius \(t\) minuter efter att den har slagits på.')
      + p(r"Bestäm \(T'(5)\) med hjälp av derivatans definition."),
      [li(r"Derivatans definition: \(T'(5)=\lim\limits_{h\to0}\frac{T(5+h)-T(5)}{h}\)", al(r'T(5+h)=20+3(5+h)=35+3h', r'T(5)=20+15=35')),
       li(r'Förkorta med \(h\)', mt(r"T'(5)=\lim_{h\to0}\frac{35+3h-35}{h}=\lim_{h\to0}3=3")),
       li(r"Vad \(T'(5)=3\) betyder", p('Efter 5 minuter stiger temperaturen med 3 grader per minut.'))],
      r"\(T'(5)=3\)", 'Räkna ut T(5 + h) och T(5) och dra dem från varandra.', 3, formaga=('procedur', 'modellering'))

    r10 = r'\(6h+h^2\)'
    K(FD, 1, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\).') + p(r'Vilket uttryck är \(f(3+h)-f(3)\)?'),
      [li(r'Kvadreringsregeln: \((3+h)^2=9+6h+h^2\)', mt(r'f(3+h)=9+6h+h^2')),
       li(r'Dra bort \(f(3)=9\)', mt(r'f(3+h)-f(3)=9+6h+h^2-9=6h+h^2'))],
      r10, 'Utveckla (3 + h)² med kvadreringsregeln och dra sedan bort 9.', r10,
      alt=[(r'\(h^2\)', r'\((3+h)^2\) är inte \(9+h^2\). Mittentermen \(6h\) saknas.'), (r10, None),
           (r'\(6+h\)', r'Det är differenskvoten, uttrycket efter division med \(h\).'),
           (r'\(9+6h+h^2\)', r'Det är \(f(3+h)\). Värdet \(f(3)=9\) ska dras bort.')])

    r11 = r'\(h=0{,}01\)'
    K(FT, 1, p(r"Differenskvoten \(\dfrac{f(2+h)-f(2)}{h}\) ska användas för att uppskatta \(f'(2)\).")
      + p(r'Vilket värde på \(h\) ger troligen bäst uppskattning?'),
      [li(r"\(f'(2)\) är gränsvärdet när \(h\to0\)", p('Ju mindre h är, desto närmare P ligger Q, och sekanten blir nästan tangenten.')),
       li(r'\(h\) får inte vara noll', p(r'Med \(h=0\) blir nämnaren noll, och kvoten går inte att räkna ut. Det minsta tillåtna värdet bland alternativen är 0,01.'))],
      r11, 'Derivatan är ett gränsvärde när h går mot noll. Får h vara exakt noll?', r11, formaga=('begrepp',),
      alt=[(r'\(h=1\)', 'Ett stort h ger en sekant som kan ligga långt från tangenten.'),
           (r'\(h=0{,}5\)', r'Bättre än \(h=1\), men ett mindre \(h\) ger en sekant som ligger närmare tangenten.'),
           (r11, None),
           (r'\(h=0\)', 'Då blir nämnaren noll, och det går inte att dividera med noll.')])

    r12 = 'Efter 2 timmar ökar antalet bakterier med 300 per timme.'
    K(FT, 1, p(r'Antalet bakterier i en odling är \(N(t)\) efter \(t\) timmar. Det gäller att')
      + mt(r'\lim_{h\to0}\frac{N(2+h)-N(2)}{h}=300')
      + p('Vad betyder det?'),
      [li(r"Gränsvärdet är derivatan \(N'(2)\)", mt(r"N'(2)=300")),
       li('Derivatan är en förändringshastighet', p('Enheten är bakterier per timme. Vid tiden 2 timmar ökar antalet med 300 bakterier per timme.'))],
      r12, 'Gränsvärdet är N′(2). Vilken enhet har en derivata när N är ett antal och t är en tid i timmar?', r12,
      formaga=('begrepp', 'modellering'),
      alt=[('Efter 2 timmar finns det 300 bakterier.', 'Antalet efter 2 timmar är N(2). Gränsvärdet är en förändringshastighet.'),
           ('Under de två första timmarna ökade antalet med 300 bakterier.', 'Det vore N(2) − N(0), en ändring under två timmar.'),
           (r12, None),
           ('Antalet ökar med 300 bakterier varannan timme.', 'Talet 2 är tidpunkten, inte ett tidsintervall.')])

    assert (160 - 152) / (11 - 9) == 4
    K(FT, 1, p('Temperaturen i en ugn mäts med jämna mellanrum.')
      + O.tabell(['Tid (min)', '8', '9', '10', '11', '12'], [['Temperatur (°C)', '147', '152', '157', '160', '163']])
      + p(r'Uppskatta hur många grader per minut temperaturen ökar med vid \(t=10\) min med hjälp av en central differenskvot.'),
      [li(CENT, p(r'Med \(a=10\) och \(h=1\) används mätvärdena vid 9 och 11 minuter.')),
       li('Mätvärdena vid 9 och 11 minuter', mt(r'\frac{T(11)-T(9)}{2}=\frac{160-152}{2}=4'))],
      'Temperaturen ökar med 4 grader per minut.', 'Använd värdena en minut före och en minut efter t = 10.', 4,
      formaga=('procedur', 'modellering'))

    # ================================================================== nivå 2
    assert ((3.001) ** 2 - 4 * 3.001 - (9 - 12)) / 0.001 - 2 < 0.01
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-4x\).') + p(r"Bestäm \(f'(3)\) med hjälp av derivatans definition."),
      [li(DEF, p(r'Här är \(a=3\).')),
       li(r'Räkna ut \(f(3+h)\) och \(f(3)\)', al(r'f(3+h)=(3+h)^2-4(3+h)=9+6h+h^2-12-4h=-3+2h+h^2', r'f(3)=9-12=-3')),
       li(r'Förkorta med \(h\)', mt(r'\frac{f(3+h)-f(3)}{h}=\frac{2h+h^2}{h}=2+h')),
       li(r'Låt \(h\to0\)', mt(r"f'(3)=\lim_{h\to0}(2+h)=2"))],
      r"\(f'(3)=2\)", 'Var noga med tecknen när du sätter in 3 + h i −4x.', 2)

    assert nara((3 * (-1 + 1e-6) ** 2 - 3) / 1e-6, -6 + 3e-6)
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=3x^2\).') + p(r"Bestäm \(f'(-1)\) med hjälp av derivatans definition."),
      [li(DEF, p(r'Här är \(a=-1\), så \(a+h=-1+h\).')),
       li(r'Kvadreringsregeln: \((-1+h)^2=1-2h+h^2\)', al(r'f(-1+h)=3(1-2h+h^2)=3-6h+3h^2', r'f(-1)=3\cdot(-1)^2=3')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(-1)=\lim_{h\to0}\frac{-6h+3h^2}{h}=\lim_{h\to0}(-6+3h)=-6"))],
      r"\(f'(-1)=-6\)", 'Skriv −1 + h inom parentes när du kvadrerar.', -6)

    r14 = r'Hon har glömt att dividera med \(h\).'
    K(FT, 2, p(r"Linnea ska bestämma \(f'(2)\) för \(f(x)=x^2\) med derivatans definition. Hon skriver")
      + mt(r"f'(2)=\lim_{h\to0}\big((2+h)^2-4\big)=\lim_{h\to0}\,(4h+h^2)=0")
      + p('Vad har hon gjort för fel?'),
      [li(DEF, p(r'Differensen \(f(2+h)-f(2)\) ska delas med \(h\) innan gränsvärdet bestäms.')),
       li(r'Rätt lösning: dela \(4h+h^2\) med \(h\)', mt(r"f'(2)=\lim_{h\to0}\frac{4h+h^2}{h}=\lim_{h\to0}(4+h)=4")),
       li('Parabeln stiger vid x = 2', p(r'Parabeln \(y=x^2\) stiger vid \(x=2\), så derivatan kan inte vara 0.'))],
      r14, 'Jämför Linneas uttryck med derivatans definition. Saknas något?', r14, formaga=('resonemang', 'procedur'),
      alt=[(r'\((2+h)^2\) ska vara \(4+h^2\).', r'\((2+h)^2=4+4h+h^2\), så det steget har hon gjort rätt.'),
           (r'Hon skulle ha satt in \(h=2\).', r'\(h\) ska gå mot noll. Talet 2 är punkten \(a\).'),
           (r14, None),
           (r"Inget, \(f'(2)=0\) stämmer.", r'Grafen till \(x^2\) stiger vid \(x=2\), så derivatan kan inte vara 0.')])

    assert ((2.001) ** 2 + 2 * 2.001 - 8) / 0.001 - 6 < 0.01
    K(FD, 2, p(r'En ballong blåses upp. Volymen är \(V(t)=t^2+2t\) dm³ efter \(t\) sekunder.')
      + p(r"Bestäm \(V'(2)\) med hjälp av derivatans definition."),
      [li(r"Derivatans definition: \(V'(2)=\lim\limits_{h\to0}\frac{V(2+h)-V(2)}{h}\)",
          al(r'V(2+h)=(2+h)^2+2(2+h)=4+4h+h^2+4+2h=8+6h+h^2', r'V(2)=4+4=8')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"V'(2)=\lim_{h\to0}\frac{6h+h^2}{h}=\lim_{h\to0}(6+h)=6")),
       li(r"Vad \(V'(2)=6\) betyder", p('Efter 2 sekunder ökar volymen med 6 dm³ per sekund.'))],
      r"\(V'(2)=6\)", 'Räkna ut V(2 + h) term för term och dra bort V(2).', 6, formaga=('procedur', 'modellering'))

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=5-x^2\).') + p(r"Bestäm \(f'(2)\) med hjälp av derivatans definition."),
      [li(DEF, p(r'Här är \(a=2\).')),
       li(r'Minustecknet gäller hela \((2+h)^2\)', al(r'f(2+h)=5-(4+4h+h^2)=1-4h-h^2', r'f(2)=5-4=1')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(2)=\lim_{h\to0}\frac{-4h-h^2}{h}=\lim_{h\to0}(-4-h)=-4"))],
      r"\(f'(2)=-4\)", 'Sätt parentes runt (2 + h)² innan du drar det från 5.', -4)

    assert nara((4.1 ** 2 - 3.9 ** 2) / 0.2, 8)
    K(FT, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\).')
      + p(r'Beräkna den centrala differenskvoten \(\dfrac{f(4{,}1)-f(3{,}9)}{0{,}2}\).'),
      [li(CENT, p(r'Här är \(a=4\) och \(h=0{,}1\), så \(2h=0{,}2\).')),
       li(r'Kvadrera \(4{,}1\) och \(3{,}9\)', mt(r'f(4{,}1)=16{,}81\qquad f(3{,}9)=15{,}21')),
       li(r'Dela skillnaden med \(0{,}2\)', mt(r'\frac{16{,}81-15{,}21}{0{,}2}=\frac{1{,}6}{0{,}2}=8'))],
      'Differenskvoten är 8.', 'Räkna ut 4,1² och 3,9² först.', 8, mr=True)

    q20 = K(FT, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+3\).')
            + p(r'Förenkla differenskvoten \(\dfrac{f(1+h)-f(1)}{h}\) så långt som möjligt.'),
            [li(r'Sätt in: \(f(1+h)=(1+h)^2+3\) och \(f(1)=4\)', mt(r'f(1+h)=1+2h+h^2+3=4+2h+h^2')),
             li(r'Dra bort \(f(1)\) och förkorta med \(h\)', mt(r'\frac{4+2h+h^2-4}{h}=\frac{2h+h^2}{h}=2+h'))],
            r'\(2+h\)', 'Utveckla (1 + h)² och se vad som tar ut varandra.', '2+h')
    PF.uttryck(q20, '2+h', UH)

    K_ = lambda x: 0.5 * x * x + 10 * x
    assert abs((K_(10.000001) - K_(10)) / 0.000001 - 20) < 1e-3
    K(FD, 2, p(r'Kostnaden för att tillverka \(x\) stolar är \(K(x)=0{,}5x^2+10x\) kronor.')
      + p(r"Bestäm \(K'(10)\) med hjälp av derivatans definition."),
      [li(r"Derivatans definition: \(K'(10)=\lim\limits_{h\to0}\frac{K(10+h)-K(10)}{h}\)",
          al(r'K(10+h)=0{,}5(100+20h+h^2)+100+10h=150+20h+0{,}5h^2', r'K(10)=50+100=150')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"K'(10)=\lim_{h\to0}\frac{20h+0{,}5h^2}{h}=\lim_{h\to0}(20+0{,}5h)=20")),
       li(r"Vad \(K'(10)=20\) betyder", p('Vid 10 stolar ökar kostnaden med 20 kr per extra stol.'))],
      r"\(K'(10)=20\)", 'Börja med K(10 + h). Multiplicera in 0,5 i hela parentesen.', 20, formaga=('procedur', 'modellering'))

    K(FT, 2, p(r'För en funktion \(f\) gäller att')
      + mt(r'\frac{f(2+h)-f(2)}{h}=12+6h+h^2\qquad(h\ne0)')
      + p(r"Bestäm \(f'(2)\)."),
      [li(DEF, p('Derivatan är det värde som differenskvoten närmar sig när h går mot noll.')),
       li(r'Termerna med \(h\) försvinner', mt(r"f'(2)=\lim_{h\to0}(12+6h+h^2)=12"))],
      r"\(f'(2)=12\)", 'Vad händer med 6h och h² när h blir mycket litet?', 12, formaga=('begrepp',))

    f23 = lambda x: 0.5 * x * x
    assert f23(2) == 2 and 2 * 1 - 2 == 0 and 2 * 3 - 2 == 4
    fig23 = graf(-1, 4, -3, 8, f23, range(-1, 5), range(-2, 9, 2),
                 'Grafen till f och tangenten i punkten (2, 2). Tangenten går genom (1, 0) och (3, 4).',
                 pkt=((2, 2, 'P', -8, -8, 'end'),),
                 linjer=((-0.5, -3, 4, 6, ORA, None),),
                 texter=((3.97, 3.2, 'tangent', ORA, 'end'), (3.2, 7.2, 'y = f(x)', BLA, 'end')))
    K(FT, 2, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=2\).') + fig23
      + p(r'Bestäm \(\displaystyle\lim_{h\to0}\frac{f(2+h)-f(2)}{h}\).'),
      [li(r"Gränsvärdet är \(f'(2)\), tangentens lutning i \(P\)", p('Lutningen kan läsas av på tangenten.')),
       li(r'Läs av två punkter på tangenten: \((1,\,0)\) och \((3,\,4)\)', mt(r'k=\frac{4-0}{3-1}=2'))],
      'Gränsvärdet är 2.', 'Gränsvärdet är derivatan i x = 2. Vilken linje har den lutningen?', 2, formaga=('begrepp', 'procedur'))

    assert 2 * 5 == 10
    K(FT, 2, p(r'För funktionen \(f(x)=x^2\) gäller att')
      + mt(r'\frac{f(a+h)-f(a)}{h}=2a+h')
      + p(r"För vilket värde på \(a\) är \(f'(a)=10\)?"),
      [li(r'Låt \(h\to0\)', mt(r"f'(a)=\lim_{h\to0}(2a+h)=2a")),
       li(r"Sätt \(f'(a)=10\)", mt(r'2a=10\quad\Rightarrow\quad a=5'))],
      r'\(a=5\)', 'Bestäm först f′(a) genom att låta h gå mot noll.', 5, formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    f26 = lambda x: x * x
    assert nara((f26(1.5) - f26(1)) / 0.5, 2.5)
    fig26 = graf(-0.5, 2.5, -1.5, 5, f26, range(1, 3), range(1, 5),
                 'Grafen till f(x) = x² med punkterna P(1, 1) och Q(1,5; 2,25), sekanten genom P och Q och tangenten i P',
                 pkt=((1, 1, 'P', 10, 14), (1.5, 2.25, 'Q', -8, -6, 'end')),
                 linjer=((0.1, 1 - 0.9 * 2.5, 2.3, 1 + 1.3 * 2.5, GRA, '6 5'), (0.1, 1 - 0.9 * 2, 2.5, 1 + 1.5 * 2, ORA, None)),
                 texter=((2.35, 4.75, 'sekant', GRA, 'end'), (2.45, 1.6, 'tangent', ORA, 'end')))
    r26 = 'Större'
    K(FT, 3, p(r"För funktionen \(f(x)=x^2\) ska \(f'(1)\) uppskattas med differenskvoten \(\dfrac{f(1+h)-f(1)}{h}\), där \(h=0{,}5\).")
      + p(r"Blir uppskattningen större eller mindre än \(f'(1)\)?"),
      [li(r'Differenskvoten med \(h=0{,}5\)', mt(r'\frac{f(1{,}5)-f(1)}{0{,}5}=\frac{2{,}25-1}{0{,}5}=2{,}5')),
       li(r"\(f'(1)\) med derivatans definition", mt(r"\frac{(1+h)^2-1}{h}=\frac{2h+h^2}{h}=2+h\ \to\ 2")),
       li('Sekanten är brantare än tangenten', p(r'Grafen blir brantare åt höger, så sekanten från \(P\) till \(Q\) lutar mer än tangenten i \(P\): \(2{,}5\gt2\).'), fig26)],
      r"Uppskattningen \(2{,}5\) är större än \(f'(1)=2\).",
      'Rita grafen och jämför sekanten från P till Q med tangenten i P.', r26, formaga=('resonemang', 'begrepp'),
      alt=[('Mindre', r"Differenskvoten blir \(2{,}5\) och \(f'(1)=2\). Grafen blir brantare åt höger."),
           (r26, None),
           ('Lika stor', r'Det gäller bara när grafen är en rät linje. Här är differenskvoten \(2+h\), som är större än 2 för \(h=0{,}5\).'),
           ('Det går inte att avgöra', r'Räkna ut båda värdena: \(2{,}5\) och 2.')])

    q27 = K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-6x\).') + p(r"Bestäm \(f'(x)\) med hjälp av derivatans definition."),
            [li(r"Derivatans definition: \(f'(x)=\lim\limits_{h\to0}\frac{f(x+h)-f(x)}{h}\)",
                mt(r'f(x+h)=(x+h)^2-6(x+h)=x^2+2xh+h^2-6x-6h')),
             li(r'Dra bort \(f(x)=x^2-6x\)', mt(r'f(x+h)-f(x)=2xh+h^2-6h')),
             li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(x)=\lim_{h\to0}(2x+h-6)=2x-6"))],
            r"\(f'(x)=2x-6\)", 'Räkna med x + h i stället för ett tal. Vilka termer tar ut varandra?', '2x-6')
    PF.uttryck(q27, '2x-6', r'Svara med ett uttryck i \(x\).')

    g28 = lambda x: x ** 3 - x
    assert g28(2) == 6 and abs((g28(2.000001) - 6) / 0.000001 - 11) < 1e-4
    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3-x\).') + p(r"Bestäm \(f'(2)\) med hjälp av derivatans definition."),
      [li(r'Kubregeln: \((a+b)^3=a^3+3a^2b+3ab^2+b^3\)', mt(r'(2+h)^3=8+12h+6h^2+h^3')),
       li(r'Räkna ut \(f(2+h)\) och \(f(2)\)', al(r'f(2+h)=8+12h+6h^2+h^3-2-h=6+11h+6h^2+h^3', r'f(2)=8-2=6')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(2)=\lim_{h\to0}\frac{11h+6h^2+h^3}{h}=\lim_{h\to0}(11+6h+h^2)=11"))],
      r"\(f'(2)=11\)", 'Skriv (2 + h)³ som (2 + h)(2 + h)² och multiplicera ut.', 11)

    assert nara(math.pi * 6, 6 * math.pi)
    K(FD, 3, p(r'Arean av en cirkel med radien \(r\) cm är \(A(r)=\pi r^2\) cm².')
      + p(r"Bestäm \(A'(3)\) med hjälp av derivatans definition. Vad betyder svaret?"),
      [li(r"Derivatans definition: \(A'(3)=\lim\limits_{h\to0}\frac{A(3+h)-A(3)}{h}\)",
          al(r'A(3+h)=\pi(3+h)^2=\pi(9+6h+h^2)', r'A(3)=9\pi')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"A'(3)=\lim_{h\to0}\frac{\pi(6h+h^2)}{h}=\lim_{h\to0}\pi(6+h)=6\pi")),
       li(r'\(6\pi\) är cirkelns omkrets när \(r=3\)', p(r'När radien är 3 cm växer arean med \(6\pi\approx18{,}85\) cm² per cm som radien ökar.'))],
      r"\(A'(3)=6\pi\approx18{,}85\)", 'Behåll π som en faktor genom hela räkningen.', 6 * math.pi, tol=0.005, mr=True,
      kg='Svara exakt eller med två decimaler.', formaga=('procedur', 'modellering'))

    assert 2 * 5 == 10
    K(FT, 3, p(r'För funktionen \(f\) gäller att \(f(x)=kx^2\), där \(k\) är en konstant, och')
      + mt(r'\lim_{h\to0}\frac{f(1+h)-f(1)}{h}=10')
      + p(r'Bestäm \(k\).'),
      [li(r"Gränsvärdet är \(f'(1)\)", mt(r'f(1+h)-f(1)=k(1+2h+h^2)-k=k(2h+h^2)')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(1)=\lim_{h\to0}k(2+h)=2k")),
       li(r"Sätt \(f'(1)=10\)", mt(r'2k=10\quad\Rightarrow\quad k=5'))],
      r'\(k=5\)', 'Behåll k som en bokstav och bestäm gränsvärdet uttryckt i k.', 5, formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    assert nara((2 / 1.000001 - 2) / 0.000001, -2 / 1.000001)
    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{2}{x}\).') + p(r"Bestäm \(f'(1)\) med hjälp av derivatans definition."),
      [li(DEF, mt(r'\frac{f(1+h)-f(1)}{h}=\frac{\frac{2}{1+h}-2}{h}')),
       li(r'Gemensam nämnare \(1+h\) i täljaren', mt(r'\frac{2}{1+h}-2=\frac{2-2(1+h)}{1+h}=\frac{-2h}{1+h}')),
       li(r'Dela med \(h\) och låt \(h\to0\)', mt(r"f'(1)=\lim_{h\to0}\frac{-2h}{h(1+h)}=\lim_{h\to0}\frac{-2}{1+h}=-2"))],
      r"\(f'(1)=-2\)", 'Skriv 2/(1 + h) − 2 som ett enda bråk innan du delar med h.', -2, formaga=('procedur', 'problemlösning'))

    q32 = K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\).') + p(r"Bestäm \(f'(x)\) med hjälp av derivatans definition."),
            [li(r'Kubregeln: \((x+h)^3=x^3+3x^2h+3xh^2+h^3\)', mt(r'f(x+h)-f(x)=3x^2h+3xh^2+h^3')),
             li(r'Förkorta med \(h\)', mt(r'\frac{f(x+h)-f(x)}{h}=3x^2+3xh+h^2')),
             li(r'Låt \(h\to0\)', mt(r"f'(x)=\lim_{h\to0}(3x^2+3xh+h^2)=3x^2"))],
            r"\(f'(x)=3x^2\)", 'Multiplicera ut (x + h)³ = (x + h)(x + h)². Vilka termer har ingen faktor h?', '3x^2',
            formaga=('procedur', 'problemlösning'))
    PF.uttryck(q32, '3x^2', r'Svara med ett uttryck i \(x\).')

    assert 2 * 2 + 3 == 7
    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+bx\), där \(b\) är en konstant. Tangenten till grafen i punkten där \(x=2\) har lutningen 7.')
      + p(r'Bestäm \(b\) med hjälp av derivatans definition.'),
      [li(r"Derivatans definition: \(f'(x)=\lim\limits_{h\to0}\frac{f(x+h)-f(x)}{h}\)",
          mt(r'f(x+h)-f(x)=(x+h)^2+b(x+h)-x^2-bx=2xh+h^2+bh')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(x)=\lim_{h\to0}(2x+h+b)=2x+b")),
       li(r"Tangentens lutning är \(f'(2)\)", mt(r"f'(2)=4+b=7\quad\Rightarrow\quad b=3"))],
      r'\(b=3\)', 'Bestäm f′(x) med b kvar som en bokstav. Tangentens lutning i x = 2 är f′(2).', 3,
      formaga=('problemlösning', 'procedur'))

    cen = (1.1 ** 3 - 0.9 ** 3) / 0.2
    assert nara(cen, 3.01) and nara(cen - 3, 0.01)
    K(FT, 4, p(r"För funktionen \(f(x)=x^3\) uppskattas \(f'(1)\) med den centrala differenskvoten \(\dfrac{f(1{,}1)-f(0{,}9)}{0{,}2}\).")
      + p(r"Bestäm \(f'(1)\) med hjälp av derivatans definition. Hur mycket skiljer sig uppskattningen från \(f'(1)\)?"),
      [li(CENT, mt(r'\frac{1{,}1^3-0{,}9^3}{0{,}2}=\frac{1{,}331-0{,}729}{0{,}2}=\frac{0{,}602}{0{,}2}=3{,}01')),
       li(r"\(f'(1)\) med derivatans definition", mt(r"\frac{(1+h)^3-1}{h}=\frac{3h+3h^2+h^3}{h}=3+3h+h^2\ \to\ 3")),
       li(r"Skillnaden mellan uppskattningen och \(f'(1)=3\)", mt(r'3{,}01-3=0{,}01'))],
      r'Uppskattningen \(3{,}01\) är \(0{,}01\) större än det exakta värdet 3.', 'Räkna först ut den centrala differenskvoten. Bestäm sedan f′(1) exakt.',
      0.01, mr=True, formaga=('procedur', 'resonemang'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
