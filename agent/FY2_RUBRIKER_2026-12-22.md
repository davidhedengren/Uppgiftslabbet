# Fy2: rubriker och formler i facit

Kvalitetslyftet fas 5, påbörjat 2026-12-22 (Claude Code). 1 471 av 1 928 facit i Fysik 2 saknade rubriker i stegen. De skrivs om för hand, område för område, enligt `agent/FACITMALL.md` och med samma upplägg som i [Fy1](FY1_RUBRIKER_2026-12-21.md).

## Så görs det

- Texten står i `tools/fy2-rubriker-<område>-2026-12-21.txt` och läggs in med `python -X utf8 tools/fy2-rubriker-2026-12-21.py [--skriv]`.
- `TEXT` i skriptet byter i frågor och delkort, `FIGUR` i facits gamla figurer och `VARDEN` i övriga fält.
- Rubriken namnger formeln eller regeln. Normalkraften heter \(F_N\), snörkraften \(F_s\) och tyngdkraften \(mg\).
- Varje delkort har de mellanresultat det behöver, så att det går att lösa utan de tidigare delarna.
- Test: `tools/fy2-rubriker-2026-12-21.test.js`.

## Klara områden

| Område | Facit | Klart |
|---|---|---|
| Cirkelrörelse (`cirkel`) | 51 | 2026-12-22 |
| Kaströrelse (`kast`) | 66 | 2026-12-22 |
| Fjädrar (`fjadrar`) | 47 | 2026-12-22 |
| Pendlar (`pendlar`) | 30 | 2026-12-22 |
| Svängningar (`svangningar`) | 71 | 2026-12-22 |
| Vågrörelser (`vagrorelser`) | 33 | 2026-12-22 |
| Stående vågor (`staende_vagor`) | 55 | 2026-12-22 |
| Ljud och hörsel (`ljud_horsel`) | 44 | 2026-12-22 |
| Ljudvågor (`ljudvagor`) | 49 | 2026-12-22 |
| Interferens (`interferens`) | 77 | 2026-12-22 |
| Elektriska fält (`elektriska_falt`) | 37 | 2026-12-22 |
| Kast i elfält (`kast_elfalt`) | 33 | 2026-12-22 |
| Magnetism (`magnetism`) | 39 | 2026-12-22 |
| Örsted (`orsted`) | 43 | 2026-12-22 |
| Laddade partiklar (`laddade_partiklar`) | 80 | 2026-12-22 |
| Jordens magnetfält (`jordens_magnetfalt`) | 39 | 2026-12-22 |
| Induktion (`induktion`) | 45 | 2026-12-22 |
| Induktion i ledare (`induktion_ledare`) | 40 | 2026-12-22 |
| Växelström (`vaxelstrom`) | 36 | 2026-12-22 |
| Växelström, spole och kondensator (`vaxelstrom_spole_kondensator`) | 27 | 2026-12-22 |
| Spolar (`spolar`) | 70 | 2026-12-22 |
| Elektromagnetiska vågor (`em_vagor`) | 28 | 2026-12-22 |
| Vågrörelselära (`vagrorelselara`) | 32 | 2026-12-22 |
| Temperaturstrålning (`temperaturstralning`) | 23 | 2026-12-22 |
| Stråloptik (`straloptik`) | 60 | 2026-12-22 |
| Ljus som partikelström (`ljus_partikelstrom`) | 43 | 2026-12-22 |
| de Broglie-våglängd (`de_broglie`) | 25 | 2026-12-22 |
| Atomstruktur (`atomstruktur`) | 32 | 2026-12-22 |
| Stjärnors färg och ljusstyrka (`farg_ljusstyrka`) | 43 | 2026-12-22 |
| Exoplaneter (`exoplaneter`) | 27 | 2026-12-22 |
| Stjärnornas utveckling (`stjarnornas_utveckling`) | 27 | 2026-12-22 |
| Kosmologi (`kosmologi`) | 28 | 2026-12-22 |
| Avståndsmätning (`avstandsmatning`) | 39 | 2026-12-22 |
| Magnituder (`magnituder`) | 46 | 2026-12-22 |

## Ronder

### Rond 1, 2026-12-22

- Normalkraften heter \(F_N\) även i figurerna till 1.9 och 1.33.
- 1.13 hade en asteroid med densiteten 11 g/cm³. Nu gäller uppgiften Vesta, med rätt radie och massa. Svaret är 3,4 h.
- 1.83 gav samma vinkel som 1.84 och har fått ny fart och radie. Svaret är 25°.
- 1.107 frågar efter frekvensen, eftersom svaret är i hertz. 1.103 och 1.104 säger snörkraften.
- 1.69 anger tyngdaccelerationen på månen i `kgInstruktion`.
- Kasten löses med komposanter, flygtid och vågrät sträcka i stället för med en färdig formel för kastlängden.
- Kort där alla delar hade ett gemensamt svar har nu ett svar per del (1.58–1.78).
- Samma långa ledtråd stod på ett tjugotal kast. Varje kort och delkort har nu en egen fråga som ledtråd.

### Rond 2, 2026-12-22

