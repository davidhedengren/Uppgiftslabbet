# Ma3c derivata av polynom: andra påfyllnaden 2026-12-11 (omgång 50)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Deriveringsreglerna
var redan påfyllda två gånger, så nästa område är derivata av polynom.

Området `derivata_polynom` (mato1, kapitel 2) hade 91 kort. Omgången lägger till 32 nya kort, 2.1858–2.1889, med
`tillagd` ”ma3 derivata polynom 2 2026-12-11”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har
området 123 kort. Familjerna fördelas så här: Lösa ekvationer med derivata 16, Parameterproblem med derivata 11,
Derivatans tecken 5. Inga svar och inga frågetexter upprepar ett annat kort i området.

Byggskript: `tools/bygg-ma3-derivata-polynom-2-2026-12-11.py`.

## Innehåll

- **Nivå 1:**
  - \(f^{\prime}(x)=0\) för en andragradsfunktion och för \(x^3-75x\);
  - växande eller avtagande ur derivatans värde (flerval);
  - tangentens lutning i \(x=-2\);
  - var lutningen är 7;
  - var \(f\) växer, avläst ur grafen till \(f^{\prime}\) (figur, flerval);
  - parametern \(b\) ur \(f^{\prime}(-1)\);
  - marginalkostnad;
  - hastighet;
  - horisontell tangent, även med svaret \(\pm\sqrt2\).
- **Nivå 2:**
  - bryta ut \(3x\);
  - pq-formeln efter division med 6;
  - var \(f\) avtar ur en andragradsderivata (flerval);
  - lutningen 9 på \(y=x^3\);
  - parametern \(a\) ur en horisontell tangent;
  - bollens högsta punkt;
  - två kurvor med samma lutning;
  - horisontella tangenter avlästa ur grafen till \(f^{\prime}\) (figur);
  - \(a\) och \(b\) ur en horisontell tangent i en given punkt;
  - tangenten parallell med en given linje.
- **Nivå 3:**
  - avtagande intervall för en tredjegradsfunktion;
  - tangenter med lutningen 14 och värdena på \(k\);
  - \(k\) ur ett givet avtagande intervall;
  - när vinsten slutar öka;
  - \(f(a)\) ur tangentens lutning.
- **Nivå 4:**
  - \(a\), \(b\) och \(c\) ur två horisontella tangenter;
  - tangenter genom origo till \(x^2+9\) med pq-formeln;
  - största \(a\) som gör \(f\) växande överallt.
- **Nivå 5:**
  - tangenter till \(x^2\) genom en punkt under kurvan;
  - de \(k\) som ger tre reella lösningar till \(x^3-3x^2+k=0\).

## Regler

- Varje facit har minst en rubrik med formeln eller regeln utskriven: deriveringsregeln, horisontell tangent där
  \(f^{\prime}(x)=0\), derivatans tecken, tangentens lutning eller pq-formeln.
- Andragradsekvationer löses med pq-formeln.
- Inga avrundningskrav och ingen `kgInstruktion`. Rätt flervalsalternativ står aldrig först. Inga förbjudna ord.
- Kort med irrationella svar (\(\pm\sqrt2\), \(\pm\sqrt3\)) har `miniräknare`.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - 2.1863 hade samma frågetext som 2.1591 och är omformulerad;
  - 2.1881 saknade en formelrubrik;
  - i de två figurerna med grafen till \(f^{\prime}\) doldes talen där grafen skär \(x\)-axeln, så de har lagts till
    bredvid skärningarna;
  - 2.1869 och 2.1873 har fått `miniräknare`;
  - ledtråden i 2.1887 säger nu ”högst ett nollställe”.
- granska-svg (bara de nya korten, scratchpad `svgnya.js`): inga verkliga fynd.
- Validatorn: inga anmärkningar för 2.1858–2.1889.
- Tester: `tools/ma3-derivata-polynom-2-2026-12-11.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet (3/3).
