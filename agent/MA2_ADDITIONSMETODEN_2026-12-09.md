# Ma2 additionsmetoden: påfyllnad och språkgranskning 2026-12-09

Det här är omgång 13 i den löpande Ma2-påfyllnaden (se `agent/MA2_LOGARITMBEGREPPET_2026-12-09.md`). Området
`additionsmetoden` (Ma2a, Ma2b och Ma2c) hade 43 kort, och nästan alla var system att lösa rakt av. Omgången lägger till
32 nya kort, 1.1241–1.1272, med `tillagd` ”ma2 additionsmetoden 2026-12-09”. Området har nu 75 kort.

Nya inslag är:

- välja räknesätt och multiplikator,
- sätta in ett känt värde,
- ekvationer som måste ordnas först,
- linjer i en figur,
- bråkkoefficienter,
- parametrar för ingen lösning och för oändligt många lösningar,
- sammanhang: kafé, hotellrum, blandning av saltlösningar, båt i ström och ett tvåsiffrigt tal.

## Filer och format

- **Byggskript:** `tools/bygg-ma2-additionsmetoden-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`. Funktionen
  `los()` kontrollerar med exakta bråk att varje par löser båda ekvationerna och att systemet har en entydig lösning.
- **Test:** `tools/ma2-additionsmetoden-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test sätter in varje svar i sitt system.
  - Kunskapsgymmets test rättar paren i rätt och omvänd ordning. Det rättar också svar med och utan enhet (kr, liter,
    km/h), bråk som 1/2 och 5/2, enstaka tal och lösningsmängden med appens egna funktioner.
- **Svarsformat:**
  - 22 ordnade par. Etiketterna är \(x\) och \(y\), \(a\) och \(b\), eller ord som ”kaffet”, ”enkelrum” och ”båtens fart”.
  - Fem enstaka tal: multiplikatorn, \(y\), \(a\) och det tvåsiffriga talet.
  - En lösningsmängd: \(a=\pm2\).
  - Fyra flerval.
- Ingen uppgift kräver räknare, och inga kort har `kgInstruktion`.

## Korten per nivå

| Nivå | Eliminera med additionsmetoden (23) | Välja multiplikator och parametrar (9) |
|---|---|---|
| 1 | addera direkt (tre system), subtrahera, summan av ekvationerna (flerval), rätt räknesätt (flerval), \(y\) när \(x\) är känt, summa och differens, kaffe och bulle | multiplikator 3 för \(y\), multiplikator \(-3\) för \(x\) |
| 2 | en ekvation multipliceras (tre system), \(x\) och \(y\) som decimaltal, subtrahera efter multiplikation, hotellrum, ordna först, skärningspunkt i figur | steg som eliminerar \(x\) (flerval), \(a\) så att \(y\) försvinner, multiplicera med \(-4\) (flerval) |
| 3 | båda ekvationerna multipliceras, kaffe och kanelbullar, bråkkoefficienter | \(a\) så att systemet saknar lösning, \(a\) och \(b\) ur en given lösning |
| 4 | blandning av saltlösningar, båt i ström | \(a\) och \(b\) för oändligt många lösningar |
| 5 | tvåsiffrigt tal med omvända siffror | alla \(a\) som ger ingen lösning |

Figuren i 1.1261 visar linjerna \(2x+y=1\) och \(x-3y=11\). Eleven bestämmer skärningspunkten algebraiskt, och facit
jämför svaret med figuren. Testet kontrollerar att figurens texter ligger inom bilden.

## Äldre kort i området

- **Ledtrådar** (`tools/sprak/led/ma2_additionsmetoden_2026-12-09.py`): 17 ledtrådar är nya. Bakgrunden:
  - 1.926, 1.929, 1.934 och 1.935 hade bara ”Addera ekvationerna.”.
  - 1.932 hade ”Kontrollera högerledet.”.
  - 1.175 och 1.276 hade ”Lösningen behöver inte vara heltal.”.
  - Övriga ledtrådar var korta eller skrev variablerna utan LaTeX.

  Varje kort har nu en egen ledtråd utan svaret. Ledtråden i 1.923 frågar vilken \(x\)-term som behövs, men avslöjar
  inte multiplikatorn \(-2\).
- **Uppgiftstexter:** Inga förbjudna ord eller svarsinstruktioner hittades i området, så ingen text skrevs om.

## Kontroll

- Varje svar räknas om i byggskriptet. Hjälpmodulen hittade inga svar som redan fanns i området. Svaren skrivs som
  heltal där det går, så att jämförelsen med äldre par som `[3, 2]` fungerar.
- Regelkontrollen gav inga fynd.
- Fråga, figur, ledtråd och facit är renderade och lästa för alla 32 kort.
- Efter första renderingen ändrades tre saker:
  - De flerradiga uträkningarna fick en extra kolumn, eftersom raderna skrevs med `&=` och `al()` redan lägger in `&`.
  - Ett minustecken först på en rad visades som ett räknetecken och står nu inom klamrar, till exempel `{-4}`.
  - Linjeetiketterna i figuren flyttades in i rutnätet och skrivs med riktiga minustecken.
- De Ma2-tester som faller gjorde det redan före omgångarna.
