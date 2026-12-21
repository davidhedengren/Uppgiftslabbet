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

Nästa: `linjara_representationer` (84 uppgifter), andra området i kortet Räta linjen.
