"""Handskrivna förklaringar knutna till felvalets text, oberoende av visningsordning."""

FEL = {
    '0.02a': {
        'Nej, stegen är inte entydiga': 'Koktiden är angiven. Den som följer receptet behöver alltså inte själv avgöra när pastan är klar.',
        'Nej, den tar aldrig slut': 'När du har hällt av vattnet är du färdig. Inget steg säger att du ska börja om.',
    },
    '0.02b': {
        'Ja, det är en algoritm': 'Två personer kan välja helt olika rätter. Hur ska den som följer instruktionen avgöra vad som är gott?',
        'Nej, den tar aldrig slut': 'Du kan bli klar med middagen. Problemet uppstår redan när du ska välja vad du ska laga.',
    },
    '0.02c': {
        'Ja, det är en algoritm': 'Följ instruktionen till talet 3. Du ska skriva 4, sedan 5 och så vidare. Vid vilket tal ska du stanna?',
        'Nej, stegen är inte entydiga': 'Nästa tal är alltid bestämt. Efter 8 skriver du 9. Det som saknas är en gräns för hur länge du ska fortsätta.',
    },
    '0.03a': {
        'Nej, stegen är inte entydiga': 'Roboten jämför två titlar i taget. Bokstavsordningen avgör om de ska byta plats.',
        'Nej, den tar aldrig slut': 'Varje byte tar bort ett felordnat par. När roboten går igenom hela hyllan utan ett enda byte är den klar.',
    },
    '0.03b': {
        'Ja, det är en algoritm': 'Ska roboten gå efter färg, höjd eller titel? Ordet ”snyggt” ger den ingen regel att följa.',
        'Nej, den tar aldrig slut': 'Det står inget om att upprepa ett steg. Däremot saknar roboten en regel för hur böckerna ska stå.',
    },
    '0.03c': {
        'Ja, det är en algoritm': 'När alla böcker har flyttats en gång står de i den ursprungliga ordningen igen. Då säger instruktionen fortfarande ”Gör om”.',
        'Nej, stegen är inte entydiga': 'Det är alltid den första boken som ska flyttas sist. Roboten vet vad den ska göra men aldrig när den ska sluta.',
    },
    '0.38a': {
        'Deterministisk eller stokastisk': 'Flyttar du en pjäs på samma sätt i samma ställning blir resultatet på brädet detsamma. Klockan inför ingen slump.',
        'Fullt eller delvis observerbar': 'Båda spelarna ser alla pjäser. I blixtschack kan de dessutom se hur mycket tid de har kvar.',
        'En eller flera agenter': 'Schackprogrammet möter en människa i båda partierna. Klockan gör inga egna drag.',
    },
    '0.39a': {
        'Deterministisk eller stokastisk': 'När korten väl är utlagda ligger samma bild kvar på samma plats. Att du inte ser bilden betyder inte att den lottas fram när du vänder kortet.',
        'Statisk eller dynamisk': 'Medan programmet funderar ligger korten kvar på sina platser i båda spelen.',
        'Diskret eller kontinuerlig': 'I båda fallen väljer programmet ett av ett bestämt antal kort. Att vända korten ändrar inte antalet möjliga val.',
    },
    '0.40a': {
        'Fullt eller delvis observerbar': 'Spelarna ser var pjäserna står i båda spelen. Att nästa tärningskast är okänt betyder inte att någon del av brädet är dold.',
        'En eller flera agenter': 'Det finns motspelare även när spelarna själva får välja antal steg. Tärningen är ingen spelare.',
        'Diskret eller kontinuerlig': 'I båda spelen flyttar du ett helt antal steg. Du kan till exempel aldrig välja två och ett halvt steg.',
    },
    '0.41a': {
        'Statisk eller dynamisk': 'Frågan ligger kvar medan programmet arbetar. Det intressanta är vad som händer med nästa fråga när eleven har svarat.',
        'En eller flera agenter': 'Programmet och eleven finns med i båda proven. Det är sättet att välja frågor som ändras.',
        'Fullt eller delvis observerbar': 'Båda programmen kan läsa elevens svar. Skillnaden ligger i hur programmen använder svaren.',
    },
    '0.57a': {
        'DFS': 'Om du följer en linje i taget kan du hitta en resa med fyra byten innan du upptäcker en med två.',
        'A*': 'Vilket värde skulle du använda för antalet byten som återstår? Här räcker det att pröva alla resor med ett byte före dem med två.',
        'Minimax': 'När du byter linje finns ingen motspelare som försöker tvinga dig till fler byten.',
    },
    '0.57b': {
        'BFS': 'En enda vägsträcka kan ta 20 minuter medan två korta sträckor tar 5 minuter var. Att räkna sträckor kan därför ge en långsammare resa.',
        'DFS': 'Om programmet följer första möjliga väg ända till målet kan det missa en snabbare väg via en annan korsning.',
        'Minimax': 'Vägarnas restider är givna. Ingen motståndare väljer nästa väg åt dig.',
    },
    '0.57c': {
        'BFS': 'Ett drag kan ge fyra i rad om två turer men låta motståndaren vinna redan nu. Det räcker inte att räkna drag.',
        'DFS': 'Följer du bara en möjlig fortsättning kanske du missar att människan kan blockera din rad direkt.',
        'A*': 'Antalet brickor som saknas i en rad säger inget om huruvida människan kan stoppa dig i nästa drag.',
    },
    '0.58a': {
        'BFS': 'I ett hus med många rum kan kön med alla rum på nästa nivå bli för stor för robotens minne.',
        'A*': 'Roboten har ingen uppskattning av avståndet till utgången och behöver inte jämföra kostnaden för olika vägar.',
        'Minimax': 'En återvändsgränd tvingar roboten att vända, men den väljer inga motdrag.',
    },
    '0.58b': {
        'DFS': 'En lång gång kan leda till målet först trots att en kortare gång börjar vid samma korsning.',
        'A*': 'A* kan också fungera. Här får du ingen uppskattning av återstående avstånd och kan söka ett steg i taget åt alla håll.',
        'Minimax': 'Väggarna begränsar var du får gå men flyttar sig inte för att hindra dig.',
    },
    '0.58c': {
        'BFS': 'Det hjälper inte att hitta en kort väg till schackmatt om motspelaren kan undvika den.',
        'DFS': 'Du kan söka på djupet i ett schackträd. Du behöver också en regel för hur motståndarens bästa svar ska påverka ditt val.',
        'A*': 'Ett drag som ser ut att föra dig närmare matt kan ge motståndaren ett vinnande svar. Vem väljer nästa drag?',
    },
    '0.59a': {
        'BFS': 'Tre steg genom vatten kan kosta mer än fem på mark. Antalet steg räcker därför inte för att jämföra vägarna.',
        'DFS': 'Den första vägen till skatten kan gå rakt genom dyr terräng. Då kan en omväg löna sig.',
        'Minimax': 'Sand och vatten påverkar kostnaden men gör inga motdrag när figuren flyttar sig.',
    },
    '0.59b': {
        'BFS': 'Om du sparar alla sätt att fylla i en ruta innan du går vidare till nästa växer kön snabbt. Du behöver bara hitta en lösning.',
        'A*': 'Alla färdiga lösningar fyller lika många tomma rutor. Hur många rutor som återstår hjälper dig knappast att välja rätt siffra.',
        'Minimax': 'När en siffra leder till en motsägelse beror det på sudokureglerna. Ingen motspelare har valt nästa siffra.',
    },
    '0.59c': {
        'DFS': 'Följer du en vänskapskedja långt kan du missa att personerna har en gemensam vän.',
        'A*': 'Här vet du vilka som är vänner men saknar en uppskattning av hur många led som återstår. Börja med de direkta vännerna.',
        'Minimax': 'En vänskapslänk är en förbindelse. Ingen av personerna väljer motdrag för att göra kedjan längre.',
    },
    '0.60a': {
        'BFS': 'En kort väg till fem i rad fungerar bara om barnet låter dig fullfölja den. Barnet kan blockera raden.',
        'DFS': 'Att pröva en följd av drag på djupet visar en möjlig fortsättning. Hur ska roboten väga in barnets andra svar?',
        'A*': 'En nästan färdig rad kan vara blockerad i båda ändar. Roboten måste även räkna med barnets nästa drag.',
    },
    '0.60b': {
        'BFS': 'En direktflygning kan vara dyrare än två korta flygningar. Färst landningar behöver därför inte ge lägst kostnad.',
        'DFS': 'Den första rutten som når fram kan bli dyr. Drönaren behöver jämföra kostnaden för flera möjliga rutter.',
        'Minimax': 'En landningsplats väljer inte vart drönaren ska flyga sedan. Alla vägval görs av samma program.',
    },
    '0.60c': {
        'BFS': 'Om alla mappar på en nivå läggs i en kö samtidigt uppstår just det minnesproblem som beskrivs.',
        'A*': 'Det finns inget mått på hur nära filen en viss mapp ligger. Det viktiga är att slippa spara alla mappar på samma nivå.',
        'Minimax': 'Mapparna bildar ett träd men ingen motståndare turas om med programmet att välja gren.',
    },
    '2.57a': {
        'B1 och E2': 'Från D1 når du C1 på ett steg. B1 ligger ytterligare ett steg bort och har ännu inte upptäckts.',
        'C1 och C5': 'C5 kan inte nås i ett steg från vare sig start eller D1. Gå tillbaka till start och titta på E2.',
        'C1 och D4': 'D4 ligger tre kolumner från D1. Bara direkta grannar läggs till när D1 tas ut.',
    },
    '4.51b': {
        'Närmare minimum': 'Jämför med 2 på tallinjen. Från 4 är det två steg dit, från −2 är det fyra.',
        'Precis i minimum': 'För att hamna i minimum måste w − 2 vara noll. Sätter du in −2 får du −4.',
        'På samma avstånd som förut': 'Punkten som ligger lika långt från 2 som startvärdet 4 på andra sidan är 0. Steget fortsatte förbi 0.',
    },
    '4.85c': {
        'z ökade med 4': 'Talet 4 anger hur långt det nya värdet −4 ligger från noll. Förändringen räknar du från −6.',
        'z minskade med 2': 'På tallinjen ligger −4 till höger om −6. När du lägger till −4 drar du alltså bort mindre än förut.',
        'z ändrades inte': 'Produkterna av vikter och indata är oförändrade, men i z ingår också termen b.',
    },
    '4.01a': {
        'Övervakad inlärning (regression)': 'Antalet mejl är ett tal. Det du ska förutsäga för ett nytt mejl är däremot en av två kategorier.',
        'Oövervakad inlärning': 'Användarna har redan märkt varje mejl. Programmet får alltså veta vad som är spam under träningen.',
        'Förstärkningsinlärning': 'Användarnas markeringar beskriver mejlen. De är inga belöningar för handlingar som programmet provar.',
    },
    '4.01b': {
        'Övervakad inlärning (klassificering)': 'En prisklass som ”billig” eller ”dyr” hade varit en kategori. Mäklaren vill ha ett belopp i kronor.',
        'Oövervakad inlärning': 'För varje såld bostad finns ett slutpris som modellen kan jämföra sin gissning med.',
        'Förstärkningsinlärning': 'Modellen får se tidigare försäljningar. Den provar inga bud för att få en belöning.',
    },
    '4.02a': {
        'Övervakad inlärning (klassificering)': 'Ingen visar roboten vilken sväng som är rätt vid varje hinder. Den får veta hur det gick efter att den svängt.',
        'Övervakad inlärning (regression)': 'Poängen är visserligen tal, men roboten ska lära sig hur den ska köra för att få fler poäng.',
        'Oövervakad inlärning': 'Roboten får återkoppling varje gång den krockar. Den letar alltså inte bara efter mönster i en samling körningar.',
    },
    '4.02b': {
        'Övervakad inlärning (klassificering)': 'Vilken ämnesetikett skulle programmet jämföra sitt svar med? Nyhetssajten har ännu inte bestämt ämnena.',
        'Övervakad inlärning (regression)': '10 000 anger hur många artiklar sajten har. Det finns inget mätvärde att förutsäga för nästa artikel.',
        'Förstärkningsinlärning': 'Att två artiklar liknar varandra är ett sätt att bilda grupper. Algoritmen får inga poäng för sina val.',
    },
    '4.03a': {
        'Övervakad inlärning (regression)': 'Läkarna har markerat om en tumör finns. Uppgiften hade gällt ett mätvärde om modellen skulle ange tumörens diameter.',
        'Oövervakad inlärning': 'Läkarnas markeringar ger modellen rätt svar för varje träningsbild.',
        'Förstärkningsinlärning': 'Modellen jämför sin bedömning med läkarens. Den får ingen belöning för en följd av handlingar.',
    },
    '4.03b': {
        'Övervakad inlärning (klassificering)': 'Vinst och förlust är två möjliga utfall, men målet är att välja drag som ger fler vinster. Ingen anger rätt drag på förhand.',
        'Övervakad inlärning (regression)': 'Poängen används för att styra hur programmet spelar. Uppgiften är inte att förutsäga slutpoängen.',
        'Oövervakad inlärning': 'Spelet ger återkoppling efter varje omgång. Programmet kan använda den för att ändra hur det spelar.',
    },
    '4.04a': {
        'Övervakad inlärning (klassificering)': '”Regn” och ”uppehåll” är kategorier. Appen ska kunna skilja mellan exempelvis 2 och 2,5 millimeter.',
        'Oövervakad inlärning': 'Mätningarna visar hur mycket det faktiskt regnade. De värdena kan appen använda som facit under träningen.',
        'Förstärkningsinlärning': 'Väderappen försöker förutsäga morgondagens regn. Den kan inte påverka regnet genom sina handlingar.',
    },
    '4.04b': {
        'Övervakad inlärning (klassificering)': 'Banken skulle kunna träna en klassificerare om den visste vilka köp som var bedrägerier. Sådana etiketter saknas här.',
        'Övervakad inlärning (regression)': 'Ett köp har ett belopp, men banken försöker hitta ovanliga köp. Den ska inte uppskatta nästa belopp.',
        'Förstärkningsinlärning': 'Banken jämför köp med varandra. Den får ingen belöning för att prova olika åtgärder.',
    },
    '4.05a': {
        'Övervakad inlärning (regression)': '200 000 är antalet foton. För varje nytt foto ska appen ge ett artnamn.',
        'Oövervakad inlärning': 'Botanikerna har redan angett arten för varje foto. Därmed finns det ett facit att träna mot.',
        'Förstärkningsinlärning': 'Varje foto har ett artnamn redan innan modellen tränas. Appen behöver inte prova handlingar för att få poäng.',
    },
    '4.05b': {
        'Övervakad inlärning (klassificering)': 'Rött och grönt är möjliga val, men ingen har märkt varje trafiksituation med rätt val. Systemet får se hur köerna påverkas.',
        'Övervakad inlärning (regression)': 'Kölängden går att mäta. Här ska systemet välja när ljuset ska slå om för att minska kön.',
        'Oövervakad inlärning': 'Det finns tydlig återkoppling. Långa väntetider ger straff som påverkar vilka val systemet gör framöver.',
    },
    '4.06a': {
        'Övervakad inlärning (klassificering)': 'Det finns inga genrer angivna för låtarna. Tjänsten behöver först upptäcka vilka låtar som liknar varandra.',
        'Övervakad inlärning (regression)': 'Tempot kan vara ett tal som beskriver en låt. Målet här är att hitta grupper av låtar som låter lika.',
        'Förstärkningsinlärning': 'Ingen lyssnare ger poäng för vilka låtar tjänsten väljer. Den jämför låtarnas egenskaper direkt.',
    },
    '4.06b': {
        'Övervakad inlärning (klassificering)': '”I tid” och ”försenad” skulle vara två klasser. Här ska appen uppskatta antalet minuter.',
        'Oövervakad inlärning': 'För gamla resor vet appen hur lång tid resan tog. Varje resa har alltså ett känt svar.',
        'Förstärkningsinlärning': 'Appen studerar redan genomförda resor. Den väljer inga körvägar som ger mer eller mindre belöning.',
    },
    '4.07a': {
        'Övervakad inlärning (regression)': 'Det finns 5 000 exempel, men varje enskilt svar är en etikett som beskriver tonen i kommentaren.',
        'Oövervakad inlärning': 'Eleverna har gjort indelningen i förväg. Modellen får se etiketten som hör till varje kommentar.',
        'Förstärkningsinlärning': 'Orden ”vänlig” och ”elak” beskriver texten. De är inga omdömen om en handling som modellen just utfört.',
    },
    '4.07b': {
        'Övervakad inlärning (klassificering)': 'Ingen anger vilken rörelse som är rätt i varje läge. Hunden får prova sig fram och se hur långt den kommer.',
        'Övervakad inlärning (regression)': 'Antalet meter avgör belöningen. Hunden ska lära sig röra benen så att den kommer längre.',
        'Oövervakad inlärning': 'Hunden får återkoppling på sina rörelser genom belöningen för varje meter.',
    },
    '4.08a': {
        'Övervakad inlärning (klassificering)': 'Butiken har inte gett kunderna några gruppnamn i förväg. Grupperna ska växa fram ur köpmönstren.',
        'Övervakad inlärning (regression)': 'Inköpens belopp går att mäta, men butiken vill hitta kunder med liknande köpvanor.',
        'Förstärkningsinlärning': 'Erbjudandena skickas senare. Vid själva grupperingen får algoritmen ingen belöning för en kunds reaktion.',
    },
    '4.08b': {
        'Övervakad inlärning (klassificering)': '”Hög” eller ”låg” produktion skulle vara klasser. Elbolaget vill veta hur många kilowattimmar panelen ger.',
        'Oövervakad inlärning': 'Gamla mätningar visar den faktiska produktionen varje dag. De ger modellen kända svar att träna på.',
        'Förstärkningsinlärning': 'Modellen studerar tidigare produktion. Den provar inga inställningar på panelen för att få en belöning.',
    },
    '4.60c': {
        'Päron': 'P7 är ett päron. Kontrollera även P2 och P1, som har var sin röst.',
        'Det blir oavgjort': 'P2 och P7 ger en röst var. Vid k = 3 ska också P1 rösta.',
        'Det går inte att avgöra utan fler punkter': 'Du har redan sju märkta frukter. När P2, P7 och P1 har röstat är alla tre röster räknade.',
    },
    '4.61b': {
        'Slutar': 'P4 hör till kunderna som slutar men ligger två enheter bort. P3 ligger bara en enhet bort.',
        'Det blir oavgjort': 'Vid k = 1 har bara den allra närmaste kunden rösträtt. Här är P3 ensam närmast.',
        'Det går inte att avgöra utan fler punkter': 'P3 ligger närmare än alla andra kunder i diagrammet. Det är allt du behöver veta vid k = 1.',
    },
    '4.61c': {
        'Slutar': 'P4 är den enda som slutar bland P3, P4 och P1. Varje kund ger en röst oavsett avstånd.',
        'Det blir oavgjort': 'Efter P3 och P4 står det lika. P1 ger den tredje rösten.',
        'Det går inte att avgöra utan fler punkter': 'Fem kunder har känd klass. Vid k = 3 använder du bara P3, P4 och P1.',
    },
    '4.63b': {
        'Action': 'P4 är en actionfilm med avståndet √5. Jämför med P7 som ligger på avståndet √2.',
        'Det blir oavgjort': 'P7 ligger ensam närmast. Vid k = 1 kan ingen annan film rösta.',
        'Det går inte att avgöra utan fler punkter': 'Du behöver bara identifiera den närmaste filmen. Avståndet till P7 är mindre än till någon annan film.',
    },
    '4.63c': {
        'Romantik': 'P7 ligger närmast, men vid k = 3 väger rösten från P7 lika mycket som rösterna från P4 och P3 var för sig.',
        'Det blir oavgjort': 'P7 och P4 tillhör olika klasser. Kom ihåg att också räkna rösten från P3.',
        'Det går inte att avgöra utan fler punkter': 'De tre kortaste avstånden går till P7, P4 och P3. Alla tre filmerna har redan en genre.',
    },
    '4.64b': {
        'Giftig': 'P5 är giftig och ligger närmast. Modellen räknar även rösterna från P4 och P3. En sådan omröstning kan aldrig visa att en svamp är säker att äta.',
        'Det blir oavgjort': 'P5 och P4 röstar olika. P3 avgör vilken klass modellen väljer.',
        'Det går inte att avgöra utan fler punkter': 'P5, P4 och P3 har kända klasser. Det räcker för en förutsägelse, men ger ingen garanti för att svampen är säker.',
    },
    '4.65c': {
        'Energisk': 'P7 är energisk men står bara för en av tre röster. Vilken klass har P4 och P3?',
        'Det blir oavgjort': 'P4 och P3 röstar redan på samma klass. P7 har bara en röst.',
        'Det går inte att avgöra utan fler punkter': 'De tre kortaste kvadrerade avstånden är 2, 9 och 10. Läs av klasserna för de tre låtarna.',
    },
    '4.66c': {
        'Det blir oavgjort': 'Alla tre grannarna har samma markering i diagrammet. Rösterna fördelas alltså 3–0.',
        'Det går inte att avgöra utan fler punkter': 'Både antalet länkar och antalet utropstecken är kända. De räcker för att hitta de tre närmaste mejlen i diagrammet.',
    },
    '0.61b': {
        'Stegen kostar olika mycket': 'A* kan lägga ihop olika kostnader längs vägen. Dyrare steg betyder inte att någon försöker hindra roboten.',
        'Miljön är kontinuerlig': 'En spelplan med ett fåtal rutor kan också kräva minimax. Tänk på vem som väljer nästa drag i luffarschack.',
        'Miljön är delvis observerbar': 'I schack ser du hela brädet och behöver ändå förutse motståndarens svar. Det avgörande är vem som får välja nästa drag.',
    },
    '1.37c': {
        'B3': 'Efter B3 finns fortfarande C2 och C3 kvar att ta ut före målet. Följ kön ända fram till C4.',
        'C2': 'C2 kommer före C3 i kön. Det är först när C3 tas ut som målet C4 läggs in.',
        'A4': 'A4 tas ut som nummer sex. Målet tas ut som nummer tio, så leta efter den nionde rutan.',
    },
    '1.46b': {
        'Noden D': 'D är det första barnet till A, men barnen hamnar bakom de noder som väntade när A togs ut.',
        'Noden C': 'Både B och C väntade redan i kön. Titta på vilken av dem som lades in först från roten.',
        'Noden E': 'E lades in sist och står därför längst bak i kön. I en stack hade E däremot legat överst.',
    },
    '1.50a': {
        'A4': 'Om du räknar start som första uttag blir A4 nummer sex. Titta på vilken ruta som då står först i kön.',
        'A5': 'A5 läggs sist när A4 tas ut. Då står B3 redan i kön och har väntat längre.',
        'C3': 'C3 upptäcks när B3 tas ut. Att upptäcka en ruta och att ta ut den är två olika steg.',
    },
    '1.59b': {
        'Den som lades in först': 'Lägg först A och sedan B på en hög. Du måste lyfta bort B för att nå A. Så fungerar stacken.',
        'Den med lägst värde': 'Även en nod med högt värde hamnar överst om den läggs på sist. En stack sorterar inga värden.',
        'Den som ligger närmast målet': 'Stacken känner inte till målets position. Bara ordningen som noderna lades in i spelar roll.',
    },
    '2.32b': {
        'Rutan P': 'P har f(P) = 3 + 4 = 7. Jämför med R där enbart kostnaden från start redan är 8.',
        'Rutan Q': 'Q har samma summa som P. R ligger nära målet men vägen dit kostar så mycket att summan ändå blir större.',
    },
    '2.43a': {
        'A2': 'Starten C1 räknas som första uttag. Efter B1 och A1 kommer A2 på fjärde plats.',
        'A4': 'För att nå A4 längs översta raden måste A3 tas ut först. A4 blir därför uttag nummer sex.',
        'C3': 'Sökningen når målet via översta raden innan C3 hinner tas ut. Titta på f-värdena längs den vägen.',
    },
    '2.52b': {
        'S → B → M': 'Det är billigare att börja med S → B, men sista kanten kostar 6. Räkna med båda kanterna på varje väg.',
        'Lika billiga': 'Båda vägarna har två kanter. Summorna blir ändå olika eftersom 4 + 3 är ett mindre än 2 + 6.',
    },
    '2.72a': {
        'Den som lades in först': 'Om en ny ruta har f(n) = 4 och den äldsta har f(n) = 7 får den nya gå före. Åldern styr i en FIFO-kö.',
        'Den som lades in senast': 'En ny ruta med f(n) = 9 får vänta om en äldre ruta har f(n) = 5. Det är i en stack som den senaste alltid går först.',
        'En slumpmässig nod': 'A* räknar ut en prioritet för varje ruta. Två olika f-värden ger en bestämd ordning.',
    },
    '2.86b': {
        'Noden A': 'A är billigare att nå, men lägg också till 6 för vägen som återstår. Då blir f(A) större än f(B).',
        'Noden C': 'Från S går kanterna till A och B. C kan väljas först när en granne till C har tagits ut och lagt in den.',
        'Noden M': 'M har h(M) = 0 men finns ännu inte i kön. Efter S kan du bara välja bland dess direkta grannar.',
    },
    '2.87a': {
        'Noden B': 'Girig bäst först jämför enbart uppskattningen för resten av vägen. För B är den 3 och för A är den 1.',
        'Noden M': 'Målet skulle ha lägst h-värde om det låg i listan. Det finns ingen direkt kant från S till M.',
        'Noden C': 'C är inte en av de två noder som läggs in från S. Jämför h-värdena för A och B.',
    },
    '2.96b': {
        'Rutan A1': 'Från B1 till A1 går du bort från målet. Då blir summan 1 + 8, jämfört med 1 + 6 via C1.',
        'Rutan D6': 'Roboten börjar i B1. D6 är målet, men det är bara A1 och C1 som har upptäckts efter första uttaget.',
    },
    '2.97b': {
        'Rutan B1': 'B1 ligger en rad längre från stationen. Det kostar lika mycket att gå till C2, som ligger närmare stationen.',
        'Rutan C6': 'Stationen är i C6. Från C1 kommer roboten bara ett steg i taget, så C6 ligger ännu inte i listan.',
    },
    '2.98b': {
        'Rutan B1': 'Via B1 tillkommer ett steg tillbaka till rad C. Då blir f(B1) = 7.',
        'Rutan D1': 'D1 ligger lika långt från målet som B1. Båda ger ett högre f-värde än steget längs rad C.',
        'Rutan C6': 'Drönaren kan se målets position utan att ha upptäckt en väg dit. Hittills har bara B1, C2 och D1 lagts in.',
    },
    '2.99b': {
        'Rutan D1': 'D1 ligger på rad D medan skatten finns på rad A. Steget nedåt ökar därför radskillnaden.',
        'Rutan A6': 'A6 anger var skatten finns. Det första valet görs mellan C2 och D1 som båda gränsar till C1.',
    },
    '3.36c': {
        'Noden A': 'När A undersöks finns ännu inget tidigare drag vid roten att jämföra med. Alla löv under A behöver därför läsas.',
        'Noden C': 'Vid C går det att hoppa över löv, men redan i B har gränserna mötts. Följ vad som händer direkt efter L4.',
    },
    '3.43a': {
        'Välja det drag som ger minst värde': 'Talen visar hur bra utfallet är för MAX. Att välja det lägsta värdet är därför vad motspelaren MIN vill göra.',
        'Välja ett drag slumpmässigt': 'I minimax jämförs värdena för dragen. Om ett drag ger 2 och ett annat 5 har MAX ett skäl att föredra det ena.',
        'Välja draget längst till vänster': 'Vänster gren kan undersökas först. Det betyder inte att den väljs när alla grenars värden är kända.',
    },
    '3.44b': {
        'Ett läge': 'Rita ett schackbräde före och efter ett drag. De två lägena är noderna. Vad hände på vägen mellan dem?',
        'Ett värde': 'Värdet visar hur bra ett läge är. Kanten visar hur du kan gå från ett läge till ett annat.',
        'En regel för spelet': 'Reglerna bestämmer vilka kanter som får finnas. En enskild kant visar ett av de tillåtna dragen.',
    },
    '3.46b': {
        'Lövet 9 kan inte nås': 'Det finns en väg till 9, men efter A bestämmer MIN vilken av de två vägarna som används.',
        'MAX väljer alltid draget längst till höger': 'Byt plats på A och B i bilden. MIN kan fortfarande välja 1 under A, så läget på papperet avgör inget.',
        '9 är för stort för att räknas': 'Talet 9 är tillåtet och ingår i jämförelsen. Vid A är det MIN som väljer mellan 9 och 1.',
    },
    '3.57b': {
        'Ja, L4 kan vara 100': 'Även om L4 vore 100 skulle MIN kunna välja 3. MAX har redan ett bättre alternativ via A.',
        'Ja, alla löv måste alltid undersökas': 'För att välja drag behöver MAX bara veta om B kan slå 5. Det första lövet visar redan att B blir högst 3.',
        'Nej, eftersom L4 ligger längst till höger': 'Det är värdet 3 som gör att grenen kan avslutas. Ett annat värde på L3 hade kunnat göra L4 nödvändigt.',
    },
    '3.80b': {
        'Ja, L4 = 4 är bättre än 3': 'Det är motståndaren som väljer mellan 1 och 4. Datorn kan därför inte räkna med att få 4.',
        'Ja, alla svar måste alltid bedömas': 'Datorn behöver avgöra om B kan slå 3. Motståndaren har redan ett svar som håller nere värdet till 1.',
        'Nej, eftersom B är ett kungsdrag': 'Vilken pjäs som flyttas påverkar inte regeln för beskärning. Jämför i stället motståndarens första svar med värdet för A.',
    },
    '4.30b': {
        'I den översta raden': 'Översta raden visar alla som faktiskt är sjuka. Där finns även sjuka som testet missade.',
        'I den vänstra kolumnen': 'Vänstra kolumnen visar alla positiva test. Bland dem finns också friska som fick ett falskt larm.',
        'I rutorna FP och FN': 'F står för falskt. I båda de rutorna skiljer sig testets besked från personens verkliga tillstånd.',
    },
    '4.41b': {
        'Alla lägenheter kostar 40 tusen kronor': 'I formeln multipliceras 40 med ytan. Två lägenheter med olika stor yta får därför olika förutsagda priser.',
        'Lägenheten är 40 m²': 'Ytan är det tal som du multiplicerar med 40. Prova att jämföra priserna för 65 och 66 m².',
        'Priset när ytan är 0': 'När ytan är noll blir hela produkten k · yta noll. Då återstår bara m.',
    },
    '1.41d': {
        'Nej': 'DFS behöver inte hitta en kortaste väg men kan göra det. Från A1 till D4 behövs minst tre steg nedåt och tre åt höger.',
    },
    '1.53d': {
        'Ja': 'Att sökningen tar slut när den hittar målet säger inget om andra vägar. Jämför de 12 stegen med vägen som BFS hittar.',
    },
    '1.63d': {
        'Ja': 'Antalet undersökta rutor säger hur mycket arbete sökningen gör. Jämför i stället antalet steg längs de två vägarna.',
    },
    '1.88d': {
        'Nej': 'DFS besöker många rutor som gräsklipparen sedan slipper på vägen till målet. Räkna bara stegen på vägen från E1 till E5.',
    },
    '1.89d': {
        'Ja': 'Följ vägen från F1 till E6. Drönaren tar sig ända upp till rad A innan den vänder söderut. Kan den nå E6 utan den omvägen?',
    },
    '1.90d': {
        'Ja': 'Spelfiguren går först ned från D1 till rad F. Den behöver 14 steg för att nå D7. Jämför med vägen som en sökning i bredd hittar.',
    },
}

