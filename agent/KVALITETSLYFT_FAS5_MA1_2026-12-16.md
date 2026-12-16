# Kvalitetslyftet fas 5 i Ma1a (2026-12-16)

Redaktionell granskning av Ma1a i `uppgifterma1.js`, område för område i planeringens ordning (kapitel 3 först:
procent, förändringsfaktor, upprepade förändringar, index, ränta, amortering, potensregler). Varje område läses som ett
träningspass: språk som i en lärobok, variation, realistiska sammanhang och lösningar som förklarar. Svaren räknas om
för hand; texter ändras bara där de gör uppgiften sämre för eleven.

## Område `procent` (Procentuella förändringar och jämförelser, 57 uppgifter)

Bygg: `tools/bygg-fas5-ma1-procent-2026-12-16.py --skriv` (16 uppgifter). Test:
`tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js`.

| Id | Före | Efter |
|---|---|---|
| 3.548 | provvariant av uppgift 22, samma fråga som originalet (”hur många procent skatt”) | lön efter skatt: 28 000 kr, 23 % skatt → 21 560 kr |
| 3.549 | som ovan | baklänges: 24 000 kr efter 25 % skatt → lön före skatt 32 000 kr |
| 3.551 | provvariant av uppgift 24, samma fråga som originalet (”vad betalar familjen”) | avdraget jämfört med hela priset: 6 000/80 000 = 7,5 % |
| 3.552 | som ovan | baklänges: betalade 62 000 kr, utan avdrag 65 000 kr, 20 % avdrag → arbetskostnad 15 000 kr |
| 3.79, 3.445, 3.446, 3.447, 3.69 | ”En vara kostar …”, ”Ett pris sänks …”, två jackor i följd | diskmaskin, gymkort, hörlurar, skor och jeans; svaren oförändrade |
| 3.449, 3.450 | ”Ett antal ökar från 60 till 75.” | skolkör och innebandylag; 3.450 har fått en kontroll om fel jämförelsegrund |
| 3.235–3.237, 3.239 | ”Andelen ökar från 30 % till 38 %.” | cyklister, fast telefon, ekologiska varor, dieselbilar; svaren oförändrade |
| 3.200 | ”Hur många elever är det?” | ”Hur många elever är närvarande?” |

- Lärarens original (3.547 och 3.550) står kvar. Varianterna har `kallaProv` kvar men prövar nu andra steg i samma
  tillämpning: framåt, baklänges och jämförelse med rätt helhet.
- Ledtråden ”Procent betyder hundradelar. Delen = andelen · det hela.” passade inte på procentuella förändringar. Den är
  ersatt med en fråga för just uppgiften i 3.445, 3.446, 3.447, 3.449 och 3.450.
