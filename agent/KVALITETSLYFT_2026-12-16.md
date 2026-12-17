# Kvalitetslyft för Uppgiftslabbet och Kunskapsgymmet (beslut 2026-12-16)

Det här dokumentet är arbetsplanen för ett stort, flerstegs jobb. Det ska räcka för att en ny session kan
återuppta arbetet där förra sessionen slutade. **Läs hela dokumentet, och sedan `CLAUDE.md` och `agent/*.md` enligt
CLAUDE.md, innan du gör något.** Uppdatera lägestabellen och loggen sist i varje session.

## Bakgrund: användarens granskning 2026-12-16

Användaren gick igenom båda tjänsterna på mobil och dator, gjorde en maskinell genomgång av 27 664 matematik- och
fysikuppgifter och granskade utvalda exempel för hand. Granskningen gjordes i ett annat verktyg, och länkarna till den
(interaktiv granskning med före- och efterbilder, lista med uppgiftsnummer, lista med berörda kort) går inte att öppna
härifrån. Användaren kan skicka skärmbilder. **Spara mottagna skärmbilder i `granskning/2026-12-16/` med ett
beskrivande namn och lista dem nedan.** Allt som behövs ur granskningen står här.

### 1. Varför uppgifterna fortfarande känns AI-genererade

Upprepningar, konstruerade sammanhang och stereotypa formuleringar.

- **Samma uppgift med nya tal.** Ma1 3.459–3.463 (område `index`, nivå 2) har ordagrant samma text: ”En vara
  kostade 250 kr när KPI var 100. Nu är KPI 118. Vad borde varan kosta nu om priset har följt KPI?” med olika tal
  (250/100/118, 480/160/200, 36/120/150, 1 200/300/325, 75/250/330). Behåll mängdträningen, men variera vad eleven
  gör: beräkna nytt pris, beräkna ursprungligt pris, avgöra om en prisökning följer inflationen, tolka ett
  indexdiagram, granska någons påstående om prisutvecklingen.
- Användaren hittade **61 grupper med 203 uppgifter** där minst tre längre uppgiftstexter är likadana när talen
  bortses från. Det är kandidater för granskning, och långt ifrån alla behöver skrivas om. Listan finns inte i repot;
  fas 1 tar fram en egen lista med samma metod.
- **Konstruerade verklighetssituationer.** Ma3c 3.877: ”Vattennivån i en damm under ett dygn beskrivs av h(t) …
  h′(t) = (t − 3)(t − 4) cm/h.” Modellen ger att vattennivån stiger 28,8 m under ett dygn. Förslag: ”Vattennivån i en
  damm mäts under sex timmar. Efter \(t\) timmar ändras nivån med \((t-3)(t-4)\) cm/h. Efter hur lång tid övergår
  vattennivån från att sjunka till att stiga?” Samma matematik, naturligare fråga, rimligare modell.
- **Förutsägbart språk.** 477 Ma3c-uppgifter (`uppgiftermato1.js`) börjar med ”För funktionen …” (räknat
  2026-12-16). Korrekt, men mekaniskt när det upprepas. Nytt krav: läs 10–15 närliggande uppgifter tillsammans och
  bedöm variationen i hela serien (läggs in i `agent/SPRAKOMSKRIVNING_INSTRUKTION.md` i fas 1).

### 2. Kunskapsgymmet

- **Återkoppling vid fel svar.** ”Pröva sambandet för de givna villkoren.” förekommer 155 gånger i Fy1-banken
  (användaren räknade 73 spelbara kort). Exempel Fy1 8.5 c (kylskåpsdörren står öppen): om eleven svarar att köket
  blir kallare bör kommentaren vara ungefär ”Luften som strömmar ut är kall, men vart tar värmen vägen? Kylskåpets
  baksida avger både den värme som tas från luften och energin som kompressorn får från elnätet. Köket blir därför
  varmare.” Målet är att Kunskapsgymmet känns som en kunnig lärare. Andra generiska kommentarer, till exempel ”Se
  förklaringen i facit.”, ska också hittas.
- **Svarsfältet anpassas efter uppgiften.** I dag kan eleven få en värdetabell med fem frågetecken och fem separata
  svarsfält längre ned. Önskat: svar direkt i värdetabeller, svar direkt i lämpliga figurer, enheten tydligt bredvid
  svarsfältet, ett enklare matematiskt tangentbord som anpassas efter uppgiften, och färre element ovanför uppgiften
  på mobilen. Exempel: Ma1 2.550 b visar enheten minuter på tre ställen och knappar för bland annat π, imaginära tal
  och tomma mängden.
- **Bättre slumpning.** Användarens simulering: 100 pass med åtta uppgifter i Index, nivå 2, Ma1a.

  | Resultat | Nuvarande | Testförslag |
  |---|---|---|
  | Pass med minst två av de fem KPI-varianterna | 66 | 40 |
  | Pass med två varianter direkt efter varandra | 21 | 0 |

  Testförslaget kräver tre andra frågor mellan varianterna. Slumpningen ska ta hänsyn till uppgifts-id, sammanhang
  och lösningsmetod, även mellan olika träningspass.

### 3. Uppgiftslabbet: lärarens arbetsflöde

| Förbättring | Syfte |
|---|---|
| Gruppera liknande uppgifter | Visa ett exempel och en knapp för att öppna övriga varianter. |
| Varna för snarlika uppgifter | Säg till när övningsbladet redan har en nästan identisk fråga. |
| Renare uppgiftskort | Mer utrymme åt uppgiftstexten, administrativa knappar nedtonade. |
| Bättre mobilvy | Filtren i en öppningsbar meny, Mitt blad tillgängligt längst ned. I användarens test började den första uppgiftstexten över två mobilskärmar ned. |
| Förhandsvisning som elev | Visa hur uppgiften ser ut i Kunskapsgymmet, med deluppgifter och svarsfält. Förslag: en länk som öppnar uppgiften i Kunskapsgymmet, i stället för att bygga in Kunskapsgymmets visning i Uppgiftslabbet. |
| Varierat urval | Läraren väljer mellan mängdträning och ett mer varierat övningsblad vid slumpning. |

### 4. Användarens övergripande önskemål

Bedöm hur ett **helt övningsblad eller träningspass** känns för eleven, inte bara enskilda uppgifter. Där blir många
brister tydligare.

## Ordning (godkänd av användaren 2026-12-16)

Varje fas görs i en eller flera egna sessioner, med Opus (pedagogik, rättning och gränssnitt). En session tar en fas
eller en tydlig del av den och avslutar med commit, push och uppdaterad lägestabell.

