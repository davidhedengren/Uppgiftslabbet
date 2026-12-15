# Kvalitetsrapporten i Kunskapsgymmet, 2026-12-15

Användaren klistrade in adminfunktionens kvalitetsrapport (`kvKor` i Kunskapsgymmets `index.html`). Rapporten hade
375 fynd i fyra kontroller. Efter åtgärderna ger samma granskning **0 fynd i alla kurser**. Två figurer, Fy2 5.464 och
Ma3c 4.658, syns bara när texten mäts med reservtypsnitt utan IBM Plex Mono och fanns inte i användarens rapport.

Granskningen kördes headless med Kunskapsgymmets egna funktioner (`kvRaknare`, `kvFacit`, `kvFigur`) före och efter.

## 1. Miniräknare i fysik: 218 kort

Alla 188 Fy1-kort och 30 Fy2-kort i rapporten var mina mängdträningskort från 2026-12-04, där modulerna satte
`raknare=False`. Det bryter mot beslutet 2026-10-09 att miniräknare alltid är tillåten i fysik.

- `tools/bygg-mangdtraning-2026-12-04.py` sätter nu alltid `miniräknare: true` för `uppgifter.js` och `uppgifter2.js`.
- I banken ändrades bara fältet `miniräknare` i de 218 korten (`tools/kvalitetsrapport-2026-12-15.py`).
- Alla 63 Fy1-moduler och alla Fy2- och Ma5-moduler bygger fortfarande exakt samma kort som banken.

## 2. ”Facit godkänns inte”: 145 falsklarm och 7 verkliga fel

**Flervalskort (145 fynd).** Fynden av typen ”del a (utan LaTeX): … godkänns inte” gällde flervalskort. De rättas av
`kollaAlt` på alternativens `ratt`-flagga: eleven klickar och skriver inget.

- `kvFacit` skrev ändå in `rättSvar` utan LaTeX som ett textsvar.
- De nya korten har `svarFormat: "text"`, och då misslyckades jämförelsen. De äldre har inget format och slank igenom.
- Ändrat i Kunskapsgymmets `kvFacit`: för flervalskort kontrolleras bara att minst ett alternativ är markerat som rätt.
- En jämförelse mellan `rättSvar` och det rätta alternativet provades också. Den gav nya falsklarm, eftersom äldre kort
  har en bokstav eller en kortform i `rättSvar`, som inte används i rättningen. Den togs därför bort.

**Fy2 3.638.** Facit är 11,3°, men 11 och 11° underkändes.

- Formatet `grader` rättar med `tolerans` (0,01) och bortser från `svarVardesiffror`.
- Kortet har nu formatet `numeriskt`, som övriga fysikkort med enhet. Modulen använder `Num` i stället för `Grad`.
- Provat i Kunskapsgymmets rättning: 10, 11, 11°, 11,3 och 11,31 godtas. 12 och 11,8 underkänns.

**Enheter med flera ord (6 kort).** Ett svar med enheten utskriven underkändes, eftersom enhetsjämförelsen inte läser
”kr per år”, ”tusen kronor” eller ”mg/l per timme”.

| Kort | Gammal `svarEnhet` | Ny | Godtas nu (provat) |
|---|---|---|---|
| Ma3c 2.1424, 2.1440, 2.1680 | kr per år | kr/år | 5770, 5770 kr/år, 5770 kr per år, 5770 kronor per år |
| Ma3c 1.1262 | tusen kronor | tkr | 100, 100 tkr, 100 tusen kronor, 100 000 kr |
| Ma5 3.374, 4.693 | mg/l per timme | mg/(l·h) | 1,2, 1,2 mg/l per timme, 1,2 mg/l/h, 1,2 mg/(l·h) |

Ma5-korten kommer från mängdmodulerna, som också är ändrade. Ma3c-korten kommer från engångsskript i en annan session
och ändrades bara i banken.

## 3. Miniräknare i matematik: 34 uppgifter, alla rätt bedömda

Alla 34 har `miniräknare: false` med rätta, och ingen uppgift ändrades. De är förda in i Kunskapsgymmets
`KV_RAKNARE_GRANSKADE`. Skälen:

- **Räknaren skulle ta bort det som prövas:**
  - logaritmer ur en tabell eller ur lg 2 och lg 3 (Ma2 2.1314, 2.1315 och 2.1706);
  - ln 8 ur ln 2 ”utan ln-knappen” (Ma3c 2.1515);
  - avläsning i en graf (Ma3c 2.1479 och 2.1506);
  - konjugatregeln som räknesätt (Ma2 1.1289);
  - tan-tabellen (Ma4 2.820);
  - tangentens närmevärde (Ma5 3.120).
- **Talen är exakta och enkla:**
  - gränsvärden (Ma3c 1.1507–1.1527);
  - derivatavärden som 1/12 och −1/16, och konstanter som k = 1/4;
  - 1/6 av staketet;
  - 90° − 22,6° (Ma4 2.771);
  - 10⁻² som decimaltal och kvadratkompletteringen 2,5.
- **Ingen beräkning:**
  - knappval i GeoGebra (Ma2 4.2209) och tolkning (Ma2 4.2249, Ma3c 2.1307);
  - avläst tangent (Ma3c 2.1832, 2.1833 och 2.1843);
  - avrundningsintervall (Ma1 2.656);
  - den andra lösningen till sin x = −0,8 (Ma3c 4.679).

## 4. Figurer: 8 figurer med etiketter som en linje går igenom

| Kort | Etiketter |
|---|---|
| Fy2 2.643 | ”12 m” på pendeltråden |
| Ma3c 3.1032 | ”x = 2” på tangenten |
| Ma3c 4.621, Ma4 1.725 | gradtalen på x-axeln, där kurvan korsar axeln |
| Ma4 4.656 | ”gräs” på y-axeln |
| Ma4 4.675, 4.677, 4.697 | axeltalen på cirklarna i det komplexa talplanet |

- Alla fick samma vita kant som 2026-11-27 (`stroke="#fff"`, `paint-order="stroke"`). Linjen bryts bakom texten, och
  ingenting flyttas.
- De sju mängdfigurerna har kanten också i sina moduler: `figurer.kant()` lindar in figurfunktionen.
- Figurerna är renderade i Kunskapsgymmets sida och granskade före och efter.

## Kontroller

- Kunskapsgymmets granskning headless:
  - före: Fy1 189, Fy2 33, Ma1 1, Ma2 67, Ma3c 101, Ma4 18, Ma5 4;
  - efter: 0 i alla kurser utom de två typsnittsberoende figurerna ovan.
- JSON giltig, `node --check` och `git diff --check` på alla ändrade banker.
- Regressionstester:
  - `tools/kvalitetsrapport-2026-12-15.test.js`;
  - i Kunskapsgymmet `tools/kvalitet-2026-12-15.test.js` och `tools/kvalitet-facit-2026-11-27.test.js`.
