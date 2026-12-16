# Kvalitetslyft fas 2: svarsfält och mobilvy i Kunskapsgymmet (2026-12-16)

Session: Claude Opus 5.5. Plan och bakgrund: `agent/KVALITETSLYFT_2026-12-16.md`. Bara Kunskapsgymmets egen fil
`index.html` och ett nytt test ändrades. Inga banker ändrades och rättningen är oförändrad.

Öppen fråga 1, ”ska det nya först ligga bakom en inställning?”, besvarades **nej, direkt för alla** (2026-12-16).

## Vad som ändrades

### 1. Svar direkt i värdetabeller (`svarITabell`, `tabellKoppling`, `tabellSvarsceller`)

När en tabell i den visade uppgiften har lika många frågetecken som svarsfält, och varje fälts etikett pekar ut exakt
en frågeteckencell, flyttas svarsrutan in i cellen. Etiketterna som känns igen:

- ”x när y = −3” (raden eller kolumnen x, där y-raden har −3), i vågräta och lodräta tabeller;
- ett namn på en rad eller kolumn med exakt ett frågetecken (”x”, ”y” i Ma1 2.760 och 2.816);
- ”A: d” (raden A, kolumnen d), som i Fy2 5.28.

Kopplingen måste vara ett till ett. Annars visas fälten som förut under uppgiften. Ett ensamt fält utan etikett
flyttas bara på ett helt kort (inte ett delkort), och bara när frågan efter tabellen säger att talet i tabellen söks
(”saknas”, ”saknade”, ”fattas”, ”frågetecknet”, ”tomma rutan”, ”ska stå”). Ma2 4.2070 (”Hur många personer valde
sommar?” efter en tabell med relativa frekvenser) och Fy1 8.717 (frågar efter resistansen, frågetecknet gäller strömmen)
får därför inga tabellrutor.

Rutan behåller id `ans-i`, sin plats i svarsplanen och sin Enter-rättning, så `checkAnswer` och `delSvarRatt` arbetar
som förut. Cellen speglar svarsradens läge (rätt, fel, låst) via en `MutationObserver`. Vid fel svar visas raden under
tabellen med fältets namn och rätt svar (”y när x = 0 · Rätt svar: −1”). Enheten följer med in i cellen om tabellens
rubrik inte redan har den (”Volym (liter)”). `kedjaSpara` läser svaren i fältens ordning, och mobilens fokushjälp
(`hallSvarsrutaSynlig`) håller hela tabellen ovanför tangentbordet.

49 kort får svar i tabellen 2026-12-16 (Ma1 42, Ma2 4, Ma3c 1, Fy1 1, Fy2 1), varav 30 med flera fält
(29 värdetabeller i Ma1 2.660–2.816 och Fy2 5.28) och 19 med ett ensamt fält. Listan är låst i testet, så att
en ny bankuppgift som får tabellrutor syns och granskas.

### 2. Enheten en gång, direkt efter rutan

Förut: ”Svara i min” över rutan, ”Svar i min” i rutan och knappen ”Enhet min” i teckenraden (Ma1 2.550 b). Nu: ”min”
direkt till höger om rutan (`.svarsuffix`, med ”Svara i” för skärmläsare). Enhetsknapparna i teckenraden är borttagna.
Kontrollerat i alla banker 2026-12-16: alla 12 082 talfält med `svarEnhet` godtar svaret utan enhet (fysik med
rekommenderat antal värdesiffror), så eleven behöver aldrig skriva enheten. Långsvar och självbedömda fält behåller
raden ”Svara i …”. `sifferlage` är oförändrad: fält med enhet får fortfarande bokstavstangentbord (test
`mato1-inmatning-2026-10-16.test.js`).

### 3. Teckenraden efter svarsformat (`symbolUrval`, ”Fler tecken”)

- Talsvar (`numeriskt`, `heltal`, `decimalform`, `procent`, `grader` m.fl., eller ett talfacit utan format, och inte
  ”exakt” i frågan): minus och decimalkomma. Fysik och frågor om tiopotenser får också ·10ⁿ, men aldrig uppgifter i
  `decimalform` (”Skriv 6,02·10⁴ i decimalform”). Alla matematikkort som visar ·10ⁿ godtar svaret 2,5·10^(6).
- Uttryck i matematik: −, x², xⁿ, a/b, √, ( ). π när facit, frågan eller formatet (`polar*`) har π; i när facit har
  imaginära tal eller frågan nämner komplexa tal; e när facit har e eller frågan har e^ eller ln; {, } och ∅ för
  mängdformat eller när facit har ∅. Olikhetstecknen för intervall som förut.
