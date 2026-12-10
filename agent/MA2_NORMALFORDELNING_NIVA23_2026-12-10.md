# Ma2 normalfördelning med digitala verktyg, nivå 2–3: påfyllnad 2026-12-10 (omgång 43)

Användaren tycker att nivå 4–5-uppgifterna i `normalfordelning_digitala_verktyg` är alldeles för svåra och vill ha
fler uppgifter på nivå 2–3 (2026-12-10). Omgången lägger till 32 kort, 4.2294–4.2325, med `tillagd`
”ma2 normalfördelning nivå 2-3 2026-12-10”: nivå 2: 18 och nivå 3: 14. Området har nu 120 kort (nivå 1: 27, nivå 2: 57,
nivå 3: 28, nivå 4: 3, nivå 5: 5). De befintliga nivå 4–5-korten är inte ändrade.

| Delmoment | Nya kort |
|---|---|
| Sannolikhet över, under och i intervall | 22 |
| Bestämma gränsvärde och percentil | 10 |

Byggskript: `tools/bygg-ma2-normalfordelning-niva23-2026-12-10.py`. GeoGebra-stegen (`gg`), talformat och figurhjälp
hämtas från omgång 39 (`bygg-ma2-normalfordelning-2026-12-10.py`). Test: `tools/ma2-normalfordelning-niva23-2026-12-10.test.js`
i båda repona.

## Nivåerna

- **Nivå 2:** en körning i Sannolikhetskalkylatorn och högst ett enkelt steg till. Andel över, under eller mellan
  (äpplen, laddtid, reaktionstid, buss, lampor, godispåsar, kylskåp, vattenförbrukning), sannolikheten för en tågresa,
  antal av ett stort material (kor, flaskor, tomatplantor), gränser (längdhopp, matkassar, sängar, katter) och
  percentiler (25:e för lamm, 75:e för sömn).
- **Nivå 3:** två körningar eller en körning med ett steg som kräver eftertanke. Två maskiner, gränserna för A och F,
  bageriets intäkt, garantikostnad, två stora ägg (multiplicera sannolikheterna), kassation före och efter en ny
  inställning, kvartilavstånd, ändring i procentenheter mellan två år, gräns ur ”de 500 bästa av 4 000”, andel mer än
  1,5 standardavvikelser från medelvärdet (med μ = 0 och σ = 1), lika långa intervall med olika andel, två grupper
  tillsammans, vem som är bäst i sin grupp (flerval) och ett pizzalöfte med helt antal minuter.
- Ingen uppgift söker μ eller σ. Det är det som gör nivå 4–5-korten svåra.

## GeoGebra och regler

- Varje körning har en egen skärmbild från Sannolikhetskalkylatorn (`bilder/geogebra-ma2-nf2-*.png`, 41 bilder),
  tagen med `NVIEW_H=680 GGB_WEBB=1 GGB_PARALLELLT=3 node tools/geogebra-skarmbilder.js
  tools/ma2-normalfordelning-niva23-2026-12-10-geogebra.json bilder`. Verktyget stoppar om GeoGebra visar ett annat
  värde än byggskriptet räknat ut. Andra körningen i ett kort har inget öppningssteg.
- Alla kort har GeoGebra och därmed miniräknare. Andelar svaras i procent (`svarEnhet` %, tolerans 0,06), och antal,
  gränser och belopp har toleranser som godtar avrundning.
- Inga ord från listan över förbjudna ord. Facit följer FACITMALL med en formel i en rubrik (till exempel
  \(P(X\ge a)\), \(Q_3-Q_1\)), och svarsraden stämmer med `rättSvar`. Ingen `kgInstruktion`. Inga svar upprepar ett
  annat kort i området (två krockar ändrades: bussen och reaktionstiden).

## Granskning

- Alla 32 kort renderade och lästa (fråga, ledtråd och facit; skärmbilderna kontrollerades mot värdena GeoGebra visade).
- Rättat efter genomläsningen: tusentalsmellanrum i 4.2314 och 4.2315, och två decimaler i svarsraden i 4.2317 (4,55 %).
- Bilden till 4.2325 misslyckades första gången (GeoGebra-sidan laddade inte) och togs om.
- Validatorn (`node tools/granska-uppgifter.js`): inga anmärkningar för 4.2294–4.2325. Inga SVG-figurer, så granska-svg behövs inte.
- Tester: Uppgiftslabbet 4/4, Kunskapsgymmet 4/4.
