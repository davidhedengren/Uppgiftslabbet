# Matf1: rubriker och formler i facit

Kvalitetslyftet fas 5. Samma arbetssätt som i [Ma4](MA4_RUBRIKER_2026-12-21.md): varje steg får en rubrik som namnger regeln eller formeln, uträkningen står på egna rader och svaret sist ([FACITMALL](FACITMALL.md)).

- Texterna: `tools/matf1-rubriker-<område>-2026-12-21.txt`
- Facit skrivs av `tools/matf1-rubriker-2026-12-21.py`, figurer och ändrade uppgiftstexter av `tools/matf1-figurer-2026-12-21.py` (körs först)
- Test: `tools/matf1-rubriker-2026-12-21.test.js`. Likheterna räknas efter med `tools/fy1-rubriker-rakna-2026-12-21.py matf1`

Från början saknade 1 185 av 1 784 facit rubriker.

| Område | Kort | Klart |
| --- | --- | --- |
| Aritmetiska och geometriska talföljder (`aritm_geom_talfoljder`) | 37 | 2026-12-22 |
| Tillämpningar av talföljder (`talfoljder_tillampningar`) | 55 | 2026-12-22 |
| Inledning till talföljder (`inledning_talfoljder`) | 32 | 2026-12-22 |
| Rekursionsformler (`rekursionsformler`) | 30 | 2026-12-22 |
| Multiplikations- och additionsprincipen (`mult_add_principen`) | 50 | 2026-12-22 |
| Lådprincipen (`ladprincipen`) | 41 | 2026-12-22 |
| Permutationer (`permutationer`) | 57 | 2026-12-22 |
| Kombinationer (`kombinationer`) | 70 | 2026-12-22 |
| Binomialsatsen (`binomialsatsen`) | 71 | 2026-12-22 |
| Mängder, grunder (`mangdlara_grund`) | 21 | 2026-12-22 |
| Mängdoperatorer (`mangdoperatorer`) | 22 | 2026-12-22 |
| Venndiagram (`venndiagram`) | 54 | 2026-12-22 |
| Kombinatorik och sannolikhet (`kombinatorik_sannolikhet`) | 92 | 2026-12-22 |
| Delbarhet och primtal (`delbarhet_primtal`) | 33 | 2026-12-22 |
| Gemensamma faktorer (`gemensamma_faktorer`) | 33 | 2026-12-22 |
| Talbaser (`talbaser`) | 31 | 2026-12-22 |
| Kongruens (`kongruens`) | 71 | 2026-12-22 |
| Induktionsbevis (`induktionsbevis`) | 25 | 2026-12-22 |
| Indirekta bevis (`indirekta_bevis`) | 30 | 2026-12-22 |
| Direkta bevis (`direkta_bevis`) | 23 | 2026-12-22 |
| Generaliserade integraler (`generaliserade_integraler`) | 31 | 2026-12-22 |
| Förändringshastigheter (`forandringshastigheter`) | 80 | 2026-12-22 |
| Tillväxt med begränsning (`tillvaxt_begransning`) | 24 | 2026-12-22 |
| Homogena differentialekvationer av andra ordningen (`homogena_andra`) | 35 | 2026-12-22 |
| Inhomogena differentialekvationer av andra ordningen (`inhomogena_andra`) | 33 | 2026-12-22 |
| Riktningsfält och Eulers metod (`riktningsfalt_euler`) | 33 | 2026-12-22 |
| Förändringsmodeller (`forandringsmodeller`) | 71 | 2026-12-22 |

### Rond 1, 2026-12-22

- Kvoten i en geometrisk talföljd heter \(k\) i alla facit, som på formelbladet. Förut blandades \(k\) och \(q\). I 2.185 står \(q\) kvar, eftersom svarsrutan heter så.
- Allmänna stycken som stod likadant på många kort är borta. De gällde ofta något annat än uppgiften.
- 2.181, 2.183 och 2.185 var nästan samma uppgift som andra kort och har nya tal.
- Fyra kort handlade om läktare. 2.186 handlar nu om sparande och 2.441 om simträning.
- 2.442 frågade om ”en storhet”. Nu är det elbilar. I 2.617 ökade en månadslön med 5 % varje månad till 90 555 kr. Nu är det försäljningen i en webbutik.
- 2.03 hade en svarsinstruktion som hörde till en annan uppgift.

### Rond 2, 2026-12-22

- 2.421, 2.430 och 2.438 var samma räkning som andra kort. Nu tränar de en summa som inte börjar på 1, en geometrisk summa och att bestämma en plats i en talföljd.
- Ledtråden till 2.697 b visade decimaltalet 1,2 i stället för värdena 1, 2, …
- 2.699 hade avrundningen i uppgiftstexten. Den står nu i instruktionen, tillsammans med att svaret ska vara i procent.
- Rekursioner räknas nu ut steg för steg med insatta tal. Förut stod ofta bara värdena.

