# Fy1 kapitel 8: varierade kort i ström och laddning (2026-12-04)

Omgång 12 samma dag (användaren: ”fortsätt”). strom hade 22/24 kort på nivå 1/2 och laddning 25/26.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| strom | 8.820–8.835 | 8 / 5 / 3 | mobilladdare (laddning), lampa (ström), leksaksmotor (tid), amperemeter, vad en amperemeter mäter (flerval), elektroner per sekund, förgrening, batteri i coulomb, hur länge batteriet räcker, elektroner genom glödlampa, blixt, elbil (kC), laddningstid, ström som ökar jämnt (area), pacemaker (år), ström ur antal elektroner |
| laddning | 8.840–8.855 | 8 / 5 / 3 | ballong mot håret, glasstav, lika laddningar (flerval), ballong mot tröja (flerval), laddning hos elektroner, influens i metallburk (flerval), två kulor som nuddar, ballong på vägg (flerval), tre kulor efter varandra, elektroner som tas bort, ny laddning, jordning (flerval), okänd laddning före kontakt, en mol elektroner, elektronernas massa, dammpartikel |

Totalt 32 kort, sju flerval. Elementarladdningen, elektronens massa och Avogadros tal står inte i frågorna; svaren har
två värdesiffror så att 1,60·10⁻¹⁹ och 1,602·10⁻¹⁹ C ger samma svar. Byggskript `tools/bygg-fy1-strom-laddning-2026-12-04.py`,
korten också i `agent/FY1_STROM_LADDNING_2026-12-04.json`.

## Kontroll

- `fysik1-strom-variation`, `fysik1-coulomb-hela`, `fysik1-facit-svarsrad`, `fysik-formelsamling` (inga nya fel),
  språktestet och bankvalidatorn har inga anmärkningar på de nya korten. Områdena har inga tester som låser antal eller
  räknar om svaren; svaren är kontrollerade i byggskriptet.
