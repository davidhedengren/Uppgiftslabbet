"""Fy1: nya varierade kort i v-t-diagram (kap 3) och Newtons första lag (kap 4) (2026-12-06, omgång 15).

Användaren 2026-12-06: ”gör VT-diagram och newtons första lag, fortsätt sedan med kraftkapitlet. i uppgiftslabbet vill
jag ha uppgifter som handlar om att sätta ut krafter i olika situationer, men det går ju inte rita ut i
kunskapsgymmet.” Ritkorten har spel: false och visas bara i Uppgiftslabbet. Diagrammen ritas med diagram() från
bygg-fy1-k3-diagram-acceleration-2026-12-05.py och friläggningarna med tools/fy1_kraftfigur.py.
Logg: agent/FY1_VT_NEWTON1_2026-12-06.md.
python tools/bygg-fy1-vt-newton1-2026-12-06.py [--skriv]"""
import importlib.util
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _ladda(namn, fil):
    s = importlib.util.spec_from_file_location(namn, os.path.join(HERE, fil))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


NV = _ladda('nv', 'bygg-fy1-newton-variation-2026-12-04.py')
K3 = _ladda('k3', 'bygg-fy1-k3-diagram-acceleration-2026-12-05.py')
KF = _ladda('kf', 'fy1_kraftfigur.py')
NV.NY.clear()
facit, A, NY = NV.facit, NV.A, NV.NY
diagram, tal = K3.diagram, K3.tal
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL, BR = ['procedur'], ['begrepp'], ['procedur', 'problemlösning'], ['begrepp', 'resonemang']
G = 9.82
BLA = '#216d87'

TV = ('Tolka och rita v-t-diagram', 'vt_diagram__tolka_och_rita_rorelsediagram')
AV = ('Acceleration ur v-t-diagram', 'vt_diagram__lutning_och_area_i_rorelsediagram')
SV = ('Sträcka och förflyttning ur v-t-diagram', 'vt_diagram__lutning_och_area_i_rorelsediagram')
KJ = ('Kraftresultant och kraftjämvikt', 'newton__kraftjamvikt')
SJ = ('Snörkrafter och jämvikt', 'newton1__snorkrafter_och_jamvikt')

LUTV = r'Accelerationen är grafens lutning: \(a=\dfrac{\Delta v}{\Delta t}\)'
AREA = r'Sträckan är arean under grafen: \(s=v\cdot t\)'
AREAT = r'Arean under en lutande del är en triangel: \(s=\dfrac{v\cdot t}{2}\)'
N1 = r'Newtons första lag: \(\vec F_{\text{res}}=\vec 0\) när hastigheten är konstant'
TYN = r'Tyngdkraft: \(F_g=mg\)'


def gs(*rader):
    return ('Givet och sökt', '$$\\begin{gathered}' + '\\\\'.join(rader) + '\\end{gathered}')


def p(s):
    return f'<p>{s}</p>'


def kort(id_, kap, omr, fam, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None, niva=None):
    NV.kort(id_, omr, fam[0], fam[1], typ, tn, t, s, h, formaga, svar=svar, alt=alt, kg=kg, niva=niva)
    u = NY[-1]
    u['kap'] = kap
    u['s'] = re.sub(r'<p>(<div class="fig">.*?</div>)</p>', r'\1', u['s'], flags=re.S)
    if u['familjNyckel'] is None:
        del u['familjNyckel']


def ritkort(id_, kap, omr, fam, typ, tn, t, s, h, poang, niva='E'):
    """Uppgift för papper (Uppgiftslabbet): eleven ritar. Kunskapsgymmet hoppar över den (spel: false)."""
    NV.kort(id_, omr, fam[0], fam[1], typ, tn, t, s, h, BR, svar=(0, None, None), niva=niva)
    u = NY[-1]
    u['kap'] = kap
    u['poang'] = poang
    u['s'] = re.sub(r'<p>(<div class="fig">.*?</div>)</p>', r'\1', u['s'], flags=re.S)
    for k in ('svarFormat', 'svarVardesiffror', 'svarEnhet'):
        u.pop(k, None)
    u.update({'svarstyp': 'resonemang', 'rättSvar': None, 'tolerans': None, 'självrättning': False, 'spel': False,
              'manuellKomplettering': True})


# ======================== v-t-diagram (kap 3) ========================
kort('3.860', 3, 'vt_diagram', TV, 'spårvagnen som tar fart', 1,
     p('En spårvagn lämnar en hållplats. Figuren visar spårvagnens fart.') +
     diagram(30, 5, 0, 10, 2, 'v (m/s)', [([(0, 0), (10, 8), (30, 8)], BLA, False)],
             'v-t-diagram: farten ökar jämnt från 0 vid 0 s till 8 m/s vid 10 s och är sedan konstant till 30 s.') +
     p('Hur länge ökar spårvagnen farten?'),
     facit([(r'Farten ökar så länge grafen lutar uppåt: \(a=\dfrac{\Delta v}{\Delta t}\gt 0\)',
             'Grafen stiger från t = 0 till t = 10 s. Därefter är den horisontell, och farten är konstant 8 m/s.'),
            ('Läs av tidsintervallet', r'$$\Delta t=10\ \mathrm s-0\ \mathrm s=10\ \mathrm s')], '10 s.'),
     '<p>Var slutar grafen att stiga?</p>', B, svar=(10, 's', 2))
kort('3.861', 3, 'vt_diagram', TV, 'cyklistens fart efter fyra sekunder', 1,
     p('Lina cyklar iväg från ett övergångsställe. I diagrammet visas hennes fart.') +
     diagram(40, 4, 0, 7, 1, 'v (m/s)', [([(0, 0), (8, 6), (40, 6)], BLA, False)],
             'v-t-diagram: farten ökar jämnt från 0 vid 0 s till 6 m/s vid 8 s och är sedan konstant till 40 s.') +
     p('Vilken fart har Lina 4 s efter starten?'),
     facit([(r'Läs av grafen vid \(t=4\ \mathrm s\)', 'Gå rakt upp från 4 s på tidsaxeln till grafen och sedan rakt åt vänster till fartaxeln. Där står 3 m/s.'),
            (r'Kontroll med \(v=at\)', [r'$$a=\frac{6\ \mathrm{m/s}}{8\ \mathrm s}=0{,}75\ \mathrm{m/s^2}',
                                         r'$$v=0{,}75\cdot4\ \mathrm{m/s}=3\ \mathrm{m/s}'])], '3 m/s.'),
     '<p>Gå rakt upp från 4 s till grafen.</p>', P, svar=(3, 'm/s', 2))
kort('3.862', 3, 'vt_diagram', SV, 'färjans sträcka på femton sekunder', 1,
     p('En färja kör med konstant fart över en fjord. Se diagrammet.') +
     diagram(25, 5, 0, 8, 2, 'v (m/s)', [([(0, 6), (25, 6)], BLA, False)],
             'v-t-diagram: farten är konstant 6 m/s från 0 till 25 s.') +
     p('Hur långt kör färjan mellan t = 5 s och t = 20 s?'),
     facit([('Läs av farten och tiden', r'$$v=6\ \mathrm{m/s},\qquad \Delta t=20\ \mathrm s-5\ \mathrm s=15\ \mathrm s'),
            (AREA, [r'$$s=6\cdot15\ \mathrm m=90\ \mathrm m', 'Arean är en rektangel med höjden 6 m/s och bredden 15 s.'])], '90 m.'),
     '<p>Sträckan är arean under grafen mellan de två tidpunkterna.</p>', P, svar=(90, 'm', 2))
kort('3.863', 3, 'vt_diagram', AV, 'rullskridskoåkarens acceleration', 1,
     p('En rullskridskoåkare ökar farten jämnt längs en rak cykelbana enligt diagrammet.') +
     diagram(6, 1, 0, 8, 1, 'v (m/s)', [([(0, 2), (5, 7), (6, 7)], BLA, False)],
             'v-t-diagram: farten ökar jämnt från 2 m/s vid 0 s till 7 m/s vid 5 s och är sedan konstant.') +
     p('Hur stor är accelerationen under de första fem sekunderna?'),
     facit([('Läs av två punkter på den lutande delen', r'$$(0\ \mathrm s;\ 2\ \mathrm{m/s})\quad\text{och}\quad(5\ \mathrm s;\ 7\ \mathrm{m/s})'),
            (LUTV, r'$$a=\frac{7-2}{5-0}\ \mathrm{m/s^2}=1\ \mathrm{m/s^2}')], r'1 m/s².'),
     '<p>Hur mycket ökar farten varje sekund?</p>', P, svar=(1, 'm/s²', 2))
