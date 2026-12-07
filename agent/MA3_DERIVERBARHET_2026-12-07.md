# Ma3 deriverbarhet: påfyllnad 2026-12-07

Området hade 34 uppgifter men bara 9 på träningsnivå 1 och 10 på nivå 2. Här läggs 25 nya kort till, 3.1380–3.1404,
med `tillagd` ”ma3 deriverbarhet 2026-12-07”.
- Byggskript: `tools/bygg-ma3-deriverbarhet-2026-12-07.py`.
- Test: `tools/ma3-deriverbarhet-2026-12-07.test.js` i båda repona. Kunskapsgymmets test rättar riktiga svar
  med och utan enhet och prövar de ordnade svaren.

| Delmoment | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| Deriverbarhet (11) | rätt del av en styckvis funktion, vad gör en punkt icke deriverbar (flerval), vilken graf har ett hörn (flerval) | kontinuerlig men inte deriverbar (flerval), a för kontinuitet, k för lika lutning, c för kontinuitet | a och b för deriverbarhet, x³ och x² i origo (flerval), \|x² − 4x\| (bara 1c), deriverbar ger kontinuerlig (flerval) |
| Grafer, tabeller och tillämpningar (14) | hörn, hopp, löpare, punkterna A–C (flerval), differenskvoter i tabell, bassäng | räkna punkter (hörn, hopp, jämn topp), grafen till f′ hoppar (flerval), frakt, parabel och tangentlinje (flerval), lutning på två sträckor, rutschkana (flerval) | f(5) ur grafen till f′, kulbana |

## Regler

- Ma3b saknar absolutbelopp, så bara 3.1403 använder |x|, och den har kursen 1c. Testet kontrollerar det.
- Vid styckvis definierade funktioner kontrollerar facit först kontinuiteten och sedan lutningen från båda hållen,
  med derivatan utskriven i rubriken. Flervalens felaktiga alternativ förklarar varför de är fel.
- Ingen miniräknare, eftersom inget kort kräver jobbiga beräkningar.

## Kontroll

Alla svar är omräknade i skriptet och testet. Regelkontrollen och granska-uppgifter gav inga fynd för de nya id:na.
Fråga, ledtråd och facit är renderade och lästa för 3.1381, 3.1382, 3.1385, 3.1387, 3.1389, 3.1393, 3.1395, 3.1401
och 3.1403.
- Efter renderingen börjar x-axeln i 3.1393 vid 0, så att y-axelns siffror inte hamnar på linjen.
- 3.1395 fick en ny funktion som möts i x = 3, så att parabeln inte går genom axelsiffrorna.
- Rubriken i 3.1384 fick en formel.

## Äldre kort med absolutbelopp bara i Ma3c (användarbeslut 2026-12-07)

De åtta äldre korten 3.1149, 3.1157, 3.1160, 3.1210, 3.1211, 3.1214, 3.1270 och 3.1284 använder |x| och hade
kurserna 1b och 1c. De har nu bara kursen 1c (`tools/sprak/ma3_absolutbelopp_1c_2026-12-07.py`). Inget annat ändrades.
`tools/ma3-deriverbarhet-2026-10-24.test.js` kräver nu 1c för korten med |x|.
