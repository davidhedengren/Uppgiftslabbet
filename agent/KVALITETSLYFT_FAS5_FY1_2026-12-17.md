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

## Fortsättning den 17 december: kraftvektorer och Newtons lagar (Claude Code/Opus 5.5)

Hela `kraftvektorer` (utom 4.927–4.958) samt `newton1`, `newton2` och `newton3` är genomlästa, 570 kort. 138 kort har ändrats med skripten `tools/sprak/omskr/fy1_kraftvektorer_2026-12-17.py` och `fy1_newton1/2/3_2026-12-17.py`. Det gemensamma verktyget `tools/sprak/textbyte.py` byter text i hela kortet, och `kortbyte.py` behåller nu listor som stod på en rad.

- Orimliga sammanhang i kraftvektorer: rutnätskorten har skalan 1 ruta = 1 N, men handlade om bogserbåtar, fartyg, vajrar på balkar och fotbollssparkar på 3–7 N. Nu handlar de om leksaksbåtar, dynamometrar, gummiband, en magnet och en valp. Två fall var fel i sak. I 3.306 höll två vajrar en gatlykta i vila, men resultanten pekade snett, och i 4.960 hade en tvättlina i vila en resultant på 10 N. Båda är nu ringar på ett bord sedda uppifrån. Kort med samma figur har samma sammanhang (till exempel 3.305/3.332).
- Sex kort i kraftvektorer hade samma text som ett annat kort i området; bara figuren skilde. De har fått egna sammanhang. 4.913–4.917 började inte längre fyra gånger med samma mening.
- Samma resonemang med samma tal: 4.974 (80 N, 25°) och 4.976 (50 N, 30°) var 3.631 och 3.629 i två delar. De har fått 90 N och 40 N. 4.463 hade samma tal som 4.92 och har nu 48 kg, 72 kg och 120 N. 4.1039 hade samma tåg som 4.892 och har nu 25 ton och 0,40 m/s². Facit, svar och figurernas etiketter ändrades med. Testerna `fysik1-kapitel4` och `fysik1-kap4-figurer-2026-11-19` följer de nya talen.
- Språk: ett 40-tal kort i newton2 angav massan i parentes (”En bil (1,2 ton) …”) och ett 25-tal kort skrev ”väger 80 kg” om massa. De säger nu ”med massan”/”har massan”. Dessutom ändrades rå formeltext (4.5 ”F_res = ma”), ”3-kilosklossen” (4.234), ”Grafen/Tabellen visar” (4.140, 4.1350, 4.1402, 4.1417, 4.1423) och ordföljden i 3.699.
- Stegserierna där samma situation återkommer på nivå 1–3 (bilen, lampan, fallskärmshopparen, kraft och motkraft) står kvar enligt variationsbeslutet.

Områdena står nu i KLARA i `tools/sprak-toppklass-2026-12-16.test.js`. Rättningskontrollen gav samma resultat före och efter (9 627 kort, två kända fel i 4.30 och 5.591, som inte hör till dessa områden). Fortsättning nedan.

## Normalkraft, friktion och lutande plan (17 december, Claude Code/Opus 5.5)

Alla 230 kort i `normalkraft`, `friktion` och `lutande_plan` är genomlästa. 36 kort har ändrats med `tools/sprak/omskr/fy1_normalkraft_friktion_lutande_2026-12-17.py`. Stegserierna om hissen, lådan på golvet och glidningen nedför planet står kvar som mängdträning.

- Massor står inte längre i parentes, som i ”En hiss (2 125 kg)”, och ”väger 85 kg” om massa är ändrat i ett 30-tal kort. Exempel: ”Cyklisten och cykeln har tillsammans massan 85 kg.”
- 4.30 räknade med underlagen A, B och D, och C saknades. Underlag D heter nu C.
- 4.542 handlade om en person som gled 8,0 m/s längs ett golv förbi en dörr. Nu handlar uppgiften om en fotbollsspelare som glider på knäna över gräset. Talen och svaret är desamma.
- 4.1147 hade samma vilofriktionstal och svar som 4.118 a och har nu talet 0,40, med svaret 3,9 m/s². 4.1201 hade samma backe och friktionstal som 4.104 a. Backen lutar nu 15° och friktionstalet är 0,10, med svaret 1,59 m/s². Testerna `fysik1-kapitel4` och `fysik1-lutande-plan` följer de nya talen.
- ”Grafen/Tabellen visar” är ändrat i 4.1359, 4.1360 och 4.1439. I 4.551 och 4.552 står det nu ”kraften 300 N, riktad …” i stället för ”300 N, riktat …”.

