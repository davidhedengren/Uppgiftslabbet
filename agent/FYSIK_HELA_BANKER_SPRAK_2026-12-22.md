# Språkgranskning av Fy1 och Fy2 den 22 december 2026

Vi sökte igenom alla 7 878 huvuduppgifter och 4 665 deluppgifter. Sökningen tog upp långa meningar, återkommande inledningar och formella uttryck. Vi läste ett urval i varje område och skrev ändringarna för hand. Sökningen innebär ingen garanti för att varje mening eller lösning är korrekt.

| Bank | Områden | Ändrade huvuduppgifter | Ändrade delkort |
|---|---:|---:|---:|
| Fy1 | 56 | 73 | 7 |
| Fy2 | 37 | 54 | 16 |

På nivå 1 ändrades 62 huvuduppgifter, på nivå 2 ändrades 23, på nivå 3 ändrades 40 och på nivå 5 ändrades två. Vi behöll facit, tal för rättning, nivåer, verktyg och figurer. De ändrade uppgifterna har miniräknare för räkneuppgifter eller som valfritt stöd. Inga kräver GeoGebra.

[Alla granskade ID:n, områden, nivåer och delkort](FYSIK_HELA_BANKER_SPRAK_2026-12-22.csv). Filen skiljer på maskinell genomgång och ändrad text. Ett tomt nivåfält betyder att källan saknar uppgift om nivån. Jämförelsen nedan återger texten utan figurer och layout.

## Exempel på beslut

- I Fy1 8.312 står varje avstånd vid rätt laddning. I 5.724 framgår att båda farterna mäts i förhållande till skeppet.
- I Fy1 3.938 anges konstant acceleration eftersom lösningen använder den tidlösa formeln. I Fy2 3.317 anges att vinkeln är spetsig. Annars ger även den trubbiga supplementvinkeln samma kraft.
- I Fy2 2.490 framgår att linans längd motsvarar väggens höjd. I 4.432 mäts avståndet mellan mitten av första och sista ljusa bandet.
- Delkorten har kvar sina egna mellanvärden. Även de tre uppgifterna som bara visas på papper ingår i genomgången.

## Kontroller

Alla 127 ändrade huvuduppgifter visades i Uppgiftslabbet och alla 139 tillhörande spelkort i Kunskapsgymmet vid 390 och 1 366 pixlars bredd. Vi provade rätt och fel svar på 102 numeriska kort och 26 flervalskort vid båda bredderna. Bankgranskaren gav inga fel och samma två varningar som tidigare i Fy1. Regressionstester finns i tools/fysik-sprak-hela-banker-2026-12-22.test.js.

## Fy1

### matnogg

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.3 | 3 | Hampus ska mäta svängningstiden hos en pendel. När han startar och stoppar tidtagningen blir den totala tidsosäkerheten ±0,20 s. Den är lika stor oavsett om en eller tjugo svängningar mäts. Pendelns period antas vara konstant. Han mäter en svängning som tar 1,4 s. Hur stor blir osäkerheten i procent? I stället mäts tiden för 20 svängningar, som tar 28 s. Hur stor blir osäkerheten i procent i svängningstiden nu? Förklara varför metoden i b är bättre. | Hampus mäter hur lång tid det tar för en pendel att svänga. Osäkerheten när han startar och stoppar klockan är totalt ±0,20 s, oavsett hur många svängningar han mäter. Alla svängningar tar lika lång tid. Han mäter en svängning som tar 1,4 s. Hur stor blir osäkerheten i procent? Han mäter sedan 20 svängningar på 28 s. Hur stor blir nu osäkerheten i procent för en svängning? Förklara varför metoden i b är bättre. |
| 2.243 | 1 | Tiden för 10 svängningar hos en pendel mäts till 14{,}8\\ \\mathrm s. Bestäm pendelns period. | En pendel gör 10 svängningar på 14{,}8\\ \\mathrm s. Hur lång tid tar en svängning? |

### densitet

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.142 | 2 | Du blandar 180 cm³ av en vätska med densiteten 1,20 g/cm³ med 120 cm³ av en annan vätska med densiteten 0,80 g/cm³. Anta att den totala volymen är 300 cm³. Bestäm blandningens densitet. | Du har 180 cm³ av en vätska med densiteten 1,20 g/cm³. Du häller i 120 cm³ av en annan vätska med densiteten 0,80 g/cm³. Blandningen har volymen 300 cm³. Vilken densitet har den? |

### medelhastighet

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.2 | 2 | En delfin simmar med den konstanta farten 9,5 m/s. Hur lång tid tar 380 m? Omvandla farten till km/h. | En delfin simmar med jämn fart, 9,5 m/s. Hur lång tid tar det för delfinen att simma 380 m? Omvandla farten till km/h. |
| 3.2a | 2 | En delfin simmar med den konstanta farten 9,5 m/s. Hur lång tid tar 380 m? | En delfin simmar med jämn fart, 9,5 m/s. Hur lång tid tar det för delfinen att simma 380 m? |
| 3.2b | 2 | En delfin simmar med den konstanta farten 9,5 m/s. Omvandla farten till km/h. | En delfin simmar med jämn fart, 9,5 m/s. Omvandla farten till km/h. |
| 3.229 | 5 | En bil kör en sträcka som består av två lika långa halvor. På den första halvan är farten v_1 och på den andra v_2. Ta fram ett uttryck för medelfarten V över hela sträckan. Lös uttrycket med avseende på v_2. En förare kör första halvan med 36 km/h och vill få medelfarten 72 km/h över hela sträckan. Förklara varför målet inte kan nås med någon ändlig fart på den andra halvan. Vilket villkor måste v_1 uppfylla för att en given målhastighet V över huvud taget ska vara möjlig? Bilen gör inga stopp. | En bil kör en sträcka som består av två lika långa halvor. På den första halvan är farten v_1 och på den andra v_2. Ta fram ett uttryck för medelfarten V över hela sträckan. Lös ut v_2 ur uttrycket. En förare kör första halvan med 36 km/h och vill få medelfarten 72 km/h över hela sträckan. Förklara varför målet inte kan nås med någon ändlig fart på den andra halvan. Vilket krav måste v_1 uppfylla för att bilen ska kunna få medelfarten V? Bilen gör inga stopp. |
| 3.9 | 3 | En cyklist cyklar 2,0 km uppför en backe med farten 12 km/h och sedan samma väg tillbaka med 28 km/h. Bestäm medelfarten för hela turen i km/h. | Du cyklar 2,0 km uppför en backe med farten 12 km/h och tar samma väg tillbaka med 28 km/h. Vilken är medelfarten för hela turen? |

### vektorer

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.44 | 2 | Två tåg befinner sig 120 km från varandra på parallella raka spår och kör mot varandra med konstanta farter 90 km/h och 110 km/h. Efter hur många minuter är tågens fronter i höjd med varandra? Hur långt hinner det snabbare tåget köra? | Två tåg kör mot varandra på raka, parallella spår. Avståndet mellan tågen är 120 km. Det ena tåget håller 90 km/h och det andra 110 km/h. Båda håller konstant fart. Efter hur många minuter är tågens fronter i höjd med varandra? Hur långt hinner det snabbare tåget köra? |
| 3.44a | 2 | Två tåg befinner sig 120 km från varandra på parallella raka spår och kör mot varandra med konstanta farter 90 km/h och 110 km/h. Efter hur många minuter är tågens fronter i höjd med varandra? | Två tåg kör mot varandra på raka, parallella spår. Avståndet mellan tågen är 120 km. Det ena tåget håller 90 km/h och det andra 110 km/h. Båda håller konstant fart. Efter hur många minuter är tågens fronter i höjd med varandra? |
| 3.44b | 1 | Två tåg befinner sig 120 km från varandra på parallella raka spår och kör mot varandra med konstanta farter 90 km/h och 110 km/h. Det tar 0,60 h innan tågen möts. Hur långt hinner det snabbare tåget köra? | Två tåg kör mot varandra på raka, parallella spår. Avståndet mellan tågen är 120 km. Det ena tåget håller 90 km/h och det andra 110 km/h. Båda håller konstant fart. Det tar 0,60 h innan tågen möts. Hur långt hinner det snabbare tåget köra? |
| 3.657 | 3 | Ett flygplan håller 220 m/s rakt norrut i förhållande till luften. Det blåser 30 m/s rakt österut. Bestäm planets fart i förhållande till marken och hur många grader kursen avviker från norr. | Ett flygplan flyger rakt norrut med 220 m/s i förhållande till luften. Vinden blåser rakt österut med 30 m/s. Vilken fart har planet i förhållande till marken? Hur många grader avviker färdriktningen från norr? |

