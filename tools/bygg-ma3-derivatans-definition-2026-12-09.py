"""Påfyllnad Ma3c derivatans_definition (9 december 2026), omgång 36 i den löpande Ma3c-påfyllnaden.

Området hade 69 kort (22/23/14/9/1). Här läggs 32 handskrivna kort till (nivå 1: 9, nivå 2: 10, nivå 3: 8, nivå 4: 5):
differenskvoter med allt mindre h, sekant och tangent i figur, tabeller från båda håll, derivatans enhet, gränsvärden som
förkortas, derivatans definition i olika punkter och för hela f'(x), sekanter parallella med tangenter, x⁴ och 3/x, och
sammanhang (vattentank, folkmängd, föremål, webbplats, raket, boll, kub, dryck). Två kort är mängdträning med
deluppgifter. Inga svar upprepar ett befintligt svar i området.

Kurs 1b och 1c, kapitel 2. Alla svar räknas om här. Logg: agent/MA3_DERIVATANS_DEFINITION_2026-12-09.md.

  python tools/bygg-ma3-derivatans-definition-2026-12-09.py [--skriv]
"""
import collections
import importlib.util
import json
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
DD = _mod('dd1207', 'bygg-ma3-derivatans-definition-2026-12-07.py')
PF = DD.PF
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, ORA, ROD, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 derivatans_definition 2026-12-09'
OMR = 'derivatans_definition'
KAP = 2
K3 = ['1b', '1c']
FD, FT = DD.FD, DD.FT
DEF, KVOT, CENT, UH = DD.DEF, DD.KVOT, DD.CENT, DD.UH
UX = r'Svara med ett uttryck i \(x\).'


