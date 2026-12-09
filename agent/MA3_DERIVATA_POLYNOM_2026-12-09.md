# Ma3c derivata_polynom: påfyllnad (2026-12-09)

Omgång 30 i den löpande Ma3c-påfyllnaden. Användarens uppdrag 2026-12-09: ”Fortsätt lägg till mängdträning i ma3c,
på alla nivåer.”

## Läge före

Inventering av alla Ma3c-områden (träningsnivå 1/2/3/4/5). Följande områden hade minst antal kort:

| Område | Kort | Nivåer |
|---|---|---|
| derivata_polynom | 59 | 10/22/15/10/2 |
| deriverbarhet | 59 | 18/20/16/4/1 |
| gransvarde | 62 | 13/30/12/4/3 |
| derivata_exponential | 62 | 19/24/14/2/3 |
| trig_ekvationer | 64 | 22/23/14/5/0 |
| storsta_minsta | 66 | 14/30/13/7/2 |

`derivata_polynom` hade minst antal kort på nivå 1. Många kort följde mallen ”Bestäm a om f′(2) = …”.

## Nya kort 2.1570–2.1601 (32 st)

Byggskript: `tools/bygg-ma3-derivata-polynom-2026-12-09.py` (tillagd `ma3 derivata_polynom 2026-12-09`). Kurs 1b och 1c,
utan miniräknare. pq-formeln används där derivatan är en andragradsfunktion.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | f′(x) = 0 för x² − 6x, horisontell tangent för 3x² + 12x och 5x² − 20x + 3, tecken på f′(1) (flerval), f′(2), b ur horisontell tangent, derivatans nollställe avläst i en parabel (figur), x³ − 12x, vilken funktion har derivatan 2x − 4 (flerval), k ur f′(0), tangentens lutning i x = −3, var grafen varken växer eller avtar (flerval) |
| 2 | 11 | f′(x) = 0 för tredje- och fjärdegradspolynom (tre kort), var f avtar när f′(x) = x² − 4 (flerval), tecken på (x − 1)(x − 5), a ur horisontell tangent, a och b ur f′(x) = 12x² − 5, lutningen 24, samma lutning för två funktioner, f växande ur grafen till f′ (figur), b och c ur punkt och horisontell tangent |
| 3 | 5 | a och b ur två horisontella tangenter, intervallet där f avtar, lutningen −3 ger dubbelrot, k ur horisontell tangent, tangent parallell med y = 9x + 1 |
| 4 | 4 | a och b ur horisontell tangent i (2, −4), y = 2x + k som tangent, a ur intervallet där f avtar, k så att f′(x) = 0 har exakt en lösning |

Delmoment: Lösa ekvationer med derivata 13, Derivatans tecken 9, Parameterproblem med derivata 10. Efter omgången har
området 91 kort (22 / 33 / 20 / 14 / 2).

Svar med flera x-värden är mängder (`svarsstruktur: mängd`). Parametrar anges i ordning (a, b).

## Granskning

Alla 32 kort har renderats och lästs: fråga, figur, ledtråd, flervalskommentarer och facit. Följande ändrades:

- Etiketten ”y = f(x)” låg på parabeln i 2.1575.
- Den röda punkten täckte skaltalet 3 i 2.1591, och etiketten rörde linjen.
- 2.1589 hade samma svar (±2) som 2.1576. Lutningen ändrades till 24, så svaret blev ±3.

## Test

- `tools/ma3-derivata-polynom-2026-12-09.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
  ledtrådar och flervalskommentarer. Det räknar också om alla svar numeriskt.
- Kunskapsgymmet har ett test för självrättningen. Det testar talsvar, bråk, mängder och ordnade svar. KG godtar 0,3
  för 0,25 som en korrekt avrundning, enligt avrundningsbeslutet 2026-10-19.
