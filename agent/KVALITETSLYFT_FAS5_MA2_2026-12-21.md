# Kvalitetslyftet fas 5 i Ma2c (2026-12-21)

Redaktionell granskning av Ma2c i `uppgifterma2.js`, område för område i planeringens ordning (kapitel 1 först: räta
linjen, ekvationssystem, algebra). Samma arbetssätt som i [Ma1a](KVALITETSLYFT_FAS5_MA1_2026-12-16.md): varje område
läses som ett träningspass. Facit skrivs enligt `agent/FACITMALL.md`, med rubriker för just uppgiften, svarsrad och
egna ledtrådar, också i delkorten. Svaren räknas om för hand och ändras inte utan skäl.

Verktyg: byggskripten använder `tools/fas5_hjalp.py`. `kor` klarar sedan 2026-12-21 att uppgifterna i Ma2-banken
står på två sätt: kompakt på en rad (de flesta äldre uppgifterna) eller med indrag. En ändrad uppgift skrivs i samma
form som den hade. Ma2-delkort har frågan i `fraga` (inte `t`), och tusentalsavgränsare görs hårda även där. Test:
`tools/kvalitetslyft-fas5-ma2-2026-12-21.test.js`.

Kända fel i Ma2-sviten före arbetet (oförändrade): `felrapporter-2026-10-22-1541`, `ma2-geogebra-regression-2026-11-05`,
`matematik-kommunikation` och `sprak-2026-11-17`. Validatorn gav 4793 uppgifter, 0 fel, 20 varningar och 168 info.

## `rata_linjens_ekvation`, första delen: 1.10–1.349

Byggskript: `tools/bygg-fas5-ma2-rata-linjens-ekvation-a-2026-12-21.py`. Alla 20 uppgifter är ändrade, och svaren är
desamma.

- 26 av områdets 114 facit saknade rubriker, och 54 hade ⇒-kedjor eller `\qquad`. I den här delen har alla steg nu
  rubriker som säger vad som görs, till exempel ”Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)” och
  ”Pröva \(a=0\): skärningspunkten ligger under \(x\)-axeln” (1.17).
- Åtta uppgifter hade samma ledtråd (”Utgå från vad riktningskoefficienten och skärningen med y-axeln berättar om
  linjen.”), och delkorten hade ingen ledtråd alls. Nu har varje uppgift och varje delkort en egen ledtråd.
- I 1.18, 1.57 och 1.103 räknade delfacit a) ut \(k\) med punkten där linjen skär \(y\)-axeln. Det är svaret på b).
  Nu används två andra rutkryss på linjen.
- Flervalet 1.66 hade samma kommentar på alla tre felaktiga grafer. Nu säger varje kommentar vad som är fel med just
  den grafen (A: \(y=2x-1\), C: \(y=0{,}5x+2\), D: \(y=-0{,}5x-2\), avlästa ur figuren).
- Linjen i 1.10 hade etiketten m, som lätt blandas ihop med m-värdet. Den heter nu L, och texten säger ”Grafen visar
  linjen \(L\)”.
- 1.58 och 1.349 hade `&lt;` och `&gt;` i formler; nu `\lt` och `\gt`. 1.58 har en kontroll med \(k=1{,}3\).
- 1.17 visar de två linjerna på var sin rad (en rad med `\qquad` var bredare än mobilskärmen), och i 1.90 är
  \(f(f(x))\) uppdelad på två rader.
- Delkortet 1.71 b) frågade efter \(f(6,5)\) med punkt som decimaltecken i formeln; nu \(f(6{,}5)\).

Kontroller:
- `kg-fler.cjs` gav 0 fel (31 kort).
- Alla 27 kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma fyra kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `rata_linjens_ekvation`, andra delen (1.708–1.1162), se nedan.

## `rata_linjens_ekvation`, andra delen: 1.708–1.713, 1.1076–1.1089 och 1.1153–1.1162

Byggskript: `tools/bygg-fas5-ma2-rata-linjens-ekvation-b-2026-12-21.py`. Alla 30 uppgifter är ändrade, och svaren är
desamma.

- 1.708–1.713 hade facit i löpande text. Nu är de steglistor med formeln i rubriken, till exempel
  ”Vinkelräta linjer: \(k_1\cdot k_2=-1\)” i 1.708. 1.709 prövar också de felaktiga punkterna.
- Elva facit hade ⇒-kedjor; nu en rad per steg.
- Mallrubrikerna ”Lös ut x”, ”Lös ut a” och ”Lös ut \(k\)” säger nu vad som görs, till exempel ”Subtrahera 3 och
  dela med 2” (1.1089).
- 1.1076, 1.1086 och 1.1088 saknade rubriker.
- Ledtrådarna har formlerna skrivna som matematik: ”Sätt \(y=0\).” i stället för ”Sätt y = 0.”.

## `rata_linjens_ekvation`, tredje delen: 1.1369–1.1432

Byggskript: `tools/bygg-fas5-ma2-rata-linjens-ekvation-c-2026-12-21.py`. 62 av 64 uppgifter är ändrade; 1.1371 och
1.1390 var redan bra. Serien hade redan rubriker, kontroller och flerval med kommentarer, så ändringarna är riktade:

- ⇒-kedjor och rader med flera likheter (`\qquad`, `\quad\text{och}\quad`, kommatecken) är delade i en rad per
  steg. Fem av raderna var bredare än mobilskärmen (1.1392, 1.1397, 1.1420, 1.1425 och pq-raden i 1.1432).
- Tolv mallrubriker (”Räkna”, ”Lös ut \(x\)”, ”Lös ut”) och sju rubriker som bara hette ”Kontroll” säger nu vad som
  görs eller kontrolleras, till exempel ”Kontroll: intäkter och kostnader är båda 3600 kr” (1.1425).
- 48 ledtrådar hade formler som vanlig text (”Skriv y = −2x + m …”). De är nu matematik. Ledtråden i 1.1399
  pekar ut vilka två linjer som ska skäras först.
- pq-stegen i 1.1399, 1.1400, 1.1430 och 1.1432 visar normalformen eller \(p\) och \(q\) före insättningen
  (Ma2-undantaget i `agent/FACITMALL.md`, avsnitt 4: pq-formeln räcker, och ingen graf krävs).

Följdrättning i första delen: `facitgranskning-2026-10-25.test.js` underkänner en ensam rubrik ”Kontroll”. Del B
fick specifika kontrollrubriker, och de tre i 1.90, 1.317 och 1.349 (del A, redan levererade) rättades på samma
sätt; byggskript a har samma text.

Kontroller:
- `kg-fler.cjs` gav 0 fel (95 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma fyra kända fel. De nya testblocken fallerar på den gamla versionen.

Området `rata_linjens_ekvation` (114 uppgifter, 112 ändrade) är klart.

Nästa: `linjara_representationer` (84 uppgifter), andra området i kortet Räta linjen, se nedan.

## `linjara_representationer`, första delen: 1.12–1.689

Byggskript: `tools/bygg-fas5-ma2-linjara-representationer-a-2026-12-21.py`. Alla 23 uppgifter är ändrade, och svaren
är desamma.

- Facit fick rubriker med formeln, till exempel ”Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)”. ⇒-kedjor
  och meningar utan innehåll (”Det ger riktningskoefficienten och därefter kan konstanttermen bestämmas.”) är borta.
- 1.684–1.689 och 1.234 hade facit i löpande text och är nu steglistor.
- Fyra uppgifter hade samma ledtråd (”… förändringen i y proportionell mot förändringen i x …”). De har nu egna
  ledtrådar, och delkorten i 1.12 och 1.123 har fått ledtrådar.
- Delfacit a) i 1.104 och 1.123 räknar inte längre ut \(k\), som är svaret på b).
- 1.233 löses med pq-formeln (\(p=-13\), \(q=36\), \(a=4\) eller \(a=9\)) i stället för en gissad faktorisering.
  1.265 är kortare.
- Tre rader var bredare än mobilskärmen (\(f(8)\) i 1.12, pq-raden i 1.233 och \(K(5)\) i 1.234) och är delade.
- Ledtrådarna i 1.104 och 1.234 behåller orden ”riktningskoefficienten” och ”oberoende”, som
  `delledtradar-2026-11-02.test.js` kräver.

Kontroller:
- `kg-fler.cjs` gav 0 fel (33 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma fyra kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_representationer`, andra delen (1.1048–1.1060, 1.1132–1.1141 och 1.1235–1.1240), se nedan.

## `linjara_representationer`, andra delen: 1.1048–1.1060, 1.1132–1.1141 och 1.1235–1.1240

Byggskript: `tools/bygg-fas5-ma2-linjara-representationer-b-2026-12-21.py`. 28 av 29 uppgifter är ändrade; 1.1133
var redan bra. Svaren är desamma.

- 1.1048–1.1059 hade facit utan rubriker. Nu har varje steg en rubrik, till exempel ”\(m\): \(y\)-värdet när
  \(x=0\)” (1.1048) och ”Gå ett steg bakåt till \(x=0\)” (1.1058).
- ⇒-kedjor, också inne i gathered-block (1.1235, 1.1236, 1.1237 och 1.1240), är delade i en rad per steg.
- Rubriker med bokstäver som vanlig text (”m är f(0)=−4; sätt in x = 10”) är skrivna som matematik.
- 1.1132 och 1.1235 har formeln för riktningskoefficienten i rubriken. 1.1139 och 1.1140 har fått en kontroll.
- Ledtrådar med formler som vanlig text (”Vad är y när x = 0?”) är nu matematik.
- Tabellen i 1.1237 är lodrät. I den vågräta bröts 2 040, 3 160 och 5 260 mitt i på mobilen, eftersom kolumnen
  med rubrikerna tog nästan halva bredden.
- 1.1140 behåller `\frac`, som `felrapporter-2026-12-07-1729.test.js` kräver.

Kontroller:
- `kg-fler.cjs` gav 0 fel (28 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma fyra kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_representationer`, tredje delen (1.1529–1.1560), se nedan.

## `linjara_representationer`, tredje delen: 1.1529–1.1560

Byggskript: `tools/bygg-fas5-ma2-linjara-representationer-c-2026-12-21.py`. 28 av 32 uppgifter är ändrade; 1.1531,
1.1539, 1.1546 och 1.1547 var redan bra. Serien hade redan rubriker med formler, kontroller och flerval med
kommentarer, så ändringarna är riktade:

- ⇒-kedjor och rader med `\qquad` är delade i en rad per steg. 1.1559 fick mellanledet \(32=4a\).
- Sju mallrubriker (”Formeln”, ”Lös ekvationen”, ”Sätt in värdena”, ”Läs av två punkter” med flera) och fem rubriker
  som bara hette ”Kontroll” säger nu vad som görs eller kontrolleras, till exempel ”Kontroll: båda tunnorna har
  12 liter efter 9 minuter” (1.1552).
- 15 ledtrådar hade formler som vanlig text (”Sätt in t = 2 i formeln.”). De är nu matematik.
- 1.1540 och 1.1554 använder namn i stället för ”hon” (Elsa och Sara).

Kontroller:
- `kg-fler.cjs` gav 0 fel (28 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma fyra kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `linjara_representationer` (84 uppgifter, 79 ändrade) är klart.

Nästa: `bestamma_linjara_funktioner`, tredje området i kortet Räta linjen, se nedan.

## `bestamma_linjara_funktioner`, första delen: 1.11–1.707

Byggskript: `tools/bygg-fas5-ma2-bestamma-linjara-funktioner-a-2026-12-21.py`. Alla 25 uppgifter är ändrade, och
svaren är desamma.

- De flesta facit saknade rubriker och hade ⇒-kedjor, divisioner med snedstreck (”k=(3-(-5))/(4-0)=8/4=2”) och
  hakparenteser med punkt efter. Nu har varje steg en rubrik, ofta med formeln, till exempel
  ”Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)”.
- 1.702–1.707 hade facit i löpande text och är nu steglistor.
- Fyra uppgifter (1.16, 1.19, 1.72 och 1.87) hade samma ledtråd (”Skriv linjen som y=kx+m. Använd de givna villkoren
  …”). De har nu egna ledtrådar, och delkorten i 1.138 har fått ledtrådar.
- 1.11 löses med pq-formeln (\(p=-9\), \(q=18\)) i stället för en gissad faktorisering, med kontroll i \(P\).
  Figuren med de två linjerna står kvar sist i facit.
- 1.16 visar båda fallen \(k=2\) och \(k=-2\) som egna steg, och 1.82 kontrollerar att \(P\) ligger i första
  kvadranten.
- En rad i 1.704 var bredare än mobilskärmen och är delad.

Kontroller:
- `kg-fler.cjs` gav 0 fel (27 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Sedan Fy1-ändringarna på main (fa2ae85c och ecf751de) fallerar
  också `kvalitetsrapport-2026-11-27.test.js` (4.647) och `mangdtraning-omraden-2026-12-04.test.js` (dubbla data i
  4.1377–4.1460). Båda fallerar likadant med den gamla Ma2-banken och rör inte det här arbetet.
- Det nya testblocket fallerar på den gamla versionen.

Nästa: `bestamma_linjara_funktioner`, andra delen (1.1061–1.1075 och 1.1142–1.1152), se nedan.

## `bestamma_linjara_funktioner`, andra delen: 1.1061–1.1075 och 1.1142–1.1152

Byggskript: `tools/bygg-fas5-ma2-bestamma-linjara-funktioner-b-2026-12-21.py`. Alla 26 uppgifter är ändrade, och
svaren är desamma.

- 1.1063, 1.1067 och 1.1069–1.1075 saknade rubriker. Nu har varje steg en rubrik, och de som räknar ut \(k\) har
  formeln: ”Riktningskoefficienten: \(k=\dfrac{y_2-y_1}{x_2-x_1}\)”.
- ⇒-kedjor och ett gathered-block (1.1151) är delade i en rad per steg.
- Rubriker med bokstäver som vanlig text (”Sätt in punkten (2, −3) för att få m”) säger nu vilken ekvation punkten
  sätts in i: ”Sätt in punkten \((2,\ -3)\) i \(y=-1{,}5x+m\)”.
- Ledtrådar med formler som vanlig text (”Startavgiften är m-värdet.”) är nu matematik. Ledtråden i 1.1062 var
  formeln själv och är nu en fråga.
- En rad i 1.1144 var bredare än mobilskärmen och är delad.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `bestamma_linjara_funktioner`, tredje delen (1.1497–1.1528), se nedan.

## `bestamma_linjara_funktioner`, tredje delen: 1.1497–1.1528

Byggskript: `tools/bygg-fas5-ma2-bestamma-linjara-funktioner-c-2026-12-21.py`. 29 av 32 uppgifter är ändrade;
1.1508, 1.1515 och 1.1516 var redan bra. Serien hade redan rubriker med formler, kontroller och flerval med
kommentarer, så ändringarna är riktade:

- ⇒-kedjor och rader med `\qquad` är delade i en rad per steg. 1.1524 och 1.1528 fick mellanled (\(-18=12k\) och
  \(3x=6\)).
- Sju mallrubriker (”Tolkning”, ”Skriv funktionen”, ”Lös ut \(k\)”, ”Lös ut \(m\)”, ”Lös ut \(a\)”) och sex
  rubriker som bara hette ”Kontroll” säger nu vad som görs eller kontrolleras, till exempel ”Kontroll: båda ljusen är
  18 cm efter 4 timmar” (1.1525).
- 22 ledtrådar hade formler som vanlig text (”Sätt in x = 4 och y = −3 i ekvationen.”). De är nu matematik.
- En rad i 1.1527 var bredare än mobilskärmen och är delad.

Kontroller:
- `kg-fler.cjs` gav 0 fel (29 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `bestamma_linjara_funktioner` (83 uppgifter, 80 ändrade) är klart, och därmed hela kortet Räta linjen
(`rata_linjens_ekvation`, `linjara_representationer` och `bestamma_linjara_funktioner`: 281 uppgifter, 271 ändrade).

Nästa: `linjara_ekvationssystem` (84 uppgifter), första området med ekvationssystem, se nedan.

## `linjara_ekvationssystem`, första delen: 1.25–1.351

Byggskript: `tools/bygg-fas5-ma2-linjara-ekvationssystem-a-2026-12-21.py`. Alla 22 uppgifter är ändrade, och svaren
är desamma.

- Facit saknade rubriker och hade ⇒- och ⟺-kedjor, hakparenteser med punkt efter och tomma meningar. Nu har varje
  steg en rubrik som säger metoden och vad som görs, till exempel ”Additionsmetoden: subtrahera den andra ekvationen
  från den första” (1.282).
- 1.281–1.284 hade bara ”Eliminera en variabel och lös sedan den återstående ekvationen. Lösningen blir …”. Nu visar
  de hela lösningen med kontroll i den andra ekvationen.
- Sex uppgifter hade två mallar till ledtrådar (”Försök få bort en av variablerna …” och ”Välj en metod som gör att
  en obekant kan elimineras.”). De har nu egna ledtrådar. Ledtråden i 1.258 (”Låt (v+e=26).”) är omskriven.
- 1.198 säger ”Ja, Maja har rätt.” i stället för ”eleven”.
- 1.257 visar alla tre fallen (\(a=1\), \(a=-1\) och övriga \(a\)) som egna steg.
- 1.306 och 1.351 har facit uppdelat i a), b) och c). En rad i 1.306 var bredare än mobilskärmen och är delad.

