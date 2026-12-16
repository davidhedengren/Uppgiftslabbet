# Delkort som inte använder inledningens data (kandidater)

Byggd med `node tools/bygg-fristaende-delkort-lista.js`. Heuristisk lista: varje rad är ett skäl att läsa uppgiften, inte
att ändra den. Kunskapsgymmet visar inledningen överst i kedjan a → b → c, så en del som inte använder talen får data
som eleven inte behöver. Åtgärd efter läsning: `kgFristaendeDelar: true` och egna deltexter med bara de data varje del
behöver (förebild Fy1 8.5, `agent/KVALITETSLYFT_FRISTAENDE_DELKORT_2026-12-16.md`). Ibland är det bättre att låta
kedjan vara, till exempel när delen bygger på samma situation och läses bäst efter de andra delarna.

| Bank | Kandidater | Uppgifter |
|---|---:|---:|
| Fy1 | 34 | 33 |
| Ma1 | 24 | 20 |
| Ma3c | 2 | 2 |
| Fy2 | 50 | 37 |
| Ma2 | 14 | 13 |
| Ma4 | 4 | 3 |
| Ma5 | 6 | 6 |

## Fy1 (`uppgifter.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 8.8d | `kretsar` | En 25 m lång förlängningskabel har två kopparledare. Varje ledare har arean 1,5 mm². Strömmen är 10 A. | Varför kan en hoprullad förlängningskabel bli varmare än en utrullad? |
| 8.23c | `coulomb` | Den vänstra kulan har +5,0 nC och den högra −5,0 nC. Avståndet är 4,0 cm. | as mot varandra. Kraften på den vänstra är 1,4·10⁻⁴ N. Vilket påstående om kraften på den högra kulan stämmer? |
| 8.23d | `coulomb` | Den vänstra kulan har +5,0 nC och den högra −5,0 nC. Avståndet är 4,0 cm. | Vad händer med kraften om båda laddningarna fördubblas och avståndet är oförändrat? |
| 8.29a | `falt` | Två parallella plattor har spänningen 120 V mellan sig och avståndet 4,0 cm. | Åt vilket håll pekar fältet i figuren? |
| 8.32b | `coulomb` | Två fasta positiva laddningar ligger 10 cm från varandra. Den vänstra har laddningen +9,0 nC och den högra +4, | en, laddad testpartikel placeras där. Ändras nollpunktens läge om testladdningens storlek eller tecken ändras? |
| 8.37c | `kopplingar` | En laddare ger 5,0 V och 2,2 A under 80 minuter. Batteriet är märkt 4 000 mAh och 3,7 V. | ger 14,7 Wh, och batteriets märkvärden motsvarar 14,8 Wh. Märkvärdena är avrundade. Vilken slutsats är rimlig? |
| 8.54d | `kopplingar` | Till en knutpunkt går 450 mA. Från den går tre strömmar: I₁ = 180 mA, I₂ och I₃ = 120 mA. | n gren bryts, men spänningen över de andra är oförändrad. Vad händer med strömmarna i de kvarvarande grenarna? |
| 8.60c | `falt` | Två parallella plattor har spänningen 12 V mellan sig. Avståndet är \(2,5 {cm}\). | s mellan en positiv och en negativ platta. Åt vilket håll är den elektriska kraften på en negativ kula riktad? |
| 8.67b | `laddning` | Två lika stora metallkulor har laddningarna +12 µC och −4,0 µC. De nuddar varandra och skiljs sedan åt. | Har någon laddning försvunnit när kulorna nuddar varandra? |
| 8.68a | `coulomb` | Tre kulor står på rad: A har +6,0 nC, B har +6,0 nC och C har −6,0 nC. Avstånden A–B och B–C är båda 5,0 cm. | Åt vilket håll verkar summan av krafterna på B? |
| 8.69c | `falt` | En vattendroppe med laddningen \(8 10^{-16} C\) svävar stilla i ett uppåtriktat elektriskt fält. Fältstyrkan ä | rsom den elektriska kraften uppåt balanserar tyngdkraften. Vad händer med droppen direkt när fältet stängs av? |
| 8.71a | `coulomb` | Tre kulor står på rad. Den vänstra och den högra har laddningen +5,0 nC. Mittkulan har −3,0 nC och ligger 4,0  | Åt vilket håll drar grannarna mittkulan? |
| 8.93d | `kopplingar` | Ett batteri har ems 1,5 V och inre resistans 0,30 Ω. | Varför kan ett kortslutet batteri bli varmt? |
| 8.95c | `kopplingar` | Ett batteri med ems 1,5 V och inre resistans 0,40 Ω är kopplat till en resistor på 1,2 Ω. | pplad direkt mellan batteriets poler. Hur förhåller sig spänningen över resistorn till batteriets polspänning? |
| 8.105d | `falt` | Två parallella plattor har spänningen 300 V mellan sig. Avståndet är 1,5 cm. | eras mellan en positiv och en negativ platta. Åt vilket håll verkar den elektriska kraften på en positiv kula? |
| 8.121a | `coulomb` | Tre laddade kulor ligger på en rak linje: +5,0 nC till vänster, +2,0 nC i mitten och −4,0 nC till höger. Avstå | Åt vilket håll verkar vardera kraften på mittkulan? |
| 8.139c | `parallellkoppling` | Två resistorer på 220 Ω och 330 Ω parallellkopplas till ett batteri på 9,0 V. | Varför blir ersättningsresistansen mindre än den minsta enskilda resistorn? |
| 8.162c | `kopplingar` | Ett bilbatteri har ems 12,6 V. Dess inre resistans är 0,012 Ω vid 20 °C och 0,030 Ω vid −20 °C. Startmotorns r | Varför kan det bli svårare att starta en bil när batteriets inre resistans ökar i kyla? |
| 8.164c | `kopplingar` | Ett batteri har ems 4,5 V och inre resistans 1,2 Ω. Varje lampa har resistansen 12 Ω. Lamporna kopplas paralle | Varför kan varje lampa lysa svagare när fler lampor kopplas parallellt till batteriet? |
| 8.168b | `falt` | Två parallella plattor har spänningen 90 V mellan sig. Avståndet är 3,0 cm. | las till en spänningskälla. Hur ändras fältstyrkan när plattavståndet fördubblas men spänningen är oförändrad? |
| 8.170c | `falt` | En kula med laddningen +4,0 nC placeras i ett elektriskt fält med styrkan 3000 V/m. | tyngdkraften på ett föremål med massan 1,22 mg. Vad betyder jämförelsen mellan elektrisk kraft och tyngdkraft? |
| 9.1c | `aktivitet` | En källare på 120 m³ har radonhalten 300 Bq/m³. Referensvärdet för bostäder i Sverige är 200 Bq/m³. | i en källare från marken. Varför räcker det inte att stänga källaren och vänta på att radonhalten ska bli låg? |
| 9.15c | `straldoser` | Lungvävnad får 0,80 mGy gammastrålning och 0,15 mGy alfastrålning. | Alfastrålning stoppas lätt utanför kroppen. Varför kan alfastrålande ämnen ändå vara skadliga när de andas in? |
| 9.26b | `sonderfall` | Järn-55 sönderfaller genom elektroninfångning till mangan-55. De neutrala atommassorna är 54,938292 u och 54,9 | Varför används neutrala atomers masskillnad direkt vid elektroninfångning? |
| 9.49b | `karnreaktioner` | Polonium-210 alfasönderfaller till bly-206. Atommassorna är 209,982874 u, 205,974465 u och 4,002602 u för polo | kärna är i vila innan den sönderfaller i två partiklar. Varför får den lättare partikeln större rörelseenergi? |
| 9.56c | `medicinska_metoder` | Fluor-18 för PET-undersökningar har halveringstiden 110 minuter. Ett parti med aktiviteten 20 GBq framställs k | i stället har halveringstiden 10 dygn. Vad blir skillnaden om samma startaktivitet ges och allt annat är lika? |
| 9.65c | `nuklider` | En deuteriumkärna har 2 nukleoner och bindningsenergin 1,11 MeV per nukleon. Helium-4 har 7,07 MeV per nukleon | Hur kan både fusion och fission frigöra energi? |
| 9.67b | `nuklider` | Bly-208 har 82 protoner och 126 neutroner. | Vad binder samman kärnans protoner och neutroner, samtidigt som protonerna stöter bort varandra elektriskt? |
| 9.72c | `sonderfall` | Kalium-40 kan beta-minus-sönderfalla till kalcium-40 eller bli argon-40 genom beta-plus/elektroninfångning. De | massa är något större än dotteratomens. När kan elektroninfångning frigöra energi men beta-plus vara omöjligt? |
| 9.73c | `karnreaktioner` | Torium-232 har atomnummer 90 och blir bly-208 med atomnummer 82 genom alfa- och beta-minus-sönderfall. | Kan start- och slutkärnan ensamma avgöra ordningen på alfa- och beta-minus-sönderfallen? |
| 9.91c | `straldoser` | En liten strålkälla ger 120 µSv per timme på 1,0 m avstånd. Dosen per timme avtar med avståndet i kvadrat. | Vilka åtgärder kan minska dosen från en yttre strålkälla? |
| 9.92c | `medicinska_metoder` | En tumör med massan 0,15 kg får dosen 2,0 Gy per behandling vid 30 behandlingar. Vävnadens specifika värmekapa |  tumör bestrålas från olika håll under flera behandlingar. Varför kan frisk vävnad få mindre skada än tumören? |
| 9.111c | `karnreaktioner` | En stillastående plutonium-239-kärna alfasönderfaller till uran-235 och helium-4. Atommassorna är 239,052163 u | En stillastående kärna sönderfaller i två partiklar. Varför rör de sig åt motsatta håll? |
| KG-FY1-BP-04b | `sonderfall` | Fluor-18 beta-plus-sönderfaller till syre-18. De neutrala atommassorna är 18,000938 u och 17,999160 u. | Varför dras två elektronmassor bort vid beta-plus när neutrala atommassor används? |

