# Ma3 derivata_exponential: påfyllnad 2026-12-07

Momentet ”Derivatan av exponentialfunktioner” är introduktionen före talet e: derivatan av en exponentialfunktion är
proportionell mot funktionsvärdet, f′(x) = k · f(x). Området hade 34 uppgifter men bara 7 på träningsnivå 1 och 13 på
nivå 2. Här läggs 28 nya kort till, 2.1318–2.1345, med `tillagd` ”ma3 derivata exponential 2026-12-07”.
- Byggskript: `tools/bygg-ma3-derivata-exponential-2026-12-07.py`.
- Test: `tools/ma3-derivata-exponential-2026-12-07.test.js` i båda repona. Kunskapsgymmets test rättar riktiga
  svar med och utan enhet och prövar de ordnade svaren.

| Delmoment | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| Derivatan är proportionell mot funktionsvärdet (18) | 2^x, 4^x i x = 0, bakterier, sparkonto, koffein, k ur ett värdepar, grafens form (flerval), population | bakterier baklänges, negativt k, badvatten, g = 5f (flerval), differenskvot för 2^x, 5^x, x² är inte proportionell (flerval) | bestäm basen a, fördubbling varje timme, alger |
| Proportionalitet i grafer och tabeller (10) | tabell, växande graf, kaniner, avtagande graf | tangent i graf ger k, tabell för 5 · 1,2^x, A och B i graf, två tabelluckor | tangenten skär x-axeln, tangenten genom origo |

## Regler

- Inget ln och ingen derivering av e^kx, eftersom det kommer i nästa moment (”Talet e och derivatan av e^kx”).
  Proportionalitetskonstanten är given, avläses eller räknas ut ur värdepar.
- Miniräknare tillåts bara där talen kräver det: 2.1318, 2.1322, 2.1332, 2.1337, 2.1338 och 2.1342.
- Varje facit har sambandet eller en formel utskriven i någon rubrik, och en svarsrad.

## Kontroll

Alla svar är omräknade i skriptet med `assert`. Regelkontrollen och granska-uppgifter gav inga fynd för de nya
id:na. Fråga, ledtråd och facit är renderade och lästa för 2.1325, 2.1326, 2.1328, 2.1331, 2.1332, 2.1335,
2.1336, 2.1337 och 2.1339. Efter renderingen flyttades etiketten i 2.1326, och x-axeln i 2.1331 börjar nu vid 0,
så att y-axelns siffror inte krockar med kurvan.