Kontroller:
- `kg-fler.cjs` gav 0 fel (22 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_ekvationssystem`, andra delen (1.696–1.950), se nedan.

## `linjara_ekvationssystem`, andra delen: 1.696–1.701, 1.936–1.950 och 1.1191–1.1199

Byggskript: `tools/bygg-fas5-ma2-linjara-ekvationssystem-b-2026-12-21.py`. Alla 30 uppgifter är ändrade, och svaren
är desamma.

- 1.696–1.701 och 1.942–1.949 hade facit i löpande text eller utan rubriker. Nu är de steglistor där systemet står
  uppställt och metoden står i rubriken, till exempel ”Substitutionsmetoden: sätt in \(a=b+4\) i \(a+b=30\)”
  (1.944).
- 1.936–1.950 hade samma mallrubriker i många uppgifter (”Kontrollera genom att sätta in värdena i båda
  ekvationerna”, ”Sätt in värdet i en av ekvationerna”, ”Ställ upp ett ekvationssystem med en obekant för varje
  okänd storhet”). Nu säger rubrikerna vad som görs i just den uppgiften, till exempel ”Pröva \((2,\ 4)\) i båda
  ekvationerna” (1.938).
- 1.1191–1.1199 hade ⇒-kedjor och rubriker som ”Lös ut x och räkna ut y”. Rubrikerna i 1.700 och 1.1197 som bara
  hette ”Kontroll” säger vad som kontrolleras.
- 1.698 handlar om Lina i stället för ”en kemist” och ”hon”.
- Ledtrådar med formler som vanlig text (”Skriv talet som 10a + b.”) är nu matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (30 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `linjara_ekvationssystem`, sista delen (1.1561–1.1592), se nedan.

## `linjara_ekvationssystem`, sista delen: 1.1561–1.1592

Byggskript: `tools/bygg-fas5-ma2-linjara-ekvationssystem-d-2026-12-21.py`. 31 av 32 uppgifter är ändrade (1.1568 är
redan bra), och svaren är desamma. Serien hade redan steglistor med metoden i rubriken, så ändringarna är riktade:

- ⇒-kedjor och rader med \qquad är delade i en rad per steg. Där ett steg hoppades över finns nu mellanledet,
  till exempel \(-5f=-55\) i 1.1581 och \(80p=280\) i 1.1590.
- Mallrubriken ”Kontroll: sätt in \(x\) och \(y\) i båda ekvationerna” säger nu vilka värden som prövas och var.
  Den stod i nio uppgifter, och i 1.1565 och 1.1573 prövades bara en ekvation. I 1.1575 prövas nu båda
  ekvationerna. ”Slutsats”, ”Lösningen” och ensamma ”Kontroll” säger vad steget visar.
- Ledtrådar där variabler och formler stod som vanlig text (”Sätt in x = −1 och y = 4”, ”y-termerna”) är matematik.
- I 1.1581 och 1.1588 står namnen Lisa och Åsa i stället för ”hon” och ”han”.

Kontroller:
- `kg-fler.cjs` gav 0 fel (31 kort).
- Alla kort visades på mobil och dator; inga rader är för breda. Rubrikerna i 1.1570 kortades efter skärmbilden.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `linjara_ekvationssystem` är klart: 84 uppgifter, varav 83 ändrade.

Nästa: `substitutionsmetoden`, se nedan.

## `substitutionsmetoden`, första delen: 1.26–1.341

Byggskript: `tools/bygg-fas5-ma2-substitutionsmetoden-a-2026-12-21.py`. Alla 27 uppgifter är ändrade, och svaren
är desamma.

- Facit skrevs förut efter en gemensam mall i löpande text: ”Den första ekvationen ger … Sätt in det uttrycket i
  den andra ekvationen. Efter insättning och förenkling fås \(3y-9=0\).” Själva insättningen syntes inte. Nu är
  varje facit en steglista:
  - rubriken säger vilket uttryck som sätts in var, till exempel ”Substitutionsmetoden: sätt in \(x=y+4\) i
    \(2x+y=17\)”;
  - insättningen och varje förenkling står på egen rad;
  - en kontroll i den andra ekvationen avslutar.
- ⇒-kedjor, \Leftrightarrow-kedjor och \boxed är borta.
- 1.153 säger ”Elias” i stället för ”eleven” och visar att felet är att \(-4\) flyttats utan teckenbyte.
- 1.341 visar pq-formeln med \(p=-6\) och \(q=7-m\).
- Ledtrådar med formler som vanlig text (”ett negativt x-värde”) är matematik.
- Två äldre tester styr ordvalet: 1.328 säger ”ingen lösning” och 1.327 ”den vertikala linjen”.

Kontroller:
- `kg-fler.cjs` gav 0 fel (27 kort).
- Alla kort visades på mobil och dator. Rubriker där formler bröts mitt i (1.60, 1.328) är omskrivna, och
  kontrollrubrikerna heter ”Kontroll i \(2x+y=17\)”.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `substitutionsmetoden`, andra delen (1.900–1.917 och 1.1208–1.1214), se nedan.

## `substitutionsmetoden`, andra delen: 1.900–1.917 och 1.1208–1.1214

Byggskript: `tools/bygg-fas5-ma2-substitutionsmetoden-b-2026-12-21.py`. Alla 25 uppgifter är ändrade, och svaren
är desamma.

- 1.900–1.917 hade två mallrubriker i nästan alla facit:
  - ”Substitutionsmetoden: sätt in uttrycket för den ena variabeln i den andra ekvationen”;
  - ”Sätt in värdet i en av ekvationerna”.
  Nu säger rubriken vilket uttryck som sätts in i vilken ekvation, till exempel ”Substitutionsmetoden: byt \(y\)
  mot \(x+1\) i \(x+y=7\)”. ⇒-kedjorna är delade i en rad per steg.
- 1.906, 1.910 och 1.916 förklarar parentesen, valet av variabel och kontrollen i egna steg.
- 1.1208–1.1214: aligned-block och rubriker som ”x tar ut varandra” är utbytta. Kontrollerna i 1.1210 och 1.1212
  står på formelrader.
- Rubrikerna ”Pq-formeln: …” och ”Sätt in p och q” finns kvar i 1.1210 och 1.1212, eftersom
  `tools/ma2-pq-metod-2026-11-04.test.js` kräver dem.
- 1.904 säger ”Alva” och svarsalternativet i 1.1213 ”Lisa har räknat fel” i stället för ”hon”.
- Ledtrådarna har formler som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (25 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `substitutionsmetoden`, sista delen (1.1593–1.1624), se nedan.

## `substitutionsmetoden`, sista delen: 1.1593–1.1624

Byggskript: `tools/bygg-fas5-ma2-substitutionsmetoden-c-2026-12-21.py`. Alla 32 uppgifter är ändrade, och svaren
är desamma.

- ⇒-kedjor och rader med \qquad är delade i en rad per steg, med de mellanled som saknades.
- Mallrubriker är utbytta: ”Lös ekvationen”, ”Tolkning”, ”Kontroll”, ”Theos fel”, ”Med linjer” och ”Kontroll:
  sätt in \(x\) och \(y\) i båda ekvationerna”. Rubriker som ”Sätt in \(x=6\)” säger nu också i vilken ekvation.
- pq-stegen i 1.1615, 1.1623 och 1.1624 visar normalform, \(p\) och \(q\). I 1.1623 delas ekvationen först med 2.
- 1.1597, 1.1609 och 1.1622 säger Omar, Theo och Mira i stället för ”han” och ”hon”.
- Ledtrådarna har formler som matematik.
- `tools/ma2-substitutionsmetoden-2026-12-10.test.js` förbjuder ”alltså” i den här serien, och det ordet används inte.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `substitutionsmetoden` är klart: alla 84 uppgifter är ändrade.

Nästa: `additionsmetoden`, se nedan.

## `additionsmetoden`, första delen: 1.27–1.352

Byggskript: `tools/bygg-fas5-ma2-additionsmetoden-a-2026-12-21.py`. Alla 25 uppgifter är ändrade, och svaren är
desamma.

- Facit var förut löpande text med ⇒-kedjor och mallrader, till exempel ”Addera ekvationerna. y-termerna tar då ut
  varandra: \((6)x=18\)” och ”Insättning ger \(y=-1\)”. Insättningen saknades ofta. Nu är facit steglistor:
  - rubriken säger vilken ekvation som multipliceras eller adderas och vilka termer som tar ut varandra;
  - insättningen står med;
  - en kontroll i den andra ekvationen avslutar.
- Särskilda uppgifter:
  - 1.61 löser \(a^2-a-6=0\) med pq-formeln och förklarar varför \(a=1\) inte är ett problem.
  - 1.145 jämför Ahmeds och Saras vägar i var sitt steg.
  - 1.149 har ett facit per del a)–c).
  - 1.173 och 1.237 använder \(v\) och \(b\) för antalet biljetter.
  - I 1.173 och 1.237 är subtraktionen flyttad till rubriken, eftersom raden blev för bred på mobil.
- Ledtrådarna har formler som matematik.
- `tools/fas5_hjalp.py` kan nu skriva tillbaka ett objekt som står mitt på en rad med andra objekt (1.172).
  Förut tolkades början av raden som indrag, och JSON blev trasig.

Kontroller:
- `kg-fler.cjs` gav 0 fel (25 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `additionsmetoden`, andra delen (1.918–1.935), se nedan.

## `additionsmetoden`, andra delen: 1.918–1.935

Byggskript: `tools/bygg-fas5-ma2-additionsmetoden-b-2026-12-21.py`. Alla 18 uppgifter är ändrade, och svaren är
desamma.

- Nästan alla facit hade samma två mallrubriker:
  - ”Additionsmetoden: addera ekvationerna så att en variabel försvinner”;
  - ”Sätt in värdet i en av ekvationerna”.
  Nu säger rubriken vilka termer som tar ut varandra och i vilken ekvation värdet sätts in. ⇒-kedjorna är delade i
  en rad per steg, och en kontroll avslutar.
- 1.918, 1.921 och 1.922 var rader utan rubriker och har nu steglistor.
- 1.923 och 1.930 visar både multiplikationen och vad som händer vid additionen.
- 1.932 jämför med Ebbas rad i ett eget steg.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `additionsmetoden`, sista delen (1.1241–1.1272), se nedan.

## `additionsmetoden`, sista delen: 1.1241–1.1272

Byggskript: `tools/bygg-fas5-ma2-additionsmetoden-c-2026-12-21.py`. 21 av 32 uppgifter är ändrade, och svaren är
desamma. Serien hade redan steglistor där rubriken säger vilka termer som tar ut varandra, ledtrådar med matematik
och flerval med kommentarer. Ändringarna är riktade:

- ⇒-kedjor och rader med \qquad är delade i en rad per steg. I 1.1269 är kontrollraden delad i två rader, eftersom
  den blev för bred på mobil.
- Mallrubrikerna ”Ny ekvation”, ”Kontroll”, ”Ställ upp ett ekvationssystem” och ”Lös ut \(a\)” säger vad steget
  gör, till exempel ”En ekvation för antalet rum och en för antalet sängar” (1.1259).
- 1.1268 säger ”Vera” i stället för ”hon”, både i uppgiften och i svaret.
- Redan bra: 1.1245, 1.1248–1.1252, 1.1260, 1.1263, 1.1265, 1.1266 och 1.1271.

Kontroller:
- `kg-fler.cjs` gav 0 fel (21 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `additionsmetoden` är klart: 75 uppgifter, varav 64 ändrade.

Nästa: `grafisk_losning_ekvationssystem`, se nedan.

## `grafisk_losning_ekvationssystem`, första delen: 1.28–1.342

Byggskript: `tools/bygg-fas5-ma2-grafisk-losning-a-2026-12-21.py`. Alla 20 uppgifter är omskrivna, och svaren är
desamma. Linjerna i figurerna lästes ut ur SVG-koden och jämfördes med facit innan något skrevs.

- Avläsningsuppgifterna hade ett kort stycke (”Läs av punktens x-värde och y-värde på axlarna”) eller samma
  GeoGebra-stycke, också där GeoGebra inte är tillåtet. Nu säger rubriken var linjerna korsar varandra och hur
  punkten läses av (rakt ner, rakt åt vänster, under \(x\)-axeln). En kontroll sätter in punkten i båda linjernas
  ekvationer, avlästa i figuren.
- 1.28, 1.107 och 1.227 har ett facit per del (a och b).
- 1.129 sätter in punkten i båda systemen och visar varför bara B passar.
- 1.118, 1.225, 1.229, 1.230 och 1.329 har en rad per steg i stället för ⇒-kedjor. 1.230 kontrollerar
  gränsfallet \(a=0{,}25\) med punkten \((8,3)\).
- 1.217 handlar nu om två mobilabonnemang (pris per gigabyte surf). Siffrorna är desamma.
- I 1.342 står ”Ange \(g\) exakt eller med tre decimaler.” i `kgInstruktion`. Facit börjar med den grafiska
  lösningen (linjen vrids kring \((0,-1)\)) och fortsätter algebraiskt.
- Ledtrådar skriver \(x\) och \(y\) som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (20 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `grafisk_losning_ekvationssystem` 1.675–1.683 och 1.983–1.992, se nedan.

## `grafisk_losning_ekvationssystem`, andra delen: 1.675–1.683 och 1.983–1.992

Byggskript: `tools/bygg-fas5-ma2-grafisk-losning-b-2026-12-21.py`. Alla 19 uppgifter är omskrivna, och svaren är
desamma. Linjerna i figurerna lästes ut ur SVG-koden och jämfördes med facit, också i 1.675 och 1.678 där axlarna
har kronor, minuter och centimeter.

- 1.675–1.683 hade ett eller två stycken. Nu är facit steglistor med avläsning och kontroll. 1.675 och 1.678
  kontrollerar med startvärde och ändring per minut eller timme.
- 1.983–1.990 hade mallrubrikerna ”Lösningen är skärningspunkten mellan linjerna” och ”Kontrollera genom att
  sätta in värdena i båda ekvationerna” med båda insättningarna på en \quad-rad. Nu säger rubriken var punkten
  ligger (till vänster om \(y\)-axeln, under \(x\)-axeln), och kontrollen har en rad per linje.
- Uppgifterna med tre linjer (1.676, 1.989) säger vilka skärningspunkter som inte hör till systemet.
- 1.992: det felaktiga alternativet ”Nej, den uppfyller ingen av dem” förklarar nu varför, i stället för
  ”Räkna igen.”
- Ledtrådar skriver \(x\), \(y\) och \(y=kx+m\) som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (19 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `grafisk_losning_ekvationssystem` 1.1174–1.1181 och 1.1229–1.1234, se nedan.

## `grafisk_losning_ekvationssystem`, tredje delen: 1.1174–1.1181 och 1.1229–1.1234

Byggskript: `tools/bygg-fas5-ma2-grafisk-losning-c-2026-12-21.py`. Alla 14 uppgifter är omskrivna, och svaren är
desamma. Serien hade redan steglistor. Linjerna i figurerna är kontrollerade mot facit.

- ⇒-kedjor, \quad- och \qquad-rader och en gathered-miljö (1.1230) har ersatts av en rad per beräkning.
- Allmänna rubriker (”Läs av skärningspunkten i figuren”, ”Läs av var linjerna skär varandra”) säger nu vilken
  punkt det gäller, till exempel ”Skärningspunkten ligger på rutlinjen \(x=3\), mitt mellan \(y=2\) och \(y=3\)”.
- Tunna facit har byggts ut. 1.1176 visar att linjerna möts i \((2,5)\), så att ekvationen har lösningen \(x=2\).
  1.1177 jämför lutningen hos alla tre linjerna.
- 1.1175 läser av grafen och kontrollerar med en ekvation. 1.1181 visar hur hörnen på \(x\)-axeln räknas ut.
- 1.1233 säger ”Ella har fel” i stället för ”Eleven har fel”.
- \(x\), \(y\), \(t\) och \(y=kx+m\) står som matematik i rubriker och ledtrådar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (14 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `grafisk_losning_ekvationssystem` 1.1625–1.1656, se nedan.

## `grafisk_losning_ekvationssystem`, sista delen: 1.1625–1.1656

Byggskript: `tools/bygg-fas5-ma2-grafisk-losning-d-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och svaren och
flervalen är desamma. Serien byggdes 2026-12-10 och hade redan steglistor. Linjerna i figurerna är kontrollerade
mot facit.

- Nio avläsningskort hade samma rubrik, ”Lösningen är skärningspunkten \((x,\ y)\), som ligger på båda linjerna”.
  Nu säger rubriken var linjerna korsar varandra (till exempel ”i tredje kvadranten, i \((-2,-1)\)”), och en rad
  säger hur punkten läses av.
- Kontrollerna hade båda insättningarna på en rad med \qquad. Nu står en linje per rad.
- ⇒-kedjor (1.1642, 1.1647, 1.1648, 1.1650–1.1656) har delats i en rad per steg.
- Rubrikerna ”Kontroll” och ”Exakt värde” säger vad som kontrolleras. 1.1645 räknar ut det exakta värdet med
  additionsmetoden.
- pq-stegen i 1.1644, 1.1651, 1.1654 och 1.1655 anger \(p\) och \(q\).
- Ledtrådar skriver \(x\), \(y\), \(k\) och \(m\) som matematik.
- Det äldre testet `ma2-grafisk-losning-2026-12-10.test.js` går igenom. Det förbjuder bland annat ”vågrät” och
  ”lodrät”, så linjerna \(y=-3\) och \(x=-1\) beskrivs som parallella med en axel.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `grafisk_losning_ekvationssystem` är klart: 85 uppgifter, alla omskrivna.

Nästa: `speciella_ekvationssystem`, se nedan.

## `speciella_ekvationssystem`, första delen: 1.31–1.343

Byggskript: `tools/bygg-fas5-ma2-speciella-ekvationssystem-a-2026-12-21.py`. Alla 24 uppgifter är omskrivna, och
svaren är desamma. Området har 47 uppgifter.

- Facit var löpande text utan rubriker. 1.285–1.288 hade dessutom samma facit (”Skriv ekvationerna på jämförbar
  form …”) oavsett system och svar. Nu säger rubriken vad som jämförs: vilken ekvation som delas eller
  multipliceras, vilka \(k\) och \(m\) linjerna har och vad det betyder för antalet lösningar.
- 1.31, 1.89, 1.115 och 1.141 har ett facit per del. 1.81 och 1.209 har fått ledtrådar i delkorten.
- 1.36 och 1.89 förklarar med en gemensam punkt på \(y\)-axeln varför systemet aldrig saknar lösning.
- 1.31 och 1.115 tar upp fallen där en koefficient blir 0 (systemet har då ändå en lösning).
- 1.343 räknar med faktorn \(c\) mellan ekvationerna och förklarar varför \(a=-4\) utesluts.
- 1.130: ”Endast svar krävs.” är borttaget ur uppgiften.
- Ledtrådar skriver \(x\), \(y\), \(k\) och \(m\) som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (30 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `speciella_ekvationssystem` 1.690–1.1228, se nedan.

## `speciella_ekvationssystem`, andra delen: 1.690–1.695, 1.1163–1.1173 och 1.1223–1.1228

Byggskript: `tools/bygg-fas5-ma2-speciella-ekvationssystem-b-2026-12-21.py`. Alla 23 uppgifter är omskrivna, och
svaren och flervalen är desamma. Linjerna i figurerna (1.690, 1.691, 1.695, 1.1167) är kontrollerade mot facit.

- 1.690–1.695 hade löpande stycken. Nu är facit steglistor med rubriker.
- I 1.1163–1.1228 upprepade stycket ofta rubriken ordagrant. Nu visar stycket något nytt: ett exempel, en
  skärningspunkt eller en kontroll.
- 1.692, 1.1170 och 1.1225 ställer upp kostnaderna eller beloppen och jämför dem.
- 1.1169 förklarar att varje linje med \(k\ne1\) ger en lösning, eftersom alternativen bara finns i
  Kunskapsgymmet.
- 1.1227 säger ”Kim säger” i stället för ”Han säger”.
- \(k\), \(m\), \(x\) och \(y\) står som matematik i rubriker och ledtrådar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (23 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `speciella_ekvationssystem` är klart: 47 uppgifter, alla omskrivna.

Nästa: `ekvationssystem_tre_obekanta`, se nedan.

## `ekvationssystem_tre_obekanta`, första delen: 1.32–1.345

Byggskript: `tools/bygg-fas5-ma2-tre-obekanta-a-2026-12-21.py`. Alla 28 uppgifter är omskrivna, och svaren är
desamma. Samtliga lösningar är räknade om.

- Facit var rader utan rubriker med ⇒-kedjor. Nu är facit steglistor där rubriken säger vilka ekvationer som
  adderas eller subtraheras och vilken variabel som försvinner. Varje steg har en rad per beräkning och en
  kontroll i en ekvation som inte användes sist.
- 1.291 och 1.295 hade bara en metodbeskrivning (”Sätt sedan in för att få z”) utan räkning. Nu genomförs
  elimineringen.
- 1.268 adderar alla tre ekvationerna (\(x+y+z=9\)).
- 1.77 använder att intäkterna \(60x\) och \(150z\) är lika och tillsammans blir \(300z\). Kontrollen räknar
  hela intäkten.
- Textuppgifterna (1.32, 1.165, 1.269, 1.292, 1.294, 1.321, 1.322, 1.345) börjar med vad variablerna står för.
- Breda rader är uppdelade så att de får plats på mobil, till exempel produkterna i 1.165 och 1.269.
- `tools/fas5_hjalp.py`: `kor` behåller nu radbrytningarna även när ett objekt börjar efter `},` på
  föregående rad (1.33 står direkt efter den kompakta första raden i Ma2-banken).

Kontroller:
- `kg-fler.cjs` gav 0 fel (28 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `ekvationssystem_tre_obekanta` 1.969–1.982 och 1.1182–1.1190, se nedan.

## `ekvationssystem_tre_obekanta`, andra delen: 1.969–1.982 och 1.1182–1.1190

Byggskript: `tools/bygg-fas5-ma2-tre-obekanta-b-2026-12-21.py`. Alla 23 uppgifter är omskrivna, och svaren är
desamma.

- Mallrubrikerna (”Lös ekvationerna en i taget, börja med den som bara har en obekant”, ”Sätt in värdet i en av
  ekvationerna”, ”Substitutionsmetoden: …”) är ersatta av rubriker som säger vilken ekvation som används och vad den
  ger. ⇒-kedjorna är uppdelade på en rad per beräkning.
- 1.972 sa ”båda ekvationerna” om tre ekvationer. Nu kontrolleras de en i taget, och flervalets kommentar till ”Nej”
  visar de tre insättningarna i stället för ”Räkna igen”.
- 1.973 har rubriker för stegen och säger varför en ekvation som inte stämmer räcker.
- 1.978 visar med ett exempel varför två ekvationer inte räcker för tre obekanta.
- 1.980, 1.1186, 1.1188 och 1.1190 börjar med vad variablerna står för.
- Ledtrådarna skriver variablerna som matematik (\(b=8\), \(x\)). Ledtråden i 1.980 talade om \(z\) och \(x\) som
  inte finns i uppgiften och frågar nu om antalet äpplen och päron.

Kontroller:
- `kg-fler.cjs` gav 0 fel (23 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `ekvationssystem_tre_obekanta` är klart: 51 uppgifter, alla omskrivna.

Nästa: `ekvationssystem_tillampningar`, se nedan.

## `ekvationssystem_tillampningar`, första delen: 1.37–1.326

Området har 88 uppgifter. Det delas i tre delar: 1.37–1.326 (29), 1.951–1.968, 6.04 och 1.1200–1.1207 (27) samt
1.1657–1.1688 (32).

Byggskript: `tools/bygg-fas5-ma2-ekvationssystem-tillampningar-a-2026-12-21.py`. Alla 29 uppgifter är omskrivna, och
svaren är desamma. Samtliga lösningar är räknade om.

- Facit var löpande text, rader utan rubriker eller ⇒-kedjor. Nu är facit steglistor: vad variablerna står för,
  ekvationssystemet, elimineringen eller insättningen med en rad per beräkning och en kontroll mot uppgiftens data.
- Biljett- och prisuppgifterna löses omväxlande med substitution och addition. 1.297 förenklar prisekvationen först,
  och 1.301 resonerar utifrån ”om alla vore juice”.
- 1.88 hade \(x\), \(y\) i ledtråden men \(s\), \(t\) i facit. Nu är det \(x\) och \(y\) i båda.
- 1.64 ger två exempel på avgifter som passar villkoret \(a-b=-320\).
- 1.313 a visade b-delens svar \((1;\,0{,}5)\) som exempel. Nu används \((1{,}8;\,0{,}4)\) och \((2{,}6;\,0{,}3)\).
- 1.314 a förklarar att cyklisten står still vid 3 km efter 15 minuter medan vandraren är vid 4,5 km.
- 1.313, 1.314 och 1.315: svarsordningen (”Ange först …”) är borttagen ur uppgiftstexten. Delkorten behåller den
  och har svarsetiketter.
- 1.38 och 1.271 har en ledtråd för varje del.

Kontroller:
- `kg-fler.cjs` gav 0 fel (38 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `ekvationssystem_tillampningar` 1.951–1.968, 6.04 och 1.1200–1.1207, se nedan.

## `ekvationssystem_tillampningar`, andra delen: 1.951–1.968, 6.04 och 1.1200–1.1207

Byggskript: `tools/bygg-fas5-ma2-ekvationssystem-tillampningar-b-2026-12-21.py`. Alla 27 uppgifter är omskrivna, och
svaren och flervalen är desamma. Linjerna i figuren i 1.963 är kontrollerade (A: \(y=50+2x\), B: \(y=10+6x\)).

- Facit var rader utan rubriker eller hade mallrubriker (”Ställ upp ett ekvationssystem med en obekant för varje
  okänd storhet”, ”Sätt in värdet i en av ekvationerna”), ⇒-kedjor och `gathered`. Nu börjar facit med vad
  variablerna står för. Rubrikerna säger vad som jämförs, till exempel ”Det andra köpet har ett dubbelrum mer”.
- Flervalen 1.951, 1.958, 1.966 och 1.1202 förklarar varför varje ekvation i det rätta systemet stämmer.
- 6.04 resonerar utifrån ”om alla vore tvåhjuliga” och visar sedan samma räkning med ekvationerna.
- 1.1203 adderar och subtraherar köpen. 1.1206 visar de nya priserna i kontrollen.
- 1.961 och 1.968 säger Malte och Sara i stället för han och hon.
- Ledtrådarna skriver variablerna som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (27 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `ekvationssystem_tillampningar` 1.1657–1.1688, se nedan.

## `ekvationssystem_tillampningar`, tredje delen: 1.1657–1.1688

Byggskript: `tools/bygg-fas5-ma2-ekvationssystem-tillampningar-c-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och
svaren och flervalen är desamma. Linjerna i figurerna (1.1660, 1.1672, 1.1683) är kontrollerade mot facit.

- Facit hade redan steglistor men med ⇒-kedjor, par av uträkningar på samma rad och mallrubriken ”Kontroll: sätt in
  värdena i båda ekvationerna”, som ofta bara visade en ekvation. Nu har varje beräkning en egen rad, och kontrollen
  säger vad som kontrolleras (intäkten, antalet ben, decemberräkningen …).
- Ensamma rubriker som ”Kontroll”, ”Slutsats”, ”Rimlighet” och ”Lös ut \(y\)” är ersatta.
- Ledtrådarna i 1.1673, 1.1682 och 1.1688 skriver variablerna som matematik.
- 1.1675: ”Hon säljer … Hon ställer upp” blev ”Totalt säljer Emma … Ekvationssystemet för försäljningen har
  lösningen”. 1.1678: ”Om 7 år är hon dubbelt så gammal som han” blev ”… är Saga dubbelt så gammal som Noah”.
- Det äldre testet `ma2-ekvationssystem-tillampningar-2026-12-10.test.js` förbjuder bland annat ”alltså”; 1.1688
  räknar därför ut tiden med en formel i stället.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `ekvationssystem_tillampningar` är klart: 88 uppgifter, alla omskrivna. Därmed är alla områden om
ekvationssystem i kapitel 1 klara.

Nästa: `multiplicera_parenteser`, se nedan.

## `multiplicera_parenteser`, första delen: 1.01–1.337

Området har 78 uppgifter och görs i tre delar: 1.01–1.337 (20), 1.1000–1.1100 (26) och 1.1305–1.1336 (32).
Byggskript: `tools/bygg-fas5-ma2-multiplicera-parenteser-a-2026-12-21.py`. Alla 20 uppgifter är omskrivna, och alla
svar är omräknade och oförändrade.

- Mallrubriken ”Använd distributiva lagen” och ⇒-kedjorna är borta. Rubrikerna säger vilka termer som multipliceras
  (”Multiplicera \(x\) och \(-7\) med båda termerna i \((x+3)\)”) och vilka termer som slås ihop.
- Produktraderna är uppdelade som \((x-7)(x+3)\) och \(=x^2+3x-7x-21\) på två rader, så att de får plats på mobil.
- ”Endast svar krävs.” är borttaget i 1.01, 1.83, 1.241 och 1.242. 1.01 och 1.241 fick samtidigt en annan
  inledning (”Skriv … utan parenteser”, ”Multiplicera ut”), eftersom de annars blev mallkopior av 1.1000, 1.1305 och 1.41.
- 1.330 är omformulerad till ”Produkten \((x+a)(x^2+bx+4)\) blir \(x^3+5x^2+10x+8\) när den multipliceras ut.
  Bestäm konstanterna \(a\) och \(b\).” 1.331 visar de två exemplen på var sin rad i stället för ett \qquad-par.
- Delkorten i 1.02, 1.134, 1.196 och 1.331 har egna delfacit. 1.02 har kvar en gemensam svarsrad i huvudfacit,
  som `ma2-svarsrader-2026-12-18.test.js` kräver.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `multiplicera_parenteser` 1.1000–1.1100, se nedan.

## `multiplicera_parenteser`, andra delen: 1.1000–1.1014 och 1.1090–1.1100

Byggskript: `tools/bygg-fas5-ma2-multiplicera-parenteser-b-2026-12-21.py`. Alla 26 uppgifter är omskrivna, och alla
svar är omräknade och oförändrade.

- Mallrubrikerna ”Distributiva lagen: …”, ”Multiplicera varje term i den första parentesen med varje term i den
  andra” och ”Samla termer av samma slag” är ersatta av rubriker som säger vilka termer som multipliceras och slås
  ihop. 1.1001, 1.1009 och 1.1014 hade steg utan rubriker.
- Uträkningar i gathered och aligned, ⇒ och \qquad-par är uppdelade på egna rader.
- 1.1014 multiplicerar \(x^2+3x+2\) med \(x\) och med 3 var för sig.
- 1.1096 hittar \(a\) och \(b\) som talparet med summan \(-2\) och produkten \(-15\). Pq-formeln står kvar som
  alternativ, eftersom `ma2-pq-runda3-2026-11-04.test.js` kräver den.
- 1.1093 behåller rubriken ”Kontrollera i ursprungsekvationen”, som `facitgranskning-2026-10-25.test.js` kräver.
- 1.1100 har fått en figur av tavlan med ramen, och frågan lyder ”Skriv ramens area, utan tavlan, som ett förenklat
  polynom.”
- Ledtrådarna skriver variablerna som matematik. 1.1000 och 1.1013 hade samma ledtråd och har nu var sin.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `multiplicera_parenteser` 1.1305–1.1336, se nedan.

## `multiplicera_parenteser`, tredje delen: 1.1305–1.1336

Byggskript: `tools/bygg-fas5-ma2-multiplicera-parenteser-c-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och alla
svar är omräknade och oförändrade.

- Alla 32 facit började med samma mallrubrik, ”Varje term gånger varje term: \((a+b)(c+d)=ac+ad+bc+bd\)”. Den
  krockade med konstanterna \(a\) och \(b\) i 1.1323, 1.1327, 1.1330, 1.1332 och 1.1336. Nu säger rubriken vilka
  termer som multipliceras med vilken parentes.
- ”Identiska polynom har samma koefficienter …” följt av ett aligned-block med ⇒ är ersatt av en jämförelse i taget
  (\(x^2\)-termerna, \(x\)-termerna, konstanttermen) och en kontroll.
- Rader med flera likhetstecken är uppdelade, och ekvationerna (1.1322, 1.1334, 1.1335) har fått en kontroll.
- I 1.1309 och 1.1333 står figuren före frågan. I 1.1332 och 1.1336 var likheten i frågan för bred på mobil; den står
  nu i löptexten och radbryts.
- Det äldre testet `ma2-multiplicera-parenteser-2026-12-09.test.js` kräver en rubrik med formel och ledtrådar på minst
  25 tecken; det går igenom.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `multiplicera_parenteser` är klart: 78 uppgifter, alla omskrivna.

Nästa: `konjugatregeln`, se nedan.

## `konjugatregeln`, första delen: 1.07–1.674

Området har 77 uppgifter och görs i tre delar: 1.07–1.674 (26), 1.1112–1.1222 (19) och 1.1273–1.1304 (32).
Byggskript: `tools/bygg-fas5-ma2-konjugatregeln-a-2026-12-21.py`. Alla 26 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Många steg saknade rubrik (”Konjugatregeln ger”, ”Alltså”, ”Därmed”), och 1.277 hade ingen uträkning före svaret.
  Nu säger rubriken vad \(a\) och \(b\) är i konjugatregeln, eller vilka uttryck som är \(A\) och \(B\) när regeln
  används baklänges. I 1.42, där variabeln heter \(a\), används \(A\) och \(B\) i regeln.
- \qquad-par, \boxed, ⇒-kedjor och aligned är borta, och ”1,000,000” i 1.84 är rättat till \(1\,000\,000\).
- Differenser av kvadrater (1.08, 1.22, 2.666) räknas med summan och skillnaden av \(A\) och \(B\) var för sig.
  Produktkedjorna i 1.332 och 1.338 skriver \(P=(2-1)\cdot P\) i stället för hela produkten på en rad.
- Ekvationerna har fått en kontroll, och 2.672 förklarar att \(x=-5\) inte gäller eftersom \(\sqrt{x}\) kräver
  \(x\ge0\).
- Ledtrådarna är skrivna för varje uppgift i stället för de gemensamma meningarna ”Leta efter två uttryck som bara
  skiljer sig åt …” (sex uppgifter) och ”Leta efter en kvadreringsregel eller konjugatregeln …” (fem uppgifter).
- ”Endast svar krävs.” är borttaget ur 1.84 och 1.674, och 1.22 skriver \(x\gt 3\).

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `konjugatregeln` 1.1112–1.1222, se nedan.

## `konjugatregeln`, andra delen: 1.1112–1.1122 och 1.1215–1.1222

Byggskript: `tools/bygg-fas5-ma2-konjugatregeln-b-2026-12-21.py`. Alla 19 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Rubriker som ”Konjugatregeln med termerna …” och ”Förenkla vänster led med konjugatregeln” visade inte regeln. Nu
  står regeln utskriven med vad \(a\) och \(b\) är. I 1.1220, där variablerna heter \(a\) och \(b\), och i 1.1122,
  där regeln används på hela parenteser, heter termerna \(A\) och \(B\).
- gathered-block, ⇒ och \quad-par är uppdelade, och svaret \(x=\pm5\) skrivs ”\(x=-5\) eller \(x=5\)”.
- Ekvationerna (1.1116, 1.1120, 1.1122, 1.1222) har fått en kontroll, och 1.1114 och 1.1218 kontrollerar
  faktoriseringen genom att multiplicera ihop faktorerna.
- `facitgranskning-2026-10-25.test.js` stoppade den ensamma rubriken ”Kontroll” i 1.1120; den säger nu vad som
  kontrolleras.
- Ledtrådarna i 1.1119, 1.1122 och 1.1220 är tydligare.

Kontroller:
- `kg-fler.cjs` gav 0 fel (19 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `konjugatregeln` 1.1273–1.1304, se nedan.

## `konjugatregeln`, tredje delen: 1.1273–1.1304

Byggskript: `tools/bygg-fas5-ma2-konjugatregeln-c-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Facit hade redan regeln i rubriken men också allmänna rubriker (”Förenkla parenteserna”, ”Räkna parenteserna
  först”, ”Konjugatregeln igen”, ”Och en gång till”, ”Lös ut \(x\)”, ”Talen”). Nu säger varje rubrik vad som händer,
  till exempel ”Summan är 100 och skillnaden 50” eller ”Samma regel med \(A=a^2\) och \(B=4\)”.
- I 1.1274 och 1.1301 heter variabeln \(a\), så regeln skrivs med \(A\) och \(B\). Samma sak gäller när regeln
  används baklänges på hela parenteser (1.1295, 1.1296, 1.1298).
- aligned-block, ⇒, \qquad-par och långa rader med flera likhetstecken är uppdelade.
- Faktoriseringarna och ekvationerna har fått en kontroll, till exempel \(x=1\) i 1.1287 och 1.1300.
- Det äldre testet `ma2-konjugatregeln-2026-12-09.test.js` (rubrik med formel, ledtråd på minst 25 tecken, inga
  förbjudna ord) går igenom.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Området `konjugatregeln` är klart: 77 uppgifter, alla omskrivna.

Nästa: `kvadreringsreglerna`, se nedan.

## `kvadreringsreglerna`, första delen: 1.23–1.350

Området har 81 uppgifter och görs i tre delar: 1.23–1.350 (22), 1.1015–1.1111 (27) och 1.1337–1.1368 (32).
Byggskript: `tools/bygg-fas5-ma2-kvadreringsreglerna-a-2026-12-21.py`. Alla 22 uppgifter är omskrivna, och alla svar
är omräknade och oförändrade.

- Många steg saknade rubrik (”Utveckla vänsterledet:”, ”Alltså”, ”Då är”), och uträkningar stod i löptext eller i
  facit-berakning-block. Nu står kvadreringsregeln utskriven i rubriken med vad \(a\) och \(b\) är; i 1.69 och 1.85,
  där variabeln heter \(a\), används \(A\) och \(B\).
- De tre termerna (kvadraten, dubbla produkten och den sista kvadraten) räknas ut var för sig, och koefficienterna
  jämförs en i taget med en kontroll.
- 1.69 angav rötterna \(a=2\) och \(a=\frac{22}{3}\) utan metod. Nu löses ekvationen med pq-formeln
  (Ma2-undantaget i FACITMALL) och båda rötterna prövas.
- 1.48 förklarar Leos två fel och visar med \(x=5\) att hans uttryck inte stämmer.
- Delkorten i 1.46 har fått egna ledtrådar och rubriker. 1.309 och 1.350 har delade facit med rubriker för varje del.
- Ledtrådarna är skrivna för varje uppgift i stället för de gemensamma meningarna ”Jämför uttrycket med någon av
  kvadreringsreglerna …” (sju uppgifter) och ”Leta efter en kvadreringsregel eller konjugatregeln …” (tre uppgifter).
- ”Endast svar krävs.” är borttaget ur 1.222.

Kontroller:
- `kg-fler.cjs` gav 0 fel (24 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `kvadreringsreglerna` 1.1015–1.1111, se nedan.

## `kvadreringsreglerna`, andra delen: 1.1015–1.1030 och 1.1101–1.1111

Byggskript: `tools/bygg-fas5-ma2-kvadreringsreglerna-b-2026-12-21.py`. Alla 27 uppgifter är omskrivna, och alla svar
är omräknade och oförändrade.

- Facit hade ofta bara regeln och en lång rad med tre likhetstecken. Nu står regeln i rubriken med vad \(a\) och
  \(b\) är (\(A\) och \(B\) i 1.1026 och 1.1102), och dubbla produkten och kvadraterna räknas ut i ett eget
  steg.
- Steg utan rubrik (1.1019, 1.1025, 1.1029) har fått rubriker. Gathered-blocket i 1.1111 och ⇒-kedjorna och
  \qquad-paren i 1.1103, 1.1107, 1.1110 och 1.1111 är uppdelade i rader.
- 1.1107, 1.1110 och 1.1111 avslutas med en kontroll.
- Ledtrådarna som bara upprepade regeln (1.1015, 1.1016, 1.1017, 1.1023, 1.1027) säger nu vad \(a\) och \(b\)
  är eller vad som ska göras.
- 1.1028 behåller \((a-b)^2=a^2-2ab+b^2\), som en äldre felrapport kräver.

Kontroller:
- `kg-fler.cjs` gav 0 fel (27 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `kvadreringsreglerna` 1.1337–1.1368, se nedan.

## `kvadreringsreglerna`, tredje delen: 1.1337–1.1368

Byggskript: `tools/bygg-fas5-ma2-kvadreringsreglerna-c-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och alla svar
är omräknade och oförändrade.

- Påfyllnaden från 2026-12-09 hade redan regeln i rubriken, men många andra rubriker var allmänna (”Beräkna
  termerna”, ”Ordna termerna”, ”Lägg ihop”, ”Räkna”, ”Subtrahera”, ”Sätt in”, ”Lös ut \(x\)”). Nu säger varje
  rubrik vad som händer i just den uppgiften.
- Aligned-blocken och ⇒ är uppdelade i rader.
- Ekvationerna och konstantbestämningarna (1.1353, 1.1359, 1.1361, 1.1363–1.1366) har fått en kontroll.
- Det äldre testet `ma2-kvadreringsreglerna-2026-12-09` kräver regeln med små \(a\) och \(b\) i varje facit.
  Där variabeln heter \(a\) (1.1348, 1.1359, 1.1365) anges termerna därför med ord, ”Här är termerna \(3a\) och
  1”, och i 1.1360 och 1.1364 heter talen \(x\) och \(y\).
- Ledtrådar med x², s² och x + y i vanlig text är skrivna som matematik.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, och det äldre kvadreringstestet går igenom. Det nya testblocket
  fallerar på den gamla versionen.

Området `kvadreringsreglerna` är klart: 81 uppgifter, alla omskrivna.

Nästa: `faktorisering`, se nedan.

## `faktorisering`, första delen: 1.44–6.02

Området har 114 uppgifter och görs i fyra delar: 1.44–6.02 (24), 1.1031–1.1131 (26), 1.1433–1.1464 (32) och
1.1465–1.1496 (32). Byggskript: `tools/bygg-fas5-ma2-faktorisering-a-2026-12-21.py`. Alla 24 uppgifter är
omskrivna, och alla svar är omräknade och oförändrade.

- Sju uppgifter delade ledtråden ”Leta först efter en gemensam faktor. Kontrollera sedan …”, även när det inte
  fanns någon gemensam faktor (1.44, 1.53, 1.86). Nu har varje uppgift en egen ledtråd.
- Steg utan rubrik och svar i fetstil mitt i facit är borta. Konjugatregeln och kvadreringsreglerna står baklänges
  i rubriken med vad \(a\) och \(b\) är.
- Den gemensamma faktorn motiveras: vilket tal som delar koefficienterna och att alla termer har \(x\).
- Nollproduktmetoden ger en rad per faktor i stället för ⇒-kedjor, och ekvationerna har en kontroll.
- 6.02 har fått en steglista. 1.307 har rubriker i alla tre delar. Delkorten i 1.52, 1.136 och 1.256 har egna
  ledtrådar och uträkningar.
- ”Endast svar krävs.” är borttaget ur 1.280. Den har fått formuleringen ”Faktorisera uttrycket fullständigt.” så
  att den inte blir en kopia av 1.310.

Kontroller:
- `kg-fler.cjs` gav 0 fel (30 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `faktorisering` 1.1031–1.1131, se nedan.

## `faktorisering`, andra delen: 1.1031–1.1047 och 1.1123–1.1131

Byggskript: `tools/bygg-fas5-ma2-faktorisering-b-2026-12-21.py`. Alla 26 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Sju facit hade samma enda rubrik, ”Bryt ut den största gemensamma faktorn”, och en lång rad. Sex facit (1.1037,
  1.1040, 1.1041, 1.1042, 1.1044, 1.1046) hade inga rubriker alls.
- Nu säger rubriken vilken faktor som bryts ut och varför: talet som delar koefficienterna och den potens av \(x\)
  som finns i alla termer. Konjugatregeln och kvadreringsreglerna står baklänges med vad \(a\) och \(b\) är.
- Nollproduktmetoden ger en rad per faktor i stället för \quad-par, och ekvationerna har en kontroll.
- Ledtrådar med x i vanlig text är skrivna som matematik.
- facitgranskning-testet underkände rubriken ”Kontroll” i 1.1124. Den och de ensamma kontrollrubrikerna i 1.70 och
  1.1037 säger nu vad som kontrolleras.

Kontroller:
- `kg-fler.cjs` gav 0 fel (26 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det nya testblocket fallerar på den gamla versionen.

Nästa: `faktorisering` 1.1433–1.1464, se nedan.

## `faktorisering`, tredje delen: 1.1433–1.1464

Byggskript: `tools/bygg-fas5-ma2-faktorisering-c-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Påfyllnaden från 2026-12-10 hade redan regelrubriker. Men nollproduktmetoden stod som långa rader med \quad och
  ⇒ i tio uppgifter. Nu ger den en rad per faktor.
- Allmänna rubriker (”Räkna”, ”Lös varje ekvation”, ”Lös den andra ekvationen”, ”Tolkning”) säger nu vad som händer.
- Ekvationerna avslutas med en kontroll.
- Elva ledtrådar hade matematik i vanlig text. Den står nu som matematik.
- I 1.1435, där variabeln heter \(a\), stod regeln \(ab+ac=a(b+c)\) med \(a=3a\). Nu står utbrytningen av
  \(3a\) med ord.
- Konjugatregeln skrivs \(a^2-b^2=(a-b)(a+b)\), och svarsraderna har faktorerna i samma ordning som rättSvar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, och det äldre testet `ma2-faktorisering-2026-12-10` går igenom.
  Det nya testblocket fallerar på den gamla versionen.

Nästa: `faktorisering` 1.1465–1.1496, se nedan.

## `faktorisering`, fjärde delen: 1.1465–1.1496

Byggskript: `tools/bygg-fas5-ma2-faktorisering-d-2026-12-21.py`. Alla 32 uppgifter är omskrivna, och alla svar är
omräknade och oförändrade.

- Precis som i tredje delen stod nollproduktmetoden som rader med \quad och ⇒. Nu ger den en rad per faktor.
- Allmänna rubriker (”Räkna”, ”Lös varje ekvation”, ”Jämför koefficienterna”, ett ensamt ”Kontroll”) säger nu vad
  som händer.
- Ekvationerna avslutas med en kontroll, och femton ledtrådar skriver matematiken som matematik.
- I 1.1467 och 1.1495 heter variablerna \(a\) och \(b\), så regeln \(ab+ac=a(b+c)\) krockade. I 1.1495 krockade
  dessutom \(x^2+px+q\) med polynomet \(p(x)\). Båda förklaras nu med ord.
- I 1.1494 skrivs pq-formeln nu med \(t\), som är variabeln där.
- Svarsraderna har faktorerna i samma ordning som rättSvar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, och det äldre testet `ma2-faktorisering-2-2026-12-10` går igenom.
  Det nya testblocket fallerar på den gamla versionen.

Området `faktorisering` är klart: 114 uppgifter, alla omskrivna. Därmed är alla områden i kapitel 1 klara.

Nästa: kapitel 2, `enkla_andragradsekvationer`, se nedan.

## `enkla_andragradsekvationer`, första delen: 2.01–6.01

Byggskript: `tools/bygg-fas5-ma2-enkla-andragradsekvationer-a-2026-12-22.py`. Området har 70 uppgifter. I den här
delen är alla 28 omskrivna, och svaren är omräknade och oförändrade.

- Delkorten i 2.04, 2.10, 2.16, 2.41 och 2.50 hade en enda rad utan rubrik, ofta med svaret i fetstil mitt i
  texten (”\(x(x-9)=0\), alltså \(x=0\) eller \(x=9\)”). De hade heller ingen ledtråd. Nu har de steg med rubriker och
  egna ledtrådar.
- Elva uppgifter hade steg utan rubrik (bland annat 2.269, 2.484, 2.727, 2.743 och 2.760). Kvadratrotsmetoden
  skrevs som ⇒-kedjor med \quad.
- Nu står metoden i rubriken, till exempel ”Kvadratrotsmetoden med \(x+3\) som det kvadrerade uttrycket”.
  Plusfallet och minusfallet står på egna rader, och uppgifterna avslutas med en kontroll.
- Några uppgifter har samma ekvation (\(x^2=49\) i 2.128 och 2.562, \((x^2-5)^2=16\) i 2.727 och 2.743). Deras facit
  förklarar och kontrollerar på olika sätt.
- I 2.269 och 2.483 förenklas roten i ett eget steg.

Kontroller:
- `kg-fler.cjs` gav 0 fel (43 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd, och hela Ma2-sviten går igenom med samma kända fel.

Nästa: `enkla_andragradsekvationer` 2.1129–2.1499, se nedan.

## `enkla_andragradsekvationer`, andra delen: 2.1129–2.1138 och 2.1486–2.1499

Byggskript: `tools/bygg-fas5-ma2-enkla-andragradsekvationer-b-2026-12-22.py`. Alla 24 uppgifter är omskrivna, och
svaren är omräknade och oförändrade.

- 2.1129–2.1138 hade ⇒-kedjor, \quad och gathered. Sidan, radien, tiden och förändringsfaktorn förkastade den
  negativa roten inom parentes i en formelrad. Nu står det i ett eget steg eller en mening.
- Rubrikerna namnger formeln, till exempel ”Cirkelns area: \(A=\pi r^2\), med den nya radien \(r+2\)” och
  ”Pythagoras sats: \(a^2+b^2=c^2\) med två lika långa kateter”.
- 2.1486–2.1499 (påfyllnaden 2026-12-08) hade ett ensamt ”Kontroll” som rubrik, aligned och ⇒. Nu har varje
  uppgift en egen kontroll med en av lösningarna.
- Svarsraderna säger nu ”eller” om två lösningar, inte ”och”.

Kontroller:
- `kg-fler.cjs` gav 0 fel (24 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också de äldre testerna `ma2-enkla-andragrad-2026-12-08` och
  `ma2-omgang-6-2026-10-25`.

Nästa: `enkla_andragradsekvationer` 2.1500–2.1517, se nedan.

## `enkla_andragradsekvationer`, sista delen: 2.1500–2.1517

Byggskript: `tools/bygg-fas5-ma2-enkla-andragradsekvationer-c-2026-12-22.py`. Alla 18 uppgifter är omskrivna, och
svaren är omräknade och oförändrade.

- Facit hade aligned-block, ⇒ och \quad. Det fanns allmänna rubriker som ”Lös båda”, ”Två värden”, ”Alla
  lösningar” och ett ensamt ”Kontroll”. Nu står uträkningen en rad i taget under en rubrik för just uppgiften.
- Uppgifter med en exakt lösning avslutas med en kontroll. 2.1501, 2.1507 och 2.1510 slutar i stället med ett
  närmevärde.
- I 2.1516 står pq-formeln i rubriken, med normalformen \(k^2-k-6=0\) först.
- Svarsraderna säger ”eller” om två lösningar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-enkla-andragrad-2026-12-08` och `pq-formeln-2026-11-06`.

Området `enkla_andragradsekvationer` är klart: 70 uppgifter, alla omskrivna.

Nästa: `nollproduktmetoden`, se nedan.

## `nollproduktmetoden`, första delen: 2.122–2.762

Byggskript: `tools/bygg-fas5-ma2-nollproduktmetoden-a-2026-12-22.py`. Området har 66 uppgifter. I den här delen är
alla 22 omskrivna, och svaren är omräknade och oförändrade.

- Många facit var en enda rad utan rubrik med en ⇒-kedja. Delkorten i 2.123 och 2.256 visade bara den faktoriserade
  ekvationen utan att lösa den, och inget delkort hade en ledtråd. Nu står nollproduktmetoden i en rubrik och ger en
  rad per faktor, utbrytningen och konjugatregeln har egna steg, och delkorten har egna ledtrådar.
- I 2.127, 2.729, 2.749 och 2.750 delar någon med \(x\) eller med en parentes. Där förklarar ett eget steg vilken
  lösning som försvinner.
- 2.761 förklarar fallen \(a\lt0\), \(a=0\) och \(a\gt0\) i ett steg i stället för i en punktlista.
- ”Endast svar krävs.” är borttaget ur 2.762.
- Ekvationen i 2.729 står på två rader så att den får plats på mobilen.

Kontroller:
- `kg-fler.cjs` gav 0 fel (38 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-nollprodukt-2026-12-08`.

Nästa: `nollproduktmetoden` 2.1139–2.1335, se nedan.

## `nollproduktmetoden`, andra delen: 2.1139–2.1148, 2.1235–2.1236 och 2.1326–2.1335

Byggskript: `tools/bygg-fas5-ma2-nollproduktmetoden-b-2026-12-22.py`. Alla 22 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

- Facit hade aligned-block med ⇒ och \quad-rader. Flera rubriker var allmänna: ”Nollproduktmetoden” utan regel,
  ”Lös varje enkel ekvation”, ”Tolka lösningarna” och ett ensamt ”Kontroll”.
- Nu ger nollproduktmetoden en rad per faktor. En mening förklarar varför \(x=0\) förkastas i 2.1145 och vad
  \(t=0\) betyder i 2.1144 och 2.1332.
- Svarsraderna säger ”eller” om lösningar. 2.1140 skrev tidigare \(\pm2\).
- Figuren i facit till 2.1236 står kvar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (22 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-nollprodukt-2026-12-08` och `a-uppgifter-ma2c-2026-12-07`.

Nästa: `nollproduktmetoden` 2.1336–2.1357, se nedan.

## `nollproduktmetoden`, sista delen: 2.1336–2.1357

Byggskript: `tools/bygg-fas5-ma2-nollproduktmetoden-c-2026-12-22.py`. Alla 22 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

- Påfyllnaden 2026-12-08 hade aligned-block med ⇒ i nästan varje facit. Den hade också samma rubrik överallt
  (”Nollproduktmetoden: \(A\cdot B=0\) ger …”), följd av lösningarna i löptext.
- Allmänna rubriker som ”Kontroll”, ”Slutsats” och ”Läs av nollställena” säger nu vad steget gör.
- Nollproduktmetoden ger en rad per faktor, och varje beräkning står en rad i taget.
- Svarsraderna säger ”eller”.
- 2.1356 har fått ett exempel (\(a=4\)) på ett värde som ger tre lösningar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (22 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Området `nollproduktmetoden` är klart: 66 uppgifter, alla omskrivna.

Nästa: `kvadratkomplettering`, se nedan.

## `kvadratkomplettering`, första delen: 2.19–2.755

Byggskript: `tools/bygg-fas5-ma2-kvadratkomplettering-a-2026-12-22.py`. Området har 72 uppgifter. I den här delen är
alla 22 omskrivna, och svaren är omräknade och oförändrade.

Vad som var fel:
- Hälften av facit hade steg utan rubrik.
- 2.376 och 2.449 slutade mitt i en mening, utan uträkning.
- 2.71, 2.88 och 2.195 hade inga steg alls.
- Fyra uppgifter hade samma facit: den allmänna regeln och en enda lång rad.

Vad som ändrades:
- Varje facit börjar med kvadreringsregeln för uppgiftens halva \(x\)-koefficient, till exempel
  ”\((x-3)^2=x^2-6x+9\)”. Konstanten justeras i ett eget steg.
- Facit slutar med en kontroll eller med vad formen visar, till exempel minsta värde eller symmetrilinje.
- 2.19 och 2.376 har samma uttryck. Den ena kontrollerar svaret genom att utveckla, den andra läser av minsta värdet.
- Delkorten i 2.718 har nu steg med rubriker och egna ledtrådar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (28 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det gäller också `ma2-kvadratkomplettering-2026-12-09`,
  `ma2-pq-runda3-2026-11-04` och `ma2-omgang-2-2026-10-24`.

Nästa: `kvadratkomplettering` 2.1000–2.1234, se nedan.

## `kvadratkomplettering`, andra delen: 2.1000–2.1011 och 2.1229–2.1234

Byggskript: `tools/bygg-fas5-ma2-kvadratkomplettering-b-2026-12-22.py`. Alla 18 uppgifter är omskrivna, och svaren
är omräknade och oförändrade.

- Sex facit bestod av den allmänna regeln \(x^2+bx+c=\left(x+\frac b2\right)^2-\ldots\) och en enda lång rad.
- 2.1010 hade fyra formelrader utan rubrik.
- 2.1002, 2.1007 och 2.1008 hade ⇒ och \qquad, och 2.1229–2.1234 hade gathered-block.
- Nu visar rubriken kvadreringsregeln för uppgiftens egen halva \(x\)-koefficient. Konstanten justeras i ett eget
  steg, och varje beräkning står på en egen rad.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-niva3-tunna-2026-10-26` och `ma2-omgang-2-2026-10-24`.

Nästa: `kvadratkomplettering` 2.1582–2.1613, se nedan.

## `kvadratkomplettering`, sista delen: 2.1582–2.1613

Byggskript: `tools/bygg-fas5-ma2-kvadratkomplettering-c-2026-12-22.py`. Alla 32 uppgifter är omskrivna, och svaren
är omräknade och oförändrade.

Vad som var fel:
- Femton facit hade samma rubrik, den allmänna regeln \(x^2+bx=\left(x+\frac b2\right)^2-\ldots\). I 2.1600 heter
  uppgiftens egen okända också \(b\).
- Facit hade aligned-block, ⇒ och \quad.
- Flera rubriker var allmänna: ”Jämför”, ”Kontroll”, ”Lös båda”, ”Minimipunkten” och ”Största arean”.
- Svarsraderna för ekvationer skrev ”och” mellan lösningarna.

Vad som ändrades:
- Rubriken visar kvadreringsregeln för uppgiftens egen halva \(x\)-koefficient.
- Varje beräkning står på en egen rad.
- Sista steget säger vad formen visar.
- Svarsraderna skriver ”eller” mellan lösningarna.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-kvadratkomplettering-2026-12-09`.

Området `kvadratkomplettering` är klart: 72 uppgifter, alla omskrivna.

Nästa: `losningsformel_andragrad`, se nedan.

## `losningsformel_andragrad`, första delen: 2.02–2.766

Byggskript: `tools/bygg-fas5-ma2-losningsformel-a-2026-12-22.py`. Området har 79 uppgifter. I den här delen är alla
29 omskrivna, och svaren är omräknade och oförändrade. Svarsraderna följer `rättSvar`.

Vad som var fel:
- Tretton facit hade lösa stycken utan rubrik, ofta med pq-formeln insatt och förenklad på en enda rad.
- Andra facit hade aligned-block, ⇒, \qquad och \Leftrightarrow.
- Delkorten i 2.89, 2.121, 2.130 och 2.171 saknade ledtrådar, och några delfacit saknade steg.
- Ledtråden i 2.43 hade trasig matematik.
- Uppgiftstexten i 2.730 hade en rad som var för bred på mobil.

Vad som ändrades:
- Varje facit följer samma gång. Först avläses \(p\) och \(q\) under rubriken med pq-formeln. Sedan sätts de in
  under rubriken ”Sätt in p och q: \(-\frac{p}{2}=\ldots\)”, en rad i taget, och de två fallen räknas var för sig.
- Uppgifter med samma ekvation skiljs åt. 2.169 har en kontroll, och 2.89 c har ingen. 2.170 räknas i bråk och
  2.744 i decimaltal.
- 2.730 prövar varje gemensam lösning i ett eget steg.
- 2.732 visar villkoret för dubbelrot.

Kontroller:
- `kg-fler.cjs` gav 0 fel (41 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det gäller också `ma2-pq-metod-2026-11-04`,
  `ma2-pq-runda2-2026-11-04` och `ma2-pq-runda3-2026-11-04`.

Nästa: `losningsformel_andragrad` 2.1012–2.1222, se nedan.

## `losningsformel_andragrad`, andra delen: 2.1012–2.1023 och 2.1217–2.1222

Byggskript: `tools/bygg-fas5-ma2-losningsformel-b-2026-12-22.py`. Alla 18 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Sju facit var bara formelrader utan rubriker.
- 2.1012, 2.1014 och 2.1017 hade bara ett steg eller använde ⇒.
- 2.1217, 2.1220 och 2.1222 hade gathered-block.
- Fem ledtrådar var samma rad, bara pq-formeln.
- 2.1014 skrev x² utan matematikläge.
- Uppgiftstexten i 2.1221 hade en rad som var för bred på mobil.

Vad som ändrades:
- Facit följer samma gång som i första delen.
- Ledtrådarna är skrivna för varje uppgift.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-omgang-2-2026-10-24` och `ma2-niva3-tunna-2026-10-26`.

Nästa: `losningsformel_andragrad` 2.1870–2.1901, se nedan.

## `losningsformel_andragrad`, sista delen: 2.1870–2.1901

Byggskript: `tools/bygg-fas5-ma2-losningsformel-c-2026-12-22.py`. Alla 32 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Påfyllnaden 2026-12-09 hade långa rubriker där normalform, \(p\), \(q\) och hela pq-formeln stod i samma mening.
- Båda lösningarna räknades ut i samma rad med ⇒.
- Flera facit hade aligned-block och allmänna rubriker som ”Två lösningar” och ”Räkna klart”.
- Tre ledtrådar skrev \(x\) och \(x^2\) utan matematikläge.

Vad som ändrades:
- \(p\) och \(q\) står i ett eget steg.
- Pq-formeln står i rubriken för insättningen, och insättningen görs en rad i taget.
- De två fallen räknas var för sig.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel, också `ma2-losningsformel-2026-12-09`.

Området `losningsformel_andragrad` är klart: 79 uppgifter, alla omskrivna.

Nästa: `mer_om_andragradsekvationer`, se nedan.

## `mer_om_andragradsekvationer`, första delen: 2.30–2.486

Byggskript: `tools/bygg-fas5-ma2-mer-andragrad-a-2026-12-22.py`. Området har 71 uppgifter. I den här delen är alla
13 omskrivna, och svaren är omräknade och oförändrade.

Vad som var fel:
- Nio facit var lösa stycken utan rubriker.
- Flera facit slutade innan värdet hade räknats ut. 2.103 visade två kvadrater men aldrig \(a\), och 2.159 kom
  aldrig fram till \(a=12\).
- 2.164 och 2.485 hade aligned-block med ⇒.
- Fyra uppgifter om exakt en lösning hade nästan samma facit.

Vad som ändrades:
- Uppgifterna om exakt en lösning löses nu på tre sätt: med kvadreringsregeln (2.103), med rotuttrycket i
  pq-formeln (2.131, 2.246 och 2.450) och med kvadratkomplettering (2.168 och 2.486).
- 2.62 och 2.451 har samma faktorpar men kontrolleras på olika sätt.

Kontroller:
- `kg-fler.cjs` gav 0 fel (13 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det gäller också `ma2-mer-andragrad-2026-12-08`,
  `ma2-pq-runda3-2026-11-04` och `ma2-felrapporter-2026-11-05-2156`.

Nästa: `mer_om_andragradsekvationer` 2.487–6.20, se nedan.

## `mer_om_andragradsekvationer`, andra delen: 2.487–6.20

Byggskript: `tools/bygg-fas5-ma2-mer-andragrad-b-2026-12-22.py`. Alla 13 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Sju facit saknade rubriker eller bestod av en enda mening.
- 2.630 räknade ut den gemensamma ekvationen före delarna, så delkorten saknade den.
- Fem facit hade aligned-block och ⇒.
- Delkorten i 2.630 saknade ledtrådar.

Vad som ändrades:
- Varje del har egna steg med rubriker.
- 2.692 visar tre metoder: kvadratrotsmetoden, att bryta ut \(x\) och pq-formeln.
- Delkorten i 2.630 har egna ledtrådar.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel. Det gäller också `ma2-pq-metod-2026-11-04` och
  `ma2-pq-runda3-2026-11-04`; där finns rubrikerna ”Pq-formeln”, ”Sätt in p och q” och ”Bryt ut den gemensamma
  faktorn” kvar.

Nästa: `mer_om_andragradsekvationer` 2.1036–2.1048, se nedan.

## `mer_om_andragradsekvationer`, tredje delen: 2.1036–2.1048

Byggskript: `tools/bygg-fas5-ma2-mer-andragrad-c-2026-12-22.py`. Alla 13 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Sju facit var formelrader utan rubriker.
- Fyra facit hade ett eller två steg med ⇒.

Vad som ändrades:
- Varje steg har en rubrik som säger vad som görs.
- Antalet lösningar avgörs av talet under rottecknet eller av skärningarna i figuren.
- 2.1038 och 2.1039 får en algebraisk kontroll av det som läses av i grafen.
- Ledtråden i 2.1039 skriver nu \(x\) i matematikläge.

Kontroller:
- `kg-fler.cjs` gav 0 fel (13 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Nästa: `mer_om_andragradsekvationer` 2.1518–2.1549, se nedan.

## `mer_om_andragradsekvationer`, sista delen: 2.1518–2.1549 (området klart)

Byggskript: `tools/bygg-fas5-ma2-mer-andragrad-d-2026-12-22.py`. Alla 32 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Korten från 2026-12-08 hade redan steglistor, men 24 hade aligned-block, ⇒ eller ⇔.
- Flera rubriker var allmänna: ”Kontroll”, ”Lös båda”, ”Två tal”, ”Tolka”, ”Båda går”, ”Alla lösningar” och
  ”Gränsfallen”.

Vad som ändrades:
- En beräkning per rad.
- Rubriker som säger vad som görs i just den uppgiften.
- Kontroller som visar vilken ekvation som prövas.
- ”eller” mellan lösningarna i svarsraderna.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Området har 71 uppgifter, och alla är omskrivna i fas 5.

Nästa: `samband_roter_koefficienter`, se nedan.

## `samband_roter_koefficienter`, första delen: 2.22–2.756

Området har 68 uppgifter. Den här delen omfattar 18 av dem: 2.22, 2.33, 2.63, 2.75, 2.104, 2.114, 2.135, 2.154,
2.163, 2.272, 2.489, 2.490, 2.491, 2.492, 2.610, 2.719, 2.720 och 2.756. Byggskript:
`tools/bygg-fas5-ma2-samband-a-2026-12-22.py`. Svaren är omräknade och oförändrade.

Vad som var fel:
- Tolv facit var löpande stycken utan rubriker, flera med ⇒ och fet text.
- 2.154 slutade mitt i en mening.
- Delfacit b i 2.756 kontrollerade svaret i a.

Vad som ändrades:
- Varje steg har en rubrik som säger vilket samband som används: faktorerna \((x-r)(x-s)\), rötternas summa
  \(-p\) eller produkten \(q\).
- Uppgifter med samma rötter löses på olika sätt:
  - 2.114 med symmetri kring medelvärdet;
  - 2.492 med summa och skillnad;
  - 2.135 och 2.610 med faktorer respektive summa och produkt.
- 2.154 visar \(f(m+h)=f(m-h)\) steg för steg.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator. Breda rader i 2.22, 2.154 och 2.610 delades.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Nästa: `samband_roter_koefficienter` 2.792–2.1035, se nedan.

## `samband_roter_koefficienter`, andra delen: 2.792–2.1035

Byggskript: `tools/bygg-fas5-ma2-samband-b-2026-12-22.py`. Alla 18 uppgifter är omskrivna, och svaren är
omräknade och oförändrade.

Vad som var fel:
- Sex facit (2.792–2.797) var stycken utan steglista.
- 2.1033 och 2.1035 hade formelrader utan rubriker.
- Sex facit inledde med samma allmänna rubrik om både summa och produkt, också när bara den ena behövs.
- Fyra facit hade rubriken ”Multiplicera varje term …” ordagrant.

Vad som ändrades:
- Rubrikerna är skrivna för varje uppgift, och bara det samband som används står i rubriken.
- Teckenresonemangen i 2.795 och 2.1035 står steg för steg.
- 2.1029 förklarar varför summan blir ett heltal fast rötterna inte är det.

Kontroller:
- `kg-fler.cjs` gav 0 fel (18 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Nästa: `samband_roter_koefficienter` 2.1358–2.1389, se nedan.

## `samband_roter_koefficienter`, sista delen: 2.1358–2.1389 (området klart)

Byggskript: `tools/bygg-fas5-ma2-samband-c-2026-12-22.py`. Alla 32 uppgifter är omskrivna, och svaren är omräknade
och oförändrade.

Vad som var fel:
- 26 kort inledde med samma rubrik om både summa och produkt, också när bara det ena sambandet används.
- 19 kort hade aligned-block med ⇒.
- Flera kort slutade med allmänna rubriker: ”Kontroll”, ”Slutsats”, ”Sätt in”, ”Tolkning” eller ”Den nya
  ekvationen”.

Vad som ändrades:
- Bara det samband som används står i rubriken, med talen från uppgiften.
- Varje beräkning står på en egen rad.
- Kontrollerna säger vad som prövas.

Kontroller:
- `kg-fler.cjs` gav 0 fel (32 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Området har 68 uppgifter, och alla är omskrivna i fas 5.

Nästa: `andragradsekvationer_tillampningar`, se nedan.

## `andragradsekvationer_tillampningar`, första delen: 2.21–2.288

Området har 75 uppgifter. Den här delen omfattar 14 av dem: 2.21, 2.32, 2.34, 2.61, 2.73, 2.102, 2.113, 2.138, 2.152,
2.284, 2.285, 2.286, 2.287 och 2.288. Byggskript: `tools/bygg-fas5-ma2-tillampningar-a-2026-12-22.py`. Svaren är
omräknade och oförändrade.

Vad som var fel:
- Åtta facit var löpande stycken utan rubriker, med pq-formeln i fet stil och ⇒ i kedjor.
- Sex facit hade aligned-block och rubriker som ”Beräkna båda rötterna”.
- 2.21 och 2.61 visade aldrig den förkastade roten.

Vad som ändrades:
- Varje modell har ett eget steg med figurens mått i rubriken.
- Den förkastade roten prövas mot situationen, och svaret kontrolleras mot villkoren.
- 2.286 löses med summa och produkt av sidorna i stället för en bråkekvation.
- Ledtrådarna i 2.21, 2.34, 2.287 och 2.288 skriver matematik i matematikläge.
- Rubrikerna ”Pq-formeln” och ”Sätt in p och q”, som de äldre pq-testerna kräver, står kvar. I 2.32 står också
  ”pq-formeln” (`pq-formeln-2026-11-06`).

Kontroller:
- `kg-fler.cjs` gav 0 fel (14 kort).
- Alla kort visades på mobil och dator; inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Nästa: `andragradsekvationer_tillampningar` 2.289–6.19, se nedan.

## `andragradsekvationer_tillampningar`, andra delen: 2.289–6.19

Den här delen omfattar 16 uppgifter: 2.289, 2.290, 2.291, 2.292, 2.342, 2.488, 2.501, 2.502, 2.503, 2.570, 2.704,
6.19 och delkortsuppgifterna 2.706, 2.709, 2.716 och 2.717. Byggskript:
`tools/bygg-fas5-ma2-tillampningar-b-2026-12-22.py`.

Vad som var fel:
- Faciten var löpande stycken eller hade aligned-block, ⇒ och pq-formeln i fet stil.
- Rubrikerna var allmänna, till exempel ”Beräkna båda rötterna”.
- Svaren innehöll ”ungefär”, och ledtrådarna skrev x utan matematikläge.

Vad som ändrades:
- Varje modell har ett eget steg, och den förkastade roten prövas mot situationen.
- 2.292 löses med kvadratkomplettering och 2.503 med sambandet mellan rötter och koefficienter. Då får uppgifterna
  med samma ekvation olika facit.
- 2.704 visar också hur rötterna läses av i GeoGebra.
- 2.717 a anger två decimaler, som `kgInstruktion` kräver.
- 2.569 var redan skriven enligt mallen och lämnades orörd.

Kontroller:
- `kg-fler.cjs` gav 0 fel (24 kort).
- Den breda raden i 2.716 a är delad. Inga rader är för breda.
- Validatorn gav inga nya fynd.
- Hela Ma2-sviten går igenom med samma kända fel.

Nästa: `andragradsekvationer_tillampningar` 2.1073–2.1084, se nedan.

## `andragradsekvationer_tillampningar`, tredje delen: 2.1073–2.1084

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-tillampningar-c-2026-12-22.py`).

Vad som var fel:
- Åtta facit var formelrader utan rubriker, och ”förkastas” stod inom parentes på samma rad som roten.
- De övriga hade ⇒ och \quad.

Vad som ändrades:
- Modell, lösning och prövning av roten står nu i egna steg.
- Metoderna varierar: kvadratrotsmetoden i fyra uppgifter, kvadratkomplettering (2.1074), nollproduktmetoden
  (2.1080, 2.1083) och pq-formeln i fyra uppgifter.
- Alla ledtrådar skriver matematik i matematikläge.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsekvationer_tillampningar` 2.1742–2.1773, se nedan.

## `andragradsekvationer_tillampningar`, fjärde delen: 2.1742–2.1757

Den här delen omfattar 16 uppgifter från påfyllnaden 2026-12-09 (`tools/bygg-fas5-ma2-tillampningar-d-2026-12-22.py`).

Vad som var fel:
- Uppgifterna hade redan rubriker, men räkningarna stod i aligned-block, med ⇒ och \quad.
- Rubrikerna var allmänna, till exempel ”Ställ upp och skriv i normalform”.

Vad som ändrades:
- En räkning per rad.
- Rubriker som beskriver steget.
- Roten som inte passar prövas i ett eget steg.
- 2.1754 faktoriseras och 2.1756 löses med kvadratkomplettering; ledtråden i 2.1754 är ändrad efter det nya facit.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och områdets eget
test från 2026-12-09 går igenom.

Nästa: `andragradsekvationer_tillampningar` 2.1758–2.1773, se nedan.

## `andragradsekvationer_tillampningar`, femte delen: 2.1758–2.1773 (området klart)

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-tillampningar-e-2026-12-22.py`).

Vad som ändrades:
- En räkning per rad, inga aligned eller ⇒ och rubriker som beskriver steget.
- Den förkastade roten prövas i ett eget steg.
- 2.1760 och 2.1767 faktoriseras.
- 2.1763 löses med kvadratkomplettering och 2.1765 med summa och produkt av kateterna.

Området har nu 75 uppgifter. Ingen har aligned, ⇒, pq-formeln i fet stil eller ”ungefär”. 2.569 var redan
skriven enligt mallen.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och områdets test
från 2026-12-09 går igenom.

Nästa: `rotekvationer`, se nedan.

## `rotekvationer`, första delen: 2.18–2.516

Området har 78 uppgifter. Den här delen omfattar 19 av dem: 2.18, 2.29, 2.38, 2.59, 2.70, 2.78, 2.97, 2.111,
2.118, 2.251, 2.268, 2.283, 2.472, 2.473, 2.474, 2.475, 2.476, 2.515 och 2.516. Byggskript:
`tools/bygg-fas5-ma2-rotekvationer-a-2026-12-22.py`. Svaren är omräknade och oförändrade.

Vad som var fel:
- Tretton facit var löpande stycken med ⇒ och ”alltså”.
- Prövningen stod som ”båda värdena uppfyller ursprungsekvationen” utan siffror.
- 2.515 hoppade över räkningen.
- 2.29 påstod den andra roten \(1-3a\) utan motivering.

Vad som ändrades:
- Villkor, kvadrering, lösning och prövning står i egna steg, och prövningen visas med siffror för varje rot.
- Metoderna varierar: 2.97 och 2.473 bryter ut \(x\), 2.476 använder kvadratrotsmetoden och 2.29 rötternas
  summa.
- Ledtrådarna i 2.29, 2.118, 2.475, 2.515 och 2.516 är förtydligade.

För beslut: 2.38 och 2.251 är exakt samma uppgift (\(\sqrt{x+5}=x-1\)). De fick olika facit, men en av dem bör
få nya tal eller tas bort. Båda ingår i `ma2-pq-runda2-2026-11-04`.

Kontroller:
- KG 0 fel (21 kort).
- De breda raderna i 2.515 är delade.
- Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `rotekvationer` 2.604–6.13, se nedan.

## `rotekvationer`, andra delen: 2.604–6.13 och 2.1119–2.1128

Den här delen omfattar 17 uppgifter (`tools/bygg-fas5-ma2-rotekvationer-b-2026-12-22.py`).

Vad som var fel:
- 2.624, 2.722 och 2.767 hade löpande stycken med ⇔, ”alltså” och ”dvs.”.
- 2.624 inleddes med ”Idé.” utanför stegen.
- 2.1119–2.1128 hade ⇒, prövning i ord och ”Ungefär” i svaren.

Vad som ändrades:
- Att isolera roten, kvadrera, lösa och pröva står i egna steg, och varje rot prövas med siffror.
- 2.722 och 2.1124 faktoriseras.
- 2.1127 och 2.1128 svarar med ”cirka”.
- 2.624 har breda rader delade för mobil.

För beslut: 2.722 och 2.475 har samma ekvation (\(\sqrt{2x+3}=x\)). De har olika frågeform och olika facit.

Kontroller: KG 0 fel (19 kort) och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `rotekvationer` 2.1207–2.1216 och 2.1838–2.1869, se nedan.

## `rotekvationer`, tredje delen: 2.1207–2.1216 och 2.1838–2.1849

Den här delen omfattar 22 enkla rotekvationer (`tools/bygg-fas5-ma2-rotekvationer-c-2026-12-22.py`).

Vad som var fel:
- 2.1207–2.1213 saknade prövning.
- 2.1215 hade ⇒ och gathered.
- 2.1838–2.1849 hade samma mallrubrik med ⇒ i nästan varje facit.

Vad som ändrades:
- Facit har egna steg för att isolera roten, kvadrera, lösa och pröva med siffror.
- Rubrikerna är skrivna för varje uppgift.
- 2.1215 löses med \(t=\sqrt{x}\), så att ingen falsk rot uppstår.
- 2.1216 svarar med ”cirka”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och områdets test
från 2026-12-09 går igenom.

Nästa: `rotekvationer` 2.1850–2.1869, se nedan.

## `rotekvationer`, fjärde delen: 2.1850–2.1869 (området klart)

Den här delen omfattar 20 uppgifter (`tools/bygg-fas5-ma2-rotekvationer-d-2026-12-22.py`).

Vad som var fel:
- Mallrubriken \(\sqrt{A}=B\Rightarrow A=B^2\) stod i nästan varje facit.
- Räkningarna stod i aligned-block.
- Prövningen saknades i tio av uppgifterna.

Vad som ändrades:
- Facit har egna steg för att isolera roten, kvadrera, lösa och pröva med siffror, med rubriker för varje uppgift.
- 2.1866 löses med kvadratrotsmetoden, och 2.1865 och 2.1867 med variabelbyte.
- ”pq-formeln” står kvar i 2.1860, 2.1867 och 2.1869.

Området har 78 uppgifter, alla omskrivna. Ingen har ⇒, ⇔, aligned, gathered eller ”ungefär”.

För beslut:
- 2.38 och 2.251 är exakt samma uppgift.
- 2.475 och 2.722 har samma ekvation.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep`, se nedan.

## `funktionsskrivsatt_rep`, första delen: 2.20–2.209

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-funktioner-a-2026-12-22.py`). Området har 82 uppgifter,
och många av dem har delkort.

Vad som var fel:
- Flera facit var löpande stycken utan rubriker.
- Andra var en enda rad med ⇒-kedjor.
- Tre delkort hade bara en svarsrad.

Vad som ändrades:
- Facit har numrerade steg med rubriker för uppgiften och en räkning per rad.
- Graferna är avlästa i figurerna (2.20: \(f(x)=x+1\) och \(g(x)=-x+5\); 2.176: brytpunkterna \((-4,2)\),
  \((-2,0)\), \((1,3)\) och \((4,0)\)).
- ”dessutom” i 2.60 och ”alltså” i ledtråden till 2.175 är borta.
- 2.20 har egna ledtrådar i delkorten.
- 2.206 har tre delar i huvudfacit men bara två delkort, eftersom c är en förklaring.

Svaren är omräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep` 2.210–2.399, se nedan.

## `funktionsskrivsatt_rep`, andra delen: 2.210–2.393

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-funktioner-b-2026-12-22.py`).

Vad som var fel:
- 2.210–2.384 och 2.391 hade stycken eller ⇒-kedjor utan rubriker.
- 2.385–2.393 hade rubriker, men matematiken stod som vanlig text, med ”vågräta”, ”alltså” och ⇒.

Vad som ändrades:
- Facit har steg med rubriker för uppgiften och formler i matematikläge.
- Graferna är avlästa i figurerna: \(x^2-2\), \(|x|+1\), \(H\) med toppen \((3,5)\) och \((x-1)^2+1\).
- 2.383 förklaras med symmetrin kring \(x=1\).
- Texterna till 2.212 och 2.389 är språkligt omskrivna.
- Ledtrådarna i 2.385 och 2.387 har formler i matematikläge och använder axlarnas namn.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep` 2.394–2.439, se nedan.

## `funktionsskrivsatt_rep`, tredje delen: 2.394–2.407

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-funktioner-c-2026-12-22.py`).

Vad som var fel:
- Raderna innehöll ⇒.
- Flera facit var stycken utan rubriker.
- I andra stod matematiken som vanlig text.
- Delkorten i 2.407 saknade ledtrådar.

Vad som ändrades:
- Facit har steg med rubriker för uppgiften och formler i matematikläge.
- Alla delkort har ledtrådar utan ”vågrätt” och ”lodrätt”.
- Graferna är avlästa i figurerna: \(4-x\), \(x+1\), \(|x|-1\), \(4-2x\) och \(|x-1|+1\).
- ”Dessutom” är borta ur 2.397 och 2.407, också ur delkortet 2.407a.
- 2.395 har tre delar i huvudfacit men två delkort, eftersom c är en förklaring.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep` 2.408–2.439 och 2.530–2.593, se nedan.

## `funktionsskrivsatt_rep`, fjärde delen: 2.408–2.421

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-funktioner-d-2026-12-22.py`).

Vad som var fel:
- Fyra facit var stycken utan rubriker.
- I 2.409 bröts en mening mitt i ”kl. 07.30”.
- I övriga stod matematiken som vanlig text, med ”vågrät”, ”Alltså” och ⇒.
- Flera delkortsledtrådar hade ”nivån y = 2” och liknande.

Vad som ändrades:
- Facit har steg med rubriker för uppgiften och formler i matematikläge.
- Alla delkort har nya ledtrådar.
- Graferna är avlästa i figurerna (2.411, 2.414, 2.415, 2.416, 2.420 och 2.421).
- ”Dessutom” i 2.417 är borta, och 4/3 i 2.419 står som bråk.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep` 2.422–2.439 och 2.530–2.593, se nedan.

## `funktionsskrivsatt_rep`, femte delen: 2.422–2.431

Den här delen omfattar 10 uppgifter (`tools/bygg-fas5-ma2-funktioner-e-2026-12-22.py`).

Vad som var fel:
- 2.423 var ett stycke utan rubriker.
- I övriga stod matematiken som vanlig text, med ”vågräta”, ”lodräta” och ”Alltså”.
- 2.426 hade ⇒.

Vad som ändrades:
- Facit har steg med rubriker för uppgiften och formler i matematikläge.
- Delkorten har nya ledtrådar.
- Graferna är avlästa i figurerna (2.423, 2.425, 2.427, 2.429, 2.430 och 2.431).

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `funktionsskrivsatt_rep` 2.432–2.439 och 2.530–2.593, se nedan.

## `funktionsskrivsatt_rep`, sjätte delen: 2.432–2.439 och 2.530–2.593 (området klart)

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-funktioner-f-2026-12-22.py`).

Vad som var fel:
- Rubrikerna var mallfraser som återkom i många kort.
- Matematiken stod som vanlig text, med ”vågrät”, ”lodrät” och ⇒.
- 2.436 saknade ledtrådar i delkorten.

Vad som ändrades:
- Facit har egna rubriker för uppgiften och formler i matematikläge.
- Graferna i 2.434, 2.437 och 2.439 är avlästa i figurerna.
- 2.550 och 2.592 är lika uppgifter och löses därför på olika sätt: baklänges och med en ekvation.

Området har 82 uppgifter, alla omskrivna. Inga har ⇒, aligned, ”vågrät”, ”lodrät”, ”alltså” eller formler som vanlig
text.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner`, se nedan.

## `andragradsfunktioner`, första delen: 2.05–2.296

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktioner-a-2026-12-22.py`). Området har
74 uppgifter.

Vad som var fel:
- Facit var stycken utan rubriker, aligned-block med flera led i samma ruta, ⇒-kedjor och ”Alltså”.

Vad som ändrades:
- Facit har steg med rubriker för uppgiften och en räkning per rad.
- 2.48 och 2.148 har nya ledtrådar i delkorten.
- 2.74 och 2.147 har en kontroll av tecknet på \(a\).
- 2.294 har en kontroll med \(a=9\).

De äldre testernas krav står kvar:
- pq-formeln med exakt \(p\) och \(q\) i 2.05 och 2.245.
- Symmetrilinjen bestäms med \(x=-\frac{b}{2a}\) i 2.05b.
- Ingen pq-formel i 2.40 och 2.147.
- Ledtrådar i matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner` 2.297–2.724 och 6.16, se nedan.

## `andragradsfunktioner`, andra delen: 2.297–2.724 och 6.16

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktioner-b-2026-12-22.py`).

Vad som var fel:
- Facit var stycken utan rubriker.
- Hela pq-räkningar stod i ett aligned-block.
- Rader hade ⇒ och `\quad`.
- 2.628 hade ”Dessutom” och ”Alltså”.

Vad som ändrades:
- 2.627 löses nu med kvadratkomplettering. Konstanten som blir kvar är det minsta värdet, och det ger \(a^2+4a-32=0\).
- 2.627 och 6.16 har nya ledtrådar.

De äldre testernas krav står kvar:
- pq-formeln med exakt \(p\) och \(q\) i 2.297, 2.302 och 2.303.
- 2.297b säger inget om det andra nollstället.
- 6.16 har ingen pq-formel.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner` 2.1159–2.1677, se nedan.

## `andragradsfunktioner`, tredje delen: 2.1159–2.1170

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktioner-c-2026-12-22.py`).

Vad som var fel: korten hade rubriker, men också:
- ⇒-rader;
- flera led på samma rad;
- semikolon i rubrikerna;
- \(x\)-axeln, \(y\)-värdet och \(a\) som vanlig text.

Vad som ändrades:
- Varje facit har en räkning per rad och rubriker i matematikläge.
- 2.1160 förklarar svaret med ett räknat exempel.
- 2.1168 och 2.1169 har en kontroll.

Ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner` 2.1646–2.1677, se nedan.

## `andragradsfunktioner`, fjärde delen: 2.1646–2.1661

Den här delen omfattar 16 kort, varav 9 ändrades (`tools/bygg-fas5-ma2-andragradsfunktioner-d-2026-12-22.py`).
Korten kommer från påfyllnaden 2026-12-09 och hade redan steg.

Vad som var fel i de nio korten:
- ⇒-rader.
- Aligned-block med hela pq-räkningen.
- Två räkningar på samma rad.
- Mallrubriker som ”Tolka” och ”Lös båda”.

Vad som ändrades: de nio korten har nu en räkning per rad och rubriker som säger vad som händer.

Orörda: 2.1647–2.1650, 2.1654, 2.1655 och 2.1657.

Ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner` 2.1662–2.1677, se nedan.

## `andragradsfunktioner`, femte delen: 2.1662–2.1677 (området klart)

Den här delen omfattar 16 kort, varav 14 ändrades (`tools/bygg-fas5-ma2-andragradsfunktioner-e-2026-12-22.py`).

Vad som var fel:
- ⇒-kedjor.
- Aligned-block med pq-räkningen.
- Mallrubriker som ”Kontroll”, ”Svar” och ”Utveckla”.

Vad som ändrades:
- Varje facit har en räkning per rad.
- Varje kontroll säger i rubriken vad som kontrolleras.
- I figuren till 2.1663 täckte etiketten \((5, 0)\) axelns \(x\). Etiketten står nu till vänster om punkten.

Orörda: 2.1666 och 2.1667.

Ledtrådarna och svaren är oförändrade.

Hela området har 74 uppgifter. Alla har rubriker, och inget facit i området har ⇒, aligned, ”Alltså” eller ”Dessutom”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn, SVG-testerna och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktion_graf`, se nedan.

## `andragradsfunktion_graf`, första delen: 2.06–2.239

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktion-graf-a-2026-12-22.py`). Området har
69 uppgifter.

Vad som var fel:
- Facit var stycken utan rubriker.
- ”x-axeln” stod som vanlig text.
- Det fanns ⇒-kedjor och aligned-block.
- Svaren var skrivna med semikolon.

Vad som ändrades:
- Facit har nu steg som säger vad man läser av i grafen.
- Avläsningarna är kontrollerade mot kurvornas koordinater. I 2.83 ger axeln på pixel 155,2 och toppen på 217 \(f(4)=-4{,}5\).
- 2.141b avslöjar inte längre formeln från c).
- 2.139 förklarar var graferna ligger.

Skissfigurerna i 2.45 och 2.143 står kvar, och inga prickar läggs till i avläsningsgraferna. Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktion_graf` 2.244–2.313, se nedan.

## `andragradsfunktion_graf`, andra delen: 2.244–2.313

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktion-graf-b-2026-12-22.py`).

Vad som var fel:
- Facit var stycken.
- Varje del började med samma mallmening: ”Ett nollställe är ett \(x\)-värde där \(y=0\). Läs därför av …”.
- ”x-axeln” stod som vanlig text.
- Det fanns ⇒-rader och aligned-block.
- Svaren var skrivna med semikolon.

Vad som ändrades:
- Facit har nu steg som säger vad man läser av eller räknar, och en räkning per rad.
- Avläsningarna är kontrollerade mot kurvornas pixelkoordinater. I 2.313 ger toppen på 76,4, axeln på 189,1 och 28,2 pixlar per enhet \(y=4\). Verktyget `graf.cjs` gav här fel skala, så avläsningen gjordes för hand.
- Ledtråden i 2.308 har matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktion_graf` 2.506–2.759 och 6.03, se nedan.

## `andragradsfunktion_graf`, tredje delen: 2.506–2.759 och 6.03

Den här delen omfattar 10 uppgifter (`tools/bygg-fas5-ma2-andragradsfunktion-graf-c-2026-12-22.py`).

Vad som var fel:
- Facit var stycken eller mallmeningar.
- Det fanns \(\Leftrightarrow\) och ”alltså”.
- ”x-axeln” och ”a = −2” stod som vanlig text.
- 6.03 saknade steglista.

Vad som ändrades:
- Facit har nu steg med rubriker och en räkning per rad.
- 2.759 löses med pq-formeln.
- 2.740 förklarar varför symmetrilinjen kan bestämmas utan konstanten.
- 2.506, 2.540 och 2.694 har ledtrådar i matematikläge.

Graferna är kontrollerade:
- 2.506 och 2.507 mot kurvornas koordinater.
- 2.540, 2.571 och 2.694 i skärmbild.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktion_graf` 2.1390–2.1421, se nedan.

## `andragradsfunktion_graf`, fjärde delen: 2.1390–2.1421 (området klart)

Den här delen omfattar 32 kort, varav 12 ändrades (`tools/bygg-fas5-ma2-andragradsfunktion-graf-d-2026-12-22.py`).
Korten kommer från påfyllnaden 2026-12-08.

Vad som var fel i de tolv korten:
- Aligned-block med flera rader.
- `\quad` och ⇒.
- ”x-axeln” som vanlig text.
- Tomma rubriker ”Kontroll”.

Vad som ändrades:
- De tolv korten har nu en räkning per rad.
- Varje kontroll säger i rubriken vad som kontrolleras.

Orörda: övriga 20 kort.

Ledtrådarna och svaren är oförändrade.

Hela området har 69 uppgifter. Alla har steglista och en rubrik med formel, och inget facit har ⇒, aligned, `\quad`, ”alltså” eller ”Dessutom”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `fran_graf_till_formel`, se nedan.

## `fran_graf_till_formel`, första delen: 2.07–2.325

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-fran-graf-till-formel-a-2026-12-22.py`). Området har
69 uppgifter.

Vad som var fel:
- Facit bestod av två eller tre stycken utan rubriker.
- Det fanns ⇒ och ”Alltså”.
- ”x²” stod som vanlig text.

Vad som ändrades:
- Facit har nu steg vars rubriker säger vilken form man väljer och varför.
- Varje facit har en räkning per rad.
- Kontroller finns där de tillför något, till exempel i 2.47, 2.87 och 2.325.

Delkorten i 2.259 börjar fortfarande med ”Funktionen är”, och figuren har kvar sina prickar. Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `fran_graf_till_formel` 2.326–2.1060, se nedan.

## `fran_graf_till_formel`, andra delen: 2.326–2.747

Den här delen omfattar 11 uppgifter (`tools/bygg-fas5-ma2-fran-graf-till-formel-b-2026-12-22.py`).

Vad som var fel:
- Facit bestod av stycken utan rubriker, eller hade rubriker utan matematikläge.
- Det fanns ⇒, ⇔, `\quad` och ”Alltså”.
- ”x²” stod som vanlig text.
- 2.333 visade sju decimaler.

Vad som ändrades:
- Facit har nu steg för vald form och insättning.
- 2.747 säger ”maximipunkt” i stället för ”vertex”.
- 2.326, 2.328 och 2.747 har fått nya ledtrådar.

Graferna i 2.331 och 2.332 är kontrollerade mot kurvorna. Delkortens texter i 2.330 och 2.333 är orörda. Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `fran_graf_till_formel` 2.1049–2.1060, se nedan.

## `fran_graf_till_formel`, tredje delen: 2.1049–2.1060

Den här delen omfattar 12 avläsningskort på nivå 1–2. Elva av dem ändrades (`tools/bygg-fas5-ma2-fran-graf-till-formel-c-2026-12-22.py`).

Vad som var fel:
- Facit bestod av ett eller två stycken utan rubriker.
- Det fanns ⇒ och `\quad`.
- ”x-axeln” stod som vanlig text.

Vad som ändrades:
- Varje facit har nu två eller tre steg: vad som läses av i grafen och vilken regel som ger svaret.
- Ledtråden i 2.1051 använder \(r\) för nollstället.

Orörd: 2.1055, som redan hade steg.

Avläsningarna är kontrollerade i figurerna, och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `fran_graf_till_formel` 2.1422–2.1453, se nedan.

## `fran_graf_till_formel`, fjärde delen: 2.1422–2.1443

Den här delen omfattar 22 kort från påfyllnaden 2026-12-08. Tretton av dem ändrades (`tools/bygg-fas5-ma2-fran-graf-till-formel-d-2026-12-22.py`).

Vad som var fel:
- Aligned-block med flera rader.
- Rubrikerna ”Kontroll”, ”Läs av” och ”Svaret” utan innehåll.

Vad som ändrades:
- De tretton korten har nu en räkning per rad, och varje rubrik säger vad som görs i steget.
- I 2.1442 utvecklas uttrycket med konjugatregeln.

Orörda: övriga nio kort. Ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `fran_graf_till_formel` 2.1444–2.1453, se nedan.

## `fran_graf_till_formel`, femte delen: 2.1444–2.1453 (området klart)

Den här delen omfattar de tio svåraste korten från påfyllnaden, på nivå 3–5 (`tools/bygg-fas5-ma2-fran-graf-till-formel-e-2026-12-22.py`).

Vad som var fel:
- Alla hade aligned-block.
- De flesta hade rubrikerna ”Svaret” eller ”Kontroll” utan innehåll.

Vad som ändrades:
- Korten har nu en räkning per rad, och varje rubrik säger vad som görs.
- I 2.1452 och 2.1453 står p och q utskrivna före pq-formeln.
- I 2.1049 (tredje delen) ersattes ett ”alltså” med ”därför”. Byggskriptet hoppar över kort som redan är markerade, så ändringen gjordes både i skriptet och direkt i banken.

Hela området har 69 uppgifter. Alla har steglista och en rubrik med formel, och inget facit har ⇒, aligned, `\quad`, ”alltså”, ”Dessutom” eller tomma rubriker som ”Kontroll”, ”Svaret” och ”Läs av”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `symmetrilinje_extrempunkt`, se nedan.

## `symmetrilinje_extrempunkt`, första delen: 2.08–2.323

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-symmetrilinje-a-2026-12-22.py`). Området har 69 uppgifter.

