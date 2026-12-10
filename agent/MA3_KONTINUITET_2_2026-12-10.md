# Ma3c kontinuitet: andra påfyllnaden 2026-12-10 (omgång 46)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Kontinuerliga
funktioner är lektionen 18/12 (s. 62–64).

Området `kontinuitet` (mato1, kapitel 1) hade 88 kort. Omgången lägger till 32 nya kort, 1.1592–1.1623, med `tillagd`
”ma3 kontinuitet 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 120 kort.
Familjerna fördelas så här: Kontinuitet och hål i grafer 15, Bestämma parametrar för kontinuitet 17. Inga svar och
inga frågetexter upprepar ett annat kort i området.

Byggskript: `tools/bygg-ma3-kontinuitet-2-2026-12-10.py`.

## Innehåll

- **Nivå 1:**
  - vänstergränsvärde ur en graf med hopp;
  - en parabel med hål och en fylld punkt (flerval: kontinuerlig?);
  - hopp i parkeringsavgift och gymavgift;
  - styckvisa funktioner med en konstant del (b, k);
  - \(\frac{x^2-64}{x-8}\);
  - funktionsvärdet när grafen saknar hål och hopp;
  - en tabell nära \(x=4\);
  - flerval om definitionen av kontinuitet;
  - polynom: gränsvärde = funktionsvärde;
  - flytta den fyllda punkten till hålet.
- **Nivå 2:**
  - faktorisering med en känd faktor och med två faktoriserade led;
  - styckvisa funktioner med \(a\) och \(k\) (även \(k\) i båda delarna);
  - vattenkostnad och ugnstemperatur utan hopp;
  - en graf med både hål och hopp (svar i mängd);
  - flerval: vilken funktion är inte kontinuerlig vid 0;
  - högergränsvärde ur en graf;
  - hoppets storlek.
- **Nivå 3:**
  - \(a\) och \(f(2)\) så att \((x-2)\) kan förkortas;
  - två skarvar med \(a\) och \(b\);
  - bilens sträcka;
  - teckenbyte mellan \(f(1)\) och \(f(2)\) och nollställe med räknare;
  - flerval: minst två lösningar.
- **Nivå 4:**
  - \(a\) och \(b\) ur \(\frac{x^2+ax+b}{x-1}\) med \(f(1)=5\);
  - \(a\) ur \(f(-1)\) och \(b\) ur skarven;
  - skarven \(x=c\) med pq-formeln (två värden).
- **Nivå 5:**
  - \(\frac{\sqrt{x+a}-2}{x-1}\) med konjugatregeln;
  - \(\frac{x^3-a^3}{x-a}\) med \(f(a)=6{,}75\).

## Regler

- Varje facit har minst en rubrik med formeln eller regeln utskriven, till exempel
  \(\lim_{x\to a}f(x)=f(a)\), att vänster- och högergränsvärdet ska vara lika, eller faktorisering.
- Inga avrundningskrav i frågetexterna och ingen `kgInstruktion`. Rätt flervalsalternativ står aldrig först.
- Inga förbjudna ord. Satsen om mellanliggande värden beskrivs i ord utan namnet.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - parabeln i 1.1593 skär nu x-axeln mellan rutkryssen;
  - linjen i 1.1607 börjar inte längre på axelsiffran −4;
  - linjerna i 1.1611 går inte genom axelsiffrorna;
  - ledtrådarna i 1.1622 och 1.1623 avslöjar inte längre \(a\) eller faktoriseringen.
- granska-svg (bara de nya korten, scratchpad `svgnya.js`): inga verkliga fynd.
- Validatorn (`node tools/granska-uppgifter.js`): inga anmärkningar för 1.1592–1.1623.
- Tester: `tools/ma3-kontinuitet-2-2026-12-10.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet (3/3).
  Kunskapsgymmet godtar 1 som avrundning av 5/6 i 1.1608, enligt avrundningsregeln.
