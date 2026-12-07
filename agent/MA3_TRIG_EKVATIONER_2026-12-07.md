# Ma3c trigonometriska ekvationer: påfyllnad och språkgenomläsning 2026-12-07

Omgång 8 i den löpande Ma3c-påfyllnaden (se `agent/MA3_POLYNOMFUNKTIONER_2026-12-07.md` för uppdraget och
underlaget). Området hade 22 kort på nivå 1–2 och ett enda kort på nivå 4. Samma ekvation fanns i flera kort
(sin x = 1/2 i 4.31, 4.426 och 4.477), och sammanhangen var bara pariserhjul, vindkraftverk och cykelhjul.

## Jämförelse med NP och lärarens prov

NP Ma3c och lärarens prov skriver ”Lös ekvationen sin x = 0,5 för 0° ≤ x < 360°” och blandar exakta värden med
räknarsvar. Lärarens prov frågar också vilka vinklar som ger ett visst värde i en figur och efter antal lösningar.
Banken saknade grafisk lösning, antal lösningar, felsökning, nollproduktmetoden, två varv och sammanhang där bara
spetsiga vinklar är rimliga.

## Nya kort 4.667–4.698 (32)

`tillagd` ”ma3 trig_ekvationer 2026-12-07”, byggskript `tools/bygg-ma3-trig-ekvationer-2026-12-07.py`. Kurs 1c,
svar i grader. Ett nytt delmoment, ”Trigonometriska ekvationer i sammanhang”, har 12 kort.

| Nivå | Lösa trigonometriska ekvationer | Trigonometriska ekvationer i sammanhang |
|---|---|---|
| 1 (12) | sin x = −0,5 grafiskt (figur), sin x = 1, sin x = 0, antal lösningar till sin x = 0,3 och sin x = 2, cos x = −1, vilken ekvation ger 30° och 150° (flerval) | rampen (figur), stegen (figur), robotarmen, solpanelen, pariserhjulets högsta läge |
| 2 (11) | den andra lösningen till sin x = −0,8, 3 sin x = −3, sin x = 0,45, cos x = −0,25, 2 cos x = √3, Elsas svar (flerval), sin x = sin 20° | klockans minutvisare, karusellen, pariserhjul 40 m, bojen |
| 3 (5) | 5 cos x + 3 = 1, sin x = 0,5 på två varv, sin x = cos 30° | hur stor del av varvet gondolen är över 28 m (figur), största lutningen för rampen |
| 4 (4) | sin x (2 cos x − 1) = 0, a ur a sin x = 3 och den andra lösningen, tan x = 1 och sin x < 0 | hur mycket solen stiger mellan 150 W och 240 W |

Decimalsvar har toleransen 0,05° och ”Svara med en decimal.” i `kgInstruktion`. Inga svar är samma som för de
nivå 3-kort som `ma3-niva3-tunna` listar.

## Språkgenomläsning av äldre kort

Skript `tools/sprak/omskr/ma3c_trig_ekvationer_2026-12-07.py`, 16 kort, bara uppgiftstexten:
- ”Lös ekvationen i intervallet …:” följt av ekvationen i ett eget stycke blir ”Lös ekvationen … för …” (4.31, 4.36,
  4.41, 4.46, 4.159, 4.162, 4.202).
- 4.212 och 4.214 började två meningar med ”Figuren visar”. Den andra blir ”I figuren syns att …”.
- 4.238 och 4.239: ”Använd enhetscirkeln eller graferna … Ange med en decimal.” blir ”Lös ekvationen …”, och
  svarsinstruktionen ligger i `kgInstruktion`.
- ”befinner sig” blir ”är” (4.582, 4.607), ”Lös cos x = 1” blir ”Lös ekvationen” (4.495), ”Bestäm alla vinklar x
  som uppfyller …, där …” blir ”Lös ekvationen …” (4.605) och √3/2 skrivs som bråk (4.409).
- Mängdträningskorten (4.619–4.626) står kvar.

## Kontroll

- `tools/ma3-trig-ekvationer-2026-12-07.test.js` räknar om alla svar genom att söka alla nollställen i intervallet
  med steg om 0,01°. Testet kontrollerar också att decimalsvar har räknare och en instruktion i Kunskapsgymmet.
  Kunskapsgymmets test rättar vinklar med och utan gradtecken, mängderna, det ordnade svaret och flervalen.
- Granskningen hittade tre par med samma normaliserade text (sin x = 0 mot cos x = 0, sin x = 1 mot cos x = −1 och
  2 sin x + √3 = 0 mot 2 cos x − √3 = 0). De nya korten har fått andra formuleringar. Regelkontrollen hittade en för
  kort ledtråd (4.674), som är utbyggd. Allmänna rubriker (”Dela med 3”, ”De andra alternativen”, ”Den andra
  lösningen”) är ersatta.
- Renderade och lästa: alla figurkort (4.667, 4.674, 4.675, 4.693, 4.694), flervalen 4.673 och 4.684 och alla kort på
  nivå 3–4 med facit och ledtrådar. ”y = −0,5” krockade med axelsiffrorna, och ”16 m” och ”gondol” låg på gondolen.
  Etiketterna är flyttade, och marken i pariserhjulet ligger nu i skala (centrum 20 m upp, radien 16 m).
