# Ledtrådar och svarsform (kvalitetslyftet fas 5, 2026-12-22)

## Omgång 1: ledtrådar som bara var en formel

453 ledtrådar visade bara formeln, till exempel \(F_R=ma\), och gav då bort hela metoden. De är nu en eller två frågor som
utgår från just den uppgiften.

| Bank | Ledtrådar |
|---|---|
| Fy1 | 393 |
| Fy2 | 37 |
| Ma1 | 9 |
| Matematik fortsättning | 3 |
| Ma3c | 1 |
| Ma4 | 10 |

Texten står i `tools/ledtradar-<bank>-2026-12-22.txt` och skrivs in av `tools/ledtradar-2026-12-22.py`.
`tools/ledtradar-2026-12-22.test.js` ser till att ingen ledtråd åter blir bara en formel. Ma2-banken ingår inte, eftersom en
annan session arbetar med den.

## Omgång 2: svarsformen står i instruktionen

67 frågor hade texter som ”Svara i centimeter”, ”Svara med ett bråk” och ”Ange svaret med en decimal”. Enheten syns redan från
`svarEnhet`, och övriga krav ligger nu i `kgInstruktion`. Avrundningskrav i fysikfrågor är borttagna.

- 1.35, 2.699, 1.696, 1.708, 1.725 och 1.728 i Matematik fortsättning, 2.25 i Ma3c och 1.487, 2.282 och 2.109 i Ma4 har fått
  instruktionen på delkorten, där den saknades.
- Fy1 2.11 godtar svar med avrundade mellanled, eftersom modellens diameter bara är given som 22 cm.
- Fy2 3.602 och 4.547 hade toleransen 0.
- Ma1 0.66, 0.309, 7.105, 5.142 och 7.509 är kvar, eftersom formuleringen är själva uppgiften där.

`tools/svarsform-i-instruktion-2026-12-22.py` gör ändringarna och `.test.js` hittar nya sådana texter.

## Omgång 3 och 4: ordval

- ”sammanlagt” och ”sammanlagda” heter ”totalt” och ”totala” i alla sex bankerna. Vektorsummor av krafter och fält heter
  ”resulterande”. `typ`, `familj` och etiketter är orörda, eftersom de används för gruppering.
- 876 facit skriver ”cirka” före tal i stället för ”ungefär”. I frågor står ”ungefär” kvar.
- Facit i Fy1 skriver ”vågrät” och ”lodrät”. Matematiken skriver ”horisontell tangent” i både fråga och facit och är orörd.
  I Fy2 är orden kvar, eftersom indexen i \(B_h\) och \(B_v\) kommer från dem.
- ”spännkraft” är inte ändrat, eftersom beslutet om \(F_s\) (2026-12-21) använder det ordet.

`tools/ordval-2026-12-22.test.js` vaktar orden.

## Omgång 5: ledtrådar som skrev ut sambandet

324 ledtrådar i Fy1, 63 i Fy2 och 22 i Matematik fortsättning gav hela formeln eller ett mellanresultat, till exempel ”Använd Ohms lag
\(U=RI\) och lös ut det som frågan söker”. De är nu frågor om just den uppgiften. I Fy1 4.711 stod kraftsumman uträknad.
Texten står i `tools/ledtradar-<bank>-formel-2026-12-22.txt`.

## Omgång 6: Ma1

252 ledtrådar på 237 kort skrev ut formeln eller första räknesteget, till exempel ”Använd \(y=kx+m\) och sätt in punkten”. De är nu
frågor. Uppgifter i samma område har egna ledtrådar, även när de är lika varandra.

## Omgång 7: Ma4

436 ledtrådar på 347 kort. 88 delkort visade kortets gemensamma ledtråd och har fått en egen, främst i räkning med komplexa tal.

## Omgång 8: Ma3c

412 ledtrådar på 372 kort. De som började med ”Viktigt steg” eller ”Tänk så här” och sedan gav lösningen är nu frågor om just den
uppgiften.

## Omgång 9: ledtrådar med fel tal eller fel innehåll

16 ledtrådar hade kvar gamla tal eller hörde till en annan uppgift. I Fy1 gällde det 2.159, 3.158, 3.258, 3.276 och 3.389 a. I Fy2 5.310
handlade ledtråden om HR-diagrammet fast frågan gäller en supernova, och 5.311 är ändrad på samma sätt. I Ma3c talade 2.285, 2.290,
2.291, 2.295, 2.299 och 2.300 om en punkt som inte finns i uppgiften.
