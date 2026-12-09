# Ma3c trig_ekvationer – påfyllnad 2026-12-09 (omgång 34)

Det här är omgång 34 i den löpande Ma3c-påfyllnaden. Användaren bad om mer mängdträning på alla nivåer.

Före omgången hade området 64 kort, fördelade på nivå 1–5 som 22/23/14/5/0. De flesta ekvationer med exakta värden i 0° ≤ x < 360° fanns redan. Därför lades 32 nya kort till, 4.891–4.922, tillagd `ma3 trig_ekvationer 2026-12-09`. Byggskriptet är `tools/bygg-ma3-trig-ekvationer-2026-12-09.py`.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 9 | deluppgifter med cos x i 0°–180°, cos x = −√2/2, cos x = 1 på två varv, antal lösningar i graf till 540°, flaggstång (tan v = 1), lastkaj (sin⁻¹), vilken ekvation (flerval), kvadrant (flerval), sin x = sin 40° i enhetscirkeln, dörr |
| 2 | 11 | deluppgifter i 90°–270° och i 0°–90° (sin⁻¹, cos⁻¹, tan⁻¹), tan x = −1, cos x = 0,4, sin x = −0,2, graf med sin x = 0,85, kugghjul, vindkraftverk, Adam och Lisa (flerval), cos x = cos 70° |
| 3 | 7 | 2cos x − 1 = 0 på två varv, tan x = 2, 5 sin x + 2 = 0, cos x = 1/2 i −180°–180°, pariserhjul med cosinus, sin x = 0,5 cos x, cos x = a med en lösning (flerval) |
| 4 | 5 | sin x(2 sin x − 1) = 0, 2 sin²x = 1, tidvatten D(t) = 5 + 2 sin(30°·t) med graf, sin x = k med skillnaden 100°, robotarm (tan v = −1 med villkor) |

Fördelningen på delmoment blev 24 kort i *Lösa trigonometriska ekvationer* och 8 kort i *Trigonometriska ekvationer i sammanhang*. Alla kort hör till kurs 1c och kapitel 4.

## Regler som följts

Svaren:
- Inga svar upprepar ett befintligt svar i området, och skriptet stoppar om något gör det.
- Exakta svar har tolerans 0.
- Decimalsvar har tolerans 0,05 och `kgInstruktion` ”Svara med en decimal.” Instruktionen står aldrig i uppgiftstexten.
- Miniräknare tillåts bara där sin⁻¹, cos⁻¹ eller tan⁻¹ används på ett icke-exakt värde.

Intervallen:
- Alla intervall anges i grader.
- Lösningar skrivs inte på formen n·360°, eftersom den formen hör till Ma4.

Stilguiden:
- Formuleringar som ”Figuren visar grafen till …” och ”…, där t är tiden i timmar …”.
- Inga ord ur FORBJUDET-listan. ”lodrät” ersattes med ”vertikala linjen”.
- Varierade verb.

Facitmallen:
- Varje kort har en numrerad steglista med specifika rubriker, och minst en rubrik innehåller en formel. Exempel: ”Spegla i y-axeln: cos(180° − v) = −cos v”, ”Subtrahera 2 och dela med 5”, ”Kontroll: sin 40° = sin 140°”.
- I 4.916 förklarar facit varför det går att dela med cos x.

Mängdträning och flerval:
- Tre kort är mängdträning med deluppgifter: 4.891, 4.901 och 4.902.
  - Intervallet är valt så att varje del har en enda lösning.
  - Alla delkort har samma inledning, och nivån stiger från a till c.
  - Inget delkort hänvisar till en annan del.
- Varje felaktigt flervalsalternativ har en kommentar, och det rätta alternativet står aldrig först.

## Granskning

Alla 32 kort har renderats med fråga, ledtråd, facit och delkort, och de har lästs igenom.

Ändringar efter genomläsningen:
- 4.906: etiketten till linjen y = 0,85 flyttades bort från kurvan (en lokal `sinusgraf`).
- 4.907: hamnen byttes mot ett kugghjul, eftersom 4.920 redan handlar om en hamn.
- 4.920: svarsraden nämner t = 1 och t = 5, och kortet fick `kgInstruktion` ”Ange t i timmar.”
- Allmänna rubriker skrevs om.

Tester:
- `tools/ma3-trig-ekvationer-2026-12-09.test.js` (6 tester). Det kontrollerar metadata, nivåer, miniräknare, stil, toleranser, deluppgifter, unika svar och flerval, och det räknar om alla svar.
- I Kunskapsgymmet `tools/ma3-trig-ekvationer-2026-12-09.test.js`. Det kontrollerar att rätta svar godtas, med och utan gradtecken och med ”h”, och att fel svar nekas.
- `facit-rubriker`, `ma3-niva3-tunna` och omgång 8:s test (`ma3-trig-ekvationer-2026-12-07`) går också igenom.

Efter omgången har området 96 kort, fördelade på nivå 1–4 som 31/34/21/10.
