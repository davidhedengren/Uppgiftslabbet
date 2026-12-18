# Fysik 2 · mallserier och språk den 17–18 december 2026

Fyra serier innehöll tre uppgifter i följd där i stort sett bara talen skilde sig. Granskningen omfattade serierna, närliggande uppgifter och de tio språkfynden i [den gemensamma kontrollen](BANKGEMENSAMMA_TESTFEL_2026-12-17.md). Av 1 928 uppgifter fick 25 nya frågor, ledtrådar och stegvisa lösningar. Ytterligare 11 fick språkliga förtydliganden.

## Ändringar och förslag på återkoppling

| Uppgift | Vad eleven får träna | Förslag på kommentar |
|---|---|---|
| 3.123–3.126 | Beräkna flödestäthet, fördubbla avståndet, ändra strömmen och bestämma strömmen baklänges. | På dubbla avståndet blir fältet hälften så starkt om strömmen är densamma. Kontrollera dina svar mot 40 µT, 50 µT, 100 µT respektive 15 A. |
| 3.130–3.132 | Inducerad spänning vid jämn ändring, medelspänning ur två mätvärden och jämförelse av två förlopp. | I 3.131 är det skillnaden 0,20 − 0,08 mWb per varv som ger 4,0 V. I 3.132 ger samma flödesändring på dubbla tiden halva spänningen, 1,2 V. |
| 4.64–4.66 och 4.319 | Hitta vinkel, våglängd, andra ordningens vinkel respektive gitterkonstant. | Vilken storhet är känd i försöket? I 4.319 är vinkeln redan uppmätt. Gitterkonstanten är 2,00 µm. |
| 4.318 och 4.329–4.331 | Läsa bandavstånd och beräkna avstånd eller våglängd. Ny figur i 4.330. | Från −2 till +2 är det fyra mellanrum. 8,32 cm når bara till mitten. Hela sträckan är ungefär 17 cm. |
| 4.332–4.333 | Skilja en vinkel mot normalen från vinkeln mellan två maxima. | De två maxima i 4.333 ligger på var sin sida om normalen. Addera vinklarna för att få 65,4°. |
| 4.68–4.69, 4.321 och 4.349–4.351 | Använda Wiens lag i båda riktningarna, jämföra stjärnor och tolka ett glödtrådsspektrum. | I 4.349 ger 966 nm temperaturen 3 000 K. I 4.351 ska våglängden delas med 1,25 när temperaturen i kelvin ökar med 25 procent. |
| 4.352–4.353 | Beräkna effekt per area direkt och utifrån en känd utstrålning. | Kvoten 900/600 ska upphöjas till fyra. Effekten per kvadratmeter blir då cirka 37,2 kW. |
| 3.568–3.570, 3.572–3.573, 3.579–3.580 och 3.583 | Tydligare frågor om horisontella ledare, resulterande kraft, fält och vågens utslag. Alla alternativ och kommentarer är kvar. | Bestäm varje kraft eller fält för sig innan du summerar bidragen. I 3.580 är det kraften på magneten som påverkar vågen. |
| 3.575–3.576 | Skilja strömmens riktning från ökningen av strömstyrkan och jämföra dynamometerns utslag. | När trådarna slackar är den magnetiska kraften lika stor som tyngden. I 3.576 motsvarar skillnaden mellan utslagen två gånger den magnetiska kraften. |
| 5.487 | Riktningen anges i Kunskapsgymmets svarsinstruktion. På papper framgår riktningen av facit. | 2 500 − 2 800 = −300 km/s. Galaxens egenrörelse har en komponent mot oss. |

Frågorna i 3.575 och 3.580 anger inte längre standardvärdet för g. I 3.575 gav 9,81 m/s² svaret 3,909 A som underkändes i elevvyn. Ett separat tabellvärde godtar nu det svaret och behåller 3,913 A för 9,82 m/s². Båda ger 3,9 A med två värdesiffror. I 3.580 ger båda värdena en ökning med 2,0 g.

