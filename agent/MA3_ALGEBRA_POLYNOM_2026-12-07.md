# Ma3c algebra med polynom: påfyllnad och språkgenomläsning 2026-12-07

Omgång 5 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 21 kort på nivå 1–2. De flesta var korta förenklingar med kolon (”Förenkla uttrycket:”),
och nivå 3 dominerades av mängdträningskorten 1.1004–1.1017.

## Jämförelse med NP och lärarens prov

NP Ma3c skriver ”Förenkla så långt som möjligt” och ”Utveckla och förenkla” följt direkt av uttrycket. Lärarens
prov blandar förenklingar med begreppsfrågor (gradtal, polynom eller inte), polynomvärden och areor i figurer.
Banken saknade begreppsfrågor, sammanhang och felsökning.

## Nya kort 1.1240–1.1271 (32)

`tillagd` ”ma3 algebra_polynom 2026-12-07”, byggskript `tools/bygg-ma3-algebra-polynom-2026-12-07.py`. Kurs 1b och 1c,
ingen miniräknare.

| Nivå | Förenkla, utveckla och räkna med potenser | Polynom i figurer och begrepp |
|---|---|---|
| 1 (12) | (3x² + 2x) − (x² − 5x), 3x(2x − 4), x-koefficienten i (x + 5)(x + 2), (x + 6)², (2x − 3)(2x + 3) | gradtal, konstantterm, vilket är inte ett polynom (flerval), p(3), rektangelns area (figur), taxiresan, gradtalet för en produkt |
| 2 (11) | x(x + 2) − (x − 1)(x + 1), Linas fel med (x + 4)² (flerval), p(x + 1), x²-koefficienten utan att utveckla allt, (x + 5)² − x(x + 10) = 25 | kvadrat med hål (figur), a ur p(2) = 6, lådans volym, omkrets (figur), gradtal och koefficient för (2x − 1)³, företagets vinst |
| 3 (5) | a ur (x + a)(x − 2), tre heltal i följd, p(x + 2) − p(x) | landet som växer (figur), b och c ur två nollställen |
| 4 (4) | k ur (x + k)² − (x − k)² = 24x | lådan ur plåten, p(3) ur p(1) och p(−1), x ur kvarvarande area (figur, pq-formeln) |

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_algebra_polynom_2026-12-07.py`, 12 kort, bara uppgiftstexten: kolon bort efter
”Förenkla”, ”Utveckla och förenkla” och ”Förenkla så långt som möjligt” (1.16, 1.101, 1.104, 1.107, 1.110, 1.439,
1.443, 1.444, 1.446), ”ges av” → ”gäller att” (1.860) och nya formuleringar för de nästan likadana 1.555 och 1.556.

## Kontroll

- `tools/ma3-algebra-polynom-2026-12-07.test.js` räknar om alla svar och jämför uttrycken numeriskt i sex punkter.
  Kunskapsgymmets test rättar talsvar, polynom i annan termordning, de ordnade svaren och flervalen.
- Regelkontrollen gav inga fynd. Facitrubrikerna gjordes specifika efter `facit-rubriker`-testet (”Förenkla” i
  1.1250) och en genomgång av alla allmänna rubriker.
- Renderade och lästa: alla figurkort (1.1245, 1.1253, 1.1258, 1.1264, 1.1271) och flervalet 1.1242. Rätt alternativ
  står inte först i flervalen.
