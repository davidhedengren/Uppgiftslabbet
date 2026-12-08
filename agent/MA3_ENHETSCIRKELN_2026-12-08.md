# Ma3c enhetscirkeln: påfyllnad och språk (2026-12-08)

Omgång 29 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `enhetscirkeln` (kap 4, kurs 1c) hade 66 kort: 5 på nivå 1, 40 på nivå 2, 12 på nivå 3, 7 på nivå 4 och 2 på
nivå 5. Nivå 2 var till stor del ”Bestäm exakt cos … och sin …” med samma figur, och 18 kort hade samma fyra
ledtrådsmallar. Efter omgången har området 98 kort (17 / 51 / 17 / 11 och 2 på nivå 5).

## Nya kort 4.859–4.890 (32 st)

Byggskript: `tools/bygg-ma3-enhetscirkeln-2026-12-08.py` (tillagd `ma3 enhetscirkeln 2026-12-08`). Exakta svar med
rötter har `svarstyp: uttryck` och en `kgInstruktion` som visar hur roten skrivs.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | flerval vad x-koordinaten är, cos v avläst i figur, kvadranten för 200°, kvadranten när sin v > 0 och cos v < 0, cos 0°, sin 270°, sin 160° = sin v, cos 300° = cos v, flerval sin(180° − v), flerval var v och 180° + v ligger, vinkeln för (−1, 0), tan 45° |
| 2 | 11 | sin 240° exakt, sin v = 1/2, cos v = −√2/2, y-koordinaten ur x = 0,6, vinkeln för (−0,6; 0,8), sin 155° och sin 205° ur sin 25°, flerval samma cosinus som 40°, tan 135°, pariserhjul, cos 120° − sin 330°, triangelns area (figur) |
| 3 | 5 | tan v ur sin v = 0,6, 2cos v + 1 = 0, sin(180° + v) ur cos v, avståndet mellan punkterna för 30° och 150°, sin v = cos 20° |
| 4 | 4 | sin v · cos v ur tan v = 2, antalet vinklar som ger arean 1/4, regelbunden sexhörning (figur), sin v = √3 cos v |

Delmoment: Koordinater och vinklar i enhetscirkeln 14, Symmetri och exakta värden i enhetscirkeln 18. Tre kort har
figur. Trigonometriska ettan används inte (Ma4 enligt ämnesplanen, `ma3-ma4-flytt-2026-10-26`); facit skriver i stället enhetscirkelns ekvation.

Granskning: alla nya kort renderades och lästes (fråga, figur, ledtråd och facit). En rubrik saknade formel, och
etiketten A i triangelfiguren krockade med axelns 1; båda rättades.

## Språk i äldre kort (15 uppgiftstexter, 18 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_enhetscirkeln_2026-12-08.py` och
`tools/sprak/led/ma3c_enhetscirkeln_2026-12-08.py`. Svaren är oförändrade.

- 4.96: ”Dessutom gäller”.
- 4.209, 4.210, 4.211 och 4.215 upprepade ”… med hjälp av figuren.” i båda deluppgifterna.
- 4.213 och 4.216 hade ”ungefär”.
- 4.240: ”med tre decimaler” flyttas från frågan till `kgInstruktion`.
- 4.66 bad om ”alla vinklar … som har denna punkt som ändpunkt” fast svaret är en vinkel.
- 4.86, 4.203 och 4.428: ”positiva x-axeln” och bråk som 3/5 i LaTeX.
- `kgInstruktion` i 4.574, 4.575 och 4.578: ”Avrunda …” blir ”Svara med …”.
- 18 ledtrådar: mallarna ”Placera vinkeln i rätt kvadrant …”, ”På enhetscirkeln är cosinus x-koordinaten … Använd
  referensvinkeln …”, ”Bestäm referensvinkeln och använd kvadranten …” och ”Använd punktens x-koordinat för cosinus …”.
  Varje kort får en ledtråd för just sin vinkel. 4.240 skrev punkten med semikolon.

## Test

`tools/ma3-enhetscirkeln-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar (ekvationerna löses genom att pröva alla heltalsvinklar) och
låser språkändringarna. Kunskapsgymmet har ett test för självrättningen.
