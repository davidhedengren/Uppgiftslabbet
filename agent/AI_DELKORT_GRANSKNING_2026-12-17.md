# AI-bankens deluppgifter i Kunskapsgymmet, 17 december 2026

Efter de nio tidigare rättningarna granskades frågemönster och ledtrådar i alla fyra kapitlen. Banken innehåller 718 uppgifter med 1 718 delkort och 16 uppgifter utan delar. Vid granskningen räknades bara information som är synlig på det aktuella kortet, inklusive gemensam text och figur. För varje misstänkt hänvisning jämfördes frågan med tillgängliga data, svarsfält och facit.

58 kort i 49 uppgifter ändrades. 41 fick ny frågetext och 26 fick ny ledtråd. Sju begreppsfrågor visas fristående. Grupperna överlappar. Kapitel 1–4 står för 12, 11, 6 respektive 29 ändrade kort.

- 1.04a, 1.05a, 1.13a, 1.23a och 1.29a frågar efter ordningen för uttag. I 1.21a och 1.28a behövs slutläget. Tabellen finns kvar för den som vill följa stegen.
- I 2.21a anger eleven ordning och f-värden. I 2.32a behövs alla tre värdena för varje ruta. 2.32b namnger rutorna utan att förutsätta att tabellen fortfarande visas.
- 3.52c anger vilket löv som ändras. I 3.78b och 3.80c står gränsen som används vid beskärning.
- I 4.49b och 4.54d står vikten efter första steget. 4.71b och 4.72d anger vilka observationer som hör till klustret. 4.85b skiljer på den gamla och den nya figuren.

Kort som redan har alla data i gemensam text eller figur behölls. Pappersuppgifterna kan fortfarande be om hela tabellen. Rätt svar, bedömning, alternativ, nivåer och facit är oförändrade. Miniräknare är tillåten på alla berörda kort. Ingen ändring kräver GeoGebra.

## Kontroller

Byggsteget i tools/bygg-ai-nivaer-2026-11-11.py anropar tools/ai_delkort.py. En ny körning gav samma bank. Jämförelse med föregående version visade ändringar enbart i fraga, ledtrad, kgFristaende och delkortets t.

I lokalt Chromium godkände Kunskapsgymmets kvFacit samtliga 1 734 kort. Text och antal figurer och tabeller stämde mellan sammanhängande och enskild visning för de 1 417 kort som ingår i kedjor. De 58 ändrade korten provades med tidigare delar överhoppade vid 390 och 1 366 pixlars bredd. Inga saknade figurer, felaktiga antal svarsfält eller sidöverflöden hittades. Kontrollen av facit gäller rättningsformat och samstämmighet, inte en oberoende lösning av varje uppgift.

Alla sex tester i tools/ai-sjalvbarande-2026-12-17.test.js godkändes. Hela AI-sviten gav 163 godkända och 14 underkända av 177. Samtliga 14 fanns bland de 15 tidigare testfelen. Flera äldre tester förutsätter att alla uppgifter har spelDelar. Andra gäller tidigare krav på nivåer, struktur och introtext.

## Ändringar per kort

