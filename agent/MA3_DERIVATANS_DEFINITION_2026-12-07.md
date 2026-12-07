# Ma3c derivatans definition: påfyllnad och språkgenomläsning 2026-12-07

Omgång 7 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 22 kort på nivå 1–2. Många var nästan likadana (”Använd derivatans definition för att
bestämma f′(a) när …”), och det fanns få sammanhang, tabeller och resonemang om närmevärden.

## Jämförelse med NP och lärarens prov

NP Ma3c skriver ”Bestäm f′(3) med hjälp av derivatans definition”. Den frågar också efter en differenskvot mellan
två x-värden (”Endast svar krävs”), efter ett närmevärde med central differenskvot och efter om ett närmevärde är
större än det exakta värdet (”Motivera”). Lärarens prov har ”Bestäm … med hjälp av derivatans definition” och
”Visa med derivatans definition att …”. Banken saknade centrala differenskvoter ur mätvärden, tolkning av gränsvärden
i sammanhang och jämförelser mellan närmevärde och derivata.

## Nya kort 2.1346–2.1377 (32)

`tillagd` ”ma3 derivatans_definition 2026-12-07”, byggskript `tools/bygg-ma3-derivatans-definition-2026-12-07.py`.
Kurs 1b och 1c. Miniräknare bara där decimaltal kvadreras eller kuberas (2.1347, 2.1363, 2.1372, 2.1377).

| Nivå | Derivatans definition | Tolka differenskvoter och gränsvärden |
|---|---|---|
| 1 (12) | f′(1) för 4 − 2x, f(2 + h) för x², f′(0) för x² + 4, ugnens T′(5), f(3 + h) − f(3) (flerval) | differenskvot ur graf (figur), differenskvot ur två värden, gränsvärdet i figuren (flerval, figur), lim (6 + 3h), bästa h (flerval), bakterierna (flerval), ugnen med central differenskvot (tabell) |
| 2 (11) | f′(3) för x² − 4x, f′(−1) för 3x², ballongen, f′(2) för 5 − x², stolarnas kostnad | Linneas fel (flerval), central differenskvot för x², förenkla differenskvoten, f′(2) ur 12 + 6h + h², gränsvärdet som tangentens lutning (figur), a ur 2a + h = 10 |
| 3 (5) | f′(x) för x² − 6x, f′(2) för x³ − x, cirkelns area A′(3) = 6π | större eller mindre än f′(1) (flerval, figur i facit), k ur kx² |
| 4 (4) | f′(1) för 2/x, f′(x) för x³, b ur tangentens lutning | central differenskvot mot f′(1) för x³ |

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_derivatans_definition_2026-12-07.py`, 21 kort, bara uppgiftstexten:
- ”Använd derivatans definition för att bestämma f′(a) när f(x) = …” blir ”Bestäm f′(a) med hjälp av derivatans
  definition om f(x) = …” (2.801–2.804, 2.806, 2.807, 2.1279), och ”Använd derivatans definition och bestäm …” blir
  ”Bestäm … med hjälp av derivatans definition” (2.808, 2.1292, 2.1293, 2.1296).
- ”vi”-formuleringar bort (2.1144, 2.1147), kolon mitt i frågan bort (2.1126), `\prime` blir ′ (2.1146–2.1148).
- ”approximera” blir ”uppskatta” och ”närmevärde” (2.25, 2.73). Svarsinstruktionen ”Svara med f, a och h” är borta ur
  uppgiftstexten i 2.25 men står kvar i delkorten.
- ”Eleven skriver” efter ett namn (2.1299), ”Med derivatans definition får en elev” (2.1129) och ”Bestäm
  gränsvärdets värde” (2.809) är omskrivna.

## Kontroll

- `tools/ma3-derivatans-definition-2026-12-07.test.js` räknar om alla svar självständigt. Derivatorna kontrolleras
  numeriskt med en central differenskvot med h = 10⁻⁶, och uttrycken jämförs i sex punkter. Testet kontrollerar
  också att ingen ny text har ”exakt” (det stänger av den fria avrundningen i Kunskapsgymmet) och att inget kort har
  samma svar som nivå 3-korten 2.1279 och 2.1280. Kunskapsgymmets test rättar talsvar, uttryck i h och x i annan
  ordning (h² + 4h + 4, −6 + 2x) och 6π, 6pi och 18,85 för cirkelns area.
- Regelkontrollen gav inga fynd. Rubriker utan formel gicks igenom: ”Rimlighet i grafen”, ”Funktionsvärdena” och
  ”Sätt in värdena från tabellen” ersattes.
- Renderade och lästa: alla figurkort (2.1346, 2.1348, 2.1367 och facitfiguren i 2.1369), alla flerval och alla kort
  på nivå 3–4 med facit och ledtrådar. I 2.1367 krockade ”y = f(x)” med axelsiffran 2, och i 2.1369 klipptes ordet
  ”tangent” vid kanten. Båda är flyttade. Rätt alternativ står inte först i flervalen.
