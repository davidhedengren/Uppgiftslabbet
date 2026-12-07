# Ma3c polynomekvationer: påfyllnad och språkgenomläsning 2026-12-07

Omgång 2 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 18 kort på nivå 1–2 och nästan bara klonade ekvationskort på nivå 3.

## Jämförelse med NP och lärarens prov

NP Ma3c och lärarens prov ställer korta uppmaningar: ”Lös ekvationen”, ”Lös ekvationerna” med en lista, ”Bestäm
samtliga lösningar till ekvationen … Svara med minst tre decimaler.” (Del B, digitalt verktyg) och ”Endast
algebraisk lösning godtas”. Typiska ekvationer är faktoriserade, x³ + x² − 2x = 0 (prov 2016) och
tillämpningar som lådor och kuber. Banken hade i stället kolon efter ”Lös ekvationen”, ”ges av”, parameterspråk och
svarsinstruktioner i uppgiftstexten.

## Nya kort 1.1177–1.1207 (31)

`tillagd` ”ma3 polynomekvationer 2026-12-07”, byggskript `tools/bygg-ma3-polynomekvationer-2026-12-07.py`.

| Nivå | Lösa polynomekvationer | Parameter och antal lösningar |
|---|---|---|
| 1 (12) | faktoriserad ekvation, x²(x − 3) = 0, 2x³ = 54, lösningar ur graf, vilken ekvation har lösningarna (flerval), lösningar ur tabell, x⁴ = 16, kubens sida, x³ + 5x² = 0 | x² + 9 = 0, vilken parabel ger en lösning (flerval, figur), antal olika lösningar med dubbelrot |
| 2 (10) | (x − 1)(x² − 9) = 0, x³ + x² − 2x = 0 (lärarens prov), x³ = 4x², skärning x³ = 4x (figur), x³ − 3x + 1 = 0 med digitalt verktyg, (x² − 4)(x² − 1) = 0 | x³ − x = −1 ur graf, (x − a)(x − 2) = 0 med en lösning, antal lösningar till en tredjegradsekvation (flerval), x² − 4x + 5 = 0 |
| 3 (5) | x⁴ − 8x² − 9 = 0 (en negativ u förkastas), kuben som växer 37 cm³, lådan med kvadratisk botten | största heltal a för två lösningar, c för exakt två lösningar ur graf |
| 4 (4) | x³ − 2x² − 5x + 6 = 0 med ansats, substitution u = x² − 2x | a ur avståndet mellan lösningarna, a och b ur dubbelrot |

Metoder: nollproduktmetoden, bryta ut, konjugatregeln, pq-formeln, substitution och ansats med jämförda
koefficienter. Ingen polynomdivision. Bara 1.1196 har digitalt verktyg (`geogebra: true`), med ”Svara med tre
decimaler.” i `kgInstruktion`.

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_polynomekvationer_2026-12-07.py`, 16 kort, bara uppgiftstexten:
- kolon bort: ”Lös ekvationen:” (1.119, 1.122), ”Lös ekvationen algebraiskt:” (1.11), ”Lös genom gruppering:”
  (1.128) och ”Lös med substitutionen u = x²:” (1.131);
- ”ges av” → ”För … gäller att” (1.218, 1.910, 1.912);
- 1.248 ”Undersök funktionen … när parametern k varierar”, 1.527 ”beror på parametern a … för ett godtyckligt
  reellt a”, 1.541 ”heltalsnollställen”, 1.564 ”har en positiv lösning. Vilken?”;
- 1.911 ”Du får använda GeoGebra för ekvationen.” bort (GeoGebra-taggen räcker);
- svarsinstruktioner om decimaler i 1.244, 1.245 och 1.247 flyttade till `kgInstruktion`.
Mängdträningskorten 1.1038–1.1045 står kvar med flit.

## Kontroll

- Testet `tools/ma3-polynomekvationer-2026-12-07.test.js` löser alla ekvationer självständigt (teckenbyten på ett
  fint rutnät). Kunskapsgymmets test rättar enkla svar med och utan enhet, lösningsmängder i valfri ordning och de
  ordnade svaren.
- Regelkontrollen gav inga fynd efter att rubriken i 1.1195 fick en formel.
- Renderade och lästa: 1.1180, 1.1185, 1.1192, 1.1193 och 1.1203 (alla figurer). Efter renderingen fick 1.1180
  större y-axel (kurvan klipptes), etiketterna f, g och h i 1.1185 flyttades till rätt kurvor och 1.1192 fick en
  teckenförklaring i stället för etiketter på kurvorna.
