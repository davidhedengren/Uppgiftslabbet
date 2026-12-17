# Ma3c: raka nivå 1-kort i grundfärdigheterna (2026-12-17, Claude Code/Opus 5.5)

Om gränsvärden sa användaren 2026-12-17: ”Många nivå 1 är lite svåra och vi behöver några rakt på enkla”. Jag gick igenom nivå 1 i alla 50 områden i Ma3c och tittade på antal kort, lösningssteg, textlängd och flerdelade frågor. Tre områden med en grundfärdighet hade nästan inga nivå 1-kort, trots att nivå 2 innehöll kort som bara kräver att regeln används en gång.

| Område | Nivå 1 före | Nivå 1 efter | Flyttade från nivå 2 |
|---|---|---|---|
| `tangenter` | 5 | 13 | 3.857, 3.1033 (lutning i en punkt), 2.83, 2.79, 2.11, 2.75, 2.59, 2.93 (tangenten till x², x²+c, x³), 2.774, 2.406 (var har tangenten lutningen k) |
| `primitiva` | 6 | 14 | 3.283, 3.126, 3.305, 3.307, 3.357 (polynom med heltalssvar), 3.745 (två olika primitiva funktioner), 3.551 och 3.727 (flerval) |
| `integralberakning` | 10 | 18 | 3.846, 3.764, 3.839, 3.847, 3.886, 3.942, 3.964, 3.286 (∫ av ett polynom med heltalssvar) |

Hur korten valdes:
- Korten är valda för hand och har heltalskoefficienter och högst två lösningssteg.
- Inga kort som kräver verktyg och inga med bråkexponenter, e^x eller bråk i svaret.
- Metadata är som för övriga nivå 1-kort: E, 1/0/0 och arbetsinsats 1. Text och svar är oförändrade.

I tangenter gick 2.27 och 2.35 åt andra hållet, till nivå 2. De ber om punkterna där tangenten har en given lutning, och då måste eleven derivera, lösa en ekvation och sätta in.

Inte ändrat:
- `integral_tillampningar`, `extremvarde_modellering` och `linjar_optimering` har också få nivå 1-kort. Där gäller användarbeslutet att tillämpningar ligger på minst nivå 2.
- De flerdelade nivå 1-korten i `polynomekvationer` och `trig_ekvationer` är ekvationer med flera rötter, till exempel x(x+4) = 0 och sin x = 1/2. De är raka nog.
- I `funktioner` frågar de långa nivå 1-korten efter f(0), f(1) och f(2), vilket också är rakt.

Kontroll:
- `tools/mato1-niva1-grundfardigheter-2026-12-17.test.js` har 4 tester.
- Hela mato1-sviten ger bara de kända felen.
- Rättningskontrollen ger 5917 kort och 0 fel.