def nara(a, b, e=1e-9):
    return abs(a - b) < e


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, ordnad=None, **kw):
        if ordnad:
            q = O.kort(OMR, KAP, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mangd='x', mr=kw.pop('mr', False), **kw)
            q.update(svarsstruktur='ordnad', svarEtiketter=list(ordnad))
        else:
            q = O.kort(OMR, KAP, K3, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    def DU(fam, intro, delar, led, mr=False, formaga=('procedur',)):
        q = H.bygg('x', KAP, OMR, fam, intro, delar, formaga, mr, False, led, {}, kurs=K3)
        q.pop('id')
        q.update(tillagd=TILLAGD, arbetsinsats=2 if max(d['tn'] for d in delar) <= 2 else 3)
        if all(d['poang'][1] == 0 and d['poang'][2] == 0 for d in delar):
            q['niva'] = 'E'
        U.append(q)
        return q

    def D(fraga, steg, svar, led, ratt, tn):
        return H.del_(fraga, steg, svar, led, ratt, 'E' if tn <= 2 else 'C', tn, (1, 0, 0) if tn <= 2 else (0, 1, 0))

    # ================================================================== nivå 1
    f = lambda x: x * x + x  # noqa: E731
    k1, k2 = (f(2) - f(1)) / 1, (f(1.1) - f(1)) / 0.1
    assert nara(k1, 4) and nara(k2, 3.1)
    DU(FT, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+x\). Differenskvoten \(\dfrac{f(1+h)-f(1)}{h}\) beräknas för allt mindre \(h\).'),
       [D(r'Beräkna differenskvoten när \(h=1\).',
          [li(r'Sätt in \(h=1\): \(\frac{f(2)-f(1)}{1}\)', al(r'f(2)=4+2=6', r'f(1)=1+1=2', r'\frac{6-2}{1}=4'))],
          'Differenskvoten är 4.', 'När h = 1 jämför du f(2) med f(1).', 4, 1),
        D(r'Beräkna differenskvoten när \(h=0{,}1\).',
          [li(r'Sätt in \(h=0{,}1\): \(\frac{f(1{,}1)-f(1)}{0{,}1}\)', al(r'f(1{,}1)=1{,}21+1{,}1=2{,}31', r'\frac{2{,}31-2}{0{,}1}=\frac{0{,}31}{0{,}1}=3{,}1'))],
          r'Differenskvoten är \(3{,}1\).', 'Räkna ut f(1,1) och dra bort f(1) = 2. Dela sedan med 0,1.', 3.1, 1),
        D(r"Vilket värde verkar \(f'(1)\) ha?",
          [li(r'Pröva ett ännu mindre \(h\): \(h=0{,}01\)', al(r'f(1{,}01)=1{,}0201+1{,}01=2{,}0301', r'\frac{2{,}0301-2}{0{,}01}=3{,}01')),
           li(r"Differenskvoten närmar sig 3 när \(h\to0\)", p("Därför verkar f′(1) vara 3."))],
          r"\(f'(1)=3\)", 'Räkna differenskvoten för h = 0,01. Vilket tal närmar sig kvoterna?', 3, 1)],
       'Sätt in värdet på h i kvoten. Ju mindre h är, desto närmare derivatan kommer kvoten.', mr=True)

    sek = DD.graf(-2.2, 3.2, -0.8, 9.5, lambda x: x * x, range(-2, 4), range(2, 10, 2),
                  'Grafen till y = x² och en sekant genom punkterna P = (−1, 1) och Q = (2, 4)',
                  pkt=((-1, 1, 'P', -8, -8, 'end'), (2, 4, 'Q', -8, -8, 'end')), linjer=((-2.2, -0.2, 3.2, 5.2, ORA, None),))
    K(FT, 1, p(r'Figuren visar grafen till \(f(x)=x^2\) och en sekant genom punkterna \(P=(-1,\,1)\) och \(Q=(2,\,4)\).') + sek
      + p('Vilken lutning har sekanten?'),
      [li(KVOT, mt(r'\frac{f(2)-f(-1)}{2-(-1)}=\frac{4-1}{3}=1')),
       li('Sekanten stiger lika mycket som den går åt höger', p('Den stiger 3 enheter på 3 enheter åt höger.'))],
      'Sekantens lutning är 1.', 'Lutningen är ändringen i y delad med ändringen i x mellan P och Q.', 1)

    K(FT, 1, p(r'För en funktion \(f\) har differenskvoten \(\dfrac{f(a+h)-f(a)}{h}\) beräknats i en punkt \(a\). I tabellen visas resultatet.')
      + O.tabell([r'\(h\)', r'\(0{,}1\)', r'\(0{,}01\)', r'\(-0{,}01\)', r'\(-0{,}1\)'],
                 [['Differenskvot', r'\(-3{,}4\)', r'\(-3{,}49\)', r'\(-3{,}51\)', r'\(-3{,}6\)']], 380)
      + p(r"Vilket värde verkar \(f'(a)\) ha?"),
      [li(r"\(f'(a)\) är gränsvärdet av differenskvoten när \(h\to0\)", p('Både positiva och negativa h ska ge samma gränsvärde.')),
       li(r'Kvoterna närmar sig \(-3{,}5\) från båda hållen', p(r'Från höger: \(-3{,}4\), \(-3{,}49\). Från vänster: \(-3{,}6\), \(-3{,}51\).'))],
      r"\(f'(a)\approx-3{,}5\)", 'Titta på kvoterna när h ligger nära 0, både över och under 0.', -3.5, formaga=('begrepp',))

    r4 = r'Tangenten till grafen där \(x=3\) har lutningen \(-2\).'
    K(FT, 1, p(r"För en funktion \(f\) gäller att \(f'(3)=-2\).") + p('Vad betyder det för grafen till \\(f\\)?'),
      [li(r"\(f'(3)\) är tangentens lutning i punkten där \(x=3\)", p('Derivatan är gränsvärdet av sekanternas lutning när Q närmar sig P.')),
       li(r'Värdet \(-2\) betyder att tangenten lutar nedåt', p('Grafen avtar i den punkten.'))],
      r4, 'Derivatan i en punkt är lutningen hos en viss linje i den punkten. Vilken linje?', r4, fmt='text', formaga=('begrepp',),
      alt=[(r'Punkten \((3,\,-2)\) ligger på grafen.', r'Det skulle betyda \(f(3)=-2\). Derivatan talar om lutningen, inte funktionsvärdet.'),
           (r'Grafen skär x-axeln där \(x=-2\).', r'Det skulle betyda \(f(-2)=0\). Det har inget med \(f^{\prime}(3)\) att göra.'),
           (r4, None),
           (r'Sekanten mellan \(x=0\) och \(x=3\) har lutningen \(-2\).', r'Det är en medelförändring. Derivatan gäller tangenten i en enda punkt.')])

    K(FD, 1, p(r'En vattentank töms. Volymen efter \(t\) minuter är \(V(t)=500-8t\) liter.') + p(r"Bestäm \(V'(10)\) med hjälp av derivatans definition."),
      [li(r"Derivatans definition: \(V'(10)=\lim\limits_{h\to0}\frac{V(10+h)-V(10)}{h}\)", al(r'V(10+h)=500-80-8h=420-8h', r'V(10)=500-80=420')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"V'(10)=\lim_{h\to0}\frac{-8h}{h}=-8"))],
      r"\(V'(10)=-8\). Volymen minskar med 8 liter per minut.", 'Ersätt t med 10 + h. Vad blir kvar när du drar bort V(10)?', -8,
      formaga=('procedur', 'modellering'))

    K(FT, 1, p(r'Bestäm gränsvärdet \(\displaystyle\lim_{h\to0}\frac{h^2-9h}{h}\).'),
      [li(r'Bryt ut \(h\) i täljaren: \(h^2-9h=h(h-9)\)', mt(r'\frac{h(h-9)}{h}=h-9\quad(h\ne0)')),
       li(r'Låt \(h\to0\) i \(h-9\)', mt(r'\lim_{h\to0}(h-9)=-9'))],
      r'Gränsvärdet är \(-9\).', 'Du kan inte sätta in h = 0 direkt. Bryt ut h och förkorta först.', -9)

    K(FT, 1, p('I tabellen visas folkmängden i en stad.')
      + O.tabell(['År', '2020', '2025'], [['Folkmängd (tusental)', '45', '52']], 300)
      + p('Hur mycket har folkmängden i genomsnitt ökat per år, i tusental?'),
      [li(r'Medelförändring: \(\frac{\Delta y}{\Delta x}=\frac{52-45}{2025-2020}\)', mt(r'\frac{7}{5}=1{,}4'))],
      r'Folkmängden har ökat med i genomsnitt \(1{,}4\) tusen invånare per år.', 'Dela ökningen av folkmängden med antalet år.', 1.4)

    r8 = 'cm/h'
    K(FT, 1, p(r'Vattennivån i en sjö är \(H(t)\) cm, där \(t\) är tiden i timmar.') + p(r"Vilken enhet har \(H'(t)\)?"),
      [li(r"\(H'(t)=\lim\limits_{h\to0}\frac{H(t+h)-H(t)}{h}\)", p('Täljaren är en ändring av nivån i cm och nämnaren en tid i timmar.')),
       li('Enheten är nivåns enhet delad med tidens enhet: cm/h', p('Derivatan anger hur många cm nivån ändras per timme.'))],
      r'Enheten är cm/h.', 'Derivatan är en kvot. Vilken enhet har täljaren och vilken har nämnaren?', r8, fmt='text', formaga=('begrepp',),
      alt=[('cm', 'cm är enheten för själva nivån H(t), inte för hur snabbt den ändras.'),
           ('h/cm', 'Kvoten är ändring i nivå delad med tid, inte tvärtom.'),
           (r8, None),
           ('cm·h', 'Derivatan är en kvot, inte en produkt. Nivåändringen delas med tiden.')])

    K(FT, 1, p(r'För funktionen \(f(x)=x^3\) har sekanten genom \((2,\,f(2))\) och \((2+h,\,f(2+h))\) lutningen \(12+6h+h^2\).')
      + p(r'Vilken lutning har sekanten när \(h=1\)?'),
      [li(r'Sätt in \(h=1\) i \(12+6h+h^2\)', mt(r'12+6\cdot1+1^2=19')),
       li(r'Kontroll med differenskvoten: \(\frac{f(3)-f(2)}{1}\)', mt(r'\frac{27-8}{1}=19'))],
      'Sekantens lutning är 19.', 'Sätt in h = 1 i uttrycket för lutningen.', 19)

    # ================================================================== nivå 2
    f = lambda x: x * x + 4 * x  # noqa: E731
    assert nara((f(1 + 1e-7) - f(1)) / 1e-7, 6, 1e-5) and nara((f(-2 + 1e-7) - f(-2)) / 1e-7, 0, 1e-5) and 2 * 3 + 4 == 10
    DU(FD, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+4x\).'),
       [D(r"Bestäm \(f'(1)\) med hjälp av derivatans definition.",
          [li(r'Sätt in \(1+h\) och \(1\)', al(r'f(1+h)=1+2h+h^2+4+4h=5+6h+h^2', r'f(1)=5')),
           li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(1)=\lim_{h\to0}\frac{6h+h^2}{h}=\lim_{h\to0}(6+h)=6"))],
          r"\(f'(1)=6\)", 'Utveckla (1 + h)² och 4(1 + h). Vad blir kvar när du drar bort f(1)?', 6, 2),
        D(r"Bestäm \(f'(-2)\) med hjälp av derivatans definition.",
          [li(r'Sätt in \(-2+h\) och \(-2\)', al(r'f(-2+h)=4-4h+h^2-8+4h=-4+h^2', r'f(-2)=4-8=-4')),
           li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(-2)=\lim_{h\to0}\frac{h^2}{h}=\lim_{h\to0}h=0"))],
          r"\(f'(-2)=0\)", 'Var noga med tecknen när du utvecklar (−2 + h)².', 0, 2),
        D(r"För vilket värde på \(a\) är \(f'(a)=10\)?",
          [li(DEF, al(r'f(a+h)-f(a)=2ah+h^2+4h', r"f'(a)=\lim_{h\to0}(2a+h+4)=2a+4")),
           li(r"Sätt \(f'(a)=10\)", al('2a+4=10', 'a=3'))],
          r'\(a=3\)', 'Räkna med a + h i stället för ett tal. Sätt sedan uttrycket för derivatan lika med 10.', 3, 2)],
       'Ersätt x med a + h, dra bort f(a), förkorta med h och låt h gå mot 0.')

    q = K(FT, 2, p(r'Förenkla differenskvoten \(\dfrac{(4+h)^2-16}{h}\) så långt som möjligt.'),
          [li(r'Kvadreringsregeln: \((4+h)^2=16+8h+h^2\)', mt(r'\frac{16+8h+h^2-16}{h}=\frac{8h+h^2}{h}')),
           li(r'Bryt ut \(h\) och förkorta', mt(r'\frac{h(8+h)}{h}=8+h'))],
          r'\(8+h\)', 'Utveckla (4 + h)² med kvadreringsregeln. Vad tar ut varandra?', '8+h')
    PF.uttryck(q, '8+h', UH)

    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=3x-x^2\).') + p(r"Bestäm \(f'(5)\) med hjälp av derivatans definition."),
      [li(r'Sätt in \(5+h\) och \(5\)', al(r'f(5+h)=15+3h-(25+10h+h^2)=-10-7h-h^2', r'f(5)=15-25=-10')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(5)=\lim_{h\to0}\frac{-7h-h^2}{h}=\lim_{h\to0}(-7-h)=-7"))],
      r"\(f'(5)=-7\)", 'Hela (5 + h)² ska dras bort. Sätt parentes runt den.', -7)

    K(FD, 2, p(r'Ett föremål rör sig så att sträckan efter \(t\) sekunder är \(s(t)=2t^2+t\) meter.')
      + p('Bestäm föremålets fart efter 2 sekunder med hjälp av derivatans definition.'),
      [li(r"Farten är derivatan: \(s'(2)=\lim\limits_{h\to0}\frac{s(2+h)-s(2)}{h}\)", al(r's(2+h)=2(4+4h+h^2)+2+h=10+9h+2h^2', r's(2)=8+2=10')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"s'(2)=\lim_{h\to0}(9+2h)=9"))],
      'Farten är 9 m/s.', 'Farten är derivatan av sträckan. Ersätt t med 2 + h.', 9, enhet='m/s', formaga=('procedur', 'modellering'))

    K(FT, 2, p(r'I tabellen visas två värden av en funktion \(f\).')
      + O.tabell([r'\(x\)', r'\(2{,}9\)', r'\(3{,}1\)'], [[r'\(f(x)\)', r'\(40{,}0\)', r'\(43{,}0\)']], 260)
      + p(r"Uppskatta \(f'(3)\) med en central differenskvot."),
      [li(CENT, p(r'Här är \(a=3\) och \(h=0{,}1\).')),
       li('Sätt in tabellens värden', mt(r'\frac{f(3{,}1)-f(2{,}9)}{0{,}2}=\frac{43{,}0-40{,}0}{0{,}2}=\frac{3}{0{,}2}=15'))],
      r"\(f'(3)\approx15\)", 'Den centrala kvoten använder ett värde på var sida om x = 3.', 15)

    tg = DD.graf(-2.6, 2.6, -3.2, 3.2, lambda x: x ** 3 / 4, range(-2, 3), range(-3, 4),
                 'Grafen till en tredjegradsfunktion och tangenten i punkten där x = 1. Tangenten går genom punkterna (−2, −2) och (2, 1).',
                 pkt=((1, 0.25, 'P', 8, 14), (-2, -2, '', 0, 0), (2, 1, '', 0, 0)), linjer=((-2.6, -2.45, 2.6, 1.45, ROD, None),))
    K(FT, 2, p(r'Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=1\). Tangenten går genom punkterna \((-2,\,-2)\) och \((2,\,1)\).')
      + tg + p(r'Bestäm \(\displaystyle\lim_{h\to0}\frac{f(1+h)-f(1)}{h}\).'),
      [li(r"Gränsvärdet är \(f'(1)\), tangentens lutning i \(P\)", p('Därför räcker det att bestämma tangentens lutning.')),
       li(r'Lutningen mellan \((-2,\,-2)\) och \((2,\,1)\): \(\frac{\Delta y}{\Delta x}\)', mt(r'\frac{1-(-2)}{2-(-2)}=\frac{3}{4}=0{,}75'))],
      r'Gränsvärdet är \(0{,}75\).', 'Gränsvärdet är derivatan i x = 1. Vilken linje i figuren har den lutningen?', 0.75, formaga=('begrepp', 'procedur'))

    K(FD, 2, p(r'Antalet besökare på en webbplats \(t\) timmar efter midnatt är \(N(t)=40t+3t^2\).')
      + p(r"Bestäm \(N'(5)\) med hjälp av derivatans definition."),
      [li(r'Sätt in \(5+h\) och \(5\)', al(r'N(5+h)=200+40h+3(25+10h+h^2)=275+70h+3h^2', r'N(5)=200+75=275')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"N'(5)=\lim_{h\to0}(70+3h)=70"))],
      r"\(N'(5)=70\). Klockan 05.00 ökar antalet besökare med 70 per timme.", 'Ersätt t med 5 + h i båda termerna.', 70,
      formaga=('procedur', 'modellering'))

    r16 = r'Tangenten till grafen där \(x=2\) är horisontell.'
    K(FT, 2, p(r'För en funktion \(f\) gäller att \(\displaystyle\lim_{h\to0}\frac{f(2+h)-f(2)}{h}=0\).') + p('Vad betyder det för grafen till \\(f\\)?'),
      [li(r"Gränsvärdet är \(f'(2)\), tangentens lutning där \(x=2\)", p('Lutningen är 0.')),
       li('En linje med lutningen 0 är horisontell', p('Grafen kan till exempel ha en maximipunkt eller en minimipunkt där.'))],
      r16, 'Vad är gränsvärdet ett mått på? Hur ser en linje med lutningen 0 ut?', r16, fmt='text', formaga=('begrepp',),
      alt=[(r'Grafen går genom punkten \((2,\,0)\).', r'Det skulle betyda \(f(2)=0\). Gränsvärdet gäller lutningen, inte funktionsvärdet.'),
           (r'Funktionen är inte definierad där \(x=2\).', r'Då kunde \(f(2)\) inte användas i kvoten. Gränsvärdet är tangentens lutning.'),
           (r16, None),
           ('Grafen skär y-axeln i origo.', r'Gränsvärdet säger något om grafen där \(x=2\), inte där \(x=0\).')])

    K(FT, 2, p(r'En raket stiger så att höjden efter \(t\) sekunder är \(s(t)=t^3\) meter.') + p('Bestäm raketens medelfart mellan \\(t=1\\) och \\(t=3\\).'),
      [li(r'Medelfart: \(\frac{s(3)-s(1)}{3-1}\)', mt(r'\frac{27-1}{2}=\frac{26}{2}=13'))],
      'Medelfarten är 13 m/s.', 'Medelfarten är ändringen i höjd delad med tiden mellan de två tidpunkterna.', 13, enhet='m/s')

    r19 = r'\(x^2+2xh+h^2-x-h\)'
    K(FD, 2, p(r'För funktionen \(f\) gäller att \(f(x)=x^2-x\).') + p(r'Vilket uttryck är \(f(x+h)\)?'),
      [li(r'Ersätt varje \(x\) med \(x+h\)', mt(r'f(x+h)=(x+h)^2-(x+h)')),
       li(r'Kvadreringsregeln: \((x+h)^2=x^2+2xh+h^2\)', mt(r'f(x+h)=x^2+2xh+h^2-x-h'))],
      r19, 'Byt ut båda x mot (x + h). Utveckla sedan kvadraten.', r19, fmt='text', formaga=('procedur', 'begrepp'),
      alt=[(r'\(x^2+h^2-x-h\)', r'\((x+h)^2\) är inte \(x^2+h^2\). Termen \(2xh\) saknas.'),
           (r'\(x^2+2xh+h^2-x\)', r'Även det andra \(x\) ska bytas ut: \(-(x+h)=-x-h\).'),
           (r19, None),
           (r'\(x^2-x+h\)', r'Det är \(f(x)+h\). Hela \(x+h\) ska sättas in i funktionen.')])

    # ================================================================== nivå 3
    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3+x\).') + p(r"Bestäm \(f'(3)\) med hjälp av derivatans definition."),
      [li(r'Kubregeln: \((a+h)^3=a^3+3a^2h+3ah^2+h^3\)', al(r'f(3+h)=27+27h+9h^2+h^3+3+h=30+28h+9h^2+h^3', r'f(3)=27+3=30')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(3)=\lim_{h\to0}(28+9h+h^2)=28"))],
      r"\(f'(3)=28\)", 'Utveckla (3 + h)³ med kubregeln. Alla termer utom de med h tar ut varandra.', 28)

    q = K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2+5x\).') + p(r"Bestäm \(f'(x)\) med hjälp av derivatans definition."),
          [li(DEF.replace("f'(a)", "f'(x)").replace('f(a+h)-f(a)', 'f(x+h)-f(x)'), al(r'f(x+h)=x^2+2xh+h^2+5x+5h')),
           li(r'Dra bort \(f(x)=x^2+5x\)', mt(r'f(x+h)-f(x)=2xh+h^2+5h')),
           li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(x)=\lim_{h\to0}(2x+h+5)=2x+5"))],
          r"\(f'(x)=2x+5\)", 'Räkna med x + h i stället för ett tal. Vilka termer blir kvar efter att du dragit bort f(x)?', '2x+5')
    PF.uttryck(q, '2x+5', UX)

    K(FD, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^3\).') + p(r"Bestäm med hjälp av derivatans definition alla \(a\) där \(f'(a)=27\)."),
      [li(r'Kubregeln: \((a+h)^3=a^3+3a^2h+3ah^2+h^3\)', mt(r'f(a+h)-f(a)=3a^2h+3ah^2+h^3')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"f'(a)=\lim_{h\to0}(3a^2+3ah+h^2)=3a^2")),
       li(r"Sätt \(f'(a)=27\)", al(r'3a^2=27', r'a^2=9', r'a=\pm3'))],
      r'\(a=-3\) och \(a=3\)', 'Bestäm först f′(a) uttryckt i a. Ekvationen du får har två lösningar.', [-3, 3], mangd='a',
      formaga=('procedur', 'problemlösning'))

    y = lambda t: 2 + 15 * t - 5 * t * t  # noqa: E731
    assert nara((y(2 + 1e-7) - y(2)) / 1e-7, -5, 1e-5)
    K(FD, 3, p(r'En boll kastas uppåt. Höjden över marken efter \(t\) sekunder är \(y(t)=2+15t-5t^2\) meter.')
      + p('Bestäm bollens hastighet efter 2 sekunder med hjälp av derivatans definition.'),
      [li(r"Hastigheten är \(y'(2)=\lim\limits_{h\to0}\frac{y(2+h)-y(2)}{h}\)", al(r'y(2+h)=2+30+15h-5(4+4h+h^2)=12-5h-5h^2', r'y(2)=2+30-20=12')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"y'(2)=\lim_{h\to0}(-5-5h)=-5")),
       li(r'Tecknet: \(y^{\prime}(2)\lt0\)', p('Höjden minskar, så bollen är på väg nedåt med farten 5 m/s.'))],
      r'Hastigheten är \(-5\) m/s. Bollen faller.', 'Ersätt t med 2 + h. Vad betyder det om svaret blir negativt?', -5, enhet='m/s',
      formaga=('procedur', 'modellering'))

    K(FT, 3, p(r'För funktionen \(f(x)=x^2\) dras en sekant genom punkterna \((2,\,f(2))\) och \((2+h,\,f(2+h))\).')
      + p(r'För vilket värde på \(h\) har sekanten lutningen \(4{,}6\)?'),
      [li(r'Differenskvot: \(\frac{f(2+h)-f(2)}{h}\)', mt(r'\frac{4+4h+h^2-4}{h}=\frac{4h+h^2}{h}=4+h')),
       li(r'Sätt lutningen lika med \(4{,}6\)', al(r'4+h=4{,}6', r'h=0{,}6'))],
      r'\(h=0{,}6\)', 'Teckna sekantens lutning uttryckt i h och förenkla. Sätt den sedan lika med 4,6.', 0.6, formaga=('procedur', 'problemlösning'))

    K(FD, 3, p(r'En metallkub värms så att sidan växer. Volymen är \(V(s)=s^3\) cm³ när sidan är \(s\) cm.')
      + p(r"Bestäm \(V'(4)\) med hjälp av derivatans definition."),
      [li(r'Kubregeln: \((4+h)^3=64+48h+12h^2+h^3\)', mt(r'V(4+h)-V(4)=48h+12h^2+h^3')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"V'(4)=\lim_{h\to0}(48+12h+h^2)=48"))],
      r"\(V'(4)=48\). Volymen växer med 48 cm³ per cm när sidan är 4 cm.", 'Utveckla (4 + h)³. Vilka termer innehåller h?', 48,
      formaga=('procedur', 'modellering'))

    K(FT, 3, p(r'För funktionen \(f\) gäller att \(f(x)=x^2\). Sekanten mellan \(x=a\) och \(x=a+2\) är parallell med tangenten i punkten där \(x=1{,}5\).')
      + p(r'Bestäm \(a\).'),
      [li(r'Sekantens lutning: \(\frac{f(a+2)-f(a)}{2}\)', mt(r'\frac{a^2+4a+4-a^2}{2}=\frac{4a+4}{2}=2a+2')),
       li(r"Tangentens lutning: \(f'(1{,}5)\)", mt(r"f'(1{,}5)=\lim_{h\to0}\frac{(1{,}5+h)^2-2{,}25}{h}=\lim_{h\to0}(3+h)=3")),
       li('Parallella linjer har samma lutning', al('2a+2=3', r'a=0{,}5'))],
      r'\(a=0{,}5\)', 'Parallella linjer har samma lutning. Teckna sekantens lutning med a och bestäm tangentens lutning.', 0.5,
      formaga=('problemlösning', 'begrepp'))

    T = lambda t: 4 + 0.5 * t - 0.01 * t * t  # noqa: E731
    assert nara((T(10 + 1e-7) - T(10)) / 1e-7, 0.3, 1e-5)
    K(FD, 3, p(r'En dryck tas ut ur kylskåpet. Temperaturen efter \(t\) minuter är \(T(t)=4+0{,}5t-0{,}01t^2\) °C.')
      + p(r"Bestäm \(T'(10)\) med hjälp av derivatans definition."),
      [li(r'Sätt in \(10+h\) och \(10\)', al(r'T(10+h)=4+5+0{,}5h-0{,}01(100+20h+h^2)=8+0{,}3h-0{,}01h^2', r'T(10)=4+5-1=8')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"T'(10)=\lim_{h\to0}(0{,}3-0{,}01h)=0{,}3"))],
      r"\(T'(10)=0{,}3\). Efter 10 minuter stiger temperaturen med \(0{,}3\) °C per minut.", 'Ersätt t med 10 + h. Var noga med decimalerna.',
      0.3, formaga=('procedur', 'modellering'))

    # ================================================================== nivå 4
    K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=\dfrac{3}{x}\).') + p(r"Bestäm \(f'(-1)\) med hjälp av derivatans definition."),
      [li(DEF, mt(r'f(-1+h)-f(-1)=\frac{3}{-1+h}+3=\frac{3+3(-1+h)}{-1+h}=\frac{3h}{-1+h}')),
       li(r'Dela med \(h\)', mt(r'\frac{f(-1+h)-f(-1)}{h}=\frac{3}{-1+h}')),
       li(r'Låt \(h\to0\)', mt(r"f'(-1)=\frac{3}{-1}=-3"))],
      r"\(f'(-1)=-3\)", 'Skriv f(−1 + h) − f(−1) på gemensamt bråkstreck innan du delar med h.', -3, formaga=('procedur', 'problemlösning'))

    q = K(FD, 4, p(r'För funktionen \(f\) gäller att \(f(x)=2x^3\).') + p(r"Bestäm \(f'(x)\) med hjälp av derivatans definition."),
          [li(r'Kubregeln: \((x+h)^3=x^3+3x^2h+3xh^2+h^3\)', mt(r'f(x+h)=2x^3+6x^2h+6xh^2+2h^3')),
           li(r'Dra bort \(f(x)=2x^3\) och förkorta med \(h\)', mt(r'\frac{f(x+h)-f(x)}{h}=6x^2+6xh+2h^2')),
           li(r'Låt \(h\to0\)', mt(r"f'(x)=6x^2"))],
          r"\(f'(x)=6x^2\)", 'Utveckla (x + h)³ och multiplicera med 2. Vilka termer blir kvar efter att du förkortat med h?', '6x^2')
    PF.uttryck(q, '6x^2', UX)

    K(FD, 4, p(r'För funktionen \(f(x)=x^2+bx+c\) gäller att \(\displaystyle\lim_{h\to0}\frac{f(1+h)-f(1)}{h}=0\) och att \(f(1)=4\).')
      + p(r'Bestäm konstanterna \(b\) och \(c\).'),
      [li(r'Differenskvoten i \(x=1\)', al(r'f(1+h)-f(1)=2h+h^2+bh', r'\frac{f(1+h)-f(1)}{h}=2+h+b')),
       li(r'Gränsvärdet är 0', al(r'2+b=0', 'b=-2')),
       li(r'Använd \(f(1)=4\)', al(r'1-2+c=4', 'c=5'))],
      r'\(b=-2\) och \(c=5\)', 'Bestäm gränsvärdet uttryckt i b. Använd sedan f(1) = 4 för att få c.', [-2, 5], ordnad=['b', 'c'],
      formaga=('problemlösning', 'procedur'))

    K(FT, 4, p(r'Bestäm gränsvärdet \(\displaystyle\lim_{h\to0}\frac{(2+h)^4-16}{h}\).'),
      [li(r'Gränsvärdet är \(f^{\prime}(2)\) för \(f(x)=x^4\)', p(r'Kvoten har formen \(\frac{f(2+h)-f(2)}{h}\) med \(f(2)=16\).')),
       li(r'Utveckla: \((2+h)^4=\left((2+h)^2\right)^2=(4+4h+h^2)^2\)', mt(r'(2+h)^4=16+32h+24h^2+8h^3+h^4')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r'\lim_{h\to0}(32+24h+8h^2+h^3)=32'))],
      'Gränsvärdet är 32.', 'Skriv (2 + h)⁴ som ((2 + h)²)² och utveckla.', 32, formaga=('procedur', 'begrepp'))

    a = 1.5
    assert 8 * a + 1 == 13
    K(FD, 4, p(r'Ett föremål rör sig så att sträckan efter \(t\) sekunder är \(s(t)=at^2+t\) meter, där \(a\) är en konstant. '
               'Efter 4 sekunder är farten 13 m/s.') + p(r'Bestäm \(a\) med hjälp av derivatans definition.'),
      [li(r"Farten är \(s'(4)=\lim\limits_{h\to0}\frac{s(4+h)-s(4)}{h}\)", al(r's(4+h)-s(4)=a(16+8h+h^2)+4+h-16a-4', r's(4+h)-s(4)=8ah+ah^2+h')),
       li(r'Förkorta med \(h\) och låt \(h\to0\)', mt(r"s'(4)=\lim_{h\to0}(8a+ah+1)=8a+1")),
       li(r'Sätt farten lika med 13', al('8a+1=13', r'a=1{,}5'))],
      r'\(a=1{,}5\)', 'Bestäm farten efter 4 s uttryckt i a. Sätt den sedan lika med 13.', 1.5, formaga=('problemlösning', 'modellering'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    fam = {q['familj'] for q in bank if q.get('omr') == OMR}
    assert {FD, FT} <= fam, fam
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
