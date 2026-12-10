# Ma2 ekvationssystem i tillämpningar: påfyllnad 2026-12-10 (omgång 38)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter. `ekvationssystem_tillampningar` (Ma2 kapitel 1, `kurs` 2a, 2b
och 2c) hade 56 kort, många om biljetter och kaféer. Omgången lägger till 32 nya kort, 1.1657–1.1688, med `tillagd`
”ma2 ekvationssystem tillampningar 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har
området 88 kort.

| Delmoment | Nya kort |
|---|---|
| Ekonomiska problem med ekvationssystem | 13 |
| Blandnings-, rörelse- och talproblem | 14 |
| Ställa upp ekvationssystem | 5 |

## Innehåll

- **Nivå 1:** vilket system som beskriver en klätterhall (flerval), cykeluthyrning (fast avgift och pris per timme),
  en planka som sågas i två delar (figur), släpvagnar (avläsa skärningspunkten i en graf), sura och söta godisbitar,
  vad \(2x+3y=22\) betyder i en basketmatch (flerval), potatis och morötter, kanot med och mot strömmen (figur), ankor
  och får, kontrollera Hugos pizzapriser (flerval), en rektangulär odling (figur) och bowling.
- **Nivå 2:** luvtröjor med och utan tryck, mjölk och grädde (figur), flygplan i medvind och motvind, simhallens
  årskort (graf, från vilket besök det lönar sig), ett tvåsiffrigt tal, kafeterian, en lösning som inte är ett heltal
  (flerval: någon uppgift stämmer inte), elräkningar i en tabell, äggkartonger och åldrar för 5 år sedan och om 7 år.
- **Nivå 3:** priser före en rea med olika procentsänkningar, cyklister i två årskurser, löpning och gång (figur),
  temperaturen där Celsius och Fahrenheit visar samma tal och när ett UF-företag går med vinst (graf).
- **Nivå 4:** kontantkort (pris per minut och sms, sedan en ny kostnad), största mängden saltlösning när den starka
  lösningen tar slut och en cykeltur utan vind.
- **Nivå 5:** två taxibolag där B beskrivs relativt A (lika pris och skillnaden vid 40 km) och en rulltrappa
  (stå still och gå mot trappans riktning).

## Regler

- Alla svar är unika i området. Taxikortet fick nya tal, eftersom [25, 15] krockade med 1.239 (som har svaren som
  text, ”25” och ”15”). `Omgang.main` jämför svaren som JSON-text, så regressionstestet normaliserar talen.
- Rätt flervalsalternativ står aldrig först, och varje fel alternativ har en kommentar.
- Facit följer FACITMALL: specifika rubriker med formel, insättning, kontroll och en svarsrad som stämmer med
  `rättSvar`. Inga ord från listan över förbjudna ord, ingen `kgInstruktion`.
- Miniräknare där talen kräver det (decimaler, procent, stora tal), inte på nivå 1.

## Granskning

- Alla 32 kort lästa i textform (fråga, alternativ, ledtråd och facit). Alla åtta figurkort renderade. Rättat efter
  genomläsning: etiketterna ”utan kort” och ”intäkt” låg på linjerna och är flyttade, kärlen i mjölkfiguren har fått
  namn, och ett facitsteg i 1.1685 är omskrivet.
- `node tools/granska-uppgifter.js`: inga fynd för 1.1657–1.1688 (och inte heller för omgång 37, 2.1934–2.1965).
- `node tools/granska-svg.js` (körd ensam): inga fel. Axeltitlarna (mil, besök, påsar, kr) låg på den yttersta rutlinjen i 1.1660, 1.1672 och 1.1683; graferna går nu ett halvt steg längre än sista rutlinjen. Etiketten A i 1.1660 flyttades bort från en rutlinje, och pilen mot strömmen i 1.1664 kortades så att den inte når texten. Kvar finns bara EDGE_CLIPPING på bakgrundsrektanglarna och etiketter med vit kant som korsar ljusa rutlinjer.
- Tester: `tools/ma2-ekvationssystem-tillampningar-2026-12-10.test.js` (räknar om varje svar) och Kunskapsgymmets
  `tools/ma2-ekvationssystem-tillampningar-2026-12-10.test.js` (appens rättning av talpar med och utan enhet,
  negativa svar och flerval). Äldre tester `ma2-omgang-6`, `ma2-omgang-9` och `ma2-niva1-ekvationssystem` går igenom;
  `sprak-2026-11-17` fallerar som tidigare bara på äldre kort (2.540 m.fl.).

## Filer

- `tools/bygg-ma2-ekvationssystem-tillampningar-2026-12-10.py` (`--skriv`)
- `tools/ma2-ekvationssystem-tillampningar-2026-12-10.test.js`