kort('3.864', 3, 'vt_diagram', TV, 'när bromsar mopeden', 1,
     p('Figuren visar farten för en moped som kör mellan två rödljus.') +
     diagram(16, 2, 0, 8, 2, 'v (m/s)', [([(0, 0), (4, 6), (10, 6), (14, 0), (16, 0)], BLA, False)],
             'v-t-diagram: farten ökar från 0 till 6 m/s under 0–4 s, är konstant 6 m/s till 10 s, minskar till 0 vid 14 s och är sedan 0.') +
     p('Under vilket tidsintervall bromsar mopeden?'),
     facit([(r'Bromsning betyder att farten minskar: \(a=\dfrac{\Delta v}{\Delta t}\lt 0\)',
             'Grafen lutar nedåt bara mellan 10 s och 14 s. Där minskar farten från 6 m/s till 0.'),
            ('Jämför med de andra delarna', 'Mellan 0 och 4 s ökar farten, mellan 4 och 10 s är den konstant och efter 14 s står mopeden still.')],
           'Mellan 10 s och 14 s.'),
     '<p>Var lutar grafen nedåt?</p>', B,
     alt=[A('Mellan 10 s och 14 s', True, 'Rätt. Grafen lutar nedåt där, så farten minskar.'),
          A('Mellan 0 s och 4 s', False, 'Där lutar grafen uppåt. Mopeden ökar farten.'),
          A('Mellan 4 s och 10 s', False, 'Där är grafen horisontell. Farten är konstant, så mopeden varken bromsar eller ökar farten.'),
          A('Mellan 14 s och 16 s', False, 'Där är farten noll. Mopeden står still vid rödljuset.')])
kort('3.865', 3, 'vt_diagram', SV, 'curlingstenens glidsträcka', 1,
     p('En curlingsten släpps och glider över isen tills den stannar. Figuren visar stenens fart från att den släpps.') +
     diagram(24, 4, 0, 3, 0.5, 'v (m/s)', [([(0, 2.5), (20, 0), (24, 0)], BLA, False)],
             'v-t-diagram: farten minskar jämnt från 2,5 m/s vid 0 s till 0 vid 20 s.') +
     p('Hur långt glider stenen?'),
     facit([('Läs av startfarten och tiden tills stenen stannar', r'$$v_0=2{,}5\ \mathrm{m/s},\qquad t=20\ \mathrm s'),
            (AREAT, r'$$s=\frac{2{,}5\cdot20}{2}\ \mathrm m=25\ \mathrm m')], '25 m.'),
     '<p>Arean under grafen är en triangel.</p>', P, svar=(25, 'm', 2))

kort('3.867', 3, 'vt_diagram', AV, 'skidåkaren som bromsar efter målgång', 2,
     p('En skidåkare passerar mållinjen och bromsar sedan in. I diagrammet visas hennes fart efter mållinjen.') +
     diagram(5, 1, 0, 14, 2, 'v (m/s)', [([(0, 12), (4, 0), (5, 0)], BLA, False)],
             'v-t-diagram: farten minskar jämnt från 12 m/s vid 0 s till 0 vid 4 s.') +
     p('Beräkna skidåkarens acceleration under inbromsningen.'),
     facit([gs(r'v_0=12\ \mathrm{m/s},\quad v=0\ \text{vid }t=4\ \mathrm s', r'\text{Färdriktningen räknas positiv.}', r'\text{Sökt: accelerationen }a'),
            (LUTV, [r'$$a=\frac{0-12}{4-0}\ \mathrm{m/s^2}=-3\ \mathrm{m/s^2}', 'Minustecknet visar att accelerationen är riktad bakåt, mot rörelsen.'])],
           r'−3 m/s².'),
     '<p>Farten minskar. Vilket tecken får accelerationen?</p>', P, svar=(-3, 'm/s²', 2), kg='Skidåkarens färdriktning räknas positiv.')
kort('3.868', 3, 'vt_diagram', SV, 'byggkranens lyfthöjd', 2,
     p('En byggkran lyfter en betongbalk rakt uppåt från marken. Balkens fart under lyftet visas i diagrammet.') +
     diagram(12, 1, 0, 2, 0.5, 'v (m/s)', [([(0, 0), (2, 1.5), (10, 1.5), (12, 0)], BLA, False)],
             'v-t-diagram: farten ökar från 0 till 1,5 m/s under 0–2 s, är konstant till 10 s och minskar till 0 vid 12 s.', xetikett=2) +
     p('Hur högt lyfts balken?'),
     facit([gs(r'\text{Farten ökar under 0–2 s, är konstant 1,5 m/s under 2–10 s}', r'\text{och minskar till 0 under 10–12 s.}', r'\text{Sökt: höjden }h'),
            (AREAT, r'$$h_1=h_3=\frac{1{,}5\cdot2}{2}\ \mathrm m=1{,}5\ \mathrm m'),
            (AREA, r'$$h_2=1{,}5\cdot8\ \mathrm m=12\ \mathrm m'),
            ('Lägg ihop delarna', r'$$h=1{,}5+12+1{,}5\ \mathrm m=15\ \mathrm m')], '15 m.'),
     '<p>Dela arean under grafen i två trianglar och en rektangel.</p>', P, svar=(15, 'm', 2))
kort('3.869', 3, 'vt_diagram', SV, 'löparens medelfart i ett intervall', 2,
     p('Under ett intervallpass springer Omar ett drag på 20 s. Hans fart visas i figuren nedan.') +
     diagram(20, 2, 0, 8, 2, 'v (m/s)', [([(0, 0), (4, 6), (16, 6), (20, 0)], BLA, False)],
             'v-t-diagram: farten ökar från 0 till 6 m/s under 0–4 s, är konstant till 16 s och minskar till 0 vid 20 s.') +
     p('Beräkna Omars medelfart under draget.'),
     facit([gs(r'\text{Farten ökar under 0–4 s, är konstant 6 m/s under 4–16 s}', r'\text{och minskar till 0 under 16–20 s.}', r'\text{Sökt: medelfarten }v_m'),
            (AREAT + r' och \(s=v\cdot t\)', [r'$$s_1=s_3=\frac{6\cdot4}{2}\ \mathrm m=12\ \mathrm m,\qquad s_2=6\cdot12\ \mathrm m=72\ \mathrm m',
                                              r'$$s=12+72+12\ \mathrm m=96\ \mathrm m']),
            (r'Medelfart: \(v_m=\dfrac{s}{t}\)', r'$$v_m=\frac{96\ \mathrm m}{20\ \mathrm s}=4{,}8\ \mathrm{m/s}')], '4,8 m/s.'),
     '<p>Bestäm först hela sträckan ur arean under grafen.</p>', PL, svar=(4.8, 'm/s', 2))
kort('3.870', 3, 'vt_diagram', SV, 'robotgräsklipparen som backar', 2,
     p('En robotgräsklippare kör rakt fram, stannar tvärt och backar sedan. Figuren visar dess hastighet, där framåt räknas positivt.') +
     diagram(15, 1, -0.6, 0.8, 0.2, 'v (m/s)', [([(0, 0.6), (10, 0.6), (10, -0.4), (15, -0.4)], BLA, False)],
             'v-t-diagram: hastigheten är 0,6 m/s från 0 till 10 s och −0,4 m/s från 10 till 15 s.', xetikett=5) +
     p('Hur långt från startpunkten är gräsklipparen vid t = 15 s?'),
     facit([gs(r'v_1=0{,}6\ \mathrm{m/s}\ \text{i }10\ \mathrm s\ \text{framåt}', r'v_2=-0{,}4\ \mathrm{m/s}\ \text{i }5\ \mathrm s\ \text{(bakåt)}',
               r'\text{Sökt: avståndet från startpunkten}'),
            (r'Förflyttningen är arean under grafen med tecken: \(\Delta s=v\cdot t\)',
             [r'$$\Delta s_1=0{,}6\cdot10\ \mathrm m=6\ \mathrm m,\qquad \Delta s_2=-0{,}4\cdot5\ \mathrm m=-2\ \mathrm m',
              'Arean under t-axeln räknas negativ, eftersom gräsklipparen då backar.']),
            ('Lägg ihop förflyttningarna', r'$$\Delta s=6-2\ \mathrm m=4\ \mathrm m')], '4 m.'),
     '<p>Hur långt kör den framåt, och hur långt backar den?</p>', P, svar=(4, 'm', 2))
