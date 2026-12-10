# Ma3c deriveringsregler: andra påfyllnaden 2026-12-10 (omgång 31)

Det här är den andra av två omgångar efter varandra på området, som användaren bad om 2026-12-10 (”gör likadant med
deriveringsregler i ma3c, här behöver mycket mängdträning”). Den första omgången beskrivs i
`MA3_DERIVERINGSREGLER_2026-12-10.md`.

Området `deriveringsregler` (mato1, kapitel 2) hade 111 kort. Omgången lägger till 32 nya kort, 2.1730–2.1761, med
`tillagd` ”ma3 deriveringsregler 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området
143 kort. Inga svar och inga frågetexter upprepar ett annat kort i området.

## Innehåll

- **Mängdträning på nivå 1:**
  - polynom som \(7x^3\), \(x^2-9x+4\), \(4x^5-x^3\), \(1-x^4\) och \(2x+x^2+x^3\);
  - funktionen \(g\);
  - \(\frac{x^3}{6}\);
  - höjden \(h(t)=20t-5t^2\);
  - derivatans värde i en punkt;
  - ett flerval om vilken funktion som har derivatan \(2x\).
- **Nivå 2:**
  - \(\sqrt x+x\), \(\frac{2}{x^2}\);
  - produkter och kvoter som skrivs om först: \(x(4-x)\), \((x+4)(x-1)\) och \(\frac{6x^3+x^2}{x}\);
  - \(f'(4)\) för \(10\sqrt x\), \(f'(0{,}5)\) för \(\frac{1}{x^2}\);
  - marginalkostnad \(K'(350)=17\) kr med tolkning;
  - hastighet \(s'(2)=24\) m/s;
  - Alex fel när \(6\sqrt x\) deriveras.
- **Nivå 3:**
  - \((x^2+1)^2\) utvecklas först, eftersom kedjeregeln hör till Ma4;
  - när \(f'(x)=f(x)\);
  - när \(f'(x)=-9\), med pq-formeln;
  - \(a\) ur \(f'(4)=5\);
  - tangentens ekvation \(y=x-2\).
- **Nivå 4–5:**
  - \(a\) och \(b\) ur två derivatavärden;
  - punkter där tangenten är parallell med \(y=27x\);
  - \(f'(2)\) för \(x^n\) när \(f'(1)=6\);
  - tangenter från en punkt utanför \(y=x^2\);
  - en andragradsfunktion ur \(f(0)\), \(f'(0)\) och \(f'(2)\).

## Regler

- Varje facit har minst en rubrik med en formel eller regel. Ekvationerna löses med pq-formeln och nollproduktmetoden.
- **Miniräknare:**
  - Symbolisk derivering är tillåten med räknare.
  - Derivatans värde i en punkt räknas utan räknare.
  - Undantag: marginalkostnaden har räknare, eftersom \(0{,}04\cdot350\) räknas med räknare.
- Svaret \(y=x-2\) använder svarsformatet `uttryck`, som de 44 tidigare tangentkorten i mato1.
- Inga FORBJUDET-ord, ingen `kgInstruktion`, och validatorn har inga anmärkningar. Omgången har inga figurer.

## Granskning

Alla 32 kort är renderade och lästa, med fråga, ledtråd, flervalskommentarer och facit.

Ändringar under granskningen:

- Ett frågeord stod på FORBJUDET-listan (”ges av”) och ändrades till ”Bestäm \(g'(x)\) då …”.
- Svaret \(a=12\) fanns redan i området, så villkoret ändrades till \(f'(4)=5\), som ger \(a=20\).

## Filer

- **Byggskript:** `tools/bygg-ma3-deriveringsregler-2-2026-12-10.py`, som kontrollerar derivatorna numeriskt.
- **Test:** `tools/ma3-deriveringsregler-2-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test jämför derivatorna med en numerisk derivata och kontrollerar alla lösningar.
  - Kunskapsgymmets test rättar polynomsvar, talsvar, lösningar och flerval med appens funktioner.
  - För svar med rötter, \(t\) och tangentens ekvation kontrolleras bara formatet.
