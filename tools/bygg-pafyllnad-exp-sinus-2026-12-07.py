"""Påfyllnad 7 december 2026: de tunnaste områdena i Ma2 och Ma3 (räknat per ursprungsuppgift på nivå 1–2 i KG).

  Ma2 exponentialekvationer           13 kort (nivå 1: 5, nivå 2: 5, nivå 3: 3)
  Ma3 sinussatsen_tva_fall             8 kort (nivå 1: 3, nivå 2: 3, nivå 3: 2)
  Ma3 exp_tillampningar               10 kort (nivå 1: 3, nivå 2: 4, nivå 3: 3)

Korten är handskrivna med egna sammanhang och representationer (graf, tabell, flerval, figur med två lägen,
heltalstolkning). Facit följer agent/FACITMALL.md. Alla svar räknas om här. Logg:
agent/PAFYLLNAD_EXP_SINUS_2026-12-07.md.

  python tools/bygg-pafyllnad-exp-sinus-2026-12-07.py [--skriv]
"""
import json
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import a_uppgifter_hjalp as H  # noqa: E402
from a_uppgifter_hjalp import (m, mt, al, p, li, facit, Plot, svg, tt, linje, polygon, cirkel,  # noqa: E402
                               BLA, ORA, GRON, GRA, INK, ROD)

RUT, STOD = '#A29EA8', '#BDB9C2'
TILLAGD = 'påfyllnad 2026-12-07'
K2ABC, K2BC, K3B, K3C = ['2a', '2b', '2c'], ['2b', '2c'], ['1b', '1c'], ['1c']
POANG = {1: '1/0/0', 2: '2/0/0', 3: '1/1/0'}
D = math.radians


def tabell(huvud, rader, bredd=360):
    th = ''.join(f'<th scope="col">{h}</th>' for h in huvud)
    tr = ''.join('<tr>' + ''.join(f'<td style="white-space:nowrap;text-align:right">{c}</td>' for c in r) + '</tr>'
                 for r in rader)
    return (f'<table class="data" style="width:100%;max-width:{bredd}px"><thead><tr>{th}</tr></thead>'
            f'<tbody>{tr}</tbody></table>')


def kort(omr, kap, kurs, familj, tn, t, steg, svar, led, ratt, fmt='numeriskt', tol=1e-9, mr=True, gg=False,
         formaga=('procedur',), kg=None, enhet=None, alt=None, mangd=None, ai=None):
    q = dict(kap=kap, omr=omr, kurs=list(kurs), niva='E' if tn <= 2 else 'C', poang=POANG[tn], t=t)
    if kg:
        q['kgInstruktion'] = kg
    q.update(s=facit(steg, svar), familj=familj, formaga=list(formaga), miniräknare=mr, geogebra=gg)
    if alt:
        q.update(svarstyp='alternativ', rättSvar=ratt, tolerans=None, svarFormat='text',
                 alternativ=[dict(txt=a, ratt=True) if k is None else dict(txt=a, ratt=False, kommentar=k) for a, k in alt])
        assert sum(a['ratt'] for a in q['alternativ']) == 1 and any(a['txt'] == ratt and a['ratt'] for a in q['alternativ'])
    elif mangd:
        q.update(svarstyp='flera_delar', rättSvar=list(ratt), svarFormat=[fmt] * len(ratt), tolerans=[tol] * len(ratt),
                 svarsstruktur='mängd', svarEtiketter=[mangd] * len(ratt), antalSvar=len(ratt))
    else:
        q.update(svarstyp='numeriskt', rättSvar=ratt, tolerans=tol, svarFormat=fmt)
    if enhet:
        q['svarEnhet'] = enhet
    q.update(självrättning=True, traningsniva=tn, arbetsinsats=ai or (1 if tn == 1 else 2), spel=True, ledtrad=p(led),
             tillagd=TILLAGD)
    return q


def c(v, d=1):
    """Tal med decimalkomma i LaTeX."""
    return H.tx(v, d)