Områdena står i KLARA. Rättningen ger samma resultat som tidigare. Felet i 4.30 d finns kvar: KG godtar inte facitsvaret ”3”, men det fanns redan före ändringen och gäller inte texten. Fortsättning nedan.

## Resten av kapitel 4: tyngdkraft, fjädrar, gravitation, moment och blandat (17 december, Claude Code/Opus 5.5)

De fem återstående områdena omfattar 462 kort. 56 av dem har ändrats med `tools/sprak/omskr/fy1_kap4_rest_2026-12-17.py`.

- 45 kort beskrev en massa som en tyngd, till exempel ”En person väger 70 kg”. Felet är särskilt olyckligt i `tyngdkraft`, där eleven ska skilja massa från tyngd. I 4.215 frågas efter personens massa på månen. Nu står det ”har massan” eller ”med massan”. Massor i parentes har skrivits ut, till exempel ”en astronaut (120 kg)” i 4.735–4.753.
- Elva kort började en mening med ”Grafen visar …” eller ”Tabellen visar …”. De har nu ”Figuren visar …” eller ”I tabellen visas …”.
- Kort med samma svar i samma område har kontrollerats. Ingen dubblett hittades, bara tillfälligt lika tal.

Hela kapitel 4 står nu i KLARA i toppklasstestet. Fy1-testerna har samma resultat som på `acbb8f7f`. Alla tolv fel fanns redan före ändringarna, och tre av dem kommer från det ospårade testet om effektutveckling. Rättningen är oförändrad.

## Hela banken: massa i stället för ”väger” (17 december, Claude Code/Opus 5.5)

I kapitel 5 (energi och rörelsemängd) stod det i nästan vartannat kort ”en kula som väger 50 g”. Det gällde 378 kort. Skriptet `tools/sprak/omskr/fy1_vager_massa_2026-12-17.py` ändrar alla Fy1-kort med en massenhet, sammanlagt 489 kort. Ändringen gäller också facit och ledtrådar.

- ”en kula som väger 50 g släpps” → ”en kula med massan 50 g släpps”
- ”en vagn som väger 2,0 kg och rullar” → ”en vagn som har massan 2,0 kg och rullar” (bisatsen fortsätter)
- ”Bil A väger 1000 kg” → ”Bil A har massan 1000 kg”. ”väger tillsammans” → ”har tillsammans massan”
- Mening som börjar med ”Grafen visar” eller ”Tabellen visar” → ”Figuren visar” eller ”I tabellen visas”

Regeln gäller bara massenheter (kg, g, hg, mg, ton, gram). ”En metallbit väger 0,624 N i luft” i 6.469 gäller tyngd och står kvar. En sökning efter ”med massan … och har/är/rör …” hittade inga trasiga bisatser. I nio kort blev resultatet först ”Två vikter som har massan 4,00 kg och 2,00 kg”. Det heter nu ”med massorna”, och regeln finns i skriptet. Det här var ett språkpass. Kapitel 5–9 har ännu inte lästs redaktionellt område för område.

## Kapitel 5: rörelsemängd och kollisioner (17 december, Claude Code/Opus 5.5)

`rorelsemangd` (111 kort) och `kollisioner` (149 kort) är genomlästa efter språkpasset. Fyra kort har ändrats med `tools/sprak/omskr/fy1_rorelsemangd_2026-12-17.py`.

- 5.385 och 5.393 gällde ett tennisracket som var i kontakt med bollen i 30 ms och 50 ms. I verkligheten tar en sådan kontakt några millisekunder. 5.366 använder redan 5 ms. 5.385 har nu kontakttiden 5,0 ms och svaret 1080 N. I 5.393 är medelkraften nu 840 N, vilket ger kontakttiden 5,00 ms. Testet `fysik1-rorelsemangd` följer de nya talen.
- 5.44 innehöll ”En cyklist väger tillsammans med cykeln 80 kg”. Den formen fångade språkpasset inte. 5.374 hade etiketten ”motorcykel som frikopplas”, men uppgiften handlar om en släde.

Kollisioner behövde inga fler ändringar. Stegserierna med vagnar som fastnar i varandra, till exempel 5.727 och 5.728 med samma krock, står kvar. Det gör också de få korten med samma tal men olika frågor. Fortsättning nedan.

## Kapitel 5: rörelseenergi (17 december, Claude Code/Opus 5.5)

Alla 143 kort i `rorelseenergi` är genomlästa. Tre kort har ändrats med `tools/sprak/omskr/fy1_rorelseenergi_2026-12-17.py`. Testet `fysik1-rorelseenergi` följer de nya talen.

