# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): pedagogisk återkoppling i Fy1, andra omgången (kärnfysik).

Ersätter ”Pröva sambandet för de givna villkoren.” och ”Se förklaringen i facit.” i de 40 sista spelbara
Fy1-korten med sådana kommentarer, och i två ensamma delkort (8.2a, 9.55a): kärnreaktioner 9, sönderfall 8, aktivitet 6, strålning och materia 5,
stråldoser 4, fission 2 och medicinska metoder 6. Varje kommentar är skriven för hand för just det svaret.
Samma regler och kontroller som i första omgången (`bygg-fy1-aterkoppling-2026-12-16.py`, vars `main`
används): bara `kommentar` ändras, och varje alternativ i kortet har en rad.
Logg: agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md.

    python tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py          # kontrollera
    python tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py --skriv  # skriv uppgifter.js
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    'forsta_omgangen', Path(__file__).resolve().parent / 'bygg-fy1-aterkoppling-2026-12-16.py')
forsta = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(forsta)
PROVA, SE = forsta.PROVA, forsta.SE

KOMMENTARER = {
    # ---------------- kärnreaktioner ----------------
    '9.10a': [
        ('Radon-222, atomnummer 86.', SE,
         'Alfapartikeln är en heliumkärna med 2 protoner och 2 neutroner. Masstalet minskar därför med 4 och '
         'atomnumret med 2: 226 − 4 = 222 och 88 − 2 = 86, som är radon.'),
        ('Radon-226, atomnummer 86.', PROVA,
         'Atomnumret 86 stämmer, men masstalet måste också ändras. Alfapartikeln tar med sig 4 nukleoner, så '
         'masstalet blir lägre än 226.'),
        ('Radium-222, atomnummer 88.', PROVA,
         'Masstalet har minskat med 4, men atomnumret är kvar. Alfapartikeln tar med sig 2 protoner, så atomnumret '
         'minskar och kärnan blir ett annat grundämne.'),
    ],
    '9.76b': [
        ('Bly-206.', SE,
         'När en heliumkärna lämnar kärnan minskar masstalet med 4 och atomnumret med 2: 210 − 4 = 206 och '
         '84 − 2 = 82, som är bly.'),
        ('Bly-210.', PROVA,
         'Grundämnet stämmer, men masstalet har inte ändrats. Alfapartikeln har 4 nukleoner, så dotterkärnans '
         'masstal blir 4 lägre än 210.'),
        ('Polonium-206.', PROVA,
         'Masstalet stämmer, men en kärna som förlorar 2 protoner byter grundämne. Atomnumret blir 84 − 2 = 82, och '
         'då är det inte längre polonium.'),
    ],
    '9.110a': [
        ('Uran-234, atomnummer 92.', SE,
         r'Plutonium-238 avger en heliumkärna, \({}^4_2\mathrm{He}\). Masstalet blir 238 − 4 = 234 och atomnumret '
         '94 − 2 = 92, som är uran.'),
        ('Uran-238, atomnummer 92.', PROVA,
         'Atomnumret 92 stämmer, men masstalet ändras också. Alfapartikeln tar med sig 2 protoner och 2 neutroner, '
         'alltså 4 nukleoner.'),
        ('Plutonium-234, atomnummer 94.', PROVA,
         'Masstalet stämmer, men atomnumret måste minska med 2 eftersom alfapartikeln tar med sig 2 protoner. Med ett '
         'annat atomnummer är det ett annat grundämne.'),
    ],
    '9.111a': [
        ('Uran-235, atomnummer 92.', SE,
         'Kontrollera med bevarandelagarna: 239 = 235 + 4 och 94 = 92 + 2. Både masstal och laddning stämmer, och '
         'atomnummer 92 är uran.'),
        ('Uran-239, atomnummer 92.', PROVA,
         'Uran är rätt grundämne, men masstalen måste ha samma summa före och efter. Med heliumkärnans 4 nukleoner '
         'blir det 239 + 4 nukleoner efter sönderfallet, vilket är 4 för mycket.'),
        ('Plutonium-235, atomnummer 94.', PROVA,
         'Laddningen måste också stämma. Plutonium har 94 protoner, och 2 av dem följer med alfapartikeln. '
         'Dotterkärnan har alltså färre protoner och är inte plutonium.'),
    ],
    '9.119a': [
        ('Radon-222, atomnummer 86.', SE,
         'När radium avger en alfapartikel går 2 protoner och 2 neutroner bort. Kvar blir en kärna med masstalet '
         '222 och atomnumret 86, alltså radon.'),
        ('Radon-226, atomnummer 86.', PROVA,
         'Du har bytt grundämne rätt men behållit masstalet. Alfapartikelns 4 nukleoner finns inte längre i '
         'dotterkärnan.'),
        ('Radium-222, atomnummer 88.', PROVA,
         'Om bara masstalet minskar skulle kärnan ha förlorat 4 neutroner. En alfapartikel innehåller också 2 '
         'protoner, så atomnumret blir lägre och grundämnet ett annat.'),
    ],
    '9.49b': [
        ('Produkterna har lika stora rörelsemängder och Eₖ = p²/(2m).', SE,
         'Kärnan var i vila, så produkterna får lika stora rörelsemängder åt motsatta håll. Med samma \\(p\\) ger '
         r'\(E_k=p^2/(2m)\) störst rörelseenergi åt den minsta massan.'),
        ('Produkterna får alltid lika stor fart.', PROVA,
         'Med lika stor fart skulle den tunga blykärnan få mycket större rörelsemängd, och den sammanlagda '
         'rörelsemängden vore inte noll. Det är rörelsemängderna som blir lika stora, så alfapartikeln får mycket '
         'större fart.'),
        ('Den tyngre partikeln får ingen rörelsemängd.', PROVA,
         'Då skulle alfapartikeln ensam ha rörelsemängd, och den sammanlagda rörelsemängden vore inte noll som före '
         'sönderfallet. Blykärnan får lika stor rörelsemängd åt motsatt håll, en rekyl.'),
    ],
    '9.111c': [
        ('Deras sammanlagda rörelsemängd måste vara noll.', SE,
         'Före sönderfallet är rörelsemängden noll, och den bevaras. Två rörelsemängder kan bara ha summan noll om '
         'de är lika stora och motsatt riktade.'),
        ('De får alltid samma fart.', PROVA,
         'Partiklarna har olika massa. Med samma fart skulle urankärnan få mycket större rörelsemängd än '
         'alfapartikeln, och summan skulle inte bli noll. Det är rörelsemängden, inte farten, som är lika stor åt '
         'båda håll.'),
        ('Endast den ena partikeln har rörelsemängd.', PROVA,
         'Om bara alfapartikeln fick rörelsemängd skulle systemets rörelsemängd ha ökat från noll. Urankärnan måste '
         'få lika stor rörelsemängd bakåt, som en rekyl.'),
    ],
    '9.69c': [
        ('Till rörelseenergi hos produkterna och eventuell foton- eller neutrinoenergi.', SE,
         'Energin bevaras. Den massa som försvinner motsvarar energi som produkterna får som rörelseenergi, och '
         'ibland bär en gammafoton eller en neutrino iväg en del.'),
        ('Den försvinner utan att överföras till något.', PROVA,
         r'Energi kan inte försvinna. Massminskningen motsvarar energi enligt \(E=mc^2\), och den energin finns '
         'kvar hos partiklarna som bildas.'),
        ('Den blir alltid bara värme i moderkärnan.', PROVA,
         'Moderkärnan finns inte kvar efter sönderfallet. Energin följer med de partiklar som bildas, främst som '
         'rörelseenergi. Först när de bromsas i materialet runt omkring blir den värme.'),
    ],
    '9.73c': [
        ('Nej, de bestämmer bara den sammanlagda ändringen.', SE,
         'Start- och slutkärnan visar hur mycket masstalet och atomnumret har ändrats totalt, och därmed hur många '
         'sönderfall av varje slag som behövs. Ordningen kräver kunskap om mellanstegen.'),
        ('Ja, alfa måste alltid komma först.', PROVA,
         'Masstal och atomnummer säger bara hur många sönderfall av varje slag det blir sammanlagt, inte i vilken '
         'ordning. Den verkliga kedjan växlar mellan alfa och beta-minus beroende på vilka mellankärnor som bildas.'),
        ('Ja, beta-minus måste alltid komma först.', PROVA,
         'Det finns ingen regel om att beta-minus kommer först. Slutresultatet blir detsamma oavsett ordning, och '
         'därför kan start och slut inte avslöja ordningen.'),
    ],
    # ---------------- sönderfall ----------------
    '9.8a': [
        ('Energi som frigörs vid sönderfallet.', SE,
         r'Den saknade vilomassan har blivit energi enligt \(E=\Delta m\,c^2\). Den energin får produkterna som '
         'rörelseenergi och strålning.'),
        ('Massa som försvinner utan att motsvara energi.', PROVA,
         r'Massa kan inte bara försvinna. Enligt \(E=mc^2\) motsvarar varje massminskning en bestämd energi, och den '
         'energin frigörs vid sönderfallet.'),
        ('En ökning av antalet protoner.', PROVA,
         'Masskillnaden säger ingenting om antalet protoner. Den visar hur mycket energi som har frigjorts, '
         r'\(E=\Delta m\,c^2\).'),
    ],
    '9.26b': [
        ('Den infångade elektronen ingår redan i moderatomens massa.', SE,
         'Elektronen som fångas in kommer från moderatomens eget elektronhölje och finns redan med i den neutrala '
         'atommassan. Dotteratomen har en elektron mindre, precis som det blir efter infångningen.'),
        ('Elektroner har ingen massa.', PROVA,
         'Elektroner har massa, ungefär 0,00055 u, vilket är mer än masskillnaden mellan atomerna här. Skälet är i '
         'stället att den infångade elektronen redan räknas i moderatomens massa.'),
        ('En positron bildas och dess massa måste läggas till.', PROVA,
         'Vid elektroninfångning bildas ingen positron. En elektron fångas in av kärnan och en neutrino sänds ut. '
         'Det är vid beta-plus som en positron bildas.'),
    ],
    'KG-FY1-BP-04b': [
        ('En positron bildas och atomernas elektronantal skiljer sig med ett.', SE,
         'Positronen har en elektronmassa, och dotteratomen har en elektron mindre än moderatomen. Båda måste räknas '
         'bort när man jämför neutrala atomer.'),
        ('Två positroner bildas alltid.', PROVA,
         'Vid beta-plus bildas en enda positron. Den andra elektronmassan kommer från att dotteratomen har en '
         'elektron mindre än moderatomen.'),
        ('Elektronens massa är dubbelt så stor i dotteratomen.', PROVA,
         'En elektron har alltid samma massa, i vilken atom den än finns. Det som skiljer är antalet: dotteratomen '
         'har en elektron färre, och dessutom bildas en positron.'),
    ],
    '9.72c': [
        ('När masskillnaden är mindre än två elektronmassor.', SE,
         'Vid elektroninfångning räcker det att moderatomen är tyngre än dotteratomen. Beta-plus kräver dessutom '
         'energi motsvarande två elektronmassor, så är masskillnaden mindre än så kan bara elektroninfångning ske.'),
        ('När masskillnaden är större än två elektronmassor.', PROVA,
         'Då räcker energin till båda processerna, så beta-plus är också möjligt. Frågan gäller fallet där '
         'elektroninfångning fungerar men beta-plus inte gör det.'),
        ('När dotteratomen är tyngre än moderatomen.', PROVA,
         'Om dotteratomen är tyngre finns ingen energi att frigöra, varken vid elektroninfångning eller beta-plus. '
         'Moderatomen måste vara tyngre för att något ska frigöras.'),
    ],
    '9.47a': [
        ('Beta-plus.', SE,
         'Kol-11 har fler protoner än neutroner. Vid beta-plus blir en proton en neutron, och kärnan får 5 protoner '
         'och 6 neutroner. Det är bor-11, som är stabil.'),
        ('Beta-minus.', PROVA,
         'Vid beta-minus blir en neutron en proton. Kol-11 har redan färre neutroner än protoner, så skillnaden '
         'skulle bli ännu större.'),
        ('Gammasönderfall.', PROVA,
         'Gammastrålning ändrar inte antalet protoner eller neutroner, bara kärnans energi. För att närma sig lika '
         'många av båda måste en partikel omvandlas.'),
    ],
    '9.47b': [
        ('Beta-minus.', SE,
         'Kol-14 har två neutroner fler än protoner. Vid beta-minus blir en neutron en proton, och kärnan får 7 '
         'protoner och 7 neutroner.'),
        ('Beta-plus.', PROVA,
         'Beta-plus gör en proton till en neutron. Kol-14 har redan fler neutroner än protoner, så det skulle ge 5 '
         'protoner och 9 neutroner, ännu mer obalans.'),
        ('Gammasönderfall.', PROVA,
         'Gamma ändrar bara kärnans energi, inte vilka partiklar den består av. Kol-14 behöver bli av med ett '
         'överskott av neutroner.'),
    ],
    '9.47c': [
        ('Beta-minus.', SE,
         'Fosfor-32 har 17 neutroner men bara 15 protoner. Beta-minus gör en neutron till en proton, och kärnan får '
         '16 av varje.'),
        ('Beta-plus.', PROVA,
         'Med beta-plus skulle en proton bli en neutron, och fosfor-32 skulle få 14 protoner och 18 neutroner. '
         'Skillnaden skulle öka i stället för att minska.'),
        ('Gammasönderfall.', PROVA,
         'En gammafoton har varken laddning eller massa, så antalet protoner och neutroner är detsamma efteråt. '
         'Överskottet av neutroner i fosfor-32 finns kvar.'),
    ],
    '9.47d': [
        ('Beta-plus.', SE,
         'Syre-15 har fler protoner än neutroner, och lätta kärnor med protonöverskott sönderfaller med beta-plus. '
         'En proton blir en neutron, och dotterkärnan kväve-15 med 7 protoner och 8 neutroner är stabil.'),
        ('Beta-minus.', PROVA,
         'Beta-minus gör en neutron till en proton. Syre-15 har redan fler protoner än neutroner, så kärnan skulle '
         'få 9 protoner och 6 neutroner och komma ännu längre ifrån lika många.'),
        ('Gammasönderfall.', PROVA,
         'Vid gammasönderfall avger kärnan bara energi och behåller sina 8 protoner och 7 neutroner. '
         'Protonöverskottet finns kvar.'),
    ],
    # ---------------- aktivitet ----------------
    '9.1c': [
        ('Nytt radon kan fyllas på samtidigt som det gamla sönderfaller.', SE,
         'Radon sönderfaller hela tiden, men marken släpper in nytt radon lika länge. Halten blir därför inte låg av '
         'att man väntar, utan man måste minska inflödet eller ventilera bort radonet.'),
        ('Halveringstiden slutar gälla i ett stängt rum.', PROVA,
         'Halveringstiden beror på kärnan, inte på rummet, och gäller även i en stängd källare. Problemet är att '
         'nytt radon hela tiden tränger in från marken.'),
        ('Radon kan inte sönderfalla utan ventilation.', PROVA,
         'Radioaktivt sönderfall sker i kärnan och påverkas inte av luften runt omkring. Ventilation hjälper för att '
         'den för bort radonet, inte för att den startar sönderfallet.'),
    ],
    '9.11c': [
        ('Varje halvering lämnar hälften av det som fortfarande återstår.', SE,
         'Efter varje halveringstid finns hälften kvar av det som återstod, och hälften av ett positivt tal är aldrig '
         'noll. Ett verkligt prov har ett ändligt antal kärnor, så där har till slut alla sönderfallit.'),
        ('Modellen låter inga kärnor sönderfalla.', PROVA,
         'Kärnor sönderfaller hela tiden, det är därför aktiviteten minskar. Men varje halveringstid tar bara bort '
         'hälften av dem som finns kvar, så kurvan närmar sig noll utan att nå dit.'),
        ('Aktiviteten börjar öka efter några halveringstider.', PROVA,
         'Aktiviteten beror på hur många radioaktiva kärnor som finns kvar, och de blir bara färre. Därför kan '
         'aktiviteten inte öka. Den minskar allt långsammare.'),
    ],
    '9.43a': [
        ('I genomsnitt sker 15 radioaktiva sönderfall per sekund.', SE,
         'Becquerel betyder sönderfall per sekund. 15 Bq innebär alltså att i genomsnitt 15 kaliumkärnor '
         'sönderfaller varje sekund.'),
        ('Det finns bara 15 radioaktiva kärnor i bananen.', PROVA,
         'Aktiviteten säger hur många kärnor som sönderfaller per sekund, inte hur många som finns. Med bara 15 kärnor '
         'skulle aktiviteten ta slut nästan direkt, men den ändras knappt på ett år.'),
        ('Halveringstiden är 15 sekunder.', PROVA,
         'Becquerel är en enhet för sönderfall per sekund, inte för tid. Aktiviteten ändras knappt på ett år, så '
         'halveringstiden måste vara mycket lång.'),
    ],
    '9.79c': [
        ('Aktiviteten minskar bara lite under brandvarnarens brukstid.', SE,
         'Brandvarnaren används i några år, vilket är en liten del av 432 år. Aktiviteten är därför nästan densamma '
         'hela tiden, och mätningen i varnaren blir stabil.'),
        ('Strålningen försvinner efter ett år.', PROVA,
         'Ett år är mycket kortare än halveringstiden 432 år. Efter ett år finns nästan hela aktiviteten kvar.'),
        ('Preparatet behöver aldrig bytas eftersom inga kärnor sönderfaller.', PROVA,
         'Kärnor sönderfaller hela tiden, annars skulle preparatet inte stråla alls. Det är den långa '
         'halveringstiden som gör att aktiviteten minskar långsamt.'),
    ],
    '9.80c': [
        ('Man måste känna till startmängden argon och hur mycket argon som har stannat kvar.', SE,
         'Åldern räknas ut från hur mycket argon som har bildats. Då måste man veta hur mycket argon som fanns från '
         'början och att inget har läckt ut eller tillkommit sedan dess.'),
        ('Argonet får ha läckt ut utan att man känner till det.', PROVA,
         'Om argon har läckt ut ser det ut som att färre kärnor har sönderfallit, och provet verkar yngre än det är. '
         'Man måste kunna lita på att argonet har stannat kvar.'),
        ('Allt argon får antas vara äldre än bergarten.', PROVA,
         'Argon som fanns innan bergarten bildades kommer inte från sönderfall i provet. Räknas det med blir åldern '
         'för hög, så startargonet måste kunna skiljas från det bildade.'),
    ],
    '9.83c': [
        ('Det finns så lite kol-14 kvar att bakgrund och små föroreningar får stor betydelse.', SE,
         'Efter många halveringstider finns mycket lite kol-14 kvar, och aktiviteten blir knappt större än '
         'bakgrundsstrålningen. Lite förorening med yngre kol ger då ett stort fel i åldern.'),
        ('Halveringstiden ändras när kolet blir gammalt.', PROVA,
         'Halveringstiden är en egenskap hos kol-14-kärnan och är densamma oavsett hur gammalt provet är. '
         'Osäkerheten kommer från att så lite kol-14 finns kvar.'),
        ('Kol-14 börjar bildas snabbare igen efter 50 000 år.', PROVA,
         'I ett dött prov bildas inget nytt kol-14, eftersom det inte längre tas upp från luften. Mängden fortsätter '
         'att minska, och till slut är den för liten att mäta säkert.'),
    ],
    # ---------------- strålning och materia ----------------
    '9.2c': [
        ('Andelen blir mindre men inte exakt noll.', SE,
         'Varje nytt skikt släpper igenom hälften av det som når fram, och hälften av något positivt är fortfarande '
         'positivt. Andelen blir allt mindre men når aldrig exakt noll i modellen.'),
        ('Andelen blir exakt noll efter tre skikt.', PROVA,
         'Tre skikt tar inte bort tre tredjedelar. Varje skikt halverar det som är kvar efter de föregående, så det '
         'finns alltid en del kvar.'),
        ('Andelen är lika stor oavsett antalet skikt.', PROVA,
         'Varje skikt halverar den strålning som når fram till det, så fler skikt ger mindre strålning. Det är så '
         'blyskärmar skyddar.'),
    ],
    '9.7a': [
        ('Alfa.', SE,
         'Alfapartiklar har mycket kort räckvidd, bara några centimeter i luft. Redan ett papper eller hudens '
         'yttersta lager stoppar dem.'),
        ('Beta.', PROVA,
         'Betapartiklar är elektroner med mycket mindre massa och laddning än alfapartiklar. De tränger igenom papper '
         'och stoppas först av några millimeter metall.'),
        ('Gamma.', PROVA,
         'Gammastrålning består av fotoner utan laddning, som sällan växelverkar med atomerna. Ett tunt papper '
         'släpper igenom nästan all gammastrålning.'),
    ],
    '9.7b': [
        ('Gamma.', SE,
         'Gammafotoner har ingen laddning och växelverkar sällan med atomerna, så de tränger djupt in i materia. '
         'Tjocka skikt av bly eller betong behövs för att dämpa dem kraftigt.'),
        ('Alfa.', PROVA,
         'Alfapartiklar har mycket kort räckvidd och stoppas av tunna skikt. Tjockt bly behövs för det strålslag som '
         'tränger igenom mest.'),
        ('Beta.', PROVA,
         'Betapartiklar stoppas av några millimeter aluminium eller plast. Tjockt bly behövs för det strålslag som '
         'saknar laddning och tränger igenom mest.'),
    ],
    '9.7c': [
        ('Den avger mycket energi på en kort sträcka.', SE,
         'Alfapartiklar joniserar tätt och avger all sin energi på några hundradels millimeter i vävnad. Inne i '
         'kroppen hamnar den energin direkt i levande celler.'),
        ('Den får längre räckvidd i kroppen.', PROVA,
         'Alfastrålningen har lika kort räckvidd inne i kroppen. Det farliga är att källan ligger precis intill '
         'levande celler, och då behöver strålningen inte gå långt.'),
        ('Den ändras till gamma i kroppen.', PROVA,
         'Alfapartiklar är heliumkärnor och förblir partiklar. De blir inte gammastrålning, utan förlorar sin energi '
         'genom att jonisera atomerna i vävnaden nära källan.'),
    ],
    '9.283': [
        ('Energin avges i en liten mängd levande vävnad nära källan.', SE,
         'Utanför kroppen stoppas alfapartiklarna av döda hudceller. Inne i kroppen hamnar de direkt i levande '
         'vävnad, och all energi avges i några få celler nära källan.'),
        ('Alfapartiklar får högre energi inne i kroppen.', PROVA,
         'Alfapartiklarna får samma energi var källan än finns. Skillnaden är var energin avges: inne i kroppen i '
         'levande celler, utanför i döda hudceller.'),
        ('Lungorna gör automatiskt källan mer radioaktiv.', PROVA,
         'Aktiviteten bestäms av kärnorna i ämnet och påverkas inte av var ämnet finns. Det är läget nära levande '
         'celler som gör strålningen farligare.'),
        ('Alfastrålningen omvandlas till gamma.', PROVA,
         'Strålslaget ändras inte i kroppen. Alfapartiklar är farliga just för att de stannar på en kort sträcka, '
         'medan gamma skulle sprida energin över en större volym.'),
    ],
    # ---------------- stråldoser ----------------
    '9.15c': [
        ('Strålningen avger energi på en kort sträcka inne i lungvävnaden.', SE,
         'Inne i lungan ligger det alfastrålande ämnet intill levande celler. Alfapartiklarna avger sin energi tätt '
         'på en mycket kort sträcka, och det ger stor skada i de cellerna.'),
        ('Alfastrålningen blir gammastrålning när den andas in.', PROVA,
         'Strålslaget ändras inte av att ämnet andas in. Det är fortfarande alfapartiklar, men nu når de lungvävnaden '
         'direkt utan att stoppas av huden.'),
        ('Inuti kroppen har alfapartiklar ingen laddning.', PROVA,
         'En alfapartikel är en heliumkärna med två protoner och har alltid laddningen +2e. Det är laddningen som '
         'gör att den joniserar tätt och stannar på en kort sträcka.'),
    ],
    '9.89b': [
        ('Alfastrålning.', SE,
         r'Med samma absorberade dos avgör viktfaktorn, \(H=wD\). Alfa har störst viktfaktor av de tre, större än '
         'neutronernas 10.'),
        ('Gammastrålning.', PROVA,
         'Gammastrålning har viktfaktorn 1, den minsta av de tre. Samma absorberade dos ger då minst ekvivalent dos.'),
        ('Neutronstrålning.', PROVA,
         'Neutronernas viktfaktor 10 är stor, men slå upp alfastrålningens viktfaktor i formelsamlingen. Den är ännu '
         'större, och med samma absorberade dos ger den största viktfaktorn störst ekvivalent dos.'),
    ],
    '9.91c': [
        ('Kortare tid, större avstånd och lämplig skyddsskärm.', SE,
         'Ju kortare tid, desto mindre dos. Dosen per timme avtar med avståndet i kvadrat, och en skärm tar upp en del '
         'av strålningen. Alla tre minskar dosen.'),
        ('Längre tid, mindre avstånd och ingen skyddsskärm.', PROVA,
         'Alla tre ändringarna ökar dosen. Mer tid ger mer dos, mindre avstånd ger mycket högre dos per timme och '
         'utan skärm når all strålning fram. Vänd på varje åtgärd.'),
        ('Endast att byta dosenhet från mSv till µSv.', PROVA,
         'Att byta enhet ändrar bara siffrorna, inte hur mycket strålning kroppen tar emot. 1 mSv och 1 000 µSv är '
         'samma dos.'),
    ],
    '9.95c': [
        ('Alfapartiklarna avger sin energi tätt på en kort sträcka.', SE,
         'Samma absorberade dos betyder samma energi per kilogram. Alfapartiklarna lägger energin tätt längs korta '
         'spår, så enskilda celler träffas hårt och skadorna blir svårare att reparera.'),
        ('Alfapartiklar har ingen laddning.', PROVA,
         'Alfapartiklar är laddade, +2e, och det är därför de joniserar så tätt. Det är den täta joniseringen som '
         'gör skadan större.'),
        ('Samma absorberade dos betyder att alfa avger mer total energi per kg.', PROVA,
         'Absorberad dos i gray är just energi per kilogram, och här är den 4,0 mGy för båda. Skillnaden är hur tätt '
         'energin avges, inte hur mycket.'),
    ],
    # ---------------- fission ----------------
    '9.16c': [
        ('En mindre massa uran-235 behövs.', SE,
         r'Ett gram uran-235 ger \(8{,}20\cdot10^{10}\) J, mycket mer än ett gram bensin. Samma energi kräver därför '
         'en mycket mindre massa uran.'),
        ('En större massa uran-235 behövs.', PROVA,
         'Mer energi per gram betyder att varje gram räcker längre. Då behövs färre gram, inte fler, för samma '
         'energi.'),
        ('Bränslemassan måste vara lika stor.', PROVA,
         'Bränslen ger olika mycket energi per gram. Ett bränsle som ger mer energi per gram behöver mindre massa för '
         'samma energimängd.'),
    ],
    '9.24c': [
        ('De kan orsaka nya klyvningar av andra urankärnor.', SE,
         'Klyvningen här frigör två neutroner. Om minst en av dem tas upp av en ny urankärna och klyver den, '
         'fortsätter reaktionen av sig själv.'),
        ('De gör andra kärnor elektriskt neutrala.', PROVA,
         'Neutronen är oladdad men ändrar inte laddningen hos andra kärnor. Det viktiga är att en neutron kan tas upp '
         'av en urankärna och få den att klyvas.'),
        ('De stoppar alltid alla följande klyvningar.', PROVA,
         'Neutroner som bromsas eller fångas upp leder inte till nya klyvningar, men alla gör inte det. Varje klyvning '
         'ger fler neutroner än den förbrukar, så några kan klyva nya kärnor.'),
    ],
    # ---------------- medicinska metoder ----------------
    '9.3c': [
        ('De radioaktiva kärnorna fortsätter att sönderfalla.', SE,
         'Varje radioaktiv kärna sönderfaller förr eller senare. När kärnorna blir färre sker färre sönderfall per '
         'sekund, och aktiviteten minskar även om inget nytt jod tillförs.'),
        ('Strålning måste fyllas på för att aktiviteten ska vara kvar.', PROVA,
         'Strålningen kommer från kärnorna i preparatet. Ingen påfyllning behövs för att de ska sönderfalla, men utan '
         'påfyllning blir de färre och aktiviteten minskar.'),
        ('Alla kärnor slutar sönderfalla på samma gång.', PROVA,
         'Kärnorna sönderfaller slumpmässigt, en i taget, inte alla samtidigt. Därför minskar aktiviteten gradvis, '
         'med hälften per halveringstid.'),
    ],
    '9.12c': [
        ('Energin bevaras.', SE,
         'Fotonen får sin energi från elektronens rörelseenergi, och elektronen kan som mest ge bort allt den har. '
         'Mer energi än så skulle bryta mot energiprincipen.'),
        ('Fotoner har alltid samma energi.', PROVA,
         'Röntgenfotoner får olika energi beroende på hur mycket av elektronens rörelseenergi som omvandlas. '
         'Spektrumet är kontinuerligt upp till en högsta energi.'),
        ('Elektronen kan skapa obegränsat med energi.', PROVA,
         'En elektron kan inte skapa energi. Den har en bestämd rörelseenergi från accelerationen i röntgenröret, och '
         'mer än så kan den inte lämna ifrån sig.'),
    ],
    '9.28c': [
        ('Två processer minskar mängden samtidigt.', SE,
         'Både sönderfallet och utsöndringen tar bort jod hela tiden. Med två vägar ut försvinner mängden fortare, så '
         'den effektiva halveringstiden blir kortare än var och en av de två.'),
        ('Utsöndringen stoppar radioaktivt sönderfall.', PROVA,
         'Utsöndringen påverkar inte kärnorna, som fortsätter att sönderfalla. Båda processerna pågår samtidigt och '
         'minskar mängden tillsammans.'),
        ('Radioaktiva kärnor nybildas.', PROVA,
         'Inga nya jod-131-kärnor bildas i kroppen. Om de gjorde det skulle halveringstiden bli längre, inte kortare.'),
    ],
    '9.56b': [
        ('Aktiviteten hinner minska mycket.', SE,
         'Efter 110 minuter är halva aktiviteten borta, och efter några timmar finns bara en liten del kvar. Under en '
         'lång transport försvinner mycket av aktiviteten innan patienten får ämnet.'),
        ('Halveringstiden blir längre under transport.', PROVA,
         'Halveringstiden är en egenskap hos fluor-18 och ändras inte av en transport. Aktiviteten halveras var 110:e '
         'minut även i bilen.'),
        ('Ämnet blir mer radioaktivt under transport.', PROVA,
         'Inga nya radioaktiva kärnor bildas under transporten. Kärnorna sönderfaller, så aktiviteten minskar hela '
         'tiden.'),
    ],
    '9.56c': [
        ('Transporten blir enklare, men aktiviteten finns kvar längre i patienten.', SE,
         'Längre halveringstid betyder att aktiviteten minskar långsammare. Det är en fördel under transporten men en '
         'nackdel efteråt, eftersom patienten då bestrålas längre.'),
        ('Transporten blir svårare och aktiviteten minskar snabbare i patienten.', PROVA,
         'Du har vänt på effekten. En längre halveringstid gör att aktiviteten minskar långsammare, både under '
         'transporten och i patienten.'),
        ('Halveringstiden påverkar varken transport eller aktivitet efteråt.', PROVA,
         'Halveringstiden avgör hur fort aktiviteten minskar. Den påverkar därför både hur mycket som finns kvar '
         'efter transporten och hur länge patienten bestrålas.'),
    ],
    '9.92c': [
        ('Strålningen koncentreras till tumören och frisk vävnad kan återhämta sig mellan behandlingarna.', SE,
         'Strålningen riktas från olika håll så att dosen samlas i tumören. Frisk vävnad får mindre dos och hinner '
         'reparera en del skador mellan behandlingarna.'),
        ('Strålningen kan inte jonisera frisk vävnad.', PROVA,
         'Joniserande strålning joniserar all vävnad den passerar, frisk som sjuk. Frisk vävnad skonas för att den får '
         'lägre dos och hinner återhämta sig mellan behandlingarna.'),
        ('Tumören behandlas främst genom att värmas upp.', PROVA,
         'Den absorberade energin är för liten för att värma tumören märkbart. Strålningen skadar cellerna genom '
         'jonisation, till exempel genom att bryta DNA.'),
    ],
    # ---------------- ensamma delkort som Kunskapsgymmet i dag inte visar ----------------
    # 8.2 och 9.55 har ett enda delkort utan visaSomDelkort, så Kunskapsgymmet visar huvuduppgiften. Kommentarerna
    # skrivs ändå om, så att ingen generisk kommentar finns kvar om delkortet visas senare.
    '8.2a': [
        ('Batteriets inre resistans begränsar också strömmen.', SE,
         'Ett verkligt batteri har en inre resistans som ligger i samma strömväg som resistorn. Med bara 0,10 Ω '
         'yttre resistans spelar den stor roll, så strömmen blir mindre än 90 A.'),
        ('Resistorn ändrar alltid batteriets ems till noll.', PROVA,
         'Emsen är batteriets egenskap och blir inte noll av att en resistor ansluts. Det som saknas i Mats '
         'beräkning är batteriets egen inre resistans.'),
        ('Ohms lag gäller aldrig för resistorer.', PROVA,
         'Ohms lag gäller för resistorn, men Mats har bara räknat med resistorns resistans. Strömmen bestäms av '
         'hela kretsens resistans, och i den ingår batteriets inre resistans.'),
    ],
    '9.55a': [
        ('En träskål från 1600-talet.', SE,
         'Träskålen är gjord av trä som tog upp kol medan trädet levde, och cirka 400 år är en liten del av en '
         'halveringstid. Det finns alltså gott om kol-14 kvar att mäta.'),
        ('En järngryta från medeltiden.', PROVA,
         'Metoden mäter kol-14 i kol som kommer från något levande. Järn är inte kol från en organism, så det finns '
         'inget kol-14 att mäta i grytan.'),
        ('Ett miljontals år gammalt dinosauriefossil.', PROVA,
         'Efter miljontals år har det gått hundratals halveringstider, och nästan inget kol-14 finns kvar. Metoden '
         'räcker bara till ungefär 50 000 år.'),
        ('En levande människa.', PROVA,
         'En levande människa tar hela tiden upp nytt kol, så halten kol-14 minskar inte. Klockan börjar gå först när '
         'organismen dör.'),
    ],
}

if __name__ == '__main__':
    forsta.main(KOMMENTARER)
