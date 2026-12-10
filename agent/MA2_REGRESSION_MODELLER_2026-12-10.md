# Ma2 regressionsanalys med olika modeller: påfyllnad 2026-12-10 (omgång 37)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `regressionsanalys_olika_modeller` (Ma2 kapitel 2, `kurs` 2b
och 2c) hade 55 kort. Omgången lägger till 32 nya kort, 2.1934–2.1965, med `tillagd` ”ma2 regression modeller
2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 87 kort.

| Delmoment | Nya kort |
|---|---|
| Välja regressionsmodell | 13 |
| Jämföra modeller och modellkvalitet | 19 |

## Innehåll

- **Nivå 1:** modelltyp som passar exakt ur en tabell (lika differenser, lika kvoter), modelltyp ur ett punktdiagram
  (avsvalnande kaffe, vinst som vänder), en kubs volym som potensmodell, värden och tolkning av givna modeller
  (laddkostnad, procentökning, minskning per dag, häger, solrosens tillväxt), förklaringsgraden \(R^2=1\) och hur mycket
  ett mätvärde avviker från modellen.
- **Nivå 2:** linjär, exponentiell och potensregression i GeoGebra (uppvärmning, avsvalnande soppa, klot på ramp,
  glassförsäljning), andra differenser i en turnering, räntan ur ett saldo, när en regntunna är tom, bilens värde,
  linjär mot exponentiell modell med \(R^2\) och rimligt intervall för en modell.
- **Nivå 3:** när en app når 50 000 användare (exponentiell regression och grafisk lösning), två modeller som liknar
  varandra inom mätningarna men skiljer sig långt utanför, en potensmodell genom två punkter, bästa pris ur en
  andragradsregression och fördubblingstid.
- **Nivå 4:** bakterieodling (välj modellen med högst \(R^2\) och gör en prognos), en exponentialmodell genom två
  punkter och när en linjär och en exponentiell modell ger samma värde igen.
- **Nivå 5:** Keplers tredje lag med potensregression och Saturnus omloppstid, och en kastbana bestämd ur tre punkter
  med största höjd och landningsplats (pq-formeln).

## GeoGebra

Elva kort har `geogebra: true` (och därmed miniräknare). Sju av dem har facit med skärmbilder från GeoGebra Classic,
tagna med `tools/geogebra-regression-bilder.js` och specen `tools/ma2-regression-modeller-2026-12-10-geogebra.json`
(skrivs av byggskriptet med `--geogebra`): kalkylbladet med data, analysfönstret och ett förstorat utsnitt med modell
och ekvation. Bilderna ligger i `bilder/geogebra-reg-*.png` (21 filer) och kopieras till Kunskapsgymmet. Ekvationerna i
facit är jämförda med bilderna, och testet kontrollerar att texten stämmer.

- GeoGebras potensmodell heter **Potensfunktion a•x^b** i listan. Facit förklarar att GeoGebras a är \(C\) och b är
  exponenten \(a\) i \(y=C\cdot x^a\).
- Andragradsmodellen (Polynom, grad 2) har en lång ekvation: ringen görs bredare (`ekvBredd`) så att etiketten inte
  täcker slutet.
- Kalkylbladet visar bara två decimaler (Keplerdata); facit säger att GeoGebra räknar med alla decimaler.
- Egen kontroll: linjär regression, exponentiell och potensregression via logaritmerade värden och andragradsregression
  med normalekvationerna ger samma koefficienter som GeoGebra.

## Regler

- Ordet interpolation/extrapolation används inte; ”inom mätningarna” och ”långt utanför mätningarna” i stället.
  Ingen residual: 2.1945 frågar hur mycket längre mätvärdet var än modellens värde.
- Rätt flervalsalternativ står aldrig först, och varje fel alternativ har en kommentar.
- Facit följer FACITMALL med en svarsrad som stämmer med `rättSvar`. Avrundade regressionssvar har en tolerans som
  godtar GeoGebras värde och korrekt avrundade svar.
- ”I tabellen visas” och ”I punktdiagrammet visas” enligt stilguiden. Inga ord från listan över förbjudna ord (även
  ”markera” är borta ur GeoGebra-stegen).

## Granskning

- Alla 32 kort lästa i textform (fråga, alternativ med kommentarer, ledtråd och facit). Figurkorten 2.1940 och 2.1941
  och GeoGebra-kortet 2.1959 renderade och kontrollerade, även bilderna.
- Rättat efter genomläsning: svarsraderna i 2.1949, 2.1956, 2.1959 och 2.1960 stämmer nu med `rättSvar`, dubbel
  ”i listan” för Polynom, ”Punktdiagrammet visar” → ”I punktdiagrammet visas”.
- `node tools/granska-uppgifter.js`: inga fynd för 2.1934–2.1965.
- `node tools/granska-svg.js` (körd ensam): för 2.1940 och 2.1941 bara EDGE_CLIPPING på bakgrunden och axeltitlarna
  ”°C”, ”vinst” och ”kr” som låg på den yttersta rutnätslinjen. Axlarna är förlängda förbi sista rutlinjen, och
  figurerna är renderade igen.
- Tester: `tools/ma2-regression-modeller-2026-12-10.test.js` (räknar om varje svar, kontrollerar bilder och
  GeoGebra-ekvationer) och Kunskapsgymmets `tools/ma2-regression-modeller-2026-12-10.test.js` (appens rättning med och
  utan enhet, avrundade svar, ordnade svar och flerval). Äldre tester `ma2-omgang-6`, `ma2-geogebra-regression-2026-11-05`,
  `ma2-tabeller-diagram` och `ma2-grafisk-losning` går igenom.

## Filer

- `tools/bygg-ma2-regression-modeller-2026-12-10.py` (`--skriv`, `--geogebra`)
- `tools/ma2-regression-modeller-2026-12-10-geogebra.json`
- `tools/ma2-regression-modeller-2026-12-10.test.js`
- `bilder/geogebra-reg-*.png`
