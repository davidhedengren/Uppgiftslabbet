# Ma3c sinussatsen – påfyllnad och språk (2026-12-08)

Omgång 10 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `sinussatsen` (kap 4, kurs 1c) hade 49 kort: 4 på nivå 1, 21 på nivå 2. Nästan alla nivå 2-kort var samma
mall (”I en triangel gäller a = …, A = … och B = …. Bestäm sidan b.”). Fallen med två trianglar ligger i det
egna området `sinussatsen_tva_fall` och fylls inte på här.

## Nya kort 4.731–4.762 (32 st)

Byggskript: `tools/bygg-ma3-sinussatsen-2026-12-08.py` (tillagd `ma3 sinussatsen 2026-12-08`).

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | sida ur figur, triangeln PQR, tredje vinkeln, vilka uppgifter som räcker (flerval), sin B = 0,4, segel, kvoten a/sin A, vilken ekvation ger v (flerval med figur), park, rät vinkel A, karta, c ur b, B och C |
| 2 | 11 | tredje vinkeln först, vinkel B, brandtorn, tunnel, hitta felet (flerval), längsta sidan, likbent triangel, osymmetrisk takstol (figur), 3√6, B = 45° exakt, trubbig vinkel |
| 3 | 5 | åns bredd (figur), area via sinussatsen och areasatsen, b/a = √3, fyr från båt, staket runt tomt |
| 4 | 4 | flaggstång i slänt (figur), fyrhörning med diagonal (figur), flygplan mellan två stationer, exakt area 4√3 |

Familjer: Använda sinussatsen 14, Sinussatsen – samband och problemlösning 18. Sju kort har figur i frågan.
Exakta svar har `svarFormat` uttryck och `kgInstruktion` ”Svara exakt.”.

## Språk i äldre kort (23 st)

Skript: `tools/sprak/omskr/ma3c_sinussatsen_2026-12-08.py`. Svaren är oförändrade.

- ”mittemot” som preposition → ”mitt emot”, även i figurernas beskrivningar (4.52, 4.72, 4.493, 4.494, 4.527, 4.528,
  4.530, 4.531, 4.534, 4.536, 4.537, 4.542, 4.543, 4.548).
- 4.273: ”Från två punkter A och B på en rak strand är avståndet 120 m” → punkterna ligger 120 m från varandra.
- 4.291: ”Beräkna sidan x från det kända sida–vinkel-paret” → ”Hur lång är sidan x?”. 4.290: ”med sinussatsen” borttaget.
- 4.443: ”sidan 5 cm mot vinkeln 30°. En annan sida ligger mot vinkeln 90°” → mitt emot.
- 4.528: ”vänt på sinusfaktorerna” → ”bytt plats på de två sinusvärdena”.
- 4.537, 4.536, 4.538, 4.546: metatext om figuren förenklad (”Figuren visar ett av fallen.”); ”B &gt; 90°” → trubbig vinkel B.
- 4.540: ”Vinkeln upp till takpunkten C” → höjdvinkeln till takets högsta punkt C. 4.72, 4.97, 4.117: kortare frågor.

## Kontroller

- `faltkoll.py`: avvikelser 0; `node --check`; regelkoll inga fynd; `facit-rubriker` och `ma3-niva3-tunna` gröna;
  granska-uppgifter ger inga fynd för korten.
- Facit och ledtrådar renderade och lästa för alla figurkort och för nivå 3–4. Figurerna justerade efter rendering
  (åns figur, flaggstångens etiketter, tomrum ovanför trianglar).
- Tester: `tools/ma3-sinussatsen-2026-12-08.test.js` (räknar om alla svar) och Kunskapsgymmets
  `tools/ma3-sinussatsen-2026-12-08.test.js` (rättning med/utan enhet, rotuttryck, flerval).
