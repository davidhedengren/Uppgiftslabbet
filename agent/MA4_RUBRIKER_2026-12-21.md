# Ma4: rubriker och formler i facit

Påbörjat 2026-12-21, fas 5 i [kvalitetslyftet](KVALITETSLYFT_2026-12-16.md). 1 593 av 2 581 kort i `uppgiftermato2.js` hade facit utan rubriker.
Arbetssättet är detsamma som i [Ma3c](MA3_RUBRIKER_2026-12-21.md).

- Texterna står i `tools/ma4-rubriker-<område>-2026-12-21.txt` och läggs in med `tools/ma4-rubriker-2026-12-21.py`.
- Figurerna står i `tools/ma4-figurer-2026-12-21.py`. `FACIT` är grafer i lösningen, `NYA` är omritade figurer och `TEXT` är ändringar i uppgiftstexten.
- `tools/fy1-rubriker-rakna-2026-12-21.py ma4` räknar om likheterna. `tools/ma4-rubriker-2026-12-21.test.js` kontrollerar rubriker, svar och figurbeskrivningar.
- Steg som gäller flera deluppgifter skrivs före `a)`. De står en gång på arbetsbladet och först i varje delkort i Kunskapsgymmet.

| Område | Facit | Klart |
|---|---|---|
| Sinus-, cosinus- och tangenskurvor (`kurvor_radianer`) | 115 | 2026-12-21 |
| Primitiva funktioner och integraler (`integraler_primitiva`) | 75 | 2026-12-21 |
| Räkning med komplexa tal (`konjugat_raknesatt`) | 69 | 2026-12-21 |
| Derivator av eˣ och ln x (`exp_log_derivata`) | 56 | 2026-12-22 |
| Problemlösning med trigonometriska modeller (`trig_problemlosning_2`) | 66 | 2026-12-22 |
| Derivator av sammansatta funktioner (`derivata_sammansatta`) | 58 | 2026-12-22 |
| Problemlösning med derivata (`derivata_problemlosning`) | 51 | 2026-12-22 |
| Integraler av storheter (`integraler_storheter`) | 67 | 2026-12-22 |
| Skivmetoden och rotationsvolymer (`skivmetoden`) | 60 | 2026-12-22 |
| Täthetsfunktioner och normalfördelning (`sannolikhetsfordelning`) | 67 | 2026-12-22 |
| Polär form (`polar_form`) | 51 | 2026-12-22 |
| Ekvationen zⁿ = w (`ekvationen_zn`) | 43 | 2026-12-22 |
| Polynomdivision (`polynomdivision`) | 42 | 2026-12-22 |
| Mängder i det komplexa talplanet (`avlasa_rita`) | 41 | 2026-12-22 |
| Polynomekvationer av högre grad (`polynomekv_hogre`) | 39 | 2026-12-22 |
| Kurvor och asymptoter (`kurvor_asymptoter`) | 40 | 2026-12-22 |
| Grafer och derivator (`grafer_derivator`) | 39 | 2026-12-22 |
| Produktregeln (`produktregeln`) | 36 | 2026-12-22 |
| Förändringshastigheter (`forandringshastigheter`) | 38 | 2026-12-22 |
| Cirkelsektorn (`cirkelsektorn`) | 32 | 2026-12-22 |
| Areor mellan kurvor (`areor_mellan_kurvor`) | 36 | 2026-12-22 |
| Integraler och areor (`integraler_areor`) | 30 | 2026-12-22 |
| Sneda asymptoter (`sneda_asymptoter`) | 27 | 2026-12-22 |
| Kvotregeln (`kvotregeln`) | 26 | 2026-12-22 |
| Olika grafer (`olika_grafer`) | 25 | 2026-12-22 |
| De Moivres formel (`de_moivre`) | 26 | 2026-12-22 |
| Faktorsatsen (`faktorsatsen`) | 25 | 2026-12-22 |
| Derivatan av sin x och cos x (`derivatan_sin_cos`) | 24 | 2026-12-22 |
| Komplexa tal som vektorer (`komplexa_vektorer`) | 22 | 2026-12-22 |
| Eulers formel (`eulers_formel`) | 22 | 2026-12-22 |
| Grafiska metoder (`grafiska_metoder`) | 21 | 2026-12-22 |
| Förskjutna kurvor (`forskjutna_kurvor`) | 21 | 2026-12-22 |
| Trigonometrisk problemlösning 1 (`trig_problemlosning_1`) | 20 | 2026-12-22 |
| Sinus- och cosinuskurvor (`sinus_cosinuskurvor`) | 19 | 2026-12-22 |
| Tangenskurvan (`tan_kurvan`) | 19 | 2026-12-22 |
| Sinusformad kurva (`sinusformad_kurva`) | 18 | 2026-12-22 |
| Imaginära tal (`imaginara_tal`) | 17 | 2026-12-22 |
| Radianbegreppet (`radianbegreppet`) | 16 | 2026-12-22 |
| Kort om derivator (`kort_om_derivator`) | 15 | 2026-12-22 |
| Dubbla vinkeln (`dubbla_vinkeln`) | 14 | 2026-12-22 |
| Andragradsekvationer med komplexa lösningar (`andragradsekv_komplexa`) | 13 | 2026-12-22 |
| Enhetscirkeln och formler (`enhetscirkeln_formler`) | 4 | 2026-12-22 |
| Additionsformler (`additionsformler`) | 4 | 2026-12-22 |
| Trigonometriska identiteter (`trig_identiteter`) | 3 | 2026-12-22 |
| Trigonometriska ekvationer med formler (`trig_ekv_formler`) | 2 | 2026-12-22 |
| Trigonometriska grundekvationer (`trig_grundekvationer`) | 2 | 2026-12-22 |
| Enhetscirkeln och trianglar (`enhetscirkeln_trianglar`) | 1 | 2026-12-22 |
| a sin x + b cos x (`asinx_bcosx`) | 1 | 2026-12-22 |
| Multiplikation och division i polär form (`mult_div_polar`) | 35 | 2026-12-22 |

