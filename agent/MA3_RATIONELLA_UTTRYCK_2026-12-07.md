# Ma3c rationella uttryck: påfyllnad och språkgenomläsning 2026-12-07

Omgång 6 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området var tunt på nivå 1–2. De flesta äldre korten var definitionsmängdsfrågor med uttrycket skrivet
på en rad, till exempel \((x+1)/(x-4)\), och ”x-värden” i frågan.

## Jämförelse med NP och lärarens prov

NP Ma3c och lärarens prov ställer frågan om definitionsmängden kort, med uttrycket som bråk för sig, och blandar in
enkla tillämpningar (medelkostnad, halt, tid för arbete, linsformeln). Frågan om definitionsmängden skrivs som i
felrapport Ma3 1.28: ”Ange för vilka \(x\) uttrycket inte är definierat.” i ett eget stycke efter uttrycket.

## Nya kort 1.1272–1.1303 (32)

`tillagd` ”ma3 rationella_uttryck 2026-12-07”, byggskript `tools/bygg-ma3-rationella-uttryck-2026-12-07.py`. Kurs 1b
och 1c, ingen miniräknare. 16 kort i varje delmoment.

| Nivå | Definitionsmängd för rationella uttryck | Räkna med rationella uttryck |
|---|---|---|
| 1 (12) | (2x + 5)/(x + 4), 5/(2x − 6), x(x − 7) i nämnaren, grafen till 2/(x − 1) (figur), definierat för alla x (flerval), varför inte x = 2 (flerval), 7/(x + 2,5) | R(3), när är uttrycket noll, pizzorna, R(−2), pumparna |
| 2 (11) | x² + 3x i nämnaren, Omars påstående (flerval), a ur x = 4, x² + 2x − 8, antal värden för x³ − 4x, inte definierat för x = −2 (flerval) | R(x) = 3, medelkostnaden, läkemedelshalten, parallellkopplade resistorer, R(1) med två bråk |
| 3 (5) | b så att nämnaren har exakt ett nollställe, (x² − 9)/(x − 3) och x + 3 | salthalten, (x − 1)/(x + 1) = x − 1, linsformeln |
| 4 (4) | k och x när nämnaren har exakt ett nollställe | a och b ur f(0) och f(4), två rör fyller en bassäng, Ellas cykeltur (pq-formeln) |

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_rationella_uttryck_2026-12-07.py`, 8 kort, bara uppgiftstexten: 1.424–1.428 får
uttrycket som bråk i ett eget stycke (”Uttrycket är …”). Summafrågan blir ”Bestäm de värden på \(x\) för vilka
uttrycket inte är definierat. Vad blir summan av värdena?”. 1.257 (”Undersök … när parametern varierar” blir två
raka frågor), 1.491 (”reella x-värden” blir ”värden på \(x\). Vilka är de?”) och 1.913 (”odefinierat” blir ”inte
definierat”) har fått enklare formuleringar.

## Kontroll

- `tools/ma3-rationella-uttryck-2026-12-07.test.js` räknar om alla svar självständigt (nollställen söks bland
  heltalen, ekvationerna prövas). Testet kontrollerar också att frågan om definitionsmängden står i ett eget stycke
  och att inga vaga rubriker finns. Kunskapsgymmets test rättar talsvar med och utan enhet, bråk (3/4, 3/2), mängder,
  ordnade svar och flerval. ”2” godtas för 1,5 i 1.1294 som korrekt avrundning.
- Regelkontrollen gav inga fynd. Facitrubrikerna gjordes specifika efter `facit-rubriker`-testet (”Lös ekvationen”
  i 1.1276, 1.1285 och 1.1296). Därefter gicks alla rubriker utan formel igenom: ”Tolkning”, ”Kontroll”,
  ”Rimlighet”, ”Med bråk”, ”Invertera” och ”Nollstället” ersattes. ”lodrät” i figurens beskrivning togs bort.
- 1.1277 skrevs om: tidigare stod ”Fyra kompisar” i inledningen och sedan \(x\) personer.
- Renderade och lästa: figurkortet 1.1280, alla flerval (1.1274, 1.1281, 1.1286, 1.1292) och alla kort på nivå 3–4
  (1.1295–1.1303) med facit och ledtrådar. Rätt alternativ står inte först i flervalen.
