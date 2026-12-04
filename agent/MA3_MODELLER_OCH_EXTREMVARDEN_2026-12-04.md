# Ma 3b och Ma 3c, 4 december 2026

37 ersättningsuppgifter behåller befintliga ID:n och spår. Av dem ersätter 29 ordagranna upprepningar utan figur, två en identisk tangentuppgift med samma figur och sex ytterligare kopior där endast typografi eller figurens utförande skilde sig. För varje grupp finns en ursprungsuppgift kvar. NP-exemplaret 1.462 behölls. 2.545 behåller sin NP-källa och kan nu lösas fristående. Banken innehåller fortfarande 3 423 uppgifter.

## Pedagogiska beslut

- Vid modellprövning ska eleven kunna jämföra en prognos med en mätning, en kapacitetsgräns eller ett rimligt värde. Enkla kontroller förekommer redan på E-nivå. I Ma 3c VT 2022 gav uppgift 21c en E-poäng. 2.545 följer nu den bedömningen och anger ålder och längdenhet. Jämförelseunderlaget är bland annat 2.543–2.545, 4.50, 4.85, 4.89 och 4.200. [Provet VT 2022](https://arkiv.edusci.umu.se/np/np-2-4-prov/Ma3c-vt22.pdf)
- 2.415 håller ihop beräkning och modellprövning på pappret. Båda träningskorten har försäljningsuppgifterna och salongens kapacitet. I den öppna pappersfrågan skriver eleven en förklaring. I träningen väljer eleven en förklaring.
- 3.1058 och 3.1114 kräver att eleven undersöker de tillåtna produktionsmängderna. I 3.1076 ger två omgångsstorlekar samma lägsta kostnad. I 3.1085 ska eleven bestämma alla avgifter som gör 50 delar optimalt, inklusive avgifter där två heltal delar förstaplatsen.
- Den gamla integralen i 3.948 finns kvar. 3.967 använder en flödesgraf, 3.1030 prövar energitolkning och 3.1097 söker den övre integrationsgränsen. Text, tabellvärden i löptext och formler ger underlaget i övriga ersättare. En färdig graf skulle exempelvis ge bort ändpunktens roll i 3.1058.
- 3.1088 tillåter både GeoGebra och miniräknare för numerisk integrering. 3.967 kan lösas direkt med den givna figurens rutor. 2.545 tillåter miniräknare för exponentialvärdet. Samtliga ändrade uppgifter och båda delkorten har fått verktyg bedömda utifrån det aktuella innehållet.
- 17 av de 38 ändrade uppgifterna är E, 20 är C och en är A. Öppna förklaringar har manuellt facit. Entydiga tal och förklaringsalternativ har maskinrättning.

## Kontroller

De nya regressionstesterna finns i `tools/ma3-modeller-extremvarden-2026-12-04.test.js`. Bankvalidatorn gav noll fel i Ma 3. De 27 kvarvarande varningarna jämförs med 52 före arbetet. Validatorns textnormalisering kan bland annat jämställa olika tecken, derivator och figurer. Exempelvis har 1.27 och 1.32 olika nollställen i figurerna.

I Kunskapsgymmets lokala Chromium-vy visades alla 39 berörda kort inklusive facit i två fönsterbredder. De 20 självrättande korten prövades med rätt och fel svar i båda lägena. Testet för träningsnivån hos äldre sinussatskort var rött redan på ursprungsversionen och berör andra ID:n.