## Fel och ändringar

- 20 skissuppgifter har fått en färdig graf i facit. Tidigare fanns bara en beskrivning i ord.
- 2.44: punkten \(A=(0,3)\) låg till vänster om \(y\)-axeln i figuren. 1.153 hade en skala i heltal trots att \(x=\frac\pi3\) skulle läsas av. 3.49 saknade skuggning.
- 16 figurer som saknade beskrivning för skärmläsare har fått en.
- Dubbletter som fått nya tal: 1.221, 1.223 och 1.296 (skisser), 3.222 (som 3.67), 4.239 (som 4.37) och 4.416 (som 4.86).
- 4.448 och 4.449: ledtråden handlade om de Moivres formel, men uppgiften är en division. Den är utbytt.
- 1.519 svarade bara ”2, 6”. Nu står det vad talen betyder.
- 4.622 ska ha tre decimaler och svarade 0,54. Nu står det 0,540.
- De numeriska svaren i 1.331–1.335, 1.341–1.344, 3.234–3.238 och 4.622–4.627 är kontrollräknade.

### Rond 2, 2026-12-22

- 1.340 hade två lika höga maximum i intervallet men facit gav bara det ena. Intervallet är nu 9 sekunder.
- 2.58 svarade inte på vilken den största effekten är. 2.233 hade fel beteckning på andraderivatan.
- Nio lösningar har fått en graf: 1.336, 1.337, 1.339, 1.340, 1.500, 2.110, 2.278, 2.279 och 2.722.
- Lådan 30 cm × 20 cm fanns på fyra kort. 2.121 har den kvar. 2.131, 2.205 och 2.457 har nya mått med jämna svar.
- Rektangeln under \(y=12-x^2\) fanns på fem kort. 2.12 och 2.22 har den kvar. 2.138 (ny figur), 2.260 och 2.498 har andra parabler.
- Fler dubbletter med nya tal: 2.70, 2.139, 2.147, 2.242, 2.251, 2.262, 2.454 och 2.529.
- Ledtrådar som handlade om fel sak är utbytta i 2.10, 2.484, 2.485, 2.490, 2.491, 2.497, 2.727, 2.728, 2.729 och 2.732.
- Kort med flera svarsrutor men utan a) och b) i frågan skrivs med `ihop` i textfilen. Arbetsbladet får då en sammanhållen lösning.

### Rond 3, 2026-12-22

