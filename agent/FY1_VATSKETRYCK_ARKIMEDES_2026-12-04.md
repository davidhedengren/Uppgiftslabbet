# Fy1 kapitel 6: varierade kort i vätsketryck och Arkimedes princip (2026-12-04)

Omgång 9 samma dag (användaren: ”fortsätt där”, kapitel 6 och 7). vatsketryck hade 22 kort på nivå 1 och arkimedes 24.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| vatsketryck | 6.700–6.717 | 8 / 6 / 4 | pool, dykare i sjö, djup ur tryck, kärl med olika form (flerval), absoluttryck på 4 m, oljetank, kraft på en lucka, vattentorn, olja i U-rör, ubåtsfönster i havet, manometer på gasledning, dubbla lufttrycket, sugrör, kraft på glasbotten, kraft på dammlucka, vatten ovanpå kvicksilver, tryck i dykarens lungor, olja ovanpå vatten |
| arkimedes | 6.720–6.737 | 8 / 6 / 4 | sten under vatten, badboll, flytande kloss (flerval), lyftkraft ur vägningar, båtens undanträngda volym, varför stålfartyg flyter (flerval), heliumballong, kraftmätare under vatten, nyckelns densitet, träkloss, isflak i havet, last på pråm, heliumballongens last, aluminiumklot i tråd, okänd vätskas densitet, flotte, stålkula som släpps, varmluftsballong |

Totalt 36 kort, tre flerval. Tabelldensiteter (vatten, havsvatten, is, aluminium, stål, kvicksilver) står bara i
`kgInstruktion`; gasernas och uppgifternas egna densiteter (olja, trä, luft, helium) står i texten. Svaren står som hela tal
med tre värdesiffror, eftersom testerna läser det första talet efter ”Svar:”. 6.730 lagrar `rättSvar` oavrundat
(testet jämför exakt). Byggskript `tools/bygg-fy1-vatsketryck-arkimedes-2026-12-04.py`, korten också i
`agent/FY1_VATSKETRYCK_ARKIMEDES_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-vatsketryck` (141 fält) och `fysik1-arkimedes` (192 fält).
- `fy1-revision-2026-11-27` (inga tabelldensiteter i frågetexterna), `fysik1-facit-svarsrad`, språktestet och
  bankvalidatorn har inga anmärkningar på de nya korten.
