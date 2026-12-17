# Derivata i Ma4 och Ma3 den 17 december

## Åtgärdade uppgifter och förslag till återkoppling

| Kurs och uppgift | Ändring | Kommentar till eleven |
|---|---|---|
| Ma4 2.586 a–c | I uppgiftermato2.js ändrades kap från 2 till 3. Huvudfacit s och varje spelDelar.s visar nu insättning i kvotregeln och förenkling av täljaren var för sig. | Du hittar uppgiften under Derivata och Derivatan av en kvot. I a blir täljaren x − 1 − x − 1 = −2. I b får du 2x² + 2x och i c blir den 1 − 2x − x². Nämnaren kvadreras i alla tre fallen. |
| Ma4 2.587 a–d | Samma kapitelrättning och fält. Lösningarna visar produktregeln och hur man bryter ut en faktor, förkortar eller använder dubbla vinkeln. | Du hittar uppgiften under Derivata och Derivatan av en produkt. I d ger produktregeln cos²x − sin²x. Det är samma sak som cos 2x. |
| Ma3 2.1752, båda spåren | Pedagogiskt förtydligande i ledtrad i uppgiftermato1.js och tools/bygg-ma3-deriveringsregler-2-2026-12-10.py. Den tidigare hänvisningen till kedjeregeln utlöste det befintliga testet för innehåll från Ma4. | Utveckla först (x² + 1)² till x⁴ + 2x² + 1. När du deriverar varje term får du 4x³ + 4x. |

De två kapitelavvikelserna finns noterade i [oktoberloggen](FELRAPPORTER_2026-10-13.md).
Uppgiftslabbet räknar uppgifter efter både kapitel och område. I Kunskapsgymmet fanns de redan
i övningsurvalet eftersom cardTaskPool väljer på område. Före ändringen hade alla sju delkort
kapitel 2 trots att deras områden visades i kapitel 3. Nu stämmer båda uppgifterna med
strukturmato2.js i båda tjänsterna. Det historiska id-prefixet 2 är kvar.

## Granskad – inget fel

- Ma4, kapitel och hjälpmedel för produktregeln 2.162, 2.06, 2.432, 2.15, 2.37, 2.43, 2.46 och kvotregeln 2.163, 2.29, 2.50, 2.434, 2.57, 2.165, 2.80. Samtliga tillhör kapitel 3. Det går bra att behålla det äldre numret när uppgiften byter kapitel.
- Ma3, metod i ledtrådarna 2.1732, 2.1741, 2.1744, 2.1745 och 2.1746. Multiplicera ihop parenteser eller förenkla bråket vid behov. Sedan räcker termvis derivering i alla fem fallen.
- Svarsvärdena i de ändrade uppgifterna var korrekta. I 2.587 a–c ger oberoende derivering eˣ(sin x + cos x), ln x + 1 respektive 4x³ cos x − x⁴ sin x. Övriga resultat framgår av tabellen. Nivåer och poäng är oförändrade. Miniräknare tillåts på huvuduppgifterna och alla åtta spelbara kort. Det som prövas är symbolisk derivering. GeoGebra behövs inte, och en figur tillför inget till beräkningen.

## Kontroll

- De två nya testerna i tools/ma4-kapitel-2026-12-17.test.js påvisade felen före ändring. Alla 2 581 Ma4-uppgifter har nu giltigt kapitel och område. Samtliga 44 tester godkända med `node --test tools/ma3-deriveringsregler*.test.js tools/ma4-*.test.js tools/ma3-ma4-flytt-*.test.js tools/mato2-*.test.js`. Det tidigare testet för gränsen mellan Ma3 och Ma4 är oförändrat.
- Lokalt i Kunskapsgymmet med Chromium vid 390 och 1 366 pixlar godkändes rätt derivata och underkändes noll på alla åtta kort, 32 av 32 försök. kvFacit utan anmärkning. Inga sidfel, formelfel eller för breda beräkningsrader i de slutliga lösningarna.
- Validatorn kontrollerade 28 391 uppgifter i åtta banker. 1 283 ERROR, 111 WARNING och 1 427 INFO. Ma4 gick från två ERROR till noll, 18 WARNING och 67 INFO kvar. Alla ERROR gäller hjälpmedelsfält i Fy2, 660 för GeoGebra och 623 för miniräknare. Kvar att utreda är vilka hjälpmedel som är pedagogiskt motiverade i de 660 uppgifterna. Inga ändringar i fysikbankerna, kursstrukturerna eller rättningskoden.
- De här fynden kommer från granskningen. Inga elevrapporter har besvarats eller avslutats. Se även [AI-granskningen](AI_ENHETER_OCH_TESTER_2026-12-17.md).
