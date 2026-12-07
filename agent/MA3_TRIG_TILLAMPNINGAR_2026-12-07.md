# Ma3c trigonometriska tillämpningar: påfyllnad och språkgenomläsning 2026-12-07

Omgång 3 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 19 kort på nivå 1–2. Flera var nästan likadana: 4.23/4.108 (fartyget), 4.73/4.106
(bojen), 4.83/4.110 (tomten 42, 55, 63 m) och 4.82/4.404 (metodval).

## Jämförelse med NP och lärarens prov

NP Ma3c har korta tillämpningar med figur: ”I figuren visas en tomt som har sidlängderna … Beräkna tomtens area”
och ”Bestäm den spetsiga vinkeln v så att triangeln får arean 24,0 cm²”. Lärarens prov har samma stil med vardagliga
sammanhang. Banken hade i stället mätspråk (”observationspunkt”, ”objektet”, ”Ett föremål P observeras så att”),
”den mellanliggande vinkeln”, ”Konstruera situationen”, ”Välj själv lämplig triangelsats och redovisa mellanleden”,
”Dessutom gäller” och en avrundningsinstruktion i uppgiftstexten.

## Nya kort 4.635–4.666 (32)

`tillagd` ”ma3 trig_tillampningar 2026-12-07”, byggskript `tools/bygg-ma3-trig-tillampningar-2026-12-07.py`. Alla har
kurs `['1c']` (Ma3b saknar trigonometri) och miniräknare där trigonometriska värden behövs.

| Nivå | Avstånd och triangulering | Areor i tillämpningar | Välja metod |
|---|---|---|---|
| 1 (12) | klockans visare klockan två, karusellen, sjön med sinussatsen, takbjälkarna, fotbollsmålet | trädgårdslandet, tomten 30/45 m med 120°, seglet, sin v ur arean | tre sidor kända (figur), rätt areauttryck, sinussatsen (figur) |
| 2 (11) | vinkeln mot målet, orienteraren (svängvinkel → inre vinkel, figur), trädet över ån, mobilmasterna | NP-vinkeln för arean 24,0 cm², parallellogrammen, sexhörningen (figur), skylten, gaveln | vilka data räcker inte, Kims fel (cos i stället för sin) |
| 3 (5) | tornet med två höjdvinklar (figur), klockan halv fem | NP-tomten 100/70/85 m (figur), trubbig vinkel för arean 24,0 cm² | cosinussatsen två gånger för vinkeln B |
| 4 (4) | båten förbi fyren (närmaste avstånd), snöret 30 cm | fyrhörningen via diagonal, två möjliga tredje sidor | – |

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_trig_tillampningar_2026-12-07.py`, 34 kort, bara uppgiftstexten:
- mätspråk bort: ”observationspunkt” och ”objektet” (4.03, 4.08, 4.248), ”föremål P observeras så att” (4.93),
  ”Ett objekt observeras med vinklarna” (4.126); svarsetiketterna i 4.03 heter nu ”A till masten (m)”;
- ”den mellanliggande vinkeln” → ”vinkeln mellan …” (4.82, 4.98, 4.120, 4.124, 4.134, 4.136, 4.252, 4.404);
- ”Konstruera” → ”Rita” (4.248, 4.249), ”Dessutom gäller” → ”Avstånden är” (4.421), ”triangulär” (4.274);
- 4.83: ”avrunda till närmaste tiotal … Välj själv lämplig triangelsats och redovisa mellanleden” → ”Beräkna tomtens area.”;
- klonerna fick egna formuleringar: 4.106 (Elin och Jonas på stranden), 4.108 (färjan), 4.110 (figuren);
- 4.403 fick ett sammanhang (stigar från en parkering), 4.58, 4.63, 4.78, 4.128, 4.138, 4.405, 4.406, 4.439 och
  4.600 skrevs enklare.

## Kontroll

- `tools/ma3-trig-tillampningar-2026-12-07.test.js` räknar om alla svar självständigt, NP-tomten både med
  Herons formel och med cosinus- och areasatsen. Kunskapsgymmets test rättar svar med och utan enhet, med rimlig
  avrundning, de två möjliga sidorna i valfri ordning och flervalen.
- Kunskapsgymmet godtar inte fri avrundning om uppgiftstexten innehåller ”exakt”. ”Klockan är exakt två” i 4.636
  blev därför ”Klockan är två”.
- Regelkontrollen gav inga fynd. Renderade och lästa: alla figurkort (4.635, 4.637, 4.638, 4.641, 4.643, 4.644,
  4.650, 4.652, 4.658, 4.659) och facit för 4.660. Efter renderingen fick tornfiguren rätt marklinje och större skala,
  orienterarens avstånd ritas bara streckat och svarsraderna visar vanliga decimalkomman.
