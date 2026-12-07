"""Påfyllnad Ma2 andragradsfunktioner_tillampningar (7 december 2026).

Området hade 48 uppgifter men bara 9 på nivå 1 och 8 på nivå 2. Här läggs 29 handskrivna kort till med egna
sammanhang och representationer (formel, graf, tabell, figur, flerval):

  Rörelse- och höjdmodeller   13 kort    Optimering   9 kort    Olikheter och intervall   7 kort
  nivå 1: 10, nivå 2: 12, nivå 3: 7

Metoder enligt Ma2: symmetrilinjen mitt mellan nollställena (eller mellan två punkter med samma värde),
kvadratkomplettering och pq-formeln. Facit följer agent/FACITMALL.md (Ma2-undantaget: pq-formeln som normalmetod,
ingen grafisk huvudlösning). Alla svar räknas om här. Logg: agent/MA2_ANDRAGRAD_TILLAMP_2026-12-07.md.

  python tools/bygg-ma2-andragrad-tillamp-2026-12-07.py [--skriv]
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location('omg1', HERE / 'bygg-pafyllnad-exp-sinus-2026-12-07.py')
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import m, mt, al, p, li, Plot, BLA, ORA, ROD, GRA, INK  # noqa: E402

TILLAGD = 'ma2 andragrad tillämpningar 2026-12-07'
OMR = 'andragradsfunktioner_tillampningar'
K2 = ['2a', '2b', '2c']
FR, FO, FI = 'Rörelse- och höjdmodeller', 'Optimering', 'Olikheter och intervall'
PQ = r'pq-formeln: \(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
SYM = r'Symmetrilinjen ligger mitt emellan nollställena: \(x=\frac{x_1+x_2}{2}\)'


def pq(p_, q_):
    d = (p_ / 2) ** 2 - q_
    assert d >= 0
    return -p_ / 2 - math.sqrt(d), -p_ / 2 + math.sqrt(d)


def ordnad(q, a, b, etik, enhet=None, tol=0):
    q.update(svarstyp='flera_delar', rättSvar=[a, b], tolerans=[tol, tol], svarFormat=['numeriskt', 'numeriskt'],
             svarsstruktur='ordnad', svarEtiketter=list(etik), självrättning=[True, True])
    if enhet:
        q['svarEnhet'] = [enhet, enhet]
    return q


def tabell(huvud, rader):
    th = ''.join(f'<th scope="col" style="text-align:center">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="text-align:center;white-space:nowrap">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return f'<table class="data" style="width:100%;max-width:380px"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 2, K2, fam, tn, t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        U.append(q)
        return q

    # ============================================================ Rörelse- och höjdmodeller
    # R1 nivå 1: delfin
    h = lambda t: -5 * t * t + 10 * t
    assert h(0.5) == 3.75
    K(FR, 1, p(r'En delfin hoppar upp ur vattnet. Delfinens höjd över vattenytan är \(h(t)=-5t^2+10t\) meter, där \(t\) '
               'är tiden i sekunder efter att den lämnade vattnet.') + p('Hur högt över vattnet är delfinen efter 0,5 s?'),
      [li(r'Sätt in \(t=0{,}5\) i \(h(t)=-5t^2+10t\)', al(r'h(0{,}5)=-5\cdot0{,}5^2+10\cdot0{,}5', r'=-5\cdot0{,}25+5',
                                                         r'=-1{,}25+5=3{,}75'))],
      r'3,75 m över vattnet.', r'Sätt in 0,5 i stället för t. Räkna ut \(0{,}5^2\) först.', 3.75, enhet='m',
      formaga=('procedur',))

    # R2 nivå 1: fontänstråle, graf
    hs = lambda x: -0.5 * (x - 2) ** 2 + 3
    Pl = Plot(0, 5.6, 0, 4, W=380, H=260).axlar(xt=range(0, 6), yt=range(0, 5), xlabel='x (m)', ylabel='h (m)')
    Pl.kurva(hs, 0, 2 + math.sqrt(6)).text(3.9, 3.4, 'vattenstrålen', BLA, 14)
    svg2 = Pl.svg('Vattenstrålens höjd h meter som funktion av avståndet x meter från munstycket, med högsta punkten i (2, 3)')
    K(FR, 1, p('Figuren visar hur högt en vattenstråle från en fontän är på olika avstånd från munstycket.') + svg2
      + p('Hur långt från munstycket når strålen sin högsta punkt?'),
      [li(r'Läs av grafens högsta punkt: \((x,\ h)=(2,\ 3)\)', p('Toppen ligger mitt i strålens bana.')),
       li('Tolka koordinaterna', p('x-koordinaten är avståndet från munstycket och y-koordinaten är höjden.'))],
      '2 m från munstycket.', 'Leta upp toppen på kurvan. Vilket av talen i punkten är ett avstånd längs marken?', 2,
      enhet='m', formaga=('begrepp',))

    # R3 nivå 1: vad betyder h(1) = 5
    hb = lambda t: -5 * t * t + 8 * t + 2
    assert hb(1) == 5
    ratt3 = r'1 s efter kastet är bollen 5 m över marken.'
    K(FR, 1, p(r'En basketboll kastas snett uppåt. Bollens höjd är \(h(t)=-5t^2+8t+2\) meter efter \(t\) sekunder.')
      + p(r'Vad betyder \(h(1)=5\)?'),
      [li(r'\(h(t)\) är höjden i meter vid tiden \(t\) sekunder', p(r'I \(h(1)=5\) är \(t=1\) och höjden \(5\).')),
       li('Kontroll', mt(r'h(1)=-5+8+2=5'))],
      ratt3, 'Vilken storhet står inom parentesen och vilken är funktionsvärdet?', ratt3,
      formaga=('begrepp',),
      alt=[(ratt3, None),
           ('Efter 5 s är bollen 1 m över marken.', 'Talet inom parentesen är tiden, och funktionsvärdet är höjden.'),
           ('Bollen når som högst 5 m.', 'h(1) är höjden just efter 1 s, inte bollens högsta höjd.'),
           ('Bollen landar efter 1 s.', 'Bollen är 5 m upp i luften efter 1 s, så den har inte landat.')])

    # R4 nivå 1: tabell, symmetri
    hk = lambda t: -5 * t * t + 20 * t
    tab4 = tabell([r'\(t\) (s)', '0', '1', '2', '3', '4'], [[r'\(h\) (m)'] + [str(hk(t)) for t in range(5)]])
    assert [hk(t) for t in range(5)] == [0, 15, 20, 15, 0]
    K(FR, 1, p(r'En liten raket skjuts rakt upp. Tabellen visar raketens höjd \(h\) meter efter \(t\) sekunder. Höjden '
               'kan beskrivas med en andragradsfunktion.') + tab4 + p('Efter hur många sekunder är raketen som högst?'),
      [li('Leta efter lika höjder i tabellen', p(r'\(h(1)=h(3)=15\) och \(h(0)=h(4)=0\).')),
       li(r'En andragradsfunktion är symmetrisk: toppen ligger mitt emellan, \(t=\frac{1+3}{2}\)', mt('t=2'))],
      'Efter 2 s.', 'Titta på höjderna. Vilka tidpunkter har samma höjd, och vad ligger mitt emellan dem?', 2,
      enhet='s', formaga=('begrepp',))

    # R5 nivå 2: kula på ramp
    s = lambda t: 6 * t - t * t
    assert s(3) == 9
    K(FR, 2, p(r'En kula rullar uppför en ramp och sedan tillbaka. Sträckan uppför rampen är \(s(t)=6t-t^2\) meter efter '
               r'\(t\) sekunder.') + p('Hur långt upp på rampen kommer kulan?'),
      [li(r'Nollställen: bryt ut \(t\)', al('6t-t^2=0', 't(6-t)=0', r't_1=0,\quad t_2=6')),
       li(r'Symmetrilinjen ligger mitt emellan nollställena: \(t=\frac{t_1+t_2}{2}\)', mt(r't=\frac{0+6}{2}=3')),
       li('Sätt in i modellen', mt(r's(3)=6\cdot3-3^2=18-9=9'))],
      '9 m upp på rampen.', 'När är kulan tillbaka vid start? Den vänder mitt emellan start och återkomst.', 9,
      enhet='m', formaga=('procedur', 'modellering'))

    # R6 nivå 2: groda
    g = lambda x: x - 0.25 * x * x
    assert g(2) == 1
    K(FR, 2, p(r'En groda hoppar. Hoppets höjd är \(h(x)=x-0{,}25x^2\) decimeter, där \(x\) är avståndet i decimeter från '
               'där grodan hoppade.') + p('Hur högt hoppar grodan?'),
      [li(r'Nollställen: bryt ut \(x\)', al(r'x-0{,}25x^2=0', r'x(1-0{,}25x)=0', r'x_1=0,\quad x_2=4')),
       li(SYM, mt(r'x=\frac{0+4}{2}=2')),
       li('Högsta höjden', mt(r'h(2)=2-0{,}25\cdot4=2-1=1'))],
      '1 dm.', 'Var landar grodan? Den är som högst mitt emellan avstampet och landningen.', 1, enhet='dm',
      formaga=('procedur', 'modellering'))

    # R7 nivå 2: nyckel, samma höjd som startpunkten
    hn = lambda t: -5 * t * t + 10 * t + 1.2
    assert abs(hn(2) - 1.2) < 1e-12
    K(FR, 2, p(r'Elias kastar upp en nyckel till sin kompis på balkongen. Nyckelns höjd är \(h(t)=-5t^2+10t+1{,}2\) meter '
               r'efter \(t\) sekunder.') + p('Efter hur lång tid är nyckeln på samma höjd igen som när den kastades?'),
      [li(r'Höjden när den kastas: \(h(0)\)', mt(r'h(0)=1{,}2')),
       li(r'Lös \(h(t)=1{,}2\)', al(r'-5t^2+10t+1{,}2=1{,}2', r'-5t^2+10t=0', r't(-5t+10)=0', r't=0\quad\text{eller}\quad t=2')),
       li('Tolka lösningarna', p(r'\(t=0\) är när nyckeln kastas. Den andra lösningen är svaret.'))],
      'Efter 2 s.', 'Räkna först ut höjden när t = 0. När har nyckeln samma höjd igen?', 2, enhet='s',
      formaga=('modellering', 'procedur'))

    # R8 nivå 2: raket, tid i luften
    hr = lambda t: -4.9 * t * t + 34.3 * t  # 7 s (8 s krockade med 2.1094)
    assert abs(hr(7)) < 1e-9
    K(FR, 2, p(r'En modellraket skjuts upp från marken. Höjden är \(h(t)=-4{,}9t^2+34{,}3t\) meter efter \(t\) sekunder.')
      + p('Hur länge är raketen i luften?'),
      [li(r'Raketen landar när \(h(t)=0\): bryt ut \(t\)', al(r'-4{,}9t^2+34{,}3t=0', r't(-4{,}9t+34{,}3)=0')),
       li('Nollproduktmetoden', al(r't=0\quad\text{eller}\quad -4{,}9t+34{,}3=0', r't=\frac{34{,}3}{4{,}9}=7')),
       li('Tolka', p(r'\(t=0\) är uppskjutningen, så raketen landar efter 7 s.'))],
      '7 s.', 'Vilken höjd har raketen när den landar? Bryt ut t ur uttrycket.', 7, enhet='s', mr=True,
      formaga=('procedur', 'modellering'))

    # R8b nivå 2: vattenraket, högsta höjd
    hv = lambda t: -5 * t * t + 30 * t
    assert hv(3) == 45
    K(FR, 2, p(r'En vattenraket skjuts upp på skolgården. Höjden är \(h(t)=-5t^2+30t\) meter efter \(t\) sekunder.')
      + p('Hur högt kommer raketen?'),
      [li(r'Nollställen: \(h(t)=0\)', al('-5t^2+30t=0', '-5t(t-6)=0', r't_1=0,\quad t_2=6')),
       li(r'Symmetrilinjen ligger mitt emellan nollställena: \(t=\frac{t_1+t_2}{2}\)', mt(r't=\frac{0+6}{2}=3')),
       li('Högsta höjden', mt(r'h(3)=-5\cdot9+30\cdot3=-45+90=45'))],
      '45 m.', 'Raketen är som högst mitt emellan uppskjutning och landning. När landar den?', 45, enhet='m',
      formaga=('procedur', 'modellering'))

    # R9 nivå 2: simhopp, pq och negativ rot
    hd = lambda t: -5 * t * t + 5 * t + 10
    assert pq(-1, -2) == (-1, 2) and hd(2) == 0
    K(FR, 2, p(r'Mira hoppar från en tiometersvikt. Hennes höjd över vattnet är \(h(t)=-5t^2+5t+10\) meter efter '
               r'\(t\) sekunder.') + p('Efter hur lång tid når hon vattnet?'),
      [li(r'Hon når vattnet när \(h(t)=0\). Dela med \(-5\)', al('-5t^2+5t+10=0', 't^2-t-2=0')),
       li(PQ, al(r't=\frac12\pm\sqrt{\frac14+2}=\frac12\pm\sqrt{\frac94}=\frac12\pm\frac32', r't_1=-1,\quad t_2=2')),
       li('Tolka lösningarna', p(r'Tiden räknas från hoppet, så \(t=-1\) passar inte.'))],
      'Efter 2 s.', 'Sätt h(t) = 0 och dela med −5 så att du kan använda pq-formeln.', 2, enhet='s',
      formaga=('procedur', 'modellering'))

    # R11 nivå 3: två bollar på samma höjd
    a = lambda t: -5 * t * t + 20 * t
    b = lambda t: -5 * t * t + 15 * t + 10
    assert a(2) == b(2) == 20
    K(FR, 3, p(r'Ali kastar en boll från marken. Samtidigt kastar Sara en boll från en balkong. Efter \(t\) sekunder är '
               r'Alis boll \(a(t)=-5t^2+20t\) meter över marken och Saras boll \(b(t)=-5t^2+15t+10\) meter över marken.')
      + p('Efter hur lång tid är bollarna på samma höjd?'),
      [li(r'Samma höjd: \(a(t)=b(t)\)', mt(r'-5t^2+20t=-5t^2+15t+10')),
       li(r'Termen \(-5t^2\) finns i båda leden och tar ut varandra', al('20t=15t+10', '5t=10', 't=2')),
       li('Kontroll', al(r'a(2)=-20+40=20', r'b(2)=-20+30+10=20'))],
      'Efter 2 s (båda är då 20 m upp).', 'Sätt uttrycken lika. Vad händer med t²-termerna?', 2, enhet='s',
      formaga=('problemlösning', 'modellering'))

    # R12 nivå 3: bestäm b
    assert abs(-5 * 1.4 ** 2 + 14 * 1.4 - 9.8) < 1e-12  # b = 14 (b = 20 krockade med 2.1090)
    K(FR, 3, p(r'En boll sparkas rakt upp från marken. Höjden kan beskrivas med \(h(t)=-5t^2+bt\), där \(h\) är höjden i '
               r'meter och \(t\) tiden i sekunder. Bollen är som högst efter 1,4 s.') + p(r'Bestäm konstanten \(b\).'),
      [li(r'Nollställen: bryt ut \(t\)', al(r'-5t^2+bt=t(-5t+b)=0', r't_1=0,\quad t_2=\frac{b}{5}')),
       li(r'Symmetrilinjen ligger mitt emellan nollställena: \(t=\frac{t_1+t_2}{2}\)', mt(r'\frac{0+\frac{b}{5}}{2}=\frac{b}{10}')),
       li('Toppen ska ligga vid 1,4 s', al(r'\frac{b}{10}=1{,}4', 'b=14')),
       li('Kontroll', p(r'\(h(t)=-5t^2+14t\) har nollställena 0 och 2,8, och mitt emellan ligger \(t=1{,}4\).'))],
      m('b=14'), 'Uttryck nollställena med b. Var ligger toppen i förhållande till nollställena?', 14,
      formaga=('problemlösning', 'begrepp'))

    # I8 nivå 3 (höjdmodell): basketkorg, välj rätt rot
    x1, x2 = pq(-9, 10.5)
    assert abs(x2 - 7.6225) < 1e-3
    K(FR, 3, p(r'Ett basketskott följer \(h(x)=-0{,}1x^2+0{,}9x+2\), där \(h\) är höjden i meter och \(x\) är avståndet i meter '
               'från spelaren. Korgen sitter 3,05 m över golvet, och bollen går ner i korgen på väg nedåt.')
      + p('Hur långt från korgen står spelaren?'),
      [li(r'Bollen är i korgens höjd när \(h(x)=3{,}05\)', al(r'-0{,}1x^2+0{,}9x+2=3{,}05', r'-0{,}1x^2+0{,}9x-1{,}05=0',
                                                            r'x^2-9x+10{,}5=0')),
       li(PQ, al(r'x=4{,}5\pm\sqrt{20{,}25-10{,}5}=4{,}5\pm\sqrt{9{,}75}', r'x_1\approx1{,}38,\quad x_2\approx7{,}62')),
       li('Välj rätt lösning', p(r'Bollen är på väg uppåt vid \(x\approx1{,}38\) m och på väg nedåt vid \(x\approx7{,}62\) m. '
                                 'Toppen ligger vid x = 4,5 m, mitt emellan.'))],
      r'\(\approx7{,}6\) m.', 'Lös h(x) = 3,05. Du får två lösningar. Vilken av dem är bollen på väg nedåt?', 7.6, tol=0.05,
      enhet='m', mr=True, formaga=('modellering', 'problemlösning'))

    # ============================================================ Optimering
    # O1 nivå 1: graf över arean
    A = lambda x: x * (16 - x)  # omkrets 32 cm (24 cm och 36 cm² fanns redan i 2.1093)
    assert A(8) == 64 and all(A(x / 10) <= 64 for x in range(161))
    Pl = Plot(0, 18, 0, 72, W=380, H=270).axlar(xt=range(0, 17, 2), yt=range(0, 73, 8), xlabel='x (cm)', ylabel='A (cm²)')
    Pl.kurva(A, 0, 16).text(14.4, 66, 'A(x)', BLA, 14)
    svg_o1 = Pl.svg('Grafen till arean A i kvadratcentimeter som funktion av sidan x centimeter, med högsta punkten i (8, 64)')
    K(FO, 1, p(r'Grafen visar arean \(A(x)\) cm² för en rektangel med omkretsen 32 cm, där \(x\) cm är längden på den ena '
               'sidan.') + svg_o1 + p('Hur stor är den största möjliga arean?'),
      [li(r'Läs av grafens högsta punkt: \((x,\ A)=(8,\ 64)\)', p('Kurvan vänder där.')),
       li('Tolka', p(r'När sidan är 8 cm är arean 64 cm², och ingen annan sida ger större area. Rektangeln är då en kvadrat.'))],
      '64 cm².', 'Leta upp kurvans högsta punkt. Vilken koordinat är arean?', 64, enhet='cm²', formaga=('begrepp',))

    # O2 nivå 1: tabell över intäkt
    I = lambda pris: pris * (200 - 2 * pris)
    rad = [str(pris) for pris in range(30, 71, 10)]
    vals = [I(pris) for pris in range(30, 71, 10)]
    assert vals == [4200, 4800, 5000, 4800, 4200]
    tab2 = tabell(['Pris (kr)'] + rad, [['Intäkt (kr)'] + [f'{v:,}'.replace(',', ' ') for v in vals]])
    K(FO, 1, p('En klubb säljer biljetter till en loppis. Tabellen visar intäkten vid några olika biljettpriser. Intäkten '
               'kan beskrivas med en andragradsfunktion av priset.') + tab2 + p('Vid vilket pris är intäkten störst?'),
      [li('Lika intäkter på var sida', p('30 kr och 70 kr ger 4 200 kr, och 40 kr och 60 kr ger 4 800 kr.')),
       li(r'Symmetri: största värdet ligger mitt emellan, \(\frac{40+60}{2}\)', mt(r'\frac{40+60}{2}=50'))],
      '50 kr.', 'Vilka priser ger samma intäkt? Det största värdet ligger mitt emellan dem.', 50, enhet='kr',
      formaga=('begrepp',))

    # O3 nivå 1: beräkna arean
    assert 2.5 * (6 - 2.5) == 8.75  # x = 2,5 (A(2) = 8 krockade med 2.1094)
    K(FO, 1, p(r'Noor har 12 m kantsten till ett rektangulärt odlingsland. Om ena sidan är \(x\) m blir arean '
               r'\(A(x)=x(6-x)\) m².') + p(r'Beräkna arean när \(x=2{,}5\).'),
      [li(r'Sätt in \(x=2{,}5\) i \(A(x)=x(6-x)\)', mt(r'A(2{,}5)=2{,}5\cdot(6-2{,}5)=2{,}5\cdot3{,}5=8{,}75'))],
      '8,75 m².', 'Sätt in 2,5 på båda ställena där x står.', 8.75, enhet='m²', formaga=('procedur',))

    # O4 nivå 2: vinst, symmetri via V(0) = V(80)
    V = lambda x: -0.5 * x * x + 40 * x - 200
    assert V(0) == V(80) == -200 and V(40) == 600
    K(FO, 2, p(r'Ett tryckeri säljer \(x\) tröjor per dag. Vinsten är \(V(x)=-0{,}5x^2+40x-200\) kronor.')
      + p('Hur många tröjor per dag ger störst vinst?'),
      [li(r'Leta upp två \(x\) med samma vinst: \(V(x)=-200\)', al(r'-0{,}5x^2+40x=0', r'x(-0{,}5x+40)=0', r'x=0\quad\text{eller}\quad x=80')),
       li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{0+80}{2}\)', mt('x=40')),
       li('Kontroll av vinsten', mt(r'V(40)=-0{,}5\cdot1600+1600-200=600'))],
      '40 tröjor (vinsten blir då 600 kr).', 'Vinsten är lika stor för två antal där −0,5x² + 40x = 0. Toppen ligger '
      'mitt emellan dem.', 40, enhet='tröjor', formaga=('procedur', 'modellering'))

    # O5 nivå 2: kaninhage mot vägg, figur
    A5 = lambda x: x * (16 - 2 * x)
    assert A5(4) == 32
    fig5 = H.svg(320, 190, H.rekt(20, 20, 280, 14, '#d9d4cc', INK, 1.5, 0) + H.tt(160, 31, 'husvägg', 12)
                 + H.linje(70, 34, 70, 150, ORA, 3) + H.linje(70, 150, 250, 150, ORA, 3) + H.linje(250, 150, 250, 34, ORA, 3)
                 + H.tt(58, 97, 'x', 16, 'end', italic=True) + H.tt(262, 97, 'x', 16, 'start', italic=True)
                 + H.tt(160, 174, '16 − 2x', 16), 'Rektangulär hage mot en husvägg med sidorna x, 16 minus 2x och x')
    K(FO, 2, p(r'En kaninhage ska byggas mot en husvägg. Till de tre andra sidorna finns 16 m nät. Arean är '
               r'\(A(x)=x(16-2x)\) m².') + fig5 + p('Hur stor kan hagen bli som mest?'),
      [li('Nollställen', al('x(16-2x)=0', r'x_1=0,\quad x_2=8')),
       li(SYM, mt(r'x=\frac{0+8}{2}=4')),
       li('Största arean', mt(r'A(4)=4\cdot(16-8)=4\cdot8=32'))],
      '32 m² (med sidorna 4 m, 8 m och 4 m).', 'När blir arean noll? Det största värdet ligger mitt emellan.', 32,
      enhet='m²', formaga=('procedur', 'modellering'))

    # O6 nivå 2: två tal
    assert 7 * 7 == 49
    K(FO, 2, p('Summan av två tal är 14. Hur stor kan produkten av talen bli som mest?'),
      [li(r'Kalla ena talet \(x\). Då är det andra \(14-x\)', mt(r'P(x)=x(14-x)')),
       li(SYM, al(r'x_1=0,\quad x_2=14', r'x=\frac{0+14}{2}=7')),
       li('Största produkten', mt(r'P(7)=7\cdot7=49'))],
      '49.', 'Kalla ena talet x. Skriv produkten som en funktion av x.', 49, formaga=('modellering', 'procedur'))

    # O7 nivå 3: kaffebar, pris
    I7 = lambda x: (30 + x) * (200 - 5 * x)
    assert I7(5) == 6125 and I7(-30) == 0 and I7(40) == 0
    K(FO, 3, p('En kaffebar säljer 200 koppar per dag när en kopp kostar 30 kr. För varje krona som priset höjs säljs 5 koppar '
               r'färre. Intäkten blir då \(I(x)=(30+x)(200-5x)\) kronor, där \(x\) är prishöjningen i kronor.')
      + p('Vilket pris ger störst intäkt?'),
      [li('Nollställen: en faktor i taget', al(r'30+x=0\quad\Rightarrow\quad x=-30', r'200-5x=0\quad\Rightarrow\quad x=40')),
       li(SYM, mt(r'x=\frac{-30+40}{2}=5')),
       li('Priset och intäkten', al(r'\text{pris}=30+5=35\text{ kr}', r'I(5)=35\cdot175=6\,125\text{ kr}'))],
      '35 kr (intäkten blir då 6 125 kr).', 'Funktionen är redan faktoriserad. Läs av nollställena. Glöm inte att '
      'frågan gäller priset, inte höjningen.', 35, enhet='kr', formaga=('modellering', 'problemlösning'))

    # O8 nivå 3: ränna, figur
    A8 = lambda x: x * (40 - 2 * x)
    assert A8(10) == 200
    fig8 = H.svg(330, 170, H.linje(70, 25, 70, 125, BLA, 4) + H.linje(70, 125, 260, 125, BLA, 4) + H.linje(260, 125, 260, 25, BLA, 4)
                 + H.tt(58, 80, 'x', 16, 'end', italic=True) + H.tt(272, 80, 'x', 16, 'start', italic=True)
                 + H.tt(165, 150, '40 − 2x', 16),
                 'Tvärsnitt av en ränna: botten 40 minus 2x och två kanter x, alla i centimeter')
    K(FO, 3, p('En 40 cm bred plåt bockas till en ränna. Kanterna blir x cm höga och botten blir (40 − 2x) cm bred.') + fig8
      + p('Hur höga ska kanterna vara för att rännans tvärsnitt ska få så stor area som möjligt? Hur stor blir arean?'),
      [li(r'Arean av tvärsnittet: \(A=\text{höjd}\cdot\text{bredd}\)', mt(r'A(x)=x(40-2x)')),
       li('Nollställen', al('x(40-2x)=0', r'x_1=0,\quad x_2=20')),
       li(SYM, mt(r'x=\frac{0+20}{2}=10')),
       li('Största arean', mt(r'A(10)=10\cdot20=200'))],
      'Kanterna ska vara 10 cm höga. Arean blir 200 cm².', 'Teckna arean av rektangeln som en funktion av x.', None,
      formaga=('modellering', 'problemlösning'))
    q = U[-1]
    ordnad(q, 10, 200, ['kantens höjd x =', 'största arean ='])
    q['svarEnhet'] = ['cm', 'cm²']

    # O9 nivå 3: minsta kostnad via K(0) = K(200)
    K9 = lambda x: 0.02 * x * x - 4 * x + 250
    assert K9(0) == K9(200) == 250 and abs(K9(100) - 50) < 1e-9
    K(FO, 3, p(r'Ett bageri bakar \(x\) bullar i timmen. Kostnaden per bulle är \(K(x)=0{,}02x^2-4x+250\) öre.')
      + p('Hur många bullar i timmen ger lägst kostnad per bulle?'),
      [li(r'Leta upp två \(x\) med samma kostnad: \(K(x)=250\)', al(r'0{,}02x^2-4x=0', r'x(0{,}02x-4)=0', r'x=0\quad\text{eller}\quad x=200')),
       li(r'Symmetrilinjen ligger mitt emellan: \(x=\frac{0+200}{2}\)', mt('x=100')),
       li('Lägsta kostnaden', mt(r'K(100)=0{,}02\cdot10\,000-400+250=50\text{ öre}'))],
      '100 bullar i timmen (50 öre per bulle).', 'Funktionen saknar heltalsnollställen. Vilka x ger samma värde som '
      'när x = 0?', 100, enhet='bullar', mr=True, formaga=('problemlösning', 'procedur'))

    # ============================================================ Olikheter och intervall
    # I1 nivå 1: graf med linje
    hb1 = lambda x: -0.5 * (x - 4) ** 2 + 5
    assert hb1(2) == hb1(6) == 3
    Pl = Plot(0, 8, 0, 6, W=380, H=260).axlar(xt=range(0, 9), yt=range(0, 7), xlabel='x (m)', ylabel='h (m)')
    Pl.streck(0, 3, 8, 3, ROD, 2, '7 5').kurva(hb1, 4 - math.sqrt(10), 4 + math.sqrt(10)).text(7.3, 3.4, 'h = 3', ROD, 13)
    Pl.text(4, 5.5, 'valvet', BLA, 14)
    svg_i1 = Pl.svg('Ett valv h meter som funktion av x meter med högsta punkten (4, 5) och en streckad linje på höjden 3 m')
    q = K(FI, 1, p('Figuren visar ett valv över en gång. Den streckade linjen visar höjden 3 m.') + svg_i1
          + p('Mellan vilka x-värden är valvet minst 3 m högt?'),
          [li(r'Läs av var kurvan skär linjen \(h=3\)', p(r'Skärningspunkterna är \((2,\ 3)\) och \((6,\ 3)\).')),
           li('Valvet ligger över linjen mellan skärningspunkterna', mt(r'2\le x\le 6'))],
          r'\(2\le x\le6\).', 'Var skär kurvan den streckade linjen? Där emellan ligger kurvan ovanför linjen.', None,
          formaga=('begrepp',))
    ordnad(q, 2, 6, ['från x =', 'till x ='], 'm')

    # I2 nivå 1: flerval, tolka olikhet
    ratt_i2 = 'Tiden då bollen är mer än 10 m över marken'
    K(FI, 1, p(r'En boll skjuts upp. Höjden är \(h(t)=-5t^2+20t\) meter efter \(t\) sekunder.')
      + p(r'Vad beskriver lösningarna till olikheten \(h(t)\gt10\)?'),
      [li(r'\(h(t)\gt10\) betyder att höjden är större än 10 m', p(r'Lösningarna är de tider \(t\) då bollen är högre än 10 m.'))],
      ratt_i2, r'\(h(t)\) är en höjd. Vad betyder det att den är större än 10?', ratt_i2, formaga=('begrepp',),
      alt=[(ratt_i2, None),
           ('Höjden efter 10 s', 'Då skulle det stå h(10). Här är det höjden som jämförs med 10.'),
           ('Den största höjden bollen når', 'Den största höjden är ett enda värde. Olikheten ger ett tidsintervall.'),
           ('Tiden tills bollen landar', 'Bollen landar när h(t) = 0, inte när höjden är 10 m.')])

    # I3 nivå 1: graf, tid över 40 m
    hp = lambda t: -5 * t * t + 30 * t
    assert hp(2) == hp(4) == 40
    Pl = Plot(0, 6.4, 0, 50, W=380, H=270).axlar(xt=range(0, 7), yt=range(0, 51, 10), xlabel='t (s)', ylabel='h (m)')
    Pl.streck(0, 40, 6.4, 40, ROD, 2, '7 5').kurva(hp, 0, 6).text(5.7, 43.5, 'h = 40', ROD, 13)
    svg_i3 = Pl.svg('En pils höjd h meter som funktion av tiden t sekunder, med en streckad linje på höjden 40 m')
    K(FI, 1, p('Grafen visar höjden för en pil som skjuts rakt upp.') + svg_i3
      + p('Hur länge är pilen högre än 40 m?'),
      [li(r'Läs av när grafen skär linjen \(h=40\)', p(r'Grafen skär linjen när \(t=2\) och \(t=4\).')),
       li('Tiden däremellan', mt(r'4-2=2'))],
      '2 s.', 'Var skär kurvan den streckade linjen? Räkna tiden mellan skärningspunkterna.', 2, enhet='s',
      formaga=('begrepp',))

    # I4 nivå 2: växthus
    T = lambda t: -0.5 * t * t + 8 * t + 4
    assert pq(-16, 48) == (4, 12) and T(4) == T(12) == 28
    q = K(FI, 2, p(r'Temperaturen i ett växthus en solig dag är \(T(t)=-0{,}5t^2+8t+4\) °C, där \(t\) är antalet timmar '
                   'efter klockan 06.00. När det är minst 28 °C måste fönstren öppnas.') + p('Under vilka tider ska fönstren vara öppna?'),
          [li(r'Gränsen: lös \(T(t)=28\)', al(r'-0{,}5t^2+8t+4=28', r'-0{,}5t^2+8t-24=0', r't^2-16t+48=0')),
           li(PQ, al(r't=8\pm\sqrt{64-48}=8\pm4', r't_1=4,\quad t_2=12')),
           li('Temperaturen är högre mellan lösningarna (grafen vänder nedåt)',
              p(r'\(4\le t\le12\), det vill säga mellan klockan 10.00 och 18.00.'))],
          r'\(4\le t\le12\), mellan klockan 10.00 och 18.00.', 'Lös först T(t) = 28. Grafen är en parabel som vänder nedåt.',
          None, formaga=('modellering', 'procedur'))
    ordnad(q, 4, 12, ['från t =', 'till t ='], 'h')
    q['kgInstruktion'] = 'Svara med värden på t (timmar efter 06.00).'

    # I5 nivå 2: vinst positiv
    Vf = lambda x: -x * x + 50 * x - 400
    assert pq(-50, 400) == (10, 40)
    q = K(FI, 2, p(r'En kiosk säljer \(x\) glassar per dag. Vinsten är \(V(x)=-x^2+50x-400\) kronor.')
          + p('För vilka antal glassar går kiosken med vinst?'),
          [li(r'Gränsen: lös \(V(x)=0\)', al('-x^2+50x-400=0', 'x^2-50x+400=0')),
           li(PQ, al(r'x=25\pm\sqrt{625-400}=25\pm15', r'x_1=10,\quad x_2=40')),
           li('Vinsten är positiv mellan nollställena (parabeln vänder nedåt)', mt(r'10\lt x\lt40'))],
          'När kiosken säljer mellan 10 och 40 glassar (fler än 10 och färre än 40).',
          'Lös V(x) = 0. Är vinsten positiv mellan nollställena eller utanför dem?', None, formaga=('procedur', 'modellering'))
    ordnad(q, 10, 40, ['fler än', 'färre än'])

    # I6 nivå 2: odlingsland, area minst 21
    assert pq(-10, 21) == (3, 7)
    q = K(FI, 2, p(r'Ett rektangulärt odlingsland har omkretsen 20 m. Om ena sidan är \(x\) m blir arean \(A(x)=x(10-x)\) m².')
          + p('Arean ska vara minst 21 m². Vilka värden kan x ha?'),
          [li(r'Gränsen: lös \(A(x)=21\)', al('x(10-x)=21', '10x-x^2=21', 'x^2-10x+21=0')),
           li(PQ, al(r'x=5\pm\sqrt{25-21}=5\pm2', r'x_1=3,\quad x_2=7')),
           li('Arean är större mellan lösningarna', mt(r'3\le x\le7'))],
          r'\(3\le x\le7\) (meter).', 'Lös A(x) = 21. Arean är som störst när x = 5, så svaret är ett intervall runt 5.',
          None, formaga=('procedur', 'modellering'))
    ordnad(q, 3, 7, ['från x =', 'till x ='], 'm')

    # I7 nivå 3: golfboll över 8 m
    xa, xb = pq(-60, 400)
    assert abs((xb - xa) - 2 * math.sqrt(500)) < 1e-9 and abs(xb - xa - 44.72) < 0.01
    K(FI, 3, p(r'En golfboll slås från marken och följer \(h(x)=-0{,}02x^2+1{,}2x\), där \(h\) är höjden och \(x\) avståndet '
               'från utslaget, båda i meter.') + p('Hur lång sträcka, räknat längs marken, är bollen högre än 8 m?'),
      [li(r'Gränsen: lös \(h(x)=8\)', al(r'-0{,}02x^2+1{,}2x=8', r'-0{,}02x^2+1{,}2x-8=0', r'x^2-60x+400=0')),
       li(PQ, al(r'x=30\pm\sqrt{900-400}=30\pm\sqrt{500}', r'x_1\approx7{,}64,\quad x_2\approx52{,}36')),
       li('Sträckan mellan gränserna', mt(r'52{,}36-7{,}64\approx44{,}7'))],
      r'\(\approx45\) m (44,7 m).', 'Lös h(x) = 8 och dela med −0,02. Sträckan är skillnaden mellan lösningarna.', 44.7,
      tol=0.5, enhet='m', mr=True, formaga=('problemlösning', 'procedur'))
    return U


def main():
    src, bank = H.las('uppgifterma2.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['familj'][:12], q['svarstyp'], q['rättSvar'], q.get('svarEnhet'))
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgifterma2.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