1. **Variantnyckel och kvalitetskontroll** (grund för fas 3, 5 och 6).
   - Räkna fram en variantnyckel per uppgift och delkort: textmallen utan tal (samma idé som validatorns
     `VERY_SIMILAR_TEXT`), på sikt även metod (`familj`) och sammanhang. Spara den deterministiskt, till exempel i
     en egen fil per bank eller som fält som byggs av ett skript. Bestäm format i sessionen och dokumentera här.
   - Ta fram listan över mallserier (grupper med minst tre likadana längre texter), per bank och område, i
     `granskning/2026-12-16/mallserier.md` (eller `.json`). Jämför med användarens 61 grupper och 203 uppgifter.
   - Bygg ut `tools/granska-uppgifter.js` med flaggor för nya mallserier, samma inledning många gånger inom ett område
     (till exempel ”För funktionen …”), generiska kommentarer (”Pröva sambandet för de givna villkoren.”, ”Se
     förklaringen i facit.”) och, där det går, orimliga storlekar i modeller. Kontrollen **flaggar bara** och ändrar
     aldrig något (heuristiska fynd får inte massändras). Lägg till tester.
   - Lägg kravet på att läsa 10–15 närliggande uppgifter tillsammans i `agent/SPRAKOMSKRIVNING_INSTRUKTION.md` och
     `agent/KVALITETSKONTROLL.md`.
   - **Format (beslutat 2026-12-16, fas 1):** nyckeln räknas fram ur texten med `tools/variantnyckel.js` (Node och
     webbläsare, `window.Variantnyckel`) och sparas inte i bankerna, så att parallella språkomskrivningar aldrig gör
     den inaktuell. `nyckel(html)` = `v1-` + hash av textmallen; metoden är `familj`; sammanhang är inte byggt.
     `spelkort(u)` ger samma kort som Kunskapsgymmets `expandGameTask`. Listan byggs med
     `node tools/bygg-mallserier.js`. Detaljer: `agent/KVALITETSLYFT_FAS1_2026-12-16.md`.
   - **Pilotprov sist i fasen (användarbeslut 2026-12-16)**, så att användaren ser förbättrade uppgifter direkt och
     arbetssättet kan justeras innan fas 5:
     - **KPI-serien Ma1 3.459–3.463** (område `index`, nivå 2). Behåll mängdträningen men variera vad eleven gör, med
       användarens utkast (se Skärmbilder, flik 04) som utgångspunkt: beräkna det nya priset (3.459, till exempel
       jackan), räkna baklänges till det ursprungliga priset (3.460, årskortet), granska ett påstående om
       prisutvecklingen (3.461, Alis lunch, ”Motivera.”), och för 3.462–3.463 till exempel avgöra om en prisökning
       följer inflationen eller tolka ett index. Läs först de andra KPI-uppgifterna i området (3.469, 3.535, 3.634,
       3.635, 3.638, 3.642, 3.465, 3.467) så att de nya inte krockar med dem.
     - **Dammserien Ma3c 3.877, 3.888, 3.971, 3.980 och 3.1055.** Rimliga modeller (till exempel mätning under sex
       timmar i stället för ett dygn; räkna själv hur mycket nivån ändras) och olika frågor: när nivån går från att
       sjunka till att stiga, när den sjunker, och en variant med en graf över förändringshastigheten.
     - Id:n behålls. Varje ändrad uppgift får nytt facit enligt `agent/FACITMALL.md` (för 3.461 ett resonemang), ny
       ledtråd, ny självrättning (`rättSvar`, `svarFormat`, delkort och alternativ med kommentarer), och kontroll av
       nivå, `traningsniva`, miniräknare och GeoGebra. Figur där den hjälper (indexdiagram, graf över h′(t)).
     - Rendera och läs uppgift, delkort, facit och ledtråd, kör `tools/kg-sjalvrattning-kontroll.cjs` med svar som ska
       godtas och underkännas, synka till Kunskapsgymmet och visa användaren före och efter. Skriv in lärdomarna om
       arbetssättet här, så att fas 5 kan använda dem.
2. **Svarsfält och mobilvy i Kunskapsgymmet** (`kunskapsgymmet/index.html`, Kunskapsgymmets egen fil).
   - Först: värdetabeller där frågetecknen motsvarar svarsfälten ett till ett (kopplingen hittas automatiskt och
     kontrolleras med test), enheten en gång direkt efter svarsfältet (testfall Ma1 2.550 b), tangentbord efter
     svarsformat (tal: siffror, komma, minus, tiopotens; π, i och ∅ bara för uttryck och mängder), mindre innehåll
     ovanför uppgiften på mobil. Svar i figurer senare, bara för vanliga figurtyper.
   - **Rättningen får inte ändras.** Kör Kunskapsgymmets tester och `tools/kg-sjalvrattning-kontroll.cjs` före och
     efter. Testa i verklig visning på mobil och dator (Playwright, skärmbilder).
   - Öppen fråga 1 nedan: bakom en inställning först?
3. **Slumpning i båda tjänsterna**, byggd på variantnyckeln. Kunskapsgymmet: minst tre andra frågor mellan varianter
   av samma mall inom ett pass, och hänsyn till elevens tidigare pass. Gör om användarens simulering (100 pass, åtta
   uppgifter, Index nivå 2, Ma1a) före och efter och redovisa siffrorna. Uppgiftslabbet: varierat urval som val vid
   slumpning.
4. **Pedagogisk återkoppling**, område för område (ungefär 20–40 kort per session). Varje kommentar utgår från just
   det felsvaret och förklarar som en lärare, utan att avslöja facit för andra delar. Handarbete: inga mallar, ingen
   massgenerering. Börja där eleverna tränar nu (öppen fråga 2).
5. **Redaktionell granskning**, område för område: språk, rimlighet och variation. Utgå från mallserielistan. Behåll
   mängdträningen men variera vad eleven gör. Läs 10–15 närliggande uppgifter tillsammans och bedöm hela övningsblad
   och träningspass. Följ `agent/SPRAKOMSKRIVNING_INSTRUKTION.md`, `agent/FACITMALL.md` och reglerna för nya uppgifter
   i CLAUDE.md. Bevara id:n och radera inget utan godkännande.
6. **Uppgiftslabbets arbetsflöde och mobilvy**: gruppering av varianter, varning för snarlika uppgifter på bladet,
   renare kort, filtermeny och Mitt blad på mobil, länk till förhandsvisning i Kunskapsgymmet.

## Arbetssätt (gäller varje session)

- Börja med ”För det här jobbet föreslår jag …” enligt CLAUDE.md. Byt inte modell mitt i en session.
- `git status` och `git fetch origin --prune` i **båda** repona, och `git pull --rebase` innan du ändrar något.
  Andra sessioner arbetar parallellt med samma filer (till exempel övningsblad i `index.html` och språkomskrivning i
  bankerna). Redigera aldrig en bankfil utan att först ha hämtat senaste versionen, och använd aldrig force push.
- Uppgiftslabbet är master för bankerna (`uppgifter*.js`, `struktur*.js` för AI). Ändra där, kopiera till
  Kunskapsgymmet och kontrollera med `cmp`. Kunskapsgymmets `index.html`, `typuppgifter-*.js` och `struktur*.js` med
  egna `GRUPP*`-rader är Kunskapsgymmets egna. Höj `BANK_VERSION` i Kunskapsgymmet när en bank ändras.
- Ändra deterministiskt med skript i `tools/` (Python med utf-8 och `newline=''`, skrivna med filverktyget), aldrig
  massändringar av heuristiska fynd. Ändra bara det som hör till fasen.
- Varje ändring får ett regressionstest i `tools/` och en logg i `agent/` (en fil per omgång, länkad från loggen
  nedan). Kör berörda äldre tester före leverans.
- Rendera och läs det du har ändrat (fråga, delkort, facit, ledtråd, svarsfält) på mobil och dator innan commit.
- Committa och pusha när arbetet är klart och kontrollerat, utan att fråga: Uppgiftslabbet först, sedan
  Kunskapsgymmet, och kontrollera `0 0` mot upstream.
- Avsluta sessionen med att uppdatera **lägestabellen** och **loggen** nedan, och skriv vad nästa steg är. Rapportera
  kort på svenska till användaren, med exempel på före och efter.

## Parallella sessioner

Användaren kan köra flera sessioner samtidigt, även med andra AI-verktyg (som läser `AGENTS.md`). För att de inte ska
skriva över varandra:

- **Markera fasen innan du börjar.** Skriv ”pågår (datum, verktyg/modell)” i lägestabellens Läge-kolumn, committa och
  pusha direkt. Ta inte en fas, eller samma bank och område, som redan står som pågående.
- Faser som rör olika filer kan gå samtidigt: fas 1 (`tools/`, nya filer) med fas 2 (Kunskapsgymmets `index.html`),
  och fas 4 och 5 i **olika banker**. Två sessioner får inte ändra samma bankfil eller samma `index.html` samtidigt.
  Fas 3 bygger på fas 1 och väntar tills den är klar.
- `git pull --rebase` precis före varje commit. Vid konflikt: behåll båda sidornas ändringar, kontrollera bankfilen
  med `json.loads` och kör testerna igen. Ingen force push.
- `BANK_VERSION` i Kunskapsgymmet och lägestabellen här är vanliga konfliktställen: ta den senaste versionen och lägg
  till din ändring.

## Öppna frågor till användaren

Ställ dem när fasen kräver svaret, och skriv in svaret här med datum.

1. Ska nya funktioner i Kunskapsgymmet (fas 2 och 3) först ligga bakom en inställning som användaren provar på ett
   lärarkonto? (Förslag: ja.) **Svar 2026-12-16: nej, direkt för alla.** Rättningen ändras inte, och ändringarna kontrolleras
   med tester och skärmbilder före push.
