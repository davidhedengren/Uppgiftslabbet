# Ma1: rita grafen från en värdetabell (2026-12-15)

Användaren (till övningshäftet om koordinatsystem, värdetabell, graf och formel): ”lägg också till några rita grafen
från en värdetabell”. Banken hade inga uppgifter där värdetabellen är given och eleven ritar grafen i ett färdigt
rutnät. 2.668, 2.714, 2.721, 2.727 och 2.734 har ”c) Rita grafen” efter att eleven själv gjort tabellen, men inget
rutnät.

Skript: `tools/ma1-rita-graf-fran-tabell-2026-12-15.py` (idempotent, `--skriv`). Test:
`tools/ma1-rita-graf-fran-tabell-2026-12-15.test.js`.

## Nya uppgifter (område representationer, familj ”Växla mellan text, graf och tabell”, Ma1a/1b/1c, E)

| id | nivå | innehåll | avläsning |
|---|---|---|---|
| 2.797 | 1 | \(y=x+1\), bara positiva värden | – |
| 2.798 | 1 | \(y=x-1\) med negativa koordinater | – |
| 2.799 | 2 | dunk som läcker, \(8-2x\) liter | b) 3 liter efter 2,5 h |
| 2.800 | 2 | solros, \(2x+4\) cm | b) 9 cm efter 2,5 dagar |
| 2.801 | 2 | \(y=2x-3\) | b) \(y=0\) vid \(x=1{,}5\) |
| 2.802 | 2 | \(y=3\) | b) vågrät linje, förklara varför |
| 2.803 | 2 | mobilbatteri, \(100-10x\) % | b) 70 % efter 3 h, c) tomt efter 10 h |
| 2.804 | 2 | cykel, \(0{,}3x\) km | b) 7,5 km efter 25 min |

- Frågan har värdetabellen och ett tomt koordinatsystem (rutnät, axlar, skala). Facit visar punkterna och den röda
  linjen; avläsningarna visas med tunna blå linjer och en blå punkt. Inga streckade linjer.
- Facitmall: ”Varje kolumn i tabellen är en punkt” → ”Pricka in punkterna” → ”Punkterna ligger på en rät linje”,
  och för avläsningen ett steg som går från axeln till linjen och en kontroll mot tabellen.
- För papper: `svarstyp: figur`, `självrättning: false`, `spel: false` (som 2.727). Inga konstanter eller
  svarsformer i texten. Miniräknare och GeoGebra behövs inte (`false`): eleven ritar och läser av.
- Rutnäten har högst 9 rader, eftersom figurer i utskriften begränsas till 62 mm höjd (80 mm i svarsbladen). Med fler
  rader blir rutorna för små att rita i. Därför har batteriaxeln steget 20 % och solrosaxeln 2 cm.
- `svarEnhet` per del (`['', 'liter']` osv.) ger enheten på svarslinjen i svarsbladen.

## Svarsrader

`svarsradRitas` i `index.html` hoppar nu också över delar som börjar med ”Rita grafen/graferna/linjen/kurvan” och
saknar frågetecken. Eleven ritar i rutnätet, och bara avläsningarna får svarslinje. Det gäller också c) i 2.727,
2.668 m.fl. Se `agent/SVARSRADER_2026-12-15.md`.

## Granskning

Uppgift, ledtråd och facit är renderade i PDF (övningsblad med svarsrader och facit) och genomlästa. Alla tabellpunkter
och avläsningar är omräknade i skriptets `kontroll()` och i testet. `granska-uppgifter.js` ger inga fynd för
2.797–2.804 (2.798 omformulerad efter VERY_SIMILAR_TEXT mot 2.797).
