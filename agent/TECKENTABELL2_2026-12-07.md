# Teckentabeller omgång 2 (2026-12-07)

Lärarens önskemål: ”uppgifterna med teckentabell var trevliga. lägg till många såna, och även där man ska fylla i
(klicka i) hela tabellen”.

Byggskript: `tools/bygg-teckentabell2-2026-12-07.py` (återanvänder omgång 1, `tools/bygg-teckentabell-2026-12-07.py`).
Test: `tools/teckentabell2-2026-12-07.test.js`. Kort 3.1348–3.1379 i Ma3c (`uppgiftermato1.js`), `tillagd`
”teckentabell 2 2026-12-07”.

## Innehåll (32 kort, nivå 1/2/3 = 8/14/10)

- **Hela tabellen (15 kort):** eleven skriver x-värdena själv och klickar i både derivatans och funktionens rad. Det gäller
  nivå 2 med enkla andragradsfunktioner, avläsning ur grafen till f eller f′, och nivå 3 med tredje- till femtegradsfunktioner.
- **Nya representationer:**
  - grafen till f (inte f′): läs av topp och dal (3.1354, 3.1355, 3.1366);
  - växande och avtagande i ord → derivatans tecken (3.1351, 3.1352);
  - derivatans rad given, fyll i funktionens rad (3.1353, terrasspunkt);
  - derivatans graf som nuddar x-axeln (3.1365, 3.1379).
- **x-värden som bråk** (2/3 i 3.1372, 3.1373) och **ln 2, ln 3, ln 2/2** (3.1368, 3.1369, 3.1377). ln-värdena står
  givna i tabellen, eftersom eleven inte kan skriva ln i rutan.
- **Områden:** 23 kort i extrempunkter (Teckenstudium, Bestämma extrempunkter, Terrasspunkter) och 9 i derivatan_och_grafen
  (Funktionens graf och derivatans graf, Växande och avtagande).

## Kunskapsgymmet

`teckenXTal` rättar elevens x-värden. Den godtar heltal, decimaltal och bråk a/b. Tidigare lästes ”1/3” som 1, eftersom
`talAv` bara läste talet i början av svaret. Instruktionen säger ”(bråk som 1/3)” när något x-värde inte är ett heltal.
Testet finns i `tools/teckentabell-2026-12-07.test.js` i Kunskapsgymmet.

## Kontroll

Alla tecken är beräknade med exakta bråk, testpunkterna ligger i rätt intervall och nollställena är kontrollerade.
Regelkontrollen hittade inget, och granska-uppgifter ger inga fynd. Upprepade texter för figurkorten har gjorts olika.

Fråga, ledtråd, facit och tabell är renderade och lästa för 3.1354, 3.1355, 3.1366, 3.1367, 3.1368, 3.1372, 3.1378
och 3.1379. Rättat efter renderingen:
- `\'` gav en accent i stället för prim;
- figuretiketterna låg på kurvan i 3.1355 och 3.1378;
- ”≈ −1,00” ändrat till ”= −1”;
- eˣ i ledtrådarna.