Vad som var fel:
- Facit bestod av stycken utan rubriker eller med rubriker utan matematikläge.
- Det fanns ⇒, aligned, ”Alltså” och ”lodräta linjen”.
- ”Kvadratkomplettera:” var enda förklaringen.

Vad som ändrades:
- Facit visar nu kvadratkompletteringen rad för rad.
- Facit visar var symmetrilinjen ligger och varför extrempunkten ligger där.

Detta är kvar:
- 2.315 har kvar rubriken med pq-formeln, figuren och alternativet.
- Uppgiftstexterna i 2.157, 2.247 och 2.319 är orörda.
- Flaggorna är oförändrade, och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `symmetrilinje_extrempunkt` 2.504–2.1072, se nedan.

## `symmetrilinje_extrempunkt`, andra delen: 2.504–2.1071

Den här delen omfattar 17 uppgifter (`tools/bygg-fas5-ma2-symmetrilinje-b-2026-12-22.py`).

Vad som var fel:
- Facit bestod av stycken utan rubriker eller hade en enda rubrik utan matematikläge.
- Det fanns ⇒, ⇔, `\quad` och ”alltså”.

Vad som ändrades:
- Facit har nu steg som säger varför symmetrilinjen eller extrempunkten ligger där den ligger.
- 2.1068 bestämmer nollställena med pq-formeln, med p och q utskrivna.
- I 2.1068 står \(-(2^2)\) i stället för \(-2^2\), så att uträkningen inte kan läsas fel.