| Kort | Ny fråga eller ledtråd |
| --- | --- |
| 1.04a | I vilken ordning tar BFS ut noderna ur kön, från S till och med målet? Använd tabellen som stöd. |
| 1.05a | I vilken ordning tar DFS ut noderna ur stacken, från S till och med målet? Använd tabellen som stöd. |
| 1.13a | I vilken ordning tar BFS ut rutorna ur kön, från A1 till och med målet? Använd tabellen som stöd. |
| 1.18c | **Ledtråd** Jämför antalet steg när DFS prövar uppåt först med antalet steg när DFS prövar nedåt först. |
| 1.21a | Vilka noder finns kvar i FIFO-kön respektive stacken efter att T har lagts in? Använd tabellen som stöd. |
| 1.22b | Efter att S har tagits ut står A först i kön. I vilken ordning tar BFS ut noderna från och med A tills målet tas ut? |
| 1.23a | I vilken ordning tar BFS ut noderna ur kön, från S till och med målet? Använd tabellen som stöd. |
| 1.28a | Vilka noder ligger kvar i stacken efter det sista steget? |
| 1.29a | I vilken ordning tar DFS ut noderna ur stacken, från S till och med målet? Använd tabellen som stöd. |
| 1.76c | **Ledtråd** Följ DFS från roten. I vilken gren ligger målet, och vilken gren undersöks först? |
| 1.105c | **Ledtråd** Prova ett öppet rutnät med två rader och tre kolumner. Vilken ruta ligger längst från start? |
| 1.106c | **Ledtråd** Pröva k = 2. Du kan gå två steg åt höger, två nedåt eller ett åt varje håll. |
| 2.16c | **Ledtråd** Vilka hinder tar du hänsyn till när du går, men inte när du räknar h(n)? |
| 2.21a | I vilken ordning tar A* ut noderna från S till och med M? Ange också f(n) för varje nod när den tas ut. Använd tabellen som stöd. |
| 2.30b | I vilken ordning tar A* ut noderna från S till och med M? Använd tabellen som stöd. |
| 2.32a | Bestäm g(n), h(n) och f(n) för var och en av rutorna P, Q och R. Använd tabellen som stöd. (h(n) är Manhattanavståndet till målet) |
| 2.32b | Vilken av rutorna P, Q och R har högst f(n)? (h(n) är Manhattanavståndet till målet) **Ledtråd** Lägg ihop g(n) och h(n) för varje markerad ruta och jämför summorna. |
| 2.33a | I vilken ordning tar A* ut rutorna ur öppna listan, från A2 till och med målet? Använd tabellen som stöd. (h(n) är Manhattanavståndet till målet) |
| 2.52c | **Ledtråd** Pröva även vägar med tre kanter från S till M. Lägg ihop kostnaderna längs varje väg. |
| 2.113c | **Ledtråd** Den angivna vägen kostar 13 och den billigaste kostar 8. Hur mycket sparar du om du väljer den billigaste? |
| 2.114c | **Ledtråd** Den angivna vägen kostar 17 och den billigaste kostar 10. Hur mycket sparar du om du väljer den billigaste? |
| 2.115c | **Ledtråd** Den angivna vägen kostar 16 och den billigaste kostar 10. Hur mycket sparar du om du väljer den billigaste? |
| 2.116c | **Ledtråd** Den angivna vägen kostar 19 och den billigaste kostar 9. Hur mycket sparar du om du väljer den billigaste? |
| 3.52c | Lövet L1 ändras från 3 till 8. Övriga löv är som i bilden. Vilket värde får roten nu? **Ledtråd** Räkna om A med löven 8 och 6. Jämför sedan A med B enligt regeln för roten. |
| 3.60c | Vad händer med antalet undersökta löv och rotens värde när B:s två löv byter plats? **Ledtråd** Pröva att läsa 3 först och sedan att läsa 9 först. När kan du sluta undersöka B? |
| 3.70c | Visas fristående. Får roten samma värde med alfa–beta som med vanlig minimax? |
| 3.78b | A har värdet 5. B:s löv undersöks i ordningen 4, 9, 7, 8. Hur många av dem behöver undersökas? |
| 3.78c | **Ledtråd** En MIN-nod kan bara behålla eller sänka sitt bästa värde när fler löv undersöks. När når den gränsen för beskärning? |
| 3.80c | Datorn har redan hittat ett drag som ger 3 poäng. Hur många av C:s tre svar behöver den bedöma? |
| 4.10c | Visas fristående. En modell känner igen trafikskyltar på träningsbilderna men fungerar sämre på nya bilder. Hur kan man minska överanpassningen? |
| 4.31c | Modellen har 98 % träffsäkerhet men missar alla bedrägerier. Vad visar det? |
| 4.45b | Bestäm medelkvadratfelet för linje B, alltså medelvärdet av felen i kvadrat. **Ledtråd** Jämför varje mätvärde med värdet på linje B, kvadrera felen och ta medelvärdet. |
| 4.45c | Linje A har medelkvadratfelet 0,5 och linje B har medelkvadratfelet 2,5. Vilken linje passar bäst till mätningarna? |
| 4.46c | Visas fristående. En modell har felen 0, 2 och −3. Varför kvadrerar man felen innan man lägger ihop dem? |
| 4.49b | Efter första steget är w = 2,5. Vilket värde har w efter andra steget? |
| 4.50b | I startpunkten w = 1 är lutningen −6. Vilket värde får w efter ett steg? |
| 4.50c | Efter första steget är w = 4. Vad händer med w i nästa steg? |
| 4.51b | Det första steget går från w = 4 till w = −2. Har w kommit närmare minimum eller längre ifrån? |
| 4.54c | Efter första steget är w = 8. Hur stort är felet E(w) då? |
| 4.54d | Efter första steget är w = 8. Vilket värde har w efter andra steget? **Ledtråd** Beräkna lutningen vid w = 8 och använd uppdateringsregeln en gång. |
| 4.68c | Visas fristående. Vad är typiskt för k-means? |
| 4.69b | Kunderna som stannade 10, 11 och 15 minuter hamnar i klustret med startcentrum 12. Vilket blir det nya centrumet? |
| 4.70c | Eleverna P4, P5 och P6 tillhör C2. Vilka koordinater får C2 när det flyttas till medelvärdet av deras punkter? |
| 4.71b | Husen vid kilometer 8 och 9 tillhör klustret med startcentrum vid kilometer 9. Vid vilken kilometer hamnar det nya centrumet? **Ledtråd** Ta medelvärdet av de två husens kilometertal. |
| 4.72b | Efter första tilldelningen hör mätningarna 2, 6, 7, 8 och 12 till C2. Vilket värde får C2 när det flyttas? |
| 4.72d | Efter andra tilldelningen hör mätningarna 1 och 2 till C1. Vilket värde får C1 efter den andra flytten? **Ledtråd** Ta medelvärdet av mätningarna som hör till C1. |
| 4.75c | Summan av de kvadrerade avstånden är 4 för gruppering A och 14 för gruppering B. Vilken gruppering är bäst enligt k-means? |
| 4.80b | Den viktade summan utan bias är 2. Vad blir z när du lägger till bias? **Ledtråd** Lägg till bias med det tecken som står i figuren. |
| 4.80c | Visas fristående. Vad är bias i en neuron? **Ledtråd** Vilken term i z = w₁x₁ + w₂x₂ + b finns kvar när båda indata är noll? |
| 4.81c | **Ledtråd** Sätt in x₁ = 1 och x₂ = 1 i formeln och ta med bias. |
| 4.85b | Den övre figuren visar startvärdet b = −6. Beräkna z med det nya värdet b = −4 i figuren nedan. |
| 4.85c | **Ledtråd** Vikterna och indata är oförändrade. Vilken term i uttrycket för z ändras? |
| 4.86b | Den viktade summan utan bias är 10 och z = 7. Vilket värde har bias b? |
| 4.88d | Visas fristående. Vad är ett neuralt nätverk? |
| 4.90b | När x₁ = 1 och x₂ = 0 blir z = 1. Vad skickar neuronen ut? **Ledtråd** Jämför z med stegfunktionens tröskel. |
| 4.92b | När x₁ = 3 och x₂ = 2 blir z = 5. Vad skickar neuronen ut? **Ledtråd** Vad gör ReLU med ett positivt tal? |
| 4.95b | Den första neuronen skickar ut h = 3. Vad skickar den andra neuronen ut? **Ledtråd** Sätt in 3 i stället för h i den andra neuronens uttryck. Använd sedan ReLU. |
| 4.95c | Visas fristående. Vad är det som ändras när ett neuralt nätverk tränas? **Ledtråd** Tänk på vilka tal som justeras när nätverket jämför sin förutsägelse med rätt svar. |