- 38 figurer med rotationskroppar är omritade, eftersom namnen låg på kurvorna. 3.153 var avklippt innan kurvan nådde \(y=2\). 3.59, 3.108 och 3.113 saknade skuggning och 3.101 och 3.151–3.155 saknade skala.
- 15 lösningar har fått en figur. Åtta av dem visar en sannolikhet som en area: 3.41, 3.160, 3.223, 3.257, 4.541, 4.543, 4.544 och 4.545.
- Dubbletter med nya tal, integraler av storheter: 3.84, 3.89, 3.123, 3.184 och 3.426.
- Dubbletter med nya tal, skivmetoden: 3.74, 3.78, 3.116 b, 3.156, 3.180, 3.219, 3.228, 3.431, 3.434, 3.435, 3.436 och 3.440.
- Dubbletter med nya tal, täthetsfunktioner: 3.30 b, 3.93, 3.99, 3.102, 3.129, 3.131, 3.158, 3.406 och 3.454. \(f(x)=kx\) och \(f(x)=kx(2-x)\) på \(0\le x\le2\) fanns på flera kort.
- Delkorten i Kunskapsgymmet ger ibland ett tidigare resultat, till exempel värdet på \(k\). Sådana ändringar står i `DELTEXT` i figurskriptet.
- 3.13: ledtråden kallade området till vänster om \(x=3\) en triangel. Det är en parallelltrapets.
- 3.476, 3.477 och 3.478 hade ledtrådar som handlade om fel sak. 3.135 hade en mening om statistik som inte hörde dit.
- 3.37 svarar nu också med det största värdet.
- Sannolikheter som läses av i normalfördelningskurvan godtas med 0,5 procentenheters marginal (3.223 och 3.454). 3.130 godtar 63 % och 3.160 godtar svar från 977 till 987.
- Formler som stod som vanlig text är skrivna i LaTeX: 3.428–3.430, 3.432, 3.433, 3.437–3.439, 3.442, 3.443, 3.453, 3.454, 3.456, 3.471 och 3.472.

### Rond 4, 2026-12-22

- **Eget fel, rättat:** åtta kort från rond 3 visade den gamla funktionen i inledningen till delkorten i Kunskapsgymmet, men hade nya svar. Det gällde 3.74, 3.93, 3.99, 3.102, 3.123, 3.129, 3.131 och 3.158. Figurskriptet ändrar nu också `spelIntro`, och ett test jämför inledningen med uppgiften för alla kort i banken.
- 43 inledningar hade en äldre version av figuren än uppgiften. De har nu samma figur.
- 1.44: inledningen jämförde med \(y=\sin x\), men c) är en cosinusfunktion.
- 4.13, 4.32, 4.52, 4.106 och 4.109 visade rötterna redan i uppgiften. Figuren finns nu i facit. 4.32 och 4.52, där rötterna ska markeras, har ett tomt talplan i uppgiften.
- Dubbletter med nya tal, polär form: 4.48, 4.85, 4.87, 4.114, 4.162, 4.197, 4.199, 4.248–4.251, 4.275, 4.288, 4.301 och 4.452.
- Dubbletter med nya tal, ekvationen \(z^n=w\): \(z^4=16\) fanns på nio kort, \(z^3=8\) på sex och \(z^3=-8i\) på fyra. 4.75, 4.81, 4.82, 4.111, 4.163, 4.212, 4.213, 4.214, 4.217, 4.259, 4.260, 4.262, 4.278, 4.285, 4.291, 4.297, 4.303, 4.311, 4.432 och 4.433 har nya högerled.
- 4.207 hade formeln för multiplikation i polär form som första steg, fast uppgiften gäller absolutbelopp.
- Svaren är prövade numeriskt: varje rot är insatt i sin ekvation och varje polär form är jämförd med talet i uppgiften (90 svar).

### Rond 5, 2026-12-22

