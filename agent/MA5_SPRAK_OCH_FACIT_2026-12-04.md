# Språk, variation och facit i matematik 5

Granskningen den 4 december 2026 omfattade en inventering av 1 703 huvuduppgifter och 605 delkort. I vart och ett av de 35 områdena lästes ett urval av frågor tillsammans med sina lösningar. Därutöver följdes återkommande formuleringar, korta lösningar, exakta upprepningar och misstänkta räkne- eller visningsfel upp i hela banken. Den matematiska närläsningen var ett urval.

| Kapitel | Uppgifter | Reviderade | Bedömning och exempel |
|---|---:|---:|---|
| Mängdlära och kombinatorik | 600 | 68 | Banken växlar mellan figurtolkning, beräkning och bevis. I 1.169 räknar eleven delmängder på två olika sätt. Flera av de enklare uppgifterna upprepade samma situation med nya tal. I 1.381 får eleven nu använda multiplikationsprincipen baklänges. I 1.337, 1.349 och 1.367 förklaras varför snittet måste tas bort från vardera mängden när eleven söker ”exakt en”. |
| Talbaser, kongruens, rekursion och bevis | 478 | 21 | I 2.37 framgår var induktionsantagandet används. Bland de enklare metodfrågorna fanns flera varianter av ”Du vill visa …”. Frågorna och lösningarna har preciserats. 2.346 visar nu båda riktningarna i beviset om gemensamma delare. I 2.701 behålls exakta mellanresultat till sista avrundningen. |
| Derivata och integraler | 251 | 12 | I 3.288 kopplas arean mellan två kurvor till rätt integrationsgränser. Vid generaliserade integraler var hänvisningar till en regel ibland kortare än det resonemang eleven ombads föra. 3.157 visar nu uttrycket vid den ändliga gränsen och vad som händer när gränsen växer. 3.62 behandlar även fallet där den primitiva funktionen är en logaritm. |
| Differentialekvationer | 374 | 10 | I 4.330 motiveras stabilitet genom att undersöka lösningar på bägge sidor om jämvikten. Åtta andra facit började med samma uppmaning att tolka en modell. De visar nu hur den aktuella modellen fungerar. I 4.483 framgår exempelvis hur tankens växande volym ändrar koncentrationen i utflödet. |

Antalen avser den reviderade bankens kapitel. 2.548 har kvar sitt ID men hör nu till lådprincipen i kapitel 1. Totalt ändrades 111 huvuduppgifter, varav 41 fick ny frågetext och 100 reviderat huvudfacit. I fem huvuduppgifter ändrades även själva delkorten. Sju par med identisk frågetext fick skilda uppgifter. Bland annat prövar 1.550 exakt två kronor och 1.559 högst en krona. I 2.516 och 2.524 använder eleven minsta gemensamma multipel för att hitta nästa tillfälle respektive räkna antalet tillfällen under en viss tid.

## Kontroll av facit och visning

- I 28 sannolikhetsfacit jämfördes bråk, decimal och procent som rationella tal. Exempelvis är 14/95 ungefär 0,1474, medan 1/4 är exakt 0,25. Facit skiljer på de två fallen.
- I 4.523 avslöjade den andra frågan resultatet på den första. Provbladet hänvisar nu till tillväxthastigheten vid 30 individer. Det separata träningskortet ger värdet 48,75 individer per år. I 4.525 skiljer frågan på en bärförmåga och ett största värde som faktiskt uppnås.
- De omarbetade räkneuppgifterna kontrollerades mot svaren, även när svaret kan skrivas som bråk eller i procent. 4.467 har givna värden på massa, tyngdacceleration och motståndskoefficient och tillåter miniräknare. I de sex öppna modellfrågorna 4.468, 4.474, 4.478, 4.479, 4.483 och 4.484 räcker ett resonemang.
- Bankvalidatorn gav noll fel. De två kvarvarande dubblettvarningarna jämställer olika uttryck: sinus och cosinus i 3.14 och 3.31 samt differens och snitt i 1.480 och 1.568.
- De åtta Python-sviterna för Ma 5 kontrollerade bland annat integraler, derivator, differentialekvationer och begynnelsevillkor. Riktade regressionstester finns i `tools/ma5-sprak-facit-2026-12-04.test.js`. I Kunskapsgymmets lokala Chromium-vy granskades visningen av 122 berörda kort med facit på mobil- och datorbredd. Rätt och fel inmatning prövades på 17 kort i båda lägena. Uppgiftslabbets visningsfunktioner kontrollerades också för alla 111 huvuduppgifter, inklusive att de sex frågorna om bevismetod fick synliga svarsalternativ.