Uppgiftstexterna är orörda. 2.1063, 2.1066, 2.1067 och 2.1072 hade redan steg och är också orörda. Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `symmetrilinje_extrempunkt` 2.1454–2.1485, se nedan.

## `symmetrilinje_extrempunkt`, tredje delen: 2.1454–2.1485 (området klart)

Den här delen omfattar 32 kort från påfyllnaden 2026-12-08. Tretton av dem ändrades (`tools/bygg-fas5-ma2-symmetrilinje-c-2026-12-22.py`).

Vad som var fel:
- Aligned-block och `\qquad`.
- Rubrikerna ”Svaret” och ”Kontroll” utan innehåll.
- Korta rubriker som ”Minsta värdet”.

Vad som ändrades:
- De tretton korten har nu en räkning per rad.
- Rubrikerna har formeln utskriven där den används.
- 2.1483 jämför intäkten med ett närliggande pris.

Orörda: övriga 19 kort. Figuren i 2.1477 har fortfarande ingen skala på höjdaxeln.

Hela området har 69 uppgifter. Alla har steglista och en rubrik med formel, och inget facit har ⇒, ⇔, aligned, `\quad`, ”alltså” eller tomma rubriker.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner_tillampningar`, se nedan.

## `andragradsfunktioner_tillampningar`, första delen: 2.24–2.253

Området har 76 uppgifter, och 66 av dem behövde arbete. Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-agf-tillampningar-a-2026-12-22.py`).

Vad som var fel:
- Facit bestod mest av stycken utan rubriker.
- Det fanns aligned, `\qquad`, ⇒ och ”alltså”.
- Formeln \(x=-\frac{b}{2a}\) användes, som kursen inte använder.

Vad som ändrades:
- Facit börjar nu i sammanhanget.
- Symmetrilinjen visas med nollställena eller \(-\frac{p}{2}\) efter utbrytning.
- Andragradsekvationerna löses med pq-formeln, med p och q utskrivna.

Kraven i ma2-pq-runda2 står kvar: 2.24 och 2.65 har rubriken ”Pq-formeln” och p och q. Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner_tillampningar` 2.267–2.453, se nedan.

## `andragradsfunktioner_tillampningar`, andra delen: 2.267–2.453

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-agf-tillampningar-b-2026-12-22.py`).

Vad som var fel:
- Facit bestod av stycken utan rubriker, eller av steg med aligned och `\qquad`.
- Det fanns ⇒, ”alltså” och ”ungefär”.
- ”x²” stod som vanlig text.
- 2.339 använde \(-\frac{b}{2a}\).

Vad som ändrades:
- Facit börjar nu i sammanhanget.
- Symmetrilinjen visas med nollställena eller med kvadratkomplettering.
- Ekvationerna löses med pq-formeln, med p och q utskrivna.
- I 2.275 och 2.335 står den förenklade roten i facit, så att den stämmer med svarsraden.

Kraven i ma2-pq-runda2 står kvar för 2.267, 2.338 och 2.452. Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner_tillampningar` 2.517–2.1096, se nedan.

## `andragradsfunktioner_tillampningar`, tredje delen: 2.517–2.1087

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-agf-tillampningar-c-2026-12-22.py`).

Vad som var fel:
- Facit bestod av löptext utan rubriker.
- Det fanns ⇒, ⇔, \iff och \quad.
- Det fanns ”alltså” och ”Ungefär”.
- 2.619 använde \(-\frac{b}{2a}\).
- I 2.707, 2.708 och 2.710 stod olikheterna utanför matematikläge.

Vad som ändrades:
- A-uppgifterna 2.614, 2.615, 2.619 och 2.623 har fått steg per del: kvadratkomplettering, symmetrilinje och pq med p och q.
- I 2.707 visar facit varför n = 4 är bäst: symmetrilinjen ligger vid n = 5, och platsgränsen ger n ≤ 4,375.
- I 6.12, 2.1085 och 2.1087 har rubrikerna fått formeln eller punkten.