2. Vilka kurser och områden undervisas nu? De går först i fas 4 och 5. (Gissning: Ma1a och Fy1.) **Svar 2026-12-16: Ma1a, Ma3c och Fy1.** Ta dem i den ordningen efter lärarens planering (`CLAUDE.md`, Kurser och planeringar), och i fas 4 och 5 i olika banker om två sessioner arbetar samtidigt.
3. Skärmbilderna från granskningen: mottagna och sparade 2026-12-16 (se Skärmbilder). Listorna (61 grupper, 73 elevkort) finns bara som CSV i användarens verktyg. Framtagna på nytt i fas 1 med samma metod och samma resultat: `granskning/2026-12-16/mallserier.md` och `aterkoppling.md`.

## Lägestabell

För fas 4 finns en [överlämning om pedagogiska förklaringar utan AI i elevpasset](KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md).
Läs den innan nästa område påbörjas. Där finns även förslag för talsvar och fritext.

| Fas | Läge | Senast | Nästa steg |
|---|---|---|---|
| 1 Variantnyckel och kvalitetskontroll | klar (2026-12-16, Claude Code/Opus 5.5): variantnyckel, mallserielista, kontroller och pilotprov (`agent/KVALITETSLYFT_PILOT_2026-12-16.md`) | 2026-12-16 | – (orimliga storlekar i modeller byggdes inte som kontroll; läses för hand i fas 5, se `agent/KVALITETSLYFT_FAS1_2026-12-16.md`) |
| 2 Svarsfält och mobilvy i Kunskapsgymmet | påbörjad (ingen session pågår, `index.html` släppt): värdetabeller (graf före tabell, alla rutor samtidigt, rätt svar i cellen), träddiagram, enhet, teckenrad (även för självbedömda textsvar), mobiltopp, uppgiftsnummer och nivå på en rad och tabeller i lösningar klara; rutor i vanliga figurer prövade och förkastade av användaren (`agent/KVALITETSLYFT_FAS2_SVARSFALT_2026-12-16.md`) | 2026-12-16 | Användarens beslut per kort i `granskning/2026-12-16/fas2/sjalvbedomda-kvar.md`; beslut om figurerna Ma1 4.02 och 4.50; teckenraden för uttryck något bredare än mobilen |
| 3 Slumpning | klar (2026-12-16): varierad träning på övningsblad (Codex) och varierat urval i Kunskapsgymmets elevpass, aktiverat i `chooseTask` (Claude Code/Opus 5.5, Kunskapsgymmet 0c5c8d4) ([logg](KVALITETSLYFT_FAS3_2026-12-16.md)) | 2026-12-16 | Variationsprofil per passtyp och mer upprepning på nivå 1–2 ([beslut 2026-12-16](KVALITETSLYFT_FAS3_2026-12-16.md)); följ elevernas pass; nyckeln känner främst igen likadana texter med nya tal och kan missa omformuleringar |
| 4 Pedagogisk återkoppling | Klar i avgränsade områden. [Ma2, Ma4, Ma5](KVALITETSLYFT_FAS4_MA245_2026-12-16.md) 18 kort. [Fy2](KVALITETSLYFT_FAS4_FY2_2026-12-16.md) klar i avgränsade områden, 41 kort. Dubbla förklaringar klara i Fy1, Ma1 och Ma3c (23 kort, [logg](KVALITETSLYFT_FAS4_DUBBLA_2026-12-16.md)); kvar: mallserien Fy1 4.927d–4.958d till fas 5. Fy1, Ma1 och Ma3c har egna kommentarer för alla felval. [Fy1 omgång 4](KVALITETSLYFT_FAS4_FY1_KORTA_SVAR_2026-12-16.md) klar, 63 kort efter de första 96 (8.5c ingår i båda). Ma1 9 kort, Ma3c 7 kort. | 2026-12-16 | Återstående fynd är undantagna av användaren (programspecifik matematik, medicinska metoder, kosmologi och växelström med spole eller kondensator). |
| 5 Redaktionell granskning | Pågår (2026-12-16, Codex, Fy1 i `uppgifter.js`, mallserier och 4.927–4.958). pågår (2026-12-16, Claude Code/Opus 5.5, Ma1a i `uppgifterma1.js`, område för område, [logg](KVALITETSLYFT_FAS5_MA1_2026-12-16.md)). pågår (2026-12-17, Claude Opus 5.5, Ma3c polynom och funktioner i `uppgiftermato1.js`); tidigare: Ma3c tangent_sekant, gransvarde, kontinuitet, andringskvoter, begreppet_derivata, numerisk_derivering, derivatans_definition, deriveringsregler, derivata_polynom, derivata_potens, tangenter, derivata_a_x, talet_e, naturliga_logaritmer, exp_tillampningar, derivata_exponential, andraderivatan, extrempunkter, derivatan_och_grafen, problemlosning_derivata, storsta_minsta, extremvarde_modellering, fler_extremvarde, deriverbarhet, primitiva, primitiva_villkor, integralberakning, integral_tillampningar och integral_area (derivata- och integraldelen klar) | 2026-12-16 | Ma1a: `procent` (21 uppgifter), `forandringsfaktor` (39), `upprepade_forandringar` (51), `index` (47), `ranta` (51), `amortering` (50), `genomsnittlig_forandring` (57) `potensregler` (60), `potensekvationer` (59) och i kapitel 4 `kvadratrotter` (33) och `pythagoras` (48) klara. Nästa: resten av kapitel 4 (omkrets_area, volym, strackor_vinklar, koordinatgeometri, trigonometri, vektorer). Öppet fel i KG: rättningen fryser på 3.186 a) med svaret 15000*1,42^n (se loggen). Ma3c tangent_sekant, gransvarde, kontinuitet, andringskvoter, begreppet_derivata, numerisk_derivering, derivatans_definition, deriveringsregler, derivata_polynom, derivata_potens, tangenter, derivata_a_x, talet_e, naturliga_logaritmer, exp_tillampningar, derivata_exponential, andraderivatan, extrempunkter, derivatan_och_grafen, problemlosning_derivata, storsta_minsta, extremvarde_modellering, fler_extremvarde, deriverbarhet, primitiva, primitiva_villkor, integralberakning, integral_tillampningar och integral_area (derivata- och integraldelen klar) klara (`agent/SPRAK_TOPPKLASS_2026-12-16.md`); nästa: polynom, funktioner, forkorta_rationella, absolutbelopp, faktorisera_polynom, polynomekvationer, rationella_ekvationer, algebra_polynom, rakna_rationella, polynomfunktioner, rationella_uttryck, sedan trigonometrin, linjar_optimering och geometriska_summor. Följ lärdomarna från pilotprovet (`agent/KVALITETSLYFT_PILOT_2026-12-16.md`). Kurser först: Ma1a, Ma3c och Fy1 (öppen fråga 2) |
| 6 Uppgiftslabbets arbetsflöde och mobilvy | ej påbörjad | – | – |

## Skärmbilder

Användarens förslagssida ”Hur känns uppgiften för eleven?” (fyra flikar), sparad 2026-12-16 i `granskning/2026-12-16/`.
Bilderna visar dagens vy bredvid förslaget. Lokala tester av Uppgiftslabbet e864629 och Kunskapsgymmet 09b2be8.

