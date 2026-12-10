# Ma3c tangent och sekant: andra påfyllnaden 2026-12-10 (omgång 44)

Användaren bestämde 2026-12-10 att påfyllnaden ska fortsätta i Ma3c i lektionsordning enligt Planering Ma2c-3c 2627,
med start efter NP. Tangent, sekant och gränsvärde är första lektionen (14/12, s. 55–57). Den första omgången på
området beskrivs i `MA3_TANGENT_SEKANT_2026-12-07.md`.

Området `tangent_sekant` (mato1, kapitel 1) hade 74 kort. Omgången lägger till 32 nya kort, 1.1528–1.1559, med
`tillagd` ”ma3 tangent_sekant 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området
106 kort. Inga svar och inga frågetexter upprepar ett annat kort i området.

Byggskript: `tools/bygg-ma3-tangent-sekant-2-2026-12-10.py`. Det använder `gr()` från
`bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py`, som håller talen på axlarna fria från kurvorna.

## Innehåll

- **Nivå 1:**
  - sekantens lutning ur en graf, genom \(A=(1,3)\) och \(B=(3,-5)\);
  - medelförändring ur tabeller: följare per vecka och hissens medelhastighet;
  - medelförändring ur grafer: kaffe som svalnar (−2,5 °C/min) och bilens sträcka (12,5 m/s);
  - tangentens lutning ur en röd tangent genom rutkryss;
  - flerval om var tangenten lutar mest och om vad en sekant är;
  - sekanter till \(x^3\), \(\sqrt x\) och en rät linje;
  - lutningen ur tangentens ekvation \(y=5-0{,}6x\).
- **Nivå 2:**
  - sekant mellan \(x=1\) och \(x=1{,}01\);
  - uppskattning av tangentens lutning för \(2^x\) ur en tabell med sekantlutningar;
  - tangentens ekvation ur en graf;
  - bollens medelhastighet under första sekunden;
  - horisontell sekant med pq-formeln;
  - tangentens lutning \(-\frac23\) ur en graf;
  - förenklat sekantuttryck \(2h-4\);
  - försäljning per månad;
  - sekant till \(x^3-x\);
  - \(a\) i \(ax^2\) ur sekantens lutning.
- **Nivå 3:**
  - tangentens lutning som gränsvärde för \(x^2+3x\);
  - var tangenten skär \(y\)-axeln;
  - tågets hastighet som gränsvärde;
  - punkten där tangenten till \(x^2\) är parallell med en sekant;
  - en symmetrisk horisontell sekant till \(x^3-6x\).
- **Nivå 4:**
  - tangentens ekvation till \(x^3\) i \(x=2\) via gränsvärde;
  - besökare per timme som gränsvärde;
  - \(b\) ur en sekant och därefter tangentens lutning.
- **Nivå 5:**
  - \(b\) så att sekanten från \(x=-1\) är parallell med tangenten i \(x=5\);
  - punkten där tangenten till \(x^3\) är parallell med sekanten mellan \(x=-1\) och \(x=3\).

## Regler

- Ingen deriveringsregel och ingen \(f'\)-notation, eftersom derivatan kommer först i kapitel 2. Tangentens lutning
  bestäms ur grafen eller som gränsvärdet av sekanternas lutning.
- Varje facit har minst en rubrik med formeln utskriven: sekantens lutning, lutningen genom två punkter,
  medelförändring eller tangentens lutning som gränsvärde.
- Andragradsekvationen i 1.1544 löses med pq-formeln.
- Rätt flervalsalternativ står aldrig först.
- Inga förbjudna ord och ingen `kgInstruktion`.

## Granskning

- Alla 32 kort renderade och lästa (fråga, figur, ledtråd, facit och flerval).
- Rättat efter genomläsningen:
  - `al()` sätter själv `&` först på varje rad, så de extra `&=` togs bort. De gav en glipa i ekvationerna i 1.1544,
    1.1546, 1.1549, 1.1551, 1.1553 och 1.1554–1.1559.
  - I 1.1532 låg kurvan tätt över x-axeln, så axeltalens vita rutor bröt rutlinjen. Kurvan flyttades upp och figuren
    gjordes högre.
  - Tolkningen i 1.1540 säger nu att sekanten nästan är tangenten, inte att tangentens lutning är 6,01.
- Validatorn (`node tools/granska-uppgifter.js`):
  - 1.1532 och 1.1545 hade samma frågetext. 1.1545 skrevs om.
  - Anmärkningen på 1.1531 gäller Ma1-kortet med samma id i `uppgifterma1.js` och fanns redan.
- granska-svg:
  - Två verkliga krockar åtgärdades. Etiketten A låg på punkten i 1.1539. I 1.1545 låg etiketten P på tangenten, och
    tangenten nådde fram till x-etiketten.
  - Övriga fynd är rutlinjer (bredd 0) och EDGE_CLIPPING på bakgrunden.
- Tester: `tools/ma3-tangent-sekant-2-2026-12-10.test.js` (Uppgiftslabbet, 5/5) och samma namn i Kunskapsgymmet (3/3).