Av de 1 846 befintliga JavaScript-testerna i masterrepot föll samma 96 före och efter ändringen. De tre nya regressionstesterna kördes separat och gick igenom.

## Variation på högre nivå

Det finns 131 A-märkta uppgifter. De 39 uppgifterna om linjär approximation och de 29 om primitiva funktioner, integraler och area är fördelade på E och C. E- och C-uppgifterna fyller en funktion som mängdträning. Ett sätt att bredda just dessa områden vore att låta eleven avgöra när två tangentapproximationer ger över- och underskattningar eller ställa upp och motivera en area där en parameter avgör vilka kurvor som avgränsar området.

## Uppföljning med fem A-uppgifter och granskning av deluppgifterna

3.358–3.360 breddar linjär approximation. Eleven avgör för vilka exponenter tangenten ligger över en potenskurva, härleder exakta gränser för en kvadratrot och använder två tangenter och en sekant för att avgränsa energin i ett batteri. Beräkningarna är valda för handräkning. I 3.361 och 3.362 styr en parameter var en integral ska delas respektive vilken del av ett område som ska integreras. Miniräknare är tillåten i de båda areauppgifterna. Alla fem kräver en motivering. Kunskapsgymmet rättar slutvärdet eller de namngivna gränserna och låter sedan eleven jämföra sitt resonemang med lösningen.

I 15 äldre huvuduppgifter förtydligades frågan eller de uppgifter som eleven behöver i varje del. I 1.727 står antal skott och träffsannolikheter kvar i alla tre delarna. I 2.160 får varje del en fråga och en lösning med rätt delbarhetsregel. I 4.487 framgår när trädgårdsägaren börjar ta bort sniglar och vilket begynnelsevillkor som gäller. Övriga berörda uppgifter är 1.36, 1.657, 2.55, 2.110, 2.131, 2.153, 2.178, 2.185, 2.470, 3.316, 4.134 och 4.172.

### Verifiering

- I Uppgiftslabbets bladvy renderades samtliga 1 708 Ma 5-uppgifter med facit i Chromium vid 390 och 1 280 pixlars fönsterbredd. Kontrollen omfattade synlig frågetext, facit, listor, matematik och textbredd. I utskriven PDF och exporterad Word-fil kontrollerades att den fortsatta listan i 4.487 börjar med c).
- I Kunskapsgymmet renderades 668 spelbara vyer per skärmbredd, inklusive samtliga 604 kort i Ma 5-kedjorna. Aktuell del, bokstav, svarsfält eller alternativ, figurer och visat facit kontrollerades. Skidskytteuppgiften och snigelmodellen granskades också som återupptagna pass på mobil. Alla fem nya uppgifter prövades med rätt och fel inmatning. Det korrekta svaret följdes genom den manuella jämförelsen av motiveringen.
- I de åtta gemensamma bankerna jämfördes text, figurer och tabeller i 11 286 delkort med innehållet i den gemensamma inledningen och den aktuella delen. Uppgiftslabbets bladbyggare kontrollerades också för 6 896 uppgifter med delkort, listor eller flera svar.
- Ma 5-validatorn gav noll fel och de två tidigare beskrivna likhetsvarningarna. De matematiska testerna för integraler och linjär approximation kontrollerar även de fem nya svaren. I Kunskapsgymmets äldre testfiler `delkort.test.js` och `dolda-delkort.test.js` föll samma sju av 41 tester före och efter ändringen.