| Fil | Flik | Innehåll utöver texten ovan |
|---|---|---|
| `01-aterkoppling-fy1-8.5c.png` | 01 Återkoppling | Fy1 8.5 c i dag: delkortet upprepar effekten (120 W), drifttiden (30 %) och elpriset (2,5 kr/kWh) från tidigare delar, så tanken leds mot en beräkning. Fel svar ger ”Pröva sambandet för de givna villkoren.” och rätt svar ”Se förklaringen i facit.”. Förslag: en egen kort situation (”En varm dag öppnar Amir kylskåpsdörren för att kyla köket. Han stänger dörrar och fönster. Hur påverkar kylskåpet temperaturen i köket på sikt? Bortse från värmeutbytet med omgivningen.”), tre alternativ (sjunker när kall luft strömmar ut / stiger när kylskåpet arbetar / oförändrad eftersom kylskåpet bara flyttar värme) och en egen förklaring till varje felsvar. Siffror: 150 svarsalternativ i 73 spelbara Fy1-kort har kommentaren att pröva sambandet, och alla 73 har också ”Se förklaringen i facit.”. |
| `02-mobilvy-vardetabell-enhet.png` | 02 Mobilvy | Ma1a 2.716 (”Grafen och värdetabellen hör till samma funktion. Rita av tabellen och fyll i de tal som saknas.”): i dag fem svarsfält i följd under grafen (”Svar 1 av 5, x när y = −3”). Förslag: grafen överst, tabellen under med svarsrutor direkt i cellerna, ”0 av 5 ifyllda” och en Kontrollera-knapp; facit och avläsning i en egen fällbar rad; uppgiftsnummer och nivå på en rad. Ma1 2.550 b (kran fyller en tank, värdetabell med tid och volym, ”Hur många minuter tar det att fylla tanken med 180 liter?”): i dag ”Svara i min”, ”Svar i min” och ”Enhet min” samtidigt, plus knappar för π, i och ∅. Förslag: ”min” en gång direkt till höger om fältet, inga extra tecken förrän eleven öppnar dem. |
| `03-variation-uppgiftslabbet-slumpning.png` | 03 Variation | Uppgiftslabbet i dag: sökning på KPI ger 3.459–3.462 i följd med samma text. Förslag på lärarens träfflista: ”KPI · 9 träffar”, ett exempel per frågetyp (3.459 Beräkna priset · 5 varianter, med ”Visa de fyra andra varianterna”; 3.469 Tolka ett index; 3.635 Läs ett diagram; 3.642 Jämför lön och priser; 3.535 Beräkna förändringen i reallön). Kunskapsgymmets simulering: samma 100 slumpfrön, åtta val per pass ur 22 tillgängliga kort på nivå 2 i Ma1a Index, tom historik; 3.459–3.463 räknas som varianter. Ett av de mest upprepade passen i dag: 3.462 · 3.638 · 3.463 · 3.461 · 3.467 · 3.634 · 3.459 · 3.465. Nästa test: ta hänsyn till föregående pass, så att en elev som aktivt väljer mängdträning eller repeterar ett fel får en liknande uppgift tidigare. Lärarens mobilvy: med 390 × 844 pixlar och området Koordinatsystem, formel, värdetabell och graf började första uppgiftstexten 2 230 pixlar ned. Bladfoten med export låg cirka 16 000 pixlar ned, och testet hade 40 träffar på första sidan. Förslag: sökruta, aktiva filter och första träffen överst; kapitellistan öppnas med Filter; Mitt blad (3) ligger kvar vid skärmens nederkant; på datorn kan de tre kolumnerna vara kvar. |
| `04-sprak-rimlighet-kpi.png` | 04 Språk | Ma3c 3.877, 3.888, 3.971, 3.980 och 3.1055 ställer samma dammfråga i fem versioner. Förslag: en annan variant tills frågan är när nivån sjunker, och en tredje med en graf över förändringshastigheten. Utkast till KPI-variation: 3.459 ”En jacka kostade 250 kr när KPI var 100. Vad skulle den kosta vid KPI 118 om priset följt index?”; ny 3.460 ”Ett årskort kostar nu 600 kr. Priset har följt KPI, som stigit från 160 till 200. Vad kostade kortet före höjningen?”; ny 3.461 ”Priset på en lunch har stigit från 96 kr till 120 kr. Under samma tid har KPI gått från 120 till 150. ’Lunchen har blivit dyrare även om man tar hänsyn till inflationen’, säger Ali. Har han rätt? Motivera.” Ändrad fråga kräver nytt facit, självrättning och kontroll av nivå och hjälpmedel. Språk: av 5 308 huvuduppgifter i Ma3 börjar 417 med ”För funktionen f gäller att …”; behåll inledningen när den behövs, men i en kort fråga kan funktionen ofta stå direkt. Förslag Ma3 1.1657: ”På kurvan y = x³ ligger två punkter med x-koordinaterna a − 1 och a + 1, där a > 0. Sekanten genom punkterna har lutningen 25. Bestäm a.” Användarens metod för mallserier: minst tre uppgifter i samma bank och område, minst 90 tecken per fråga, ingen tabell eller SVG, frågetexterna likadana när talen ersätts med en markör och mellanrum jämnas ut. Likhet är en anledning att läsa gruppen, inte bevis för att den måste skrivas om. |

## Logg

