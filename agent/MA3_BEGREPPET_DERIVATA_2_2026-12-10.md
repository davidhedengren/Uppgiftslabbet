# Ma3c begreppet derivata: andra påfyllnaden 2026-12-10 (omgång 48)

Påfyllnaden följer lektionsordningen i Planering Ma2c-3c 2627 efter NP (användarbeslut 2026-12-10). Begreppet derivata
är lektionen 11/1. Den kommer före numerisk derivering, derivatans definition och deriveringsreglerna, så inga kort
använder deriveringsregler.

Användaren vill ha fler kort på nivå 1–2 än vanligt i det här området. Användaren bad också om ett försök med nivå 5:
”jag vet inte riktigt hur man skulle göra det till nivå 5 men du kan ju försöka”.

## Omfattning

- Området `begreppet_derivata` (mato1, kapitel 2) hade 88 kort.
- Omgången lägger till 32 kort, 2.1794–2.1825, med `tillagd` ”ma3 begreppet derivata 2 2026-12-10”.
- Nivåfördelning: nivå 1: 13, nivå 2: 12, nivå 3: 3, nivå 4: 1, nivå 5: 3.
- Området har nu 120 kort.
- Familjer: Derivata som tangentens lutning 17, Derivata som förändringshastighet 15.
- Inga svar och inga frågetexter upprepar ett annat kort i området.
- Byggskript: `tools/bygg-ma3-begreppet-derivata-2-2026-12-10.py`.

## Innehåll

**Nivå 1:**

- f′(a) avläst ur en figur med tangent, två kort;
- f′(a) ur tangentens ekvation och ur två punkter på tangenten;
- f′(x) för en rät linje;
- tolkning av N′(10) = 250 och V′(200) = −15, båda flerval;
- vad f′(3) = 0 säger om tangenten, flerval;
- enheten för V′(t), flerval;
- hastigheten ur s′(4);
- uppskattning av temperaturändringen under en minut;
- i vilken punkt derivatan är negativ, figur och flerval;
- konstant stighastighet under 10 s.

**Nivå 2:**

- en tangent med lutningen −2/3 i en figur;
- f(2) och f′(2) ur tangentens ekvation;
- marginalkostnad;
- uppskattning med f(a) + f′(a)·h, två kort: vattennivå och bakterier;
- jämförelse av f′ i två punkter, figur och flerval;
- när temperaturen är högst, ur derivatans tecken;
- intervallet där f′(x) < 0, figur och flerval, med felalternativet ”där grafen ligger under x-axeln”;
- vad som är en momentan förändringshastighet, flerval;
- negativ hastighet, flerval;
- var tangenten skär y-axeln;
- landningstid.

**Nivå 3:**

- f′(2) ur f(2) och tangentens skärning med x-axeln;
- s′(10) > 8 när medelhastigheten är 8 och hastigheten ökar från 0, flerval med resonemang;
- tidpunkt ur en linjär uppskattning.

**Nivå 4:**

- b så att y = 3x + b tangerar y = x² + 1. Uppgiften löses med pq-formeln och villkoret att ekvationen har en
  dubbelrot, utan derivering.

**Nivå 5** är försöket: begreppsuppgifter som kräver ett eget resonemang utan regler.

- En jämn funktion med f′(2) = 1,6. Eleven bestämmer f′(−2) genom att spegla tangenten i y-axeln.
- g(x) = f(x − 2) med f′(1) = 6,5. Eleven bestämmer g′(3): grafen förskjuts, tangenten följer med och lutningen ändras
  inte.
- f(a) = 7 och f′(a) = 2, och tangenten går genom origo. Eleven bestämmer a.

## Regler

- Varje facit har minst en rubrik med regeln utskriven, till exempel att derivatan är tangentens lutning
  \(f^{\prime}(a)=k\), att derivatan är den momentana förändringshastigheten, eller uppskattningen
  \(f(a+h)\approx f(a)+f^{\prime}(a)h\).
- Inga avrundningskrav och ingen `kgInstruktion`.
- Rätt flervalsalternativ står aldrig först.
- Inga förbjudna ord.

## Granskning

Alla 32 kort renderades och lästes igenom: fråga, figur, ledtråd, facit och flerval.

Rättat efter genomläsningen:

- I 2.1794 täckte kurvan och tangenten axelsiffrorna. De börjar nu till höger om y-axeln, och facit läser av
  P = (2, 3) och (4, 2).
- I 2.1800 och 2.1811 låg punktetiketterna P och A på kurvan. Etiketterna är flyttade.
- I 2.1811 är kommentaren till ett felaktigt alternativ rättad.
- Det förbjudna ordet ”alltså” är borttaget i 2.1815, 2.1822 och 2.1824.
- Ordet ”dessutom” är borttaget i facit till 2.1820.
- Ledtråden i 2.1823 talade om en parabel med toppen på y-axeln, men f′(2) > 0. Den säger nu bara att kurvan ska vara
  symmetrisk kring y-axeln.

Kontroller:

- granska-svg, bara på de nya korten (scratchpad `svgnya.js`): inga verkliga fynd.
- Validatorn: inga anmärkningar för 2.1794–2.1825.
- Tester: `tools/ma3-begreppet-derivata-2-2026-12-10.test.js` i Uppgiftslabbet (5/5) och samma namn i Kunskapsgymmet
  (3/3).