kort('3.871', 3, 'vt_diagram', SV, 'sträcka på påfarten tills farten är 20 m/s', 2,
     p('En bil accelererar på en påfart till motorvägen enligt diagrammet.') +
     diagram(10, 1, 0, 30, 5, 'v (m/s)', [([(0, 0), (10, 25)], BLA, False)],
             'v-t-diagram: farten ökar jämnt från 0 vid 0 s till 25 m/s vid 10 s.', xetikett=2) +
     p('Hur lång sträcka har bilen kört när farten är 20 m/s?'),
     facit([gs(r'v_0=0,\quad v=20\ \mathrm{m/s}', r'\text{Sökt: sträckan }s\text{ fram till dess}'),
            ('Läs av när farten är 20 m/s', r'$$t=8\ \mathrm s'),
            (AREAT, r'$$s=\frac{20\cdot8}{2}\ \mathrm m=80\ \mathrm m')], '80 m.'),
     '<p>Vid vilken tidpunkt är farten 20 m/s?</p>', PL, svar=(80, 'm', 2))
kort('3.872', 3, 'vt_diagram', TV, 'vagn med negativ hastighet', 2,
     p('Figuren visar hastigheten för en vagn på en rak bana, där hastighet åt höger räknas positiv.') +
     diagram(12, 2, -8, 2, 2, 'v (m/s)', [([(0, -6), (10, 0), (12, 0)], BLA, False)],
             'v-t-diagram: hastigheten ökar jämnt från −6 m/s vid 0 s till 0 vid 10 s och är sedan 0.') +
     p('Vilket påstående stämmer under de tio första sekunderna?'),
     facit([('Hastighetens tecken ger riktningen', 'Hastigheten är negativ hela tiden, så vagnen rör sig åt vänster.'),
            (r'Farten är hastighetens storlek: \(|v|\)', 'Hastigheten går från −6 m/s till 0, så farten minskar från 6 m/s till 0.'),
            (LUTV, [r'$$a=\frac{0-(-6)}{10}\ \mathrm{m/s^2}=0{,}6\ \mathrm{m/s^2}',
                    'Accelerationen är positiv och riktad åt höger, mot rörelsen. Därför bromsas vagnen.'])],
           'Vagnen rör sig åt vänster och farten minskar.'),
     '<p>Vad betyder det att hastigheten är negativ? Ökar eller minskar storleken?</p>', B,
     alt=[A('Vagnen rör sig åt vänster och farten minskar.', True, 'Rätt. Hastigheten är negativ, men dess storlek minskar mot noll.'),
          A('Vagnen rör sig åt höger och farten ökar.', False, 'Grafen stiger, men hastigheten är negativ hela tiden. Vagnen rör sig åt vänster.'),
          A('Vagnen rör sig åt vänster och farten ökar.', False, 'Hastigheten går från −6 m/s till 0. Storleken, farten, minskar.'),
          A('Vagnen står stilla vid t = 0.', False, 'Vid t = 0 är hastigheten −6 m/s. Vagnen rör sig då åt vänster.')])
kort('3.873', 3, 'vt_diagram', SV, 'tågets sträcka i km när tiden är i minuter', 2,
     p('Ett regionaltåg kör mellan två stationer. Figuren visar tågets fart i km/h och tiden i minuter.') +
     diagram(9, 1, 0, 80, 20, 'v (km/h)', [([(0, 0), (2, 60), (7, 60), (9, 0)], BLA, False)],
             'v-t-diagram: farten ökar från 0 till 60 km/h under 0–2 min, är konstant till 7 min och minskar till 0 vid 9 min.', xlab='t (min)') +
     p('Hur långt kör tåget med konstant fart?'),
     facit([gs(r'v=60\ \mathrm{km/h}\ \text{från 2 till 7 min}', r'\Delta t=5\ \mathrm{min}=\frac{5}{60}\ \mathrm h', r'\text{Sökt: sträckan }s'),
            (AREA, r'$$s=60\ \mathrm{km/h}\cdot\frac{5}{60}\ \mathrm h=5\ \mathrm{km}')], '5 km.'),
     '<p>Gör om minuterna till timmar.</p>', P, svar=(5, 'km', 2))

kort('3.874', 3, 'vt_diagram', SV, 'stoppsträcka med reaktionstid', 3,
     p('Elin kör bil i 90 km/h när en älg plötsligt kliver ut på vägen. Figuren visar bilens fart från det ögonblick hon ser älgen.') +
     diagram(7, 1, 0, 30, 5, 'v (m/s)', [([(0, 25), (1, 25), (6, 0), (7, 0)], BLA, False)],
             'v-t-diagram: farten är 25 m/s från 0 till 1 s och minskar sedan jämnt till 0 vid 6 s.') +
     p('Hur lång sträcka kör bilen innan den står stilla?'),
     facit([gs(r'v_0=25\ \mathrm{m/s}\ \text{under reaktionstiden }1\ \mathrm s', r'\text{inbromsning från 25 m/s till 0 under 1–6 s}', r'\text{Sökt: stoppsträckan }s'),
            ('Under reaktionstiden är farten konstant: ' + r'\(s=v\cdot t\)', r'$$s_1=25\cdot1\ \mathrm m=25\ \mathrm m'),
            (AREAT, r'$$s_2=\frac{25\cdot5}{2}\ \mathrm m=62{,}5\ \mathrm m'),
            ('Lägg ihop', r'$$s=25+62{,}5\ \mathrm m=87{,}5\ \mathrm m\approx 88\ \mathrm m')], '88 m.'),
     '<p>Bilen fortsätter med full fart under reaktionstiden.</p>', PL, svar=(87.5, 'm', 2))
kort('3.875', 3, 'vt_diagram', SV, 'sprinterns tid på 100 m', 3,
     p('En sprinter springer 100 m. Hennes fart under loppet visas i figuren.') +
     diagram(14, 1, 0, 12, 2, 'v (m/s)', [([(0, 0), (4, 10), (14, 10)], BLA, False)],
             'v-t-diagram: farten ökar jämnt från 0 till 10 m/s under 0–4 s och är sedan konstant 10 m/s.', xetikett=2) +
     p('Hur lång tid tar det för henne att springa 100 m?'),
     facit([gs(r'\text{accelerationen till }10\ \mathrm{m/s}\ \text{tar }4\ \mathrm s', r's=100\ \mathrm m', r'\text{Sökt: tiden }t'),
            (AREAT, r'$$s_1=\frac{10\cdot4}{2}\ \mathrm m=20\ \mathrm m'),
            (r'Resten springer hon med konstant fart: \(t=\dfrac{s}{v}\)', r'$$t_2=\frac{100-20}{10}\ \mathrm s=8\ \mathrm s'),
            ('Lägg ihop tiderna', r'$$t=4+8\ \mathrm s=12\ \mathrm s')], '12 s.'),
     '<p>Hur långt har hon sprungit när farten blir konstant?</p>', PL, svar=(12, 's', 2))

