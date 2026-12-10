# Ma2 faktorisering, andra omgången: påfyllnad 2026-12-10 (omgång 28)

Omgång 28 i den löpande Ma2-påfyllnaden och den andra av två omgångar på faktorisering som användaren bad om 2026-12-10.
Den första omgången finns i `agent/MA2_FAKTORISERING_2026-12-10.md`.

Området `faktorisering` (Ma2a/2b/2c, kapitel 1) hade 82 kort. Omgången lägger till 32 nya kort, 1.1465–1.1496, med `tillagd`
”ma2 faktorisering 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 114 kort.

## Innehåll

- Bryta ut: \(8x-12\) (faktorn 4, inte 2), \(3x^2+x\) (1 blir kvar), \(10ab-15b\), \(x^2y-xy^2\).
- Konjugatregeln och kvadreringsreglerna baklänges: \(4x^2-1\), \(81-x^2\), \(x^2-8x+16\), \(9x^2+30x+25\) och flerval för
  \(x^2+6x+9\). Ett kort frågar efter faktorn som saknas i \(x^2-25=(x-5)(\ \ )\).
- Flera steg: \(2x^3-50x\), \(2x^2-8x+8\), \(16x^4-1\) och \(x^4-5x^2+4\) med \(t=x^2\).
- Faktorisera med nollställen: avläsning av nollställena i en graf till \(x^2+x-12\), \(x^2-x-20\) med pq-formeln och en rektangel
  med arean \(x^2+9x+14\).
- Nollproduktmetoden: \((x-6)(x+1)=0\), \(x^2=11x\), \(x^2-64=0\), dubbelroten i \(x^2+14x+49=0\), \(16x^2=25\), \(4x^2+20x=0\),
  \(x^3=49x\) och \(x(x-3)=2(x-3)\). Ett flerval handlar om felet att dela med \(x\).
- Räkna smart: \(75^2-25^2\) och \(1001^2-999^2\).
- Nivå 4–5: gruppering i \(x^3+2x^2-9x-18=0\), \(b\) så att \(x+3\) är en faktor, \(a\) och \(b\) i \(x^3+ax^2+bx\) med givna
  nollställen och \(k\) så att \(x^2+kx+36=0\) har exakt en lösning.

## Regler och granskning

- Formeln eller regeln står i en rubrik i varje facit. pq-formeln, inga FORBJUDET-ord, ingen `kgInstruktion`, inga upprepade svar
  eller frågetexter i området (rektangelkortet fick nya tal när svaret krockade med den saknade faktorn). Validatorn har inga
  anmärkningar.
- Alla kort är renderade och lästa. Två ledtrådar skärptes (1.1480, 1.1482). I grafen i 1.1483 står siffrorna −4 och 3 ovanför
  axeln vid nollställena, på den sida där kurvan inte går, och −12 är utelämnad vid vertex. `granska-svg.js` ger bara
  bakgrundsrektangeln och en rutlinje vid axelns x.

## Filer

- **Byggskript:** `tools/bygg-ma2-faktorisering-2-2026-12-10.py`, som kontrollerar faktoriseringar och rötter numeriskt.
- **Test:** `tools/ma2-faktorisering-2-2026-12-10.test.js` i båda repona. Kunskapsgymmets test kontrollerar formatet för
  faktoriseringar och rättar uttryck, talsvar, lösningsmängder och flerval.
