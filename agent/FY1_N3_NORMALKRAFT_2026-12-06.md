# Fy1 kap 4: varierade kort i Newtons tredje lag och normalkraft (2026-12-06, omgång 16)

Användaren 2026-12-06: ”gör VT-diagram och newtons första lag, fortsätt sedan med kraftkapitlet.” Efter ritkorten
(`agent/FY1_KRAFTRITNING_2026-12-06.md`, bara Uppgiftslabbet) kommer här 20 kort som Kunskapsgymmet kan rätta, i de två
kraftområden som hade lägst andel figurer (newton3 16 av 70, normalkraft 17 av 65).

Byggskript: `tools/bygg-fy1-n3-normalkraft-2026-12-06.py`. Test: `tools/fy1-n3-normalkraft-2026-12-06.test.js`; svaren
räknas om i `tools/fysik1-kapitel4.test.js`.

## Kort

| Id | Område | Nivå | Sammanhang | Form |
|---|---|---|---|---|
| 4.1347 | newton3 | 1 | två dynamometrar hakade i varandra | figur, numeriskt |
| 4.1348 | newton3 | 1 | vad som driver en roddbåt | flerval |
| 4.1349 | newton3 | 2 | helikopter som står still i luften | numeriskt |
| 4.1350 | newton3 | 2 | stöt mellan vagnar, kraft mot tid | graf, numeriskt |
| 4.1351 | newton3 | 2 | båt som drar en annan båt med rep | figur, två delar |
| 4.1352 | newton3 | 2 | kopp på bord: vilka pilar är ett kraftpar | figur, flerval |
| 4.1353 | newton3 | 2 | fotboll som krossar en ruta | flerval |
| 4.1354 | newton3 | 3 (C) | bil och husvagn med motstånd | figur, numeriskt |
| 4.1355 | newton3 | 3 (C) | våg när man trycker mot taket | figur, numeriskt |
| 4.1356 | newton3 | 1 | två magneter som drar i varandra | figur, flerval |
| 4.1357 | normalkraft | 1 | i vilken situation verkar normalkraft | fyra bildrutor, flerval |
| 4.1358 | normalkraft | 1 | glas på bricka med konstant fart | numeriskt |
| 4.1359 | normalkraft | 1 | våg i hiss: när är accelerationen uppåt | graf, flerval |
| 4.1360 | normalkraft | 2 | massa och acceleration ur vågens graf | graf, två delar |
| 4.1361 | normalkraft | 2 | tre staplade böcker | figur, två delar |
| 4.1362 | normalkraft | 2 | låda delvis lyft av vikt över trissa | figur, numeriskt |
| 4.1363 | normalkraft | 2 | magnet på våg lyfts av annan magnet | figur, numeriskt |
| 4.1364 | normalkraft | 2 | låda som trycks vinkelrätt mot ramp | figur, numeriskt |
| 4.1365 | normalkraft | 3 (C) | horisontell kraft på låda på ramp | figur, numeriskt |
| 4.1366 | normalkraft | 3 (C) | person på våg drar i rep till låda | figur, två delar |

Nivåfördelning per område: 3 på nivå 1, 5 på nivå 2 och 2 på nivå 3. 16 av 20 kort har figur eller graf.

## Kontroller

- Alla kort är renderade (fråga, figur, ledtråd, alternativ och facit) och genomlästa. Figurer med tom yta beskars, och
  etiketter som täckte pilar eller golvlinjer flyttades.
- Facit följer FACITMALL: Givet och sökt på nivå 2–3, formeln i rubriken och svarsrad som stämmer med `rättSvar`.
- Inga konstanter, svarsinstruktioner eller tabellvärden i frågor och ledtrådar (`regelkoll`: 0 fel).
- 4.1350 fick massan 0,50 kg i stället för 0,40 kg, eftersom svaret 30 m/s² krockade med 4.896 i samma område
  (`fysik1-omgang-11-niva3-2026-10-25.test.js` förbjuder dubblettfacit).
- SVG-granskning av de nya ID:na: 0 fynd (dynamometerkrokarna ritas som ringar, eftersom bågar tolkades som vinkelbågar).
- Validatorn: inga anmärkningar på de nya ID:na. Fy1-testerna: inga nya fel jämfört med föregående omgång.