ritkort('3.877', 3, 'vt_diagram', TV, 'rita v-t-diagram ur ett s-t-diagram för en hund', 2,
        p('En hund springer ut till en boll, stannar och nosar på den och springer sedan tillbaka. Figuren visar ett s-t-diagram för hunden.') +
        diagram(10, 1, 0, 14, 2, 's (m)', [([(0, 0), (4, 12), (7, 12), (10, 0)], BLA, False)],
                's-t-diagram: läget ökar från 0 till 12 m under 0–4 s, är 12 m till 7 s och minskar till 0 vid 10 s.') +
        p('Rita motsvarande v-t-diagram.'),
        facit([(r'Hastigheten är lutningen i s-t-diagrammet: \(v=\dfrac{\Delta s}{\Delta t}\)',
                r'$$v_1=\frac{12-0}{4}\ \mathrm{m/s}=3\ \mathrm{m/s},\qquad v_2=0,\qquad v_3=\frac{0-12}{10-7}\ \mathrm{m/s}=-4\ \mathrm{m/s}'),
               ('Rita hastigheten för varje del',
                ['Hastigheten är konstant i varje del, så v-t-diagrammet består av tre horisontella linjer. Tillbakavägen ger negativ hastighet.',
                 diagram(10, 1, -5, 4, 1, 'v (m/s)', [([(0, 3), (4, 3), (4, 0), (7, 0), (7, -4), (10, -4)], BLA, False)],
                         'v-t-diagram: hastigheten är 3 m/s under 0–4 s, 0 under 4–7 s och −4 m/s under 7–10 s.').replace('<span class="fig">', '<div class="fig">').replace('</span>', '</div>')])],
              'Tre horisontella linjer: 3 m/s under 0–4 s, 0 under 4–7 s och −4 m/s under 7–10 s.'),
        '<p>Hur stor är lutningen i varje del av s-t-diagrammet?</p>', '(2/0/0)')
ritkort('3.878', 3, 'vt_diagram', TV, 'rita v-t-diagram för en boll som kastas upp och fångas', 3,
        p('Noah kastar en boll rakt uppåt med farten 15 m/s och fångar den på samma höjd. Rita ett v-t-diagram för bollen från kastet tills han fångar den, där uppåt räknas positivt. Bortse från luftmotståndet.'),
        facit([gs(r'v_0=15\ \mathrm{m/s}\ \text{uppåt},\quad a=-9{,}82\ \mathrm{m/s^2}', r'\text{Uppåt räknas positivt.}', r'\text{Sökt: v-t-diagrammet}'),
               (r'Tiden till högsta punkten: \(v=v_0+at\)', r'$$0=15-9{,}82\,t\quad\Rightarrow\quad t=\frac{15}{9{,}82}\ \mathrm s\approx1{,}53\ \mathrm s'),
               ('Bollen fångas på samma höjd', ['Rörelsen upp och ned är symmetrisk, så bollen fångas efter 2 · 1,53 s ≈ 3,05 s med hastigheten −15 m/s.',
                                                r'$$v=15-9{,}82\cdot3{,}05\ \mathrm{m/s}\approx-15\ \mathrm{m/s}']),
               ('Rita en rät linje med lutningen −9,82 m/s²',
                ['Linjen går från 15 m/s vid t = 0, skär t-axeln vid 1,53 s och slutar vid −15 m/s när t = 3,05 s.',
                 diagram(3.5, 0.5, -15, 15, 5, 'v (m/s)', [([(0, 15), (30 / 9.82, -15)], BLA, False)],
                         'v-t-diagram: rät linje från 15 m/s vid 0 s till −15 m/s vid 3,05 s.').replace('<span class="fig">', '<div class="fig">').replace('</span>', '</div>')])],
              'En rät linje från 15 m/s vid t = 0 till −15 m/s vid t ≈ 3,1 s, som skär t-axeln vid 1,5 s.'),
        '<p>Vilken acceleration har bollen hela tiden, både på väg upp och ned?</p>', '(0/2/0)', niva='C')


# ======================== Newtons första lag (kap 4) ========================
Fig, pil_svg = KF.Fig, KF.pil_svg


def bage(cx, cy, r, v0, v1, txt, tx, ty):
    """Vinkelbåge (grader moturs från positiva x-axeln, y uppåt) som Bézierkurva, med etikett."""
    pts = []
    n = 8
    for i in range(n + 1):
        v = math.radians(v0 + (v1 - v0) * i / n)
        pts.append((cx + r * math.cos(v), cy - r * math.sin(v)))
    d = f'M {pts[0][0]:.1f} {pts[0][1]:.1f} ' + ' '.join(f'L {x:.1f} {y:.1f}' for x, y in pts[1:])
    return f'<path d="{d}" fill="none" stroke="#526777" stroke-width="1.5"/>' + KF.text(tx, ty, txt, '#526777', 15, vikt='normal')


class Plan:
    """Lokala koordinater på ett lutande plan: u längs planet uppåt, w vinkelrätt ut från planet."""

    def __init__(self, ox, oy, grader):
        self.o, self.t = (ox, oy), math.radians(grader)
        self.eu = (math.cos(self.t), -math.sin(self.t))
        self.ew = (-math.sin(self.t), -math.cos(self.t))

    def P(self, u, w=0):
        return (self.o[0] + u * self.eu[0] + w * self.ew[0], self.o[1] + u * self.eu[1] + w * self.ew[1])

    def V(self, a, b=0):
        return (a * self.eu[0] + b * self.ew[0], a * self.eu[1] + b * self.ew[1])


def los_normalkraft(fig, plan, Nlen, px, py):
    """Lägger normalkraften N vinkelrätt mot planet där momentet kring (px, py) blir noll."""
    dx, dy = plan.V(0, Nlen)
    m0 = fig.moment(px, py)
    x0, y0 = plan.P(0)
    m_u0 = (x0 - px) * dy - (y0 - py) * dx
    x1, y1 = plan.P(1)
    m_u1 = (x1 - px) * dy - (y1 - py) * dx
    u = -(m0 + m_u0) / (m_u1 - m_u0)
    return u, plan.P(u), (dx, dy)


# ---- Figurer till ritkorten
def fig_kasse(med_krafter):
    f = Fig(360, 320)
    f.poly([(140, 150), (220, 150), (228, 262), (132, 262)], fyll='#f6e7c8')
    f.bana('M 155 150 C 155 98, 205 98, 205 150', w=3)
    f.add('<ellipse cx="180" cy="106" rx="26" ry="13" fill="#f1c9a5" stroke="#203746" stroke-width="2"/>')
    f.linje(200, 98, 250, 70, '#203746', 10)
    if med_krafter:
        f.kraft('Fg', 180, 206, 0, 75, KF.FG)
        f.kraft('F', 180, 112, 0, -75, KF.FX)
        f.jamvikt(180, 206)
    return f


def fig_magnet(med_krafter):
    f = Fig(360, 260)
    f.add('<rect x="150" y="8" width="26" height="244" fill="#dfe6ec" stroke="#203746" stroke-width="2"/>')
    f.lada(176, 100, 40, 60, fyll='#e8a6a0')
    f.etikett(84, 238, 'kylskåpsdörr', stl=14)
    f.linje(128, 226, 150, 214, '#526777', 1.2)
    if med_krafter:
        f.kraft('Fg', 196, 130, 0, 55, KF.FG)
        f.kraft('f', 176, 110, 0, -55, KF.FF, 168, 62, 'end')
        f.kraft('Fmagnet', 196, 130, -80, 0, KF.FX, 108, 118, 'end')
        # Normalkraftens angreppspunkt väljs så att momentet blir noll (FELMONSTER 2026-10-25).
        m = f.moment(196, 130)
        yN = 130 + m / 80
        f.kraft('N', 176, yN, 80, 0, KF.FN)
        f.jamvikt(196, 130)
    return f


def fig_rullband(med_krafter):
    pl = Plan(70, 300, 25)
    f = Fig(460, 340)
    f.add(f'<rect x="0" y="312" width="460" height="28" fill="#f3f7fa"/>')
    f.linje(0, 312, 460, 312, KF.MARK)
    f.poly([pl.P(-40, 0), pl.P(340, 0), pl.P(340, -16), pl.P(-40, -16)], fyll='#9aa9b6')
    for u in (-30, 330):
        x, y = pl.P(u, -8)
        f.cirkel(x, y, 7, fyll='#dfe6ec', w=1.5)
    f.poly([pl.P(150, 0), pl.P(230, 0), pl.P(230, 60), pl.P(150, 60)], fyll='#d8b98a')
    x1, y1 = pl.P(140, 92)
    x2, y2 = pl.P(240, 92)
    if not med_krafter:
        f.pil(x1, y1, x2, y2, KF.MARK, 2.5)
        f.etikett(x2 + 12, y2 - 4, 'v', stl=16, anchor='start')
    if med_krafter:
        cx, cy = pl.P(190, 30)
        F = 100
        f.kraft('Fg', cx, cy, 0, F, KF.FG)
        fx, fy = pl.P(190, 0)
        dx, dy = pl.V(F * math.sin(pl.t))
        f.kraft('f', fx, fy, dx, dy, KF.FF, fx + dx + 8, fy + dy + 26, 'start')
        u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, F * math.cos(pl.t), cx, cy)
        assert 150 < u < 230, u
        f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx - 10, ny + ndy - 6, 'end')
        f.jamvikt(cx, cy)
    return f


