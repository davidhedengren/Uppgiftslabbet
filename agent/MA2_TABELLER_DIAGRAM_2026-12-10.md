# Ma2 tabeller och diagram: påfyllnad 2026-12-10 (omgång 36)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `tabeller_diagram` (Ma2 kapitel 4, `kurs` 2a, 2b och 2c) hade
53 kort. Omgången lägger till 32 nya kort, 4.2166–4.2197, med `tillagd` ”ma2 tabeller diagram 2026-12-10”: nivå 1: 12,
nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 85 kort.

| Delmoment | Nya kort |
|---|---|
| Avläsa tabeller och diagram | 14 |
| Procent och jämförelser i tabeller och diagram | 18 |

## Innehåll

- **Diagramtyper:** stapeldiagram (enkelt, grupperat, staplat och med negativa staplar), linjediagram med en och två
  linjer, histogram, cirkeldiagram (ett och två bredvid varandra) och liggande 100 %-staplar.
- **Tabeller:** tidtabell, frekvenstabeller, korstabeller, avståndstabell, prislista och en tabell med andelar.
- **Nivå 1:** avläsning och skillnad, största värde, restid över hel timme, delen av en budget, ”högst ett”, vilken
  förening som har fler pojkar (flerval), andel ja-röster, när två plantor är lika höga, klasser i ett histogram,
  andel ur en sektorvinkel, summa i en korstabell och antal ur en procentstapel.
- **Nivå 2:** procentuell prisökning när y-axeln börjar på 400, procentenheter och procent i samma uppgift, en del av
  en staplad stapel, andel av en delgrupp, avståndstabell, det hela ur delen och andelen, medelvärde ur en
  frekvenstabell, medianens intervall i ett histogram (flerval), lägsta kilopris (flerval) och vilken vara som ökade
  mest i procent.
- **Nivå 3:** andelen cyklister på två skolor med olika storlek (inte medelvärdet av procenten), saknat värde ur ett
  medelvärde, en rubrik om halverade olyckor med en axel som börjar på 40 (flerval), cykelstölder per 1 000 invånare
  och medelålder ur ett histogram med klassmitter.
- **Nivå 4:** andel av alla som valde idrott som går i år 2, förändringsfaktorer ur ett diagram över procentuella
  ändringar (inte summan av procenten) och en ny sektorvinkel när kassan ökar.
- **Nivå 5:** en ekvation för andelen unga ur andelar i delgrupperna och totalt, och index tillsammans med minskad
  förbrukning (kostnaden och minskningen i procent).

## Figurer

Omgången har 20 figurer, ritade med hjälpfunktionerna i byggskriptet (`Ram`, `stapel`, `staplad`, `linjed`, `histogram`,
`cirkeld`, `tva_cirklar` och `procentstaplar`). Cirkelsektorerna är polygoner, inte SVG-bågar. Värden som ska läsas av
ligger på rutnätets linjer eller mitt emellan dem (fina linjer var 1), och staplar med procent har värdet utskrivet.
Efter den första renderingen ändrades planta A i 4.2173 så att linjerna korsar varandra tydligt, histogrammet i 4.2174
fick klassgränserna 2,0, 3,0 och 4,0, och 100 %-staplarna i 4.2193 fick större marginaler så att ”100 %” och
”År 1 (240 elever)” ryms.

granska-svg kördes ensam 2026-12-10 (en körning samtidigt som en annan Chrome-process avbröts). Verkliga fynd som
åtgärdades: etiketten ”6 %” i 4.2169 gick över sektorgränsen (små sektorer har nu etiketten längre ut och mindre text),
y-axelns 0 krockade med den första klassgränsen i histogrammen 4.2174 och 4.2192 (nollan tas bort där) och x-axelns 10
krockade med ”tid (veckor)” i 4.2173 (mer plats under axeln). De övriga fynden är tal mot rutnätslinjer utan bredd och
bakgrundens kant.

## Felrapporter samma dag (Kunskapsgymmet 2026-12-10 10:57)

- **Ma2 4.2070:** tabellen med relativa frekvenser står nu på höjden, så att den inte bryts fult på mobilen.
- **Fy1 8.636:** Kunskapsgymmet godtar nu en tid i flera enheter, som ”2 h 24 min”, när svaret är en tid i h, min eller s
  (`delSvarRatt` i index.html). Facit säger ”2,4 h, det vill säga 2 h 24 min”.
- **Ma4 3.58:** området mellan kurvan och x-axeln är skuggat och utpekat i texten, kurvans etikett är flyttad och facit
  följer FACITMALL. Svaret 1088π/15 är oförändrat.
- **Ma2 2.1002:** redan granskad utan fel och utan kommentar; inte ändrad.

Skript: `tools/sprak/felrapporter_2026-12-10_1057.py`. Test: `tools/felrapporter-2026-12-10-1057.test.js` i båda repona.

## Regler

- Varje facit har minst en rubrik med en formel, till exempel andel = delen/det hela eller procentuell ändring.
- Rätt flerval står aldrig först.
- Inga FORBJUDET-ord och ingen `kgInstruktion`. Texterna följer stilguiden (”I tabellen visas …”).
- Avrundade svar (42,4 % och 51,7 %) har toleransen 0,05 och godtas med fler och färre decimaler.
- Miniräknare är tillåten där kortet kräver division eller procenträkning, inte vid ren avläsning.
- Inga svar upprepar ett annat kort i området. Validatorn har inga anmärkningar på de nya korten.

## Granskning

Alla 32 kort är renderade och lästa, med fråga, figur, ledtråd, flervalskommentarer och facit. De ändrade figurerna är
renderade och lästa igen.

## Filer

- **Byggskript:** `tools/bygg-ma2-tabeller-diagram-2026-12-10.py`.
- **Test:** `tools/ma2-tabeller-diagram-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test kontrollerar metadata, regler, att texterna ligger inom figurerna och räknar om varje svar
    från uppgiftens data.
  - Kunskapsgymmets test rättar talsvar med och utan enhet, avrundade procentsvar, ordnade svar och flerval med appens
    funktioner.