- Textsvar (`text`, `kort_text`, `alternativ`, `val`): inga tecken framme.
- Allt annat ligger bakom knappen ”Fler tecken”, så inget tecken har försvunnit. AI-kursen har bara minus, som förut.

### 4. Mindre ovanför uppgiften på mobil

XP-mätaren ligger på samma rad som Avsluta och passets punkter (bryts bara om raden blir smalare än 110 px). Raden
”← Föregående · Uppgift 1” döljs på mobil när knappen är avstängd (första uppgiften, inte i Öva igen). Uppgiftstexten
börjar 144 px ned i stället för 235 px (390 × 844, Ma1 2.716 och 2.550 b).

Inte gjort i den här omgången (planen säger ”senare”): svar i figurer, graf och tabell i annan ordning, fällbar
facitrad, räknare ”0 av 5 ifyllda”.

## Kontroller

- Rättningen före och efter: `tools/kg-sjalvrattning-kontroll.cjs` i alla åtta banker, 40 078 kort, samma utfall
  (Fy1 4.30 d och 5.591 b underkänns redan före ändringen; Ma3c jämfördes med den nya banken efter den andra sessionens
  synk c8a806e, 5 897 kort och 0 fel med både gammal och ny kod). Facit utan enhet godtas i alla 12 082 talfält med enhet.
- Kunskapsgymmets nodtester (`tools/*.test.*`) och webbläsartester (`tools/*.browser.{cjs,js}`) på HEAD och på den
  nya versionen: nodtester 228 av 253 godkända både före och efter, och samma filer. Webbläsartester 48 av 130
  före och 49 av 131 efter (det nya testet inräknat). De fyra som skilde sig gick igenom ensamma på den nya versionen
  (tidsgräns under hög belastning). Många äldre webbläsartester fallerar redan på HEAD i den här miljön, till exempel
  `pi-symbolrad-2026-10-14` (söker en knapp ”Bråkstreck” som inte finns); de fallerar på samma sätt efter.
- Nytt test `kunskapsgymmet/tools/kvalitetslyft-svarsfalt-2026-12-16.browser.cjs`: listan över tabellkort, oberoende
  kontroll av att varje ”A när B = v”-ruta står i rätt cell, samma `partResults` med och utan tabellrutor (Ma1 2.716,
  2.760, Fy2 5.28), en synlig enhet i Ma1 2.550 b, teckenraden (Ma1 2.550 b, 0.236, Fy1 2.38 a, Ma4 1.37, Ma3c 1.93,
  AI), att ·10ⁿ i matematik ger godkända svar, och mobilens topp.
- Skärmbilder på mobil (390 × 844) och dator (1280 × 900) av Ma1 2.716 (tom och ifylld med ett fel), Ma1 2.550 b,
  Fy2 5.28, Ma1 2.760, Ma1 0.797 och Fy1 3.4. Edge med tillfällig profil (Chrome-policyn på datorn tvingar riktig
  profil). Urval sparat i `granskning/2026-12-16/fas2/` (före och efter).

## Omgång 2: svar i figurer (2026-12-16, Claude Opus 5.5)

### Kartläggning

9 311 kort i Kunskapsgymmets sju matematik- och fysikbanker har en SVG-figur. Det som går att besvara i figuren utan
att ändra rättningen:

- **Ett ”?” i figuren och ett talsvar som rättas automatiskt:** 156 hela kort. Det är trianglarnas okända sidor, grenar
  i träddiagram, mätare i kretsar och staplar som saknas.
- **Markera en punkt i ett koordinatsystem eller rita in en graf:** ungefär 90 kort. Eleven bedömer alla själv mot facit,
  så att svara genom att klicka i figuren skulle kräva en ny rättning. Inte byggt.
- **Läsa av en tallinje (”Vilket tal markerar P?”):** ett tiotal kort. Punkten har en bokstav i stället för ”?”. Inte
  byggt.

### Prövat och förkastat

Två varianter prövades för alla 156 kort och visades för användaren:

1. Svaret speglades vid frågetecknet medan eleven skrev.
2. Svarsrutan flyttades in i figuren, som i värdetabellerna.

Användarens beslut: ingen ruta i vanliga figurer (trianglar, kretsar, grafer, stapeldiagram), där den inte tillför
något. Rutan används bara där figuren är en ifyllnadsstruktur, som tabeller och träddiagram.

Granskningen av de 156 figurerna gav ett fynd för banken. I sex kort står frågetecknet för en annan storhet än den
som frågas efter:

