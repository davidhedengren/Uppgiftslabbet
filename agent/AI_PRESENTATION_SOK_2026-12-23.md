# AI kapitel 2: uppgifter efter lärarens presentation om sökalgoritmer (2026-12-23)

Användaren frågade om påfyllnaden passar undervisningen och valde ”Utgå från presentationen”. Förebild är
`presentationer/sokalgoritmer.md` i SCEN. Användaren ville inte ha Python-kod i uppgifterna, så bilden med koden
(`pop()` mot `pop(0)`) har ingen egen uppgift. Jämförelsen gjordes mot bildernas innehåll. Den visar inte hur långt klassen
har kommit.

Sju uppgifter, 22 delkort (18 E, 4 C). Byggskript: `tools/bygg-ai-presentation-2026-12-23.py` (torrkörning utan
`--skriv`). Kedjan är nu `bygg-ai-grafer-2026-12-23.py --skriv` → `bygg-ai-kostack-2026-12-23.py --skriv` →
`bygg-ai-presentation-2026-12-23.py --skriv` → `bygg-ai-omgruppering-2026-11-11.py` → `bygg-ai-nivaer-2026-11-11.py`. Den
ger en byteidentisk bank vid omkörning. Test: `tools/ai-presentation-2026-12-23.test.js`.

| Id | Område | Sammanhang | Bild i presentationen |
|---|---|---|---|
| 1.130 | BFS | Skattjakt | ”Hitta en väg från A till E”: målet läggs in när C tas ut, men sökningen är klar först när målet tas ut |
| 1.131 | DFS | Två utgångar i ett datorspel | ”Vad hade DFS returnerat om det även fanns en nod F här?”: DFS hittar ett mål längre bort |
| 1.132 | DFS | Mappar på ett USB-minne | ”DFS följer en gren i taget”: höger gren först, jämfört med vänster gren först |
| 1.133 | DFS | Sökmotor som följer länkar | Hela trädet med BFS och DFS, och ”Nackdelar med BFS”: mer i kön än i stacken |
| 1.134 | BFS | Drag i ett pussel | ”Fördelar med BFS”: den första lösningen har minst antal drag |
| 1.135 | DFS | Nyckel i ett datorspel | Målet läggs in tidigt men får vänta längst ned i stacken |
| 2.218 | Prioritetsköer | Tre skrivare | ”Olika köer i algoritmer”: samma in- och uttag i en FIFO-kö, en stack och en prioritetskö |

- I alla träd läggs barnen in från vänster till höger, som i presentationen, och det står i uppgiften. DFS med stack tar
  därför höger gren först. Äldre uppgifter i banken skriver ofta ”vänster gren först”. SCEN-jämförelsen
  (`agent/AI_SCEN_2026-12-23.md`) föreslår att skillnaden visas för eleverna, och 1.132 tränar just den.
- 2.24 har redan samma tre köer med ett enda uttag. 2.218 följer hela sekvensen i bildspelet.
- Papperstexterna avslöjar inte vilket mål som hittas. 1.130d är en ja/nej-fråga med ”Motivera.” på papper, och 1.131c
  och 1.134c frågar utan att nämna det mål som hittas.
- Byggskriptet söker igenom varje träd med en egen BFS och DFS och stoppar om ett svar skiljer sig. Testet läser träden ur
  figurernas titel och söker igen.
- Kontroll: alla AI-tester gröna, validatorn 0/0/0, inga befintliga uppgifter ändrade. Kunskapsgymmets rättning: 29 kort
  utan fel, med rätta och felaktiga svar provade. Korten har granskats i mobilvy.