### konstacc

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.70 | 3 | En bil startar från stillastående och accelererar med 3,0 m/s². Figuren visar var bilen befinner sig efter 1, 2 och 3 sekunder. Hur långt har bilen kommit efter 1,0 sekund? Hur långt har bilen kommit efter 2,0 sekunder? Hur lång sträcka tillryggalägger bilen under den andra sekunden, alltså mellan t=1{,}0 s och t=2{,}0 s? Beräkna även sträckan under den tredje sekunden och jämför de tre sträckorna. Förklara varför ökningen mellan sträckorna är lika stor. | En bil startar från stillastående och accelererar med 3,0 m/s². Figuren visar var bilen befinner sig efter 1, 2 och 3 sekunder. Hur långt har bilen kommit efter 1,0 sekund? Hur långt har bilen kommit efter 2,0 sekunder? Hur långt kör bilen under den andra sekunden, alltså mellan t=1{,}0 s och t=2{,}0 s? Beräkna även sträckan under den tredje sekunden och jämför de tre sträckorna. Förklara varför ökningen mellan sträckorna är lika stor. |
| 3.938 | 1 | När en pil skjuts iväg med en pilbåge accelereras den från stillastående till 60 m/s medan strängen trycker den 0,60 m framåt. Hur stor är pilens medelacceleration under den sträckan? | När du skjuter med en pilbåge trycker strängen pilen 0,60 m framåt. Under den sträckan ökar pilens fart från noll till 60 m/s. Räkna med konstant acceleration. Hur stor är pilens acceleration? |

### tyngdkraft

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.356 | 2 | Ett föremål med massan 18 kg flyttas från en plats där tyngdaccelerationen är 3,7 m/s² till en plats där den är 7,4 m/s². Hur mycket ökar tyngdkraften? | Ett föremål har massan 18 kg. Du flyttar det från en plats där tyngdaccelerationen är 3,7 m/s² till en där den är 7,4 m/s². Hur mycket ökar tyngdkraften på föremålet? |

### blandat kraft

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.434 | 1 | En person med massan 70 kg står på en våg i en hiss som accelererar uppåt med 1,4 m/s². Vågen mäter kraft i newton. Vad visar vågen? | En person som väger 70 kg står på en våg i en hiss. Hissen accelererar uppåt med 1,4 m/s². Vilken kraft visar vågen? |

### newton2

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.709 | 2 | Föraren och två förbipasserande puttar en bil med massan 1,2 ton i friläge med de horisontella krafterna 30 N, 50 N och 45 N åt samma håll. Bortse från friktion. Bestäm accelerationen. | En bil som väger 1,2 ton står i friläge. Tre personer puttar bilen åt samma håll. De trycker horisontellt med 30 N, 50 N och 45 N. Vilken acceleration får bilen? Bortse från friktion. |
| 4.734 | 3 | En löpare med massan 86 kg trycker ifrån i startblocken och påverkas av en resulterande kraft på 1,7 kN riktad 20° upp från marken under 0,32 s. Bestäm löparens horisontella fart efter starten. Löparen startar från stillastående och kraftsumman är konstant under de 0,32 s. | En löpare som väger 86 kg startar från stillastående i startblocken. Under 0,32 s är den resulterande kraften konstant, 1,7 kN i en riktning 20° över marken. Vilken horisontell fart har löparen efter de 0,32 s? |

### moment

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.301 | 2 | En horisontell stång kan vridas kring punkten O. Tre vertikala krafter verkar: 40 N nedåt 0,60 m till vänster om O, 30 N nedåt 0,50 m till höger och 20 N uppåt 0,40 m till höger. Bestäm det resulterande momentet kring O. | En horisontell stång kan vridas kring O. Till vänster om O verkar 40 N nedåt på avståndet 0,60 m. Till höger verkar 30 N nedåt på avståndet 0,50 m och 20 N uppåt på avståndet 0,40 m. Vilket är det resulterande momentet kring O? |
| 4.1244 | 1 | Varför är det lättare att skruva med en skruvmejsel som har ett tjockt handtag än med en som har ett tunt? | Du har två skruvmejslar, en med tjockt handtag och en med tunt. Varför är det lättare att vrida skruven med det tjocka handtaget? |

### vatsketryck

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.303 | 1 | Det totala trycket vid botten av en vätskepelare är 125 kPa och vid ytan 101 kPa. Bestäm tryckökningen från ytan till botten. | Trycket är 101 kPa vid vätskans yta och 125 kPa vid botten. Hur mycket ökar trycket från ytan till botten? |

### tryck

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.247 | 3 | En rund kolv med diametern 3,2 cm utsätts för trycket 270 kPa från vätskan på ena sidan och 101 kPa från luften på den andra. Hur stor är den resulterande kraften från trycken på båda sidor? | En rund kolv har diametern 3,2 cm. På ena sidan trycker en vätska med 270 kPa och på den andra trycker luft med 101 kPa. Hur stor blir den resulterande kraften på kolven? |

### falt

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.65 | 2 | En partikel med laddningen −7,5 nC befinner sig i ett elektriskt fält och påverkas av en elektrisk kraft på 52 µN. Hur starkt är det elektriska fältet där partikeln befinner sig? | Ett elektriskt fält påverkar en partikel med kraften 52 µN. Partikelns laddning är −7,5 nC. Hur stor är fältstyrkan vid partikeln? |

### coulomb

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.312 | 3 | Tre laddningar ligger på en rak linje: +2,0 µC till vänster, +1,0 µC i mitten och −3,0 µC till höger. Avstånden till mittladdningen är 0,20 m respektive 0,30 m. Hur stor är den resulterande elektriska kraften på mittladdningen? | Tre laddningar ligger på en rak linje. Den i mitten är +1,0 µC. Till vänster om den finns +2,0 µC på avståndet 0,20 m. Till höger finns −3,0 µC på avståndet 0,30 m. Hur stor är den resulterande elektriska kraften på laddningen i mitten? |

### sonderfall

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.8 | 2 | Vid ett sönderfall är produkternas totala vilomassa 0,002815 u lägre än före sönderfallet. Vad motsvarar masskillnaden? Förklara. Bestäm frigjord energi i MeV. Omvandla energin till J. | Vid ett radioaktivt sönderfall minskar den totala vilomassan med 0,002815 u. Vad motsvarar masskillnaden? Förklara. Hur mycket energi frigörs i MeV? Omvandla energin till J. |
| 9.8a | 1 | Vid ett sönderfall är produkternas totala vilomassa 0,002815 u lägre än före sönderfallet. Vad motsvarar masskillnaden? | Vid ett radioaktivt sönderfall minskar den totala vilomassan med 0,002815 u. Vad motsvarar masskillnaden? |
| 9.8b | 1 | Vid ett sönderfall är produkternas totala vilomassa 0,002815 u lägre än före sönderfallet. Hur mycket energi frigörs i MeV? | Vid ett radioaktivt sönderfall minskar den totala vilomassan med 0,002815 u. Hur mycket energi frigörs i MeV? |
| 9.8c | 1 | Vid ett sönderfall är produkternas totala vilomassa 0,002815 u lägre än före sönderfallet. Ett sönderfall frigör energin 2,62 MeV. Hur många J motsvarar det? | Vid ett radioaktivt sönderfall minskar den totala vilomassan med 0,002815 u. Ett sönderfall frigör energin 2,62 MeV. Hur många J motsvarar det? |
| 9.502 | 1 | Diagrammet visar antalet neutroner N och protoner Z i en kärna före och efter ett sönderfall. Vilket sönderfall visar pilen? | I figuren ser du antalet neutroner N och protoner Z i en atomkärna före och efter ett sönderfall. Vilken typ av sönderfall visar pilen? |

### aktivitet

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.146 | 1 | Aktiviteten är 600 Bq vid tiden 3,5 timmar och 300 Bq vid tiden 9,0 timmar. Bestäm halveringstiden i timmar. | Efter 3,5 timmar är aktiviteten 600 Bq. Efter 9,0 timmar är den 300 Bq. Hur lång är halveringstiden? |

### straldoser

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.170 | 1 | Vid en undersökning med ett radioaktivt ämne får patientens njurar den absorberade dosen 3,5 mGy från gammastrålning. Bestäm den ekvivalenta dosen i mSv. | Vid en undersökning får en patients njurar en absorberad dos på 3,5 mGy från gammastrålning. Hur stor är den ekvivalenta dosen? |

### newton1

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.313 | 2 | En lätt ring hålls i jämvikt av tre krafter. En kraft på 120 N pekar åt höger, ett snöre drar uppåt åt vänster i vinkeln 35° mot horisontellt och en tredje kraft pekar vertikalt nedåt. Bestäm snörkraften. | Tre krafter håller en lätt ring i jämvikt. En kraft på 120 N verkar åt höger. Ett snöre drar snett uppåt åt vänster, 35° över horisontalplanet. Den tredje kraften verkar rakt nedåt. Hur stor är spännkraften i snöret? |
| 4.1150 | 1 | I en dragkamp drar lag A åt vänster med kraften 1250 N och lag B åt höger med kraften 1180 N. Bestäm kraftresultanten på repet. | I en dragkamp drar lag A med 1250 N åt vänster. Lag B drar med 1180 N åt höger. Hur stor är den resulterande kraften på repet? |

### rorelsemangd

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.383 | 3 | En bil krockar med en vägg och studsar tillbaka. En passagerare med massan 75 kg sitter fastspänd och följer bilens rörelse, från 15 m/s framåt till 2,60 m/s bakåt på 0,15 s. Hur stor är medelkraften från bilbältet på passageraren? | En bil krockar med en vägg och studsar tillbaka. En fastspänd passagerare väger 75 kg och följer med bilen. På 0,15 s ändras passagerarens hastighet från 15 m/s framåt till 2,60 m/s bakåt. Hur stor är medelkraften från bilbältet på passageraren? |

