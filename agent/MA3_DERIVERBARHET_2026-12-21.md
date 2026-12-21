# Ma3b och Ma3c · Deriverbarhet i fas 4 och 5 den 21 december 2026

Utgångspunkten var [lärarens rapport om 1.1568](FELRAPPORTER_2026-12-21_0824.md). Nivå och språk har granskats i samma område, inklusive de tre uppgifter som pekades ut. 39 huvuduppgifter motsvarar 40 spelkort varav 37 finns i båda spåren. Absolutbelopp i 3.1160, 3.1211 och 3.1214 hör enbart till Ma3c.

## Fas 4 · Förklaringar i flerval

Av 35 flervalskort hade 25 förklaringar bara vid felval. De har nu en förklaring även till det rätta svaret. På fyra äldre kort har även den befintliga förklaringen till rätt svar bytts ut. Totalt 85 nya eller omskrivna kommentarer, 29 för rätt val och 56 för felval. Alla 35 kort har kommentarer till samtliga alternativ.

- Gränsvärden och hopp i 3.816, 3.1158, 1.1442, 1.1516 och 1.1666. I 3.816 är 4 medelvärdet av 3 och 5. Grafen närmar sig ingen gemensam höjd.
- Tangenter, hörn och kontinuitet i 3.1160, 3.1161, 3.1164, 3.1209, 3.1211, 3.1212, 3.1214, 3.1384, 3.1385, 3.1388, 3.1390, 3.1393, 3.1395, 3.1398, 3.1400 och 3.1404. Den vertikala tangenten i 3.1164 har ingen ändlig lutning. Samma begrepp används i frågans alternativ och i facit.
- Differenskvoter och skarvar i 3.1536, 3.1537, 3.1539, 3.1543, 3.1547, 3.1550, 3.1553 och 3.1555. I 3.1553 är 200/20 = 10 m/s medelfarten. Farten vid t = 20 är 20 m/s. Före övergången är farten t m/s, efteråt 20 m/s. Det gamla svaret påstod att farten var exakt 20 m/s även strax före övergången. Facit skiljer nu på kontinuerlig fart och ändrad acceleration.
- För de andra sex korten (3.1159, 3.1190, 3.1191, 3.1193, 3.1194 och 3.1287) behölls befintlig återkoppling.

Kunskapsgymmets ”Visa svar” före eget svar lade in rätta kommentarer utan att formatera matematiken. Detta gick att återskapa på alla sju kort i området med formler i rätt kommentar. Nu körs samma matematikvisning på kommentaren som i facit. Inga ändrade poäng eller försök. Testet `tools/visa-svar-formler-2026-12-21.browser.cjs` i Kunskapsgymmet kontrollerar även 3.1159 med två rätta alternativ.

## Fas 5 · Läsbarhet, nivå och variation

- 1.483, 1.1502 a–b och 1.1670 kräver val av sida före insättning. 3.1383, 3.1532, 3.1533, 3.1534, 3.1538 och 3.1539 kräver att eleven väljer rätt uttryck eller jämför de två delarna. Träningsnivån höjs från 1 till 2 för dessa nio uppgifter, inklusive båda spelkorten i 1.1502. Betygsnivå E och poäng är oförändrade. 1.1502 har samma inledning i båda delarna och separata ledtrådar med 2,9 och 3,1. 3.1533 behåller sina två ordnade fält på ett kort.
- I styckvisa funktioner står varje uttryck bredvid sitt villkor. Av 113 huvuduppgifter börjar nu 28 med ”För funktionen … gäller …” jämfört med 47 före ändringen. 3.1390 och 3.1547 frågar uttryckligen efter både kontinuitet och deriverbarhet.
- I 3.1286, 3.1386 och 3.1536 anges att mönstret i tabellen antas fortsätta. Ett ändligt antal mätpunkter bestämmer inte ett gränsvärde. 3.1386 och 3.1536 har nu smala tabeller. Lösningarna i 3.1160, 3.1161, 3.1211, 3.1212 och 1.1670 har kortare matematikrader. De nio befintliga figurerna är bevarade. En ny graf skulle ge bort valet av sida eller typen av skarv i formeluppgifterna.
- Uppgiftslabbet skriver nu ut alternativen i 3.1384, 3.1388, 3.1404, 1.1442 och 3.1550. De frågorna kräver en lista för att eleven ska kunna välja. Andra självständiga frågor kan fortfarande besvaras öppet på papper.
- Hjälpmedlen är oförändrade på huvuduppgifter och spelkort. Miniräknare tillåts som tidigare i 3.1209, 3.1211, 3.1212 och 3.1214. Övriga kort kräver bara avläsning, begrepp eller enkla beräkningar. Ingen uppgift behöver GeoGebra.

## Verifiering

[Uppdateringsskript](../tools/ma3-deriverbarhet-2026-12-21.py) och [test för de 39 uppgifterna](../tools/ma3-deriverbarhet-2026-12-21.test.js). De äldre fördelningstesterna följer de nya nivåerna. 80 riktade tester i Uppgiftslabbet och 33 i Kunskapsgymmet gick igenom. Bankgranskaren gav 0 fel. Ma3 behöll 18 varningar och 219 informationsfynd. Underlagen för mallserier och återkoppling byggdes om för jämförelse i arbetsmappen.

Båda apparna provades vid 390 och 1 366 pixlars bredd. Samma utfall före och efter för 144 provsvar per bredd, inklusive varje alternativ, fel sida i gränsvärden och omkastade svar i 3.1533. Separat flervalskontroll på mobil och dator med alla felval tillsammans och varje val för sig. Inget felval som lämnats omarkerat visade sin kommentar. Inga ändrade riktighetsflaggor, felkoder, numeriska svar, toleranser, spår eller figurer.

Nästa omgång kan fortsätta med de återkommande inledningarna vid 3.1162 och 3.1163 och uppgifterna med parametrar. Jämför först med övriga uppgifter på samma träningsnivå.
