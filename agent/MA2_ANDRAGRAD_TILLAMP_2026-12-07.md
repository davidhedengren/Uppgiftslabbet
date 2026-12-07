# Ma2 andragradsfunktioner_tillampningar: påfyllnad 2026-12-07

Området hade 48 uppgifter men bara 9 på träningsnivå 1 och 8 på nivå 2. 29 nya kort, 2.1262–2.1290, med
`tillagd` ”ma2 andragrad tillämpningar 2026-12-07”.
- Byggskript: `tools/bygg-ma2-andragrad-tillamp-2026-12-07.py`.
- Test: `tools/ma2-andragrad-tillamp-2026-12-07.test.js` i båda repona. Kunskapsgymmets test rättar riktiga svar
  med och utan enhet.

| Delmoment | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| Rörelse- och höjdmodeller (13) | delfin, fontänstråle (graf), h(1) = 5 (flerval), raket (tabell) | ramp, groda, nyckel tillbaka på samma höjd, modellraket i luften, vattenraket högsta höjd, simhopp (pq, negativ rot) | två bollar på samma höjd, bestäm b ur toppens läge, basketkorg (välj rätt rot) |
| Optimering (9) | area ur graf, biljettpris ur tabell, odlingsland A(2) | tröjor (V(0) = V(80)), kaninhage mot vägg (figur), två tal med summa 14 | kaffebar (pris, inte höjning), ränna (figur, två svar), bullar (K(0) = K(200)) |
| Olikheter och intervall (7) | valv med linje h = 3 (graf), tolka h(t) > 10 (flerval), pil över 40 m (graf) | växthus T(t) ≥ 28, kiosk med vinst, odlingsland A ≥ 21 | golfboll över 8 m (sträcka) |

## Metoder och regler

- Ma2-metoder:
  - symmetrilinjen mitt emellan nollställena, eller mellan två x med samma värde (V(0) = V(80));
  - kvadratroten när den passar;
  - pq-formeln när ekvationen behöver den (FACITMALL, Ma2-undantaget: ingen grafisk huvudlösning).
- Varje facit har en formel i någon rubrik och en svarsrad. Intervallsvaren är ordnade (`från x =`, `till x =`).
- Miniräknare tillåts bara där talen kräver det: 2.1269, 2.1274, 2.1283 och 2.1290.

## Kontroll

Alla svar är omräknade i skriptet med `assert`. Regelkontroll och granska-uppgifter gav inga fynd. Fråga, ledtråd och
facit är renderade och lästa för 2.1263, 2.1265, 2.1274, 2.1275, 2.1276, 2.1279, 2.1282, 2.1284 och 2.1286. Efter
renderingen förlängdes x-axeln i 2.1263, eftersom kurvan låg mot axeletiketten.

## Rättning samma dag: dubblettfacit mot äldre kort

`tools/ma2-omgang-2-2026-10-24.test.js` kräver att korten 2.1000–2.1096 inte delar facit med något annat kort i samma område. Fyra av de nya korten krockade, och 2.1275 var dessutom samma uppgift som 2.1093 (omkretsen 24 cm, största arean 36 cm²). Byggskriptet är ändrat, och de fyra korten i banken är synkade fält för fält mot dess utdata. Övriga 25 kort är oförändrade.

| Id | Krock | Före | Efter |
|---|---|---|---|
| 2.1269 | 2.1094 (8 m) | \(h(t)=-4{,}9t^2+39{,}2t\), 8 s | \(h(t)=-4{,}9t^2+34{,}3t\), 7 s |
| 2.1273 | 2.1090 (20 enheter) | toppen efter 2 s, \(b=20\) | toppen efter 1,4 s, \(b=14\) |
| 2.1275 | 2.1093 (36 cm²) | omkretsen 24 cm, 36 cm² | omkretsen 32 cm, 64 cm² (ny graf) |
| 2.1277 | 2.1094 (8) | \(A(2)=8\) m² | \(A(2{,}5)=8{,}75\) m² |

Facit, ledtrådar och grafen är renderade och lästa. Regressionstest finns i `tools/ma2-andragrad-tillamp-2026-12-07.test.js`.