def fig_kalke(med_krafter):
    pl = Plan(40, 250, 20)
    f = Fig(460, 320)
    f.poly([pl.P(-60, 0), pl.P(420, 0), (pl.P(420, 0)[0], 320), (pl.P(-60, 0)[0], 320)], fyll='#f3f7fa', farg=KF.MARK, klipp=True)
    # kälke: medar och sits
    f.bana('M {:.1f} {:.1f} L {:.1f} {:.1f} Q {:.1f} {:.1f} {:.1f} {:.1f}'.format(*pl.P(120, 2), *pl.P(220, 2), *pl.P(238, 2), *pl.P(236, 16)), w=3)
    f.poly([pl.P(126, 10), pl.P(222, 10), pl.P(222, 34), pl.P(126, 34)], fyll='#c97b4a')
    # träd högre upp i backen
    tx, ty = pl.P(380, 0)
    f.add(f'<rect x="{tx - 7:.1f}" y="{ty - 70:.1f}" width="14" height="72" fill="#8a6a4a"/>'
          f'<circle cx="{tx:.1f}" cy="{ty - 84:.1f}" r="30" fill="#7fb07a" stroke="#203746" stroke-width="1.5"/>')
    rx, ry = pl.P(222, 26)
    ex, ey = pl.P(373, 26)
    f.linje(rx, ry, ex, ey, '#203746', 2)
    if med_krafter:
        cx, cy = pl.P(174, 20)
        F = 100
        f.kraft('Fg', cx, cy, 0, F, KF.FG, cx + 10, cy + F - 4, 'start')
        dx, dy = pl.V(F * math.sin(pl.t))
        f.kraft('S', rx, ry, dx, dy, KF.FS, rx + dx + 4, ry + dy - 10, 'start')
        u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, F * math.cos(pl.t), cx, cy)
        assert 120 < u < 222, u
        f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx - 10, ny + ndy - 4, 'end')
        f.jamvikt(cx, cy)
    return f


def fig_pulka(med_krafter):
    pl = Plan(40, 260, 20)
    f = Fig(480, 330)
    f.poly([pl.P(-40, 0), pl.P(440, 0), (pl.P(440, 0)[0], 330), (pl.P(-40, 0)[0], 330)], fyll='#f3f7fa', farg=KF.MARK)
    # pulka längs backen och ett barn som sitter längst fram (nedför backen ligger åt vänster)
    f.poly([pl.P(170, 0), pl.P(280, 0), pl.P(286, 24), pl.P(164, 24)], fyll='#d9534f')
    bx, by = pl.P(184, 50)
    f.add(f'<rect x="{bx - 12:.1f}" y="{by - 24:.1f}" width="24" height="44" rx="9" fill="#5b9bd5" stroke="#203746" stroke-width="2"/>')
    f.cirkel(bx, by - 36, 12, fyll='#f1c9a5')
    if not med_krafter:
        x1, y1 = pl.P(150, 130)
        x2, y2 = pl.P(60, 130)
        f.pil(x1, y1, x2, y2, KF.MARK, 2.5)
        f.etikett(x2 - 10, y2 + 4, 'v', stl=16, anchor='end')
    if med_krafter:
        F = 130
        cx, cy = pl.P(214, 28)
        f.kraft('Fg', cx, cy, 0, F, KF.FG, cx + 10, cy + F - 4, 'start')
        Fl = 18
        fr = F * math.sin(pl.t) - Fl
        lx, ly = bx + 12, by - 6
        dx, dy = pl.V(Fl)
        f.kraft('Fluft', lx, ly, dx, dy, KF.FX, lx + dx + 8, ly + dy - 6, 'start')
        fx, fy = pl.P(240, 0)
        dx, dy = pl.V(fr)
        tx, ty = pl.P(256, -20)
        f.kraft('f', fx, fy, dx, dy, KF.FF, tx, ty, 'middle')
        u, (nx, ny), (ndx, ndy) = los_normalkraft(f, pl, F * math.cos(pl.t), cx, cy)
        assert 170 < u < 280, u
        f.kraft('N', nx, ny, ndx, ndy, KF.FN, nx + ndx + 8, ny + ndy - 2, 'start')
        f.jamvikt(cx, cy)
    return f


def fig_bat(med_krafter):
    f = Fig(480, 290)
    f.add('<rect x="0" y="196" width="480" height="94" fill="#dbeefa"/>')
    f.linje(0, 196, 480, 196, '#7fa7c4', 2)
    f.add('<rect x="0" y="152" width="74" height="12" fill="#c9a87a" stroke="#203746" stroke-width="1.5"/>'
          '<rect x="10" y="164" width="10" height="126" fill="#a5845a"/><rect x="54" y="164" width="10" height="126" fill="#a5845a"/>'
          '<rect x="58" y="140" width="10" height="12" fill="#5b6773"/>')
    f.etikett(36, 136, 'brygga', stl=13)
    f.poly([(108, 158), (340, 158), (318, 214), (134, 214)])
    f.lada(176, 120, 96, 38, fyll='#dfe6ec')
    f.linje(64, 146, 112, 152, '#203746', 2)
    if not med_krafter:
        for y in (60, 86):
            f.pil(300, y, 380, y, KF.MARK, 2)
        f.etikett(410, 78, 'vind', stl=15)
    if med_krafter:
        f.kraft('Fg', 224, 184, 0, 80, KF.FG, 234, 268, 'start')
        f.kraft('Flyft', 224, 184, 0, -80, KF.FN, 234, 110, 'start')
        f.kraft('Fvind', 280, 152, 60, 0, KF.FX)
        f.kraft('S', 112, 152, -60, 0, KF.FS, 88, 186, 'middle')
        f.jamvikt(224, 184)
    return f


def fig_bat_krafter():
    f = Fig(460, 140)
    f.add('<rect x="0" y="82" width="460" height="58" fill="#dbeefa"/>')
    f.poly([(120, 46), (330, 46), (310, 90), (140, 90)])
    f.lada(170, 14, 90, 32, fyll='#dfe6ec')
    f.kraft('2,4 kN', 330, 62, 96, 0, KF.FX, 420, 46, 'middle')
    f.kraft('1,9 kN', 120, 62, -76, 0, KF.FF, 60, 52, 'middle')
    return f


def fig_lada_drag_upp():
    f = Fig(380, 260)
    f.mark(220)
    f.lada(140, 140, 100, 80, fyll='#d8b98a')
    f.linje(190, 140, 190, 60, '#203746', 2)
    f.add('<ellipse cx="190" cy="52" rx="16" ry="11" fill="#f1c9a5" stroke="#203746" stroke-width="2"/>')
    f.pil(214, 120, 214, 64, KF.FX, 3)
    f.etikett(250, 96, '40 N', farg=KF.FX, stl=16)
    f.etikett(190, 186, '10 kg', farg='#203746', stl=15)
    return f


def fig_resvaska():
    f = Fig(420, 250)
    f.mark(210)
    f.lada(120, 120, 110, 80, fyll='#5b9bd5', rx=8)
    for x in (140, 210):
        f.cirkel(x, 203, 7, fyll='#5b6773', w=1.5)
    v = math.radians(30)
    x0, y0 = 230, 126
    x1, y1 = x0 + 150 * math.cos(v), y0 - 150 * math.sin(v)
    f.linje(x0, y0, x1, y1, '#203746', 3)
    f.linje(x0, y0, x0 + 150, y0, '#526777', 1.2, '4 4')
    f.pil(x0 + 20 * math.cos(v), y0 - 20 * math.sin(v), x0 + 110 * math.cos(v), y0 - 110 * math.sin(v), KF.FX, 3)
    f.etikett(x0 + 52, y0 - 58, '60 N', farg=KF.FX, stl=16)
    f.add(bage(x0, y0, 52, 0, 30, '30°', x0 + 74, y0 - 8))
    return f


