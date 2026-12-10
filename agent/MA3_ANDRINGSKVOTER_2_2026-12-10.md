# Ma3c ändringskvoter: andra påfyllnaden 2026-12-10 (omgång 47)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Ändringskvoter är
lektionen 21/12.

Området `andringskvoter` (mato1, kapitel 2) hade 77 kort. Omgången lägger till 32 nya kort, 2.1762–2.1793, med
`tillagd` ”ma3 andringskvoter 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området
109 kort.

Familjerna fördelas så här:

- Förändringskvot och sekantens lutning: 13
- Genomsnittlig förändringshastighet i sammanhang: 13
- Förändring ur grafer, tabeller och sammanhang: 6

Inga svar och inga frågetexter upprepar ett annat kort i området.

Byggskript: `tools/bygg-ma3-andringskvoter-2-2026-12-10.py`.

## Innehåll

- **Nivå 1:**
  - kvot för en rät linje;
  - flygplan som stiger;
  - sekant genom två punkter på en graf (figur);
  - mobilladdning;
  - tabell;
  - \(\frac{f(5)-f(2)}{5-2}\);
  - tolkning av \(\frac{K(20)-K(10)}{20-10}=35\) (flerval);
  - cyklistens sträcka (figur);
  - invånare i en by;
  - sekant ur två punkter;
  - vad en positiv kvot betyder (flerval);
  - en glaciär.
- **Nivå 2:**
  - \(x^3+1\), \(\frac{36}{x}\) och \(2^x\);
  - ett tåg;
  - elbilar i två perioder;
  - en boll på väg ned;
  - en tank som fylls (figur);
  - en sekant till en parabel;
  - besökare på en webbplats;
  - vad medelhastigheten säger säkert (flerval).
- **Nivå 3:**
  - \(h\) för \(x^3\) med pq-formeln;
  - tiden då kvoten för ett växthus blir 0,5;
  - ett okänt tabellvärde;
  - \(a\) för \(\frac1x\);
  - medelhastigheten 0 för en kastad boll.
- **Nivå 4:**
  - \(a\) och \(b\) i \(ax^2+b\);
  - medelhastigheten under resten av en resa;
  - första året då kvoten för en exponentiell modell är över 500.
- **Nivå 5:**
  - \(a\) och \(b\) för \(x^2\) ur \(a+b=7\) och \(b-a=3\);
  - alla \(a\) så att kvoten för \(x^3\) mellan \(a\) och \(a+1\) är 19.

## Regler

- Varje facit har minst en rubrik med formeln eller regeln utskriven, till exempel \(\frac{\Delta y}{\Delta x}\) eller
  \(\frac{\Delta s}{\Delta t}\).
- Det finns inga avrundningskrav och ingen `kgInstruktion`.
- pq-formeln används.
- Rätt flervalsalternativ står aldrig först.
- Inga förbjudna ord.

## Granskning

- Alla 32 kort är renderade och lästa: fråga, figur, ledtråd, facit och flerval.
- Rättat efter genomläsningen:
  - Kurvan i 2.1764 skar x-axeln precis vid axelsiffran 2 och har därför ändrats.
  - Kommentaren till ett felalternativ i 2.1768 är tydligare.
  - 2.1769 skriver ”cyklisten” i stället för ”hon”.
  - 2.1777 skriver ”Ett tåg”.
  - Det förbjudna ordet ”alltså” är borttaget i 2.1783.
- granska-svg kördes bara på de nya korten (scratchpad `svgnya.js`) och gav inga verkliga fynd.
- Validatorn (`node tools/granska-uppgifter.js`) har inga anmärkningar för 2.1762–2.1793.
- Tester: `tools/ma3-andringskvoter-2-2026-12-10.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet (3/3).
  Kunskapsgymmet godtar 10 som avrundning av 7,5 i 2.1780 enligt avrundningsregeln, så testet använder 30 som felsvar.
