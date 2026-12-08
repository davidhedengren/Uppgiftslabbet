# Ma3c/Ma3b problemlösning med derivata: påfyllnad och språk (2026-12-08)

Omgång 22 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `problemlosning_derivata` (kap 3, kurs 1b och 1c) hade 51 kort: 3 på nivå 1, 24 på nivå 2, 16 på nivå 3,
4 på nivå 4 och 4 på nivå 5. Många nivå 2-kort var samma upplägg (”Bestäm f′(a) och tolka”, 3.557, 3.559,
3.650–3.654). Efter omgången har området 83 kort (15 / 35 / 21 / 8 och 4 på nivå 5).

## Nya kort 3.1433–3.1464 (32 st)

Byggskript: `tools/bygg-ma3-problemlosning-derivata-2026-12-08.py` (tillagd `ma3 problemlosning_derivata 2026-12-08`).
Inga kort kräver räknare.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | flerval V′(20) = 15 (deg), bilens fart när den börjar bromsa, tangentens lutning i en graf (regntunna), tangent parallell med x-axeln, acceleration ur v(t) = 4t + 1, uppskatta 11 kg kaffe ur K′(10), flerval i vilken punkt derivatan är negativ (graf), stenens fart, badkar med V′(t) = −12, f′(2) ur tangentens ekvation, h′(1) för en boll som släpps, flerval f′(30) = 0,6 liter per mil |
| 2 | 11 | när hastigheten är 9 m/s (pq-formeln), när bollens hastighet uppåt är 4 m/s, acceleration ur tangenten i en v–t-graf, raketens acceleration med andraderivatan, tangentens skärning med y-axeln, punkten med tangent parallell med x-axeln (två svar), a ur lutningen 14, flerval vilken linje som är tangent, när temperaturen sjunker 1 °C per timme, när bakterierna ökar 100 per timme, klockslaget med flest besökare |
| 3 | 5 | k så att y = 6x + k tangerar en parabel, fart när bollen slår i marken, största area för en hage längs en vägg (figur), triangeln som tangenten bildar med axlarna, biljettpris som ger störst intäkt |
| 4 | 4 | var tangenten till y = x³ skär kurvan igen, tangent genom origo till y = x² + 4, total sträcka fram och tillbaka, största rektangel under en parabel (figur) |

Delmoment: Rörelse och hastighet 10, Tangenter och bevis 11 och Tolka derivata i modeller 11.

Granskning: alla figurkort (3.1435, 3.1439, 3.1447, 3.1458, 3.1464) och flera textkort (3.1433, 3.1450, 3.1461–3.1463)
renderades och lästes (fråga, figur, ledtråd och facit). Etiketten A i 3.1439 krockade med y-axelns 3 och punkten
flyttades till x = −0,5. Talet 12 i 3.1464 låg på parabeln och togs bort. Två aligned-block i facit (3.1462, 3.1463)
blandade olika ekvationer och delades upp. Ledtrådar med matematik i ren text skrevs om med LaTeX, och en
flervalskommentar med ”ungefärligt” skrevs om.

## Språk i äldre kort (8 uppgiftstexter, 7 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_problemlosning_derivata_2026-12-08.py` och
`tools/sprak/led/ma3c_problemlosning_derivata_2026-12-08.py`. Svaren är oförändrade.

- 2.351, 3.111 och 2.723: ”ges av” bort (som efter felrapport 1.65). 2.351 fick ett sammanhang (bollen kastas uppåt,
  t i sekunder, h i meter) och frågan delades i två meningar.
- 3.444: ”För en produktionsmodell är vinstens derivata … produktionsnivå” blir ett företag som tillverkar x enheter.
- 3.459: ”i det relevanta prisintervallet” bort. Intäkten och priset har nu enheten kr.
- 2.552: ”Utvärdera hur väl …” blir ”Hur väl stämmer modellen …? Motivera.”
- 3.1247 och 3.1187 (figurbeskrivningen): det förbjudna ”ungefär” bort.
- Nya ledtrådar: 2.351, 3.111, 2.723, 3.444, 3.559 (”Tänk sedan på enheten”), 3.1110 (”sammanlagda”) och 3.653
  (decimaltal utan {,}).

Lämnat orört: 3.650–3.654 är fem korta kort med samma upplägg. De står kvar eftersom eleverna har resultat på dem.

## Test

`tools/ma3-problemlosning-derivata-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar och låser språkändringarna i hela området. Kunskapsgymmet har
ett test för självrättningen.
