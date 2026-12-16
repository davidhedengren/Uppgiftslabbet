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

## Nästa steg i fas 2

En titt på hela träningspasset på mobil: graf före tabell när tabellen ska fyllas i, och facit och avläsning i en
fällbar rad. Svar genom att klicka i koordinatsystem kräver ny rättning och tas bara upp om användaren vill det.
Beslut om figurerna Ma1 4.02 och 4.50 (se fyndet ovan).