### Rond 3, 2026-12-22

- 7 kort frågade samma sak som ett annat kort och har fått nya tal eller nya sammanhang: 1.506, 1.575, 1.577, 1.581, 1.610, 1.611 och 1.613. Beviset i 1.151 var samma som i 1.51 och 1.64 och gäller nu tal med skillnaden 10.
- 1.387 och 1.389 hade villkor som var svåra att förstå (”förbjudna, oberoende av de andra platserna”). Nu är det ett passernummer och ett bokningsnummer med samma svar som förut.
- Inledningen till 1.172 visade decimaltalet 1,2 i stället för talen 1, 2, …
- Bevis med lådprincipen har alltid samma gång: lådor och föremål, hur många som ryms, slutsats.

### Rond 4, 2026-12-22

- 16 kort frågade samma sak som ett annat kort, till exempel pokerhanden på tre kort och hockeylaget på två. De har fått nya tal eller nya sammanhang: 1.74, 1.154, 1.196, 1.216, 1.467, 1.469, 1.590, 1.596, 1.597, 1.599, 1.600, 1.601, 1.629, 1.642 och 1.740 b och c.
- Rubriken säger om ordningen spelar roll (permutationer) eller inte (kombinationer). Den återkommande textraden ”Eftersom bara vilka objekt som väljs är viktiga …” är borttagen.
- 1.91 och 1.217 har fallen i en tabell i stället för i en lång summa.
- Svarens enhet stämmer med frågan. ”ord” och ”sätt” stod på kort som frågar efter koder och rader.

### Rond 5, 2026-12-22

- Dubbletter med nya tal eller ny fråga: 1.547 (samma som 1.545), 1.566 (delmängder med minst ett element), 1.567 (från 64 delmängder till antalet element), 1.569, 1.571 och 1.574, där svaret nu är nej.
- 1.111 sa ”mellan 2 och 20” fast båda talen ska vara med. Nu står det ”från 2 till och med 20”.
- 1.15 har påståenden i en vanlig a–b-lista. Svarsformen i 1.790 är flyttad till instruktionen.
- Binomialfacit har alltid samma gång: allmän term, rätt exponent, koefficient. Fullständiga utvecklingar utgår från raden i Pascals triangel.
- Två tester uppdaterade för de nya talen: energi-kombinatorik och felrapporter-2026-10-10.

### Rond 6, 2026-12-22

- Området hade samma sju uppgifter på två till fyra kort var, oftast med bara A, B och C. 17 kort har fått ett sammanhang eller en ny fråga: 1.205, 1.319, 1.320, 1.322, 1.330, 1.333, 1.334, 1.335, 1.347, 1.348, 1.350, 1.351, 1.360, 1.365, 1.368, 1.369 och 1.563.
- Nya frågetyper: exakt en av tre (1.368), ingen av tre (1.350), snittet från differensen (1.330) och bara den ena (1.205).
- 1.348 hade svaret 0 och 1.360 hade samma tal i frågan och svaret. Båda har nya tal.
- 1.18 och 1.472 visar alla områden i en tabell, så att det syns varför gränserna blir som de blir.
- Ledtrådarna till bevisen 1.340 och 1.346 gällde en annan sorts bevis. De är omskrivna.

### Rond 7, 2026-12-22

- Facit räknar alla urval, sedan de gynnsamma, och delar till sist. ”Minst” delas upp i fall eller löses med komplementhändelsen.
- Rättade ledtrådar: 1.695 b frågade om kungar i stället för spader. 1.719 a och 1.720 b hörde till den andra deluppgiften. 1.712 b, 1.713 a och b, 1.714 a och 1.728 b visade hela formeln.
- 1.619 var samma uppgift som 1.709 b. Den frågar nu efter minst 5 rätt.
- 1.686 handlade om kaniner som inte överlever året. Den handlar nu om honor och hanar, med samma svar.
- ”Svara med ett helt antal” är borttaget ur 1.696, 1.708, 1.725 och 1.728. Frågorna börjar med ”Hur många” eller ”Vilket antal”.

### Rond 8, 2026-12-22

- Delbarhet kommer före kongruens i kapitlet. Facit räknar därför med rester och multipler, inte med kongruenser.
- Skrivsättet är detsamma överallt: \(\text{SGD}(84, 126)\) och \(\text{MGM}(18, 24)\). Förut fanns sgd, SGD, mgm och MGM om vartannat.
- 2.555 var samma uppgift som 2.61. Den har nu två tal utan gemensam faktor.
- Tolv kort med samma frågetyp har fått en ny fråga: 2.335, 2.336, 2.517, 2.522 (delbarhet med 11), 2.549 (jämna delare), 2.551, 2.555, 2.584 (minsta talet med 10 delare), 2.163 (brädor), 2.556 (cyklister), 2.664 (lyktstolpar) och 2.62 (deluppgifter).
- 2.666 visar hur många \(n\) som ger varje värde i en tabell i stället för Eulers φ-funktion.
- Ledtrådar som gav hela regeln är omskrivna till frågor.

