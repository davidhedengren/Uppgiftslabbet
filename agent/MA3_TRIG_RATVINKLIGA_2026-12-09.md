# Ma3c trig_ratvinkliga – påfyllnad 2026-12-09 (omgång 39)

Omgång 39 i den löpande Ma3c-påfyllnaden. Användaren bad om det med ordet ”fortsätt”.

Före omgången hade området 71 kort, fördelade så här på nivå 1–5: 17/29/15/9/1. Nu har 32 kort lagts till, 4.955–4.986 (tillagd `ma3 trig_ratvinkliga 2026-12-09`). Byggskriptet är `tools/bygg-ma3-trig-ratvinkliga-2026-12-09.py`. Det återanvänder triangelfiguren `tri` och definitionsrubrikerna från byggskriptet 2026-12-08.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 8 | sin v ur en figur med sidorna 7, 24 och 25, katet med cosinus i figur, vinkel ur tan v = 1,5, vilken kvot som är cos v (flerval), exakta tan 30° och cos 45°, flaggstång, skidbacke |
| 2 | 9 | deluppgifter med kateter och area (hypotenusa 15 cm, vinkel 28°), vinkel ur två kateter i figur, kateter i en likbent rätvinklig triangel exakt, rulltrappa, backe på 12 %, flygplan och sjö, cos v ur sin v = 5/13, rektangelns diagonal, tak i figur |
| 3 | 9 | antenn på torn, likbent triangels area, sidan i en åttahörning, omkrets exakt med 30°, sin v ur tan v = 2/3, kateter i förhållandet 1 : 2, väg som stiger 120 m på 2 km, skuggor vid två höjdvinklar, varför sin v < 1 (flerval) |
| 4 | 6 | luftballong ur två höjdvinklar, sträckan AD exakt med 30° och 45° i figur, rymddiagonal i en kub, femhörningens area, hypotenusa ur omkretsen exakt, båtar på var sin sida om en fyr |

Kurs 1c, kapitel 4. Familjerna fördelar sig så här: Trigonometri i rätvinkliga trianglar 25 och Exakta trigonometriska värden 7.

## Regler som följts

- Inga svar upprepar ett befintligt svar i området. Skriptet stoppar om något gör det.
- Exakta svar är uttryck utan räknare, till exempel √3/3, 4√2, 15 + 5√3, 6√3 − 6 och 30 − 10√3.
- Närmevärden har en decimal och kgInstruktionen ”Svara med en decimal.”
- Rubrikerna innehåller definitionerna av sin, cos och tan, de exakta värdena, Pythagoras sats och areaformeln.
- Stilguiden följs, och inga FORBJUDET-ord förekommer.
- Delkorten i 4.963 har samma inledning och figur, och nivån stiger 1 → 1 → 2.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, facit och delkort. Efter genomläsningen ändrades följande:

- Tre rubriker fick formler: ”Rimlighet” och två ”Omkretsen”.
- Validatorn hittade två kort vars text, utan LaTeX, var identisk med äldre kort: 4.955 mot 4.699 och 4.960 mot 4.705. 4.955, 4.959 och 4.960 formulerades därför om.

Tester:

- `tools/ma3-trig-ratvinkliga-2026-12-09.test.js` har 6 tester. Alla svar räknas om.
- Kunskapsgymmets test kontrollerar självrättningen med enheter, gradtecken, uttryck med rötter i olika form, deluppgifter och flerval.
- `ma3-trig-ratvinkliga-2026-12-08`, `facit-rubriker` och `ma3-niva3-tunna` går också igenom.

Validatorn har inga anmärkningar.

Efter omgången har området 103 kort, fördelade så här på nivå 1–5: 25/38/24/15/1.
