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

## Enskilda fristående delar i Fy1 (inlagt 2026-12-17)

Fortsättning på 8.5 (Claude Code, Opus 5.5). Där bara **en** del, ofta en begreppsfråga sist, inte använder
inledningens data, ska den delen lyftas ur kedjan medan de andra fortsätter som a → b → … . Det kräver en ny
flagga per del, `spelDelar[].kgFristaende: true`, som Kunskapsgymmets `kedjaSyskon` läser.

**Inlagt 2026-12-17** (schemalagd kontroll, Claude Code): fas 2 hade släppt `index.html` och ingen session hade committat i `uppgifter.js` på flera timmar. Patchen gick att lägga på oförändrad, byggskriptet gav 23 ändringar i 23 uppgifter, webbläsarkontrollen godkände alla 23 kort (kedjorna kvar, till exempel 9.111: a, b, d, e), `kg-sjalvrattning-kontroll` gav 94 kort och 0 fel, och skärmbilden av 8.139c på mobil är läst. Nytt regressionstest: `tools/fristaende-del-2026-12-16.test.js` (urvalet, ingen inledning i delarna, 8.139c och 9.56c, flaggan i `kedjaSyskon`). De 179 testerna som läser `uppgifter.js` ger samma resultat före och efter (17 faller före och efter: saknad sympy, Chrome-sökväg och äldre textkrav).

Ursprunglig plan: under arbetet markerade två andra sessioner precis de filer som ändringen rör: fas 2 arbetar i
Kunskapsgymmets `index.html` och fas 4 (Codex) i `uppgifter.js`. Därför är ändringen förberedd och provad lokalt,
men inte committad i någon av filerna. Lägg in den när båda raderna i lägestabellen är fria:

1. `git apply` med `granskning/2026-12-16/kg-fristaende-del.patch` i Kunskapsgymmet (sju rader i
   `kedjaSyskon`: en flaggad del ger tom kedja, och syskonens kedja filtrerar bort flaggade delar). Om
   `kedjaSyskon` har ändrats under tiden: gör samma ändring för hand.
2. `python tools/bygg-fy1-fristaende-del-2026-12-16.py` (kontroll), sedan `--skriv`. Skriptet kontrollerar att
   varje dels gamla `t` är inledningen plus frågan, och att inget annat än `t` och flaggan ändras.
3. `node tools/fristaende-del-2026-12-16.browser.cjs`, `kg-sjalvrattning-kontroll.cjs` för de 23 korten,
   synka `uppgifter.js`, höj `BANK_VERSION`, logga och committa båda repona.

**Urval (23 delar, för hand ur `granskning/2026-12-16/fristaende-delkort.md`):** 8.8d, 8.32b, 8.54d, 8.60c,
8.69c, 8.93d, 8.95c, 8.105d, 8.139c, 8.162c, 8.164c, 8.168b, 9.1c, 9.15c, 9.26b, 9.49b, 9.56c, 9.67b, 9.72c,
9.91c, 9.92c, 9.111c och KG-FY1-BP-04b. Varje del är läst med inledning, facit, ledtråd och kommentarer: frågan
går att besvara utan inledningens tal och figur, och inget i delen avslöjar en annan dels svar. 21 delar har
redan en fristående fråga efter inledningen, och den blir hela texten. Två delar får en egen kort inledning:

- 8.139c hade ingen egen text och visade 220 Ω, 330 Ω och 9,0 V. Ny text: ”Två resistorer är parallellkopplade.
  Varför blir ersättningsresistansen mindre än den minsta enskilda resistorn?”
- 9.56c (”ett liknande PET-ämne i stället”) behöver fluor-18 och transporten men inte 20 GBq och klockan 09:00.
  Ny text: ”Fluor-18 för PET-undersökningar har halveringstiden 110 minuter. Det framställs i en anläggning och
  transporteras sedan till sjukhuset.” följt av den gamla frågan.

**Inte med:** 8.37c (texten visar svaren på a och b, 14,7 Wh och 14,8 Wh). 8.23c, 8.23d, 8.29a, 8.67b, 8.68a,
8.71a och 8.121a behöver inledningens tecken, figur eller situation. 9.65c och 9.73c lämnas till en senare
genomgång.

**Lokal kontroll (återställd efteråt, `cmp` mot kopian):** skriptet gav 23 ändringar i 23 uppgifter. Webbläsar-
kontrollen godkände alla 23 kort på mobil och dator: inget flaggat kort ingår i en kedja, inget visar
inledningen, och kedjorna finns kvar (till exempel 9.111: a, b, d, e). Där bara en del blir kvar (8.32,
8.168, 9.26, KG-FY1-BP-04) visas den som ett vanligt eget kort. Skärmbilderna av 9.56c och 8.139c på mobil är
lästa.
