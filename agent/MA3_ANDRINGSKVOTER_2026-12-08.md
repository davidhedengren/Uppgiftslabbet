# Ma3c/Ma3b ändringskvoter – påfyllnad och språk (2026-12-08)

Omgång 16 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `andringskvoter` (kap 2, kurs 1b och 1c) hade 45 kort: 11 på nivå 1, 21 på nivå 2, 11 på nivå 3 och 1 på
nivå 4 (plus 2.810 på nivå 5). Många kort på nivå 2 följde mallen ”För f(x) = x², bestäm den genomsnittliga
förändringshastigheten …”, och nivå 4 hade bara 2.821. Efter omgången har området 77 kort (23 / 32 / 16 / 5 och ett
på nivå 5).

## Nya kort 2.1442–2.1473 (32 st)

Byggskript: `tools/bygg-ma3-andringskvoter-2026-12-08.py` (tillagd `ma3 andringskvoter 2026-12-08`). Räknare bara där
talen kräver det (fallande sten, kastad boll, löparbanan, appens tillväxt). Alla svar är exakta.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | 12 − 3x, avläsning i graf, barnets vikt, snödriva, tabell med tre kolumner, vad kvoten 0 betyder (flerval), 2x², elbilens batteri, besökare i en simhall (graf), sekant genom två givna punkter, kaffe som svalnar, intervall med negativ kvot (graf, flerval) |
| 2 | 11 | x³ − 2x, 4/x, √x, stenens medelhastighet under den andra sekunden, föreningens medlemmar, bussens medelhastighet i km/h ur en graf med stopp, f(5) ur kvoten, intervallet med störst kvot (flerval), bilens värde (tabell), badkaret i två perioder |
| 3 | 5 | a ur kvoten mellan a och a + 2, medelhastighet för två lika långa sträckor (72 km/h, inte 75), b där sekanten från en punkt på grafen träffar den igen, vinsten med kvoten 0, sekant till x³ genom origo |
| 4 | 4 | a och b ur två kvoter för x², farten på tredje varvet, lika kvoter för x² − 6x + 11, första året med ökning över 1 000 |

Familjer: Förändringskvot och sekantens lutning 13, Förändring ur grafer, tabeller och sammanhang 8, Genomsnittlig
förändringshastighet i sammanhang 11. Fem kort har graf och tre har tabell. Inga svar krockar med nivå 3-korten i
`ma3-niva3-tunna` (2.1271–2.1273).

## Språk i äldre kort (10 uppgiftstexter, 10 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_andringskvoter_2026-12-08.py` och `tools/sprak/led/ma3c_andringskvoter_2026-12-08.py`.
Svaren är oförändrade.

- 2.37, 2.41, 2.45, 2.384 och 2.615: mallinledningen ”För funktionen f(x) = …, bestäm …” → ”Bestäm den genomsnittliga
  förändringshastigheten för f(x) = … i intervallet …”, och den genererade formen ”x^{2} + 2 x” städad.
- 2.619: ”För f(x) = x²:” → ”För funktionen f gäller att f(x) = x².” (lärarens formulering; ”Funktionen f ges av” är bortvald sedan felrapport 1.65)
- 2.81 och 2.96: ”En bils position är …”/”En cyklist färdas enligt …” → ”… har kört s(t) = … meter efter t sekunder.”
- 2.1184: ”börjar ett intervall vid x = 1 och slutar vid x = b” → ”Förändringskvoten för … mellan x = 1 och x = b, där
  b > 1, är 8.”
- 2.05 c) och delkort c: ”Förklara kort vad skillnaden … säger om grafens utveckling” → ”Vad säger svaren i a) och b)
  om hur grafen ändras?”, och −2 skrivs i LaTeX.
- Ledtrådar: den allmänna mallen ”Förändringskvoten är sekantens lutning … kontrollera sedan att tecknet stämmer …”
  (2.81 med ”Tänk så här:”, 2.96) och delkortens mall i 2.05 (”håll ordningen konsekvent”, ”alltså”) byttes mot
  ledtrådar för just uppgiften. 2.166 avslöjade svaret, 2.225 slutade mitt i en mening med kolon, 2.49 hade
  ”alltså”, 2.1182 ”sammanlagda” och 2.578 saknade `<p>`.

## Kontroller

- `faltkoll.py`: de enda avvikelserna är de tio avsiktligt bytta ledtrådarna; `node --check`; regelkoll utan fynd
  utom ordet ”markerade” i 2.1443, som beskriver figuren (som i 2.1272); `facit-rubriker` och `ma3-niva3-tunna`
  gröna; granska-uppgifter ger inga fynd för korten.
- Alla 32 kort renderade med facit och ledtrådar och lästa. Efter läsningen: formel i en rubrik i sju kort, en
  flervalskommentar i 2.1461 som avslöjade rätt intervall skrevs om, och f i 2.1453 sätts i LaTeX.
- Tester: `tools/ma3-andringskvoter-2026-12-08.test.js` (räknar om alla talsvar och flervalen ur uppgiftens data) och
  Kunskapsgymmets `tools/ma3-andringskvoter-2026-12-08.test.js` (format, rättning med och utan enhet, felräkningar
  nekas, flerval).