| Datum | Session/fas | Vad gjordes | Filer |
|---|---|---|---|
| 2026-12-16 | Överlämning och kontroll, fas 2 och 4 | Kontrollerade Uppgiftslabbet dc49144 och Kunskapsgymmet 7848934. 44 automatiska tester godkända, webbläsarkontroller av 94 Fy1-kort, värdetabeller och åtta träddiagram på mobil och dator. Vid nästa genomgång bör kommentarer för valt felsvar och rätt svar läsas tillsammans (Fy1 8.5c). I Ma1a 2.716 behöver elevvyn en enda instruktion om att fylla i tabellen direkt. Inga bank- eller kodändringar. | [Överlämning](KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md) |
| 2026-12-16 | planering | Pilotprov lagt sist i fas 1: KPI-serien Ma1 3.459–3.463 och dammserien Ma3c 3.877, 3.888, 3.971, 3.980, 3.1055 (användarbeslut). | `agent/KVALITETSLYFT_2026-12-16.md` |
| 2026-12-16 | planering | Fyra skärmbilder från användarens förslagssida sparade och beskrivna under Skärmbilder. | `granskning/2026-12-16/*.png` |
| 2026-12-16 | fas 1 | Variantnyckel (`tools/variantnyckel.js`, räknas ur texten, sparas inte i bankerna), mallserielista (`tools/bygg-mallserier.js`: användarens metod ger exakt 61 grupper/203 uppgifter på e864629 och i dag; nyckeln 65/219; 312 kortserier), lista över generisk återkoppling (73 Fy1-kort/150 alternativ med ”Pröva sambandet …”, som användaren räknade). Validatorn flaggar `TEMPLATE_SERIES` (65), `REPEATED_OPENING` (29), `GENERIC_FEEDBACK`, `MISSING_FEEDBACK` (bara INFO). Krav på att läsa 10–15 närliggande uppgifter i SPRAKOMSKRIVNING och KVALITETSKONTROLL. Inga uppgifter ändrade. | `agent/KVALITETSLYFT_FAS1_2026-12-16.md`, `tools/variantnyckel*.js`, `tools/bygg-mallserier.js`, `tools/granska-uppgifter*.js`, `granskning/2026-12-16/mallserier.*`, `aterkoppling.*` |
| 2026-12-16 | planering | Användarens granskning inskriven, ordning godkänd, arbetssätt bestämt. Kontrollerat: Ma1 3.459–3.463 identiska, Ma3c 3.877 dygnsmodell, 477 Ma3c-uppgifter börjar ”För funktionen …”, 155 förekomster av ”Pröva sambandet för de givna villkoren.” i Fy1. | `agent/KVALITETSLYFT_2026-12-16.md`, `CLAUDE.md` |
| 2026-12-16 | fas 5 (språksession, före fas 1) | Ma3c tangent_sekant (92 uppgifter: ”Tabellen/Grafen visar”, ”Den röda linjen är tangent”, ”För funktionen f” 46 → 25) och gransvarde (33). Egen mallseriekontroll per område (`tools/sprak-toppklass-2026-12-16.test.js`). Kloner som väntar på användarens beslut: Ma3c 1.1070–1.1077, 1.29/3.03, 1.09/1.488, 1.44/1.136, 1.103–1.115. | `agent/SPRAK_TOPPKLASS_2026-12-16.md`, `uppgiftermato1.js` |
| 2026-12-16 | fas 5 (språksession) | Mallkloner i Ma3c sammanslagna efter användarens godkännande: 1.1071, 1.1072, 1.1074, 1.1076, 1.1077, 1.106, 1.109, 1.112, 1.115, 3.03, 1.488 borttagna; 1.1073 figur, 1.1075 sammanhang, 1.103 a)–c). Nästa: kontinuitet (dubbletter 1.133/1.260/1.278 och 1.118/1.157/3.39 väntar på beslut). | `tools/bygg-ma3-mallkloner-2026-12-16.py`, `agent/SPRAK_TOPPKLASS_2026-12-16.md` |
| 2026-12-16 | fas 2 (Claude Opus 5.5) | Kunskapsgymmet b4ac50b: svar direkt i värdetabeller (49 kort, koppling via etiketterna, rättningen oförändrad), enheten en gång efter rutan (Ma1 2.550 b), teckenrad efter svarsformat med ”Fler tecken”, XP-mätaren i mobilens topprad (uppgiften 144 px ned i stället för 235). Öppen fråga 1 besvarad: direkt för alla. | `agent/KVALITETSLYFT_FAS2_SVARSFALT_2026-12-16.md`, `kunskapsgymmet/index.html`, `kunskapsgymmet/tools/kvalitetslyft-svarsfalt-2026-12-16.browser.cjs`, `granskning/2026-12-16/fas2/` |
| 2026-12-16 | fas 2 (Claude Opus 5.5) | Kunskapsgymmet 7848934: svar direkt i träddiagram (Ma1 5.600, 5.601, 5.602, 5.604, 5.608, 5.609, 5.647, 5.656), rättningen oförändrad. Rutor i vanliga figurer (156 kort med ”?”) prövades i två varianter och förkastades av användaren: bara tabeller och träddiagram. Fynd: sex figurer där ”?” står för en annan storhet än den som frågas efter (Ma1 4.02, 4.50, 4.591, Mato2 4.751, Fy1 5.825, Fy2 4.556). | `agent/KVALITETSLYFT_FAS2_SVARSFALT_2026-12-16.md`, `kunskapsgymmet/tools/kvalitetslyft-traddiagram-2026-12-16.browser.cjs`, `granskning/2026-12-16/fas2/svar-i-traddiagram-*.png` |
| 2026-12-16 | fas 2 (Claude Opus 5.5) | Kunskapsgymmet c1a66ad: hela passet på mobil. Graf före tabell (Ma1 2.667, 2.695, 2.698, 2.716, 2.725, 2.732, 2.740), alla rutor i tabellen öppna samtidigt med räknaren ”3 av 5 ifyllda” och en Kontrollera (samma partResults som en ruta i taget i alla 30 tabellkort med flera rutor), rätt svar i den röda cellen, teckenraden dold efter rättningen, ram på tabeller i 188 lösningar. | `agent/KVALITETSLYFT_FAS2_SVARSFALT_2026-12-16.md`, `kunskapsgymmet/tools/kvalitetslyft-tabellpass-2026-12-16.browser.cjs`, `granskning/2026-12-16/fas2/tabellpass-ma1-2.716-*.png` |
| 2026-12-16 | fas 2 (Claude Opus 5.5) | Kunskapsgymmet e3b1d58: uppgiftsnummer och ”Föregående” i kortets topp på samma rad som nivån (40 px högre upp på mobilen), alla tecken bakom ”Fler tecken” för självbedömda rena textsvar (71 kort i träningen). Granskningslista över 75 självbedömda kort som finns kvar i träningen i Ma1, Ma2, Ma3c och Fy1, med förslag per kort (användaren beslutar). Beslut om variationsprofil per passtyp inskrivet i fas 3-planen. | `agent/KVALITETSLYFT_FAS2_SVARSFALT_2026-12-16.md`, `granskning/2026-12-16/fas2/sjalvbedomda-kvar.md`, `kunskapsgymmet/tools/kvalitetslyft-kortets-topp-2026-12-16.browser.cjs`, `agent/KVALITETSLYFT_FAS3_2026-12-16.md` |
| 2026-12-16 | fas 1, pilotprov | Ma1 3.459–3.463 (KPI: framåt, baklänges, Alis påstående, jämföra med KPI-priset, penningvärde) och Ma3c 3.877, 3.888, 3.971, 3.980, 3.1055 (dammen: sex eller tolv timmar i cm/h och mm/h i stället för ett dygn som gav 28,8 m; teckenbyte, intervall, graf, klockslag, Kalles påstående) omgjorda för hand. Id:n bevarade, alla E och träningsnivå 2. Mallserier 61/203 → 59/193. Fas 1 klar. | `tools/bygg-pilot-kpi-damm-2026-12-16.py`, `tools/kvalitetslyft-pilot-2026-12-16.test.js`, `agent/KVALITETSLYFT_PILOT_2026-12-16.md`, `uppgifterma1.js`, `uppgiftermato1.js`, `granskning/2026-12-16/mallserier.*` |
| 2026-12-16 | planering | Öppen fråga 2 besvarad: Ma1a, Ma3c och Fy1 undervisas nu och går först i fas 4 och 5. Lägestabellen uppdaterad. | `agent/KVALITETSLYFT_2026-12-16.md` |
| 2026-12-16 | fas 4 (Claude Code/Opus 5.5) | Fy1: handskriven återkoppling i 33 delkort (kopplingar 16, kretsar 4, nuklider 13), 102 kommentarer. ”Pröva sambandet …” och ”Se förklaringen i facit.” ersatta med förklaringar av just det felsvaret; rättning, text och id:n oförändrade. Kort med ”Pröva sambandet …” 73 → 40, `GENERIC_FEEDBACK` 147 → 124. Kunskapsgymmet: synkad bank och ny `BANK_VERSION`. | `agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md`, `tools/bygg-fy1-aterkoppling-2026-12-16.py`, `tools/kvalitetslyft-fas4-fy1-2026-12-16.test.js`, `tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs`, `uppgifter.js`, `granskning/2026-12-16/aterkoppling.*`, `granskning/2026-12-16/fas4/` |
| 2026-12-16 | fas 4 (Claude Code/Opus 5.5), andra omgången | Fy1 kärnfysik: handskriven återkoppling i 42 kort (kärnreaktioner 9, sönderfall 8, aktivitet 6, strålning och materia 5, stråldoser 4, fission 2, medicinska metoder 6, ensamma delkort 8.2a och 9.55a), 128 kommentarer. Inga ”Pröva sambandet …” eller ”Se förklaringen i facit.” kvar i Fy1; `GENERIC_FEEDBACK` 124 → 89. Noterat för fas 5: svaret står i inledningen i 9.10a, 9.76b, 9.110a, 9.111a. | `agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md`, `tools/bygg-fy1-aterkoppling-karnfysik-2026-12-16.py`, `tools/kvalitetslyft-fas4-fy1-2026-12-16.*`, `uppgifter.js`, `granskning/2026-12-16/aterkoppling.*`, `granskning/2026-12-16/fas4/` |
| 2026-12-16 | fas 4 (Claude Code/Opus 5.5), tredje omgången | Fy1: handskriven återkoppling i de 21 sista korten (coulomb 6, laddning 1, potential 5 inkl. 8.814 som saknade kommentarer, värme 4, ”Det är tvärtom.” 5), 59 kommentarer. Fy1 har nu inga generiska kommentarer på fel svar och inga felaktiga alternativ utan kommentar; `GENERIC_FEEDBACK` 89 → 70, `MISSING_FEEDBACK` 43 → 42. Rättning och id:n oförändrade. Kunskapsgymmet: synkad bank och ny `BANK_VERSION`. Nästa: Ma1a. | `agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md`, `tools/bygg-fy1-aterkoppling-ovriga-2026-12-16.py`, `tools/kvalitetslyft-fas4-fy1-2026-12-16.*`, `uppgifter.js`, `granskning/2026-12-16/aterkoppling.*`, `granskning/2026-12-16/fas4/` |
| 2026-12-16 | fas 4 (Claude Code/Opus 5.5), Ma1 | Ma1: handskriven återkoppling i de nio flervalskort som saknade kommentarer (linjär funktion 1, definitions- och värdemängd 3, proportionalitet 2, representationer 1, skala 2), 35 kommentarer inklusive en kort förklaring på det rätta svaret. `MISSING_FEEDBACK` 42 → 33. Rättning och id:n oförändrade. Kunskapsgymmet: synkad bank och ny `BANK_VERSION`. Nästa: Ma3c. | `agent/KVALITETSLYFT_FAS4_MA1_2026-12-16.md`, `tools/bygg-ma1-aterkoppling-2026-12-16.py`, `tools/kvalitetslyft-fas4-ma1-2026-12-16.test.js`, `uppgifterma1.js`, `granskning/2026-12-16/aterkoppling.*`, `granskning/2026-12-16/fas4/` |
| 2026-12-16 | fas 4 (Claude Code/Opus 5.5), Ma3c | Ma3c: handskriven återkoppling i de sju flervalskort som saknade kommentarer (absolutbelopp, exponentialmodeller 2, extremvärde, integraler 2, derivata), 22 kommentarer enligt överlämningen utan ”du har”. Webbläsarkontrollen prövar nu varje felval för sig. `MISSING_FEEDBACK` 33 → 26. Upptäckt: trasigt absolutbelopp i frågetexten i Ma3c 1.164 och 2.1263, Ma1 0.56, Fy1 5.293 och Ma2 1.1008. Kunskapsgymmet: synkade banker (Ma1, Ma3c) och ny `BANK_VERSION`. | `agent/KVALITETSLYFT_FAS4_MA3C_2026-12-16.md`, `tools/bygg-ma3c-aterkoppling-2026-12-16.py`, `tools/kvalitetslyft-fas4-ma3c-2026-12-16.test.js`, `tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs`, `uppgiftermato1.js`, `granskning/2026-12-16/aterkoppling.*` |
| 2026-12-16 | finslipning punkt 3 (Claude Code/Opus 5.5) | Fristående delkort utan överflödiga data: Fy1 8.5 (kylskåpet) fick `kgFristaendeDelar: true` och deltexter med bara delens data (c utan effekt och elpris, med förutsättningen att ingen värme går ut). Kandidatlista för övriga banker (Fy1 34, Ma1 24, Ma3c 2, Fy2 50, Ma2 14, Ma4 4, Ma5 6), inte massändrad. Förslag: flagga per delkort i `kedjaSyskon` när fas 2 lämnat `index.html`, sedan genomgång för hand. Fas 3 (slumpning) står som pågående i Codex och togs inte. | `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md`, `tools/bygg-fy1-fristaende-delkort-2026-12-16.py`, `tools/bygg-fristaende-delkort-lista.js`, `tools/fristaende-delkort-2026-12-16.*`, `granskning/2026-12-16/fristaende-delkort.md`, `uppgifter.js` |
| 2026-12-16 | fas 3, aktivering (Claude Code/Opus 5.5) | Varierat urval aktiverat i Kunskapsgymmets elevpass enligt Codex instruktion. Simulering på riktiga sidan: Index nivå 2 samma mall i följd 13 → 0, färre än tre emellan 31 → 0; KPI-serien i banken från 09b2be8 66 → 40 och 21 → 0. Provläget orört. Publicerat och kontrollerat på kunskapsgymmet.se. | `agent/KVALITETSLYFT_FAS3_2026-12-16.md`, `kunskapsgymmet/index.html`, `kunskapsgymmet/tools/variantpass.test.js` |
| 2026-12-16 | fas 3 (Codex) | Uppgiftslabbet e79260a, blad med upprepad mall 117 → 0 av 500. Kunskapsgymmet 1c22f1d, lokalt försök i Index nivå 2 med nuvarande bank, direkt upprepning 13 → 0 av 100 pass. För tätt över passgränsen i fyra urval 92 → 0 av 400 par. Den äldre KPI-serien gav 66 → 40 och 21 → 0. Kopplingen till elevvyn återstår efter mobiljobbet i fas 2. | [Fas 3, resultat och aktivering](KVALITETSLYFT_FAS3_2026-12-16.md), `bladval.js`, `index.html`, `tools/bladval-variation.test.js`, `kunskapsgymmet/passvariation.js`, `kunskapsgymmet/tools/variant*` |
| 2026-12-16 | finslipning punkt 3, del 2 (Claude Code/Opus 5.5) | Flagga per delkort (`spelDelar[].kgFristaende`) och 23 Fy1-delar valda för hand (begreppsfrågor som inte använder inledningens data; 8.139c och 9.56c får egen kort inledning). Provat lokalt: 23 kort fristående på mobil och dator, kedjorna kvar. **Inte inlagt**, eftersom fas 2 (`index.html`) och fas 4 Codex (`uppgifter.js`) står som pågående: patch, byggskript och webbläsarkontroll väntar. Inga bank- eller kodändringar. | `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md`, `granskning/2026-12-16/kg-fristaende-del.patch`, `tools/bygg-fy1-fristaende-del-2026-12-16.py`, `tools/fristaende-del-2026-12-16.browser.cjs` |
| 2026-12-16 | fas 4 (Codex), Fy1 | 88 kommentarer i 63 kort. Antalet rätta svar med enbart ”Rätt.” minskade från 66 till 4. Kortare förklaringar i 8.5c. Förtydligat 9.469, 9.520, 9.569. Dubbla svarsrader i bankvyn förenade i 644 fall. Uppgiftslabbet 5f4389b, Kunskapsgymmet 0a25af7. Båda publicerade bankerna verifierade. Fas 2 arbetar i Kunskapsgymmets index.html. Höj BANK_VERSION vid nästa lediga tillfälle om den fortfarande är 2026-12-16-ma3c-1-164. | [Beslut, exempel och tester](KVALITETSLYFT_FAS4_FY1_KORTA_SVAR_2026-12-16.md), `uppgifter.js`, `index.html`, `tools/*korta-kommentarer*`, `tools/bank-facit-flerval-2026-12-16.test.js` |
| 2026-12-16 | fas 4, dubbla förklaringar (Claude Code/Opus 5.5) | 23 kort, 41 kommentarer för hand: felkommentaren pekar ut felet, den rätta bär resonemanget. Identiska kommentarer borta (Fy1 9.197, 8.623, Ma1 5.97a/b). Heuristisk lista `tools/bygg-dubbla-forklaringar-lista.js`; mallserien 4.927d–4.958d lämnad till fas 5. Synkat utan `BANK_VERSION` (fas 2 i `index.html`). | `agent/KVALITETSLYFT_FAS4_DUBBLA_2026-12-16.md`, `tools/bygg-dubbla-forklaringar-*`, `tools/kvalitetslyft-fas4-dubbla-2026-12-16.test.js`, `uppgifter.js`, `uppgifterma1.js`, `uppgiftermato1.js` |
| 2026-12-16 | finslipning punkt 2 (Claude Code/Opus 5.5) | Ma1 2.716: ”Rita av tabellen och fyll i de tal som saknas.” blev ”Fyll i de tal som saknas i tabellen.”, som passar både övningsbladet och tabellrutorna i Kunskapsgymmet. Enda förekomsten i matematikbankerna; ”Rita av figuren och sätt ut alla krafter” i Fy1 gäller ritning och är orörd. kg-sjalvrattning 0 fel, tabellpasskontrollen godkänd (30 tabellkort), skärmbild på mobil läst. | `tools/bygg-ma1-2-716-tabelltext-2026-12-16.py`, `tools/ma1-2-716-tabelltext-2026-12-16.test.js`, `uppgifterma1.js` |
| 2026-12-16 | fas 4 (Codex), Fy2 | 150 kommentarer och 24 ledtrådar i 39 uppgifter. Alla 171 alternativ i 41 kort förklarade. Ledtrådar, rättning, kommentarer och facit provade på mobil och dator. Uppgiftslabbet df8d105 och Kunskapsgymmet 6ef4aff verifierade på webbplatserna. Fas 2 arbetar i Kunskapsgymmets `index.html`. Höj `BANK_VERSION` vid nästa lediga tillfälle för att täcka även Fy2 om den står kvar på 2026-12-16-ma3c-1-164. | [Exempel och tester](KVALITETSLYFT_FAS4_FY2_2026-12-16.md), `uppgifter2.js`, `tools/bygg-fy2-aterkoppling-2026-12-16.py`, `tools/kvalitetslyft-fas4-fy2-2026-12-16.test.js` |
| 2026-12-16 | översikt (Claude Code/Opus 5.5) | Alla fält som styr hur ett kort visas i Kunskapsgymmet, med antal, regel och var de läses, plus automatiken i koden (graf före tabell, tabellrutor, varierat urval) och fyra tumregler. Inga bank- eller kodändringar. | `agent/KG_SPECIALFLAGGOR.md` |
| 2026-12-16 | fas 4 (Codex), Ma2, Ma4 och Ma5 | 54 felval och 18 rätta svar har fått egna kommentarer. Nytt felalternativ i Ma5 2.729. Uppgiftslabbet badef40, Kunskapsgymmet d304a59. BANK_VERSION höjd för samtliga banker. | [Exempel och tester](KVALITETSLYFT_FAS4_MA245_2026-12-16.md) |
| 2026-12-16 | fas 5, Ma1a `procent` (Claude Code/Opus 5.5) | 16 av 57 uppgifter. Provvarianterna 3.548/3.549 och 3.551/3.552 frågar nu efter lön efter skatt, lön före skatt, avdragets andel av hela priset och arbetskostnaden baklänges (originalen 3.547 och 3.550 orörda). Abstrakta prisuppgifter och procentenhetsserien har fått egna sammanhang med oförändrade svar; allmänna ledtrådar ersatta. Rättning, mobil och dator kontrollerade. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma1a `forandringsfaktor` (Claude Code/Opus 5.5) | 39 av 44 uppgifter. Mallfacit och mallledtrådar ersatta med lösningar för varje uppgift; delkort som bara visade svaret har fått lösningar. 3.102 har grafisk lösning med pq-formeln som alternativ. Sju dubbletter fick nya tal och tolv uppgifter vardagliga sammanhang. Rättning (73 kort), mobil och dator kontrollerade. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma1a `upprepade_forandringar` (Claude Code/Opus 5.5) | 51 av 59 uppgifter. Mallfacit och mallledtrådar ersatta; serier med abstrakt text har fått egna sammanhang; ”höjs och sänks med x %” fanns i sju versioner, två har nya tal. Fel avrundade svar i 3.163 och 3.165 rättade, trasig formel i 3.653, avrundningskrav ur uppgiftstexten i 3.192. 3.160 löses grafiskt. Ny kontroll av för breda formler på mobilen. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma1a `procent`, andra omgången (Claude Code/Opus 5.5) | Fem äldre lösningar (3.03, 3.66, 3.129, 3.187, 3.216) med för breda ⇒-kedjor och ”Steg 1:” har fått rubriker, en formel per rad och kontroll; ledtrådarna i 3.129 och 3.187 ger inte längre ekvationen. Svaren oförändrade. Rättningen kontrollerad fält för fält. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md`, `tools/bygg-fas5-ma1-procent-del2-2026-12-16.py` |
| 2026-12-16 | fas 5, Ma1a `index` (Claude Code/Opus 5.5) | 47 av 52 uppgifter. 18 mallfacit ersatta med lösningar för varje uppgift; klonserierna 3.455–3.458 och 3.464–3.467 och de abstrakta 3.225–3.232 har fått egna sammanhang; delkorten i 3.25, 3.26 och 3.73 har egna ledtrådar. 3.76 godtar 307 kr, 3.230 både 87 och 86,96. Rättning (53 kort), mobil och dator kontrollerade. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md`, `tools/bygg-fas5-ma1-index-2026-12-16.py` |
| 2026-12-16 | fas 5, Ma3c `kontinuitet` (Claude Code/Opus 5.5) | 55 av 104 kort. Inledningar med ”ges av”, ”Dessutom” och ”är definierad genom” rättade enligt felrapport 1.65 (”För funktionen f gäller att”); dubblerad fråga i 1.932 borttagen; 1.1616 ledtråd om motorcykeln. Rättning mato1 5897 kort, 0 fel. Uppgiftslabbet e8958cf9, Kunskapsgymmet 2f8bdd4. | `agent/SPRAK_TOPPKLASS_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma3c `andringskvoter` (Claude Code/Opus 5.5) | 38 av 109 kort. ”Grafen/Tabellen visar” varierat (26 kort), samma vaga inledning i 2.49 och 2.53, löparen i 12,5 m/s blev en galopperande häst (2.1143). Facit och tal oförändrade. Uppgiftslabbet 7977a034, Kunskapsgymmet 7411be5. | `agent/SPRAK_TOPPKLASS_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma3c `begreppet_derivata` (Claude Code/Opus 5.5) | 47 av 120 kort. Mallserien ”En rörelse beskrivs av …” (14 kort) fick egna sammanhang med samma tal; ugnen som bara når 28–38 °C blev sommardag, klassrum och växthus (°C per timme), cyklisten i 151 km/h en leksaksraket, hissen i 26 m/s en drönare; decimalkomma i LaTeX (”−1, 5”). Uppgiftslabbet cc460e21, Kunskapsgymmet ef65a2c. Kloner kvar att fråga om, se loggen. | `agent/SPRAK_TOPPKLASS_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma3c `numerisk_derivering` (Claude Code/Opus 5.5) | 56 av 111 kort. ”Rita f(x) = …” → ”Rita grafen till …”, omvänd ordföljd ”För f(x) = …, bestäm …”, klonserierna 2.334–2.338, 2.360–2.364 och 2.369–2.373 varierade, 2.347 tydligare om fallet a < 0; kulan i 24 m/s blev en sportbil, leksaksbilen i 7 m/s en radiostyrd bil. | `agent/SPRAK_TOPPKLASS_2026-12-16.md` |
| 2026-12-16 | lärarpass, nivåspärr (Claude Code/Opus 5.5) | Lärarens klasspass ger varje elev bara nivåer som eleven har nått (upplåst nivå eller öppen träningsnivå); elever som läraren väljer individuellt får alla valda nivåer. Kunskapsgymmet 0fcfb0e. **Kör `sql/2026-12-16-traningspass-individuell.sql` i Supabase** för att individuella elever ska kännas igen. | `agent/KG_LARPASS_NIVASPARR_2026-12-16.md` |
| 2026-12-16 | fas 5, Ma1a `ranta` (Claude Code/Opus 5.5) | Alla 51 uppgifter. Mallfacit ersatta; klonserierna 3.514–3.516, 3.518–3.521 och 3.522–3.524 har egna sammanhang; 3.83 beskriver kontona på papper; trasig formel i 3.186 och fel decimaler i 3.88 rättade; exakta svar i 3.521–3.524. Hittat fel i Kunskapsgymmet: `delSvarRatt` hänger sig på svaret 15000*1,42^n i 3.186 a). | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md`, `tools/bygg-fas5-ma1-ranta-2026-12-16.py` |
| 2026-12-16 | fas 5, Ma1a `amortering` (Claude Code/Opus 5.5) | Alla 50 uppgifter. Mallfacit ersatta; fem klonpar och nio lån utan sammanhang har egna sammanhang; ”Ett lån på …” 11 → 6; trasiga formler i 3.531–3.534 och 3.99. 3.204 hade merkostnaden 12,6 %, så att butikens påstådda 10 % godtogs som korrekt avrundat; nu 650 kr/mån och 17,4 %. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md`, `tools/bygg-fas5-ma1-amortering-2026-12-16.py` |
| 2026-12-16 | fas 5, Ma3c `derivatans_definition` (Claude Code/Opus 5.5) | 6 av 6 kort. ”Grafen visar” i början av meningen, cyklistsammanhang i 2.1646. UL c2987281, KG f561d43. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `deriveringsregler` (Claude Code/Opus 5.5) | 31 kort. Omvänd ordföljd ”För f(x) = …, bestäm …” i 15 kort med tre växlande formuleringar; åtta drillkort till ”Derivera”. UL c2987281, KG f561d43. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `derivata_polynom` (Claude Code/Opus 5.5) | 23 kort. Läroboksordföljd och formelsatta variabler. UL 2f899fd5, KG 733c4dd. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `derivata_potens` (Claude Code/Opus 5.5) | 22 kort. Kurvor benämnda konsekvent, hockeypucksammanhang i 2.1545. Mallserierna 2.14–2.26 och 2.62–2.78 noterade för läraren. UL 92467247, KG 62315cd. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `tangenter` (Claude Code/Opus 5.5) | 84 kort. ”Vi drar en tangent …” i 18 kort med fyra växlande formuleringar, riktningskoefficientkort med tre. UL 7b316188, KG c2cf4b2. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `derivata_a_x` (Claude Code/Opus 5.5) | 11 av 103 kort; området var redan i gott skick. Fråga läraren: 2.109 och 2.408 är samma uppgift. UL 9a00e508, KG 2a24af3. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `talet_e` (Claude Code/Opus 5.5) | 19 av 80 kort. Formelsatta variabler och punkter, ”tangenten vid x = 0”, ”Grafen visar f(x) = …”. Fråga läraren: 2.427 och 2.707 är samma uppgift. UL 6b2e3166, KG b6121c9. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `naturliga_logaritmer` (Claude Code/Opus 5.5) | 20 av 82 kort. Formelsatta variabler, ”modelleras av”/”ges av”, ”Tabellen visar”. UL 85f35806, KG ab44564. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `exp_tillampningar` (Claude Code/Opus 5.5) | 11 av 89 kort; modelleringsuppgifterna 2.780–2.799 redan i gott skick. ”t = 1” formelsatt, ”Tabellen visar”, ”ges av”, fyra av elva ”modelleras av” varierade. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-16 | fas 5, Ma3c `derivata_exponential` (Claude Code/Opus 5.5) | 22 av 94 kort. ”Tabellen/Grafen visar” i början av meningen, ”Kurvan … innehåller en punkt”, ”Funktionen … är given”. UL 7ea82c9e, KG 2f4c513. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `andraderivatan` (Claude Code/Opus 5.5) | 29 av 83 kort. Åtta identiska graftexter (2.85–2.120) har nu olika formuleringar. Fråga läraren: ett tiotal kort handlar om växande/avtagande snarare än andraderivatan. UL d68bed27, KG 16002b0. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `extrempunkter` (Claude Code/Opus 5.5) | 126 av 273 kort. ”Derivatan är f′(x) = …” utan funktion (51 kort) har nu tre växlande formuleringar; x, y och f formelsatta. Fråga läraren: nio likadana kort ”Hur många nollställen har derivatan?”. UL b3c48a3d, KG 1e8c748. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `derivatan_och_grafen` (Claude Code/Opus 5.5) | 38 av 99 kort. f′, x och punkter formelsatta (3.1233–3.1245), ”separata x-områden” → intervall, tre par identiska texter skilda åt. UL 14a137d8, KG 68433be. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `problemlosning_derivata` (Claude Code/Opus 5.5) | 12 av 83 kort; tillämpningarna är redan i gott skick. Modeller utan sammanhang har fått ett sammanhang, och x är formelsatt. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `storsta_minsta` (Claude Code/Opus 5.5) | 24 kort. x, y och intervall formelsatta, ”Funktionen f ges av” borta. Fråga läraren: drillmallarna för största och minsta värde. UL 0144386c, KG c3bccf0. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `extremvarde_modellering` (Claude Code/Opus 5.5) | 19 av 149 kort; optimeringsproblemen är redan i gott skick. Fråga läraren: rektangeln med given omkrets i sju exemplar och hagen mot en vägg i fyra. UL 5585d63e, KG b2c1244. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `fler_extremvarde` (Claude Code/Opus 5.5) | 11 av 94 kort. Modeller där t eller x saknade betydelse, ”Grafen visar”, ”Två modeller ges av”. UL bbc2dc8a, KG 2b64c0b. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `deriverbarhet` (Claude Code/Opus 5.5) | 28 av 91 kort. ”deriverbar i x = 1” → ”där x = 1” (15 kort), ”Grafen/Tabellen visar”, ”Du vet att”. Därmed är derivatadelen av Ma3c genomgången. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `deriverbarhet` (Claude Code/Opus 5.5), tillägg | UL 6cb81f57, KG e8578e0. |
| 2026-12-17 | fas 5, Ma3c `primitiva` (Claude Code/Opus 5.5) | 33 av 100 kort. F, G, f, x och konstanter formelsatta, meningar som började med en symbol, ”Figuren visar f, inte F”. UL 6cc3ff8b, KG 5ce9e62. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `primitiva_villkor` (Claude Code/Opus 5.5) | 22 av 94 kort. Funktionerna namngivna, ”Om F vet man att”, ”Man vet att”. Fråga läraren: drillmallen ”F(0) = … Bestäm F(1)” i många exemplar. UL 9efd7182, KG c0c5115. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `integralberakning` (Claude Code/Opus 5.5) | 70 av 188 kort. Onödiga parenteser kring integranden, dx med tunt mellanrum, ”linjen y = x och kurvan y = x²” i stället för ”graferna”, 3.35 skild från 3.29. UL f0d40b9a, KG 92ab8eb. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `integral_tillampningar` (Claude Code/Opus 5.5) | 28 av 155 kort; sammanhangen är redan realistiska. ”Grafen visar” (12 kort), t, x och D formelsatta. Fråga läraren: nio nästan likadana flödesdrillkort. UL 488eab48, KG 9f7491e. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | fas 5, Ma3c `integral_area` (Claude Code/Opus 5.5) | 45 av 76 kort. Integralregler där funktionen aldrig nämndes har fått ”För en funktion f gäller att”. Därmed är derivata- och integraldelen av Ma3c genomgången. Facit, svar och rättning oförändrade (mato1: 5897 kort, 0 fel). Logg: `agent/SPRAK_TOPPKLASS_2026-12-16.md`. |
| 2026-12-17 | finslipning punkt 3, del 2 inlagd (Claude Code/Opus 5.5) | Schemalagd kontroll: fas 2 och `uppgifter.js` lediga. Kunskapsgymmets `kedjaSyskon` läser nu `spelDelar[].kgFristaende`, och 23 Fy1-delar (begreppsfrågor) visas som egna korta kort medan resten av kedjan står kvar. 8.139c och 9.56c har egna korta inledningar. Uppgiftslabbets text, facit och rättning oförändrade. Webbläsarkontroll 23/23, självrättning 94 kort utan fel, test `tools/fristaende-del-2026-12-16.test.js`. | `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md` |
| 2026-12-17 | fas 5, Ma1a `genomsnittlig_forandring` (Claude Code/Opus 5.5) | Alla 57 uppgifter: mallrubriken ”Genomsnittlig förändringsfaktor: q^n = …” och ”Steg 1/Modell/Metod” ersatta med rubriker för uppgiften, ”Ett värde …”-kloner med egna sammanhang, dubbletterna (3.106/3.498, 3.131/3.499, 3.402/3.501, 3.137/3.544) med nya tal, exakta rättSvar med talformat och %, samma inledning i 3.38. Självrättning 0 fel, mobilvy utan för breda rader, validator INFO Ma1 183 → 174, tester oförändrade. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md` |
| 2026-12-17 | fas 5, Ma1a `potensregler` (Claude Code/Opus 5.5) | Alla 60 uppgifter: rubriker för uppgiften i stället för ”Potenslagen: …”, trasiga facit lagade (3.205, 3.404, 3.407: text efter < försvann; 3.142: kursivt m), dubbletter med nya tal (3.420, 3.425, 3.10, 3.422), flervalsfrågor utan synlig lista på papper öppna eller med `visaAlternativ` (3.117), 3.142 c med mellanresultat i delkortet. Självrättning 0 fel, mobilvy utan för breda rader, validator INFO Ma1 174 → 172, tester oförändrade. | `agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md` |
| 2026-12-17 | fas 5, Ma1a `potensekvationer` (Claude Code/Opus 5.5) | Alla 59 uppgifter: egna rubriker och ledtrådar i stället för ”Potensekvation: x^n = a …” och ”Metod: Isolera först …”, kloner med nya tal (3.426–3.428, 3.431, 3.435, 3.176; 3.415 var samma som 3.605), exakta svar med talformat och % (3.19, 3.179, 3.436, 3.437, 3.537, 3.622, 3.626, 3.631), 3.627 `visaAlternativ`, 3.537 b grafiskt i GeoGebra, 3.194 c (2s)³. KG 82 kort 0 fel, inga breda rader, INFO 172 → 171, tester samma. [Logg](KVALITETSLYFT_FAS5_MA1_2026-12-16.md). |
| 2026-12-17 | fas 5, Ma1a `kvadratrotter` (Claude Code/Opus 5.5) | Alla 33 uppgifter: mallrubriken ”Kvadratroten: √a är …” ersatt, trasigt facit i 4.552 (rått <), steglistor med formeln i rubriken i 4.560–4.603 och 4.759, dubbletter med nya tal eller sammanhang (4.556 = 3.438, 4.555 = 4.761, 4.553 schackbräde, 4.759 dansbana), exakta svar och tolerans 1e-9 (bland annat 4.557, 4.558, 4.565, 4.600–4.603). KG 33 kort 0 fel, inga breda rader, INFO 171, tester samma. [Logg](KVALITETSLYFT_FAS5_MA1_2026-12-16.md). |
| 2026-12-17 | fas 5, Ma1a `pythagoras` (Claude Code/Opus 5.5) | Alla 48 uppgifter: steglistor med hypotenusan och ekvationen i rubriken i stället för mallrubrikerna, samma triangel i flera uppgifter ersatt (4.73, 4.79, 4.120, 4.197, 4.199, 4.203, 4.403, 4.404, 4.406, 4.408), egna sammanhang i 4.75, 4.198, 4.200 och 4.204, exakta svar med enhet, egna ledtrådar i delkorten i 4.77 och 4.183. KG 56 kort 0 fel, inga breda rader, INFO 171 → 170, tester samma. [Logg](KVALITETSLYFT_FAS5_MA1_2026-12-16.md). |