## Ma1 (`uppgifterma1.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 2.31b | `linjara_funktioner` | En hyrbil kostar 420 kr per dygn och då ingår 120 km. Extra körning kostar 2,80 kr/km. | 0 km. Extra körning kostar 2,80 kr/km. Ange en rimlig definitionsmängd om högst 600 km får köras under dygnet. |
| 2.73a | `representationer` | Två cylindriska kärl fylls med samma konstanta volymflöde. Kärl A har tvärsnittsarea 40 cm² och kärl B 20 cm². | flöde. Kärl A har tvärsnittsarea 40 cm² och kärl B 20 cm². I vilket kärl stiger vattenytan snabbast? Motivera. |
| 2.91b | `funktionsbegreppet` | Temperaturen i en kylbox beskrivs av \(T(t)=18-1,2t\), där \(t\) är antal minuter efter start. |  i en kylbox beskrivs av \(T(t)=18-1,2t\), där \(t\) är antal minuter efter start. Tolka svaret i situationen. |
| 2.166b | `bestamma_linjar_funktion` | En behållare innehåller 84 liter efter 3 minuter och 60 liter efter 7 minuter. Antag att volymen förändras lin | minuter och 60 liter efter 7 minuter. Antag att volymen förändras linjärt. Vad betyder riktningskoefficienten? |
| 2.192b | `exponentialfunktioner` | Studshöjden för en boll modelleras av \(h(n)=1,8 0,62^n\), där \(n\) är antal studsar. | höjden för en boll modelleras av \(h(n)=1,8 0,62^n\), där \(n\) är antal studsar. Vad beskriver \(h(4)-h(5)\)? |
| 2.192c | `exponentialfunktioner` | Studshöjden för en boll modelleras av \(h(n)=1,8 0,62^n\), där \(n\) är antal studsar. | =1,8 0,62^n\), där \(n\) är antal studsar. Formulera med ord vilken fråga olikheten \(h(n)&lt;0,25\) besvarar. |
| 2.304a | `funktionsbegreppet` | Ett parkeringshus tar 30 kr för den första påbörjade timmen och därefter 20 kr för varje ytterligare påbörjad  | e timmen och därefter 20 kr för varje ytterligare påbörjad timme. Är kostnaden en funktion av parkeringstiden? |
| 2.304b | `funktionsbegreppet` | Ett parkeringshus tar 30 kr för den första påbörjade timmen och därefter 20 kr för varje ytterligare påbörjad  | 20 kr för varje ytterligare påbörjad timme. Är parkeringstiden en funktion av kostnaden? Motivera båda svaren. |
| 2.442b | `linjara_funktioner` | Ett företag modellerar sin elförbrukning med \(E(t)=4200-85t\), där \(t\) är antalet månader sedan en energiåt | h \(E\) mäts i kWh per månad. Ange det största tidsintervall där modellen åtminstone ger icke-negativa värden. |
| 3.73b | `index` | Mellan två år steg konsumentprisindex från 100 till 137, medan ett löneindex för samma period steg från 100 ti | x för samma period steg från 100 till 119. Har lönen ökat eller minskat i köpkraft? Motivera med en beräkning. |
| 4.142b | `vektor_absolutbelopp` | \( u=(6,8)\) och \( v=(9,12)\). | äller att \( v=k u\). Förklara hur talet \(k\) hänger ihop med kvoten \(\| v\|/\| u\|\). Du kan använda \(k=1,5\). |
| 4.401a | `pythagoras` | Plåt A är 9 dm bred och 12 dm lång. Plåt B är 10 dm bred och 11 dm lång. Båda är rektangulära. | ed och 12 dm lång. Plåt B är 10 dm bred och 11 dm lång. Båda är rektangulära. Vilken plåt har längst diagonal? |
| 5.40c | `risk_sakerhet` | Risken att en viss komponent går sönder är 1 på 2 500 under komponentens livstid. En maskin innehåller 10 000  | B. Högst så många kan gå sönder i en maskin. C. Det är ett genomsnitt som väntas över många liknande maskiner. |
| 6.08c | `kalkylprogram` | Taxi A tar 55 kr i startavgift och 17 kr/km. Taxi B tar 95 kr i startavgift och 13 kr/km. | ch 13 kr/km. För resor längre än 10 km, vilket bolag blir billigast? Taxibolagen kostar lika mycket vid 10 km. |
| 6.46c | `kalkylprogram` | En dator kostar 15 000 kr och minskar i värde med 18 % per år. Förändringsfaktorn står i kolumn C. | ör referensen till C2 inte bör användas som en vanlig relativ referens om förändringsfaktorn endast står i C2. |
| 6.140b | `jamfora_modeller` | Två abonnemang kostar \(A(x)=129+0,80x\) och \(B(x)=189+0,30x\) kronor, där \(x\) är antalet extra minuter. | tra minuter. Vilket abonnemang är billigast för \(x\) mindre än brytpunkten? Brytpunkten är \(x=120\) minuter. |
| 6.140c | `jamfora_modeller` | Två abonnemang kostar \(A(x)=129+0,80x\) och \(B(x)=189+0,30x\) kronor, där \(x\) är antalet extra minuter. |  antalet extra minuter. Vilket är billigast för \(x\) större än brytpunkten? Brytpunkten är \(x=120\) minuter. |
| 7.24b | `yrkesverktyg` | På en färgburk står att åtgången är 7,5 m² per liter. Du har 18 liter färg. | att åtgången är 7,5 m² per liter. Du har 18 liter färg. En yta på 160 m² ska målas i två lager. Räcker färgen? |
| 7.24c | `yrkesverktyg` | På en färgburk står att åtgången är 7,5 m² per liter. Du har 18 liter färg. | t underlag och metod. D. Färg åtgång påverkas bara av väggens höjd; underlag och antal lager saknar betydelse. |
| 7.31c | `kostnadsberakningar` | Ett arbete tar 4,5 timmar. Timpriset är 640 kr och materialet kostar 2 350 kr. Priserna är angivna utan moms. |  350 kr. Priserna är angivna utan moms. Kunden har fått en offert på 6 000 kr inklusive moms. Räcker offerten? |
| 7.32b | `sakerhetsmarginaler` | En lyftögla är märkt med brottgränsen 2 500 N. Enligt arbetsplatsens regler får man högst belasta den till 65  | ottgränsen. En last väger 150 kg. Tyngdkraften beräknas med \(F=mg\), där \(g=9,82\) N/kg. Är lasten tillåten? |
| 7.107a | `uppskattning_overslag` | En kartong är märkt 12,5 kg. Märkningen är avrundad till närmaste 0,1 kg. En pall får belastas med högst 1050  | g. En pall får belastas med högst 1050 kg. Kan man garantera att 84 sådana kartonger håller sig under gränsen? |
| 7.132b | `matfel_felmarginal` | Två instrument ger mätvärdena \(50,0 0,2\) mm respektive \(8,0 0,1\) mm. |  0,1\) mm. Vilken mätning är relativt sett mer precis? De relativa felmarginalerna är 0,4 % respektive 1,25 %. |
| 7.216a | `sakerhetsmarginaler` | Utrustning A: max 2 500 kg, last 2 000 kg. Utrustning B: max 1 800 kg, last 1 350 kg. | g B: max 1 800 kg, last 1 350 kg. Vilken har störst återstående säkerhetsmarginal i procent av maxkapaciteten? |

