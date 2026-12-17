# AI-banken, 17 december 2026

## Fas 4 och 5

Genomgång av återkommande felsvar, frågor, ledtrådar och mallserier i alla 16 områden. Urvalet bygger på jämförelser inom och mellan uppgifter. Det här är en riktad redaktionell granskning. Att varje formulering och varje beräkning i 718 uppgifter är korrekt kan inte avgöras med kontrollerna nedan.

60 uppgifter ändrades. 84 delkort fick egna ändringar och ytterligare fem berörs av den gemensamma texten om hinkarna. 209 felval på 78 kort fick ny återkoppling. Fem kommentarer för rätt svar förtydligades. 23 ledtrådar, 12 delfrågor och fem inledningar ändrades. Elva uppgifter fick ändrad papperstext och sju fick ändrade förklaringar i pappersfacit.

- 0.38–0.41. ”Den egenskapen är densamma i båda miljöerna” sade inget om elevens val. Den som tror att klockan i blixtschack ändrar antalet agenter får nu läsa att klockan inte gör egna drag.
- 0.45–0.48. Bara drag som ändrar tillståndet räknas. I 0.47a skiljer vi på alla 24 talpar och de 16 tillstånd som går att nå. I b får eleven granska ett förslag på fem drag. I 0.48b används en tabell för att räkna talparen.
- 0.57–0.60. Fågelvägen ensam gav inget mått i minuter. Nu är både g och h uttryckta i minuter, energipoäng respektive kronor i de tre exemplen på A*. DFS förklaras med hur roboten eller programmet backar. 0.61b har ett eget exempel om schack.
- 1.41, 1.53, 1.63 och 1.88–1.90. Återkopplingen skiljer på besökta rutor och steg på vägen. 2.57a förklarar varför B1, C5 respektive D4 ännu inte finns i öppna listan. 2.72a anger att kön används av A*.
- 3.36, 3.43, 3.44, 3.46, 3.57 och 3.80. Återkopplingen skiljer på sökordning och dragval samt förklarar när motspelarens första svar räcker för beskärning.
- 4.01–4.08. Felvalen knyts till uppgifternas mål, till exempel vad antalet bilder betyder jämfört med vad modellen ska förutsäga. 4.04b handlar om avvikelser och kräver ingen gruppering. I kNN används grannarnas namn och röster. För 4.64b skiljer vi på modellens klass och vad som är säkert att äta.

## Kontroller

Variantnyckeln gav inga långa mallserier på papper. Antalet serier med minst tre uppgifter på elevkort gick från 27 till 26. Alla 145 kort i kvarvarande serier har olika SVG-figurer inom sina serier. Behåll dessa som mängdträning. Samtliga 1 734 elevkort är unika med figur och inledning. Urvalsalgoritmen ändrades inte.

Inga dubbla kommentarer på samma kort återstår. På 390 och 1 366 pixlar kontrollerades 89 kort med tidigare svar dolda i lokalt Chromium. Alla 219 felval på dessa kort provades i Kunskapsgymmets kollaAlt med sparandet avstängt. Varje val gav noll poäng och visade avsedd kommentar. Inga saknade figurer eller horisontella sidöverflöden hittades. kvFacit gav inga anmärkningar på 1 734 kort.

Skriptet tools/ai_kvalitetslyft.py körs av tools/bygg-ai-nivaer-2026-11-11.py och kopplar varje kommentar till alternativets text. Upprepad byggning gav samma resultat. Alternativ, rätta svar, nivåer, poäng, verktyg och id är oförändrade. Miniräknare tillåts. Ingen av ändringarna kräver GeoGebra.

Alla fyra nya regressionstester godkändes. Hela AI-sviten gav 167 godkända av 181. De 14 underkända testerna är samma som före denna genomgång. Nästa steg är att gå igenom äldre testantaganden om fristående uppgifter och nivåer separat.

## Berörda kort per område

- agenter_miljoer – 0.02a, 0.02b, 0.02c, 0.03a, 0.03b, 0.03c, 0.38a, 0.39a, 0.40a, 0.41a
- sokproblem – 0.45a, 0.45b, 0.45c, 0.46a, 0.46b, 0.46c, 0.47a, 0.47b, 0.48a, 0.48b, 0.48c, 0.57a, 0.57b, 0.57c, 0.58a, 0.58b, 0.58c, 0.59a, 0.59b, 0.59c, 0.60a, 0.60b, 0.60c, 0.61b
- bfs – 1.37c, 1.46b, 1.50a
- dfs – 1.41d, 1.53d, 1.63d, 1.88d, 1.89d, 1.90d
- ko_stack – 1.59b
- astar_varden – 2.32b
- astar_sokning – 2.43a, 2.57a, 2.96b, 2.97b, 2.98b, 2.99b
- viktade_vagar – 2.52b
- prioritetsko – 2.72a, 2.86b, 2.87a
- alfa_beta – 3.36c, 3.57b, 3.80b
- minimax – 3.43a, 3.44b, 3.46b
- ml_grunder – 4.01a, 4.01b, 4.02a, 4.02b, 4.03a, 4.03b, 4.04a, 4.04b, 4.05a, 4.05b, 4.06a, 4.06b, 4.07a, 4.07b, 4.08a, 4.08b
- klassmatris – 4.30b
- regression – 4.41b, 4.51b
- knn_kmeans – 4.60c, 4.61b, 4.61c, 4.63b, 4.63c, 4.64b, 4.65c, 4.66c
- neurala – 4.85c
