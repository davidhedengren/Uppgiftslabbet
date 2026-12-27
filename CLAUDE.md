# Uppgiftslabbet – instruktioner för Claude

För **AI-banken (ARTI1000X)**, läs [arbetsgången för AI](agent/AI_ARBETSGANG.md) och följ dess progressionslogg innan du fortsätter.

Claude är agenten som underhåller Uppgiftslabbet och Kunskapsgymmet. Innan du granskar, ändrar, synkroniserar eller levererar något i detta repo **ska** du läsa och följa:

1. `agent/ARBETSINSTRUKTION.md` – övergripande arbetsgång och modellbudget
2. `agent/INNEHALLSREGLER.md` – kontrollkedja för uppgifter, facit, ledtrådar, Kunskapsgymmet-kort och SVG
3. `agent/PEDAGOGISKA_REGLER.md` – förmåga, nivå, självrättning och svarsformat
4. `agent/KVALITETSKONTROLL.md` – checklistor före och efter ändring
5. `agent/GIT_OCH_BACKUP.md` – Git från flera datorer, banksynkronisering och backup
6. `agent/FACITMALL.md` – **standardmall för alla facit** i matematik och fysik (användarbeslut 2026-11-04)

Reglerna i `agent/` gäller Claude på samma sätt som de gällde Hermes.

## Kärnregler (gäller även innan dokumenten ovan har lästs)

- Kör `git status`, `git fetch origin --prune` och jämför med upstream före redigering. Användaren laddar ofta upp filer via GitHubs webb och arbetar från flera datorer.
- Använd aldrig force push. Committa och pusha när ett arbete är klart och kontrollerat, utan att fråga först (användarbeslut 2026-11-13).
- Uppgiftslabbet är master för de sju gemensamma bankerna. Kunskapsgymmet får bara synkade kopior, aldrig egna manuella ändringar. Sedan 2026-11-11 gäller samma sak AI-banken (`uppgifterai.js`, `strukturai.js`), som synkas oförändrad till Kunskapsgymmet som kursen ”Artificiell intelligens nivå 1” (kurs-ID `ai`).
- Bevara ID:n och radera aldrig uppgifter eller filer utan uttryckligt godkännande.
- Befintlig metadata och facit är referensmaterial, inte facit. Räkna själv.
- Heuristiska fynd får aldrig massändras.
- Ändra bara det användaren har bett om.

## Modellbudget för Claude

Inled varje nytt arbete med ”För det här jobbet föreslår jag …” (Sonnet eller Opus) med en kort motivering. Byt inte modell mitt i en lång session, eftersom det kräver en dyr omläsning utan cache. Föreslå i stället att användaren startar en ny session med rätt modell för jobbet. Sonnet räcker för mekaniskt och deterministiskt arbete. Opus behövs för svår matematik- och fysikgranskning, pedagogiska bedömningar, geometriskt SVG-arbete och komplex kod.

Avsnitt 7 i ARBETSINSTRUKTION (Luna/Sol/Astra) översätts så här: använd deterministiska verktyg först, starta inga subagenter för rutinkontroller, och fråga användaren innan en bred AI-granskning av många uppgifter.

## Pågående: kvalitetslyft i sex faser (användarbeslut 2026-12-16)

Ett stort jobb i båda tjänsterna efter användarens granskning: variantnyckel och kvalitetskontroll, svarsfält och mobilvy i Kunskapsgymmet, slumpning, pedagogisk återkoppling, redaktionell granskning och Uppgiftslabbets arbetsflöde. **Läs `agent/KVALITETSLYFT_2026-12-16.md` först**: den har bakgrund, ordning, arbetssätt, öppna frågor, lägestabell och logg. Uppdatera lägestabellen och loggen sist i varje session, så att nästa session kan fortsätta där du slutade. Fält som styr hur ett kort visas i Kunskapsgymmet (kedjor, fristående delar, `kgInstruktion`, svarsfält) står samlade i `agent/KG_SPECIALFLAGGOR.md`; lägg till nya fält där.

## Pågående: språkomskrivning av alla uppgiftstexter (användarbeslut 2026-11-17)

Uppgiftstexterna skrivs om för hand, område för område, så att de låter som lärarens egna prov. Rättningsinstruktioner läggs i `kgInstruktion` och visas bara i Kunskapsgymmet. Skriv aldrig ”svara med tecken”. Användaren vill att arbetet fortsätter område efter område utan att stanna. **Läs och följ `agent/SPRAKOMSKRIVNING_INSTRUKTION.md`**, som har stilguide, verktyg (`tools/sprak/`), arbetsgång och lägestabell. Ny text i uppgifter, även i andra arbeten, ska följa stilguiden där.

## Miljö på datorn `Hedav`

