"""Granskade skarvar i Ma3. Kör med --skriv för att uppdatera banken."""
import json
import re
import sys
from pathlib import Path
from a_uppgifter_hjalp import al, facit, li, mt, p

FIL = Path(__file__).resolve().parents[1] / 'uppgiftermato1.js'


def två(vänster, v, höger, h, namn='f(x)'):
    return p(r'\[' + namn + r'=\begin{cases}' + vänster + ' &amp; ' + v
             + r'\\' + höger + ' &amp; ' + h + r'\end{cases}\]')


def ändra(q):
    def skriv(nr, text, tips, lösning=None, kommentarer=None):
        t = q[nr]
        if '{figur}' in text:
            figur = re.search(r'<span class="fig">.*?</span>', t['t'], re.S)[0]
            text = text.replace('{figur}', figur)
        t['t'], t['ledtrad'] = text, p(tips)
        if lösning:
            t['s'] = lösning
        if kommentarer:
            assert len(kommentarer) == len(t['alternativ'])
            for alt, kommentar in zip(t['alternativ'], kommentarer):
                alt['kommentar'] = kommentar

    skriv('3.1143', två('x^2', r'x\le1', 'ax+b', r'x\gt1')
          + p(r'Bestäm \(a\) och \(b\) så att \(f\) är deriverbar vid \(x=1\).')
          + p(r'Flytta sedan skarven till \(x=t\) och välj \(a\) och \(b\) så att \(f\) är deriverbar där. Visa att linjen då aldrig ligger över parabeln \(y=x^2\).'),
          r'Vilken lutning har parabeln vid \(x=t\)? Bestäm tangenten och skriv skillnaden mellan parabelns och linjens höjd som en kvadrat.',
          facit([
              li(r'Tangenten vid \(x=1\)', p(r'Parabeln har lutningen \(2x\). I punkten \((1,1)\) är den 2, så \(a=2\).'),
                 mt(r'1=2+b\quad\Rightarrow\quad b=-1')),
              li(r'Tangenten vid \(x=t\)', p(r'Nu är lutningen \(a=2t\). Linjen går genom \((t,t^2)\).'),
                 al(r't^2=2t\cdot t+b', r'b=-t^2')),
              li(r'Jämför höjderna vid varje \(x\)', al(r'x^2-(2tx-t^2)', r'=(x-t)^2\ge0'),
                 p(r'Skillnaden är noll bara när \(x=t\). I alla andra punkter ligger linjen under parabeln.'))
          ], r'\(a=2\) och \(b=-1\). För en valfri skarv gäller \(2tx-t^2\le x^2\) för alla \(x\).'))
    q['3.1143'].update(manuellKomplettering=[False, True],
                       kgInstruktion='Fyll i a och b för skarven vid x = 1. Jämför sedan ditt bevis med facit.')

    skriv('3.1159', p(r'I vilka av punkterna A, B, C och D är \(f\) inte deriverbar?') + '{figur}',
          'Följ grafen genom varje punkt. Var ändras lutningen tvärt? Var gör grafen ett hopp?',
          kommentarer=[
              'I B möts en stigande kurva och en fallande linje. Lutningen byter från 2 till −1.',
              'Vid D slutar linjen i en öppen punkt. Den fyllda punkten ligger högre upp vid samma x. Grafen gör ett hopp.',
              'Kurvan böjer sig mjukt genom A. Där har den en bestämd tangent.',
              'C ligger mitt på den fallande linjen. Lutningen är −1 på båda sidor om C.'])
    q['3.1159']['t'] = q['3.1159']['t'].replace('x="326.0" y="169.0"', 'x="298.0" y="165.0"')

    skriv('3.1162', två('x^2', r'x\lt1', '3x-2', r'x\ge1')
          + p(r'Vilka värden närmar sig grafens lutning när \(x\) går mot 1 från vänster respektive från höger?') + '{figur}',
          r'På kurvan ändras lutningen med \(x\). Derivera \(x^2\) och låt \(x\) gå mot 1. Läs sedan av linjens lutning i formeln.')

    skriv('3.1163', två('ax^2', r'x\le2', '8x+b', r'x\gt2')
          + p(r'Bestäm \(a\) och \(b\) så att \(f\) är deriverbar vid \(x=2\).'),
          r'Linjen lutar 8. Vilket \(a\) ger parabeln den lutningen vid \(x=2\)? Välj sedan \(b\) så att delarna möts.',
          facit([li(r'Parabelns lutning vid \(x=2\)', p(r'Derivatan av \(ax^2\) är \(2ax\). Den ska bli 8.'),
                    mt(r'4a=8\quad\Rightarrow\quad a=2')),
                 li(r'Linjen ska gå genom \((2,8)\)', p(r'Parabelns höjd är \(2\cdot2^2=8\).'),
                    al(r'8=8\cdot2+b', 'b=-8'))], r'\(a=2\) och \(b=-8\)'))

    q['3.1190']['alternativ'][0]['txt'] = 'Hastigheten saknar derivata vid t = 4.'
    q['3.1190']['alternativ'][2]['txt'] = 'Accelerationen är 2,5 m/s² vid t = 4.'
    skriv('3.1190', p(r'Grafen visar en modell av en bils hastighet \(v(t)\). Accelerationen är \(v^{\prime}(t)\). Vilket påstående stämmer precis vid \(t=4\) s?') + '{figur}',
          'Hur mycket ökar hastigheten per sekund före 4 s? Hur ändras den efter 4 s?',
          facit([li(r'Före \(t=4\)', p('Hastigheten ökar från 0 till 20 m/s på fyra sekunder.'),
                    mt(r'\frac{20-0}{4}=5\ \text{m/s}^2')),
                 li(r'Efter \(t=4\)', p('Hastigheten är konstant. Accelerationen är då noll.')),
                 li(r'Precis vid \(t=4\)', p('Grafen har ett hörn. De två lutningarna skiljer sig.'))],
                'I modellen saknar hastigheten derivata vid 4 s.'),
          ['Grafen har lutningen 5 före 4 s och 0 efteråt. I hörnet finns ingen entydig acceleration.',
           '5 m/s² är accelerationen under de första fyra sekunderna. Den beräkningen använder bara den stigande delen.',
           '2,5 är medelvärdet av lutningarna. För att derivatan ska finnas måste lutningarna från båda håll vara lika.',
           'De två linjerna möts vid 20 m/s. Hastigheten är därför kontinuerlig genom hela övergången.'])

    skriv('3.1191', p(r'Funktionen \(f\) är kontinuerlig vid \(x=1\). Tabellen visar vad differenskvoten')
          + p(r'\[\frac{f(1+h)-f(1)}{h}\]') + p(r'närmar sig när \(h\) går mot 0.')
          + re.search(r'<table.*?</table>', q['3.1191']['t'], re.S)[0] + p(r'Vad kan du säga om \(f^{\prime}(1)\)?'),
          r'Om \(h\) är negativt ligger \(1+h\) till vänster om 1. Vilken sida motsvarar den andra raden?',
          kommentarer=[
              'Kvoten går mot 2 från vänster och −1 från höger. Då saknar den ett gemensamt gränsvärde trots att grafen hänger ihop.',
              '2 kommer från raden med negativa h. Kontrollera även raden där h är positivt.',
              'Medelvärdet 0,5 ligger mellan talen i tabellen. Kvoten närmar sig aldrig det medelvärdet när h går mot 0.',
              '−1 gäller när h går mot 0 genom positiva värden. Vad visar raden för negativa h?'])

    skriv('3.1192', två('x+a', r'x\lt2', 'x^2', r'x\ge2')
          + p(r'Vilket värde på \(a\) gör \(f\) kontinuerlig vid \(x=2\)?'),
          r'Beräkna först \(f(2)\) med den undre raden. Vilket värde måste \(x+a\) närma sig från vänster?')

    skriv('3.1193', p(r'Figuren visar en del av en berg- och dalbana. Höjden \(h(x)\) och det horisontella avståndet \(x\) mäts i meter.')
          + två('0{,}1x^2', r'0\le x\le10', '2x-10', r'x\gt10', 'h(x)')
          + p(r'Är \(h\) deriverbar vid \(x=10\)?') + '{figur}',
          r'Vilken höjd når den böjda delen vid \(x=10\)? Jämför även dess lutning där med den raka delens lutning.',
          facit([li(r'Höjden vid \(x=10\)', al(r'0{,}1\cdot10^2=10', r'2\cdot10-10=10')),
                 li(r'Lutningen vid \(x=10\)', p(r'Den böjda delen har lutningen \(0{,}2x\).'),
                    mt(r'0{,}2\cdot10=2'), p('Den raka delen har också lutningen 2.'))],
                r'Ja, \(h\) är deriverbar vid \(x=10\).'),
          ['Båda delarna når höjden 10 m. Kurvans lutning är då 0,2 · 10 = 2, samma som linjens.',
           'En kurva kan övergå i en rät linje utan ett hörn. Det händer när linjen är tangent till kurvan i skarven.',
           'Pröva båda uttrycken vid x = 10. Både 0,1 · 100 och 20 − 10 ger 10.',
           'Två delar kan mötas i ett hörn. Kontrollera därför också vilken lutning kurvan har när den når linjen.'])
    q['3.1193']['t'] = q['3.1193']['t'].replace('En vägprofil', 'En del av en berg- och dalbana')
    q['3.1193']['typ'] = 'skarv i en berg- och dalbana'

    skriv('3.1194', p(r'Vilken av funktionerna har en derivata för varje reellt \(x\)?'),
          r'Undersök \(x=0\) i varje alternativ. Finns ett värde där? Möts delarna med samma lutning?',
          facit([li(r'Derivera \(x^3-2x\)', mt(r'f^{\prime}(x)=3x^2-2'), p(r'Det uttrycket fungerar för alla reella \(x\).')),
                 li(r'Pröva de andra vid \(x=0\)', p(r'\(1/x\) saknar värde där. Grafen med värdena 1 och 2 har ett hopp. Linjerna med lutningarna 1 och 2 bildar ett hörn.'))],
                r'\(f(x)=x^3-2x\)'),
          [r'Derivatan är \(3x^2-2\). Du kan sätta in vilket reellt tal som helst i det uttrycket.',
           'Vid x = 0 blir nämnaren noll. Där saknar funktionen både värde och derivata.',
           'Till vänster om 0 är värdet 1. Vid 0 blir det 2. Hoppet gör att derivatan saknas där.',
           'Linjerna möts i origo med lutningarna 1 och 2. Där bildas ett hörn.'])

    skriv('3.1213', två('ax^2+bx', r'x\le1', 'x^3+c', r'x\gt1')
          + p(r'Grafen går genom \((-1,2)\). Bestäm \(a\), \(b\) och \(c\) så att \(f\) är deriverbar vid \(x=1\).'),
          r'Punkten \((-1,2)\) och lutningarna vid \(x=1\) ger två ekvationer i \(a\) och \(b\). Hur kan du sedan få fram \(c\)?',
          facit([li(r'Punkten \((-1,2)\)', mt('a-b=2')),
                 li(r'Lika lutning vid \(x=1\)', p(r'Jämför \(2ax+b\) och \(3x^2\).'), mt('2a+b=3')),
                 li(r'Addera så att \(b\) försvinner', al(r'3a=5\quad\Rightarrow\quad a=\frac53', r'b=a-2=-\frac13')),
                 li(r'Lika höjd vid \(x=1\)', al(r'a+b=1+c', r'c=\frac53-\frac13-1=\frac13'))],
                r'\(a=\frac53\), \(b=-\frac13\) och \(c=\frac13\)'))

    skriv('3.1269', två('x^2+a', r'x\le1', '3x-1', r'x\gt1')
          + p(r'a) Bestäm \(a\) så att grafen hänger ihop vid \(x=1\).')
          + p(r'b) Vilka värden närmar sig lutningen när \(x\) går mot 1 från vänster respektive från höger?'),
          r'Börja med höjden vid \(x=1\). Derivera sedan varje uttryck för sig. Hur påverkar konstanten \(a\) lutningen?',
          facit([li(r'a) Höjden vid \(x=1\)', al(r'1+a=3\cdot1-1', 'a=1')),
                 li(r'b) Lutningarna när \(x\) går mot 1', p(r'Från vänster går \(2x\) mot 2. Till höger har linjen hela tiden lutningen 3.'),
                    p('Delarna möts i ett hörn. Funktionen är kontinuerlig men saknar derivata där.'))],
                r'a) \(a=1\). b) 2 från vänster och 3 från höger.'))

    skriv('3.1270', p(r'\[g(x)=|x-3|+|x+1|\]') + p(r'För vilka \(x\) är \(g\) inte deriverbar?'),
          r'Var byter \(x-3\) och \(x+1\) tecken? Jämför summans lutning på var sida om varje sådant ställe.',
          facit([li(r'Teckenbyten vid \(-1\) och 3', p(r'\(x+1\) byter tecken vid \(-1\) och \(x-3\) vid 3.')),
                 li(r'Skriv om \(g\) utan belopp', mt(r'g(x)=\begin{cases}-2x+2 &amp; x\lt-1\\4 &amp; -1\le x\le3\\2x-2 &amp; x\gt3\end{cases}')),
                 li(r'Lutningen ändras två gånger', p('Från vänster till höger är lutningen först −2, sedan 0 och sist 2. Grafen har ett hörn vid varje byte.'))],
                r'\(x=-1\) och \(x=3\)'))

    skriv('3.1285', p('Figuren visar den första delen av grafen.') + två('x^3', r'x\le1', 'kx-2', r'x\gt1')
          + '{figur}' + p(r'Vilket \(k\) gör att linjen fortsätter från kurvans slutpunkt?'),
          r'Läs av punkten där kurvan slutar. Sätt in punktens koordinater i \(y=kx-2\).',
          facit([li(r'Kurvans slutpunkt vid \(x=1\)', p(r'Eftersom \(1^3=1\) är slutpunkten \((1,1)\).')),
                 li(r'Linjen ska gå genom \((1,1)\)', mt(r'1=k-2\quad\Rightarrow\quad k=3'))], r'\(k=3\)'))

    skriv('3.1287', två('2x', r'x\lt1', '2x+1', r'x\ge1')
          + p(r'Båda linjerna har lutningen 2. Är \(f\) deriverbar vid \(x=1\)?') + '{figur}',
          r'Jämför höjden på den öppna punkten med \(f(1)\). Vad krävs för att grafen ska hänga ihop?',
          kommentarer=[
              r'Den öppna punkten ligger vid \((1,2)\) och den fyllda vid \((1,3)\). Hoppet gör att derivatan saknas.',
              'Lika lutning visar att linjerna är parallella. Undersök också om de möts vid x = 1.',
              'Den fyllda punkten visar värdet vid x = 1. För kontinuitet måste grafen även närma sig den höjden från vänster.',
              'På varje rät del är derivatan 2. Det är i övergången mellan delarna som problemet uppstår.'])

    skriv('3.1391', två('ax', r'x\lt3', 'x^2-3', r'x\ge3')
          + p(r'Bestäm \(a\) så att \(f\) blir kontinuerlig vid \(x=3\).'),
          r'Vilken punkt börjar parabeln i? Linjen \(y=ax\) ska gå genom den punkten.')
    skriv('3.1392', två('x^2', r'x\le3', 'kx-9', r'x\gt3')
          + p(r'Vilken lutning \(k\) ska linjen ha för att \(f\) ska vara deriverbar vid \(x=3\)?'),
          r'Bestäm först lutningen på parabelns tangent vid \(x=3\). Kontrollera sedan att linjen går genom tangeringspunkten.')

    skriv('3.1394', p(r'Priset \(K(x)\) i kronor för att skicka ett paket beror på vikten \(x\) i kg.')
          + två('60+12x', r'0\lt x\le5', '90+6x', r'x\gt5', 'K(x)')
          + p(r'Hur snabbt ökar priset med vikten vid 3 kg och vid 8 kg? Bestäm \(K^{\prime}(3)\) och \(K^{\prime}(8)\).'),
          r'Välj rätt rad för varje vikt. Vilken del av priset ändras när \(x\) ökar?',
          facit([li(r'För 3 kg gäller \(K(x)=60+12x\)', p('Grundavgiften ändras inte med vikten. Varje extra kg kostar 12 kr fram till 5 kg.'),
                    mt(r'K^{\prime}(3)=12')),
                 li(r'För 8 kg gäller \(K(x)=90+6x\)', p('Över 5 kg kostar varje extra kg 6 kr.'), mt(r'K^{\prime}(8)=6'))],
                r'\(K^{\prime}(3)=12\) kr/kg och \(K^{\prime}(8)=6\) kr/kg.'))
    q['3.1394']['svarEnhet'] = ['kr/kg', 'kr/kg']

    skriv('3.1397', två('0{,}5x^2', r'x\le2', '2x+c', r'x\gt2')
          + p(r'Bestäm \(c\) så att \(f\) blir kontinuerlig vid \(x=2\). Är \(f\) då också deriverbar där? Motivera.'),
          r'Välj \(c\) så att linjen möter parabeln. Jämför sedan linjens lutning med parabelns i mötespunkten.',
          facit([li(r'Samma höjd vid \(x=2\)', al(r'0{,}5\cdot2^2=2\cdot2+c', '2=4+c', 'c=-2')),
                 li(r'Jämför lutningarna vid \(x=2\)', p(r'Derivatan av \(0{,}5x^2\) är \(x\). Kurvans lutning är därför 2 i mötespunkten. Linjen har också lutningen 2.'))],
                r'\(c=-2\). Ja, \(f\) är då deriverbar vid \(x=2\).'))
    q['3.1397'].update(manuellKomplettering=True, kgInstruktion='Fyll i c. Jämför sedan din motivering med facit.')
    skriv('3.1399', två('x^2+ax', r'x\le2', '3x+b', r'x\gt2')
          + p(r'Bestäm \(a\) och \(b\) så att linjen blir tangent till parabeln vid \(x=2\).'),
          r'Vilken av konstanterna påverkar lutningen? Börja med den och använd sedan höjden vid \(x=2\).')

    skriv('3.1402', p(r'På en kulbana mäts höjden \(h(x)\) och det horisontella avståndet \(x\) i decimeter.')
          + två('0{,}1x^2', r'0\le x\le5', 'x+d', r'x\gt5', 'h(x)')
          + p(r'Bestäm \(d\) så att banan hänger ihop. Har banan då en knyck vid \(x=5\)? Motivera.'),
          r'Börja med att beräkna höjden där den böjda delen slutar. Hur lutar banan på var sida om skarven?',
          facit([li(r'Samma höjd vid \(x=5\)', al(r'0{,}1\cdot5^2=5+d', r'2{,}5=5+d', r'd=-2{,}5')),
                 li(r'Kurvans lutning är \(0{,}2x\)', mt(r'0{,}2\cdot5=1'), p('Den raka delen har också lutningen 1. Linjen är tangent till kurvan i skarven.'))],
                r'\(d=-2{,}5\). Nej, banan går ihop utan knyck.'))
    q['3.1402'].update(manuellKomplettering=True, kgInstruktion='Fyll i d. Jämför sedan din motivering med facit.')

    skriv('3.1540', två('x^2-2x', r'x\le3', 'kx-9', r'x\gt3')
          + p(r'Bestäm \(k\) så att \(f\) är deriverbar vid \(x=3\).'),
          r'Vilken lutning har kurvan där den slutar? Pröva om linjen med den lutningen går genom slutpunkten.',
          facit([li(r'Parabelns lutning är \(2x-2\)', mt(r'k=2\cdot3-2=4')),
                 li(r'Kontrollera höjden vid \(x=3\)', al(r'3^2-2\cdot3=3', r'4\cdot3-9=3'),
                    p('Båda delarna når samma höjd med samma lutning.'))], r'\(k=4\)'))
    skriv('3.1541', två('a-x^2', r'x\lt2', 'x+1', r'x\ge2')
          + p(r'a) Vilket \(a\) får grafen att hänga ihop vid \(x=2\)?') + p(r'b) Bestäm \(f^{\prime}(-1)\).'),
          r'Låt parabeln nå samma höjd som linjen vid \(x=2\). Vilket uttryck ska du derivera för \(x=-1\)?')
    skriv('3.1542', p(r'En bil startar vid ett trafikljus. Efter \(t\) sekunder har den kört \(s(t)\) meter.')
          + två('t^2', r'0\le t\le10', '20t-100', r't\gt10', 's(t)')
          + p('Vilken fart har bilen efter 5 sekunder och efter 15 sekunder?'),
          r'Farten är sträckans derivata. Vilket uttryck för \(s(t)\) gäller före 10 sekunder och vilket gäller efteråt?')
    q['3.1542']['svarEnhet'] = ['m/s', 'm/s']
    skriv('3.1544', två('kx^2', r'x\le4', '4x-8', r'x\gt4')
          + p(r'Vilket värde på \(k\) gör \(f\) deriverbar vid \(x=4\)?'),
          r'Derivera \(kx^2\) med \(k\) som konstant. Sätt lutningen vid \(x=4\) lika med linjens och kontrollera höjden.')
    skriv('3.1545', två('ax+1', r'x\lt2', 'x^2-a', r'x\ge2')
          + p(r'Bestäm \(a\) så att grafen hänger ihop vid \(x=2\).'),
          r'Sätt in 2 i båda uttrycken. Du får en ekvation med \(a\) på båda sidor om likhetstecknet.')

    skriv('3.1546', p(r'I en förenklad modell är \(x\) månadslönen i kronor och \(S(x)\) skatten i kronor.')
          + p(r'Upp till \(50\,000\) kr är \(S(x)=0{,}32x\). Vid högre lön är')
          + p(r'\[S(x)=0{,}52x-10\,000.\]')
          + p(r'Hur mycket ökar skatten per extra krona i lön? Bestäm \(S^{\prime}(40\,000)\) och \(S^{\prime}(60\,000)\).'),
          'Vilken formel gäller vid varje lön? Vilken term försvinner när du deriverar den andra formeln?',
          facit([li(r'Vid \(40\,000\) kr', p('En extra krona beskattas med 32 öre.'), mt(r'S^{\prime}(40\,000)=0{,}32')),
                 li(r'Vid \(60\,000\) kr', p(r'Konstanten \(-10\,000\) har derivatan noll. På den extra kronan går 52 öre till skatt.'),
                    mt(r'S^{\prime}(60\,000)=0{,}52'))], r'\(0{,}32\) respektive \(0{,}52\) kr per extra krona.'))

    skriv('3.1548', p(r'\[f(x)=|2x-6|\]') + p(r'a) Vid vilket \(x\) saknar \(f\) derivata?') + p(r'b) Bestäm \(f^{\prime}(5)\).'),
          r'Var byter \(2x-6\) tecken? Skriv om uttrycket utan belopp på var sida om den punkten.',
          facit([li(r'a) Teckenbyte vid \(2x-6=0\)', p(r'För \(x\lt3\) är uttrycket \(6-2x\). För \(x\gt3\) är det \(2x-6\). Lutningen ändras från −2 till 2 vid \(x=3\).')),
                 li(r'b) Vid \(x=5\) gäller \(f(x)=2x-6\)', mt(r'f^{\prime}(5)=2'))], r'a) \(x=3\). b) \(f^{\prime}(5)=2\).'))
    skriv('3.1549', två('-x^2+8x', r'x\le5', '-2x+25', r'x\gt5')
          + p('Bestäm derivatan i de tre punkterna.') + p(r'a) \(f^{\prime}(2)\)') + p(r'b) \(f^{\prime}(7)\)') + p(r'c) \(f^{\prime}(5)\)'),
          r'Vid \(x=2\) och \(x=7\) räcker en rad i taget. Vid \(x=5\) behöver du jämföra både höjd och lutning.',
          facit([li(r'a) Parabelns lutning är \(-2x+8\)', mt(r'f^{\prime}(2)=-4+8=4')),
                 li(r'b) Linjens lutning är \(-2\)', mt(r'f^{\prime}(7)=-2')),
                 li(r'c) Skarven vid \(x=5\)', al(r'-5^2+8\cdot5=15', r'-2\cdot5+25=15'),
                    p(r'Delarna möts. Parabelns lutning är \(-2\cdot5+8=-2\), samma som linjens.'))],
                r'a) \(4\) &nbsp; b) \(-2\) &nbsp; c) \(-2\)'))

    skriv('3.1551', två('x^3+1', r'x\lt1', '3x-1', r'x\ge1')
          + p(r'Bestäm \(f^{\prime}(1)\) i skarven mellan kurvan och linjen.'),
          r'Kontrollera att linjen och kurvan möts. Vilket värde närmar sig kurvans lutning när \(x\) går mot 1?')
    skriv('3.1552', två('ax^2-1', r'x\le2', '6x+b', r'x\gt2')
          + p(r'Vilka värden på \(a\) och \(b\) gör \(f\) deriverbar vid \(x=2\)?'),
          r'Linjen lutar 6 oavsett värdet på \(b\). Använd lutningen för att hitta \(a\) och mötespunkten för att hitta \(b\).')
    skriv('3.1554', två('x^3-3x', r'x\le2', 'kx+m', r'x\gt2')
          + p(r'Bestäm \(k\) och \(m\) så att linjen fortsätter från kurvans slutpunkt utan att bilda ett hörn.'),
          r'Bestäm tangentens lutning vid \(x=2\). Vilken punkt på kurvan måste linjen gå genom?',
          facit([li(r'Kurvans lutning är \(3x^2-3\)', mt(r'k=3\cdot2^2-3=9')),
                 li(r'Slutpunkten vid \(x=2\)', mt(r'2^3-3\cdot2=2')),
                 li(r'Linjen går genom \((2,2)\)', al(r'2=9\cdot2+m', 'm=-16'))], r'\(k=9\) och \(m=-16\)'))
    skriv('3.1556', två('x^3+ax', r'x\le1', 'bx^2', r'x\gt1')
          + p(r'Bestäm \(a\) och \(b\) så att \(f\) är deriverbar vid \(x=1\).'),
          r'Börja med höjden vid \(x=1\). Hur kan du uttrycka \(b\) med hjälp av \(a\)? Använd det när du jämför lutningarna.')
    skriv('3.1557', p(r'En skateramp har en rak och en böjd del. Höjden \(h(x)\) och det horisontella avståndet \(x\) mäts i meter.')
          + två('0{,}5x', r'0\le x\le2', 'a(x-4)^2+c', r'2\lt x\le4', 'h(x)')
          + '{figur}' + p(r'Bestäm \(a\) och \(c\) så att delarna möts utan knyck vid \(x=2\).'),
          r'Utveckla kvadraten i \(a(x-4)^2+c\) och derivera. Vilken lutning måste den böjda delen ha där den raka delen slutar?',
          facit([li(r'Den böjda delens lutning vid \(x=2\)', p(r'Utveckla till \(ax^2-8ax+16a+c\). Derivatan är \(2ax-8a\).'),
                    mt(r'2a\cdot2-8a=-4a')),
                 li(r'Den raka delen lutar \(0{,}5\)', al(r'-4a=0{,}5', r'a=-0{,}125')),
                 li(r'Höjden vid \(x=2\) är 1 m', al(r'1=-0{,}125\cdot4+c', r'c=1{,}5'))],
                r'\(a=-0{,}125\) och \(c=1{,}5\)'))
    skriv('3.1558', två('x^2', r'x\le a', '6x-9', r'x\gt a')
          + p(r'Var ska skarven ligga för att \(f\) ska vara deriverbar? Bestäm \(a\).'),
          r'Vid vilket \(x\) har parabeln samma lutning som linjen? Kontrollera att de också möts där.',
          facit([li(r'Jämför lutningarna vid \(x=a\)', p(r'Parabeln har lutningen \(2a\) och linjen lutningen 6.'),
                    mt(r'2a=6\quad\Rightarrow\quad a=3')),
                 li(r'Kontrollera höjden vid \(x=3\)', al(r'3^2=9', r'6\cdot3-9=9'),
                    p('Linjen är tangent till parabeln där de möts.'))], r'\(a=3\)'))
    skriv('3.1559', två('ax^2+b', r'x\le1', r'\dfrac4x', r'x\gt1')
          + p(r'Bestäm \(a\) och \(b\) så att \(f\) är deriverbar vid \(x=1\).'),
          r'Skriv \(4/x\) som en potens av \(x\) gånger 4. Jämför först lutningarna vid \(x=1\) och sedan höjderna.')
    skriv('3.1560', två('e^{2x}', r'x\le0', 'x^2+ax+b', r'x\gt0')
          + p(r'Vilka värden på \(a\) och \(b\) får kurvorna att mötas med samma lutning vid \(x=0\)?'),
          r'Vad blir \(e^{2x}\) och dess derivata vid \(x=0\)? Jämför med parabelns höjd och lutning där.')
    skriv('1.1579', två('ax+2', r'x\lt4', '3x+12', r'x\ge4')
          + p(r'Bestäm \(a\) så att \(\displaystyle\lim_{x\to4}f(x)\) finns.'),
          r'Vilket värde närmar sig \(3x+12\) från höger? Välj \(a\) så att \(ax+2\) närmar sig samma värde från vänster.')
    skriv('1.1679', två('ax^2', r'x\lt2', 'x+7', r'x\ge2')
          + p(r'För vilket \(a\) finns \(\displaystyle\lim_{x\to2}f(x)\)?'),
          r'Låt \(x\) gå mot 2 i varje uttryck. Behåll \(a\) som en konstant när du beräknar vänstergränsvärdet.',
          facit([li(r'När \(x\) går mot 2', al(r'\lim_{x\to2^-}ax^2=4a', r'\lim_{x\to2^+}(x+7)=9')),
                 li(r'Välj \(a\) så att gränsvärdena är lika', mt(r'4a=9\quad\Rightarrow\quad a=2{,}25'))],
                r'\(a=2{,}25\)'))
    skriv('1.1687', två(r'\dfrac{x^2-4}{x-2}', r'x\lt2', r'\dfrac{x^2-5x+6}{x-2}', r'x\gt2').replace(r'\\', r'\\[5pt]')
          + p(r'Beräkna vänster- och högergränsvärdet när \(x\to2\). Finns \(\displaystyle\lim_{x\to2}f(x)\)? Motivera.'),
          r'Båda täljarna har faktorn \(x-2\). Förkorta när \(x\ne2\) och jämför vad som återstår på de två sidorna.',
          facit([li(r'Från vänster, \(x\lt2\)', mt(r'x^2-4=(x-2)(x+2)'),
                    p(r'Förkorta med \(x-2\). Då återstår \(x+2\), som går mot 4.')),
                 li(r'Från höger, \(x\gt2\)', mt(r'x^2-5x+6=(x-2)(x-3)'),
                    p(r'Efter förkortning återstår \(x-3\), som går mot \(-1\).')),
                 li(r'Jämför när \(x\to2\)', p('De två gränsvärdena är olika. Därför finns inget gemensamt gränsvärde.'))],
                r'Från vänster 4 och från höger \(-1\). Gränsvärdet finns inte.'))
    q['1.1687']['manuellKomplettering'] = [False, True]


