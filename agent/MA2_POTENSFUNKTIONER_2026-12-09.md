# Ma2 potensfunktioner: påfyllnad och språkgranskning 2026-12-09

Det här är omgång 14 i den löpande Ma2-påfyllnaden (se `agent/MA2_ADDITIONSMETODEN_2026-12-09.md`). Området
`potensfunktioner` (bara Ma2a) var det tunnaste i Ma2. Det hade 37 kort och inga kort på nivå 4. Omgången lägger till
32 nya kort, 2.1710–2.1741, med `tillagd` ”ma2 potensfunktioner 2026-12-09”. Nu har området 69 kort. Räknat på
uppgift och delkort fördelar de sig så här på nivå 1–5: 21/21/19/3/5.

## Filer och format

- **Byggskript:** `tools/bygg-ma2-potensfunktioner-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`. Exakta svar
  skrivs som det givna talet, till exempel 72,8 i stället för 72,799…. Svar som kräver räknare sparas med full precision
  och rättas med appens avrundningsregel.
- **Test:** `tools/ma2-potensfunktioner-2026-12-09.test.js` finns i båda repona. Kunskapsgymmets test kontrollerar med
  appens egna funktioner att följande rättas rätt:
  - bråk som 5/2, 3/4, 1/8 och 16/9,
  - svar med och utan enheterna m, %, kg, g och liter,
  - avrundade svar med räknare,
  - de ordnade paren \((a,\,n)\), också när talen står i fel ordning.
- **Svarsformat:**
  - 24 talsvar,
  - fem par: \((a,\,n)\) fyra gånger och massa och färg för en staty,
  - tre flerval.
- Nio kort har miniräknare. Inga kort har `kgInstruktion`.

## Korten per nivå

| Nivå | Tolka och använda potensfunktioner (22) | Skalning med potensfunktioner (10) |
|---|---|---|
| 1 | \(f(2)\) för \(4x^3\), \(0{,}2x^2\), \(10x^{-1}\), \(3x^{0{,}5}\), \(64x^{-2}\), vilken funktion som inte är en potensfunktion (flerval), \(2x^4=162\), \(a\) ur en graf, punkt på grafen (flerval), fritt fall | kvadratens sida gånger 5, \(2x^4\) när \(x\) fördubblas |
| 2 | \(a\) och \(n\) ur en tabell, \(3x^{0{,}5}=21\), \(1{,}8\cdot4^{2{,}5}\), \(x^3=50\), \(a\) och \(n\) ur \((1,\,4)\) och \((2,\,32)\), egenskaper hos \(5x^{-1}\) (flerval) | kub med halverad kant, pizzor 30 och 40 cm, \(n\) när \(y\) blir en fjärdedel, klot med 20 % större radie |
| 3 | \(a\) och \(n\) ur två punkter, \(2{,}4x^{0{,}6}=12\), skärning mellan \(4x^{0{,}5}\) och \(x^2\) | modellbil i skala 1:10, \(x^{2{,}5}\) när \(x\) ökar med 20 % |
| 4 | \(a\) och \(n=0{,}5\) ur \((4,\,10)\) och \((9,\,15)\), fiskens massa \(m=CL^3\) | pendelns längd när svängningstiden ökar med 50 % |
| 5 | \(f(32)\) ur \(f(2)\) och \(f(8)\) | staty: massan följer volymen, färgen arean |

Figuren i 2.1716 visar grafen till \(y=0{,}75x^3\) med punkten \((2,\,6)\). Testet kontrollerar att alla texter ligger inom
bilden.

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_potensfunktioner_2026-12-09.py`):
  - I 2.758 skrevs ”ämnesomsättning ungefär \(P=…\)”. Nu står det ”ämnesomsättning \(P=…\)”.
  - I 2.1172 skrevs ”Funktionen ges av”. Nu står det ”För en funktion gäller att”.
- **Ledtrådar** (`tools/sprak/led/ma2_potensfunktioner_2026-12-09.py`): 18 ledtrådar är nya.
  - Ledtrådarna i 2.1171–2.1178, 2.1181, 2.553, 2.573, 2.595 och 2.606 var mycket korta, till exempel ”Sätt in punkten.”
    och ”\(3^4=81\).”.
  - Ledtrådarna i 2.352, 2.277, 2.346, 2.466 och 2.518 skrev variablerna utan LaTeX.
  - 2.352 och 2.606 är samma uppgift, \(f(4)\) för \(3x^2\). Båda står kvar, eftersom inga uppgifter tas bort utan
    godkännande, men de har nu olika ledtrådar.

## Kontroll

- Varje svar räknas om i byggskriptet. Hjälpmodulen hittade inga svar som redan fanns i området.
- Regelkontrollen gav inga fynd.
- Fråga, figur, ledtråd och facit är renderade och lästa för alla 32 kort. Efter genomläsningen ändrades fyra saker:
  - Kommentaren till fel alternativ \((2,\,12)\) i 2.1719 förklarar nu felet \(2^3=2\cdot3\).
  - Kommentaren om rät linje i 2.1730 jämför nu hur mycket \(y\) minskar i två intervall.
  - 2.1729 fick punkterna \((1,\,4)\) och \((2,\,32)\). Den tidigare punkten \((1,\,5)\) fanns redan i 2.347.
  - Skalstrecket \(-1\) i figuren låg på kurvan och togs bort. Figurens beskrivning sade ”markerad”, ett förbjudet ord.
- De Ma2-tester som faller gjorde det redan före omgångarna.