def ringbit(cx, cy, r, a0, a1, color=GRA, w=1.6, dash='6 4', n=60):
    """Del av en cirkel som polyline (vinklar i grader, y nedåt). Inga SVG-bågar."""
    pts = [(cx + r * math.cos(D(a0 + (a1 - a0) * i / n)), cy - r * math.sin(D(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" '
            f'stroke-width="{w}"{d}/>')


def vinkelbage(cx, cy, r, a0, a1, color=INK):
    return ringbit(cx, cy, r, a0, a1, color, 1.6, None, 30)


# ============================================================================ Ma2 exponentialekvationer
FA, FD, FT = ('Lösa exponentialekvationer algebraiskt', 'Lösa exponentialekvationer digitalt eller grafiskt',
              'Tillämpade exponentialekvationer')


def ma2():
    U = []
    E = lambda *a, **k: U.append(kort('exponentialekvationer', 2, *a, **k))

    # E1 nivå 1: 10^x = 0,01
    assert 10 ** -2 == 0.01
    E(K2ABC, FA, 1, p(r'Lös ekvationen \(10^x=0{,}01\).'),
      [li('Skriv 0,01 som en tiopotens', mt(r'0{,}01=\frac{1}{100}=\frac{1}{10^2}=10^{-2}')),
       li(r'Samma bas i båda leden: \(10^x=10^{-2}\) ger samma exponent', mt(r'x=-2'))],
      m('x=-2'), 'Skriv 0,01 som en potens med basen 10. Hur många nollor har 100?', -2, mr=False)

    # E2 nivå 1: 5^(x-1) = 125
    assert 5 ** (4 - 1) == 125
    E(K2ABC, FA, 1, p(r'Lös ekvationen \(5^{x-1}=125\).'),
      [li('Skriv 125 som en potens av 5', mt(r'125=5\cdot5\cdot5=5^3')),
       li(r'Samma bas: \(5^{x-1}=5^3\) ger samma exponent', al('x-1=3', 'x=4')),
       li('Kontroll', mt(r'5^{4-1}=5^3=125'))],
      m('x=4'), 'Skriv 125 som en potens med basen 5. Vad måste exponenten x − 1 då vara?', 4, mr=False)

    # E3 nivå 1: graf 40 · 0,5^x = 10
    f = lambda x: 40 * 0.5 ** x
    assert f(2) == 10
    def fig3(los):
        P = Plot(0, 5, 0, 45, W=400, H=300).axlar(xt=range(0, 6), yt=range(0, 45, 5))
        if los:
            P.streck(0, 10, 5, 10, ROD, 2, '7 5').streck(2, 0, 2, 10, GRA, 1.6, '4 4').punkt(2, 10, '(2, 10)', 10, -10, ROD)
        P.kurva(f).text(1.25, 36, 'y = 40 · 0,5ˣ', BLA, 14, 'start')
        return P.svg('Grafen till f(x) = 40 · 0,5 upphöjt till x för x mellan 0 och 5' + (' och linjen y = 10' if los else ''))
    E(K2ABC, FD, 1, p(r'Figuren visar grafen till \(f(x)=40\cdot0{,}5^x\).') + fig3(False)
      + p(r'Lös ekvationen \(40\cdot0{,}5^x=10\) med hjälp av grafen.'),
      [li(r'Ekvationen frågar efter det \(x\) där grafen har höjden 10',
          p('Rita linjen y = 10 och leta upp skärningspunkten med grafen.'), fig3(True)),
       li('Läs av x-koordinaten för skärningspunkten', mt('x=2')),
       li('Kontroll', mt(r'40\cdot0{,}5^2=40\cdot0{,}25=10'))],
      m('x=2'), 'Leta upp höjden 10 på y-axeln. Vid vilket x har grafen den höjden?', 2, mr=False, formaga=('procedur', 'begrepp'))

    # E14 nivå 1: 7^x = 1
    E(K2ABC, FA, 1, p(r'Lös ekvationen \(7^x=1\).'),
      [li(r'Alla tal utom 0 blir 1 med exponenten 0: \(a^0=1\)', mt(r'7^0=1\quad\Rightarrow\quad x=0')),
       li('Det finns ingen annan lösning',
          p(r'För positiva \(x\) är \(7^x\) större än 1, och för negativa \(x\) är \(7^x\) mindre än 1.'))],
      m('x=0'), 'Vilken exponent ger alltid värdet 1, oavsett bas?', 0, mr=False, formaga=('begrepp',))

    # E8 nivå 1: flerval, välj ekvation
    rattE8 = r'\(2000\cdot1{,}03^x=3000\)'
    E(K2ABC, FT, 1, p('Ett sparkapital på 2 000 kr ökar med 3 % per år. Lisa vill veta efter hur många år kapitalet '
                      'har vuxit till 3 000 kr.') + p('Vilken ekvation ska hon lösa?'),
      [li(r'Förändringsfaktorn vid en ökning med 3 %', mt(r'1+0{,}03=1{,}03')),
       li(r'Exponentialmodell: \(y=C\cdot a^x\)',
          p(r'Startvärdet \(C\) är 2 000 kr, och kapitalet multipliceras med \(a=1{,}03\) varje år. Efter \(x\) år ska '
            r'kapitalet vara 3 000 kr.'), mt(r'2000\cdot1{,}03^x=3000'))],
      rattE8, 'Med vilket tal multipliceras kapitalet varje år när det ökar med 3 %?', rattE8, mr=False,
      formaga=('modellering', 'begrepp'),
      alt=[(rattE8, None),
           (r'\(2000\cdot0{,}03^x=3000\)', '0,03 är bara ökningen. Förändringsfaktorn är 1 + 0,03 = 1,03.'),
           (r'\(2000\cdot1{,}3^x=3000\)', 'Faktorn 1,3 betyder en ökning med 30 % per år, inte 3 %.'),
           (r'\(2000+1{,}03x=3000\)', 'Här läggs ett lika stort belopp till varje år. Vid en ökning med 3 % per år '
                                     'multipliceras kapitalet med 1,03 varje år.')])

    # E4 nivå 2: 4^x = 2^(x+3)
    assert 4 ** 3 == 2 ** 6
    E(K2ABC, FA, 2, p(r'Lös ekvationen \(4^x=2^{x+3}\).'),
      [li(r'Skriv 4 som en potens av 2 och använd \((a^m)^n=a^{mn}\)', mt(r'4^x=\left(2^2\right)^x=2^{2x}')),
       li(r'Samma bas: \(2^{2x}=2^{x+3}\) ger samma exponent', al('2x=x+3', 'x=3')),
       li('Kontroll', mt(r'4^3=64\quad\text{och}\quad2^{3+3}=2^6=64'))],
      m('x=3'), r'Skriv vänsterledet med basen 2. Vad blir \((2^2)^x\)?', 3, mr=False)

    # E5 nivå 2: 9^x = 3
    E(K2ABC, FA, 2, p(r'Lös ekvationen \(9^x=3\).'),
      [li(r'3 är kvadratroten ur 9, och \(\sqrt{a}=a^{1/2}\)', mt(r'3=\sqrt9=9^{1/2}')),
       li(r'Samma bas: \(9^x=9^{1/2}\) ger samma exponent', mt(r'x=\frac12=0{,}5')),
       li('Kontroll', mt(r'9^{0{,}5}=\sqrt9=3'))],
      r'\(x=\tfrac12=0{,}5\)', 'Vilken potens av 9 är 3? Tänk på vad roten ur 9 är.', 0.5, mr=False,
      kg='Svara exakt.', formaga=('procedur', 'begrepp'))

    # E6 nivå 2: tabell, sparkapital
    K = lambda x: 5000 * 1.05 ** x
    x6 = math.log(1.6) / math.log(1.05)
    assert K(9) < 8000 < K(10) and abs(x6 - 9.63) < 0.01
    tab6 = tabell(['År', '0', '1', '2', '3'], [['Kapital (kr)', '5 000', '5 250', '5 512,50', '5 788,13']], 420)
    E(K2ABC, FT, 2, p('Tabellen visar hur ett sparkapital växer. Räntan är lika många procent varje år.') + tab6
      + p('Efter hur många hela år har kapitalet för första gången vuxit till mer än 8 000 kr?'),
      [li('Förändringsfaktorn: dela ett år med året före', mt(r'\frac{5250}{5000}=1{,}05')),
       li(r'Modell \(K(x)=5000\cdot1{,}05^x\) och ekvation för 8 000 kr', mt(r'5000\cdot1{,}05^x=8000')),
       li('Lös ekvationen i GeoGebra', p(r'Skriv till exempel <code>NLös(5000*1.05^x=8000)</code>. Det ger '
                                         r'\(x\approx9{,}63\).')),
       li('Räntan läggs till vid varje årsskifte: pröva hela år',
          al(r'K(9)=5000\cdot1{,}05^9\approx7\,757\text{ kr}', r'K(10)=5000\cdot1{,}05^{10}\approx8\,144\text{ kr}'),
          p('Efter 9 år är kapitalet fortfarande under 8 000 kr.'))],
      'Efter 10 år.', 'Bestäm först med vilken faktor kapitalet ökar varje år. Ställ sedan upp en ekvation.', 10,
      gg=True, kg='Svara med ett heltal.', enhet='år', formaga=('modellering', 'procedur'))

    # E7 nivå 2: solfilter
    n7 = math.log(0.2) / math.log(0.7)
    assert 0.7 ** 4 > 0.2 > 0.7 ** 5 and abs(n7 - 4.51) < 0.01
    E(K2ABC, FT, 2, p('Ett solfilter släpper igenom 70 % av ljuset som träffar det. Flera likadana filter läggs på '
                      'varandra.') + p('Hur många filter behövs för att högst 20 % av ljuset ska komma igenom?'),
      [li(r'Varje filter multiplicerar ljuset med 0,70: efter \(n\) filter återstår \(0{,}7^n\)', mt(r'\text{andel efter }n\text{ filter}=0{,}7^n')),
       li('Ekvation för gränsen 20 % = 0,2', mt(r'0{,}7^n=0{,}2')),
       li('Lös ekvationen i GeoGebra', p(r'<code>NLös(0.7^n=0.2)</code> ger \(n\approx4{,}51\).')),
       li('Antalet filter är ett heltal: pröva 4 och 5',
          al(r'0{,}7^4\approx0{,}240=24{,}0\ \%', r'0{,}7^5\approx0{,}168=16{,}8\ \%'),
          p('Med 4 filter kommer för mycket ljus igenom. Med 5 filter är det under 20 %.'))],
      '5 filter.', 'Hur stor andel av ljuset kommer igenom två filter? Skriv en ekvation för n filter.', 5, gg=True,
      formaga=('modellering', 'problemlösning'))

    # E10 nivå 2: vika papper
    n10 = math.log(10000) / math.log(2)
    assert 0.1 * 2 ** 13 < 1000 < 0.1 * 2 ** 14 and abs(n10 - 13.29) < 0.01
    E(K2ABC, FT, 2, p('Ett papper är 0,1 mm tjockt. Varje gång papperet viks på mitten blir det dubbelt så tjockt.')
      + p('Hur många gånger skulle man behöva vika papperet för att det ska bli tjockare än 1 m?'),
      [li('Räkna i samma enhet', mt(r'1\text{ m}=1\,000\text{ mm}')),
       li(r'Tjockleken efter \(n\) vikningar: \(0{,}1\cdot2^n\) mm', mt(r'0{,}1\cdot2^n=1000\quad\Rightarrow\quad2^n=10\,000')),
       li('Lös ekvationen i GeoGebra', p(r'<code>NLös(2^n=10000)</code> ger \(n\approx13{,}29\).')),
       li('Antalet vikningar är ett heltal: pröva 13 och 14',
          al(r'0{,}1\cdot2^{13}=819{,}2\text{ mm}', r'0{,}1\cdot2^{14}=1\,638{,}4\text{ mm}'))],
      '14 gånger.', 'Räkna i millimeter. Hur tjockt är papperet efter n vikningar?', 14, gg=True,
      kg='Svara med ett heltal.', formaga=('modellering', 'problemlösning'))

    # E9 nivå 3: halveringstid
    a9 = 0.5 ** (1 / 6)
    t9 = 6 * math.log(30 / 400) / math.log(0.5)
    assert abs(400 * a9 ** t9 - 30) < 1e-9 and abs(t9 - 22.42) < 0.01
    E(K2ABC, FT, 3, p('Mängden av ett läkemedel i kroppen halveras var sjätte timme. En patient får en dos på 400 mg.')
      + p('Hur lång tid tar det innan 30 mg återstår?'),
      [li(r'Förändringsfaktorn per timme: sex timmar ger faktorn 0,5', mt(r'a^6=0{,}5\quad\Rightarrow\quad a=0{,}5^{1/6}\approx0{,}8909')),
       li(r'Modell \(M(t)=400\cdot a^t\) och ekvation för 30 mg', mt(r'400\cdot0{,}8909^t=30')),
       li('Lös ekvationen i GeoGebra', p(r'<code>NLös(400*0.5^(t/6)=30)</code> ger \(t\approx22{,}4\). Med exakt '
                                         r'\(a=0{,}5^{1/6}\) blir \(0{,}8909^t\) samma sak som \(0{,}5^{t/6}\).')),
       li('Rimlighet: räkna halveringar',
          p('Efter 18 timmar (tre halveringar) återstår 50 mg och efter 24 timmar 25 mg. 30 mg ligger mellan, '
            'närmare 24 timmar.'))],
      r'Efter \(22{,}4\) timmar.', 'Bestäm först förändringsfaktorn per timme: vilket tal ger 0,5 när det '
                                  'multipliceras med sig självt sex gånger?', 22.4, tol=0.05, gg=True,
      kg='Avrunda till en decimal.', enhet='h', formaga=('modellering', 'problemlösning'))

    # E11 nivå 3: 2 · 3^x = 3 · 2^x
    E(K2ABC, FA, 3, p(r'Lös ekvationen \(2\cdot3^x=3\cdot2^x\).'),
      [li(r'Samla potenserna med \(x\) i ena ledet: dela båda leden med \(2\cdot2^x\)', mt(r'\frac{3^x}{2^x}=\frac32')),
       li(r'Potenslagen \(\dfrac{a^x}{b^x}=\left(\dfrac ab\right)^x\)', mt(r'\left(\frac32\right)^x=\left(\frac32\right)^1')),
       li('Samma bas ger samma exponent', mt('x=1')),
       li('Kontroll', mt(r'2\cdot3^1=6\quad\text{och}\quad3\cdot2^1=6'))],
      m('x=1'), 'Samla alla potenser med x i ena ledet och talen utan x i det andra.', 1, mr=False,
      formaga=('procedur', 'problemlösning'))

    # E12 nivå 3: modell ur graf, f(x) = 96
    g = lambda x: 3 * 2 ** x
    assert g(0) == 3 and g(2) == 12 and g(5) == 96
    P = Plot(0, 3.5, 0, 33, W=380, H=320).axlar(xt=[0, 1, 2, 3], yt=range(0, 33, 3))
    P.kurva(g).punkt(0, 3, '(0, 3)', 10, -8).punkt(2, 12, '(2, 12)', 10, 6).text(2.2, 25, 'y = f(x)', BLA, 14, 'end')
    E(K2ABC, FA, 3, p(r'Figuren visar grafen till en exponentialfunktion \(f(x)=C\cdot a^x\).')
      + P.svg('Grafen till en exponentialfunktion genom punkterna (0, 3) och (2, 12)')
      + p(r'Lös ekvationen \(f(x)=96\).'),
      [li(r'Startvärdet \(C\) är funktionens värde där \(x=0\)', mt(r'f(0)=C\cdot a^0=C=3')),
       li(r'Förändringsfaktorn \(a\) ur punkten \((2,\,12)\)',
          al(r'3\cdot a^2=12', r'a^2=4', r'a=2\quad(a>0)')),
       li(r'Lös \(3\cdot2^x=96\)', al(r'2^x=32=2^5', r'x=5')),
       li('Kontroll', mt(r'f(5)=3\cdot2^5=96'))],
      m('x=5'), 'Läs av C där grafen skär y-axeln. Använd sedan punkten (2, 12) för att bestämma a.', 5, mr=False,
      formaga=('problemlösning', 'procedur'))
    return U


# ============================================================================ Ma3 sinussatsen med två fall
FS, FN = 'Sinussatsen med två fall', 'Antal möjliga trianglar'


def enhetscirkel(vinklar, linje_y=None, label='Enhetscirkeln'):
    cx, cy, r = 170, 150, 110
    b = [linje(30, cy, 320, cy, INK, 1.4), linje(cx, 20, cx, 280, INK, 1.4),
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLA}" stroke-width="2"/>']
    for i, v in enumerate(vinklar):
        x, y = cx + r * math.cos(D(v)), cy - r * math.sin(D(v))
        b.append(linje(cx, cy, x, y, ORA if i == 0 else GRON, 2.2))
        b.append(vinkelbage(cx, cy, 26 + 12 * i, 0, v, ORA if i == 0 else GRON))
        b.append(cirkel(x, y, 5, ORA if i == 0 else GRON))
        b.append(tt(cx + (48 + 14 * i) * math.cos(D(v / 2)) + (6 if v < 90 else 0),
                    cy - (48 + 14 * i) * math.sin(D(v / 2)) + 5, f'{v:g}°', 14, 'middle', ORA if i == 0 else GRON, True, True))
    if linje_y is not None:
        y = cy - r * linje_y
        b.insert(3, linje(cx - r - 10, y, cx + r + 10, y, GRA, 1.6, '6 4'))
    b += [tt(326, cy + 5, 'x', 14, 'start', italic=True), tt(cx + 8, 22, 'y', 14, 'start', italic=True),
          tt(cx + r + 6, cy + 18, '1', 13, 'start')]
    return svg(340, 300, ''.join(b), label)


def triangelfig(A_deg, b_cm, a_cm, skala, visa_B=(1, 2), etiketter=True, extra='', W=420, H=250, label='', vinkel_B=None):
    """Strålen från A åt höger, C ovanför. B1, B2 där cirkeln kring C med radien a skär strålen."""
    Ax, Ay = 30, H - 40
    Cx, Cy = Ax + skala * b_cm * math.cos(D(A_deg)), Ay - skala * b_cm * math.sin(D(A_deg))
    h = b_cm * math.sin(D(A_deg))
    mitt = b_cm * math.cos(D(A_deg))
    d = math.sqrt(max(a_cm ** 2 - h ** 2, 0))
    B = {1: mitt - d, 2: mitt + d}
    ut = [linje(Ax, Ay, W - 14, Ay, INK, 2), linje(Ax, Ay, Cx, Cy, INK, 2.4)]
    for k in visa_B:
        Bx = Ax + skala * B[k]
        ut.append(linje(Cx, Cy, Bx, Ay, ROD if k == 1 else BLA, 2.4))
    ut.append(vinkelbage(Ax, Ay, 34, 0, A_deg))
    ut.append(tt(Ax + 46 * math.cos(D(A_deg / 2)) + 8, Ay - 46 * math.sin(D(A_deg / 2)) + 6, f'{A_deg:g}°', 14, 'start', halo=True))
    ut.append(extra)
    for k in visa_B:
        Bx = Ax + skala * B[k]
        ut.append(cirkel(Bx, Ay, 4.5, INK, '#fff'))
        if etiketter:
            ut.append(tt(Bx, Ay + 22, f'B<tspan font-size="11" dy="4">{k}</tspan>' if len(visa_B) > 1 else 'B', 15, 'middle', INK, True, True))
    ut += [cirkel(Ax, Ay, 4.5, INK, '#fff'), cirkel(Cx, Cy, 4.5, INK, '#fff'),
           tt(Ax - 4, Ay + 22, 'A', 15, 'middle', INK, True, True), tt(Cx, Cy - 12, 'C', 15, 'middle', INK, True, True)]
    return svg(W, H, ''.join(ut), label), (Ax, Ay, Cx, Cy, B)


def ma3_sinus():
    U = []
    S = lambda *a, **k: U.append(kort('sinussatsen_tva_fall', 4, K3C, *a, **k))

    # S1 nivå 1: flerval, samma sinus som 25°
    assert abs(math.sin(D(155)) - math.sin(D(25))) < 1e-12
    S(FS, 1, p(r'Vilken vinkel har samma sinusvärde som \(25^\circ\)?'),
      [li(r'Samma sinus: \(\sin v=\sin(180^\circ-v)\)',
          p('Sinusvärdet är y-koordinaten i enhetscirkeln. Vinklarna 25° och 180° − 25° ger punkter på samma höjd.'),
          enhetscirkel([25, 155], math.sin(D(25)), 'Enhetscirkeln med vinklarna 25 grader och 155 grader på samma höjd'),
          mt(r'180^\circ-25^\circ=155^\circ'))],
      m(r'155^\circ'), 'Sinus är y-koordinaten i enhetscirkeln. Vilken annan vinkel mellan 0° och 180° ger samma höjd?',
      r'\(155^\circ\)', mr=False, formaga=('begrepp',),
      alt=[(r'\(155^\circ\)', None),
           (r'\(65^\circ\)', '65° = 90° − 25°. Då är det cosinus för 25° som är lika med sinus för 65°, inte sinus för 25°.'),
           (r'\(335^\circ\)', 'sin 335° är negativt, eftersom vinkeln slutar under x-axeln i enhetscirkeln.'),
           (r'\(115^\circ\)', '115° = 90° + 25° har samma sinus som 65°, och sin 65° är större än sin 25°.')])

    # S2 nivå 1: alla v med sin v = √3/2
    S(FS, 1, p(r'Bestäm alla vinklar \(v\) mellan \(0^\circ\) och \(180^\circ\) där \(\sin v=\dfrac{\sqrt3}{2}\).'),
      [li(r'Exakt värde: \(\sin60^\circ=\dfrac{\sqrt3}{2}\)', p('Den spetsiga vinkeln är 60°.')),
       li(r'Den trubbiga vinkeln med samma sinus: \(180^\circ-v\)', mt(r'180^\circ-60^\circ=120^\circ'),
          enhetscirkel([60, 120], math.sin(D(60)), 'Enhetscirkeln med vinklarna 60 grader och 120 grader på samma höjd'))],
      r'\(v=60^\circ\) eller \(v=120^\circ\)', r'Vilken spetsig vinkel har sinusvärdet \(\frac{\sqrt3}{2}\)? Det finns en '
      r'trubbig vinkel till med samma sinus.', [60, 120], fmt='grader', mr=False, formaga=('begrepp', 'procedur'),
      kg='Svara i grader. Skriv en vinkel i varje svarsfält. Ordningen spelar ingen roll.', mangd='v')

    # S3 nivå 1: cirkeln nuddar strålen, en triangel
    assert abs(10 * math.sin(D(30)) - 5) < 1e-12
    sk = 23
    Cx, Cy = 30 + sk * 10 * math.cos(D(30)), 210 - sk * 10 * math.sin(D(30))
    r = sk * 5
    extra = (ringbit(Cx, Cy, r, 190, 350) + linje(Cx, Cy, Cx + r * math.cos(D(315)), Cy - r * math.sin(D(315)), GRA, 1.6, '4 3')
             + tt(Cx + r * math.cos(D(315)) / 2 + 26, Cy - r * math.sin(D(315)) / 2 - 2, '5 cm', 14, 'middle', GRA, True, True)
             + tt((30 + Cx) / 2 - 8, (210 + Cy) / 2 - 10, '10 cm', 14, 'middle', INK, True, True))
    fig, _ = triangelfig(30, 10, 5, sk, visa_B=(), extra=extra, W=420, H=250,
                         label='Vinkeln A är 30 grader, AC är 10 cm och en cirkel med radien 5 cm är ritad kring C')
    S(FN, 1, p(r'Vinkeln \(A\) är \(30^\circ\) och sidan \(AC\) är 10 cm. Kring \(C\) är en cirkel med radien 5 cm ritad.')
      + fig + p(r'Hur många olika trianglar \(ABC\) finns med \(A=30^\circ\), \(AC=10\) cm och \(BC=5\) cm?'),
      [li(r'Avståndet från \(C\) till strålen är höjden: \(h=AC\cdot\sin A\)', mt(r'h=10\cdot\sin30^\circ=10\cdot0{,}5=5\text{ cm}')),
       li('Radien är lika med avståndet till strålen',
          p('Cirkeln med radien 5 cm nuddar strålen i en enda punkt. Där ligger B, och triangeln blir rätvinklig vid B.'))],
      'En triangel.', 'Hur långt är det från C rakt ned till strålen? Jämför med cirkelns radie.', 1, mr=False,
      formaga=('begrepp',))

    # S4 nivå 2: flerval, vinkelsumman utesluter fallet
    sB = 10 * math.sin(D(70)) / 12
    B1 = math.degrees(math.asin(sB))
    assert abs(sB - 0.783) < 5e-4 and abs(B1 - 51.5) < 0.05 and 70 + (180 - B1) > 180
    ratt4 = r'Bara \(B\approx51{,}5^\circ\)'
    S(FS, 2, p(r'I triangeln \(ABC\) är \(A=70^\circ\), \(a=12\) cm och \(b=10\) cm. Sidan \(a\) står mitt emot vinkeln '
               r'\(A\), och sidan \(b\) mitt emot vinkeln \(B\).') + p(r'Vilka värden kan vinkeln \(B\) ha?'),
      [li(r'Sinussatsen: \(\dfrac{\sin B}{b}=\dfrac{\sin A}{a}\)',
          mt(r'\sin B=\frac{10\cdot\sin70^\circ}{12}\approx0{,}783')),
       li('Två vinklar har detta sinusvärde', al(r'B\approx51{,}5^\circ', r'B\approx180^\circ-51{,}5^\circ=128{,}5^\circ')),
       li('Pröva vinkelsumman i triangeln',
          al(r'70^\circ+51{,}5^\circ=121{,}5^\circ<180^\circ', r'70^\circ+128{,}5^\circ=198{,}5^\circ>180^\circ'),
          p('Den trubbiga vinkeln ryms inte. Det stämmer med att a är längre än b: den största vinkeln står mot den '
            'längsta sidan, så B måste vara mindre än A.'))],
      ratt4, 'Sinussatsen ger två vinklar med samma sinusvärde. Pröva om båda ryms i triangeln tillsammans med 70°.',
      ratt4, formaga=('begrepp', 'resonemang'),
      alt=[(ratt4, None),
           (r'\(B\approx51{,}5^\circ\) eller \(B\approx128{,}5^\circ\)',
            'Med B ≈ 128,5° blir A + B ≈ 198,5°, mer än 180°. Den trubbiga vinkeln ryms inte i triangeln.'),
           (r'Bara \(B\approx128{,}5^\circ\)', '70° + 128,5° är mer än 180°, så den vinkeln är omöjlig.'),
           ('Ingen vinkel, triangeln finns inte', 'sin B ≈ 0,783 är mindre än 1, och den spetsiga vinkeln ger '
                                                  '70° + 51,5° < 180°. Triangeln finns.')])

    # S5 nivå 2: figur med B1 och B2, trubbig vinkel vid B1
    sB = 12 * math.sin(D(38)) / 9
    spets = math.degrees(math.asin(sB))
    trubb = 180 - spets
    assert 12 * math.sin(D(38)) < 9 < 12 and abs(trubb - 124.8) < 0.05
    sk = 21
    Ax, Ay = 30, 210
    Cx, Cy = Ax + sk * 12 * math.cos(D(38)), Ay - sk * 12 * math.sin(D(38))
    mitt, dd = 12 * math.cos(D(38)), math.sqrt(81 - (12 * math.sin(D(38))) ** 2)
    B1x, B2x = Ax + sk * (mitt - dd), Ax + sk * (mitt + dd)
    extra = (tt((Ax + Cx) / 2 - 14, (Ay + Cy) / 2 - 4, '12 cm', 14, 'middle', INK, True, True)
             + tt((B1x + Cx) / 2 - 22, (Ay + Cy) / 2 + 22, '9 cm', 14, 'middle', ROD, True, True)
             + tt((B2x + Cx) / 2 + 24, (Ay + Cy) / 2, '9 cm', 14, 'middle', BLA, True, True)
             + vinkelbage(B1x, Ay, 22, 180 - trubb, 180, ROD) + tt(B1x + 4, Ay - 28, '?', 15, 'middle', ROD, True, True))
    fig, _ = triangelfig(38, 12, 9, sk, visa_B=(1, 2), extra=extra, W=420, H=250,
                         label='Vinkeln A är 38 grader, AC är 12 cm och sidorna CB1 och CB2 är båda 9 cm')
    S(FS, 2, p(r'I figuren är \(A=38^\circ\), \(AC=12\) cm och \(CB_1=CB_2=9\) cm. Det finns två trianglar, '
               r'\(AB_1C\) och \(AB_2C\).') + fig + p(r'Bestäm vinkeln \(AB_1C\).'),
      [li(r'Sinussatsen i triangeln \(AB_1C\): \(\dfrac{\sin B}{AC}=\dfrac{\sin A}{BC}\)',
          mt(r'\sin B=\frac{12\cdot\sin38^\circ}{9}\approx' + c(sB, 4))),
       li('Räknaren ger den spetsiga vinkeln', mt(r'B\approx' + c(spets) + r'^\circ'),
          p(r'Det är vinkeln vid \(B_2\), som är spetsig i figuren.')),
       li(r'Vinkeln vid \(B_1\) är trubbig: \(180^\circ-v\) har samma sinus',
          mt(r'180^\circ-' + c(spets) + r'^\circ=' + c(trubb) + r'^\circ'))],
      m(r'\angle AB_1C\approx' + c(trubb) + r'^\circ'),
      'Sinussatsen ger två vinklar med samma sinusvärde. Vilken av dem passar vid B₁ i figuren?', round(trubb, 1),
      fmt='grader', tol=0.05, kg='Svara i grader.', formaga=('procedur', 'begrepp'))

    # S6 nivå 2: segel, antal trianglar
    h6 = 10 * math.sin(D(62))
    sB6 = 10 * math.sin(D(62)) / 9
    b6 = math.degrees(math.asin(sB6))
    assert h6 < 9 < 10 and 62 + 180 - b6 < 180
    S(FN, 2, p(r'Emma ritar ett triangelformat segel \(ABC\) i ett ritprogram. Vinkeln \(A\) ska vara \(62^\circ\), '
               r'sidan \(AC\) ska vara 10 dm och sidan \(BC\) ska vara 9 dm.')
      + p('Hur många olika segel kan hon rita?'),
      [li(r'Höjden från \(C\) mot strålen genom \(A\) och \(B\): \(h=AC\cdot\sin A\)',
          mt(r'h=10\cdot\sin62^\circ\approx' + c(h6, 2) + r'\text{ dm}')),
       li(r'Jämför \(BC\) med höjden och med \(AC\)',
          mt(r'h<BC<AC:\quad' + c(h6, 2) + r'<9<10'),
          p('Sidan BC är längre än höjden men kortare än AC. Då når den strålen från A i två punkter, en på var sida '
            'om höjdens fotpunkt.')),
       li('Kontroll med sinussatsen',
          mt(r'\sin B=\frac{10\cdot\sin62^\circ}{9}\approx' + c(sB6, 3)),
          al(r'B\approx' + c(b6) + r'^\circ\quad\text{eller}\quad B\approx' + c(180 - b6) + r'^\circ',
             r'62^\circ+' + c(180 - b6) + r'^\circ=' + c(242 - b6) + r'^\circ<180^\circ'),
          p('Båda vinklarna ryms i en triangel.'))],
      'Två olika segel.', 'Jämför sidan BC med höjden från C, h = AC · sin A, och med sidan AC.', 2,
      formaga=('begrepp', 'resonemang'))

    # S7 nivå 3: radarräckvidd
    sB7 = 15 * math.sin(D(30)) / 12.5
    Bs = math.degrees(math.asin(sB7))
    fall = []
    for B in (Bs, 180 - Bs):
        C = 180 - 30 - B
        fall.append((B, C, 12.5 * math.sin(D(C)) / math.sin(D(30))))
    langd = fall[0][2] - fall[1][2]
    assert abs(sB7 - 0.6) < 1e-12 and abs(langd - 20) < 1e-9 and fall[1][2] > 0
    sk = 14
    Ax, Ay = 24, 220
    Cx, Cy = Ax + sk * 15 * math.cos(D(30)), Ay - sk * 15 * math.sin(D(30))
    R = sk * 12.5
    B1x, B2x = Ax + sk * fall[1][2], Ax + sk * fall[0][2]
    b7 = [linje(Ax, Ay, 418, Ay, INK, 2.4),
          ringbit(Cx, Cy, R, 180 + 15, 360 - 15, GRA, 1.6, '6 4', 80),
          linje(Ax, Ay, Cx, Cy, INK, 2), vinkelbage(Ax, Ay, 40, 0, 30),
          tt(Ax + 56, Ay - 12, '30°', 14, 'start', INK, False, True),
          linje(Cx, Cy, Cx + R * math.cos(D(-60)), Cy - R * math.sin(D(-60)), GRA, 1.6, '4 3'),
          tt(Cx + R * math.cos(D(-60)) / 2 + 36, Cy - R * math.sin(D(-60)) / 2 - 8, '12,5 km', 14, 'middle', GRA, True, True),
          tt((Ax + Cx) / 2 - 10, (Ay + Cy) / 2 - 12, '15 km', 14, 'middle', INK, True, True),
          cirkel(Ax, Ay, 4.5, INK, '#fff'), cirkel(Cx, Cy, 5, ROD, '#fff'),
          tt(Ax, Ay + 22, 'A', 15, 'middle', INK, True, True), tt(Cx, Cy - 12, 'C', 15, 'middle', ROD, True, True),
          tt(405, Ay - 10, 'kurs', 13, 'end', INK, False, True)]
    fig7 = svg(430, 250, ''.join(b7), 'Fartygets kurs från A, radarstationen C 15 km från A och radarns räckvidd 12,5 km')
    b7f = b7[:4] + b7[7:-1] + [linje(B1x, Ay, B2x, Ay, ORA, 5), cirkel(B1x, Ay, 5, ORA), cirkel(B2x, Ay, 5, ORA),
                     linje(Cx, Cy, B1x, Ay, BLA, 1.8), linje(Cx, Cy, B2x, Ay, BLA, 1.8),
                     tt(B1x, Ay + 22, 'B<tspan font-size="11" dy="4">1</tspan>', 15, 'middle', ORA, True, True),
                     tt(B2x, Ay + 22, 'B<tspan font-size="11" dy="4">2</tspan>', 15, 'middle', ORA, True, True)]
    fig7f = svg(430, 250, ''.join(b7f), 'Kursen är inom räckvidd mellan punkterna B1 och B2')
    S(FS, 3, p(r'Ett fartyg går rakt fram längs en kurs från hamnen \(A\). En radarstation \(C\) ligger 15 km från '
               r'\(A\), och kursen bildar vinkeln \(30^\circ\) med sträckan \(AC\). Radarn når 12,5 km.') + fig7
      + p('Hur lång sträcka av kursen ligger inom radarns räckvidd?'),
      [li(r'Fartyget går in i och ut ur räckvidden där avståndet till \(C\) är 12,5 km',
          p(r'Det ger två trianglar \(ABC\) med \(A=30^\circ\), \(b=AC=15\) km och \(a=BC=12{,}5\) km.'), fig7f),
       li(r'Sinussatsen: \(\dfrac{\sin B}{b}=\dfrac{\sin A}{a}\)',
          mt(r'\sin B=\frac{15\cdot\sin30^\circ}{12{,}5}=0{,}6'),
          al(r'B\approx' + c(fall[0][0]) + r'^\circ\quad\text{eller}\quad B\approx' + c(fall[1][0]) + r'^\circ')),
       li(r'Vinkeln \(C\) och sidan \(c=AB\) i båda fallen: \(c=\dfrac{a\cdot\sin C}{\sin A}\)',
          al(r'C=180^\circ-30^\circ-' + c(fall[0][0]) + r'^\circ=' + c(fall[0][1]) + r'^\circ:\quad c=\frac{12{,}5\cdot\sin'
             + c(fall[0][1]) + r'^\circ}{\sin30^\circ}\approx' + c(fall[0][2], 2) + r'\text{ km}',
             r'C=180^\circ-30^\circ-' + c(fall[1][0]) + r'^\circ=' + c(fall[1][1]) + r'^\circ:\quad c=\frac{12{,}5\cdot\sin'
             + c(fall[1][1]) + r'^\circ}{\sin30^\circ}\approx' + c(fall[1][2], 2) + r'\text{ km}')),
       li(r'Sträckan mellan \(B_1\) och \(B_2\)', mt(c(fall[0][2], 2) + '-' + c(fall[1][2], 2) + r'=20{,}0\text{ km}'),
          p(r'Kontroll med höjden från \(C\): \(h=15\cdot\sin30^\circ=7{,}5\) km. Pythagoras sats ger halva sträckan '
            r'\(\sqrt{12{,}5^2-7{,}5^2}=10\) km.'))],
      'Sträckan är 20 km.', 'Där fartyget går in i och ut ur räckvidden är avståndet till C precis 12,5 km. Det ger två '
                            'trianglar ABC.', 20, tol=0.05, enhet='km', formaga=('problemlösning', 'modellering'))

    # S8 nivå 3: trubbig B, bestäm c
    sB8 = 12 * math.sin(D(30)) / 7
    Bsp = math.degrees(math.asin(sB8))
    Btr = 180 - Bsp
    C8 = 180 - 30 - Btr
    c8 = 7 * math.sin(D(C8)) / math.sin(D(30))
    assert abs(c8 - 6.79) < 0.005 and C8 > 0
    sk = 16
    extra = (tt(30 + sk * 6 * math.cos(D(30)) - 12, 210 - sk * 6 * math.sin(D(30)) - 12, '12 cm', 14, 'middle', INK, True, True))
    fig8, (Ax, Ay, Cx, Cy, Bd) = triangelfig(30, 12, 7, sk, visa_B=(1,), extra=extra, W=420, H=250,
                                             label='Triangeln ABC med vinkeln A 30 grader, AC 12 cm och BC 7 cm där vinkeln B är trubbig')
    fig8 = fig8.replace('</svg>', tt((30 + sk * Bd[1] + Cx) / 2 + 22, (Ay + Cy) / 2 + 10, '7 cm', 14, 'middle', ROD, True, True) + '</svg>')
    S(FS, 3, p(r'I triangeln \(ABC\) är \(A=30^\circ\), \(AC=12\) cm och \(BC=7\) cm. Vinkeln \(B\) är trubbig.') + fig8
      + p(r'Bestäm sidan \(AB\).'),
      [li(r'Sinussatsen: \(\dfrac{\sin B}{AC}=\dfrac{\sin A}{BC}\)', mt(r'\sin B=\frac{12\cdot\sin30^\circ}{7}=\frac67\approx' + c(sB8, 4))),
       li(r'Välj den trubbiga vinkeln: \(180^\circ-v\) har samma sinus',
          al(r'B\approx180^\circ-' + c(Bsp) + r'^\circ=' + c(Btr) + r'^\circ')),
       li('Vinkelsumman ger vinkeln C', mt(r'C\approx180^\circ-30^\circ-' + c(Btr) + r'^\circ=' + c(C8) + r'^\circ')),
       li(r'Sinussatsen igen: \(\dfrac{AB}{\sin C}=\dfrac{BC}{\sin A}\)',
          mt(r'AB=\frac{7\cdot\sin' + c(C8) + r'^\circ}{\sin30^\circ}\approx' + c(c8, 2) + r'\text{ cm}'))],
      r'\(AB\approx6{,}8\) cm', 'Sinussatsen ger två värden på B. Välj det trubbiga, bestäm C med vinkelsumman och använd '
                                 'sinussatsen igen.', 6.8, tol=0.05, enhet='cm', kg='Avrunda till en decimal.',
      formaga=('procedur', 'problemlösning'))
    return U


# ============================================================================ Ma3 exp_tillampningar
FM, FDE = 'Exponentialmodeller med e och ln', 'Derivata i exponentialmodeller'


def ma3_exp():
    U = []
    X = lambda *a, **k: U.append(kort('exp_tillampningar', 2, K3B, *a, **k))

    # X1 nivå 1: flerval, minskande modell
    r1 = r'\(N(t)=50e^{-0{,}2t}\)'
    X(FM, 1, p(r'Vilken av modellerna beskriver en mängd som minskar när tiden \(t\) ökar?'),
      [li(r'I \(N(t)=C\cdot e^{kt}\) avgör tecknet på \(k\) om modellen växer eller avtar',
          p(r'Om \(k>0\) växer \(e^{kt}\), och om \(k<0\) avtar \(e^{kt}\).')),
       li(r'Bara \(50e^{-0{,}2t}\) har negativ exponent', mt(r'50e^{-0{,}2t}=\frac{50}{e^{0{,}2t}}'),
          p(r'Nämnaren växer när \(t\) ökar, så hela uttrycket minskar.'))],
      r1, 'Titta på tecknet framför exponenten och på förändringsfaktorn.', r1, mr=False, formaga=('begrepp',),
      alt=[(r1, None),
           (r'\(N(t)=50e^{0{,}2t}\)', 'Exponenten 0,2t är positiv, så mängden växer när t ökar.'),
           (r'\(N(t)=0{,}5e^{0{,}2t}\)', 'Ett litet startvärde betyder inte att mängden minskar. Exponenten är positiv, '
                                        'så mängden växer.'),
           (r'\(N(t)=50\cdot1{,}2^t\)', 'Faktorn 1,2 är större än 1, så mängden ökar med 20 % per tidsenhet.')])

    # X2 nivå 1: elcykelns värde
    v2 = 12000 * math.exp(-0.75)
    assert abs(v2 - 5668.4) < 0.05
    X(FM, 1, p(r'Värdet på en elcykel beskrivs av \(V(t)=12\,000e^{-0{,}25t}\) kr, där \(t\) är tiden i år efter köpet.')
      + p('Vad är elcykeln värd efter tre år?'),
      [li(r'Tre år efter köpet: sätt in \(t=3\)', mt(r'V(3)=12\,000e^{-0{,}25\cdot3}=12\,000e^{-0{,}75}')),
       li('Räkna med räknaren', mt(r'12\,000\cdot e^{-0{,}75}\approx12\,000\cdot0{,}4724\approx5\,668'))],
      r'\(V(3)\approx5\,668\) kr', r'Tre år betyder att t = 3. Sätt in det i modellen.', 5668, tol=1, enhet="kr")

    # X3 nivå 1: flerval, vad betyder N'(4) = 36
    r3 = 'Efter 4 timmar ökar antalet med 36 bakterier per timme.'
    X(FDE, 1, p(r'Antalet bakterier i en odling beskrivs av \(N(t)\), där \(t\) är tiden i timmar. Det gäller att '
                r'\(N\,'"'"r'(4)=36\).') + p('Vad betyder det?'),
      [li(r'Derivatan \(N\,'"'"r'(t)\) är hur snabbt antalet ändras',
          p('Enheten blir bakterier per timme, eftersom antalet delas med tiden.')),
       li(r'Tolka \(N\,'"'"r'(4)=36\)', p(r'Vid tidpunkten \(t=4\) timmar ökar antalet med 36 bakterier per timme.'))],
      r3, r'Vad är skillnaden mellan \(N(4)\) och \(N\,'"'"r'(4)\)? Tänk på enheten för derivatan.', r3, mr=False,
      formaga=('begrepp',),
      alt=[(r3, None),
           ('Efter 4 timmar finns det 36 bakterier.', 'Antalet bakterier är N(4). Derivatan N′(4) är hur snabbt antalet ändras.'),
           ('Under de 4 första timmarna ökar antalet med 36 bakterier.',
            'Det är en ökning under ett intervall. N′(4) gäller vid själva tidpunkten t = 4.'),
           ('Efter 36 timmar ökar antalet med 4 bakterier per timme.', '4 är tiden och 36 är derivatans värde, inte tvärtom.')])

    # X4 nivå 2: tangent i graf, bestäm k
    f4 = lambda x: 4 * math.exp(0.5 * x)
    P = Plot(-3, 3, 0, 14, W=400, H=320).axlar(xt=range(-3, 4), yt=range(0, 15, 2))
    P.kurva(f4).kurva(lambda x: 4 + 2 * x, -2, 3, ORA, 2.2).punkt(0, 4, '(0, 4)', 10, 20, INK, 'start')
    P.text(1.0, 12.3, 'y = 4eᵏˣ', BLA, 14, 'end').text(2.35, 7.3, 'tangent', ORA, 13, 'start')
    X(FDE, 2, p(r'Figuren visar grafen till \(f(x)=4e^{kx}\) och tangenten i punkten \((0,\,4)\).')
      + P.svg('Grafen till f(x) = 4e upphöjt till kx och tangenten genom (0, 4), (2, 8) och (−2, 0)')
      + p(r'Bestäm \(k\).'),
      [li(r'Tangentens lutning ur två punkter på den, till exempel \((0,\,4)\) och \((2,\,8)\)',
          mt(r'\frac{8-4}{2-0}=2')),
       li(r'Derivatan av \(e^{kx}\) är \(ke^{kx}\)', mt(r"f\,'(x)=4k\,e^{kx}\quad\Rightarrow\quad f\,'(0)=4k")),
       li(r'Tangentens lutning är \(f\,'"'"r'(0)\)', al(r'4k=2', r'k=0{,}5'))],
      m('k=0{,}5'), r"Läs av tangentens lutning med två punkter på den. Lutningen är lika med \(f\,'(0)\).", 0.5,
      mr=False, kg='Svara exakt.', formaga=('procedur', 'begrepp'))

    # X5 nivå 2: radioaktivt prov, A(t) = 40
    t5 = math.log(40 / 90) / -0.04
    assert abs(t5 - 20.27) < 0.01
    X(FM, 2, p(r'Aktiviteten i ett radioaktivt prov beskrivs av \(A(t)=90e^{-0{,}04t}\) MBq, där \(t\) är tiden i timmar.')
      + p('Efter hur lång tid är aktiviteten 40 MBq?'),
      [li(r'Sätt \(A(t)=40\) och dela med 90', al(r'90e^{-0{,}04t}=40', r'e^{-0{,}04t}=\frac{40}{90}=\frac49')),
       li(r'Ta \(\ln\) av båda leden: \(\ln e^{x}=x\)', mt(r'-0{,}04t=\ln\frac49')),
       li(r'Lös ut \(t\)', mt(r't=\frac{\ln(4/9)}{-0{,}04}\approx20{,}3'))],
      r'Efter \(20{,}3\) timmar.', 'Dela båda leden med 90 först. Ta sedan ln av båda leden.', 20.3, tol=0.05, enhet='h',
      kg='Avrunda till en decimal.')

    # X6 nivå 2: tabell, bestäm k
    k6 = math.log(1.1)
    assert abs(k6 - 0.0953) < 1e-4
    tab6 = tabell(['Tid (h)', '0', '1', '2', '3'], [['Antal celler', '500', '550', '605', '665,5']], 380)
    X(FM, 2, p('Tabellen visar antalet celler i en odling. Antalet ökar med lika många procent varje timme.') + tab6
      + p(r'Modellen kan skrivas \(N(t)=500e^{kt}\), där \(t\) är tiden i timmar. Bestäm \(k\).'),
      [li('Förändringsfaktorn per timme', mt(r'\frac{550}{500}=\frac{605}{550}=1{,}1')),
       li(r'Skriv om: \(500e^{kt}=500\cdot\left(e^{k}\right)^t\)', p(r'Jämför med \(500\cdot1{,}1^t\): faktorn per timme är \(e^k\).')),
       li(r'\(e^k=1{,}1\) ger \(k=\ln1{,}1\)', mt(r'k=\ln1{,}1\approx0{,}0953'))],
      m(r'k\approx0{,}095'), r'Med vilken faktor ökar antalet varje timme? Den faktorn är \(e^k\).', 0.095, tol=0.0005,
      kg='Avrunda till tre decimaler.', formaga=('procedur', 'begrepp'))

    # X10 nivå 2: procentuell ökning ur e^0,15
    p10 = (math.exp(0.15) - 1) * 100
    assert abs(p10 - 16.18) < 0.01
    X(FM, 2, p(r'Antalet användare av en app beskrivs av \(N(t)=800e^{0{,}15t}\), där \(t\) är tiden i månader.')
      + p('Med hur många procent ökar antalet varje månad?'),
      [li(r'Skriv om med potenslagen: \(e^{0{,}15t}=\left(e^{0{,}15}\right)^t\)', mt(r'N(t)=800\cdot\left(e^{0{,}15}\right)^t')),
       li('Förändringsfaktorn per månad', mt(r'e^{0{,}15}\approx1{,}162')),
       li('Faktorn 1,162 betyder en ökning med 16,2 %',
          p(r'Ökningen är inte 15 %. Talet 0,15 i exponenten är inte en procentsats.'))],
      r'\(16{,}2\ \%\)', r'Skriv \(e^{0{,}15t}\) som \((e^{0{,}15})^t\). Vilken förändringsfaktor per månad blir det?', 16.2,
      tol=0.05, enhet='%', kg='Avrunda till en decimal.', formaga=('begrepp', 'procedur'))

    # X7 nivå 3: när ökar antalet med 50 per timme
    t7 = 10 * math.log(2.5)
    assert abs(20 * math.exp(0.1 * t7) - 50) < 1e-9 and abs(t7 - 9.16) < 0.01
    X(FDE, 3, p(r'Antalet bakterier i en odling beskrivs av \(N(t)=200e^{0{,}1t}\), där \(t\) är tiden i timmar.')
      + p('Vid vilken tidpunkt ökar antalet med 50 bakterier per timme?'),
      [li(r'Ökningen per timme är derivatan: \(\dfrac{d}{dt}e^{kt}=ke^{kt}\)',
          mt(r"N\,'(t)=200\cdot0{,}1\,e^{0{,}1t}=20e^{0{,}1t}")),
       li(r'Sätt \(N\,'"'"r'(t)=50\)', al(r'20e^{0{,}1t}=50', r'e^{0{,}1t}=2{,}5')),
       li(r'Ta \(\ln\) av båda leden', mt(r'0{,}1t=\ln2{,}5\quad\Rightarrow\quad t=\frac{\ln2{,}5}{0{,}1}\approx9{,}2'))],
      r'Efter \(9{,}2\) timmar.', r"Ökningen per timme är \(N\,'(t)\). Derivera och sätt derivatan lika med 50.", 9.2,
      tol=0.05, enhet='h', kg='Avrunda till en decimal.', formaga=('procedur', 'problemlösning'))

    # X8 nivå 3: fördubblingstid ur två värden
    k8 = math.log(1.2) / 5
    t8 = math.log(2) / k8
    assert abs(t8 - 19.01) < 0.01
    X(FM, 3, p(r'Lena sätter in 10 000 kr på ett konto. Efter 5 år finns det 12 000 kr på kontot. Beloppet antas följa '
               r'\(K(t)=10\,000e^{kt}\), där \(t\) är tiden i år.')
      + p('Hur lång tid tar det innan beloppet har fördubblats?'),
      [li(r'Bestäm \(k\) med \(K(5)=12\,000\)',
          al(r'10\,000e^{5k}=12\,000', r'e^{5k}=1{,}2', r'5k=\ln1{,}2', r'k=\frac{\ln1{,}2}{5}\approx0{,}03646')),
       li(r'Fördubbling: \(K(t)=20\,000\)', al(r'e^{kt}=2', r't=\frac{\ln2}{k}\approx\frac{0{,}6931}{0{,}03646}\approx19{,}0')),
       li('Rimlighet', p('Efter 5 år har beloppet ökat med 20 %. Det tar knappt fyra sådana perioder att fördubbla det, '
                         'eftersom 1,2⁴ ≈ 2,07. Fyra perioder är 20 år.'))],
      r'Efter \(19{,}0\) år.', 'Använd K(5) = 12 000 för att bestämma k. Sätt sedan K(t) = 20 000.', 19.0, tol=0.05,
      enhet='år', kg='Avrunda till en decimal.', formaga=('modellering', 'procedur'))

    # X9 nivå 3: graf genom (0, 80) och (5, 20), när minskar massan med 4 g/min
    k9 = math.log(0.25) / 5
    t9 = math.log(4 / (80 * -k9)) / k9
    assert abs(80 * k9 * math.exp(k9 * t9) + 4) < 1e-9 and abs(t9 - 6.18) < 0.01
    P = Plot(0, 12, 0, 90, W=400, H=300).axlar(xt=range(0, 13, 1), yt=range(0, 91, 10), xlabel='t', ylabel='m')
    P.kurva(lambda t: 80 * math.exp(k9 * t)).punkt(0, 80, '(0, 80)', 14, -8).punkt(5, 20, '(5, 20)', 8, -10)
    X(FDE, 3, p(r'Massan av ett ämne som löses upp minskar enligt modellen \(m(t)=C\cdot e^{kt}\), där \(m\) är massan i '
                r'gram och \(t\) är tiden i minuter. Grafen går genom punkterna \((0,\,80)\) och \((5,\,20)\).')
      + P.svg('Grafen till m(t) genom punkterna (0, 80) och (5, 20)')
      + p('Vid vilken tidpunkt minskar massan med 4 gram per minut?'),
      [li(r'Startvärdet: \(m(0)=C=80\)', p(r'Modellen är \(m(t)=80e^{kt}\).')),
       li(r'Bestäm \(k\) med punkten \((5,\,20)\)',
          al(r'80e^{5k}=20', r'e^{5k}=0{,}25', r'k=\frac{\ln0{,}25}{5}\approx' + c(k9, 4))),
       li(r'Minskningen per minut är derivatan: \(m\,'"'"r'(t)=80k\,e^{kt}\)',
          p(r'Att massan minskar med 4 gram per minut betyder att \(m\,'"'"r'(t)=-4\).'),
          al(r'80\cdot(' + c(k9, 4) + r')\,e^{kt}=-4', r'e^{kt}=\frac{-4}{80\cdot(' + c(k9, 4) + r')}\approx' + c(4 / (80 * -k9), 4))),
       li(r'Ta \(\ln\) av båda leden', mt(r't=\frac{\ln' + c(4 / (80 * -k9), 4) + '}{' + c(k9, 4) + r'}\approx' + c(t9, 1)))],
      r'Efter \(6{,}2\) minuter.', 'Bestäm först C och k med punkterna. Minskningen per minut är derivatan, med minustecken.',
      6.2, tol=0.05, enhet='min', kg='Avrunda till en decimal.', formaga=('problemlösning', 'procedur'))
    return U


def numrera(bank, kap, kort_):
    nasta = H.nasta_id(bank, kap)
    for i, q in enumerate(kort_):
        q['id'] = f'{kap}.{nasta + i}'
        q.pop('id_', None)
    return [dict(id=q['id'], **{k: v for k, v in q.items() if k != 'id'}) for q in kort_]


MATTE = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)


def olikheter(v):
    r"""< och > i formler skrivs som \lt och \gt, så att de inte läses som HTML-taggar."""
    if isinstance(v, str):
        return MATTE.sub(lambda mo: mo.group(0).replace('<', r'\lt ').replace('>', r'\gt '), v)
    if isinstance(v, list):
        return [olikheter(x) for x in v]
    if isinstance(v, dict):
        return {k: (olikheter(x) if k in ('t', 's', 'ledtrad', 'alternativ', 'txt', 'kommentar', 'rättSvar') else x) for k, x in v.items()}
    return v


def rutnat(q):
    q = olikheter(q)
    s = json.dumps(q, ensure_ascii=False)
    s = s.replace('stroke=\\"#d7e0e7\\" stroke-width=\\"1\\"', f'stroke=\\"{RUT}\\" stroke-width=\\"1.2\\"')
    return json.loads(s)


def main():
    skriv = '--skriv' in sys.argv
    ut = {}
    src2, bank2 = H.las('uppgifterma2.js')
    nya2 = [rutnat(q) for q in numrera(bank2, 2, ma2())]
    src3, bank3 = H.las('uppgiftermato1.js')
    nya_s = [rutnat(q) for q in numrera(bank3, 4, ma3_sinus())]
    nya_x = [rutnat(q) for q in numrera(bank3, 2, ma3_exp())]
    for q in nya2 + nya_s + nya_x:
        assert '#d7e0e7' not in json.dumps(q), q['id']
    ut['uppgifterma2.js'] = [q['id'] for q in nya2]
    ut['uppgiftermato1.js'] = [q['id'] for q in nya_s + nya_x]
    print(json.dumps(ut, ensure_ascii=False))
    if skriv:
        H.lagg_till('uppgifterma2.js', src2, nya2)
        H.lagg_till('uppgiftermato1.js', src3, nya_s + nya_x)
        print('skrivet')


if __name__ == '__main__':
    main()
