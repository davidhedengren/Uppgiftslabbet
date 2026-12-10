# Ma2 räta linjens ekvation, andra omgången: påfyllnad 2026-12-10 (omgång 26)

Omgång 26 i den löpande Ma2-påfyllnaden och den andra av två omgångar på räta linjens ekvation som användaren bad om
2026-12-10 (föregående: `agent/MA2_RATA_LINJEN_2026-12-10.md`). Därefter följer två omgångar på faktorisering.

Området `rata_linjens_ekvation` (Ma2a/2b/2c, kapitel 1) hade 82 kort. Omgången lägger till 32 nya kort, 1.1401–1.1432, med
`tillagd` ”ma2 räta linjen 2 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 114 kort.
3 kort har en graf eller figur och 1 har en tabell. Frågeformerna skiljer sig medvetet från omgång 25.

## Innehåll

- Skärning med \(y\)-axeln och \(x\)-axeln i grafer (\(-5\) och \(-14\)), skärningspunkter med axlarna för \(2x-5y=10\).
- Flerval: brantast linje, avtagande linje och ekvationen för en linje genom två axelpunkter (\(k=-\tfrac23\)).
- Linje genom origo, linje med \(k=0\) (\(y=-6\)), tabell med negativ \(k\), \(5y=2x+10\) och \(\frac x4+\frac y2=1\).
- Sammanhang: batteri som laddas, Celsius och Fahrenheit, temperatur och höjd, husvagnshyra, intäkter och kostnader och två
  ljus som brinner (lika höga när och hur höga).
- \(\Delta y=k\cdot\Delta x\), skärningspunkt med decimalkoordinater, punkter på samma linje och parametrar.
- Nivå 4–5: triangel mellan en linje, \(y=x\) och \(y\)-axeln, parallella linjer med \(k=k^2-6\) (pq-formeln), mittpunkten
  mellan axelpunkterna och två linjer genom \((4,\ 2)\) som ger samma triangelarea (pq-formeln).

## Regler som har följts

- Varje facit har formeln utskriven i en rubrik. Inga FORBJUDET-ord (ett ”alltså” är bortskrivet före skrivning), ingen
  `kgInstruktion`, inga upprepade svar eller frågetexter i området. Validatorn har inga anmärkningar (två `mt(al(…))` som gav
  obalanserade `div` är rättade).
- Miniräknare bara i 1.1432. Fahrenheitkortet 1.1412 räknas utan räknare (\(1{,}8\cdot25=45\)).

## Figurgranskning

Alla kort är renderade och lästa (fråga, figur, ledtråd och facit). I 1.1424 flyttades etiketterna A och B bort från talet
\(-1\) och från punkten. `granska-svg.js` ger därefter bara varningar för text på de ljusa rutnätslinjerna och
bakgrundsrektangelns kantnotis.

## Filer

- **Byggskript:** `tools/bygg-ma2-rata-linjen-2-2026-12-10.py` (grafhjälpen `gr` från omgång 25).
- **Test:** `tools/ma2-rata-linjen-2-2026-12-10.test.js` i båda repona, uppbyggda som i omgång 25.
