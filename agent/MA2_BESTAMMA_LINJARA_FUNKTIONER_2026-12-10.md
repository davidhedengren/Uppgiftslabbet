# Ma2 bestämma linjära funktioner: påfyllnad 2026-12-10 (omgång 29)

Omgång 29 i den löpande Ma2-påfyllnaden. Efter de två dubbelrundorna på räta linjens ekvation och faktorisering var
`bestamma_linjara_funktioner` det tunnaste området (51 kort), om man räknar bort programområdena, VVS och speciella
ekvationssystem, som användaren har valt bort.

Omgången lägger till 32 nya kort, 1.1497–1.1528, med `tillagd` ”ma2 bestämma linjära funktioner 2026-12-10”: nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 83 kort. De tre delmomenten fick 10–11 kort var.

## Innehåll

- **Två punkter:** linjen genom två punkter, med en punkt på \(y\)-axeln, ur en graf med två utritade punkter och ur
  skärningarna med axlarna. Ett kort frågar bara efter \(k\), och ett flerval gäller linjen genom \((0,\ 4)\) och \((2,\ 0)\).
  Tre punkter på samma linje, och \(a\) när punkterna är \((2,\ a)\) och \((a,\ 8)\).
- **Villkor:** givet \(k\) och en punkt, \(f(0)\) och \(f(2)\), en parallell linje genom origo och vinkelräta linjer.
  Linjen \(y=kx+5\) genom en punkt, \(f(1)+f(3)=2\) och \(f(5)=10\), triangeln med arean 12 mellan \(y=kx+6\) och axlarna,
  \(f(2x)=2f(x)+5\) och en linje som delar en triangel i två lika stora delar (medianen).
- **Modeller:** gymkostnad, en pool som fylls, ett hyrsläp, en tabell, en tank som töms (graf, \(V(t)\)), en fjäder, ett
  flygplan som stiger, ett sms-abonnemang (flerval), en bensintank, två taxibolag och två ljus.

## Regler och granskning

- Formeln står i en rubrik i varje facit. Inga FORBJUDET-ord (”markerade” ändrades till ”punkterna”), ingen `kgInstruktion`,
  inga upprepade svar i området. Validatorn har inga anmärkningar. Kort 1.1501 hade först samma frågetext som 1.1086 i ett
  annat område och skrevs om.
- Alla kort är renderade och lästa. I triangelfiguren (1.1528) flyttades etiketten ”y = −x + 7” bort från linjen, och de
  negativa skalsiffrorna togs bort. `granska-svg.js` visar bara rutlinjer och bakgrundsrektangeln.
- Svaret \(V(t)=-15t+120\) har variabeln \(t\), som flera Ma1-kort (till exempel \(V(t)=300-18t\)). Appen rättar sådana svar
  med nerdamer. Kunskapsgymmets test kontrollerar därför bara formatet för det kortet, eftersom testets ersättning för nerdamer
  bara klarar \(x\).

## Filer

- **Byggskript:** `tools/bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py`, med grafverktyget `gr()` från
  räta-linjen-omgångarna.
- **Test:** `tools/ma2-bestamma-linjara-funktioner-2026-12-10.test.js` i båda repona. Uppgiftslabbets test kontrollerar att
  varje ekvation går genom rätt punkter och räknar om alla talsvar. Kunskapsgymmets test rättar ekvationer, talsvar och flerval
  med appens funktioner.
