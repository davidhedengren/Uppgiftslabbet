# Ma1a · Linjära funktioner den 18 december 2026

Påfyllnaden ger 56 nya uppgifter i Uppgiftslabbet och 96 självrättande kort i Kunskapsgymmet. Alla hör till kapitel 2, området `linjara_funktioner` och spår 1a. Området har nu 113 huvuduppgifter i Ma1a och 169 spelbara kort. Den tidigare banken är oförändrad fram till och med dess sista uppgift 2.822.

## Välj uppgifter efter lektion

| Uppgifter | Antal på blad | Kort | Eleverna tränar |
|---|---:|---:|---|
| 2.823–2.834 | 12 | 12 | Bestäm k och m i en formel. Börja med 2x + 3 och 5x + 1. Fortsätt med negativa tal, x utan utskriven etta, m = 0, k = 0 och omvänd ordning. |
| 2.835–2.842 | 8 | 8 | Läs av k och m i en graf. Två markerade punkter hjälper eleven att räkna steg. De sista två har k = 0,5 respektive −0,5. |
| 2.843–2.848 | 6 | 18 | Tre frågor om samma linje. Läs av k och m och bestäm sedan y för ett givet x. I de två sista används grafer. |
| 2.849–2.854 | 6 | 18 | Tre olika linjer per uppgift. Träna först enbart k, m eller y. I 2.854 är x negativt. |
| 2.855–2.858 | 4 | 12 | Hitta m vid x = 0, bestäm k och fortsätt en värdetabell. I 2.858 ökar x med två per kolumn. |
| 2.859–2.866 | 8 | 8 | Svara med ett tal i taget utifrån en formel eller graf. |
| 2.867–2.870 | 4 | 4 | Skriv en formel med fast och rörlig avgift för snickare, kajak, tröjtryck eller taxi. |
| 2.871–2.874 | 4 | 4 | Läs ut timpris, fast avgift eller leveranskostnad ur en given formel. |
| 2.875–2.878 | 4 | 12 | Tolka priser, räkna ut hela kostnaden och skriv en formel eller räkna baklänges. Målare, bilverkstad, släpvagn och snickare. |

## Upplägg

Alla nya uppgifter är på E-nivå. 52 kort har träningsnivå 1 och 44 har träningsnivå 2. Varje a–c-uppgift visas tillsammans på lärarbladet. Varje del har också hela underlaget, en egen ledtråd och ett eget facit på elevkortet. Där frågan gäller både k och m har kortet två namngivna svarsfält i den ordningen.

I 2.878 ges snickarens pris av y = 500x + 300. Först läser eleven av 500 kr per timme. Fyra timmar kostar 2 300 kr. När fakturan är på 1 800 kr behöver eleven först ta bort 300 kr och sedan dela med 500. Svaret är tre timmar.

På 2.877 c tillåts miniräknare för 45 · 6 + 75. Huvuduppgiften har också miniräknare. Övriga kort tränar avläsning, formelskrivning eller enkel huvudräkning. Ingen uppgift behöver GeoGebra.

## Kontroller

- [Byggskript](../tools/bygg-ma1a-linjara-funktioner-2026-12-18.py) och [regressionstest](../tools/ma1a-linjara-funktioner-2026-12-18.test.js). Skriptet kontrollerar alla tidigare objekt och stoppar vid upptagna id:n. Ny körning med samma uppgifter lämnar filen orörd.
- 40 riktade tester godkända i Uppgiftslabbet och 6 i Kunskapsgymmet. Det separata gemensamma språkprovet har fortsatt en träff i den äldre Ma1-uppgiften 3.684 om förändringsfaktor. Den ligger utanför uppdraget.
- Uppgiftsgranskaren för hela Ma1 visar som före tillägget 0 fel, 51 varningar och 139 informationsfynd. Inga nya fynd. De 14 graferna kontrollerades med geometrikontrollen i granska-svg.js via lokal Chromium och med Kunskapsgymmets figurkontroll. Inga återstående figurträffar i de nya uppgifterna.
- Lokalt vid 390 och 1 366 px kontrollerades alla 56 uppgifter på övningsblad med facit och alla 96 kort i elevvyn. 244 provsvar per bredd omfattade bland annat omkastade k och m, decimalkomma och prisformler med eller utan y = och i båda termordningarna. Inga avvikelser i den avslutande körningen. Spår 1b och 1c visade inga av de nya korten.
