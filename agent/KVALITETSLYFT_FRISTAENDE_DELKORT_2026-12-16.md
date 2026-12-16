# Fristående delkort utan överflödiga data (2026-12-16)

Användarens finslipning 2026-12-16, punkt 3 (hög prioritet): ”Ta bort överflödig information i fristående
deluppgifter. I kylskåpsfrågan 8.5c finns fortfarande uppgifter om elpris och effekt som eleven inte behöver.”
Session: Claude Code (Opus 5.5). Del av `agent/KVALITETSLYFT_2026-12-16.md`.

## Orsak

Kunskapsgymmet visar en uppgift med deluppgifter som en kedja a → b → c (`kedjaStarta`, `kedjaTbody`). Den
gemensamma inledningen, alltså de stycken som alla delkort börjar med, står överst i varje del. I 8.5 var det
”Ett kylskåp har effekten 120 W … 30 % av tiden. Elpriset är 2,5 kr/kWh.”, även i begreppsfrågan c om rummets
temperatur.

## Vad som gjordes (Fy1 8.5)

Bygg: `python tools/bygg-fy1-fristaende-delkort-2026-12-16.py --skriv`.

- 8.5 fick `kgFristaendeDelar: true`. Det är samma befintliga mekanism som AI-bankens minimax: `kedjaSyskon` ger då
  ingen kedja, och varje delkort visas för sig med sin egen `t`. Ingen kodändring i Kunskapsgymmet.
- Deltexterna har nu bara det som delen behöver:

  | Del | Före (efter inledningen) | Efter |
  |---|---|---|
  | a | 120 W, 30 %, elpris + ”Hur mycket elenergi används under 365 dagar?” | 120 W och 30 %, utan elpris |
  | b | 120 W, 30 %, elpris + ”Ett kylskåp använder 315,4 kWh under ett år. Vad kostar elen?” | ”Ett kylskåp använder 315,4 kWh under ett år. Elpriset är 2,5 kr/kWh. Vad kostar elen?” |
  | c | 120 W, 30 %, elpris + ”Vad händer med rummets temperatur om ett kylskåp lämnas igång med dörren öppen?” | ”Ett kylskåp står igång i ett rum, och dörren har lämnats öppen. Anta att ingen värme går ut genom rummets väggar eller fönster. Vad händer med rummets temperatur?” |

- Förutsättningen i c (ingen värme ut ur rummet) kommer från överlämningen `KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md`.
- Uppgiftslabbets text (`t`), `spelIntro`, `fraga`, facit, ledtrådar, alternativ, kommentarer, rättning och id:n är
  oförändrade. Kedjan a → b försvinner, men b hade redan sitt eget mellanresultat (315,4 kWh) och bär sig själv.

## Kandidater i övriga uppgifter

`node tools/bygg-fristaende-delkort-lista.js` skriver `granskning/2026-12-16/fristaende-delkort.md`. Listan visar
delar utan talsvar (flerval eller fritext) som inte använder något av inledningens tal: Fy1 34, Ma1 24, Ma3c 2,
Fy2 50, Ma2 14, Ma4 4 och Ma5 6. Listan är heuristisk och har inte massändrats. De flesta är begreppsfrågor sist i en
uppgift, till exempel Fy1 8.8d (hoprullad kabel), 8.93d (kortslutet batteri), 8.139c (ersättningsresistans) och
9.91c (åtgärder mot dos).

För de flesta av dem är `kgFristaendeDelar` på hela uppgiften för grovt, eftersom räknedelarna a → b ska stå kvar som
kedja (användarbesluten 2026-10-24 och 2026-11-27). Förslag: en flagga per delkort, till exempel
`spelDelar[].kgFristaende: true`, som tar bort just den delen ur kedjan (fem rader i `kedjaSyskon`). Delen visas då
med sin egen korta `t`. Ändringen görs i Kunskapsgymmets `index.html` när fas 2 inte längre arbetar där. Därefter går
man igenom listan för hand, uppgift för uppgift.

## Kontroller

- `tools/fristaende-delkort-2026-12-16.test.js`: 4 test (flaggan, data per del, oförändrad papperstext och rättning,
  att Kunskapsgymmet hoppar över kedjan). Testet går igenom.
- `tools/fristaende-delkort-2026-12-16.browser.cjs`: går genom `kedjaSyskon` och `kedjaStarta` som när passet väljer
  kortet. 8.5a–c visas utan kedja och med rätt data på mobil och dator. Mot banken före ändringen faller kontrollen
  (”8.5a: kortet ingår fortfarande i en kedja”). Skärmbilderna av 8.5b och 8.5c är lästa, och 8.5c är sparad som
  `granskning/2026-12-16/fas4/fristaende-mobil-8.5c.png`.
- `kg-sjalvrattning-kontroll.cjs fy1 … 8.5`: 4 kort, 0 fel. Fas 4-kontrollen för 8.5c går också igenom.
- Validatorn är oförändrad. Berörda äldre tester (`fysik1-eleffekt-facit`, `fysik1-kopplingar`, fas 4-testet,
  `granska-uppgifter`, `variantnyckel`) ger samma resultat före och efter, och alla går igenom.
