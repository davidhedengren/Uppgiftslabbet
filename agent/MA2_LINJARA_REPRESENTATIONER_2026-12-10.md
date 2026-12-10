# Ma2 linjära representationer: påfyllnad 2026-12-10 (omgång 32)

Användaren bad 2026-12-10 att ekvationssystem med tre obekanta hoppas över och att påfyllnaden fortsätter med nästa tunna
område. Det blev `linjara_representationer` (Ma2 kapitel 1, `kurs` 2a, 2b och 2c), som hade 52 kort.

Omgången lägger till 32 nya kort, 1.1529–1.1560, med `tillagd` ”ma2 linjära representationer 2026-12-10”: nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 84 kort. Delmomenten är jämnt fördelade:

| Delmoment | Antal kort |
|---|---|
| Från tabell till formel | 11 |
| Växla mellan text, graf och formel | 11 |
| Räta linjer i grafer | 10 |

## Innehåll

- **Tabell → formel:**
  - tabeller med steget 1, steget 2 och olika steg;
  - ett saknat värde;
  - \(y\) när \(x=50\);
  - bensin i en tank;
  - två saknade värden \(a\) och \(b\);
  - fast avgift för tröjtryck;
  - \(a\) ur \(f(1)=a\), \(f(3)=11\) och \(f(7)=2a+1\).
- **Text ↔ formel:**
  - parkering, ljus, hantverkare, frys, flygplan och sjönivå;
  - tolkning av \(k\) i \(y=45-0{,}6x\);
  - värdetabell som flerval;
  - abonnemang med formel mot tabell;
  - hyrbil;
  - två sparplaner (graf mot formel);
  - bil och buss som möts (graf mot formel).
- **Grafer:**
  - avläsning;
  - ekvation ur graf, även med \(k=\frac23\);
  - flerval om vilken ekvation grafen har;
  - cyklistens fart;
  - en växts höjd;
  - för vilka \(x\) som \(y>2\);
  - två tunnor som når samma mängd utanför figuren;
  - nollställe utanför figuren;
  - exakt skärningspunkt \(\left(\frac53,\ \frac83\right)\) mellan två linjer.

12 kort har figurer, som är byggda med samma `gr()` som i omgång 29. Talen på axlarna täcks aldrig av en linje.

## Regler

- Varje facit har minst en rubrik med en formel, till exempel \(k=\frac{\Delta y}{\Delta x}\), \(y=kx+m\) eller att
  sätta uttrycken lika.
- **Miniräknare:** inga kort har räknare, utom tröjtrycket (1.1556), där \(\frac{975}{15}\) räknas med räknare.
- Skärningspunkten i 1.1558 har toleransen 0,01, så att avrundade decimalsvar godtas.
- Inga FORBJUDET-ord och ingen `kgInstruktion`. Inga svar och inga frågetexter upprepar ett annat kort i området.

## Granskning

Alla kort är renderade och lästa, med figur, ledtråd, flervalskommentarer och facit.

Ändringar under granskningen:

- **Samma frågetext som 1.1086:** frågorna i 1.1536 och 1.1545 skrevs om.
- **Graf med två tunnor (1.1552):**
  - Graferna blev högre, så att talen på \(y\)-axeln inte ligger för tätt.
  - Etiketterna A och B flyttades bort från linjerna.
- **1.1558:** etiketten 2 flyttades upp från \(x\)-axeln.
- **1.1545:** ledtråden upprepade frågan och skrevs om.

Validatorn har inga anmärkningar. `granska-svg` ger bara de kända harmlösa fynden: axeltexter vid rutnätslinjer med bredden noll och
bakgrundsrektangeln mot kanten.

## Filer

- **Byggskript:** `tools/bygg-ma2-linjara-representationer-2026-12-10.py`. Det hämtar `gr()` från omgång 29.
- **Test:** `tools/ma2-linjara-representationer-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test kontrollerar formlerna mot tabellernas och graferna punkter och räknar om alla talsvar.
  - Kunskapsgymmets test rättar formler i \(x\) och \(y\), talsvar, lösningar och flerval med appens funktioner.
  - För formler med \(K\), \(L\) och bråk kontrolleras bara formatet.