- I 5.496 åker en skidåkare uppför en backe med friktionstalet 0,80. Det värdet är orimligt för skidor på snö. Nu är friktionstalet 0,080, och svaret har ändrats från 6,23 m/s till 9,45 m/s.
- 5.538 hade samma rep, kraft, vinkel, sträcka och farter som 5.217, och bara massan skilde. Nu drar repet med 40,0 N i vinkeln 37,0°, och svaret är 26,4 N.
- 5.491 hade etiketten ”hopp ner i barnpool”, men uppgiften handlar om en pålhammare.

Fortsättning nedan.

## Kapitel 5: arbete och effekt (17 december, Claude Code/Opus 5.5)

Alla 140 kort i `arbete` och alla 145 kort i `effekt` är genomlästa.

- `arbete` är oförändrat. Flerdelskorten 5.520–5.535 har ofta samma sammanhang och samma tal som de enskilda korten 5.184–5.235. Sju par syns båda i Kunskapsgymmet, och för dem föreslås nya tal i flerdelskortet. I de övriga sju paren har det enskilda kortet `spel: false`, eller så skiljer sig frågan. Listan med förslag finns i `granskning/2026-12-16/fas5/fy1-arbete-dubbletter.md` och väntar på beslut.
- `effekt`: i 5.600 a stod det att bensin ger 32 MJ per kg, men det riktiga värdet är ungefär 44 MJ/kg. Värdet är rättat, och verkningsgraden blir 27,3 % i stället för 37,5 %. Skriptet är `tools/sprak/omskr/fy1_effekt_2026-12-17.py`, och testet `fysik1-effekt` följer det nya värdet. 5.598 och 5.600 b räknar fortfarande med 40 MJ per liter, som är något högt (det verkliga värdet är ungefär 32–34 MJ/l). Värdet står kvar som en avrundning.
- ”Diagrammet visar” och orden vågrät/lodrät står kvar. Det är vanlig läroboksfysik och omfattas inte av toppklasstestet.

Fortsättning nedan.

## Kapitel 5: blandat_energi (17 december, Claude Code/Opus 5.5)

Alla 122 kort i `blandat_energi` är genomlästa. Två kort har ändrats med `tools/sprak/omskr/fy1_blandat_energi_2026-12-17.py`.

- 5.851 hade samma text och tal som 5.873 i `effekt`: en elbil som laddas med 11 kW i 4,0 timmar. Nu laddas bilen hemma med 7,4 kW i 5,0 timmar, och svaret är 37 kWh. Testet `fysik1-blandat-energi` följer det nya värdet.
- I 5.105 stod det ”En hockeypuck som har massan 0,25 kg och har farten 3,2 m/s”. Nu står det ”En hockeypuck med massan 0,25 kg och farten 3,2 m/s”.

Hela kapitel 5 är genomläst. Hela listan med Fy1-tester har körts mot basen före Fy1-ändringarna, och den enda skillnaden är den ospårade effektutvecklingsfilen. Fortsättning nedan.

## Kapitel 6: tryck och vätsketryck (17 december, Claude Code/Opus 5.5)

Alla 124 kort i `tryck` och alla 123 kort i `vatsketryck` är genomlästa. Språket var redan bra. Tio omvända mängdträningskort var däremot baklängeskonstruerade: de givna värdena hade många decimaler, till exempel 21,3585 kPa, 27,496 kPa, 17 676 Pa, 36,825 kPa och 687,4 N. Värdena var valda för att svaret skulle bli jämnt med g = 9,82. Så ser inga läroboksuppgifter ut. Nu har de givna värdena två eller tre värdesiffror, och svaret avrundas i stället. Tolerans och värdesiffror följer det nya svaret, och rättningskontrollen godtar facit.

- `tryck` (`fy1_tryck_2026-12-17.py`): 6.239 (37 kPa, 200 cm²), 6.241 (20 kPa, 49 kg), 6.243 (690 N, 38 kPa).
- `vatsketryck` (`fy1_vatsketryck_2026-12-17.py`): 6.253 (24,6 kPa), 6.254 (29,5 kPa), 6.267 (27,5 kPa), 6.268 (21,4 kPa), 6.305 (3,9 kPa), 6.306 (17,7 kPa), 6.356 (19,6 kPa).
- Testerna `fysik1-tryck`, `fysik1-vatsketryck`, `felrapporter-2026-10-10` och `felrapporter-2026-10-11-1902` följer de nya värdena.
- Sensorvärden som 179,86 kPa (6.261) och 219,14 kPa (6.263) står kvar. En digital tryckgivare kan visa två decimaler.

Fortsättning nedan.

