"""Påfyllnad Ma3c/Ma3b rakna_rationella (8 december 2026), omgång 13 i den löpande Ma3c-påfyllnaden.

Området hade 9 kort på nivå 1 och 3 på nivå 4, och nivå 3 bestod mest av mängdträningskort med samma tre delar.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): multiplicera, dividera,
addera och subtrahera rationella uttryck, minsta gemensamma nämnare, dubbelbråk, hitta felet, restid, triangelns
area, rektangelns höjd, målning av staket, parallellkopplade resistorer, linsformeln och okända konstanter.

  Räkna med rationella uttryck 12    Multiplicera rationella uttryck 5    Dividera rationella uttryck 8
  Rationella uttryck i tillämpningar och grafer 7

Kurs 1b och 1c, utan räknare. Alla svar räknas om här. Logg: agent/MA3_RAKNA_RATIONELLA_2026-12-08.md.

  python tools/bygg-ma3-rakna-rationella-2026-12-08.py [--skriv]
"""
import importlib.util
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
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
TT = _mod('tt', 'bygg-ma3-trig-tillampningar-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, BLA, GRA, INK, ORA, tt  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 rakna_rationella 2026-12-08'
OMR = 'rakna_rationella'
KURS = ['1b', '1c']
FR = 'Räkna med rationella uttryck'
FM = 'Multiplicera rationella uttryck'
FD = 'Dividera rationella uttryck'
FT = 'Rationella uttryck i tillämpningar och grafer'
MUL = r'Multiplikation av bråk: \(\frac ab\cdot\frac cd=\frac{ac}{bd}\)'
DIV = r'Division med ett bråk: \(\frac ab\div\frac cd=\frac ab\cdot\frac dc\)'
SAMMA = r'Samma nämnare: \(\frac ac+\frac bc=\frac{a+b}{c}\)'
KONJ = r'Konjugatregeln: \(a^2-b^2=(a+b)(a-b)\)'
PQ = r'pq-formeln: \(x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}\)'


def fork(q, svar, kg=None):
    """Svaret är ett rationellt uttryck som Kunskapsgymmet rättar som förkortat (format förkortat_uttryck)."""
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='förkortat_uttryck')
    if kg:
        q['kgInstruktion'] = kg
    return q


def triangel():
    P = [(40, 170), (300, 170), (120, 40)]
    extra = (H.linje(120, 40, 120, 170, GRA, 1.6, '5 4')
             + f'<polyline points="120,158 132,158 132,170" fill="none" stroke="{GRA}" stroke-width="1.4"/>'
             + tt(128, 110, 'x cm', 14, 'start', BLA, True, True))
    return TT.tri(P, sidor=((0, 1, '8/x cm', 0, 24),), W=340, H_=205,
                  label='Triangel med basen 8/x cm och höjden x cm, där höjden är streckad', extra=extra)