- Elva kort om svängningar hade exakt samma tal som ett annat kort (2.507–2.524 mot 2.303–2.318). De har fått nya tal.
- 2.513 lät ett höghus svänga upp och ned med 1,2 Hz. Nu svänger det i sidled med 0,20 Hz och 15 cm.
- 2.184 hade samma fjädrar som 2.174 a och har fått nya.
- 2.45 underkände 14 700 km, eftersom facitvärdet var avrundat till 15 000. Nu är värdet 14 746 km.
- 2.306 b och 2.510 b frågade "Vilken hastighet har vikten då?". Nu går frågan att förstå utan del a.
- 2.505 säger snörkraften. Månens tyngdacceleration står i `kgInstruktion` på 2.36 och 2.498.
- Seriekopplade fjädrar löses med förlängningarna och största farten med energi eller \(A\omega\), i stället för färdiga specialformler.

### Rond 3, 2026-12-22

- 2.134 hade ett stycke om densitet som hörde till en annan uppgift. Det är borta.
- 2.57 förklaras med vågmönstret en kort stund senare, i stället för med partiella derivator.
- Stående vågor löses med samma tanke överallt: varje buk är en halv våglängd.
- Flera ledtrådar gällde stående vågor fast frågan handlade om reflektion eller brytning. De är omskrivna till frågor om rätt sak.

### Rond 4, 2026-12-22

- 59 ljudkort räknade med 340 m/s utan att frågan angav det. Den som räknade med 343 m/s kunde få fel. Värdet står nu i `kgInstruktion`.
- Hörtröskeln står på samma sätt på 23 kort om ljudnivå.
- Kunskapsgymmet visar inte hela kortets `kgInstruktion` på delkorten. Delkort som räknar med ett tabellvärde har därför fått en egen, även åtta kort i Fysik 1. `tools/fy-instruktion-delkort-2026-12-22.test.js` vaktar det.
- Ljudnivån heter \(L\) överallt. Tidigare blandades \(L\) och \(\beta\).

### Rond 5, 2026-12-22

- Alla facit följer samma gång: avstånden med Pythagoras sats, vägskillnaden och sedan jämförelsen med våglängden.
- Motfas förklaras med att vågtopp möter vågdal, inte med fasvinklar i radianer (2.124 och 2.160).
- 2.161 provar frekvenserna i en tabell i stället för att lösa ett heltalsvillkor.
- Ledtrådarna avslöjar inte längre att vägskillnaden är en halv våglängd.

### Rond 6, 2026-12-22

- Alla facit om avböjning följer samma gång: tiden längs plattorna, accelerationen från den elektriska kraften, avböjningen och sist vinkeln.
- Droppar som svävar börjar med \(F_{\text{upp}}=F_{\text{ned}}\).
- Delkorten räknar fram de mellanresultat de behöver, så att de går att lösa var för sig.
- Fyra äldre tester letade efter ledtrådar och klassnamn i det gamla facitformatet och är anpassade till det nya. Räknekontrollerna är oförändrade.

### Rond 7, 2026-12-22

- Riktningskorten beskriver var tummen, fingrarna och handflatan pekar i just den uppgiften. Riktningarna är kontrollräknade som vektorer mot de gamla svaren.
- Kort om fältet i en punkt visar först åt vilket håll fältet går runt ledaren och sedan riktningen i punkten.
- Sambandet \(B=\dfrac{\mu_0I}{2\pi r}\) skrivs likadant i alla facit.
- De oavslutade ledtrådarna i 3.27 och 3.39 är ersatta.

### Rond 8, 2026-12-22

- Cirkelbanorna börjar alltid med att den magnetiska kraften är centripetalkraften. Hastighetsfiltren börjar med \(qE=qvB\).
- I facit om masspektrometrar räknas farten och radien ut var för sig i stället för med en färdig formel.
- För negativa laddningar bestäms riktningen först för en positiv laddning och vänds sedan.
- Facit i 3.54 och 4.16 innehöll textstycken från andra områden (kollisioner och fotoner). De är borttagna.
- 3.443 och 3.538 hade samma svar som 3.508 och 3.511 och har fått nya tal.
- Två äldre tester är anpassade till de nya ledtrådarna och facitformatet. Reglerna de kontrollerar gäller fortfarande.

### Rond 9, 2026-12-22

- 3.91 underkände 2,05 m/s, eftersom det rätta svaret var lagrat som 2 med liten tolerans. Det exakta värdet 2,046 är nu inlagt. En sökning i de färdiga områdena hittade inga fler fall.
- Lenz lag beskrivs likadant i alla facit: ökar eller minskar flödet, åt vilket håll pekar slingans eget fält och vart går strömmen.
- 3.438 var nästan samma uppgift som 3.421 och har fått ny längd och fart.
- 3.76, 3.92–3.96 och 3.18 hade en ledtråd som bara räknade upp formler. De har fått egna frågor.

### Rond 10, 2026-12-22