def fig_lada_sned():
    f = Fig(420, 250)
    f.mark(210)
    f.lada(110, 130, 110, 80, fyll='#d8b98a')
    f.etikett(165, 176, '20 kg', farg='#203746', stl=15)
    v = math.radians(25)
    x0, y0 = 220, 150
    f.linje(x0, y0, x0 + 170 * math.cos(v), y0 - 170 * math.sin(v), '#203746', 2.5)
    f.linje(x0, y0, x0 + 160, y0, '#526777', 1.2, '4 4')
    f.pil(x0 + 20 * math.cos(v), y0 - 20 * math.sin(v), x0 + 115 * math.cos(v), y0 - 115 * math.sin(v), KF.FX, 3)
    f.etikett(x0 + 56, y0 - 52, '80 N', farg=KF.FX, stl=16)
    f.add(bage(x0, y0, 60, 0, 25, '25°', x0 + 84, y0 - 8))
    return f


def fig_bat_ovanifran():
    f = Fig(460, 260)
    f.add('<rect x="0" y="0" width="460" height="260" fill="#dbeefa"/>')
    f.add('<path d="M 150 130 Q 190 96 260 110 L 330 130 L 260 150 Q 190 164 150 130 Z" fill="#edf4f8" stroke="#203746" stroke-width="2"/>')
    v = math.radians(30)
    for s in (1, -1):
        x1, y1 = 330 + 120 * math.cos(v), 130 - s * 120 * math.sin(v)
        f.linje(330, 130, x1, y1, '#203746', 2)
        f.add(f'<rect x="{x1 - 14:.1f}" y="{y1 - 9:.1f}" width="28" height="18" rx="4" fill="#9aa9b6" stroke="#203746" stroke-width="1.5"/>')
    f.linje(330, 130, 450, 130, '#526777', 1.2, '4 4')
    f.add(bage(330, 130, 58, 0, 30, '30°', 410, 112))
    f.add(bage(330, 130, 58, -30, 0, '30°', 410, 160))
    f.pil(130, 196, 230, 196, KF.MARK, 2)
    f.etikett(180, 222, 'färdriktning', stl=14)
    return f


RJ = 'Rita krafter vid jämvikt'
FRI = 'Frilägg kroppen: rita bara krafter som verkar på den'

kort('4.1300', 4, 'newton1', KJ, 'bromsande krafter på ett släp', 1,
     p('En bil drar ett släp med konstant fart på en rak och plan väg. Dragkraften från bilen på släpet är 1,2 kN. Hur stora är de krafter som bromsar släpet tillsammans?'),
     facit([(N1, 'Släpet har konstant fart rakt fram, så krafterna framåt och bakåt tar ut varandra.'),
            ('Sätt de bromsande krafterna lika med dragkraften', r'$$F_{\text{broms}}=F_{\text{drag}}=1{,}2\ \mathrm{kN}')], '1,2 kN.'),
     '<p>Vad gäller för den resulterande kraften när farten är konstant?</p>', B, svar=(1.2, 'kN', 2))
kort('4.1301', 4, 'newton1', KJ, 'resulterande kraft på en motorbåt', 1,
     p('Figuren visar de horisontella krafterna på en motorbåt som kör rakt fram.') + fig_bat_krafter().svg(
         'En motorbåt. Propellern ger 2,4 kN framåt åt höger och vattnet bromsar med 1,9 kN åt vänster.', krafter=True) +
     p('Hur stor är den resulterande kraften på båten?'),
     facit([(r'Resulterande kraft längs en linje: \(F_{\text{res}}=F_1-F_2\)', 'Krafterna är motriktade, så den mindre dras från den större.'),
            ('Sätt in värdena', [r'$$F_{\text{res}}=2{,}4\ \mathrm{kN}-1{,}9\ \mathrm{kN}=0{,}5\ \mathrm{kN}',
                                 'Den resulterande kraften är riktad framåt, så båten ökar farten.'])], '0,5 kN framåt.'),
     '<p>Krafterna är motriktade.</p>', P, svar=(0.5, 'kN', 2))
kort('4.1302', 4, 'newton1', KJ, 'hockeypuck med konstant hastighet', 1,
     p('En hockeypuck glider rakt fram med konstant hastighet på helt slät is. Vilket påstående stämmer?'),
     facit([(N1, 'Hastigheten är konstant, så den resulterande kraften är noll.'),
            ('Vilka krafter verkar?', 'Tyngdkraften nedåt och normalkraften från isen uppåt tar ut varandra. Ingen kraft behövs framåt för att pucken ska fortsätta glida.')],
           'Den resulterande kraften på pucken är noll.'),
     '<p>Vad säger Newtons första lag om ett föremål med konstant hastighet?</p>', B,
     alt=[A('Den resulterande kraften på pucken är noll.', True, 'Rätt. Konstant hastighet betyder kraftjämvikt.'),
          A('En kraft framåt håller pucken i rörelse.', False, 'Ingen kraft behövs för att hålla en konstant hastighet. Kraften från klubban upphörde när pucken lämnade den.'),
          A('Den resulterande kraften är riktad framåt.', False, 'Då skulle pucken öka farten. Farten är konstant.'),
          A('Inga krafter alls verkar på pucken.', False, 'Tyngdkraften och normalkraften från isen verkar, men de tar ut varandra.')])
kort('4.1303', 4, 'newton1', KJ, 'luftmotstånd på en fallskärmshoppare med konstant fart', 1,
     p('En fallskärmshoppare med utlöst skärm sjunker mot marken med konstant fart. Hur stort är luftmotståndet på hopparen och skärmen?'),
     facit([(N1, 'Farten är konstant, så den resulterande kraften är noll.'),
            ('Jämför de två krafterna', r'$$F_{\text{luft}}=F_g')], 'Lika stort som tyngdkraften.'),
     '<p>Vad gäller för krafterna när farten inte ändras?</p>', B,
     alt=[A('Lika stort som tyngdkraften', True, 'Rätt. Konstant fart betyder att krafterna tar ut varandra.'),
          A('Större än tyngdkraften', False, 'Då skulle den resulterande kraften vara riktad uppåt, och farten skulle minska.'),
          A('Mindre än tyngdkraften', False, 'Då skulle den resulterande kraften vara riktad nedåt, och farten skulle öka.'),
          A('Noll', False, 'Luften bromsar alltid en fallskärm som rör sig genom den.')])
kort('4.1304', 4, 'newton1', KJ, 'lyftkraft på en dykare som svävar', 1,
     p('En dykare med utrustning har massan 95 kg och svävar stilla under vattnet. Hur stor lyftkraft verkar på dykaren?'),
     facit([gs(r'm=95\ \mathrm{kg}', r'\text{Dykaren svävar stilla.}', r'\text{Sökt: lyftkraften }F_{\text{lyft}}'),
            (N1, r'$$F_{\text{lyft}}=F_g'),
            (TYN, r'$$F_{\text{lyft}}=95\cdot9{,}82\ \mathrm N\approx 930\ \mathrm N')], '930 N.'),
     '<p>Vilken kraft tar ut lyftkraften?</p>', P, svar=(95 * G, 'N', 2))
kort('4.1312', 4, 'newton1', KJ, 'i vilken situation är kraftresultanten noll', 1,
     p('I vilken av situationerna är den resulterande kraften noll?'),
     facit([(N1, 'Den resulterande kraften är noll bara när hastigheten är konstant, både till storlek och riktning.'),
            ('Pröva situationerna', 'Cyklisten har konstant fart rakt fram. Hissen och stenen ökar farten, och bilen minskar den.')],
           'Cyklisten som rullar med konstant fart på en rak väg.'),
     '<p>Leta efter den situation där hastigheten inte ändras.</p>', B,
     alt=[A('En cyklist som rullar med konstant fart på en rak väg', True, 'Rätt. Konstant hastighet ger kraftjämvikt.'),
          A('En hiss som börjar åka uppåt', False, 'Hissen ökar farten, så den resulterande kraften är riktad uppåt.'),
          A('En sten som just har släppts från en bro', False, 'Stenen faller med ökande fart. Tyngdkraften är inte balanserad.'),
          A('En bil som bromsar vid ett rödljus', False, 'Farten minskar, så den resulterande kraften är riktad bakåt.')])

