# Ma2 linjär regression: påfyllnad 2026-12-10 (omgång 40)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `linjar_regression` (Ma2 kapitel 4, `kurs` 2b och 2c) hade
57 kort. Omgången lägger till 32 nya kort, 4.2230–4.2261, med `tillagd` ”ma2 linjär regression 2026-12-10”: nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 89 kort.

| Delmoment | Nya kort |
|---|---|
| Bestämma och använda regressionsmodellen | 14 |
| Tolka regressionsmodellen | 9 |
| Korrelation och avvikande värden | 9 |

Byggskript: `tools/bygg-ma2-linjar-regression-2026-12-10.py` (hjälpfunktionerna hämtas från omgång 37). Test:
`tools/ma2-linjar-regression-2026-12-10.test.js` i båda repona.

## Innehåll

- **Nivå 1:** modellvärden (varma drycker, följare), tolkning av k (valpens vikt) och m (vattennivån), avläsning på en
  regressionslinje i punktdiagram (provpoäng, batterinivå), vilken ekvation som hör till linjen (gurka), r ur ett
  punktdiagram (begagnade bilar), styrka och tecken på r, korrelation och orsak (skostorlek och läsning) och för vilket
  x en modell är mest pålitlig.
- **Nivå 2:** linjär regression i GeoGebra (istjocklek, syrsans gnissel), r i GeoGebra (läxtimmar), lösa y = värde
  (regntunna), två modeller som ger samma värde (bambu), vilket mätvärde som avviker, k och m genom två punkter,
  r = 0 trots ett tydligt samband som inte är linjärt, minsta antal sålda cyklar för en viss vinst och linjens ekvation
  ur ett punktdiagram (pool).
- **Nivå 3:** när en app passerar 40 000 användare (GeoGebra), när den ena tomatsorten är 3 cm längre, r med och utan
  ett avvikande mätvärde, när ett ljus brunnit ned (ekvationen ur figuren) och vilket år medellivslängden blir 85 år.
- **Nivå 4:** när två regressionslinjer (bensin- och elbilar) ger samma värde, hur mycket en prognos ändras när ett
  felskrivet värde rättas och att byta enhet i en modell (veckor till dagar).
- **Nivå 5:** vinstgräns ur en kostnadsregression (bageri) och temperaturen där en hemgjord termometerskala visar samma
  tal som Celsius (y = x).

## GeoGebra och figurer

Nio kort har `geogebra: true` (och därmed miniräknare). Fyra av dem (4.2242, 4.2243, 4.2244 och 4.2252) har facit med
skärmbilder från GeoGebra Classic, tagna med `tools/geogebra-regression-bilder.js` och specen
`tools/ma2-linjar-regression-2026-12-10-geogebra.json`. Bilderna ligger i `bilder/geogebra-lr-*.png` (13 filer) och
kopieras till Kunskapsgymmet. 4.2244 visar också statistiktabellen med raden r. Ekvationerna i facit är skrivna som
GeoGebra visar dem (fyra decimaler utan nollor sist) och jämförda med loggen från skärmbildsskriptet. GeoGebras r och
koefficienter stämmer med egen beräkning.

Sju kort har punktdiagram (SVG). Där en linje ska läsas av går den genom rutkryss långt ut, och punkterna sprids runt
linjen.

## Regler

- Inga ord från listan över förbjudna ord, ingen interpolation/extrapolation och ingen residual. Uttrycken ”inom
  mätningarna” och ”långt utanför mätningarna” används i stället.
- Rätt flervalsalternativ står aldrig först, och varje fel alternativ har en kommentar.
- Facit följer FACITMALL med minst en rubrik med formel och en svarsrad som stämmer med `rättSvar`. Ingen
  `kgInstruktion`.
- Inga svar upprepar ett annat kort i området (bygget och testet kontrollerar det).

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, alternativ med kommentarer, ledtråd, facit och GeoGebra-bilder).
- Rättat efter genomläsningen:
  - 4.2252 frågade först efter ett årtal. Det blev tvetydigt (9,6 år efter 2018), så kortet frågar nu efter antalet år.
  - 4.2258: talet 61 skrivs nu likadant i tabellen och i texten.
  - 4.2260: tusental skrivs med mellanslag.
  - Förbjudna ord (”alltså”, ”Avrunda”) är borta, och 4.2257 har fått en rubrik med formel.
- Svarskrockar inom området som bygget hittade är åtgärdade: 7,5 (tomat → 8,75), 39 (cyklar → 43) och 16 (ljus → 18).
- Validatorn: inga anmärkningar på de nya korten.
- granska-svg: ett verkligt fynd. I 4.2241 nådde batterilinjen axeltiteln h, och linjen ritas nu bara till x = 10.
  Övriga fynd gäller rutnätslinjer med bredd 0 och bakgrundsramen (EDGE_CLIPPING), som är ofarliga.