### parallellkoppling

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.367 | 1 | I en förgrening går 2{,}0\\ \\mathrm A i den ena grenen och 1{,}5\\ \\mathrm A i den andra. Bestäm strömmen före förgreningen. | Strömmen delar sig i två grenar. I den ena går 2{,}0\\ \\mathrm A och i den andra 1{,}5\\ \\mathrm A. Hur stor är strömmen före förgreningen? |

### acceleration

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.190 | 1 | En gepard ökar farten från stillastående till 30,0 m/s på 7,00 s längs en rak bana. Bestäm medelaccelerationen. | En gepard springer längs en rak bana. På 7,00 s ökar farten från noll till 30,0 m/s. Hur stor är gepardens medelacceleration? |

### gaslagen

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.168 | 3 | Luftpelaren i en cykelpump är från början 46,0 cm lång och har trycket 101,3 kPa. Ventilen till däcket öppnas när luftens absoluta tryck når 280 kPa. Temperaturen och pumpens tvärsnittsarea antas vara konstanta. Bestäm hur långt kolven måste föras in från startläget. | Luftpelaren i en cykelpump är från början 46,0 cm lång och har trycket 101,3 kPa. Ventilen till däcket öppnas när luftens absoluta tryck når 280 kPa. Temperaturen är konstant och pumpens tvärsnittsarea är densamma hela vägen. Hur långt måste du trycka in kolven för att ventilen ska öppnas? |
| 6.185 | 3 | Diagrammet visar hur 0,020 mol ideal gas går från startvolymen 300 cm³ till slutvolymen 100 cm³ vid konstant tryck 200 kPa. Bestäm med hur många kelvin temperaturen minskar. | I diagrammet ser du hur 0,020 mol ideal gas pressas ihop från 300 cm³ till 100 cm³. Trycket är hela tiden 200 kPa. Hur många kelvin sjunker temperaturen? |

### arkimedes

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.489 | 2 | En färja med raka, vertikala sidor och arean 6,00 m × 4,00 m vid vattenytan sjunker 4,00 cm när en lastbil kör på. Bestäm lastbilens massa. | En rektangulär färja har raka, vertikala sidor. Vid vattenytan är den 6,00 m lång och 4,00 m bred. När en lastbil kör ombord sjunker färjan 4,00 cm djupare i vattnet. Hur stor är lastbilens massa? |

### newton3

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.466 | 2 | En pojke med massan 40 kg och hans pappa med massan 80 kg står på skridskor och trycker ifrån varandra. Pappan får accelerationen 0,75 m/s². Bortse från friktionen. Bestäm storleken på pojkens acceleration. | En pojke och hans pappa står på skridskor och skjuter ifrån mot varandra. Pojken väger 40 kg och pappan 80 kg. Pappans acceleration är 0,75 m/s². Hur stor är pojkens acceleration? Bortse från friktionen. |

### normalkraft

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.482 | 1 | En person i rullstol har tillsammans med rullstolen massan 72 kg och åker i en hiss som går uppåt med den konstanta farten 1,0 m/s. Bestäm normalkraften från hissgolvet på rullstolen. | En person åker hiss i sin rullstol. Personen och rullstolen väger totalt 72 kg. Hissen går uppåt med jämn fart, 1,0 m/s. Hur stor är normalkraften från hissgolvet på rullstolen? |

### strom

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.469 | 3 | I ett lysrör passerar varje sekund 3{,}8\\cdot10^{16} elektroner åt ena hållet och 1{,}2\\cdot10^{16} positiva joner med laddningen +e åt andra hållet genom ett tvärsnitt. Hur stor är strömmen? | Varje sekund passerar 3{,}8\\cdot10^{16} elektroner genom ett tvärsnitt av ett lysrör. Samtidigt passerar 1{,}2\\cdot10^{16} positiva joner åt motsatt håll. Varje jon har laddningen +e. Hur stor är strömmen? |

### vt diagram

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.357 | 1 | En boll rullar uppför en ramp, stannar och rullar sedan tillbaka. Vid vilken tidpunkt vänder bollen? | En boll rullar uppför en ramp. Den stannar och rullar tillbaka. När vänder bollen? |

### karnreaktioner

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.320 | 1 | Bor används i kärnkraftverkens styrstavar eftersom borkärnor fångar neutroner: ¹⁰₅B + ¹₀n → ⁷₃Li + X. Vilket masstal har partikeln X? | Styrstavar i kärnkraftverk kan innehålla bor. När en borkärna fångar en neutron kan följande reaktion ske. ¹⁰₅B + ¹₀n → ⁷₃Li + X. Vilket masstal har X? |

### arbete

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.785 | 1 | En blomkruka med massan 2,4 kg står på en balkong 6,5 m över marken. Hur stor lägesenergi har den i förhållande till marken? | En blomkruka väger 2,4 kg och står på en balkong 6,5 m över marken. Hur stor är krukans lägesenergi om du väljer marken som nollnivå? |

### at diagram

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.608 | 1 | Vilken enhet får arean under en graf i ett a-t-diagram, där a är i m/s² och t i s? | I ett a–t-diagram anges accelerationen i m/s² och tiden i s. Vilken enhet har arean under grafen? |

### gravitation

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.837 | 1 | Två blyklot med massorna 30 kg och 40 kg ligger så att avståndet mellan deras mittpunkter är 0,20 m. Hur stor är gravitationskraften mellan kloten? | Två blyklot väger 30 kg och 40 kg. Det är 0,20 m mellan klotens mittpunkter. Hur stor är gravitationskraften mellan kloten? |

### kollisioner

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.629 | 1 | Vagn A har massan 2,0 kg och rullar med farten 3,0 m/s mot vagn B, som har massan 4,0 kg och står stilla. Vagnarna fastnar i varandra. Hur stor är vagnarnas totala rörelsemängd efter krocken? | Vagn A väger 2,0 kg och rullar med 3,0 m/s mot vagn B. Vagn B väger 4,0 kg och står stilla. Vagnarna fastnar i varandra vid krocken. Hur stor är vagnarnas totala rörelsemängd efter krocken? |
| 5.720 | 1 | En godsvagn med massan 12 ton rullar med farten 2,0 m/s och kopplas ihop med en stillastående vagn med massan 8,0 ton. Vilken gemensam fart får vagnarna? | En godsvagn som väger 12 ton rullar med farten 2,0 m/s. Den kopplas ihop med en stillastående vagn som väger 8,0 ton. Vilken fart får vagnarna då? |
| 5.722 | 1 | En hund med massan 25 kg springer med farten 5,0 m/s och hoppar ned i en eka med massan 125 kg som ligger stilla. Vilken fart får ekan med hunden? Bortse från vattnets motstånd. | En eka som väger 125 kg ligger stilla i vattnet. En hund som väger 25 kg springer med farten 5,0 m/s och hoppar ner i ekan. Vilken fart får ekan med hunden i? Bortse från vattnets motstånd. |
| 5.724 | 1 | En astronaut med massan 75 kg svävar stilla i rymden och kastar iväg en kamera med massan 1,5 kg med farten 6,0 m/s. Vilken fart får astronauten? | En astronaut som väger 75 kg svävar stilla bredvid ett rymdskepp. Hon kastar iväg en kamera som väger 1,5 kg. Från skeppet mäts kamerans fart till 6,0 m/s. Vilken fart får astronauten sett från skeppet? |
| 5.727 | 1 | En bil med massan 1 000 kg kör med farten 15 m/s in i en stillastående bil med massan 1 500 kg. Bilarna fastnar i varandra. Vilken gemensam fart får de? | En bil som väger 1 000 kg kör i 15 m/s och krockar med en stillastående bil. Den andra bilen väger 1 500 kg. Bilarna fastnar i varandra. Vilken fart har de direkt efter krocken? |

### kraftvektorer

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.728 | 3 | Två hästar drar en timmerstock med var sin kätting. Sett ovanifrån drar den ena med 400 N riktad 30° ovanför x-axeln och den andra med 300 N riktad 20° under x-axeln. Bestäm resultantens komposanter och storlek. | Två hästar drar en timmerstock med var sin kätting. Uppifrån sett drar den ena hästen med 400 N i en riktning 30° ovanför x-axeln. Den andra drar med 300 N i en riktning 20° under x-axeln. Beräkna resultantens x- och y-komposanter. Hur stor är resultanten? |

### fission

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.462 | 1 | Figuren visar en kedjereaktion där varje klyvning ger två neutroner som var och en klyver en ny kärna. Hur många klyvningar sker i generation 4 om mönstret fortsätter? | Vid varje klyvning frigörs två neutroner. Varje neutron klyver sedan en ny kärna, som i figuren. Hur många kärnor klyvs i generation 4 om mönstret fortsätter? |

### em stralning

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.540 | 2 | Hur många gånger större energi har en röntgenfoton med våglängden 0,10 nm än en foton synligt ljus med våglängden 500 nm? | En röntgenfoton har våglängden 0,10 nm. En foton i synligt ljus har våglängden 500 nm. Hur många gånger större är röntgenfotonens energi? |

