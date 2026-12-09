"""Påfyllnad Ma3 geometriska_summor (9 december 2026), omgång 37 i den löpande Ma3-påfyllnaden.

Området hade 70 kort (5/39/13/8/5) och bara fem kort på nivå 1. Här läggs 32 handskrivna kort till (nivå 1: 11, nivå 2: 7,
nivå 3: 8, nivå 4: 6): kvoter och termer i följder, tabeller, stapeldiagram, punkter i en graf, en kvadrat som färgas steg för
steg, summor med negativ kvot, sparande, lyssningar, läkemedel, klor i en pool, bidrag som jämförs, studsande boll och
summor där antalet termer, kvoten eller första termen söks. Två kort är mängdträning med deluppgifter. Inga svar upprepar
ett befintligt svar i området.

Kurs 1b, kapitel 4 (som övriga kort i området). Alla svar räknas om här. Logg: agent/MA3_GEOMETRISKA_SUMMOR_2026-12-09.md.

  python tools/bygg-ma3-geometriska-summor-2026-12-09.py [--skriv]
"""
import collections
import importlib.util
import json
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
from a_uppgifter_hjalp import mt, al, p, li, BLA, ORA, INK  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 geometriska_summor 2026-12-09'
OMR = 'geometriska_summor'
KAP = 4
KURS = ['1b']
FB, FG, FA = 'Beräkna geometriska summor', 'Geometriska talföljder', 'Geometriska summor i tillämpningar'
SUM = r'Summaformeln: \(S_n=\dfrac{a(k^n-1)}{k-1}\)'
TERM = r'Den \(n\):te termen: \(a_n=a\cdot k^{n-1}\)'
KVOT = r'Kvoten: \(k=\dfrac{a_{n+1}}{a_n}\)'


def S(a, k, n):
    return a * (k ** n - 1) / (k - 1)


def nara(a, b, e=1e-6):
    return abs(a - b) < e


# ------------------------------------------------------------------ figurer
def stapelfig():
    P = H.Plot(0.3, 4.7, 0, 82, W=360, H=260, ml=46, mr=40)
    P.axlar(xt=range(1, 5), yt=range(0, 81, 10), xlabel='Dag', ylabel='Antal')
    for i, v in enumerate([1, 4, 16, 64], 1):
        P.ut.append(H.rekt(P.X(i - 0.28), P.Y(v), P.X(i + 0.28) - P.X(i - 0.28), P.Y(0) - P.Y(v), fill='#9cc3e4', stroke=BLA, sw=1.5, rx=1))
        P.text(i, v + 4, str(v), size=14, bold=True)
    return P.svg('Stapeldiagram över antalet nya delningar. Dag 1: 1, dag 2: 4, dag 3: 16, dag 4: 64.')


def punktfig():
    P = H.Plot(0, 5.4, 0, 8, W=340, H=260, mr=24)
    P.axlar(xt=range(1, 6), yt=range(0, 9), xlabel='n', ylabel='aₙ')
    for n, v, s in [(1, 2, '2'), (2, 3, '3'), (3, 4.5, '4,5'), (4, 6.75, '6,75')]:
        P.punkt(n, v, s, dx=-10, dy=-10, anchor='end')
    return P.svg('Punkter (n, aₙ) för de fyra första termerna: (1, 2), (2, 3), (3, 4,5) och (4, 6,75).')


def kvadratfig():
    s, x0, y0 = 30, 20, 20
    ljus, mork = '#cfe3f3', '#8fbde0'
    delar = [(0, 0, 4, 8, '1', mork), (4, 0, 4, 4, '2', ljus), (4, 4, 2, 4, '3', mork), (6, 4, 2, 2, '4', ljus)]
    body = [H.rekt(x0, y0, 8 * s, 8 * s, fill='#fff', stroke=INK, sw=2, rx=0)]
    for x, y, w, h, t, f in delar:
        body.append(H.rekt(x0 + x * s, y0 + y * s, w * s, h * s, fill=f, stroke=INK, sw=1.5, rx=0))
        body.append(H.tt(x0 + (x + w / 2) * s, y0 + (y + h / 2) * s + 6, t, 18, bold=True))
    body.append(H.tt(x0 + 7 * s, y0 + 7 * s + 5, 'ofärgad', 11, fill='#526777'))
    return H.svg(280, 280, ''.join(body), 'En kvadrat där steg 1 färgar vänstra halvan, steg 2 övre halvan av resten, '
                 'steg 3 och steg 4 hälften av det som är kvar. En liten ruta nere till höger är ofärgad.')