I dubbelspalten godtas även geometri med sinus och tangens. För temperaturstrålning finns beräknade alternativ med vanliga tabellvärden för Wiens och Stefan–Boltzmanns konstanter. Rättningsmotorn är oförändrad.

## Granskad – inget fel

Jämförelsen avser variationen i frågorna och den fysik som behövs i respektive serie.

- Magnetfält kring ledare, 3.9, 3.33, 3.39, 3.43, 3.64–3.66, 3.100–3.101 och 3.145–3.147. Här finns bland annat riktningsfrågor och jämförelser av avstånd.
- Induktion, 3.16, 3.30, 3.75–3.76, 3.86–3.87, 3.90 och 3.92–3.96. Figurerna och tillämpningarna av Lenz lag har andra syften.
- Vågrörelselära, 4.4–4.6, 4.23, 4.56, 4.67, 4.320 och 4.417–4.419. Frågorna skiljer sig från de beräkningar som ändrades.
- Temperaturstrålning, 4.7–4.9, 4.24, 4.54, 4.59, 4.70–4.71, 4.322 och 4.450–4.452. I 4.322 frågar man redan efter faktorn vid dubbel temperatur. Därför får eleven i 4.353 räkna fram en effekt per area.

## Verifiering

- Jämförelse med 4b2f638 i Uppgiftslabbet visar 36 ändrade objekt i uppgifter2.js. Id, ordning, familj, förmåga, nivå, träningsnivå, poäng och hjälpmedel är bevarade. Samtliga 36 har miniräknare och saknar behov av GeoGebra.
- Ändrade fält är t och ändrad (36), s, ledtrad och svarVardesiffror (25), tolerans och svarTabell (12), rättSvar (11), typ (9), svarEnhet (5) samt kgInstruktion (1). Byggskript, regressionstester och provsvar ligger i tools/fy2-fas5-*.
- Lokala webbläsarkontroller vid 390 och 1 366 px i Kunskapsgymmet omfattade 154 provsvar per bredd, inklusive samtliga 32 val i åtta flervalsfrågor. Inga avvikelser i sista körningen per område. Facitkontrollen omfattade 2 465 unika elevkort. Inga KaTeX-fel eller avklippta räknesteg upptäcktes.
- Uppgiftslabbets övningsblad med facit kontrollerades för alla 36 uppgifter vid båda bredderna. Åtta flervalsfrågor visade fyra alternativ var.
- Uppgiftslabbet klarade 86 tester för Fy2, återkoppling och formelsamling samt 15 utvalda mängdträningstester. Kunskapsgymmet klarade 13 Fy2-tester. Det gemensamma språktestet klarade fyra av fem deltester. Den enda kvarvarande träffen är ordet ”sammanlagda” i Ma1 3.684.
- Bankgranskaren visar 0 fel, 0 varningar och 39 informationsfynd för Fy2. Mallserier minskade från 4 till 0 och mycket lika textmallar från 40 till 32. Antalet informationsfynd gick från 51 till 39. En uppgiftsgrupp kan förekomma i flera kontroller.
- Inga elevrapporter har besvarats inom detta pass. Kontrollerna kördes lokalt utan konto.

| Område | Uppgiftslabbet | Kunskapsgymmet |
|---|---|---|
| Magnetfält | 2888a34 | 29ef031 |
| Induktion | e5d71c7 | e667505 |
| Vågrörelselära | 5c969c3 | f8e26c9 |
| Temperaturstrålning | e7337ce | d637d91 |
| Språk och tabellvärde | 44bd127 | 8d67245 |

## Nästa steg

Läs de tre grupperna med upprepade inledningar i sitt sammanhang. Börja med svängningar (2.16), därefter jordens magnetfält (3.35) och kast i elektriska fält (3.85). Bedöm vilka av de 32 grupperna med liknande texter som ger nyttig repetition. Fyra tidigare undantagna återkopplingsfynd i 3.587, 3.600, 5.51 och 5.489 är orörda.
