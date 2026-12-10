# Ma2 avståndsformeln och mittpunktsformeln: påfyllnad 2026-12-10 (omgång 41)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `avstandsformeln_mittpunktsformeln` (Ma2 kapitel 3, `kurs`
2a, 2b och 2c) hade 58 kort. Omgången lägger till 32 nya kort, 3.2210–3.2241, med `tillagd` ”ma2 avstånd mittpunkt
2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 90 kort.

| Delmoment | Nya kort |
|---|---|
| Avståndsformeln och kombinerade problem | 21 |
| Mittpunktsformeln | 11 |

Byggskript: `tools/bygg-ma2-avstand-mittpunkt-2026-12-10.py` (grafhjälpen `gr()` hämtas från
`bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py`). Test: `tools/ma2-avstand-mittpunkt-2026-12-10.test.js` i båda
repona.

## Innehåll

- **Nivå 1:** mittpunkt och avstånd i figur, avstånd parallellt med en axel (även med negativa koordinater),
  avstånd till origo, rätt uttryck för mittpunktens x-koordinat och för avståndet (flerval med vanliga fel),
  scouternas mötesplats, simtur över en sjö, mittpunkt med decimaler och fotbollsplanens mittpunkt.
- **Nivå 2:** triangelns omkrets, punkten närmast origo, ändpunkt ur mittpunkt (stegmetod och ekvation), cirkelns
  medelpunkt och radie ur en diameter, likbent triangel, stig på en karta i skala, avstånd från en mittpunkt till en
  tredje punkt, rektangelns diagonal och vilken punkt som ligger på en cirkel.
- **Nivå 3:** okänd koordinat med villkor (y < 0), parallellogrammens fjärde hörn med diagonalernas mittpunkt, punkt
  på y-axeln lika långt från två punkter, rät vinkel med omvändningen av Pythagoras sats och mittpunkt av mittpunkt.
- **Nivå 4:** kvadratens area ur en diagonal, punkt på linjen y = 2x lika långt från två punkter och den likbenta
  triangelns area med höjden till basens mittpunkt.
- **Nivå 5:** triangeln med två punkter på x-axeln på avståndet 10 från en punkt, och en cirkel med medelpunkten på
  y-axeln genom två punkter.

## Figurer

Tolv kort har koordinatsystem med punkter och sträckor (SVG). Sträckorna ritas som kurvor i `gr()`, så att
axelsiffrorna flyttas när en sträcka passerar dem. En lodrät sträcka ritas som en brant funktion över ett smalt
intervall. Punktnamnen står bort från axelsiffrorna. Talet −1 på x-axeln tas bort när båda axlarna har negativa tal,
eftersom det annars krockar med y-axelns tal vid origo (rutnätet står kvar).

## Regler

- Inga ord från listan över förbjudna ord. Rätt flervalsalternativ står aldrig först, och varje fel alternativ har en
  kommentar.
- Facit följer FACITMALL med avståndsformeln eller mittpunktsformeln utskriven i en rubrik och en svarsrad som stämmer
  med `rättSvar`. Ingen `kgInstruktion`.
- Miniräknare bara där roten inte går jämnt upp eller där talen är stora (7 kort). Inga GeoGebra-kort.
- Inga svar upprepar ett annat kort i området.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, alternativ med kommentarer, ledtråd och facit). De tolv figurerna
  renderades igen efter rättningarna.
- Rättat efter genomläsningen:
  - Sträckor som klipptes av de vita rutorna bakom axelsiffrorna (3.2218, 3.2228, 3.2239).
  - Punktnamn som låg på axelsiffrorna (3.2211, 3.2222, 3.2226). I 3.2211 är punkterna flyttade till (−5, −3) och
    (−5, 6), och avståndet är fortfarande 9.
  - Tre förekomster av ”alltså”.
- Validatorn (`node tools/granska-uppgifter.js`): inga anmärkningar för 3.2210–3.2241.
- granska-svg: inga verkliga fynd efter rättningarna. Den första körningen visade att talet −1 på x-axeln överlappade
  y-axelns tal i 3.2210, 3.2211, 3.2224 och 3.2228. Det är åtgärdat i `fig()`. Kvar finns bara rutnätsträffar
  (bredd 0) och EDGE_CLIPPING på bakgrunden.
- Tester: `tools/ma2-avstand-mittpunkt-2026-12-10.test.js` (Uppgiftslabbet 5/5, Kunskapsgymmet 4/4).