- Ma1 4.02: ”?” vid den lodräta kateten, men x efterfrågas.
- Ma1 4.50: ”?” vid den vågräta kateten, men h efterfrågas.
- Ma1 4.591: ”?” vid en sida, men hela staketet efterfrågas.
- Mato2 4.751: ”?” vid halva arean, men hela integralen efterfrågas.
- Fy1 5.825: ”?” vid farten, men energin efterfrågas.
- Fy2 4.556: ”?” vid nivåns energi, men fotonen efterfrågas.

Ma1 4.02 och 4.50 kan förvirra eleven, eftersom två olika okända är utmärkta. De har inte ändrats här och behöver ett
beslut i bankgranskningen.

### Byggt: svar direkt i träddiagram

Ett helt kort (inte delkort) med exakt ett ”?” i ett diagram märkt ”Träddiagram” (aria-label eller title) och ett
talsvar som rättas automatiskt får svarsrutan på grenen, där frågetecknet stod. Det gäller Ma1 5.600, 5.601, 5.602,
5.604, 5.608, 5.609, 5.647 och 5.656.

- Rutan behåller sitt id `ans-0`, sin Enter-rättning och sin teckenrad. Efter rättningen blir den grön eller röd, och
  vid fel visas rätt svar under uppgiften (”Talet vid frågetecknet”, samma rad som för tabellrutor).
- Rutan läggs mitt på frågetecknet. Skulle den täcka någon annan text i diagrammet flyttas den så kort sträcka som
  behövs. Finns inget fritt läge står den kvar under uppgiften som förut.
- Diagram med flera ”?” (Ma1 5.123, 5.157, 5.610) och delkort ändras inte.
- När eleven skriver på mobilen hålls hela diagrammet synligt ovanför tangentbordet, om det får plats.

### Kontroller

- Rättningen: `tools/kg-sjalvrattning-kontroll.cjs` i alla åtta banker (40 049 kort med Kunskapsgymmets egna
  banker), samma utfall som före omgången. Fy1 4.30 d och 5.591 b underkänns redan före.
- Kunskapsgymmets nodtester: 228 av 253, samma filer som före. Webbläsartester: 56 av 132. Inget test som gick igenom
  förut fallerar, och sex äldre tester gick nu igenom (mindre belastning).
- Nytt test `kunskapsgymmet/tools/kvalitetslyft-traddiagram-2026-12-16.browser.cjs`. Det kontrollerar på mobil
  (390 × 844) och dator (1280 × 900):
  - den låsta listan över de åtta korten,
  - att rutan inte täcker någon text,
  - att vanliga figurer, delkort och diagram med flera ”?” inte får någon ruta,
  - att samma svar ger samma `partResults` med och utan ruta (Ma1 5.600, 5.601, 5.647, 5.656),
  - att rätt och fel färgas och att rätt svar visas.
  Det tidigare testet `kvalitetslyft-svarsfalt-2026-12-16.browser.cjs` går fortfarande igenom.
- Skärmbilder på mobil och dator (Edge med tillfällig profil): `granskning/2026-12-16/fas2/svar-i-traddiagram-mobil.png`
  (Ma1 5.600 rätt, 5.601 fel, 5.656 rätt) och `svar-i-traddiagram-dator.png` (Ma1 5.608).

## Omgång 3: hela passet på mobil (2026-12-16, Claude Opus 5.5, Kunskapsgymmet c1a66ad)

### Genomgång

Ett helt pass i Ma1 spelades på mobil (390 × 844) i området med värdetabeller, med bilder före och efter varje
Kontrollera. Det som återstod av förslaget i `granskning/2026-12-16/02-mobilvy-vardetabell-enhet.png` gällde
tabellkorten:

- I sju kort stod grafen under tabellen. När eleven skriver hålls tabellen strax ovanför tangentbordet, så grafen
  hamnade bakom tangentbordet.
- Rutorna öppnades en i taget (”Svar 1 av 5”), och varje ruta rättades för sig.
- Vid fel visades rätt svar på en egen rad under uppgiften, långt från cellen.
- Teckenraden och skrivhjälpen fanns kvar efter rättningen, fast inget längre gick att skriva.

Tabellen får plats på mobilens bredd i alla 49 tabellkort (bredast är 320 av 356 px). Raden ”Uppgift 12” i ett pass
med åtta uppgifter kom från skriptet, som hoppade över självbedömda uppgifter. Kedjornas delar räknas som egna
uppgifter också i passets punkter, så numreringen stämmer i vanlig användning.

### Byggt