def andragradsfig():
    P = H.Plot(-9, 8, -50, 20, W=380, H=260, mr=24)
    P.axlar(xt=range(-8, 9, 2), yt=(-30, -20, -10, 10, 20), xlabel='k', ylabel='y')
    P.kurva(lambda k: k * k + k - 42, -9, 8)
    P.punkt(-7, 0, '−7', dx=-6, dy=-10, anchor='end', color=ORA)
    P.punkt(6, 0, '6', dx=6, dy=-10, color=ORA)
    return P.svg('Grafen till y = k² + k − 42. Den skär k-axeln där k = −7 och k = 6.')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, ordnad=None, **kw):
        mr = kw.pop('mr', True)
        if ordnad:
            q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mangd='x', mr=mr, **kw)
            q.update(svarsstruktur='ordnad', svarEtiketter=list(ordnad))
        else:
            q = O.kort(OMR, KAP, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=mr, **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, mr=True, formaga=('procedur',)):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, mr, False, led, {}, kurs=KURS)
        q.pop('id')
        q.update(tillagd=TILLAGD, arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn, **kw):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0), **kw)

    # ================================================================== nivå 1
    K(FG, 1, p(r'Talföljden \(-3,\;6,\;-12,\;24,\;\ldots\) är geometrisk. Vilken är kvoten?'),
      [li(KVOT, mt(r'k=\frac{6}{-3}=-2')),
       li(r'Kontroll med nästa par: \(\frac{-12}{6}=-2\)', p('Tecknet byter varje gång, så kvoten är negativ.'))],
      r'Kvoten är \(-2\).', 'Dela en term med termen före. Tänk på tecknet.', -2, mr=False)

    K(FG, 1, p(r'Vilket tal ska stå på den tomma platsen i den geometriska talföljden \(3,\;12,\;48,\;\_\_,\;\ldots\)?'),
      [li(KVOT, mt(r'k=\frac{12}{3}=4')),
       li(r'Nästa term: \(a_4=a_3\cdot k\)', mt(r'48\cdot4=192'))],
      'Talet är 192.', 'Hur många gånger större är varje term än den före?', 192, mr=False)

    r3 = r'\(2,\;6,\;18,\;54\)'
    K(FG, 1, p('Vilken av talföljderna är geometrisk?'),
      [li(r'En geometrisk talföljd har samma kvot \(\frac{a_{n+1}}{a_n}\) mellan alla termer', p('Pröva kvoterna i varje följd.')),
       li(r'I \(2,\;6,\;18,\;54\) är kvoten hela tiden 3', mt(r'\frac{6}{2}=\frac{18}{6}=\frac{54}{18}=3'))],
      r'Talföljden \(2,\;6,\;18,\;54\) är geometrisk.', 'Dela varje term med termen före. Vilken följd har samma kvot hela tiden?', r3,
      fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(2,\;5,\;8,\;11\)', r'Här ökar termerna med 3 varje gång. Det är en aritmetisk talföljd, där differensen är konstant.'),
           (r'\(1,\;4,\;9,\;16\)', r'Det är kvadrattalen. Kvoterna \(4\), \(2{,}25\) och \(1{,}78\) är inte lika.'),
           (r3, None),
           (r'\(2,\;4,\;8,\;14\)', r'De tre första termerna fördubblas, men \(\frac{14}{8}\ne2\). Kvoten är inte densamma hela tiden.')])

    K(FG, 1, p('I tabellen visas de tre första termerna i en geometrisk talföljd.')
      + O.tabell([r'\(n\)', '1', '2', '3', '4', '5'], [[r'\(a_n\)', '2', '6', '18', '', '']], 340)
      + p('Vilken är den femte termen?'),
      [li(KVOT, mt(r'k=\frac{6}{2}=3')),
       li(TERM, mt(r'a_5=2\cdot3^{4}=2\cdot81=162'))],
      'Den femte termen är 162.', 'Bestäm kvoten. Multiplicera sedan med kvoten tills du kommer till den femte termen.', 162, mr=False)

    K(FA, 1, p('Kalle sparar 1 kr första dagen, 3 kr andra dagen, 9 kr tredje dagen och 27 kr fjärde dagen. '
               'Hur mycket har han sparat totalt efter fyra dagar?'),
      [li(r'Beloppen bildar en geometrisk summa med \(a=1\), \(k=3\) och \(n=4\)', mt(r'S_4=\frac{1\cdot(3^4-1)}{3-1}=\frac{80}{2}=40')),
       li(r'Kontroll genom att addera: \(1+3+9+27\)', mt('1+3+9+27=40'))],
      'Han har sparat 40 kr.', 'Lägg ihop beloppen. Du kan också använda summaformeln.', 40, enhet='kr', mr=False)

    K(FA, 1, p('I tabellen visas hur många nya följare ett konto fick de fyra första veckorna.')
      + O.tabell(['Vecka', '1', '2', '3', '4'], [['Nya följare', '5', '10', '20', '40']], 320)
      + p('Antalet nya följare fortsätter att fördubblas varje vecka. Hur många nya följare får kontot totalt under de sex första veckorna?'),
      [li(r'Fortsätt följden med kvoten \(k=2\)', p('Vecka 5: 80 och vecka 6: 160.')),
       li(SUM, mt(r'S_6=\frac{5(2^6-1)}{2-1}=5\cdot63=315'))],
      'Kontot får 315 nya följare.', 'Skriv upp antalet för vecka 5 och 6 och lägg ihop alla sex veckorna.', 315, mr=False)

    K(FA, 1, p('I diagrammet visas antalet nya delningar av ett inlägg varje dag under de fyra första dagarna.') + stapelfig()
      + p('Antalet bildar en geometrisk talföljd. Hur många delningar blev det totalt under de fyra dagarna?'),
      [li(r'Avläs termerna: \(1,\;4,\;16,\;64\)', p(r'Kvoten är \(k=4\).')),
       li(SUM, mt(r'S_4=\frac{1\cdot(4^4-1)}{4-1}=\frac{255}{3}=85'))],
      'Det blev 85 delningar.', 'Läs av staplarna och lägg ihop dem.', 85, mr=False)

    K(FB, 1, p(r'Summan \(6+12+24+48+96\) är geometrisk. Ange första termen \(a\), kvoten \(k\) och antalet termer \(n\).'),
      [li(r'Första termen och kvoten: \(k=\frac{12}{6}\)', al('a=6', 'k=2')),
       li(r'Räkna termerna', p(r'Summan har fem termer, så \(n=5\).'))],
      r'\(a=6\), \(k=2\) och \(n=5\)', 'Första termen står först. Kvoten får du genom att dela en term med termen före.', [6, 2, 5],
      ordnad=['a', 'k', 'n'], mr=False, formaga=('begrepp',))

    r9 = r'\(\dfrac{3(2^6-1)}{2-1}\)'
    K(FB, 1, p(r'Vilket uttryck ger summan \(3+6+12+24+48+96\)?'),
      [li(r'Bestäm \(a\), \(k\) och \(n\)', p(r'Första termen är \(a=3\), kvoten \(k=2\) och antalet termer \(n=6\).')),
       li(SUM, mt(r'S_6=\frac{3(2^6-1)}{2-1}'))],
      r'\(\dfrac{3(2^6-1)}{2-1}\)', 'Räkna antalet termer noga. Vilken är första termen?', r9, fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(\dfrac{3(2^5-1)}{2-1}\)', r'Exponenten ska vara antalet termer. Summan har sex termer, inte fem.'),
           (r9, None),
           (r'\(\dfrac{6(2^6-1)}{2-1}\)', r'Första termen är 3. Talet 6 är den andra termen.'),
           (r'\(\dfrac{3(6^2-1)}{6-1}\)', r'Kvoten är 2 och antalet termer är 6. Här har de bytt plats.')])

    K(FG, 1, p('En bils värde var 200 000 kr, 180 000 kr och 162 000 kr tre år i rad. Värdena bildar en geometrisk talföljd. '
               'Vilken är kvoten?'),
      [li(KVOT, mt(r'k=\frac{180\,000}{200\,000}=0{,}9')),
       li(r'Kontroll: \(\frac{162\,000}{180\,000}=0{,}9\)', p('Värdet minskar med 10 % varje år.'))],
      r'Kvoten är \(0{,}9\).', 'Dela ett års värde med värdet året före.', 0.9, mr=False)

    K(FB, 1, p(r'Beräkna \(1-3+9-27+81\) med summaformeln för geometriska summor.'),
      [li(r'Första termen och kvoten', al('a=1', r'k=\frac{-3}{1}=-3', 'n=5')),
       li(SUM, mt(r'S_5=\frac{1\cdot\left((-3)^5-1\right)}{-3-1}=\frac{-243-1}{-4}=\frac{-244}{-4}=61'))],
      'Summan är 61.', 'Kvoten är negativ. Sätt parentes runt den när du upphöjer.', 61, mr=False)

    # ================================================================== nivå 2
    DU(FA, p('Ett företag säljer 1 000 enheter av en vara första månaden. Försäljningen ökar sedan med 10 % varje månad.'),
       [D('Hur många enheter säljs den andra månaden?',
          [li(r'Förändringsfaktorn: \(k=1{,}10\)', mt(r'1\,000\cdot1{,}10=1\,100'))],
          'Företaget säljer 1 100 enheter.', 'En ökning med 10 % betyder att antalet multipliceras med 1,10.', 1100, 1),
        D('Hur många enheter säljs den fjärde månaden?',
          [li(TERM, mt(r'a_4=1\,000\cdot1{,}10^{3}=1\,000\cdot1{,}331=1\,331'))],
          'Företaget säljer 1 331 enheter.', 'Från månad 1 till månad 4 ökar försäljningen tre gånger.', 1331, 2),
        D('Hur många enheter säljs totalt under de fyra första månaderna?',
          [li(SUM, mt(r'S_4=\frac{1\,000(1{,}10^4-1)}{1{,}10-1}=\frac{1\,000\cdot0{,}4641}{0{,}10}=4\,641'))],
          'Företaget säljer 4 641 enheter.', 'Försäljningen bildar en geometrisk summa. Vilka är a, k och n?', 4641, 2)],
       'En ökning med 10 % ger kvoten 1,10. Använd termformeln och summaformeln.')

    K(FA, 2, p('Ali sätter in 500 kr i slutet av varje år på ett konto med 2 % ränta per år. '
               'Hur mycket finns på kontot direkt efter den tionde insättningen?'),
      [li('Den sista insättningen har inte vuxit, den första har vuxit i nio år',
          mt(r'500+500\cdot1{,}02+500\cdot1{,}02^2+\cdots+500\cdot1{,}02^9')),
       li(SUM, mt(r'S_{10}=\frac{500(1{,}02^{10}-1)}{1{,}02-1}\approx\frac{500\cdot0{,}21899}{0{,}02}\approx5\,474{,}86'))],
      'Det finns cirka 5 475 kr på kontot.', 'Skriv beloppen som en summa. Den senaste insättningen har inte fått någon ränta.',
      5474.86, tol=1, enhet='kr', formaga=('procedur', 'modellering'))

    K(FA, 2, p('En ny låt spelas 2 000 gånger första dagen. Varje dag efter det spelas den 15 % färre gånger än dagen före. '
               'Hur många gånger spelas låten totalt under den första veckan?'),
      [li(r'En minskning med 15 % ger kvoten \(k=0{,}85\)', p(r'Första termen är \(a=2\,000\) och antalet termer \(n=7\).')),
       li(SUM, mt(r'S_7=\frac{2\,000(0{,}85^{7}-1)}{0{,}85-1}\approx\frac{2\,000\cdot(-0{,}67942)}{-0{,}15}\approx9\,059'))],
      'Låten spelas cirka 9 059 gånger.', 'Vilken förändringsfaktor hör till en minskning med 15 %? En vecka är sju dagar.', 9059, tol=1,
      formaga=('procedur', 'modellering'))

    K(FB, 2, p(r'Hur stor är summan \(64+32+16+\cdots+2+1\)?'),
      [li(r'Kvoten är \(k=\frac{32}{64}=0{,}5\)', p(r'Termerna är \(64,\,32,\,16,\,8,\,4,\,2,\,1\), så \(n=7\).')),
       li(SUM, mt(r'S_7=\frac{64(0{,}5^7-1)}{0{,}5-1}=\frac{64\cdot\left(\frac{1}{128}-1\right)}{-0{,}5}=128\cdot\frac{127}{128}=127'))],
      'Summan är 127.', 'Ta reda på kvoten och hur många termer summan har.', 127, mr=False)

    K(FB, 2, p('Figuren visar de fyra första termerna i en geometrisk talföljd.') + punktfig()
      + p('Bestäm summan av de sex första termerna.'),
      [li(r'Avläs \(a\) och bestäm kvoten', al('a=2', r'k=\frac{3}{2}=1{,}5')),
       li(SUM, mt(r'S_6=\frac{2(1{,}5^6-1)}{1{,}5-1}=\frac{2(11{,}390625-1)}{0{,}5}=41{,}5625'))],
      r'Summan är cirka \(41{,}56\).', 'Läs av de två första termerna och bestäm kvoten.', 41.5625, tol=0.005)

    K(FB, 2, p(r'I en geometrisk talföljd är kvoten 3. De fem första termerna har summan 1 331. Vilken är den första termen?'),
      [li(SUM, mt(r'\frac{a(3^5-1)}{3-1}=1\,331')),
       li('Förenkla och dela', al(r'a\cdot\frac{242}{2}=1\,331', r'121a=1\,331', 'a=11'))],
      'Den första termen är 11.', 'Sätt in k = 3 och n = 5 i summaformeln och lös ut a.', 11)

    K(FB, 2, p('En kvadrat har arean 64 cm². I steg 1 färgas halva kvadraten. I varje nytt steg färgas hälften av den del som '
               'ännu inte är färgad. Figuren visar de fyra första stegen.') + kvadratfig()
      + p('Hur stor area i cm² är färgad efter sex steg?'),
      [li(r'Den färgade arean i varje steg halveras: \(32,\;16,\;8,\;\ldots\)', p(r'Det ger en geometrisk summa med \(a=32\), \(k=0{,}5\) och \(n=6\).')),
       li(SUM, mt(r'S_6=\frac{32(0{,}5^6-1)}{0{,}5-1}=64\cdot\left(1-\frac{1}{64}\right)=63')),
       li(r'Kontroll: \(64-63=1\)', p('Efter sex halveringar är 1 cm² kvar ofärgad.'))],
      'Arean 63 cm² är färgad.', 'Hur stor area färgas i steg 1, steg 2 och steg 3?', 63, mr=False, formaga=('procedur', 'begrepp'))

    # ================================================================== nivå 3
    k3 = 3
    assert 5 * k3 ** 5 == 1215 and nara(S(5, 3, 6), 1820) and nara(S(5, 3, 8), 16400)
    DU(FB, p(r'En geometrisk talföljd börjar \(5,\;15,\;45,\;\ldots\)'),
       [D('Bestäm den sjätte termen.',
          [li(TERM, mt(r'a_6=5\cdot3^{5}=5\cdot243=1\,215'))],
          'Den sjätte termen är 1 215.', 'Kvoten är 3. Hur många gånger ska du multiplicera med 3?', 1215, 1),
        D('Bestäm summan av de sex första termerna.',
          [li(SUM, mt(r'S_6=\frac{5(3^6-1)}{3-1}=\frac{5\cdot728}{2}=1\,820'))],
          'Summan är 1 820.', 'Sätt in a = 5, k = 3 och n = 6 i summaformeln.', 1820, 2),
        D('Hur många termer ska summeras för att summan ska bli 16 400?',
          [li(SUM, mt(r'\frac{5(3^n-1)}{2}=16\,400')),
           li(r'Lös ut \(3^n\)', al(r'3^n-1=6\,560', r'3^n=6\,561=3^8', 'n=8'))],
          'Åtta termer ska summeras.', 'Ställ upp summaformeln med n okänt och lös ut 3ⁿ.', 8, 3)],
       'Kvoten är 15/5. Använd termformeln och summaformeln.')

    K(FB, 3, p(r'Vad blir summan av alla termer i \(3+6+12+\cdots+768\)?'),
      [li(r'Antalet termer: \(3\cdot2^{n-1}=768\)', al(r'2^{n-1}=256=2^8', 'n=9')),
       li(SUM, mt(r'S_9=\frac{3(2^9-1)}{2-1}=3\cdot511=1\,533'))],
      'Summan är 1 533.', 'Ta först reda på hur många termer summan har. Vilken potens av 2 är 768/3?', 1533)

    K(FA, 3, p('En boll studsar. Efter den första studsen når den 3,0 m, och efter varje ny studs når den 75 % av höjden före. '
               'Hur stor är summan av maxhöjderna efter de sex första studsarna?'),
      [li(r'Maxhöjderna bildar en geometrisk talföljd', p(r'\(a=3{,}0\), \(k=0{,}75\) och \(n=6\).')),
       li(SUM, mt(r'S_6=\frac{3{,}0(0{,}75^6-1)}{0{,}75-1}\approx\frac{3{,}0\cdot(-0{,}82202)}{-0{,}25}\approx9{,}86'))],
      r'Summan är cirka \(9{,}86\) m.', 'Första termen är 3,0 m. Vilken kvot hör till 75 %?', 9.8643, tol=0.005, enhet='m',
      formaga=('procedur', 'modellering'))

    K(FB, 3, p('I en geometrisk talföljd är den andra termen 12 och den femte termen 324. Bestäm summan av de sex första termerna.'),
      [li(r'Från \(a_2\) till \(a_5\) multipliceras tre gånger med \(k\)', al(r'12\cdot k^3=324', r'k^3=27', 'k=3')),
       li(r'Första termen: \(a=\frac{a_2}{k}\)', mt(r'a=\frac{12}{3}=4')),
       li(SUM, mt(r'S_6=\frac{4(3^6-1)}{3-1}=\frac{4\cdot728}{2}=1\,456'))],
      'Summan är 1 456.', 'Hur många gånger multipliceras med kvoten från den andra till den femte termen?', 1456,
      formaga=('procedur', 'problemlösning'))

    n = math.ceil(math.log(3) / math.log(1.1))
    assert n == 12 and S(2, 1.1, 12) > 40 > S(2, 1.1, 11)
    K(FA, 3, p('Saga springer 2,0 km den första veckan. Varje vecka därefter springer hon 10 % längre än veckan före. '
               'Efter hur många veckor har hon sprungit mer än 40 km totalt?'),
      [li(SUM, mt(r'\frac{2{,}0(1{,}1^n-1)}{1{,}1-1}\gt40')),
       li(r'Lös ut \(1{,}1^n\)', al(r'20(1{,}1^n-1)\gt40', r'1{,}1^n\gt3')),
       li(r'Logaritmera: \(n\gt\frac{\lg3}{\lg1{,}1}\)', mt(r'n\gt\frac{\lg3}{\lg1{,}1}\approx11{,}5')),
       li('Antalet veckor är ett heltal', p(r'Efter 11 veckor är summan cirka 37,1 km och efter 12 veckor cirka 42,8 km.'))],
      'Efter 12 veckor.', 'Ställ upp summaformeln och sätt summan större än 40. Lös ut potensen och använd lg.', 12,
      formaga=('problemlösning', 'modellering'))

    assert 4 + 4 * -7 + 4 * 49 == 172
    K(FB, 3, p('En geometrisk summa har tre termer. Den första termen är 4, kvoten är negativ och summan är 172. Bestäm kvoten.'),
      [li(r'Termerna är \(4\), \(4k\) och \(4k^2\)', al(r'4+4k+4k^2=172', r'k^2+k-42=0')),
       li(r'Grafisk lösning: nollställena till \(y=k^2+k-42\)', andragradsfig(), p(r'Grafen skär k-axeln där \(k=-7\) och \(k=6\).')),
       li(r'Välj den negativa lösningen: \(k=-7\)', p(r'Kontroll: \(4-28+196=172\).')),
       li(r'Alternativ: pq-formeln med \(p=1\) och \(q=-42\)', mt(r'k=-\frac{1}{2}\pm\sqrt{\frac{1}{4}+42}=-\frac{1}{2}\pm\frac{13}{2}'),
          al('k_1=6', 'k_2=-7'))],
      r'Kvoten är \(-7\).', 'Skriv summan av de tre termerna uttryckt i k. Du får en andragradsekvation.', -7,
      formaga=('procedur', 'problemlösning'))

    assert nara(S(200, 0.3, 5), 285.0200, 1e-3)
    K(FA, 3, p('En patient tar 200 mg av ett läkemedel varje morgon. Efter ett dygn finns 30 % av läkemedlet kvar i kroppen. '
               'Hur mycket läkemedel finns i kroppen direkt efter den femte dosen?'),
      [li('Den senaste dosen finns kvar helt, den första har minskat i fyra dygn',
          mt(r'200+200\cdot0{,}3+200\cdot0{,}3^2+200\cdot0{,}3^3+200\cdot0{,}3^4')),
       li(SUM, mt(r'S_5=\frac{200(0{,}3^5-1)}{0{,}3-1}=\frac{200\cdot(-0{,}99757)}{-0{,}7}\approx285{,}0'))],
      'Det finns cirka 285 mg i kroppen.', 'Hur mycket finns kvar av varje dos? Skriv mängderna som en summa.', 285.02, tol=0.5, enhet='mg',
      formaga=('procedur', 'modellering'))

    A = S(30000, 1.03, 10)
    B = 10 * 30000 + 1000 * 45
    assert B > A and round(A) == 343916
    r25 = 'Bidrag B ger mest.'
    K(FA, 3, p('En förening kan välja mellan två bidrag under tio år. Bidrag A är 30 000 kr första året och ökar sedan med 3 % per år. '
               'Bidrag B är 30 000 kr första året och ökar sedan med 1 000 kr per år.') + p('Vilket bidrag ger mest pengar totalt under de tio åren?'),
      [li(r'Bidrag A är en geometrisk summa med \(k=1{,}03\)', mt(r'S_{10}=\frac{30\,000(1{,}03^{10}-1)}{1{,}03-1}\approx343\,916')),
       li(r'Bidrag B ökar lika mycket varje år: \(30\,000+31\,000+\cdots+39\,000\)', mt(r'10\cdot\frac{30\,000+39\,000}{2}=345\,000')),
       li(r'Jämför summorna: \(345\,000-343\,916=1\,084\)', p(r'B ger cirka 1 100 kr mer. Den procentuella ökningen är bara 900 kr det första året.'))],
      r25, 'Räkna ut summan för båda bidragen. Bidrag B är inte en geometrisk summa.', r25, fmt='text',
      formaga=('problemlösning', 'resonemang'),
      alt=[('Bidrag A ger mest.', 'En procentuell ökning växer till slut snabbast, men under tio år hinner den inte ikapp. Räkna ut båda summorna.'),
           (r25, None),
           ('Bidragen ger lika mycket.', '3 % av 30 000 kr är 900 kr, inte 1 000 kr. Summorna blir olika.')])

    # ================================================================== nivå 4
    K(FB, 4, p('I en geometrisk talföljd är den tredje termen 18 och den sjätte termen 486. '
               'Bestäm summan av termerna från och med den tredje till och med den åttonde.'),
      [li(r'Från \(a_3\) till \(a_6\) multipliceras tre gånger med \(k\)', al(r'18k^3=486', r'k^3=27', 'k=3')),
       li(r'Summan börjar på \(a_3=18\) och har sex termer', p(r'Termerna \(a_3,\,a_4,\,\ldots,\,a_8\) är sex stycken.')),
       li(SUM, mt(r'S=\frac{18(3^6-1)}{3-1}=\frac{18\cdot728}{2}=6\,552'))],
      'Summan är 6 552.', 'Bestäm kvoten. Summan kan börja på den tredje termen. Hur många termer är det?', 6552,
      formaga=('problemlösning', 'procedur'))

    assert nara(S(5, 2, 2), 15) and nara(S(5, 2, 4), 75)
    K(FB, 4, p('För en geometrisk talföljd med positiva termer är summan av de två första termerna 15 och summan av de fyra första 75. '
               r'Bestäm första termen \(a\) och kvoten \(k\).'),
      [li('Skriv summorna med termerna', al(r'a+ak=15', r'a+ak+ak^2+ak^3=75')),
       li(r'Bryt ut \(k^2\) ur de två sista termerna', al(r'(a+ak)+k^2(a+ak)=75', r'15+15k^2=75', r'k^2=4', r'k=2\quad(k\gt0)')),
       li(r'Sätt in \(k=2\) i \(a+ak=15\)', al(r'3a=15', 'a=5'))],
      r'\(a=5\) och \(k=2\)', 'De två sista termerna i den längre summan är k² gånger de två första.', [5, 2], ordnad=['a', 'k'],
      formaga=('problemlösning', 'procedur'))

    x = 100000 / ((1.04 ** 10 - 1) / 0.04)
    assert nara(x, 8329.094, 1e-3)
    K(FA, 4, p('Elin vill ha 100 000 kr på ett konto direkt efter den tionde insättningen. Hon sätter in lika mycket i slutet av varje år, '
               'och räntan är 4 % per år. Hur mycket ska hon sätta in varje år?'),
      [li(r'Kalla insättningen \(x\) kr', mt(r'x+x\cdot1{,}04+\cdots+x\cdot1{,}04^9=100\,000')),
       li(SUM, mt(r'\frac{x(1{,}04^{10}-1)}{1{,}04-1}=100\,000')),
       li(r'Lös ut \(x\)', mt(r'x=\frac{100\,000\cdot0{,}04}{1{,}04^{10}-1}\approx\frac{4\,000}{0{,}48024}\approx8\,329'))],
      'Hon ska sätta in cirka 8 330 kr per år.', 'Kalla insättningen x och skriv kontots värde som en geometrisk summa.', 8329.09, tol=1,
      enhet='kr', formaga=('problemlösning', 'modellering'))

    n = math.ceil(math.log(0.02) / math.log(0.8))
    assert n == 18 and S(2, 0.8, 18) > 9.8 > S(2, 0.8, 17)
    K(FB, 4, p(r'Hur många termer behövs minst för att summan \(2+2\cdot0{,}8+2\cdot0{,}8^2+\cdots\) ska bli större än \(9{,}8\)?'),
      [li(SUM, mt(r'\frac{2(0{,}8^n-1)}{0{,}8-1}=10(1-0{,}8^n)\gt9{,}8')),
       li(r'Lös ut \(0{,}8^n\)', al(r'1-0{,}8^n\gt0{,}98', r'0{,}8^n\lt0{,}02')),
       li(r'Logaritmera: \(\lg0{,}8\lt0\), så olikheten vänder', mt(r'n\gt\frac{\lg0{,}02}{\lg0{,}8}\approx17{,}5')),
       li(r'Kontroll: \(S_{17}\approx9{,}77\) och \(S_{18}\approx9{,}82\)', p(r'Summan passerar \(9{,}8\) först vid den artonde termen.'))],
      '18 termer behövs.', 'Skriv summan med formeln och lös olikheten. Tänk på att lg 0,8 är negativt.', 18,
      formaga=('problemlösning', 'procedur'))

    assert nara(S(8, 1.5, 4), 65)
    K(FB, 4, p('En geometrisk summa har fyra termer och positiv kvot. Den första termen är 8 och summan är 65. Bestäm kvoten.'),
      [li(r'Termerna är \(8\), \(8k\), \(8k^2\) och \(8k^3\)', mt(r'8+8k+8k^2+8k^3=65')),
       li(r'Lös \(8+8k+8k^2+8k^3=65\) i GeoGebra', p(r'Skriv Lös(8+8k+8k^2+8k^3=65). Den enda reella lösningen är \(k=1{,}5\).')),
       li(r'Kontroll: \(8+12+18+27\)', mt('8+12+18+27=65'))],
      r'Kvoten är \(1{,}5\).', 'Skriv summan av de fyra termerna uttryckt i k. Lös tredjegradsekvationen digitalt.', 1.5, tol=0.005, gg=True,
      formaga=('problemlösning', 'procedur'))

    n = math.ceil(math.log(0.1 / 250) / math.log(0.4))
    assert n == 9 and 250 - S(150, 0.4, 9) < 0.1 < 250 - S(150, 0.4, 8)
    K(FA, 4, p('Varje morgon tillsätts 150 g klor i en pool. Under ett dygn försvinner 60 % av det klor som finns i vattnet. '
               'På lång sikt närmar sig mängden klor direkt efter en tillsats 250 g.')
      + p('Efter vilken tillsats är mängden direkt efter tillsatsen för första gången mindre än 0,1 g från 250 g?'),
      [li(r'Mängden direkt efter tillsats nummer \(n\)', mt(r'S_n=\frac{150(0{,}4^n-1)}{0{,}4-1}=250(1-0{,}4^n)')),
       li(r'Avståndet till 250 g är \(250\cdot0{,}4^n\)', al(r'250\cdot0{,}4^n\lt0{,}1', r'0{,}4^n\lt0{,}0004')),
       li(r'Logaritmera: \(\lg0{,}4\lt0\), så olikheten vänder', mt(r'n\gt\frac{\lg0{,}0004}{\lg0{,}4}\approx8{,}5')),
       li(r'Kontroll: \(250\cdot0{,}4^8\approx0{,}16\) och \(250\cdot0{,}4^9\approx0{,}07\)', p('Efter 8 tillsatser är avståndet cirka 0,16 g och efter 9 tillsatser cirka 0,07 g.'))],
      'Efter den nionde tillsatsen.', 'Andelen som finns kvar är 40 %. Skriv mängden som en geometrisk summa och jämför med 250.', 9,
      formaga=('problemlösning', 'modellering'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FB, FG, FA} <= fam, fam
    gamla = {json.dumps(q['rättSvar']) for q in bank if q.get('omr') == OMR and q.get('svarstyp') != 'alternativ'}
    nya = [O.rutnat(q) for q in O.numrera(bank, KAP, bygg())]
    for q in nya:
        if q['svarstyp'] != 'alternativ':
            assert json.dumps(q['rättSvar']) not in gamla, (q['id'], q['rättSvar'])
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:34], q.get('tolerans'),
              q['miniräknare'])
    svar = [json.dumps(q['rättSvar']) for q in nya if q['svarstyp'] != 'alternativ']
    assert len(svar) == len(set(svar)), 'dubblettsvar bland de nya'
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)),
          dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
