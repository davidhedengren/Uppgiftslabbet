# Ma2 korrelationskoefficient: påfyllnad 2026-12-10 (omgång 42)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `korrelation_koefficient` (Ma2 kapitel 4, `kurs` 2b och 2c)
hade 59 kort. Omgången lägger till 32 nya kort, 4.2262–4.2293, med `tillagd` ”ma2 korrelation 2026-12-10”:
nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 91 kort.

| Delmoment | Nya kort |
|---|---|
| Uppskatta r från diagram | 11 |
| Tolka och jämföra korrelationskoefficienter | 11 |
| Korrelation i mätdata med digitala verktyg | 10 |

Byggskript: `tools/bygg-ma2-korrelation-2026-12-10.py`. GeoGebra-hjälpen (`gg`, `lin`, `alt4`) hämtas från
`bygg-ma2-regression-modeller-2026-12-10.py`. Test: `tools/ma2-korrelation-2026-12-10.test.js` i båda repona.

## Innehåll

- **Nivå 1:** uppskatta r ur punktdiagram (solrosor och gödsel, födelsedag och glosprov, datorspel och lästa sidor,
  gitarr, simhall), r = 1 för äpplen till fast kilopris, svagaste sambandet, vilket par som har positiv korrelation,
  starkast samband i två diagram (negativt mot svagt positivt), vad r = 0,87 betyder, vilket av tre diagram som passar
  r ≈ −0,6 och r för kanelbullarnas pris i GeoGebra.
- **Nivå 2:** byta plats på axlarna, brandmän och skador (bakomliggande orsak), r i GeoGebra för kalas, längd hos
  pappor och söner och lästa böcker, ”negativt betyder svagt” (missuppfattning), samma data med olika skala, r är inte
  lutningen, ordna tre r efter styrka och bollens bana (tydligt samband som inte är linjärt).
- **Nivå 3:** felavläst värde i en fjäder (r med och utan), bakterier (högt r men böjt mönster), två diagram med samma r
  där bara det ena är linjärt, ålder och längd inom en årskurs och två varor mot samma temperatur.
- **Nivå 4:** två grupper som var för sig har negativ korrelation men tillsammans positiv, punkter på en linje med r = 1
  (bestäm a och b) och växthusets temperatur (r för hela dagen och för förmiddagen).
- **Nivå 5:** femte punkten (5, p) som ger r = 1 respektive r = 0, och vilken mätning som ska tas bort för att r ska
  bli så nära 1 som möjligt.

## Figurer och GeoGebra

- Elva kort har punktdiagram (SVG), varav fyra har två eller tre diagram bredvid varandra (A, B, C).
- Fem kort har GeoGebra-skärmbilder (`bilder/geogebra-kk-*.png`, 20 bilder): kalkylblad, Tvåvariabels
  regressionsanalys, modellen Linjär och statistiktabellen med raden r. De togs med
  `node tools/geogebra-regression-bilder.js tools/ma2-korrelation-2026-12-10-geogebra.json bilder`, och GeoGebras
  r (−0,9923, 0,9677, 0,9155, 0,4202, 0,7014) stämmer med facit. Facit skriver r med fyra decimaler som GeoGebra.
  Rättningen godtar r med tre eller fyra decimaler (tolerans 0,005).
- Fem kort till är GeoGebra-kort med instruktionerna i text (två analyser i samma kort eller prövning av värden).

## Regler

- Inga ord från listan över förbjudna ord, inga formler för r och inget om residualer. Rätt flervalsalternativ står
  aldrig först, och varje fel alternativ har en kommentar.
- Facit följer FACITMALL. Varje facit har en rubrik med en formel eller regel, till exempel
  \(-1\le r\le1\), och svarsraden stämmer med `rättSvar`. Ingen `kgInstruktion`.
- Miniräknare och GeoGebra bara på de tio kort där r räknas fram ur data.
- Inga svar upprepar ett annat kort i området.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, skärmbilder, alternativ med kommentarer, ledtråd och facit).
- Rättat efter genomläsningen: r skrivs med fyra decimaler, som i GeoGebras statistiktabell, och en klumpig jämförelse
  i 4.2288 är omskriven.
- Validatorn (`node tools/granska-uppgifter.js`): inga anmärkningar för 4.2262–4.2293.
- granska-svg: inga verkliga fynd, bara rutnätsträffar (bredd 0) och EDGE_CLIPPING på bakgrunden.
- Tester: Uppgiftslabbet 5/5, Kunskapsgymmet 4/4.