### Rond 9, 2026-12-22

- Induktionsbevisen har samma tre rubriker: Basfall, Induktionsantagande och Induktionssteg. Induktionssteget visar varje omskrivning på en egen rad.
- Ett direkt bevis börjar med att antagandet skrivs med variabler. Ett indirekt bevis säger först vad som ska visas eller antas.
- 2.30 och 2.586 var samma uppgift. 2.586 frågar nu efter den sista siffran i \(3^{2026}+7^{2026}\).
- 2.150 var samma bevis som 2.136. Kortet handlar nu om att \(n^3-n\) är delbart med 24 för udda \(n\).
- Nya frågor eller sammanhang: 2.92 (äpplen), 2.93, 2.95, 2.196 (lag), 2.535 (hisskontroll), 2.536 (räkna bakåt), 2.538 (julafton) och 2.558.
- 2.66 löses med delbarhet och slutsiffra i stället för tre kongruenser i följd.
- 2.59 visar också varför \(\sqrt6\) är irrationellt.
- Ledtråden till 2.77 gällde kontraposition, men uppgiften är ett motsägelsebevis. Den är omskriven.

### Rond 10, 2026-12-22

- Förändringshastigheter har samma gång överallt: skriv sambandet, derivera med avseende på tiden, sätt in värdena.
- Derivatorna skrivs \(\frac{dA}{dt}\). Sekans är borttaget. Derivatan av \(\tan v\) skrivs \(\frac{1}{\cos^2v}\).
- Tio dubbletter om förändringshastigheter har fått nya sammanhang, till exempel pizzadeg (3.246), isfläck (3.248), isbit (3.252), regntunna (3.265) och en gas under en kolv (3.307).
- Generaliserade integraler räknas till en gräns \(b\) eller från en gräns \(a\), och sedan undersöks gränsvärdet. 3.88 och 3.270–3.274 har nya integraler.
- Den logistiska lösningen skrivs på samma sätt i alla kort. 4.359 (abborrar), 4.496 (harar) och 4.499 (fågelkoloni) har fått sammanhang.
- Ledtrådarna visade ofta hela den deriverade formeln. De är nu frågor.
- `facit-enhet-2026-11-06` väntar sig nu cm² och cm³ i text i stället för i formel.

### Rond 11, 2026-12-22

- Andra ordningens ekvationer har samma gång överallt: karakteristisk ekvation, lösningsform efter rötterna, partikulärlösning, villkor.
- Resonansfallen visar varför ansatsen måste multipliceras med \(x\) och har hela insättningen.
- Eulers metod räknas steg för steg med startpunkten i rubriken.
- Dubbletter har fått nya ekvationer: 4.12 b, 4.30, 4.32, 4.34, 4.39, 4.81, 4.102, 4.128, 4.155, 4.169, 4.171, 4.173 och 4.26. 4.111 handlar nu om en bakterieodling.
- 4.05 är nu en flervalsfråga och rättas automatiskt. Det gör också 4.119 och 4.153. 4.386 hade fel svarsformat.
- Kunskapsgymmet godtar nu Ccos3x+Dsin3x utan mellanslag.
- 4.130, 4.170 och 4.167 hade ledtrådar som hörde till andra uppgifter. Alla ledtrådar är nu frågor.

### Rond 12, 2026-12-22

- Alla avsvalningskort räknar på temperaturskillnaden mot omgivningen: exponentiell modell eller samma faktor under lika långa tider.
- Blandningsproblem skrivs som inflöde minus utflöde. Jämvikten är steget där derivatan är 0.
- Fallrörelser börjar i Newtons andra lag. Ordet är gränshastighet i alla kort.
- Dubbletter har fått nya sammanhang: algskörd (4.487), träföremål (4.488), läkemedel (4.491), näringssalter i en damm (4.18), koldioxid i ett klassrum (4.162), lodjur (4.308), te (4.310), limpa (4.505) och fallskärm (4.511).
- 4.59 löses med en ansats i stället för med integrerande faktor, som inte ingår i kursen.
- 4.96 rättas som ett tal och 13 kort visar nu vilken enhet svaret ska ha.
- Derivator i frågetexterna skrivs med kursivt d (4.555, 4.560 och 4.562).
- Ledtrådarna visade ofta hela modellen. De är nu frågor.

## Kvar att göra

- 0 facit utan rubriker.