### fusion

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.749 | 2 | I stora stjärnor sker bland annat reaktionen \\[{}^{12}\\mathrm C+{}^{1}\\mathrm H\\rightarrow{}^{13}\\mathrm N+\\gamma.\\] Kol-12 har atommassan 12,000000 u, väte 1,007825 u och kväve-13 13,005739 u. Hur mycket energi frigörs? | I stora stjärnor kan följande reaktion ske. \\[{}^{12}\\mathrm C+{}^{1}\\mathrm H\\rightarrow{}^{13}\\mathrm N+\\gamma.\\] Atommassorna är 12,000000 u för kol-12, 1,007825 u för väte och 13,005739 u för kväve-13. Hur mycket energi frigörs? |

### nuklider

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.574 | 3 | Hur mycket energi krävs för att ta loss en neutron från kol-13, så att kol-12 och en fri neutron bildas? Atommassorna är 13,003355 u för kol-13 och 12,000000 u för kol-12. | Hur mycket energi behövs för att ta loss en neutron från en kol-13-kärna? Kvar blir en kol-12-kärna. Atommassan är 13,003355 u för kol-13 och 12,000000 u för kol-12. |

### lutande plan

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.1196 | 1 | Hur stor kraft längs rampen behövs för att hålla en låda med massan 35 kg stilla på en friktionsfri ramp som lutar 20°? | En låda väger 35 kg och står på en friktionsfri ramp som lutar 20°. Hur stor kraft måste du dra med längs rampen för att hålla lådan stilla? |

### blandat energi

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.753 | 3 | En kula med massan 10 g och farten 500 m/s går rakt igenom en träkloss med massan 1,0 kg som ligger stilla på is. Kulan kommer ut med farten 200 m/s. Vilken fart får klossen? | En träkloss med massan 1,0 kg ligger stilla på is. En kula som väger 10 g går rakt igenom klossen. Kulans fart är 500 m/s när den går in och 200 m/s när den kommer ut. Vilken fart får klossen? |

### kopplingar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.741 | 1 | I en leksaksbil lyser tre lampor. Amperemetern A₁ i huvudledningen visar 0,90 A och amperemetern A₂, som sitter i samma gren som L₂, visar 0,35 A. Hur stor är strömmen genom L₃? | Tre lampor lyser i en leksaksbil. I huvudledningen visar A₁ 0,90 A. I grenen med lampan L₂ visar A₂ 0,35 A. Hur stor ström går genom L₃? |
| 8.796 | 1 | I ett akvarium sitter en lampa och en liten pump. De är kopplade till ett batteri på 9,0 V tillsammans med en resistor R enligt figuren, och kretsens ersättningsresistans är 12 Ω. Hur stor ström går genom resistorn R? | I ett akvarium finns en lampa och en pump. De är kopplade till ett batteri på 9,0 V och en resistor R enligt figuren. Hela kretsen har ersättningsresistansen 12 Ω. Hur stor ström går genom R? |
| 8.802 | 2 | Instrumentbelysningen i en bil har lampan L₁ (18 Ω) i huvudledningen och tre lika lampor på 18 Ω i var sin gren. Bestäm lampkopplingens ersättningsresistans. | I en bils instrumentbelysning sitter lampan L₁ i huvudledningen. De tre andra lamporna sitter i var sin gren i en parallellkoppling. Varje lampa har resistansen 18 Ω. Vilken ersättningsresistans har de fyra lamporna? |

### effekt

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.774 | 3 | En bil med massan 1 300 kg kör uppför en backe som lutar 5,0° med den konstanta farten 20 m/s. Motståndskrafterna är tillsammans 500 N. Hur stor effekt utvecklar motorn? | En bil som väger 1 300 kg kör uppför en backe med jämn fart, 20 m/s. Backen lutar 5,0° och motståndskrafterna är totalt 500 N. Hur stor effekt utvecklar motorn? |

### varme

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 7.254 | 3 | Du har 2,5 kg vatten vid 80 °C och vill få vatten vid 35 °C genom att hälla i kallt vatten vid 10 °C. Hur mycket kallt vatten behövs? Ingen värme går förlorad. | Du har 2,5 kg vatten som är 80 °C varmt. Hur mycket vatten med temperaturen 10 °C ska du hälla i för att få 35 °C? Ingen värme går förlorad. |

### fjadrar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.1211 | 3 | En fjäder är 14,0 cm lång när den dras med kraften 1,5 N och 18,0 cm lång när den dras med kraften 3,5 N. Hur lång är fjädern utan last? | När du drar i en fjäder med kraften 1,5 N blir den 14,0 cm lång. Ökar du kraften till 3,5 N blir den 18,0 cm lång. Hur lång är fjädern utan last? |

### multimeter

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.860 | 2 | För att bestämma resistansen hos ett motstånd kopplar Sara en voltmeter över motståndet och en amperemeter i serie med det. Voltmetern visar 6,0 V och amperemetern 0,25 A. Hur stor är motståndets resistans? | Sara kopplar en voltmeter över ett motstånd och en amperemeter i serie med motståndet. Voltmetern visar 6,0 V och amperemetern visar 0,25 A. Vilken resistans har motståndet? |

### seriekoppling

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.868 | 1 | Tre resistorer är seriekopplade till ett batteri: R₁ på 10 Ω, R₂ på 20 Ω och R₃ på 30 Ω. Över vilken resistor är spänningen störst? | Tre resistorer är kopplade i serie till ett batteri. R₁ är 10 Ω, R₂ är 20 Ω och R₃ är 30 Ω. Över vilken resistor är spänningen störst? |

### kretsar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.881 | 1 | Figuren visar fyra trådar av samma metall. De långa trådarna är dubbelt så långa som de korta, och de tjocka har större tvärsnittsarea än de tunna. Vilken tråd har minst resistans? | De fyra trådarna är av samma metall. De långa trådarna är dubbelt så långa som de korta. De tjocka trådarna har större tvärsnittsarea än de tunna. Vilken tråd har minst resistans? |

### st diagram

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.883 | 1 | Ella går med konstant fart i 4 s och står sedan stilla i 4 s. Vilket s–t-diagram visar Ellas promenad? | Ella går i jämn fart i 4 s. Sedan står hon stilla i 4 s. Vilket s–t-diagram passar till hennes promenad? |

### fyra krafterna

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.799 | 1 | Av de fyra fundamentala krafterna är det bara två som du märker direkt i vardagen, till exempel när du går, lyfter något eller tänder en lampa. Vilka två? | När du går, lyfter något eller tänder en lampa märker du av två av de fyra fundamentala krafterna. Vilka två? |
| 9.889 | 1 | Förr trodde man att elektriska och magnetiska krafter var två olika saker. I dag vet man att en elektrisk ström ger ett magnetfält och att en magnet som rör sig kan ge en ström. Hur räknas de i dag bland de fyra fundamentala krafterna? | Elektrisk ström kan skapa ett magnetfält. En magnet som rör sig kan i sin tur ge upphov till en ström. Hur hör elektriska och magnetiska krafter ihop med de fyra fundamentala krafterna? |

### medicinska metoder

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.806 | 1 | När tandläkaren ska ta en röntgenbild av dina tänder lägger hen ett tungt förkläde över din bröstkorg och mage. Förklädet innehåller bly. Varför? | Vid en tandröntgen får du ibland ett tungt förkläde över bröstet och magen. Varför innehåller förklädet bly? |

### enheter

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.400 | 2 | Tim har glömt formeln för sträckan som ett föremål rör sig från stillastående med konstant acceleration a under tiden t. Vilken av formlerna kan vara rätt, om man bara ser på enheterna? | Ett föremål startar från stillastående och har konstant acceleration a under tiden t. Tim vill räkna ut sträckan men har glömt formeln. Vilken formel kan stämma om du bara tittar på enheterna? |

### standardmodellen

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.858 | 1 | Fusionen i solen ger enorma mängder neutriner. Varje sekund går ungefär 65 miljarder neutriner från solen genom varje kvadratcentimeter av din kropp. Ändå märker du ingenting. Varför? | Varje sekund passerar ungefär 65 miljarder neutriner från solen genom varje kvadratcentimeter av din kropp. De bildas vid fusion i solen. Varför märker du inte att de passerar? |

### stralning materia

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 9.871 | 1 | En liten gammakälla sänder ut strålning åt alla håll. En detektor registrerar mycket mindre strålning på 2 m avstånd än på 1 m, fast luften nästan inte stoppar gammastrålning. Varför? | En gammakälla strålar åt alla håll. När du flyttar en detektor från 1 m till 2 m från källan registrerar den mycket mindre strålning. Varför blir det så trots att luften knappt stoppar någon gammastrålning? |

### potential

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.915 | 2 | Diagrammet visar potentialen när man går ett varv runt en krets: från batteriets minuspol, genom batteriet, genom resistorerna R₁ och R₂ och tillbaka till minuspolen. R₁ är 20 Ω. Hur stor är resistansen R₂? | Följ potentialen i diagrammet. Börja vid minuspolen, gå genom batteriet och sedan genom R₁ och R₂ tillbaka till minuspolen. R₁ är 20 Ω. Hur stor är resistansen R₂? |

