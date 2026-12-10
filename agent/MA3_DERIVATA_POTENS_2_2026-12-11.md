# Ma3c derivata av potensfunktioner: andra påfyllnaden 2026-12-11 (omgång 51)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Efter derivata av
polynom kommer potensfunktioner med negativa och bråkiga exponenter.

Området `derivata_potens` (mato1, kapitel 2) hade 110 kort, men bara 14 på nivå 1 och nästan alla nivå 2-kort var
symboliska ”Derivera”-uppgifter. Omgången lägger till 32 nya kort, 2.1890–2.1921, med `tillagd` ”ma3 derivata potens 2
2026-12-11”: nivå 1: 14, nivå 2: 8, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 142 kort. Familjerna fördelas så
här: Negativa exponenter 18, Rötter och bråkexponenter 7, Potensderivata – samband och parametrar 7. Inga svar och inga
frågetexter upprepar ett annat kort i området. Svaren är tal eller flerval, inte symboliska uttryck.

Byggskript: `tools/bygg-ma3-derivata-potens-2-2026-12-11.py`.

## Innehåll

- **Nivå 1:**
  - \(f^{\prime}(a)\) för \(6/x\), \(10\sqrt x\), \(1/x^2\) och \(x^{1{,}5}\);
  - derivatan av \(x^{-5}\) och av \(\sqrt x\) (flerval);
  - plantans tillväxt \(9\sqrt t\);
  - tangentens lutning till \(1/x\) och till \(x^2+3/x\);
  - \(n\) ur en given derivata;
  - \(1/\sqrt x\) som potens (flerval);
  - tangentfigur till \(6/x\) med lutningen avläst och beräknad;
  - tryck och volym;
  - om \(1/x\) är växande eller avtagande (flerval).
- **Nivå 2:**
  - var tangenten till \(10/x\) skär \(y\)-axeln;
  - var \(\sqrt x\) har lutningen 0,05;
  - horisontell tangent för \(x\sqrt x-7{,}5x\);
  - belysning och avstånd;
  - felet i en elevs derivering (flerval);
  - skriva om ett bråk före deriveringen;
  - var \(4/x\) har lutningen \(-1\);
  - en båts fart.
- **Nivå 3:**
  - tangent till \(1/x\) med given skärning med \(y\)-axeln;
  - minsta värdet av \(5x+20/x\);
  - parametern \(a\) i \(a\sqrt x+2x\);
  - hage längs en vägg;
  - punkten där \(1/x^2\) har lutningen 16.
- **Nivå 4:**
  - \(n\) ur \(f^{\prime}(4)=1{,}75f(4)\);
  - triangeln under tangenten till \(7/x\) har samma area var tangenten än dras;
  - \(a\) och \(b\) ur en horisontell tangent för \(ax^2+b/x\).
- **Nivå 5:**
  - konservburk med minsta plåtarea;
  - tangenten till \(x^n\) i \((1,\,1)\) skär \(x\)-axeln i \(1-1/n\).

## Regler

- Varje facit har minst en rubrik med regeln eller formeln utskriven: potensregeln, negativ exponent, roten som potens,
  tangentens lutning eller villkoret att derivatan är 0.
- Inga avrundningskrav och ingen `kgInstruktion`. Rätt flervalsalternativ står aldrig först. Inga förbjudna ord.
- Konservburken har `miniräknare`.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - etiketterna i tangentfiguren (2.1899) krockade, och tangenten slutar nu på \(x\)-axeln;
  - 2.1896 upprepade regeln i facit;
  - minimirubrikerna i 2.1915 och 2.1920 gäller nu \(L^{\prime}\) och \(A^{\prime}\);
  - belysningskortet fick andra tal, eftersom svaret \(-8\) redan fanns;
  - en flervalskommentar i 2.1898 var för kort.
- granska-svg (bara de nya korten, scratchpad `svgnya.js`): inga verkliga fynd.
- Validatorn: inga anmärkningar för 2.1890–2.1921.
- Tester: `tools/ma3-derivata-potens-2-2026-12-11.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet (3/3).
