# AI kapitel 2: Sökproblem och val av algoritm (2026-12-01, klart 2026-12-02)

Användaren frågade vilka uppgiftstyper som saknas i kapitel 2 och vad ett prov borde fråga om, fick exempel och svarade:
”Lägg till dessa (men ta bort agenttyper, detta har vi inte pratat om än i detta kapitel)”, ”skippa spelträd i
praktiken också” och ”i 8-pusslet behövs en bild som förklarar spelet, och ta bort konstruera en heuristik”.

**Inte med, på användarens begäran:** agenttyper, spelträd i praktiken (begränsat djup, utvärderingsfunktion, slump) och
att konstruera en heuristik. Sedan tidigare hör inte heller PEAS och prestationsmått till kapitlet.

Byggskript: `tools/bygg-ai-sokproblem-2026-12-01.py` (idempotent, torrkörning utan `--skriv`; hämtar byggstenarna ur
`bygg-ai-agenter-miljoer-2026-12-01.py`), därefter `bygg-ai-omgruppering` och `bygg-ai-nivaer`.
Test: `tools/ai-sokproblem-2026-12-01.test.js`.

## Området `sokproblem` (0.45–0.67, 23 uppgifter, 57 delkort: 33 E, 23 C, 1 A)

Ligger efter Agenter och miljöer och före Köer och stackar.

- **Formulera ett sökproblem (0.45–0.56):** vattenhinkar i fyra varianter (starttillstånd, tillstånd efter ett drag, antal
  tillstånd, måltillstånd, kortaste lösning), varg, get och kålhuvud, bron och ficklampan i två varianter (1, 2, 5, 10
  ger 17 minuter och 1, 3, 4, 6 ger 15, med olika bästa strategi), 8-pusslet, robot i rutnät, och att para ihop
  tillstånd, handling, måltest och vägkostnad med exempel.
- **Välj och jämför sökalgoritmer (0.57–0.67):** BFS, DFS, A* eller minimax för tolv scenarier (tre av varje), varför en
  färdig plan inte räcker i en stokastisk miljö (A), förgreningsfaktor, slingor och minne, kortaste och billigaste väg,
  raderna i BFS och DFS i rätt ordning, och tre fel i en BFS.

8-pusslet (0.52, 0.53, 0.56) har en figur med ett läge och målläget. I 0.52 och 0.56 visar en pil ett drag. I 0.53 saknas
pilen, eftersom eleven själv ska räkna dragen.

Uppgiftslabbet har öppna frågor, och flervalen finns bara i Kunskapsgymmets delkort.

## Kontroll

- Testet räknar om vattenhinkarna med en egen BFS och bron med en egen billigaste-väg-sökning, båda ur uppgiftstexten.
  Antalet överfärder i 0.49 (7) är inte omräknat av testet.
- 25 AI-testfiler och två felrapporttester gröna, `granska-uppgifter.js` AI 0/0/0, `node --check`. Byggkedjan ger en
  byteidentisk bank vid omkörning. Inga befintliga uppgifter är ändrade jämfört med e086ecf.
- Alla 23 uppgifter är genomlästa. 8-pusslets figurer är renderade och granskade före tillägget av meningen om pilen i
  0.52. Kunskapsgymmets riktiga vy är inte prövad.
- Två äldre tester känner till området: `ai-agenter-miljoer-2026-12-01` och `ai-pafyllnad7-2026-11-11`.