# Frågan ska ge en kostnad och en uppskattning i samma enhet.
TEXT = {
'0.41a': ('Ett program rättar ett prov fråga för fråga.', 'Ett program rättar varje svar för sig. Alla elever får samma frågor i samma ordning.'),
'0.57a': ('En app ska hitta den väg i tunnelbanan som har färst byten.', 'En app ska hitta en resa med så få byten som möjligt i tunnelbanan. Varje steg i sökningen är ett byte av linje.'),
'0.57b': ('Ett navigationsprogram ska hitta den snabbaste vägen. Vägarna har olika restid, och programmet vet fågelvägen till målet.', 'En bilist vill komma fram så snabbt som möjligt. Restiden för varje vägsträcka är känd. Navigatorn beräknar den kortast tänkbara restiden till målet med hjälp av fågelvägen och bilens högsta möjliga hastighet.'),
'0.59a': ('En figur i ett datorspel ska nå en skatt. Sand och vatten kostar mer att gå igenom, och avståndet till skatten är känt.', 'En spelfigur ska nå en skatt med så få energipoäng som möjligt. Ett steg på gräs kostar 1 poäng och ett steg i sand eller vatten kostar 3. Figuren får gå uppåt, nedåt och åt sidorna. Spelet känner till skattens ruta.'),
'0.59c': ('Ett socialt nätverk ska räkna ut hur många vänskapssteg det är mellan två personer.', 'I ett socialt nätverk räknas en direkt vän som ett steg och en väns vän som två. Ett program ska hitta den kortaste kedjan mellan två personer.'),
'0.60b': ('En leveransdrönare ska flyga den billigaste vägen mellan flera mellanlandningar. Varje sträcka har olika kostnad, och avståndet till målet är känt.', 'En drönare ska leverera ett paket så billigt som möjligt. Flygkostnaden varierar mellan sträckorna men är alltid minst 2 kr per kilometer. Drönaren vet hur långt det är fågelvägen till målet.'),
'0.61b': ('Vilken egenskap hos en miljö gör att minimax behövs i stället för A*?', 'Vad gör att minimax passar bättre än A* när ett program ska välja drag i schack?'),
'2.72a': ('Vilken nod tar en prioritetskö ut?', 'Vilken nod tar A* ut ur prioritetskön om alla noder har olika f-värden?'),
'4.04b': ('En bank letar efter ovanliga kortköp genom att se vilka köp som skiljer sig mycket från alla andra, utan att ha exempel på bedrägerier.', 'En bank vill upptäcka ovanliga kortköp. Modellen får jämföra köpen med varandra utan att få veta vilka köp som är bedrägerier.'),
}
FACIT = {
'0.57b': ('Stegen kostar olika, och fågelvägen är en heuristik som aldrig överskattar.', 'A* lägger ihop restiden hittills med en uppskattning av tiden som återstår. Fågelvägen delad med högsta möjliga hastighet ger en undre gräns för restiden som är kvar. Vid 10 km och 100 km/h blir det 0,1 timmar, alltså 6 minuter.'),
'0.59a': ('Terrängen gör att stegen kostar olika, och avståndet till skatten kan användas som h.', 'A* lägger ihop förbrukad energi och en uppskattning av energin som återstår. Räkna hur många steg som minst krävs i höjdled och sidled. Varje sådant steg kostar minst 1 poäng.'),
'0.60b': ('Sträckorna kostar olika, och avståndet till målet är en heuristik.', 'A* lägger ihop kostnaden hittills med en uppskattning av den återstående kostnaden. Om det är 5 km fågelvägen kvar måste flygningen kosta minst 5 · 2 = 10 kr till.'),
'0.58a': ('DFS sparar bara den gren den följer, och vilken utgång som helst duger.', 'Med DFS kan roboten följa en gång och backa vid en återvändsgränd. Den slipper hålla alla rum på en hel nivå i kö och får stanna vid första utgången.'),
'0.60c': ('DFS behöver bara spara mapparna längs den väg den följer just nu.', 'Med DFS kan programmet gå igenom en undermapp i taget och hålla reda på var det ska fortsätta när det går tillbaka. Då behöver det inte spara en hel nivå.'),
'4.04b': ('Inga givna svar, algoritmen hittar grupper själv', 'Hitta avvikelser utan märkta exempel'),
}
TIPS = {
'0.38a':'Vad kan hända om programmet väntar en minut med att göra sitt drag?',
'0.39a':'Vilka bilder kan programmet se innan det väljer det första kortet?',
'0.40a':'Kan du veta hur långt pjäsen får gå innan du slår tärningen?',
'0.41a':'Om två elever svarar olika på första frågan, får de ändå samma nästa fråga?',
'0.57a':'Tänk dig att du först prövar alla resor utan byte och sedan alla med ett byte. Vilken sökmetod arbetar så?',
'0.57b':'Hur kan du få en uppskattning i minuter om du vet avståndet och den högsta möjliga hastigheten?',
'0.57c':'Vad händer om människan kan få fyra i rad redan vid nästa drag?',
'0.58a':'Vilken metod låter roboten utforska en gång i taget och backa om vägen tar slut?',
'0.58b':'Hur kan du se till att alla rutor två steg bort prövas före dem som ligger tre steg bort?',
'0.58c':'Vilket svar från motspelaren behöver schackprogrammet vara berett på?',
'0.59a':'Fundera på vad det minst kostar att nå skatten om du räknar varje steg som ett steg på gräs.',
'0.59b':'Anta att du provar en siffra och senare fastnar. Hur kan du gå tillbaka och prova en annan siffra?',
'0.59c':'Börja med alla direkta vänner. Vilka personer ska du undersöka därefter?',
'0.60a':'Roboten har två möjliga drag. Hur kan barnets bästa svar på varje drag påverka valet?',
'0.60b':'Vad kostar det minst att flyga vidare om det är 5 km fågelvägen till målet?',
'0.60c':'Hur kan du gå igenom en undermapp i taget utan att hålla alla mappar på samma nivå i minnet?',
'4.04b':'Kan modellen slå upp om ett visst köp var ett bedrägeri när den tränas?',
}