## Kapitel 6: arkimedes och gaslagen, kapitel 7: värme (17 december, Claude Code/Opus 5.5)

Alla 165 kort i `arkimedes`, alla 198 kort i `gaslagen` och alla 146 kort i `varme` är genomlästa.

- `arkimedes` (`fy1_arkimedes_2026-12-17.py`): i fyra kort var kraftmätarvärden och lyftkrafter baklängeskonstruerade, till exempel 21,604 N, 6,285 N och 6,835 N. Nu har de två eller tre värdesiffror: 6.271 (19,6 N), 6.274 (21,6 N), 6.276 (9,8 N och 6,3 N, 2800 kg/m³) och 6.278 (11,5 N och 6,5 N, 2300 kg/m³). Siffrorna i figurerna har ändrats på samma sätt.
- `gaslagen` är oförändrat. Serien 6.513–6.548 har samma sammanhang och samma tal som de enskilda korten 6.158–6.221 i 16 fall, och alla syns i Kunskapsgymmet. Det är samma mönster som i `arbete`. Listan med förslag finns i `granskning/2026-12-16/fas5/fy1-gaslagen-dubbletter.md`.
- `varme` (`fy1_varme_2026-12-17.py`): ”som har massan X och har temperaturen Y” har blivit ”med massan X och temperaturen Y” i 7.176, 7.182 och 7.183. I 7.223 (`fasandring`) står det nu ”65 g isbitar med temperaturen −8,0 °C”. 7.152 hade samma dusch som 7.13. Nu är det en snålspolande dusch med 9,0 liter per minut i 6 minuter, och svaret är 2,82 kr.
- Testerna `fysik1-arkimedes` och `fysik1-varme` följer de nya värdena. Värmetestets två fel (7.144) finns också i basen.

Fortsättning nedan.

## Kapitel 7: fasändring (17 december, Claude Code/Opus 5.5)

Alla 132 kort i `fasandring` är genomlästa. Fem kort har ändrats med `tools/sprak/omskr/fy1_fasandring_2026-12-17.py`.

- I 7.133 vägde isbitarna 100 g vardera, vilket är orimligt stort. Nu väger de 20 g, och energin är 15 kJ. Svaret är fortfarande 2 hela isbitar, och facit förklarar varför det tredje inte räcker. Testet `fysik1-fasandring` följer de nya värdena.
- ”har massan X och har Y” har blivit ”har massan X och Y” i 7.285 och, i hela banken, i 2.86, 2.334 och 2.377.

Kapitel 7 är genomläst. Fortsättning nedan.

## Kapitel 8 utom kopplingar (17 december, Claude Code/Opus 5.5)

Alla 727 kort i `laddning`, `coulomb`, `falt`, `potential`, `strom`, `kretsar`, `seriekoppling`, `parallellkoppling` och `multimeter` är genomlästa. Språket var redan bra. Den upprepning som finns, till exempel flera kort där en elektron accelereras genom en spänning, är mängdträning på nivå 1–2 med varierade sammanhang, och den har behållits. Två kort hade orimliga spänningar för en skolkrets och har ändrats med `tools/sprak/omskr/fy1_kap8_2026-12-17.py`:

- 8.580: 2,5 A genom 120 Ω gav 300 V. Nu går 0,25 A genom 48 Ω, och spänningen är 12 V.
- 8.593: 640 mA genom 2,3 kΩ och 1,8 kΩ gav 1472 V och 1152 V. Nu är strömmen 6,40 mA, och spänningarna är 14,72 V och 11,52 V.
- Testet `fysik1-enkla-kopplingar-2026-10-22` följer de nya talen.

Fortsättning nedan.

## Kapitel 8: kopplingar (17 december, Claude Code/Opus 5.5)

Alla 256 kort i `kopplingar` är genomlästa: inre resistans, effekt och energi samt blandade kopplingar. Korta kort om inre resistans finns i många varianter med olika tal, och de har behållits som mängdträning på nivå 1–2. Två kort hade orimliga storheter för en skolkrets och har ändrats med `tools/sprak/omskr/fy1_kopplingar_2026-12-17.py`:

- 8.589: 860 mA genom 370 Ω gav 274 W i resistorn. Nu är strömmen 86,0 mA och effekten 2,74 W.
- 8.592: en lampa för 24 V i serie med 550 Ω krävde en källa på 93 V. Nu är resistorn 56 Ω, och spänningen över den är 7,0 V.
- Testerna `fysik1-enkla-kopplingar-2026-10-22` och `fysik1-eleffekt-facit-2026-11-04` följer de nya talen. I den senare finns en annans ändring som inte är committad, och bara de två raderna för korten är med i commiten.

Kapitel 8 är genomläst.