- 3.406 visade kopparns resistivitet i den gemensamma inledningen, även i del a som inte behöver den. Den står nu bara i instruktionen till del b.
- 3.135, 3.140 och 3.303 hade samma tal som 3.106, 3.22 och 3.109. De har fått nya tal.
- 3.24, 3.79 och 3.20 hade ledtrådar som slutade mitt i en mening eller handlade om något annat. De är omskrivna.
- 3.32 hade en ledtråd om sinusuttryck, trots att uppgiften handlar om en vattenkokare.

### Rond 11, 2026-12-22

- 3.34, 3.301, 3.304, 4.61 och 4.334 hade samma tal som ett annat kort i området och har fått nya.
- 3.387: mätvärdet 28 mT står nu i den gemensamma inledningen. Tidigare avslöjade delarna c och d svaret i b.
- 3.209, 3.210, 3.213 och 3.214 bad om en motivering, men svaret är ett ord. Den meningen är borttagen.
- Högerhandsregeln beskrivs likadant på alla 32 kort där man ser spolen eller slingan framifrån.
- Hälften av ledtrådarna i spolområdet var samma långa text om höger hand, även på räknekorten. De frågar nu efter rätt samband.

### Rond 12, 2026-12-22

- Gitterekvationen skrivs \(d\sin\alpha=n\lambda\) som i formelsamlingen. I 4.23 och 4.320 hette ordningen m i figur och text och n i de andra korten. Nu heter den n överallt.
- 4.23 hade samma gitter och laser som 4.5 och har fått 500 linjer per mm.
- Ledtrådarna i temperaturstrålning räknade upp båda lagarna oavsett uppgift. De frågar nu efter rätt samband.
- Facit räknar om till kelvin i ett eget steg.

### Rond 13, 2026-12-22

- I 4.415 var brytningsindex för rött och blått ljus omkastade. Blått ljus har högst index i både diamant och glas. Svaret är detsamma.
- Brytningsindex för vatten och is stod i frågan på 4.368, 4.369, 4.389, 4.394, 4.410 och 4.441. De står nu i kgInstruktion, även på delkorten.
- 4.344 (1,7), 4.347 (1,70), 4.339 (470 nm), 4.340 (1,80 eV) och 4.75 (2,6 eV) var nästan lika andra kort och har fått egna tal.
- Fotonkorten räknar i joule och gör om till elektronvolt i ett eget steg. Genvägen 1240 eV·nm är borttagen, för den står inte i formelsamlingen.
- 4.488 har hela frågan i varje deluppgift.

### Rond 14, 2026-12-22

- de Broglie-korten räknar ut farten med \(eU=\frac{mv^2}{2}\) och sätter in den i \(\lambda=\frac{h}{mv}\). Genvägen \(\sqrt{2meU}\) är borta utom där två partiklar jämförs.
- Atomkorten skriver ut varje nivås energi före skillnaden. "Fysikalisk idé" och "Kontroll och insikt" är borttagna.
- 4.325 frågade efter samma nivå som 4.308 och gäller nu n = 5. GY25-FY2-FOTO-04 hade samma spänning som 4.42 och har fått 54 V.
- 4.510 och 4.511 räknar fram Bohrradien, som frågan bara ger som formel.

### Rond 15, 2026-12-22

- Facit räknar med solens absoluta magnitud +4,74, men frågorna gav den inte. Den står nu i kgInstruktion på 13 kort och på de delkort som använder den.
- Skriptet för kgInstruktion la först texten på två grannkort, eftersom filen har olika indrag. Det letar nu upp rätt objekt. Inga tidigare kort var drabbade.
- Exoplanetkorten hade samma allmänna ledtråd om "vad som observeras". De frågar nu hur stor del av stjärnskivan planeten täcker.
- 5.327 hade samma ljusminskning som 5.4 och har fått 0,81 % och 1,2 solradier.
- Likhetskontrollen räknar nu även ut \(\lg\).

### Rond 16, 2026-12-22

- Allmänna ledtrådar om HR-diagram och rödförskjutning är ersatta med en fråga om just den uppgiften.
- 5.335 hade samma tal som 5.11 och har fått 9 100 km/s. 5.316 var 5.58 baklänges och har fått 90 Mpc.
- 5.376 räknade med solens temperatur 5 778 K. Nu används 5 772 K som i de andra uppgifterna.
- Rubriken "Fysikalisk idé" är borta.

### Rond 17, 2026-12-22

- Solens absoluta magnitud +4,74 står nu i kgInstruktion på elva kort till och på deras delkort.
- Delkort som bygger på tidigare delar har hela räkningen i facit, till exempel fotonerna i 5.42 f.
- 5.16, 5.18 och 5.53 hade ledtrådar om cirkelrörelse och svängningar.
- 5.341 hade fel diameter för Mars. Den är 6 779 km, inte 6 679 km.
- 5.339, 5.344, 5.345, 5.355 och 5.430 hade samma tal eller svar som ett annat kort och har fått egna tal.
- 5.16 underkände 17 m och 5.22 underkände 4,242 ljusår. Toleransen är rättad.
- 5.43 hade en mening om magnituder som inte hörde dit.

## Kvar att göra

- 0 facit utan rubriker.