- **Rättat:** 4.174 b) godkände bara resten som svar, fast frågan gällde hela divisionen. Alla tre delar rättas nu med kvot och rest, och det står i frågan.
- **Rättat:** facit till 4.152 stämde inte med figuren. Figuren visar \(z_1=2+i\) och \(z_2=-1+2i\), men facit räknade med \(4+i\) och \(-1+3i\). Ledtråden till 4.97 gällde fel linje.
- Uppställda divisioner finns nu som figur i facit till 4.16, 4.30, 4.141, 4.166, 4.172, 4.177, 4.182 och 4.266.
- 4.06, 4.10, 4.18, 4.21 och 4.100 visade svaret i uppgiftens figur. Figuren finns nu i facit. 4.06, där mängden ska ritas, har ett tomt talplan.
- 4.124 och 4.302 har nya figurer med skala och etiketter. 18 facit har en figur av mängden.
- Dubbletter med nya tal: 4.16, 4.84, 4.95, 4.142, 4.165, 4.174, 4.183, 4.265 och 4.293 (polynomdivision), 4.18, 4.271, 4.272, 4.289, 4.306, 4.423, 4.426, 4.427 och 4.428 (talplanet).
- Alla divisioner, kvoter, rester och delprodukter är prövade numeriskt (246 kontroller).

### Rond 6, 2026-12-22

- 4.31, 4.38 och 4.128 visade svaret i uppgiftens figur. Den finns nu i facit. 4.31 och 4.38 har den ursprungliga triangeln i uppgiften.
- Nya figurer i facit: trianglar före och efter vridning (4.31, 4.38, 4.66, 4.67), rötter i talplanet (4.128, 4.446) och polynomens grafer (4.330, 4.331, 4.332).
- 4.331 och 4.334 gav de icke-reella rötterna utan att visa hur de fås. Nu divideras de reella faktorerna bort.
- 4.67 bad om hörnens koordinater, men svaret nämnde dem inte.
- Dubbletter med nya tal, polynom: 4.44 c, 4.270, 4.281, 4.334, 4.404, 4.447 och 4.604.
- Dubbletter med nya tal, polär form: 4.66 (vridning medurs), 4.200 a, 4.201 a, 4.253, 4.256, 4.296 b och 4.317. 4.254 och 4.258 har bråkstreck i stället för snedstreck.
- Alla faktoriseringar och divisioner är prövade numeriskt för två komplexa värden (286 likheter).

### Rond 7, 2026-12-22

- 23 facit har fått en graf med streckade asymptoter och markerade extrempunkter (`grenar` i `tools/ma4-figurer-2026-12-21.py`). Skissuppgifterna hade tidigare ingen bild att jämföra med.
- Frågor om var en funktion växer eller avtar har fått svarsformatet `intervall_monotoni` (2.02, 2.90 och 3.424 i Ma3c). \(x\le-2\) och \(x\lt-2\) godtas båda. Tidigare blev den ena formen fel.
- 2.159 hade svarsraden mitt i lösningen. 2.51 och 2.160 hade svar som inte svarade på frågan.
- Dubbletter med nya tal: 2.39, 2.96, 2.114 a och d, 2.199, 2.202, 2.203, 2.226, 2.465, 2.538, 2.650 och 2.651. Delfrågorna i 2.96 är ändrade tillsammans med uppgiften.

### Rond 8, 2026-12-22

- 3.536 angav den största halten till 30,08. Den är 30,07.
- Ledtrådarna om förändringshastigheter skrev ut hela den deriverade formeln. Nu frågar de vilken storhet som beror på vilken.
- 2.188 hade svarsformen i uppgiftstexten. Den står nu bara i `kgInstruktion`.
- Dubbletter med nya tal: 2.15 b, 2.46, 2.73, 2.94 a, 2.140 b, 2.246, 2.412 och 2.570.
- `varden()` i `tools/fy1-rubriker-2026-12-21.py` läste om hela banken för varje kort. Den läser den nu en gång (138 s blev 2,5 s).

### Rond 9, 2026-12-22

- 15 facit om areor har fått en graf med det skuggade området.
- Dubbletter med nya tal: 1.124, 1.287, 1.306 b, 3.01, 3.20, 3.22 c, 3.56 c, 3.92, 3.178, 3.187, 3.198, 3.216, 3.232, 3.419, 3.466, 3.473, 3.475, 3.491 och 3.493.
- Svarsformen (”med tre decimaler”) stod i uppgiftstexten på 35 kort. Den står nu bara i `kgInstruktion`. 4.628 saknade instruktion helt (`tools/ma4-svarsform-2026-12-22.py`).
- Ledtrådarna i 1.40 och 1.64 hörde till fel metod. 1.118 säger nu ”från siffran 12 till siffran 4 på urtavlan”, eftersom ”klockan 12 till klockan 4” kunde läsas som en tid.
- Olikheter och intervall som stod som vanlig text i 3.415, 3.416, 3.420, 3.421 och 3.422 är satta som matematik.

