# Ma2 räta linjens ekvation: påfyllnad 2026-12-10 (omgång 25)

Omgång 25 i den löpande Ma2-påfyllnaden; föregående omgång finns i `agent/MA2_GEOMETRISKA_BEGREPP_2026-12-10.md`. Användaren
valde 2026-12-10 att hoppa över programområdena och köra två omgångar var på räta linjens ekvation och faktorisering, ”två
viktiga begrepp som kräver mycket träning”. Detta är den första omgången på räta linjens ekvation.

Området `rata_linjens_ekvation` (Ma2a/2b/2c, kapitel 1) hade 50 kort. Omgången lägger till 32 nya kort, 1.1369–1.1400, med
`tillagd` ”ma2 räta linjen 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 82 kort.
7 kort har en graf och 3 har en tabell.

## Innehåll

- Läsa av \(k\) i grafer (även \(k=\tfrac23\)), \(k\) och \(m\) ur tabeller, skärningspunkt ur graf, punkter på linjen.
- Linjens ekvation ur två punkter, ur en punkt och \(k\), ur parallell eller vinkelrät linje, och skriva om \(y-6x=2\) och
  \(6x+3y=24\).
- Sammanhang: gymkort, ljus som brinner ner (vad \(k\) betyder), taxi (startavgift ur två resor), tank som töms och två
  mobilabonnemang.
- Flerval: vinkelrät linje, linje genom origo, betydelsen av \(k\) och om två linjer är vinkelräta.
- Nivå 3–5: parametrar för parallella och vinkelräta linjer, triangelns area mellan två linjer och \(x\)-axeln, skärningspunkt
  med en vinkelrät linje genom en punkt, tre linjer genom samma punkt (andragradsekvation med pq-formeln) och en linje genom
  \((2,\ 3)\) som bildar en triangel med arean 12 (dubbelrot).

## Regler som har följts

- Varje facit har formeln utskriven i en rubrik (\(k=\frac{\Delta y}{\Delta x}\), \(y=kx+m\), \(k_1\cdot k_2=-1\), \(k_1=k_2\),
  \(k_1x+m_1=k_2x+m_2\)). Inga FORBJUDET-ord (tre ”alltså” i första versionen är bortskrivna), ingen `kgInstruktion`, inga
  upprepade svar eller frågetexter i området (1.1369 och 1.1381 hade först samma text). Validatorn har inga anmärkningar.
- Ekvationssvaren har `svarFormat: 'uttryck'` som de befintliga korten; Kunskapsgymmets test visar att ”y = 2x + 7”,
  ”y=2,5x+3” och ”y=2.5x+3” godtas. Miniräknare bara i 1.1397 (\(99/0{,}75\)).

## Figurgranskning

Alla kort är renderade och lästa (fråga, figur, ledtråd och facit). Graferna använder `gr` från omgång 23: talen på axlarna
har vit kant och vit ruta när axeln står inne i bilden, och ett tal som en linje går igenom utelämnas. Efter första
renderingen flyttades linjeetiketterna i 1.1378, 1.1396 och 1.1398 bort från linjerna och talen, punktetiketten ”(5, 0)” i
1.1398 togs bort (punkten står i texten) och \(x\)-axeln förlängdes så att talet 6 inte krockar med axeltexten. I 1.1395 och
1.1396 ritas inte \(-1\) på \(y\)-axeln, eftersom det krockade med \(-1\) på \(x\)-axeln. `granska-svg.js` ger därefter bara
varningar för text på de ljusa rutnätslinjerna och bakgrundsrektangelns kantnotis.

## Filer

- **Byggskript:** `tools/bygg-ma2-rata-linjen-2026-12-10.py` (med `tools/ma2_omgang_hjalp.py`), som kontrollerar linjerna
  och svaren med `assert`.
- **Test:** `tools/ma2-rata-linjen-2026-12-10.test.js` i båda repona. Uppgiftslabbets test kontrollerar metadata,
  miniräknarflagga, regler, balanserade `div`, att figurernas texter och linjer ligger inom bilden, unika svar och texter och
  räknar om varje svar. Kunskapsgymmets test kontrollerar med appens rättningsfunktioner talsvar med och utan enhet, bråk,
  ekvationssvar, koordinater och flerval.