TEXT.update({
'0.47b': ('Hur många drag har en kortaste lösning?', 'Maja tror att fem drag räcker för att få 4 liter i den stora hinken. Hur många drag har en kortaste lösning från (0, 0)?'),
'0.47a': ('Hur många olika tillstånd finns det om hinkarna alltid innehåller ett helt antal liter?', 'Hur många olika tillstånd finns det om du räknar alla heltalspar som ryms i hinkarna, även dem som inte går att nå från start?'),
'0.48b': ('Hur många olika tillstånd finns det om hinkarna alltid innehåller ett helt antal liter?', 'En tabell har en rad för varje heltal från 0 till 7 och en kolumn för varje heltal från 0 till 4. Hur många tillstånd finns det plats för i tabellen?'),
'0.46c': ('Hur många drag har en kortaste lösning?', 'Börja med två tomma hinkar. Hur många drag har en kortaste lösning som ger 4 liter i den stora hinken?'),
})
TIPS.update({
'0.45c':'Rita en pil för varje drag som ändrar mängden vatten. På vilken nivå får den stora hinken 2 liter för första gången?',
'0.46c':'Börja vid (0, 0). Lägg till båda möjligheterna efter ett drag. Fortsätt en nivå i taget tills första talet är 4.',
'0.47a':'Ta med både tom och full hink. Hur många möjliga värden på y finns det för varje värde på x?',
'0.47b':'I den här uppgiften är det andra talet mängden i den stora hinken. Leta efter första nivån där det talet är 4.',
'0.48b':'Skriv 0 i första kolumnen och på första raden. Hur många rader och kolumner får tabellen totalt?',
'0.48c':'Om du börjar med att fylla den lilla hinken två gånger och hälla över så mycket det går, hur mycket blir kvar när den stora är full?',
})
FACIT.update({
'0.47b': ('Sök nivå för nivå från (0, 0) tills ett måltillstånd hittas.', 'Börja i (0, 0) och följ alla möjliga drag nivå för nivå. Efter fem drag har inget nytt tillstånd 4 som andra tal. Det första är (3, 4) efter sex drag. Maja behöver alltså minst ett drag till.'),
'0.47a': ('Räkna möjligheterna', 'Alla talpar inom hinkarnas gränser'),
'0.48b': ('Räkna möjligheterna', 'Tabellen har 8 rader och 5 kolumner'),
})

