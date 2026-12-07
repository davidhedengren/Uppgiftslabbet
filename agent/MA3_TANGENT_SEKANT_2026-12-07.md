# Ma3c tangent och sekant: påfyllnad och språkgenomläsning 2026-12-07

Omgång 4 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 21 kort på nivå 1–2 och åtta nästan likadana ändringskvotskort på nivå 3
(1.1070–1.1077, mängdträning som står kvar med flit).

## Jämförelse med NP och lärarens prov

NP Ma3c prövar sekant och tangent med grafer (”Figuren visar grafen till f och tangenten i punkten …”),
förändringshastighet i sammanhang med tabell eller graf och ändringskvoter som förenklas. Lärarens prov har samma
typer med korta frågor. Banken saknade tabeller, sammanhang och flerval om vad en sekant och en tangent är.

## Nya kort 1.1208–1.1239 (32)

`tillagd` ”ma3 tangent_sekant 2026-12-07”, byggskript `tools/bygg-ma3-tangent-sekant-2026-12-07.py`. Kurs 1b och 1c.
Ingen deriveringsregel används; tangentens lutning läses av i grafen eller bestäms som gränsvärde.

| Nivå | Läsa av sekanter och tangenter i grafer | Sekant, tangent och gränsvärde |
|---|---|---|
| 1 (12) | sekant ur graf, solrosens tillväxt (tabell), vilken linje är en sekant (flerval, figur), tangent ur graf, Moas cykeltur (graf), tangent i högsta punkten, tangentens tecken (flerval, figur), vattentanken (tabell) | sekant för x², sekant genom två punkter, sekant för en rät linje, sekant för 2^x |
| 2 (11) | tangent ur graf (två), vilken sekant lutar mest (flerval, figur), befolkningen (tabell), snabbast temperaturökning (flerval, tabell) | horisontell sekant, sekanten mellan 3 och 3,1, bollens medelhastighet 0, a ur sekantens lutning, förenkla till 2 + h, sekant för √x |
| 3 (5) | tangenten genom (0, −1), bilens hastighet med symmetrisk sekant (tabell) | stenen från bron, h för horisontell sekant, flerval om sekant med lutningen 0 |
| 4 (4) | – | sekant parallell med tangent för alla p, a och tangentens lutning ur 6 + 3h, vattentornet, h med pq-formeln |

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_tangent_sekant_2026-12-07.py`, 6 kort, bara uppgiftstexten: ”samt två linjer”
(1.04), ”bildas en sekant” (1.14 med delkort), ”betraktas punkterna” (1.261), ”beräknas lutningen” (1.569),
”som är derivatans värde i P” (1.827) och ”Bestäm a exakt eller med tre decimaler” (1.579, instruktionen flyttad
till `kgInstruktion`). De övriga korten följde redan stilen.

## Kontroll

- `tools/ma3-tangent-sekant-2026-12-07.test.js` räknar om alla svar självständigt (sekanter, numeriska tangenter
  och gränsvärden). Kunskapsgymmets test rättar svar med och utan enhet, uttrycket 2 + h i olika ordning, de ordnade
  svaren och flervalen. Rättningen godtar 6 som avrundat 6,1 i 1.1222, enligt regeln om fri avrundning.
- 1.1230 hade först svaret 0,2, samma som nivå 3-kortet 1.983, och ändrades till sekanten mellan x = 1 och x = 9.
- Regelkontrollen gav inga fynd. Renderade och lästa: alla figur- och tabellkort samt facit för 1.1236 och 1.1239.
  Efter renderingen fick 1.1208 rätt sekant, 1.1210 en tangent som verkligen rör toppen och en linje C som inte
  möter kurvan, 1.1213 axelnamnen t och s, 1.1216 en punkt P som inte ligger på x-axeln och 1.1223 en flyttad
  etikett. Rätt alternativ står inte först i flervalen.