### rorelseenergi

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.866 | 1 | Graferna A–D visar fyra förslag på hur rörelseenergin E_k hos en boll beror på bollens fart v. Vilken graf visar sambandet rätt? | En boll har farten v och rörelseenergin E_k. Vilken av graferna A–D visar hur rörelseenergin beror på farten? |

### friktion

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.1438 | 1 | Samma tegelsten dras med konstant fart över ett golv, först på sin stora sida och sedan på en smalare sida. Hur ändras glidfriktionen? | Du drar en tegelsten över golvet med konstant fart. Först ligger den på sin största sida, sedan på en smalare sida. Hur ändras glidfriktionen när du vänder på stenen? |

### laddning

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 8.979 | 1 | När en tankbil lastar eller lossar bränsle kopplas den först till marken med en kabel. Varför gör man det? | Innan man fyller eller tömmer en tankbil med bränsle kopplar man en kabel mellan tankbilen och marken. Varför behövs kabeln? |

### fasandring

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 7.280 | 1 | I en bastu slår någon 0,30 kg vatten på de heta stenarna, och allt vatten blir ånga. Räkna bara med energin som behövs när vattnet förångas. Hur mycket energi tar vattnet från stenarna? | Du häller 0,30 kg vatten på de heta stenarna i en bastu. Allt vatten blir ånga. Hur mycket energi tar vattnet från stenarna för själva förångningen? |


## Fy2

### kast

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 1.26 | 3 | En boll kastas från marken med farten 24 m/s i vinkeln 40° mot en vertikal vägg som står 26 m bort. På vilken höjd träffar bollen väggen, och är den på väg uppåt eller nedåt då? | En boll kastas från marken mot en vertikal vägg 26 m bort. Bollen lämnar marken med farten 24 m/s och vinkeln 40° över horisontalplanet. Hur högt upp på väggen träffar bollen? Är den då på väg upp eller ner? |
| 1.29 | 5 | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Skriv upp var flakets bakre och främre kant befinner sig efter tiden T. Inom vilket intervall måste bollens utgångsfart ligga för att den ska landa på flaket? | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Ange läget för flakets bakre och främre kant efter tiden T. Mellan vilka två värden måste bollens utgångsfart ligga för att den ska landa på flaket? |
| 1.29a | 4 | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Skriv upp var flakets bakre och främre kant befinner sig efter tiden T. | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Ange läget för flakets bakre och främre kant efter tiden T. |
| 1.29b | 5 | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Inom vilket intervall måste bollens utgångsfart ligga för att den ska landa på flaket? | En boll kastas i vinkeln 45° från samma höjd som ett lastflak. Flaket är 2,8 m långt och dess bakre kant är 7,0 m framför kastpunkten i kastögonblicket. Lastbilen kör bort från kastaren med den konstanta farten 5,0 m/s. Mellan vilka två värden måste bollens utgångsfart ligga för att den ska landa på flaket? |

### svangningar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.25 | 3 | En kloss med massan 0,60 kg svänger friktionsfritt i en fjäder med k=150 N/m och amplituden 10 cm. Bestäm farten när elongationen är 6,0 cm. | En kloss med massan 0,60 kg svänger utan friktion i en fjäder med k=150 N/m. Amplituden är 10 cm. Vilken fart har klossen när den är 6,0 cm från jämviktsläget? |

### vagrorelser

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.68 | 3 | En vattenvåg går snett från ett område där våghastigheten är 0,40 m/s till ett område där den är 0,25 m/s. Infallsvinkeln mot normalen är 35°. Bestäm brytningsvinkeln. | En vattenvåg går från ett område där farten är 0,40 m/s till ett där den är 0,25 m/s. Infallsvinkeln är 35° mot normalen. Hur stor är brytningsvinkeln? |

### interferens

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.85 | 3 | Två högtalare sänder samma ton i fas. Till punkten P är avstånden 4,10 m respektive 4,60 m. I P hörs ett minimum, och detta är det första minimum som fås när man går från mittlinjen mot P. Bestäm tonens frekvens. | Två högtalare sänder samma ton i fas. Du går från mittlinjen till det första ljudminimumet i punkten P. Där är det 4,10 m till den ena högtalaren och 4,60 m till den andra. Vilken frekvens har tonen? |

### ljudvagor

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.93 | 3 | I ett resonansrör med vatten i ena änden får man två på varandra följande resonanser när luftpelaren är 18,5 cm respektive 55,5 cm. Bestäm ljudets våglängd och frekvens. | I ett resonansrör med vatten i ena änden ändrar du luftpelarens längd. Du får resonans vid 18,5 cm och nästa gång vid 55,5 cm. Vilken våglängd och frekvens har ljudet? |
| 2.368 | 1 | Ett 1,36 m långt plaströr, öppet i båda ändar, hålls ut i kraftig blåst och ger en dov ton. Vilken frekvens har grundtonen om ljudets hastighet är 338 m/s? | När det blåser över ett 1,36 m långt plaströr hörs en dov ton. Röret är öppet i båda ändarna. Vilken frekvens har grundtonen om ljudets fart är 338 m/s? |

### ljud horsel

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.109 | 1 | En infraljudsvåg har frekvensen 8,0 Hz och utbreder sig med 340 m/s i luft. Bestäm våglängden. | Infraljud med frekvensen 8,0 Hz färdas genom luft med farten 340 m/s. Vilken våglängd har ljudet? |

### vaxelstrom

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.32 | 3 | En vattenkokare är märkt 230 V och 2000 W. Bestäm strömmen genom kokaren. Bestäm värmeslingans resistans. Hur lång tid tar det att värma 1,2 liter vatten från 20 °C till 100 °C om 85 % av den tillförda energin går till vattnet? | En vattenkokare är märkt 230 V och 2000 W. Hur stor ström går genom kokaren och vilken resistans har värmeslingan? Av elenergin går 85 % till att värma vattnet. Hur lång tid tar det att värma 1,2 liter från 20 °C till 100 °C? |
| 3.401 | 1 | En platt spole med arean 0,10 m² och 1 000 varv roterar med 60 varv/s i ett magnetfält med flödestätheten 0,20 T. Bestäm toppvärdet av den inducerade spänningen. | En spole med 1 000 varv har arean 0,10 m². Den roterar 60 varv per sekund i ett magnetfält på 0,20 T. Rotationsaxeln är vinkelrät mot fältet. Vilket toppvärde har den inducerade spänningen? |
| 3.407 | 2 | En kvadratisk spole med sidan 2,80 cm och 28 varv roterar i ett magnetfält med flödestätheten 1,25 T. Spolen har resistansen 0,780 Ω och utgör en sluten krets. Den roterar 90° på 0,335 s med konstant vinkelhastighet. Bestäm spänningens toppvärde. Beräkna spänningens effektivvärde. Bestäm strömmens toppvärde. Beräkna strömmens effektivvärde. | En kvadratisk spole har sidan 2,80 cm och 28 varv. Den bildar en sluten krets med resistansen 0,780 Ω. Spolen roterar med konstant vinkelhastighet i ett magnetfält på 1,25 T. Det tar 0,335 s att vrida spolen 90°. Vilket toppvärde har spänningen? Beräkna spänningens effektivvärde. Hur stor är strömmen som mest? Beräkna strömmens effektivvärde. |
| 3.407a | 2 | En kvadratisk spole med sidan 2,80 cm och 28 varv roterar i ett magnetfält med flödestätheten 1,25 T. Spolen har resistansen 0,780 Ω och utgör en sluten krets. Den roterar 90° på 0,335 s med konstant vinkelhastighet. Bestäm spänningens toppvärde. | En kvadratisk spole har sidan 2,80 cm och 28 varv. Den bildar en sluten krets med resistansen 0,780 Ω. Spolen roterar med konstant vinkelhastighet i ett magnetfält på 1,25 T. Det tar 0,335 s att vrida spolen 90°. Vilket toppvärde har spänningen? |
| 3.407b | 1 | En kvadratisk spole med sidan 2,80 cm och 28 varv roterar i ett magnetfält med flödestätheten 1,25 T. Spolen har resistansen 0,780 Ω och utgör en sluten krets. Den roterar 90° på 0,335 s med konstant vinkelhastighet. Spänningens toppvärde är 0,129 V. Beräkna spänningens effektivvärde. | En kvadratisk spole har sidan 2,80 cm och 28 varv. Den bildar en sluten krets med resistansen 0,780 Ω. Spolen roterar med konstant vinkelhastighet i ett magnetfält på 1,25 T. Det tar 0,335 s att vrida spolen 90°. Spänningens toppvärde är 0,129 V. Beräkna spänningens effektivvärde. |
| 3.407c | 1 | En kvadratisk spole med sidan 2,80 cm och 28 varv roterar i ett magnetfält med flödestätheten 1,25 T. Spolen har resistansen 0,780 Ω och utgör en sluten krets. Den roterar 90° på 0,335 s med konstant vinkelhastighet. Spänningens toppvärde är 0,129 V. Bestäm strömmens toppvärde. | En kvadratisk spole har sidan 2,80 cm och 28 varv. Den bildar en sluten krets med resistansen 0,780 Ω. Spolen roterar med konstant vinkelhastighet i ett magnetfält på 1,25 T. Det tar 0,335 s att vrida spolen 90°. Spänningens toppvärde är 0,129 V. Hur stor är strömmen som mest? |
| 3.407d | 1 | En kvadratisk spole med sidan 2,80 cm och 28 varv roterar i ett magnetfält med flödestätheten 1,25 T. Spolen har resistansen 0,780 Ω och utgör en sluten krets. Den roterar 90° på 0,335 s med konstant vinkelhastighet. Strömmens toppvärde är 0,165 A. Beräkna strömmens effektivvärde. | En kvadratisk spole har sidan 2,80 cm och 28 varv. Den bildar en sluten krets med resistansen 0,780 Ω. Spolen roterar med konstant vinkelhastighet i ett magnetfält på 1,25 T. Det tar 0,335 s att vrida spolen 90°. Strömmens toppvärde är 0,165 A. Beräkna strömmens effektivvärde. |