Delkortens texter och ledtrådar är orörda. Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner_tillampningar` 2.1088–2.1290, se nedan.

## `andragradsfunktioner_tillampningar`, fjärde delen: 2.1088–2.1274

Den här delen omfattar 19 uppgifter på nivå 1–3 (`tools/bygg-fas5-ma2-agf-tillampningar-d-2026-12-22.py`).

Vad som var fel:
- Ekvationer stod utan rubriker, eller i korta stycken.
- Det fanns aligned, \quad och ⇒.
- Rubrikerna var allmänna: ”Kontroll”, ”Tolka” och ”Högsta höjden”.
- Pq-stegen saknade p och q.

Vad som ändrades:
- Rubrikerna säger nu vad som händer i sammanhanget, och varje rad har en räkning.
- Pq-stegen har p och q utskrivna.
- Tolv ledtrådar har fått \(h(t)=0\), \(t\) och \(b\) i matematikläge.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `andragradsfunktioner_tillampningar` 2.1278–2.1290, se nedan.

## `andragradsfunktioner_tillampningar`, sista delen: 2.1278–2.1290

Den här delen omfattar 10 uppgifter (`tools/bygg-fas5-ma2-agf-tillampningar-e-2026-12-22.py`).

Vad som var fel:
- Det fanns aligned, \quad och ⇒.
- Rubrikerna var allmänna: ”Nollställen”, ”Största arean” och ”Kontroll av vinsten”.
- Pq-stegen saknade p och q.
- Ledtrådarna hade matematik som vanlig text.

Vad som ändrades:
- Facit följer nu sammanhanget, med en räkning per rad.
- Symmetrilinjen ligger mitt mellan två x med samma värde.
- Pq-stegen har p och q utskrivna.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är därmed klart: alla 76 uppgifter har specifika rubriker utan aligned, ⇒, ⇔ och \(-\frac{b}{2a}\). Ett områdestest
låser det.

Nästa: `potensregler`, se nedan.

## `potensregler`, första delen: 2.172–2.680

Området har 75 uppgifter. Av dem har 33 facit utan rubriker, eller med ⇒, aligned eller \quad.

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-potensregler-a-2026-12-22.py`).

Vad som var fel:
- Facit var korta stycken utan rubriker, ofta med flera regler på en rad.
- I 2.174 stod ”Svar: et är”.
- 2.192 hade en mallmening i stället för en lösning.
- 2.674–2.680 hade samma allmänna ledtråd.
- 2.679 räknade med exponenten 1/3.

Vad som ändrades:
- Rubrikerna skriver nu ut potenslagen som används, och varje steg har en lag.
- I 2.679 är kubroten ersatt av frågan ”vad blir \(27x^{15}\) upphöjt till 3?” och en kontroll.
- Ledtrådarna pekar nu på uppgiftens eget första steg.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensregler` 2.682–2.1805, se nedan.

## `potensregler`, andra delen: 2.682–2.691

Den här delen omfattar 10 uppgifter på nivå 4–5 (`tools/bygg-fas5-ma2-potensregler-b-2026-12-22.py`).

Vad som var fel:
- Facit var stycken med ”Alltså”, ”Därmed” och ⇒.
- Flera facit slutade mitt i en mening (”och”, ”Därför”) före svarsraden.
- Alla tio hade samma allmänna ledtråd.

Vad som ändrades:
- Rubrikerna skriver nu ut potenslagen och tricket: att dela eller multiplicera sambanden (2.686, 2.689, 2.691) eller att skriva \(x^9\) och \(x^6\) med \(x^3\) (2.684).
- Ledtrådarna pekar på uppgiftens eget första steg.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensregler` 2.1781–2.1805, se nedan.

## `potensregler`, sista delen: 2.681 och 2.1781–2.1805

Den här delen omfattar 9 uppgifter (`tools/bygg-fas5-ma2-potensregler-c-2026-12-22.py`).

Vad som var fel:
- Facit hade rubriker, men också aligned, \quad och ⇒.
- Flera rader hade mer än en räkning.
- 2.1803 hade rubriken ”Kontroll: …”.
- 2.681 hade två lagar i samma steg och den sista kvarvarande allmänna ledtråden.

Vad som ändrades:
- Varje rad har nu en räkning.
- Rubrikerna säger vad som jämförs.
- 2.681 har fått en egen ledtråd.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 34 av 75 uppgifter är omskrivna. Ett områdestest låser rubrikerna, kravet på inga ⇒ och inga aligned, och att
ledtråden ”Försök först skriva om …” inte kommer tillbaka.

Nästa: `potensekvationer`, se nedan.

## `potensekvationer`, första delen: 2.197–2.382

Området har 77 uppgifter. Av dem behöver 49 arbete: de har ⇒, \quad, aligned, saknar rubriker eller har allmänna rubriker.

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-potensekvationer-a-2026-12-22.py`).

Vad som ändrades:
- Rubrikerna skriver nu ut metoden: kvadratrotsmetoden \(x^2=a\) ger \(x=\pm\sqrt a\), kubikroten vid udda exponent och nollproduktmetoden efter utbrytning.
- Varje rad har en räkning.
- 2.236 saknade sista räkningen. Den är nu med.
- 2.233 byggde på rötternas summa och slutade med ”Svar: Alltså gäller …”. Nu löses den med pq-formeln i \(u=x^2\): roten ska vara positiv och \(a\gt0\).
- Tre ledtrådar har fått \(x\) och \(x^4\) i matematikläge.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensekvationer` 2.601–2.1261, se nedan.

## `potensekvationer`, andra delen: 2.601–2.1158

Den här delen omfattar 10 uppgifter (`tools/bygg-fas5-ma2-potensekvationer-b-2026-12-22.py`).

Vad som ändrades:
- Rubrikerna skriver nu ut roten vid udda och jämn exponent i stället för stycken, ⇒ och ⇔. Svarsraderna säger ”Cirka” i stället för ”Ungefär”.
- 2.656 hade tre ”Svar:”-rader mitt i lösningen. Nu har den tre fallsteg: basen 1, exponenten 0 och basen −1.
- 2.652 löses med \(u=x^{1/3}\) och pq-formeln i stället för faktorisering.
- I 2.625 står volymsambandet nu i a). Den sammanlagda ytan står i b), som testet ma2-svarsrader kräver.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensekvationer` 2.1251–2.1837, se nedan.

## `potensekvationer`, tredje delen: 2.1251–2.1261

Den här delen omfattar 9 uppgifter (`tools/bygg-fas5-ma2-potensekvationer-c-2026-12-22.py`).

Vad som ändrades:
- Rubriken ”Kontroll” säger nu vad som prövas.
- Aligned, ⇒ och \quad är borta, och varje rad har en räkning.
- Fem ledtrådar har fått matematiken i matematikläge.
- Figurerna i 2.1252 och 2.1253 står kvar.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. `mangdtraning-omraden` passerar nu, eftersom en annan session har rättat Fy1-felen. Testet är därför struket ur listan över kända fel.

Nästa: `potensekvationer` 2.1806–2.1837, se nedan.

## `potensekvationer`, sista delen: 2.1806–2.1837

Den här delen omfattar 15 uppgifter från påfyllnaden 2026-12-09 (`tools/bygg-fas5-ma2-potensekvationer-d-2026-12-22.py`).

Vad som ändrades:
- Lösningarna stod på en rad med \quad. Nu står de på var sin rad med ”eller” emellan.
- Aligned och ⇒ är ersatta av en räkning per rad.
- Rubriken ”Jämn exponent” anger nu vilken bas det gäller, till exempel \((x+1)^2=36\) ger \(x+1=\pm\sqrt{36}\).
- Pq-stegen i 2.1836 och 2.1837 har p och q utskrivna. ”pq-formeln” står kvar med liten bokstav, som testet `ma2-potensekvationer` kräver.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 49 av 77 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 77 och förbjuder ⇒, aligned och ”Kontroll”.

Nästa: `potensfunktioner`, se nedan.

## `potensfunktioner`, första delen: 2.243–2.358

Området har 69 uppgifter. Av dem behöver 41 arbete.

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-potensfunktioner-a-2026-12-22.py`).

Vad som ändrades:
- Facit bestod av stycken eller av steg med ⇒ och \quad. Nu skriver rubrikerna ut sambandet som används: \(x=1\) ger \(a\) direkt, kvoten mellan två punkter tar bort \(a\), och om \(x\) multipliceras med \(k\) multipliceras \(y\) med \(k^n\).
- Svarsraden i 2.357 anger nu båda procentsatserna.
- 2.358 säger nu ”Alices påstående”, inte ”Elevens”.
- Sex ledtrådar har fått \(x\) och \(y\) i matematikläge.

Uppgiftstexterna och svaren är oförändrade. 2.346 och 2.353 har samma punkter men olika formuleringar. Ingen av dem är borttagen.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensfunktioner` 2.462–2.1182, se nedan.

## `potensfunktioner`, andra delen: 2.462–2.1182

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-potensfunktioner-b-2026-12-22.py`).

Vad som ändrades:
- ⇒, \quad och ”alltså” är borta. Allmänna rubriker som ”Sätt in x-värdet i funktionsuttrycket” har bytts mot rubriker med uttrycket, till exempel ”Sätt in \(x=3\) i \(f(x)=2x^3\)”.
- A-uppgifterna 2.737 (vilopuls) och 2.758 (Kleibers lag) hade hela lösningen i en lång rad. Nu har de delsteg. 2.737 anger att massan omvandlas till gram och varför exponenten \(-4\) används i b.
- Ledtrådarna har fått \(x\), \(y\), \(a\), \(C\) och \(s\) i matematikläge, även i delkorten. Ledtrådar som testet `ma2-potensfunktioner` (2026-12-09) har godkänt står kvar.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `potensfunktioner` 2.1715–2.1740, se nedan.

## `potensfunktioner`, sista delen: 2.1715–2.1740

Den här delen omfattar 14 uppgifter från påfyllnaden 2026-12-09 (`tools/bygg-fas5-ma2-potensfunktioner-c-2026-12-22.py`).

Vad som ändrades:
- aligned, ⇒ och \quad är ersatta av en räkning per rad.
- Rubrikerna ”Kontroll”, ”Slutsats”, ”Beräkna” och ”Några värden” säger nu vad som prövas, till exempel ”Pröva \((9,\ 15)\) i \(y=5x^{0{,}5}\)”.
- 2.1734 och 2.1736 förklarar varför båda leden upphöjs till det inverterade talet.
- 2.1727 visar varför svaret ligger mellan 3 och 4.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 41 av 69 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 69 och förbjuder ⇒, aligned, \quad och ”alltså”.

Nästa: `exponentialfunktioner`, se nedan.

## `exponentialfunktioner`, första delen: 2.11–2.458

Området har 72 uppgifter. Av dem behöver 49 arbete.

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-exponentialfunktioner-a-2026-12-22.py`).

Vad som ändrades:
- De äldsta korten hade facit utan rubriker, ibland med en lös formel mitt i texten. De hade också ⇒ och ”ungefär”.
- Nu står startvärdet och förändringsfaktorn i rubrikerna: \(f(0)=C\), en ökning med 18 % ger \(1{,}18\), och tre tidssteg mellan mätningarna ger \(a^3\).
- 2.66 a hade bara en svarsrad och har nu fått ett facit.
- Åtta delkort i 2.11, 2.36, 2.66 och 2.76 saknade ledtråd och har fått en egen.
- 2.91 är uppdelad i a och b med beviset steg för steg.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn är oförändrad.

`tools/kvalitetsrapport-2026-11-27b.test.js` faller nu på en figuretikett i Fy2 3.443 (`uppgifter2.js`). Den ändrades uppströms av en annan session, så felet beror inte på Ma2-banken. Testet ligger därför i listan över fel som fanns före ändringen.

Nästa: `exponentialfunktioner` 2.459–2.1116, se nedan.

## `exponentialfunktioner`, andra delen: 2.459–2.1116

Den här delen omfattar 18 uppgifter (`tools/bygg-fas5-ma2-exponentialfunktioner-b-2026-12-22.py`).

Vad som ändrades:
- ⇒, \iff och \quad är borta, och så är ”Ungefär”, ”Dessutom” och ”Avrunda”.
- Allmänna rubriker som ”Sätt in x-värdet i funktionsuttrycket” och ”Översätt förändringsfaktorn till procent” har bytts mot rubriker med talen.
- 2.549 och 2.605 saknade rubriker. Delkorten i 2.549 saknade dessutom facit och ledtråd. Nu har de båda.
- A-uppgiften 2.618 löser \(a^2-a-6=0\) med pq-formeln i stället för faktorisering och prövar svaret i villkoret.

Uppgiftstexterna, huvudledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialfunktioner` 2.768 och 2.1550–2.1581, se nedan.

## `exponentialfunktioner`, sista delen: 2.768, 2.1108, 2.1117 och 2.1550–2.1581

Den här delen omfattar 21 uppgifter (`tools/bygg-fas5-ma2-exponentialfunktioner-c-2026-12-22.py`).

Vad som ändrades:
- Allmänna rubriker som ”Tolka”, ”Kontroll”, ”Svar” och ”Pröva heltal” säger nu vad tolkningen eller prövningen gäller, till exempel ”Faktorn \(1{,}12\) betyder 112 % av förra årets pris” och ”Pröva \(n=9\) och \(n=10\)”.
- aligned, ⇒ och \quad är ersatta av en räkning per rad.
- A-uppgiften 2.768 (granarna) har steg per del. I c prövas först hela år, \(h(13)\approx2{,}61\) och \(h(14)\approx3{,}04\), och sedan löses ekvationen med lg.
- 2.1108 och 2.1117 hade ”Ungefär” i svarsraden. Områdestestet hittade dem, eftersom inventeringen bara letade efter litet u.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 51 av 72 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 72 och förbjuder ⇒, aligned, \quad, ”alltså” och ”ungefär”.

Nästa: `exponentialgraf`, se nedan.

## Fyra ord i områden som redan är klara

Inventeringsskriptet letade bara efter ”ungefär” och ”dessutom” med liten bokstav. När det skärptes hittades fyra förekomster i facit som redan var genomgångna:
- 2.1132 och 2.1137 hade ”ungefär” i svarsraden.
- 2.1152 hade ”Ungefär” i svarsraden.
- 1.345 hade ”Dessutom” i prövningen.

Orden är bytta mot ”cirka” och ”Siffrorna stämmer också” (`tools/fas5-ma2-cirka-2026-12-22.py`). Inget annat är ändrat. Ett test kontrollerar de fyra uppgifterna.

Nästa: `exponentialgraf`, se nedan.

## `exponentialgraf`, första delen: 2.12–2.366

Området har 81 uppgifter. Av dem behöver cirka 51 arbete.

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-exponentialgraf-a-2026-12-22.py`).

Vad som ändrades:
- Grafkorten hade facit utan rubriker och lösa formler som ”\[y=1\].” mitt i texten. De hade också ”Elevens modell” om Saga och ”Dessutom” och ”Alltså”.
- Nu säger rubrikerna vad som läses av i grafen, till exempel \(y\)-värdet där \(x=0\) eller om grafen stiger, och vilket samband som används, till exempel \(a\gt1\) ger en växande graf.
- Sju delkort i 2.12, 2.248 och 2.365 saknade ledtråd och har fått en egen.
- Figuren i facit i 2.366 står kvar.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialgraf` 2.493–2.784, se nedan.

## `exponentialgraf`, andra delen: 2.493–2.784

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-exponentialgraf-b-2026-12-22.py`).

Vad som ändrades:
- Allmänna rubriker utan matematik som ”Beräkna potensen vid x = 0” är borta, liksom stycken utan rubriker, ”alltså”, ”ungefär” och \Leftrightarrow.
- Nu säger rubrikerna vad som läses av i grafen, till exempel fördubblingstiden 4 timmar, halveringstiden 3 timmar eller skärningen vid \(x\approx2{,}9\), eller vilket samband som används.
- A-uppgiften 2.751 har ett steg för varje graf, ett steg för ekvationen \(6^x=12\) och ett för lösningen med lg.

Uppgiftstexterna och svaren är oförändrade. I 2.496 visar dumpskriptet texten utan listtaggar, men uppgiften har en korrekt `<ol>` och lämnades orörd.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialgraf` 2.1195–2.1228, se nedan.

## `exponentialgraf`, tredje delen: 2.1195–2.1228

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-exponentialgraf-c-2026-12-22.py`).

Vad som ändrades:
- Rubriker utan matematik, ⇒, \quad och gathered-block med flera räkningar är ersatta av en räkning per rad.
- Rubrikerna säger nu vad som prövas, till exempel ”Pröva \(x=12\): Elsa har fortfarande mer” och \(f(10)\lt10\,000\lt f(11)\).
- 2.1228 har ”Cirka” i svaret.
- Ledtrådarna i 2.1195, 2.1197 och 2.1227 har fått matematikläge, och i 2.1203 och 2.1224 är ”ungefär” borta.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialgraf` 2.1914–2.1932, se nedan.

## `exponentialgraf`, sista delen: 2.1914–2.1932

Den här delen omfattar 10 uppgifter från påfyllnaden 2026-12-10 (`tools/bygg-fas5-ma2-exponentialgraf-d-2026-12-22.py`).

Vad som ändrades:
- aligned och \quad är ersatta av en räkning per rad.
- Rubriker som ”Läs av”, ”Formeln”, ”Jämför” och ”Kontroll” säger nu vad som läses av eller prövas, till exempel ”Pröva \(x=16\) och \(x=17\) mot 10 000”.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 51 av 81 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 81 och förbjuder ⇒, ⇔, aligned, gathered, \quad, ”alltså”, ”ungefär” och ”dessutom”.

Nästa: `jamfora_exponential_potens`, se nedan.

## `jamfora_exponential_potens`, första delen: 2.27–2.380

Området har 73 uppgifter, och cirka 51 av dem behöver arbete. Den här delen omfattar 12 av de äldsta korten
(`tools/bygg-fas5-ma2-jamfora-exp-pot-a-2026-12-22.py`).

Vad som ändrades:
- De hade facit utan rubriker, lösa formler som ”\[t=5\]:” mitt i en mening, ”alltså”, ”ungefär” och ”eleven” om Ali.
- Nu säger rubrikerna vilket värde som prövas, till exempel ”Pröva \(x=13\)” och ”För stora \(x\) vinner \(2^x\)”.
- 2.203 och 2.204 visar de prövade heltalen med värden (\(A(27)=10\,935\), \(B(27)\approx11\,921\); \(f(14)=784\), \(g(14)\approx876\)).
- Delkorten i 2.68, 2.202 och 2.232 har fått eget facit med rubrik och egen ledtråd.
- I 2.201 stod funktionerna i uppgiftstexten på en rad med \qquad, som blev för bred på mobil. Nu står de i löptext.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `jamfora_exponential_potens` 2.444–2.803, se nedan.

## `jamfora_exponential_potens`, andra delen: 2.444–2.803

Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-jamfora-exp-pot-b-2026-12-22.py`).

Före ändringen hade facit:
- ⇒ och \quad
- x³ och 3ˣ som vanlig text
- ”Avrunda” i rubriker
- ”alltså” och ”därför” i svarsraderna
- korta stycken utan rubriker i 2.798–2.803

Nu har varje uppgift numrerade steg, och rubrikerna säger vad som prövas eller visas:
- 2.511 visar \(P(27)\), \(E(27)\), \(P(28)\) och \(E(28)\) med uträkning.
- 2.512 räknar faktorn \((101/100)^4\approx1{,}04\), som ledtråden pekar mot.
- 2.801 godtar i svaret varje funktion \(Cx^2\).

Ledtrådarna i 2.444b, 2.445a och 2.511 har fått matematik. Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `jamfora_exponential_potens` 2.1183–2.1193, se nedan.

## `jamfora_exponential_potens`, tredje delen: 2.1183–2.1193

Den här delen omfattar 9 korta kort (`tools/bygg-fas5-ma2-jamfora-exp-pot-c-2026-12-22.py`).

Före ändringen upprepades rubriken ordagrant i texten under, flera rubriker saknade matematik och några facit hade ⇒.

Nu gäller:
- Kännetecknet står i rubriken med matematik, till exempel ”I \(2x^5\) står \(x\) i basen och exponenten 5 är fast”.
- Flervalen förklarar varför de andra alternativen inte passar.
- 2.1188 visar \(f(200)=4\cdot10^6\) och \(g(200)\approx1{,}9\cdot10^8\), som ledtråden pekar mot.
- Ledtrådarna i 2.1184, 2.1187 och 2.1193 har fått matematik.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `jamfora_exponential_potens` 2.1619–2.1645, se nedan.

## `jamfora_exponential_potens`, sista delen: 2.1619–2.1645

Den här delen omfattar 16 uppgifter från påfyllnaden 2026-12 (`tools/bygg-fas5-ma2-jamfora-exp-pot-d-2026-12-22.py`).

Före ändringen hade de allmänna rubriker (”Slutsats”, ”Tolka”, ”Svar”, ”Läs av i figuren”, ”Differensen”), aligned-block, ⇒ och \quad.

Nu gäller:
- En räkning per rad.
- Rubrikerna säger vad steget visar, till exempel ”Konto B har olika kvoter: inte exponentiell” och ”\(n=25\) uppfyller olikheten, \(n=26\) gör det inte”.
- Tabellerna i facit för 2.1635, 2.1636, 2.1641 och 2.1645 var för breda på mobil, så att sista kolumnen klipptes. Det var ett fel från påfyllnaden. De står nu lodrätt med tre kolumner och samma värden, som är omräknade.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 51 av 73 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 73 och förbjuder ⇒, ⇔, aligned, gathered, \quad, ”alltså”, ”ungefär” och ”dessutom”.

Nästa: `logaritmbegreppet`, se nedan.

## `logaritmbegreppet`, första delen: 2.13–2.500

Området har 74 uppgifter, och cirka 51 av dem behöver arbete. Den här delen omfattar 16 korta kort på nivå 1–2
(`tools/bygg-fas5-ma2-logaritmbegreppet-a-2026-12-22.py`).

Före ändringen hade nästan alla samma rubrik, ”Tiologaritmen: \(\lg a=b\) betyder \(10^b=a\)”, och en rad med
⇒ eller ⇔ och \quad.

Nu gäller:
- Rubriken säger vad som görs med just det talet, till exempel ”Flytta decimaltecknet fyra steg: \(0{,}0001=10^{-4}\)”.
- Varje räkning står på en egen rad.
- Delkorten i 2.183 och 2.213 har fått eget facit och egen ledtråd.
- 2.214 och 2.498 har fått numrerade steg.
- Ledtråden i 2.53 har inte längre \iff.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmbegreppet` 2.534–2.764, se nedan.

## `logaritmbegreppet`, andra delen: 2.534–2.764

Den här delen omfattar 11 uppgifter (`tools/bygg-fas5-ma2-logaritmbegreppet-b-2026-12-22.py`).

Vad som ändrades:
- De fyra korta korten 2.534–2.603 har fått rubriker för just det talet i stället för mallrubriken.
- De längre uppgifterna (2.714–2.764) hade löptext utan rubriker och ”Ungefär” i svaret. Nu har de numrerade steg, till exempel ”Intensiteterna adderas: \(I=1100I_0\)” och ”\(\lg2^{50}=50\lg2\)”.
- 2.739 löste andragradsekvationen i \(u\) genom faktorisering. Nu används pq-formeln: \(u=3{,}5\pm1{,}5\).
- 2.738 och 2.754 har delade facit (a och b).
- Delkorten i 2.714 har fått rubriker.

Uppgiftstexterna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmbegreppet` 2.1097–2.1107, se nedan.

## `logaritmbegreppet`, tredje delen: 2.1097–2.1107

Den här delen omfattar 8 uppgifter från påfyllnaden 2026-11 (`tools/bygg-fas5-ma2-logaritmbegreppet-c-2026-12-22.py`).

Vad som ändrades:
- ⇒, ⇔ och \quad är borta, och varje räkning står på en egen rad.
- Rubrikerna har formeln eller talet, till exempel ”Potenslagen \(10^a\cdot10^b=10^{a+b}\)” och ”\(\mathrm{pH}=3{,}2\) ger \(\lg[\mathrm H^+]=-3{,}2\)”.
- 2.1097 har fått en rimlighetskontroll.
- 2.1105 har ”Cirka” i svaret.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmbegreppet` 2.1681–2.1708, se nedan.

## `logaritmbegreppet`, sista delen: 2.1681–2.1708

Den här delen omfattar 16 uppgifter från påfyllnaden 2026-12-09 (`tools/bygg-fas5-ma2-logaritmbegreppet-d-2026-12-22.py`).

Före ändringen:
- Rubriken ”Definitionen: \(\lg a=x\) betyder att \(10^x=a\)” upprepades i nästan varje facit.
- Raderna hade ⇔ eller ⇒ och \quad, och några facit hade aligned-block.
- Flera rubriker var allmänna (”Tolka”, ”Kvoten”, ”Rimlighet”, ”Beräkna med räknaren”).

Nu gäller:
- Rubriken säger vad som görs med just det talet, till exempel ”\(\lg x=5\): 10 upphöjt till 5 ger \(x\)” och ”31 maskiner räcker inte, 32 gör det”.
- Varje räkning står på en egen rad.
- 2.1708 har ”eller” mellan lösningarna.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade, och testet från 2026-12-09 gäller fortfarande.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart: 51 av 74 uppgifter är omskrivna. Ett områdestest kräver en rubrik med matematik i alla 74 och förbjuder ⇒, ⇔, \iff, aligned, gathered, \quad, ”alltså”, ”ungefär” och ”dessutom”.

Nästa: `logaritmlagar`, se nedan.

## `logaritmlagar`, första delen: 2.26–2.529

Området har 85 uppgifter. Cirka 56 av dem behöver arbete. Den här delen omfattar 16 av de äldsta korten (`tools/bygg-fas5-ma2-logaritmlagar-a-2026-12-22.py`).

Fel och brister som rättades:
- Facit saknade rubriker och hade lösa formler mitt i meningar.
- 2.54 och 2.467 skrev lagen två gånger med olika bokstäver.
- 2.67 hade svarsraden ”et är 2.”.
- 2.281 och 2.529 slutade före sista steget.
- 2.218 löste andragradsekvationen genom faktorisering. Den använder nu pq-formeln.

Vad som ändrades:
- Rubriken namnger nu lagen, till exempel ”Produktlagen \(\lg a+\lg b=\lg(ab)\)”.
- Ledtrådarna i 2.54, 2.467, 2.469 och 2.470 har matematiken i matematikläge.
- I 2.468 är ”Endast svar krävs.” borttaget ur uppgiftstexten, enligt ”Rena uppgifter”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmlagar` 2.616–2.649, se nedan.

## `logaritmlagar`, andra delen: 2.616–2.641

Den här delen omfattar 14 svåra uppgifter på nivå 3–5 (`tools/bygg-fas5-ma2-logaritmlagar-b-2026-12-22.py`).

Före ändringen hade facit:
- löptext utan rubriker och en ”Idé” i fetstil
- ⇔ i långa rader och ”alltså”
- tre olika sätt att lösa andragradsekvationer: faktorisering i 2.640, en kvadrat i 2.634 och kvadratkomplettering i 2.637

Nu gäller:
- Alla andragradsekvationer löses med pq-formeln.
- Varje facit har numrerade steg. Rubriken namnger lagen eller villkoret, till exempel ”Definitionsvillkor: \(x\gt3\)” och ”Ett tal med \(n\) siffror: \(n-1\le\lg N\lt n\)”.
- Uppgifterna med flera delar utan delkort (2.616, 2.617, 2.621, 2.626) har delade facit.
- I 2.638 och 2.639 stod ekvationen i uppgiftstexten som en fristående formel som blev för bred på mobil. Den står nu i löptext.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmlagar` 2.642–2.698 och 6.06, se nedan.

## `logaritmlagar`, tredje delen: 2.642–2.698 och 6.06

Den här delen omfattar 11 uppgifter (`tools/bygg-fas5-ma2-logaritmlagar-c-2026-12-22.py`).

Vad som ändrades:
- Ekvationerna på nivå 3 (2.642–2.649) hade löptext med ”Därför”, ”Alltså” och ⇔ mellan korta rader. Nu har de numrerade steg, med definitionsvillkoret först och lagen i rubriken, till exempel ”Skriv 1 som \(\lg10\)”.
- 2.643 och 2.646 löste andragradsekvationen genom faktorisering. Nu används pq-formeln.
- 2.693 har delat facit.
- 2.698 och 6.06 har fått rubriker med matematik.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `logaritmlagar` 2.1302–2.1325, se nedan.

## `logaritmlagar`, sista delen: 2.1302–2.1325

Påfyllnaden från 2026-12-07 omfattar 15 uppgifter (`tools/bygg-fas5-ma2-logaritmlagar-d-2026-12-22.py`).

Vad som ändrades:
- Facit hade räkningar i aligned-block och \quad mellan pq-formelns rötter. Nu står en räkning per rad.
- Rubrikerna ”Talen innanför är lika” saknade matematik. Nu har de likheten, till exempel ”\(\lg(4x)=\lg20\) ger \(4x=20\)”.
- Ledtråden i 2.1308 har \(x^2\) och \(\lg x\) i matematikläge.

Uppgiftstexterna och svaren är oförändrade.

Området `logaritmlagar` är klart: 85 uppgifter, varav 56 omskrivna. Ett områdestest kontrollerar alla 85:
- inga ⇒, ⇔, aligned eller quad
- inga ”alltså”, ”ungefär” eller ”dessutom”
- matematik i minst en rubrik

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialekvationer`, se nedan.

## `exponentialekvationer`, första delen: 2.14–2.279

Området har 67 uppgifter. Bara 4 av dem var redan i ordning. Den första delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-exponentialekvationer-a-2026-12-22.py`).

Före ändringen:
- Facit var korta stycken med en NLös-rad, eller en ⇒-kedja under en allmän rubrik.
- Ledtrådarna i 2.221 och 2.223 föreslog digitala verktyg, fast uppgifterna bara tillåter miniräknare.

Efter ändringen:
- Varje facit isolerar potensen och logaritmerar sedan. Rubriken visar \(\lg a^x=x\lg a\).
- Där GeoGebra är tillåtet står NLös som ett sista steg.
- Uppgifterna på nivå 1 skriver båda leden som potenser med samma bas.
- 2.95 och 2.15 prövar heltalen eller tiderna på var sin sida om lösningen.
- I 2.77 och 2.117 är ”Endast svar krävs” borttaget ur uppgiftstexten.
- I 2.261 är ”Avrunda först nu …” borttaget ur delfacit.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Hela Ma2-sviten är oförändrad. Validatorn har en varning mindre (168 → 167).

Nästa: `exponentialekvationer` 2.378–2.665, se nedan.

