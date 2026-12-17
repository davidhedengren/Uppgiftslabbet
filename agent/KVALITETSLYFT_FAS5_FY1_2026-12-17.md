# Fas 5 i Fy1, mallserier och kraftvektorer

## Resultat den 17 december 2026

Bankens 5 950 uppgifter har kontrollerats maskinellt. Den redaktionella genomgången omfattar de sju kända kortserierna och 4.927–4.958. Det blev 53 omarbetade uppgifter med 150 spelkort. Samtliga id:n, poäng, nivåer och områden finns kvar. Inga ändringar i medicinska metoder.

[Rapporten om mallserier](../granskning/2026-12-16/mallserier.md) visar en minskning i Fy1 från fyra grupper av huvuduppgifter och sju grupper av spelkort till noll i båda fallen. Samma körning uppdaterar statistiken för de andra bankerna på aktuell main. Kontrollen hittar lika texter med utbytta tal. En fortsatt manuell läsning kan fånga frågor med liknande upplägg trots olika ord.

## Ändrade frågor och lösningar

- 9.122, 9.132 och 9.255 skiljer mellan andelen kvar, tiden som gått och andelen sönderfallna kärnor. Efter två halveringstider återstår 25 %. I 9.255 frågar vi därför efter de 75 % som har sönderfallit.
- 9.144 gäller total aktivitet. I [9.147](../granskning/2026-12-16/fas5/fy1/aktivitet-9.147.png) räcker förhållandet mellan startaktiviteterna för att beräkna B:s andel efter 18 timmar, cirka 76,5 %. I 9.149 söker vi minskningen, cirka 567 Bq.
- 9.160, 9.172 och 9.177 tar upp strålningens viktfaktor, sammanlagd dos i samma vävnad och bedömning av en elevs svar. 9.165, 9.179 och 9.259 söker dos, tid respektive genomsnittlig dosrat. 9.169, 9.171 och 9.175 gäller mätvärde på nytt avstånd, avstånd ur två mätvärden och kontroll av ett påstående om tredubblat avstånd.
- 8.193, 8.183 och 8.184 gäller kylväska, värmeslinga och bakrutevärme. Bakrutevärmens effekt bestäms ur strömökningen. 9.224, 9.228 och 9.388 kopplar massdefekt till nukleonernas massor och bindningsenergi. Den stora massdefekten i 9.388a gäller en grupp atomkärnor.
- 4.927–4.958 behåller ritövningarna och de ursprungliga kraftpilarna. Delen om riktning varierar mellan bland annat resultant, acceleration och jämvikt. Tre nollresultanter har fått frågor som fungerar även när det saknas en riktning att rita. Vinkeln i 4.929 är kvar. De 31 flervalskorten har sammanlagt 124 egna kommentarer. Inget av dessa kort är längre med i [listan över möjliga upprepningar](../granskning/2026-12-16/dubbla-forklaringar.md).
- I 4.928, 4.932, 4.935, 4.938, 4.942, 4.947, 4.949, 4.952, 4.956 och 4.957 söker eleven en balanserande kraft. [Frågan](../granskning/2026-12-16/fas5/fy1/ring-4.928d.png) har en [lösning med två pilar](../granskning/2026-12-16/fas5/fy1/jamvikt-4.928.png). Den gröna pilen är resultanten av de givna krafterna. Den lila streckade pilen visar den sökta kraften.

## Kontroller och fortsättning

Sex ändrade talsvar och tio ändrade riktningar är kontrollräknade. Tidigare kontroller för aktivitet, stråldoser och kraftvektorer följer de nya frågorna. Miniräknare tillåts på alla berörda kort. GeoGebra behövs inte. Uppgiftslabbet visade alla 53 med facit vid 390 och 1 366 px. I Kunskapsgymmet provades 119 numeriska kort med rätt och fel svar samt 31 flervalskort med varje val och alla felval tillsammans vid 390 och 1 280 px. I kort med krav på värdesiffror provades det avrundade svaret. Alla tio nya figurer kontrollerades även mot komposanterna och svarets riktning.

88 tester godkända. Kör från repots rot med Bash.

```sh
node --test tools/fysik1-{aktivitet,straldoser,nuklider,kopplingar,eleffekt-facit-2026-11-04,enkla-kopplingar-2026-10-22,kapitel4,komposanter-2026-10-24}.test.js tools/fy1-kraftvektorer-2026-11-13.test.js tools/variantnyckel.test.js tools/granska-uppgifter.test.js tools/kvalitetslyft-fas4-{fy1*,dubbla*}.test.js tools/kvalitetslyft-fas5-fy1*.test.js
```

Vid fortsatt områdesvis läsning, börja med övriga kraftvektorer och de närliggande uppgifterna om Newtons lagar. Bedöm om uppgifter med olika inledningar ändå leder till samma resonemang.