### orsted

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.367 | 1 | Hur stor ström krävs i en lång rak ledare för att flödestätheten ska vara 50 µT på avståndet 12 cm? | På 12 cm avstånd från en lång rak ledare är den magnetiska flödestätheten 50 µT. Hur stor ström går genom ledaren? |

### ljus partikelstrom

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.29 | 3 | En foton har våglängden 550 nm. Bestäm fotonens rörelsemängd. En laser med effekten 2,0 W sänder sådana fotoner mot en yta som absorberar allt ljus. Hur stor kraft trycker ljuset på ytan? | Hur stor rörelsemängd har en foton med våglängden 550 nm? En laser med effekten 2,0 W sänder sådana fotoner mot en yta som tar upp allt ljus. Hur stor kraft utövar ljuset på ytan? |

### tidsdilatation

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.61 | 2 | En observatör på jorden mäter ett tidsintervall som är dubbelt så långt som egentiden ombord på ett snabbt skepp. Bestäm skeppets fart som andel av ljushastigheten c. | Två händelser sker på samma plats ombord på ett rymdskepp. Från jorden mäter man dubbelt så lång tid mellan händelserna som ombord. Hur stor del av ljushastigheten c är skeppets fart? |
| 6.306 | 1 | Ett flygplan har farten 300 m/s relativt marken. Varför är tidsskillnaden på grund av farten så liten att den är svår att mäta med vanliga klockor? | Ett flygplan har farten 300 m/s i förhållande till marken. Varför märks tidsskillnaden mellan planet och marken så lite på vanliga klockor? |
| 6.367 | 1 | En astronaut i ett rymdskepp som rör sig snabbt förbi jorden mäter att hon kokar ägg i 10 minuter. Från jorden mäts hur länge äggkokningen pågår. Vilket värde kan man få från jorden? | En astronaut kokar ägg medan hennes rymdskepp passerar jorden med hög fart. Enligt klockan ombord tar det 10 minuter. Vilken tid kan man mäta på jorden för samma äggkokning? |

### cirkel

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 1.87 | 1 | En provkapsel i en centrifug rör sig med farten 32 m/s i en cirkel med radien 2,4 m. Bestäm centripetalaccelerationen. | En provkapsel rör sig i en cirkel i en centrifug. Farten är 32 m/s och radien är 2,4 m. Hur stor är kapselns centripetalacceleration? |

### fjadrar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.462 | 3 | En kloss med massan 0,50 kg pressas mot en horisontell fjäder (100 N/m) så att den trycks ihop 0,20 m och släpps. Klossen glider 1,00 m från startpunkten innan den stannar. Bestäm friktionstalet. | Du trycker en kloss som väger 0,50 kg mot en horisontell fjäder med fjäderkonstanten 100 N/m. När fjädern är hoptryckt 0,20 m släpper du klossen. Den glider totalt 1,00 m innan den stannar. Hur stort är glidfriktionstalet? |

### induktion ledare

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.133 | 1 | En rak ledare med längden 0,25 m rör sig vinkelrätt mot ett homogent magnetfält 0,8 T med farten 3 m/s. Bestäm den inducerade spänningen mellan ledarens ändar. | En rak ledare är 0,25 m lång och rör sig med farten 3 m/s i ett homogent magnetfält på 0,8 T. Ledaren, rörelseriktningen och magnetfältet är vinkelräta mot varandra. Hur stor spänning induceras mellan ledarens ändar? |
| 3.134 | 1 | En metallstav som är 0,4 m lång dras med farten 5 m/s genom ett homogent magnetfält på 0,45 T. Staven, rörelsen och fältet är vinkelräta mot varandra. Bestäm den inducerade spänningen mellan stavens ändar. | En metallstav är 0,4 m lång och dras med farten 5 m/s genom ett homogent magnetfält på 0,45 T. Staven, rörelseriktningen och fältet är vinkelräta mot varandra. Hur stor spänning induceras mellan stavens ändar? |
| 3.500 | 1 | En 0,20 m lång metallstav glider på två skenor med farten 3,0 m/s vinkelrätt mot ett magnetfält på 0,50 T. Hur stor spänning induceras i staven? | En metallstav är 0,20 m lång och glider på två skenor med farten 3,0 m/s. Magnetfältet är 0,50 T och riktat vinkelrätt mot skenornas plan. Hur stor spänning induceras i staven? |
| 3.516 | 1 | En metallstav rör sig åt höger med 3,0 m/s i ett magnetfält på 0,40 T, riktat in i bilden. Spänningen mellan stavens ändar P och Q är 0,18 V. Hur lång är staven? | En metallstav rör sig åt höger med farten 3,0 m/s. Magnetfältet är 0,40 T och riktat in i bilden. Mellan stavens ändar P och Q är spänningen 0,18 V. Hur lång är staven? |

### induktion

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.200 | 1 | En sluten slinga ligger stilla i ett yttre magnetfält som är riktat ut ur bilden och minskar. Mira säger: ”Den inducerade strömmen skapar alltid ett fält åt motsatt håll mot det yttre fältet.” Vilket påstående om slingans magnetfält stämmer här? | En sluten slinga ligger stilla i ett magnetfält. Fältet är riktat ut ur bilden och blir svagare. Mira säger att den inducerade strömmen alltid skapar ett magnetfält åt motsatt håll mot det yttre fältet. Vilket påstående stämmer här? |
| 3.531 | 3 | En sluten slinga förs helt igenom magnetfältet med konstant fart 0,50 m/s. Slingans bredd i rörelseriktningen är 0,20 m. Fältområdet är 0,60 m brett och fältet är konstant. Under hur lång tid totalt induceras spänning runt slingan, från att den börjar gå in tills den har lämnat området? | En sluten slinga förs helt igenom magnetfältet med konstant fart 0,50 m/s. Slingans bredd i rörelseriktningen är 0,20 m. Fältområdet är 0,60 m brett och fältet är konstant. Hur lång är den totala tid då det induceras en spänning i slingan under passagen? |
| 3.625 | 2 | En kvadratisk spole med sidan 10 cm och 20 varv ligger helt inne i ett magnetfält på 0,50 T, vinkelrätt mot fältet. Spolen dras ut ur fältet på 0,40 s. Hur stor är den inducerade medelspänningen? | En kvadratisk spole har sidan 10 cm och 20 varv. Hela spolen ligger i ett magnetfält på 0,50 T. Fältet är vinkelrätt mot spolens plan. Du drar ut spolen helt på 0,40 s. Hur stor är den inducerade medelspänningen? |

### jordens magnetfalt

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.110 | 2 | På en plats är jordens magnetfält 48 μT och inklinationen 70°, det vill säga fältet lutar 70° nedåt under horisontalplanet. Bestäm fältets horisontella och vertikala komposant. | Jordens magnetfält är 48 μT och lutar 70° nedåt från horisontalplanet. Hur stora är fältets horisontella och vertikala komposanter? |

### elektriska falt

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.355 | 3 | En kula med massan 5,0 g hänger i ett snöre i ett horisontellt elektriskt fält med styrkan 1{,}0\\cdot10^5 N/C. Snöret bildar vinkeln 20° med lodlinjen. Bestäm kulans laddning. | En kula som väger 5,0 g hänger i ett snöre. Ett horisontellt elektriskt fält med styrkan 1{,}0\\cdot10^5 N/C får snöret att luta 20° från lodlinjen. Hur stor är kulans laddning? |

