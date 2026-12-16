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

## Nästa steg i fas 2

Svar i vanliga figurer (koordinatsystem med punkt att markera, tallinje), därefter en titt på hela träningspasset på
mobil: graf före tabell när tabellen ska fyllas i, och facit och avläsning i en fällbar rad.
