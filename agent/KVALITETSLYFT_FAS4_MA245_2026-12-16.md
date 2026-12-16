# Återkoppling i Ma2, Ma4 och Ma5

Den 16 december 2026 fick 18 kort förklaringar till alla sina 72 alternativ. 54 felval saknade kommentar. Alla rätta svar, nivåer, poäng, hjälpmedel och id:n är bevarade. Det återstår sex felval i de två programspecifika kort som användaren undantagit, Ma2 5.185 och 5.188. Granskningen avser fynden i [återkopplingslistan](../granskning/2026-12-16/aterkoppling.md), som inte räknar tomma kommentarer på rätta svar.

- **Ma2** omfattar [4.378d](../granskning/2026-12-16/fas4/ma245/mobil-4.378d.png), 4.2159 och 4.2153. En korrelation på 1 är möjlig även om varje armspann är 5 cm längre än kroppslängden. I percentiluppgiften skiljer vi på gränsen över 12 och det okända exakta poängtalet. 4.378 har digitala verktyg för korrelationen och punktdiagrammet i samma uppgift.
- **Ma4** omfattar [4.635](../granskning/2026-12-16/fas4/ma245/dator-4.635.png), 4.647, 2.738, 2.741 och 2.743. I 2.738 hamnar knappen på −45° om den vrids 155° medurs. Den kortare vägen moturs blockeras. Här räcker det att jämföra vinklar och exakta andelar av ett varv.
- **Ma5** omfattar 1.816–1.817, 2.726–2.729, 4.667, 4.669, 4.672 och 4.676. I [2.729](../granskning/2026-12-16/fas4/ma245/mobil-2.729.png) betydde två distraktorer samma sak. Den ena prövar nu vad ”minst två” innebär. Tre udda tal ger ett motexempel. 4.676 tillåter miniräknare för förändringsfaktorerna. I 4.672 behålls grafverktyg för riktningsfältet.

## Kontroller

Alla 18 kort provade i Kunskapsgymmet vid 390 och 1 280 px. Varje val prövades separat samt alla felval tillsammans före och efter rättning, inklusive poäng och facit. Samtliga öppnade med facit i Uppgiftslabbet vid 390 och 1 366 px. Inga nya fynd i kontrollen av dubbla förklaringar.

177 godkända tester med `node --test tools/kvalitetslyft-fas4-ma245*.test.js tools/mangdtraning*2026-12-04.test.js tools/variantnyckel.test.js tools/granska-uppgifter.test.js tools/bank-facit-flerval*.test.js`.

Använd `tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs` med KURS=ma2, mato2 respektive matf1, BANKFIL=uppgifter följt av kurskoden och .js samt KORT enligt facit i det nya testet.
