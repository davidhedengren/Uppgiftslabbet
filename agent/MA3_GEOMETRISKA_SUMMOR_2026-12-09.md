# Ma3 geometriska_summor – påfyllnad 2026-12-09 (omgång 37)

Det här är omgång 37 i den löpande Ma3-påfyllnaden, som användaren bad om med orden ”fortsätt bygg mängdträningsuppgifter”.

Före omgången hade området 70 kort, fördelade så här på nivå 1–5: 5/39/13/8/5. Det var det tunnaste området i mato1, och det hade nästan inga kort på nivå 1.

Nu har 32 kort lagts till, 4.923–4.954 (tillagd `ma3 geometriska_summor 2026-12-09`). Byggskriptet är `tools/bygg-ma3-geometriska-summor-2026-12-09.py`.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 11 | negativ kvot, tom plats i en följd, vilken följd som är geometrisk (flerval), femte termen ur tabell, sparande, följare ur tabell, stapeldiagram, a, k och n ur en summa, vilket uttryck som ger summan (flerval), bilens värde, 1 − 3 + 9 − 27 + 81 |
| 2 | 7 | deluppgifter om försäljning (månad 2, månad 4, totalt), sparande med ränta, låt som spelas allt mindre, 64 + 32 + … + 1, summa ur punkter i en graf, första termen ur summan, kvadrat som färgas steg för steg |
| 3 | 8 | deluppgifter om följden 5, 15, 45 (term, summa, antal termer), summa till 768, studsande boll, summa ur a₂ och a₅, löpträning med lg, negativ kvot med andragradsekvation, läkemedel, två bidrag (flerval: geometrisk mot jämn ökning) |
| 4 | 6 | summa från tredje till åttonde termen, a och k ur S₂ och S₄, årlig insättning för ett sparmål, minsta antal termer med kvot under 1, kvot ur tredjegradsekvation (GeoGebra), klor i en pool |

Kurs 1b, kapitel 4, som övriga kort i området. Familjerna fördelar sig så här: Beräkna geometriska summor 15, Geometriska talföljder 5 och Tillämpningar 12.

## Regler som följts

- Inga svar upprepar ett befintligt svar i området. Skriptet stoppar om något gör det.
- Nivå 1 är utan miniräknare och har enkla tal.
- Kort med ränta, procent eller lg tillåter räknare. 4.953 har GeoGebra.
- Stilguiden följs:
  - ”I tabellen visas …”, ”I diagrammet visas …” och ”Figuren visar …”.
  - Inga FORBJUDET-ord. ”cirka” används i facit.
- Facitmallen följs:
  - Summaformeln \(S_n=\frac{a(k^n-1)}{k-1}\), termformeln och kvoten står i rubrikerna.
  - Andragradsekvationen i 4.946 löses grafiskt med figur, och pq-formeln står som alternativ.
  - Kontrollerna har formeln i rubriken.
- Figurerna är ett stapeldiagram (4.929), punkter (n, aₙ) (4.938), en kvadrat som halveras (4.940) och en parabel i facit till 4.946.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, facit och delkort. Efter genomläsningen ändrades följande:

- Stapeldiagrammets y-axel gjordes högre, eftersom etiketten 64 krockade med kanten.
- En grafisk lösning lades till i 4.946.
- Allmänna rubriker (”Kontroll”, ”Lös ekvationen i GeoGebra”, ”Jämför summorna”) fick formler.

Tester:

- `tools/ma3-geometriska-summor-2026-12-09.test.js` har 6 tester. Alla svar räknas om.
- Kunskapsgymmets `tools/ma3-geometriska-summor-2026-12-09.test.js` kontrollerar självrättningen med enheter, avrundade svar, ordnade svar, deluppgifter och flerval.
- `facit-rubriker` och `ma3-niva3-tunna` går också igenom.

Validatorn har inga anmärkningar på de nya korten.

Självrättningen godtar grova avrundningar. Till exempel godtas 2 för 1,5 och 5 000 för 5 474,86, enligt `rimligAvrundningRatt`. Det är befintligt beteende och har inte ändrats.

Efter omgången har området 102 kort, fördelade så här på nivå 1–5: 16/46/21/14/5.
