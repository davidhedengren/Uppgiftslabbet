# Ma1 · Spårval för äldre funktionsuppgifter den 18 december 2026

Läraren valde alla 99 tidigare identifierade uppgifter med ”riktningskoefficient”, ”funktionsvärde” eller ”funktionsuttryck”, inklusive böjningar. Även svarsalternativ, återkoppling, delkort, ledtrådar och lösningar ingår i urvalet. Ett ord enbart i en kategorietikett var inte grund för att flytta en uppgift.

Endast 1a togs bort ur fältet `kurs`. Ma1b och Ma1c behåller samma uppgifter, facit och hjälpmedel. Lärarblad och elevträning följer samma spårval. 2.151, 2.272, 2.290 och 2.300 har kvar `spel: false` och kan som tidigare användas på lärarblad i 1b och 1c.

| Område | Huvuduppgifter | Spelbara huvuduppgifter | Träningskort inklusive delar |
|---|---:|---:|---:|
| Linjära funktioner | 26 | 25 | 28 |
| Funktionsbegreppet | 59 | 56 | 85 |
| Bestämma en linjär funktion | 6 | 6 | 6 |
| Grafisk ekvationslösning | 3 | 3 | 4 |
| Exponentialfunktioner | 3 | 3 | 5 |
| Jämföra modeller | 2 | 2 | 2 |
| **Totalt** | **99** | **95** | **130** |

Exempelvis hör 2.108 med ”riktningskoefficienten” i frågan och 2.325 med ”funktionsvärdet” i lösningen nu till 1b och 1c. 2.474–2.479 och alla [96 nya träningskort](MA1A_LINJARA_FUNKTIONER_2026-12-18.md) finns kvar i Ma1a.

## Kontroller

- [Alla berörda id:n och uppdateringsskript](../tools/ma1-funktionstermer-2026-12-18.py) och [regressionstest](../tools/ma1-funktionstermer-2026-12-18.test.js). Bankfilens enda ändring är 99 borttagna rader med 1a. Alla 5 376 huvuduppgifter finns kvar.
- Lokal webbläsarkontroll av båda apparna före och efter ändringen. Exakt de avsedda 99 uppgifterna och 130 korten försvann från 1a. För Linjära funktioner finns nu 87 huvuduppgifter och 141 spelbara kort i 1a. Både 1b och 1c har identiska id-listor före och efter. Facitkontrollen godkände samtliga 130 berörda kort i båda spåren.
- Alla tre nya tester och Kunskapsgymmets sex Ma1-tester gick igenom. Uppgiftslabbets Ma1-svit hade samma 15 äldre testfel före och efter ändringen. Tio gäller en saknad funktion i testmiljön, bankBildadresser. De övriga gäller tidigare facitjämförelser, formulering och verktygsval. Bankgranskaren visade oförändrat 0 fel, 51 varningar och 139 informationsfynd för Ma1.