## `exponentialekvationer`, andra delen: 2.378–2.622

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-exponentialekvationer-b-2026-12-22.py`). Mönstret är detsamma som i första delen.

Ändringar:
- Uppgifterna på nivå 1–2 med heltalssvar skriver båda leden med samma bas, utan ⇒-kedja.
- Ekvationerna med potenser i båda leden (2.440, 2.508, 2.510 och 2.622 b) samlar potenserna till en kvot \(\left(\frac{a}{b}\right)^x\). Rubriken säger det.
- 2.510 prövar hela år på var sin sida om skärningen.
- Kaffeuppgiften 2.622 har ett delat facit utan ”Idé” och ⇔. De två modellerna står på var sin rad i uppgiftstexten, eftersom raden med \qquad blev för bred på mobil.
- Ledtrådarna i 2.379 och 2.441 talade om ”digitalt verktyg” och avrundning. Nu säger de vad man gör först.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialekvationer` 2.650–2.715, se nedan.

## `exponentialekvationer`, tredje delen: 2.650–2.665

Den här delen omfattar 14 svåra uppgifter på nivå 3–5 (`tools/bygg-fas5-ma2-exponentialekvationer-c-2026-12-22.py`).

Före ändringen var facit löptext med ”Alltså”, ”ungefär” och ⇒. De fyra ekvationerna som blir andragradsekvationer i \(u=2^x\) eller \(u=3^x\) (2.650, 2.654, 2.655 och 2.657) löstes genom faktorisering.

Nu gäller:
- Andragradsekvationerna löses med pq-formeln. I 2.655 delas ekvationen först med 3, så att den står i normalform.
- Den negativa roten förkastas med motiveringen att en potens alltid är positiv.
- Rubrikerna säger vad som görs, till exempel ”Sätt \(u=3^x\), där \(u\gt0\)” och ”Kvoten tar bort \(C\)”.

Uppgiftstexterna, ledtrådarna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `exponentialekvationer` 2.699–2.715, 6.05 och 2.1238–2.1249, se nedan.

## `exponentialekvationer`, sista delen: 2.699–2.715, 6.05 och 2.1238–2.1249

Den här delen omfattar 18 uppgifter (`tools/bygg-fas5-ma2-exponentialekvationer-d-2026-12-22.py`).

2.699–2.715 och 6.05 är omskrivna:
- 2.713 b löser \(u^2+4u-48=0\) med pq-formeln.
- 2.712 visar att olikhetstecknet vänds när man delar med \(\lg0{,}81\), och ”Eleven” är borttaget.
- 2.705 visar hur \(0{,}72^t\) bryts ut ur summan av doserna.
- 2.702, 2.712 och 2.715 prövar heltalen på var sin sida om lösningen, eller visar att svaret är rimligt.

Påfyllnaden 2.1238–2.1249 har redan goda facit med figurer och är bara rättad riktat:
- aligned-, ⇒- och quad-rader är delade till en räkning per rad
- ”Kontroll” heter nu ”Pröva …” med värdet

Uppgiftstexterna och svaren är oförändrade.

Området `exponentialekvationer` är klart: 67 uppgifter, varav 63 omskrivna. Ett områdestest kontrollerar alla 67 uppgifter:
- inga ⇒, ⇔, aligned eller quad
- inga ”alltså”, ”ungefär” eller ”dessutom”
- inga allmänna rubriker
- matematik i minst en rubrik

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `regressionsanalys_olika_modeller`, se nedan.

## `regressionsanalys_olika_modeller`, första delen: 2.17–2.119

Området har 87 uppgifter, varav 22 redan var i ordning. Den första delen omfattar 12 uppgifter, mest resonemang (`tools/bygg-fas5-ma2-regression-modeller-a-2026-12-22.py`).

Före ändringen:
- Facit var stycken utan rubriker, och svarsraden svarade ofta inte på frågan.
- Ordet extrapolation stod i ledtrådarna till 2.17 och 2.119 och i facit till 2.72.

Ändringar:
- Varje rubrik är nu en tanke i resonemanget, och svarsraden svarar på frågan.
- Ordet extrapolation är ersatt med ”långt utanför mätintervallet”.
- 2.39 och 2.100 jämför modellerna i en lodrät tabell.
- 2.92 har delat facit.
- I 2.28 står ”nästan lika väl” i stället för ”ungefär lika väl”.

Regressionerna är kontrollräknade:
- 2.79: \(20{,}0\cdot1{,}20^t\)
- 2.92: \(50\cdot1{,}5^x\)
- 2.100: \(4{,}07x-1{,}49\) och \(2{,}71\cdot1{,}50^x\)

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `regressionsanalys_olika_modeller` 2.240–2.374, se nedan.

## `regressionsanalys_olika_modeller`, andra delen: 2.240–2.374

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-regression-modeller-b-2026-12-22.py`).

Ändringar:
- Facit har numrerade steg. Rubriken säger vad som jämförs, till exempel ”\(r=0{,}91\) visar samband, inte orsak”.
- Flervalsuppgifterna förklarar varför det rätta alternativet stämmer.
- 2.370 har nya delfacit.
- GeoGebraguiden med bilder i 2.372 står kvar. Den är bara rättad riktat: kvoterna står på var sin rad och ”ungefär” heter ”cirka”.

Språkrättelser:
- I 2.369 står ”Liams påstående” i stället för ”Elevens påstående”.
- I 2.282 är den trasiga ”mätintervalleten” borta, och tränarens citat har ”cirka”.
- En felkommentar i 2.374 hade ”alltså”, som är borttaget.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `regressionsanalys_olika_modeller` 2.454–2.777, se nedan.

## `regressionsanalys_olika_modeller`, tredje delen: 2.454–2.711

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-regression-modeller-c-2026-12-22.py`).

Ändringar:
- Facit har numrerade steg. Rubriken säger vad som jämförs, till exempel ”Differenserna \(6, 12, 24\) växer, kvoten är alltid \(2\)”.
- Flervalen 2.582–2.613 har matematik i rubriken.
- 2.477, 2.480 och 2.711 har delade facit.
- I 2.711 står räkningen i matematikläge, i stället för texten ”Q(0) = 1 ger”.
- Ledtråden i 2.480 sa ”extrapolera”. Nu står det ”långt utanför”.
- I uppgiftstexterna i 2.478 och 2.480 står ”cirka” och ”nästan” i stället för ”ungefär”.

Svaren är kontrollräknade och oförändrade, till exempel \(E(40)\approx2730\) i 2.454 och skärningen \(t\approx19{,}9\) i 2.480.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `regressionsanalys_olika_modeller` 2.769–2.907 och 2.1934–2.1965, se nedan.

## `regressionsanalys_olika_modeller`, fjärde delen: 2.769–2.907

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-regression-modeller-d-2026-12-22.py`).

Ändringar:
- Facit har numrerade steg. Rubriken säger vad som avgör modellvalet, till exempel ”Kvoten är nästan densamma: cirka \(1{,}6\)” eller ”\(R^2\) nära \(1\)”.
- 2.769 bad om kvadratisk regression ”på räknaren” (QuadReg). Nu görs regressionen i GeoGebra med `RegPoly` och lista med punkter, och uppgiften har `geogebra: true`.
- 2.774 och 2.775 visar vägen till Tvåvariabels regressionsanalys.
- I 2.777 är ”Det kallas att extrapolera” och ”Extrapolation …” borta (beslut 2026-10-22).
- GeoGebraguiden med bilder i 2.773 är riktat rättad: värdena står på var sin rad, och rubriken heter ”\(k\) och \(m\) med en decimal”.

Regressionerna är kontrollräknade och svaren oförändrade:
- 2.769: \(-9{,}37x^2+4633x-443\,200\), toppen vid 247 kPa
- 2.773: \(3{,}97x+52{,}01\)
- 2.774 och 2.775: \(3{,}00\cdot1{,}40^x\) och \(y(8)\approx44{,}6\)

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och utdata från `ma2-geogebra-regression` är densamma som före ändringen.

Nästa: `regressionsanalys_olika_modeller` 2.1934–2.1965, se nedan.

## `regressionsanalys_olika_modeller`, femte delen: 2.1934–2.1965, och 2.769 b

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-regression-modeller-e-2026-12-22.py`).

Påfyllnaden hade redan stegfacit och rättas riktat:
- aligned, ⇒ och quad är delade till en räkning per rad
- i 2.1954 och 2.1961 står modellen och \(R^2\) på var sin rad
- rubrikerna ”Kontroll”, ”Tolkning” och ”Rimlighet” säger nu vad som prövas
- ledtrådarna har matematiken i matematikläge

2.1965 är omskriven. Symmetrilinjen kom förut från \(x=-\frac{b}{2a}\), som kursen inte använder. Nu kommer den från normalformen \(x^2-4{,}4x-7{,}2=0\) som \(-\frac{p}{2}\), och landningen löses med pq-formeln.

I förra omgången fick 2.769 b av misstag \(-\frac{b}{2a}\). Den är rättad i D-skriptet, som har byggts om från banken före D-leveransen. 2.769 b använder nu `Extrempunkt` i GeoGebra och kontrollerar med \(-\frac{p}{2}\) efter utbrytning.

Alla svar är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och utdata från `ma2-geogebra-regression` och `matematik-kommunikation` är densamma som före ändringen.

Området är klart: alla 87 uppgifter har stegfacit utan aligned, ⇒, ⇔ och ”extrapolera”. Ett områdestest kontrollerar det.

Nästa: kapitel 3, Geometri, se nedan.

## `geometriska_begrepp_definitioner`, första delen: 3.01–3.224

Kapitel 1 och 2 är klara. Kapitel 3, Geometri, börjar här, i strukturens ordning. Området har 81 uppgifter, och 61 av dem behöver arbete. Den här delen omfattar 24 uppgifter (`tools/bygg-fas5-ma2-geometriska-begrepp-a-2026-12-22.py`).

Vad som var fel:
- Facit var en eller två meningar utan rubriker, eller en rubrik som bara upprepade regeln.
- Ingen definitionsuppgift hade en figur.
- Flera ledtrådar gav svaret direkt (3.31, 3.93, 3.94, 3.210, 3.211, 3.214, 3.219), och 3.220–3.224 hade mallen ”Identifiera först vilken vinkelregel som gäller.”

Vad som ändrades:
- 16 uppgifter har en egen SVG-figur i facit som visar begreppet. Figurerna visar diagonal, bisektris, höjd, transversal, alternatvinklar, likbelägna vinklar, sidovinklar, vertikalvinklar, korda, radie och diameter, randvinkel och medelpunktsvinkel, sträcka och stråle, och likbent triangel. Rubriken använder figurens beteckningar, till exempel ”Alternatvinkeln \(v\) ligger på andra sidan transversalen”.
- Figurerna står bara i facit, eftersom uppgifterna prövar om eleven känner begreppen.
- I 3.189 och 3.190 förklarar huvudfacit begreppen. Delkorten, som frågar efter namnet, har egna facit och ledtrådar.

Svaren är oförändrade.

Kontroller:
- KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.
- `granska-svg` med Chromium ger 0 ERROR i Ma2. En etikett som låg utanför bilden i 3.224 är flyttad.
- Varningen ANGLE_ARC_DIRECTION_MISMATCH på bisektrisfigurerna är en heuristik. Bågarna slutar på den streckade bisektrisen, och figuren är rätt.

Nästa: `geometriska_begrepp_definitioner` 3.291–3.505 och 6.07, se nedan.

## `geometriska_begrepp_definitioner`, andra delen: 3.291–3.2081 och 6.07

Den här delen omfattar 25 uppgifter (`tools/bygg-fas5-ma2-geometriska-begrepp-b-2026-12-22.py`). Figurhjälpen ligger nu i `tools/fas5_geo_hjalp.py`. A-skriptet använder den också och ger samma bank som förut, vilket är kontrollerat med `cmp`.

Vad som var fel:
- Rubrikerna var allmänna: ”Definition”, ”Lös”, ”Kontroll”, ”Slutsats” och ”Känn igen höjden”.
- 3.494–3.505 var löptext utan rubriker, och 3.494 hade lösa stycken som ”Kl.”.
- Det fanns ⇔-kedjor (3.495), ⇒ (3.2074–3.2080) och `\qquad` (3.2079).
- Ledtrådarna i 3.321 och 3.351 upprepade frågan.

Vad som ändrades:
- Rubrikerna visar regeln med uppgiftens vinklar, till exempel ”Vertikalvinklar är lika stora: \(4x-35=2x+15\)” eller ”Minutvisaren: \(6^\circ\) per minut”.
- Nya figurer i facit:
  - medianen
  - parallellogram och parallelltrapets med pilar för de parallella sidorna
  - höjden
  - urtavlan kl. 3.40
  - komplementvinklar
  - en regelbunden sexhörning med vinkeln \(120^\circ\)
  - en femhörning delad i tre trianglar
  - triangeln med bisektrisen i 3.505
- 3.496 löses med pq-formeln, med p = 3 och q = −180.

Svaren är kontrollräknade och oförändrade.

Kontroller:
- KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.
- `granska-svg` ger 0 ERROR. I 3.327 ger komplementvinkeln två heuristiska varningar, och figuren är rätt.

Nästa: `geometriska_begrepp_definitioner` 3.2191–3.2209, se nedan.

## `geometriska_begrepp_definitioner`, tredje delen: 3.2191–3.2209

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-geometriska-begrepp-c-2026-12-22.py`). Påfyllnaden hade redan stegfacit och rättas riktat.

Ändringar:
- aligned och quad är delade till en räkning per rad. De breda raderna i 3.2205 och 3.2208 är delade på två rader.
- ”Kontroll” heter nu ”Pröva …” och säger vad som prövas. Rubriken upprepar inte raden under.
- Rubriker som blandade ihop regeln \(u+v=180^\circ\) med uppgiftens vinkel \(v\) visar nu uppgiftens ekvation, till exempel ”Vinkelsumman: \(v+v+2v=180^\circ\)”.
- Ledtrådarna har variablerna i matematikläge.

Figurerna och svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart. Alla 81 uppgifter har stegfacit utan aligned, ⇒ och ⇔, och ett områdestest kontrollerar det.

Nästa: `sats_bevis`, se nedan.

## `sats_bevis`, första delen: 3.11–3.207

Området har 79 uppgifter, och 78 av dem behöver arbete. Den här delen omfattar 20 uppgifter (`tools/bygg-fas5-ma2-sats-bevis-a-2026-12-22.py`).

I det här området är ⇒ och ⇔ själva ämnet. Där står de kvar, i rubriker som ”Pröva \(A\Rightarrow B\)”, men de används inte som räknepilar.

Vad som var fel:
- Facit saknade rubriker.
- 3.11, 3.21 och 3.207 började med samma mallmening: ”Kontrollera riktningen i påståendet …”.
- 3.11 svarade ”Påståendet är inte en ekvivalens”, fast frågan gällde om det omvända påståendet är sant. Nu är svaret ”Nej. En romb behöver inte ha räta vinklar …”.
- Ledtråden i 3.107 var svaret, och flera ledtrådar hade x²=16 och liknande som vanlig text.
- 3.105 hade en bred `\qquad`-visning i uppgiftstexten. Den är nu löptext.

Vad som ändrades:
- Varje facit prövar riktningarna var för sig och ger motexemplet i rubriken, till exempel ”Motexempel: \(x=-4\)” eller ”Motexempel: \(n=40\)”.
- Nya motexempelfigurer: en romb med \(60^\circ\) och \(120^\circ\) (3.11), en likbent triangel som inte är liksidig (3.71) och en likbent parallelltrapets med lika långa diagonaler (3.136).

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar för de nya figurerna.

Nästa: `sats_bevis` 3.225–3.329, se nedan.

## `sats_bevis`, andra delen: 3.225–3.239

Den här delen omfattar 15 uppgifter med bevis med vinklar (`tools/bygg-fas5-ma2-sats-bevis-b-2026-12-22.py`).

- Rubrikerna säger vilken sats som används och skriver ut sambandet, till exempel ”Vinkelsumman i en triangel: \(A+B+C=180^\circ\)”, ”Sidovinklar: \(u+z=180^\circ\)” och ”Likbelägna vinklar: \(\angle B=\angle ADE=70^\circ\)”.
- Kedjor med ⇒ och \quad står nu en räkning per rad.
- 3.238 och 3.239 har samma tydliga bevismönster: två summor som båda är \(180^\circ\), sätt dem lika och ta bort \(z\).
- 3.237 använder vinkeln \(y\) från figuren.
- Ledtrådarna i 3.227 och 3.233 nämner alternatvinklar och likbelägna vinklar utan att ge svaret.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `sats_bevis` 3.248–3.356, se nedan.

## `sats_bevis`, tredje delen: 3.248–3.356

Den här delen omfattar 18 uppgifter (`tools/bygg-fas5-ma2-sats-bevis-c-2026-12-22.py`).

- Varje facit har riktningen eller motexemplet i rubriken, till exempel ”Pröva Lovas \(Q\Rightarrow P\): motexempel \(x=3\)” och ”Motexempel: \(n=3\)”.
- 3.281 löses genom att bryta ut \(x\) i stället för med en ⇔-kedja.
- 3.356 jämför tydligt \(x^3=8\) med \(x^2=4\).
- 3.249 och 3.328 har konkreta motexempel med mått.
- Ledtrådarna har matematik i matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `sats_bevis` 3.426–3.506, se nedan.

## `sats_bevis`, fjärde delen: 3.426–3.506

Den här delen omfattar 13 uppgifter med bevis och motexempel (`tools/bygg-fas5-ma2-sats-bevis-d-2026-12-22.py`).

- Stegfacit med satsen i rubriken, till exempel ”Yttervinkelsatsen: yttervinkeln \(=\angle A+\angle B\)” och ”Steg 1: alternatvinklar vid \(l\parallel AB\) ger \(\angle1=\angle A\)”.
- Kedjorna med \Longrightarrow och \quad står nu en räkning per rad.
- 3.433 använder summan \(S\) i stället för långa rader med \text.
- 3.429 pekar ut antagandet och slutsatsen hos Iris i stället för ”eleven”.
- Delkorten i 3.427, 3.432, 3.434 och 3.506 har egna delfacit.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. `felrapporter-2026-10-23-1345` faller på Fy2-banken, som inte är ändrad.

Nästa: `sats_bevis` 3.2122–3.2168, se nedan.

## `sats_bevis`, femte delen: 3.2122–3.2168

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-sats-bevis-e-2026-12-22.py`). Påfyllnaden hade redan stegfacit, men rubrikerna saknade matematik, till exempel ”Ett motexempel”, ”Slutsats”, ”Beviset” och ”Q ⇒ P” i vanlig text.

- Rubrikerna har uppgiftens matematik, till exempel ”Motexempel: \(2\) är ett jämnt primtal” och ”Pröva Omars \(P\Rightarrow Q\): motexempel \(x=0\)”.
- Varje räkning står på en egen rad.
- 3.2168 löses genom att bryta ut \(x\).
- I 3.2130 står det felaktiga ”beviset” för \(2=1\) med ett steg per rad i stället för som en lång ⇒-kedja.
- Alternativen i 3.2123 och 3.2125 har inte längre ”alltså”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart. Alla 79 uppgifter har stegfacit med matematik i någon rubrik och utan aligned, quad och \Longrightarrow, och ett områdestest kontrollerar det.

Nästa: `yttervinkelsatsen`, se nedan.

## `yttervinkelsatsen`, första delen: 3.02–3.173

Området har 67 uppgifter som behöver arbete. Den här delen omfattar 12 (`tools/bygg-fas5-ma2-yttervinkelsatsen-a-2026-12-22.py`).

- Satsen står i rubriken: ”Yttervinkelsatsen: yttervinkeln vid \(C\) är \(\angle A+\angle B\)”. Under den följer uppgiftens ekvation och en räkning per rad, utan ⇒-kedjor.
- 3.02 räknar nu ut yttervinkeln \(3\cdot23^\circ=69^\circ\), som frågan gällde. Förut slutade facit vid \(x=23\).
- Ny figur `fig_yttervinkel` i `tools/fas5_geo_hjalp.py`: triangeln med \(BC\) förlängd, de motstående inre vinklarna i blått, yttervinkeln i orange och vid behov den inre vinkeln \(v\) i grått. Den används i facit till de nio uppgifterna utan figur.
- Den tredje vinkeln har rubriken ”Sidovinklar: \(v=180^\circ-72^\circ\)”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar för de nya figurerna.

Nästa: `yttervinkelsatsen` 3.181–3.392, se nedan.

## `yttervinkelsatsen`, andra delen: 3.181–3.355

Den här delen omfattar 17 uppgifter (`tools/bygg-fas5-ma2-yttervinkelsatsen-b-2026-12-22.py`).

- Satsen står i rubriken med uppgiftens vinklar, till exempel ”Yttervinkelsatsen: \(x=\angle D+\angle E\)”.
- gathered, aligned, ⇒ och \qquad är borta, och varje räkning står på en egen rad. ”Kontrollera” heter nu ”Pröva …”.
- 3.182 löses som förut med pq-formeln. Raderna är delade, och roten \(x=-5\) förkastas med \(2\cdot(-5)+10=0\).
- 3.276 visar varför satsen gäller: två summor som båda är \(180^\circ\).
- Sju uppgifter utan figur får `fig_yttervinkel` i facit.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `yttervinkelsatsen` 3.383–3.562, se nedan.

## `yttervinkelsatsen`, tredje delen: 3.383–3.392

Den här delen omfattar 10 uppgifter (`tools/bygg-fas5-ma2-yttervinkelsatsen-c-2026-12-22.py`).

- Satsen står i rubriken med uppgiftens vinklar, och varje räkning står på en egen rad. Prövningen heter ”Pröva …”.
- 3.385–3.392 hade samma långa mallledtråd (”… I vissa uppgifter kan du också behöva …”). Nu har varje uppgift en egen ledtråd som pekar mot nästa tanke utan att ge ekvationen.
- I 3.389 motiveras ”rätvinklig” med \(\angle B=90^\circ\) i rubriken.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `yttervinkelsatsen` 3.490–3.562, se nedan.

## `yttervinkelsatsen`, fjärde delen: 3.490–3.562

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-yttervinkelsatsen-d-2026-12-22.py`).

- Stegfacit med satsen i rubriken, och 3.491 räknas en rad i taget.
- 3.490 (stjärnan) får en facitfigur. Triangeln \(APQ\) är skuggad, vinkeln vid \(P\) och spetsarna \(B\) och \(D\) är orange och vinkeln vid \(Q\) och spetsarna \(C\) och \(E\) gröna. Då syns vilka trianglar yttervinkelsatsen används i.
- 3.556 och 3.560 får en facitfigur med hjälplinjen från \(A\) genom \(D\) till \(E\). Där delas \(\angle BDC\) i \(u\) och \(w\), och de givna vinklarna \(\angle ABD\) och \(\angle ACD\) är markerade som i uppgiftens figur.
- I 3.562 är yttervinkelsatsen huvudvägen, och vinkelsumman står som prövning.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR. De nya figurerna får samma heuristiska varningar som uppgiftens egna figurer (vinkelbågar i trånga hörn). De är granskade visuellt.

Nästa: `yttervinkelsatsen` 3.2053–3.2165, se nedan.

## `yttervinkelsatsen`, femte delen: 3.2053–3.2165

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-yttervinkelsatsen-e-2026-12-22.py`). Påfyllnaden hade stegfacit, men rubrikerna saknade matematik, till exempel ”Yttervinkelsatsen”, ”Lös”, ”Kontroll” och ”Allmänt”, och det fanns ⇒-kedjor och rader med \quad.

- Satsen står i rubriken med uppgiftens vinklar, och varje räkning står på en egen rad. Prövningen heter ”Pröva …”.
- 3.2060 och 3.2061 får `fig_yttervinkel` i facit.
- 3.2067 använder yttervinkelsatsen två gånger, med triangeln i rubriken.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Området är klart. Alla 67 uppgifter har stegfacit med matematik i rubriken och utan aligned, gathered, quad och ⇒, och ett områdestest kontrollerar det.

Nästa: `randvinkel_medelpunkt`, se nedan.

## `randvinkel_medelpunkt`, första delen: 3.03–3.87

Inventeringen visar att alla 83 uppgifter i området behöver arbete. Många facit är löpande text utan rubriker, och de övriga har rubriker utan matematik. Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-randvinkel-a-2026-12-22.py`).

- Stegfacit där satsen står i rubriken, till exempel ”Randvinkelsatsen: \(\angle AMB=2\cdot\angle ACB\)” och ”Thales sats: \(\angle ACB=90^\circ\)”.
- Uppgifterna med en diameter (3.27, 3.33, 3.56 och 3.78) får en facitfigur med den räta vinkeln vid \(C\) och de vinklar som används.
- 3.41 får en figur där bågarna \(b\) och \(360^\circ-b\) ligger mitt emot de motstående vinklarna \(A\) och \(C\).
- 3.61 visar kordan och vinklarna med figurer, och 3.87 använder figuren med randvinkeln \(u\) och medelpunktsvinkeln \(v\).
- Delkorten i 3.03, 3.42 och 3.78 får egna delfacit och ledtrådar med beteckningarna i matematikläge.
- 3.67 räknas en rad i taget genom de två likbenta trianglarna.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR. Två etikettvarningar i 3.27 är granskade visuellt.

Nästa: `randvinkel_medelpunkt` 3.91–3.208, se nedan.

## `randvinkel_medelpunkt`, andra delen: 3.91–3.208

Den här delen omfattar 11 uppgifter (`tools/bygg-fas5-ma2-randvinkel-b-2026-12-22.py`). Figurfunktionerna `fig_thales` och `fig_kordafyrhorning` är flyttade till `tools/fas5_geo_hjalp.py`, som också har fått `fig_tva_randvinklar`. Första delens skript ger samma resultat som tidigare.

- Begreppsuppgifterna 3.91, 3.92 och 3.95 visar kordan, diametern och bisektrisen med figurer. Facit förklarar också vad de felaktiga alternativen beskriver (radie, tangent och båge).
- 3.113 får en figur med två randvinklar på samma båge, och 3.114 får figuren med bågarna \(b\) och \(360^\circ-b\).
- 3.158 hade en ledtråd om medelpunktsvinkeln, fast uppgiften gäller Thales sats. Den har nu en ny ledtråd och en Thales-figur. 3.180 har också fått Thales-figuren.
- Delkorten i 3.132 och 3.180 får egna delfacit och ledtrådar.
- 3.208 behåller lösningsfiguren med den markerade bågen \(ABC\).

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR. Varningarna gäller bisektrisfiguren, som redan används i andra uppgifter, och den markerade bågen i 3.113.

Nästa: `randvinkel_medelpunkt` 3.293–3.382, se nedan.

## `randvinkel_medelpunkt`, tredje och fjärde delen: 3.293–3.382

De här delarna omfattar 27 uppgifter i två skript (`tools/bygg-fas5-ma2-randvinkel-c-2026-12-22.py` och `-d-`). Påfyllnadsuppgifterna hade stegfacit och egna figurer, men rubrikerna saknade matematik. 3.375–3.377 hade dessutom ⇒-kedjor, \quad och gathered.

- Rubrikerna namnger vinklarna och bågen, till exempel ”\(x=\angle BDC\) och \(\angle BAC\) har benen mot \(B\) och \(C\)” och ”Randvinkelsatsen: \(y=2\cdot\angle ACB\)”.
- Ekvationerna löses en rad i taget, och prövningen heter ”Pröva …”.
- I 3.373, 3.374 och 3.378 finns en vinkel som inte behövs. Facit har en egen rubrik som säger vilken båge den står på.
- 3.307, 3.332 och 3.345 saknade figur och får en facitfigur.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar i de nya figurerna.

Nästa: `randvinkel_medelpunkt` 3.414–3.516, se nedan.

## `randvinkel_medelpunkt`, femte delen: 3.414–3.425

Den här delen omfattar 12 uppgifter på nivå 3–5 (`tools/bygg-fas5-ma2-randvinkel-e-2026-12-22.py`). Facit var löpande text utan rubriker, med ⇒-kedjor, \quad, ”alltså” och kontrollrader.

- Stegfacit med satsen i rubriken: randvinkelsatsen, Thales sats, yttervinkelsatsen och motstående vinklar i en inskriven fyrhörning.
- Delkorten får egna delfacit. En senare del får räkna om en tidigare dels svar (3.418 b och 3.422 b), men en tidigare del avslöjar aldrig en senare.
- 3.419 b (spelaren i \(R\) ser målet under en större vinkel) får en facitfigur. Där är \(AR\) förlängd till \(S\), och vinkeln vid \(S\) är \(28^\circ\) även i figuren, eftersom bågen \(AB\) är \(56^\circ\).
- 3.423 (Thales sats bevisad med radierna) får en facitfigur med basvinklarna \(u\) och \(v\).
- Ledtrådarna har beteckningarna i matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR. Etikettvarningarna i de nya figurerna är granskade visuellt.

Nästa: `randvinkel_medelpunkt` 3.500–3.2163, se nedan.

## `randvinkel_medelpunkt`, sjätte delen: 3.500–3.2163

Den här delen omfattar 21 uppgifter (`tools/bygg-fas5-ma2-randvinkel-f-2026-12-22.py`). I 3.500–3.516 var facit löpande text med ⇔-kedjor och \quad. Påfyllnaden 3.2029–3.2163 hade korta rubriker utan matematik, till exempel ”Randvinkelsatsen”, ”Lös” och ”Kommentar”.

- Satsen står i rubriken med uppgiftens vinklar, och varje räkning står på en egen rad.
- I 3.500 står vinklarna som \((2x+10)^\circ\) i löpande text, som i 3.422. Den gamla uppgiftstexten hade \quad.
- 3.501 och 3.2034 får Thales-figuren med sidorna utsatta. Där kombineras Thales sats med Pythagoras sats.
- 3.2032 får figuren med bågarna \(b\) och \(360^\circ-b\), och 3.2135 (vinkelhaken) får Thales-figuren.
- I 3.516 prövas svaret med motstående vinklar i fyrhörningen \(ABCD\).

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR.

Området är klart. Alla 83 uppgifter har stegfacit med matematik i rubriken och utan aligned, gathered, quad och pilkedjor, och ett områdestest kontrollerar det.

Nästa: `pythagoras`, se nedan.

## `pythagoras`, första delen: 3.04–3.145

Inventeringen visar att 66 av områdets 73 uppgifter behöver arbete. Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-pythagoras-a-2026-12-22.py`).