### laddade partiklar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.57 | 1 | I en masspektrometer rör sig en enkeljoniserad jon med massan 3,32·10 −26 kg och farten 1,5·10 5 m/s vinkelrätt mot ett magnetfält på 0,45 T. Jonen är positiv. Bestäm radien hos jonens cirkelbana. | En positiv jon i en masspektrometer har laddningen +e och massan 3,32·10 −26 kg. Den rör sig med farten 1,5·10 5 m/s vinkelrätt mot ett magnetfält på 0,45 T. Vilken radie har jonens cirkelbana? |
| 3.317 | 3 | En proton med farten 2{,}4\\cdot10^6 m/s rör sig i vinkeln \\alpha mot ett magnetfält med flödestätheten 2,5 T och påverkas av kraften 4{,}8\\cdot10^{-13} N. Bestäm \\alpha. | En proton rör sig med farten 2{,}4\\cdot10^6 m/s i ett magnetfält på 2,5 T. Den magnetiska kraften är 4{,}8\\cdot10^{-13} N. Hur stor är den spetsiga vinkeln \\alpha mellan hastigheten och fältet? |
| 3.333 | 3 | En heliumjon med laddningen +2e och massan 6{,}64\\cdot10^{-27} kg accelereras från stillastående med spänningen 2,7 kV och skickas vinkelrätt in i ett magnetfält med flödestätheten 0,340 T. Vilken fart får jonen? Hur stor blir banradien? Hur lång tid tar ett varv? | En heliumjon har laddningen +2e och massan 6{,}64\\cdot10^{-27} kg. Den accelereras från stillastående genom spänningen 2,7 kV. Sedan går den vinkelrätt in i ett magnetfält på 0,340 T. Vilken fart får jonen? Hur stor blir radien i jonens cirkelbana? Hur lång tid tar ett varv? |
| 3.333a | 2 | En heliumjon med laddningen +2e och massan 6{,}64\\cdot10^{-27} kg accelereras från stillastående med spänningen 2,7 kV och skickas vinkelrätt in i ett magnetfält med flödestätheten 0,340 T. Vilken fart får jonen? | En heliumjon har laddningen +2e och massan 6{,}64\\cdot10^{-27} kg. Den accelereras från stillastående genom spänningen 2,7 kV. Sedan går den vinkelrätt in i ett magnetfält på 0,340 T. Vilken fart får jonen? |
| 3.333b | 3 | En heliumjon med laddningen +2e och massan 6{,}64\\cdot10^{-27} kg accelereras från stillastående med spänningen 2,7 kV och skickas vinkelrätt in i ett magnetfält med flödestätheten 0,340 T. Jonens fart är 5{,}1\\cdot10^5 m/s. Hur stor blir banradien? | En heliumjon har laddningen +2e och massan 6{,}64\\cdot10^{-27} kg. Den accelereras från stillastående genom spänningen 2,7 kV. Sedan går den vinkelrätt in i ett magnetfält på 0,340 T. Jonens fart är 5{,}1\\cdot10^5 m/s. Hur stor blir radien i jonens cirkelbana? |
| 3.333c | 3 | En heliumjon med laddningen +2e och massan 6{,}64\\cdot10^{-27} kg accelereras från stillastående med spänningen 2,7 kV och skickas vinkelrätt in i ett magnetfält med flödestätheten 0,340 T. Hur lång tid tar ett varv? | En heliumjon har laddningen +2e och massan 6{,}64\\cdot10^{-27} kg. Den accelereras från stillastående genom spänningen 2,7 kV. Sedan går den vinkelrätt in i ett magnetfält på 0,340 T. Hur lång tid tar ett varv? |

### staende vagor

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.388 | 2 | En 1,6 m lång sträng sätts i svängning med en vibrator med frekvensen 120 Hz. Den stående vågen har fyra bukar. Ange våglängden. Med vilken hastighet utbreder sig vågen i strängen? Frekvensen ändras så att vågen får fem bukar. Vilken är den nya frekvensen? | En vibrator får en 1,6 m lång sträng att svänga med frekvensen 120 Hz. Den stående vågen har fyra bukar. Ange våglängden. Hur snabbt rör sig vågorna längs strängen? Frekvensen ändras så att vågen får fem bukar. Vilken är den nya frekvensen? |
| 2.388a | 1 | En 1,6 m lång sträng sätts i svängning med en vibrator med frekvensen 120 Hz. Den stående vågen har fyra bukar. Ange våglängden. | En vibrator får en 1,6 m lång sträng att svänga med frekvensen 120 Hz. Den stående vågen har fyra bukar. Ange våglängden. |
| 2.388b | 1 | En 1,6 m lång sträng sätts i svängning med en vibrator med frekvensen 120 Hz. Den stående vågen har fyra bukar. Våglängden är 0,80 m. Med vilken hastighet utbreder sig vågen i strängen? | En vibrator får en 1,6 m lång sträng att svänga med frekvensen 120 Hz. Den stående vågen har fyra bukar. Våglängden är 0,80 m. Hur snabbt rör sig vågorna längs strängen? |
| 2.388c | 2 | En 1,6 m lång sträng sätts i svängning med en vibrator med frekvensen 120 Hz. Den stående vågen har fyra bukar. Våghastigheten är 96 m/s. Frekvensen ändras så att vågen får fem bukar. Vilken är den nya frekvensen? | En vibrator får en 1,6 m lång sträng att svänga med frekvensen 120 Hz. Den stående vågen har fyra bukar. Våghastigheten är 96 m/s. Frekvensen ändras så att vågen får fem bukar. Vilken är den nya frekvensen? |
| 2.400 | 3 | En 1,60 m lång tråd fäst i båda ändar har två på varandra följande resonansfrekvenser, 780 Hz och 1 040 Hz. Bestäm grundtonens frekvens. | En 1,60 m lång tråd är fast i båda ändarna. Två resonansfrekvenser är 780 Hz och 1 040 Hz. Det finns ingen resonansfrekvens mellan dem. Vilken frekvens har grundtonen? |

### spolar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.301 | 1 | En lång solenoid är 0,30 m lång, har 600 varv och leder strömmen 2,5 A. Bestäm magnetfältet inuti spolen i mT. | En lång, smal solenoid är 0,30 m lång och har 600 varv. Strömmen genom spolen är 2,5 A. Hur stor är den magnetiska flödestätheten mitt i spolen? |
| 3.387 | 3 | Jasmine lindar 30 varv tätt i ett lager koppartråd med diametern 1,0 mm runt en 75 mm lång järnspik, så att spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor flödestäthet bör hon mäta mitt i spolen om spiken tas bort? Hur stor relativ permeabilitet har spiken? Hon drar isär de 30 varven så att de täcker hela spiken. Hur stor blir flödestätheten nu? Hon lindar i stället tråden tätt i ett lager längs hela spiken. Strömmen är fortfarande 2,8 A. Hur stor blir flödestätheten? | Jasmine lindar en koppartråd 30 varv runt en 75 mm lång järnspik. Tråden har diametern 1,0 mm. Varven ligger tätt i ett enda lager, så spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor flödestäthet bör hon mäta mitt i spolen om spiken tas bort? Hur stor relativ permeabilitet har spiken? Hon drar isär de 30 varven så att de täcker hela spiken. Hur stor blir flödestätheten nu? Hon lindar i stället tråden tätt i ett lager längs hela spiken. Strömmen är fortfarande 2,8 A. Hur stor blir flödestätheten? |
| 3.387a | 1 | Jasmine lindar 30 varv tätt i ett lager koppartråd med diametern 1,0 mm runt en 75 mm lång järnspik, så att spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor flödestäthet bör hon mäta mitt i spolen om spiken tas bort? | Jasmine lindar en koppartråd 30 varv runt en 75 mm lång järnspik. Tråden har diametern 1,0 mm. Varven ligger tätt i ett enda lager, så spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor flödestäthet bör hon mäta mitt i spolen om spiken tas bort? |
| 3.387b | 2 | Jasmine lindar 30 varv tätt i ett lager koppartråd med diametern 1,0 mm runt en 75 mm lång järnspik, så att spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor relativ permeabilitet har spiken? | Jasmine lindar en koppartråd 30 varv runt en 75 mm lång järnspik. Tråden har diametern 1,0 mm. Varven ligger tätt i ett enda lager, så spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hur stor relativ permeabilitet har spiken? |
| 3.387c | 3 | Jasmine lindar 30 varv tätt i ett lager koppartråd med diametern 1,0 mm runt en 75 mm lång järnspik, så att spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hon drar isär de 30 varven så att de täcker hela spiken. Hur stor blir flödestätheten nu? | Jasmine lindar en koppartråd 30 varv runt en 75 mm lång järnspik. Tråden har diametern 1,0 mm. Varven ligger tätt i ett enda lager, så spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hon drar isär de 30 varven så att de täcker hela spiken. Hur stor blir flödestätheten nu? |
| 3.387d | 3 | Jasmine lindar 30 varv tätt i ett lager koppartråd med diametern 1,0 mm runt en 75 mm lång järnspik, så att spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hon lindar i stället tråden tätt i ett lager längs hela spiken. Strömmen är fortfarande 2,8 A. Hur stor blir flödestätheten? | Jasmine lindar en koppartråd 30 varv runt en 75 mm lång järnspik. Tråden har diametern 1,0 mm. Varven ligger tätt i ett enda lager, så spolen blir 30 mm lång. Strömmen är 2,8 A. Med spiken i spolen mäter hon flödestätheten 28 mT. Hon lindar i stället tråden tätt i ett lager längs hela spiken. Strömmen är fortfarande 2,8 A. Hur stor blir flödestätheten? |

### kosmologi

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.306 | 1 | Vad händer på lång sikt med avståndet mellan två galaxgrupper som följer universums expansion och inte är bundna till varandra av gravitationen? | Två galaxgrupper följer universums expansion. Gravitationen binder dem inte till varandra. Vad händer med avståndet mellan dem på lång sikt? |