## Ma3c (`uppgiftermato1.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 2.792c | `exp_tillampningar` | Under de första åtta veckorna efter en lansering modelleras antalet supportärenden per vecka med \(S(t)=45e^{- |  användargrupp. Varför kan antalet ärenden per vecka börja öka trots att startproblemen fortsätter att minska? |
| 2.799b | `exp_tillampningar` | Massan hos ett material som torkar beskrivs av \(M(t)=L+Ae^{-kt}\), där \(L 0\), \(A 0\), \(k 0\), massan mäts | pgifterna är exakta. En produktionsledare vill vänta tills massan är 100 g. Går det enligt modellen? Motivera. |

## Fy2 (`uppgifter2.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 1.30c | `kast` | En motorcykel lämnar en ramp 0,90 m över marken i vinkeln 27°. Ett 2,4 m högt hinder står 10 m från rampkanten | landningszonen börjar 18 m från rampkanten. Vilket av kraven avgör, och vilken fart måste föraren minst hålla? |
| 1.32a | `cirkel` | En karusell gör ett varv på 8,0 s. Person A står 2,0 m från mitten och person B står 5,0 m från mitten. | gör ett varv på 8,0 s. Person A står 2,0 m från mitten och person B står 5,0 m från mitten. Bestäm deras fart. |
| 1.32b | `cirkel` | En karusell gör ett varv på 8,0 s. Person A står 2,0 m från mitten och person B står 5,0 m från mitten. |  s. Person A står 2,0 m från mitten och person B står 5,0 m från mitten. Bestäm deras centripetalacceleration. |
| 1.35a | `cirkel` | I ett nöjesfältsåk står en person med massan 62 kg inuti en stor roterande cylinder, tryckt mot cylinderns inn | et är 0,40. Förklara vilken kraft som ger centripetalaccelerationen och vilken kraft som håller personen uppe. |
| 1.36b | `cirkel` | En vagn med den totala massan 250 kg rör sig utan friktion i en vertikal cirkelbana med radien 2,5 m. I banans |  11,2 m/s. Vagnen färdas på insidan av banan. Bestäm farten i den högsta punkten med hjälp av energiprincipen. |
| 1.37c | `kast` | Ett paket släpps från en drönare på höjden 45 m. Paketet har samma horisontella fart som drönaren och träffar  | nder släppstället. Bortse från luftmotståndet. Bestäm paketets fart och rörelseriktning precis före nedslaget. |
| 1.38b | `kast` | En boll kastas och landar på samma höjd efter 2,40 s. Avståndet mellan kastpunkten och landningspunkten är 32, |  2,40 s. Avståndet mellan kastpunkten och landningspunkten är 32,0 m. Bestäm starthastigheten och kastvinkeln. |
| 1.40a | `kast` | En boll kastas från marknivå med farten 20,0 m/s. Den ska träffa en punkt på en balkong 24,0 m bort och 8,0 m  | liga kastvinklar. Utgå från kastbanans ekvation och skriv om problemet till en andragradsekvation i u = tan θ. |
| 1.40b | `kast` | En boll kastas från marknivå med farten 20,0 m/s. Den ska träffa en punkt på en balkong 24,0 m bort och 8,0 m  | alkong 24,0 m bort och 8,0 m över kastpunkten. Det finns två möjliga kastvinklar. Bestäm de två kastvinklarna. |
| 1.40c | `kast` | En boll kastas från marknivå med farten 20,0 m/s. Den ska träffa en punkt på en balkong 24,0 m bort och 8,0 m  | iga kastvinklar. Bestäm flygtiden för båda kasten och avgör om bollen är på väg uppåt eller nedåt vid träffen. |
| 1.42a | `kast` | En boll kastas från marknivå med den fasta farten 18,0 m/s. Den måste passera över ett 4,0 m högt hinder som s | rt- och landningsnivån är densamma. Bestäm vilka vinkelintervall som enbart kravet på landningszonen tillåter. |
| 1.58b | `kast` | På träningen skjuter en fotbollsspelare en frispark. Bollen lämnar foten 0,20 m över marken med farten 22 m/s  |  22 m/s i vinkeln 32° över marken. Bortse från luftmotståndet. Hur lång tid tar det innan bollen är som högst? |
| 1.63b | `kast` | En nödraket skjuts från marknivå med farten 28 m/s i vinkeln 65°. Bortse från luftmotståndet. |  skjuts från marknivå med farten 28 m/s i vinkeln 65°. Bortse från luftmotståndet. Hur lång är hela flygtiden? |
| 1.63c | `kast` | En nödraket skjuts från marknivå med farten 28 m/s i vinkeln 65°. Bortse från luftmotståndet. | d farten 28 m/s i vinkeln 65°. Bortse från luftmotståndet. Hur långt från uppskjutningsplatsen landar raketen? |
| 1.65a | `kast` | Ett fotbollslag får hörna i slutminuten. Bollen slås från höjden 0,20 m i vinkeln 40°. En lagkamrat ska nicka  | ska nicka bollen 18 m bort och 2,30 m över marken. Vilken utgångsfart krävs för att bollen ska nå nickpunkten? |
| 1.66b | `kast` | Bruno Fernandes slår en avgörande straff. Bollen lämnar foten 0,15 m över marken och ska efter 0,48 s passera  | m. Motståndarmålvakten behöver minst 0,62 s för att nå den punkten. Bestäm fartens storlek och utgångsvinkeln. |
| 1.69a | `kast` | En månrobot skjuter en provkapsel från marknivå med farten 8,0 m/s i vinkeln 45°. Kastet sker på månen. | ten 8,0 m/s i vinkeln 45°. Kastet sker på månen. Bestäm kapselns flygtid, största höjd och kastlängd på månen. |
| 1.69b | `kast` | En månrobot skjuter en provkapsel från marknivå med farten 8,0 m/s i vinkeln 45°. Kastet sker på månen. |  45°. Kastet sker på månen. För ett likadant kast på jorden: Bestäm flygtiden, största höjden och kastlängden. |
| 1.69c | `kast` | En månrobot skjuter en provkapsel från marknivå med farten 8,0 m/s i vinkeln 45°. Kastet sker på månen. | en \(1,15 s\), \(1,63 m\) och \(6,52 m\). Hur många gånger större är de tre värdena på månen? Förklara varför. |
| 1.70b | `kast` | En målvakt springer framåt med 5,0 m/s och sparkar samtidigt bollen med farten 18 m/s i vinkeln 45° räknat rel | ollen landar på samma höjd som den sparkas från. Bortse från luftmotståndet. Bestäm flygtiden och kastlängden. |
| 1.71b | `kast` | I matchens sista minut får ett lag frispark 23 m från mål. Bollen lämnar foten 0,20 m över marken med den fast | 2,0 m hög. Vid mållinjen måste bollen vara över marken men under ribban på 2,44 m. Vilka vinklar klarar muren? |
| 1.75a | `kast` | Manchester United möter Liverpool och det står 0–0. Tre avgörande situationer ska räknas igenom. Bortse från l | ligger 11,0 m från mållinjen och målvakten kastar sig åt andra hållet. Går frisparken över muren och in i mål? |
| 1.75b | `kast` | Manchester United möter Liverpool och det står 0–0. Tre avgörande situationer ska räknas igenom. Bortse från l | fpunkten ligger 11,0 m från mållinjen och målvakten kastar sig åt andra hållet. Går Liverpools kontring i mål? |
| 1.75c | `kast` | Manchester United möter Liverpool och det står 0–0. Tre avgörande situationer ska räknas igenom. Bortse från l | från mållinjen och målvakten kastar sig åt andra hållet. Går straffen i mål? Kontrollera både höjd och sidled. |
| 1.75d | `kast` | Manchester United möter Liverpool och det står 0–0. Tre avgörande situationer ska räknas igenom. Bortse från l | dled. Straffpunkten ligger 11,0 m från mållinjen och målvakten kastar sig åt andra hållet. Hur slutar matchen? |
| 1.78b | `kast` | En straff slås från 11,0 m. Målet är 7,32 m brett och 2,44 m högt. Bollen får farten 24 m/s, riktad 12° över m | och i höjdled från 0,40 m till 1,70 m över marken. Figuren visar målet framifrån. Blir det mål eller räddning? |
| 2.160a | `interferens` | Två sirener i ett varningssystem står 6,0 m från varandra och sänder samma ton. På centrallinjen Q är ljudet m |  andra maximumlinjen räknat från centrallinjen. Ljudhastigheten är 340 m/s. Är sirenerna i fas eller i motfas? |
| 2.160c | `interferens` | Två sirener i ett varningssystem står 6,0 m från varandra och sänder samma ton. På centrallinjen Q är ljudet m | ån centrallinjen. Ljudhastigheten är 340 m/s. Blir en punkt med vägskillnaden 4,0 m ett maximum eller minimum? |
| 2.162b | `interferens` | I en aula står två högtalare 3,0 m från varandra och spelar samma ton i fas. En mätlinje ligger 4,0 m framför  | nkten P ligger 0,50 m från mittpunkten M. Våglängden är 0,70 m. Avgör om P ligger i ett maximum eller minimum. |
| 3.11a | `laddade_partiklar` | En proton med farten \(3,0 10^{6}\) m/s går vinkelrätt in i ett homogent magnetfält på 0,20 T. | farten \(3,0 10^{6}\) m/s går vinkelrätt in i ett homogent magnetfält på 0,20 T. Visa att banan blir cirkulär. |
| 3.17b | `induktion_ledare` | En 0,40 m lång metallstav rör sig med 6,0 m/s vinkelrätt mot ett homogent magnetfält på 0,75 T. | g med 6,0 m/s vinkelrätt mot ett homogent magnetfält på 0,75 T. Förklara varför laddningar separeras i staven. |
| 4.38a | `laddade_partiklar` | I ett hastighetsfilter vill man att en elektronstråle med farten 2,4 Mm/s ska passera rakt åt höger. Magnetfäl | tätheten 5,0 mT och är riktat in i pappret. Plattavståndet är 12 mm. Vilken platta ska vara positiv? Motivera. |
| 4.43b | `laddade_partiklar` | En positiv partikel rör sig vinkelrätt mot ett homogent magnetfält med flödestätheten 0,50 T. Man mäter partik | ill 2,30 Mm/s och radien på banan till 4,8 cm. Avgör om partikeln rimligen är en proton eller en alfapartikel. |
| 4.46c | `laddade_partiklar` | I en masspektrometer passerar en enkeljoniserad jonstråle först ett hastighetsfilter där \(E=24 {kV/m}\) och \ | rkel med radien 12,0 cm. Vilken partikel är mest rimlig: \( H^+\), \( {He}^+\), \( {Li}^+\) eller \( {Be}^+\)? |
| 4.48c | `laddade_partiklar` | En positiv partikel passerar först ett hastighetsfilter med \(E=15 {kV/m}\) och \(B_1=5,0 {mT}\) och fortsätte | (2,0 u\) och laddningen är \(+e\). Identifiera partikeln bland alternativen proton, deuteron och alfapartikel. |
| 4.50c | `laddade_partiklar` | En dubbelt joniserad positiv jon passerar först ett hastighetsfilter med \(E=12 {kV/m}\) och \(B_1=30 {mT}\).  | en halvcirkel med radien 14,0 cm. Vilken jon är mest rimlig: \( {He}^{2+}\), \( O^{2+}\) eller \( {Mg}^{2+}\)? |
| 5.24b | `magnituder` | Stjärna A har apparent magnitud +3,2 och absolut magnitud +5,0. Stjärna B har apparent magnitud +9,1. | olut magnitud +5,0. Stjärna B har apparent magnitud +9,1. Ligger stjärna A närmare eller längre bort än 10 pc? |
| 5.24c | `magnituder` | Stjärna A har apparent magnitud +3,2 och absolut magnitud +5,0. Stjärna B har apparent magnitud +9,1. | t magnitud +5,0. Stjärna B har apparent magnitud +9,1. Vad är skillnaden mellan apparent och absolut magnitud? |
| 5.27b | `magnituder` | En stjärna har absolut magnitud M = +9,20 och parallaxen 0,200 bågsekunder. | solut magnitud M = +9,20 och parallaxen 0,200 bågsekunder. Kan den ses med blotta ögat om gränsen är m = +6,0? |
| 2.173c | `ljud_horsel` | Ett vindkraftverk har tre rotorblad och rotorn snurrar 12 varv per minut. Varje gång ett blad passerar tornet  | ten är 340 m/s. Förklara varför en person intill verket inte hör pulserna som en ton, trots att de kan kännas. |
| 4.51b | `ljus_partikelstrom` | En metallyta belyses med ljus av våglängden 400 nm. De utsända elektronernas maximala rörelseenergi mäts till  | 00 nm. De utsända elektronernas maximala rörelseenergi mäts till 0,80 eV. Bestäm gränsvåglängden för metallen. |
| 4.51c | `ljus_partikelstrom` | En metallyta belyses med ljus av våglängden 400 nm. De utsända elektronernas maximala rörelseenergi mäts till  | n byter till ljus med våglängden 600 nm och ökar samtidigt intensiteten kraftigt. Vad händer med elektronerna? |
| 5.49b | `stjarnornas_utveckling` | Livstiden på huvudserien kan uppskattas som t ∝ M / L , eftersom bränslemängden är proportionell mot massan oc | er år. Vad innebär den stora massan och den korta livstiden för stjärnans slutliga utveckling och slutprodukt? |
| 4.59c | `temperaturstralning` | En stjärna har sitt strålningsmaximum vid våglängden 290 nm och radien 2,4 solradier. Solens yttemperatur är 5 | K. Strålningsmaximum ligger utanför det synliga området. Betyder det att stjärnan är svag att se på? Motivera. |
| 4.60c | `ljus_partikelstrom` | I ett fotoelektriskt försök mäts den spänning som precis stoppar de snabbaste elektronerna. Vid våglängden 400 | len 1,20 V och vid 500 nm är den 0,58 V. Förklara varför man behöver två mätningar och inte klarar sig med en. |
| 5.52c | `kosmologi` | En kvasar har rödförskjutningen \(z=0,25\). Hubblekonstanten är \(70\) km/(s·Mpc). | =0,25\). Hubblekonstanten är \(70\) km/(s·Mpc). Vad orsakar kvasarens rödförskjutning enligt dagens kosmologi? |
| 5.54c | `farg_ljusstyrka` | En dubbelstjärna består av en het vit komponent med yttemperaturen 12 000 K och radien 1,8 solradier, och en s | 0 K och radien 25 solradier. Om systemet fotograferas genom ett blått filter, vilken komponent syns tydligast? |
| 6.56b | `relativistisk_energi` | I en stor acceleratorring accelereras protoner till rörelseenergin 6,5 TeV. Ringens omkrets är 27 km. | reras protoner till rörelseenergin 6,5 TeV. Ringens omkrets är 27 km. Hur nära ljushastigheten går protonerna? |
| 6.56c | `relativistisk_energi` | I en stor acceleratorring accelereras protoner till rörelseenergin 6,5 TeV. Ringens omkrets är 27 km. | ens omkrets är 27 km. Hur lång tid tar ett varv enligt laboratoriets klockor respektive protonens egen klocka? |
| 6.57c | `langdkontraktion` | Två tvillingar är 25 år gamla. Den ena reser till en stjärna 8,0 ljusår bort med farten 0,80 c och återvänder  | dra stannar på jorden. Båda tvillingarna ser den andra röra sig. Varför blir situationen ändå inte symmetrisk? |

