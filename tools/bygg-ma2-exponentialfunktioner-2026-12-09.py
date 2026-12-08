"""Påfyllnad Ma2 exponentialfunktioner (9 december 2026), omgång 8 i den löpande Ma2-påfyllnaden.

Området hade 40 kort. Här läggs 32 handskrivna kort till (nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2):
förändringsfaktor vid ökning och minskning, procent ur faktorn, upprepade förändringar, modell ur startvärde och procent,
ur tabell, ur graf och ur två funktionsvärden, ränta, befolkning, halveringstid, värdeminskning, att jämföra två konton,
fördubblingstid och läkemedel som tas varje dag. Inga logaritmer: tidsfrågor löses genom att pröva heltal.
Alla svar räknas om här. Logg: agent/MA2_EXPONENTIALFUNKTIONER_2026-12-09.md.

  python tools/bygg-ma2-exponentialfunktioner-2026-12-09.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from ma2_omgang_hjalp import Omgang, K2ABC, tabell, ordnad  # noqa: E402
from a_uppgifter_hjalp import mt, al, p, li, Plot, ORA, BLA  # noqa: E402

G = Omgang('exponentialfunktioner', 2, K2ABC, 'ma2 exponentialfunktioner 2026-12-09')
K = G.K
F, B, T = 'Förändringsfaktor och procent', 'Bestämma exponentialmodell', 'Beräkna och tolka exponentialfunktioner'
FAK = r'Förändringsfaktor: \(a=1+\frac{p}{100}\) vid ökning, \(a=1-\frac{p}{100}\) vid minskning'
MOD = r'Exponentialmodell: \(y=C\cdot a^x\)'


def nara(x, y, tol=1e-9):
    assert abs(x - y) < tol, (x, y)
    return x


def uttryck(q, svar):
    q.update(svarstyp='uttryck', rättSvar=svar, tolerans=None, svarFormat='uttryck')
    return q


def bygg():
    # ================================================================== nivå 1
    K(F, 1, p('Priset på en månadsbiljett ökar med 12 % per år. Vilken förändringsfaktor ska man använda?'),
      [li(FAK, mt(r'a=1+0{,}12=1{,}12')),
       li('Tolka', p('Varje år multipliceras priset med 1,12. Det nya priset är 112 % av förra årets pris.'))],
      'Förändringsfaktorn är 1,12.', r'Det nya priset är det gamla priset plus 12 % av det. Hur många procent av det gamla är det?', 1.12)

    K(F, 1, p('En cykel tappar 30 % av sitt värde varje år. Bestäm förändringsfaktorn.'),
      [li(FAK, mt(r'a=1-0{,}30=0{,}70')),
       li('Tolka', p('Efter ett år är cykeln värd 70 % av vad den var värd året innan.'))],
      'Förändringsfaktorn är 0,7.', r'Hur många procent av värdet finns kvar efter ett år?', 0.7)

    r = 'En ökning med 35 %'
    K(F, 1, p(r'En modell har förändringsfaktorn 1,35. Vilken förändring beskriver den per steg?'),
      [li(r'Jämför \(a=1{,}35\) med 1', mt(r'1{,}35=1+0{,}35')),
       li('Tolka', p('Faktorn är större än 1, så värdet ökar. Ökningen är 0,35 = 35 % per steg.'))],
      r, r'Är faktorn större eller mindre än 1? Hur mycket skiljer den från 1?', r, fmt='text', formaga=('begrepp',),
      alt=[('En minskning med 35 %', 'Faktorn är större än 1, så värdet ökar.'),
           ('En ökning med 1,35 %', 'Det är skillnaden 0,35 mot 1 som ger procenten, inte talet 1,35.'),
           (r, None),
           ('En ökning med 135 %', 'Faktorn 1,35 betyder att det nya värdet är 135 % av det gamla. Ökningen är 35 %.')])

    K(F, 1, p('Ett värde multipliceras med 0,93 varje år. Med hur många procent minskar värdet per år?'),
      [li(r'Jämför \(a=0{,}93\) med 1', mt(r'1-0{,}93=0{,}07')),
       li('Omvandla till procent', p('0,07 = 7 %, så värdet minskar med 7 % per år.'))],
      'Värdet minskar med 7 % per år.', r'Hur många procent av värdet finns kvar efter ett år? Hur mycket har då försvunnit?', 7, enhet='%')

    K(T, 1, p(r'Beräkna \(f(4)\) när \(f(x)=3\cdot2^x\).'),
      [li(r'Sätt in \(x=4\) i \(f(x)=3\cdot2^x\)', mt(r'f(4)=3\cdot2^4')),
       li(r'Beräkna potensen först: \(2^4=16\)', mt(r'f(4)=3\cdot16=48'))],
      r'\(f(4)=48\)', r'Beräkna potensen innan du multiplicerar med 3.', 48)

    K(T, 1, p(r'Värdet av en surfplatta är \(V(t)=1500\cdot0{,}8^t\) kronor, där \(t\) är antalet år efter köpet. '
              'Vad är surfplattan värd efter två år?'),
      [li(r'Sätt in \(t=2\)', mt(r'V(2)=1500\cdot0{,}8^2')),
       li(r'Beräkna \(0{,}8^2=0{,}64\)', mt(r'V(2)=1500\cdot0{,}64=960'))],
      'Surfplattan är värd 960 kr.', r'Sätt in \(t=2\). Vad blir \(0{,}8\cdot0{,}8\)?', 960, enhet='kr')

    Tb = tabell([r'\(x\)', '0', '1', '2', '3'], [[r'\(y\)', '64', '48', '36', '27']])
    K(B, 1, p('Tabellen visar några värden för en exponentialfunktion.') + Tb + p('Bestäm förändringsfaktorn.'),
      [li(r'Förändringsfaktorn är kvoten \(\frac{y(x+1)}{y(x)}\)', mt(r'a=\frac{48}{64}=0{,}75')),
       li('Kontroll med nästa par', mt(r'\frac{36}{48}=0{,}75\quad\text{och}\quad\frac{27}{36}=0{,}75'))],
      'Förändringsfaktorn är 0,75.', r'Dividera ett \(y\)-värde med värdet före. Blir kvoten densamma för alla par?', 0.75)

    q = K(B, 1, p('En skog har 400 hjortar. Antalet ökar med 5 % per år. Skriv en modell för antalet hjortar \\(N(t)\\) efter \\(t\\) år.'),
          [li(FAK, mt(r'a=1+0{,}05=1{,}05')),
           li(MOD.replace('y=', 'N(t)=').replace('a^x', 'a^t'), p(r'Startvärdet är \(C=400\).')),
           li('Modellen', mt(r'N(t)=400\cdot1{,}05^t'))],
          r'\(N(t)=400\cdot1{,}05^t\)', r'Vilket är startvärdet, och vilken förändringsfaktor motsvarar en ökning med 5 %?', '400*1,05^t',
          fmt='text', kg='Skriv bara högerledet, uttrycket i t.')
    uttryck(q, '400*1,05^t')

    r = r'\(f(x)=5\cdot0{,}6^x\)'
    K(T, 1, p('Vilken av funktionerna är en avtagande exponentialfunktion?'),
      [li(r'En exponentialfunktion har formen \(C\cdot a^x\)', p('Variabeln står i exponenten.')),
       li(r'Den avtar när \(0\lt a\lt1\)', p(r'I \(f(x)=5\cdot0{,}6^x\) är \(a=0{,}6\), så värdet minskar med 40 % för varje steg.'))],
      r, r'I en exponentialfunktion står \(x\) i exponenten. Vad ska gälla för förändringsfaktorn om funktionen avtar?', r,
      fmt='text', formaga=('begrepp',),
      alt=[(r'\(g(x)=5\cdot1{,}6^x\)', r'Förändringsfaktorn 1,6 är större än 1, så funktionen växer.'),
           (r'\(h(x)=5-0{,}6x\)', r'Den avtar, men \(x\) står inte i exponenten. Det är en linjär funktion.'),
           (r, None),
           (r'\(k(x)=5x^{0{,}6}\)', r'Här är \(x\) basen och exponenten är fast. Det är en potensfunktion.')])

    f = lambda x: 4 * 1.25 ** x  # noqa: E731
    Pl = Plot(-1.6, 4.6, -0.8, 11, W=380, H=300).axlar(xt=range(-1, 5), yt=range(0, 11, 2))
    Pl.kurva(f, -1.5, 4.4)
    Pl.punkt(0, 4, '(0, 4)', 8, 18, ORA).punkt(1, 5, '(1, 5)', 8, 18, ORA)
    Pl.text(3.2, 9.6, 'y = f(x)', BLA, 14, 'end')
    K(B, 1, p(r'Figuren visar grafen till en exponentialfunktion \(f\). Punkterna \((0,\ 4)\) och \((1,\ 5)\) ligger på grafen.')
      + Pl.svg('Grafen till en växande exponentialfunktion genom punkterna (0, 4) och (1, 5)')
      + p('Bestäm förändringsfaktorn.'),
      [li(r'Förändringsfaktorn är \(a=\frac{f(1)}{f(0)}\)', mt(r'a=\frac54=1{,}25')),
       li('Tolka', p('När \\(x\\) ökar med 1 multipliceras funktionsvärdet med 1,25, en ökning med 25 %.'))],
      'Förändringsfaktorn är 1,25.', r'Hur många gånger större är \(f(1)\) än \(f(0)\)?', 1.25, formaga=('begrepp', 'procedur'))

    K(F, 1, p('Antalet besökare på en webbplats ökade från 200 till 230 per dag. Bestäm förändringsfaktorn.'),
      [li(r'Förändringsfaktor: \(a=\frac{\text{nytt värde}}{\text{gammalt värde}}\)', mt(r'a=\frac{230}{200}=1{,}15')),
       li('Tolka', p('Antalet ökade med 15 %.'))],
      'Förändringsfaktorn är 1,15.', r'Dividera det nya värdet med det gamla.', 1.15)

    K(T, 1, p('En bakteriekultur innehåller 50 bakterier. Antalet fördubblas varje timme. Hur många bakterier finns det efter 3 timmar?'),
      [li(r'Fördubbling ger förändringsfaktorn 2', mt(r'N(t)=50\cdot2^t')),
       li(r'Sätt in \(t=3\)', mt(r'N(3)=50\cdot2^3=50\cdot8=400'))],
      'Det finns 400 bakterier.', r'Hur många gånger fördubblas antalet på 3 timmar? Vad blir \(2\cdot2\cdot2\)?', 400)

    # ================================================================== nivå 2
    v = nara(12000 * 1.025 ** 6, 13916.32101855468, 1e-6)
    K(T, 2, p('Mira sätter in 12 000 kr på ett sparkonto med räntan 2,5 % per år. Hur mycket finns på kontot efter 6 år om hon '
              'inte gör några uttag?'),
      [li(FAK, mt(r'a=1+0{,}025=1{,}025')),
       li(MOD.replace('y=', 'K(t)=').replace('a^x', 'a^t'), mt(r'K(t)=12\,000\cdot1{,}025^t')),
       li(r'Sätt in \(t=6\)', mt(r'K(6)=12\,000\cdot1{,}025^6\approx13\,916'))],
      'Det finns cirka 13 916 kr på kontot.', r'Räntan läggs på varje år, så faktorn ska användas sex gånger.', v, enhet='kr', mr=True,
      tol=0.5)

    q = K(B, 2, p(r'För en exponentialfunktion \(f(x)=C\cdot a^x\) gäller att \(f(0)=8\) och \(f(1)=10\). Bestäm \(f(x)\).'),
          [li(r'Startvärdet: \(C=f(0)\)', mt(r'C=8')),
           li(r'Förändringsfaktorn: \(a=\frac{f(1)}{f(0)}\)', mt(r'a=\frac{10}8=1{,}25')),
           li('Funktionen', mt(r'f(x)=8\cdot1{,}25^x'))],
          r'\(f(x)=8\cdot1{,}25^x\)', r'Vad blir \(a^0\)? Då kan du läsa av \(C\) direkt. Jämför sedan \(f(1)\) med \(f(0)\).',
          'f(x)=8*1,25^x', fmt='text')
    uttryck(q, 'f(x)=8*1,25^x')

    K(F, 2, p('Hyran för en lägenhet höjs med 10 % två år i rad. Med hur många procent har hyran ökat totalt?'),
      [li(r'Två höjningar med faktorn \(1{,}10\): multiplicera faktorerna', mt(r'1{,}10\cdot1{,}10=1{,}21')),
       li('Tolka den totala faktorn', p('1,21 = 1 + 0,21, så hyran har ökat med 21 %, inte 20 %.'))],
      'Hyran har ökat med 21 %.', r'Den andra höjningen räknas på den redan höjda hyran. Skriv båda höjningarna som faktorer.', 21, enhet='%')

    r = 'Den är värd lika mycket som från början.'
    K(F, 2, p('En aktie ökar i värde med 25 % under en månad och minskar sedan med 20 % under nästa månad. Vad gäller för '
              'aktiens värde efter de två månaderna?'),
      [li(r'Förändringsfaktorerna: \(1{,}25\) och \(0{,}80\)', mt(r'1{,}25\cdot0{,}80=1{,}00')),
       li('Tolka', p('Den totala förändringsfaktorn är 1. Minskningen med 20 % räknas på ett större värde, så den tar ut ökningen precis.'))],
      r, r'Skriv båda förändringarna som förändringsfaktorer och multiplicera dem.', r, fmt='text', formaga=('begrepp', 'resonemang'),
      alt=[('Den är värd 5 % mer än från början.', 'Man får inte addera procenten. Den totala faktorn är \\(1{,}25\\cdot0{,}8\\).'),
           ('Den är värd 5 % mindre än från början.', 'Räkna ut \\(1{,}25\\cdot0{,}8\\). Den totala faktorn är inte 0,95.'),
           (r, None),
           ('Det går inte att avgöra utan aktiens pris.', 'Förändringsfaktorerna räcker. Startvärdet multipliceras med båda.')])

    K(T, 2, p('En patient får 400 mg av ett läkemedel. Mängden i kroppen halveras var sjätte timme. Hur mycket finns kvar efter 24 timmar?'),
      [li(r'Antal halveringar: \(\frac{24}{6}=4\)', p('Mängden halveras fyra gånger.')),
       li(r'Halvering: faktorn \(0{,}5\) en gång per halveringstid', mt(r'400\cdot0{,}5^4=400\cdot\frac1{16}=25'))],
      'Det finns 25 mg kvar.', r'Hur många gånger hinner mängden halveras på 24 timmar?', 25, enhet='mg')

    Tb = tabell([r'\(t\) (år)', '0', '1', '2'], [[r'\(N(t)\)', '2000', '1800', '1620']])
    q = K(B, 2, p('Tabellen visar antalet fiskar i en sjö. Antalet minskar exponentiellt.') + Tb
          + p(r'Skriv en modell för \(N(t)\), antalet fiskar efter \(t\) år.'),
          [li(r'Förändringsfaktorn: \(a=\frac{N(1)}{N(0)}\)', mt(r'a=\frac{1800}{2000}=0{,}9')),
           li('Kontroll', mt(r'\frac{1620}{1800}=0{,}9')),
           li(MOD.replace('y=', 'N(t)=').replace('a^x', 'a^t'), mt(r'N(t)=2000\cdot0{,}9^t'))],
          r'\(N(t)=2000\cdot0{,}9^t\)', r'Startvärdet står vid \(t=0\). Hur stor del av fiskarna finns kvar efter ett år?', '2000*0,9^t',
          fmt='text', kg='Skriv bara högerledet, uttrycket i t.')
    uttryck(q, '2000*0,9^t')

    K(T, 2, p(r'Värdet av en lastbil är \(V(t)=240\,000\cdot0{,}85^t\) kronor, där \(t\) är antalet år efter köpet. Med hur många '
              'kronor minskar värdet under det första året?'),
      [li(r'Värdet efter ett år: \(V(1)\)', mt(r'V(1)=240\,000\cdot0{,}85=204\,000')),
       li(r'Minskningen: \(V(0)-V(1)\)', mt(r'240\,000-204\,000=36\,000'))],
      'Värdet minskar med 36 000 kr.', r'Beräkna värdet efter ett år och jämför med värdet vid köpet.', 36000, enhet='kr',
      formaga=('procedur', 'begrepp'))

    K(B, 2, p(r'För en exponentialfunktion \(f(x)=C\cdot a^x\), där \(a\gt0\), gäller att \(f(0)=20\) och \(f(2)=45\). Bestäm \(a\).'),
      [li(r'Startvärdet: \(f(0)=C\cdot a^0=C\)', mt(r'C=20')),
       li(r'Två steg från \(x=0\): \(f(2)=C\cdot a^2\)', al(r'20a^2=45', r'a^2=2{,}25')),
       li(r'Förändringsfaktorn är positiv, \(a\gt0\)', mt(r'a=\sqrt{2{,}25}=1{,}5'))],
      r'\(a=1{,}5\)', r'Från \(x=0\) till \(x=2\) multipliceras värdet med \(a\) två gånger.', 1.5, formaga=('procedur', 'problemlösning'))

    v = nara(45000 * 1.02 ** 10, 54854.74889976408, 1e-6)
    K(T, 2, p('En stad har 45 000 invånare, och antalet ökar med 2 % per år. Hur många invånare har staden om 10 år enligt modellen?'),
      [li(MOD.replace('y=', 'N(t)=').replace('a^x', 'a^t'), mt(r'N(t)=45\,000\cdot1{,}02^t')),
       li(r'Sätt in \(t=10\)', mt(r'N(10)=45\,000\cdot1{,}02^{10}\approx54\,855'))],
      'Staden har cirka 54 855 invånare.', r'Skriv en modell med startvärdet 45 000 och förändringsfaktorn för 2 % ökning.', v,
      mr=True, tol=0.5)

    K(F, 2, p('Priset på en jacka sänks med 20 %. Det nya priset är 360 kr. Vad kostade jackan före sänkningen?'),
      [li(r'Det nya priset är det gamla gånger \(0{,}80\)', mt(r'x\cdot0{,}80=360')),
       li(r'Dividera med \(0{,}80\)', mt(r'x=\frac{360}{0{,}80}=450')),
       li('Kontroll', p('20 % av 450 kr är 90 kr, och 450 − 90 = 360.'))],
      'Jackan kostade 450 kr.', r'Kalla det gamla priset \(x\). Vilken förändringsfaktor gör att \(x\) blir 360?', 450, enhet='kr',
      formaga=('procedur', 'problemlösning'))

    # ================================================================== nivå 3
    q = K(B, 3, p(r'För en exponentialfunktion \(f(x)=C\cdot a^x\), där \(a\gt0\), gäller att \(f(1)=12\) och \(f(3)=27\). '
                  r'Bestäm \(C\) och \(a\).'),
          [li(r'Dividera \(f(3)\) med \(f(1)\)', al(r'\frac{C\cdot a^3}{C\cdot a}=\frac{27}{12}', r'a^2=2{,}25')),
           li(r'Förändringsfaktorn är positiv, \(a\gt0\)', mt(r'a=\sqrt{2{,}25}=1{,}5')),
           li(r'Bestäm \(C\) ur \(f(1)=C\cdot a\)', mt(r'C\cdot1{,}5=12\quad\Rightarrow\quad C=8')),
           li('Kontroll', mt(r'f(3)=8\cdot1{,}5^3=8\cdot3{,}375=27'))],
          r'\(C=8\) och \(a=1{,}5\).', r'Om du dividerar \(f(3)\) med \(f(1)\) försvinner \(C\). Hur många faktorer \(a\) blir kvar?',
          [8, 1.5], formaga=('procedur', 'problemlösning'))
    ordnad(q, [8, 1.5], [r'\(C\)', r'\(a\)'])

    v = nara((1.30 ** (1 / 12) - 1) * 100, 2.21044505936159, 1e-9)
    K(F, 3, p('Ett värde ökar med 30 % på ett år. Ökningen sker med lika många procent varje månad. Med hur många procent ökar värdet per månad?'),
      [li(r'Månadsfaktorn \(a\) används 12 gånger på ett år', mt(r'a^{12}=1{,}30')),
       li(r'Dra tolfte roten ur', mt(r'a=1{,}30^{1/12}\approx1{,}0221')),
       li('Tolka', p('Värdet ökar med cirka 2,2 % per månad. Det är mindre än 30/12 = 2,5 %, eftersom ökningen räknas på det redan ökade värdet.'))],
      'Värdet ökar med cirka 2,2 % per månad.', r'Kalla månadsfaktorn \(a\). Vad blir \(a\) gånger sig själv tolv gånger?', v, enhet='%',
      mr=True, formaga=('problemlösning', 'begrepp'))

    for n in (9, 10):
        assert (1.05 ** n >= 1.6) == (n == 10)
    K(T, 3, p('Leo sätter in 10 000 kr på ett konto med räntan 5 % per år. Efter hur många hela år har beloppet för första gången '
              'vuxit till minst 16 000 kr?'),
      [li(r'Efter \(n\) år finns \(10\,000\cdot1{,}05^n\) kr', al(r'10\,000\cdot1{,}05^n\ge16\,000', r'1{,}05^n\ge1{,}6')),
       li('Pröva heltal', p(r'\(1{,}05^9\approx1{,}551\) räcker inte, men \(1{,}05^{10}\approx1{,}629\) räcker.')),
       li('Svar', p('Det första året då beloppet är minst 16 000 kr är år 10.'))],
      'Efter 10 år.', r'Hur många gånger ska faktorn 1,05 användas för att beloppet ska bli 1,6 gånger så stort? Pröva med räknaren.',
      10, mr=True, formaga=('problemlösning', 'procedur'))

    v = nara(60 * 0.5 ** 2.5, 10.606601717798213, 1e-9)
    K(T, 3, p('Ett radioaktivt ämne har halveringstiden 8 år. Ett prov innehåller från början 60 g av ämnet. Hur mycket finns kvar efter 20 år?'),
      [li(r'Antal halveringstider: \(\frac{20}{8}=2{,}5\)', p('Mängden ska multipliceras med 0,5 två och en halv gånger.')),
       li(r'Modell: \(m(t)=60\cdot0{,}5^{t/8}\)', mt(r'm(20)=60\cdot0{,}5^{2{,}5}\approx10{,}6')),
       li('Rimlighet', p('Efter 16 år är det 15 g och efter 24 år 7,5 g. 10,6 g ligger mellan.'))],
      'Det finns cirka 10,6 g kvar.', r'Hur många halveringstider är 20 år? Exponenten behöver inte vara ett heltal.', v, enhet='g',
      mr=True, formaga=('procedur', 'begrepp'))

    for n in (8, 9):
        assert (8500 * 1.05 ** n > 10000 * 1.03 ** n) == (n == 9)
    K(T, 3, p('Amir har 10 000 kr på ett konto med räntan 3 % per år. Sara har 8 500 kr på ett konto med räntan 5 % per år. '
              'Efter hur många hela år har Sara för första gången mer pengar än Amir?'),
      [li(r'Modeller: \(A(t)=10\,000\cdot1{,}03^t\) och \(S(t)=8500\cdot1{,}05^t\)', p('Båda räknas fram för hela år.')),
       li('Pröva heltal', p(r'Efter 8 år: \(A\approx12\,668\) och \(S\approx12\,558\). Efter 9 år: \(A\approx13\,048\) och \(S\approx13\,186\).')),
       li('Svar', p('Sara har mer pengar för första gången efter 9 år.'))],
      'Efter 9 år.', r'Skriv en modell för varje konto. Räkna ut båda för några heltal \(t\) och jämför.', 9, mr=True,
      formaga=('problemlösning', 'modellering'))

    # ================================================================== nivå 4
    v = nara((2 ** 0.2 - 1) * 100, 14.869835499703509, 1e-9)
    K(F, 4, p('Antalet användare av en app fördubblas på 5 år. Antag att ökningen är lika många procent varje år. Med hur många '
              'procent ökar antalet per år?'),
      [li(r'Årsfaktorn \(a\) används fem gånger', mt(r'a^5=2')),
       li(r'Dra femte roten ur', mt(r'a=2^{1/5}\approx1{,}149')),
       li('Tolka', p('Antalet ökar med cirka 14,9 % per år. Det är mindre än 100/5 = 20 %, eftersom ökningen räknas på allt fler användare.'))],
      'Antalet ökar med cirka 14,9 % per år.', r'Startvärdet behövs inte. Vad ska \(a^5\) vara om antalet fördubblas?', v, enhet='%', mr=True,
      formaga=('problemlösning', 'begrepp'))

    assert abs(1250 * 1.2 ** 3 - 2160) < 1e-9
    K(B, 4, p('Antalet medlemmar i en förening ökar exponentiellt. År 2018 hade föreningen 1 250 medlemmar och år 2021 hade den '
              '2 160 medlemmar. Hur många medlemmar hade föreningen år 2019?'),
      [li(r'Tre år från 2018 till 2021: \(1250\cdot a^3=2160\)', mt(r'a^3=\frac{2160}{1250}=1{,}728')),
       li(r'Dra tredje roten ur', mt(r'a=\sqrt[3]{1{,}728}=1{,}2')),
       li(r'År 2019 är ett år efter 2018', mt(r'1250\cdot1{,}2=1500'))],
      'Föreningen hade 1 500 medlemmar.', r'Hur många gånger används förändringsfaktorn mellan 2018 och 2021?', 1500, mr=True,
      formaga=('problemlösning', 'procedur'))

    v = nara((1.05 ** 3 * 0.88 - 1) * 100, 1.8710000000000049, 1e-9)
    K(F, 4, p('En cykel kostar 800 kr. Priset höjs med 5 % per år i tre år och sänks sedan med 12 % på en rea. Med hur många '
              'procent har priset förändrats totalt jämfört med 800 kr?'),
      [li(r'Total förändringsfaktor: \(1{,}05^3\cdot0{,}88\)', mt(r'1{,}05^3\cdot0{,}88\approx1{,}1576\cdot0{,}88\approx1{,}0187')),
       li('Tolka', p('Faktorn är större än 1, så priset har ökat med cirka 1,9 %, trots rean.')),
       li('Kontroll med kronor', mt(r'800\cdot1{,}0187\approx815\ \text{kr}'))],
      'Priset har ökat med cirka 1,9 %.', r'Multiplicera alla förändringsfaktorer. Priset 800 kr behövs inte för procenten.', v, enhet='%',
      mr=True, formaga=('procedur', 'resonemang'))

    # ================================================================== nivå 5
    q = K(B, 5, p(r'För en exponentialfunktion \(f(x)=C\cdot a^x\) gäller att \(f(0)+f(1)=45\) och \(f(1)+f(2)=67{,}5\). Bestäm \(C\) och \(a\).'),
          [li(r'Bryt ut i båda villkoren', al(r'C+Ca=C(1+a)=45', r'Ca+Ca^2=Ca(1+a)=67{,}5')),
           li(r'Dividera det andra villkoret med det första', mt(r'a=\frac{67{,}5}{45}=1{,}5')),
           li(r'Bestäm \(C\)', mt(r'C\cdot2{,}5=45\quad\Rightarrow\quad C=18')),
           li('Kontroll', p(r'\(f(0)=18\), \(f(1)=27\), \(f(2)=40{,}5\). \(18+27=45\) och \(27+40{,}5=67{,}5\).'))],
          r'\(C=18\) och \(a=1{,}5\).', r'Båda summorna innehåller faktorn \(1+a\). Vad händer om du dividerar den ena summan med den andra?',
          [18, 1.5], formaga=('problemlösning', 'resonemang'))
    ordnad(q, [18, 1.5], [r'\(C\)', r'\(a\)'])

    assert 100 + 100 * 0.8 + 100 * 0.8 ** 2 == 244
    K(T, 5, p('En patient tar 100 mg av ett läkemedel varje morgon. Under ett dygn försvinner 20 % av den mängd läkemedel som finns i '
              'kroppen. Hur mycket läkemedel finns i kroppen direkt efter den tredje dosen?'),
      [li(r'Varje dygn multipliceras mängden med \(0{,}8\)', p('Före varje ny dos har mängden minskat med 20 %.')),
       li('Följ mängden dos för dos', al(r'\text{Efter dos 1: }100', r'\text{Efter dos 2: }100\cdot0{,}8+100=180',
                                         r'\text{Efter dos 3: }180\cdot0{,}8+100=244')),
       li('Kontroll som summa', mt(r'100\cdot0{,}8^2+100\cdot0{,}8+100=64+80+100=244'))],
      'Det finns 244 mg i kroppen.', r'Följ mängden ett dygn i taget. Vad finns kvar av förra mängden när nästa dos tas?', 244, enhet='mg',
      formaga=('problemlösning', 'modellering'))
    return G.U


if __name__ == '__main__':
    bygg()
    G.main({1: 12, 2: 10, 3: 5, 4: 3, 5: 2})