- **Graf före tabell** (`grafForeTabell`): står grafen direkt efter en tabell med svarsrutor, flyttas den ovanför
  tabellen, på mobil och dator. Det gäller Ma1 2.667, 2.695, 2.698, 2.716, 2.725, 2.732 och 2.740. Ingen av texterna
  hänvisar till ”ovan” eller ”nedan”; en sådan text skulle stoppa flytten. Ma1 2.776 har redan grafen först. I en
  deluppgiftskedja flyttas aldrig något mellan delarna.
- **Alla rutor öppna samtidigt** i tabellkort med flera rutor, med räknaren ”3 av 5 ifyllda”. En Kontrollera rättar
  hela tabellen (`kontrolleraTabell`): delarna rättas i tur och ordning av samma kod som förut, så `partResults`, XP
  och felloggen blir desamma. En tom ruta stoppar rättningen (”2 rutor i tabellen är tomma.”). Enter i en ruta går
  vidare till nästa tomma ruta. Delar som eleven själv jämför med facit behåller den stegvisa ordningen; i dag har
  inget tabellkort en sådan del.
- **Rätt svar i den röda cellen**, direkt under elevens svar. Raden under uppgiften visas inte längre för tabellkort.
- **Efter rättningen** döljs teckenraden i alla kort. I tabellkorten döljs också skrivhjälpen och den tomma rubriken
  ”Ditt svar”.
- **Tabeller i lösningen** har ram och luft, som tabellerna i uppgiften. 188 lösningar och delfacit har en tabell
  (Ma1 52, Ma3c 68, AI 55, Ma2 12, Fy1 1), och alla visades tidigare utan ram, som lös text (”x −4 0 2 4 6”). Facit och
  avläsning ligger kvar bakom ”Visa lösning”, som redan är den fällbara delen; rätt svar för varje cell står nu i
  cellen.

Inte byggt: uppgiftsnummer och nivå på samma rad. Raden ”← Föregående · Uppgift 4” tar 43 px från och med andra
uppgiften, men en flytt in i kortets topp rör tre vyer och navigeringen bakåt och tas hellre i en egen omgång.

### Kontroller

- Rättningen: `tools/kg-sjalvrattning-kontroll.cjs` i alla åtta banker, samma utfall som före omgången.
- Nytt test `kunskapsgymmet/tools/kvalitetslyft-tabellpass-2026-12-16.browser.cjs`:
  - den låsta listan över kort där grafen flyttas, och att ingen graf står kvar under en tabell med rutor,
  - att alla rutor är öppna och att räknaren stämmer i alla 30 tabellkort med flera rutor,
  - samma `partResults` och samma resultat som rättning en ruta i taget, med facit, ett fel och två fel i alla 30 kort,
  - att en tom ruta och Enter inte rättar något,
  - rätt svar i cellen, och att teckenraden, skrivhjälpen och raderna under uppgiften är dolda efter rättningen,
  - att graf och tabell tillsammans får plats ovanför mobilens tangentbord i Ma1 2.716,
  - att tabellen i lösningen har ram och luft.
- `kvalitetslyft-svarsfalt-2026-12-16.browser.cjs` och `kvalitetslyft-traddiagram-2026-12-16.browser.cjs` går
  fortfarande igenom.
- Kunskapsgymmets nodtester: 228 av 253, samma filer som före. Webbläsartester: 56 av 133, samma som före
  omgången, med det nya testet inräknat. `ai1-kurs-2026-11-11` behöver en server på port 8027 och går igenom med en.
- Skärmbilder (Edge med tillfällig profil): `granskning/2026-12-16/fas2/tabellpass-ma1-2.716-mobil.png` (före och
  efter: tom, medan eleven skriver, rättad med ett fel) och `tabellpass-ma1-2.716-dator.png`.

## Omgång 4: kortets topp och teckenrad för textsvar (2026-12-16, Claude Opus 5.5, Kunskapsgymmet e3b1d58)

### Uppgiftsnummer och nivå på en rad

Från andra uppgiften i ett pass låg raden ”← Föregående · Uppgift 4” över kortet. Nu står pilen och uppgiftsnumret i
kortets topp, på samma rad som nivån (`passNavigationHtml("kort")`), i alla tre uppgiftsvyer. På mobilen visas bara
pilen (”Föregående uppgift” för skärmläsare), och på passets första uppgift ingen pil. På datorn står ”← Föregående”
kvar. Öva igen behåller raden över kortet, med Föregående, Framåt och förklaringen ”Övning utan XP”.
`passNavigationHtml()` utan värde ger samma rad som förut (`tools/pass-historik.test.js`). På mobilen börjar
uppgiftstexten 147–159 px ned från andra uppgiften, i stället för 187 px.