## Ma2 (`uppgifterma2.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 2.80b | `andragradsfunktioner_tillampningar` | Bollens höjd ges av \(h(x)=-0,04x^2+0,80x+0,6\), där \(x\) mäts i meter. | Mållinjen ligger 18 m bort och ribban är 2,44 m hög. Avgör om bollen går under ribban. |
| 2.202a | `jamfora_exponential_potens` | \(f(t)=40t^{1,5}\) och \(g(t)=100 1,25^t\). | Vilken modell ger störst värde när \(t=5\)? |
| 2.202b | `jamfora_exponential_potens` | \(f(t)=40t^{1,5}\) och \(g(t)=100 1,25^t\). | Vilken modell ger störst värde när \(t=15\)? |
| 2.768e | `exponentialfunktioner` | Sören och Marie gör ett gymnasiearbete om hur granar växer. Sören använder modellen \(h(t)=0,35 1,167^t\), där | g till hur Sören och Marie har tänkt när de tagit fram sina modeller. Finns det någon orimlighet i modellerna? |
| 3.411b | `likformighet` | Två parallella, lodräta väggar står 6,0 m från varandra på ett vågrätt golv. En rak stötta går från punkten \( | llan väggarna om stöttornas höjder på väggarna, \(a\) och \(b\), är oförändrade. Härled ett uttryck för \(h\). |
| 3.529b | `kordasatsen_biskarningssatsen` | En kaka har formen av en triangel \(ABC\) där \(AB=24\) cm, \(AC=16\) cm och \(BC=20\) cm. Kakan delas med ett | ra varför andelen för biten \(ABD\) bara beror på längderna \(AB\) och \(AC\), och inte på hur lång \(BC\) är. |
| 4.140b | `linjar_regression` | En modell för en plantas höjd är \(h(t)=3,2t+14\), där \(h\) är höjden i cm och \(t\) är tiden i veckor. Model | Avgör om man kan lita på prognosen efter 20 veckor. Motivera ditt svar. |
| 4.300b | `korrelation_koefficient` | I tabellen visas ålder och pris för åtta begagnade bilar av samma modell. Ålder (år) Pris (tkr) 1 262 2 245 3  | relationskoefficienten ändras om priserna anges i kronor i stället för i tusentals kronor. Motivera ditt svar. |
| 4.306b | `normalfordelat_material` | British Open i golf hålls en gång om året. I ett stickprov valde man ut tolv vinnare och noterade hur många sl | ardavvikelse från medelvärdet. Ange ett argument för och ett argument emot att antalet slag är normalfördelat. |
| 4.367b | `lagesmatt` | Två stickprov av förpackningar har vägts. I tabellen visas antalet förpackningar och medelvikten. Stickprov An | Avgör om medianvikten för alla 20 förpackningar kan bestämmas ur tabellen. Motivera ditt svar. |
| 4.377c | `korrelation_koefficient` | En bilprovning mäter bromssträckan för samma bil på torr asfalt vid olika farter. Fart (km/h) Bromssträcka (m) |  \(r\) är nära 1 för fart och bromssträcka är en rät linje en bra modell.” Avgör vilken bedömning som stämmer. |
| 4.380c | `korrelation_koefficient` | Två odlingsförsök har gjorts. I försök 1 får plantor olika mycket vatten och man mäter höjden efter fyra vecko | Försök 1 har \(r 0,90\) och försök 2 har \(r 0,89\). Avgör i vilket försök en linjär modell är lämplig. |
| 4.382b | `korrelation_koefficient` | I tabellen visas antalet elsparkcyklar att hyra i en stad och antalet hemleveranser av mat från stadens butike | ker säger: ”Om vi tar bort elsparkcyklarna minskar hemleveranserna.” Avgör om politikern har stöd i siffrorna. |
| 4.383c | `korrelation_koefficient` | Två termometrar, A och B, mäter temperaturen i samma vattenbad vid åtta tillfällen. Termometer A (°C) Termomet | ometer A. Linus säger: ”Eftersom \(r\) är 1,00 visar termometrarna samma temperatur.” Avgör om Linus har rätt. |

## Ma4 (`uppgiftermato2.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 1.90b | `trig_problemlosning_2` | Ett pariserhjul har diametern 32 m och dess lägsta punkt ligger 3 m över marken. Ett varv tar 40 s. Vid \(t=0\ | Använd modellen \(h(t)=19+16 ( t/20)\). Bestäm första tidpunkt då gondolen når 30 m över marken. |
| 4.04b | `mult_div_polar` | De komplexa talen är \[ z_1=2( 30^ +i 30^ ) \] och \[ z_2=3( (-45^ )+i (-45^ )). \] Bestäm i polär form | \( {z_1}{z_2}\). |
| 4.53a | `polar_form` | \[z_1=3 ( 20^ +i 20^ ), z_2=2 ( 40^ +i 40^ ).\] Räkna utan att gå över till rektangulär form. | Bestäm absolutbelopp och argument för \(z_1z_2\). |
| 4.53c | `polar_form` | \[z_1=3 ( 20^ +i 20^ ), z_2=2 ( 40^ +i 40^ ).\] Räkna utan att gå över till rektangulär form. | Bestäm absolutbelopp och argument för \(z_2^2\). |

## Ma5 (`uppgiftermatf1.js`)

| Kort | Område | Inledning | Delens fråga |
|---|---|---|---|
| 1.06b | `mangdoperatorer` | Låt \(A=\{1,2,3,4,5,6,7\}\), \(B=\{1,3,5,7\}\) och \(C= \). Bestäm | Låt \(A=\{1,2,3,4,5,6,7\}\), \(B=\{1,3,5,7\}\) och \(C= \). Bestäm \(B C\) |
| 2.67b | `inledning_talfoljder` | Talföljden börjar \(7,11,15,19, \). | Talföljden börjar \(7,11,15,19, \). Ange vilken typ av talföljd det är. |
| 2.185typ | `aritm_geom_talfoljder` | Följden är \(160,80,40,20, \). | Är följden aritmetisk eller geometrisk? |
| 2.110a | `rekursionsformler` | Ett konto innehåller från början 10 000 kr. I slutet av varje år läggs först 3 % ränta till och därefter sätts | Skriv en rekursionsformel för saldot \(a_n\). |
| 1.788c | `mangdoperatorer` | Låt \(A=\{1,3,4,6,7,9\}\), \(B=\{4,5,6,8\}\) och \(C=\{4,5,8\}\). | Bestäm \(C B\). |
| 1.789b | `mangdoperatorer` | Grundmängden är \(G=\{0,1,2, ,10\}\). Låt \(A=\{1,3,4,6,7,9\}\) och \(B=\{4,5,6,8\}\). \(A^{ }\) betecknar kom | Bestäm \(A A^{ }\). |
