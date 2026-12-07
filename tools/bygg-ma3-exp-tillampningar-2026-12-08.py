"""Påfyllnad Ma3c/Ma3b exp_tillampningar (8 december 2026), omgång 11 i den löpande Ma3c-påfyllnaden.

Området hade bara 4 kort på nivå 1, och många av korten på nivå 2–3 var långa uppgifter med tre eller fyra delar.
Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 11, nivå 3: 5, nivå 4: 4): sätta in i modellen, tolka
konstanterna och gränsvärdet, procent per tidsenhet, halveringstid, ljus i vatten, jämföra modeller, medelvärde och
momentan förändring, linjär prognos med derivatan, avsvalning, besökare ur tabell, läkemedelsdoser, kol-14 och
tredubblingstid.

  Exponentialmodeller med e och ln 25    Derivata i exponentialmodeller 7

Kurs 1b och 1c. Alla svar räknas om här. Logg: agent/MA3_EXP_TILLAMPNINGAR_2026-12-08.md.

  python tools/bygg-ma3-exp-tillampningar-2026-12-08.py [--skriv]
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
PF = _mod('pf', 'bygg-ma3-polynomfunktioner-2026-12-07.py')
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, GRA  # noqa: E402

O.TILLAGD = TILLAGD = 'ma3 exp_tillampningar 2026-12-08'
OMR = 'exp_tillampningar'
KURS = ['1b', '1c']
FM, FD = 'Exponentialmodeller med e och ln', 'Derivata i exponentialmodeller'
DER = r'Derivatan av en exponentialfunktion: \(D\big(Ce^{kt}\big)=kCe^{kt}\)'
LN = r'Logaritmera båda leden: \(e^{x}=a\iff x=\ln a\)'
DEC = 'Svara med en decimal.'
E = math.exp
L = math.log


def r1(x):
    return round(x + 1e-9, 1)


def tgraf(f, label):
    """Avsvalningsgraf med axlarna t (min) och T (°C) och en streckad linje vid rumstemperaturen 20 °C."""
    P = H.Plot(0, 40, 0, 90, W=360, H=280).axlar(xt=[10, 20, 30, 40], yt=[20, 40, 60, 80], xlabel='t', ylabel='T', siffror=False)
    P.streck(0, 20, 40, 20, GRA, 2, '6 4')
    P.kurva(f, 0, 40)
    for v in [10, 20, 30, 40]:
        P.ut.append(H.tt(P.X(v), P.Y(0) + 18, H.tal(v), 13, halo=True))
    for v in [20, 40, 60, 80]:
        P.ut.append(H.tt(P.X(0) - 8, P.Y(v) + 4.5, H.tal(v), 13, 'end', halo=True))
    return P.svg(label)


def bygg():
    U = []

    def K(fam, tn, t, steg, svar, led, ratt, **kw):
        if '\\(' not in svar:
            svar = svar.replace('{,}', ',')
        q = O.kort(OMR, 2, KURS, fam, min(tn, 3), t, steg, svar, led, ratt, mr=kw.pop('mr', True), **kw)
        q['tillagd'] = TILLAGD
        if tn == 4:
            q.update(traningsniva=4, niva='C', poang='0/2/0', arbetsinsats=3)
        U.append(q)
        return q

    # ================================================================== nivå 1
    v = 300 * E(0.6)
    K(FM, 1, p(r'Antalet bakterier i en odling beskrivs av \(N(t)=300e^{0{,}12t}\), där \(t\) är tiden i timmar.')
      + p('Hur många bakterier finns det efter 5 timmar?'),
      [li(r'Sätt in \(t=5\) i \(N(t)=300e^{0{,}12t}\)', mt(r'N(5)=300e^{0{,}12\cdot5}=300e^{0{,}6}')),
       li(r'Räknaren: \(e^{0{,}6}\approx1{,}822\)', mt(r'N(5)\approx546{,}6'))],
      'Det finns cirka 547 bakterier.', 'Sätt in t = 5 i modellen.', round(v), tol=0.5, kg='Svara i hela bakterier.', formaga=('procedur',))

    r = r'\(N(t)=50e^{0{,}3t}\)'
    K(FM, 1, p('Fyra modeller beskriver hur en mängd förändras med tiden.') + p('Vilken mängd ökar med flest procent per tidsenhet?'),
      [li(r'I \(Ce^{kt}\) avgör \(k\) hur snabbt mängden ändras i procent', p('Startvärdet C påverkar inte den procentuella ökningen.')),
       li(r'Störst \(k\) ger störst procentuell ökning', mt(r'k=0{,}3\ \text{är störst}'))],
      r, 'Vilket tal i modellen bestämmer förändringen i procent?', r, fmt='text', mr=False, formaga=('begrepp',),
      alt=[(r'\(N(t)=200e^{0{,}1t}\)', 'Startvärdet 200 är störst, men k = 0,1 är mindre än 0,3.'),
           (r'\(N(t)=400e^{-0{,}2t}\)', 'Negativt k betyder att mängden minskar.'),
           (r, None),
           (r'\(N(t)=100e^{0{,}05t}\)', 'k = 0,05 är det minsta positiva k-värdet.')])

    v = 80 * E(-0.5)
    K(FM, 1, p(r'Massan av en isbit som smälter beskrivs av \(m(t)=80e^{-0{,}05t}\), där \(m\) är massan i gram och \(t\) tiden i minuter.')
      + p('Hur stor är massan efter 10 minuter?'),
      [li(r'Sätt in \(t=10\)', mt(r'm(10)=80e^{-0{,}05\cdot10}=80e^{-0{,}5}')),
       li(r'Räknaren: \(e^{-0{,}5}\approx0{,}607\)', mt(r'm(10)\approx48{,}5'))],
      r'Massan är \(48{,}5\) g.', 'Exponenten blir −0,05 · 10.', r1(v), tol=0.05, kg=DEC, enhet='g', formaga=('procedur',))

    v = 100 * (E(0.04) - 1)
    K(FM, 1, p(r'Antalet invånare i en kommun beskrivs av \(P(t)=24\,000e^{0{,}04t}\), där \(t\) är tiden i år.')
      + p('Med hur många procent ökar antalet invånare varje år?'),
      [li(r'Förändringsfaktorn per år är \(e^{0{,}04}\)', mt(r'P(t)=24\,000\cdot\big(e^{0{,}04}\big)^t')),
       li(r'Räknaren: \(e^{0{,}04}\approx1{,}0408\)', p('Faktorn 1,0408 betyder en ökning med 4,08 % per år.'))],
      r'Antalet ökar med \(4{,}1\) % per år.', 'Skriv om modellen på formen C · aᵗ. Vad är a?', r1(v), tol=0.05, kg=DEC, enhet='%',
      formaga=('begrepp', 'procedur'))

    g = tgraf(lambda x: 20 + 60 * E(-0.1 * x),
              'Grafen till T(t) = 20 + 60e^(−0,1t) för t mellan 0 och 40. Kurvan börjar i 80 och planar ut mot 20')
    r = r'20 °C'
    K(FM, 1, p(r'En kopp te ställs i ett rum. Teets temperatur beskrivs av \(T(t)=20+60e^{-0{,}1t}\), där \(T\) mäts i °C och \(t\) i minuter.')
      + g + p('Vilken temperatur närmar sig teet efter lång tid?'),
      [li(r'När \(t\) blir stort går \(e^{-0{,}1t}\) mot 0', mt(r'T(t)\to20+60\cdot0=20')),
       li('Grafen planar ut mot den streckade linjen', p('Teet får till slut rummets temperatur, 20 °C.'))],
      '20 °C', 'Vad händer med e^(−0,1t) när t blir mycket stort?', r, fmt='text', mr=False, formaga=('begrepp', 'modellering'),
      alt=[('80 °C', 'Det är temperaturen vid t = 0, när teet hälls upp.'),
           ('60 °C', 'Talet 60 är skillnaden mellan teets och rummets temperatur från början.'),
           (r, None),
           ('0 °C', 'Exponentialtermen går mot 0, men talet 20 finns kvar.')])

    r = 'Efter 3 år är bilen värd cirka 115 000 kr.'
    K(FM, 1, p(r'Värdet på en bil beskrivs av \(V(t)=180\,000e^{-0{,}15t}\), där \(V\) är värdet i kronor och \(t\) tiden i år efter köpet. Det gäller att \(V(3)\approx115\,000\).')
      + p(r'Vad betyder \(V(3)\approx115\,000\)?'),
      [li(r'\(V(3)\) är värdet när \(t=3\)', p('t är tiden i år efter köpet, och V är värdet i kronor.')),
       li(r'Räkna efter: \(180\,000e^{-0{,}45}\approx114\,800\)', p('Bilen är värd cirka 115 000 kr tre år efter köpet.'))],
      r, 'Vad står t för, och vad står V(t) för?', r, fmt='text', mr=False, formaga=('begrepp', 'modellering'),
      alt=[('Bilen tappar 115 000 kr på 3 år.', 'V(3) är värdet efter 3 år, inte hur mycket värdet har minskat.'),
           ('Bilen tappar 115 000 kr per år.', 'Hur snabbt värdet ändras ges av derivatan, inte av V(3).'),
           (r, None),
           ('Efter 115 000 år är bilen värd 3 kr.', 'Talet 3 är tiden i år och 115 000 är värdet.')])

    v = 2.4 * E(0.12)
    K(FM, 1, p(r'Ett lands befolkning beskrivs av \(P(t)=2{,}4e^{0{,}012t}\), där \(P\) är antalet miljoner invånare och \(t\) tiden i år från 2025.')
      + p('Hur många miljoner invånare har landet år 2035 enligt modellen?'),
      [li(r'År 2035 är \(t=10\)', mt(r'P(10)=2{,}4e^{0{,}012\cdot10}=2{,}4e^{0{,}12}')),
       li(r'Räknaren: \(e^{0{,}12}\approx1{,}1275\)', mt(r'P(10)\approx2{,}71'))],
      r'Landet har cirka \(2{,}7\) miljoner invånare.', 'Hur många år efter 2025 är 2035?', r1(v), tol=0.05, kg=DEC, formaga=('procedur', 'modellering'))

    K(FM, 1, p(r'Temperaturen hos en kopp kaffe beskrivs av \(T(t)=22+68e^{-0{,}08t}\), där \(T\) mäts i °C och \(t\) i minuter.')
      + p('Vilken temperatur har kaffet när det hälls upp?'),
      [li(r'Kaffet hälls upp vid \(t=0\), och \(e^0=1\)', mt(r'T(0)=22+68\cdot e^{0}=22+68\cdot1')),
       li('Lägg ihop rummets temperatur och skillnaden från början', mt(r'T(0)=90'))],
      r'Kaffet är 90 °C.', 'Vilket värde har t när kaffet hälls upp?', 90, tol=0, mr=False, enhet='°C', formaga=('begrepp', 'procedur'))

    v = 8 * E(-0.6)
    K(FM, 1, p(r'Koncentrationen av ett läkemedel i blodet beskrivs av \(C(t)=8e^{-0{,}3t}\), där \(C\) mäts i mg/l och \(t\) är tiden i timmar efter att tabletten tagits.')
      + p('Hur hög är koncentrationen två timmar efter att tabletten tagits?'),
      [li(r'Sätt in \(t=2\)', mt(r'C(2)=8e^{-0{,}3\cdot2}=8e^{-0{,}6}')),
       li(r'Räknaren: \(e^{-0{,}6}\approx0{,}549\)', mt(r'C(2)\approx4{,}39'))],
      r'Koncentrationen är \(4{,}4\) mg/l.', 'Sätt in t = 2 i modellen.', r1(v), tol=0.05, kg=DEC, enhet='mg/l', formaga=('procedur',))

    v = 101 * E(-0.36)
    K(FM, 1, p(r'Lufttrycket \(p\) kPa på höjden \(h\) km över havet beskrivs av \(p(h)=101e^{-0{,}12h}\).')
      + p('Hur högt är lufttrycket på toppen av ett 3 km högt berg?'),
      [li(r'Sätt in \(h=3\)', mt(r'p(3)=101e^{-0{,}12\cdot3}=101e^{-0{,}36}')),
       li(r'Räknaren: \(e^{-0{,}36}\approx0{,}698\)', mt(r'p(3)\approx70{,}5'))],
      r'Lufttrycket är \(70{,}5\) kPa.', 'Höjden mäts i km. Vilket värde ska h ha?', r1(v), tol=0.05, kg=DEC, enhet='kPa', formaga=('procedur', 'modellering'))

    r = r'\(M(t)=100\cdot0{,}95^t\)'
    K(FM, 1, p('En mängd minskar med 5 % per år. Från början är mängden 100 g.') + p('Vilken modell beskriver mängden efter \\(t\\) år?'),
      [li('Minskning med 5 % ger förändringsfaktorn 0,95', mt(r'1-0{,}05=0{,}95')),
       li(r'Exponentialmodell: \(M(t)=C\cdot a^t\)', mt(r'M(t)=100\cdot0{,}95^t'))],
      r, 'Vilken förändringsfaktor hör till en minskning med 5 %?', r, fmt='text', mr=False, formaga=('begrepp', 'modellering'),
      alt=[(r'\(M(t)=100e^{-5t}\)', 'Med k = −5 minskar mängden med över 99 % per år.'),
           (r'\(M(t)=100\cdot1{,}05^t\)', 'Faktorn 1,05 betyder en ökning med 5 %.'),
           (r, None),
           (r'\(M(t)=100-5t\)', 'Det är en linjär modell där mängden minskar med 5 g per år, inte med 5 %.')])

    v = 100 * E(-0.7)
    K(FM, 1, p(r'Mängden av ett ämne beskrivs av \(M(t)=M_0e^{-0{,}07t}\), där \(M_0\) är mängden från början och \(t\) tiden i timmar.')
      + p('Hur många procent av ämnet finns kvar efter 10 timmar?'),
      [li(r'Andelen som finns kvar är \(\frac{M(10)}{M_0}\)', mt(r'\frac{M_0e^{-0{,}07\cdot10}}{M_0}=e^{-0{,}7}')),
       li(r'Räknaren: \(e^{-0{,}7}\approx0{,}4966\)', p('Det är 49,66 % av den ursprungliga mängden.'))],
      r'Det finns \(49{,}7\) % kvar.', 'Du behöver inte veta M₀. Dela M(10) med M₀.', r1(v), tol=0.05, kg=DEC, enhet='%', formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 2
    v = math.log(2) / 0.1
    K(FM, 2, p(r'Massan av ett radioaktivt ämne beskrivs av \(M(t)=50e^{-0{,}1t}\), där \(M\) mäts i gram och \(t\) i timmar.')
      + p('Efter hur lång tid återstår 25 g?'),
      [li(r'Ställ upp ekvationen och dela med 50', mt(r'50e^{-0{,}1t}=25\quad\Rightarrow\quad e^{-0{,}1t}=0{,}5')),
       li(LN, mt(r'-0{,}1t=\ln0{,}5\quad\Rightarrow\quad t=\frac{\ln0{,}5}{-0{,}1}\approx6{,}93'))],
      r'Efter \(6{,}9\) timmar återstår 25 g.', 'Dela båda leden med 50 innan du logaritmerar.', r1(v), tol=0.05, kg=DEC, enhet='h',
      formaga=('procedur',))

    v = 150 * E(0.6)
    K(FD, 2, p(r'Antalet bakterier i en odling beskrivs av \(N(t)=500e^{0{,}3t}\), där \(t\) är tiden i timmar.')
      + p('Hur snabbt ökar antalet bakterier efter 2 timmar?'),
      [li(DER, mt(r"N'(t)=0{,}3\cdot500e^{0{,}3t}=150e^{0{,}3t}")),
       li(r'Sätt in \(t=2\)', mt(r"N'(2)=150e^{0{,}6}\approx273"))],
      'Antalet ökar med cirka 273 bakterier per timme.', 'Hur snabbt något ändras ges av derivatan.', round(v), tol=0.5,
      kg='Svara i hela bakterier per timme.', formaga=('procedur', 'modellering'))

    v = math.log(2) / 5
    K(FM, 2, p(r'Antalet celler i en odling fördubblas på 5 timmar. Antalet beskrivs av \(N(t)=Ce^{kt}\), där \(t\) är tiden i timmar.')
      + p(r'Bestäm \(k\).'),
      [li(r'Efter 5 timmar är antalet \(2C\)', mt(r'Ce^{5k}=2C\quad\Rightarrow\quad e^{5k}=2')),
       li(LN, mt(r'5k=\ln2\quad\Rightarrow\quad k=\frac{\ln2}{5}\approx0{,}139'))],
      r'\(k\approx0{,}139\)', 'Du behöver inte veta C. Vad är N(5) uttryckt i C?', round(v, 3), tol=0.0005, kg='Svara med tre decimaler.',
      formaga=('procedur', 'begrepp'))

    v = math.log(4 / 3) / 0.03
    K(FM, 2, p(r'Två föreningar har medlemsantalen \(A(t)=2000e^{0{,}05t}\) och \(B(t)=1500e^{0{,}08t}\), där \(t\) är tiden i år.')
      + p('Efter hur lång tid har föreningarna lika många medlemmar?'),
      [li(r'Sätt \(A(t)=B(t)\) och samla potenserna', mt(r'\frac{2000}{1500}=\frac{e^{0{,}08t}}{e^{0{,}05t}}=e^{0{,}03t}')),
       li(LN, mt(r'0{,}03t=\ln\frac43\quad\Rightarrow\quad t\approx9{,}59'))],
      r'Efter \(9{,}6\) år.', 'Dela båda leden med 1500 och med e^(0,05t).', r1(v), tol=0.05, kg=DEC, enhet='år', formaga=('procedur', 'modellering'))

    v = math.log(1.03)
    K(FM, 2, p(r'Ett belopp på ett sparkonto ökar med 3 % per år. Beloppet ska skrivas \(K(t)=K_0e^{kt}\), där \(t\) är tiden i år.')
      + p(r'Bestäm \(k\).'),
      [li('Ökning med 3 % per år ger faktorn 1,03', mt(r'e^{k}=1{,}03')),
       li(LN, mt(r'k=\ln1{,}03\approx0{,}0296'))],
      r'\(k\approx0{,}0296\)', 'Faktorn per år ska vara densamma i båda skrivsätten: eᵏ = ?', round(v, 4), tol=0.00005,
      kg='Svara med fyra decimaler.', formaga=('begrepp', 'procedur'))

    v = (100 * E(1) - 100) / 2
    K(FD, 2, p(r'Antalet jästceller beskrivs av \(N(t)=100e^{0{,}5t}\) miljoner, där \(t\) är tiden i timmar.')
      + p('Hur stor är den genomsnittliga ökningen per timme under de två första timmarna?'),
      [li(r'Genomsnittlig förändringshastighet: \(\frac{\Delta N}{\Delta t}=\frac{N(2)-N(0)}{2-0}\)', mt(r'N(2)=100e^{1}\approx271{,}8\qquad N(0)=100')),
       li('Dela ökningen med tiden', mt(r'\frac{271{,}8-100}{2}\approx85{,}9'))],
      'Antalet ökar i genomsnitt med 85,9 miljoner per timme.', 'Genomsnittlig ökning är ändringskvoten, inte derivatan.', r1(v),
      tol=0.05, kg=DEC, formaga=('procedur', 'begrepp'))

    v = 10 * math.log(3.5)
    K(FM, 2, p(r'Temperaturen hos en kastrull med soppa beskrivs av \(T(t)=20+70e^{-0{,}1t}\), där \(T\) mäts i °C och \(t\) i minuter.')
      + p('Efter hur lång tid är soppan 40 °C?'),
      [li('Dra bort 20 och dela med 70', mt(r'20+70e^{-0{,}1t}=40\quad\Rightarrow\quad e^{-0{,}1t}=\frac{20}{70}')),
       li(LN, mt(r'-0{,}1t=\ln\frac27\quad\Rightarrow\quad t\approx12{,}53'))],
      r'Efter \(12{,}5\) minuter.', 'Få exponentialtermen ensam på ena sidan innan du logaritmerar.', r1(v), tol=0.05, kg=DEC, enhet='min',
      formaga=('procedur', 'modellering'))

    v = 50000 * E(-0.6)
    K(FD, 2, p(r'Värdet på en båt beskrivs av \(V(t)=250\,000e^{-0{,}2t}\), där \(V\) är värdet i kronor och \(t\) tiden i år efter köpet.')
      + p('Hur snabbt minskar värdet tre år efter köpet?'),
      [li(DER, mt(r"V'(t)=-0{,}2\cdot250\,000e^{-0{,}2t}=-50\,000e^{-0{,}2t}")),
       li(r'Sätt in \(t=3\)', mt(r"V'(3)=-50\,000e^{-0{,}6}\approx-27\,441"))],
      'Värdet minskar med cirka 27 441 kr per år.', 'Derivatan är negativ. Hur snabbt värdet minskar är derivatans belopp.', round(v), tol=0.5,
      kg='Svara i hela kronor per år.', formaga=('procedur', 'modellering'))

    v = math.log(10) / 0.3
    K(FM, 2, p(r'Ljuset i en sjö blir svagare ju djupare man kommer. Ljusstyrkan på djupet \(x\) m är \(I(x)=I_0e^{-0{,}3x}\), där \(I_0\) är ljusstyrkan vid ytan.')
      + p('På vilket djup är ljusstyrkan 10 % av den vid ytan?'),
      [li(r'10 % av ytans ljus är \(0{,}1I_0\)', mt(r'I_0e^{-0{,}3x}=0{,}1I_0\quad\Rightarrow\quad e^{-0{,}3x}=0{,}1')),
       li(LN, mt(r'-0{,}3x=\ln0{,}1\quad\Rightarrow\quad x\approx7{,}68'))],
      r'På djupet \(7{,}7\) m.', 'Skriv 10 % av I₀ som 0,1 · I₀. Då försvinner I₀.', r1(v), tol=0.05, kg=DEC, enhet='m', formaga=('procedur', 'modellering'))

    r = 'Ökningstakten är hela tiden 30 % av antalet.'
    K(FD, 2, p(r'Antalet bakterier beskrivs av \(N(t)=500e^{0{,}3t}\), där \(t\) är tiden i timmar.') + p('Vilket påstående stämmer?'),
      [li(DER, mt(r"N'(t)=0{,}3\cdot500e^{0{,}3t}=0{,}3\cdot N(t)")),
       li(r'Ökningen per timme i procent ges av \(e^{0{,}3}\approx1{,}35\)', p('Antalet ökar med cirka 35 % per timme, inte 30 %.'))],
      r, 'Derivera och jämför N′(t) med N(t).', r, fmt='text', mr=False, formaga=('begrepp', 'resonemang'),
      alt=[('Antalet ökar med 30 % varje timme.', 'Förändringsfaktorn per timme är e^0,3 ≈ 1,35. Det är en ökning med cirka 35 %.'),
           ('Antalet ökar med 150 bakterier varje timme.', '150 är ökningstakten vid t = 0. Den växer sedan med antalet.'),
           (r, None),
           ('Antalet fördubblas varje timme.', 'Då skulle faktorn per timme vara 2, men e^0,3 ≈ 1,35.')])

    v = math.log(0.92)
    K(FM, 2, p(r'Energianvändningen i ett hus beskrivs av \(E(t)=5000\cdot0{,}92^t\) kWh, där \(t\) är tiden i år. Modellen ska skrivas \(E(t)=5000e^{kt}\).')
      + p(r'Bestäm \(k\).'),
      [li(r'Faktorn per år ska vara densamma', mt(r'e^{k}=0{,}92')),
       li(LN, mt(r'k=\ln0{,}92\approx-0{,}0834'))],
      r'\(k\approx-0{,}0834\)', 'Vilken faktor per år ger 0,92ᵗ? Sätt eᵏ lika med den.', round(v, 4), tol=0.00005, kg='Svara med fyra decimaler.',
      formaga=('begrepp', 'procedur'))

    # ================================================================== nivå 3
    k = math.log(4 / 3) / 5
    v = 4200 * (4 / 3) ** (13 / 5)
    K(FM, 3, p('Tabellen visar antalet besökare på ett museum.')
      + O.tabell(['År', 'Antal besökare'], [['2017', '4 200'], ['2022', '5 600']], 280)
      + p(r'Antalet antas öka exponentiellt enligt \(N(t)=4200e^{kt}\), där \(t\) är antalet år efter 2017.')
      + p('Hur många besökare har museet år 2030 enligt modellen?'),
      [li(r'Bestäm \(k\) ur värdet år 2022, då \(t=5\)', mt(r'4200e^{5k}=5600\quad\Rightarrow\quad k=\frac{\ln(5600/4200)}{5}\approx0{,}05754')),
       li(r'År 2030 är \(t=13\)', mt(r'N(13)=4200e^{0{,}05754\cdot13}\approx8870'))],
      'Museet har cirka 8 870 besökare år 2030.', 'Bestäm först k med hjälp av år 2022.', 8870, tol=10, kg='Svara i hela tiotal.',
      formaga=('problemlösning', 'modellering'))
    assert abs(v - 8873) < 1

    v = 1000 * E(0.5) - 1500
    K(FD, 3, p(r'Antalet medlemmar i en förening beskrivs av \(N(t)=1000e^{0{,}1t}\), där \(t\) är tiden i år. Kim gör en enklare prognos: hon antar att antalet ökar lika mycket varje år som det gör vid \(t=0\).')
      + p('Hur många fler medlemmar ger exponentialmodellen än Kims prognos efter 5 år?'),
      [li(r"Ökningstakten vid start: \(N'(t)=100e^{0{,}1t}\)", mt(r"N'(0)=100\quad\Rightarrow\quad\text{Kim: }1000+100\cdot5=1500")),
       li(r'Exponentialmodellen efter 5 år', mt(r'N(5)=1000e^{0{,}5}\approx1648{,}7')),
       li('Skillnaden mellan modellerna', mt(r'1648{,}7-1500\approx149'))],
      'Exponentialmodellen ger 149 fler medlemmar.', 'Kims prognos är en rät linje med lutningen N′(0).', round(v), tol=0.5,
      kg='Svara i hela medlemmar.', formaga=('problemlösning', 'modellering'))

    k = math.log(75 / 40) / 10
    v = math.log(7.5) / k
    K(FM, 3, p(r'En tekopp ställs i ett rum som håller 20 °C. Temperaturen beskrivs av \(T(t)=20+75e^{-kt}\), där \(t\) är tiden i minuter. Efter 10 minuter är teet 60 °C.')
      + p('Efter hur lång tid är teet 30 °C?'),
      [li(r'Bestäm \(k\) ur \(T(10)=60\)', mt(r'75e^{-10k}=40\quad\Rightarrow\quad k=\frac{\ln(75/40)}{10}\approx0{,}0629')),
       li(r'Lös \(T(t)=30\)', mt(r'75e^{-kt}=10\quad\Rightarrow\quad t=\frac{\ln7{,}5}{k}\approx32'))],
      'Teet är 30 °C efter cirka 32 minuter.', 'Bestäm k först. Dra bort rummets temperatur innan du logaritmerar.', round(v), tol=0.5,
      kg='Svara i hela minuter.', enhet='min', formaga=('problemlösning', 'procedur'))

    v = 100 * (1 - 0.5 ** (1 / 8))
    K(FM, 3, p('Halveringstiden för ett ämne i kroppen är 8 timmar.') + p('Med hur många procent minskar mängden varje timme?'),
      [li(r'Förändringsfaktorn per timme \(a\) uppfyller \(a^8=0{,}5\)', mt(r'a=0{,}5^{1/8}\approx0{,}9170')),
       li(r'Minskningen är \(1-a\)', mt(r'1-0{,}9170=0{,}0830=8{,}3\,\%'))],
      r'Mängden minskar med \(8{,}3\) % per timme.', 'Vilken faktor per timme ger hälften efter 8 timmar?', r1(v), tol=0.05, kg=DEC, enhet='%',
      formaga=('problemlösning', 'begrepp'))

    v = math.log(4 / 3) / 0.2
    K(FD, 3, p(r'Två bakteriestammar växer enligt \(A(t)=500e^{0{,}3t}\) och \(B(t)=2000e^{0{,}1t}\), där \(t\) är tiden i timmar.')
      + p('Från vilken tidpunkt ökar stam A snabbare än stam B?'),
      [li(DER, al(r"A'(t)=150e^{0{,}3t}", r"B'(t)=200e^{0{,}1t}")),
       li(r"Sätt \(A'(t)=B'(t)\) och logaritmera", mt(r'e^{0{,}2t}=\frac{200}{150}\quad\Rightarrow\quad t=\frac{\ln(4/3)}{0{,}2}\approx1{,}44'))],
      r'Från \(t\approx1{,}4\) timmar.', 'Det är ökningstakterna som ska jämföras, inte antalen.', r1(v), tol=0.05, kg=DEC, enhet='h',
      formaga=('problemlösning', 'procedur'))

    # ================================================================== nivå 4
    v = 200 * (1 + E(-0.8) + E(-1.6))
    K(FM, 4, p(r'En patient tar 200 mg av ett läkemedel var åttonde timme. Mängden av en dos minskar enligt \(M(t)=200e^{-0{,}1t}\), där \(t\) är tiden i timmar efter dosen.')
      + p('Hur mycket läkemedel finns i kroppen direkt efter den tredje dosen?'),
      [li('Den första dosen har funnits i 16 timmar och den andra i 8 timmar', al(r'M(16)=200e^{-1{,}6}\approx40{,}4\text{ mg}', r'M(8)=200e^{-0{,}8}\approx89{,}9\text{ mg}')),
       li(r'Lägg ihop med den nya dosen: \(200+M(8)+M(16)\)', mt(r'200+89{,}9+40{,}4\approx330\text{ mg}'))],
      'Det finns cirka 330 mg i kroppen.', 'Hur länge har varje tidigare dos funnits i kroppen?', round(v), tol=0.5, kg='Svara i hela milligram.',
      enhet='mg', formaga=('problemlösning', 'modellering'))

    v = 6 * math.log(3) / math.log(2)
    K(FM, 4, p('En mängd växer exponentiellt och fördubblas på 6 timmar.') + p('Hur lång tid tar det för mängden att tredubblas?'),
      [li(r'Fördubblingen ger \(k\) i \(N(t)=Ce^{kt}\)', mt(r'e^{6k}=2\quad\Rightarrow\quad k=\frac{\ln2}{6}')),
       li(r'Tredubbling: \(e^{kt}=3\)', mt(r't=\frac{\ln3}{k}=\frac{6\ln3}{\ln2}\approx9{,}51'))],
      r'Mängden tredubblas på \(9{,}5\) timmar.', 'Bestäm k ur fördubblingstiden. Lös sedan e^(kt) = 3.', r1(v), tol=0.05, kg=DEC, enhet='h',
      formaga=('problemlösning', 'resonemang'))

    k = math.log(1.06)
    v = 900 / k
    K(FD, 4, p(r'En population växer med 6 % per år och beskrivs av \(P(t)=Ce^{kt}\), där \(t\) är tiden i år. Vid \(t=0\) ökar populationen med 900 individer per år.')
      + p(r'Bestäm \(C\).'),
      [li(r'Ökning med 6 % per år', mt(r'e^{k}=1{,}06\quad\Rightarrow\quad k=\ln1{,}06\approx0{,}05827')),
       li(r"Ökningstakten vid start: \(P'(0)=kC\)", mt(r'kC=900\quad\Rightarrow\quad C=\frac{900}{0{,}05827}\approx15\,400'))],
      r'\(C\approx15\,400\) individer', 'Bestäm k ur procentökningen. Vad är P′(0) uttryckt i C och k?', 15400, tol=50, kg='Svara i hela hundratal.',
      formaga=('problemlösning', 'begrepp'))
    assert abs(v - 15446) < 1

    v = 5730 * math.log(1 / 0.7) / math.log(2)
    K(FM, 4, p('Halveringstiden för kol-14 är 5730 år. I ett trästycke från en utgrävning finns 70 % kvar av den kol-14 som fanns när trädet levde.')
      + p('Hur gammalt är trästycket?'),
      [li(r'Bestäm \(k\) i \(M(t)=M_0e^{-kt}\) ur halveringstiden', mt(r'e^{-5730k}=0{,}5\quad\Rightarrow\quad k=\frac{\ln2}{5730}')),
       li(r'Lös \(e^{-kt}=0{,}7\)', mt(r't=\frac{\ln(1/0{,}7)}{k}=\frac{5730\ln(1/0{,}7)}{\ln2}\approx2950'))],
      'Trästycket är cirka 2 950 år gammalt.', 'Bestäm k ur halveringstiden. Vilken andel finns kvar?', 2950, tol=5, kg='Svara i hela tiotal år.',
      enhet='år', formaga=('problemlösning', 'modellering'))
    assert abs(v - 2948.5) < 0.5
    return U


def main():
    src, bank = H.las('uppgiftermato1.js')
    nya = [O.rutnat(q) for q in O.numrera(bank, 2, bygg())]
    for q in nya:
        print(q['id'], 'n', q['traningsniva'], q['niva'], q['familj'][:10], q['svarstyp'], str(q['rättSvar'])[:30], q.get('tolerans'), q.get('svarEnhet'), q['miniräknare'])
    import collections
    print(len(nya), 'kort', dict(collections.Counter(q['traningsniva'] for q in nya)), dict(collections.Counter(q['familj'] for q in nya)))
    if '--skriv' in sys.argv:
        H.lagg_till('uppgiftermato1.js', src, nya)
        print('skrivet')


if __name__ == '__main__':
    main()