kort('4.1305', 4, 'newton1', KJ, 'massan hos en varmluftsballong som svävar', 2,
     p('En varmluftsballong svävar på konstant höjd. Lyftkraften på ballongen är 9,6 kN. Vilken massa har ballongen med korg och passagerare?'),
     facit([gs(r'F_{\text{lyft}}=9{,}6\ \mathrm{kN}=9600\ \mathrm N', r'\text{Ballongen svävar stilla.}', r'\text{Sökt: massan }m'),
            (N1, r'$$F_g=F_{\text{lyft}}=9600\ \mathrm N'),
            (TYN + ', lös ut \\(m\\)', r'$$m=\frac{F_g}{g}=\frac{9600}{9{,}82}\ \mathrm{kg}\approx 980\ \mathrm{kg}')], '980 kg.'),
     '<p>Hur stor är tyngdkraften på ballongen?</p>', P, svar=(9600 / G, 'kg', 2))
kort('4.1306', 4, 'newton1', KJ, 'normalkraft när någon drar uppåt i en låda', 2,
     p('Ali drar rakt uppåt i en låda med kraften 40 N, men lådan står kvar på golvet. Lådan har massan 10 kg.') + fig_lada_drag_upp().svg(
         'En låda med massan 10 kg står på golvet. Ett snöre från lådans ovansida dras rakt uppåt med 40 N.') +
     p('Hur stor är normalkraften från golvet på lådan?'),
     facit([gs(r'm=10\ \mathrm{kg},\quad F=40\ \mathrm N\ \text{uppåt}', r'\text{Lådan står stilla.}', r'\text{Sökt: normalkraften }N'),
            (TYN, r'$$F_g=10\cdot9{,}82\ \mathrm N=98{,}2\ \mathrm N'),
            (N1 + r': \(N+F=F_g\)', r'$$N=F_g-F=98{,}2-40\ \mathrm N\approx 58\ \mathrm N')], '58 N.'),
     '<p>Två krafter verkar uppåt på lådan.</p>', P, svar=(10 * G - 40, 'N', 2))
kort('4.1307', 4, 'newton1', KJ, 'friktion på en resväska som dras snett', 2,
     p('Klara drar sin resväska med konstant fart över ett horisontellt golv. Kraften i handtaget är 60 N och bildar 30° med golvet.') +
     fig_resvaska().svg('En resväska på hjul dras åt höger i ett handtag med kraften 60 N, 30 grader över golvet.') +
     p('Hur stor är friktionskraften på resväskan?'),
     facit([gs(r'F=60\ \mathrm N,\quad \alpha=30^\circ', r'\text{Farten är konstant.}', r'\text{Sökt: friktionskraften }f'),
            (r'Den horisontella komposanten: \(F_x=F\cos\alpha\)', r'$$F_x=60\cdot\cos30^\circ\ \mathrm N\approx 52\ \mathrm N'),
            (N1 + r': \(f=F_x\)', r'$$f\approx 52\ \mathrm N')], '52 N.'),
     '<p>Vilken komposant av dragkraften är parallell med golvet?</p>', P, svar=(60 * math.cos(math.radians(30)), 'N', 2))
kort('4.1308', 4, 'newton1', KJ, 'luftmotstånd på en skidåkare som dras av en snöskoter', 2,
     p('En snöskoter drar en skidåkare med konstant fart över en frusen sjö. Repet är horisontellt och drar med 85 N, och friktionen mot snön är 60 N. Hur stort är luftmotståndet på skidåkaren?'),
     facit([gs(r'F_{\text{rep}}=85\ \mathrm N\ \text{framåt},\quad f=60\ \mathrm N\ \text{bakåt}', r'\text{Farten är konstant.}', r'\text{Sökt: luftmotståndet }F_{\text{luft}}'),
            (N1 + r': \(F_{\text{rep}}=f+F_{\text{luft}}\)', r'$$F_{\text{luft}}=85-60\ \mathrm N=25\ \mathrm N')], '25 N.'),
     '<p>Två krafter bromsar skidåkaren.</p>', P, svar=(25, 'N', 2))
kort('4.1309', 4, 'newton1', KJ, 'snöre med boll i en buss med konstant hastighet', 2,
     p('En boll hänger i ett snöre från taket i en buss. Bussen kör med konstant hastighet på en rak väg. Hur hänger snöret?'),
     facit([(N1, 'Bollen följer med bussen och har samma konstanta hastighet. Den resulterande kraften på bollen är därför noll.'),
            ('Två krafter verkar på bollen', 'Tyngdkraften verkar rakt nedåt. Snörkraften måste då peka rakt uppåt för att ta ut den, så snöret hänger vertikalt.')],
           'Rakt nedåt.'),
     '<p>Vilken resulterande kraft har bollen när hastigheten är konstant?</p>', B,
     alt=[A('Rakt nedåt', True, 'Rätt. Vid konstant hastighet är kraftresultanten noll, så snörkraften pekar rakt uppåt.'),
          A('Snett bakåt', False, 'Snöret lutar bakåt bara när bussen ökar farten.'),
          A('Snett framåt', False, 'Snöret lutar framåt när bussen bromsar.'),
          A('Det beror på hur fort bussen kör.', False, 'Vid konstant hastighet är kraftresultanten noll oavsett farten.')])

kort('4.1310', 4, 'newton1', KJ, 'normalkraft på en låda som dras snett uppåt', 3,
     p('En låda med massan 20 kg dras med konstant fart över ett golv. Kraften är 80 N och bildar 25° med golvet.') +
     fig_lada_sned().svg('En låda med massan 20 kg dras åt höger med ett snöre som drar med 80 N, 25 grader över golvet.') +
     p('Hur stor är normalkraften från golvet på lådan?'),
     facit([gs(r'm=20\ \mathrm{kg},\quad F=80\ \mathrm N,\quad \alpha=25^\circ', r'\text{Farten är konstant.}', r'\text{Sökt: normalkraften }N'),
            (TYN, r'$$F_g=20\cdot9{,}82\ \mathrm N=196{,}4\ \mathrm N'),
            (r'Den vertikala komposanten: \(F_y=F\sin\alpha\)', r'$$F_y=80\cdot\sin25^\circ\ \mathrm N\approx 33{,}8\ \mathrm N'),
            (N1 + r' i vertikal led: \(N+F_y=F_g\)', r'$$N=196{,}4-33{,}8\ \mathrm N\approx 160\ \mathrm N')], '160 N.'),
     '<p>Snöret lyfter lite i lådan.</p>', PL, svar=(20 * G - 80 * math.sin(math.radians(25)), 'N', 2))
kort('4.1311', 4, 'newton1', SJ, 'två bogserlinor med vinkel mot färdriktningen', 3,
     p('Två bogserbåtar drar en pråm med konstant fart. Linorna bildar 30° med färdriktningen åt var sitt håll, och vattnet bromsar pråmen med 1,5 kN. Figuren visar situationen ovanifrån.') +
     fig_bat_ovanifran().svg('Pråmen ovanifrån. Två linor från pråmens för går till två bogserbåtar, 30 grader på var sin sida om färdriktningen.') +
     p('Hur stor är kraften i varje lina?'),
     facit([gs(r'\alpha=30^\circ\ \text{för varje lina}', r'F_{\text{vatten}}=1{,}5\ \mathrm{kN}=1500\ \mathrm N', r'\text{Sökt: kraften }S\text{ i en lina}'),
            ('Komposanterna åt sidan tar ut varandra', 'Linorna är symmetriska, så bara komposanterna längs färdriktningen ger en resulterande kraft.'),
            (N1 + r': \(2S\cos\alpha=F_{\text{vatten}}\)', r'$$S=\frac{1500}{2\cos30^\circ}\ \mathrm N\approx 870\ \mathrm N')], '870 N.'),
     '<p>Dela upp linkrafterna i komposanter längs färdriktningen och åt sidan.</p>', PL,
     svar=(1500 / (2 * math.cos(math.radians(30))), 'N', 2))