### Rond 10, 2026-12-22

- 13 facit har fått en graf. 2.128 hade den sneda asymptotens ekvation utskriven i figuren till uppgiften, och i 2.232 låg etiketterna över kurvan. Båda har nya figurer.
- Dubbletter med nya tal: 2.80 a, 2.89 c, 2.102 b–d, 2.155, 2.413, 2.414, 2.415, 2.434 och 2.572.
- 2.437 och 2.434 saknade uträkning helt. 2.413 svarade bara med ett decimaltal.
- Ledtrådarna till kvotregeln skrev ut formeln på nio kort. Nu frågar de efter delarna.
- Svarsformen är flyttad till `kgInstruktion` även på 1.81, 1.131, 2.564, 2.594 och 3.59.

### Rond 11, 2026-12-22

- \((1+i)^8\) stod på fyra kort, \(x^3-2x^2-5x+6\) på fyra och \(\tan x\) på tre. Nya tal i 4.58, 4.93, 4.102 a, 4.116 a, 4.121, 4.125, 4.210 a, 4.263, 4.264, 4.267, 4.268, 4.435, 4.455, 4.461, 4.610, 2.25 a, 2.149 a, 2.473, 2.474 och 2.475.
- Alla fyra svar i 4.101 var ja. Nu är två av dem nej.
- 2.473 hade en ledtråd om en helt annan uppgift. 2.723–2.725 hade ledtrådar om det digitala verktyget i allmänhet.
- 2.723–2.726 visar nu derivatans nollställen, alla funktionsvärden som jämförs och en graf.

### Rond 12, 2026-12-22

- 4.140 hade samma tal som 4.88 a, och 3.193 samma område som 4.649. Båda har nya tal.
- 4.441 hade en ledtråd om exponentiella modeller och 3.463 en om räta linjens ekvation. Nu handlar de om uppgiften.
- Flera ledtrådar skrev ut svaret eller hela lösningen, till exempel 4.294, 4.314 och 4.34. De ställer nu frågor i stället.
- 4.419–4.422 hade talen som vanlig text. De är nu satta som matematik.
- Sex facit har fått en figur: 4.294, 4.507, 4.521, 3.193, 3.462 och 3.463.

### Rond 13, 2026-12-22

- Dubbletter med nya tal: 1.278 (samma som 1.546), 1.94 (som 1.89), 1.608 (som 1.588), 2.611 (samma ekvation som 2.608) och 2.578 (hade \(a=b=2\)).
- 14 facit har fått en graf. Skissuppgifterna 1.628 och 1.629 hade ingen färdig skiss i facit förut.
- 1.548 hade en ledtråd om ekvationssystem. Den handlar nu om uppgiften.
- Facit med flera fall (1.89, 1.94, 1.208 och 1.633) visar nu fallen i en tabell.

### Rond 14, 2026-12-22

- Rättat fel: 1.516 frågade om intervallet \(-540^\circ\le x\le3180^\circ\), men facit (6 lösningar) gäller \(-540^\circ\le x\le540^\circ\).
- Samma identitet stod på fyra kort (1.28, 1.42, 1.87 och 1.510). Tre av dem har en ny. 1.251 och 1.256 var också dubbletter.
- Potenser av \(i\): sju kort hade nästan samma tal. 4.273 tränar nu negativa exponenter och 4.295 potenslagarna. Enstaka tal är bytta i 4.57, 4.134 och 4.185.
- Radianer: 1.27, 1.114, 1.171, 1.450 och 1.459 har nya tal. I 1.114 och 1.171 var två deluppgifter varandras svar.
- Andragradsekvationer: 4.143, 4.144 b och 4.511 har nya tal.
- 7 facit har fått en graf.

**Alla facit i Ma4 har nu rubriker.**

## Kvar att göra

- 4.223–4.238 är 16 kort med samma fyra deluppgifter och olika tal.
