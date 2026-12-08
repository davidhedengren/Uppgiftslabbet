# Ma3c primitiva funktioner med villkor: påfyllnad och språk (2026-12-08)

Omgång 26 i den löpande Ma3c-påfyllnaden (användarens uppdrag: fyll på Ma3c, även nivå 3–4, granska språket
mot lärarens prov och NP, pusha efter varje omgång).

## Läge före

Området `primitiva_villkor` (kap 3, kurs 1b och 1c) hade 62 kort: 4 på nivå 1, 44 på nivå 2, 9 på nivå 3, 4 på
nivå 4 och 1 på nivå 5. De flesta nivå 2-korten hade samma mall, ”Bestäm den primitiva funktion F till f(x) = … som
uppfyller F(a) = b.”, och sju av dem hade också exakt samma ledtråd. Efter omgången har området 94 kort
(16 / 55 / 14 / 8 och 1 på nivå 5).

## Nya kort 3.1465–3.1496 (32 st)

Byggskript: `tools/bygg-ma3-primitiva-villkor-2026-12-08.py` (tillagd `ma3 primitiva_villkor 2026-12-08`).
Uttryckssvar har `svarstyp: uttryck` och en `kgInstruktion` med ett exempel på hur uttrycket skrivs.

| Nivå | Antal | Innehåll |
|---|---|---|
| 1 | 12 | C ur F(2) = 10, C med e⁰ = 1, flerval derivatan 4x genom origo, C avläst i en graf, flerval vad F(1) = 4 betyder, F′(x) = 2, stearinljus, C ur en tabell, flerval hur många primitiva funktioner som går genom en punkt, negativt C, punkt på y-axeln, tank som töms |
| 2 | 11 | 4x³ − 6x, 6e^(3x), x² − 1 med F(3) = 10, F(2) ur F(1), robotens läge, punkt avläst i figur, bakterier med e^(0,2t), F(0) ur F(2), flerval villkor som inte räcker (F′(1) = 5), tank med flöde, kostnad med fasta kostnader |
| 3 | 5 | minsta värde 2, tangent genom origo, kast med accelerationen −10 m/s², två primitiva funktioner till samma funktion, derivatans graf |
| 4 | 4 | andraderivata med två villkor, retardation för 40 m bromssträcka, extrempunkt och lokalt minimivärde, tank som töms (pq-formeln) |

Delmoment: Primitiv funktion genom en given punkt 16 och Återskapa funktion från derivata 16. Tre kort har graf och
ett har tabell.

Granskning: alla 32 kort renderades och lästes (fråga, figur, ledtråd och facit). Primtecknen skrevs först som
`F\,\'` i råa strängar och gav ett ogiltigt LaTeX-kommando; byggskriptet skriver nu `F^{\prime}` som övriga kort.
Två figuretiketter krockade (y-axelns 10 och derivatagrafens etikett) och flyttades. Svaren kolliderar inte med de
låsta nivå 3-korten 3.1258–3.1262 (9 och 14).

## Språk i äldre kort (9 uppgiftstexter, 34 ledtrådar)

Skript: `tools/sprak/omskr/ma3c_primitiva_villkor_2026-12-08.py` och
`tools/sprak/led/ma3c_primitiva_villkor_2026-12-08.py`. Svaren är oförändrade.

- 3.186 och 3.1196: ”Dessutom är …”. 3.1258: ”…, alltså s(0) = 4”.
- 3.1011: ”med två decimaler” flyttas från frågan till `kgInstruktion`. 3.1147: ”Svara exakt.” blir ”Svara i bråkform.”.
- 3.1261: förklaringen av det negativa flödet står nu före frågan.
- 3.1200: tabellen med rubriken ”Givet samband” blir en mening.
- 3.353 och 3.354: punkten skrevs med semikolon, (1;4), både i texten och i figuren.
- 34 ledtrådar: mallen ”Bestäm först en primitiv funktion med konstanten C. Sätt sedan in villkoret …” (sju kort),
  ”Höj exponenten med 1 …” (tre), ”Integrera potensfunktionen …” (tre), ”Bestäm först den allmänna primitiva
  funktionen …” (fem) och 3.240:s långa regeltext. x, F och C stod ofta som vanlig text.

Två äldre tester låste mallen och uppdaterades: `ma3-primitiva-villkor-2026-10-22` (tabellen i 3.1200) och
`mato1-primitiva-villkor-2026-10-19` (ledtrådsmallen i sju kort). Övriga låsningar står kvar.

## Test

`tools/ma3-primitiva-villkor-2026-12-08.test.js` (UL) kontrollerar antal, nivåer, delmoment, regler för facit,
ledtrådar och flervalskommentarer, räknar om alla svar (uttryckssvaren deriveras numeriskt och prövas mot villkoret)
och låser språkändringarna. Kunskapsgymmet har ett test för självrättningen.