# Egna ledtrådar per delkort (fas 4, 2026-12-23): se tools/ai_egna_ledtradar.py.
from ai_egna_ledtradar import LEDTRADAR  # noqa: E402
assert not set(LEDTRADAR) & set(TIPS), set(LEDTRADAR) & set(TIPS)
TIPS.update(LEDTRADAR)


def svarsenheter(u):
    """Delkortets egna enheter går före huvuduppgiftens i expandGameTask."""
    for i, d in enumerate(u['spelDelar']):
        k = u['id'] + d['etikett']
        if k == '2.117a':
            assert d['svarEtiketter'] == ['f(A)', 'f(B)']
            enhet = ['min', 'min']
            d['ledtrad'] = '<p>Lägg ihop restiden hittills och den uppskattade tiden som återstår. Båda anges i minuter.</p>'
            fore, efter = 'f(A) = 9, f(B) = 9.', 'f(A) = 9 min, f(B) = 9 min.'
        elif k == '4.69a':
            enhet = 'kunder'
            fore, efter = '3.', '3 kunder.'
        elif k in {'2.117d', '2.120b', '2.120c', '2.122b', '4.69b'}:
            assert d['svarstyp'] == 'numeriskt'
            enhet = 'min'
            fore, efter = f"{d['rättSvar']}.", f"{d['rättSvar']} minuter."
            if k == '4.69b':
                d['ledtrad'] = '<p>Vilken är den genomsnittliga tiden på sidan för kunderna i klustret?</p>'
        else:
            continue
        assert u['svarEtiketter'][i] == d['etikett'] and u['rättSvar'][i] == d['rättSvar'], k
        d['svarEnhet'] = u['svarEnhet'][i] = enhet
        for obj in (u, d):
            gammal = f'<strong>Svar:</strong> {fore}</p>'
            ny = f'<strong>Svar:</strong> {efter}</p>'
            assert obj['s'].count(gammal) + obj['s'].count(ny) == 1, k
            obj['s'] = obj['s'].replace(gammal, ny)


