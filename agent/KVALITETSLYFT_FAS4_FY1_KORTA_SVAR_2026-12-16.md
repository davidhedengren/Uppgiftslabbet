# Fy1 · Återkoppling i flervalsfrågor, 16 december 2026

## Resultat

63 kort, 88 ändrade kommentarer. De 62 rätta alternativ som bara visade ”Rätt.” utanför medicinska metoder har nu egna förklaringar. De fyra markerade korten i medicinska metoder är orörda enligt lärarens avgränsning. Inget anrop till en AI-tjänst behövs i elevpasset.

- Kapitel 3–8 omfattar 31 sådana kort och 8.5c. I fjäderfrågan 4.1164 får eleven prova samma kraft på båda fjädrarna. 10 N ger 5 cm respektive 2 cm. Kvoten 5/2 förklarar faktorn 2,5.
- I 8.5c förklarar felvalet om kall luft att värmen kommer ut på baksidan i samma rum. Den rätta kommentaren förklarar varför temperaturen stiger. Elenergin till kompressorn blir värme i rummet. Eleven får de två delarna av resonemanget en gång var. Se [mobil](../granskning/2026-12-16/fas4/korta-svar/mobil-8.5c.png) och [dator](../granskning/2026-12-16/fas4/korta-svar/dator-8.5c.png).
- Kapitel 9 omfattar 31 kort om bland annat strålning, sönderfall och kärnreaktioner. I 9.502 kan eleven följa pilen från åtta neutroner och sex protoner till sju av varje. En neutron har omvandlats till en proton.
- Alla 63 id:n, frågornas nivåer, verktyg och de rätta alternativens positioner i bankfilen är bevarade. Miniräknare är tillåten enligt fysikbeslutet. GeoGebra behövs inte. Även delarna i 8.5 har kontrollerats.

## Tre preciseringar i uppgifter och facit

| Kort | Ändring och motivering |
|---|---|
| 9.469 | Jämför klyvning av uran-235 med fusion av väte till helium. Båda exemplen frigör energi. Man kan inte dra den slutsatsen för alla tänkbara reaktioner. |
| 9.520 | Summan av masstalen och den totala elektriska laddningen bevaras. En utsänd elektron bidrar till laddningen. Kärnans atomnummer kan ändras. |
| 9.569 | Järn-56 ligger nära maximum i bindningsenergi per nukleon. Vid sammanslagning av två järn-56-kärnor blir nukleonerna svagare bundna. Frågan, rätt alternativ och facit är nu samstämmiga. |

Jämförelsekort var 9.32, 9.33, 9.65, 9.515, 9.516, 9.754 och 9.905. Rättningsflaggorna är oförändrade. Ändringar utöver kommentarer omfattar två frågetexter, två alternativtexter och tre facit.

## Uppgiftslabbets bankvy

När det redan finns en svarsrad med samma text som det enda rätta alternativet lägger vyn till bokstaven i raden. Exempel i [9.569 på mobil](../granskning/2026-12-16/fas4/korta-svar/ul-9.569.png). Jämförelsen bortser från extra mellanrum och avslutande punkt. Öppna frågor, flera rätta, flera svarsrader och avvikande förklaringar behåller den tidigare visningen. Prov, PDF och Word är oförändrade.

Vid kontrollen fick 644 uppgifter en gemensam svarsrad. Det var 312 i Fy1, 30 i Fy2, 99 i Ma1, 84 i Ma2, 87 i Ma3, 14 i Ma4 och 18 i Ma5.

## Kontroller och nästa steg

- Bygg med `python tools/bygg-fy1-korta-kommentarer-2026-12-16.py --skriv`. Skriptet kontrollerar alternativens texter och äldre kommentarer. En ny körning på samma bank ger noll ändringar. Kör `node tools/bygg-mallserier.js` för rapporten.
- Regressionstester i `tools/fy1-korta-kommentarer-2026-12-16.test.js` och `tools/bank-facit-flerval-2026-12-16.test.js`. Även fas 4:s ursprungliga Fy1-test, fristående delkort, eleffekt, variantnyckel och granskningsverktyg har körts.
- `tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs` provar nu varje rätt val och varje felval för sig, poängen och vilka kommentarer som syns. Kör med miljövariabeln `KORT` satt till de kommaseparerade id:na från det nya testet. Alla 63 kort samt det tidigare urvalet om 94 kort prövades i Chromium med 390 och 1280 px bredd. Uppgiftslabbets tre preciserade frågor provades med öppet facit på 390 och 1366 px.
- Separat äldre test `tools/fysik1-rorelse-facit-2026-11-04.test.js` flaggar på både ursprungsbanken och den ändrade banken elva andra facit som saknar formel i rubrik. Granska 3.750–3.752, 3.904, 3.906, 4.1211–4.1214, 4.1377 och 5.835 vid nästa facitgenomgång. Ingen testregel ändrades.
- Nästa återkopplingsomgång kan ta Fy2. Läs valda fel och rätt svar tillsammans även där.
