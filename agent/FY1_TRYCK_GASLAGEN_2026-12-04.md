# Fy1 kapitel 6: varierade kort i tryck och gaslagen (2026-12-04)

Omgång 11 samma dag (användaren: ”fortsätt”). tryck hade 28 kort på nivå 1.

| Område | Nya ID:n | Nivå 1 / 2 / 3 | Exempel på sammanhang och sökt storhet |
|---|---|---|---|
| tryck | 6.740–6.755 | 8 / 5 / 3 | elefant, knivegg, kraft på fönster, skridskor, snöskor (flerval), kraft ur tryck, area för ett tryck, häftstift, låda på golv, cykeldäckets kontaktyta, hydraulisk lyft (figur), massa som lyfts hydrauliskt, tegelstenens största tryck, hur högt den stora kolven lyfts, järnkub, högsta tornet av betong |
| gaslagen | 6.760–6.775 | 7 / 6 / 3 | spruta, ballong i vatten, absoluta nollpunkten (flerval), gas som värms, sprayburk, gas som expanderar, cykelpump, bildäck efter körning, ballong som kyls, tryck efter två ändringar, absoluttryck ur övertryck, luftbubbla som stiger, temperatur för dubbel volym, väderballong, antal pumptag, syrgastub |

Totalt 32 kort, två flerval, en figur. I gaslagen är alla tryck absoluta. Kort med °C har `rättSvar` räknat med
273,15 och `rättSvar273` med 273 när svaren skiljer sig, så att Kunskapsgymmet godtar båda (6.767, 6.768, 6.772, 6.773).
Svaren lagras oavrundade. Järnets densitet står i `kgInstruktion` (6.754); betongens densitet är uppgiftens egen.
Byggskript `tools/bygg-fy1-tryck-gaslagen-2026-12-04.py`, korten också i `agent/FY1_TRYCK_GASLAGEN_2026-12-04.json`.

## Kontroll

- Svaren räknas om oberoende i `fysik1-tryck` (105 uppgifter, 135 svarsrader) och `fysik1-gaslagen` (239 fält, med
  både 273,15 och 273). `fysik1-facit-svarsrad`, `fy1-revision-2026-11-27` och bankvalidatorn är godkända.
