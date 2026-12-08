# Ma3c/Ma3b räkna med rationella uttryck – påfyllnad och språk (2026-12-08)

Omgång 13 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `rakna_rationella` (kap 1, kurs 1b och 1c) hade 47 kort: 9 på nivå 1, 16 på nivå 2, 17 på nivå 3 och 3 på
nivå 4. Nivå 3 bestod mest av mängdträningskort (1.1092–1.1099) med samma tre delar. Efter omgången har området
79 kort (21 / 27 / 22 / 7, och två på nivå 5).

## Nya kort 1.1336–1.1367 (32 st)

Byggskript: `tools/bygg-ma3-rakna-rationella-2026-12-08.py` (tillagd `ma3 rakna_rationella 2026-12-08`).
Alla kort är utan miniräknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | 3/x · x²/6, värde efter förenkling, 3/x + 5/x, x/3 − x/6, minsta gemensamma nämnare (flerval), x/2 ÷ x/6, division som multiplikation (flerval), 6/x ÷ 3, restid 240/v, triangelns area med figur, 2 + 1/x, (x + 2)/4 · 8 |
| 2 | 11 | multiplikation med konjugatregeln (två kort), lika nämnare som ger 1 och 1/(x + 2), 2/x + 1/(x − 3), division med x² − 16, dubbelbråk, Elins fel (flerval), rektangelns höjd med figur, Anna och Bo målar staket, 4x³/(x + 1) ÷ 2x/(x + 1)² |
| 3 | 5 | hur mycket kortare restiden blir, (x + 1)/(x² − x) − 1/(x − 1), division med pq-faktorisering, parallellkopplade resistorer, a och b i en uppdelning i delbråk |
| 4 | 4 | (1/x − 1/2)/(x − 2), linsformeln med b som uttryck i a, division med fyra faktoriseringar, positivt a ur en identitet |

Familjer: Räkna med rationella uttryck 12, Multiplicera rationella uttryck 5, Dividera rationella uttryck 8,
Rationella uttryck i tillämpningar och grafer 7. Två kort har figur (triangel och rektangel).

Förenklade svar har `svarstyp` uttryck och `svarFormat` förkortat_uttryck, så att Kunskapsgymmet kräver ett
förkortat svar och inte godtar själva uppgiften avskriven. 1.1359 har `kgInstruktion` ”Skriv svaret som ett enda
förkortat bråk.”.

## Språk i äldre kort (5 st)

Skript: `tools/sprak/omskr/ma3c_rakna_rationella_2026-12-08.py`. Svaren är oförändrade.

- 1.204 och 1.885: ”Bestäm alla reella x-värden för vilka …” och ”För vilka värden på x saknar uttrycket ett värde?” →
  ”Uttrycket är […] Ange för vilka x uttrycket inte är definierat.” (lärarens formulering, felrapport Ma3 1.28).
  ”Motivera att inga värden saknas” → ”Motivera att du har fått med alla värden”.
- 1.854: ”Ett rep är … Det delas” → ”Ett rep som är … delas”, och ”(x > 1)” blir en bisats. Meningen ”Delningen går jämnt
  upp, utan någon rest” står kvar, eftersom den är ett tidigare beslut (FELMONSTER #1.854, `ma3-rationella-2026-10-24.test.js`).
- 1.921: ”Inga pauser görs” → ”Cyklisten stannar inte på vägen”.
- 1.922: ”Svara med ett uttryck i kr” flyttat till `kgInstruktion`, och ”Antalet n är ett positivt heltal” borttaget.

Kvar att notera: 1.18 och 1.135 har samma uttryck (nivå 3 och 4), och 1.48 och 1.117 likaså. De har inte ändrats,
eftersom facit och nivå då måste göras om. Det tas upp med läraren vid tillfälle.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd; `facit-rubriker` och `ma3-niva3-tunna` gröna;
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för figurerna, flervalen, nivå 3–4 och 1.885. Efter genomläsningen fick
  1.1362 beteckningarna R₁ och R₂ i texten, och en lång facitrubrik i 1.1366 kortades.
- Tester: `tools/ma3-rakna-rationella-2026-12-08.test.js` (jämför alla förenklingar numeriskt med det ursprungliga
  uttrycket och räknar om talsvaren) och Kunskapsgymmets `tools/ma3-rakna-rationella-2026-12-08.test.js` (format för
  förkortade svar, eftersom nerdamer bara finns i webbläsaren; rättning av tal och av a och b; flerval).