def granska(u):
    if u['id'] in {'2.117', '2.120', '2.122', '4.69'}:
        svarsenheter(u)
    if u['id'] in {'0.45', '0.46', '0.47', '0.48'}:
        old = 'Du kan fylla en hink, tömma en hink eller hälla från den ena till den andra tills den ena är full eller den andra tom.'
        new = ('I ett drag får du fylla en hink helt, tömma den helt eller hälla över vatten tills den första hinken är tom eller den andra är full. '
               'Bara drag som ändrar mängden vatten i minst en hink räknas.')
        for field in ('t', 'spelIntro'):
            assert old in u[field] or new in u[field]
            u[field] = u[field].replace(old, new)

    for d in u.get('spelDelar', []):
        k = u['id'] + d['etikett']
        if k not in FEL and k not in TIPS and k not in TEXT and k not in FACIT:
            continue
        if k in TEXT:
            old, new = TEXT[k]
            for obj, field in [(u, 't'), (u, 'spelIntro') if k == '0.41a' else (d, 'fraga')]:
                assert old in obj[field] or new in obj[field], (k, field)
                obj[field] = obj[field].replace(old, new)
        if k == '0.61b':
            d.update(kgFristaende=True, t=d['fraga'])
        if k in TIPS:
            d['ledtrad'] = '<p>' + TIPS[k] + '</p>'
        if k in FACIT:
            old, new = FACIT[k]
            for obj in (u, d):
                assert old in obj['s'] or new in obj['s'], k
                obj['s'] = obj['s'].replace(old, new)
            for x in d.get('alternativ', []):
                if x['ratt'] and x['kommentar'] == old:
                    x['kommentar'] = new
        if k not in FEL:
            continue
        fel = {x['txt']: x for x in d['alternativ'] if not x['ratt']}
        for val, ny in FEL[k].items():
            x = fel[val]
            old = x['kommentar']
            if old == ny:
                continue
            label = '<strong>' + val + ':</strong> '
            assert label + old in d['s'], (k, label)
            d['s'] = d['s'].replace(label + old, label + ny)
            x['kommentar'] = ny