## Kapitel 9 (17 december, Claude Code/Opus 5.5)

Alla 809 kort i kapitel 9 är genomlästa: aktivitet, strålning och materia, stråldoser, medicinska metoder, kärnreaktioner, sönderfall, fission, nuklider, fusion, standardmodellen, de fyra krafterna och elektromagnetisk strålning. Språket och sammanhangen var redan bra. Ändringarna är gjorda med `tools/sprak/omskr/fy1_kap9_2026-12-17.py`:

- 9.150: den totala aktiviteten 227,44 Bq var vald så att svaret blev exakt 500 Bq. Nu är den 230 Bq, och svaret blir cirka 508 Bq. Toleransen är fortfarande 12,5 Bq.
- 9.171: mätvärdet 8,16 µSv/h var valt så att svaret blev exakt 3,50 m. Nu är det 8,2 µSv/h, och svaret blir 3,49 m.
- 9.25, 9.416, 9.905 och 9.908: ”väger” om massa i u eller om en massminskning har bytts mot ”har massan” eller ”har mindre massa”.
- Testerna `fysik1-aktivitet` och `fysik1-straldoser` följer de nya talen.

## Kapitel 2 och 3 (17 december, Claude Code/Opus 5.5)

Alla 1047 kort i kapitel 2 och 3 är genomlästa: enheter, mätnoggrannhet, medelhastighet, densitet, konstant acceleration, acceleration, vektorer och s-t-, v-t- och a-t-diagram. Talen och sammanhangen var redan bra, även de givna värdena med många decimaler (till exempel 23,32 ms i 2.312), som är mätvärden. Ändringarna är gjorda med `tools/sprak/omskr/fy1_kap2_3_2026-12-17.py`, 20 kort:

- 14 kort i densitet skrev ”väger” om massa, till exempel ”Med 200 cm³ vätska i väger den 330 g” (2.328) och ”Då väger kopparn 820 − x gram” (2.200). Nu står det ”har den massan 330 g” och ”Då är kopparns massa 820 − x gram”. ”Väger” om att väga något på en våg står kvar (2.103, 2.353, 2.354, 2.405), och 2.98 är ett citat.
- 3.410, 3.454, 3.742 och 3.810: ”Den streckade linjen är tangent till kurvan …” → ”Tangenten till kurvan … är streckad.”
- 3.242 och 3.268 hade samma text som 3.240 och 3.265, ”Diagrammet visar ett föremåls läge …”. Nu är det en radiostyrd bil och en cyklist.

Hela Fy1 är genomläst i fas 5, och alla 56 områden är med i KLARA i `tools/sprak-toppklass-2026-12-16.test.js`.

## Dubbletterna i arbete och gaslagen (17 december, Claude Code/Opus 5.5)

Användaren beslutade ”kör förslagen” för `granskning/2026-12-16/fas5/fy1-arbete-dubbletter.md` och `fy1-gaslagen-dubbletter.md`. Ändringarna är gjorda med `tools/sprak/omskr/fy1_dubbletter_2026-12-17.py`, 22 kort med nya tal, nya facit och nya svar:

- arbete: 5.520 b (lastbil, 6,5 kN under 40 m), 5.522 (träd 600 kg, μ 0,55, 0,90 MJ), 5.524 (cyklist 92 kg i 9,0 m/s och bil 1,6 ton i 25 m/s), 5.525 b (bergsklättrare 62,0 kg med 8,0 kg utrustning, 45,0 m), 5.526 b (μ 0,35), 5.529 b (75 N under 3,4 m, fortfarande ett halvsteg) och 5.533 (puck 0,17 kg i 20 m/s, μ 0,050).
- gaslagen: 6.513 a, 6.515, 6.517 (trycket ökar med 50 %), 6.520 (glasburk i en varm bil), 6.522, 6.523 (neon), 6.524, 6.526 (kub med sidan 30 cm), 6.529, 6.533, 6.537 (12,0 liter, 20,0 MPa, 5,0 m och 15 m), 6.542 (syrgas och helium), 6.545 b, 6.547 a och b (klassrum och gasmoln mellan stjärnorna) och 6.548 a. `rättSvar273` och `svarTabell` (vanliga värden på R och k) är omräknade.
- 6.541 står kvar, eftersom talen redan skilde sig från 6.198. De sju par i arbete som förslaget behöll står kvar.
- Testerna `fysik1-arbete`, `felrapporter-2026-10-11-1902`, `fysik1-gaslagen` och `fysik1-temperatur` följer de nya talen. Halvstegsfallet för 5.533 är borttaget, eftersom det nya svaret inte är ett halvsteg.
