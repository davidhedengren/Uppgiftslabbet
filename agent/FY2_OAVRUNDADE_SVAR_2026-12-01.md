# Fy2: oavrundade svar, 2026-12-01

Uppdrag: felrapporten Fy2 3.8 (Lars-Åke Andersson: ”En extra värdesiffra borde vara tillåten”) visade att Fy2 lagrar
avrundade `rättSvar` med en smal tolerans (cirka 1,5 %). Då underkänns korrekt avrundade svar med en siffra till, som
1,18 mot 1,2. Användaren: ”Ja, gör det.”

## Metod

- Urval: Fy2-uppgifter utan `svarVardesiffror` med ett numeriskt `rättSvar` som har högst två värdesiffror, inte är ett
  heltal och har en tolerans under 3 % (152 fält i 136 uppgifter).
- Varje svar är räknat om från uppgiftens data (`tools/fy2-oavrundade-svar-2026-12-01.py`, g = 9,82 m/s², c = 2,998·10⁸
  m/s, e = 1,602·10⁻¹⁹ C, h = 6,626·10⁻³⁴ J s, k = 8,988·10⁹, G = 6,674·10⁻¹¹, mₑ, mₚ, u och μ₀ = 4π·10⁻⁷).
  Skriptet stoppar om det beräknade värdet inte avrundas till exakt det lagrade, så modell och data är kontrollerade.
- Ungefär hälften var redan exakta (vågor med ljudfarten 340 m/s, Bohrnivåer, transiter, avläsningar ur figur,
  exakta kvoter) och är oförändrade.
- 58 uppgifter får ett oavrundat `rättSvar`. Toleransen står kvar och täcker svar räknade med andra vanliga
  konstantvärden. Kunskapsgymmets `friAvrundningRatt` godtar nu varje korrekt avrundning av svaret.
- Facit, texter och toleranser är oförändrade. Inga delkort har egna `rättSvar`.

## Kontroll

`kg-sjalvrattning-kontroll.cjs` på 17 kort: alla korrekt avrundade svar godtas, även med en extra siffra (4,41 kN,
2,454 A, 0,9798c, 5,87·10⁵ m/s, 15,7°). Fy2:s tolerans på 1,5 % godtar fortfarande svar som ligger nära (4,42 mot
4,413), som tidigare. Skydd: `tools/fy2-oavrundade-svar-2026-12-01.test.js`.

## Ändrade svar

| Uppgift | Område | Lagrat → oavrundat |
|---|---|---|
| 1.9 | cirkel | 4.4 → 4.4131 |
| 1.10 | cirkel | 1.5 → 1.5158; 2.4 → 2.3747 |
| 1.13 | cirkel | 1.9 → 1.9109 |
| 1.16 | kast | 0.57 → 0.57085; 2.4 → 2.3976 |
| 1.18 | kast | 1.3 → 1.3238 |
| 1.22 | kast | 25 → 24.918; 8.5 → 8.4802 |
| 1.34 | cirkel | 6.6 → 6.6483; 16 → 15.709 |
| 1.59 | kast | 3.1 → 3.1347; 62 → 61.755 |
| 1.61 | kast | 0.75 → 0.75075; 3.8 → 3.7674; 3.9 → 3.8755 |
| 1.64 | kast | 0.236 → 0.236; 8.4 → 8.3503; 3 → 2.9662 |
| 2.4 | fjadrar | 0.73 → 0.72556 |
| 2.13 | fjadrar | 0.44 → 0.4419 |
| 2.20 | svangningar | 0.79 → 0.7854 |
| 2.21 | svangningar | 7.9 → 7.8957 |
| 2.24 | svangningar | 0.55 → 0.5491 |
| 2.32 | pendlar | 0.64 → 0.63678 |
| 2.36 | pendlar | 4.4 → 4.4154 |
| 2.41 | pendlar | 1.5 → 1.486 |
| 2.43 | cirkel | 1.6 → 1.6159 |
| 3.1 | elektriska_falt | 5.6e-15 → 5.607e-15 |
| 3.10 | laddade_partiklar | 1.1e-13 → 1.1214e-13 |
| 3.23 | vaxelstrom_spole_kondensator | 67.7 → 67.726; 3.4 → 3.3961 |
| 3.29 | jordens_magnetfalt | 2.5 → 2.4537 |
| 3.31 | vaxelstrom | 0.48 → 0.48384 |
| 3.44 | magnetism | 0.0014 → 0.00144 |
| 3.54 | laddade_partiklar | 1.5e-20 → 1.5379e-20 |
| 3.55 | laddade_partiklar | 4.7 → 4.6851 |
| 3.72 | elektriska_falt | 8.4e-05 → 8.4262e-05 |
| 3.101 | orsted | 3.3 → 3.3333 |
| 4.14 | ljus_partikelstrom | 3.1 → 3.1; 0.9 → 0.89999 |
| 4.33 | laddade_partiklar | 1.7e-13 → 1.7302e-13 |
| 4.36 | de_broglie | 0.73 → 0.72741 |
| 4.39 | laddade_partiklar | 590000 → 5.872e+05; 2.8 → 2.7867 |
| 4.41 | laddade_partiklar | 9.7 → 9.7377 |
| 4.44 | laddade_partiklar | 1.3 → 1.2663 |
| 5.5 | exoplaneter | 0.49 → 0.48927 |
| 6.4 | tidsdilatation | 0.98 → 0.9798 |
| 6.5 | tidsdilatation | 6.9 → 6.9282 |
| 6.10 | tidsdilatation | 3.9 → 3.8774 |
| 6.13 | langdkontraktion | 0.7 → 0.69985 |
| 6.14 | langdkontraktion | 0.44 → 0.43589 |
| 6.16 | langdkontraktion | 9.1 → 9.0526 |
| 6.17 | langdkontraktion | 2.8 → 2.8267 |
| 6.20 | langdkontraktion | 0.9 → 0.90416 |
| 6.25 | tidsdilatation | 3.6 → 3.5707 |
| 6.27 | langdkontraktion | 7.7 → 7.7045 |
| 6.28 | langdkontraktion | 5.3 → 5.285 |
| 6.29 | langdkontraktion | 0.34 → 0.34117 |
| 6.34 | relativistisk_energi | 1.8e-30 → 1.7824e-30 |
| 6.35 | relativistisk_energi | 4.7e-12 → 4.6506e-12 |
| 6.36 | relativistisk_energi | 9.7e-12 → 9.6579e-12 |
| 6.37 | relativistisk_energi | 3.6e-28 → 3.5648e-28 |
| 6.40 | relativistisk_energi | 8.4 → 8.4112 |
| 6.45 | relativistisk_energi | 0.98 → 0.97977 |
| 2.176 | pendlar | 1.5 → 1.5352 |
| 4.57 | laddade_partiklar | 6.9 → 6.908 |
| 3.304 | spolar | 1.9 → 1.885 |
| 6.303 | tidsdilatation | 0.87 → 0.86603 |