ritkort('4.1320', 4, 'newton1', (RJ, 'ritakrafter__kasse_i_handen'), 'krafter på en kasse som hålls stilla', 1,
        p('Mira håller en kasse med matvaror stilla i handen.') + fig_kasse(False).svg('En kasse som hänger stilla i en hand.') +
        p('Rita av figuren och sätt ut alla krafter på kassen med namn.'),
        facit([(FRI, ['Två föremål påverkar kassen: jorden drar den nedåt, och handen håller den uppåt genom handtagen.',
                      fig_kasse(True).svg('Kassen med tyngdkraften Fg nedåt från tyngdpunkten och kraften F från handen uppåt vid handtagen.', facit=True)]),
               (N1 + r': \(F=F_g\)', 'Kassen hänger stilla, så kraften från handen är lika stor som tyngdkraften.')],
              'Tyngdkraften Fg nedåt och kraften F från handen uppåt, lika stora.'),
        '<p>Vilka föremål har kontakt med kassen eller drar i den?</p>', '(1/0/0)')
ritkort('4.1321', 4, 'newton1', (RJ, 'ritakrafter__magnet_pa_kylskap'), 'krafter på en magnet på en kylskåpsdörr', 2,
        p('En magnet sitter fast på en vertikal kylskåpsdörr utan att glida.') + fig_magnet(False).svg('En magnet på en vertikal kylskåpsdörr, sedd från sidan.') +
        p('Rita av figuren och sätt ut alla krafter på magneten med namn. Vilken kraft hindrar magneten från att glida ned?'),
        facit([(FRI, ['Jorden drar magneten nedåt. Dörren drar magneten mot sig med en magnetisk kraft, trycker tillbaka med en normalkraft och håller den uppe med friktion.',
                      fig_magnet(True).svg('Magneten med fyra krafter: Fg nedåt, friktionen f uppåt längs dörren, den magnetiska kraften mot dörren och normalkraften N från dörren.', facit=True)]),
               (N1 + ' i båda riktningarna', r'$$f=F_g\qquad N=F_{\text{magnet}}'),
               ('Vilken kraft hindrar glidningen?', 'Friktionskraften från dörren, riktad uppåt längs dörren. Den magnetiska kraften är horisontell och kan inte själv bära tyngden, men den trycker magneten mot dörren så att friktionen blir tillräckligt stor.')],
              'Fyra krafter: tyngdkraft, friktion, magnetisk kraft och normalkraft. Friktionen hindrar magneten från att glida ned.'),
        '<p>Den magnetiska kraften är horisontell. Vilken kraft verkar då uppåt?</p>', '(2/0/0)')
ritkort('4.1322', 4, 'newton1', (RJ, 'ritakrafter__paket_pa_lutande_rullband'), 'krafter på ett paket på ett lutande rullband', 2,
        p('Ett paket åker med konstant fart uppför ett lutande rullband på en flygplats. Paketet glider inte på bandet.') +
        fig_rullband(False).svg('Ett paket på ett rullband som lutar uppåt åt höger. Paketet rör sig uppför bandet.') +
        p('Rita av figuren och sätt ut alla krafter på paketet med namn. Åt vilket håll pekar friktionskraften?'),
        facit([(FRI, ['Tyngdkraften verkar från paketets tyngdpunkt. Bandet ger både en normalkraft vinkelrätt mot bandet och en friktionskraft längs bandet.',
                      fig_rullband(True).svg('Paketet med tyngdkraften Fg nedåt, normalkraften N vinkelrätt ut från bandet och friktionen f uppför bandet.', facit=True)]),
               (N1 + r': \(\vec F_g+\vec N+\vec f=\vec 0\)', 'Utan friktion skulle paketet glida nedför bandet. Friktionen pekar därför uppför bandet, i rörelseriktningen.')],
              'Tyngdkraft, normalkraft och friktion. Friktionen pekar uppför bandet.'),
        '<p>Åt vilket håll skulle paketet glida om bandet vore helt halt?</p>', '(2/0/0)')
ritkort('4.1323', 4, 'newton1', (RJ, 'ritakrafter__kalke_i_rep_pa_backe'), 'krafter på en kälke som hålls av ett rep i en isig backe', 2,
        p('En kälke står stilla i en isig backe. Den hålls av ett rep som är fäst i ett träd längre upp och som är parallellt med backen. Bortse från friktionen.') +
        fig_kalke(False).svg('En kälke i en backe som lutar uppåt åt höger. Ett rep från kälkens framände går parallellt med backen till ett träd.') +
        p('Rita av figuren och sätt ut alla krafter på kälken med namn.'),
        facit([(FRI, ['Jorden drar kälken nedåt, backen trycker vinkelrätt mot ytan och repet drar längs backen.',
                      fig_kalke(True).svg('Kälken med tyngdkraften Fg nedåt, normalkraften N vinkelrätt ut från backen och repets kraft S längs backen uppåt.', facit=True)]),
               (N1 + r': \(\vec F_g+\vec N+\vec S=\vec 0\)', 'Repkraften tar ut tyngdkraftens komposant längs backen, och normalkraften tar ut komposanten vinkelrätt mot backen.')],
              'Tyngdkraft, normalkraft och repkraft.'),
        '<p>Isen är hal. Vilka föremål påverkar kälken?</p>', '(2/0/0)')
ritkort('4.1324', 4, 'newton1', (RJ, 'ritakrafter__bat_fortojd_i_vind'), 'krafter på en båt som är förtöjd i vind', 2,
        p('En motorbåt ligger stilla vid en brygga. Vinden blåser ut från bryggan, och förtöjningslinan är horisontell.') +
        fig_bat(False).svg('En motorbåt vid en brygga. En horisontell lina går från båtens för till bryggan, och vinden blåser bort från bryggan.') +
        p('Rita av figuren och sätt ut alla krafter på båten med namn.'),
        facit([(FRI, ['Jorden drar båten nedåt och vattnet ger en lyftkraft uppåt. Vinden trycker båten bort från bryggan, och linan drar den mot bryggan.',
                      fig_bat(True).svg('Båten med tyngdkraften Fg nedåt, lyftkraften uppåt, vindens kraft bort från bryggan och linans kraft S mot bryggan.', facit=True)]),
               (N1 + ' i båda riktningarna', r'$$F_{\text{lyft}}=F_g\qquad S=F_{\text{vind}}')],
              'Fyra krafter: tyngdkraft, lyftkraft, vindens kraft och linans kraft.'),
        '<p>Vilka föremål påverkar båten: jorden, vattnet, luften och något mer?</p>', '(2/0/0)')
ritkort('4.1325', 4, 'newton1', (RJ, 'ritakrafter__pulka_med_konstant_fart'), 'krafter på en pulka som glider nedför med konstant fart', 3,
        p('Ett barn åker pulka nedför en backe. En bit ned i backen har pulkan nått en konstant fart.') +
        fig_pulka(False).svg('En pulka med ett barn i en backe som lutar uppåt åt höger. Pulkan glider nedför backen, åt vänster.') +
        p('Rita av figuren och sätt ut alla krafter på pulkan och barnet med namn. Vilken av krafterna längs backen är störst?'),
        facit([(FRI, ['Jorden drar pulkan och barnet nedåt. Snön ger en normalkraft vinkelrätt mot backen och friktion uppför backen, mot rörelsen. Luften bromsar barnet och pulkan.',
                      fig_pulka(True).svg('Pulkan och barnet med tyngdkraften Fg nedåt, normalkraften N vinkelrätt ut från backen, friktionen f och luftmotståndet Fluft uppför backen.', facit=True)]),
               (N1 + r' längs backen: \(F_g\sin\alpha=f+F_{\text{luft}}\)', 'Farten är konstant, så de två bromsande krafterna tar tillsammans ut tyngdkraftens komposant nedför backen.'),
               ('Jämför krafterna längs backen', 'Tyngdkraftens komposant längs backen är störst, eftersom den är lika stor som friktionen och luftmotståndet tillsammans.')],
              'Tyngdkraft, normalkraft, friktion och luftmotstånd. Tyngdkraftens komposant längs backen är störst.'),
        '<p>Två krafter bromsar pulkan. Vad gäller för dem när farten är konstant?</p>', '(0/2/0)', niva='C')


# ======================== inläggning ========================
OMR = ('vt_diagram', 'newton1')


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in OMR:
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in OMR},
          'nivå:', {o: [sum(1 for u in NY if u['omr'] == o and u['traningsniva'] == t) for t in (1, 2, 3)] for o in OMR},
          'ritkort:', sum(1 for u in NY if u.get('spel') is False))
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_VT_NEWTON1_2026-12-06.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