### vagrorelselara

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.432 | 3 | Laserljus med våglängden 633 nm belyser en dubbelspalt. Interferensmönstret på en skärm 3,0 m bort består av 11 maximum som tillsammans har bredden 52 mm (från första till sista maximum). Bestäm spaltavståndet. | En laser med våglängden 633 nm lyser genom en dubbelspalt. På en skärm 3,0 m bort ser du 11 ljusa band i följd. Det är 52 mm mellan mitten av det första och mitten av det sista bandet. Hur långt är det mellan spalterna? |

### temperaturstralning

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.455 | 3 | Ett tunt kopparrör med diametern 2,0 cm har en yttemperatur som är 40 °C högre än luften runt omkring, som har temperaturen 22 °C. Emissionstalet är 0,12. Hur stor är strålningsförlusten per meter rör? | Luften runt ett tunt kopparrör är 22 °C. Rörets yta är 40 °C varmare än luften. Diametern är 2,0 cm och emissionstalet är 0,12. Hur stor effekt förlorar röret genom strålning per meter? |

### straloptik

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.376 | 3 | Två signaler sänds samtidigt mellan två städer 400,0 km från varandra, den ena genom luft och den andra genom en optisk fiber. Signalen genom luften kommer fram 0,77 ms före den genom fibern. Vilket brytningsindex har fibern? | Två signaler skickas samtidigt mellan två städer som ligger 400,0 km från varandra. Den ena går genom luft och kommer fram 0,77 ms före den andra, som går genom en optisk fiber. Vilket brytningsindex har fibern? Räkna med att signalerna går lika långt. |

### pendlar

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 2.490 | 2 | En klätterlina med karbinhakar i änden hänger från toppen av en klättervägg och svänger en hel gång på 6,5 s. Hur hög är väggen? | En klätterlina hänger från toppen av en klättervägg och når precis ner till golvet. Karbinhakarna i änden svänger som en pendel. En hel svängning tar 6,5 s. Hur hög är väggen? |

### vaxelstrom spole kondensator

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.428 | 3 | En spole ansluts till en växelspänning med frekvensen 1,0 kHz. Spänningen över spolen är 5,0 V och strömmen 20 mA (effektivvärden). Spolens resistans kan försummas. Bestäm induktansen. | En spole ansluts till en växelspänning med frekvensen 1,0 kHz. Spänningen över spolen är 5,0 V och strömmen 20 mA (effektivvärden). Hur stor är spolens induktans? Bortse från spolens resistans. |
| 3.593 | 3 | Vid en viss frekvens har komponenterna i en seriekrets resistansen 12 Ω, den induktiva reaktansen 21 Ω och den kapacitiva reaktansen 16 Ω. Spänningens effektivvärde är 26 V. Bestäm strömmens effektivvärde. | En seriekrets har resistansen 12 Ω. Vid den aktuella frekvensen är den induktiva reaktansen 21 Ω och den kapacitiva reaktansen 16 Ω. Spänningens effektivvärde är 26 V. Vilket effektivvärde har strömmen? |
| 3.648 | 1 | En spole har en liten resistans i lindningen. Den kopplas först till ett batteri på 6,0 V och sedan till en växelspänning med effektivvärdet 6,0 V och frekvensen 50 Hz. I vilken krets blir strömmen störst? | En spole har liten resistans. Du kopplar den först till ett batteri på 6,0 V och sedan till en växelspänning på 50 Hz med effektivvärdet 6,0 V. I vilken krets blir strömmen störst? |

### exoplaneter

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.382 | 3 | Keplers tredje lag i solenheter: T^2=\\dfrac{a^3}{M}, med T i år, a i AU och M i solmassor. En planet kretsar på avståndet 0,25 AU runt en röd dvärg med massan 0,50 solmassor. Bestäm omloppstiden. | För en planet gäller T^2=\\dfrac{a^3}{M}. Här är T omloppstiden i år, a avståndet i AU och M stjärnans massa i solmassor. En planet kretsar 0,25 AU från en röd dvärg med massan 0,50 solmassor. Hur lång är planetens omloppstid? |

### langdkontraktion

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.339 | 1 | En astronaut färdas med farten 0{,}9c relativt jorden och mäter sitt eget rymdskepp med ett måttband. Vad visar astronautens mätning? | Ett rymdskepp har farten 0{,}9c i förhållande till jorden. En astronaut ombord mäter skeppets längd med ett måttband. Vilken längd mäter astronauten? |

### relativistisk energi

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 6.348 | 1 | När 1,0 kg uran klyvs är produkternas totala vilomassa mindre än den ursprungliga vilomassan. Hur mycket energi frigörs? | Vid klyvning av 1,0 kg uran minskar den totala vilomassan. Figuren visar hur mycket den minskar. Hur mycket energi frigörs? |

### farg ljusstyrka

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.410 | 1 | Den lodräta axeln visar luminositet i solluminositeter. För varje steg uppåt mellan två vågräta rutlinjer blir värdet tio gånger så stort. De små prickarna i diagrammet är verkliga stjärnor. Vilken luminositet har stjärna S? | Den vertikala axeln visar stjärnornas luminositet jämfört med solens. Värdet blir tio gånger så stort för varje rutlinje uppåt. De små prickarna i diagrammet är verkliga stjärnor. Vilken luminositet har stjärna S om solens luminositet sätts till 1? |

### magnituder

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.424 | 1 | En mörk natt kan du utan kikare se stjärnor med apparent magnitud upp till ungefär +6. Kan du då se en stjärna med apparent magnitud +8? | Utan kikare kan du en mörk natt se stjärnor med apparent magnitud upp till ungefär +6. Kan du då se en stjärna med apparent magnitud +8? |

### stjarnornas utveckling

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.444 | 1 | Figuren är ett HR-diagram med de vanligaste områdena markerade. De små prickarna i diagrammet är verkliga stjärnor. I vilket område hamnar solen när den har stött bort sina yttre lager och fusionen har upphört? | I HR-diagrammet är de vanligaste grupperna av stjärnor markerade. De små prickarna i diagrammet är verkliga stjärnor. Var i diagrammet hamnar solen när den har stött bort sina yttre lager och fusionen har upphört? |

### avstandsmatning

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 5.482 | 3 | Proxima Centauri har parallaxen 0,768 bågsekunder. Rymdsonden Voyager 1 färdas med ungefär 17 km/s. Hur många ljusår bort ligger Proxima Centauri, och hur många år skulle en sond med samma konstanta fart behöva för att färdas den sträckan? | Proxima Centauri har parallaxen 0,768 bågsekunder. Voyager 1 har farten ungefär 17 km/s. Hur långt är det till Proxima Centauri i ljusår? Hur många år skulle resan ta för en sond som håller samma fart som Voyager 1 hela vägen? |

### kast elfalt

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.556 | 1 | En elektron skjuts in mitt emellan två 5,0 cm långa plattor med farten 2{,}0\\cdot10^{7} m/s parallellt med plattorna. Fältet är vinkelrätt mot plattorna. Hur lång tid är elektronen mellan plattorna? | En elektron skjuts in mitt emellan två plattor som är 5,0 cm långa. Den har farten 2{,}0\\cdot10^{7} m/s längs plattorna. Det elektriska fältet är vinkelrätt mot dem. Hur lång tid tar det för elektronen att passera plattorna? |

### de broglie

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.525 | 1 | När en elektronstråle skickas genom en tunn kristall syns ett mönster av ringar på en skärm, ungefär som när ljus passerar ett gitter. Vad visar försöket? | Du skickar elektroner genom en tunn kristall. På skärmen ser du ringar som påminner om ett diffraktionsmönster för ljus. Vad visar försöket? |

### magnetism

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 3.573 | 3 | Den böjda delen av en ledare går från A till B och ligger helt i ett homogent magnetfält på 1,7 mT, riktat in i pappret. Strömmen är 2,0 A från A till B. Använd skalstrecket. Vilken är den resulterande magnetiska kraften på delen AB? | Hela den böjda delen AB av ledaren ligger i ett homogent magnetfält på 1,7 mT. Fältet är riktat in i pappret. Strömmen är 2,0 A från A till B. Hur stor är den resulterande magnetiska kraften på AB och åt vilket håll verkar den? Använd skalstrecket. |

### em vagor

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.547 | 3 | En radiosändare skickar en kort signal som innehåller 240 hela svängningar. Signalens våglängd i luft är 1,25 m. Hur lång tid tar det från det att signalens början når en mottagare tills dess slut når samma mottagare? | En radiosignal består av 240 hela svängningar med våglängden 1,25 m i luft. Hur lång tid tar det för hela signalen att passera mottagaren? |

### atomstruktur

| ID | Nivå | Före | Efter |
|---|---|---|---|
| 4.550 | 1 | I ett gasrör exciteras många väteatomer till n=4. När de återgår till grundtillståndet kan de passera en eller flera mellannivåer. Hur många olika linjer kan man som mest se i gasens spektrum om man även mäter utanför det synliga området? | I ett gasrör exciteras många väteatomer till n=4. På väg tillbaka till grundtillståndet kan de gå via andra energinivåer. Hur många olika spektrallinjer kan du som mest mäta? Räkna även med linjer utanför det synliga området. |
