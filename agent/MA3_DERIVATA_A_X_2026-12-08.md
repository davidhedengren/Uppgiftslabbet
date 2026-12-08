# Ma3c/Ma3b derivatan av aˣ – påfyllnad och språk (2026-12-08)

Omgång 15 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `derivata_a_x` (kap 2, kurs 1b och 1c) hade 39 kort: 6 på nivå 1, 20 på nivå 2, 11 på nivå 3 och 1 på nivå 4.
Nivå 1 var nästan bara ”Derivera c · aˣ”, och många kort på nivå 2 följde mallen ”Skriv om … på formen e^(kx).
Bestäm k med tre decimaler.”. Efter omgången har området 71 kort (18 / 31 / 16 / 5, och ett på nivå 5).

## Nya kort 2.1410–2.1441 (32 st)

Byggskript: `tools/bygg-ma3-derivata-a-x-2026-12-08.py` (tillagd `ma3 derivata_a_x 2026-12-08`). Räknare bara där
svaret är ett närmevärde. Exakta svar (ln 8, 25 ln 5, e³ …) rättas som uttryck.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | derivera 6ˣ, 7 · 4ˣ och 0,5ˣ, derivatan av 5ˣ (flerval), f′(0) = ln 8, 10ˣ med basen e, a ur e^(x ln 2), 4e^(x ln 3) som C · aˣ, f′(3) för 2ˣ, vilken bas som ger aˣ som derivata (flerval), bakterier per timme, vilket uttryck som är 2ˣ (flerval) |
| 2 | 11 | 3 · 2ˣ + x², 25 ln 5, tavlans värdeökning, procent per år ur e^(0,095t), kvoten f′/f, Joels fel med potensregeln (flerval), 3ˣ⁺¹, basbyte och derivering, tangentens lutning i en graf, 2ˣ · 2ˣ, a ur aˣ = e³ˣ |
| 3 | 5 | punkten där 2ˣ har lutningen 1, när bakterierna ökar med 1 000 per timme, samma derivata för 4ˣ och 2 · 2ˣ, halveringstid på e-form, C och a ur f(0) och f′(0) |
| 4 | 4 | tangent genom origo, samma lutning som 4x, två sparkonton, a ur lutningen 2a i x = 1 |

Familjer: Derivera a^x 23, Skriva a^x med basen e 9. Ett kort har graf (y = 2ˣ med tangenten i (0, 1)).
Nya ledtrådar använder inte tecknet ᵗ, som saknas i en del typsnitt.

## Språk i äldre kort (8 uppgiftstexter, 6 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_derivata_a_x_2026-12-08.py` och `tools/sprak/led/ma3c_derivata_a_x_2026-12-08.py`.
Svaren är oförändrade.

- 2.28, 2.32, 2.36, 2.40, 2.503, 2.04 och 2.824: avrundningskravet (”med tre decimaler”, ”Avrunda k till …”)
  flyttat till `kgInstruktion`. 2.04 tappar ”alltså”.
- 2.154: ”Bestäm a > 1 om f(x) = aˣ och f′(0) = ln 4.” → ”För funktionen f(x) = aˣ, där a > 1, gäller att
  f′(0) = ln 4. Bestäm a.”
- Ledtrådar: mallfraserna i 2.154 och 2.409 (”Viktigt steg: Identifiera först vilken exponentialregel …”,
  ”Tänk så här: …”), 2.425 (”Tänk i två steg: … evaluera …”) och den allmänna modelltexten i 2.04, 2.503 och 2.508
  byttes mot ledtrådar för just den uppgiften.

Kvar att notera: 2.99 har familjen ”Derivera e^kx” fast uppgiften är 2 · 10ˣ, och 2.425 har `svarstyp` uttryck med
`svarFormat` numeriskt. De är inte ändrade, eftersom en familjeändring flyttar elevresultat.

## Kontroller

- `faltkoll.py`: de enda avvikelserna är de sex avsiktligt bytta ledtrådarna; `node --check`; regelkoll inga fynd;
  `facit-rubriker` och `ma3-niva3-tunna` gröna; granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för grafen, flervalen, nivå 3–4 och 2.154. Etiketten (0, 1) i grafen
  flyttades två gånger så att den inte täcker kurvan eller skalsiffran 2.
- Tester: `tools/ma3-derivata-a-x-2026-12-08.test.js` (jämför derivatorna med en differenskvot och räknar om alla
  talsvar) och Kunskapsgymmets `tools/ma3-derivata-a-x-2026-12-08.test.js` (format, rättning med och utan enhet,
  felräkningar nekas, flerval).
