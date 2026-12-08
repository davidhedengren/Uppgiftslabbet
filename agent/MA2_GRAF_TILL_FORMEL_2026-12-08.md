# Ma2 från graf till formel: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 4 i den löpande Ma2-påfyllnaden (se `agent/MA2_NOLLPRODUKT_2026-12-08.md`). Området
`fran_graf_till_formel` hade 37 kort. De flesta låg på nivå 2–3 och hade samma upplägg: nollställen och en punkt ger
faktorformen. Nu finns 32 nya kort, 2.1422–2.1453, med `tillagd` ”ma2 graf till formel 2026-12-08”, för kurs 2a, 2b
och 2c. Efter omgången har området 69 kort. 23 av de nya korten har en graf och 3 har en tabell.

- Byggskript: `tools/bygg-ma2-graf-till-formel-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-graf-till-formel-2026-12-08.test.js` i båda repona. Uppgiftslabbets test räknar om alla svar, även
  formlerna (jämförs i flera punkter). Kunskapsgymmets test rättar talsvar, ordnade svar, en lösningsmängd och
  formelsvar i formatet `uttryck`, där både faktorform, toppform och utvecklad form godtas.
- Formelsvar: format `uttryck` när frågan bara säger ”Bestäm f(x)”. När frågan kräver en form används `faktoriserat`
  (2.1427, 2.1430, 2.1434) och `kvadratkompletterat` (2.1424), som redan finns i Kunskapsgymmets självrättning.

| Nivå | Avläsa koefficienter ur grafen (15) | Andragradsfunktion från graf och punkter (17) |
|---|---|---|
| 1 | \(c\) i \(-x^2+c\), formel till graf (flerval), \(h\) i \((x-h)^2\), \(c\) ur tabell, faktorform (flerval), \(y=ax^2\) jämförd med \(y=x^2\) (flerval), parabel flyttad uppåt, \(b\) i \(x^2+bx\) | toppform med \(a=-1\), \(-(x-r)(x-s)\), \(a\) i \(y=ax^2\) ur en punkt, faktorform ur tabell |
| 2 | \(b\) och \(c\) ur minimipunkten, \(b\) och \(c\) ur tabell, toppform (flerval), \(b\) ur \(f(0)\) och ett nollställe | \(a(x-r)(x-s)\) ur graf, toppform ur maximipunkt och nollställe, \(ax^2+c\) ur två punkter, dubbelrot och en punkt, två punkter med samma \(y\)-värde, brobåge |
| 3 | \(a\), \(b\), \(c\) ur nollställen och \(f(0)\) | toppform ur minimipunkt och punkt, nollställen och största värde, kast, största värde ur nollställen och \(f(0)\) |
| 4 | \(b\) och \(c\) ur två punkter (ekvationssystem) | tunnel och lastbil, \(ax^2+bx+c\) ur symmetrilinje, \(f(0)\) och en punkt |
| 5 | \(b\) så att minimipunkten ligger på \(y=x\) | nollställena \(r\) och \(r+4\), minsta värde och \(f(0)\) (pq-formeln) |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel eller ett samband och en svarsrad.

## Äldre kort i området

- **2.23 och 2.330** hade ”Dessutom gäller f(…) = …”. Nu står det till exempel ”nollställena 1 och 7, och
  \(f(3)=-16\)”, i huvudtexten, `spelIntro` och båda delkorten.
- **2.259, 2.330 och 2.333**: delkorten skrev ”Funktionen \(f\) ges av \(f(x)=…\)”. Nu står det ”Funktionen är
  \(f(x)=…\)”.
- **17 ledtrådar i 13 uppgifter** är omskrivna, se `tools/sprak/led/ma2_graf_till_formel_2026-12-08.py`. 2.1058 hade
  ”lodrät” och ”vertex”, 2.331 ”den markerade punkten”, och många skrev \(x\), \(y\), \(a\) och punkter utan LaTeX.

Svaren i de äldre korten är oförändrade.

## Kontroll

- Alla svar räknas om i skriptet och i testet. Hjälpmodulen hittade inga dubblettsvar i området.
- Regelkontrollen gav inga fynd. Den kontrollerar nu ”alltså”, ”ungefär”, ”vågrät” och ”lodrät” oberoende av stor
  bokstav, sedan tre ”Alltså” i facit hade slunkit igenom (rättade före leverans).
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Efter renderingen flyttades etiketterna i 2.1429,
  2.1431, 2.1432 och 2.1446. Vattenytan i 2.1442 ritas som en linje så att siffrorna syns, texten ”lastbil” i 2.1449
  togs bort (den låg på \(y\)-axeln) och axlarna i 2.1444 och 2.1447 förlängdes.
- De Ma2-tester som faller gjorde det redan före omgångarna.
