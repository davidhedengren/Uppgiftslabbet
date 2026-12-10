# Ma3c numerisk derivering: andra påfyllnaden 2026-12-10 (omgång 49)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Numerisk
derivering är lektionen 12/1.

Området `numerisk_derivering` (mato1, kapitel 2) hade 79 kort, varav bara fyra på nivå 1. Omgången lägger till 32 nya
kort, 2.1826–2.1857, med `tillagd` ”ma3 numerisk derivering 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5,
nivå 4: 3, nivå 5: 2. Nu har området 111 kort. Familjerna fördelas så här: Numerisk derivering och tangenter med
digitalt verktyg 26, Analysera funktioner med digitalt verktyg 6. Inga svar och inga frågetexter upprepar ett annat
kort i området.

Byggskript: `tools/bygg-ma3-numerisk-derivering-2-2026-12-10.py`.

## Innehåll

- **Nivå 1:**
  - symmetrisk differenskvot, framåtkvot och bakåtkvot ur två värden;
  - leksaksbilens hastighet ur en tabell;
  - \(x^2\) med \(h=0{,}01\);
  - tolkning av räknarens \(T^{\prime}(15)\approx-1{,}2\);
  - tangent ritad med digitalt verktyg (figur);
  - lutningen ur tangentens ekvation från GeoGebra;
  - GPS-läge;
  - vattennivå;
  - \(f^{\prime}(4)\) för \(\sqrt x\) med verktyg;
  - varför \(h=0\) inte fungerar (flerval).
- **Nivå 2:**
  - \(2^x\) med verktyg;
  - felet i framåtkvoten för \(x^3\);
  - tangentens skärning med y-axeln för \(1{,}5^x\);
  - horisontell tangent ritad med verktyg;
  - läkemedelskoncentration;
  - tangent med negativ lutning (figur);
  - framåt- och bakåtkvot ur samma tabell;
  - minsta värde med verktyg;
  - marginalkostnad;
  - befolkning \(2\,000e^{0{,}03t}\).
- **Nivå 3:**
  - felet \(h^2\) i den symmetriska kvoten för \(x^3\);
  - när ett läkemedel \(x\cdot0{,}8^x\) verkar mest;
  - tangentens skärning med x-axeln för \(e^{0{,}25x}\);
  - var lutningen är 4 (svar i mängd);
  - volym ur tabell och uppskattning framåt.
- **Nivå 4:**
  - \(a\) och \(b\) ur symmetriska kvoter för \(ax^2+bx\);
  - största och minsta värde med ändpunkter;
  - \(x^x\), som inte kan deriveras med reglerna i kursen.
- **Nivå 5:**
  - visa att kvoten är \(27+h^2\) och bestäm \(h\);
  - det exakta derivatavärdet ur kvoter med två olika \(h\). Felet växer som \(h^2\), och med två kvoter kan man räkna
    bort det.

## Regler

- Varje facit har minst en rubrik med formeln utskriven: symmetrisk differenskvot, framåtkvot, bakåtkvot,
  tangentens lutning eller derivatan med digitalt verktyg.
- Kort som kräver verktyg har `miniräknare` och, där det passar, `geogebra: true`. Frågetexten säger aldrig ”Använd
  GeoGebra”.
- Inga avrundningskrav och ingen `kgInstruktion`. Rätt flervalsalternativ står aldrig först. Inga förbjudna ord.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - etiketten P i 2.1832 låg på tangenten och har flyttats;
  - ledtråden i 2.1855 hade avrundningsord och är omskriven;
  - ett ”alltså” och ordet ”markering” är omskrivna i byggskriptet.
- granska-svg (bara de nya korten, scratchpad `svgnya.js`): inga verkliga fynd.
- Validatorn: inga anmärkningar för 2.1826–2.1857.
- Tester: `tools/ma3-numerisk-derivering-2-2026-12-10.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet
  (3/3).
