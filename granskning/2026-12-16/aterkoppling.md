# Generisk återkoppling i Kunskapsgymmets flervalskort (kvalitetslyftet fas 1)

Byggd med `node tools/bygg-mallserier.js`. Underlag för fas 4 (pedagogisk återkoppling). Listan gäller kort som
Kunskapsgymmet visar (`spel` inte `false`, delkort för sig). Generiska kommentarer känns igen med
`GENERISKA_KOMMENTARER` i `tools/granska-uppgifter.js`, till exempel ”Pröva sambandet för de givna villkoren.” och
”Se förklaringen i facit.”. Användaren räknade 2026-12-16 150 svarsalternativ i 73 spelbara Fy1-kort med den första.

| Bank | Kort med generisk kommentar på fel svar | sådana alternativ | Kort med generisk kommentar på rätt svar | Fel alternativ utan kommentar |
|---|---:|---:|---:|---:|
| Ma1 | 0 | 0 | 0 | 0 |
| Ma2 | 0 | 0 | 0 | 15 |
| Ma3c | 0 | 0 | 0 | 0 |
| Ma4 | 0 | 0 | 0 | 15 |
| Ma5 | 0 | 0 | 0 | 30 |
| Fy1 | 0 | 0 | 4 | 0 |
| Fy2 | 4 | 12 | 0 | 17 |
| AI1 | 0 | 0 | 0 | 0 |

## Ma2 (`uppgifterma2.js`)

| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |
|---|---|---:|---:|---:|---|
| `korrelation_koefficient` | 4.378d | 0 | 0 | 3 |  |
| `kvartiler_percentiler` | 4.2159 | 0 | 0 | 3 |  |
| `samhallsvetenskapsprogrammet` | 5.185 | 0 | 0 | 3 |  |
| `samhallsvetenskapsprogrammet` | 5.188 | 0 | 0 | 3 |  |
| `standardavvikelse` | 4.2153 | 0 | 0 | 3 |  |

## Ma4 (`uppgiftermato2.js`)

| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |
|---|---|---:|---:|---:|---|
| `andragradsekv_komplexa` | 4.635 | 0 | 0 | 3 |  |
| `imaginara_tal` | 4.647 | 0 | 0 | 3 |  |
| `radianbegreppet` | 2.738 | 0 | 0 | 3 |  |
| `radianbegreppet` | 2.741 | 0 | 0 | 3 |  |
| `radianbegreppet` | 2.743 | 0 | 0 | 3 |  |

## Ma5 (`uppgiftermatf1.js`)

| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |
|---|---|---:|---:|---:|---|
| `homogena_forsta` | 4.676 | 0 | 0 | 3 |  |
| `indirekta_bevis` | 2.726 | 0 | 0 | 3 |  |
| `indirekta_bevis` | 2.727 | 0 | 0 | 3 |  |
| `indirekta_bevis` | 2.728 | 0 | 0 | 3 |  |
| `indirekta_bevis` | 2.729 | 0 | 0 | 3 |  |
| `mangdlara_grund` | 1.816 | 0 | 0 | 3 |  |
| `mangdlara_grund` | 1.817 | 0 | 0 | 3 |  |
| `vad_ar_diffekv` | 4.667 | 0 | 0 | 3 |  |
| `vad_ar_diffekv` | 4.669 | 0 | 0 | 3 |  |
| `vad_ar_diffekv` | 4.672 | 0 | 0 | 3 |  |

## Fy1 (`uppgifter.js`)

| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |
|---|---|---:|---:|---:|---|
| `medicinska_metoder` | 9.506 | 0 | 1 | 0 | Rätt. |
| `medicinska_metoder` | 9.507 | 0 | 1 | 0 | Rätt. |
| `medicinska_metoder` | 9.510 | 0 | 1 | 0 | Rätt. |
| `medicinska_metoder` | 9.511 | 0 | 1 | 0 | Rätt. |

## Fy2 (`uppgifter2.js`)

| Område | Kort | Generiska på fel svar | på rätt svar | Fel utan kommentar | Kommentarer |
|---|---|---:|---:|---:|---|
| `de_broglie` | 4.544 | 0 | 0 | 3 |  |
| `em_vagor` | 4.546 | 0 | 0 | 3 |  |
| `interferens` | 2.539 | 1 | 0 | 0 | Det är tvärtom. |
| `kosmologi` | 5.51 | 1 | 0 | 0 | Det är tvärtom. |
| `kosmologi` | 5.489 | 0 | 0 | 3 |  |
| `magnetism` | 3.464 | 5 | 0 | 0 | Kontrollera högerhandsregeln igen. |
| `magnetism` | 3.467 | 5 | 0 | 0 | Kontrollera högerhandsregeln igen. |
| `magnituder` | 5.24c | 0 | 0 | 2 |  |
| `vaxelstrom_spole_kondensator` | 3.587 | 0 | 0 | 3 |  |
| `vaxelstrom_spole_kondensator` | 3.600 | 0 | 0 | 3 |  |

