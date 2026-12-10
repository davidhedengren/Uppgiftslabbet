# Ma3c gränsvärde: andra påfyllnaden 2026-12-10 (omgång 45)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Gränsvärde är
lektionen 15/12 (s. 58–61). Den första omgången på området beskrivs i `MA3_GRANSVARDE_2026-12-09.md`.

Området `gransvarde` (mato1, kapitel 1) hade 94 kort. Omgången lägger till 32 nya kort, 1.1560–1.1591, med `tillagd`
”ma3 gransvarde 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 126 kort. Inga
svar och inga frågetexter upprepar ett annat kort i området.

Byggskript: `tools/bygg-ma3-gransvarde-2-2026-12-10.py`.

## Innehåll

- **Nivå 1:**
  - insättning i polynom och i ett rationellt uttryck där nämnaren inte blir noll;
  - en graf med hål och en fylld punkt;
  - en tabell nära \(x=3\) och en tabell för stora \(x\);
  - \(\frac{4}{x^2}-12\) när \(x\to\infty\);
  - modeller: frysens temperatur och medelkostnad per bok;
  - ett flerval om vad \(\lim_{x\to3}f(x)=7\) betyder;
  - utbrytning av \(x\);
  - ett högergränsvärde i en styckvis funktion.
- **Nivå 2:**
  - faktorisering med konjugatregeln och med en känd faktor;
  - kvadreringsregeln;
  - \(\frac{x-121}{\sqrt x-11}\);
  - ett rationellt uttryck när \(x\to\infty\);
  - modeller: vaccinationsandel och upprepade läkemedelsdoser;
  - \(k\) som gör gränsvärdet ändligt;
  - \(a\) så att vänster- och högergränsvärdet blir lika;
  - \(\frac{3^x-1}{x}\) ur en tabell.
- **Nivå 3:**
  - \(\frac{x^3-27}{x^2-9}\);
  - ett dubbelbråk;
  - konstanten \(b\) i en logistisk modell;
  - en rot när \(x\to\infty\);
  - \(\frac{\sqrt{25+h}-5}{h}\).
- **Nivå 4:**
  - \(a\) och \(b\) ur ett gränsvärde;
  - \(\sqrt{x^2+13x}-x\);
  - de fasta kostnaderna och gränsvärdet för medelkostnaden.
- **Nivå 5:**
  - \(a\) och \(b\) så att \(\frac{ax^2+bx+1}{2x+3}\to3\), där \(a\) måste vara 0;
  - \(\frac{x^2-16}{\sqrt x-2}\) med konjugatregeln två gånger.

## Regler

- Varje facit har minst en rubrik med formeln eller regeln utskriven, till exempel att ett polynom är kontinuerligt,
  att man faktoriserar och förkortar, konjugatregeln, eller att \(\frac cx\to0\).
- Inga avrundningskrav i frågetexterna. Tabellkortet 1.1580 godtar 1,1 och 1,10 (tolerans 0,01).
- Rätt flervalsalternativ står aldrig först. Inga förbjudna ord och ingen `kgInstruktion`.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - tabellvärdena i 1.1563 och 1.1571 räknas nu ur funktionen i byggskriptet;
  - avrundningskravet i 1.1580 är borttaget, och ledtråden pekar nu mitt emellan värdena;
  - 1.1589 frågar nu efter både \(a\) och gränsvärdet, i två svarsfält;
  - rubrikerna i 1.1564, 1.1570 och 1.1589 säger nu att \(\frac cx\to0\) i stället för att man dividerar med högsta
    potensen.
- granska-svg: linjen i 1.1562 gick genom axelsiffran 1. Figuren ritas nu med `gr()`, som flyttar siffrorna bort
  från kurvan. Därefter finns inga verkliga fynd. Kontrollen kördes bara på de nya korten (scratchpad
  `svgnya.js`), eftersom hela granska-svg fick tidsgräns i Chrome.
- Validatorn (`node tools/granska-uppgifter.js`): inga anmärkningar för 1.1560–1.1591.
- Tester: `tools/ma3-gransvarde-2-2026-12-10.test.js` (Uppgiftslabbet, 5/5) och samma namn i Kunskapsgymmet (3/3).
