# Ma3c/Ma3b förkorta rationella uttryck – påfyllnad och språk (2026-12-08)

Omgång 14 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `forkorta_rationella` (kap 1, kurs 1b och 1c) hade 61 kort: 4 på nivå 1, 29 på nivå 2, 24 på nivå 3 och 4 på
nivå 4. Nivå 2 bestod mest av samma mall (”Förenkla uttrycket … Ange för vilka x uttrycket inte är definierat.”)
och nivå 3 av mängdträningskort. Efter omgången har området 93 kort (16 / 40 / 29 / 8).

## Nya kort 1.1368–1.1399 (32 st)

Byggskript: `tools/bygg-ma3-forkorta-rationella-2026-12-08.py` (tillagd `ma3 forkorta_rationella 2026-12-08`).
Alla kort är utan miniräknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | 12x²/8x, (5x + 10)/5, x(x − 7)/4(x − 7), vilket uttryck kan förkortas (flerval), (x² + 3x)/x, villkor efter förenkling, vilket villkor som behövs (flerval), värde efter förkortning, (4x − 8)/(6x − 12), två villkor ur nämnaren, 2(x + 1)²/6(x + 1), Moas fel: term eller faktor (flerval) |
| 2 | 11 | konjugatregeln och utbrytning, pq-faktorisering, kvadreringsregeln, (6 − 2x)/(x − 3), x³ + 2x² över x² + 2x, förenkla och ange villkor, x där bara det ursprungliga uttrycket saknar värde, rektangelns höjd, (x² − 9)/(3 − x), a så att uttrycket kan förkortas, vilket uttryck som är lika (flerval) |
| 3 | 5 | förenkla och ange villkor med pq-formeln, x³ − 9x över en jämn kvadrat, ((x − 2)² − 1)/(x − 3), (x⁴ − 1)/(x² + 1), b och c ur förkortningen |
| 4 | 4 | (x³ − 8)/(x² − 4) med polynomdivision, två värden på a, ((x + 1)² − 4)/(x² + 4x + 3), hålet i R(x) och det förkortade uttryckets värde där |

Familjer: Förkorta rationella uttryck 22, Förenkla och ange definitionsvillkor 10.

Förkortade svar har `svarFormat` förkortat_uttryck. 1.1385 och 1.1391 har ett förkortat uttryck och villkoren i
samma struktur som 1.08 (`['förkortat_uttryck', ['numeriskt', 'numeriskt']]`, ordnad) och `kgInstruktion` om att alla
x-värden skrivs i det andra svarsfältet.

## Språk i äldre kort (8 st)

Skript: `tools/sprak/omskr/ma3c_forkorta_rationella_2026-12-08.py`. Svaren är oförändrade.

- 1.1086–1.1091: ”Vilka värden på x är inte tillåtna i uttrycket?” → ”Ange för vilka x uttrycket inte är definierat.”
  (lärarens formulering, felrapport Ma3 1.28). Ändringen gäller både huvudkortet och delkortet.
- 1.502: etiketterna ”a) Förenklat uttryck” och ”b) x-värde där uttrycket inte är definierat” blir hela frågor, och
  uppgiften börjar med ”Uttrycket är …”.
- 1.03: ”Det rationella uttrycket … är inte definierat för alla reella x” → ”Uttrycket är …”. Deluppgift a) frågar
  redan efter värdena.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd (tre korta ledtrådar byggdes ut);
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för flervalen, korten med villkor, nivå 3–4 och 1.502.
- Tester: `tools/ma3-forkorta-rationella-2026-12-08.test.js` (jämför alla förkortningar numeriskt med det
  ursprungliga uttrycket och räknar om villkor och talsvar) och Kunskapsgymmets
  `tools/ma3-forkorta-rationella-2026-12-08.test.js` (format och struktur för förkortade svar, eftersom nerdamer bara
  finns i webbläsaren; rättning av tal, ordnade delsvar och mängder; flerval).