def korta_facitrader(bank):
    q = {t['id']: t for t in bank if t['omr'] == 'kontinuitet'}
    q['1.926']['s'] = facit([
        li('Läs av avgiften vid 2 timmar', p('Till och med 2 timmar kostar det 20 kr. Direkt efter 2 timmar är avgiften 35 kr.')),
        li('Beräkna höjden på hoppet', mt(r'35-20=15\ \text{kr}'))], '15 kr')
    q['1.932']['s'] = facit([
        li(r'Skarven vid \(x=0\)', p(r'Från vänster går \(x+2\) mot 2. Den mittersta delen måste börja på samma höjd.'),
           al(r'a\cdot0+b=2', r'b=2')),
        li(r'Skarven vid \(x=3\)', p(r'Från höger går \(x^2-1\) mot \(3^2-1=8\).'),
           al(r'3a+2=8', r'3a=6', r'a=2'))], r'\(a=2\) och \(b=2\)')


def kör():
    with FIL.open(encoding='utf-8', newline='') as f:
        text = f.read()
    nl = '\r\n' if '\r\n' in text else '\n'
    def läs(s):
        return json.loads(s[s.index('['):s.rindex(']')+1])
    def formatera(t, indrag):
        return json.dumps(t, ensure_ascii=False, indent=2).replace('\n', nl + indrag)
    original = läs(text)
    bank = läs(text)
    q = {t['id']: t for t in bank if t['omr'] == 'deriverbarhet'}
    ändra(q)
    korta_facitrader(bank)
    antal = 0
    for gammal, ny in zip(original, bank):
        if gammal == ny:
            continue
        assert gammal['id'] == ny['id'] and gammal['omr'] in ('deriverbarhet', 'kontinuitet')
        rad = text.index('"id": "' + gammal['id'] + '"')
        start = text.rindex('{', 0, rad)
        indrag = text[text.rindex('\n', 0, start)+1:start]
        obj, slut = json.JSONDecoder().raw_decode(text, start)
        assert obj == gammal and not indrag.strip()
        text = text[:start] + formatera(ny, indrag) + text[slut:]
        antal += 1
    assert antal in (0, 41) and läs(text) == bank
    print(antal, 'uppgifter')
    if '--skriv' in sys.argv:
        with FIL.open('w', encoding='utf-8', newline='') as f:
            f.write(text)


if __name__ == '__main__':
    kör()
