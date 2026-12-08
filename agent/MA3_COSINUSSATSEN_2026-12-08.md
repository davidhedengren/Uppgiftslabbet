# Ma3c cosinussatsen: påfyllnad och språk (2026-12-08)

Omgång 25 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `cosinussatsen` (kap 4, kurs 1c) hade 59 kort: 5 på nivå 1, 25 på nivå 2, 24 på nivå 3, 3 på nivå 4 och 2 på
nivå 5. Många nivå 2-kort var samma mall (”Två sidor … och den mellanliggande vinkeln … Bestäm den tredje sidan.”),
och fyra nivå 1–2-kort var rätvinkliga trianglar ”med cosinussatsen”. Efter omgången har området 91 kort
(17 / 36 / 29 / 7 och 2 på nivå 5).

## Nya kort 4.827–4.858 (32 st)

Byggskript: `tools/bygg-ma3-cosinussatsen-2026-12-08.py` (tillagd `ma3 cosinussatsen 2026-12-08`).

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | tredje sidan i en figur, flerval när cosinussatsen ska användas, 5, 8 och 60° (svar 7), största vinkeln i 3–5–7, cos A ur tre sidor, två vägar från en korsning, trubbig vinkel i figur, flerval c² jämfört med a² + b² när C är trubbig, fotbollsmål, triangeln PQR, vinkel i figur, vinkel i en tomt |
| 2 | 11 | parallellogrammens kortare diagonal, minsta vinkeln, drönare som svänger 40°, toppvinkel i likbent triangel, hur mycket längre sidan blir när vinkeln ökar från 60° till 90°, rombens trubbiga vinkel ur en diagonal, vinkel ur koordinater, flerval spets-/rät-/trubbvinklig, staket runt en gräsmatta, vinkel i figur, korda i en cirkel |
| 3 | 5 | en sida ur en andragradsekvation (b = 8, roten −3 förkastas), vinkeln mellan rektangelns diagonaler, area ur tre sidor (7, 8, 13), likbent triangel ur bas och toppvinkel, vinkel i två steg |
| 4 | 4 | två möjliga trianglar (c ≈ 10,84 eller 2,95 cm), parallellogrammens andra diagonal, båtar som lämnar en hamn (1,5 h), median med cosinussatsen två gånger (√37) |

Delmoment: Använda cosinussatsen 16 och Cosinussatsen – samband och problemlösning 16. Nio kort har figur. Ordet
”mellanliggande” används inte; texten skriver ”vinkeln mellan dem”.

Granskning: alla 32 kort renderades och lästes (fråga, figur, ledtråd och facit). I medianfiguren (4.858) låg
etiketten 60° på sträckan AM och flyttades.

## Språk i äldre kort (30 uppgiftstexter, 34 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_cosinussatsen_2026-12-08.py` och `tools/sprak/led/ma3c_cosinussatsen_2026-12-08.py`.
Svaren är oförändrade.

- 4.02, 4.107, 4.111, 4.115, 4.245: ”den mellanliggande vinkeln” blir ”vinkeln mellan dem”.
- 4.270 och 4.272: ”Två sidor och den mellanliggande vinkeln är markerade …” och ”… markerade hörnen, alltså …” blir
  korta frågor. 4.284 och 4.288 bad om en triangelsats som inte rättas, och 4.289 och 4.523 hade ”Beräkna den
  markerade vinkeln”.
- 4.419 upprepade vinkeln 105° från figuren i en bisats. 4.137 hade ”i gränsfallet” och frågar nu vad den tredje
  sidan närmar sig när vinkeln närmar sig 180°.
- 4.549–4.566: x, AB = 14 cm och 6√3 stod som vanlig text och skrivs nu i LaTeX, med frågan i ett eget stycke.
  ”Mittemot” blir ”mitt emot”.
- Figurernas beskrivningar (aria-label och title) sa ”markerade mått” och ”mellanliggande vinkel”.
- 34 ledtrådar: mallen ”Två sidor och den mellanliggande vinkeln är kända. Använd cosinussatsen för den tredje sidan.”
  (fyra kort), ”cos 90° = 0. Kom ihåg att ta kvadratroten …” (fyra kort, cos som vanlig text), ”Vilken triangelsats
  använder just dessa tre uppgifter direkt?” (två kort) och 5.14:s ”Triangeln är inte rätvinklig.” Varje kort får en
  egen ledtråd.

Lämnat orört: facit i äldre kort skriver fortfarande ”mellanliggande vinkel” (4.02, 4.12, 4.107, 4.284–4.286) och
”alltså” (4.127, 4.564). Facit skrivs om område för område enligt FACITMALL och ingår inte i den här omgången. Gamla
`kgInstruktion` med ”Avrunda till …” står kvar, eftersom de bara visas i Kunskapsgymmet.

## Test

`tools/ma3-cosinussatsen-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar från måtten och låser språkändringarna. Kunskapsgymmet har ett
test för självrättningen.
