# Ma2 faktorisering: påfyllnad 2026-12-10 (omgång 27)

Omgång 27 i den löpande Ma2-påfyllnaden och den första av två omgångar på faktorisering som användaren bad om 2026-12-10
(”två viktiga begrepp som kräver mycket träning”, efter två omgångar på räta linjens ekvation, senast
`agent/MA2_RATA_LINJEN_2_2026-12-10.md`).

Området `faktorisering` (Ma2a/2b/2c, kapitel 1) hade 50 kort. Omgången lägger till 32 nya kort, 1.1433–1.1464, med `tillagd`
”ma2 faktorisering 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 82 kort. Två kort har en
figur (areamodeller).

## Innehåll

- Bryta ut den största gemensamma faktorn (\(6x+18\), \(x^2-5x\), \(9a^2+6a\)), konjugatregeln baklänges (\(x^2-49\), \(25-y^2\))
  och kvadreringsreglerna baklänges (\(x^2+12x+36\), \(4x^2-20x+25\)).
- Faktorisera i flera steg: \(5x^2-45\), \(x^3-10x^2+25x\), \(x^4-16\) och \(3x^3-12x^2-15x\).
- Faktorisera med nollställen: \(x^2-2x-15\) med givna nollställen och \(x^2+7x+12\) via pq-formeln.
- Nollproduktmetoden: \(x(x+4)=0\), \(x^2+9x=0\), \(x^2-100=0\), \(6x^2=30x\) (dela inte med \(x\)), \(9x^2-4=0\),
  \((2x-1)(x+5)=0\), dubbelroten i \(x^2-6x+9=0\), \(x^3-6x^2+9x=0\) och \((x+1)^2=4(x+1)\).
- Räkna smart: \(102^2-98^2\) och \(\frac{88^2-12^2}{100}\). Flerval: rätt faktorisering av \(x^2-16\) och vilket uttryck som
  är fullständigt faktoriserat.
- Areamodeller: rektangelns längd när arean är \(x^2+3x\) och en platta med bortskuret hörn (\(x^2-4\)).
- Nivå 4–5: gruppering i \(x^3-x^2-4x+4=0\), \(k\) så att \(x-7\) är en faktor, för vilka heltal \(n^2+2n-8\) är ett primtal och
  \((x^2-4)^2-(x+2)^2=0\).

## Regler som har följts

- Varje facit har regeln utskriven i en rubrik (bryta ut, konjugat- och kvadreringsreglerna baklänges, nollproduktmetoden,
  faktorisering med nollställen, pq-formeln). Inga FORBJUDET-ord, ingen `kgInstruktion`, inga upprepade svar eller frågetexter i
  området. Validatorn har inga anmärkningar. Ingen uppgift kräver räknare.
- Faktoriserade svar har `svarFormat: 'faktoriserat'` som de befintliga korten. Nivå 1-ekvationerna har ingen koefficient
  framför \(x^2\) och heltalsrötter.

## Granskning

Alla kort är renderade och lästa (fråga, figur, ledtråd och facit). Fallanalysen i 1.1463 delades upp på fyra rader för
mobilen. `granska-svg.js` ger inga fynd utöver bakgrundsrektangelns kantnotis.

## Filer

- **Byggskript:** `tools/bygg-ma2-faktorisering-2026-12-10.py`, som kontrollerar varje faktorisering numeriskt.
- **Test:** `tools/ma2-faktorisering-2026-12-10.test.js` i båda repona. Uppgiftslabbets test jämför varje faktorisering med
  originaluttrycket i fem punkter och sätter in varje lösning i ekvationen. Kunskapsgymmets test kontrollerar formatet för
  faktoriseringarna (rättningen kräver nerdamer) och rättar talsvar, lösningsmängder och flerval med appens funktioner.
