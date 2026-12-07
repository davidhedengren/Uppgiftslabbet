# Teckentabellskort i Ma3 extrempunkter (2026-12-07)

Användarens önskemål: fler uppgifter där eleverna fyller i en teckentabell och mycket mängdträning på max- och
minpunkter.

## Nytt svarsformat i Kunskapsgymmet: `teckentabell`

```
svarstyp: "teckentabell"
teckentabell: {
  x: ["-2", "0", "2"],        // x-värden i LaTeX (tabellens rubrikrad)
  xFyll: false,               // true: eleven skriver x-värdena själv (nivå 3)
  xVarde: [-2, 0, 2],         // x-värdena som tal (rättning av xFyll)
  variabel: "x",
  rader: [
    {etikett: "f'(x)", typ: "tecken",  ratt: ["−","0","+","0","−","0","+"]},
    {etikett: "f(x)",  typ: "forlopp", ratt: ["↘","min","↗","max","↘","min","↗"], given: false}
  ]
}
rättSvar: "x = −2, 0, 2; f′(x): − 0 + 0 − 0 +; f(x): ↘ min ↗ max ↘ min ↗"   // sammanfattning, krävs av validatorn
tolerans: null, svarFormat: "text"
```

- Varje rad har 2n + 1 rutor: intervall och x-värden om vartannat.
- Eleven trycker på en ruta för att byta värde. Derivatans rad har + och − i intervallen, och 0, + och − under
  x-värdena. Funktionens rad har ↗ och ↘ i intervallen, och max, min och terrass under x-värdena.
- `given: true` visar raden ifylld. Det används på nivå 1, där eleven bara fyller i funktionens rad.
- Rättningen ger en del per rad som eleven fyller i, plus en del för x-raden när `xFyll` är satt. Det blir
  ”1 av 2 rätt” i Kunskapsgymmet. Felaktiga rutor blir röda och visar rätt värde.
- Uppgiftslabbet visar bara `t` och `s`. Frågan ”Gör en teckentabell för …” fungerar därför på papper.
- Kod i Kunskapsgymmets `index.html`: `arTecken`, `renderTeckenTask`, `teckenRatta`, `kollaTecken` och
  `teckenVisaFacit`. Test: `tools/teckentabell-2026-12-07.test.js` i Kunskapsgymmet.

## 24 kort: 3.1300–3.1323 (`omr` extrempunkter, `tillagd` "teckentabell 2026-12-07")

Byggskript: `tools/bygg-teckentabell-2026-12-07.py`. Test: `tools/teckentabell-2026-12-07.test.js`, som räknar om
tecknen numeriskt ur derivatan och kontrollerar derivatan mot funktionen.

| Nivå | Kort | Innehåll |
|---|---|---|
| 1 (8) | 3.1300–3.1307 | Derivatan given som formel, graf eller ord. Eleven fyller bara derivatans rad (4 kort) eller bara funktionens rad (2 kort, derivatans rad given), eller båda raderna med en linjär derivata (2 kort) |
| 2 (9) | 3.1308–3.1316 | Funktionen given, x-värdena står i tabellen och eleven fyller i båda raderna. Grad 3–4, pq-formeln, tre terrasspunktskort och funktionerna g och h |
| 3 (7) | 3.1317–3.1323 | Eleven hittar också x-värdena. Tre nollställen, x³-faktor (udda exponent byter tecken), 12x(x − 1)² med terrasspunkt |

Delmoment: Teckenstudium, Bestämma extrempunkter och Terrasspunkter.

## Granskning

- Alla 24 kort är renderade med fråga, ledtråd och facit och lästa. Figurerna 3.1303 och 3.1307 är justerade:
  etiketten y = f′(x) ligger inne i bilden, och linjen går inte över y-axelns siffror.
- Regelkontrollen gav inga fynd. `granska-uppgifter.js` ger inga fynd för de nya ID:na.
- I Kunskapsgymmet (gästläge) är följande testat: helt rätt, en felaktig ruta, tomma rutor (meddelandet ”Fyll i alla
  rutor”), x-värden skrivna med tangentbordet, Visa svar på ett kort med given rad, mobil 375 px och ljust läge.
  Tabellen får plats utan rullning på 375 px.