- Lösningarna i de ändrade uppgifterna följer FACITMALL med rubriker för just uppgiften och kontroll där den tillför något.
- Lämnat: drillen 3.440–3.444 och 3.22 (mängdträning på nivå 1), provuppgiften 8.01 och problemlösningen på nivå 3–5,
  som redan har egna sammanhang och fullständiga lösningar.

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` på de 16 korten med godkända och underkända svar: inga fel. Svaret 8 på 3.551
  godtas, eftersom 7,5 avrundat till heltal är 8 och frågan inte anger precision (användarbeslut 2026-10-19).
- Kunskapsgymmets träningsvy med ledtråd och lösning på mobil och dator, utan sidfel. Skärmbilder av 3.548, 3.549,
  3.551, 3.552, 3.450, 3.237 och 3.447 är genomlästa (bland annat 3.551 och 3.552 på mobil).
- `tools/ma1-prov-varianter.test.js` kontrollerade de gamla svaren för varianterna av uppgift 24. Raden är ändrad till de
  nya frågorna och kontrollerar nu även uppgift 22.
- Validatorn: inga fynd för de ändrade uppgifterna. Tre äldre tester faller på samma sätt före och efter ändringen
  (`felrapporter-2026-10-23-1408` och `ma1-procent-villkor-2026-11-02`: `bankBildadresser is not defined`;
  `sprak-2026-11-17`: ”Välj ett alternativ” i 2.540 och 2.546). De rör inte detta område.

## Område `forandringsfaktor` (Förändringsfaktor, 44 uppgifter)

Bygg: `tools/bygg-fas5-ma1-forandringsfaktor-2026-12-16.py --skriv` (39 uppgifter). Test: samma testfil som ovan.

Det största problemet var lösningarna och ledtrådarna, inte uppgiftstexterna:

- 24 uppgifter hade samma mallfacit (”Förändringsfaktor: 1+p vid ökning och 1−p vid minskning …”, ”Förändringsfaktorns
  avvikelse från 1 är förändringen i procent”). Flera delkort hade bara svaret (”0,86”) eller en metodrad utan räkning
  som facit (3.100, 3.101, 3.103, 3.150, 3.158). Alla har nu en lösning med rubriker för just uppgiften, till exempel
  ”Telefonen behåller 82 % av sitt värde” eller ”Nu är reapriset, 1 088 kr, det gamla priset”.
- 3.471–3.481 hade samma ledtråd, även när den inte passade. 3.159 hade en ledtråd som gick åt fel håll. Alla har nu
  egna ledtrådar som pekar mot nästa tanke utan att ge svaret.
- 3.480 hade svarsraden ”500 k r”.
- 3.102 ber eleven lösa ekvationen grafiskt, men facit faktoriserade. Facit har nu grafen till \(y=q(1{,}5-0{,}5q)\)
  och linjen \(y=1\) med skärningspunkterna, och pq-formeln som alternativ.
- 3.32, 3.152 och 3.543 hade rubriken ”Steg 1” eller inga rubriker; de har fått rubriker som säger vad som görs.

Variation (nya tal, svaren omräknade):

| Id | Före | Efter |
|---|---|---|
| 3.153 | ”Ett pris multipliceras med 1,12” (samma som 3.159 a och 3.240) | medlemsavgift · 1,04 → 4 % |
| 3.240 | faktorn 1,12 | tåglinje, 1,19 → 19 % |
| 3.241 | faktorn 0,93 (samma som 3.159 b) | koldioxidutsläpp, 0,97 → 3 % |
| 3.242 | 1,006 (omvändningen av 3.476) | mjölkpris, 1,015 → 1,5 % |
| 3.473 | 1,35 (omvändningen av 3.157) | ”1,42 gånger så många cyklar” → 42 % |
| 3.474 | 0,94 (omvändningen av 3.33) | 0,92 → 8 % |
| 3.475 | 150 % (samma som 3.158 c) | 120 % → 2,2 |

Nya sammanhang med oförändrade svar: 3.29 (mobiltelefon), 3.151 (busskort), 3.157 (kaffe), 3.243 (fåglar vid en sjö),
3.481 (glassförsäljning), 3.479 (tröja), 3.480 (årskort i simhallen), 3.30 (skidskor), 3.31 (vinterkängor), 3.100
(elcykel), 3.103 (konsertbiljett) och 3.154 (badrumsrenovering). 3.31, 3.100, 3.154, 3.479 och 3.480 har fått `kr` som
svarsenhet, och delkortet 3.100 b får priset före höjningen i sin fråga.

Lämnat: rena övningar 3.05, 3.155, 3.158 och 3.184 (mängdträning på nivå 1–2), uppgiftstexterna i 3.28, 3.101, 3.150
och 3.159, och 3.682–3.685 och 8.07 (egna sammanhang och lösningar med rubriker). 3.159 b godtar −7 men inte 7, som
tidigare. En instruktion om minustecken provades men togs bort (användarbeslutet 2026-11-17 om ”tecken”).

Kontroller:
- `tools/kg-sjalvrattning-kontroll.cjs` på hela området (73 kort) med godkända och underkända svar: inga fel.
- Träningsvyn med ledtråd och lösning på mobil och dator för 12 kort, utan sidfel. Genomlästa: 3.102 a (grafen), 3.30 b,
  3.159 b.
- Validatorn: inga fynd i området. Den hittade först att 3.474 och 3.481 var nästan likadana; 3.481 fick ett sammanhang.
- Äldre tester som nämner området: samma resultat före och efter (två fel i `sprak-2026-11-17` och
  `felrapporter-2026-10-23-1408` fanns redan före ändringen).
