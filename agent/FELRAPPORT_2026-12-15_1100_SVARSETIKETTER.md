# Felrapport Kunskapsgymmet 2026-12-15 11:00: namn på svarsrutorna

## Rapporten

Ma1 #2.337, spår 1a, ”Frågan är otydlig”, en elev skrev: ”vad är a) b) och c) ?”

Uppgiften: ”Sambandet mellan \(x\) och \(y\) är \(y=-x+5\). Vilka värden har \(y\) när \(x=0\), 1 och 2?”
Facit 5, 4 och 3 stämmer (\(-0+5\), \(-1+5\), \(-2+5\)).

## Orsak

Uppgiften har tre svar men inga `svarEtiketter`. Kunskapsgymmets `answerLayout` behandlar varje uppgift med
svarstyp `flera_delar` (utan svarsstruktur ”mängd”) som deluppgifter. Den visar ”Deluppgift a av 3” och rutorna
”Svar a”, ”Svar b”, ”Svar c”, fast texten inte har några a), b), c). Det är alltså visningen och inte frågan som
är otydlig.

## Åtgärd

Skript: `tools/svarsetiketter-2026-12-15.py`. Test: `tools/svarsetiketter-2026-12-15.test.js`.

- 2.337 får etiketterna ”y när x = 0”, ”y när x = 1” och ”y när x = 2”, som 2.715 och 2.767. Text, facit och
  svar är oförändrade.
- Samma fel fanns i 48 uppgifter till: alla uppgifter med flera svar, utan etiketter, utan delkort och utan a)/b)
  i texten. Varje uppgift har valts för hand:
  - **Lösningar i valfri ordning får svarsstruktur ”mängd”** (”Två svar · ordningen spelar ingen roll”):
    Ma3c 2.29, 2.282, 4.159, 4.162, 4.190, 4.202, 4.238, 4.239, 4.241, 1.491 och 1.530.
  - **Övriga får en etikett per svar**, i rättSvar-ordning:
    - Ma2: 1.105, 1.135, 2.162, 2.163, 2.246, 2.253, 2.351, 3.144, 3.161 och 3.188.
    - Ma3c: 3.21, 3.27, 3.38, 3.133, 3.145, 3.264, 3.295, 3.397, 3.405, 3.411, 3.478, 3.609, 3.645, 3.730,
      3.734, 4.142, 4.154, 4.165, 4.167, 4.184, 4.240, 4.264, 4.276–4.279 och 4.295.
    - 3.295 och 3.397 har två lika svar (9 och 9, 12 och 12) och får ”det ena talet” och ”det andra talet”.
  - 2.253 (Ma2) frågar efter arean före måtten, men rättSvar ligger i ordningen djup, bredd, area. Etiketterna
    följer rättSvar, så rättningen ändras inte.

Uppgiftstexter, facit och rättSvar är oförändrade. Uppgiftslabbet visar inte etiketterna.

## Kontroll

- KG lokalt (index.html med de synkade bankerna): 2.337, 2.162, 2.253, 2.351, 3.188, 4.159, 3.295, 4.142, 1.530
  och 4.276 visar ”Svar 1 av n” med etiketterna, eller ”ordningen spelar ingen roll”. `delSvarRatt` godkänner
  facits svar i varje ruta. Inga sidfel.
- Validatorn: ERROR 1322, WARNING 133, INFO 1447 (oförändrat).
- 68 tester nämner de ändrade id:na. 12 misslyckas på samma sätt före och efter, med identiska felmeddelanden.
- Varför eleven fick en uppgift för 1b/1c i spår 1a är okänt. Kunskapsgymmet filtrerar på `kurs` mot valt spår.
  Uppgiften kan ha kommit via ett uppdrag eller ett sparat pass.