- Repona ligger i `C:\Users\Hedav\code\Uppgiftslabbet` och `C:\Users\Hedav\code\kunskapsgymmet`.
- Node.js v24 finns (`C:\Program Files\nodejs\node.exe`, på PATH). Kör `node --check`, `node tools/granska-uppgifter.js` och `node tools/granska-svg.js` (använder Chrome i `C:\Program Files\Google\Chrome\Application\`, tar ca 3 min, skriver `SVG_GRANSKNING.html/.json` som är gitignorerade). Testerna: `node tools/granska-uppgifter.test.js` och `node tools/granska-svg.test.js`.
- Backupsystemet i `GIT_OCH_BACKUP.md` finns på den andra datorn (`C:\Users\david\...`), inte här.

## Felrapporter från Kunskapsgymmet

Användaren klistrar in en logg ("Felrapporterade uppgifter · Kunskapsgymmet · datum", sparas även i `C:\Users\Hedav\code\felrapporter\`) med bank, uppgifts-ID, ev. del/spår, taggar och elevkommentarer. Uppdraget "lös felen i loggen" betyder: åtgärda varje rapport i master, synka till Kunskapsgymmet och rapportera per uppgift. Rutin:

1. Hitta uppgiften: bankkoden i hakparentes ger filen (fy1 → `uppgifter.js`, fy2 → `uppgifter2.js`, ma1 → `uppgifterma1.js`, ma2 → `uppgifterma2.js`, matf1 → `uppgiftermatf1.js`, mato1 → `uppgiftermato1.js`, mato2 → `uppgiftermato2.js`). Sök på `"id": "5.81"`. Filerna är stora (5–11 MB): använd `grep -n` + `sed -n` med `cut -c1-1500`, aldrig hela filen.
2. Räkna själv. Verifiera facit och `rättSvar` innan du bedömer om rapporten stämmer. Är facit rätt och rapporten saknar elevens svar: ändra inte facit, men kontrollera självrättningen (`enhetsJamforelse` i Kunskapsgymmets `index.html`) och rapportera att orsaken är okänd.
3. Åtgärda efter tagg:
   - *Frågan är otydlig*: skriv om uppgiftstexten (`t`) enklare och mer konkret. Behåll facit om matematiken inte ändras.
   - *Fel svar i facit*: räkna om; ändra `s`, `rättSvar`, `tolerans`, `svarEnhet` vid behov.
   - *Något annat* / kommentar om svårighet: bedöm kommentaren mot uppgiften (t.ex. `miniräknare`-flaggan, svarsformat, bildfel i SVG).
   - Elevens kommentar om en formulering gäller ofta **fler uppgifter**. Användaren vill då att liknande formuleringar tas bort i alla banker/uppgifter ("och ta bort liknande i andra uppgifter"). Sök brett med regex, räkna förekomster, ändra deterministiskt med ett Python-skript (utf-8, `newline=''`), ändra bara `t` (aldrig facit `s` utan skäl) och kontrollera diffen.
4. Redigera bara master i Uppgiftslabbet, kopiera därefter de ändrade bankfilerna till `kunskapsgymmet` (`cp`) och kontrollera med `cmp` att de är identiska.
5. Kontrollera att filen fortfarande är giltig JSON (Python: `json.loads` på `[`…`]`), `git diff --check`, `node --check` på bankfilen och att ingen tom `<p></p>` uppstått.
6. Committa och pusha när åtgärderna är kontrollerade: `git fetch`, jämför mot upstream, commit i båda repona (Uppgiftslabbet först), `git pull --rebase` i Kunskapsgymmet om remote ligger före (den får ofta ändringar i `index.html`/`sql/` från andra sessioner), push, hämta och verifiera `0 0` mot upstream.
7. Avsluta med en kort lista per uppgift: vad som ändrades, vad som lämnades orört och varför.

### Formuleringar och mönster att undvika i uppgifter

- Delkort i en uppgift med deluppgifter börjar alla med exakt samma inledning (`spelIntro`), eftersom Kunskapsgymmet visar dem som en kedja a → b → c och bara visar det som skiljer (felrapport Fy1 2.52, 2026-11-27; ersätter den äldre regeln att kort på träningsnivå 1–2 bara visar sina egna data). Det som ändras i en del (”i stället 30 kg”) och behövda mellanresultat står i delens fråga. Undantag: en del med ändrat kraftläge behåller egen text utan den gamla kraftbilden. Kontrollera frågans svarsenhet mot `svarEnhet` i det faktiskt visade delkortet.

Eleverna är gymnasieelever; texten ska vara enkel och konkret.

- Onödig modelljargong i uppgiftstexten, t.ex. "Försumma yttre horisontell impuls", "försumma yttre impuls", "masslösa kolvar och inkompressibel vätska", "samma lufttryck verkar ovanpå båda kolvarna". Det krånglar till uppgiften utan att hjälpa. Behåll bara förenklingar som verkligen behövs (luftmotstånd, friktion, hjulens rotationsenergi) och skriv dem i vardagligt språk. Impuls- och rörelsemängdsresonemang hör hemma i lösningen/ledtråden, inte som förbehåll i frågan. Ett bortstruket förbehåll ska inte ändra svaret.
- Otydlig fråga: skriv vad som söks och vem som gör vad ("Hur stor kraft måste du trycka med på pumpkolven…") i stället för passiva eller abstrakta formuleringar ("pumpkraften som balanserar bilens tyngd"). Förklara vad fackord avser (t.ex. "den stora kolven (lyftkolven)").
- Fråga som kräver ett ord eller en enhet: säg uttryckligen vad som ska skrivas ("Svara med ett ord", "Svara i m/s"), annars skriver eleven en hel mening och blir underkänd. Se till att `svarEnhet`/`svarFormat` låter eleven svara både med och utan enhet.
- Uppgifter markerade `miniräknare: false` som i praktiken kräver räknare (decimala radianer/grader, rötter, π numeriskt). Antingen byt siffror till exakta värden eller sätt `miniräknare: true`. Bedöm mot själva uppgiften.
- Facit där `rättSvar` bara godkänner ett format som eleven inte kan gissa (t.ex. bara "5" men inte "5 m/s").
- Figurer där text/beteckningar hamnar utanför bilden (SVG); se `agent/INNEHALLSREGLER.md` och `tools/granska-svg.js`.
- Allmänt: internt utvecklarspråk i elevtext, kryssprodukter, och nya uppgifter som är massproducerade. Användaren vill ha relativt unika uppgifter med egna sammanhang.
- Rationella uttryck: ”Ange för vilka \(x\) uttrycket inte är definierat.”, i ett eget stycke efter uttrycket. Inte ”vilka x-värden som måste uteslutas”, ”inte är tillåtna i originaluttrycket” eller ”förbjudna x-värden” (felrapport Ma3 1.28, 2026-12-02).
- Kraftkomposanter vid lutande plan och liknande uppdelningar skrivs \(F_x\) (längs planet eller riktningen) och \(F_y\) (vinkelrätt mot den), aldrig \(F_\parallel\) eller \(F_\perp\). Resultantens komposanter skrivs \(R_x\) och \(R_y\). Säg i rubriken med ord vilken riktning det gäller (användarbeslut 2026-12-08, `tools/sprak/fy1_fx_fy.py`).
- Diagram med mätpunkter och en redan anpassad linje (fysik): punkterna sprids tydligt runt linjen, och linjen går exakt genom ett rutkryss långt ut, så att eleven måste läsa av en punkt på linjen och inte ett mätvärde (användarbeslut 2026-12-09, felrapport Fy1 2.8, `tools/fy-anpassad-linje-rutkryss-2026-12-09.py`).
- Fysikfacit har inga summatecken (\(\sum\), Σ). Skriv \(F_{\text{upp}}=F_{\text{ned}}\), \(F_{\text{höger}}=F_{\text{vänster}}\), \(M_{\text{moturs}}=M_{\text{medurs}}\) och \(F_{\text{res}}\). En last i två snören visas med figur, inte med ”i samma vertikala plan” eller ”symmetriskt åt var sin sida” (användarbeslut 2026-12-21, Fy1 4.317, `agent/FY1_SNOREN_SUMMATECKEN_2026-12-21.md`).
- Spännkraften i snören, rep, linor, vajrar och kedjor heter \(F_s\) (s är ett index, inget synligt understreck), flera \(F_{s1}\), \(F_{s2}\). I figurer: F med nedsänkt s (`<tspan baseline-shift="sub">`). Inte S, T, \(F_{\text{rep}}\) eller \(F_{\text{lina}}\). Arbete \(W=F\cdot s\), kraftvektorer, periodtid och temperatur T berörs inte (användarbeslut 2026-12-21, felrapport Fy1 4.896, `agent/FY_SPANNKRAFT_FS_2026-12-21.md`).
- Spolar från sidan ritas som spole 1 i Fy2 3.97: främre halvvarv mörka och tjocka (`#a95628`), bakre ljusa och tunna (`#cfac91`), så att lindningsriktningen syns. Ingen pil ovanpå lindningen; strömmens riktning markeras alltid med pil på ledningen, även när bara storleken efterfrågas (användarbeslut 2026-12-21, `agent/FY2_SPOLAR_FIGURER_2026-12-21.md`).
- Begreppen interpolation och extrapolation används inte i uppgifter, facit eller ledtrådar (användarbeslut 2026-10-22, begreppen tas inte upp på gymnasiet). Skriv i stället vardagligt, till exempel ”inom det undersökta intervallet” och ”långt utanför mätvärdena”. Ma2 4.142 och 4.224 togs bort av detta skäl.

## Kurser och planeringar

Bankernas kursnamn → skolkurs: mato1 = Matematik 3c, mato2 = Matematik 4, matf1 = Matematik 5, fy1 = Fysik 1, fy2 = Fysik 2, ma1 = Ma1a/b/c, ma2 = Ma2a/b/c.

Lärarens planeringar ligger i OneDrive: `C:\Users\Hedav\OneDrive - Jönköpings kommun\Fysik\` och `...\Matematik\` (undermappar per kurs, ofta `Planeringar/`). Prioritera nyaste (t.ex. "2627"). `.doc`-filerna från 2026 är egentligen HTML; `Sparade planeringsfiler/Lektioner - *.json` har lektionslistor. Ma1b/1c och Ma2a/2b utgår från närmaste nya planering (Ma1a resp. Ma2c). Ma3c = vårdelen av "Planering Ma2c-3c 2627"; Ma4 = "Planering Ma4 25-26"; Ma5 = gamla Ma5-planeringar (VT22).

## Pågående omstrukturering: moment och delmoment

Mål (beslutat 2026-10-01): *moment* = en lektion i planeringen (= `omr`, ett kort i Kunskapsgymmet), *delmoment* = `familj` (2–5 per moment, minst 8 uppgifter var). Ordning: Fysik 1 → Ma1 → Ma2c → övriga. Gamla namn sparas i `omrTidigare`/`familjTidigare`; Kunskapsgymmets `migreraFamiljer()` flyttar elevresultat och räknar om historiken. Vid synk av `struktur*.js` måste Kunskapsgymmets avslutande `window.GRUPP… = {};` finnas kvar för kurserna som använder det. Ma2 använder sedan 2026-10-14 lektionskort med begränsade gemensamma moment; gamla samlingsgrupper har `historisk:true` för sparade uppdrag och får inte visas som nya kort (se ST02). Ma2c har sedan ST03 (2026-10-14) ett kort per planeringsavsnitt: 27 kort med 4–8 delmoment, där närliggande lektioner är samlade så att varje område får tillräckligt många uppgifter. Alla sju banker är klara och pushade 2026-10-01 (sist Ma4/mato2 och Ma5/matf1). Ma5 följer Planering Ma5 VT22 (kap 1, 2, 4) och NA16D 2018/19 (kap 3); Grafteori ingår inte längre i matf1 enligt lärarens kursavgränsning 2026-10-08 och ska inte läggas till. Ma4 följer Planering Ma4 24-25/25-26; trigonometriska kurvor i radianer ligger i ett eget moment efter Cirkelsektorn. Vid omstrukturering: peka också om genomgångarna i Kunskapsgymmets `typuppgifter-<bank>.js` (block sist i filen) och höj `BANK_VERSION`. Översikter: `C:\Users\Hedav\code\struktur-forslag\` (`fysik1.md`, `ma1.md`, `fy2.md`, `mato1.md`, `mato2.md`, `matf1.md`).

## Arbetssätt med användaren

- Svara på svenska, kortfattat; rapportera per uppgift vad som ändrats och vad som inte gjorts.
- Committa och pusha utan att fråga när arbetet är klart och kontrollerat. Gör båda repona i ett svep och verifiera mot remote.
- Verktyg på `Hedav`: Python, Bash och Node fungerar (skriv hjälpskript i sessionens scratchpad/`$TEMP`). Skriv Python-skript med filverktyget, inte via bash-heredoc, eftersom backslashes i LaTeX annars kan halveras. Läs/skriv bankfiler som utf-8; konsolutskrift av å/ä/ö kan se trasig ut utan att filen är det.
- Instruktionerna ovan ersätter inte kontrollen mot `agent/*.md`; läs dem vid innehållsändringar.

## Tidigare granskningar och skydd mot återkommande fel

### Facitmall – standard i hela Uppgiftslabbet (användarbeslut 2026-11-04)

Alla facit, i alla banker, skrivs enligt **`agent/FACITMALL.md`**. Kortfattat:

- numrerad steglista (`facit-v2 facit-stegvis`, `facit-steglista`) med rubriker som är specifika för uppgiften;
- **formeln eller regeln står alltid utskriven** i en rubrik, till exempel ”Tidlösa formeln: \(v^2=v_0^2+2as\)” eller ”Kvadreringsregeln: …”, aldrig bara i ord;
- fysik inleds med ”Givet och sökt” (tecken, positiv riktning, omvandlade enheter);
- insättning med enheter, därefter en svarsrad som stämmer med `rättSvar`;
- **andragradsekvationer löses grafiskt** i facit med SVG-graf och avläst skärningspunkt, och pq-formeln står som alternativ (`geogebra: true`);
- **pq-formeln, aldrig abc-formeln**, i alla kurser och banker, även fysik (användarbeslut 2026-11-06): normalform x² + px + q = 0 först;
- delfacit avslöjar inte senare delars svar, och långa rader bryts för mobil.

Förebilder: Fy1 `konstacc` (3.4–3.448) och Ma1 1.116. Mallen ersätter tidigare formuleringar om ”sammanhängande fysiklösning utan steglista”. Äldre facit görs om efter hand, område för område.

### Referens för tydliga matematiklösningar (2026-10-23)

Användaren har pekat ut **Ma1 #1.116** som förebild: tydliga, matematiskt
motiverade steg, relevanta mellanled och ett tydligt slutsvar. Använd dess
struktur vid nya och reviderade matematikfacit. Rubriker ska förklara vad
man gör (t.ex. ”Ta bort samma kvadratterm från båda leden”), inte bara heta
”Steg 1”. Visa beräkningen som leder till nästa rad och kontrollera svaret
när det tillför förståelse. Anpassa längden till uppgiften och radbryt långa
uttryck för mobilvisning. Fysikfacit följer sedan 2026-11-04 samma steglista,
se `agent/FACITMALL.md`.

### Facit, ledtråd och svar ska alltid granskas noggrant (användarbeslut 2026-10-25)

Varje ny eller omarbetad uppgift ska ha ett tydligt facit, en bra ledtråd och
genomtänkta svarsalternativ. Det gäller även vid stora påfyllnadsomgångar.
Detta är ett krav, inte något man gör om tid finns.

- **Facit i matematik** följer 1.116. Varje steg har en rubrik som förklarar
  vad man gör (`facit-rubrik`), och beräkningen står i samma steg. Visa
  mellanled och avsluta med en svarsrad. Vid resonemang ska facit förklara
  varför, inte bara konstatera.
- **Rubrikerna skrivs för just den uppgiften.** Läraren vill ha det exakt
  så (2026-10-25). En rubrik ska beskriva det som faktiskt händer i steget,
  till exempel ”\(x^2\) finns i båda leden och tar ut varandra” eller
  ”Gången finns på båda sidor, så hela ytan är \(8+2x\) lång”. Den får
  inte vara en allmän mallfras som ”Steg 2”, ”Förenkla” eller ”Lös
  ekvationen” som skulle passa på vilken uppgift som helst. Generera
  aldrig rubriker automatiskt. Lägg till en kontroll när den tillför
  förståelse.
- **Facit i fysik** följer `agent/FACITMALL.md`: givet och sökt, formeln
  utskriven i rubriken, insättning med enheter och en svarsrad med enhet
  och rimlig precision (ändrat 2026-11-04).
- **Ledtråden** är specifik för uppgiften och pekar mot nästa tanke eller
  metodval. Den får inte innehålla svaret, de insatta värdena eller den
  färdiga ekvationen när det är just modellvalet som tränas.
- **Flerval:** varje felaktigt alternativ har en kommentar som förklarar
  felet, och facit förklarar varför det rätta alternativet stämmer.
- **Före leverans:** rendera facit och ledtråd för varje nytt kort, inte
  bara frågan och figuren, och läs igenom dem. Bygg ut för tunna facit.
  Kontrollera att facit, svarsrad och `rättSvar` stämmer överens. Skriv i
  loggen att granskningen är gjord.

### Fysikfacit: formeln ska alltid stå (användarbeslut 2026-11-04, Fy1 konstacc)

Läraren vill ha tydligare fysikfacit med fler steg. Framför allt ska det
**alltid stå vilken formel som används**, inte bara en beskrivning i ord som
”hastighet är acceleration gånger tid”. Börja i Fy1:s kapitel ”Rörelse med
konstant acceleration” (`konstacc`) och följ samma mönster i övriga fysikfacit
som skrivs om.

- Facit är en numrerad steglista (`facit-stegvis`/`facit-steglista`) med
  specifika rubriker. Det ersätter för dessa facit den äldre regeln om löpande
  fysiklösning utan steglista.
- Typiskt: ”Givet och sökt” (med tecken, vald positiv riktning och omvandlade
  enheter) → ett steg vars rubrik namnger och visar formeln, t.ex.
  ”Tidlösa formeln: \(v^2=v_0^2+2as\)”, med en rad om varför den passar →
  ”Lös ut … och sätt in” → svarsrad.
- **Andragradsekvationer löses grafiskt** i Fy1 och ska alltid ha en grafisk
  lösning i facit: rita \(s(t)\)/\(h(t)\) och den vågräta linjen (eller
  t-axeln) som SVG, markera och läs av skärningspunkten. pq-formeln får
  stå kvar som ”Alternativ”. Sådana uppgifter får `geogebra: true`.
- Delfacit får fortfarande inte avslöja svaret på en senare del (se
  `agent/DELKEDJOR_OCH_FACIT_2026-11-01.md`). Välj hellre en formel som inte
  går via nästa dels svar, t.ex. sträckformeln med grafisk lösning i stället
  för att först räkna ut slutfarten.
- Bygghjälp och logg: `agent/FY1_KONSTACC_FACIT_2026-11-04.md`.

Läs `AGENTS.md` och `agent/FELMONSTER_OCH_BESLUT.md`. Sök tidigare beslut för
berörda uppgifts-ID:n och kör deras regressionstester före ändring och leverans.

## AI-banken: nivåindelning E/C/A (användarbeslut 2026-11-11)

AI-uppgifter nivåindelas enligt **`agent/AI_NIVAINDELNING.md`**, som bygger på
betygskriterierna för Artificiell intelligens nivå 1 (Gy25). Kortfattat:
E = känna igen principen och ta enstaka steg med given regel (träningsnivå 1–2).
C = genomföra en hel körning säkert och förklara varför, till exempel g runt
väggar, A*-spårning med lika värden eller beskärning med stöd (två nivåer,
givet mellanvärde, ett beslut) (träningsnivå 3). A = fullständig alfa–beta-
spårning samt att värdera heuristiker och generalisera (träningsnivå 4–5). Bedöm varje delkort för sig. Banken ska ha många E-uppgifter, minst cirka
55–60 % av delkorten. Nivåerna sätts i `tools/bygg-ai-nivaer-2026-11-11.py`, med
motiverade undantag i `OVERRIDE`. Skriptet körs sist i AI-byggkedjan.

AI-uppgifterna används både på övningsblad och prov i Uppgiftslabbet och som
självrättande kort i Kunskapsgymmet (användarbeslut 2026-11-11). Uppgiftslabbet visar
bara `t` och `s`, så de ska vara skrivna för papper: inga svarsinstruktioner för
automaträttning och inga påklistrade alternativ. Allt som rättningen behöver ligger i
`spelDelar`, till exempel svarsinstruktioner i parentes, `svarEtiketter`, formaten
`namnordning` och `namnmangd`, samt alternativ som bara finns i Kunskapsgymmet. Se
`agent/AI_KUNSKAPSGYMMET_KURS_2026-11-11.md`.

Kapitel enligt lärarens kurs (användarbeslut 2026-12-01, `agent/AI_AGENTER_MILJOER_2026-12-01.md`): kapitel 2
”Agenter, miljöer och sökalgoritmer” har områdena Agenter och miljöer (0.01–0.44), Sökproblem och val av algoritm (0.45–0.67,
`agent/AI_SOKPROBLEM_2026-12-01.md`), köer och stackar, BFS, DFS,
prioritetsköer, heuristik, A*, viktade vägar, minimax och alfa–beta; kapitel 3 är maskininlärning. Id:na är
oförändrade, så id-prefixet (0.–4.) är det gamla kapitlet, och byggskript och tester som menar det använder prefixet,
inte `kap`. PEAS och prestationsmått hör inte till kapitlet. Användaren valde 2026-12-01 också bort agenttyper
(inte genomgånget än), spelträd i praktiken och att konstruera heuristiker. Placeringen av varje uppgift står i
`tools/bygg-ai-omgruppering-2026-11-11.py`, som sätter `kap` efter området, skriver `strukturai.js` och sorterar
banken (kapitel, id-prefix, nummer). Varje kort har två delmoment. Nya AI-uppgifter måste läggas in där, annars
stoppar skriptet.
Notation i A* och girig bäst först (användarbeslut 2026-11-24): skriv f(n), g(n) och h(n), aldrig bara f, g
och h, i text, facit, ledtrådar, alternativ, tabellrubriker och svarsetiketter. För en bestämd nod skrivs
nodens namn: f(P), g(C1). Figurernas nodetiketter ”h = 2” står kvar. De äldre byggskripten (`bygg-ai-*.py`)
skriver den gamla notationen; kör `tools/sprak/ai_fgh_n.py` efter en ombyggnad.
Kort text i kapitel 1 (användarbeslut 2026-12-01, `agent/AI_KAP1_KORTARE_2026-12-01.md`): förebild 1.92. Beskriv
köer, stackar och uttagsordning bara där frågan kräver det. Labyrinternas grannordning står i delkortens
`kgInstruktion` och i en rad först i huvudfacit, inte i uppgiften. Uppgiftslabbet har öppna frågor; flervalen finns
bara i Kunskapsgymmets delkort. Inget ”Att fundera på” i uppgiften och inget ”Pröva på kartan” i facit (borttaget 2026-12-02). Jämförelsen
mellan algoritmer visas som bild eller en kort rad sist i facit.
Samma korta text gäller spelträden i kap 3 (läraren kallar dem ”kapitel 2”; 2026-12-01,
`agent/AI_SPELTRAD_KORTARE_2026-12-01.md`): en mening om sökmetoden (”Spelträdet söks igenom med minimax.” eller
”… med alfa–beta-beskärning (vänster gren först).”), sammanhanget med MAX, MIN och talens betydelse, och öppna frågor
på papper med ”Motivera.” på ja/nej-frågor. `ai_bankredigering.INTROS` har inte längre varianter för spelträd.
Labyrinterna i kapitel 1 är gångar med några avstickare, utan öppna 2 × 2-block av vita rutor (användarbeslut
2026-12-01, `agent/AI_GANGAR_2026-12-01.md`); bara 1.105 och 1.106 är öppna rutnät med flit. Nya kartor läggs i
`tools/ai-labyrintval.json`, och `tools/ai-gangar-2026-12-01.test.js` stoppar öppna block. Jämförelser mellan
algoritmer i samma labyrint är det mest värdefulla (BFS mot DFS: antal undersökta rutor och väglängd).
Båda reglerna (kort text och gånglabyrinter utan öppna block) gäller sedan 2026-12-02 även prioritetsköer, heuristik,
girig/A* och viktade vägar, alltså hela lärarens kapitel 2 (`agent/AI_INFORMERAD_KORTARE_2026-12-02.md`). Skriv ”Bestäm
g(P).”, inga mallmeningar, och lägg regeln vid lika värden i `kgInstruktion` och i en rad först i huvudfacit. Kartorna
står i `tools/ai-gangar-astar.json`.
Språk i hela AI-banken (användarbeslut 2026-12-02, `agent/AI_SPRAKGRANSKNING_2026-12-02.md`): även maskininlärningen (4.*) har
öppna frågor på papper och inga upprepade metodförklaringar. Skriv ”Vilket värde får roten?”, ”hittar” (inte ”returnerar”),
”falskt positivt”, ”8-pusslet” och ”f(n) = 7” med mellanslag. ”Motivera” en gång per uppgift. En pappersfråga får inte hänvisa
till alternativ som bara finns i Kunskapsgymmet eller avslöja en tidigare dels svar.
Kapitel 4 Maskininlärning (2026-11-12, `agent/AI_MASKININLARNING_2026-11-12.md`) har fem kort:
grunder, klassificeringsmatris, regression och gradientnedstigning, kNN och k-means, och en enkel
fördjupning om neurala nätverk (viktad summa, bias, stegfunktion och ReLU). Uppgifterna ska vara
ganska lätta, och begrepp utanför AI1 (till exempel residual och F1) används inte. Decimalsvar är tillåtna,
och nivån sätts i byggskriptet.

Efter granskningen 2026-11-12 (`agent/AI_GRANSKNING_2026-11-12.md`) gäller också:
- Delkortens facit nämner flervalsalternativen med deras text, aldrig med bokstav, eftersom
  Kunskapsgymmet blandar alternativen. Huvudfacit på papper behåller A–D.
- Ett alternativ får inte vara en ensam bokstav (”B”), eftersom det krockar med A–D på papper.
  Skriv ”Noden B” eller ”Rutan P”.
- Båda reglerna verkställs av `tools/bygg-ai-efterbearbetning-2026-11-12.py`, som körs efter
  omgrupperingen och före nivåskriptet.
- Varje område ska ha uppgifter för prov på alla nivåer: C även i köer, stackar och
  prioritetsköer, A även i sökningsdelen (värdera, generalisera), och E även i alfa–beta.

Spelträd (användarbeslut 2026-11-23, `agent/AI_SPELTRAD_NIVAER_2026-11-23.md`): träningsnivå 1 = rotens
minimaxvärde i små träd, 2 = samma i större träd, 3 = vilken gren som beskärs (en beskärning, C), 4 = flera
beskärningar i större träd (A), 5 = α och β i en given nod (A). Minimaxområdet har fristående kort
(`kgFristaendeDelar`, inga a → b → c i samma kort). Uppgifterna ska gärna ha mycket enkla tillämpningar som säger
vem som är MAX och MIN och vad talen betyder (vinst i kronor, batterier, minuter flygtid …), och facit säger vad
rotens värde betyder.

## Långsiktigt mål: många och varierade uppgifter på nivå 1–3

Användarbeslut 2026-10-22: varje område (`omr`, ett kort i Kunskapsgymmet) ska på sikt ha **50–100 kort på träningsnivå 1 och 2 tillsammans** (preciserat 2026-10-25). Nivå 3 ska också fyllas på, så att det finns varierad träning även där. Korten ska vara **mycket varierade**, så att eleverna kan mängdträna utan att känna att de får samma uppgift om och om igen. Fortsätt fylla på löpande när tillfälle ges, och prioritera de områden som har minst antal kort på nivå 1–2 (eller nivå 3) och som undervisas nu. Fyll inte bara på nivå 1.

Variation betyder mer än nya tal:

- olika sammanhang, frågeformer och representationer, till exempel text, figur, tabell, graf och flerval;
- olika svarsformer;
- olika delmoment (`familj`) inom området.

Det räcker inte att byta tal i samma mall, eftersom validatorns `VERY_SIMILAR_TEXT` och `EXACT_TEXT_DUPLICATE` fångar kloner. Undvik också identiska facit inom ett område. Nivå 1 betyder ett steg eller ett tydligt grundsamband, utan fällor. Kunskapsgymmet räknar ett kort som nivå 1 bara när `traningsniva` är 1 på uppgiften eller delkortet, så ange den uttryckligen.

Räkna själv, sträva efter figurer och följ verktygs- och avrundningsreglerna nedan. Logga varje påfyllnad i `agent/` och lägg till ett regressionstest.

## Figurer vid konstruktion och omarbetning

Användarbeslut 2026-10-13: när du konstruerar nya uppgifter eller gör om befintliga uppgifter ska du **alltid sträva efter att ha med en figur, om det är möjligt**. Bedöm för varje uppgift hur en figur kan hjälpa eleven att förstå situationen, tolka samband eller välja metod. Kretsar, laddningars placeringar, rörelser, krafter och geometri lämpar sig särskilt väl för egna SVG-figurer. Figuren ska bidra till förståelsen och kan vara schematisk; ange skala när skalenlig avläsning behövs.

Placera alla beteckningar, sträckor, vinklar, enheter och pilar tydligt och på rätt plats. Kontrollera modellen, geometrin och faktisk mobil-/datorvisning. Om uppgiften delas i Kunskapsgymmet ska varje kort få den figur och de givna värden som behövs för just det kortet. Förklarande figurer kan också användas i facit. Dokumentera kort om en figur inte hjälper eller inte är meningsfull för uppgiften.

## Statistik: standardavvikelse

Användarbeslut 2026-10-14: databeräkningar från listor, frekvenstabeller och histogram ska använda **Sx och n−1**, inte σx. Följ `agent/PEDAGOGISKA_REGLER.md`, avsnittet ”Statistik: Sx som räkningsstandard”. Fråga, facit, alla delkort och självrättning måste räknas om tillsammans. σ som given normalfördelningsparameter behålls. Det nya beslutet ersätter FP28–29:s tidigare val av beskrivande σx i rådatauppgifter; återställ inte gamla facit från den historiska granskningsloggen.

## Verktyg: senaste användarbeslutet 2026-10-14

Vid alla analyser, rättningar och nya/omarbetade uppgifter ska miniräknare och GeoGebra kontrolleras. Läs masterrepots `agent/PEDAGOGISKA_REGLER.md`, ”Verktygsval i varje granskning”. Tillåt miniräknare för beräkningar som inte görs snabbt i huvudet, såsom stora multiplikationer och numerisk trigonometri; neka bara när verktyget tar bort det som faktiskt prövas. Vi testar normalt inte huvudräkning eller aritmetiska handalgoritmer. Tillåt GeoGebra för digital grafanalys/ritning, statistik, regression och avancerade numeriska/symboliska beräkningar när digitala verktyg behövs. **GeoGebra innebär alltid också tillåten miniräknare.** Detta ersätter den tidigare miniräknarspärren för Sx-kort. Kontrollera huvuduppgift och delkort separat, och dokumentera beslut/undantag tillsammans med nivå, facit och självrättning.

## Avrundning utan uttalad precision (användarbeslut 2026-10-19)

Om frågan inte anger avrundning ska exakta, mer noggranna och korrekt avrundade
svar godkännas. Kräv inte ett dolt antal decimaler eller värdesiffror. Jämför
med facit avrundat till elevens precision, inte med en godtyckligt stor felmarginal.
Bevara krav på exakt form och angiven precision när frågan faktiskt ställer dem.
Antal och andra exakta heltal ska fortfarande vara korrekta; fel enhet eller
felaktigt avrundade tal ska inte godtas. Kontrollera detta i verkliga svarsfält.

## Fysik: konstanter slås upp i formelsamlingen (användarbeslut 2026-10-25)

Skriv inte naturkonstanter i fysikuppgifternas frågor eller ledtrådar. Det gäller
c, h, e, elektronens, protonens och neutronens massa, k, G, \(\mu_0\), Avogadros
tal, atommassenheten och viloenergier. Det gäller också omvandlingar som
”1 eV = 1,602·10⁻¹⁹ J”. Eleverna slår upp dem i formelsamlingen. Data som hör
till själva situationen, som mätvärden och atommassor för en viss nuklid, får stå
kvar. Självrättningen ska godkänna svar som räknats med vanliga värden, till
exempel både \(c=2{,}998\cdot10^8\) och \(3{,}00\cdot10^8\) m/s. Kontrollera
facit och tolerans med båda varianterna.

## Rena uppgifter i Uppgiftslabbet (användarbeslut 2026-11-23)

Uppgiftstexten `t` innehåller inga instruktioner om svarets form (avrundning, ”Svara exakt”, svarsform) och inga tabellvärden som eleven slår upp själv (specifik värmekapacitet, smältvärme, vattnets densitet, resistivitet osv.). Sådant står i `kgInstruktion`, som bara Kunskapsgymmet visar. **Densiteter** (och andra tabellvärden) står bara i `kgInstruktion`, aldrig i frågetexterna: varken i `t`, `spelIntro` eller delkortens `t`/`fraga` (användarbeslut 2026-11-27, felrapport Fy1 2.84 och förtydligandet ”i kunskapsgymmet kan de stå för att det ska bli rätt med rättningen … en egen del i koden”). Delkort som behöver värdet får det i sin egen `kgInstruktion`. Gasernas densitet och uppgifternas egna data står kvar i texten. Se `agent/FY1_REVISION_2026-11-27.md`. Undantag: när svarsformen är det som tränas, när värdet är uppgiftens eget, eller när ämnet annars inte framgår. Se `agent/FELMONSTER_OCH_BESLUT.md` (2026-11-23). Avsnitten nedan om svarsinstruktioner gäller därför Kunskapsgymmets text (`kgInstruktion`).

## Fysik: placering av svarsinstruktioner

Skriv enhet, avrundning och särskilda krav på svaret i parentes efter själva
frågan, även på fristående delkort: ”Hur lång tid är pilen i luften?
(Svara i s med två decimaler.)” Behåll nödvändiga förutsättningar och vald
positiv riktning. Kontrollera att enhet och precision stämmer med facit och
självrättning. Lägg inte till avrundningskrav som eleven inte behöver.

**Ändrat 2026-10-26 (användarbeslut, Fy1):** skriv inte ut avrundningskrav; precisionen
ligger i `svarVardesiffror` och ±2 värdesiffror godtas vid korrekt avrundning. Skriv
enheten bara när den inte är underförstådd: när svaret inte ska ges i naturlig SI-enhet
(kJ, mN, cm, kWh, %, h …) eller när givna värden har en annan enhet av samma slag (km/h,
µm, g). Antal utan enhet rättas exakt. Se `agent/FY1_SVARSINSTRUKTIONER_2026-10-26.md`. Skriv inte
"likformig" om acceleration och skriv "fart", inte "fartbelopp". Behåll nödvändig
positiv riktning. Deluppgifter visas i Kunskapsgymmets deluppgiftskedja (a → b → c,
commit e48195f): alla delkort ska börja med **exakt samma** inledning och figur,
följt av bara delens fråga. Ett behövt mellanresultat skrivs i delens fråga. Ge
inte delkorten egna omformulerade inledningar, för då försvinner den gemensamma
inledningen och eleven upplever samma fråga igen.

### Standardavvikelse utan formel i Ma2 (2026-11-05)
Ma2-eleverna ska inte behöva känna till eller känna igen formeln för standardavvikelse. Utforma uppgift, alternativ, ledtrådar, facit och eventuella träningskort utan formeln eller dess täljare, nämnare och kvadratsumma. När standardavvikelsen ska beräknas: använd GeoGebra och visa hur data matas in och Sx läses på raden s. Behåll tidigare beslut att använda Sx för datamaterial; ändringen gäller undervisningsmetoden, inte val av statistiskt mått. Ändra uppgifter som annars kräver formeln så de kan lösas med kursens begrepp och verktyg.
