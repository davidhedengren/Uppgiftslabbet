# Ma3c/Ma3b kontinuitet: påfyllnad och språk (2026-12-08)

Omgång 23 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `kontinuitet` (kap 1, kurs 1b och 1c) hade 56 kort: 8 på nivå 1, 21 på nivå 2, 14 på nivå 3, 7 på nivå 4
och 6 på nivå 5. Nivå 2 dominerades av samma uppgift (”Bestäm k så att kx + 2 och 11 möts”: 1.482, 1.503, 1.517,
1.522, 3.75, 3.795). Efter omgången har området 88 kort (20 / 32 / 19 / 11 och 6 på nivå 5).

## Nya kort 1.1432–1.1463 (32 st)

Byggskript: `tools/bygg-ma3-kontinuitet-2026-12-08.py` (tillagd `ma3 kontinuitet 2026-12-08`). Inga kort kräver
räknare. I graferna visar en ring ett hål och en fylld punkt ett funktionsvärde, som i läroboken.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | f(1) ur graf med hopp, gränsvärde ur graf med hål och fylld punkt, flerval om porto vid 50 g, gränsvärde ur tabell, flerval om en styckvis funktion som är kontinuerlig, k när vänsterdelen är konstant, fyll i hålet ur graf, c ur en graf som slutar i en ring, b när högerdelen är konstant, f(4) ur gränsvärdet, flerval om ett hopp, flerval mellan tre grafer |
| 2 | 11 | elpris (a = 250), hål i (2x² − 8)/(x + 2), skarv vid x = −1, gränsvärden från vänster och höger (graf, två svar), paketpris som trappa (mängdsvar), flerval om att f(x) = 0 har en lösning, kx² mot 12, (x² − 4x)/x mot 0, bilen som inte kan hoppa, vilket x som kan fyllas i, a i båda delarna |
| 3 | 5 | två skarvar (a och b), hål i (x² + x − 6)/(x² − 4), k och f(3), alla c där delarna möts (pq-formeln), antal lösningar med teckenbyten |
| 4 | 4 | a och f(−3), flerval: ax + b och bx² + a är alltid kontinuerliga, hål i (x² − 3x + 2)/(x² − 1), alla a som gör hålet i (x² − a)/(x − a) möjligt att fylla |

Delmoment: Kontinuitet och hål i grafer 16 och Bestämma parametrar för kontinuitet 16. Sju kort har figur och två har
tabell.

Granskning: alla figurkort (1.1432, 1.1433, 1.1438, 1.1439, 1.1443, 1.1447, 1.1448) och två tabellkort renderades och
lästes (fråga, figur, ledtråd och facit). Ringen i (0, 60) i paketgrafen täckte axelns 60 och togs bort. Regelkontrollen
hittade sex kort utan formel i någon rubrik, och de fick formler.

## Språk i äldre kort (13 uppgiftstexter, 22 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_kontinuitet_2026-12-08.py` och `tools/sprak/led/ma3c_kontinuitet_2026-12-08.py`.
Svaren är oförändrade.

- ”dessutom” bort i 1.89, 1.142, 1.228, 3.21, 3.798 och 3.817.
- ”Funktionen definieras av” / ”Funktionen är definierad av” (1.59, 1.64, 1.416, 1.278) och den ofullständiga meningen
  ”Den styckvis definierade funktionen” (1.260) blir ”För funktionen f gäller att”.
- 1.259: ”Zooma in” blir ”Undersök grafen nära x = 3”. 1.263: ”Hitta flera par” blir ”Ge några exempel på par”.
- Elva kort hade ordagrant samma ledtråd (”Jämför vänstergränsvärde, högergränsvärde och funktionsvärde i den aktuella
  punkten …”), fem en lång mall som började med ”Tänk så här:” eller ”Viktigt steg:”, och 1.19 ”Begrepp:”. Alla fick
  egna ledtrådar. 1.160 avslöjade svaret (”Nej.”) och 1.260/1.278 hade ”dessutom”.

Lämnat orört: 1.260 och 1.278 är samma uppgift, och 1.118, 1.157 och 3.39 är nästan samma (x² − 9)/(x − 3). Ingen tas bort, eftersom
eleverna har resultat på dem.

## Test

`tools/ma3-kontinuitet-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit, ledtrådar och
flervalskommentarer, räknar om alla svar och låser språkändringarna i hela området. Kunskapsgymmet har ett test för
självrättningen.
