# Ma2 grafisk lösning av ekvationssystem: påfyllnad 2026-12-10 (omgång 35)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter (användarens ”fortsätt”). `grafisk_losning_ekvationssystem`
(Ma2 kapitel 1, `kurs` 2a, 2b och 2c) hade 53 kort. Omgången lägger till 32 nya kort, 1.1625–1.1656, med `tillagd`
”ma2 grafisk lösning 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 85 kort.

| Delmoment | Nya kort |
|---|---|
| Avläsa skärningspunkt | 11 |
| Tolka grafisk lösning | 16 |
| Grafisk lösning med digitalt verktyg | 5 |

## Innehåll

- **Avläsning i grafer:**
  - skärningspunkter med positiva och negativa koordinater;
  - linjerna \(y=-3\) och \(x=-1\), som är parallella med var sin axel;
  - rutnät med steget 0,5;
  - ekvationer på formen \(ax+by=c\);
  - tre linjer där bara två ingår i systemet;
  - en värdetabell i stället för en graf.
- **Tolkning:**
  - vilken punkt som uppfyller båda ekvationerna (flerval);
  - ekvationen \(0{,}5x+1=4\) och \(f(x)=g(x)\) ur grafer;
  - vad man läser av när en ekvation löses grafiskt (flerval);
  - linjen genom origo som går genom skärningspunkten.
- **Sammanhang:** taxi, Anna och Bo som möts, och tre gymkort där man ska avgöra från hur många besök C är billigast.
- **Nivå 3–5:**
  - exakt skärning ur linjernas ekvationer, där linjerna går genom markerade rutpunkter;
  - parallella linjer;
  - triangelarean mellan två linjer och \(y\)-axeln;
  - parabel och linje som skär varandra eller tangerar, där facit har pq-formeln som alternativ;
  - triangelarean 9 med två möjliga värden på \(a\).
- **GeoGebra** (taggen `geogebra`, alltid tillsammans med miniräknare):
  - decimala skärningar och ett system med bråklösning (tolerans 0,01);
  - laddstationer och två orters invånarantal;
  - en triangel som bildas av tre linjer.

## Figurer

Omgången har 20 grafer, ritade med `gr()` ur `bygg-ma2-bestamma-linjara-funktioner-2026-12-10.py`. Linjen \(x=-1\) ritas
som en mycket brant linje, så att axelns siffror flyttas undan från den. Efter den första renderingen flyttades etiketter som
låg på linjerna i 1.1625, 1.1628, 1.1632–1.1635, 1.1650, 1.1651 och 1.1653, och x-axeln förlängdes i 1.1629, 1.1634 och
1.1637 så att talet längst ut inte krockar med x.

granska-svg kördes 2026-12-10. Den hittade en verklig krock: talet 9 mot axelns y i 1.1625. y-axeln där går nu till 10.
De övriga fynden är texter mot rutnätets linjer, som saknar bredd, och bakgrundens kant.

## Regler

- Varje facit har minst en rubrik med en formel.
- Rätt flerval står aldrig först.
- Inga FORBJUDET-ord. Orden vågrät och lodrät är bortskrivna.
- Ingen uppmaning att använda GeoGebra i frågorna, och ingen `kgInstruktion`.
- Inga svar upprepar ett annat kort i området.
- Validatorn har inga anmärkningar.

## Granskning

Alla 32 kort är renderade och lästa, med fråga, figur, ledtråd, flervalskommentarer och facit. De ändrade figurerna är
renderade och lästa igen.

## Filer

- **Byggskript:** `tools/bygg-ma2-grafisk-losning-2026-12-10.py`.
- **Test:** `tools/ma2-grafisk-losning-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test kontrollerar metadata, regler, att texterna ligger inom figurerna och att varje svar är en
    skärningspunkt. Det räknar också areor och gymkortsgränsen.
  - Kunskapsgymmets test rättar talpar del för del, talsvar, mängder, uttryck och flerval med appens funktioner.
