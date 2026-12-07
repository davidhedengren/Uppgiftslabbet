# Ma2 logaritmlagar: påfyllnad 2026-12-07

Området hade 50 uppgifter men bara 7 på träningsnivå 1 och 11 på nivå 2 (19 på nivå 3). Här läggs 35 nya kort till,
2.1291–2.1325, med `tillagd` ”ma2 logaritmlagar 2026-12-07” och kurserna 2b och 2c.
- Byggskript: `tools/bygg-ma2-logaritmlagar-2026-12-07.py`.
- Test: `tools/ma2-logaritmlagar-2026-12-07.test.js` i båda repona. Kunskapsgymmets test rättar de numeriska svaren
  med och utan enhet.

| Delmoment | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| Förenkla (12) | lg 3 + lg 7, lg 36 − lg 4, 3 lg 2, lg 500 + lg 2, lg 4000 − lg 40, tre termer, lg 0,5 + lg 20 | lg 8 + 3 lg 5, 2 lg 6 − lg 4, lg(6x²) − lg(2x), x förkortas bort, ½ lg 49 | – |
| Lösa ekvationer (10) | lg x + lg 4 = lg 20, lg x − lg 2 = lg 9, saknat tal a | lg x + lg 5 = 2, lg(4x) − lg 2 = 2, lg x + lg(4x) = 2, vilka rötter duger (flerval) | tre ekvationer som ger falska rötter, två med pq-formeln |
| Tillämpa (13) | lg 20 ur lg 2, lg 21 ur tabell | lg 3,5 ur tabell, lg 8 och lg 300 ur graf, a = lg 2 och b = lg 3, decibel (två), pH, jordskalv | lg 5 = 1 − a, två högtalare |

## Svarsformat och regler

- Svar som ska vara en logaritm har formatet `en_logaritm`, samma som till exempel 2.217. Svar med a och b har
  formatet `uttryck`, samma som 2.616.
- Graferna till y = lg x har rutnät var 0,1. Punkten vid x = 2 eller x = 3 är markerad med streckade linjer till
  axlarna. Toleransen är 0,05, eftersom svaret bygger på en avläsning.
- Miniräknare tillåts inte, eftersom räknaren ger lg 21 direkt och då tar bort det som tränas. Där ett närmevärde
  behövs står det i uppgiften (lg 2 ≈ 0,301 eller lg 2 ≈ 0,30).
- Facit: varje kort har en logaritmlag utskriven i någon rubrik och en svarsrad. Andragradsekvationerna löses med
  pq-formeln (FACITMALL, Ma2-undantaget), och falska rötter prövas i den ursprungliga ekvationen.

## Kontroll

Alla svar är omräknade i skriptet med `assert`. Regelkontrollen och granska-uppgifter gav inga fynd för de nya
id:na. Fråga, ledtråd och facit är renderade och lästa för 2.1300, 2.1309, 2.1310, 2.1314, 2.1316, 2.1317, 2.1318,
2.1320 och 2.1325. Graferna har inga överlappande etiketter.