- Stegfacit där sambandet står i rubriken, till exempel ”Pythagoras sats: \(c^2=9^2+12^2\)”, ”Kvadreringsregeln: \((a+b)^2=a^2+b^2+2ab\)” och pq-formeln. Varje räkning står på en egen rad.
- Två nya figurfunktioner i `tools/fas5_geo_hjalp.py`: `fig_rattri` (rätvinklig triangel med den sökta sidan i orange) och `fig_rekt_diag` (rektangel med diagonal). Nio uppgifter som saknade figur i facit har fått en.
- Romben i 3.76 och koordinatfiguren i 3.90 (mittpunkten på hypotenusan) ritas i skriptet.
- 3.141 och 3.143 behåller pq-formeln, med stegen ”Pq-formeln” och ”Sätt in p och q” enligt `ma2-pq-metod-2026-11-04.test.js`. 3.140 löses med kvadreringsregeln.
- 3.145 får egna delfacit för höjden och arean.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR.

Nästa: `pythagoras` 3.187–3.353, se nedan.

## `pythagoras`, andra delen: 3.187–3.353

Den här delen omfattar 12 uppgifter (`tools/bygg-fas5-ma2-pythagoras-b-2026-12-22.py`).

- Pythagoras sats står i rubriken med uppgiftens tal. Rubriken ”Dra roten ur” har fått roten utskriven, till exempel ”Dra roten ur: \(x=\sqrt{5{,}76}\)”.
- 3.193 och 3.243 (kvadratens diagonal) förenklar roten steg för steg.
- Sex uppgifter utan figur får `fig_rattri` eller `fig_rekt_diag` i facit.
- 3.187 behåller pq-formeln med stegen ”Pq-formeln” och ”Sätt in p och q”, utan aligned.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar i de nya figurerna.

Nästa: `pythagoras` 3.455–3.503, se nedan.

## `pythagoras`, tredje delen: 3.455–3.503

Den här delen omfattar 11 uppgifter på nivå 3–5 (`tools/bygg-fas5-ma2-pythagoras-c-2026-12-22.py`).

- De långa ⇒-kedjorna har blivit stegfacit, och varje delkort har fått egna delfacit.
- En senare del räknar själv om det den behöver: höjden i 3.459, \(x\) i 3.460 och \(a=4d\) i 3.462.
- Myran (3.456) och spindeln (3.503) har fått en figur av de utvikta ytorna, med vägen som diagonal.
- Ramen i 3.465 har fått en figur. Svarsraden i 3.465 stämmer nu med det rätta alternativet.
- I 3.463 står ”cirka 2000 år” i stället för ”ungefär 2000 år”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar i de nya figurerna.

Nästa: `pythagoras` 3.624–3.634, se nedan.

## `pythagoras`, sista delen: 3.624–3.634, 3.2000–3.2008 och 3.2148–3.2155

Den här delen omfattar 28 uppgifter, främst på nivå 1–2 (`tools/bygg-fas5-ma2-pythagoras-d-2026-12-22.py` och `-e-`).

- Pythagoras sats och roten står i rubrikerna med uppgiftens tal.
- Omvändningen till Pythagoras sats prövas triangel för triangel (3.633, 3.634 och 3.2008).
- Flervalens svarsrader är samma som det rätta alternativet.
- I horisontuppgiften (3.2154) förenklas \((R+h)^2-R^2=2Rh+h^2\), så att räknaren inte behöver subtrahera två nästan lika stora tal.
- ”ungefär” har ersatts med ”cirka”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR.

`pythagoras` är klart: 73 uppgifter, varav 66 omskrivna.

Nästa: `likformighet`, se nedan.

## `likformighet`, första delen: 3.07–3.161

Inventeringen visar att 64 av områdets 75 uppgifter behöver arbete. Den här delen omfattar 14 uppgifter (`tools/bygg-fas5-ma2-likformighet-a-2026-12-22.py`).

- Proportionen eller skalan står i rubriken, till exempel ”Likformiga trianglar: \(\frac{h}{14}=\frac{1{,}8}{2{,}4}\)” och ”Areaskalan \(=(\text{längdskalan})^2\)”.
- Skugguppgifterna 3.57, 3.86 och 3.160 har fått en figur med föremålet och personen. Personen ritas förstorad men med samma form, så att båda trianglarna syns tydligt.
- 3.161 löses nu med likformigheten mellan de två små trianglarna, \(\frac h4=\frac9h\), i stället för höjdsatsen \(h^2=pq\), som inte ingår i kursen. Ledtråden har skrivits om.
- 3.43 har fått egna delfacit och ledtrådar.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade, och `granska-svg` ger 0 ERROR och inga varningar i figurerna.

Nästa: `likformighet` 3.209–3.412, se nedan.

## `likformighet`, andra delen: 3.209–3.404

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-likformighet-b-2026-12-22.py`).

- Facit 3.398–3.404 bestod bara av ”facit-metod”-stycken, med räkningar i löptext. Nu är de stegfacit där proportionen står i rubriken, till exempel ”Likformiga trianglar: \(\frac{x}{x+8}=\frac{9}{15}\)”, och varje räkning står på en egen rad.
- Varför trianglarna är likformiga står i facit: gemensam vinkel och rät vinkel, eller parallella sidor.
- Senare delar räknar själva om det de behöver: \(DB\) i 3.402 b och arean i 3.404 b.
- 3.398 b räknar omkretsen direkt med längdskalan.
- 3.399 och 3.400 har bara ett delkort. Där har ”a)” tagits bort ur ledtrådarna, och bokstäverna står i matematikläge.

Svaren är oförändrade. Inga figurer har ändrats.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `likformighet` 3.409–3.517, se nedan.

## `likformighet`, tredje delen: 3.409–3.517

Den här delen omfattar 15 uppgifter (`tools/bygg-fas5-ma2-likformighet-c-2026-12-22.py`).

- Löptexten med ”facit-metod” och ⇒-kedjor har blivit stegfacit där proportionen står i rubriken.
- I 3.466–3.470 står det i rubriken vilka sidor som motsvarar varandra, till exempel ”Kortaste sidan \(9\) motsvarar \(6\), och \(x\) motsvarar \(8\)”.
- 3.412 b löste \(y^2-9y+18=0\) genom faktorisering. Nu används pq-formeln.
- 3.411 a löser \(\frac{h}{4{,}5}+\frac h8=1\) genom att multiplicera med 72. Formeln \(h=\frac{ab}{a+b}\) avslöjas därför inte före del b.
- I A4-uppgiften (3.504) har den långa raden delats upp i tre steg.
- ”Ungefär” har ersatts med ”cirka” i 3.512.

Svaren är oförändrade. Inga figurer har ändrats.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `likformighet` 3.636–3.2170 och 6.08, se nedan.

## `likformighet`, sista delen: 3.636–3.647, 6.08, 3.2009–3.2016, 3.2169 och 3.2170

Den här delen omfattar 22 uppgifter, främst på nivå 1 (`tools/bygg-fas5-ma2-likformighet-d-2026-12-22.py`).

- Skalan eller proportionen står i rubriken, till exempel ”Skala \(1:20\): verkligheten är \(20\) gånger så lång”.
- Enhetsbyten har ett eget steg, och kartuppgiften 3.2010 motiverar \(1\text{ km}^2=10^{10}\text{ cm}^2\).
- ⇒ och \quad har tagits bort.
- Svaret i 3.645 är samma som det rätta alternativet.
- 3.2014 svarar 202,5 kr i stället för 202,50 kr, eftersom frågan ber om en decimal.

Svaren är i övrigt oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

`likformighet` är klart: 75 uppgifter, varav 64 omskrivna.

Nästa: `topptriangel_transversal`, se nedan.

## `topptriangel_transversal`, första delen: 3.08–3.186

Inventeringen visar att 69 av områdets 71 uppgifter behöver arbete. Den här delen omfattar 18 uppgifter (`tools/bygg-fas5-ma2-topptriangel-a-2026-12-22.py`).

- Satsen står utskriven i rubriken: ”Topptriangelsatsen: \(\frac{DE}{BC}=\frac{AD}{AB}\)” eller ”Transversalsatsen: \(\frac{AD}{DB}=\frac{AE}{EC}\)”.
- Hela sidan \(AB=AD+DB\) har ett eget steg, och ⇒-kedjorna har delats upp på egna rader.
- Ledtrådarna skrev sträckor utan matematikläge (”AB=AD+DB”). Nu står de i matematikläge.
- 3.99 och 3.176 har fått egna delfacit.
- I uppgiftstexten för 3.36, 3.69 och 3.100 har ”Dessutom är \(DE=8\) cm” blivit ”Sträckan \(DE\) är 8 cm”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `topptriangel_transversal` 3.259–3.513, se nedan.

## `topptriangel_transversal`, andra delen: 3.259–3.513

Den här delen omfattar 22 uppgifter (`tools/bygg-fas5-ma2-topptriangel-b-2026-12-22.py`).

- Facit 3.393–3.408 bestod av ”facit-metod”-stycken med räkningar i löptext. Nu är de stegfacit, och satsen står utskriven i rubriken.
- 3.482–3.498 hade ⇒- och ⇔-kedjor. Varje räkning står nu på en egen rad.
- 3.489 löser \(x^2-4x-20=0\) med pq-formeln i egna steg.
- Senare delar räknar själva om det de behöver: längdskalan i 3.396 b, \(x\) i 3.408 b och lampans höjd i 3.498 b.
- Ledtrådarna har sträckor i matematikläge, och ”a)” har tagits bort på ensamma delkort (3.393–3.397).
- I 3.407 skriver Felix ”…, så \(DE=6\) cm” i stället för ”alltså är”. Figurens beskrivning säger nu ”Felix” i stället för ”En elev”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `topptriangel_transversal` 3.600–3.2175, se nedan.

## `topptriangel_transversal`, sista delen: 3.600–3.2175

Den här delen omfattar 29 uppgifter (`tools/bygg-fas5-ma2-topptriangel-c-2026-12-22.py`). Därmed är området klart: 69 av 71 uppgifter är omskrivna.

- Nivå 1-uppgifterna 3.600–3.611 hade rubriker utan matematik, till exempel ”Halvera BC” och ”Lös ut x”. Nu står delningsförhållandet eller satsen i rubriken.
- ⇒-kedjorna i 3.607, 3.2017–3.2021, 3.2142, 3.2143, 3.2146 och 3.2172 har delats upp, så att varje räkning står på en egen rad.
- 3.2174 och 3.2175 hade aligned-block. 3.2175 har nu pq-formeln i stegen ”Pq-formeln” och ”Sätt in p och q”, och ”Kontroll” heter ”Pröva: …”.
- 3.2146 behåller rubriken ”Hela sidan: \(AB=AD+DB\)” från felrapporten 2026-12-11.
- Ledtrådarna i 3.2017, 3.2019, 3.2021, 3.2022, 3.2141, 3.2143, 3.2146, 3.2174 b och 3.2175 har sträckor och variabler i matematikläge.
- I 3.611 har ”alltså” strukits.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `bevis_likformighet`, se nedan.

## `bevis_likformighet`, första delen: 3.22–3.206

Området har 76 uppgifter, och 74 av dem behöver arbete. Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-bevis-likformighet-a-2026-12-22.py`).

- De flesta bevisen var lösa stycken. Nu är de steglistor där rubriken säger vad som visas, till exempel ”Gemensam vinkel: \(\angle A\)” eller ”Två par lika vinklar: \(\triangle ADE\sim\triangle ABC\)”.
- Nio uppgifter hade samma mallfras som ledtråd (”Utgå från lika vinklar eller proportionella motsvarande sidor …”). Nu har varje uppgift en egen ledtråd.
- 3.109 har fått en figur av parallelltrapetsen med diagonalerna. 3.146 har fått en figur med de två trianglarna.
- 3.149 visar \(h^2=pq\) genom att först motivera \(\angle DCB=\angle A\). Satsen namnges inte, eftersom höjdsatsen inte ingår i kursen.
- 3.152 hade ett gathered-block. Nu står ett led per rad.
- 3.177 b visade ”0{,}4cdot15”. Felet är rättat.
- ”Alltså” och ”Dessutom” har strukits ur svarsraderna.

Svaren är oförändrade i sak.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. granska-svg ger ERROR=0, och de nya figurerna har inga varningar.

Nästa: `bevis_likformighet` 3.253–3.487, se nedan.

## `bevis_likformighet`, andra delen: 3.253–3.410

Den här delen omfattar 13 uppgifter (`tools/bygg-fas5-ma2-bevis-likformighet-b-2026-12-22.py`).

- Nivå 1-uppgifterna 3.253–3.314 har fått steglistor där rubriken visar vinklarna eller kvoterna.
- Svarsraderna i 3.282, 3.286 och 3.314 har samma text som det rätta alternativet.
- 3.406 och 3.410 hade ”facit-metod”-stycken. Nu står ett steg per beräkning, och delkort c i 3.410 räknar själv ut arean av \(CDP\).
- I frågan i 3.286 har ”dessutom” strukits: ”Vad mer behöver du visa om vinklarna?”

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `bevis_likformighet` 3.438–3.487, se nedan.

## `bevis_likformighet`, tredje delen: 3.438–3.487

Den här delen omfattar 16 uppgifter (`tools/bygg-fas5-ma2-bevis-likformighet-c-2026-12-22.py`).

- A-bevisen 3.438–3.446 (bisektrissatsen, parallellogrammen, skuggan, stolparna, medianerna, kvadraten, Novas slutsats och omvändningen till \(h^2=pq\)) var lösa stycken med ”Steg 1”, punktlistor och ⟹-kedjor. Nu är de steglistor, och svarsraden är slutsatsen.
- I 3.438 och 3.443 stod tidigare halva beviset i svarsraden.
- 3.438 behåller bedömningsraden ”Kommunikation (1 A-poäng)”, eftersom analysverktyget läser den.
- I Novas citat i 3.445 står ”Därför är” i stället för ”Alltså är”.
- Delkort b i 3.440 och 3.441 motiverar likformigheten kort på nytt.
- 3.471–3.487 har fått rubriker med vinklarna eller kvoterna, och ⇒-kedjorna har delats upp.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `bevis_likformighet` 3.686–3.2171, se nedan.

## `bevis_likformighet`, sista delen: 3.686–3.2173

Den här delen omfattar 27 uppgifter (`tools/bygg-fas5-ma2-bevis-likformighet-d-2026-12-22.py`). Därmed är området klart: 72 av 76 uppgifter är omskrivna, och 2 var redan bra.

- Nivå 1-uppgifterna 3.686–3.697 var lösa stycken med \quad-rader, och svaret var bara ”Ja.” eller ”Nej.” Nu är de steglistor, och svarsraden har det rätta alternativets text.
- 3.2082–3.2173 hade rubriker utan matematik, till exempel ”Lös”, ”Längdskala” och ”Kommentar”, och ⇒-kedjor. Nu visar rubrikerna vinklarna, kvoterna eller sambandet, och varje räkning står på en egen rad.
- 3.2083 och 3.2084 löser ut höjden och kateten ur likformigheten, utan att namnge någon sats.
- I Noahs citat i 3.2088 och i en alternativkommentar har ”alltså” strukits.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `kordasatsen_biskarningssatsen`, se nedan.

## `kordasatsen_biskarningssatsen`, första delen: 3.09–3.204

Området har 76 uppgifter, och 66 av dem behöver arbete. Den här delen omfattar 22 uppgifter (`tools/bygg-fas5-ma2-korda-a-2026-12-22.py`).

- Pq-lösningarna hade aligned-block och rubrikerna ”Utveckla och samla termer” och ”Beräkna båda rötterna”. Nu står ”Kordasatsen: produkterna av delarna är lika, \(a\cdot b=c\cdot d\)”, normalformen, ”Pq-formeln” och ”Sätt in p och q” i egna steg, och sist ett steg som väljer den positiva roten.
- Tio uppgifter beskrev kordorna bara i ord: 3.30, 3.37, 3.44, 3.111, 3.119, 3.133, 3.168, 3.169, 3.178 och 3.179. De har fått en schematisk figur med två kordor (`fig_kordor` i `tools/fas5_geo_hjalp.py`). I 3.30, 3.111 och 3.169 ligger P exakt mitt på kordan.
- Flera ledtrådar gav hela ekvationen, till exempel ”Kordasatsen ger 4·6=8x” i 3.89. Nu pekar de mot metoden.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. granska-svg ger ERROR=0, och de tio nya figurerna har inga varningar.

Nästa: `kordasatsen_biskarningssatsen` 3.299–3.529, se nedan.

## `kordasatsen_biskarningssatsen`, andra delen: 3.299–3.529

24 uppgifter (`tools/bygg-fas5-ma2-korda-b-2026-12-22.py`).

- Bevisen 3.447 och 3.448 var punktlistor med ⟹. Nu har de ett steg för varje vinkelpar, ett för likformigheten och ett för förhållandet. 3.447 behåller raden om kommunikationspoängen (C-nivå).
- Tallriken 3.449, cirkeln 3.450 och bron 3.453 var löpande text. Nu får diametern genom kordans mittpunkt ett eget steg. 3.453 förklarar den andra roten i ett eget steg.
- Pq-formeln står i egna steg i 3.451, 3.453, 3.510 och 3.527.
- Bisektrissatsen (3.514–3.529) står i rubriken som \(\dfrac{BD}{DC}=\dfrac{AB}{AC}\), och varje räkning står på en egen rad. 3.525 jämför de två kvoterna.
- 3.299 har fått en figur. ”Ungefär” har ersatts med ”Cirka”, och ledtrådarna har bokstäverna i matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel (35 kort) och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. granska-svg ger ERROR=0, och den nya figuren har inga varningar.

Nästa: `kordasatsen_biskarningssatsen` 3.612–3.2121, se nedan.

## `kordasatsen_biskarningssatsen`, sista delen: 3.612–3.2121

20 uppgifter (`tools/bygg-fas5-ma2-korda-c-2026-12-22.py`). Därmed är området klart: 76 uppgifter, varav 66 omskrivna.

- Nivå 1-korten 3.612–3.621 hade facit med ett enda stycke och ⇒. 3.2023–3.2121 hade allmänna rubriker som ”Kordasatsen”, ”Lös” och ”Radien”. Nu står satsen i rubriken med uppgiftens egna beteckningar, och varje räkning står på en egen rad.
- 3.2026 har pq-formeln i egna steg i stället för ett aligned-block.
- Flervalens svarsrad är det rätta alternativets text (3.614, 3.619, 3.2116).
- 3.2026, 3.2120 och 3.2121 har fått figur. `fig_kordor` kan nu markera medelpunkten (`medel`), vilket används i 3.2121. I 3.2026 är cirkeln ofylld och största bredden satt i px, som testet för 3.2000–3.2052 kräver. Det testets antal figurer har höjts från 29 till 30.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade. granska-svg ger ERROR=0, och de tre nya figurerna har inga varningar.

Nästa: `avstandsformeln_mittpunktsformeln`, se nedan.

## `avstandsformeln_mittpunktsformeln`, första delen: 3.05–3.358

Området har 65 uppgifter som behöver arbete. Den här delen omfattar 27 av dem (`tools/bygg-fas5-ma2-avstand-a-2026-12-22.py`).

- Facit var oftast stycken utan rubriker, med \((1+x_B)/2=4\Rightarrow x_B=7\) och \(\Delta x=6,\qquad\Delta y=8\) på samma rad.
- Nu visar en rubrik formeln: ”Avståndsformeln: \(d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)” eller ”Mittpunktsformeln: …”. Förflyttningen i \(x\)- och \(y\)-led står på egna rader, och när mittpunktsformeln används baklänges får varje koordinat ett eget steg.
- 3.201 b räknar \(AB=2\cdot MB\) med de givna \(M\) och \(B\), som `felrapporter-2026-10-14-1325` kräver.
- I 3.06 och 3.183 är de långa kvadreringsraderna delade på \(PA^2\) och \(PB^2\).
- Ledtråden i 3.128 gav siffrorna, och ledtrådarna i 3.174 och 3.183 var allmänna. Alla tre är omskrivna.

Svaren är oförändrade.

Kontroller: KG 0 fel (33 kort) och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `avstandsformeln_mittpunktsformeln` 3.492–3.2040, se nedan.

## `avstandsformeln_mittpunktsformeln`, andra delen: 3.492–3.2040

16 uppgifter (`tools/bygg-fas5-ma2-avstand-b-2026-12-22.py`).

- Formeln står i en rubrik. Varje sida eller koordinat räknas i ett eget steg, och varje räkning står på en egen rad. Raderna med ⇔, \quad och aligned är uppdelade.
- 3.493 har pq-formeln i egna steg. 3.518 svarar i längdenheter i stället för ”l.e.”.
- **Fel i 3.2036:** alternativkommentarerna var kopierade från 3.508. Det rätta alternativet ”Rätvinklig” hade kommentaren ”Ingen kombination uppfyller Pythagoras sats”, och de andra talade om sidorna √40 och √32. Alternativet ”Alla sidor är olika långa” var också sant. Kommentarerna är omskrivna, och det alternativet har ersatts med ”Trubbvinklig”, så att bara ett alternativ är rätt.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `avstandsformeln_mittpunktsformeln` 3.2176–3.2241, se nedan.

## `avstandsformeln_mittpunktsformeln`, sista delen: 3.2176–3.2241

22 uppgifter (`tools/bygg-fas5-ma2-avstand-c-2026-12-22.py`). Därmed är området klart: alla 65 uppgifter som behövde arbete är omskrivna.

- Facit hade redan formeln i rubriken men flera räkningar på samma rad, med aligned, \qquad, \quad och ⇒. `dela_matte` delar varje sådant block i rader, och en rad som börjar med ”=” får vänsterledet från raden ovanför. Varje uppgift är kontrollerad för sig i mobilvyn.
- Sex rader blev för breda när de delades upp: \(PA^2=PB^2\) med båda leden utskrivna. Nu står \(PA^2\) och \(PB^2\) på var sin rad, i 3.2176, 3.2177, 3.2234, 3.2238, 3.2239 och 3.2241.
- Allmänna rubriker (”Kontroll”, ”Utveckla”, ”Två punkter”) har fått uppgiftens innehåll. Text och ledtrådar med koordinater utan matematikläge är rättade.

Svaren och figurerna i facit är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och hela Ma2-sviten är oförändrade.

Nästa: `koordinatgeometri_problemlosning`, se nedan.

## `koordinatgeometri_problemlosning`, första delen: 3.12–3.205

26 uppgifter (`tools/bygg-fas5-ma2-koordgeo-a-2026-12-22.py`).

- Facit var stycken utan rubriker. Nu är det numrerade steg, och avståndsformeln, mittpunktsformeln, Pythagoras sats, triangelns area och cirkelns ekvation står utskrivna i rubrikerna.
- \Rightarrow och \qquad är borta, och varje rad har en räkning.
- 3.12 och 3.53 löses med pq-formeln. I 3.53 visar ett eget steg varför bara en av rötterna ger en punkt ovanför \(A\).
- Bevisen (3.15, 3.28, 3.55) har steg för val av koordinater, beräkning och slutsats.
- Ledtrådar som var allmänna (3.195, 3.205) eller gav basen och höjden (3.112) är omskrivna.
- Kommentarerna till flervalsalternativen i 3.66, 3.135 och 3.203 står i matematikläge, och ”alltså” är borta.
- Figuren i facit till 3.112 står kvar.

Svaren och alternativen är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Tre tester som inte läser Ma2-banken fallerar på main efter ändringar i andra sessioner: `felrapporter-2026-10-23-1345` (Fy2, ordet magnitud), `ma1-dolda-modeller-2026-11-02` och `ma1-verktyg-2026-10-15`. De är inte åtgärdade här.

Nästa: `koordinatgeometri_problemlosning` 3.268–3.2164, se nedan.

## `koordinatgeometri_problemlosning`, andra delen: 3.268–3.2164

37 uppgifter (`tools/bygg-fas5-ma2-koordgeo-b-2026-12-22.py`). Därmed är området klart: alla 63 uppgifter som behövde arbete är omskrivna.

- Allmänna rubriker (”Arean”, ”Lös”, ”Förenkla”, ”Sidornas längder”) har ersatts av rubriker för just uppgiften. Areaformlerna, avståndsformeln, mittpunktsformeln och Pythagoras sats står utskrivna i rubrikerna.
- \qquad, \Rightarrow och gathered är borta. I 3.2044 står de tre trianglarna utanför fyrhörningen på var sin rad.
- Ledtråden i 3.362 sa att basen ligger på \(x\)-axeln, men den ligger på \(y=-1\). Den är rättad.
- Svaren skriver ”areaenheter” och ”cirka” i stället för ”a.e.”, ”ca” och ”ungefär”.
- 3.2042 och 3.2114 har fått koordinatfigurer med de givna punkterna. Figurerna ritas med den nya `koordfig` i `tools/fas5_geo_hjalp.py`: mörkt rutnät som syns på papper och en vit platta bakom punktetiketterna.
- 3.2046 och 3.2043 har ingen figur, eftersom figuren skulle avslöja det som prövas.
- `ma2-geometri-s2` räknar nu 31 figurer bland 3.2000–3.2052.

Svaren och alternativen är oförändrade.

Kontroller: KG 0 fel, inga för breda rader och inga SVG-varningar i de nya figurerna. Validatorn och Ma2-sviten är oförändrade.

Nästa: `geometri_problemlosning`, se nedan.

## `geometri_problemlosning`, första delen: 3.478–3.554

30 uppgifter (`tools/bygg-fas5-ma2-geopl-a-2026-12-22.py`). I området behöver 66 uppgifter arbete.

- Löpande stycken har blivit numrerade steg. Satsen som används står utskriven i rubriken: bisektrissatsen, kordasatsen, areaskalan \(\dfrac{A_1}{A_2}=k^2\), randvinkeln över en diameter, vinkelsumman, Pythagoras sats och areaformlerna.
- aligned och \Rightarrow är borta, och varje rad har en räkning.
- 3.538 tar fram största arean med nollställena \(h=0\) och \(h=8\) och symmetrilinjen mitt emellan, i stället för kvadratkomplettering.
- 3.479 och 3.544 använder likformighet, inte höjdsatsen.
- I 3.544 står felrapportens krav kvar (2026-10-28: ”Bestäm vinkeln vid C”, ”Använd likformighet”, ”Bestäm radien”), nu som rubriker med formler.
- Två äldre tester (`ma2-problemlosning`, `ma2-problemlosning-15-till`) krävde att områdets facit inte hade steglista. Det kravet strider mot FACITMALL och är borttaget, med en kommentar i testerna.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `geometri_problemlosning` 3.650–3.2162, se nedan.

## `geometri_problemlosning`, andra delen: 3.650–3.2162

36 uppgifter (`tools/bygg-fas5-ma2-geopl-b-2026-12-22.py`). Därmed är området klart: alla 66 uppgifter som behövde arbete är omskrivna, och alla tre problemlösningsområden i kapitel 3 är färdiga.

- Rubrikerna har formeln eller satsen utskriven: cirkelns area och omkrets, vinkelsumman i triangel och fyrhörning, randvinkelsatsen, kordasatsen, Pythagoras sats och areaformlerna. Allmänna rubriker som ”Ta skillnaden” och ”Lägg ihop” är borta.
- \Rightarrow, \qquad och gathered är borta, och varje rad har en räkning.
- 3.2101 skriver ”cirka” i stället för ”ungefär” i alternativen. Kommentarerna står i matematikläge.
- 3.2102 behåller raden om att 50 m (en värdesiffra) godtas, enligt felrapporten 2026-11-05.
- Fyra äldre tester krävde att områdets facit var löpande stycken utan steglista: `ma2-facit-rubriker-2026-10-25`, `ma2-kap3-problemlosning-2026-10-26`, `ma2-s5-2026-10-25` och `ma2-s6-2026-10-25`. De kräver nu rubriker, enligt FACITMALL.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: kapitel 4 (statistik) i Ma2c, se nedan.

## Kapitel 4: inventering och `lagesmatt` 4.01–4.206

Uppgifter som behöver arbete per område: lagesmatt 71, kvartiler_percentiler 64, ladagram 74, standardavvikelse 92, normalfordelat_material 75, normalfordelning_digitala_verktyg 72, linjar_regression 63, korrelation_koefficient 55, tabeller_diagram 62. Det mesta har redan numrerade steg. Det som saknas är formler i rubrikerna, och en del rader har \qquad eller \Rightarrow.

Första delen av `lagesmatt` omfattar 35 uppgifter (`tools/bygg-fas5-ma2-lagesmatt-a-2026-12-22.py`):

- Varje rad har en räkning. Två räkningar med \qquad emellan och rader med \Rightarrow är uppdelade.
- En rubrik per uppgift visar sambandet, till exempel \(\text{summa}=\text{antal}\cdot\bar x\), \(\bar x=\dfrac{\text{summa}}{\text{antal}}\) eller \(5\cdot12\).
- GeoGebrastegen har \(\bar x\) och \(s\) i rubrikerna, till exempel ”Läs av medelvärdet \(\bar x\) … på raden Medel”. Bilder och instruktioner är oförändrade.
- ”alltså” är borta. I rubrikerna och i ledtråden i 4.54 står bokstäverna i matematikläge.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `lagesmatt` 4.239–4.2022, se nedan.

## `lagesmatt`, andra delen: 4.239–4.2022

36 uppgifter (`tools/bygg-fas5-ma2-lagesmatt-b-2026-12-22.py`). Därmed är området klart med alla 71 uppgifter.

- Samma arbetssätt som i första delen: en räkning per rad, en rubrik med sambandet och \(\bar x\) och \(s\) i GeoGebrastegen.
- 4.310, 4.317 och 4.2015 använder GeoGebra bara för median eller typvärde. De har inget samband att visa i rubriken.
- I 4.279 står talen i löptext i stället för en formelrad med \quad.
- 4.244 och 6.18 skriver ”cirka” och ”så” i flervalskommentarerna.
- I 4.2018 står \(\bar x\) och medianen på var sin rad, och i 4.375 står kontrollsummorna på var sin rad.
- Breda rader i 4.239 b) och 4.280 är uppdelade.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `kvartiler_percentiler` (64), se nedan.

