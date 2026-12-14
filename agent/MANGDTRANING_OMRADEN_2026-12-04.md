# Mängdträning i tunna områden, 4 december 2026

Användaren ville ha fler uppgifter så att eleverna inte får samma uppgifter om och om igen i Kunskapsgymmet. Uppgifterna får likna andra uppgifter, men sammanhanget och det som ska bestämmas ska variera, och inga uppgifter ska vara malluppgifter. Programinriktade områden ingår inte.

Urvalet utgår från de områden (`omr`, ett kort i Kunskapsgymmet) som har minst antal huvuduppgifter på träningsnivå 1–3. De parallella påfyllnaderna samma dag gick per delmoment ([sju delmoment](MANGDTRANING_SJU_DELMOMENT_2026-12-04.md), [fem delmoment](MANGDTRANING_FEM_DELMOMENT_2026-12-04.md)) eller till 20 spelbara uppgifter ([passvariation](PASSVARIATION_2026-12-04.md)). Den här omgången rör andra områden.

Uppgifterna skrivs för hand i `tools/mangd_2026_12_04/<modul>.py`, med egna facitsteg, ledtrådar och figurer, och byggs in med `tools/bygg-mangdtraning-2026-12-04.py <modul> --skriv`. Varje ny uppgift har `tillagd: "mängdträning 2026-12-04"`. Svaren räknas om oberoende i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 3c, När ger sinussatsen två fall? (`sinussatsen_tva_fall`, 32 → 40)

| Id | Sammanhang och vad som söks | Nivå | Svar | Räknare |
|---|---|---:|---|---|
| 4.611 | Ett snöre som spänns från \(C\) når strålen i \(B_1\) och \(B_2\). Bestäm vinkeln vid \(B_1\) ur basvinkeln i den likbenta triangeln. | 1 | 122° | nej |
| 4.612 | Fyren 12 km bort i 30° mot båtens kurs. Bestäm det kortaste avståndet till kursen. | 1 | 6 km | nej |
| 4.613 | Tilda konstruerar med passare. Avgör hur många punkter bågen skär vinkelbenet i. | 2 | 2 | ja |
| 4.614 | En mobilmast med räckvidden 3 km nära en rak väg. Avgör hur många punkter på vägen som ligger precis på gränsen. | 2 | 0 | ja |
| 4.615 | Bestäm \(B\) när den trubbiga lösningen inte får plats (\(a&gt;b\)). | 2 | 24,8° | ja |
| 4.616 | Båda trianglarna är givna (\(B=70^\circ\) eller \(110^\circ\)). Bestäm \(C\) i båda. | 1 | 75° och 35° | nej |
| 4.617 | Välj \(BC\) så att \(B\) blir rät och det finns precis en triangel. | 2 | 6,0 cm | ja |
| 4.618 | Flerval: vilka givna data ger två trianglar? Varje fel alternativ har en kommentar. | 2 | \(A=30^\circ\), \(b=10\), \(a=7\) | nej |

Delmomenten fick 26 respektive 14 uppgifter (”Sinussatsen med två fall”, ”Antal möjliga trianglar”). Alla uppgifter utom flervalet har en SVG-figur som byggs ur uppgiftens egna värden. Svar i grader har `svarFormat: "grader"`. 4.616 har `svarsstruktur: "mängd"`, så vinklarna godtas i valfri ordning. Avrundning och svarsform står i `kgInstruktion`.

Kontroll: KaTeX gav 0 fel i 484 uttryck i området. Fråga, ledtråd och facit renderades i 390 px och lästes igenom, och figurernas etiketter hamnar utanför linjerna. Den första renderingen visade att `h<a<b` i facit tolkades som en HTML-tagg. Därför skrivs `<` och `>` i matematik som `&lt;` och `&gt;`, och testet stoppar råa tecken. Två allmänna rubriker (”Beräkna” och ”Den spetsiga lösningen”) skrevs om så att de beskriver steget.

## Ma 4, Tillämpningar och problemlösning – trigonometri och formler (`trig_problemlosning_1`, 25 → 35)

Området hade bara åtta uppgifter på träningsnivå 1–2, och nästan alla parameteruppgifter gällde \(\sin x=a\) eller \(\cos x=a\) utan sammanhang.

| Id | Sammanhang och vad som söks | Nivå | Svar | Räknare |
|---|---|---:|---|---|
| 1.708 | \(\cos2v\) när \(\sin v=0{,}3\) (formeln där bara \(\sin v\) ingår) | 1 | 0,82 | nej |
| 1.709 | Rullstolsramp, \(\sin v=0{,}28\): sträckan längs marken via trigonometriska ettan | 2 | 2,4 m | ja |
| 1.710 | Gavelröste med areasatsen: båda takvinklarna som ger 10 m² | 2 | 53,1° och 126,9° | ja |
| 1.711 | Rektangel i en halvcirkel, \(A=32\sin v\cos v\): vinkeln som ger 8 cm² | 2 | 15° och 75° | nej |
| 1.712 | Två växelspänningar \(\sin t\) och \(2\cos t\): när de är lika (\(\tan t=2\)) | 2 | 63,4° och 243,4° | ja |
| 1.713 | Kastformeln: den andra kastvinkeln med samma kastlängd som 20° | 1 | 70° | nej |
| 1.714 | Vindkraftverk: hur många gånger per varv bladspetsen är 16 m upp | 1 | 2 | nej |
| 1.715 | Tidvatten, graf för 12 h: hur många gånger per dygn djupet är 5,0 m | 2 | 4 | nej |
| 1.716 | \(2\cos x=a\) med ofylld ändpunkt i 360°: värdena som ger exakt en lösning | 2 | −2 och 2 | nej |
| 1.717 | Flerval: \(\sin x=k\) på \(0^\circ\le x\le180^\circ\) med exakt två lösningar | 2 | \(0\le k&lt;1\) | nej |

Delmomenten har nu 21 (parameterproblem) och 14 (tillämpningar med formler) uppgifter. Alla utom 1.708 har en figur, och graferna ritas ur uppgiftens egen funktion. 1.708 är en ren formeluppgift där en figur inte tillför något. Svar med flera vinklar har `svarsstruktur: "mängd"`.

Kontroll: KaTeX gav 0 fel i 386 uttryck i området. Fråga, ledtråd och facit renderades i 390 px. Den första renderingen hade tre för breda formelrader (delades upp), krockande etiketter i gavelfiguren, en kastbana under marken och tomma grafer när funktionen var odefinierad. Grafhjälparen delar nu kurvan vid odefinierade värden.

## Ma 4, Samband mellan förändringshastigheter (`forandringshastigheter`, 41 → 49)

Området hade fem uppgifter på träningsnivå 1–2. Nästan alla uppgifter på nivå 3 handlar om ballonger, cirklar, kuber och cylindrar. De nya uppgifterna har andra sammanhang, och flera av dem frågar efter något annat än hur snabbt volymen eller arean ökar.

| Id | Sammanhang och vad som söks | Nivå | Svar | Räknare |
|---|---|---:|---|---|
| 3.538 | Pool 10 m × 4 m fylls med 0,8 m³/min: hur snabbt nivån stiger | 1 | 0,02 m/min | ja |
| 3.539 | Temperaturen \(T=15-0{,}0065h\) utanför ett stigande flygplan (negativt svar) | 1 | −0,052 °C/s | ja |
| 3.540 | Ugnen värms 4 °C/min: hastigheten i °F/min, graf över \(F=1{,}8C+32\) | 1 | 7,2 °F/min | nej |
| 3.541 | Vas: \(dV/dh\) läses som tangentens lutning i en graf | 1 | 20 cm³/s | nej |
| 3.542 | Gatlykta: skuggans spets när \(s=0{,}6x\) är given | 2 | 2,24 m/s | nej |
| 3.543 | Cykelpump, \(p=1200/V\), volymen minskar: två negativa faktorer | 2 | 37,5 kPa/s | ja |
| 3.544 | Pizzadeg där diametern växer med 2 cm/min | 2 | \(30\pi\approx94{,}2\) cm²/min | ja |
| 3.545 | Effekten \(P=U^2/20\) när spänningen höjs med 0,5 V/s | 2 | 0,5 W/s | nej |

Alla åtta har figur: pool, flygplan, tre grafer, gatlykta, pizza och krets. Kontroll: KaTeX gav 0 fel i 469 uttryck i området, och renderingen i 390 px gav inga för breda rader. Flygplansfiguren visade först farten längs en sned bana. Texten och figuren säger nu att det är höjden som ökar med 8 m/s.

### Enheter med fel skiftläge i svarsinstruktionerna

Vid genomgången av området syntes ”Svara i n/s” och ”Svara i k/s” (Ma4 3.528 och 3.529). En sökning i alla banker hittade också ”°c” (Ma2 5.110), ”°f” (Ma3 2.1257) och ”kwh” (Ma4 3.69). Alla fem ändrades till N/s, K/s, °C, °F och kWh. Bara `kgInstruktion` ändrades. Testet stoppar att de kommer tillbaka.