### Teckenrad för självbedömda textsvar

Självbedömda svar utan facit visade matematikens hela teckenrad, också för ”Har han rätt? Motivera ditt svar.”
(Ma1 2.445a), och raden var bredare än mobilen. Nu ligger alla tecken bakom ”Fler tecken” (`textfraga`) när:

- fältet har ett textformat (`text`, `kort_text` …) och inget facit, eller
- frågan har ett resonemangsord (motivera, förklara, beskriv, varför, jämför, tolka, bedöm …) men inget räkneord
  (beräkna, bestäm, lös, visa att, ange, ge ett exempel, hur stor, vilka värden …), inga deluppgifter a), b) och
  ingen formel (LaTeX, =, ^, olikhetstecken) i texten.

I bankerna gäller det 186 kort (Ma1 51, Ma2 21, Ma3c 11, Ma4 6, Ma5 9, Fy1 51, Fy2 37), men de flesta har
`spel:false` och kommer inte i träningen. I träningen gäller det 71 kort: Ma1 17, Ma2 4, Ma3c 2, Ma4 1, Ma5 8, Fy1 3 och
Fy2 36. Kartläggningen av alla 3 455 självbedömda och långa svar i bankerna visade att en bredare regel (bara resonemangsorden) också hade dolt tecknen
i matematiska resonemang som Ma1 2.200 (”För vilka heltal x … gäller att 2^x > x³?”), Ma1 0.286 och Ma3c 2.272 (”ge
ett exempel på en funktion g”). De behåller raden. Inget tecken har försvunnit, och rättningen påverkas inte.

### Självbedömda kort som finns kvar i träningen

Användaren påpekade att textuppgifterna är avstängda i Kunskapsgymmet. De flesta har mycket riktigt `spel:false`, men
i de kurser som undervisas nu kommer 75 hela kort och delkort utan automatisk del fortfarande i träningen (Ma1 56,
Ma2 5, Ma3c 12, Fy1 2), och eleven får XP efter sin egen bedömning. Listan
`granskning/2026-12-16/fas2/sjalvbedomda-kvar.md` (och `.json`) har ett förslag per kort: gör automatisk (39), stäng
av med `spel:false` (24) eller behåll (12, där en del redan rättas automatiskt). 81 delkort i kedjor med automatiskt
rättade delar föreslås få vara kvar. Inget kort är ändrat; användaren skriver beslutet i listan, och en session
genomför det i Uppgiftslabbet. Ma4, Ma5 och Fy2 (466, 234 och 381 självbedömda kort i träningen) tas när kurserna
står på tur i fas 4 och 5.

### Kontroller

- Rättningen: `tools/kg-sjalvrattning-kontroll.cjs` i alla åtta banker, samma utfall som före omgången.
- Nytt test `kunskapsgymmet/tools/kvalitetslyft-kortets-topp-2026-12-16.browser.cjs`, på mobil och dator:
  - uppgiftsnumret och pilen i kortets topp, på samma rad som nivån, och ingen rad över kortet i ett vanligt pass,
  - bara numret på passets första uppgift på mobilen, och att Föregående öppnar den förra uppgiften,
  - att Öva igen behåller raden över kortet,
  - det låsta antalet textsvar per kurs, fyra kort där tecknen ska ligga bakom ”Fler tecken” och sju där de ska vara
    framme.
- Kunskapsgymmets nodtester: 229 av 254 (det nya `variantpass.test.js` från fas 3 inräknat), samma filer som före.
  Webbläsartester: 57 av 135, inget test som gick igenom förut fallerar. Efter rebase på fas 3 (0c5c8d4) går
  `variantpass.browser.cjs`, `variantpass.test.js` och `pass-historik.test.js` igenom, liksom omgångarnas fyra tester.
- Skärmbild: `granskning/2026-12-16/fas2/kortets-topp-textsvar-mobil.png` (Ma1 2.445a och 2.446a som andra uppgift i
  ett pass, före och efter).

## Nästa steg i fas 2

- Beslut per kort i `granskning/2026-12-16/fas2/sjalvbedomda-kvar.md` (självbedömda kort som finns kvar i träningen).
- Beslut om figurerna Ma1 4.02 och 4.50 (se fyndet i omgång 2).
- Svar genom att klicka i koordinatsystem kräver ny rättning och tas bara upp om användaren vill det.
- Teckenraden för uttryck (−, x², xⁿ, a/b, √, parenteser) är något bredare än mobilen och går att svepa i sidled; den
  kan brytas på två rader eller få mindre knappar.