## `kvartiler_percentiler`, första delen: 4.02–4.363

34 uppgifter (`tools/bygg-fas5-ma2-kvartiler-a-2026-12-22.py`).

- Q1, Q3 och P90 i rubrikerna står som \(Q_1\), \(Q_3\) och \(P_{90}\). Tolkningsuppgifterna har percentilens beteckning i rubriken, till exempel ”Den 80:e percentilen, \(P_{80}\), är en lönegräns”.
- ”Ungefär” är ”cirka” i facit, ledtrådar och flervalsalternativ, och svarsraden följer alternativet. Frågor som ”Ungefär hur många …” står kvar.
- 4.09 skriver ”Kevin” i stället för ”eleven”. 4.113 har olikheterna i matematikläge. 4.29 har rubriken ”Varför svaret är en uppskattning”.
- En räkning per rad, och ”alltså” och ”dessutom” är borta.
- `kor` gör tusentalsmellanslag i tabeller till hårda mellanslag. `ma2-statistik-referenser` godtar nu båda sorterna.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `kvartiler_percentiler` 4.512–4.2165, se nedan.

## `kvartiler_percentiler`, andra delen: 4.512–4.2165

30 uppgifter (`tools/bygg-fas5-ma2-kvartiler-b-2026-12-22.py`). Därmed är området klart med alla 64 uppgifter.

- Samma arbetssätt som i första delen. Rubrikerna har \(Q_1\), \(Q_3\), \(Q_3-Q_1\) och \(P_{90}\), och facit skriver ”cirka”.
- En räkning per rad i 4.2024, 4.2156 och 4.2165. I 4.2156 står uträkningarna i matematikläge.
- Allmänna rubriker som ”Bestäm gränsen” och ”Kontroll” har fått innehåll (4.2157, 4.2165).
- 4.521 (största värdet läses vid morrhårets ände) har inget samband att visa i rubriken.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `ladagram` (74), se nedan.

## `ladagram`, första delen: 4.03–4.278

37 uppgifter (`tools/bygg-fas5-ma2-ladagram-a-2026-12-22.py`), med samma arbetssätt som i `kvartiler_percentiler`.

- Rubrikerna visar vad som läses av eller räknas ut, till exempel ”Lådan går från \(Q_1=10\) till \(Q_3=20\) minuter”, ”Kvartilavståndet \(Q_3-Q_1\) …” och ”Variationsbredden: \(\text{största}-\text{minsta}\)”.
- Facit, ledtrådar och alternativ skriver ”cirka”, och ”alltså” är borta ur två flervalskommentarer (4.52, 4.269).
- I 4.274 står \(Q_1\) och \(Q_3\) i matematikläge, och den breda raden ”16 − 3 = 13 i stället för 13 − 3 = 10” är uppdelad.
- 4.194 och 4.209 läser bara av medianstrecket och har ingen formel i rubriken.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `ladagram` 4.282–4.2147, se nedan.

## `ladagram`, andra delen: 4.282–4.2147

37 uppgifter (`tools/bygg-fas5-ma2-ladagram-b-2026-12-22.py`). Därmed är området klart med alla 74 uppgifter.

- Samma arbetssätt som i första delen. `rader` delar nu också \Rightarrow utan mellanslag (4.360).
- Breda rader i 4.282 (summorna står i tre rader) och 4.296 (den sorterade listan står på två rader) är uppdelade.
- 4.297, 4.2032, 4.2085, 4.2144 och 4.2147 är rena tolkningar eller avläsningar och har ingen formel i rubriken.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `standardavvikelse` (92), se nedan.

## `standardavvikelse`, första delen: 4.04–4.241

35 uppgifter (`tools/bygg-fas5-ma2-standardavvikelse-a-2026-12-22.py`).

- Formeln för standardavvikelsen visas inte (Ma2-beslutet 2026-11-05). Rubrikerna använder i stället \(s\), \(\bar x\) och omvandlingsreglerna \(\bar y=a\bar x+b\) och \(s_y=\lvert a\rvert\cdot s_x\) (4.21, 4.43, 4.56, 4.68, 4.86, 4.93, 4.97, 4.109). I 4.195 står \(\bar x\pm2s\) och i 4.201 \(\frac{x-\bar x}{s}\).
- I 4.97 står \(3\cdot3{,}87298\) i stället för \(3\cdot\sqrt{15}\), som pekade mot formeln.
- I 4.109 står medelvärdet som \(\bar x\) i stället för \(\mu\) och standardavvikelsen som \(s_x\), eftersom det är ett datamaterial.
- Nytt i det allmänna steget: ”Läs av raden s” och ”Läs av raden Medel” får \(s\) och \(\bar x\) i rubriken, `rader` delar vid ”:\quad” och ”, alltså” blir ”, det vill säga”.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `standardavvikelse` 4.283–4.2164, se nedan.

## `standardavvikelse`, andra delen: 4.283–4.392

31 uppgifter (`tools/bygg-fas5-ma2-standardavvikelse-b-2026-12-22.py`).

- GeoGebra-rubrikerna får \(\bar x\) och \(s\) också i formerna ”Läs av medelvärdet och s”, ”läs av Medel och s”, ”Jämför raden s” och ”Jämför raderna σ och s”.
- I 4.372 står omvandlingen som \(\bar y=\frac{\bar x-60}{3}\) och \(s_y=\frac{s_x}{3}\). I 4.374 säger rubriken att \(s\) är densamma.
- Formeln för standardavvikelsen visas inte.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Delkort med `spel: false` (till exempel 4.328 a, b och d) visas inte i Kunskapsgymmet och renderades därför inte. Validatorn och Ma2-sviten är oförändrade.

Nästa: `standardavvikelse` 4.393–4.2164, se nedan.

## `standardavvikelse`, tredje delen: 4.393–4.2164

26 uppgifter (`tools/bygg-fas5-ma2-standardavvikelse-c-2026-12-22.py`). Därmed är området klart med alla 92 uppgifter.

- Begreppsuppgifterna (4.394, 4.395, 4.460, 4.462, 4.464, 4.480, 4.2152–4.2155) har \(s\) och \(\bar x\) i rubriken.
- I 4.2154 står räkningen som matematik: \(15{,}8-14{,}6=1{,}2\) och \(s=\frac{1{,}2}{2}=0{,}6\).
- I 4.2164 står GeoGebras \(s\approx4{,}69\) i stället för \(\sqrt{22}\), som pekade mot formeln.
- Den långa listan i 4.455 står på två rader.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `normalfordelat_material` (75), se nedan.

## `normalfordelat_material`, första delen: 4.06–4.253

38 uppgifter (`tools/bygg-fas5-ma2-normalfordelat-a-2026-12-22.py`).

- Nytt allmänt steg (`kalk`): rubriken där GeoGebras sannolikhetskalkylator ställs in, eller där en jämförelsegräns läses av, får fördelningens \(\mu\) och \(\sigma\) ur steget, till exempel ”Ställ in GeoGebras sannolikhetskalkylator: \(\mu=500\), \(\sigma=12\)”.
- Facit utan rubriker (4.226, 4.248, 4.249, 4.253) har fått rubriker som \(\mu+2\sigma\) och ”Smal kurva ger liten \(\sigma\)”.
- 4.232: \(P(X\ge1)\) i rubriken. 4.250: ”Det blå området ligger under \(\mu-2\sigma\)”.
- 4.248: ”Ca” blir ”Cirka” även i alternativen.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `normalfordelat_material` 4.254–4.2151, se nedan.

## `normalfordelat_material`, andra delen: 4.254–4.2151

37 uppgifter (`tools/bygg-fas5-ma2-normalfordelat-b-2026-12-22.py`). Därmed är området klart med alla 75 uppgifter.

- Kalkylatorrubrikerna har \(\mu\) och \(\sigma\) som i första delen. 4.286 har \(P(X\le197)\) i rubrikerna, 4.2047 har \(P(-1\le X\le3)\) och 4.2050 har \(\frac{x-\mu}{\sigma}\).
- Facit utan rubriker (4.475–4.479) har fått rubriker. 6.10 saknade steglista och har skrivits om med två steg.
- Breda rader i 4.285 och 4.286 är uppdelade.
- 4.475, 4.476 och 4.2048 handlar om att känna igen klockformen och har ingen formel i rubriken.
- Två äldre tester är anpassade: ”cirka” i 4.479 och hårda tusentalsmellanslag i 4.2045.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `normalfordelning_digitala_verktyg` (72), se nedan.

## `normalfordelning_digitala_verktyg`, första delen: 4.13–4.528

36 uppgifter (`tools/bygg-fas5-ma2-normaldigital-a-2026-12-22.py`).

- Kalkylatorrubrikerna har \(\mu\) och \(\sigma\) som i normalfördelat material. 4.87 har \(P(X\le47{,}0)\) och \(P(X\ge53{,}0)\) i rubriken.
- 4.288 och 4.295 saknade rubriker och räknade med z-värden ur standardnormalfördelningen, som inte hör till Ma2. De är omskrivna med GeoGebras sannolikhetskalkylator och en jämförelsefördelning med \(\mu=0\) och \(\sigma=1\). Båda har nu `geogebra: true`, och ledtråden i 4.295 talar inte längre om ”inversen”.
- 4.528 har fått rubriker. Den breda raden i 4.287 är uppdelad.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `normalfordelning_digitala_verktyg` 4.529–4.2324, se nedan.

## `normalfordelning_digitala_verktyg`, andra delen: 4.529–4.2324

36 uppgifter (`tools/bygg-fas5-ma2-normaldigital-b-2026-12-22.py`). Därmed är området klart med alla 72 uppgifter.

- Kalkylatorrubrikerna har \(\mu\) och \(\sigma\). 4.2127 har \(2\cdot P(X\ge1{,}5)\) i rubriken, och 4.529 har fått en rubrik.
- I 4.2322 står andelarna på var sin rad med \(P(40\le X\le50)\) och \(P(50\le X\le60)\). Breda rader i 4.2092 och 4.2228 är uppdelade.
- 4.2220–4.2229 kallar antalet standardavvikelser från medelvärdet för \(z\). Det definieras med GeoGebras jämförelsefördelning och förklaras i facit, så det står kvar. 4.2199 (95 %-regeln) och 4.2201 (symmetri) behöver inget verktyg och har fortfarande `geogebra: false`.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `linjar_regression` (63), se nedan.

## `linjar_regression`, första delen: 4.15–4.182

18 uppgifter (`tools/bygg-fas5-ma2-regression-a-2026-12-22.py`). Många facit var äldre, med steg utan rubriker och flera räkningar på samma rad, så de är omskrivna för hand.

- Rubriken ”Välj Linjär och läs av …” visar nu GeoGebras modell, till exempel \(y=2{,}5x+4{,}7\), och ”x = 6” i en rubrik skrivs som matematik.
- Ordet ”extrapolation” är borttaget ur 4.140 och 4.144, eftersom det inte används i kursen. Där står i stället ”långt utanför mätintervallet”.
- 4.136: delfacit a) visar bara lutningen, så att svaret på b) inte avslöjas.
- 4.145, 4.147 och 4.159 bedömer varje påstående i ett eget steg med en rubrik.
- 4.137 visar ökningen med 1 på tre rader.

Svaren är oförändrade. `ma2-geogebra-regression-2026-11-05` godtar nu också ”utanför mätintervallet” i 4.146 och går igenom.

Kontroller: KG 0 fel och inga för breda rader. Validatorn är oförändrad.

Nästa: `linjar_regression` 4.198–4.2261, se nedan.

## `linjar_regression`, andra delen: 4.198–4.2261

45 uppgifter (`tools/bygg-fas5-ma2-regression-b-2026-12-22.py`). Därmed är området klart med alla 63 uppgifter.

- Mallrubriker som ”Lös”, ”Tolka” och ”Regression” har bytts mot rubriker med modellen eller ekvationen. Rader med ⇒, \qquad och aligned står nu en räkning per rad.
- Facit utan steg har fått steg: 4.290 (regressionslinjen går genom medelpunkten), 4.291, 4.396–4.401 och 6.17. 4.401 visar var \(r\) läses av i GeoGebra.
- I flervalen är svarsraden det rätta alternativets text. I 4.396 heter alternativen ”Diagram A”, ”Diagram B” och ”Diagram C”.
- Uppgiftstexterna i 4.2100, 4.2119, 4.2246 och 4.2253 visar de två modellerna på var sin rad, eftersom de blev för breda i mobilen. Breda facitrader i 4.2112, 4.2119 och 4.2162 b) är uppdelade.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `korrelation_koefficient` (55), se nedan.

## `korrelation_koefficient`, första delen: 4.126–4.190

26 uppgifter (`tools/bygg-fas5-ma2-korrelation-a-2026-12-22.py`). Facit saknade rubriker.

- Varje steg har nu en rubrik om vad \(r\) visar, till exempel ”\(r=-0{,}92\) ligger nära \(-1\)” eller ”Punkterna faller: \(r\) är negativ”. Orsak och samband står i ett eget steg.
- I flervalen börjar svarsraden med det rätta alternativets text. I 4.128 heter det rätta alternativet ”Sambanden är lika starka men har motsatt riktning”, eftersom \(|r|\) är exakt lika i båda.
- 4.168 och 4.179 har fått delat facit a) och b).

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `korrelation_koefficient` 4.221–4.2290, se nedan.

## `korrelation_koefficient`, andra delen: 4.221–4.300 och 4.2052–4.2290

21 uppgifter (`tools/bygg-fas5-ma2-korrelation-b-2026-12-22.py`). Facit med en enda rubrik i ord har fått steg med rubriker om vad \(r\) visar. I flervalen börjar svarsraden med det rätta alternativets text.

- 4.289: summatecknet är borta. Facit prövar först \(a\) i GeoGebra och visar sedan villkoret för en vågrät regressionslinje. Uppgiften får `geogebra: true`.
- 4.292: handkontrollen med formeln för \(r\) är ersatt med GeoGebra, som visar 0.1612. Ma2 använder inte formeln.
- 4.300: \(r\) bestäms i GeoGebra i stället för med räknarens LinReg. Ledtrådarna är ändrade, och uppgiften får `geogebra: true`.
- 4.221: det rätta alternativet heter ”Sambanden är lika starka men har motsatt riktning”, eftersom \(|r|\) är lika.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `korrelation_koefficient` 4.376–4.383, se nedan.

## `korrelation_koefficient`, tredje delen: 4.376–4.383

8 uppgifter med 23 delkort (`tools/bygg-fas5-ma2-korrelation-c-2026-12-22.py`). Därmed är området klart med alla 55 uppgifter.

- Facit var löpande text per del. Nu har varje del en steglista med rubriker, till exempel ”Klass A i GeoGebra: läs av \(r\)”, och det värde som GeoGebra visar på raden r. Alla värden är kontrollerade med Python.
- Figurerna i facit är flyttade oförändrade in i rätt steg.
- Delar med flerval i Kunskapsgymmet har en svarsrad som är det rätta alternativets text.
- 4.381 prövar heltal i kalkylbladet i stället för en lista med glidare.
- `ma2-geogebra-regression-2026-11-05` kontrollerar nu 4.383 b) i den nya formen.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `tabeller_diagram` (62), se nedan.

## `tabeller_diagram`, första delen: 4.307–4.2011

29 uppgifter (`tools/bygg-fas5-ma2-tabeller-a-2026-12-22.py`).

- Mallrubriker som ”Läs av i diagrammet”, ”Addera” och ”Andel” säger nu vad som läses av eller räknas, till exempel ”Vecka 37 minus vecka 39: \(50-20\)” och ”Stapeln för banan”.
- Rena avläsningar utan räkning har rubriker i ord: 4.307, 4.308, 4.309, 4.500, 4.502, 4.503, 4.505, 4.510 och 4.2007.
- 4.308, 4.312, 4.314, 4.318 och 4.320 saknade steglista och har fått nya facit.
- I 4.320 står ”cirka 79 %” i det rätta alternativet och i `rättSvar`.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `tabeller_diagram` 4.2061–4.2196, se nedan.

## `tabeller_diagram`, andra delen: 4.2061–4.2196

33 uppgifter (`tools/bygg-fas5-ma2-tabeller-b-2026-12-22.py`).

- Rubriker som ”Läs av”, ”Subtrahera”, ”Andel”, ”Skillnad”, ”Jämför” och ”Kontroll” säger nu vad som räknas, till exempel ”Tomma platser: \(248-210\)” och ”Andelen 2024: \(\dfrac{425}{1\,200}\)”.
- Rader med \qquad, ⇒ och aligned är uppdelade så att det blir en räkning per rad.
- 4.2064 och 4.2071 har fått nya facit.
- I flervalen 4.2185, 4.2186 och 4.2190 börjar svarsraden med det rätta alternativets text.

Svaren är oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Kapitel 4 (statistik) i Ma2c är därmed klart i fas 5. Nästa: kapitel 5, de programspecifika områdena för Ma2a och Ma2b (188 uppgifter), se nedan.

## Kapitel 5, `ekonomiprogrammet` (Ma2b), första delen: 5.01–5.20

20 uppgifter (`tools/bygg-fas5-ma2-ekonomi-a-2026-12-22.py`).

- Nästan alla facit hade tomma rubriker (”—”) och en mening per steg. De har fått steglistor med rubriker som säger vad som görs, formeln utskriven och en räkning per rad.
- Uppgifter med a), b) och c) har delade facit.
- Mallledtrådarna ”Identifiera startvärde och förändringsfaktor …” och ”Skilj på riktning, styrka och orsak …” är ersatta med ledtrådar för varje uppgift.
- Svaren är kontrollräknade: regressionerna och r i 5.07 och 5.15, normalfördelningen i 5.03, 5.12 och 5.17 och skärningarna.
- Svarsraderna ligger nu inom toleransen: 156 600 kr i 5.08 och 13 order i 5.17 c.
- `facit-enhet-2026-11-06.test.js` godtar hårt mellanslag i ”119 000 kr”.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `ekonomiprogrammet` 5.21–5.177, se nedan.

## `ekonomiprogrammet`, andra delen: 5.21–5.177 (området klart)

23 uppgifter (`tools/bygg-fas5-ma2-ekonomi-b-2026-12-22.py`).

- Facit med tomma rubriker har fått steglistor.
- Maximipunkter bestäms med nollställenas symmetri, och olikheterna i 5.22 och 5.63 löses med pq-formeln.
- I 5.62 bestäms a med att maximipunkten ligger mitt emellan nollställena p = 40 och p = a/20. Den gamla jämförelsen V(69) = V(71) är borttagen.
- Skärningar mellan linjära och exponentiella modeller (5.23, 5.26) löses grafiskt i GeoGebra.
- 5.23 och 5.26 har två delkort men tre delar på papper, och 5.62 har fyra delkort men tre delar. De har fått eget huvudfacit.
- Uppgiftstexterna i 5.23, 5.26 och 5.61 har inte längre \qquad.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `samhallsvetenskapsprogrammet` (42 kvar att granska), se nedan.

## `samhallsvetenskapsprogrammet` (Ma2b), första delen: 5.103–5.128

24 uppgifter (`tools/bygg-fas5-ma2-samhalle-a-2026-12-22.py`).

- Facit med tomma rubriker har fått steglistor.
- Ekvationssystemen löses med additionsmetoden och rubriker som visar villkoren.
- Olikheten i 5.117 löses med pq-formeln, och regressionerna i 5.108 och 5.111 görs i GeoGebra.
- Ledtråden i 5.105 hade ordet ”extrapolation” och den i 5.126 formeln −b/(2a). Båda är bytta.
- Uppgiftstexten i 5.122 har inte längre \qquad.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `samhallsvetenskapsprogrammet` 5.129–5.188, se nedan.

## `samhallsvetenskapsprogrammet`, andra delen: 5.129–5.188 (området klart)

18 uppgifter (`tools/bygg-fas5-ma2-samhalle-b-2026-12-22.py`).

- Facit med tomma rubriker har fått steglistor.
- Skärningarna i 5.131 löses grafiskt i GeoGebra.
- 5.174 löses med logaritmer och kontrolleras grafiskt.
- 5.183–5.188 hade rubriker utan formel. Nu visar en rubrik i varje uppgift räkningen.
- Ledtråden i 5.136 talar om Sofia, inte om ”eleven”.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `vard_omsorgsprogrammet`, se nedan.

## `vard_omsorgsprogrammet`, första delen: 5.31–5.52

21 uppgifter (`tools/bygg-fas5-ma2-vard-a-2026-12-22.py`). Området har 42 uppgifter.

- Facit med tomma rubriker har fått steglistor med formel i rubriken.
- Exponentialekvationerna i 5.35, 5.39 och 5.42 löses grafiskt i GeoGebra som skärning med en vågrät linje.
- I 5.50 hittas symmetrilinjen mitt mellan nollställena 2 och 13.
- I 5.31 och 5.43 hade alla tre delkorten samma ledtråd. Nu har varje delkort en egen ledtråd.
- 5.31 och 5.43 har tre delkort men två delar på papper och har därför fått ett eget huvudfacit.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `vard_omsorgsprogrammet` 5.53–5.180, se nedan.

## `vard_omsorgsprogrammet`, andra delen: 5.53–5.180 (området klart)

21 uppgifter (`tools/bygg-fas5-ma2-vard-b-2026-12-22.py`).

- 5.56 löses med pq-formeln, och maxvärdet hittas med symmetrilinjen.
- 5.54, 5.59 och 5.175 b löses grafiskt i GeoGebra.
- 5.56, 5.57 och 5.60 har eget huvudfacit, och varje delkort har en egen ledtråd.
- 5.160 har alternativet ”Cirka 90 % …” i stället för ”Ungefär 90 % …”.
- 5.179 räknas dos för dos. Ett avrundningsfel i mellanledet är rättat till 221,7 mg.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `vvs_fastighetsprogrammet`, se nedan.

## `vvs_fastighetsprogrammet`, första delen: 5.69–5.89

21 uppgifter (`tools/bygg-fas5-ma2-vvs-a-2026-12-22.py`). Området har 42 uppgifter.

- Uppgifter med flera svarsfält men utan a)/b) i texten har fått ett sammanhängande facit.
- Exponentialekvationerna löses grafiskt i GeoGebra.
- 5.82 löses med pq-formeln.
- 5.79 kvadratkompletteras.
- `\qquad` i uppgiftstexten till 5.76, 5.78 och 5.83 är ersatt med två formelrader.
- Ordet ”extrapolationer” är borttaget ur 5.83, både i facit och i ledtråden.

Svaren är kontrollräknade och oförändrade.

Här står `id` inte först i uppgiftsobjekten. `span` i `fas5_hjalp.py` letar nu bakåt tills objektet med rätt id hittas.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Nästa: `vvs_fastighetsprogrammet` 5.90–5.182, se nedan.

## `vvs_fastighetsprogrammet`, andra delen: 5.90–5.182 (området klart)

21 uppgifter (`tools/bygg-fas5-ma2-vvs-b-2026-12-22.py`).

- Andragradsekvationerna i 5.91, 5.101 och 5.164 löses med pq-formeln.
- Maxvärden hittas med symmetrilinjen.
- Exponentialekvationerna i 5.95 och 5.182 löses grafiskt i GeoGebra.
- 5.181:
  - Regressionen görs med RegLin i GeoGebra.
  - Handkontrollen med summor är borttagen, eftersom summaformeln inte hör till Ma2.
  - Ordet extrapolation är borttaget.
- 5.162 saknade lösning och har fått en.
- I 5.95 är det interna ”På nivå 2a …” borttaget.

Svaren är kontrollräknade och oförändrade.

Kontroller: KG 0 fel och inga för breda rader. Validatorn och Ma2-sviten är oförändrade.

Därmed har alla programområden i kapitel 5 gått igenom fas 5.

Nästa: kontrollera kvarvarande Ma2-områden med tomma rubriker, se nedan.

## Hela Ma2: kontroll och sista städning (fas 4 och 5)

Hela `uppgifterma2.js` är genomsökt. Alla facit har rubriker, och inga facit har tomma rubriker (”—”). `\Rightarrow` finns
bara kvar i `sats_bevis`, där implikationspilen är det som tränas.

Städningen (`tools/bygg-fas5-ma2-stadning-2026-12-22.py`) ändrar 28 uppgifter:

- ”Alltså” i 26 facit är ersatt, valt för hand efter sammanhanget: ”det vill säga”, ”så”, ”därför” eller ingenting.
- Felvalen i 5.185 och 5.188 har fått kommentarer med uträkning. Nu har varje felval i Ma2 en kommentar.
- Ma2 hade 214 korta kommentarer. De är specifika (”Det är en tangent.”) och står kvar.

`felrapporter-2026-12-08-1817.test.js` godtar nu ”det vill säga” i svarsraden till 2.569. Beslutet att facit svarar med
uttrycket gäller fortfarande.

Kontroller:

- KG 0 fel.
- Validatorn har två anmärkningar färre (167 → 165).
- Ma2-sviten är oförändrad.

Nästa: Ma2 är klar i fas 4 och 5. Öppna beslut: dubbletterna 2.38/2.251 och 2.475/2.722 i `rotekvationer`., se nedan.

## Den sista mallserien i Ma2

`tools/bygg-mallserier.js` hittade en mallserie kvar: fyra uppgifter i `potensfunktioner` med samma text, ”går genom
punkterna … Bestäm a och n”. Talen och svaren behålls, men uppgifterna visas nu på olika sätt
(`tools/bygg-fas5-ma2-potens-varianter-2026-12-22.py`):

- 2.1729 (nivå 2) behåller texten med två punkter.
- 2.1182 ger värdena i en tabell.
- 2.1732 visar grafen med två utsatta punkter, med rutnät i #A29EA8.
- 2.1738 ger värdena med funktionsbeteckning: f(4) = 10 och f(9) = 15.

Facit och ledtrådar följer med i den nya representationen.

Ma2 har nu 0 mallserier. Validatorn har 163 anmärkningar (tidigare 165). Kortserierna (46) är avsiktlig mängdträning enligt fas 1.

Kontroller: KG 0 fel och inga för breda rader. Ma2-sviten är oförändrad.

Nästa: egna ledtrådar (fas 4), se nedan.

## Fas 4: egna ledtrådar, runda 1 (korrelation och regression)

Efter fas 5 användes 32 ledtrådar på fler än två uppgifter i Ma2, sammanlagt 135 uppgifter. Ett exempel är ”Tecknet på r ger
riktningen …”, som stod på 14 uppgifter. Regeln är att ledtråden ska vara specifik för uppgiften. Skriptet
`tools/bygg-fas4-ma2-ledtradar-2026-12-22.py` har en rad per uppgift med en handskriven ledtråd. Det kontrollerar att den
gamla ledtråden finns kvar innan den byts, och att bara ledtrådar ändras.

Runda 1 gäller `korrelation_koefficient` och `linjar_regression` samt 2.903 och 2.1943: 42 ledtrådar. Delkorten i 4.131,
4.136 och 4.138 ärvde huvudledtråden och har fått egna ledtrådar, en per del. Ledtrådarna pekar på nästa tanke, till
exempel tecknet, hur tätt punkterna ligger eller var r står i GeoGebra, utan att ge svaret.

Kontroller: KG 0 fel, Ma2-sviten oförändrad, validatorn 163.

Nästa: egna ledtrådar i normalfördelningen och geometrin, se nedan.

## Fas 4: egna ledtrådar, runda 2 (normalfördelning)

Runda 2 omfattar 47 uppgifter i `normalfordelat_material`, `normalfordelning_digitala_verktyg` och programområdena, bland annat
areauppgifterna och mittpunkterna i vård och omsorg. Den gamla ledtråden ”Markera först gränserna som antal standardavvikelser …”
stod på sju uppgifter. Nu nämner varje ledtråd uppgiftens egna gränser och vilken area som söks (vänster, höger eller
intervall), men inte svaret. 19 delkort i nio uppgifter ärvde huvudledtråden och har fått en egen ledtråd per del.

Kontroller: KG 0 fel, Ma2-sviten oförändrad, validatorn 163.

Nästa: egna ledtrådar i geometrin och ekvationssystemen, se nedan.

## Fas 4: egna ledtrådar, runda 3 (geometri, ekvationssystem, koordinater)

Runda 3 omfattar 44 uppgifter med delade ledtrådar: additionsmetoden, speciella ekvationssystem och tillämpningar, yttervinkelsatsen,
avstånds- och mittpunktsformeln, randvinkelsatsen, kordasatsen, topptriangelsatsen, diagram och räta linjer genom två punkter.
Ledtrådarna nämner uppgiftens egna tal och vad nästa steg är. Där modellen är det som tränas, till exempel i 3.02, 3.133, 3.155 och
3.172, ger de inte den färdiga ekvationen.

Nu delas ingen ledtråd i Ma2 av fler än två uppgifter. Ett test kontrollerar det. 52 par av uppgifter delar fortfarande
ledtråd.

Kontroller: KG 0 fel, Ma2-sviten oförändrad, validatorn 163.

Nästa: paren med samma ledtråd, se nedan.

## Fas 4: egna ledtrådar, runda 4 (par)

I 51 par delade två uppgifter samma ledtråd. Den ena uppgiften i varje par har fått en egen ledtråd, och 3.129 har också fått en
ny, eftersom ”Använd Pythagoras sats.” var för tunn. Det blir 52 ledtrådar. Nu har varje uppgift i Ma2 en egen ledtråd. Det enda
undantaget är 2.38/2.251, som är samma uppgift och väntar på användarens beslut. Ett test kontrollerar detta.

Sammanlagt i fas 4 (runda 1–4): 185 nya ledtrådar och 45 delkort med egen ledtråd.

Kontroller: KG 0 fel, Ma2-sviten oförändrad, validatorn 163.

Nästa: Ma2 är klar i fas 4 och 5. Öppna beslut: dubbletterna 2.38/2.251 och 2.475/2.722 i `rotekvationer`.
