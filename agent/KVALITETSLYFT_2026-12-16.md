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

## Öppna frågor till användaren

Ställ dem när fasen kräver svaret, och skriv in svaret här med datum.

1. Ska nya funktioner i Kunskapsgymmet (fas 2 och 3) först ligga bakom en inställning som användaren provar på ett
   lärarkonto? (Förslag: ja.)
2. Vilka kurser och områden undervisas nu? De går först i fas 4 och 5. (Gissning: Ma1a och Fy1.)
3. Skärmbilderna från granskningen: sparas i `granskning/2026-12-16/` när de kommer.

## Lägestabell

| Fas | Läge | Senast | Nästa steg |
|---|---|---|---|
| 1 Variantnyckel och kvalitetskontroll | ej påbörjad | – | Ta fram variantnyckeln och mallserielistan |
| 2 Svarsfält och mobilvy i Kunskapsgymmet | ej påbörjad | – | – |
| 3 Slumpning | ej påbörjad | – | – |
| 4 Pedagogisk återkoppling | ej påbörjad | – | – |
| 5 Redaktionell granskning | påbörjad (Ma3c) | 2026-12-16 | Ma3c tangent_sekant och gransvarde klara (`agent/SPRAK_TOPPKLASS_2026-12-16.md`); nästa Ma3c-område i planeringens ordning |
| 6 Uppgiftslabbets arbetsflöde och mobilvy | ej påbörjad | – | – |

## Skärmbilder

(inga ännu)

## Logg

| Datum | Session/fas | Vad gjordes | Filer |
|---|---|---|---|
| 2026-12-16 | planering | Användarens granskning inskriven, ordning godkänd, arbetssätt bestämt. Kontrollerat: Ma1 3.459–3.463 identiska, Ma3c 3.877 dygnsmodell, 477 Ma3c-uppgifter börjar ”För funktionen …”, 155 förekomster av ”Pröva sambandet för de givna villkoren.” i Fy1. | `agent/KVALITETSLYFT_2026-12-16.md`, `CLAUDE.md` |
| 2026-12-16 | fas 5 (språksession, före fas 1) | Ma3c tangent_sekant (92 uppgifter: ”Tabellen/Grafen visar”, ”Den röda linjen är tangent”, ”För funktionen f” 46 → 25) och gransvarde (33). Egen mallseriekontroll per område (`tools/sprak-toppklass-2026-12-16.test.js`). Kloner som väntar på användarens beslut: Ma3c 1.1070–1.1077, 1.29/3.03, 1.09/1.488, 1.44/1.136, 1.103–1.115. | `agent/SPRAK_TOPPKLASS_2026-12-16.md`, `uppgiftermato1.js` |
