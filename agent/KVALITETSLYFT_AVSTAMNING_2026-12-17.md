# Avstämning den 17 december efter Mätning, storheter och enheter

Uppgiftslabbet 3547cce och Kunskapsgymmet e5affce. Alla åtta gemensamma uppgiftsbanker och
`strukturai.js` var parvis identiska. Inga ändringar i bankerna eller tjänsternas kod i denna avstämning.

## Först i Kunskapsgymmet – Ma1 3.186 a

**Öppet fel.** 3.186 tillhör spår 1b. Ett sparkonto med 15 000 kr och 4,2 % årsränta har
förändringsfaktorn 1 + 4,2/100 = 1,042. Efter ett år är kapitalet 15 630 kr.
Svaret `15000*1,042^n` godtas. Felsvaret `15000*1,42^n` skulle ge 21 300 kr.
Rättningen av det svaret avbröts efter 12 sekunder i lokalt Chromium.

Första jämförelsen av högerleden underkänner svaret korrekt. Därefter söker
`delSvarRatt` efter n eller k i facit utan att skilja på stora och små bokstäver.
Den hittar funktionsnamnet K i `K(n)` först. Nästa försök byter därför ut n i elevens exponent
mot K. Spårningen visar att `symbolicZero` då skickar skillnaden mellan `15000*1.42^k` och
`15000*1.042^n` till Nerdamers `simplify`. Där stod körningen kvar när den avbröts.
Se även [den första rapporten](KVALITETSLYFT_FAS5_MA1_2026-12-16.md#ränta-2026-12-16).

**Lokalt försök.** I webbläsarens minne hoppade vi över det extra variabelbytet när facit
började med ett funktionsnamn K eller N med argument n eller k. Alla 10 korrekta och
12 felaktiga svar gav förväntat booleskt resultat. De sju jämförelserna var Ma1 2.188a,
2.191, 2.193a, 6.26, 6.39b, 6.85 och 6.86a. Facitkontrollen omfattade 22 huvuduppgifter
och delkort sammanlagt. Miniräknare är tillåten på alla åtta modellkorten. GeoGebra är
avstängt där och tillåtet på huvuduppgifterna 2.188 och 3.186 som också innehåller
numeriska delproblem. Inga verktygsbeslut ändrades.

**Nästa steg när fas 6 släpper index.html.** Avgränsa variabelbytet så att funktionsnamn
aldrig blir exponenter. Kontrollera även att avsedda byten av heltalsparameter i
trigonometriska lösningar fungerar och att ett godtyckligt byte av oberoende variabel
inte ger rätt. Testa med och utan vänsterled. Inget försök är infört i Kunskapsgymmet.

Kör [svarsfallen](../tools/ma1-exponentialmodeller-2026-12-17.varianter.json) med en yttre
tidsgräns eftersom sidans JavaScript kan blockeras. Linux med Playwright, Chromium och
DEPS enligt [kontrollskriptet](../tools/kg-sjalvrattning-kontroll.cjs) kan använda följande kommando.

```sh
timeout -k 2s 30s node tools/kg-sjalvrattning-kontroll.cjs ma1 uppgifterma1.js \
  tools/ma1-exponentialmodeller-2026-12-17.varianter.json 3.186 2.188 2.191 2.193 6.26 6.39 6.85 6.86
```

## Var fortsätter granskningen?

- Ma1a kapitel 7 har sju områden med 306 uppgifter kvar efter de första tre.
  Uppskattning och överslagsräkning har 42. Bedöm ett helt pass och kontrollera att
  avrundningar och svarstoleranser passar frågans krav på noggrannhet.
- [Mallserierna](../granskning/2026-12-16/mallserier.md) har räknats om. Med samma metod som i
  ursprungsgranskningen gick matematik och fysik från 61 grupper med 203 uppgifter till 41 med 136.
  Den bredare variantnyckeln ger nu 42 grupper med 141 uppgifter. Grupperna är läsunderlag.
  En serie kan vara avsiktlig mängdträning.
- [Återkopplingen](../granskning/2026-12-16/aterkoppling.md) gav samma resultat som vid förra
  körningen. De återstående träffarna ligger i undantagna områden.
- 114 tester av kvalitetslyft, variantnyckel och validator samt åtta av urvalet i Kunskapsgymmet
  gick igenom. Den separata AI-sviten gav åter 167 av 181 godkända. Börja med
  `tools/ai-nivaer-2026-11-11.test.js`, som anropar `spelDelar.map` trots att 16 uppgifter saknar
  `spelDelar`. Kontrollera de fristående uppgifterna för sig när testet anpassas.