## Ma 3c, Deriverbarhet (`deriverbarhet`, 26 → 34)

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 3.1280 | Taxitaxa som byter kilometerpris vid 10 km: \(K'(14)\) ur grafen | grafer | 1 | 12 kr/km |
| 3.1281 | Porto som trappstegsfunktion: \(P'(30)\) på en vågrät del | grafer | 1 | 0 |
| 3.1282 | Cyklist som stannar vid rödljus: \(s'(8)\) ur sträcka–tid-grafen | grafer | 1 | 0,4 km/min |
| 3.1283 | Termostat som slår på värmen: tidpunkten då \(T\) inte är deriverbar | grafer | 1 | 3 h |
| 3.1284 | Hiss som passerar en våning, \(d(t)=|2t-6|\): \(d'(1)\) och \(d'(5)\) | deriverbarhet | 2 | −2 och 2 m/s |
| 3.1285 | \(x^3\) och \(kx-2\): \(k\) så att grafen hänger ihop (facit visar att lutningen också stämmer) | deriverbarhet | 2 | 3 |
| 3.1286 | Lodrät tabell med differenskvoter från båda hållen: \(f'(2)\) | grafer | 2 | 4 |
| 3.1287 | Flerval: hopp trots samma lutning på båda sidor | deriverbarhet | 2 | Nej, grafen gör ett hopp |

Ingen uppgift kräver räknare. Graferna har skalvärden just vid de punkter som facit läser av. Kontroll: KaTeX gav 0 fel i 348 uttryck i området. Den första renderingen hade fyra för breda formelrader och en tabell med sju kolumner, som nu är lodrät.

## Ma 5, Induktionsbevis (`induktionsbevis`, 26 → 34)

De flesta uppgifterna i området är hela bevis på nivå 3–5. De nya tränar delarna i ett bevis i olika sammanhang. Ingen av dem kräver räknare.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 2.732 | Handskakningar: nya handskakningar när den elfte personen kommer | delar | 1 | 10 |
| 2.733 | Flerval: algebran \(\frac{k(k-1)}{2}+k\) i handskakningssteget | delar | 2 | \(\frac{(k+1)k}{2}\) |
| 2.734 | Flerval: kubtorn, antal kuber i det nya lagret | delar | 1 | \((k+1)^2\) |
| 2.735 | Kontroll av \(\sum k(k+1)=\frac{n(n+1)(n+2)}{3}\) för \(n=3\) | delar | 1 | 20 |
| 2.736 | L-brickor på ett \(2^n\cdot2^n\)-golv med en ruta borttagen, \(n=3\) | bevis | 2 | 21 |
| 2.737 | Hanois torn: \(T_5\) ur \(T_{n+1}=2T_n+1\) | bevis | 1 | 31 |
| 2.738 | Konstanten \(c\) i \(6^{k+1}-1=6(6^k-1)+c\) | delar | 2 | 5 |
| 2.739 | Flerval: steget fungerar men basfallet inte (\(n^2+n+1\) är jämnt) | delar | 2 | Nej, basfallet stämmer inte |

Figurer finns till handskakningarna, kubtornet, L-brickorna och Hanois torn. De algebraiska delarna (2.733, 2.735, 2.738 och 2.739) har ingen figur, eftersom en bild inte hjälper där. Ma5-banken har inget `kurs`-fält, så byggskriptet lägger bara till fältet när modulen anger en kurs. Kontroll: KaTeX gav 0 fel i 380 uttryck, och två för breda formelrader delades upp.

## Fy 2, Längdkontraktion (`langdkontraktion`, 34 → 42)

Området hade tio uppgifter med uttrycklig träningsnivå 1–2, och de flesta räknar ett skepps längd ur egenlängd och fart. Facit följer [FACITMALL](FACITMALL.md) för fysik: givet och sökt, formeln i rubriken och insättning med enheter. Precisionen ligger i `svarVardesiffror: 2`, och inga naturkonstanter står i texten.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 6.350 | Skeppets bredd vinkelrätt mot rörelsen | 1 | 20 m |
| 6.351 | Två skepp som passerar varandra: B:s längd enligt A (symmetri) | 1 | 48 m |
| 6.352 | Vintergatans diameter för en kosmisk proton med \(\gamma=1{,}0\cdot10^7\) | 1 | 0,010 ljusår |
| 6.353 | Area av ett kvadratiskt solsegel i rörelse | 2 | 80 m² |
| 6.354 | Partikelpaket i en accelerator: egenlängd ur uppmätt längd vid \(0{,}99c\) | 2 | 21 mm |
| 6.355 | Fart som ger en procents kontraktion | 2 | \(0{,}14c\) |
| 6.356 | Samma tåg vid \(0{,}60c\) och \(0{,}80c\) (egenlängden först) | 2 | 120 m |
| 6.357 | Tiden för en sond att passera en station, i sondens system | 2 | 8,9 µs |

6.357 godtar svar räknade med både \(c=2{,}998\cdot10^8\) och \(3{,}00\cdot10^8\) m/s, och testet prövar båda. Alla uppgifter har figur. Kontroll: KaTeX gav 0 fel i 255 uttryck, och renderingen i 390 px gav inga för breda rader. Äldre facit i området skriver enheter som `\mathrm{år}`, och KaTeX varnar för å i matematikläge. Fy2 5.40 och 5.43 har tomma `<p></p>` sedan tidigare. Inget av detta ändrades här.

## Ma 4, Trigonometriska ekvationer med formler (`trig_ekv_formler`, 42 → 50)

Nästan alla uppgifter var hela lösningar ”Lös ekvationen …” på träningsnivå 3–5. De nya uppgifterna tränar ett steg i taget och har två tillämpningar.

| Id | Vad som tränas | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 1.718 | Andragradsekvationen efter \(t=\sin x\), grafiskt med pq-formeln som alternativ | substitution | 1 | 0,5 och 2 |
| 1.719 | \(\sin x=-3\) eller \(\frac12\): antal lösningar | substitution | 1 | 2 |
| 1.720 | Flerval: skriva om \(2\cos^2x+\sin x-1=0\) med trigonometriska ettan | substitution | 2 | \(2\sin^2x-\sin x-1=0\) |
| 1.721 | Polarisationsfilter, \(I=I_0\cos^2v=0{,}25I_0\) | substitution | 2 | 60° och 120° |
| 1.722 | Nollproduktmetoden: \(\sin x(2\cos x-1)=0\) | identiteter | 2 | 0°, 60°, 180°, 300° |
| 1.723 | Flerval: faktorisera \(\sin2x-\sin x\) | identiteter | 1 | \(\sin x(2\cos x-1)=0\) |
| 1.724 | Kastvinkeln där kastlängden är fyra gånger maxhöjden | identiteter | 2 | 45° |
| 1.725 | Antal skärningar mellan \(\sin2x\) och \(\sin x\) i en figur | identiteter | 1 | 4 |

1.718 har `geogebra: true` och en SVG-graf i facit där nollställena läses av. Ingen av de andra uppgifterna kräver räknare. Rena omskrivningar (1.720, 1.722, 1.723 och 1.724) har ingen figur. Kontroll: KaTeX gav 0 fel i 869 uttryck i området, och två för breda rader delades upp.

## Fy 2, Relativistisk energi (`relativistisk_energi`, 37 → 45)

Området handlade nästan bara om elektroner och protoner med given fart. De nya uppgifterna har andra sammanhang. Inga konstanter står i texten (c, viloenergier och 1 eV slås upp), och precisionen ligger i `svarVardesiffror: 2`.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 6.358 | Mobilbatteri som får \(3{,}6\cdot10^4\) J: massökningen | vilo | 1 | \(4{,}0\cdot10^{-13}\) kg |
| 6.359 | Solen, \(3{,}8\cdot10^{26}\) W: massförlust per sekund | vilo | 1 | \(4{,}2\cdot10^9\) kg |
| 6.360 | Fusion D + T: energin i MeV ur massminskningen | vilo | 2 | 18 MeV |
| 6.361 | Proton med totala energin 1876 MeV: farten | total | 2 | \(0{,}87c\) |
| 6.362 | Proton med totala energin 1,5 GeV: rörelseenergin | total | 1 | 560 MeV |
| 6.363 | Elektron vid \(0{,}90c\): relativistisk delat med klassisk rörelseenergi | total | 2 | 3,2 |
| 6.364 | Flerval: totala energin när farten går från \(0{,}40c\) till \(0{,}80c\) | total | 2 | ökar ungefär 1,5 gånger |
| 6.365 | Rörelseenergin lika stor som viloenergin: \(\gamma\) | total | 1 | 2 |

Talen är valda så att svar räknade med \(c=2{,}998\cdot10^8\) eller \(3{,}00\cdot10^8\) m/s och protonens viloenergi 938 eller 938,3 MeV avrundas till samma två värdesiffror. Batteriet fick därför \(3{,}6\cdot10^4\) J i stället för \(4{,}0\cdot10^4\) J, där de två c-värdena ger 4,4 respektive \(4{,}5\cdot10^{-13}\) kg. Testet prövar det på samma sätt som Kunskapsgymmet rättar: facit avrundat till elevens antal värdesiffror. Kontroll: KaTeX gav 0 fel i 317 uttryck, och två för breda rader delades upp.

## Fy 1, Newtons första lag och kraftjämvikt (`newton1`, 55 → 65)

Området hade bara 5 kort på nivå 1 och nästan bara rituppgifter och snörkrafter med vinklar. De nya korten är vardagliga jämviktslägen där eleven ska bestämma en kraft eller välja rätt kraftbild. g står inte i texten (9,82 m/s² i facit), och precisionen ligger i `svarVardesiffror: 2`.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.1150 | Dragkamp, 1250 N mot 1180 N: kraftresultanten på repet | resultant | 1 | 70 N |
| 4.1151 | Flerval: hisslinans kraft när hissen åker uppåt med konstant fart | snörkrafter | 1 | lika stor som tyngdkraften |
| 4.1152 | Drönare (1,2 kg) som svävar: lyftkraften | resultant | 1 | 12 N |
| 4.1153 | Godståg med konstant fart: rullmotståndet (farten behövs inte) | resultant | 2 | 18 kN |
| 4.1154 | Barn (28 kg) på gunga i två lodräta kedjor: kraften i varje kedja | snörkrafter | 2 | 140 N |
| 4.1155 | Klättrare (62 kg) i topprep: kraften på karbinhaken | snörkrafter | 2 | 1,2 kN |
| 4.1156 | Två hundar drar vinkelrätt, 36 N och 15 N: hur hårt du måste hålla | resultant | 2 | 39 N |
| 4.1157 | Regndroppe (0,050 g) med konstant fart: luftmotståndet | resultant | 2 | 0,49 mN |
| 4.1158 | Flerval: krafterna på en låda på ett lastbilsflak med konstant fart | rita krafter | 1 | tyngdkraft och normalkraft |
| 4.1159 | Flerval: är en boll i kraftjämvikt i sitt högsta läge? | resultant | 2 | nej |

Varje kort har en figur, och flervalens felaktiga alternativ bygger på vanliga missuppfattningar (kraft i rörelseriktningen, kastkraft, ”farten noll betyder jämvikt”). Svaren blir desamma med g = 9,81. I samma arbete fick 4.1005 (från `PASSVARIATION_2026-12-04.md`) formeln \(F_{\text{res}}=0\) i sin rubrik, så att den följer facitmallen. `fysik1-kapitel4.test.js` räknar nu även 4.1005 och de nya numeriska korten, och flervalen undantas där eftersom de kontrolleras i `mangdtraning-omraden-2026-12-04.test.js`. Kontroll: KaTeX gav 0 fel i 403 uttryck, en för bred rad delades upp och bankvalidatorn har inga anmärkningar på de nya korten.

Tillägg samma dag: 4.1154, 4.1155 och 4.1158 skriver ”vertikal/horisontell” i stället för ”lodrät/vågrät” enligt stilguiden (`sprak-2026-11-17.test.js`).

## Fy 2, Växelström (`vaxelstrom`, 34 → 44)

Området hade många nästan likadana kort (toppvärde 325 V → effektivvärde, frekvensen ur \(u(t)\)) och få på nivå 1–2. De nya korten läser av grafer, använder märkningar på apparater och frågar efter andra storheter.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 3.603 | Tongenerator, oscilloskopbild: frekvensen ur periodtiden | sinus | 1 | 250 Hz |
| 3.604 | Graf med toppvärdet 15 V: effektivvärdet | sinus | 1 | 11 V |
| 3.605 | Hårtork 230 V, 1600 W: strömmens toppvärde | sinus | 2 | 9,8 A |
| 3.606 | Flerval: uttrycket för det amerikanska elnätet (120 V, 60 Hz) | sinus | 2 | \(u=170\sin(120\pi t)\) V |
| 3.607 | \(u=325\sin(100\pi t)\): spänningen vid 2,5 ms | sinus | 2 | 230 V |
| 3.608 | Mobilladdare 230 V → 5,0 V: varv i sekundärlindningen | transformator | 1 | 50 varv |
| 3.609 | Svetsaggregat 230 V → 20 V, 4,0 A in: strömmen ut | transformator | 2 | 46 A |
| 3.610 | Flerval: dynamon snurrar dubbelt så fort, toppvärde och frekvens | generatorn | 1 | båda fördubblas |
| 3.611 | Elnätet 50 Hz: riktningsbyten per sekund | sinus | 1 | 100 gånger |
| 3.612 | Glödlampa 230 V, 60 W: största momentana effekten | sinus | 2 | 120 W |

Antal (3.608 och 3.611) rättas exakt: byggskriptet hoppar över `svarVardesiffror` för den nya svarstypen `Antal`, och korten har ordenheten `varv` respektive `gånger` precis som tidigare Fy2-kort. Kontroll: KaTeX gav 0 fel i 377 uttryck, bankvalidatorn har inga anmärkningar och figurerna är granskade i skärmdumpar (två etiketter flyttades). `fy2-niva12-2026-10-25` och `sprak-2026-11-17` gav samma fel före och efter ändringen.

## Fy 2, Vågrörelser (`vagrorelser`, 39 → 49)

Området hade inga kort på nivå 1–2 i delmomenten om superposition och om reflektion, brytning och diffraktion. Nu har de det. De nya korten byter sökt storhet (utslag i en punkt, avstånd ur ett eko, ny våglängd, amplitud) och sammanhang (kaj, vågtank, klassrumsdörr, arena, slinky).

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 2.628 | Flerval: lika stora pulser uppåt och nedåt ligger över varandra | superposition | 1 | linan är rak |
| 2.629 | Flerval: pulser av olika höjd efter mötet | superposition | 1 | som före, samma håll |
| 2.630 | Rutnät: utslaget i P efter 3,0 s | superposition | 2 | 2,0 cm |
| 2.631 | Våg från en boj till en kaj och tillbaka på 5,0 s: avståndet | reflektion/brytning | 2 | 1,5 m |
| 2.632 | Flerval: frekvens och våglängd på grunt vatten | reflektion/brytning | 1 | samma f, kortare λ |
| 2.633 | Vågtank, 8,0 cm och 0,40 m/s till 0,25 m/s: ny våglängd | reflektion/brytning | 2 | 5,0 cm |
| 2.634 | Flerval: ljud böjer av runt en dörr men inte ljus | reflektion/brytning | 2 | våglängden jämfört med öppningen |
| 2.635 | Figur, topp till dal 30 cm: amplituden | form | 2 | 15 cm |
| 2.636 | Publikvågen, 120 m på 6,0 s: hastigheten | form | 1 | 20 m/s |
| 2.637 | Slinky, 3,0 Hz och 25 cm mellan förtätningar: hastigheten | form | 1 | 0,75 m/s |

Varje kort har en figur. Kontroll: KaTeX gav 0 fel i 238 uttryck, bankvalidatorn har inga anmärkningar och två figuretiketter flyttades efter skärmdumpen.

## Ma 4, Area mellan kurvor (`areor_mellan_kurvor`, 38 → 46)

Området hade nästan bara uppgifter av typen ”Bestäm arean mellan kurvorna …” utan sammanhang, och bara 12 kort på nivå 1–2. De nya korten har ett skuggat område i en figur och ändrar vad som söks (rätt integral, försprång, vattenmängd, gräsyta) och hur svaret kontrolleras.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.649 | Flerval: integralen till ett skuggat område mellan \(y=x+2\) och \(y=x^2\) | 1 | \(\int_{-1}^{2}(x+2-x^2)\,dx\) |
| 4.650 | \(y=x^2+2\) ovanför \(y=1\), \(0\le x\le3\) | 1 | 12 |
| 4.651 | Triangel mellan y-axeln, \(y=6-x\) och \(y=x\), kontroll med \(bh/2\) | 1 | 9 |
| 4.652 | Två bilars hastighetsgrafer: hur långt före bil B är efter 5,0 s | 2 | 25 m |
| 4.653 | Tank med tillflöde 8 l/min och utflöde \(2t\) l/min: ökningen på 4 min | 2 | 16 liter |
| 4.654 | \(y=\sqrt x\) och \(y=x/2\) | 2 | \(4/3\) |
| 4.655 | \(y=4x\) och \(y=x^3\) i första kvadranten | 2 | 4 |
| 4.656 | Gräsmatta mellan gången \(y=20\) och rabattkanten \(y=0{,}05x^2\) | 2 | 533 m² |

Ingen uppgift behöver räknare utom 4.656, och GeoGebra behövs inte. Grafhjälpen `figurer.graf` ritar nu y-axeln vid \(x=0\) när x-intervallet går över noll, i stället för vid vänsterkanten. Det påverkar bara figurer som byggs från och med nu, inte figurer som redan ligger i bankerna. Kontroll: KaTeX gav 0 fel i 465 uttryck, två för breda rader delades upp och bankvalidatorn har inga anmärkningar. `granska-svg.test.js` gav samma tre fel före ändringen.

## Fy 2, Atomens struktur (`atomstruktur`, 32 → 42)

Nästan alla uppgifter i området räknade med väteatomens nivåformel. De nya korten har andra atomer och ljuskällor och frågar efter våglängd, foton, strålningsslag eller energi efter en krock. Inga konstanter står i texten.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.549 | Natriumlampa, nivån 2,10 eV: våglängden | spektrum | 2 | 590 nm |
| 4.550 | Väte från \(n=4\): antal spektrallinjer (schematiskt diagram) | väte | 1 | 6 linjer |
| 4.551 | Väte från \(n=3\) direkt till \(n=1\): fotonens energi | väte | 1 | 12 eV |
| 4.552 | Flerval: vilken foton en tänkt atom i grundtillståndet kan absorbera | spektrum | 2 | 5,0 eV |
| 4.553 | Flerval: vitt ljus genom kall natriumgas | spektrum | 1 | mörka linjer |
| 4.554 | Blå laser 405 nm: fotonens energi i eV | spektrum | 1 | 3,1 eV |
| 4.555 | Flerval: vilken sorts strålning en foton på 10,2 eV är | spektrum | 2 | ultraviolett |
| 4.556 | Lysrör, 4,9 eV i två steg, ena fotonen 2,3 eV: den andra | spektrum | 1 | 2,6 eV |
| 4.557 | Neonskylt 640 nm: fotonens energi i J | spektrum | 1 | \(3{,}1\cdot10^{-19}\) J |
| 4.558 | Elektron med 11,0 eV exciterar väte till \(n=2\): rörelseenergin kvar | väte | 2 | 0,8 eV |

Testet prövar att 4.549, 4.554 och 4.557 avrundas till samma två värdesiffror med \(h\) = 6,626 eller 6,63·10⁻³⁴ Js, \(c\) = 2,998 eller 3,00·10⁸ m/s och 1 eV = 1,602 eller 1,60·10⁻¹⁹ J. Kontroll: KaTeX gav 0 fel i 402 uttryck, två för breda rader delades upp, tre figurer justerades efter skärmdumpen och bankvalidatorn har inga anmärkningar.

## Fy 2, Pendlar (`pendlar`, 36 → 44)

Området hade redan flera sammanhang (kyrktorn, lian, pendelur). De nya korten tränar sådant som saknades: att läsa en period ur en graf eller video, en halv period, vilken längd som räknas och hur perioden skalar.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 2.638 | Gunga med 2,4 m långa kedjor: periodtiden | period | 1 | 3,1 s |
| 2.639 | Graf över läget, period 1,2 s: längden | period | 2 | 0,36 m |
| 2.640 | Video, vändläge till vändläge på 0,75 s: längden | period | 2 | 0,56 m |
| 2.641 | Gunga med 3,0 m/s i lägsta läget: höjden i vändläget | energi | 1 | 0,46 m |
| 2.642 | Flerval: barnet ställer sig upp på gungan | period | 2 | kortare period |
| 2.643 | Rivningskula i 12 m vajer: vändläge till vändläge | period | 2 | 3,5 s |
| 2.644 | Kula släpps från 12 cm och vänder vid 10 cm: förlorad andel | energi | 2 | 17 % |
| 2.645 | Pendlar på 0,25 m och 1,0 m: svängningar för den korta | period | 1 | 20 svängningar |

Svaren blir desamma med g = 9,81. Kontroll: KaTeX gav 0 fel i 239 uttryck, två figurer justerades efter skärmdumpen och bankvalidatorn har inga anmärkningar.

## Fy 2, Elektriska fält (`elektriska_falt`, 28 → 38 kort i elevträningen)

Kondensatorerna är pausade i Kunskapsgymmet (beslut 2026-11-20). Därför handlar alla tio uppgifter om fält, kraft, potential och arbete, i familjen Elektrisk kraft och fältstyrka. Ett första utkast med sju kondensatoruppgifter ersattes innan det skrevs till banken. Området har nu 23 kort på nivå 1–2 (tidigare 13).

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 3.613 | Jordens fält vid marken: spänningen mellan huvud och fötter | 1 | 270 V |
| 3.614 | Elektrofilter, 40 kV över 10 cm: kraften på ett dammkorn | 2 | \(8{,}0\cdot10^{-10}\) N |
| 3.615 | Elektron accelereras från vila genom 500 V: farten | 2 | \(1{,}3\cdot10^7\) m/s |
| 3.616 | Väteatomen: kraften mellan proton och elektron | 2 | \(8{,}2\cdot10^{-8}\) N |
| 3.617 | Flerval: kraftens riktning på en elektron mellan plattor | 1 | uppåt, mot den positiva plattan |
| 3.618 | Dubbel laddning och dubbelt avstånd: nya kraften | 2 | 0,18 N |
| 3.619 | Heliumkärna genom 4,0 kV: rörelseenergin | 1 | \(1{,}3\cdot10^{-15}\) J |
| 3.620 | Oscilloskop: fältstyrkan som ger accelerationen \(10^{15}\) m/s² | 2 | \(5{,}7\cdot10^3\) V/m |
| 3.621 | Flerval: var fältet runt en punktladdning är starkast | 1 | punkten A |
| 3.622 | Arbetet från A till C när en del av vägen är vinkelrät mot fältet | 2 | \(2{,}4\cdot10^{-4}\) J |

Inga konstanter står i texten. Svaren blir desamma med e = 1,60·10⁻¹⁹ C och mₑ = 9,11·10⁻³¹ kg. Kontroll: KaTeX gav 0 fel, en figur justerades efter skärmdumpen (etiketten krockade med en fältlinje) och bankvalidatorn har inga anmärkningar. Regressionstest: `tools/mangdtraning-omraden-2026-12-04.test.js` (kontrollerar också att inga kondensatorer kommit in).

## Ma4, Grafiska metoder (`grafiska_metoder`, 13 → 21 kort på nivå 1–2)

Området hade mest ”beräkna arean under linjen …” utan sammanhang. De nya korten tolkar integraler som areor med olika representationer: flödesgraf, givna areor, tabell med trapetsmetoden, rektangelsumma, okänd gräns, uppdelad integral, hastighetsgraf med tecken och geometrisk area mot integral.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.662 | Flödesgraf för en pool: vattnet efter 10 minuter | ur grafer | 1 | 210 liter |
| 4.663 | Givna areor 5 ovanför och 2 under x-axeln: integralen | geometrisk area | 1 | 3 |
| 4.664 | Solcellernas effekt i en tabell: energin med trapetsmetoden | ur grafer | 2 | 16,7 kWh |
| 4.665 | Flerval: rektangelsumma med vänstra kanten för en avtagande funktion | geometrisk area | 1 | för stor |
| 4.666 | Arean under \(y=x\) från 0 till \(b\) är 12,5: bestäm \(b\) (figur utan skala) | geometrisk area | 2 | 5 |
| 4.667 | Integralen från 2 till 7 är 12 och från 2 till 4 är 5: delen från 4 till 7 | geometrisk area | 1 | 7 |
| 4.668 | Hiss som åker upp och ner: läget efter 16 s | ur grafer | 2 | 10 m |
| 4.669 | Geometrisk area mellan \(y=2-x\) och x-axeln, \(0\le x\le5\) | geometrisk area | 2 | 6,5 |

Inga svar krockar med andra kort i området (4.666 ändrades från \(b=6\) av det skälet). Kontroll: KaTeX gav 0 fel, tre figurer justerades efter skärmdumpen (kurvor som fortsatte förbi området, skalan som avslöjade \(b\)) och bankvalidatorn har inga anmärkningar.

## Ma4, Avläsa och rita i komplexa talplanet (`avlasa_rita`, 11 → 19 kort i elevträningen på nivå 1–2)

Området hade nästan bara ”Beskriv mängden \(|z-c|=r\)”. De nya korten tolkar absolutbeloppet som avstånd i figurer och sammanhang. Området ligger i kapitel 5 men har id:n 4.x, så byggskriptet fick en valfri `IDPREFIX` i modulen.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.670 | Flerval: villkoret för en skuggad cirkelskiva kring origo | tolka figurer | 1 | \(\lvert z\rvert\le4\) |
| 4.671 | Fyr och segelbåt på en karta: avståndet | ortslinjer | 1 | 10 km |
| 4.672 | Flerval: ser båten fyrens ljus (räckvidd 3 km)? | ortslinjer | 2 | ja, ungefär 2,8 km |
| 4.673 | Två mobilmaster i 2 och 6: realdelen för punkterna lika långt från båda | ortslinjer | 2 | 4 |
| 4.674 | Cirkel med medelpunkten \(3-4i\) genom origo: radien | ortslinjer | 1 | 5 |
| 4.675 | Flerval: ring kring \(2i\) med radierna 1 och 3 | tolka figurer | 2 | \(1\le\lvert z-2i\rvert\le3\) |
| 4.676 | Cirkeln \(\lvert z-3\rvert=5\) skär den imaginära axeln: imaginärdelarna | ortslinjer | 2 | 4 och −4 |
| 4.677 | Flerval: cirkeln \(\lvert z\rvert=2\) flyttas till medelpunkten \(-1+3i\) | tolka figurer | 2 | \(\lvert z+1-3i\rvert=2\) |

Alla flerval har en kommentar till varje felaktigt alternativ (fel tecken på medelpunkten, saknat hål, radien i kvadrat, summan av koordinatskillnaderna). Kontroll: KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar. Svaret 5 på 4.674 delas med 4.589, som är en annan uppgiftstyp (största värdet av \(\lvert z+3\rvert\)).

## Ma3c, Derivatans definition (`derivatans_definition`, 14 → 22 kort på nivå 1–2)

Området hade mest ”Använd derivatans definition för att bestämma f′(a) när f(x) = …”. Enligt beslutet 2026-11-20 är insättning med flera termer och kvadreringsregeln nivå 3, så korten använder bara linjära funktioner och en enda kvadratterm. Kuben i 2.1295 utvecklas bara som kontroll i facit.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 2.1292 | Stearinljus \(L(t)=12-0{,}5t\): \(L'(4)\) med definitionen | definitionen | 1 | −0,5 cm/h |
| 2.1293 | Kvadratisk platta som värms, \(A(s)=s^2\): \(A'(7)\) | definitionen | 2 | 14 |
| 2.1294 | Sekant genom \((-1,1)\) och \((3,9)\) på \(y=x^2\) ur en graf | tolka | 1 | 2 |
| 2.1295 | Tabell med differenskvoter för \(x^3\) och \(h=0{,}1;\ 0{,}01;\ 0{,}001\) | tolka | 1 | 12 |
| 2.1296 | Bil med \(s(t)=4t^2\): farten efter 3 s med definitionen | definitionen | 2 | 24 m/s |
| 2.1297 | Flerval: rätt differenskvot för \(x^2\) i \(a=-1\) | definitionen | 2 | \(\frac{(-1+h)^2-1}{h}\) |
| 2.1298 | Sten som faller \(5t^2\) m: medelfarten mellan 2 och 2,1 s | tolka | 1 | 20,5 m/s |
| 2.1299 | Flerval: elevens fel \(f(3+h)=3+h^2\) | definitionen | 2 | hela \(3+h\) ska kvadreras |

Figur saknas med flit i 2.1296 (bara ett uttryck) och 2.1299 (felanalys av en rad). Svaren krockar inte med andra kort i området. Kontroll: KaTeX gav 0 fel, tre breda formelrader bröts för mobil och bankvalidatorn har inga anmärkningar.

## Ma3c, Trigonometriska ekvationer (`trig_ekvationer`, 14 → 22 kort på nivå 1–2)

Området hade nästan bara ”Lös sin x = exakt värde i 0° ≤ x < 360°”. De nya korten tränar ett tankesteg i taget med enhetscirkeln, grafer och ett sammanhang.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.619 | Enhetscirkeln: andra lösningen till \(\sin x=0{,}8\) när \(53{,}1^\circ\) är given | 1 | \(126{,}9^\circ\) |
| 4.620 | Cosinusgraf: andra lösningen till \(\cos x=0{,}3\) när \(72{,}5^\circ\) är given | 1 | \(287{,}5^\circ\) |
| 4.621 | Graf över två varv: antalet lösningar till \(\sin x=0{,}5\) | 1 | 4 |
| 4.622 | Ventilen på ett cykelhjul, \(h(v)=35-30\cos v\): lika högt som navet | 2 | \(90^\circ\) och \(270^\circ\) |
| 4.623 | \(\sin36{,}9^\circ\approx0{,}6\) given: lös \(\sin x=-0{,}6\) | 2 | \(216{,}9^\circ\) och \(323{,}1^\circ\) |
| 4.624 | \(2\sin x=-\sqrt2\) | 2 | \(225^\circ\) och \(315^\circ\) |
| 4.625 | Flerval: i vilka kvadranter ligger lösningarna till \(\cos x=-0{,}7\)? | 1 | andra och tredje |
| 4.626 | \(\sin x=\frac12\) i intervallet \(90^\circ\le x\le270^\circ\) | 2 | \(150^\circ\) |

Svaret på 4.622 är detsamma som på 4.46 (\(\cos x=0\)), men 4.622 är en tillämpning där ekvationen först ska ställas upp. Kontroll: KaTeX gav 0 fel, fyra figurer justerades efter skärmdumpen (etiketter som krockade) och bankvalidatorn har inga anmärkningar.

## Fy 2, Cirkelrörelse (`cirkel`, 10 → 18 kort på nivå 1–2)

Området hade många karuseller, centrifuger och bilar. De nya korten har egna sammanhang och tränar fart ur varvtal, centripetalacceleration, centripetalkraft, proportionalitet och tröghetslagen.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 1.138 | Tvättmaskinstrumma, 1200 varv/min: klädernas fart | fart | 1 | 31 m/s |
| 1.139 | Släggkastning, 7,26 kg i 25 m/s: kraften i vajern | kraft | 1 | 2,5 kN |
| 1.140 | Månen runt jorden: centripetalaccelerationen | fart | 2 | \(2{,}7\cdot10^{-3}\) m/s² |
| 1.141 | Bil i en rondell: kraften in mot mitten | kraft | 1 | 5,1 kN |
| 1.142 | Spetsen på en minutvisare: farten | fart | 1 | 0,21 mm/s |
| 1.143 | Flerval: bollens bana när snöret går av | kraft | 1 | längs tangenten |
| 1.144 | Cyklist i en snävare kurva med samma fart: friktionskraften | kraft | 2 | 320 N |
| 1.145 | Salladsslunga, 4,0 varv/s: centripetalaccelerationen | fart | 2 | 69 m/s² |

Inga naturkonstanter behövs. Kontroll: KaTeX gav 0 fel (två äldre varningar finns kvar i området), tre figurer justerades efter skärmdumpen (rörelseriktningen i 1.143 ska vara medurs för att tangenten ska peka åt höger, och etiketter som krockade) och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 5, Partiell integration (`partiell_integration`, 14 → 22 kort på nivå 1–2, varav 3 på nivå 1)

Området hade inga kort på nivå 1, och korten på nivå 2 var nästan bara ”Bestäm \(\int xe^{kx}\,dx\)”. De nya korten tränar valet av \(u\) och \(v'\), integralen som återstår efter ett steg, kontroll genom derivering och tillämpningar med figur.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 3.363 | Flerval: vilken faktor som ska deriveras i \(\int xe^{3x}\,dx\) | 1 | \(u=x\), \(v'=e^{3x}\) |
| 3.364 | Flerval: valet i \(\int x\ln x\,dx\) | 1 | \(u=\ln x\), \(v'=x\) |
| 3.365 | Fyll i integralen som återstår i \(\int x\cos x\,dx=x\sin x-\int\square\,dx\) | 1 | \(\sin x\) |
| 3.366 | Läkemedel i blodet, \(c(t)=8te^{-t}\): AUC från 0 till 4 h | 2 | \(8-40e^{-4}\approx7{,}27\) |
| 3.367 | Flerval: primitiv funktion till \(xe^{-2x}\), kontroll genom derivering | 2 | \(-\left(\frac x2+\frac14\right)e^{-2x}\) |
| 3.368 | Partikel med \(v(t)=t\sin t\): sträckan från 0 till \(\pi\) | 2 | \(\pi\) m |
| 3.369 | Arean under \(y=\ln x\) från 1 till \(e^2\) | 2 | \(e^2+1\) |
| 3.370 | Bestäm \(a\) och \(b\) så att \((ax+b)e^x\) är en primitiv funktion till \(xe^x\) | 2 | \(a=1\), \(b=-1\) |

Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel, två figurer justerades efter skärmdumpen (kurvan i 3.368 slutar vid \(\pi\), etiketterna i 3.369 krockade) och långa facitrader bröts för mobil. Bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, Andragradsekvationer med komplexa lösningar (`andragradsekv_komplexa`, 14 → 22 kort på nivå 1–2)

Området hade nästan bara ”Lös ekvationen \(z^2+pz+q=0\)”. De nya korten tränar när lösningarna inte är reella, roten ur ett negativt tal, prövning genom insättning, en ekvation som löses utan pq-formeln, rötternas läge i talplanet, felsökning i en elevlösning och att bestämma \(q\) baklänges.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.678 | Flerval: vilken av fyra ekvationer som saknar reella lösningar | ekvationer | 1 | \(z^2+2z+5=0\) |
| 4.679 | Skriv \(\sqrt{-49}\) med \(i\) | ekvationer | 1 | \(7i\) |
| 4.680 | Flerval: är \(2-i\) en lösning till \(z^2-4z+5=0\)? | ekvationer | 1 | ja |
| 4.681 | \((z-3)^2=-16\) utan pq-formeln | ekvationer | 2 | \(3\pm4i\) |
| 4.682 | \(z^2-2z+17=0\): imaginärdelen hos roten under den reella axeln | talplanet | 2 | \(-4\) |
| 4.683 | Flerval: felet i Jonas lösning av \(z^2+6z+13=0\) | ekvationer | 2 | \(9-13\) räknat som 4 |
| 4.684 | Flerval med figur: vilka två av fem punkter som är rötterna till \(z^2+2z+10=0\) | talplanet | 2 | A och C |
| 4.685 | \(z^2+2z+q=0\) med imaginärdelarna \(\pm5\): bestäm \(q\) | ekvationer | 2 | 26 |

Inga svar krockar med områdets äldre svar. Ingen uppgift kräver räknare. Kontroll: KaTeX gav 0 fel, tre långa facitrader bröts för mobil och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, Integraler och areor (`integraler_areor`, 13 → 21 kort på nivå 1–2)

Området hade mest ”Bestäm arean mellan kurvan och x-axeln” utan figur och parameterproblem på nivå 3. De nya korten tränar att välja integral till ett skuggat område, skillnaden mellan integralens värde och arean, en tillämpning med enhet, en okänd gräns och primitiva funktioner till \(\frac1x\) och \(\sin x\). Sex av åtta har figur.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 3.546 | Flerval med figur: vilken integral som ger det skuggade områdets area | x-axeln | 1 | \(\int_1^4 f(x)\,dx\) |
| 3.547 | Arean under \(y=x^2+1\) från 0 till 3, med figur | x-axeln | 1 | 12 |
| 3.548 | \(\int_1^4 f(x)\,dx=-6\) och grafen under x-axeln: arean | x-axeln | 1 | 6 |
| 3.549 | \(y=6-2x\) från 0 till 5: integralen och arean | x-axeln | 2 | 5 och 13 |
| 3.550 | En rabatt under \(y=0{,}5(6x-x^2)\) i meter | x-axeln | 2 | 18 m² |
| 3.551 | Arean under \(y=3x^2\) från 0 till \(a\) är 125: bestäm \(a\) | parameter | 2 | 5 |
| 3.552 | Arean under \(y=\frac2x\) från 1 till 5 | x-axeln | 2 | \(2\ln5\) |
| 3.553 | Arean under \(y=\sin x+1\) från 0 till \(\pi\), med figur | x-axeln | 2 | \(\pi+2\) |

Inga svar krockar med områdets äldre svar. Ingen uppgift kräver räknare. Kontroll: KaTeX gav 0 fel, tre figurer justerades efter skärmdumpen (kurvor som gick utanför bilden och en etikett som klipptes) och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, Sneda asymptoter (`sneda_asymptoter`, 17 → 25 kort på nivå 1–2)

Området hade mest ”Bestäm den sneda asymptoten” med polynomdivision, och flervalet ”vilken funktion har en sned asymptot” och genomsnittskostnaden fanns redan. De nya korten tränar avläsning när funktionen redan är uppdelad, den lodräta asymptoten, division term för term, division med negativ ledande koefficient, att bestämma resten, en hage med given area och varför gradskillnaden två inte ger någon sned asymptot.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 2.744 | \(f(x)=3x-2+\frac6{x+4}\): båda asymptoterna | polynomdivision | 1 | \(y=3x-2\), \(x=-4\) |
| 2.745 | Den lodräta asymptoten till \(\frac{x^2+3}{x+5}\) | polynomdivision | 1 | \(x=-5\) |
| 2.746 | \(\frac{4x^2-3x+2}{x}\), dela term för term | polynomdivision | 1 | \(y=4x-3\) |
| 2.747 | \(\frac{x^2-5x+9}{x-2}\) med graf | polynomdivision | 2 | \(y=x-3\) |
| 2.748 | \(\frac{3-2x^2}{x+1}\), negativ ledande koefficient | polynomdivision | 2 | \(y=-2x+2\) |
| 2.749 | Bestäm \(c\) i \(2x+1+\frac{c}{x+1}\) | polynomdivision | 2 | 5 |
| 2.750 | Hage med arean 50 m²: omkretsens sneda asymptot, med figur | tolka | 2 | \(y=2x\) |
| 2.751 | Flerval: har \(\frac{x^3+1}{x-1}\) en sned asymptot? | tolka | 2 | nej, en parabel |

Svaret 5 på 2.749 krockar inte med något äldre svar. Ingen uppgift kräver räknare. Kontroll: KaTeX gav 0 fel, tre långa facitrader bröts för mobil och bankvalidatorn har inga anmärkningar på de nya id:na.

## Fy 2, Tidsdilatation (`tidsdilatation`, 34 → 42 kort, 8 nya på nivå 1–2)

Området hade många rymdskepp som mäter sömn eller uppdragstid och myoner i atmosfären. De nya korten har egna sammanhang och tränar egentid, tidsdilatation med och utan given gammafaktor, farten ur två tider, en resa med både jordtid och egentid, sträckan som en partikel hinner och en frekvens (puls) sedd från jorden.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 6.366 | Laserpulser var 4,0 ns från en sond i \(0{,}50c\): tiden enligt jorden | egentid | 1 | 4,6 ns |
| 6.367 | Flerval: äggkokning på 10 min ombord, vad kan jorden mäta? | tolka | 1 | 12 min |
| 6.368 | Myoner i en lagringsring med \(\gamma=29{,}3\) | egentid | 1 | 64 µs |
| 6.369 | En film på 60 min tar 90 min enligt jorden: farten | gammafaktorn | 2 | \(0{,}75c\) |
| 6.370 | Resa till en stjärna 4,2 ljusår bort med \(0{,}90c\): tid på jorden och ombord | tolka | 2 | 4,7 år och 2,0 år |
| 6.371 | Pioner i \(0{,}95c\) med livslängden 26 ns: sträckan i strålröret | egentid | 2 | 24 m |
| 6.372 | Astronautens puls 60 slag/min vid \(0{,}80c\) sedd från jorden | tolka | 2 | 36 slag/min |
| 6.373 | En timme ombord vid \(0{,}10c\): hur många sekunder längre på jorden | gammafaktorn | 2 | 18 s |

Inga naturkonstanter står i texten, och 6.371 godtar både \(c=2{,}998\cdot10^8\) och \(3{,}00\cdot10^8\) m/s. Alla kort har `miniräknare: true` som resten av området (`tools/fy2-tidsdilatation-facit-2026-11-10.test.js`, där antalet höjdes från 34 till 42). Kontroll: KaTeX gav 0 fel (en äldre varning finns kvar), två långa facitrader bröts för mobil och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 5, Riktningsfält och Eulers metod (`riktningsfalt_euler`, 19 → 27 kort på nivå 1–2)

Området hade mest ”Använd Eulers metod med h = … för \(y'=x\pm y\)” och lutningar utan sammanhang. De nya korten har tillämpningar (kaffe, befolkning, tank, fallande föremål), två figurer och tränar lutning, ett och två Eulersteg, antal steg, Eulers fel för en konvex kurva, felsökning och jämviktsläge.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 4.678 | Flerval med riktningsfält: i vilken punkt lutningen är 0 för \(y'=y-2x\) | riktningsfält | 1 | A |
| 4.679 | Kaffe som svalnar, \(T'=-0{,}1(T-20)\), vid 80 °C | riktningsfält | 1 | −6 °C/min |
| 4.680 | Befolkning \(P'=0{,}02P\): ett Eulersteg på ett år | Euler | 1 | 510 |
| 4.681 | Tank \(V'=20-0{,}1V\): två Eulersteg på 2 min | Euler | 2 | 136 liter |
| 4.682 | Antal steg från \(x=1\) till \(x=3\) med \(h=0{,}25\) | Euler | 1 | 8 |
| 4.683 | Flerval med figur: blir Eulers värde för \(y'=y\) för litet eller för stort? | Euler | 2 | för litet |
| 4.684 | Felet i Saras Eulersteg för \(y'=x+y\) | Euler | 2 | 3,8 |
| 4.685 | Fallande föremål, \(v'=10-0{,}2v\): gränsfarten | riktningsfält | 2 | 50 m/s |

Inga svar krockar med områdets äldre svar. Ingen uppgift kräver räknare. Kontroll: KaTeX gav 0 fel, riktningsfältet gjordes mörkare efter skärmdumpen och bankvalidatorn har inga anmärkningar på de nya id:na.

## Fy 2, Induktion (`induktion`, 16 → 24 kort på nivå 1–2)

Området hade många slingor där bara strömriktningen efterfrågas och flera ”flödet ändras med … på … s”. De nya korten tränar flöde genom en cirkulär yta, spänning ur en flödesgraf, en spole som dras ut ur ett fält, en trådlös mobilladdare, att lösa ut tiden, Lenz lag för en fallande magnet, inducerad ström med Ohms lag och en area som ändras i ett konstant fält.

| Id | Sammanhang och vad som söks | Delmoment | Nivå | Svar |
|---|---|---|---:|---|
| 3.623 | Cirkulär ring, \(r=4{,}0\) cm, i 0,050 T: flödet | Faraday | 1 | \(2{,}5\cdot10^{-4}\) Wb |
| 3.624 | Flödesgraf 0 → 9,0 mWb på 0,30 s: spänningen | Faraday | 1 | 30 mV |
| 3.625 | Spole med 20 varv dras ut ur 0,50 T på 0,40 s | Faraday | 2 | 0,25 V |
| 3.626 | Trådlös laddare: 10 varv, 8,0 cm², 0,40 mT på 2,5 µs | Faraday | 2 | 1,3 V |
| 3.627 | 400 varv, \(\Delta\Phi=2{,}5\cdot10^{-4}\) Wb, 4,0 V: tiden | Faraday | 2 | 25 ms |
| 3.628 | Flerval med figur: magnet som faller mot en kopparring | Lenz | 1 | bromsas |
| 3.629 | 50 varv och 2,0 Ω: den inducerade strömmen | Faraday | 2 | 0,10 A |
| 3.630 | Elastisk slinga i 0,80 T, 50 → 20 cm² på 0,25 s | Faraday | 2 | 9,6 mV |

Svaren i mV och ms lagras i den enheten (`svarEnhet`) och enheten står i `kgInstruktion`. Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel (en äldre varning finns kvar), två figurer justerades efter skärmdumpen (etiketter som krockade med fältprickarna) och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, Derivatan av sin och cos (`derivatan_sin_cos`, 16 → 24 kort på nivå 1–2)

Området bestod nästan bara av ”Derivera …”. De nya korten tränar derivatans tecken i en graf, derivatans värde i en punkt, att känna igen en primitiv (flerval), förändringshastighet i två sammanhang (tidvatten och pariserhjul), tangentens ekvation med figur, exakta värden med inre derivata och nollställen till derivatan.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.752 | Flerval med graf: i vilken punkt på \(y=\sin x\) derivatan är negativ | 1 | C |
| 2.753 | \(f(x)=3\cos x\): \(f'(\pi/2)\) | 1 | −3 |
| 2.754 | Flerval: vilken funktion har derivatan \(\cos x-\sin x\) | 1 | \(\sin x+\cos x\) |
| 2.755 | Tidvatten \(h(t)=1{,}2\sin(0{,}5t)\): hur snabbt vattnet stiger vid midnatt | 1 | 0,6 m/h |
| 2.756 | Tangenten till \(y=\sin x\) i \((\pi,0)\), med figur | 2 | \(y=-x+\pi\) |
| 2.757 | \(f(x)=\sin3x+\cos2x\): \(f'(\pi/6)\) exakt | 2 | \(-\sqrt3\) |
| 2.758 | \(f(x)=x+2\cos x\): var \(f'(x)=0\) i \([0,\pi]\) | 2 | \(\pi/6\) och \(5\pi/6\) |
| 2.759 | Pariserhjul \(h(t)=20-18\cos(0{,}2t)\): hur snabbt gondolen stiger vid \(t=5\) s | 2 | 3,03 m/s |

Bara 2.759 kräver räknare (sinus i radianer). Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel, två figurer justerades efter skärmdumpen (kurvan kapad vid \(2\pi\) och en etikett som krockade med tangenten), två långa facitrader bröts för mobil och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 3c, Numerisk derivering (`numerisk_derivering`, 16 → 24 kort på nivå 1–2)

Området hade mest uppgifter av typen ”beräkna en differenskvot ur givna funktionsvärden”. De nya korten tränar symmetrisk differenskvot ur en tabell i två sammanhang (ugn och radiostyrd bil), val av bästa differenskvot (flerval), tangentens lutning avläst i en figur, derivatan med digitalt verktyg i en exponentiell tillväxt och ett avtagande förlopp, jämförelse mellan framåt- och symmetrisk kvot samt tolkning av ett negativt derivatavärde.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.1300 | Ugn: temperaturtabell kring \(t=10\) min, \(T'(10)\) | 1 | 9 °C/min |
| 2.1301 | Flerval: vilken differenskvot som bäst uppskattar \(f'(3)\) | 1 | \(\frac{f(3{,}01)-f(2{,}99)}{0{,}02}\) |
| 2.1302 | Tangenten i figur genom två rutnätspunkter: \(f'(5)\) | 2 | 2,5 |
| 2.1303 | Radiostyrd bil: sträcktabell, farten vid 2,0 s | 2 | 12,01 m/s |
| 2.1304 | Algmatta \(A(t)=3\cdot1{,}2^t\): tillväxthastigheten efter 4 dygn (GeoGebra) | 2 | 1,13 m²/dygn |
| 2.1305 | \(f(x)=x^2\): symmetrisk kvot jämförd med framåtkvoten 6,1 | 2 | 6,0 |
| 2.1306 | Läkemedel \(c(t)=50e^{-0{,}2t}\): \(c'(5)\) (GeoGebra) | 2 | −3,68 mg/l per h |
| 2.1307 | Flerval: vad \(f'(2)=-0{,}75\) betyder | 1 | grafen lutar nedåt |

2.1304 och 2.1306 har `geogebra: true`; 2.1301, 2.1302 och 2.1307 kräver ingen räknare. Svaret 6 i 2.1305 finns också i 2.659, men frågorna är olika (tabellvärden mot jämförelse av kvoter). Kontroll: KaTeX gav 0 fel, tre långa facitrader bröts för mobil, skärmdumparna av figur och tabeller granskades och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, De reella talen och imaginära tal (`imaginara_tal`, 16 → 27 kort på nivå 1–2)

Området bestod nästan bara av ”Beräkna \(i^n\)”. Lektionen tar också upp talmängderna och realdel och imaginärdel, så ett nytt delmoment, ”Talmängder, realdel och imaginärdel”, har fått åtta kort. Dessutom finns tre nya potenser av \(i\) med andra frågeformer: en potens av en produkt, en potens som ska hittas som punkt i talplanet och en negativ exponent.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.686 | Flerval: vilket tal som är irrationellt | 1 | \(\sqrt{20}\) |
| 4.687 | Figur med N ⊂ Z ⊂ Q ⊂ R ⊂ C: minsta talmängd för \(-4\) | 1 | heltalen, Z |
| 4.688 | Skriv \(z\) när Re = −2 och Im = 5 | 1 | \(-2+5i\) |
| 4.689 | \(x^2+36=0\) | 1 | \(\pm6i\) |
| 4.690 | Flerval: vilket tal som är reellt | 1 | \((2i)^2\) |
| 4.691 | \((a-3)+4i\) på den imaginära axeln: \(a\) | 2 | 3 |
| 4.692 | \(2x+6i=8+3yi\): \(x\) och \(y\) | 2 | 4 och 2 |
| 4.693 | Flerval: ”Alla reella tal är också komplexa tal.” | 1 | ja, \(a=a+0i\) |
| 4.694 | \((-3i)^3\) | 2 | \(27i\) |
| 4.695 | Flerval med figur: vilken punkt som är \(i^{15}\) | 2 | punkten D (\(-i\)) |
| 4.696 | \(i^{-1}\) | 2 | \(-i\) |

Ingen uppgift kräver räknare. Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel, två facitrubriker som bara var en formel fick text efter skärmdumpen och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 5, Repetition derivator (`repetition_derivator`, 16 → 26 kort på nivå 1–2)

Området hade mest abstrakta ”Funktionen \(f\) ges av … Bestäm …”. De nya korten har egna sammanhang och olika representationer: formel, figur, graf till derivatan, tabell och flerval. De tränar kedjeregeln, produktregeln och kvotregeln, tangentens ekvation, att läsa en extrempunkt ur grafen till \(f'\), störst vinst och två uppgifter med digitalt verktyg.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 3.371 | Te som svalnar, \(T(t)=20+70e^{-0{,}05t}\): \(T'(10)\) | 1 | −2,12 °C/min |
| 3.372 | Tangentens lutning till \(y=x\ln x\) i \(x=e\) | 1 | 2 |
| 3.373 | Tangenten till \(y=\sqrt x\) i \((4,2)\), med figur | 2 | \(y=\frac x4+1\) |
| 3.374 | Läkemedel \(c(t)=\frac{10t}{t^2+4}\): \(c'(1)\) | 2 | 1,2 mg/l per timme |
| 3.375 | Graf till \(f'\): var \(f\) har en lokal maximipunkt | 2 | \(x=4\) |
| 3.376 | Flerval: derivatan av \(xe^{2x}\) | 1 | \((1+2x)e^{2x}\) |
| 3.377 | Tabell med \(f, f', g, g'\): \(h'(1)\) för \(h=f(g(x))\) | 2 | −8 |
| 3.378 | Sågverk, vinst \(V(x)\): antal ton för störst vinst | 2 | 70 ton |
| 3.379 | Bakteriekulturer \(e^{0{,}5t}=t+3\), med figur (digitalt verktyg) | 2 | 3,85 h |
| 3.380 | Logistisk trädhöjd: \(h'(5)\) (digitalt verktyg) | 1 | 1,66 m/år |

3.378–3.380 har `geogebra: true`; 3.372, 3.373 och 3.375–3.377 kräver ingen räknare. Svaret 2 i 3.372 finns också i 3.339, men frågorna är olika (tangentens lutning mot läget för ett maximum). Kontroll: KaTeX gav 0 fel, två etiketter som krockade med kurvorna flyttades efter skärmdumpen, en bred formelrad kortades och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 4, Eulers formel (`eulers_formel`, 17 → 25 kort på nivå 1–2)

Området hade mest ”Skriv \(e^{i\pi/3}\) på formen \(a+bi\)”. De nya korten tränar att läsa av \(r\) och \(v\) i en figur, division i exponentiell form, vridning som multiplikation med \(e^{iv}\) (robotarm och minutvisare, båda med figur), argument utanför ett varv, enhetscirkeln (flerval), att en summa måste skrivas om till formen \(a+bi\) och minsta exponent som ger \(-1\).

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.697 | Figur: skriv \(z\) som \(re^{iv}\) | 1 | \(r=2,\ v=\frac{3\pi}4\) |
| 4.698 | \(\frac{6e^{i5\pi/6}}{2e^{i\pi/3}}\) på formen \(a+bi\) | 2 | \(3i\) |
| 4.699 | Robotarm 4 dm vrids \(\frac\pi3\), med figur | 2 | \(2+2\sqrt3\,i\) |
| 4.700 | \(e^{i13\pi/6}=e^{iv}\) med \(0\le v<2\pi\) | 1 | \(\frac\pi6\) |
| 4.701 | Flerval: vilket tal som ligger på enhetscirkeln | 1 | \(e^{5i}\) |
| 4.702 | \(e^{i\pi/2}+e^{i\pi}\) | 1 | \(-1+i\) |
| 4.703 | \(z=e^{i\pi/4}\): minsta \(n\) med \(z^n=-1\) | 2 | 4 |
| 4.704 | Minutvisare \(z(t)=10e^{i(\pi/2-\pi t/30)}\) efter 20 min, med figur | 2 | \(5\sqrt3-5i\) |

Ingen uppgift kräver räknare. Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel, klockfiguren gjordes om efter skärmdumpen (siffrorna krockade med axlarna), en etikett i robotfiguren flyttades, en lång facitrad bröts för mobil och bankvalidatorn har inga anmärkningar på de nya id:na.

## Ma 5, Verifiering av en lösning (`verifiering`, 16 → 26 kort på nivå 1–2)

Området hade mest ”Alla funktioner … löser … Bestäm \(a\)”. De nya korten prövar lösningar på flera sätt: en tabell, tre kurvor, en kurva med tangent, flerval och sammanhang med te, fjäder, kaniner och läkemedel. De tränar också att derivatan kan läsas direkt ur ekvationen och att en konstant bestäms ur en punkt.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.686 | Tabell med \(y\) och \(y'\): var \(y'=0{,}5y\) inte stämmer | 1 | \(x=2\) |
| 4.687 | Flerval: vilken ekvation \(y=e^{x^2}\) löser | 2 | \(y'=2xy\) |
| 4.688 | Te \(T=22+68e^{-0{,}04t}\): \(k\) i \(T'=k(T-22)\) och \(T(0)\) | 1 | −0,04 och 90 °C |
| 4.689 | Fjäder \(x=4\cos5t\), \(m=0{,}50\) kg: \(c\) i \(mx''=-cx\), med figur | 2 | 12,5 N/m |
| 4.690 | Tre kurvor genom \((0,1)\): vilken löser \(y'=x+y\), med figur | 2 | Kurva A |
| 4.691 | Kaniner \(N'=0{,}1N(1-N/500)\): \(N'\) när \(N=200\) | 1 | 12 kaniner/år |
| 4.692 | \(y=Cx^3\) genom \((2,4)\), med figur | 1 | 0,5 |
| 4.693 | Dropp \(c=8(1-e^{-0{,}5t})\): \(a\) i \(c'=a-0{,}5c\) | 2 | 4 mg/l per timme |
| 4.694 | Flerval: löser \(y=\sin3x+2\) ekvationen \(y''+9y=18\)? | 2 | Ja, för alla \(x\) |
| 4.695 | Kurva med tangent genom \((2,3)\) och \((4,6)\): vilken ekvation, med figur | 2 | \(y'=0{,}5y\) |

Bara 4.689 kräver räknare. Svaren 2, 12, 0,5 och 4 finns också i områdets äldre uppgifter (4.571, 4.321, 4.586, 4.570), men frågorna är olika. Flerdelssvar med enhet får sedan detta pass `svarEnhet` per fält (klassen `Flera` i `tools/mangd_2026_12_04/hjalp.py`), så att ”90 °C” godkänns i 4.688. Kontroll: KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar på de nya id:na. Efter skärmdumpen bröts två breda facitrader, och i figuren i 4.692 flyttades en etikett och ett skalstreck som krockade med kurvan. Facit och ledtrådar är lästa i renderingen.

**Rättelse 2026-12-05, enhet i flerdelssvar.** Kunskapsgymmet underkänner ett svar med enhet, till exempel ”2 m/s”, när kortet saknar `svarEnhet` (`enhetsJamforelse` returnerar då `false`). Två tidigare kort i passet hade enhet i frågan men inte i fälten: Fy2 6.370 (”år”) och Ma3c 3.1284 (”m/s”). De har fått `svarEnhet` per fält. Gradsvaren i flerdelskorten rättas med formatet `grader` och behövde ingen ändring.

## Ma 4, Olika typer av grafer (`olika_grafer`, 16 → 26 kort på nivå 1–2)

Området hade mest abstrakta ”Funktionen ges av … Bestäm extrempunkterna” på nivå 3. De nya korten har egna sammanhang och representationer: graf, två asymptoter i en figur, punkter på en exponentialkurva, en dämpad svängning och spegling i \(y=x\). De tränar extrempunkter med derivata, vågräta och lodräta asymptoter, nollställen och att känna igen en graf.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.760 | Läkemedel \(c(t)=20te^{-0{,}5t}\): när koncentrationen är högst, med figur | 2 | 2 h |
| 2.761 | Kaniner \(N(t)=\frac{800}{1+7e^{-0{,}4t}}\): startantal och antal på lång sikt | 1 | 100 och 800 |
| 2.762 | Medelkostnad per tröja \(K(x)=80+\frac{4000}x\): antal för 100 kr och gränsvärdet | 1 | 200 tröjor och 80 kr |
| 2.763 | Flerval: graf med asymptoterna \(x=-1\) och \(y=2\), med figur | 2 | \(2+\frac1{x+1}\) |
| 2.764 | \(f(x)=ae^{bx}\) genom \((0,3)\) och \((2,12)\), med figur | 2 | \(a=3,\ b=\ln2\approx0{,}693\) |
| 2.765 | \(\ln(x+3)\): lodrät asymptot och skärning med \(y\)-axeln | 1 | \(x=-3\) och \(\ln3\approx1{,}10\) |
| 2.766 | Nollställen till \(\frac{x^2-4}{x-1}\) | 1 | \(\pm2\) |
| 2.767 | Flerval: kurvorna som begränsar en bilfjädrings svängning, med figur | 2 | \(y=\pm5e^{-0{,}2t}\) |
| 2.768 | Lastbil \(K(v)=\frac v{10}+\frac{250}v\): billigaste farten (digitalt verktyg) | 2 | 50 km/h |
| 2.769 | Spegling av \((2;\,7{,}39)\) från \(e^x\) till \(\ln x\), med figur | 1 | \((7{,}39;\,2)\) |

2.764, 2.765 och 2.768 tillåter räknare; 2.768 har `geogebra: true`. Svaret 2 i 2.760 finns också i 2.636 (antal lösningar), men frågorna är olika. Kontroll: KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar på de nya id:na. Efter skärmdumpen bröts en bred facitrad, läkemedelskurvan kortades så att den inte krockar med axelnamnet, skalsiffran −1 som låg på asymptoten togs bort och två etiketter i speglingsfiguren flyttades. Facit och ledtrådar är lästa i renderingen.

## Ma 4, a sin x + b cos x (`asinx_bcosx`, 16 → 26 kort på nivå 1–2)

Området hade mest ”Bestäm amplituden” och ”Skriv på formen \(R\sin(x+v)\)”. De nya korten använder omskrivningen till något: skillnaden mellan högsta och lägsta läge, var ett maximum ligger, en ekvation, ett exakt värde och fasvinkeln i en graf. De tränar också att gå baklänges med additionsformeln, att pröva en omskrivning genom att sätta in \(x=0^\circ\) och att perioden för \(3\sin2x+4\cos2x\) är \(180^\circ\).

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.770 | Pariserhjul \(h=20+12\sin x-5\cos x\): skillnad mellan högsta och lägsta höjd | 2 | 26 m |
| 2.771 | Vattennivå \(13\sin(x+22{,}6^\circ)\) given: \(x\) där den är högst | 2 | \(67{,}4^\circ\) |
| 2.772 | \(10\sin(x+36{,}87^\circ)\) på formen \(a\sin x+b\cos x\) | 2 | \(a=8,\ b=6\) |
| 2.773 | Flerval: pröva fyra omskrivningar av \(3\sin x+4\cos x\) med \(x=0^\circ\) | 1 | \(5\sin(x+53{,}1^\circ)\) |
| 2.774 | \(\sqrt3\sin x+\cos x=1\) med given omskrivning \(2\sin(x+30^\circ)\) | 2 | \(0^\circ\) och \(120^\circ\) |
| 2.775 | Amplitud och period för \(3\sin2x+4\cos2x\) | 2 | 5 och \(180^\circ\) |
| 2.776 | Gunga \(d=1{,}2+0{,}3\sin x-0{,}4\cos x\): lägsta läget, med figur | 2 | 0,7 m |
| 2.777 | Växthus \(T=22+4\sin(x+25^\circ)\): högsta och lägsta temperatur | 1 | 26 °C och 18 °C |
| 2.778 | Graf till \(2\sin(x+v)\) med maximum i \((60^\circ,2)\): \(v\), med figur | 1 | \(30^\circ\) |
| 2.779 | \(\sin15^\circ+\cos15^\circ\) exakt med \(\sqrt2\sin(x+45^\circ)\) | 2 | \(\frac{\sqrt6}2\) |

2.772 och 2.773 tillåter räknare. Inga svar krockar med områdets äldre svar. Kontroll: KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar på de nya id:na. Efter skärmdumpen bröts sju breda facitrader. Tre av dem klipptes av i bilden utan att den gamla breddkontrollen märkte det, och kontrollen mäter nu om formeln går utanför sin ruta. Dessutom skrevs \(0^\circ<v<90^\circ\) om med `\lt`, eftersom `<v` lästes som en HTML-tagg. Facit och ledtrådar är lästa i renderingen.

## Full kontroll av alla mängduppgifter (2026-12-05)

Användarens fråga: ”gör du alla kontroller med figurer, språk osv i de nya uppgifterna också?” Svar: tidigare inte fullt ut. Rendering, breddkontroll, KaTeX, validatorn och regressionstester kördes för varje område. Språkverktygen (`tools/sprak/konstigt.py`, `kvar.py`), stilguiden, `tools/granska-svg.js` och en vy i det riktiga Kunskapsgymmet kördes inte. Nu har alla 303 mängduppgifter gått igenom dem.

**Språk** (`tools/sprak/mangd_sprak_2026-12-05.py`, 70 ändringar):
- ”Svara i X.” stod i `kgInstruktion` fast kortet har `svarEnhet`. Kunskapsgymmet skriver redan ”Svara i X” vid svarsrutan, så raden dubblerades. Raden togs bort, ”… med två decimaler” blev ”Avrunda till två decimaler.” och 4.688 (Ma5) förlorade ”Ange temperaturen i °C.” Gradsvar utan `svarEnhet` behåller ”Svara i grader.”
- ”En elev” fick namn (Fy2 2.637, 2.640; Ma5 3.365; Ma3c 2.1295, 2.1299). ”Digitalt verktyg” blev GeoGebra (Ma5 3.379, 3.380; Ma3c 2.1304, 2.1306, 2.1307). ”Från vila” blev ”från stillastående” i Fy2 3.615 och 3.619, även i figurernas beskrivning. Metodanvisningen ”Sätt in x = 0° …” togs bort ur frågan i Ma4 2.773.
- Svarsrader med antal skrivs med siffror, så att de stämmer med `rättSvar`: Ma3c 4.613, 4.614, Ma4 1.714, 1.715, 1.719, 1.725, Ma5 2.732.
- `kvar.py` flaggar ”lodrät asymptot” (2.744, 2.745, 2.765), men det är matematikens term och står kvar.

**Figurer** (`granska-svg.js` med Chromium, 107 mängdfigurer med heuristiska fynd, alla bedömda i en bild):
- Ma3c 3.1285 och Ma4 1.718 (facit) byggdes innan graffunktionen ritade y-axeln vid x = 0. y-axeln stod vid vänsterkanten fast intervallet går över noll, och det var fel. Figurerna byggdes om.
- Ma4 4.672: ”fyr” krockade med ”2i” och ligger nu till vänster om punkten. Ma4 3.548: ”y = f(x)” låg på skalsiffran 5. Ma4 4.656: gånglinjen gick genom skalsiffran 20, som togs bort, och gången heter nu ”gång y = 20”. Ma4 1.713: ”x (m)” låg på landningspunkten, och x-axeln går nu till 30.
- Övriga fynd är falsklarm: ljudvågor, rotationspilar och cirkelbanor tolkas som vinkelbågar (Fy2 2.634, 3.610, 1.143), etiketter korsar rutnätslinjer och kurvor går ut till grafens kant. Vinkelbågarna i Ma3c 4.611 och 4.616 sitter rätt.

**Kunskapsgymmet:** 2.768, 2.773, 2.777, 4.688, 3.379 och 6.370 visades i den riktiga appen (index.html med kursens bank). ”Svara i …” står en gång vid rutan, kg-raden visar bara avrundningen och sidan har inga fel.

**Skydd mot återfall:**
- Byggskriptet har en språkspärr (`sprakkoll`). Den stoppar ”En elev”, ”digitalt verktyg”, svarsinstruktioner och ”Sätt in” i uppgiftstexten, och ”från vila” i fysik. Den stoppar också ”Svara i” i `kgInstruktion` när `svarEnhet` finns, och `<bokstav` i formler.
- Modulerna har fått samma rättelser. En ombyggnad av varje modul ger nu exakt bankens uppgifter, vilket är kontrollerat för alla 303.
- Regressionstest: ”Språk och figurer i alla mängduppgifter” i `tools/mangdtraning-omraden-2026-12-04.test.js`.
- Rutinen för varje nytt område omfattar från och med nu också `konstigt.py`, `kvar.py`, `granska-svg.js`, klippkontrollen och vyn i Kunskapsgymmet.

## Ma 4, trigonometriska identiteter (`trig_identiteter`, 2026-12-06)

Området hade 29 uppgifter, nästan bara ”Förenkla …” och ”sin v är givet, bestäm cos v”. De tio nya korten använder trigonometriska ettan på nya sätt: att pröva ett påstående, att läsa en graf, i en stege och en flaggstångs skugga, på enhetscirkeln och när kvadranten är okänd. Dessutom finns konjugatregeln, \(\tan x\cdot\cos x\) och summan av två kvadrater.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 1.726 | Flerval: vilket uttryck är lika med \(\cos^2x\) för alla \(x\) | 1 | \(1-\sin^2x\) |
| 1.727 | Ella påstår \(\sin v=0{,}5\) och \(\cos v=0{,}8\): kan det stämma? | 1 | Nej, \(0{,}89\ne1\) |
| 1.728 | Skärningspunkterna mellan \(y=\sin^2x\) och \(y=\cos^2x\), med graf | 2 | \(y=\frac12\) |
| 1.729 | Stege 2,5 m med \(\cos v=\frac7{25}\): hur högt den når, med figur | 2 | 2,4 m |
| 1.730 | P på enhetscirkeln i andra kvadranten med \(y=0{,}28\): \(\cos v\), med figur | 2 | −0,96 |
| 1.731 | \((1-\cos x)(1+\cos x)\) | 2 | \(\sin^2x\) |
| 1.732 | \(\tan x\cdot\cos x\) | 1 | \(\sin x\) |
| 1.733 | \((\sin x+\cos x)^2+(\sin x-\cos x)^2\) | 2 | 2 |
| 1.734 | Flaggstång 6 m, solhöjd med \(\sin v=0{,}8\): skuggans längd, med figur | 2 | 4,5 m |
| 1.735 | \(\cos x=-0{,}4\), okänd kvadrant: \(\sin^2x\) | 1 | 0,84 |

Området har nu 27 kort på nivå 1–2 (tidigare 17). 1.729 och 1.730 tillåter räknare. Svaren krockar inte med områdets äldre svar.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, `konstigt.py` och språkspärren i byggskriptet har inga anmärkningar.
- `kvar.py` flaggade ”den vågräta marken” i 1.734, som nu heter ”marken”.
- Två breda facitrader bröts efter bredd- och klippkontrollen.
- I renderingen flyttades kurvnamnen i 1.728 bort från kurvorna, och solen i 1.734 lades på solstrålens förlängning.
- `granska-svg.js` hittade att ”y = cos²x” i 1.728 krockade med y-axelns namn, så kurvnamnet flyttades till höger. Vinkelbågarna i 1.729 och 1.730 flaggades också, men det är falsklarm.
- 1.727, 1.729, 1.731 och 1.735 visades i Kunskapsgymmet.
- Facit och ledtrådar är lästa i renderingen.

## Ma 4, polynomekvationer av högre grad (`polynomekv_hogre`, 2026-12-06)

Området hade 42 uppgifter. De flesta var ”Bestäm polynomet med rötterna …” eller ”Lös … när en rot är känd” på nivå 2–4, och bara två kort låg på nivå 1. De tio nya korten har egna sammanhang och representationer: en graf, en låda, ett sparande, flerval och ett påstående att pröva.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.705 | \((x-3)(x^2+9)=0\), nollproduktmetoden | 1 | \(3,\ \pm3i\) |
| 4.706 | \(x^3-x^2+4x-4=0\) när grafen visar den enda reella roten, med figur | 2 | \(1,\ \pm2i\) |
| 4.707 | Lisas låda, \(x^3-2x^2-32=0\): visa \(x=4\) och bestäm de andra lösningarna, med figur | 2 | \(-1\pm i\sqrt7\) |
| 4.708 | Femtegradspolynom med rötterna \(2i\) och \(1-i\): antal reella rötter | 2 | 1 |
| 4.709 | \(z^4+3z^2-4=0\) med \(t=z^2\) | 2 | \(\pm1,\ \pm2i\) |
| 4.710 | Flerval: polynomet med nollställena \(1,\ \pm i\) | 1 | \(x^3-x^2+x-1\) |
| 4.711 | Fjärdegradspolynom: reella och icke-reella rötter ur en graf, med figur | 1 | 2 och 2 |
| 4.712 | Miras sparande, \(10\,000(x^3+x^2+x+1)=42\,000\): räntan med GeoGebra | 2 | 3,3 % |
| 4.713 | \(z^3-2z^2+2z=0\): bryt ut \(z\) | 2 | \(0,\ 1\pm i\) |
| 4.714 | Faktorsatsen: är \(x-2\) en faktor i \(x^3-3x^2+4x-12\)? | 1 | Nej, \(p(2)=-8\) |

Andragradsekvationer med icke-reella rötter löses med pq-formeln. De kan inte lösas grafiskt i facit, eftersom rötterna inte syns i en graf. 4.712 har `geogebra: true`. Svaret 1 i 4.708 finns också i 4.602 (”minst en reell rot”), men 4.708 kräver konjugatparen. Området har nu 28 kort på nivå 1–2 (tidigare 18).

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, `kvar.py` och språkspärren i byggskriptet har inga anmärkningar.
- `konstigt.py` flaggade att svarsraden i 4.708 saknade siffran, och den har nu en.
- Breddkontrollen hittade att formeln i 4.712 var för bred, och den skrivs nu med en gemensam faktor.
- I renderingen togs skalsiffran −5 bort från kurvan i 4.706, och kurvnamnet i 4.711 flyttades.
- `granska-svg.js` gav bara krockar med rutnätet, och kurvnamnen flyttades mellan linjerna.
- I Kunskapsgymmet syntes att ”Skriv en rot i varje fält.” upprepade appens egen rad, så den togs bort.
- Facit och ledtrådar är lästa i renderingen.

## Ma 4, grafer och derivator (`grafer_derivator`, 2026-12-06)

Området hade 40 uppgifter, mest ”Grafen visar \(f'\) – ange intervallen” och ”Bestäm extrempunkterna till …”. Bara tre kort låg på nivå 1. De tio nya korten använder fler representationer (teckentabell, graf till \(f\), graf till \(f'\), plåt) och fler slags frågor: punktens typ, ett lägsta värde i ett sammanhang, \(f'\) och \(f''\) i en punkt, största ökningstakt, största och minsta värde på ett slutet intervall och att jämföra två funktionsvärden.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.780 | Teckentabell för \(f'\): punktens typ i \(x=3\) (flerval) | 1 | Minimipunkt |
| 2.781 | Damm \(h(t)=t^3-12t+20\): när nivån är lägst och hur låg | 2 | 2 dygn, 4 dm |
| 2.782 | Graf till \(f\) med punkterna A–D: var \(f'\lt0\) och \(f''\gt0\) (flerval, figur) | 2 | Punkten C |
| 2.783 | Terrasspunkten hos \(x^3-3x^2+3x+1\) | 2 | \((1,\ 2)\) |
| 2.784 | Spelförsäljning \(N(t)=-t^3+12t^2+20\): när den ökar snabbast | 2 | 4 veckor |
| 2.785 | \(f'(x)=(x+2)^2(x-3)\): var \(f\) har extrempunkter | 2 | \(x=3\) |
| 2.786 | Graf till \(f'\): är \(f(-1)\) eller \(f(2)\) störst? (flerval, figur) | 2 | \(f(-1)\) |
| 2.787 | Öppen låda av en plåt 12 × 12 cm, \(V(x)=x(12-2x)^2\): största volym, med figur | 2 | 128 cm³ |
| 2.788 | Vågrät tangent i \((2,\ 5)\) och \(f''(2)=-4\): punktens typ (flerval) | 1 | Maximipunkt |
| 2.789 | Största och minsta värde av \(x^3-3x^2\) för \(-1\le x\le4\) | 2 | 16 och −4 |

Området har nu 31 kort på nivå 1–2 (tidigare 21). Ingen ekvation kräver pq-formeln, eftersom derivatorna går att faktorisera.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn och språkspärren i byggskriptet har inga anmärkningar.
- `konstigt.py` flaggade 2.783 och 2.788 för en saknad figur. Det är falsklarm: frågan nämner ”Grafen till \(f\)” utan att hänvisa till en figur.
- `kvar.py` flaggade ”vågrät tangent” i 2.788. Det är matematikens term och står kvar.
- Breddkontrollen hittade två breda facitrader, som bröts.
- I renderingen flyttades kurvnamnen i 2.782 och 2.786, och skalsiffran −1 togs bort från kurvan i 2.786.
- 2.780, 2.781, 2.782 och 2.784 visades i Kunskapsgymmet, och enheterna dygn, dm och veckor fungerar där.
- Facit och ledtrådar är lästa i renderingen.

## Ma 4, de Moivres formel (`de_moivre`, 2026-12-07)

Området hade 32 uppgifter, mest ”Beräkna \((1+i)^8\) med de Moivres formel”. Delmomentet ”Potenser i polär form och i talplanet” hade bara sju kort. De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_de_moivre.py`) använder figurer i talplanet, flerval om begrepp och ett sammanhang. De frågar också efter olika saker: polär form, formen \(a+bi\), kvadrant, ett vanligt fel, vad som händer när \(|z|\lt1\) och ett tal som bestäms ur sin kub.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.715 | \(z=3(\cos25^\circ+i\sin25^\circ)\): \(z^2\) i polär form | 1 | \(r=9\), \(v=50^\circ\) |
| 4.716 | \(\left(\sqrt2(\cos\frac\pi8+i\sin\frac\pi8)\right)^4\) på formen \(a+bi\) | 1 | \(4i\) |
| 4.717 | \(i^{50}\) | 2 | \(-1\) |
| 4.718 | Kvadranten för \((\cos50^\circ+i\sin50^\circ)^5\) (flerval) | 1 | Tredje |
| 4.719 | Lisa får \(6(\cos120^\circ+i\sin120^\circ)\) i stället för 8: vad är fel? (flerval) | 1 | Absolutbeloppet multiplicerat med 3 |
| 4.720 | \(z\) avläst i figur (\(r=2\), \(v=\frac\pi6\)): \(z^4\) | 2 | \(-8+8\sqrt3\,i\) |
| 4.721 | Figur med \(z\), \(z^2\) och \(z^3\): var ligger \(z^4\)? | 2 | \(-4\) |
| 4.722 | Ritprogram, punkten multipliceras med \(2(\cos20^\circ+i\sin20^\circ)\) per tryck: läget efter sex tryck (figur) | 2 | \(-32+32\sqrt3\,i\) |
| 4.723 | \(z^3=8(\cos120^\circ+i\sin120^\circ)\) och \(0^\circ\lt\arg z\lt90^\circ\): \(|z|\) och \(\arg z\) | 2 | 2 och \(40^\circ\) |
| 4.724 | \(z=0{,}9(\cos30^\circ+i\sin30^\circ)\): hur ligger \(z, z^2, z^3, \ldots\)? (flerval) | 1 | Spiral in mot origo |

Området har nu 29 kort på nivå 1–2 (tidigare 19). Fem kort hör till vart och ett av de två delmomenten. Bara 4.724 tillåter miniräknare (\(0{,}9^{10}\) i facit); övriga har exakta värden.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren i byggskriptet, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade åtta breda facitrader, som bröts.
- I renderingen krockade etiketten ”start” med skalsiffran 1 i 4.722. Skalsiffran 1 togs bort.
- Alla tio korten visades i Kunskapsgymmet. De två svarsfälten i 4.715 och 4.723 och svarstangentbordet med i fungerar.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 de_moivre: 4.715–4.724 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, formler för dubbla vinkeln (`dubbla_vinkeln`, 2026-12-07)

Området hade 48 uppgifter, mest ”Förenkla …”, ”Visa att …” och ”\(\sin v\) är givet, bestäm \(\cos2v\)”. Hälften låg på nivå 3 eller högre. De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_dubbla_vinkeln.py`) använder figurer, en graf, flerval om begrepp och två sammanhang.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 1.736 | Vilket uttryck är lika med \(\cos2x\)? (flerval) | 1 | \(1-2\sin^2x\) |
| 1.737 | Tim påstår att \(\sin2x=2\sin x\): vilket \(x\) är ett motexempel? (flerval) | 1 | \(x=90^\circ\) |
| 1.738 | Vilket uttryck är lika med \(\sin80^\circ/\sin40^\circ\)? (flerval) | 2 | \(2\cos40^\circ\) |
| 1.739 | Romb med diagonalerna 8 cm och 6 cm, vinkeln \(2v\) vid A: \(\cos2v\) (figur) | 2 | \(\frac{7}{25}\) |
| 1.740 | P = (0,6; 0,8) på enhetscirkeln: koordinaterna för punkten med vinkeln \(2v\) (figur) | 2 | \((-0{,}28;\ 0{,}96)\) |
| 1.741 | Kastlängden \(L(v)=20\sin v\cos v\): bästa utkastvinkel och längsta kast | 2 | \(45^\circ\), 10 m |
| 1.742 | Tält med benen 2 m och toppvinkeln \(2v\): arean när \(v=15^\circ\) (figur) | 2 | 1 m² |
| 1.743 | Tre grafer: vilken är \(y=1-2\sin^2x\)? (flerval, graf) | 2 | Graf C |
| 1.744 | \(\sin x\cos x=0{,}2\): bestäm \(\sin2x\) | 1 | 0,4 |
| 1.745 | Förenkla \((\sin x+\cos x)^2\) | 2 | \(1+\sin2x\) |

Området har nu 28 kort på nivå 1–2 (tidigare 18). Fem kort hör till vart och ett av de två delmomenten. Ingen uppgift tillåter miniräknare. I 1.742 skulle miniräknaren ta bort poängen, och 1.738 har exakta alternativ.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren i byggskriptet, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade tre breda facitrader, som bröts.
- I renderingen hamnade måtten 2 m i tältet inne i triangeln och flyttades ut. Skalsiffran 1 på y-axeln låg nära Q i 1.740 och togs bort.
- SVG-granskningen: i 1.739 korsade måttet 6 cm sidan BC, och i 1.743 låg skalsiffrorna och bokstäverna A–C på kurvorna eller rutnätet. Etiketterna flyttades, och skalsiffrorna står nu under grafen. Kvar är en varning för bågen \(2v\) i 1.740, som går förbi strålen OP. Den är ett falsklarm: bågen ska gå från x-axeln till OQ.
- Alla tio korten visades i Kunskapsgymmet, även de två svarsfälten i 1.740 och 1.741 med enheten m.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 dubbla_vinkeln: 1.736–1.745 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, kort om derivator (`kort_om_derivator`, 2026-12-07)

Området hade 24 uppgifter, nästan bara ”Derivera …” i listor med a–d. De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_kort_om_derivator.py`) har två grafer med tangenter, tre sammanhang med enheter (ugn, bakterier, gunga) och två flerval om begrepp. De repeterar potensregeln, \(e^{kx}\), \(\sin kx\) och \(\cos x\).

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.790 | Graf till \(x^2-4x+5\) med tangent i \(x=3\): tangentens lutning (figur) | 1 | 2 |
| 2.791 | Ugn \(T(t)=20+15t-0{,}5t^2\): hur snabbt temperaturen stiger efter 4 min | 1 | 11 °C/min |
| 2.792 | Vilka funktioner har derivatan \(6x^2\)? (flerval, två rätt) | 1 | \(2x^3\) och \(2x^3+5\) |
| 2.793 | Bakterier \(N(t)=500e^{0{,}2t}\): ökningstakten vid start | 2 | 100 bakterier/h |
| 2.794 | Gunga \(x(t)=0{,}3\sin2t\): hastigheten när \(t=0\) | 2 | 0,6 m/s |
| 2.795 | Tangenten till \(y=\sqrt x\) i \((4,\ 2)\) (figur) | 2 | \(y=0{,}25x+1\) |
| 2.796 | Derivera \(\frac{x^2+3}{x}\) efter att ha delat upp kvoten | 2 | \(1-\frac{3}{x^2}\) |
| 2.797 | Var har \(y=x^3\) lutningen 12? | 2 | \(x=\pm2\) |
| 2.798 | Sara får \(D(3e^{2x})=3e^{2x}\): vad är fel? (flerval) | 1 | Faktorn 2 saknas |
| 2.799 | \(f(x)=4\cos x\): \(f'\left(\frac\pi2\right)\) | 1 | \(-4\) |

Området har nu 30 kort på nivå 1–2 (tidigare 20). Ingen uppgift tillåter miniräknare, eftersom alla värden blir exakta.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren i byggskriptet, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade en bred facitrad, som bröts.
- I renderingen gick parabeln i 2.790 utanför ritytan och tangenten genom skalsiffran 2, och etiketten y = f(x) låg på tangenten. Kurvan och tangenten kortades, skalsiffran 2 togs bort och etiketten flyttades. I 2.795 gick tangenten genom skalsiffran 1 och börjar nu vid y-axeln.
- SVG-granskningen: tre etiketter korsade rutnätets linjer. I 2.795 står nu bara jämna skalsiffror på x-axeln, och etiketterna flyttades. Ingen anmärkning är kvar.
- Alla tio korten visades i Kunskapsgymmet, även enheterna °C/min, bakterier/h och m/s och de två fälten i 2.795 och 2.797.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 kort_om_derivator: 2.790–2.799 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, komplexa tal som vektorer (`komplexa_vektorer`, 2026-12-07)

Området hade 28 uppgifter, och redan 21 kort på nivå 1–2 med figurer: avstånd, mittpunkter, parallellogram, multiplikation med \(i\) och förflyttning av en triangel. De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_komplexa_vektorer.py`) tar upp det som saknades: multiplikation med \(-1\) och \(-i\), skalning, riktning, kvadrat med ett hörn i origo, och förflyttningar i ett sammanhang och i en tabell.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 4.725 | Vad gör multiplikation med \(-1\) i talplanet? (flerval) | 1 | Vridning \(180^\circ\) kring origo |
| 4.726 | \(z=3+i\) vrids \(90^\circ\) medurs (figur) | 2 | \(1-3i\) |
| 4.727 | Lova seglar till ön \(5+2i\) när strömmen flyttar båten \(2-i\) | 1 | \(3+3i\) |
| 4.728 | Vilka tal ligger lika långt från origo som \(3+4i\)? (flerval, två rätt) | 1 | \(5i\) och \(-4+3i\) |
| 4.729 | \(z\) och \(w\) som pilar: bestäm \(z-w\) (figur) | 2 | \(3-2i\) |
| 4.730 | Mitt på sträckan från origo till \(2+4i\) | 1 | \(1+2i\) |
| 4.731 | Kvadrat med hörnen 0, \(z=3+i\) och \(iz\): fjärde hörnet (figur) | 2 | \(2+4i\) |
| 4.732 | Spelpjäs i \(1+i\) med tre drag i en tabell | 1 | \(1+4i\) |
| 4.733 | Realdelen 3 och avståndet 5 till origo | 2 | \(3\pm4i\) |
| 4.734 | Vilket tal pekar åt samma håll som \(2+i\)? (flerval) | 1 | \(4+2i\) |

Området har nu 31 kort på nivå 1–2 (tidigare 21). Sex nya kort hör till delmomentet ”Räkna med komplexa tal som vektorer”, som hade åtta kort.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren i byggskriptet, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade inga breda rader.
- I renderingen krockade etiketten 0 vid origo med axlarna i 4.731 och togs bort. I Kunskapsgymmet bröts den liggande tabellen i 4.732 på mobil, så den står nu med en rad per drag.
- SVG-granskningen: i 4.731 gick sidan till \(iz\) förbi skalsiffran i, så skalsiffrorna i och 2i togs bort. Kvar är bara skaletiketter (”2i”, ”Re”, ”Im”) mot sina egna rutnätslinjer. Det är ett falsklarm: granskaren undantar bara rent numeriska skaletiketter i rutnät. Samma fynd finns i alla äldre figurer i det komplexa talplanet (till exempel 4.613 och 4.720–4.722).
- Alla tio korten visades i Kunskapsgymmet, även flervalet med två rätt i 4.728 och de två svarsfälten i valfri ordning i 4.733.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 komplexa_vektorer: 4.725–4.734 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, additionsformler (`additionsformler`, 2026-12-07)

Området hade 32 uppgifter. 21 av dem låg på nivå 1–2, och de flesta var av typen ”bestäm \(\sin75^\circ\) exakt”, ”utveckla \(\sin(x+30^\circ)\)” eller ”visa identiteten”. De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_additionsformler.py`) tränar formlerna i andra former: att känna igen formeln, att se ett teckenfel, att använda formeln baklänges, att läsa av sinus och cosinus i figurer, en robotarm, en graf, en ekvation och komplementvinklar.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 1.746 | Vilket uttryck är \(\sin(x+y)\)? (flerval) | 1 | \(\sin x\cos y+\cos x\sin y\) |
| 1.747 | \(\sin(u+v)\) ur två rätvinkliga trianglar, 3-4-5 och 8-15-17 (figur) | 2 | \(\frac{77}{85}\) |
| 1.748 | En robotarm som pekar mot \((8,\ 6)\) vrids \(45^\circ\) moturs (figur) | 2 | \((\sqrt2,\ 7\sqrt2)\) |
| 1.749 | \(\cos50^\circ\cos10^\circ-\sin50^\circ\sin10^\circ\), formeln baklänges | 1 | \(\frac12\) |
| 1.750 | \(\cos(a-b)\) ur givna sinus- och cosinusvärden | 1 | \(\frac{63}{65}\) |
| 1.751 | Vilken sinusfunktion visar grafen? (flerval, graf) | 2 | \(\sin(x+60^\circ)\) |
| 1.752 | Förenkla \(\sin(x+45^\circ)+\sin(x-45^\circ)\) | 2 | \(\sqrt2\sin x\) |
| 1.753 | Hugos teckenfel i \(\cos(x+y)\) (flerval) | 1 | Det ska vara minus |
| 1.754 | \(\sin x\cos20^\circ+\cos x\sin20^\circ=1\) | 2 | \(x=70^\circ\) |
| 1.755 | Komplementvinklar i en rätvinklig triangel: \(\cos v\) när \(\sin u=0{,}6\) (figur) | 1 | \(0{,}6\) |

Området har nu 31 kort på nivå 1–2 (tidigare 21) och 7 kort på nivå 1 (tidigare 2). Fem nya kort hör till delmomentet ”Visa och förenkla med additionsformler”, som hade åtta kort.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och språkspärren i byggskriptet, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Bankvalidatorn saknade 0,5 i svarsraden i 1.749. Svarsraden är nu ”\(\frac12=0{,}5\)”.
- Breddkontrollen hittade fyra breda rader (1.747, 1.749, 1.750 och 1.753), som nu är delade på två rader.
- Triangeln i 1.755 ritades om med sidorna 3:4:5, så att \(\sin u=0{,}6\) stämmer i figuren.
- SVG-granskningen: i 1.747 rörde etiketten v vid hypotenusan och flyttades längre ut längs bisektrisen. I 1.748 låg v, 45° och ”efter” på rutnätslinjen x = 2, så den linjen och skalsiffran 2 togs bort och ”efter” flyttades ner. I 1.751 korsade skalsiffrorna 90°–360° sina rutnätslinjer, eftersom x-axeln ligger mitt i grafen. De står nu under grafen. Kvar är bara falsklarm: i 1.748 parar granskaren 45°-bågen med x-axeln, fast bågen sitter mellan armens två lägen. I 1.747 och 1.755 finns INFO om små vinkelbågar.
- Alla tio korten visades i Kunskapsgymmet, även de två svarsfälten x och y i 1.748.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 additionsformler: 1.746–1.755 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, problemlösning med derivata (`derivata_problemlosning`, 2026-12-07)

Området hade 57 uppgifter men bara 20 på nivå 1–2. Många av dem var rektanglar med given omkrets, lådor av kartong eller modeller av typen \(te^{-kt}\). De tio nya korten (byggda i `tools/mangd_2026_12_04/ma4_derivata_problemlosning.py`, id 2.800–2.809 eftersom området har id-prefixet 2) använder andra funktioner (\(\ln x\), \(e^x\), \(\sin v\), \(1/v\)) och andra representationer (graf, tabell, flerval och figur).

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.800 | Tangenten till \(x^3/4\) i \((2,\ 2)\) (graf) | 2 | \(y=3x-4\) |
| 2.801 | Lisa lämnar en skateramp \(y=0{,}25x^2\) vid kanten: vinkeln mot marken (figur) | 2 | \(63{,}4^\circ\) |
| 2.802 | Vilken av tre linjer är tangent till \(\ln x\) i \((1,\ 0)\)? (flerval, graf) | 1 | Linje B, lutningen 1 |
| 2.803 | Punkten där \(e^x\) har lutningen 3 | 2 | \((\ln3,\ 3)\) |
| 2.804 | Melkers armband: största vinst ur en tabell med \(V'(x)\) | 1 | 30 armband |
| 2.805 | Pris på cykeluthyrning, \(I(p)=p(120-2p)\) | 2 | 30 kr |
| 2.806 | Lastbilens kostnad per mil, \(K(v)=0{,}5v+2450/v\) | 2 | 70 km/h |
| 2.807 | Ronjas gödsling, \(V(x)=300\ln x-6x\) | 2 | 50 kg |
| 2.808 | Altan i det räta hörnet av en triangelformad tomt (figur) | 2 | 12 m² |
| 2.809 | Solsegel med två kanter 5 m och 8 m, \(A=20\sin v\) (figur) | 1 | \(90^\circ\) och 20 m² |

Området har nu 30 kort på nivå 1–2 (tidigare 20) och 8 kort på nivå 1 (tidigare 5). Fyra nya kort hör till ”Tangentproblem i tillämpningar”, fyra till ”Tillämpad optimering med derivata” och två till ”Geometrisk optimering med derivata”.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren i byggskriptet och `konstigt.py` har inga anmärkningar om de nya korten.
- `kvar.py` invände mot ”mot det vågräta” i 2.801, som nu säger ”mot marken”.
- Breddkontrollen hittade fyra breda rader i facit till 2.804, 2.806 och 2.807. I Kunskapsgymmet klipptes formeln i 2.807 på mobil. Definitionsmängderna i 2.806, 2.807 och 2.809 står nu efter formeln.
- SVG-granskningen: i 2.800 korsade tangenten skalsiffran 1, som togs bort. I 2.801 låg ”kanten” och ”x (m)” på rutnätslinjer, så ”kanten” står nu under punkten och skalsteget 5 är borttaget. I 2.802 låg A, B, C och ”y = ln x” på rutnätslinjerna y = 2, y = 1 och x = 4, så de linjerna togs bort och etiketten flyttades. Kvar är bara en INFO om den lilla vinkelbågen i 2.809.
- Alla tio korten visades i Kunskapsgymmet: flervalet i 2.802, tabellen i 2.804, enheterna kr, km/h, kg och m² samt de två svarsfälten i 2.803 och 2.809.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 derivata_problemlosning: 2.800–2.809 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, trigonometriska ekvationer med formler, andra omgången (`trig_ekv_formler`, 2026-12-07)

Efter första omgången (1.718–1.725) hade området fortfarande bara 13 kort på nivå 1–2, det minsta i Ma4. De flesta uppgifterna var ”Lös ekvationen …” på nivå 3–4, och flera var nästan lika (\(\sin2x=\cos x\) fanns tre gånger). Andra omgången är byggd i `tools/mangd_2026_12_04/ma4_trig_ekv_formler_2.py`. Byggskriptet stoppar nu bara en modul vars egna uppgifter redan finns i banken, så ett område kan få flera omgångar med samma markering.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 1.756 | Alva har fått \(t=\cos x=\frac12\) eller \(-1\): alla \(x\) | 1 | 60°, 180°, 300° |
| 1.757 | \(\sin x=-0{,}5\) på enhetscirkeln: punkterna P och Q (figur) | 1 | 210°, 330° |
| 1.758 | \(\tan^2x=3\) | 2 | 60°, 120°, 240°, 300° |
| 1.759 | Vilka ekvationer blir andragradsekvationer i \(\sin x\)? (flerval, två rätt) | 1 | \(2\sin^2x+\sin x=1\), \(\cos^2x+\sin x=1\) |
| 1.760 | Vilka vinklar i en tabell löser \(2\sin^2x-\sin x=1\)? | 2 | 90°, 210°, 330° |
| 1.761 | Linnea delar med \(\sin x\): vilken lösning tappar hon? | 2 | 180° |
| 1.762 | Rätvinklig triangel med hypotenusan 10 cm och arean 12,5 cm², \(A=25\sin2x\) (figur) | 2 | 15°, 75° |
| 1.763 | \(\cos2x=0{,}5\) med graf | 2 | 30°, 150°, 210°, 330° |
| 1.764 | Är \(x=30^\circ\) en lösning till \(\cos2x+\sin x=1\)? (flerval) | 1 | Ja |
| 1.765 | \(\cos^2x-\sin^2x=0\) som \(\cos2x=0\) | 2 | 45°, 135°, 225°, 315° |

Området har nu 23 kort på nivå 1–2 (tidigare 13) och 8 på nivå 1. Hälften av korten hör till varje delmoment. Ingen uppgift kräver räknare.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade inga breda rader. Två facitrader i 1.759 bröts klumpigt och är omskrivna.
- I 1.757 krockade etiketten ”y = −0,5” med cirkeln. Linjen är nu längre och etiketten står utanför cirkeln. I 1.763 står linjens etikett där kurvan ligger under linjen.
- SVG-granskningen: etiketten ”y = 0,5” i 1.763 låg på rutnätslinjen vid 90° och står nu vid 115°. Kvar är bara en INFO om den lilla vinkelbågen i 1.762.
- Alla tio korten visades i Kunskapsgymmet, även flervalet med två rätt i 1.759 och svarsfälten i valfri ordning.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 trig_ekv_formler, andra omgången: 1.756–1.765 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, samband mellan förändringshastigheter, andra omgången (`forandringshastigheter`, 2026-12-07)

Efter första omgången (3.538–3.545) hade området 13 kort på nivå 1–2. Resten var mest ballonger, cirklar, kuber och cylindrar på nivå 3. Den andra omgången är byggd i `tools/mangd_2026_12_04/ma4_forandringshastigheter_2.py`. Den har nya sammanhang och använder andra deriveringsregler: rot, \(e^{kx}\), cosinus, potens och produktregeln.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 3.554 | Emir kör i 90 km/h och bilen drar 0,06 l/km | 1 | 5,4 l/h |
| 3.555 | Eva dyker 0,4 m/s, och trycket på olika djup står i en tabell | 1 | 4 kPa/s |
| 3.556 | Lovas rullgardin, 1,2 m bred, dras ner 0,15 m/s (figur) | 1 | 0,18 m²/s |
| 3.557 | Sand i en hink, och massan som funktion av volymen står i en graf | 1 | 0,48 kg/s |
| 3.558 | Hur \(\frac{dV}{dh}\) och \(\frac{dh}{dt}\) ger \(\frac{dV}{dt}\) (flerval) | 1 | produkten |
| 3.559 | Perioden \(T=2\sqrt L\) när kranens lina förlängs | 2 | 0,3 s/min |
| 3.560 | Lufttrycket \(101e^{-0{,}00012h}\) utanför ett stigande flygplan | 2 | 0,068 kPa/s |
| 3.561 | Hamids fönster på skärmen, där bredden ökar och höjden minskar (produktregeln) | 2 | 0,9 cm²/s |
| 3.562 | Gondol i ett pariserhjul, \(h=20-18\cos v\) (figur) | 2 | 0,9 m/s |
| 3.563 | Idas rörelseenergi \(E=40v^2\) | 2 | 240 W |

Området har nu 23 kort på nivå 1–2 (tidigare 13) och 12 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren, `konstigt.py` och `kvar.py` har inga anmärkningar.
- Breddkontrollen hittade inga breda rader.
- I 3.562 krockade ”18 m” med vinkeln v och står nu på andra sidan radien. I Kunskapsgymmet blev bråken i flervalet 3.558 för små, så alternativen använder nu `\dfrac`.
- SVG-granskningen: i 3.557 låg axelnamnen och punkternas etiketter på rutnätslinjer. x-axeln är nu längre, ”m (kg)” står till vänster om y-axeln, och punkternas etiketter står utanför rutnätet. Efter det finns inga fynd i de tio figurerna.
- Alla tio korten visades i Kunskapsgymmet med enheterna l/h, kPa/s, m²/s, kg/s, s/min, cm²/s, m/s och W.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 forandringshastigheter, andra omgången: 3.554–3.563 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, derivering med kvotregeln (`kvotregeln`, 2026-12-07)

Området hade 18 kort på nivå 1–2. Nästan alla var ”Derivera …” med liknande kvoter, till exempel \(\frac{x}{x+1}\) flera gånger. Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_kvotregeln.py`. Uppgifterna har id-prefix 2 som resten av området men ligger i kapitel 3. De ger kvotregeln i tabell-, graf- och tillämpningsform.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.810 | Kvotregeln ur en tabell med \(u(2)\), \(u'(2)\), \(v(2)\) och \(v'(2)\) | 1 | \(\frac23\) |
| 2.811 | Sara skriver plus i kvotregelns täljare (flerval) | 1 | minus i täljaren |
| 2.812 | Lutningen i origo för \(\frac{4x}{x^2+1}\) (graf) | 1 | 4 |
| 2.813 | Belysningen \(E=\frac{200}{x^2+4}\) under en lampa | 1 | \(-12{,}5\) |
| 2.814 | Läkemedel i blodet, \(C=\frac{20t}{t^2+4}\) | 2 | 2,4 |
| 2.815 | Bildavståndet för en lins, \(b=\frac{10a}{a-10}\) (figur) | 2 | \(-1\) |
| 2.816 | Effekten \(P=\frac{144R}{(R+2)^2}\) i en lampa, \(P'(R)=0\) | 2 | 2 Ω |
| 2.817 | Tangenten till \(\frac{x+3}{x-1}\) i \((3,\ 3)\) (graf) | 2 | \(y=-x+6\) |
| 2.818 | Fiskbeståndet \(N=\frac{600t}{t+2}\) (graf) | 2 | 75 fiskar/år |
| 2.819 | Är \(\frac{x}{x+3}\) växande för \(x>-3\)? (flerval) | 2 | ja, \(f'(x)>0\) |

Området har nu 28 kort på nivå 1–2 (tidigare 18) och 9 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren och `kvar.py` har inga anmärkningar.
- `konstigt.py` tolkade ”bilden” i 2.815 som en hänvisning till en figur som saknas. Uppgiften har därför fått en figur med ljus, lins, bild och avstånden \(a\) och \(b\).
- Breddkontrollen hittade två breda rader i facit, i 2.813 och 2.816. De är nu delade på två rader.
- I figuren till 2.817 låg etiketten −2 på den vänstra grenen, och tangenten gick genom etiketten 7. Etiketten −2 är borttagen och tangenten är kortare. I 2.819 bröts \(x>-3\) mitt i olikheten, så den står nu i en grupp.
- SVG-granskningen: i 2.812 låg ”y = f(x)” på rutnätslinjerna och i 2.818 låg ”N = 600” och ”t (år)” på linjen t = 20. Etiketterna är flyttade och t-axeln är längre. Efter det finns inga fynd i de fyra figurerna.
- Alla tio korten visades i Kunskapsgymmet med enheterna Ω och fiskar/år.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 kvotregeln: 2.810–2.819 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, tangenskurvan (`tan_kurvan`, 2026-12-07)

Området hade 21 kort på nivå 1–2. De flesta var ”Bestäm perioden för …” i grader eller avläsningar i samma graf av \(y=\tan x\). Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_tan_kurvan.py`. Den använder tabell, enhetscirkel, radianer, flera varv och tillämpningar.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.820 | \(\tan220^\circ\) ur en tabell med perioden \(180^\circ\) | 1 | 0,839 |
| 2.821 | Varför \(\tan90^\circ\) inte är definierat (flerval) | 1 | \(\cos90^\circ=0\) |
| 2.822 | Solens vinkel ur en flaggstångs skugga (figur) | 1 | \(36{,}9^\circ\) |
| 2.823 | Tangens som höjden där strålen träffar linjen \(x=1\) vid enhetscirkeln (figur) | 2 | 0,70 |
| 2.824 | Asymptoterna till \(\tan x\) för \(0\le x\le2\pi\) | 1 | \(\frac\pi2\), \(\frac{3\pi}2\) |
| 2.825 | Alla lösningar till \(\tan x=3\) på två varv (graf) | 2 | \(71{,}6^\circ+n\cdot180^\circ\), fyra lösningar |
| 2.826 | En fyrs ljusfläck \(s=200\tan v\) när \(v\) närmar sig \(90^\circ\) (graf, flerval) | 2 | utan gräns |
| 2.827 | Nollstället till \(\tan x+2\) (graf) | 2 | \(-63{,}4^\circ\) |
| 2.828 | Perioden för \(\tan2x\) i radianer | 1 | \(\frac\pi2\) |
| 2.829 | Vilken formel har en tangenskurva med asymptoter vid \(\pm180^\circ\) (graf, flerval) | 2 | \(\tan\frac x2\) |

Området har nu 31 kort på nivå 1–2 (tidigare 21) och 13 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren, `kvar.py` och breddkontrollen har inga anmärkningar.
- `konstigt.py` läste ”Grafen till …” utan figur i 2.821 och 2.824 som en hänvisning till en figur som saknas. Frågorna säger nu ”Funktionen …” och ”Var har \(y=\tan x\) asymptoter …”.
- I skuggfiguren 2.822 låg solen först bredvid strålen och står nu på dess förlängning. I 2.827 gick kurvan utanför grafen och över etiketterna. Kurvorna klipps nu vid grafens kant, och etiketten 2 på y-axeln, som låg på kurvan, är borttagen. I 2.826 låg etiketten ”v = 90°” på kurvan.
- Olikheterna i 2.825 och 2.827 bröts mitt i och står nu i en grupp. I 2.828 stod ”ett helt varv för tangens”, och det står nu ”en hel period”.
- Toleranserna godtar korrekt avrundade svar: 0,839 ± 0,0005 (tabellvärdet), 0,70 ± 0,005 och grader ± 0,05.
- SVG-granskningen: i 2.825 och 2.829 låg axelnamnet x på kurvans slut, och i 2.829 låg etiketten ”(90°, 1)” över asymptoten och ett axelstreck. Kurvorna slutar nu på x-axeln, och punkten i 2.829 avläses med rutnätslinjen y = 1 (koordinaterna står i texten). Kvar finns bara informationen ANGLE_ARC_REVIEW om vinkelbågen v i 2.823. Bågen sitter mellan x-axeln och strålen, så noteringen är falsk.
- Alla tio korten visades i Kunskapsgymmet. 2.824 och 2.828 har `kgInstruktion` om π.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 tan_kurvan: 2.820–2.829 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, sinusformade kurvor (`sinusformad_kurva`, 2026-12-07)

Området hade 21 kort på nivå 1–2. Många var graf- och modelluppgifter med pariserhjul, hamnar och temperatur. Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_sinusformad_kurva.py`. Den har andra sammanhang: en boj, en cykelpedal, andning och växelspänning. Den använder också tabell och flerval.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.830 | Perioden ur en tabell med värden var \(45^\circ\) | 1 | \(180^\circ\) |
| 2.831 | Vilken funktion har amplituden 3 och medellinjen \(y=-1\) (flerval) | 1 | \(3\sin x-1\) |
| 2.832 | En boj på vågor, \(h=0{,}4\sin90t\): första gången högst upp (figur) | 1 | 1 s |
| 2.833 | En cykelpedal, \(h=32+17\sin v\): lägsta höjden (figur) | 1 | 15 cm |
| 2.834 | Perioden för \(5\sin\frac x2\) | 1 | \(720^\circ\) |
| 2.835 | Andetag per minut, \(V=2{,}5+0{,}4\sin72t\) (graf) | 2 | 12 |
| 2.836 | Växelspänningen \(325\sin18\,000t\): svängningar per sekund | 2 | 50 |
| 2.837 | Den första maximipunkten till \(2\sin3x+1\) | 2 | \(30^\circ\) |
| 2.838 | Antalet maximipunkter för \(4\sin4x\) på ett varv | 2 | 4 |
| 2.839 | Elin tror att största värdet är amplituden (flerval) | 2 | 5 |

Området har nu 31 kort på nivå 1–2 (tidigare 21) och 14 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar.
- I bojfiguren 2.832 ritades en kant runt vattnets högra sida, och ”medelnivå” låg på vågen. Ytan ritas nu utan kant, etiketten står till vänster ovanför linjen och höjden h har en hjälplinje från bojen.
- I Kunskapsgymmet bröts uttrycket för \(y\) i 2.838 mitt i, så det står nu i en grupp. Svaret var först 3 (\(4\sin3x\)), samma som 2.694. Det stoppades av testet i `tools/ma4-kurvor-2026-10-24.test.js` som kräver olika facit i området, så uppgiften gäller nu \(4\sin4x\) med 4 maximipunkter.
- SVG-granskningen hittar inget i de tre figurerna.
- Alla tio korten visades i Kunskapsgymmet med enheterna s och cm.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 sinusformad_kurva: 2.830–2.839 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, förskjutna kurvor (`forskjutna_kurvor`, 2026-12-07)

Området hade 21 kort på nivå 1–2. Många var avläsningar av hur långt en sinuskurva har flyttats. Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_forskjutna_kurvor.py`. Den kombinerar förskjutning i sidled och höjdled och flyttar minimi- och maximipunkter. Den har också en okänd funktion \(f(x+40^\circ)\), två sammanhang (dagslängd och elförbrukning) och skärningen mellan två förskjutna vågor. Svaren skiljer sig från de tidigare korten i området, som `tools/ma4-kurvor-2026-10-24.test.js` kräver.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 2.840 | \(\cos x\) flyttad \(60^\circ\) åt höger och 2 uppåt (flerval) | 1 | \(\cos(x-60^\circ)+2\) |
| 2.841 | Fasförskjutningen ur ett markerat nollställe (graf) | 1 | \(75^\circ\) |
| 2.842 | Minimipunkten för \(\sin(x+50^\circ)\) | 1 | \(220^\circ\) |
| 2.843 | En okänd funktion med maximum vid \(75^\circ\), \(g(x)=f(x+40^\circ)\) | 1 | \(35^\circ\) |
| 2.844 | Största värdet för \(\sin x-4\) | 1 | \(-3\) |
| 2.845 | Den längsta dagen i Umeå, \(L=12+7{,}5\sin(0{,}986(t-80))\) | 2 | dag 171 |
| 2.846 | Maximipunkten till \(3\cos(x-20^\circ)-1\) | 2 | \((20^\circ,\ 2)\) |
| 2.847 | Vilka kurvor har maximum vid \(60^\circ\) (flerval, två rätt) | 2 | \(\sin(x+30^\circ)\), \(\cos(x-60^\circ)\) |
| 2.848 | Elförbrukningen \(P=500+150\sin(15(t-8))\) (graf) | 2 | 14 h |
| 2.849 | Där \(\sin x\) och \(\sin(x-90^\circ)\) skär varandra (graf) | 2 | \(135^\circ\), \(315^\circ\) |

Området har nu 31 kort på nivå 1–2 (tidigare 21) och 16 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren och `kvar.py` har inga anmärkningar.
- `konstigt.py` läste ”Grafen till …” utan figur i 2.840, 2.842 och 2.844 som en hänvisning till en figur som saknas. Där står nu ”Kurvan …”.
- Breddkontrollen hittade en bred kontrollrad i 2.847, som nu står på två rader. I Kunskapsgymmet klipptes formeln i 2.845 vid ”timmar”, så enheten står nu i texten. Uttryck som bröts mitt i (2.842, 2.843, 2.846, 2.847 och 2.849) står i grupper.
- I 2.841 låg etiketten 75° på den streckade kurvan och står nu under x-axeln. Huvudfacit i 2.849 har fått formeln för förskjutning i sidled som rubrik.
- SVG-granskningen: i 2.848 korsade axelnamnet ”t (h)” kurvans slut. t-axeln är nu längre än kurvan, och efter det finns inga fynd i de tre figurerna.
- Alla tio korten visades i Kunskapsgymmet.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 forskjutna_kurvor: 2.840–2.849 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, trigonometrisk problemlösning, andra omgången (`trig_problemlosning_1`, 2026-12-07)

Efter första omgången hade området 18 kort på nivå 1–2. Den andra omgången är byggd i `tools/mangd_2026_12_04/ma4_trig_problemlosning_2.py`. Den blandar antal lösningar (tre varv, ett halvt varv, tangens och en parameter) med tillämpningar av areasatsen, dubbla vinkeln, cosinussatsen och sambandet mellan tangens, sinus och cosinus. Inget svar upprepar ett svar som redan finns i området.

| Id | Sammanhang och vad som söks | Nivå | Svar |
|---|---|---:|---|
| 1.766 | Antal lösningar till \(\sin x=0{,}5\) på tre varv (graf) | 1 | 6 |
| 1.767 | Varför \(\sin x=1{,}2\) saknar lösning (flerval) | 1 | \(\sin x\le1\) |
| 1.768 | Antal lösningar till \(\tan x=a\) på ett varv (flerval) | 2 | två för alla \(a\) |
| 1.769 | För vilka \(k\) har \(4\cos x+k=0\) lösningar | 2 | \(-4\) och 4 |
| 1.770 | Exakt en lösning till \(\sin x=a\) för \(0^\circ\le x<180^\circ\) (graf) | 2 | \(a=0\), \(a=1\) |
| 1.771 | Arean av ett trädgårdsland med areasatsen (figur) | 1 | 10 m² |
| 1.772 | \(\cos2v\) i en 3-4-5-triangel (figur) | 1 | 0,28 |
| 1.773 | En solpanel, \(300\cos v=150\) | 1 | \(60^\circ\) |
| 1.774 | Vinkeln mellan klockans visare med cosinussatsen (figur) | 2 | \(120^\circ\) |
| 1.775 | \(\sin v\) och \(\cos v\) ur lutningen \(\tan v=0{,}75\) | 2 | 0,6 och 0,8 |

Området har nu 28 kort på nivå 1–2 (tidigare 18) och 9 kort på nivå 1.

Kontroller, med den utökade rutinen:
- KaTeX gav 0 fel, och bankvalidatorn, språkspärren, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar.
- Klockfiguren i 1.774 visade först fel klockslag: timvisaren pekade på 12 och minutvisaren på 4. Nu visar den klockan 4 med rätt längdförhållande, och vinkelns etikett ligger innanför den streckade sträckan \(d\).
- I Kunskapsgymmet bröts olikheter och ”5 cm” mitt i (1.766, 1.773 och 1.774). Instruktionen ”Skriv ett värde i varje fält.” i 1.770 är borttagen, eftersom Kunskapsgymmet redan visar en egen instruktion för mängdsvar.
- SVG-granskningen hittade först ett tolkningsfel i 1.770: tecknet `<` stod i bildtexten (aria-label). Bildtexten är omskriven. Den sista körningen gav bara två INFO-noteringar (`ANGLE_ARC_REVIEW`) i 1.771 och 1.772, där vinkelbenen är triangelns sidor.
- Alla tio korten visades i Kunskapsgymmet, 1.771 med enheten m².
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 trig_problemlosning_1, andra omgången: 1.766–1.775 räknas om” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, area mellan kurvor, nivå 3 (`areor_mellan_kurvor`, 2026-12-07)

Användaren bad om fler nivå 3-kort i området. De befintliga nivå 3-korten var nästan alla av samma slag: ”Bestäm arean mellan \(y=x^2\) och \(y=4-x^2\)” och liknande par av parabler och linjer. Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_areor_mellan_kurvor_3.py` och ger tio kort på nivå 3 (C). Varje kort har figur, eget sammanhang eller en egen svårighet, och inget svar upprepar ett svar som redan finns i området.

| Id | Sammanhang och vad som är svårt | Svar | Räknare |
|---|---|---|---|
| 4.735 | \(y=\sqrt x\), \(y=2-x\) och x-axeln: den övre gränsen byter, så arean delas i två integraler | \(\frac76\) | nej |
| 4.736 | En cyklists största försprång före en buss som startar: farterna är lika när försprånget är störst | 24 m | ja |
| 4.737 | Parabeln \(y=x^2+1\), tangenten i \(x=1\) och y-axeln: tangenten tas fram först | \(\frac13\) | nej |
| 4.738 | \(e^x\), \(e^{-x}\) och \(x=1\) | \(e+\frac1e-2\) | ja |
| 4.739 | \(y=\frac4x\) och \(y=5-x\): skärningar med pq-formeln, logaritm i svaret | \(\frac{15}{2}-8\ln2\) | ja |
| 4.740 | Solcellernas överskott (kWh): när effekten är större än förbrukningen, sedan arean mellan graferna | 7,2 kWh | ja |
| 4.741 | Vattnet i ett 50 m långt dike: tvärsnittsarean gånger längden | 300 m³ | ja |
| 4.742 | Bestäm \(a\) när området mellan \(y=x^2\) och \(y=a\) har arean 36 | \(a=9\) | nej |
| 4.743 | \(\sin x\) och linjen \(y=\frac{2x}{\pi}\): pröva skärningen \(x=\frac\pi2\) | \(1-\frac\pi4\) | ja |
| 4.744 | Elsa får integralen 0 och säger att arean är 0: förklara felet och bestäm arean | \(\frac{64}{3}\) | nej |

Exakta svar godtas i Kunskapsgymmet. Toleransen är satt så att svar avrundade till två decimaler också godtas, till exempel 1,17, 1,09, 1,95, 0,21 och 21,3. Toleransen i 4.744 höjdes till 0,05 efter kontrollen, så att 21,3 godtas.

Kontroller:
- KaTeX gav 0 fel, och bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten. Långa facitrader är radbrutna för mobil.
- Etiketterna i figurerna är flyttade från kurvor och axlar i 4.735, 4.738, 4.739, 4.740, 4.741 och 4.744. Skalsiffran 1 togs bort där den hamnade på en skärningspunkt (4.737, 4.738).
- SVG-granskningen hittade först etiketter på stödlinjer och kurvor (4.735, 4.737, 4.738, 4.740, 4.743, 4.744) och en linje utanför figuren i 4.735. De är flyttade eller kortade, och den sista körningen har inga anmärkningar på korten.
- `facit-enhet-2026-11-06.test.js` läste `\dfrac1e-2` i svarsraden för 4.738 som e-notation. Svarsraden skriver nu `\dfrac{1}{e}`.
- Alla tio korten visades i Kunskapsgymmet, med enheterna m, kWh och m³ i 4.736, 4.740 och 4.741.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 areor_mellan_kurvor, nivå 3: 4.735–4.744 räknas om med numerisk integration” i `tools/mangdtraning-omraden-2026-12-04.test.js`.

## Ma 4, grafiska metoder, andra omgången (`grafiska_metoder`, 2026-12-07)

Området hade 21 kort på nivå 1–2. Den nya omgången är byggd i `tools/mangd_2026_12_04/ma4_grafiska_metoder_2.py` och ger tio kort, alla med figur. De tränar att läsa integraler som areor i olika sorters grafer och upprepar inget som redan finns i området.

| Id | Sammanhang och grafisk metod | Nivå | Svar |
|---|---|---:|---|
| 4.745 | En elbil laddas, trappstegsgraf med tre rektanglar | 1 | 8,2 kWh |
| 4.746 | \(\int_0^3(x-3)\,dx\): en triangel under x-axeln ger en negativ integral | 1 | −4,5 |
| 4.747 | En rät linje och en kvartscirkel | 2 | \(4+\pi\) |
| 4.748 | \(\int_0^3(0{,}5x+1)\,dx\) som en parallelltrapets | 1 | 5,25 |
| 4.749 | Farten ur en accelerationsgraf, med startfart | 2 | 16 m/s |
| 4.750 | Räkna rutor under \(y=0{,}25x^2+1\) (kontroll med integral) | 1 | ≈ 9–10 |
| 4.751 | Graf som är symmetrisk kring y-axeln | 2 | 8,4 |
| 4.752 | Vilken integral är störst? (flerval, areor med tecken) | 2 | \(\int_0^3\) |
| 4.753 | Vattennivån i en damm, area med tecken | 2 | 3,5 cm |
| 4.754 | Ett tåg som bromsar in (km/h och h) | 1 | 195 km |

Området har nu 31 kort på nivå 1–2 (tidigare 21).

Kontroller:
- KaTeX gav 0 fel, och bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Etiketterna ligger inte på linjer. Där en graf korsar x-axeln står skalvärdet på den sida där grafen inte går (4.746, 4.752, 4.753).
- Allmänna rubriker (”Lägg ihop”, ”Uppskattning”) är utbytta mot rubriker för just uppgiften.
- Språkkontrollen i området flaggade också äldre kort. I 3.177 är ”vågrät” borttaget, eftersom ”linjen \(y=a\)” räcker, och bildtexten är ändrad på samma sätt. Flaggorna ”figur saknas” för 3.04, 3.11, 3.463, 3.464 och 3.522 är falsklarm, eftersom ”grafen” där betyder funktionens graf. De korten är oförändrade.
- SVG-granskningen hittade först etiketter på stödlinjer (4.745, 4.746, 4.748–4.751). Stödlinjer som inte behövs är borttagna, skalvärdena står med små streck och etiketterna är flyttade. Den sista körningen har inga anmärkningar på korten. Figuren i 3.177 har kvar tre äldre anmärkningar (”0” och ”y = x²” på linjer, en ram nära kanten), som inte ingår i den här omgången.
- Alla tio korten visades i Kunskapsgymmet, med enheterna kWh, m/s, cm och km.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Ma4 grafiska_metoder, andra omgången: 4.745–4.754 räknas om med numerisk integration”.

## Fy 2, kaströrelse i elektriska fält (`kast_elfalt`, 2026-12-07)

Området hade 25 kort på nivå 1–2, varav 11 på nivå 1. Omgången är byggd i `tools/mangd_2026_12_04/fy2_kast_elfalt.py` och ger tio kort, alla med figur. Sex av dem ligger i den mindre familjen ”Banor och samband i elektriska fält”. Inga konstanter står i texten. Svaren ger samma två värdesiffror med e = 1,602 eller 1,60·10⁻¹⁹ C, mₑ = 9,109 eller 9,11·10⁻³¹ kg, mₚ = 1,673 eller 1,67·10⁻²⁷ kg och g = 9,81 eller 9,82 m/s².

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 3.631 | En aluminiumjon (+3e) genom 800 V, energin i eV | accelereras | 1 | 2 400 eV |
| 3.632 | Protonens acceleration mellan plattor, 200 V och 2,0 cm | accelereras | 2 | 9,6·10¹¹ m/s² |
| 3.633 | Spänningen som stoppar en elektron med farten 5,0·10⁶ m/s | accelereras | 2 | 71 V |
| 3.634 | En elektron dras 2,0 cm i ett fält på 5,0 kV/m | accelereras | 2 | 5,9·10⁶ m/s |
| 3.635 | Banan böjs nedåt: vilken platta är positiv? (flerval) | banor | 1 | den undre |
| 3.636 | Vilken storhet är oförändrad mellan plattorna? (flerval) | banor | 1 | farten parallellt med plattorna |
| 3.637 | Farten vinkelrätt mot plattorna, \(v_\perp=at\) | banor | 1 | 1,5·10⁶ m/s |
| 3.638 | Vinkeln mot plattorna när elektronen lämnar dem | banor | 2 | 11° |
| 3.639 | Elektron och proton genom samma spänning (flerval) | banor | 1 | samma energi, elektronen snabbast |
| 3.640 | Antalet extra elektroner på ett svävande plastkorn | banor | 2 | 2 (exakt) |

Området har nu 35 kort på nivå 1–2, varav 16 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. I 3.633 stod farten på plattan och i 3.635 krockade ett ”?” med banan; båda är flyttade.
- SVG-granskningen hittade först ett ”θ” på hastighetspilen (3.638) och ”+” i för små laddningscirklar (3.632, 3.639). Vinkeletiketten är flyttad, och cirklarna är större med mindre tecken. Den sista körningen har inga anmärkningar på korten.
- Fem kort visades i Kunskapsgymmet med enheterna eV, V och °, flervalet och antalsfältet.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy2 kast_elfalt: 3.631–3.640 räknas om och tål avrundade konstanter”.

## Fy 2, växelström i spole (`vaxelstrom_spole_kondensator`, 2026-12-07)

Området hade 16 kort på nivå 1–2 i elevträningen, varav 7 på nivå 1. Användaren vill inte ha fler kondensatoruppgifter, så alla tio nya kort handlar om spolar. Omgången är byggd i `tools/mangd_2026_12_04/fy2_spole.py`, och alla kort har figur (graf eller kretsschema).

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 3.641 | Reaktansen vid 320 Hz ur en graf | grafer och kretsar | 1 | 80 Ω |
| 3.642 | Induktansen ur lutningen i en graf | grafer och kretsar | 2 | 0,020 H |
| 3.643 | Strömmen när frekvensen fördubblas (flerval) | grafer och kretsar | 1 | halveras |
| 3.644 | Vilken av fyra grafer hör till en spole? (flerval) | grafer och kretsar | 1 | rät linje genom origo |
| 3.645 | Spolen i en bashögtalares delningsfilter, 0,80 mH vid 2,0 kHz | reaktans | 1 | 10 Ω |
| 3.646 | Drosseln i en lysrörsarmatur, 1,2 H, 160 V, 50 Hz | reaktans | 2 | 0,42 A |
| 3.647 | Frekvensen där en spole på 25 mH har reaktansen 100 Ω | reaktans | 2 | 640 Hz |
| 3.648 | Batteri eller växelspänning genom samma spole (flerval) | grafer och kretsar | 1 | batteriet |
| 3.649 | Reaktansen ur voltmeter och amperemeter | reaktans | 1 | 120 Ω |
| 3.650 | Frekvensen som ger strömmen 50 mA | reaktans | 2 | 250 Hz |

Området har nu 26 kort på nivå 1–2, varav 13 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. Voltmeterns värde i 3.649 låg på en ledning och är flyttat.
- SVG-granskningen hittade först symbolerna ”~” och ”A” på ledningar som gick bakom källan och amperemetern, och axelnamnet ”f (Hz)” på den sista stödlinjen (3.641, 3.642). Ledningarna slutar nu vid symbolerna, och det sista skalvärdet har ett litet streck i stället för en stödlinje. Den sista körningen har inga anmärkningar på korten.
- Fem kort visades i Kunskapsgymmet med enheterna Ω, H, A och Hz samt flervalen.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy2 vaxelstrom_spole_kondensator: spoleuppgifterna 3.641–3.650 räknas om, inga kondensatorer”.

## Fy 2, induktion i rörliga ledare (`induktion_ledare`, 2026-12-07)

Området hade 29 kort på nivå 1–2, varav 16 på nivå 1, och många av dem satte bara in värden i \(e=Blv\). Omgången är byggd i `tools/mangd_2026_12_04/fy2_induktion_ledare.py` och ger tio kort, alla med figur. Fallet räknas med g = 9,81 eller 9,82 m/s² och ger samma två värdesiffror.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 3.651 | Kraften på staven när strömmen är given, \(F=BIl\) | rörlig ledare | 1 | 0,060 N |
| 3.652 | Kraftens riktning enligt Lenz lag (flerval) | tillämpningar | 1 | åt vänster, mot rörelsen |
| 3.653 | Halverat fält och dubbel fart | tillämpningar | 2 | 0,40 V (oförändrad) |
| 3.654 | En stång som faller genom ett fält | rörlig ledare | 1 | 1,2 V |
| 3.655 | Samma sak efter fallhöjden 1,8 m | rörlig ledare | 2 | 0,89 V |
| 3.656 | Tiden en stav är i ett 0,60 m brett fältområde | tillämpningar | 1 | 0,30 s |
| 3.657 | Strömmen när staven själv har resistans | rörlig ledare | 2 | 0,40 A |
| 3.658 | Spänningen i en bilantenn i jordens fält | tillämpningar | 2 | 0,24 mV |
| 3.659 | Vilken av tre stavar får störst spänning? (flerval) | tillämpningar | 1 | staven A |
| 3.660 | Värmen i motståndet på 10 s | tillämpningar | 2 | 1,8 J |

Området har nu 39 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Bygget stoppade ”från vila” i 3.655. Texten säger nu att stången släpps, och ”lodrät” om antennen är utbytt mot ”står rakt upp”.
- Fältkryssen ritas inte under stavar, pilar och etiketter (`kryss(..., undvik=...)`). SVG-granskningen har inga anmärkningar på korten.
- Fem kort visades i Kunskapsgymmet med enheterna N och V och flervalet.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy2 induktion_ledare: 3.651–3.660 räknas om, fallet tål g = 9,81 och 9,82”.

## Fy 1, multimetern (`multimeter`, 2026-12-07)

Området hade 41 kort på nivå 1–2, varav 19 på nivå 1, och de flesta var flerval om uttag, vred och inkoppling. Omgången är byggd i `tools/mangd_2026_12_04/fy1_multimeter.py` och ger tio kort, alla med figur. Här används mätarna också för att få fram värden. Kretsfigurerna ritar ledningarna fram till symbolernas kant, inte bakom dem.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 8.856 | Avläsning av en analog amperemeter (0–50 mA) | funktion och mätområde | 1 | 32 mA |
| 8.857 | Varför har en voltmeter stor resistans? (flerval) | koppla in | 1 | nästan ingen ström genom mätaren |
| 8.858 | Strömmen i huvudledningen ur två grenströmmar | koppla in | 1 | 0,75 A |
| 8.859 | Spänningen över två olika parallellkopplade lampor | koppla in | 1 | 4,5 V |
| 8.860 | Resistansen ur voltmeter och amperemeter | koppla in | 2 | 24 Ω |
| 8.861 | En glödlampa där multimetern visar OL (flerval) | funktion och mätområde | 1 | glödtråden är av |
| 8.862 | Voltmetern över två av tre lika motstånd på 12 V | koppla in | 2 | 8,0 V |
| 8.863 | Displayen 87.0 med vredet på mA, i ampere | funktion och mätområde | 1 | 0,087 A |
| 8.864 | Vilken mätare är amperemetern? (flerval) | koppla in | 1 | M₁ |
| 8.865 | Strömmen i grenen som saknar mätvärde | koppla in | 2 | 0,55 A |

Området har nu 51 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. Etiketten ”mA” låg på visaren i 8.856 och ”6,0 V” på en ledning i 8.860; båda är flyttade.
- SVG-granskningen hittade först etiketten L₁ för nära lampsymbolen i 8.859. Etiketten är flyttad, och den sista körningen har inga anmärkningar på korten.
- Fem kort visades i Kunskapsgymmet med enheterna mA, V och A och flervalet.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy1 multimeter: 8.856–8.865 räknas om och har figurer”.
- De äldre multimetertesterna kräver att alla multimeterkort tillåter miniräknare och att rätt alternativ är jämnt fördelat. Alla tio kort har därför `miniräknare: true`, och de rätta alternativen i 8.857, 8.861 och 8.864 står på plats 2, 3 och 4. `multimeter-inkoppling-2026-10-21.test.js` räknar nu 62 kort.

## Fy 1, seriekoppling (`seriekoppling`, 2026-12-07)

Området hade 41 kort på nivå 1–2, varav 17 på nivå 1, och många av dem gav två resistorer och frågade efter ersättningsresistans, ström och spänning. Omgången är byggd i `tools/mangd_2026_12_04/fy1_seriekoppling.py` och ger tio kort, alla med figur, i de två befintliga delmomenten. Sammanhangen och representationerna är nya: en ljusslinga, en U–I-graf, ett volymreglage och en terrarievärmare. Kretssymbolerna lånas från multimetermodulen.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 8.866 | Ljusslinga med 16 lampor på 15 Ω | ersättningsresistans | 1 | 240 Ω |
| 8.867 | Den andra voltmetern ur batteriets 9,0 V | spänningsdelning | 1 | 3,5 V |
| 8.868 | Över vilken av 10, 20 och 30 Ω är spänningen störst? (flerval) | spänningsdelning | 1 | R₃ |
| 8.869 | Resistor framför en lampa för 6,0 V på 9,0 V | spänningsdelning | 1 | 3,0 V |
| 8.870 | Eluppvärmd handske, trådar 1,6 och 2,4 Ω på 7,2 V | ersättningsresistans | 2 | 1,8 A |
| 8.871 | Seriekoppling avläst i en U–I-graf vid 0,20 A | ersättningsresistans | 2 | 10 V |
| 8.872 | Volymreglage (potentiometer) 6,0 + 4,0 kΩ på 5,0 V | spänningsdelning | 2 | 2,0 V |
| 8.873 | Okänd R₂ ur voltmetrarna 1,6 V och 4,0 V, R₁ = 100 Ω | spänningsdelning | 2 | 250 Ω |
| 8.874 | Resistor som minskar strömmen i en terrarievärmare till 0,050 A | ersättningsresistans | 2 | 180 Ω |
| 8.875 | R₂ byts mot en större: ström och spänning över R₁ (flerval) | ersättningsresistans | 2 | båda minskar |

Området har nu 51 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. Ett överflödigt streck vid 0,35 A i grafen till 8.871 är borttaget.
- Grafen i 8.871 fick först det ljusa rutnätet. Fy1-figurer ska ha det mörkare rutnätet #A29EA8 (`felrapporter-ul-2026-12-01-uppfoljning.test.js`), så färgen är bytt. Etiketterna A och B står nu utanför rutnätet.
- `fysik1-kopplingsscheman-2026-11-02.test.js` kräver olika svar inom området. Handsken och potentiometern gav först 1,5 som 8.684. Handsken har nu trådarna 1,6 och 2,4 Ω (1,8 A) och potentiometern delningen 6,0/4,0 kΩ (2,0 V).
- I Kunskapsgymmet klipptes formelraden \(U=U_A+U_B=6{,}0+4{,}0=10\) V i 8.871. Den och motsvarande rader i 8.867 och 8.869 är delade på två rader.
- SVG-granskningen hittade först etiketten A på rutnätslinjen vid 10 V i 8.871. Etiketterna är flyttade, och den sista körningen har inga anmärkningar på korten.
- Åtta kort visades i Kunskapsgymmet med enheterna V och Ω och båda flervalen.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy1 seriekoppling: 8.866–8.875 räknas om och har figurer”.

## Fy 1, resistans och Ohms lag (`kretsar`, 2026-12-07)

Området hade 47 kort på nivå 1–2 men bara 9 på nivå 1, och nästan alla var textuppgifter om resistivitet. Omgången är byggd i `tools/mangd_2026_12_04/fy1_kretsar.py` och ger tio kort, alla med figur, och tre av dem med graf och ett med mättabell. Resistiviteterna är tabellvärden och står bara i `kgInstruktion`. Graferna har det mörkare rutnätet #A29EA8.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 8.876 | Resistansen ur en I–U-graf (12 V, 0,40 A) | Ohms lag | 1 | 30 Ω |
| 8.877 | Bakrutevärme 1,5 Ω på bilbatteriet 12 V | Ohms lag | 1 | 8,0 A |
| 8.878 | Saknat värde i en mättabell U–I | Ohms lag | 1 | 0,15 A |
| 8.879 | Spänningen över en ficklampas glödtråd, 10 Ω och 0,30 A | Ohms lag | 1 | 3,0 V |
| 8.880 | 20 m av en kabelrulle där 50 m har 0,80 Ω | resistivitet | 1 | 0,32 Ω |
| 8.881 | Vilken av fyra trådar har minst resistans? (flerval) | resistivitet | 1 | den korta, tjocka B |
| 8.882 | En ledare i en hörlurssladd, koppar 1,2 m och 0,050 mm² | resistivitet | 2 | 0,41 Ω |
| 8.883 | Vilken metall är tråden av? 2,0 m, 0,20 mm², 0,56 Ω (flerval) | resistivitet | 2 | volfram |
| 8.884 | Vilken av två komponenter har störst resistans i en I–U-graf? (flerval) | Ohms lag | 2 | B |
| 8.885 | Resistiviteten ur en graf över resistans mot längd | resistivitet | 2 | 5,0·10⁻⁷ Ωm |

Området har nu 57 kort på nivå 1–2, varav 15 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. Ficklampan hade två batterisymboler med överlappande plus- och minustecken och har nu ett batteri. I 8.884 räknar facit vid 10 V, så axeln har fått ett eget streck vid 10. A och B står utanför rutnätet.
- Svaret i 8.882 blir 0,41 Ω både med 1,7·10⁻⁸ och 1,72·10⁻⁸ Ωm.
- SVG-granskningen har inga anmärkningar på korten.
- Sex kort visades i Kunskapsgymmet, med enheterna Ω, A och Ωm, med två flerval och med resistiviteterna i `kgInstruktion`.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy1 kretsar: 8.876–8.885 räknas om, har figurer och tabellvärden bara i kgInstruktion”.

## Fy 1, elektriskt fält (`falt`, 2026-12-07)

Området hade 54 kort på nivå 1–2 men bara 3 på nivå 1, och många kort var samma mening med nya tal (”En positiv laddning på … påverkas av kraften … Bestäm fältstyrkan.”). Omgången är byggd i `tools/mangd_2026_12_04/fy1_falt.py` och ger tio kort, nio på nivå 1, alla med figur. Sex av dem är begreppsfrågor med fältlinjer och plattor. Inga konstanter behövs i frågorna.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 8.886 | Plattavståndet halveras vid samma spänning (4000 V/m) | homogent fält | 1 | 8000 V/m |
| 8.887 | Dubbel laddning i samma fält (3,0 mN) | fältstyrka och kraft | 1 | 6,0 mN |
| 8.888 | Var är fältet starkast enligt fältlinjerna? (flerval) | punktladdning | 1 | A, närmast |
| 8.889 | Vilken kula är positiv enligt fältlinjerna? (flerval) | punktladdning | 1 | A |
| 8.890 | Fältet på dubbla avståndet (1200 N/C vid 10 cm) | punktladdning | 2 | 300 N/C |
| 8.891 | Elektronen mellan två plattor (flerval) | laddade partiklar | 1 | uppåt, mot plus |
| 8.892 | Kraften på en proton och en elektron i samma fält (flerval) | fältstyrka och kraft | 1 | lika stor, motsatt riktad |
| 8.893 | Rätt fältbild mellan två plattor (flerval, fyra figurer) | homogent fält | 1 | figur B |
| 8.894 | Fältstyrkan vid ett laddat dammkorn i en luftrenare | fältstyrka och kraft | 1 | 3000 N/C |
| 8.895 | Fältet mellan ett åskmoln och marken (50 MV, 1,0 km) | homogent fält | 1 | 5,0·10⁴ V/m |

Området har nu 64 kort på nivå 1–2, varav 12 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py fy1 falt`, `kvar.py fy1 omr:falt` och breddkontrollen har inga anmärkningar på de nya korten. (Tidigare loggrader i dag om `konstigt.py` och `kvar.py` är kontrollerade på nytt med bankkoden `fy1`; verktygen tar inte filnamnet.)
- Figurerna är granskade i rendering. Punkternas namn i 8.888 låg nära en fältlinje och står nu under punkterna. En formelrad i 8.886 var för bred och är delad.
- Facitrubriken i 8.895 heter ”Homogent fält”, eftersom det inte finns några plattor.
- `fysik1-niva3-tunna-2026-10-25.test.js` kräver olika svar inom området. 8.890 gav först 200 N/C som 8.666 och har nu 1200 N/C vid 10 cm (300 N/C vid 20 cm).
- SVG-granskningen hittade först etiketten A på en fältlinje i 8.888. Punkterna ligger nu på en fältlinje med namnen ovanför, och den sista körningen har inga anmärkningar på korten.
- Fem kort visades i Kunskapsgymmet med enheterna V/m, mN och N/C och ett flerval.
- Facit och ledtrådar är lästa i renderingen.
- Regressionstest: ”Fy1 elektriskt fält: 8.886–8.895 räknas om, har figurer och mest nivå 1”.

## Fy1 De fyra fundamentala krafterna (fyra_krafterna), 2026-12-07

Området var Fy1:s tunnaste räknat i kort: 17 på nivå 1–2 (10 + 7), nästan bara korta frågor av typen ”Vilken kraft …?” utan
figur. Modulen `tools/mangd_2026_12_04/fy1_fyra_krafterna.py` lägger till tio kort med egna sammanhang, sju figurer och en
tabell. Familjen är densamma som tidigare (”De fyra fundamentala krafterna”). Inga konstanter står i frågorna.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.755 | Vad håller ihop solens gas? (flerval, figur) | 1 | gravitationen |
| 9.756 | Tidvattnet vid kusten (flerval, figur) | 1 | gravitationen |
| 9.757 | Räckvidderna i en tabell: stark mot svag | 1 | 1000 gånger |
| 9.758 | Ballongen som lyfter håret (flerval, figur) | 1 | den elektromagnetiska |
| 9.759 | Gravitationskraften i väteatomen ur den elektriska kraften (figur) | 1 | 3,6·10⁻⁴⁷ N |
| 9.760 | Krafterna i ordning från starkast till svagast (flerval) | 2 | stark, em, svag, gravitation |
| 9.761 | Varför märks inte den starka kraften i vardagen? (flerval) | 2 | kort räckvidd |
| 9.762 | Kraft mellan protonerna men inte neutronerna i en heliumkärna (flerval, figur) | 2 | den elektriska |
| 9.763 | Luftmotståndet på en fallskärm (flerval, figur) | 2 | den elektromagnetiska |
| 9.764 | Två protoner, 58 N vid 2,0 fm, avståndet 1,0 fm (figur) | 2 | 230 N |

Området har nu 37 kort på nivå 1–2, varav 15 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py fy1 fyra_krafterna`, `kvar.py fy1 omr:fyra_krafterna` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. En hjälptext i solfiguren (”Vad drar gasen inåt?”) togs bort, eftersom pilarna räcker.
- SVG-granskningen ger bara att minustecknet i 9.759 ligger inuti elektronens cirkel, vilket är avsiktligt.
- Sex kort visades i Kunskapsgymmet: tre flerval, tabellen och två talsvar i N.
- Facit och ledtrådar är lästa i renderingen. Hela testsviten har samma 64 kända fel som före ändringen.
- Regressionstest: ”Fy1 de fyra fundamentala krafterna: 9.755–9.764 räknas om, fem på nivå 1 och fem på nivå 2”.

## Fy1 Strålningens växelverkan med materia (stralning_materia), 2026-12-07

Området hade 34 kort på nivå 1–2, och nästan alla halveringstjockleksuppgifter var samma mening med nya tal och utan figur
(”För en viss strålning är halveringstjockleken … Hur många procent passerar …?”). Modulen
`tools/mangd_2026_12_04/fy1_stralning_materia.py` lägger till tio kort med sju figurer (två grafer med mörkt rutnät och ett
stapeldiagram) och två tabeller.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 9.765 | Rökdetektorns alfakälla i taket (flerval, figur) | joniserande | 1 | hölje och luft stoppar |
| 9.766 | Strålkälla som mäter papperstjocklek (flerval, figur) | joniserande | 2 | beta |
| 9.767 | Mätserie med papper, aluminium och bly (flerval, tabell) | joniserande | 2 | gamma |
| 9.768 | Tre pilar genom papper, aluminium och bly (flerval, figur) | joniserande | 1 | pil 2 |
| 9.769 | Vilken strålning är inte joniserande? (flerval) | joniserande | 1 | synligt ljus |
| 9.770 | Halveringstjockleken i stål ur en graf | skärmning | 1 | 1,5 cm |
| 9.771 | Pulser bakom 12 cm betong ur en graf som slutar vid 8 cm | skärmning | 2 | 100 pulser/min |
| 9.772 | Stapeldiagram med noll, en och två blyplattor | skärmning | 1 | 80 pulser/min |
| 9.773 | Vatten i stället för 4,8 cm bly (tabell) | skärmning | 2 | 44 cm |
| 9.774 | Tandläkarens blyförkläde, 0,50 mm och 25 % | skärmning | 2 | 0,25 mm |

Området har nu 44 kort på nivå 1–2, varav 22 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py fy1 stralning_materia`, `kvar.py fy1 omr:stralning_materia` och breddkontrollen har inga anmärkningar på de nya korten.
- Figurerna är granskade i rendering. Pilarna i 9.768 utgår nu från källan, och gammapilen går snett genom alla tre skikten.
- SVG-granskningen hittade först axelnamnen inne i rutnätet (9.770, 9.771) och stapelvärden på en rutnätslinje (9.772). Axelnamnen står nu utanför rutnätet och värdena inne i staplarna. Den sista körningen har inga anmärkningar på korten.
- `fysik1-stralning.test.js` kräver en oberoende omräkning av alla numeriska kort i området; de fem nya är tillagda där.
- Tre kort visades i Kunskapsgymmet (tabellflerval, graf utan enhet och svar i mm).
- Facit och ledtrådar är lästa i renderingen. Hela testsviten har samma 64 kända fel som före ändringen.
- Regressionstest: ”Fy1 strålning och materia: 9.765–9.774 räknas om, fem på nivå 1 och fem på nivå 2”.

## Fy1 Standardmodellen (standardmodellen), 2026-12-07

Området hade 25 kort på nivå 1–2. Läraren vill inte ha fler nivå 3-kort här (beslut 2026-10-25), så alla nya kort ligger
på nivå 1–2. Modulen `tools/mangd_2026_12_04/fy1_standardmodellen.py` lägger till tio kort, fyra med figur. Kvarkarnas
laddningar står bara i facit; eleverna slår upp dem i formelsamlingen.

| Id | Sammanhang | Familj | Nivå | Svar |
|---|---|---|---:|---|
| 9.775 | Protonens antipartikel (flerval) | elementarpartiklar | 1 | antiprotonen |
| 9.776 | Elektron och positron möts (flerval, figur) | elementarpartiklar | 1 | förintas, fotoner |
| 9.777 | En oladdad lepton (flerval) | elementarpartiklar | 1 | neutrinon |
| 9.778 | Fotonens grupp i standardmodellen (flerval) | elementarpartiklar | 1 | kraftförmedlande |
| 9.779 | Uppkvarkar i en heliumkärna (figur) | elementarpartiklar | 2 | 6 |
| 9.780 | Vilken kombination kan vara en meson? (flerval) | elementarpartiklar | 2 | u och anti-d |
| 9.781 | Leptoner bland sex partiklar (figur) | elementarpartiklar | 2 | 3 |
| 9.782 | Baryon av u och d med laddningen −e (flerval) | kvarkarnas laddning | 2 | ddd |
| 9.783 | Negativ pion, d och anti-u | kvarkarnas laddning | 2 | −1 e |
| 9.784 | Kvarkar och leptoner i en väteatom (figur) | elementarpartiklar | 2 | 4 |

Området har nu 35 kort på nivå 1–2, varav 17 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `kvar.py fy1 omr:standardmodellen` och breddkontrollen har inga anmärkningar. `konstigt.py` flaggade först svarsraderna i 9.781 och 9.783, som nu innehåller talen 3 och −1.
- 9.783 rättas exakt (tolerans 0, inga värdesiffror) som det äldre laddningskortet 9.264. Kunskapsgymmet visade först ”Rekommenderat: 2 värdesiffror”.
- Två allmänna facitrubriker (”Fotonen”, ”Leptoner”) är ersatta med rubriker som säger vad steget visar.
- SVG-granskningen har inga anmärkningar på korten. Tre kort visades i Kunskapsgymmet.
- `fysik1-standardmodellen-2026-10-21.test.js` räknar nu med 41 kort. `fysik1-partiklar-medicin.test.js` var rött i baslinjen, eftersom 9.587–9.589 (medicinska metoder) saknade oberoende omräkning. De är nu omräknade (2520 pulser, 25 procentenheter, 6,0 cm) tillsammans med de nya talkorten i fyra krafterna och standardmodellen, och testet är grönt. Hela testsviten har nu 63 kända fel i stället för 64.
- Regressionstest: ”Fy1 standardmodellen: 9.775–9.784 på nivå 1–2, laddningar bara i facit”.

## Fy1 Fission och energiutvinning (fission), 2026-12-07

Området hade 24 kort på nivå 1–2 men bara två figurer, och nästan alla beräkningar utgick från 200 MeV per klyvning.
Modulen `tools/mangd_2026_12_04/fy1_fission.py` lägger till tio kort, fyra med figur, i familjen
”Fission och energiutvinning”.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.785 | Kokvattenreaktor med bokstäver: vad bromsar kedjereaktionen? (flerval, figur) | 1 | del B, styrstavarna |
| 9.786 | En av tre neutroner klyver nästa kärna (flerval, figur) | 2 | konstant effekt |
| 9.787 | Energin per klyvning ur bindningsenergikurvan (figur) | 2 | ≈ 210 MeV |
| 9.788 | Uran jämfört med stenkol | 2 | 2,8·10³ kg |
| 9.789 | Grundämnet X i en klyvning till cesium-137 (flerval) | 1 | rubidium |
| 9.790 | Ett dygns el från en reaktor räcker till villor | 2 | 1 320 |
| 9.791 | Verkningsgraden ur ett energiflöde (figur) | 1 | 34 % |
| 9.792 | Massminskningen vid 200 MeV, i u | 1 | 0,21 u |
| 9.793 | Vad är mindre efter klyvningen? (flerval) | 1 | massan |
| 9.794 | Varför klyvningsprodukterna är radioaktiva (flerval) | 2 | för många neutroner, beta |

Området har nu 34 kort på nivå 1–2, varav 17 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:fission` och breddkontrollen har inga anmärkningar.
- Bindningsenergikurvan är räknad med den semiempiriska massformeln (7,62 MeV vid A = 235 och 8,51 MeV vid A = 118). Punkternas
  värden står i figuren, så uppskattningen 235 · 0,9 MeV blir entydig.
- SVG-granskningen hittade textkrockar i kedjereaktionen (”klyvning” mot neutronpilen och förklaringen mot en styrstav) och i
  bindningsenergikurvan (etiketterna mot rutnätet). De är flyttade eller har vit bakgrund. Bokstäverna i ringar i reaktorbilden är avsiktliga.
- 1 u = 931,5 MeV står bara i `kgInstruktion` på 9.792.
- `fysik1-fission.test.js` räknar om de fem nya talkorten oberoende. Hela testsviten har samma 63 kända fel som före omgången.
- Regressionstest: ”Fy1 fission: tio kort med reaktorbild, kedjereaktion, bindningsenergikurva och energiflöde (2026-12-07)”.

## Fy1 Blandat – rörelse och kraft (blandat_kraft), 2026-12-07

Området hade 23 kort på nivå 1–2, nästan alla i textform med en vagn eller bil och utan figur. Modulen
`tools/mangd_2026_12_04/fy1_blandat_kraft.py` lägger till tio kort som kopplar Newtons andra lag till grafer, tabeller och
figurer: sju har figur och två har tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 4.1367 | Cyklistens start i ett v–t-diagram | 1 | 120 N |
| 4.1368 | Hissens tre faser i ett v–t-diagram: när är den resulterande kraften noll? (flerval) | 1 | mellan 2 s och 6 s |
| 4.1369 | Kraften i hisskabeln när hissen startar (v–t-diagram) | 2 | 5,7 kN |
| 4.1370 | Vagnens massa ur en mätserie på ett luftspår (tabell) | 1 | 0,80 kg |
| 4.1371 | Kraften på en vagn ur ett s–t-diagram | 2 | 3,0 N |
| 4.1372 | Låda som dras med 30 N mot friktionen 45 N (flerval, figur) | 1 | farten minskar |
| 4.1373 | Kraften på en boll i banans högsta punkt (flerval, figur) | 1 | bara tyngdkraften |
| 4.1374 | Curlingsten som glider 28 m på 14 s | 2 | 5,4 N |
| 4.1375 | Traktor med två släpvagnar: kraften i kopplingen mellan vagnarna (figur) | 2 | 600 N |
| 4.1376 | Bromskraften ur en tabell med farter | 2 | 4,8 kN |

Området har nu 33 kort på nivå 1–2, varav 14 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:blandat_kraft`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- 4.1376 var först en fallskärm som bromsas från 50 till 6,0 m/s på 2,0 s. Den var samma uppgift som 4.1286 (nivå 3) och är ersatt
  med bromskraften ur en tabell.
- `fysik1-blandade-krafter.test.js` räknar om de sju nya talkorten oberoende och kräver att facits sista tal stämmer med svaret
  (nu 61 uppgifter och 109 slutsvar). Därför slutar 4.1369 och 4.1376 i N (5,66·10³ N och 4,8·10³ N), och 4.1374 har
  toleransen 1 % som de äldre korten.
- Hela testsviten har samma 63 kända fel som före omgången.
- Regressionstest: ”Fy1 blandat kraft: 4.1367–4.1376 med grafer, tabeller och figurer, fem på nivå 1 och fem på nivå 2 (2026-12-07)”.

## Fy1 Blandat – energi och rörelsemängd (blandat_energi), 2026-12-07

Området hade 22 kort på nivå 1–2, varav åtta på nivå 1, och de flesta var korta textuppgifter. Modulen
`tools/mangd_2026_12_04/fy1_blandat_energi.py` lägger till tio kort, åtta med figur eller graf.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 5.818 | Skateboard i en U-ramp, 1,25 m (figur) | 1 | 4,9 m/s |
| 5.819 | Pendel med lägena A, B och C: störst rörelseenergi (flerval, figur) | 1 | i B |
| 5.820 | Nora springer uppför skoltrappan (figur) | 1 | 440 W |
| 5.821 | Två skridskoåkare skjuter ifrån varandra (figur) | 1 | 2,0 m/s |
| 5.822 | Vad bevaras när två bilar krockar och fastnar? (flerval) | 1 | rörelsemängden |
| 5.823 | Hissmotorns verkningsgrad | 2 | 74 % |
| 5.824 | Pulkans fart ur ett F–s-diagram | 2 | 7,1 m/s |
| 5.825 | Lerklump som fastnar på en vagn: förlorad rörelseenergi (figur) | 2 | 2,0 J |
| 5.826 | Berg-och-dalbana från 20 m till 5,0 m med startfarten 4,0 m/s (figur) | 2 | 17,6 m/s |
| 5.827 | Bollens fart ur ett F–t-diagram | 2 | 8,0 m/s |

Området har nu 32 kort på nivå 1–2, varav 13 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:blandat_energi`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Byggverktyget stoppade först ”eleven” i 5.820 (”en elev” är förbjudet i uppgiftstexten). Eleven heter nu Nora.
- `fysik1-blandat-energi.test.js` var rött före omgången. Tre saker var inaktuella: 2.36 och 2.220 hade flyttats till området utan
  omräkning, 5.108 väntades ha ”Vid ett lodrätt skott” fast felrapporten 2026-11-27 gjorde inledningen vågrät (del c skjuter rakt uppåt),
  och 5.166:s delkort fick inte nämna massan fast alla delkort sedan 2026-11-27 börjar med samma inledning. Testet följer nu de
  besluten, räknar om 2.36, 2.220 och de åtta nya talkorten, och är grönt. Hela testsviten har nu 62 kända fel i stället för 63.
- Rundade svar har toleransen ungefär 1 % som de äldre korten, så att svarsraden (4,9 m/s, 440 W, 74 %, 7,1 m/s, 17,6 m/s) stämmer med testet.
- Regressionstest: ”Fy1 blandat energi: 5.818–5.827 med figurer och grafer, fem på nivå 1 och fem på nivå 2 (2026-12-07)”.

## Fy1 s–t-diagram (st_diagram), 2026-12-07

Området hade 43 kort på nivå 1–2, men bara åtta på nivå 1, och nästan alla frågade efter en hastighet ur en given graf.
Modulen `tools/mangd_2026_12_04/fy1_st_diagram.py` lägger till tio kort med nya frågeformer: välja graf, jämföra två
linjer, tolka riktningen och gå från s–t-diagram till v–t-diagram. Nio har figur och ett har en tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 3.879 | Vilket diagram visar ett föremål som står still? (flerval, fyra små grafer) | 1 | Diagram B |
| 3.880 | Cyklist: läget i en tabell var sjätte sekund | 1 | 6,0 m/s |
| 3.881 | Två löpare i samma diagram: vem är snabbast? (flerval) | 1 | Löpare A |
| 3.882 | Kanotens avstånd från stranden: vad händer efter 15 s? (flerval) | 1 | tillbaka mot stranden |
| 3.883 | Ella väntar på bussen och åker sedan (flerval, fyra små grafer) | 1 | Diagram C |
| 3.884 | Sara: hur långt från skolan startar hon? | 1 | 300 m |
| 3.885 | Buss, s i km och t i min | 2 | 36 km/h |
| 3.886 | Två löpare på 100 m: hur långt efter är B när A går i mål? | 2 | 25 m |
| 3.887 | Från s–t-diagram till rätt v–t-diagram (flerval, två figurer) | 2 | Diagram B |
| 3.888 | Sekant och tangent i en krökt graf: vad visar den streckade linjen? (flerval) | 2 | medelhastigheten |

Området har nu 53 kort på nivå 1–2, varav 18 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:st_diagram` och breddkontrollen har inga anmärkningar.
- SVG-granskningen hittade tre etiketter på en rutnätslinje (A i 3.881, B i 3.886 och talet 4 mot ramen i 3.887). De är flyttade,
  och den nya granskningen är ren.
- `fysik1-kapitel3.test.js` var rött före omgången. Det tog med flervalskort i talkontrollen och saknade omräkning för 3.748–3.752.
  Testet hoppar nu över flervalskort, räknar om de fem korten och de fyra nya talkorten, och är grönt. Hela testsviten har nu 61 kända fel.
- Regressionstest: ”Fy1 s–t-diagram: 3.879–3.888, sex på nivå 1 och fyra på nivå 2, nya frågeformer (2026-12-07)”.

## Fy1 De fyra fundamentala krafterna, andra omgången (fyra_krafterna), 2026-12-08

Området hade 27 kort på nivå 1–2, flest av de undervisade Fy1-områdena, och nästan alla var flerval av typen
”Vilken kraft ligger bakom …?”. Modulen `tools/mangd_2026_12_04/fy1_fyra_krafterna_2.py` lägger till tio kort med nya
sammanhang och frågeformer. Första omgången (9.755–9.764) ligger kvar i `fy1_fyra_krafterna.py`.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.795 | Geckon på glasrutan (figur) | 1 | den elektromagnetiska kraften |
| 9.796 | Heliumatom med förstorad kärna: vilka krafter visar pil 1 och pil 2? (figur) | 1 | stark resp. elektromagnetisk |
| 9.797 | Jorden drar månen med \(2{,}0\cdot10^{20}\) N: månens kraft på jorden (figur) | 1 | \(2{,}0\cdot10^{20}\) N |
| 9.798 | Fyra vardagliga krafter: vilken är inte elektromagnetisk? | 1 | stenen som faller |
| 9.799 | De två krafter vi märker i vardagen | 1 | gravitationen och den elektromagnetiska |
| 9.800 | Kraften som både drar och stöter bort | 2 | den elektromagnetiska kraften |
| 9.801 | Kol-14-datering, reaktionsformeln given | 2 | den svaga kraften |
| 9.802 | Gravitationen mellan två personer 1,0 m från varandra (figur) | 2 | \(2{,}8\cdot10^{-7}\) N |
| 9.803 | Vilket par påverkas inte av den starka kraften? | 2 | en elektron och en proton |
| 9.804 | Astronauterna i ISS svävar (figur) | 2 | gravitationen verkar, alla faller fritt |

Området har nu 37 kort på nivå 1–2, varav 20 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `kvar.py fy1 omr:fyra_krafterna` och breddkontrollen har inga anmärkningar. `konstigt.py`
  flaggar bara de äldre 9.431 och 9.435 (svar i tiopotensform, falsklarm).
- I första utkastet syntes det inte att pil 1 går mellan två partiklar i kärnan. Kärnan är nu förstorad i en egen cirkel.
  400 km-strecket i ISS-figuren går nu från banan till jordytan.
- SVG-granskningen: siffrorna 1 och 2 står i sina egna ringar i 9.796, och jorden i 9.804 går ut till bildkanten med flit.
  Båda är falsklarm.
- G står bara i facit, inte i frågan eller ledtråden. Facit i 9.802 jämför med tyngdkraften för att visa varför vi inte märker kraften.
- `fysik1-partiklar-medicin.test.js` räknar om 9.797 och 9.802. Regressionstest: ”Fy1 de fyra fundamentala krafterna, andra
  omgången: 9.795–9.804 …”. Hela testsviten har 61 kända fel, som förut.

## Fy1 Strålning i medicin (medicinska_metoder), 2026-12-08

Området hade 32 kort på nivå 1–2. De flesta handlade om halveringstid och dos. Läraren vill inte ha nivå 3 här, så alla nya
kort är på nivå 1–2. Modulen `tools/mangd_2026_12_04/fy1_medicinska_metoder.py` lägger till tio kort med nya undersökningar
och strålskydd.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.805 | Röntgenbild av en arm med metallplatta: var gick mest strålning igenom? (figur) | 1 | område A, luften |
| 9.806 | Blyförkläde hos tandläkaren | 1 | bly absorberar röntgenstrålning |
| 9.807 | Teknetium-99m i en tabell: aktiviteten efter 18 h | 1 | 100 MBq |
| 9.808 | Bariumsulfat som kontrastmedel vid röntgen av magen | 1 | barium absorberar röntgenstrålning |
| 9.809 | En CT av buken jämförd med bakgrundsstrålningen | 1 | 2,7 år |
| 9.810 | Personaldosimeter mot gränsvärdet 20 mSv per år | 2 | 9 % |
| 9.811 | Ekvivalent dos i levern från gammastrålning | 2 | 40 mSv |
| 9.812 | Gammakamerans blyplatta med raka hål (figur) | 2 | släpper bara igenom strålning rakt underifrån |
| 9.813 | Längre från röntgenröret, från 1,0 m till 3,0 m (figur) | 2 | 9 gånger mindre |
| 9.814 | Vilka undersökningar ger joniserande strålning? | 2 | röntgen, CT och PET |

Området har nu 42 kort på nivå 1–2, varav 23 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:medicinska_metoder` och breddkontrollen har inga anmärkningar.
- Röntgenbildens hänvisningslinjer korsade först flera områden. Nu är de korta och har en prick i det område de pekar på.
  I SVG-granskningen var ”bly med” och ”raka hål” för tätt, och raderna är nu glesare. Bokstäverna A–D står i egna ringar
  (falsklarm).
- 9.810 frågar ”Hur många procent av gränsvärdet …”, eftersom svaret rättas i %. Viktningsfaktorn för gamma står bara i
  `kgInstruktion` för 9.811.
- `fysik1-medicinska-metoder-2026-10-21.test.js` var rött före omgången, eftersom det väntade sig 38 kort i området fast 9.587–9.589
  hade tillkommit. Testet räknar nu 51 kort och är grönt. Hela testsviten har nu 60 kända fel. `fysik1-partiklar-medicin.test.js`
  räknar om de fem nya talkorten.
- Regressionstest: ”Fy1 strålning i medicin: 9.805–9.814, bara nivå 1–2 enligt lärarens beslut (2026-12-08)”.

## Fy1 Elektromagnetisk strålning (em_stralning), 2026-12-08

Området hade 43 kort på nivå 1–2. Nästan alla var ”Bestäm våglängden/frekvensen/energin” utan figur, och bara 9.474 hade en
figur. Modulen `tools/mangd_2026_12_04/fy1_em_stralning.py` lägger till tio kort, fem med figur eller graf och ett med tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.815 | Våglängden avläst i en figur av en radiovåg | 1 | 2,0 m |
| 9.816 | Två vågor över lika lång sträcka: vilken har högst frekvens? (figur) | 1 | våg B |
| 9.817 | Tabell över spektrumet: strålning med våglängden 12 cm | 1 | mikrovågor |
| 9.818 | Mätdata från en robotbil på Mars | 1 | 12,5 min |
| 9.819 | Fotonens energi som funktion av våglängden: vilken våglängd ger 2,5 eV? (graf) | 1 | 500 nm |
| 9.820 | Gallret i mikrovågsugnens lucka | 2 | hålen är mindre än mikrovågornas våglängd |
| 9.821 | Chokladförsöket i mikrovågsugnen, fläckar 6,1 cm isär (figur) | 2 | 2,46 GHz |
| 9.822 | Fotoner från Bluetooth (2,4 GHz) och 5G (3,5 GHz) | 2 | 1,46 gånger |
| 9.823 | Våglängden från en grön lysdiod ur ett stapeldiagram | 2 | 540 nm |
| 9.824 | Avståndet till Proxima Centauri, 4,2 ljusår, i meter | 2 | \(4{,}0\cdot10^{16}\) m |

Området har nu 53 kort på nivå 1–2, varav 27 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `kvar.py fy1 omr:em_stralning` och SVG-granskningen har inga anmärkningar.
- `konstigt.py` flaggade först 9.818 för ordet ”bild” (robotbilen skickade en bild). Nu skickar den mätdata. Breddkontrollen
  hittade en lång rad i 9.824, som nu är delad i två.
- Ledtråden i 9.823 gav först formeln \(E=hc/\lambda\). Nu frågar den hur energin hänger ihop med våglängden. 9.822 svarar
  1,46, så att svarsraden stämmer med rättningen.
- Konstanterna (c, h, e) står bara i facit. `fysik1-stralning.test.js` räknar om de sju nya talkorten. Regressionstest:
  ”Fy1 elektromagnetisk strålning: 9.815–9.824 …”. Hela testsviten har 60 kända fel, som förut.

## Fy1 Acceleration (acceleration), 2026-12-08

Området hade 47 kort på nivå 1–2 men bara tio på nivå 1, och nästan alla var textuppgifter av typen ”ökar farten från … till
… på …”. Modulen `tools/mangd_2026_12_04/fy1_acceleration.py` lägger till tio kort, sju på nivå 1, med fyra figurer och två tabeller.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 3.889 | Leksaksbilens fart i en mätserie (tabell) | 1 | 2,5 m/s² |
| 3.890 | Skateboardåkare i två lägen (figur) | 1 | 1,0 m/s² |
| 3.891 | Fyra fordon i en tabell: störst medelacceleration (flerval) | 1 | bilen |
| 3.892 | Äpplet som faller från trädet (figur) | 1 | 5,9 m/s |
| 3.893 | Berg-och-dalbanans start i antal g | 1 | 3,0 |
| 3.894 | Hunden Charlie springer ikapp en ekorre | 1 | 2,0 s |
| 3.895 | Hastighetspil åt höger, accelerationspil åt vänster: vad händer med farten? (figur) | 1 | farten minskar |
| 3.896 | Bil som kör åt vänster och bromsar: accelerationens tecken (figur) | 2 | positivt |
| 3.897 | Tunnelbanetåget efter 15 s, svar i km/h | 2 | 65 km/h |
| 3.898 | Fotbollsspark på 8,0 ms | 2 | \(3{,}1\cdot10^{3}\) m/s² |

Området har nu 57 kort på nivå 1–2, varav 17 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Tre figurer justerades efter första renderingen. Skateboardåkarens pil gick utanför bilden, äppelpilen krockade med texten
  och accelerationsetiketten låg på bilens tak.
- `kvar.py` flaggade ”Positiv riktning är åt höger” i 3.896. Tecknet är det som tränas, så riktningen står kvar som ”Hastigheter
  åt höger räknas positiva”. De två kvarvarande träffarna är ”från vila” i 3.844 och 3.851, som är tillåtet sedan 2026-12-04.
- Facit i 3.893 sa först att åkarna ”trycks bakåt i sätet med en kraft”. Nu står det att sätet skjuter dem framåt med ungefär
  tre gånger deras tyngd.
- `fysik1-kapitel3.test.js` räknar om de sju nya talkorten. Regressionstest: ”Fy1 acceleration: 3.889–3.898, sju på nivå 1 och
  tre på nivå 2 (2026-12-08)”. Hela testsviten har 60 kända fel, som förut.

## Fy1 Medelhastighet (medelhastighet), 2026-12-08

Området hade 44 kort på nivå 1–2, varav 16 på nivå 1. De flesta var textuppgifter med bil, tåg eller löpare. Modulen
`tools/mangd_2026_12_04/fy1_medelhastighet.py` lägger till tio kort, sju på nivå 1, med fem figurer och en tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 2.381 | Emmas löparapp visar distans och tid (figur) | 1 | 11 km/h |
| 2.382 | Snigel som kryper 12 cm på en minut | 1 | 0,20 cm/s |
| 2.383 | Fyra löpare i en tabell: högst medelfart (flerval) | 1 | Cleo |
| 2.384 | Åskan: blixt och muller 6,0 s senare | 1 | 2,0 km |
| 2.385 | Sköldpaddan på 2,0 minuter | 1 | 30 m |
| 2.386 | Amirs cykeltur, klockan vid start och framme (figur) | 1 | 18 km/h |
| 2.387 | Moped i 36 km/h eller cyklist i 12 m/s (flerval) | 1 | cyklisten |
| 2.388 | Vägen till badplatsen på en karta i skala 1 : 50 000 (figur) | 2 | 4,5 km/h |
| 2.389 | Resenär som går på ett rullband (figur) | 2 | 30 s |
| 2.390 | Biet som flyger en krokig väg: medelhastighet och medelfart (figur) | 2 | 0,67 m/s |

Området har nu 54 kort på nivå 1–2, varav 23 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Två figurer justerades efter första renderingen. Biets streckade väg gick ovanför bilden, och ”9,0 km” låg på mätlinjen i
  klockfiguren. SVG-granskningen hittade sedan att ”blomma A” låg på rutnätets nedersta linje, så etiketterna står nu under
  rutnätet. Rutnätet har färgen #BDB9C2 enligt `felrapporter-ul-2026-12-01-uppfoljning.test.js` (inga ljusa rutnät i Fy1).
- Området kräver `miniräknare: true` på alla kort, så de fem kort som först saknade räknare fick den.
- Ljudets fart (340 m/s) i 2.384 står bara i `kgInstruktion`.
- `fysik1-medelhastighet-facit-2026-11-04.test.js` räknar nu 103 kort och kontrollerar de åtta nya talnycklarna. Regressionstest:
  ”Fy1 medelhastighet: 2.381–2.390, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.
  Hela testsviten har 61 kända fel. De två nya (`ai-nivaer-2026-11-11` och `mato2-4322-2026-10-27`) gäller AI-banken
  (4.96–4.111 saknar `spelDelar`) och Ma4 och kommer från en annan sessions ändringar, inte från denna omgång.

## Fy1 Gravitation (gravitation), 2026-12-08

Området hade 43 kort på nivå 1–2, varav 15 på nivå 1. Nästan alla var av typen ”bestäm gravitationskraften mellan …”.
Modulen `tools/mangd_2026_12_04/fy1_gravitation.py` lägger till tio kort, sju på nivå 1, med fem figurer och två tabeller.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 4.1377 | Jorden drar i en sten med 15 N: hur hårt drar stenen i jorden? (figur) | 1 | 15 N |
| 4.1378 | Tabell med kraften vid avstånden 1, 2 och 3 m | 1 | 4,0 nN |
| 4.1379 | Graf över g på olika höjd: var är g hälften så stor? (figur) | 1 | ca 2 600 km |
| 4.1380 | Astronauten Sara på månen: massa och tyngd (flerval) | 1 | massan densamma, tyngden mindre |
| 4.1381 | Fyra klotpar i en tabell: störst kraft (flerval) | 1 | par 3 |
| 4.1382 | Ett berg drar i en vandrare (figur) | 1 | \(1{,}2\cdot10^{-3}\) N |
| 4.1383 | Komet i en ellipsbana: var är kraften störst? (figur, flerval) | 1 | punkt A |
| 4.1384 | Två satelliter på 2R och 4R med olika massor (figur) | 2 | 2,0 gånger |
| 4.1385 | Höjden där g är en fjärdedel av den vid ytan | 2 | ca 6 400 km |
| 4.1386 | En satellits avstånd från jordens mitt ur kraften 2,0 kN | 2 | \(1{,}3\cdot10^{7}\) m |

Området har nu 53 kort på nivå 1–2, varav 22 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py` och SVG-granskningen har inga anmärkningar.
- Tre figurer justerades efter första renderingen. Den blå etiketten i 4.1377 nådde bildkanten, kometen i 4.1383 låg
  nästan i solen och ”jorden” i 4.1384 låg på den streckade linjen. Grafen i 4.1379 har mörkt rutnät (#A29EA8), och
  SVG-granskningen fick axelnamnen flyttade utanför rutnätet.
- Breddkontrollen flaggade två formelrader i 4.1379 och 4.1385, som nu är delade.
- Facit i 4.1382 sa först att bergets dragning var ”en halv miljondel” av tyngden. Kvoten är ungefär 1 på 600 000, och
  det står nu.
- Jordens massa och radie står bara i `kgInstruktion` (4.1385 och 4.1386).
- `fysik1-kapitel4.test.js` räknar om de sju nya talkorten och hoppar nu över flerval (`svarstyp: 'alternativ'`), som i
  testet för newton1. Regressionstest: ”Fy1 gravitation: 4.1377–4.1386, sju på nivå 1 och tre på nivå 2 (2026-12-08)”. Hela
  testsviten har 61 kända fel, som förut.

## Fy1 Fusion (fusion), 2026-12-08

Området hade 38 kort på nivå 1–2, varav 17 på nivå 1, men ingen figur och ingen tabell. De flesta frågade efter
massminskning eller frigjord energi i en reaktionsformel. Modulen `tools/mangd_2026_12_04/fy1_fusion.py` lägger till tio
kort, sju på nivå 1, med två figurer och två tabeller.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.825 | Bindningsenergikurvan: för vilka kärnor ger fusion energi? (figur, flerval) | 1 | de lätta kärnorna |
| 9.826 | Vad håller ihop plasmat i solen? (flerval) | 1 | gravitationen |
| 9.827 | Tokamak: varför får plasmat inte ligga mot väggarna? (figur, flerval) | 1 | väggarna kyler plasmat och skadas |
| 9.828 | Energi per kilogram för stenkol, uran och fusionsbränsle (tabell) | 1 | \(1{,}1\cdot10^{7}\) gånger |
| 9.829 | JET:s rekord 2021: 59 MJ på 5,0 s | 1 | 12 MW |
| 9.830 | Solens utstrålade energi på en timme | 1 | \(1{,}4\cdot10^{30}\) J |
| 9.831 | Laserförsöket i USA 2022: 3,15 MJ ut, 2,05 MJ in | 1 | 1,5 gånger |
| 9.832 | Bindningsenergi per nukleon i en tabell: två deuteriumkärnor blir helium-4 | 2 | 24 MeV |
| 9.833 | Antal D–T-reaktioner per sekund i ett kraftverk på 500 MW | 2 | \(1{,}8\cdot10^{20}\) |
| 9.834 | Deuterium i en liter havsvatten jämfört med bensin | 2 | 340 liter |

Området har nu 48 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Etiketten ”helium-4” i bindningsenergikurvan låg först på kurvans branta del och sedan på en rutnätslinje. Den behövs
  inte för frågan och är borttagen. Grafens rutnät är mörkt (#A29EA8) och axelnamnen står utanför rutnätet.
- Facit i 9.834 avrundade först energin till \(1{,}2\cdot10^{10}\) J och räknade sedan med \(1{,}16\cdot10^{10}\) J. Båda
  stegen har nu \(1{,}16\cdot10^{10}\) J.
- Elementarladdningen i 9.833 står bara i facit och slås upp i formelsamlingen.
- `fysik1-fusion.test.js` räknar om de sju nya talkorten. Regressionstest: ”Fy1 fusion: 9.825–9.834, sju på nivå 1 och tre
  på nivå 2 (2026-12-08)”.

## Fy1 Storheter och enheter (enheter), 2026-12-08

Området hade 45 kort på nivå 1–2, varav 15 på nivå 1. Många var listor av typen ”Omvandla … till …”, och delmomentet
Rimlighet och enhetskontroll hade bara tolv kort. Modulen `tools/mangd_2026_12_04/fy1_enheter.py` lägger till tio kort,
sju på nivå 1, med fyra figurer. Tre av korten hör till rimlighet och enhetskontroll.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 2.391 | Hastighetsmätaren visar 90 km/h (figur) | 1 | 25 m/s |
| 2.392 | Kelvin Kiptums maraton 2023 på 2 h 0 min 35 s | 1 | 7 235 s |
| 2.393 | Avståndet till solen i meter i grundpotensform | 1 | \(1{,}5\cdot10^{11}\) m |
| 2.394 | Sprutan visar 3,5 ml: hur många cm³? (figur) | 1 | 3,5 cm³ |
| 2.395 | Avståndet mellan kopparatomer, 0,26 nm i pikometer | 1 | 260 pm |
| 2.396 | Rimlig promenadfart (flerval) | 1 | 1,4 m/s |
| 2.397 | 500 papper är 5 cm: hur tjockt är ett papper? (flerval) | 1 | 0,1 mm |
| 2.398 | Kakelplattor på ett golv på 4,0 m × 3,0 m (figur) | 2 | 300 |
| 2.399 | Akvariet 60 × 30 × 40 cm i liter (figur) | 2 | 72 liter |
| 2.400 | Vilken sträckformel har rätt enhet? (flerval) | 2 | \(s=\tfrac12at^2\) |

Området har nu 55 kort på nivå 1–2, varav 22 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- I hastighetsmätaren hamnade 0 och 160 först utanför den mörka urtavlan och ”km/h” låg under nålen. Sprutans kolvstång gick
  utanför bilden. Breddkontrollen flaggade två formelrader i 2.393 och 2.399, som nu är delade.
- `felrapporter-ul-2026-12-01-uppfoljning.test.js` räknade mätarens 17 ljusa skalstreck (#E6EDF3) som ett ljust rutnät.
  Strecken har nu färgen #C8D0D8 och syns fortfarande tydligt på den mörka urtavlan.
- Kommentaren till fel alternativ 0,14 km/h i 2.396 sa först ”14 cm per minut”. Det rätta är drygt 2 meter per minut.
- `fysik1-kap23-facit-2026-11-04.test.js` kräver att alla enhetskort har miniräknare och en formel i en facitrubrik. De nya
  korten är anpassade efter det. Testet var rött redan före omgången (antal kort och delkort), och det felet står kvar.
- Regressionstest: ”Fy1 enheter: 2.391–2.400, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Kärnreaktioner (karnreaktioner), 2026-12-08

Området hade 46 kort på nivå 1–2, varav 18 på nivå 1. Tre delmoment får nya kort: reaktionsformler och bevarandelagar,
alfasönderfall och energi i kärnreaktioner. Massorna i 9.843 och 9.844 är uppgifternas egna data; 931,5 MeV/u slås upp.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.835 | Pil i ett N–Z-diagram: vilket sönderfall? (figur, flerval) | 1 | Alfasönderfall |
| 9.836 | Sönderfallskedjan U-238 → Th-234 → Pa-234 → U-234 (figur) | 1 | Z = 91 |
| 9.837 | Radium-226 → radon-222: hur ändras antalet neutroner? (flerval) | 1 | Minskar med 2 |
| 9.838 | Tabell med fyra reaktionsformler, en är fel (flerval) | 1 | Reaktion 4 |
| 9.839 | 4,8 MeV frigörs: hur stor är massminskningen? | 1 | \(5{,}2\cdot10^{-3}\) u |
| 9.840 | Vart tar den saknade massan vägen vid alfasönderfall? (flerval) | 1 | Frigjord energi |
| 9.841 | Fluor-18 till PET: \(^{18}_{8}\mathrm{O}+p\to{}^{18}_{9}\mathrm{F}+X\) | 1 | A = 1, Z = 0 |
| 9.842 | Torium-232 → bly-208: antal α och β⁻ | 2 | 6 och 4 |
| 9.843 | Rutherfords kväve-försök 1919: energi som krävs | 2 | 1,2 MeV |
| 9.844 | Neutrondetektor med bor-10 | 2 | 2,8 MeV |

Området har nu 56 kort på nivå 1–2, varav 25 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Kedjefiguren i 9.836 visade först bara atomnummer. Rutorna har nu nuklidsymboler (U-238, Th-234, Pa-234, U-234) och
  frågan säger ”protaktinium-234 (Pa-234)”. Breddkontrollen flaggade sex mass- och Δm-rader i 9.843 och 9.844, som nu är delade.
- `fysik1-karnreaktioner.test.js` kräver ett oberoende räknat fall för varje numeriskt svar; sex fall är tillagda.
- Regressionstest: ”Fy1 karnreaktioner: 9.835–9.844, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Fission (fission), andra omgången, 2026-12-08

Området hade 34 kort på nivå 1–2, varav 17 på nivå 1. Många räknade energi per klyvning eller antal klyvningar för
uran-235. Modulen heter `fy1_fission_2.py`, eftersom `fy1_fission.py` är första omgången
(9.785–9.794). Allt ligger i det enda delmomentet, Fission och energiutvinning.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.845 | Klyvning av plutonium-239: masstalet för den okända kärnan | 1 | 103 |
| 9.846 | Fria neutroner per generation i tre reaktorer (graf, flerval) | 1 | Reaktor B |
| 9.847 | Vad betyder anrikat uran? (flerval) | 1 | Högre andel uran-235 |
| 9.848 | Ett kilogram uran-235 i kWh | 1 | \(2{,}3\cdot10^{7}\) kWh |
| 9.849 | Energi per nukleon vid klyvning | 1 | 0,85 MeV |
| 9.850 | En reaktor på 1 200 MW el under ett dygn | 1 | 29 GWh |
| 9.851 | Energikedjan i ett kärnkraftverk (flerval) | 1 | kärnenergi → värme → rörelseenergi → el |
| 9.852 | Uran-235 som klyvs på ett dygn i en reaktor på 3 000 MW | 2 | 3,2 kg |
| 9.853 | Massminskningen under ett år vid 2 800 MW | 2 | 0,98 kg |
| 9.854 | Frigjord energi ur en tabell över bindningsenergi per nukleon | 2 | 170 MeV |

Området har nu 44 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Kurvorna i 9.846 fortsatte först förbi generation 5, så att A gick utanför rutnätet och B och C korsade sina etiketter.
  De slutar nu vid generation 5.
- Bygget stoppade ”Svara i GWh” i 9.850. Frågan lyder nu ”Hur många GWh elektrisk energi …”. `kvar.py` flaggade
  ”sammanlagda massan” i 9.853, som nu är ”Hur mycket har massan … minskat”.
- Facit i 9.848 jämförde först kärnenergin med villornas el som om all värme blev el. Nu jämförs bara energimängden.
  I 9.851 kokade vattnet i reaktorn, vilket inte stämmer för tryckvattenreaktorer. Nu står det att det bildas ånga.
- `fysik1-fission.test.js` har sju nya oberoende räknade fall.
- Regressionstest: ”Fy1 fission, andra omgången: 9.845–9.854, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Standardmodellen (standardmodellen), andra omgången, 2026-12-08

Området hade 35 kort på nivå 1–2, varav 17 på nivå 1. Läraren vill inte ha nivå 3 här. Modulen heter
`fy1_standardmodellen_2.py`, eftersom `fy1_standardmodellen.py` är första omgången (9.775–9.784). Kvarkarnas laddningar
står bara i facit, eftersom eleverna slår upp dem.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.855 | Gluonerna mellan kvarkarna i en proton (figur, flerval) | 1 | Gluoner |
| 9.856 | Standardmodellens tabell: vilka partiklar bygger upp atomerna? (figur, flerval) | 1 | u, d och elektroner |
| 9.857 | Higgsbosonen vid CERN 2012: vad förklarar higgsfältet? (flerval) | 1 | Varför partiklarna har massa |
| 9.858 | 65 miljarder solneutriner per sekund och cm²: varför märks de inte? (flerval) | 1 | Oladdade, bara svag kraft |
| 9.859 | Antiväte vid CERN (flerval) | 1 | Antiproton och positron |
| 9.860 | Lambdapartikeln uds | 1 | 0 |
| 9.861 | Myoner från kosmisk strålning: vilken grupp? (flerval) | 1 | Leptonerna |
| 9.862 | Baryon med laddningen +e och en s-kvark (flerval) | 2 | Två uppkvarkar |
| 9.863 | Tabell med fyra reaktioner, en bryter mot laddningens bevarande (flerval) | 2 | Reaktion 4 |
| 9.864 | Kvarkar i en vattenmolekyl | 2 | 54 |

Området har nu 45 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Frågetecknet i 9.855 pekade först på d-kvarken. Det pekar nu på den nedre fjädern.
- I 9.863 stod först att ”tecknet upptill” visar laddningen, men p och n saknar tecken. Texten räknar nu upp partiklarna.
- `konstigt.py` krävde att svaret 0 står i svarsraden i 9.860.
- `fysik1-standardmodellen-2026-10-21.test.js` räknar korten i området (41 → 51), och `fysik1-partiklar-medicin.test.js`
  har två nya räknade fall (9.860 och 9.864).
- Regressionstest: ”Fy1 standardmodellen, andra omgången: 9.855–9.864, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Strålning möter materia (stralning_materia), andra omgången, 2026-12-08

Området hade 38 kort på nivå 1–2, varav 20 på nivå 1, och nästan hälften räknade med halveringstjocklek. Läraren vill inte
ha nivå 3 här. Den här omgången har inga beräkningar med halveringstjocklek. Modulen heter `fy1_stralning_materia_2.py`,
eftersom `fy1_stralning_materia.py` är första omgången (9.765–9.774).

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.865 | Alfapartiklarnas räckvidd i luft ur en graf över pulser och avstånd (figur) | 1 | 4–4,5 cm |
| 9.866 | Metall i bagagekontrollens röntgenbild (flerval) | 1 | Metall absorberar mer |
| 9.867 | Lång tång när en strålkälla flyttas (flerval) | 1 | Större avstånd |
| 9.868 | Jonpar längs en alfapartikels väg, 5,0 MeV och 34 eV per jonisation | 1 | \(1{,}5\cdot10^{5}\) |
| 9.869 | Bassängen med använt kärnbränsle (flerval) | 1 | Skärmar och kyler |
| 9.870 | Geigerröret (flerval) | 1 | Joniserar gasen |
| 9.871 | Varför gammastrålningen avtar med avståndet (flerval) | 1 | Sprids över större yta |
| 9.872 | Avståndet där dosraten sjunker från 90 till 10 µSv/h | 2 | 1,5 m |
| 9.873 | Bakgrundsstrålning och en halveringstjocklek bly | 2 | 430 pulser/min |
| 9.874 | Energi per centimeter för alfa och beta i luft | 2 | 500 gånger |

Området har nu 48 kort på nivå 1–2, varav 27 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Facit i 9.866 sa först att röntgenbilden blir ljus där strålningen stoppas. Skannrar visar det på olika sätt, så facit
  talar nu om en skugga. I 9.869 sa en mening bara att en halveringstjocklek halverar. Nu står det att gammastrålningen
  halveras ungefär för varje decimeter vatten, så åtta meter är omkring 80 halveringar.
- `fysik1-stralning.test.js` har fem nya oberoende räknade fall.
- Regressionstest: ”Fy1 strålning möter materia, andra omgången: 9.865–9.874, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Strålning i medicin (medicinska_metoder), andra omgången, 2026-12-08

Området hade 42 kort på nivå 1–2, varav 23 på nivå 1, de flesta om halveringstid, dos och bilder. Läraren vill inte ha
nivå 3 här. Modulen heter `fy1_medicinska_metoder_2.py`, eftersom `fy1_medicinska_metoder.py` är första omgången
(9.805–9.814).

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.875 | Jodkorn i prostatan (flerval) | 1 | Hög dos i tumören, låg runt om |
| 9.876 | Sterilisering av förpackade sprutor med gammastrålning (flerval) | 1 | Går igenom, inte radioaktiva |
| 9.877 | 60 Gy uppdelat på 2 Gy om dagen (flerval) | 1 | Frisk vävnad hinner reparera |
| 9.878 | Röntgenröret (figur, flerval) | 1 | Bromsstrålning |
| 9.879 | Varför jod till sköldkörteln? (flerval) | 1 | Sköldkörteln tar upp jod |
| 9.880 | Masken vid strålbehandling av halsen (flerval) | 1 | Strålen träffar tumören |
| 9.881 | Råd efter behandling med jod-131 (flerval) | 1 | Gammastrålning når andra |
| 9.882 | Kobolt-60-källan efter 10,6 år | 2 | 8,0 min |
| 9.883 | Molybdengeneratorn byts vid en fjärdedel | 2 | 5,5 dygn |
| 9.884 | Absorberad dos i en sköldkörtel | 2 | 3,0 mGy |

Området har nu 52 kort på nivå 1–2, varav 30 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- I röntgenröret i 9.878 stod plus- och minustecknen först fritt ovanför röret. De står nu i etiketterna ”katod (−)” och
  ”anod (+)”.
- `fysik1-medicinska-metoder-2026-10-21.test.js` räknar korten i området (51 → 61), och `fysik1-partiklar-medicin.test.js`
  har tre nya räknade fall.
- Regressionstest: ”Fy1 medicinska metoder, andra omgången: 9.875–9.884, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 De fyra fundamentala krafterna (fyra_krafterna), tredje omgången, 2026-12-08

Området hade 37 kort på nivå 1–2, varav 20 på nivå 1. Modulen heter `fy1_fyra_krafterna_3.py`. De tidigare omgångarna är
`fy1_fyra_krafterna.py` (9.755–9.764) och `fy1_fyra_krafterna_2.py` (9.795–9.804). Flera kort frågar fortfarande vilken
kraft det handlar om, men med nya sammanhang. Två kort jämför krafterna och ett räknar vilka krafter som verkar på två
partiklar.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.885 | Bindningen i en vattenmolekyl (flerval) | 1 | Elektromagnetisk |
| 9.886 | Kylskåpsmagneten mot hela jordens gravitation (flerval) | 1 | EM är mycket starkare |
| 9.887 | Ett svart hål håller kvar ljuset (flerval) | 1 | Gravitationen |
| 9.888 | Vattendroppen under kranen med två krafter (figur, flerval) | 1 | \(F_1\) EM, \(F_2\) gravitation |
| 9.889 | Elektricitet och magnetism som en kraft (flerval) | 1 | Den elektromagnetiska |
| 9.890 | Norrsken (flerval) | 1 | Elektromagnetisk |
| 9.891 | Klyvningsprodukterna flyger isär (flerval) | 2 | Elektromagnetisk |
| 9.892 | Raketmotorn (flerval) | 2 | Elektromagnetisk |
| 9.893 | Antal krafter som påverkar en proton och en elektron | 2 | 4 och 3 |
| 9.894 | Kvoten elektrisk kraft/gravitation vid dubbelt avstånd (flerval) | 2 | Fortfarande \(10^{36}\) |

Området har nu 47 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- I 9.888 gick pilen \(F_1\) först in i kranen, och pilarna var olika långa fast droppen hänger stilla. Nu börjar båda
  i droppen och är lika långa. SVG-granskningen läste droppens rundade botten (en båge i sökvägen) som en vinkelbåge, så
  botten ritas nu med två kurvor.
- Tre formuleringar i facit och fråga skrevs om: ”tar ut sig själv” (9.887), ”Avståndet tar ut sig” (9.894) och
  ”Alla fyra … påverkar inte alla partiklar” (9.893).
- `fysik1-partiklar-medicin.test.js` har ett nytt räknat fall (9.893).
- Regressionstest: ”Fy1 fyra krafterna, tredje omgången: 9.885–9.894, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Blandat – energi och rörelsemängd (blandat_energi), andra omgången, 2026-12-08

Området hade 32 kort på nivå 1–2, varav 13 på nivå 1, och var det tunnaste i Fy1. Modulen heter
`fy1_blandat_energi_2.py`, eftersom `fy1_blandat_energi.py` är första omgången (5.818–5.827). Elcykelns batteri ligger
i delmomentet Enhetsomvandling och övriga kort i Blandat – energi och rörelsemängd. g = 9,82 m/s².

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 5.828 | Stavhopparens energiomvandlingar (flerval) | 1 | rörelseenergi → elastisk → lägesenergi |
| 5.829 | Tabell över storheter och enheter, en saknas (flerval) | 1 | kg·m/s |
| 5.830 | Elcykelns batteri, 500 Wh i MJ | 1 | 1,8 MJ |
| 5.831 | Effekten ur ett E–t-diagram (figur) | 1 | 30 W |
| 5.832 | Krockkudden (flerval) | 1 | Kraften blir mindre |
| 5.833 | Tyngdkraftens arbete på en bok som faller 0,80 m | 1 | 9,4 J |
| 5.834 | Arbetet när man bär en väska horisontellt (flerval) | 2 | 0 J |
| 5.835 | Bromssträckan vid dubbel fart | 2 | 56 m |
| 5.836 | Pumpen som lyfter 120 kg vatten per minut 8,0 m | 2 | 157 W |
| 5.837 | Skidliften, 300 m backe och 60 m höjd (figur) | 2 | 295 W |

Området har nu 42 kort på nivå 1–2, varav 19 på nivå 1.

Kontroller:
- KaTeX gav först ett fel: ”kg·m/s” inne i `\text{}` i 5.829. Nu skrivs det med `\cdot`. Bankvalidatorn, `konstigt.py`,
  `kvar.py`, breddkontrollen och SVG-granskningen har inga anmärkningar.
- Tabellen i 5.829 listade först bara storheterna. Nu visar den enheterna och ett frågetecken för rörelsemängd. I
  skidliftsfiguren låg en streckad linje under backen utan förklaring, och den är borttagen.
- `fysik1-blandat-energi.test.js` räknar numeriska kort (63 → 69) och kontrollerade slutsvar (106 → 112), och det har sex
  nya oberoende fall. Testet kräver att svarsraden stämmer inom 1 %, så 5.836 och 5.837 svarar med tre siffror.
- Regressionstest: ”Fy1 blandat energi, andra omgången: 5.828–5.837, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Blandat – rörelse och kraft (blandat_kraft), andra omgången, 2026-12-08

Området hade 33 kort på nivå 1–2, varav 14 på nivå 1, och var det tunnaste i Fy1. Många kort handlade om vagnar och
hissar. Modulen heter `fy1_blandat_kraft_2.py`, eftersom `fy1_blandat_kraft.py` är första omgången (4.1367–4.1376).
g = 9,82 m/s².

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 4.1387 | Hunden som drar en pulka, dragkraft och friktion (figur) | 1 | 1,0 m/s² |
| 4.1388 | Bil med konstant fart på motorvägen (flerval) | 1 | drivkraften = motståndskrafterna |
| 4.1389 | Fallskärmshopparens v–t-diagram: när är luftmotståndet lika stort som tyngdkraften? (flerval, figur) | 1 | del B och del D |
| 4.1390 | Godståg på 400 ton som startar | 1 | 100 kN |
| 4.1391 | Hopp från en båt upp på bryggan, Newtons tredje lag (flerval) | 1 | Klara trycker båten bakåt |
| 4.1392 | En tung och en lätt kula släpps samtidigt (flerval) | 1 | samtidigt |
| 4.1393 | Fallskärmshopparens acceleration vid luftmotståndet 250 N | 2 | 6,7 m/s² |
| 4.1394 | Flygplanet på startbanan: 60 m/s efter 900 m | 2 | 120 kN |
| 4.1395 | Bogsering med ett rep som tål 2,5 kN | 2 | 2,0 m/s² |
| 4.1396 | Drivkraften ur ett v–t-diagram, under och efter accelerationen (figur) | 2 | 2 400 N och 400 N |

Området har nu 43 kort på nivå 1–2, varav 20 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:blandat_kraft`, breddkontrollen och SVG-granskningen
  har inga anmärkningar.
- Pulkans pilar fick namnen dragkraft och friktion. Fallskärmskurvan planar nu ut tydligt i del B, och SVG-granskningen
  hittade först att B, C och D krockade med rutnätet. Bokstäverna står nu mellan linjerna och y-axeln har steget 20. Talen i 4.1395
  har hårt mellanslag (2 500 N bröts förut över två rader).
- Flygplanet hade först 70 m/s efter 1 200 m (122,5 kN), men svarsraden 120 kN låg utanför testets 1 %. Med 60 m/s och
  900 m blir a = 2,0 m/s² och F = 120 kN exakt.
- `fysik1-blandade-krafter.test.js` räknar numeriska kort (61 → 67) och kontrollerade slutsvar (109 → 116), och det har
  sex nya oberoende fall. Testet läser nu tal med tusentalsavstånd (`2\,400`) och svar med flera delar utan delkort
  (4.1396).
- Regressionstest: ”Fy1 blandat kraft, andra omgången: 4.1387–4.1396, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Sönderfall (sonderfall), 2026-12-08

Området hade 45 kort på nivå 1–2, varav 25 på nivå 1. Nästan hälften frågade ”Vilket atomnummer får dotterkärnan?” med
ett nytt grundämne. Modulen `tools/mangd_2026_12_04/fy1_sonderfall.py` ger tio kort med nya representationer:
sönderfallsscheman, ett betaspektrum och val av reaktionsformel. Inga konstanter står i texten.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.895 | Moderkärnan till kväve-14 vid beta-minus (flerval) | 1 | kol-14 |
| 9.896 | Gammafotonen i sönderfallsschemat för cesium-137 (figur) | 1 | 0,662 MeV |
| 9.897 | Rätt reaktionsformel för strontium-90 (flerval) | 1 | Sr-90 → Y-90 + e⁻ + antineutrino |
| 9.898 | Positronen vid en PET-undersökning (flerval) | 1 | förintas med en elektron, två gammafotoner |
| 9.899 | Kol-10 har för få neutroner (flerval) | 1 | beta-plus |
| 9.900 | Varför positronen måste vara positiv (flerval) | 1 | laddningen bevaras |
| 9.901 | Varför betaelektronerna får olika energi (flerval, betaspektrum) | 2 | energin delas med en antineutrino |
| 9.902 | Antineutrinons energi ur betaspektrumet för fosfor-32 (figur) | 2 | 1,2 MeV |
| 9.903 | Två gammafotoner i sönderfallsschemat för magnesium-24 (figur) | 2 | 2,75 MeV och 1,37 MeV |
| 9.904 | Röntgenstrålning efter elektroninfångning i järn-55 (flerval) | 2 | en yttre elektron fyller hålet |

Området har nu 55 kort på nivå 1–2, varav 31 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py`, `kvar.py fy1 omr:sonderfall` och breddkontrollen har inga anmärkningar.
- Betaspektrumet fick först ett tätt rutnät som blev för mörkt. Nu har axeln små skalstreck var 0,1 MeV och en punkt
  där kurvan når noll, så att 1,7 MeV går att läsa av.
- Fakta: cesium-137 ger barium-137 på 0,662 MeV, natrium-24 ger magnesium-24 på 4,12 MeV med gammafotonerna 2,75 och
  1,37 MeV, och fosfor-32 har den största betaenergin 1,71 MeV.
- `fysik1-sonderfall.test.js` räknar 9.896, 9.902 och 9.903 oberoende.
- Regressionstest: ”Fy1 sönderfall: 9.895–9.904, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Coulombs lag (coulomb), 2026-12-08

Området hade 49 kort på nivå 1–2 men bara 6 på nivå 1, och de flesta var Coulombs lag med två kulor och omräkning av nC
och cm. Modulen `tools/mangd_2026_12_04/fy1_coulomb.py` ger åtta grundkort på nivå 1 och två på nivå 2, sju med figur.
Inga kondensatorer ingår (användarbeslut). Konstanterna k, e och g står inte i texten.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 8.896 | Tre par av laddade kulor: vilka stöter bort varandra? (flerval, figur) | 1 | par 1 och par 3 |
| 8.897 | Kraftpilar på +2 nC och −6 nC, tre elevers bilder (flerval, figur) | 1 | bild 1, lika långa pilar mot varandra |
| 8.898 | Elektroskopets blad slår ut (flerval, figur) | 1 | samma slags laddning, stöter bort varandra |
| 8.899 | Stöten från dörrhandtaget (flerval) | 1 | laddningen jämnas ut |
| 8.900 | Extra elektroner i en kam med −3,2 nC | 1 | 2,0·10¹⁰ |
| 8.901 | Ballonger som flyttas till tre gånger avståndet | 1 | 0,040 mN |
| 8.902 | Coulombs lag för +2,0 µC och +5,0 µC på 0,30 m (figur) | 1 | 1,0 N |
| 8.903 | Resulterande kraft ur två motriktade pilar (figur) | 1 | 2,0 mN |
| 8.904 | Laddning mellan en positiv och en negativ laddning (figur) | 2 | 6,0·10⁻⁵ N |
| 8.905 | Kula som svävar 5,0 cm ovanför en annan (figur) | 2 | 5,2·10⁻⁸ C |

Området har nu 59 kort på nivå 1–2, varav 14 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn och `kvar.py fy1 omr:coulomb` har inga anmärkningar. `konstigt.py` läser inte upphöjda
  tiopotenser (¹⁰), så svarsraderna i 8.900 och 8.904 skrivs med KaTeX.
- Elektroskopets laddade stav stack först ut ur bilden och nådde inte kulan. I bild 2 i 8.897 gick pilarna in i
  varandra. Breddkontrollen hittade för breda formelrader i 8.904, som nu är delade. I 8.905 står Coulombs lag i
  rubriken där den används.
- Regressionstestet räknar 8.900–8.905 oberoende med k = 8,99·10⁹ och 9,0·10⁹, e = 1,602·10⁻¹⁹ och 1,6·10⁻¹⁹ samt
  g = 9,81 och 9,82: ”Fy1 Coulombs lag: 8.896–8.905, åtta på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Kollisioner (kollisioner), 2026-12-08

Området hade 47 kort på nivå 1–2, varav 17 på nivå 1, och nästan alla hade vagnar, skridskoåkare eller gevär. Modulen
`tools/mangd_2026_12_04/fy1_kollisioner.py` ger tio kort med andra sammanhang och representationer. Den äldre byggaren
för området är `bygg-fy1-energi-kollisioner-2026-12-04.py`.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 5.838 | Vilket fordon har störst rörelsemängd? (tabell, flerval) | 1 | personbilen |
| 5.839 | Stapeldiagram över rörelsemängd före och efter, en stapel saknas (figur) | 1 | 4 kg·m/s |
| 5.840 | Curlingsten som stannar när den träffar en likadan sten | 1 | 2,0 m/s |
| 5.841 | Örnen som griper en fisk vid ytan | 1 | 6,7 m/s |
| 5.842 | Bläckfisken som sprutar vatten bakåt | 1 | 0,50 m/s |
| 5.843 | Stålkula och lerklump mot ett stålgolv (flerval) | 1 | elastisk mot oelastisk stöt |
| 5.844 | Moa kastar en medicinboll bakåt från skateboarden | 2 | 2,4 m/s |
| 5.845 | Är stöten elastisk? Vagnar före och efter (figur, flerval) | 2 | ja, 6,0 J före och efter |
| 5.846 | Rörelseenergin som försvinner när vagnarna fastnar | 2 | 3,0 J |
| 5.847 | Snöboll som fastnar i en mötande pulka (figur) | 2 | 0,57 m/s åt höger |

Området har nu 57 kort på nivå 1–2, varav 23 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn och `konstigt.py` har inga anmärkningar. `kvar.py` flaggade ”vågrätt” i 5.841 och
  5.847, och meningarna är omskrivna.
- I vagnfiguren i 5.845 krockade massetiketterna med kanten och fartetiketterna med pilarna. Vagnarna är högre nu och
  etiketterna står efter pilarna.
- SVG-granskningen hittade att frågetecknet i stapeldiagrammet (5.839) krockade med en stödlinje. Det står nu mellan
  linjerna.
- 5.844 hade först Moa 60 kg och boll 3,0 kg (2,28 m/s), men svarsraden 2,3 låg utanför testets 1 %. Med 55 kg, 5,0 kg
  och 4,0 kg blir svaret 2,4 m/s exakt.
- Kunskapsgymmets rättning godtar 4, 4 kg·m/s, 4 kgm/s och 4 Ns i 5.839.
- `fysik1-kollisioner.test.js` räknar numeriska kort (116 → 123) och kontrollerade slutsvar (158 → 165), och det har
  sju nya oberoende fall.
- Regressionstest: ”Fy1 kollisioner: 5.838–5.847, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 v–t-diagram (vt_diagram), 2026-12-08

Området hade 51 kort på nivå 1–2 men bara 15 på nivå 1. Modulen `tools/mangd_2026_12_04/fy1_vt_diagram.py` ger tio kort,
alla med figur, varav sju på nivå 1. Sammanhangen är nya, och två flerval visar flera små diagram där eleven känner
igen en rörelse.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 3.899 | Fyra små diagram: vilket visar konstant fart? (flerval) | 1 | B |
| 3.900 | Tåget som står stilla, startar och kör jämnt: vilket diagram? (flerval) | 1 | A |
| 3.901 | Resväska på ett rullband, area av rektangel | 1 | 30 m |
| 3.902 | Drönare som lyfter, lutningen | 1 | 2,0 m/s² |
| 3.903 | Kundvagn som rullar och stannar, area av triangel | 1 | 1,8 m |
| 3.904 | Hästens högsta fart: hur länge? | 1 | 20 s |
| 3.905 | Två löpare: vem accelererar mest? (flerval) | 1 | A |
| 3.906 | Tunnelbana mellan två stationer, tre delytor | 2 | 640 m |
| 3.907 | Sprinterns medelfart ur arean | 2 | 8,3 m/s |
| 3.908 | Flygplan som taxar, farten i km/h | 2 | 0,50 m/s² |

Området har nu 61 kort på nivå 1–2, varav 22 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:vt_diagram` har inga anmärkningar. Breddkontrollen
  hittade två formler på samma rad i 3.905, som nu står på var sin rad.
- Flygplanets 36 km/h låg först mellan stödlinjerna. Axeln har nu steget 12 km/h.
- SVG-granskningen hittade att etiketten B i 3.905 krockade med en stödlinje. Den står nu mellan linjerna.
- `fysik1-kapitel3.test.js` räknar de sju numeriska korten oberoende (49 → 56 för vt_diagram).
- Regressionstest: ”Fy1 v–t-diagram: 3.899–3.908, sju på nivå 1 och tre på nivå 2, alla med figur (2026-12-08)”.

## Fy1 Blandat – energi och rörelsemängd (blandat_energi), tredje omgången, 2026-12-08

Området hade 42 kort på nivå 1–2, det lägsta i Fy1. Modulen `tools/mangd_2026_12_04/fy1_blandat_energi_3.py` ger tio kort,
sex på nivå 1 och fyra på nivå 2. Sammanhangen skiljer sig från de två tidigare omgångarna (5.818–5.837), och
representationerna är två tabeller, ett p–t-diagram och två ritade situationer.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 5.848 | Rutschkana: energitabell, rörelseenergin en bit ned | 1 | 420 J |
| 5.849 | LED-lampans verkningsgrad | 1 | 40 % |
| 5.850 | Fyra föremål i en tabell: störst rörelsemängd (flerval) | 1 | lastbilen |
| 5.851 | Elbil som laddas, energi i kWh | 1 | 44 kWh |
| 5.852 | Impulsen från en modellraketmotor | 1 | 18 N·s |
| 5.853 | Cykel som bromsar: vad blir rörelseenergin? (flerval) | 1 | inre energi |
| 5.854 | Stuntperson som hoppar ned på en madrass (figur) | 2 | 14 m/s |
| 5.855 | Resulterande kraft ur ett p–t-diagram | 2 | 2,0 N |
| 5.856 | Gunga: hur högt över lägsta punkten (figur) | 2 | 0,81 m |
| 5.857 | Boll som kastas uppåt från en balkong | 2 | 4,8 m |

Området har nu 52 kort på nivå 1–2, varav 25 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:blandat_energi` har inga anmärkningar.
- Etiketten ”vänder” i gungfiguren låg först på repet och står nu till vänster om sätet. SVG-granskningen hittade att
  ”12 m” i stuntfiguren låg delvis utanför bilden (huset är flyttat åt höger) och tolkade gungans bana som en vinkelbåge
  (banan ritas nu som en streckad polylinje). Testsviten har samma 61 kända fel som före omgången.
- Självrättningen i Kunskapsgymmet godkänner bland annat 40 %, 18 N·s, 18 Ns, 44 kWh, 0,81 m och 81 cm.
- `fysik1-blandat-energi.test.js` räknar de åtta numeriska korten oberoende (69 → 77 uppgifter, 112 → 120 svarsrader).
- Regressionstest: ”Fy1 blandat energi, tredje omgången: 5.848–5.857, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Elektrisk potential (potential), 2026-12-08

Området hade 52 kort på nivå 1–2 men bara 19 på nivå 1. De flesta räknade \(W=qU\) eller elektronvolt utan figur, och
potentialvandring i kretsar fanns nästan bara på nivå 2. Modulen `tools/mangd_2026_12_04/fy1_potential.py` ger tio kort,
sju på nivå 1 och tre på nivå 2. Sju har en kretsfigur eller ett diagram och ett har en tabell. Kondensatorer används inte.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 8.906 | Två lika resistorer, minuspolen jordad: potentialen mitt emellan (figur) | 1 | 6,0 V |
| 8.907 | Potentialen längs en ledning utan resistans (figur) | 1 | 9,0 V |
| 8.908 | Lampa och resistor: punkten med lägst potential (flerval, figur) | 1 | punkten C |
| 8.909 | Potentialskala med A på +5 V och B på −3 V (figur) | 1 | 8,0 V |
| 8.910 | Vad jordning betyder (flerval) | 1 | nollnivå, 0 V |
| 8.911 | Samma potential i båda ändarna: ingen ström (flerval) | 1 | nej |
| 8.912 | Tabell över potentialer: störst spänning (flerval) | 1 | mellan B och C |
| 8.913 | Tre resistorer, potentialen efter två av dem (figur) | 2 | 6,0 V |
| 8.914 | Pluspolen jordad: negativ potential mitt emellan (figur) | 2 | −4,5 V |
| 8.915 | Potentialen ett varv runt kretsen: resistansen R₂ (diagram) | 2 | 40 Ω |

Området har nu 62 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:potential` har inga anmärkningar.
- Potentialskalan i 8.909 blev för stor i den första versionen och jordsymbolen i 8.914 låg för nära batteriets etikett.
  Båda är omritade. Tabellen i 8.912 står lodrätt så att värdena inte trängs.
- Självrättningen i Kunskapsgymmet godkänner −4,5 V både med bindestreck (-4,5) och med minustecken (−4,5 V), men inte 4,5. I 8.915 godtas
  40 Ω, 40 ohm och 0,04 kΩ.
- `fysik1-elektricitet.test.js` räknar de sex numeriska korten oberoende. SVG-granskningen har inga anmärkningar, och
  testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 potential: 8.906–8.915, sju på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Newtons första lag (newton1), andra omgången, 2026-12-08

Området hade 53 kort på nivå 1–2 men bara 16 på nivå 1. Modulen `tools/mangd_2026_12_04/fy1_newton1_2.py` ger tio kort,
sex på nivå 1 och fyra på nivå 2, med andra sammanhang än första omgången (4.1150–4.1159). Fem kort har en figur med
kraftpilar och ett har en tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 4.1397 | Heliumballong i ett snöre (figur) | 1 | 0,18 N |
| 4.1398 | Kälke med fyra krafter (figur) | 1 | 20 N åt höger |
| 4.1399 | Rymdsond med avstängda motorer (flerval) | 1 | farten är konstant |
| 4.1400 | Passagerare i en buss som bromsar (flerval) | 1 | fortsätter framåt |
| 4.1401 | Cyklist med luftmotstånd och rullmotstånd | 1 | 33 N |
| 4.1402 | Tabell över krafter: vilka kan ha konstant hastighet? (flerval) | 1 | bilen och segelbåten |
| 4.1403 | Gatlykta i två vajrar med 120° mellan sig (figur) | 2 | 39 N |
| 4.1404 | Låda som dras med ett snett rep (figur) | 2 | 69 N |
| 4.1405 | Varmluftsballong som sjunker med konstant fart | 2 | 330 N |
| 4.1406 | Bil som drar två släp, krafterna i kopplingarna (figur) | 2 | 700 N och 300 N |

Området har nu 63 kort på nivå 1–2, varav 22 på nivå 1.

Kontroller:
- `konstigt.py` hittade att `rättSvar` i 4.1403 först räknades med cos 30°, medan figur och facit har 60° mot lodlinjen.
  Svaret är nu 39 N i både facit och självrättning. `kvar.py` flaggade ”Snöret är lodrätt.” i 4.1397, som är borttaget
  eftersom figuren visar snöret.
- `fysik1-prosa.test.js` saknade en formel i rubrikerna i 4.1398. Rubriken visar nu \(F_{\text{res}}=F_1-F_2\).
- KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar. Vajrarna i gatlyktsfiguren når nu fram till husväggarna.
- SVG-granskningen läste de två halvbågarna (60° mot den streckade lodlinjen) som en ofullständig båge för vinkeln mellan
  vajrarna. Figuren visar nu en båge med 120° mellan vajrarna, och facit har ett eget steg som delar vinkeln mitt itu.
  Granskningen är därefter ren, och testsviten har samma 61 kända fel som före omgången.
- Självrättningen godkänner 39 N (inte 23), 0,18 N, 330 N, 0,33 kN och båda fälten i 4.1406 (700 N och 300 N).
- `fysik1-kapitel4.test.js` räknar de sju numeriska korten oberoende.
- Regressionstest: ”Fy1 newton1, andra omgången: 4.1397–4.1406, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Fjädrar och Hookes lag (fjadrar), 2026-12-08

Området hade 52 kort på nivå 1–2 men bara 18 på nivå 1, och de flesta räknade \(F=kx\) med en given fjäderkonstant.
Modulen `tools/mangd_2026_12_04/fy1_fjadrar.py` ger tio kort, sex på nivå 1 och fyra på nivå 2. Tre har en figur eller ett
diagram och ett har en tabell.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 4.1407 | Mätserie i en tabell: förlängningen med 500 g | 1 | 10 cm |
| 4.1408 | Diagram där Hookes lag slutar gälla | 1 | 6 cm |
| 4.1409 | Stötdämparfjäder, 30 kN/m | 1 | 600 N |
| 4.1410 | Tre fjädrar med samma vikt: störst fjäderkonstant (flerval, figur) | 1 | fjäder A |
| 4.1411 | Fjäderkonstant i N/cm omräknad till N/m | 1 | 25 N/m |
| 4.1412 | Två fjädrar med samma kraft: förhållandet mellan k | 1 | 2 |
| 4.1413 | Bungeelina efter hoppet | 2 | 4,9 m |
| 4.1414 | Fjäder som klipps på mitten | 2 | 400 N/m |
| 4.1415 | Fjäderns hela längd mot kraften: obelastad längd och k (diagram) | 2 | 12 cm och 50 N/m |
| 4.1416 | Bil på fyra fjädrar | 2 | 0,12 m |

Området har nu 62 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel och bankvalidatorn har inga anmärkningar. `kvar.py` flaggade ”en vikt på 500 g”, som nu är ”en vikt
  med massan 500 g”. `fysik1-prosa.test.js` saknade en formel i rubrikerna i 4.1411, som nu har \(k=\dfrac{F}{x}\).
- I figuren med tre fjädrar korsade en streckad linje för obelastad längd etiketterna. Den är borttagen, eftersom texten
  säger att fjädrarna är lika långa obelastade. Tabellen i 4.1407 står lodrätt.
- Självrättningen godkänner 10 cm och 0,10 m, 0,12 m och 12 cm, 25 N/m och båda fälten i 4.1415 (12 cm, 50 N/m och
  0,5 N/cm). ”2 gånger” underkändes i 4.1412, som därför har `kgInstruktion` ”Svara med ett tal.”.
- `fysik1-kapitel4.test.js` räknar de nio numeriska korten oberoende (60 → 69). SVG-granskningen har inga anmärkningar,
  och testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 fjädrar: 4.1407–4.1416, sex på nivå 1 och fyra på nivå 2 (2026-12-08)”.

## Fy1 Rörelse med konstant acceleration (konstacc), 2026-12-08

Området hade 67 kort på nivå 1–2 men bara 5 på nivå 1, det lägsta i Fy1. Modulen `tools/mangd_2026_12_04/fy1_konstacc.py`
ger tio kort, nio på nivå 1 och ett på nivå 2. Nivå 1 är ett steg med en formel. Facit följer
`agent/FY1_KONSTACC_FACIT_2026-11-04.md`: givet och sökt på egna rader (med vald positiv riktning där tecknet spelar roll),
formeln i en rubrik, insättning och en svarsrad. Ingen uppgift leder till en andragradsekvation. Två kort har en tabell.
Övriga kort är korta textuppgifter med ett tal att räkna fram, och där tillför en figur inget.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 3.909 | Elsparkcykel som startar | \(v=v_0+at\) | 1 | 6,0 m/s |
| 3.910 | Pendeltåg som lämnar en station | \(v=v_0+at\) | 1 | 0,30 m/s² |
| 3.911 | Kula i en lutande ränna | sträckformeln | 1 | 4,0 m |
| 3.912 | Sten som släpps i en brunn | sträckformeln | 1 | 11 m |
| 3.913 | Boll som kastas uppåt: tid till högsta punkten | \(v=v_0+at\) | 1 | 0,50 s |
| 3.914 | Hiss som startar | tidlösa formeln | 1 | 2,5 m |
| 3.915 | Tabell över en vagns fart | \(v=v_0+at\) | 1 | 0,40 m/s² |
| 3.916 | Dubbelt så lång tid: hur lång sträcka? (flerval) | sträckformeln | 1 | fyra gånger så lång |
| 3.917 | Flygplan som landar | medelhastighet | 1 | 1 225 m |
| 3.918 | Bil som bromsar från 72 km/h | tidlösa formeln | 2 | 33 m |

Området har nu 77 kort på nivå 1–2, varav 14 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:konstacc` har inga anmärkningar.
- Flervalet i 3.916 hade först alternativen ”4s” och ”2s”, som kan läsas som sekunder. De är nu skrivna i ord.
- Självrättningen godkänner bland annat 0,30 m/s^2, 0,5 s, 1,2 km och 1200 m, 33 m och 11 m.
- `fysik1-kapitel3.test.js` räknar de nio numeriska korten oberoende (109 → 118), och `fysik1-konstacc-facit-2026-11-04.test.js`
  räknar 147 kort i området, alla med steglista och formelrubrik.
- Regressionstest: ”Fy1 konstacc: 3.909–3.918, nio på nivå 1 och ett på nivå 2 (2026-12-08)”.
- SVG-granskningen har inga anmärkningar på de nya figurerna, och testsviten har samma 61 kända fel som före omgången.

## Fy1 Elektriskt fält (falt), andra omgången, 2026-12-08

Området hade 12 kort på nivå 1, näst lägst i Fy1. Modulen `tools/mangd_2026_12_04/fy1_falt_2.py` ger elva kort, nio på
nivå 1 och två på nivå 2, i alla fyra delmomenten. Sammanhangen skiljer sig från första omgången (8.886–8.895). Inga
konstanter står i frågorna (elektronens laddning slås upp), och inga uppgifter handlar om kondensatorer. Alla kort utom
tabellkortet har en figur.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.916 | Plattorna i en bläckstråleskrivare | \(E=U/d\) | 1 | \(2{,}0\cdot10^5\) V/m |
| 8.917 | Plattavståndet ur en mättabell | \(d=U/E\) | 1 | 0,040 m |
| 8.918 | Graf över kraft mot laddning | \(E=F/Q\) | 2 | 3000 N/C |
| 8.919 | Spindel som svävar i luftens fält | \(F=QE\) | 1 | \(2{,}4\cdot10^{-7}\) N |
| 8.920 | Fältets riktning nära en negativ laddning (flerval) | fältets riktning | 1 | pil A, mot laddningen |
| 8.921 | Fältet mitt emellan två lika laddningar (flerval) | \(E=kQ/r^2\) | 2 | noll |
| 8.922 | Alfapartikel jämfört med proton | \(F=QE\) | 1 | \(8{,}0\cdot10^{-15}\) N |
| 8.923 | Såpbubbla som svävar mellan plattor (flerval) | \(\vec F=Q\vec E\) | 1 | negativt laddad |
| 8.924 | Elektronerna i ett röntgenrör | \(F=QE\) | 1 | \(3{,}2\cdot10^{-13}\) N |
| 8.925 | Fältet i en nervcells membran | \(E=U/d\) | 1 | \(1{,}0\cdot10^7\) V/m |
| 8.926 | Fältet när testladdningen tas bort (flerval) | \(E=F/Q\) | 1 | finns kvar, lika starkt |

Området har nu 75 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:falt` har inga anmärkningar.
- Facitraden i 8.924 var för bred för mobil och är nu delad på två rader.
- Byggverktygets `tolerans` är absolut. De små svaren (8.919, 8.922, 8.924) har därför en tolerans som är liten jämfört
  med svaret, så att till exempel 0 eller \(2{,}4\cdot10^{-6}\) underkänns. I 8.924 godkänns både \(e=1{,}602\cdot10^{-19}\) och
  \(1{,}6\cdot10^{-19}\) C.
- Självrättningen godkänner bland annat 200 kV/m, 4,0 cm och 0,04, 3 kN/C, 2,4e-7 och \(1{,}0\cdot10^7\) V/m.
- SVG-granskningen läste en glansbåge på såpbubblan i 8.923 som en vinkelbåge. Glansen är nu en liten prick, och granskningen
  har inga anmärkningar. Testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 elektriskt fält: 8.916–8.926, nio på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Densitet (densitet), 2026-12-08

Området hade 73 kort på nivå 1–2 men bara 15 på nivå 1, och många av dem var samma mening med nya tal. Modulen
`tools/mangd_2026_12_04/fy1_densitet.py` ger elva kort, nio på nivå 1 och två på nivå 2, i alla fem delmomenten. Facit har
givet och sökt, formeln \(\rho=m/V\) i en rubrik och en svarsrad. Vattnets densitet i 2.410 står bara i `kgInstruktion`.
Alla kort utom tabellkortet har en figur.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 2.401 | Guldtacka | \(\rho=m/V\) | 1 | 19 g/cm³ |
| 2.402 | Isbit | \(\rho=m/V\) | 1 | 0,92 g/cm³ |
| 2.403 | Vätskor i skikt (flerval) | densitet och läge | 1 | vätskan längst ned |
| 2.404 | Två material i ett m–V-diagram (flerval) | lutningen | 1 | material A |
| 2.405 | Diskmedel, mättabell | \(\rho=m/V\) | 1 | 1,04 g/cm³ |
| 2.406 | Sockerbit | \(V=lbh\), \(\rho=m/V\) | 2 | 1,6 g/cm³ |
| 2.407 | Fartyg av stål som flyter (flerval) | medeldensitet | 1 | luften inuti |
| 2.408 | Hammare av järn och trä | medeldensitet | 2 | 2,3 g/cm³ |
| 2.409 | Betongblock på en gata | \(\rho=m/V\) | 1 | 2400 kg/m³ |
| 2.410 | Vattnet i ett akvarium | \(m=\rho V\) | 1 | 60 kg |
| 2.411 | Luften i en varmluftsballong (flerval) | \(\rho=m/V\) | 1 | densiteten minskar |

Området har nu 84 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:densitet` har inga anmärkningar på de nya korten.
- Figurtexten ”m = … V = …” var först en textrad med flera mellanslag, som SVG slår ihop. Massan och volymen står nu var för sig.
  Felalternativet ”Luften får negativ densitet” i 2.411 var orimligt och är utbytt mot ”Densiteten blir noll”.
- Självrättningen godkänner bland annat 19,2, 19 230 kg/m³, 920 kg/m³, 1,0 g/cm3, 2,30 och 2,4 g/cm³ (i 2.409) och 60 000 g.
- `fysik1-densitet-facit-2026-11-04.test.js` räknar nu 204 kort i området (193 → 204), alla med steglista och slutsvar.
- SVG-granskningen hittade tre etiketter som krockade med linjer: ”A” i diagrammet i 2.404 (rutnätslinjen vid 80 g),
  ”1,5 cm” i 2.406 (sockerbitens kant) och ”luft” i 2.407 (vattenlinjen). De är flyttade, och granskningen har inga
  anmärkningar. Testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 densitet: 2.401–2.411, nio på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Resistans och Ohms lag (kretsar), andra omgången, 2026-12-08

Området hade 15 kort på nivå 1. Modulen `tools/mangd_2026_12_04/fy1_kretsar_2.py` ger nio kort, sex på nivå 1 och tre på
nivå 2, i båda delmomenten. Sammanhangen skiljer sig från första omgången (8.876–8.885). Resistiviteterna står bara i
`kgInstruktion`. Inga kort handlar om kondensatorer. Sju kort har en figur. Tabellkortet och flervalet om koppar och järn
har ingen, eftersom en bild inte tillför något där.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.927 | Värmetråden i en brödrost | \(U=RI\) | 1 | 230 V |
| 8.928 | Glödlampa i en mättabell | \(R=U/I\) | 1 | 24 Ω |
| 8.929 | Spänningen tredubblas (flerval) | \(I=U/R\) | 1 | tre gånger så stor ström |
| 8.930 | Akvarievärmare | \(R=U/I\) | 1 | 1,0 kΩ |
| 8.931 | Glödlampans I–U-graf (flerval) | \(R=U/I\) i två punkter | 2 | resistansen ökar |
| 8.932 | Tre gånger så lång tråd | \(R=\rho l/A\) | 1 | 6,0 Ω |
| 8.933 | Tråd med dubbla diametern | \(A=\pi d^2/4\), \(R=\rho l/A\) | 2 | 2,0 Ω |
| 8.934 | Ledningen till ett vägguttag | \(R=\rho l/A\) | 2 | 0,082 Ω |
| 8.935 | Varför elledningar är av koppar (flerval) | \(R=\rho l/A\) | 1 | lägre resistivitet |

Området har nu 74 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:kretsar` har inga anmärkningar på de nya korten.
- Längden *l* i 8.932 såg ut som ett stort I i Arial. Storhetsbeteckningarna i figurerna står nu i kursiv antikva.
- Självrättningen godkänner bland annat 229,6, 0,23 kV, 24 ohm, 1045 och 1,0 kΩ, 82 mΩ och \(8{,}2\cdot10^{-2}\).
- SVG-granskningen hittade två krockar: strömmen ”I = 0,22 A” låg på sladden i 8.930, och axelnamnet ”U (V)” överlappade
  skalsiffran 12 i 8.931. Båda är flyttade, och granskningen har inga anmärkningar. Testsviten har samma 61 kända fel som
  före omgången.
- Regressionstest: ”Fy1 kretsar: 8.927–8.935, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Coulombs lag (coulomb), andra omgången, 2026-12-08

Området hade 14 kort på nivå 1, lägst i Fy1 tillsammans med konstacc. Modulen `tools/mangd_2026_12_04/fy1_coulomb_2.py`
ger nio kort, sju på nivå 1 och två på nivå 2, i de tre stora delmomenten. Sammanhangen skiljer sig från första omgången
(8.896–8.905). Konstanterna k och e står inte i frågorna. Fem kort har en figur. Tabellkortet och tre flerval om begrepp
har ingen, eftersom en bild inte tillför något där.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.936 | Den ena laddningen fördubblas | Coulombs lag | 1 | 0,48 N |
| 8.937 | Båda laddningarna halveras (flerval) | Coulombs lag | 2 | en fjärdedel |
| 8.938 | Protonen och elektronen i en väteatom | Coulombs lag | 1 | \(8{,}2\cdot10^{-8}\) N |
| 8.939 | Ballongen och metallskeden (flerval) | ledare och isolatorer | 1 | metallen leder bort laddningen |
| 8.940 | Ballongen som fastnar på väggen (flerval) | influens | 1 | positiv laddning närmast |
| 8.941 | Två kulor med olika tecken nuddar varandra | \(Q_1+Q_2=2Q\) | 1 | +3,0 nC |
| 8.942 | Laddning mellan +Q och −Q (flerval) | \(F_\text{tot}=F_1+F_2\) | 1 | åt höger |
| 8.943 | Kraften ur en mättabell | \(F\sim1/r^2\) | 2 | 0,30 N |
| 8.944 | Vad kraften inte beror på (flerval) | Coulombs lag | 1 | kulornas massor |

Området har nu 68 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:coulomb` har inga anmärkningar.
- Influensbilden i 8.940 visade först både plus och minus på väggens sida närmast ballongen. Nu står plus närmast och
  minus längst bort.
- 8.938 underkände först 8,19·10⁻⁸ N, som är svaret med e = 1,60·10⁻¹⁹ C. Kunskapsgymmet jämför ett svar med fler
  siffror än facit mot facits egen precision, så `rättSvar` lagras nu avrundat som 8,2·10⁻⁸. Då godtas 8,19, 8,21 och
  8,214, men inte 8,1 eller 8,3.
- Självrättningen godkänner bland annat 480 mN, +3 nC, \(3\cdot10^{-9}\) C och 300 mN, och underkänner −3 nC.
- SVG-granskningen har inga anmärkningar, och testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 Coulombs lag: 8.936–8.944, sju på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Rörelseenergi och energiprincipen (rorelseenergi), 2026-12-08

Området hade 17 kort på nivå 1, och nästan alla var en insättning i \(E_k=mv^2/2\). Modulen
`tools/mangd_2026_12_04/fy1_rorelseenergi.py` ger nio kort, sju på nivå 1 och två på nivå 2, fördelade på alla tre
delmomenten. Facit har givet och sökt, formeln i en rubrik och en svarsrad. Tyngdfaktorn g står bara i facit. Sju kort
har en figur. Tabellkortet och bilen som kör dubbelt så fort har ingen, eftersom en bild inte tillför något där.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 5.858 | Skateboardåkare i en ramp | energiprincipen | 1 | 500 J |
| 5.859 | Arbetet för att dra igång en kälke | \(W=\Delta E_k\) | 1 | 80 J |
| 5.860 | Rörelseenergin ur en v–t-graf | \(E_k=mv^2/2\) | 1 | 9,0 J |
| 5.861 | Vilket av fyra föremål har störst \(E_k\) (tabell, flerval) | \(E_k=mv^2/2\) | 2 | fotbollen |
| 5.862 | Bilen som kör dubbelt så fort | \(E_k\sim v^2\) | 1 | 480 kJ |
| 5.863 | Berg-och-dalbana | \(E_p=mgh\) | 1 | 98 kJ |
| 5.864 | Kälke nedför en backe (stapeldiagram) | energiprincipen | 1 | 300 J |
| 5.865 | Hur högt en vagn rullar upp | \(mgh=E_k\) | 2 | 1,2 m |
| 5.866 | Grafen för \(E_k\) mot fart (flerval) | \(E_k\sim v^2\) | 1 | graf B |

Området har nu 70 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:rorelseenergi` har inga anmärkningar på de nya korten.
- I renderingen pekade kälkens rep bakåt, etiketten vid B låg på rampen, höjdmåttet ”20 m” hamnade utanför bilden och
  tabellen visade 4 och 8 i stället för 4,0 och 8,0. Allt är rättat.
- I 5.863 prövades att lagra facit avrundat (98 000 J) för att också godta g = 9,81 N/kg. Kunskapsgymmet behandlar ett
  heltalsfacit strängare, så då underkändes 98 200 J. Facit är därför det exakta värdet med g = 9,82 N/kg, som i övriga
  energikort. Självrättningen godkänner 98 kJ, 98 200 J och \(9{,}8\cdot10^4\).
- `fysik1-rorelseenergi.test.js` räknar de sju numeriska korten oberoende (121 → 128 uppgifter, 231 → 238 slutsvar).
- SVG-granskningen har inga anmärkningar, och testsviten har samma 61 kända fel som före omgången.
- Regressionstest: ”Fy1 rörelseenergi: 5.858–5.866, sju på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Acceleration (acceleration), andra omgången, 2026-12-08

Området hade 17 kort på nivå 1. Modulen `tools/mangd_2026_12_04/fy1_acceleration_2.py` ger nio kort, sju på nivå 1 och två
på nivå 2, i båda delmomenten. Sammanhangen skiljer sig från första omgången (3.889–3.898). Facit följer
`agent/FY1_KONSTACC_FACIT_2026-11-04.md`: givet och sökt på egna rader, formeln i en rubrik och en svarsrad. Fyra kort har en
figur. Övriga är korta textuppgifter med ett tal att räkna fram, och där tillför en bild inget.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 3.919 | Cyklist, v–t-graf | \(a=\Delta v/\Delta t\) | 1 | 1,5 m/s² |
| 3.920 | Bob som skjuts iväg | \(a=\Delta v/\Delta t\) | 1 | 2,5 m/s² |
| 3.921 | Motorbåt som ökar farten | \(v=v_0+at\) | 1 | 6,0 m/s |
| 3.922 | Tunnelbanetåg som startar | \(v=v_0+at\) | 1 | 15 s |
| 3.923 | Accelerationen noll (flerval) | \(a=\Delta v/\Delta t\) | 1 | samma fart hela tiden |
| 3.924 | Tre v–t-grafer (flerval) | lutningen | 1 | föremålet B |
| 3.925 | Elbil från 0 till 100 km/h | \(a=\Delta v/\Delta t\) | 2 | 6,9 m/s² |
| 3.926 | Sten som släpps från en bro | \(v=v_0+at\) | 1 | 1,5 s |
| 3.927 | Boll som rullar uppför och stannar | \(v=v_0+at\) | 2 | −2,0 m/s² |

Området har nu 66 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:acceleration` har inga anmärkningar på de nya korten.
- Byggspärren stoppade ”från vila” i figurbeskrivningen i 3.926. 3.927 hade först ”Positiv riktning är uppför backen” och
  ”Hur stor är …” med ett negativt svar. Texten är nu ”Hastigheter uppför backen räknas positiva” och ”Vilken acceleration
  har bollen?”, som i 3.896.
- 3.926 lagras med tre värdesiffror (1,53 s), så att både 1,527 (g = 9,82) och 1,529 (g = 9,81) godtas.
- `fysik1-kapitel3.test.js` räknar de sju numeriska korten oberoende (65 → 72).
- SVG-granskningen fann först textkrockar i 3.924 (etiketterna A och C låg på rutnätslinjer) och 3.927 (”uppför räknas +” på den streckade linjen). Etiketterna flyttades och SVG-granskningen är nu ren för 3.919–3.927. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 acceleration: 3.919–3.927, sju på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Newtons andra lag (newton2), 2026-12-08

Området hade 18 kort på nivå 1, och nästan alla var en insättning i \(F=ma\) med en text som började ”En … med massan …”.
Modulen `tools/mangd_2026_12_04/fy1_newton2.py` ger åtta kort, sex på nivå 1 och två på nivå 2, i alla fyra delmomenten.
Korten har andra representationer: en a–F-graf, en v–t-graf, kraftpilar i figur och två flerval om vad den resulterande kraften
betyder. Alla kort har en figur. Facit följer `agent/FACITMALL.md`: givet och sökt, Newtons andra lag i en rubrik och en svarsrad.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 4.1417 | Vagnens massa ur en a–F-graf | \(m=F_\text{res}/a\) | 1 | 4,0 kg |
| 4.1418 | Låda som dras över ett golv med friktion | \(F_\text{res}=ma\) | 1 | 4,0 m/s² |
| 4.1419 | Drivande kraft på en bil med motstånd | \(F_\text{res}=ma\) | 2 | 2000 N |
| 4.1420 | Fallskärmshoppare, krafterna lika stora (flerval) | \(F_\text{res}=0\Rightarrow a=0\) | 1 | konstant fart |
| 4.1421 | Hiss som startar uppåt (flerval) | \(F_\text{res}=ma\) | 1 | linan drar mer än tyngdkraften |
| 4.1422 | Två kopplade vagnar | \(F_\text{res}=ma\) | 1 | 2,0 m/s² |
| 4.1423 | Resulterande kraft ur en v–t-graf | \(a=\Delta v/\Delta t\), \(F_\text{res}=ma\) | 2 | 0,75 N |
| 4.1424 | Curlingsten som bromsas av friktionen | \(F_\text{res}=ma\) | 1 | 0,20 m/s² |

Området har nu 91 kort på nivå 1–2, varav 24 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:newton2` har inga anmärkningar på de nya korten.
- Självrättningen prövades i Kunskapsgymmet: till exempel godtas ”2,0 kN” i 4.1419 och ”0,8” i 4.1423, medan ”1200” och ”−0,2” underkänns.
- `fysik1-newton2.test.js` räknar de fem numeriska korten oberoende (149 → 154). Testet räknar nu bara numeriska svar, så att
  flervalens textsvar inte kommer med.
- SVG-granskningen har inga anmärkningar på 4.1417–4.1424. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 Newtons andra lag: 4.1417–4.1424, sex på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 s–t-diagram (st_diagram), andra omgången, 2026-12-08

Området hade 18 kort på nivå 1. Modulen `tools/mangd_2026_12_04/fy1_st_diagram_2.py` ger nio kort, sex på nivå 1 och tre på
nivå 2, med andra sammanhang än första omgången (3.879–3.886). Delmomentet ”Lutning och area i rörelsediagram” hade bara åtta
kort och får två kort där sträckan är arean under en v–t-graf. Alla kort har en figur. Facit följer `agent/FACITMALL.md`.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 3.928 | Robotdammsugare | \(v=\Delta s/\Delta t\) | 1 | 0,30 m/s |
| 3.929 | Simmare som vänder i bassängen | \(v=\Delta s/\Delta t\) | 1 | 1,0 m/s |
| 3.930 | Hund som springer tillbaka till sin ägare | avläsning | 1 | 6,0 m |
| 3.931 | Vandrare som startar 2 km från parkeringen | \(v=\Delta s/\Delta t\) | 1 | 4,0 km/h |
| 3.932 | Bil som kör om en annan | skärningspunkt | 1 | 12 s |
| 3.933 | Tåg som bromsar in (flerval) | lutningen minskar | 2 | diagram B |
| 3.934 | Budcyklist med paus, medelfart | \(v_m=\Delta s/\Delta t\) | 2 | 3,6 m/s |
| 3.935 | Cyklist, rektangel under v–t-graf | \(s=vt\) | 1 | 100 m |
| 3.936 | Bil som startar, triangel under v–t-graf | \(s=bh/2\) | 2 | 36 m |

Området har nu 62 kort på nivå 1–2, varav 24 på nivå 1, och delmomentet om lutning och area har tio kort.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:st_diagram` har inga anmärkningar på de nya korten.
- Vandrarens fråga skrevs om till ”Hur många kilometer i timmen går vandraren?” (som bussen i 3.885) i stället för en
  svarsinstruktion, och inledningen förenklades. Bilkortets kontroll visar nu farterna som lutningar.
- Självrättningen prövades: ”4” och ”4,0 km/h” godtas i 3.931, ”3,6” och ”3,57” i 3.934, medan 8/1,5 ≈ 5,3 underkänns.
- `fysik1-kapitel3.test.js` räknar de åtta numeriska korten oberoende (47 → 55).
- SVG-granskningen har inga anmärkningar på 3.928–3.936. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 s–t-diagram: 3.928–3.936, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Kraftmoment och jämvikt (moment), 2026-12-08

Området hade 19 kort på nivå 1, men bara ett i ”Stödkrafter och balkar” och tre i ”Tyngdpunkt och tippning”. Modulen
`tools/mangd_2026_12_04/fy1_moment.py` ger nio kort, sex på nivå 1 och tre på nivå 2, i alla fyra delmomenten. Alla kort har
en figur med skalenliga avstånd. Facit följer `agent/FACITMALL.md` med momentjämvikten skriven som
\(\sum M_\text{medurs}=\sum M_\text{moturs}\), som i områdets övriga facit.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 4.1425 | Parkbänk med två personer | \(F_\text{upp}=F_\text{ned}\) | 1 | 1600 N |
| 4.1426 | Katt på en bräda mellan två stolar (flerval) | momentjämvikt | 1 | den vänstra stolen |
| 4.1427 | Hammarens tyngdpunkt (flerval) | balanspunkt | 1 | punkten C |
| 4.1428 | Skottkärra med last | momentjämvikt | 1 | 200 N |
| 4.1429 | Mobil i taket | momentjämvikt | 1 | 0,20 N |
| 4.1430 | Parkeringsbom | \(M=F\cdot l\) | 1 | 240 Nm |
| 4.1431 | Skiftnyckel som dras snett | \(M=F\cdot l\), vinkelrät momentarm | 2 | 10 Nm |
| 4.1432 | Hantel med 2,0 kg och 6,0 kg | momentjämvikt | 2 | 0,10 m |
| 4.1433 | Planka med en låda nära ena stödet | momentjämvikt | 2 | 100 N |

Området har nu 61 kort på nivå 1–2, varav 25 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn och `konstigt.py` har inga anmärkningar. `kvar.py` flaggade först ”sammanlagd”,
  ”vågrätt” och ”en vikt på 2,0 kg”, som skrevs om (”tillsammans”, ”i balans”, ”Vikten … har massan 2,0 kg”).
- Skiftnyckelns kraft ritades först i en vinkel som gav 0,26 m i stället för 0,20 m. Kraftens riktning räknades om så att det
  vinkelräta avståndet i figuren är exakt 2/3 av nyckelns längd. Skottkärrans last och lådan på plankan flyttades så att
  avstånden stämmer med skalan.
- Parkeringsbommens tyngd är 160 N så att svaret blir 240 Nm, ett tal som går att avrunda till två värdesiffror.
- Självrättningen prövades: ”2,4·10^2 Nm”, ”10 cm” och ”1,6 kN” godtas, medan 480 Nm (hela bommen som momentarm) underkänns.
- `fysik1-moment.test.js` räknar de sju numeriska korten oberoende (66 → 73 uppgifter, 101 → 108 kontrollerade slutsvar).
- SVG-granskningen har inga anmärkningar på 4.1425–4.1433. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 kraftmoment: 4.1425–4.1433, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Rörelse med konstant acceleration (konstacc), andra omgången, 2026-12-08

Området hade 14 kort på nivå 1, det lägsta i Fy1. Första omgången (3.909–3.918) gav mest kort om hastighetsformeln. Modulen
`tools/mangd_2026_12_04/fy1_konstacc_2.py` ger nio kort, sju på nivå 1 och två på nivå 2, och fyller på de delmoment som hade
minst på nivå 1: tidlösa formeln, reaktions- och bromssträcka och möte och ikapp. Facit följer
`agent/FY1_KONSTACC_FACIT_2026-11-04.md`. Ikappkörningen leder till en andragradsekvation och löses grafiskt i facit (graferna
\(s=20t\) och \(s=2t^2\) med skärningspunkten markerad), med pq-formeln som alternativ och `geogebra: true`. Tre kort har en
figur i uppgiften. De andra är korta textuppgifter med en formel, och där tillför en bild inget.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 3.937 | Skidåkare i en backe | \(v^2=v_0^2+2as\) | 1 | 1,0 m/s² |
| 3.938 | Pil i en pilbåge | \(v^2=v_0^2+2as\) | 1 | 3000 m/s² |
| 3.939 | Reaktionstid ur en sträcka | \(s=vt\) | 1 | 0,80 s |
| 3.940 | Moped som bromsar | \(v^2=v_0^2+2as\) | 1 | 10 m |
| 3.941 | Bil på en påfart | \(s=\frac{v_0+v}{2}t\) | 1 | 120 m |
| 3.942 | Flygplan på startbanan | \(s=v_0t+\frac{at^2}{2}\) | 1 | 900 m |
| 3.943 | Två kulor som släpps samtidigt (flerval) | \(a=g\) | 1 | samtidigt |
| 3.944 | Boll som kastas rakt upp | \(v^2=v_0^2+2as\) | 2 | 4,9 m |
| 3.945 | Polisbil som kör ikapp en bil | grafisk lösning, pq-formeln | 2 | 10 s |

Området har nu 86 kort på nivå 1–2, varav 21 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:konstacc` har inga anmärkningar på de nya korten.
- Grafen i ikappkortets facit låg först i en `<p>`, och validatorn fick en INFO-anmärkning till (SUSPECT_HTML). Mängdträningens
  `hjalp.py` har nu en egen `facit_html` med radtypen `F(svg)`, som ger `<div class="facit-figur">`. Den ger exakt samma facit
  som förut för alla andra rader (kontrollerat).
- 3.939 hade en givet-rad som var för bred i mobilvisning. Den är kortare nu. Skidbacken fick en måttlinje längs backen för 30 m.
- Självrättningen prövades: ”3,0·10^3 m/s^2” och ”3 km/s^2” godtas i 3.938, ”4,89” och ”4,90” i 3.944 (g = 9,82 eller 9,81),
  medan 1500 m/s² (glömd tvåa) och 5 s (halva tiden) underkänns.
- `fysik1-kapitel3.test.js` räknar de åtta numeriska korten oberoende (118 → 126), och `fysik1-konstacc-facit-2026-11-04.test.js`
  räknar 156 kort med nya facit.
- SVG-granskningen fann först att etiketterna i facitgrafen till 3.945 korsade rutnätet. De heter nu ”bil”, ”polis” och ”t = 10” och står i tomma rutor. SVG-granskningen är nu ren för 3.937–3.945. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 konstant acceleration: 3.937–3.945, sju på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Effekt och verkningsgrad (effekt), 2026-12-08

Området hade 20 kort på nivå 1, och de flesta var en ren insättning om ”en maskin” eller ”en motor”. Modulen
`tools/mangd_2026_12_04/fy1_effekt.py` ger nio kort, sju på nivå 1 och två på nivå 2, i de fyra stora delmomenten. Sammanhangen
är vardagliga, och fem kort har en figur. Facit följer `agent/FACITMALL.md`: givet och sökt, formeln i en rubrik och en svarsrad.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 5.867 | Mixer | \(E=P\cdot t\) | 1 | 15 000 J |
| 5.868 | Två kranar som lyfter samma last (flerval) | \(P=W/t\) | 1 | A har dubbelt så stor effekt |
| 5.869 | Cyklist | \(P=F\cdot v\) | 1 | 50 N |
| 5.870 | Tåg | \(P=F\cdot v\) | 1 | 2,0 MW |
| 5.871 | Två lampor i ett stapeldiagram (flerval) | \(\eta=P_\text{nyttig}/P_\text{tillförd}\) | 1 | lampa B |
| 5.872 | Solcellspanel | \(\eta=P_\text{nyttig}/P_\text{tillförd}\) | 1 | 20 % |
| 5.873 | Elbil som laddas | \(E=P\cdot t\) | 1 | 44 kWh |
| 5.874 | Noor springer uppför en trappa | \(W=F_g h\), \(P=W/t\) | 2 | 480 W |
| 5.875 | Vad det kostar att bada bastu | \(E=P\cdot t\) | 2 | 18 kr |

Området har nu 68 kort på nivå 1–2, varav 27 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:effekt` har inga anmärkningar på de nya korten.
- Byggspärren stoppade ”En elev” i trappfigurens beskrivning och en kgInstruktion som upprepade svarsenheten %. Svarsenheterna
  MW och kWh står i frågorna (”Hur många megawatt …”, ”Hur många kWh …”) i stället för som svarsinstruktion.
- Självrättningen prövades: ”15 kJ”, ”2000000 W” och ”18 kr” godtas, medan 500 J, 2000 MW och 9 kr underkänns.
- `fysik1-effekt.test.js` räknar de sju numeriska korten oberoende. Testets första del var rött redan före omgången och är det
  fortfarande: 2.209, 2.29 och 2.362 saknar oberoende beräkning, och 5.272 har `rättSvar` 402,23 medan facit avrundar nedåt till
  402 kg. Det är äldre innehåll som inte ändras här. Slutsvarskontrollen (198 → 205) går igenom.
- SVG-granskningen har inga anmärkningar på 5.867–5.875. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 effekt: 5.867–5.875, sju på nivå 1 och två på nivå 2 (2026-12-08)”.

## Fy1 Friktion (friktion), 2026-12-08

Området hade 20 kort på nivå 1, men 16 av dem låg i ”Vilo- och glidfriktion”, och nästan alla handlade om en låda på ett golv.
Modulen `tools/mangd_2026_12_04/fy1_friktion.py` ger nio kort, sex på nivå 1 och tre på nivå 2. ”Friktion och Newtons andra lag”
och ”Rita krafter med friktion” får tre kort var. Sju kort har en figur och ett har en tabell. Facit följer `agent/FACITMALL.md`.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 4.1434 | Hund som drar en kälke | \(F_\text{res}=ma\) | 1 | 2,0 m/s² |
| 4.1435 | Soffa som skjuts med konstant fart | kraftjämvikt | 1 | 200 N |
| 4.1436 | Bok som ligger still (flerval) | kraftjämvikt | 1 | noll |
| 4.1437 | Låda på ett lastbilsflak som startar (flerval) | \(F_\text{res}=ma\) | 2 | framåt |
| 4.1438 | Tegelsten på två olika sidor (flerval) | \(F_f=\mu F_N\) | 1 | lika stor |
| 4.1439 | Friktionstalet ur en tabell | \(F_f=\mu F_N\) | 1 | 0,30 |
| 4.1440 | Häst som drar en släde | \(F_f=\mu F_N\) | 1 | 0,20 |
| 4.1441 | Bil som tvärbromsar | \(a=\mu g\) | 2 | 6,9 m/s² |
| 4.1442 | Friktionen på en kälke ur accelerationen | \(F_\text{res}=ma\) | 2 | 24 N |

Området har nu 67 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:friktion` har inga anmärkningar på de nya korten.
- Soffans friktionspil pekade först åt samma håll som skjutkraften. Den pekar nu bakåt, och figurbeskrivningen följer med.
- 4.1441 lagrades först som 0,70 · 9,82 = 6,874, och då underkändes 6,86 (g = 9,8). Svaret lagras nu som 6,9, så att 6,86,
  6,87 och 6,874 godtas, medan 7,0 underkänns.
- `fysik1-kapitel4.test.js` räknar de sex numeriska korten oberoende. Testet räknar nu bara numeriska svar, så att
  flervalens textsvar inte kommer med.
- SVG-granskningen har inga anmärkningar på 4.1434–4.1442. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 friktion: 4.1434–4.1442, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Lutande plan (lutande_plan), 2026-12-08

Området hade 20 kort på nivå 1. De flesta var lådor på ramper med friktionstal, och nästan inga kort handlade om föremål
som står still eller om vardagliga sammanhang. Modulen `tools/mangd_2026_12_04/fy1_lutande_plan.py` ger nio kort, sex på
nivå 1 och tre på nivå 2. Alla har en figur, och facit följer `agent/FACITMALL.md`.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 4.1443 | Två barn i samma rutschkana (flerval) | \(a=g\sin\alpha\) | 1 | lika stor |
| 4.1444 | Skidåkare med given komposant och friktion | \(F_\text{res}=ma\) | 1 | 3,0 m/s² |
| 4.1445 | Vagn som rullar uppför en ramp | \(a=g\sin\alpha\) | 1 | 1,7 m/s² |
| 4.1446 | Pulka med friktion | \(F_\parallel=mg\sin\alpha\), \(F_\text{res}=ma\) | 2 | 2,1 m/s² |
| 4.1447 | Mobil i ett ställ | \(F_f=mg\sin\alpha\) | 1 | 0,52 N |
| 4.1448 | Parkerad bil i en backe | \(F_f=mg\sin\alpha\) | 1 | 2,0 kN |
| 4.1449 | Flyttkartong på en lastramp | \(F_f=mg\sin\alpha\) | 1 | 38,8 N |
| 4.1450 | Låda som börjar glida vid 30° | \(\mu_s=\tan\alpha\) | 2 | 0,58 |
| 4.1451 | Normalkraften i en rutschkana | \(F_N=mg\cos\alpha\) | 2 | 204,8 N |

Området har nu 60 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:lutande_plan` har inga anmärkningar på de nya korten.
- 4.1451 gav barnets massa först. Då underkändes 200,9 N (g = 9,81) när 201 lagrades. Uppgiften ger nu tyngden 250 N, så
  svaret beror inte på g, och 200, 205 och 204,8 N godtas. 4.1448 lagras som 2,0 kN, så att både g = 9,81 och 9,82 godtas.
- `fysik1-lutande-plan.test.js` räknar de åtta numeriska korten oberoende. Facits svarsrader börjar med talet, som testet
  läser. Testet räknar nu bara numeriska svar, så att flervalets textsvar inte kommer med.
- SVG-granskningen anmärkte först på vinkeletiketterna, som låg för nära lutningen vid små vinklar, och på några kraftetiketter. `ramp` sätter nu etiketten där planet är minst 20 px högt, och vid 10–12° strax under basen. Benen ritas som egna linjer. Därefter har 4.1443–4.1451 inga anmärkningar. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 lutande plan: 4.1443–4.1451, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Blandat – rörelse och kraft (blandat_kraft), tredje omgången, 2026-12-08

Området hade 43 kort på nivå 1–2 och var det tunnaste i Fy1. De flesta kombinerade F = ma med v = at för en bil, en hiss
eller en sprinter. Modulen `tools/mangd_2026_12_04/fy1_blandat_kraft_3.py` ger nio kort, sex på nivå 1 och tre på nivå 2.
Åtta har en figur och ett har en tabell. Facit följer `agent/FACITMALL.md`.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 4.1452 | Rymdsond med avstängd motor (flerval) | \(F_\text{res}=ma\) | 1 | samma fart och riktning |
| 4.1453 | Skateboard som rullar ut | \(F_\text{res}=ma\), \(v=v_0+at\) | 1 | 8,0 s |
| 4.1454 | Mätserie i en tabell | \(a=\Delta v/\Delta t\), \(F_\text{res}=ma\) | 1 | 0,24 N |
| 4.1455 | Leksaksbil med friktion | \(F_\text{res}=ma\), \(v=v_0+at\) | 1 | 4,0 m/s |
| 4.1456 | Två vagnar med olika massa (flerval) | \(a=F/m\), \(v=at\) | 1 | hälften så stor |
| 4.1457 | Bil uppför en backe med konstant fart (flerval) | \(F_\text{res}=ma\) | 1 | noll |
| 4.1458 | Cyklistens bromssträcka | \(F_\text{res}=ma\), \(v^2=v_0^2+2as\) | 2 | 9,0 m |
| 4.1459 | Kraften i en lyftkrans vajer | \(F-mg=ma\) | 2 | 20,6 kN |
| 4.1460 | Vattenraket | \(F-mg=ma\) | 2 | 14,2 m/s² |

Området har nu 52 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:blandat_kraft` har inga anmärkningar på de nya korten.
- Kranen och raketen lagras som 20,6 kN och 14,2 m/s², så att svar med g = 9,8, 9,81 och 9,82 godtas.
- `fysik1-blandade-krafter.test.js` räknar de sex numeriska korten oberoende.
- SVG-granskningen har inga anmärkningar på 4.1452–4.1460. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 blandat rörelse och kraft: 4.1452–4.1460, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Parallellkoppling (parallellkoppling), 2026-12-08

Området hade 20 kort på nivå 1, men bara fem gällde ersättningsresistans, och de flesta frågade efter strömmen i en
förgrening. Modulen `tools/mangd_2026_12_04/fy1_parallellkoppling.py` ger nio kort, sex på nivå 1 och tre på nivå 2.
Alla har ett kopplingsschema, och facit följer `agent/FACITMALL.md`.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.945 | Två värmetrådar i en hårtork | \(1/R=1/R_1+1/R_2\) | 1 | 18 Ω |
| 8.946 | Tre likadana lampor | \(1/R=1/R_1+1/R_2+1/R_3\) | 1 | 4,0 Ω |
| 8.947 | En tredje resistor kopplas in (flerval) | \(1/R=1/R_1+1/R_2\) | 1 | minskar |
| 8.948 | Säkringen när vattenkokare och brödrost används samtidigt | \(I=I_1+I_2\) | 1 | 12,2 A |
| 8.949 | Grenen som får störst ström (flerval) | \(U=RI\) | 1 | 10 Ω |
| 8.950 | Strömmen när en lampa skruvas ur (flerval) | \(I=I_1+I_2+I_3\) | 1 | minskar |
| 8.951 | Strömmen från ett batteri till två grenar | \(U=RI\), \(I=I_1+I_2\) | 2 | 5,5 A |
| 8.952 | En okänd resistor ur en ohmmeter | \(1/R=1/R_1+1/R_2\) | 2 | 48 Ω |
| 8.953 | Strömmen i den ena grenen ur den andra | \(U=RI\) | 2 | 1,8 A |

Området har nu 59 kort på nivå 1–2, varav 26 på nivå 1.

Kontroller:
- KaTeX gav 0 fel. Bankvalidatorn, `konstigt.py` och `kvar.py fy1 omr:parallellkoppling` har inga anmärkningar på de nya korten.
- De äldre testerna för området kräver unika svar. Första versionen gav 24 Ω, 5,0 A, 30 Ω och 1,2 A, som redan fanns.
  Talen byttes så att alla nya svar är unika i området.
- SVG-granskningen anmärkte på etiketten ”230 V”, som låg vid figurkanten i 8.948. Spänningskällan flyttades åt höger, och därefter har 8.945–8.953 inga anmärkningar. Hela testsviten har samma 61 baslinjefel som förut.
- Regressionstest: ”Fy1 parallellkoppling: 8.945–8.953, sex på nivå 1 och tre på nivå 2 (2026-12-08)”.

## Fy1 Ström (strom), 2026-12-08

Området hade nästan bara kort av typen ”laddningen passerar på tiden …, beräkna strömmen”. Modulen
`tools/mangd_2026_12_04/fy1_strom.py` ger tio kort, sex på nivå 1 och fyra på nivå 2, med andra representationer:
tabell, I–t- och Q–t-diagram, batterietiketter i mAh och kopplingsscheman.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.954 | Vad 2,0 A betyder (flerval) | \(I=Q/t\) | 1 | 2,0 C per sekund |
| 8.955 | Köksapparaten som drar störst ström, tabell (flerval) | \(I=Q/t\) | 1 | hårtorken |
| 8.956 | Laddningen vid svetsning ur ett I–t-diagram | \(Q=I\cdot t\) | 1 | 1 800 C |
| 8.957 | Strömmen i en pannlampa ur 2 600 mAh och 13 h | \(I=Q/t\) | 1 | 0,20 A |
| 8.958 | Hur länge ett hörapparatsbatteri räcker | \(t=Q/I\) | 1 | 120 h |
| 8.959 | Strömmen i sladden till ett grenuttag | \(I=I_1+I_2+I_3\) | 1 | 0,81 A |
| 8.960 | Skillnaden i ström ur två linjer i ett Q–t-diagram | \(I=Q/t\) | 2 | 1,8 A |
| 8.961 | Räckvidden för en elsparkcykel | \(t=Q/I\), \(s=vt\) | 2 | 40 km |
| 8.962 | Tiden för \(1{,}0\cdot10^{20}\) elektroner i en USB-kabel | \(Q=Ne\), \(t=Q/I\) | 2 | 5,3 s |
| 8.963 | Hur mycket som är kvar i ett mobilbatteri efter ett dygn | \(Q=I\cdot t\) | 2 | 46 % |

Området har nu 59 kort på nivå 1–2, varav 27 på nivå 1. Tabelluppgiften 8.955 har ingen figur, eftersom tabellen
är representationen.

## Fy1 Seriekoppling (seriekoppling), andra omgången 2026-12-08

Modulen `tools/mangd_2026_12_04/fy1_seriekoppling_2.py` ger tio kort, sex på nivå 1 och fyra på nivå 2. Alla har
ett kopplingsschema, som ritas av hjälpfunktionen `serie()` ur uppgiftens egna värden.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.964 | Battericeller i serie i en elcykel | \(U=U_1+\dots+U_{10}\) | 1 | 36 V |
| 8.965 | Spänningen över en lampa när en fjärde lampa kopplas in (flerval) | \(U=U_1+U_2+\dots\) | 1 | minskar |
| 8.966 | Ersättningsresistans med kΩ och Ω | \(R=R_1+R_2\) | 1 | 2 670 Ω |
| 8.967 | Två högtalare i serie till en förstärkare | \(R=R_1+R_2\) | 1 | 16 Ω |
| 8.968 | Voltmetern över tre av fyra lika resistorer | \(U=U_1+\dots+U_4\) | 1 | 21 V |
| 8.969 | Hur många lampor en adapter på 12 V räcker till | \(U=n\cdot U_\text{lampa}\) | 1 | 5 |
| 8.970 | Strömmen i en eluppvärmd bilstol | \(R=R_1+R_2\), \(U=RI\) | 2 | 0,050 A |
| 8.971 | Vad en reglerbar resistor är inställd på | \(U=RI\), \(R=R_1+R_2\) | 2 | 40 Ω |
| 8.972 | Spänningen över en leksaksmotor | \(U=RI\) | 2 | 2,5 V |
| 8.973 | Resistorn som ger en lampa rätt spänning | \(U=U_1+U_2\), \(U=RI\) | 2 | 30 Ω |

Området har nu 61 kort på nivå 1–2, varav 27 på nivå 1.

## Fy1 Arbete (arbete), 2026-12-08

Delmomentet ”Arbete när kraften lutar” hade bara en uppgift, och de flesta korten på nivå 1 var ”kraften är … och
sträckan …”. Modulen `tools/mangd_2026_12_04/fy1_arbete.py` ger tio kort, sex på nivå 1 och fyra på nivå 2.
Komposanterna skrivs \(F_x\) och \(F_y\) enligt användarbeslutet 2026-12-08.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 5.876 | Dragkraft uppdelad i \(F_x\) och \(F_y\) | \(W=F_x\cdot s\) | 1 | 480 J |
| 5.877 | När tyngdkraften uträttar ett positivt arbete (flerval) | \(W=F\cdot s\) | 1 | bollen faller |
| 5.878 | Vem som uträttar störst arbete, tabell (flerval) | \(W=F\cdot s\) | 1 | Bo |
| 5.879 | Hur mycket lägesenergin minskar när ett äpple faller | \(W_p=mgh\) | 1 | 4,4 J |
| 5.880 | En vinsch drar upp en båt längs en ramp | \(W=F\cdot s\) | 1 | 7,2 kJ |
| 5.881 | En hink med given tyngd hissas upp ur en brunn | \(W=F\cdot s\) | 1 | 96 J |
| 5.882 | Arbetet ur ett F–s-diagram när en pilbåge spänns | arean under grafen | 2 | 45 J |
| 5.883 | Lyftarbetet i en trappa med 18 steg | \(W=mgh\) | 2 | 1,8 kJ |
| 5.884 | Hur högt en kran lyfter en betongbalk | \(h=W/(mg)\) | 2 | 4,5 m |
| 5.885 | Sparar en ramp arbete? (flerval) | \(W=mgh\) | 2 | lika stort |

Området har nu 97 kort på nivå 1–2, varav 26 på nivå 1. Flervalen 5.877 och 5.878 har ingen figur. Bollens fyra
situationer står i alternativen och tabellen är representationen.

Kontroller för de tre omgångarna:
- Fråga, ledtråd och facit är renderade i 390 px och genomlästa. Den första renderingen hade en för bred facitrad i
  8.963 och 5.883 (delades upp), etiketter som krockade i grenuttaget, mobildiagrammet, äpplet och rampen, och en
  båt som låg under rampen. Allt är rättat.
- Självrättningen är prövad i Kunskapsgymmets sida med 60 svar. Kunskapsgymmet godtar fler siffror än facit bara när
  facit är lagrat som ett avrundat decimaltal. Därför valdes talen så att svar med g = 9,8, 9,81 och 9,82 och med
  e = 1,60 eller 1,602·10⁻¹⁹ C ger samma svar med två värdesiffror (4,4 J, 1,8 kJ, 4,5 m, 5,3 s). 5.883 rättas i kJ, så
  ett tal utan enhet läses som kJ.
- `konstigt.py` har inga anmärkningar på de nya korten. De äldre testerna för seriekoppling kräver unika svar i området;
  första versionen gav 15 V och 6 lampor, som redan fanns, så talen byttes.
- SVG-granskningen anmärkte först på åtta etiketter (axelnamnet ”t (s)” på grafen, ”180 mAh”, minustecknen i
  elektronerna, ”vila”, ”0,15 kg” och A/B vid rutnätet). De flyttades, och därefter har de 30 korten inga anmärkningar.
  Testsviten har samma fel som före påfyllnaden (AI-banken och SVG-testets testmiljö).
- Regressionstest: tre tester sist i `tools/mangdtraning-omraden-2026-12-04.test.js` (2026-12-08).

## Fy1 Fission (fission), 2026-12-09

Modulen `tools/mangd_2026_12_04/fy1_fission_3.py` ger åtta kort, fem på nivå 1 och tre på nivå 2. Alla utom flervalet
9.905 har figur.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 9.905 | Vad fission och fusion har gemensamt (flerval) | \(E=mc^2\) | 1 | massan minskar |
| 9.906 | Moderatorn bromsar en neutron från 2 MeV till 0,025 eV | kvot | 1 | \(8{,}0\cdot10^7\) |
| 9.907 | Uran-235 i en bränslekuts | delen = andelen · det hela | 1 | 0,20 g |
| 9.908 | Massminskningen 0,12 mg när en provbit klyvs | \(E=mc^2\) | 1 | \(1{,}08\cdot10^{10}\) J |
| 9.909 | Energin som inte blir fragmentens rörelseenergi | delen = andelen · det hela | 1 | 30 MeV |
| 9.910 | Energin i en hel bränslestav i kWh | \(E=m\cdot8{,}2\cdot10^{10}\) J/g | 2 | \(1{,}6\cdot10^6\) kWh |
| 9.911 | Effekten ur antalet klyvningar per sekund | \(P=N\cdot E/t\) | 2 | 0,96 MW |
| 9.912 | Generationen då kedjereaktionen passerar 1 000 klyvningar | \(N=2^{g-1}\) | 2 | 11 |

Området har nu 52 kort på nivå 1–2.

## Fy1 Standardmodellen (standardmodellen), 2026-12-09

Modulen `tools/mangd_2026_12_04/fy1_standardmodellen_3.py` ger åtta kort, fem på nivå 1 och tre på nivå 2, ingen nivå 3
(lärarens beslut). Kvarkarnas laddningar står bara i facit.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.913 | Laddningen hos en antiuppkvark (flerval, figur) | 1 | \(-\tfrac23e\) |
| 9.914 | Tauonens massa jämförd med myonens (stapeldiagram) | 1 | 17 gånger |
| 9.915 | Laddningen hos en kaon, u och anti-s (flerval, figur) | 1 | \(+e\) |
| 9.916 | s-kvarkens generation i standardmodellens tabell | 1 | generation 2 |
| 9.917 | Varför toppkvarkar inte finns i vanlig materia (tabell) | 1 | tunga, sönderfaller |
| 9.918 | W-partikelns laddning vid beta-minus-sönderfall (figur) | 2 | \(-e\) |
| 9.919 | Grundämnet ur 20 uppkvarkar och 19 nedkvarkar (figur) | 2 | kväve |
| 9.920 | Leptoner i en egenskapstabell | 2 | Q och S |

Området har nu 53 kort på nivå 1–2. Användaren bad 2026-12-09 att inte fylla på standardmodellen och liknande
områden mer, utan i stället de vanligaste områdena.

## Fy1 De fyra fundamentala krafterna (fyra_krafterna), 2026-12-09

Modulen `tools/mangd_2026_12_04/fy1_fyra_krafterna_4.py` ger sju kort, fem på nivå 1 och två på nivå 2.

| Id | Sammanhang | Nivå | Svar |
|---|---|---:|---|
| 9.921 | Största kraften mellan två protoner 1 mm ifrån varandra | 1 | elektromagnetiska |
| 9.922 | Den starka kraften är 100 gånger den elektriska (230 N) | 1 | 23 000 N |
| 9.923 | Urankärnans diameter jämförd med den starka kraftens räckvidd | 1 | 5 |
| 9.924 | Kraften som saknas i standardmodellen (utan figur) | 1 | gravitationen |
| 9.925 | Kraften som rör högtalarens membran | 1 | elektromagnetiska |
| 9.926 | Lyftkraften på en båt | 2 | elektromagnetiska |
| 9.927 | Två dammkorn med var sin extra elektron | 2 | elektriska, ungefär 3,5 gånger |

Området har nu 54 kort på nivå 1–2.

## Fy1 a–t-diagram (at_diagram), 2026-12-09

Området hade 49 kort på nivå 1–2, nästan alla av typen ”arean ger hastighetsändringen”. Modulen
`tools/mangd_2026_12_04/fy1_at_diagram.py` ger åtta kort, tre på nivå 1 och fem på nivå 2, med andra frågeformer.
Tabelluppgiften 3.949 har ingen figur, eftersom tabellen är representationen. När accelerationen kan vara negativ står
tidsetiketterna under diagrammet, inte vid t-axeln mitt i grafen.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 3.946 | Vilket v–t-diagram som hör till ett a–t-diagram (fyra små diagram) | \(\Delta v=a\cdot t\) | 2 | A |
| 3.947 | Vilket a–t-diagram som hör till en cyklist som bromsar | \(a=\Delta v/\Delta t\) | 1 | A |
| 3.948 | Farten före ett krocktest i km/h | \(\Delta v=a\cdot t\) | 2 | 72 km/h |
| 3.949 | Elcykel, accelerationen i en tabell | \(\Delta v=a\cdot t\) | 1 | 6,0 m/s |
| 3.950 | När golvet trycker hårdast i en hiss | \(F_N=m(g+a)\) | 2 | 0–2 s |
| 3.951 | Sprinter med jämnt avtagande acceleration | triangelns area | 2 | 9,0 m/s |
| 3.952 | En bil som backar med positiv acceleration | tecken på \(v\) och \(a\) | 2 | farten minskar |
| 3.953 | Farten efter 2,0 s fritt fall | \(\Delta v=a\cdot t\) | 1 | 19,6 m/s |

Området har nu 57 kort på nivå 1–2.

Kontroller för de fyra omgångarna 2026-12-09:
- Fråga, ledtråd och facit är renderade i 390 px och genomlästa. Tidsetiketterna i a–t-diagrammen med negativa värden
  flyttades under grafen. SVG-granskningen anmärkte på ”urankärna” mot cirkeln och minustecknen i dammkornens
  elektroner; båda är rättade. Högtalarens ljudbågar (9.925) tolkas som vinkelbågar, men är avsiktliga.
  I a–t-diagrammen låg ”−300” mot tidsetiketten ”0,00” (3.948, axeln går nu till −330) och ”a = −g” på en
  rutnätslinje (3.953, etiketten ligger nu ovanför linjen).
- Självrättningen är prövad i Kunskapsgymmets sida. Två fel hittades och rättades: 9.909 frågade först efter 170 MeV,
  och då godtogs 200 (170 avrundat till en värdesiffra är just hela energin), och 9.908 godtog inte svaret räknat med
  c = 3,00·10⁸ (8,19 mot 8,18). Nu är massminskningen 0,12 mg, så att båda värdena på c ger 1,08·10¹⁰ J.
  3.953 godtar 19,6, 19,64 och 20 m/s men inte 19,62 (g = 9,81 med fyra värdesiffror), eftersom svaret jämförs med
  facit avrundat till elevens precision. Det gäller alla uppgifter med g och lämnas som det är.
- Språk: ”sammanlagd” är bytt mot ”tillsammans” enligt stilguiden, och ”Schematisk” är borta ur en figurtext.
  `konstigt.py` har inga anmärkningar på de nya korten.
- Testerna `fysik1-fission`, `fysik1-partiklar-medicin` och `fysik1-standardmodellen-2026-10-21` räknar de nya svaren
  självständigt. Hjälpfunktionen `omgang` i `mangdtraning-omraden-2026-12-04.test.js` tar nu nivåfördelningen som
  parameter, och flerval om begrepp behöver ingen formel i en rubrik.

## Fy1 Arkimedes princip (arkimedes), 2026-12-09

Användaren bad 2026-12-09 om mängdträning i de vanligaste områdena i stället för modern fysik. Arkimedes hade 59 kort
på nivå 1–2, och många var samma mening med nya tal (”Ett föremål är helt nedsänkt … Bestäm lyftkraften.”). Modulen
`tools/mangd_2026_12_04/fy1_arkimedes.py` ger tio kort, sex på nivå 1 och fyra på nivå 2, med nya sammanhang och
representationer. Vattnets densitet står bara i kgInstruktion. Luftens och heliumets densitet är gasdensiteter och står
i texten (6.784). Mättabellen i 6.782 har ingen figur, eftersom tabellen är representationen.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 6.776 | Bräddkärl, 200 ml rinner över i ett mätglas | \(F_L=\rho Vg\) | 1 | 2,0 N |
| 6.777 | Ägg som svävar i saltvatten | \(F_L=mg\) | 1 | 0,59 N |
| 6.778 | Tre lika stora kulor av trä, aluminium och bly (flerval) | \(F_L=\rho Vg\) | 1 | lika stor |
| 6.779 | Ubåt som pumpar in vatten i en tank (flerval) | \(mg>F_L\) | 1 | sjunker |
| 6.780 | Kraftmätaren i luft när den visar 2,6 N under vatten | \(F_{\text{mätare}}+F_L=mg\) | 1 | 4,5 N |
| 6.781 | Lastfartyg från havet upp i en flod (flerval) | \(F_L=\rho Vg\) | 1 | djupare |
| 6.782 | Mättabell med tre föremål, störst densitet (flerval) | \(mg/F_L=\rho_{\text{f}}/\rho_{\text{v}}\) | 2 | föremål B |
| 6.783 | Kraftmätarens utslag mot sänkdjupet, cylinderns volym | \(V=F_L/(\rho g)\) | 2 | 150 cm³ |
| 6.784 | Heliumballonger som ska lyfta en leksak på 25 g | \(F_L=\rho_{\text{luft}}Vg\) | 2 | 3 st |
| 6.785 | Flotte av cellplast, största last | \(F_L=(m_1+m_2)g\) | 2 | 180 kg |

Kontroller: fråga, ledtråd och facit är renderade i 390 px och genomlästa. Långa formelrader är delade för mobilen.
SVG-granskningen hade ett fynd (”vatten pumpas in” mot pilen i 6.779), som är rättat. Självrättningen är prövad i
Kunskapsgymmets sida. Bräddkärlet hade först 300 ml, och då gav g = 9,81 svaret 2,94 N, som underkändes mot 2,95 N. Med
200 ml ger både 9,81 och 9,82 svaret 1,96 N. I 6.784 skiljer 3 ballonger rätt svar från 2, som man får om man glömmer
gummit. Språktestet underkände ”en leksak på 25 g”, som är omskrivet. Testet står i
`mangdtraning-omraden-2026-12-04.test.js`. Området har nu 69 kort på nivå 1–2.

## Fy1 Gaslagen (gaslagen), 2026-12-09

Gaslagen hade 55 kort på nivå 1–2, och många var formelinsättningar med en instängd gas (spruta, ballong, däck,
bubbla). Modulen `tools/mangd_2026_12_04/fy1_gaslagen.py` ger tio kort, sex på nivå 1 och fyra på nivå 2. R står inte
i texten (formelsamlingen). Talen är valda så att 273 och 273,15 K samt R = 8,31 och 8,314 ger samma svar med tre
värdesiffror. Temperaturkorten i 6.788 och kolvtabellen i 6.791 har ingen figur, eftersom tabellen är representationen.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 6.786 | p–T-diagram för en stel behållare, avläsning | \(p/T\) konstant | 1 | 200 K |
| 6.787 | Vilket av fyra p–V-diagram som visar Boyles lag (flerval) | \(p_1V_1=p_2V_2\) | 1 | diagram A |
| 6.788 | Högst temperatur av 300 K, 20 °C, 30 °C och 290 K (flerval) | \(T=t+273\) | 1 | 30 °C |
| 6.789 | PET-flaska som skruvas igen på en fjälltopp | \(p_1V_1=p_2V_2\) | 1 | 1,1 liter |
| 6.790 | Ballong i frysen (flerval) | \(V_1/T_1=V_2/T_2\) | 1 | krymper |
| 6.791 | Cylinder med kolv, tre tillfällen i en tabell | \(pV\) konstant | 1 | 60 kPa |
| 6.792 | Syltburk som stängs vid 90 °C och svalnar | \(p_1/T_1=p_2/T_2\) | 2 | 81 kPa |
| 6.793 | Väderballong från marken till 26 kPa och −50 °C | \(p_1V_1/T_1=p_2V_2/T_2\) | 2 | 12 m³ |
| 6.794 | p–V-diagram med en markerad punkt | \(p_1V_1=p_2V_2\) | 2 | 1,2 liter |
| 6.795 | Luften i ett klassrum, 8,0 × 6,0 × 3,0 m | \(pV=nRT\) | 2 | 5,9·10³ mol |

Kontroller: fråga, ledtråd och facit är renderade i 390 px och genomlästa. `·` inne i `\text{}` renderades som ett
fel och är bytt mot `\cdot` mellan två `\text`. SVG-granskningen anmärkte på punktetiketten i p–V-diagrammet (den har nu
en vit bakgrund) och på flaskans kork vid överkanten. Självrättningen är prövad i Kunskapsgymmets sida. 6.786 frågade
först efter temperaturen vid 100 kPa (250 K), och då godtogs 300 eftersom 250 avrundat till en värdesiffra är 300. Nu är
svaret 200 K. Klassrummet var först 9,0 × 7,0 × 3,0 m, vilket gav 7,75·10³ eller 7,76·10³ mol beroende på R och 273,15.
Testet står i `mangdtraning-omraden-2026-12-04.test.js`. Området har nu 65 kort på nivå 1–2.

## Fy1 Elektrisk laddning (laddning), 2026-12-09

Laddning hade 55 kort på nivå 1–2. De flesta var omräkningar av typen ”får … extra elektroner. Bestäm laddningen.”, och
få hade figur. Modulen `tools/mangd_2026_12_04/fy1_laddning.py` ger tio kort, sex på nivå 1 och fyra på nivå 2.
Elementarladdningen står inte i texten (formelsamlingen). Talen är valda så att e = 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C ger
samma svar med tre värdesiffror. Tabellen med oljedroppar (8.980) och andelen extra elektroner (8.983) har ingen figur;
i 8.980 är tabellen representationen, och i 8.983 skulle en bild av en kula inte tillföra något.

| Id | Sammanhang | Formel | Nivå | Svar |
|---|---|---|---:|---|
| 8.974 | Jon ritad med 9 protoner och 10 elektroner | \(Q=(N_p-N_e)e\) | 1 | −1,6·10⁻¹⁹ C |
| 8.975 | Metallplatta med 14 plus- och 10 minustecken | \(Q=(N_+-N_-)e\) | 1 | 4 elektroner |
| 8.976 | Marken under ett åskmoln (flerval) | influens | 1 | positiv |
| 8.977 | Gnista vid ett dörrhandtag, 0,40 µC | \(Q=Ne\) | 1 | 2,5·10¹² |
| 8.978 | Elektroskop som nuddas av en negativ stav (flerval) | lika laddningar | 1 | båda bladen negativa |
| 8.979 | Tankbil som jordas med en kabel (flerval) | laddningsutjämning | 1 | ingen gnista |
| 8.980 | Fyra oljedroppar, vilket mätvärde som måste vara fel (flerval) | \(Q=Ne\), \(N\) heltal | 2 | droppe C |
| 8.981 | Fyra hängande kulor, tecknet på D (flerval) | bortstötning och dragning | 2 | positiv |
| 8.982 | Kammens laddning mot antalet drag (diagram) | \(Q=Ne\) | 2 | 2,5·10⁹ per drag |
| 8.983 | Andelen extra elektroner i en kopparkula | \(Q=Ne\) | 2 | 1,8·10⁻¹³ |

Kontroller: fråga, ledtråd och facit är renderade i 390 px och genomlästa. SVG-granskningen anmärkte på plus- och
minustecken skrivna som text i små ringar (8.974–8.976), trådarna genom bokstäverna i kulorna (8.981), ”gnista” mot
dörren (8.977) och axeltexterna mot rutnätet (8.982). Tecknen ritas nu som linjer, trådarna slutar vid kulans kant och
axeltexterna har vit bakgrund. Byggskriptet stoppade ”En elev” i 8.980, som nu har ett namn. Självrättningen är prövad i
Kunskapsgymmets sida. `konstigt.py` läser inte svar skrivna med upphöjda siffror (2,5·10¹²) och flaggar dem därför; det
är falska fynd. Området har nu 65 kort på nivå 1–2.

## Fy1 Fasövergångar (fasandring), 2026-12-14

Modulen `tools/mangd_2026_12_04/fy1_fasandring.py` ger tio kort, sex på nivå 1 och fyra på nivå 2. Smältvärme,
ångbildningsvärme och specifik värmekapacitet står bara i `kgInstruktion`, aldrig i uppgiftstexten (formelsamlingen).

| Id | Sammanhang | Formel/begrepp | Nivå | Svar |
|---|---|---|---:|---|
| 7.278 | Paraffin som svalnar, temperatur–tid-diagram | platå = stelningspunkt | 1 | 55 °C |
| 7.279 | Fasschema med numrerade pilar (flerval) | kondensation | 1 | pil 4 |
| 7.280 | Vatten på bastustenar | \(Q=l_å m\) | 1 | 678 kJ |
| 7.281 | Kylklamp med is | \(Q=l_s m\) | 1 | 134 kJ |
| 7.282 | Brännskada av ånga och vatten (flerval) | kondensationsvärme | 1 | ångan avger energi när den kondenserar |
| 7.283 | Okänt ämne, 40 g tar upp 8,2 kJ (flerval) | \(l_s=Q/m\) | 1 | koppar |
| 7.284 | Temperatur mot tillförd energi | platåns bredd \(/m\) | 2 | 80 kJ/kg |
| 7.285 | Isbitar i saft | värmebalans | 2 | 10 isbitar |
| 7.286 | Svett som avdunstar under löpning | \(Pt=l_å m\) | 2 | 0,40 kg |
| 7.287 | Kylskåpets kylmedel (flerval) | förångning tar upp energi | 2 | kylmedlet tar upp energi när det förångas |

I 7.283 står de fyra smältvärmena bara i `kgInstruktion`. På papper slår eleven upp dem i formelsamlingen.
Regressionstest: `tools/fysik1-fasandring.test.js` och sista testet för fasändring i `mangdtraning-omraden-2026-12-04.test.js`.

## Rensning av Fy1:s mängdträning: tabellvärden och dubbla data, 2026-12-14

Användaren påpekade att några mängdkort hade konstanter och densiteter i texten och att figurerna upprepade data
från texten (”m = …”, ”V = …”). Alla 609 Fy1-kort med `tillagd: 'mängdträning 2026-12-04'` är genomgångna.

**Regel.** Tabellvärden (densiteter, smältvärme, ångbildningsvärme, specifik värmekapacitet) och naturkonstanter står
bara i `kgInstruktion`. Ett värde står antingen i texten eller i figuren, inte på båda ställena. Figuren behåller
namn och symboler (R₁, v, F, d, ”friktion”) men inte talen. När figuren är själva representationen (momentuppgifter,
komposanter, stapeldiagram, displayer, märkningar, kvarkar och protoner att räkna) står talen i figuren, och texten
säger ”Figuren visar …”. Vid lutande plan visas vinkeln bara i texten (`ramp(..., vinkel_txt='')`).

**Verktyg.** `tools/bygg-mangdtraning-ersatt-2026-12-09.py <moduler> [--skriv]` bygger om befintliga kort med samma id
enligt `tools/mangd_2026_12_04/idkarta.json` och byter bara kortets block i banken. Utan `--skriv` listar skriptet vilka
fält som skiljer. Kartan gav exakt samma bank för alla moduler innan rensningen.

**Ändrade kort (155):**

- acceleration 3.892, 3.927
- arbete 5.876, 5.879–5.881, 5.883–5.885
- arkimedes 6.784, 6.785
- blandat_energi 5.856
- blandat_kraft 4.1453, 4.1455, 4.1456, 4.1458–4.1460
- coulomb 8.897, 8.905, 8.936, 8.938, 8.941
- densitet 2.401, 2.402, 2.406, 2.408–2.410
- effekt 5.868, 5.869, 5.872, 5.874
- falt 8.886, 8.887, 8.890, 8.895, 8.916, 8.919, 8.924, 8.925
- fission 9.906–9.911
- fjadrar 4.1410
- friktion 4.1434, 4.1435, 4.1440
- fyra_krafterna 9.759, 9.764, 9.797, 9.804, 9.921, 9.923, 9.927
- gaslagen 6.789, 6.792, 6.793, 6.795
- gravitation 4.1377, 4.1384
- konstacc 3.937, 3.943–3.945
- kretsar 8.877, 8.879, 8.880, 8.882, 8.883, 8.927, 8.930, 8.932–8.934
- laddning 8.974, 8.977
- lutande_plan 4.1443–4.1451
- medelhastighet 2.386
- moment 4.1425, 4.1428–4.1433
- multimeter 8.858–8.860, 8.862, 8.863, 8.865
- newton1 4.1150, 4.1152–4.1157
- newton2 4.1418, 4.1419, 4.1422, 4.1424
- parallellkoppling 8.945–8.949, 8.951–8.953
- potential 8.906, 8.907, 8.913, 8.914
- rorelseenergi 5.859, 5.863–5.865
- seriekoppling 8.866–8.870, 8.872–8.874, 8.964, 8.966–8.973
- standardmodellen 9.914, 9.919
- stralning_materia 9.774
- strom 8.954, 8.957, 8.958, 8.961, 8.962

Särskilt:

- 6.784: luftens och heliumets densitet flyttade till `kgInstruktion`.
- 7.283: tabellen med smältvärmen borttagen ur texten. Frågan räknar upp de fyra ämnena, och värdena står i `kgInstruktion`.
- 3.944: med 9,8 m/s i texten liknade utkastfarten tyngdaccelerationen, så farten är nu 8,0 m/s. Svaret är \(h=v_0^2/(2g)\approx3{,}3\) m (tolerans 0,04 m), och facit är omräknat.
- 8.963: felrapportens rättelse (20 mA-streck med streckad linje) är införd i modulen `fy1_strom.py`, så att en ombyggnad inte tar bort den.

**Lämnat orört.** 9.813 behåller avståndsaxeln (1,0 m och 3,0 m), eftersom figuren är en skala. Grafernas axeltal,
nuklidnamn och ord som eleven behöver i frågan räknas inte som dubbla data.

**Kontroller.**

- JSON giltig, `node --check`, `git diff --check`.
- SVG-granskningen av de ändrade korten: ERROR 0. Kvarstående varningar finns sedan tidigare (4.1157 vinkelbåge, 9.759 och 9.804).
- 6.793: etiketten ”högre upp” flyttad innanför bilden.
- Urval renderat och genomläst. 8.868 har hårda mellanslag före Ω.
- Regressionstest sist i `mangdtraning-omraden-2026-12-04.test.js`: inga tabellvärden och inga data dubbelt i text och figur, med 9.813 som enda undantag.
- `fysik1-kapitel3.test.js` har nytt värde för 3.944 och de fyra a–t-korten 3.948, 3.949, 3.951 och 3.953, som saknades sedan 2026-12-09.