def rektangel():
    body = (H.rekt(70, 30, 200, 110)
            + tt(170, 92, 'A = (x² − 1)/x cm²', 15, 'middle', INK, True)
            + tt(170, 166, '(x + 1)/x cm', 14, 'middle', BLA, True, True)
            + tt(54, 92, '?', 18, 'middle', ORA, True))
    return H.svg(340, 180, body, 'Rektangel med bredden (x + 1)/x cm, okänd höjd och arean (x² − 1)/x cm²')


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        q = O.kort(OMR, 1, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', False), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    fork(K(FM, 1, p(r'Förenkla \(\dfrac{3}{x}\cdot\dfrac{x^2}{6}\). Här är \(x\ne0\).'),
           [li(MUL, mt(r'\frac{3}{x}\cdot\frac{x^2}{6}=\frac{3x^2}{6x}')),
            li(r'Förkorta med \(3x\)', mt(r'\frac{3x^2}{6x}=\frac{3x\cdot x}{3x\cdot2}=\frac{x}{2}'))],
           r'\(\dfrac{x}{2}\)', 'Multiplicera täljarna med varandra och nämnarna med varandra. Vad kan du sedan förkorta med?', 'x/2'), 'x/2')

    K(FM, 1, p(r'Beräkna värdet av \(\dfrac{x+1}{x}\cdot\dfrac{x}{x-1}\) när \(x=3\).'),
      [li(r'Faktorn \(x\) finns i en täljare och i en nämnare och kan strykas', mt(r'\frac{x+1}{x}\cdot\frac{x}{x-1}=\frac{x+1}{x-1}')),
       li(r'Sätt in \(x=3\)', mt(r'\frac{3+1}{3-1}=\frac{4}{2}=2'))],
      'Värdet är 2.', 'Förenkla först. Vilken faktor kan du stryka?', 2, tol=0)

    fork(K(FR, 1, p(r'Förenkla \(\dfrac{3}{x}+\dfrac{5}{x}\).'),
           [li(SAMMA, mt(r'\frac{3}{x}+\frac{5}{x}=\frac{3+5}{x}=\frac{8}{x}')),
            li('Nämnaren ändras inte', p('När nämnarna är lika adderar man bara täljarna.'))],
           r'\(\dfrac{8}{x}\)', 'Bråken har samma nämnare. Vad gör du med täljarna?', '8/x'), '8/x')

    fork(K(FR, 1, p(r'Förenkla \(\dfrac{x}{3}-\dfrac{x}{6}\).'),
           [li(r'Gemensam nämnare 6: \(\frac{x}{3}=\frac{2x}{6}\)', mt(r'\frac{x}{3}-\frac{x}{6}=\frac{2x}{6}-\frac{x}{6}')),
            li(r'Subtrahera täljarna: \(\frac ac-\frac bc=\frac{a-b}{c}\)', mt(r'\frac{2x-x}{6}=\frac{x}{6}'))],
           r'\(\dfrac{x}{6}\)', 'Förläng det första bråket så att båda får nämnaren 6.', 'x/6'), 'x/6')

    r5 = r'\(x^2\)'
    K(FR, 1, p(r'Vilken är den minsta gemensamma nämnaren till \(\dfrac{1}{x}\) och \(\dfrac{1}{x^2}\)?'),
      [li(r'\(x^2=x\cdot x\) innehåller faktorn \(x\)', p(r'Både \(x\) och \(x^2\) går jämnt upp i \(x^2\).')),
       li(r'Förläng \(\frac1x\) med \(x\): \(\frac1x=\frac{x}{x^2}\)', p(r'Då har båda bråken nämnaren \(x^2\). En mindre nämnare finns inte, eftersom \(x^2\) måste ingå.'))],
      r5, 'Kan du förlänga det ena bråket så att nämnarna blir lika?', r5, formaga=('begrepp',),
      alt=[(r'\(x^3\)', 'x³ är en gemensam nämnare, men inte den minsta. x² räcker.'),
           (r'\(x\)', '1/x² kan inte skrivas med nämnaren x.'), (r5, None),
           (r'\(x+x^2\)', 'En gemensam nämnare får man inte genom att addera nämnarna.')])

    K(FD, 1, p(r'Förenkla \(\dfrac{x}{2}\div\dfrac{x}{6}\). Här är \(x\ne0\).'),
      [li(DIV, mt(r'\frac{x}{2}\div\frac{x}{6}=\frac{x}{2}\cdot\frac{6}{x}')),
       li(r'Multiplicera och förkorta med \(2x\)', mt(r'\frac{6x}{2x}=3'))],
      r'\(3\)', 'Vänd på det andra bråket och multiplicera.', 3, tol=0)

    r7 = r'\(\dfrac{2(x+1)}{3x}\)'
    K(FD, 1, p(r'Vilket uttryck är lika med \(\dfrac{2}{x}\div\dfrac{3}{x+1}\)?'),
      [li(DIV, mt(r'\frac{2}{x}\div\frac{3}{x+1}=\frac{2}{x}\cdot\frac{x+1}{3}')),
       li(MUL, mt(r'\frac{2}{x}\cdot\frac{x+1}{3}=\frac{2(x+1)}{3x}'))],
      r7, 'Vilket av bråken ska vändas vid division?', r7, formaga=('procedur', 'begrepp'),
      alt=[(r'\(\dfrac{6}{x(x+1)}\)', 'Det är produkten av bråken. Vid division vänder man på det andra bråket.'),
           (r'\(\dfrac{3x}{2(x+1)}\)', 'Här har det första bråket vänts i stället för det andra.'), (r7, None),
           (r'\(\dfrac{2}{3}\)', 'x och x + 1 är olika faktorer och kan inte strykas mot varandra.')])

    fork(K(FD, 1, p(r'Förenkla \(\dfrac{6}{x}\div3\).'),
           [li(r'Att dela med 3 är att multiplicera med \(\frac13\)', mt(r'\frac{6}{x}\div3=\frac{6}{x}\cdot\frac{1}{3}')),
            li('Förkorta med 3', mt(r'\frac{6}{3x}=\frac{2}{x}'))],
           r'\(\dfrac{2}{x}\)', 'Att dela med 3 är samma sak som att multiplicera med 1/3.', '2/x'), '2/x')

    fork(K(FT, 1, p(r'Ett tåg kör 240 km med medelfarten \(v\) km/h.') + p('Skriv ett uttryck för restiden i timmar.'),
           [li(r'Tid är sträcka delat med fart: \(t=\frac{s}{v}\)', mt(r't=\frac{240}{v}')),
            li('Med farten 80 km/h tar resan 3 timmar', p(r'\(\frac{240}{80}=3\). Uttrycket ger en rimlig tid.'))],
           r'Restiden är \(\dfrac{240}{v}\) timmar.', 'Hur räknar man ut tiden när man vet sträckan och farten?', '240/v',
           formaga=('modellering',)), '240/v')

    K(FT, 1, p(r'Triangeln har basen \(\dfrac{8}{x}\) cm och höjden \(x\) cm, där \(x\gt0\).') + triangel()
      + p('Beräkna triangelns area.'),
      [li(r'Triangelns area: \(A=\frac{b\cdot h}{2}\)', mt(r'A=\frac{\frac{8}{x}\cdot x}{2}')),
       li(r'\(x\) i nämnaren tar ut \(x\) i höjden', mt(r'\frac{8}{x}\cdot x=8\quad\Rightarrow\quad A=\frac{8}{2}=4'))],
      'Arean är 4 cm².', 'Multiplicera basen med höjden först. Vad händer med x?', 4, tol=0, enhet='cm²')

    fork(K(FR, 1, p(r'Skriv \(2+\dfrac{1}{x}\) som ett enda bråk.'),
           [li(r'Skriv 2 som ett bråk med nämnaren \(x\): \(2=\frac{2x}{x}\)', mt(r'2+\frac{1}{x}=\frac{2x}{x}+\frac{1}{x}')),
            li(SAMMA, mt(r'\frac{2x}{x}+\frac{1}{x}=\frac{2x+1}{x}'))],
           r'\(\dfrac{2x+1}{x}\)', 'Skriv 2 som ett bråk med samma nämnare som 1/x.', '(2x+1)/x'), '(2x+1)/x')

    fork(K(FM, 1, p(r'Förenkla \(\dfrac{x+2}{4}\cdot8\).'),
           [li(r'Skriv 8 som \(\frac81\) och multiplicera', mt(r'\frac{x+2}{4}\cdot\frac{8}{1}=\frac{8(x+2)}{4}')),
            li(r'Förkorta \(\frac84=2\)', mt(r'\frac{8(x+2)}{4}=2(x+2)=2x+4'))],
           r'\(2x+4\)', 'Dela 8 med nämnaren 4 först.', '2x+4'), '2x+4')

    # ================================================================== nivå 2
    fork(K(FM, 2, p(r'Förenkla \(\dfrac{x^2-9}{4x}\cdot\dfrac{2x}{x+3}\).'),
           [li(KONJ, mt(r'x^2-9=(x+3)(x-3)')),
            li(MUL, mt(r'\frac{(x+3)(x-3)}{4x}\cdot\frac{2x}{x+3}=\frac{(x+3)(x-3)\cdot2x}{4x(x+3)}')),
            li(r'Stryk \(2x\) och \((x+3)\)', mt(r'\frac{x-3}{2}'))],
           r'\(\dfrac{x-3}{2}\)', 'Faktorisera x² − 9 innan du multiplicerar ihop.', '(x-3)/2'), '(x-3)/2')

    fork(K(FM, 2, p(r'Förenkla \(\dfrac{x^2+2x}{x^2-1}\cdot\dfrac{x+1}{x}\).'),
           [li(r'Bryt ut \(x\): \(x^2+2x=x(x+2)\)', p(r'Nämnaren faktoriseras med konjugatregeln: \(x^2-1=(x+1)(x-1)\).')),
            li(MUL, mt(r'\frac{x(x+2)}{(x+1)(x-1)}\cdot\frac{x+1}{x}=\frac{x(x+2)(x+1)}{(x+1)(x-1)\cdot x}')),
            li(r'Stryk \(x\) och \((x+1)\)', mt(r'\frac{x+2}{x-1}'))],
           r'\(\dfrac{x+2}{x-1}\)', 'Faktorisera både täljaren och nämnaren i det första bråket.', '(x+2)/(x-1)'), '(x+2)/(x-1)')

    K(FR, 2, p(r'Förenkla \(\dfrac{x+4}{x-1}-\dfrac{5}{x-1}\).'),
      [li(r'Samma nämnare: \(\frac ac-\frac bc=\frac{a-b}{c}\)', mt(r'\frac{x+4-5}{x-1}=\frac{x-1}{x-1}')),
       li(r'Täljaren och nämnaren är lika när \(x\ne1\)', mt(r'\frac{x-1}{x-1}=1'))],
      r'\(1\)', 'Subtrahera täljarna. Vad blir kvar?', 1, tol=0)

    fork(K(FR, 2, p(r'Skriv \(\dfrac{2}{x}+\dfrac{1}{x-3}\) som ett enda bråk.'),
           [li(r'Gemensam nämnare \(x(x-3)\)', al(r'\frac{2}{x}=\frac{2(x-3)}{x(x-3)}', r'\frac{1}{x-3}=\frac{x}{x(x-3)}')),
            li(SAMMA, mt(r'\frac{2(x-3)+x}{x(x-3)}=\frac{2x-6+x}{x(x-3)}=\frac{3x-6}{x(x-3)}')),
            li(r'Täljaren kan skrivas \(3(x-2)\)', mt(r'\frac{3(x-2)}{x(x-3)}'))],
           r'\(\dfrac{3x-6}{x(x-3)}\)', 'Förläng båda bråken så att de får nämnaren x(x − 3).', '(3x-6)/(x(x-3))'), '(3x-6)/(x(x-3))')

    fork(K(FR, 2, p(r'Förenkla \(\dfrac{x}{x^2-4}-\dfrac{2}{x^2-4}\).'),
           [li(r'Täljarna subtraheras och nämnaren \(x^2-4\) behålls', mt(r'\frac{x-2}{x^2-4}')),
            li(KONJ, mt(r'\frac{x-2}{(x+2)(x-2)}=\frac{1}{x+2}'))],
           r'\(\dfrac{1}{x+2}\)', 'Subtrahera täljarna först. Kan nämnaren faktoriseras?', '1/(x+2)'), '1/(x+2)')

    fork(K(FD, 2, p(r'Förenkla \(\dfrac{x^2-16}{3}\div\dfrac{x+4}{6}\).'),
           [li(DIV, mt(r'\frac{x^2-16}{3}\cdot\frac{6}{x+4}')),
            li(KONJ, mt(r'x^2-16=(x+4)(x-4)')),
            li(r'Stryk \((x+4)\) och förkorta \(\frac63=2\)', mt(r'\frac{(x+4)(x-4)\cdot6}{3(x+4)}=2(x-4)'))],
           r'\(2(x-4)\) eller \(2x-8\)', 'Vänd på det andra bråket och faktorisera x² − 16.', '2(x-4)'), '2(x-4)')

    fork(K(FD, 2, p(r'Förenkla \(\dfrac{x/3}{x^2/6}\). Här är \(x\ne0\).'),
           [li(r'Bråkstrecket betyder division: \(\frac{a/b}{c/d}=\frac ab\div\frac cd\)', mt(r'\frac{x}{3}\div\frac{x^2}{6}=\frac{x}{3}\cdot\frac{6}{x^2}')),
            li(r'Multiplicera och förkorta med \(3x\)', mt(r'\frac{6x}{3x^2}=\frac{2}{x}'))],
           r'\(\dfrac{2}{x}\)', 'Skriv det stora bråkstrecket som en division.', '2/x'), '2/x')

    r20 = r'\(\dfrac{x+3}{3x}\)'
    K(FR, 2, p(r'Elin förenklar \(\dfrac{1}{x}+\dfrac{1}{3}\) och får \(\dfrac{2}{x+3}\).') + p('Vilket svar är rätt?'),
      [li(r'Gemensam nämnare \(3x\)', al(r'\frac{1}{x}=\frac{3}{3x}', r'\frac{1}{3}=\frac{x}{3x}')),
       li(SAMMA, mt(r'\frac{3}{3x}+\frac{x}{3x}=\frac{x+3}{3x}')),
       li('Elin har adderat täljarna och nämnarna var för sig', p(r'Med \(x=1\) är \(\frac11+\frac13=\frac43\), men Elins svar ger \(\frac24\).'))],
      r20, 'Vilken gemensam nämnare behöver bråken?', r20, formaga=('begrepp', 'resonemang'),
      alt=[('Elin har rätt.', 'Man får inte addera täljare och nämnare var för sig. Pröva med x = 1.'),
           (r'\(\dfrac{2}{3x}\)', 'Nämnaren är rätt, men täljarna har inte förlängts. 1/x blir 3/(3x) och 1/3 blir x/(3x).'),
           (r20, None), (r'\(\dfrac{1}{x+3}\)', 'Bråk adderas inte genom att nämnarna adderas.')])

    fork(K(FT, 2, p(r'En rektangel har arean \(\dfrac{x^2-1}{x}\) cm² och bredden \(\dfrac{x+1}{x}\) cm, där \(x\gt1\).') + rektangel()
           + p('Bestäm rektangelns höjd.'),
           [li(r'Höjden är arean delad med bredden: \(h=\frac{A}{b}\)', mt(r'h=\frac{x^2-1}{x}\div\frac{x+1}{x}=\frac{x^2-1}{x}\cdot\frac{x}{x+1}')),
            li(KONJ, mt(r'x^2-1=(x+1)(x-1)')),
            li(r'Stryk \(x\) och \((x+1)\)', mt(r'h=\frac{(x+1)(x-1)\cdot x}{x(x+1)}=x-1'))],
           r'Höjden är \(x-1\) cm.', 'Arean är bredden gånger höjden. Hur får du fram höjden?', 'x-1', formaga=('modellering', 'procedur')), 'x-1')

    fork(K(FT, 2, p(r'Anna målar ett staket på \(x\) timmar. Bo behöver \(2x\) timmar för samma staket.')
           + p('Hur stor del av staketet målar de tillsammans på en timme?'),
           [li(r'Del per timme: \(\frac1x\) för Anna och \(\frac1{2x}\) för Bo', p('Den som behöver x timmar för hela staketet målar en x-del på en timme.')),
            li(r'Gemensam nämnare \(2x\): \(\frac1x=\frac2{2x}\)', mt(r'\frac{2}{2x}+\frac{1}{2x}=\frac{3}{2x}'))],
           r'De målar \(\dfrac{3}{2x}\) av staketet på en timme.', 'Hur stor del av staketet hinner var och en måla på en timme?', '3/(2x)',
           formaga=('modellering',)), '3/(2x)')

    fork(K(FD, 2, p(r'Förenkla \(\dfrac{4x^3}{x+1}\div\dfrac{2x}{(x+1)^2}\).'),
           [li(DIV, mt(r'\frac{4x^3}{x+1}\cdot\frac{(x+1)^2}{2x}')),
            li(r'Förkorta med \(2x\) och \((x+1)\)', mt(r'\frac{4x^3(x+1)^2}{2x(x+1)}=2x^2(x+1)'))],
           r'\(2x^2(x+1)\)', 'Vänd på det andra bråket. Hur många faktorer x + 1 blir kvar?', '2x^2(x+1)'), '2x^2(x+1)')

    # ================================================================== nivå 3
    fork(K(FT, 3, p(r'Ett tåg kör 240 km. Om medelfarten ökar från \(v\) km/h till \(v+20\) km/h blir restiden kortare.')
           + p(r'Skriv ett uttryck i \(v\) för hur många timmar kortare restiden blir.'),
           [li(r'Restiden är \(t=\frac{s}{v}\)', al(r't_1=\frac{240}{v}', r't_2=\frac{240}{v+20}')),
            li(r'Gemensam nämnare \(v(v+20)\)', mt(r'\frac{240}{v}-\frac{240}{v+20}=\frac{240(v+20)-240v}{v(v+20)}')),
            li(r'I täljaren tar \(240v\) ut varandra', mt(r'\frac{240v+4\,800-240v}{v(v+20)}=\frac{4\,800}{v(v+20)}')),
            li(r'Med \(v=80\) blir skillnaden \(\frac{4\,800}{8\,000}=0{,}6\) h', p('Det är 36 minuter, vilket är rimligt.'))],
           r'Restiden blir \(\dfrac{4\,800}{v(v+20)}\) timmar kortare.', 'Skriv restiden för båda farterna och subtrahera.', '4800/(v(v+20))',
           formaga=('modellering', 'procedur')), '4800/(v(v+20))', 'Skriv svaret som ett enda förkortat bråk.')

    fork(K(FR, 3, p(r'Förenkla \(\dfrac{x+1}{x^2-x}-\dfrac{1}{x-1}\).'),
           [li(r'Bryt ut \(x\): \(x^2-x=x(x-1)\)', p(r'Den gemensamma nämnaren är \(x(x-1)\).')),
            li(r'Förläng \(\frac{1}{x-1}\) med \(x\)', mt(r'\frac{x+1}{x(x-1)}-\frac{x}{x(x-1)}=\frac{x+1-x}{x(x-1)}')),
            li('Täljaren blir 1', mt(r'\frac{1}{x(x-1)}'))],
           r'\(\dfrac{1}{x(x-1)}\)', 'Faktorisera den första nämnaren. Vad behöver det andra bråket förlängas med?', '1/(x(x-1))'), '1/(x(x-1))')

    K(FD, 3, p(r'Förenkla \(\dfrac{x^2+5x+6}{x^2-4}\div\dfrac{x+3}{x-2}\).'),
      [li(PQ, mt(r'x^2+5x+6=0\quad\Rightarrow\quad x=-\frac52\pm\sqrt{\frac{25}{4}-6}=-\frac52\pm\frac12')),
       li(r'Nollställena \(-2\) och \(-3\) ger \(x^2+5x+6=(x+2)(x+3)\)', p(r'Med konjugatregeln är \(x^2-4=(x+2)(x-2)\).')),
       li(DIV, mt(r'\frac{(x+2)(x+3)}{(x+2)(x-2)}\cdot\frac{x-2}{x+3}=1'))],
      r'\(1\)', 'Faktorisera täljaren och nämnaren i det första bråket.', 1, tol=0, formaga=('procedur',))

    fork(K(FT, 3, p(r'Två resistorer är parallellkopplade. Den ena har resistansen \(R_1=x\) ohm och den andra \(R_2=x+2\) ohm. För den totala resistansen \(R\) gäller \(\dfrac1R=\dfrac1{R_1}+\dfrac1{R_2}\).')
           + p(r'Skriv \(R\) som ett uttryck i \(x\).'),
           [li(r'Sätt in: \(\frac1R=\frac1x+\frac1{x+2}\)', mt(r'\frac1R=\frac{x+2+x}{x(x+2)}=\frac{2x+2}{x(x+2)}')),
            li(r'Vänd båda leden: om \(\frac1R=\frac ab\) är \(R=\frac ba\)', mt(r'R=\frac{x(x+2)}{2x+2}')),
            li(r'Med \(x=4\) blir \(R=\frac{24}{10}=2{,}4\) ohm', p('Det är mindre än 4 ohm, som det ska vara vid parallellkoppling.'))],
           r'\(R=\dfrac{x(x+2)}{2x+2}\)', 'Skriv högerledet som ett enda bråk och vänd sedan båda leden.', 'x(x+2)/(2x+2)',
           formaga=('modellering', 'procedur')), 'x(x+2)/(2x+2)')

    q28 = K(FR, 3, p(r'Bestäm talen \(a\) och \(b\) så att \[\frac{a}{x-1}+\frac{b}{x+1}=\frac{4x}{x^2-1}\] för alla \(x\ne\pm1\).'),
            [li(r'Gemensam nämnare \((x-1)(x+1)=x^2-1\)', mt(r'\frac{a(x+1)+b(x-1)}{x^2-1}=\frac{4x}{x^2-1}')),
             li('Täljarna ska vara lika för alla x', al(r'(a+b)x+(a-b)=4x', r'a+b=4\quad\text{och}\quad a-b=0')),
             li(r'\(a-b=0\) ger \(a=b\), och \(a+b=4\) ger \(a=b=2\)', p(r'Pröva: \(\frac{2(x+1)+2(x-1)}{x^2-1}=\frac{4x}{x^2-1}\).'))],
            r'\(a=2\) och \(b=2\)', 'Skriv vänsterledet med nämnaren x² − 1 och jämför täljarna.', [2, 2], tol=0,
            formaga=('problemlösning', 'procedur'))
    PF.ordnad(q28, [2, 2], ['a', 'b'])

    # ================================================================== nivå 4
    fork(K(FR, 4, p(r'Förenkla \[\frac{\dfrac1x-\dfrac12}{x-2}.\]'),
           [li(r'Skriv täljaren som ett bråk med nämnaren \(2x\)', mt(r'\frac1x-\frac12=\frac{2}{2x}-\frac{x}{2x}=\frac{2-x}{2x}')),
            li(r'Dela med \(x-2\): \(\frac{a}{b}\div c=\frac{a}{bc}\)', mt(r'\frac{2-x}{2x(x-2)}')),
            li(r'Byt tecken: \(2-x=-(x-2)\)', mt(r'\frac{-(x-2)}{2x(x-2)}=-\frac{1}{2x}'))],
           r'\(-\dfrac{1}{2x}\)', 'Skriv täljaren som ett enda bråk. Jämför sedan 2 − x med x − 2.', '-1/(2x)',
           formaga=('procedur', 'problemlösning')), '-1/(2x)')

    fork(K(FT, 4, p(r'För en lins gäller \(\dfrac1f=\dfrac1a+\dfrac1b\), där \(f\) är brännvidden, \(a\) avståndet till föremålet och \(b\) avståndet till bilden.')
           + p(r'En lins har brännvidden 10 cm. Skriv \(b\) som ett uttryck i \(a\).'),
           [li(r'Lös ut \(\frac1b=\frac1f-\frac1a\) med \(f=10\)', mt(r'\frac1b=\frac1{10}-\frac1a')),
            li(r'Gemensam nämnare \(10a\)', mt(r'\frac1b=\frac{a}{10a}-\frac{10}{10a}=\frac{a-10}{10a}')),
            li(r'Vänd båda leden: \(b=\frac{10a}{a-10}\)', p(r'Med \(a=30\) blir \(b=\frac{300}{20}=15\) cm.'))],
           r'\(b=\dfrac{10a}{a-10}\)', 'Lös ut 1/b, skriv högerledet som ett bråk och vänd sedan båda leden.', '10a/(a-10)',
           formaga=('modellering', 'problemlösning')), '10a/(a-10)')

    K(FD, 4, p(r'Förenkla \(\dfrac{x^3-x}{x^2+2x+1}\div\dfrac{x^2-x}{2x+2}\).'),
      [li(r'Bryt ut och faktorisera med konjugatregeln \(a^2-b^2=(a+b)(a-b)\) och kvadreringsregeln',
          al(r'x^3-x=x(x+1)(x-1)', r'x^2+2x+1=(x+1)^2', r'x^2-x=x(x-1)', r'2x+2=2(x+1)')),
       li(DIV, mt(r'\frac{x(x+1)(x-1)}{(x+1)^2}\cdot\frac{2(x+1)}{x(x-1)}')),
       li(r'Stryk \(x\), \((x-1)\) och \((x+1)^2\)', mt(r'\frac{2x(x+1)^2(x-1)}{x(x+1)^2(x-1)}=2'))],
      r'\(2\)', 'Faktorisera alla fyra uttrycken innan du vänder och multiplicerar.', 2, tol=0, formaga=('procedur', 'problemlösning'))

    K(FR, 4, p(r'För vilket positivt tal \(a\) gäller \[\frac{x}{x-a}-\frac{a}{x+a}=\frac{x^2+9}{x^2-9}\] för alla \(x\) där uttrycken är definierade?'),
      [li(r'Gemensam nämnare \((x-a)(x+a)=x^2-a^2\)', mt(r'\frac{x(x+a)-a(x-a)}{x^2-a^2}')),
       li(r'I täljaren tar \(ax\) och \(-ax\) ut varandra', mt(r'\frac{x^2+ax-ax+a^2}{x^2-a^2}=\frac{x^2+a^2}{x^2-a^2}')),
       li(r'Jämför med \(\frac{x^2+9}{x^2-9}\)', mt(r'a^2=9\quad\Rightarrow\quad a=3\quad(a\gt0)'))],
      r'\(a=3\)', 'Skriv vänsterledet som ett enda bråk och jämför med högerledet.', 3, tol=0, formaga=('problemlösning', 'resonemang'))
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 1, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], q['svarFormat'], str(q['rättSvar'])[:30], q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
