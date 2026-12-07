# Ma3 andraderivatan: påfyllnad 2026-12-07

Området hade få kort på träningsnivå 1–2. Här läggs 28 nya kort till, 3.1405–3.1432, med `tillagd`
”ma3 andraderivatan 2026-12-07”: 12 på nivå 1, 11 på nivå 2 och 5 på nivå 3. Kurs 1b och 1c (inget absolutbelopp).
- Byggskript: `tools/bygg-ma3-andraderivatan-2026-12-07.py`.
- Test: `tools/ma3-andraderivatan-2026-12-07.test.js` i båda repona. Uppgiftslabbets test räknar om svaren numeriskt,
  Kunskapsgymmets test rättar riktiga svar (med och utan enhet, decimal och bråk) och nekar vanliga fel.

| Delmoment | Nivå 1 | Nivå 2 | Nivå 3 |
|---|---|---|---|
| Andraderivatan och funktionens graf (17) | f″ av polynom, f″ ur given f′, acceleration ur s(t), f″ som uttryck | största värde, min/max med f″ (flerval), byte av böjning, bestäm a, 4√x och 1/x, raket, f″ i maximipunkten ur graf (x³ − 3x), maximipunkt (flerval) | bestäm a ur byte av böjning, bestäm k och a |
| Andraderivatans tecken och grafens form (11) | tecken på f″ ur parabelgraf (flerval), f″ ur graf och tabell till f′, f″ = 0 för linjär funktion, f″ > 0 (flerval) | var f″ < 0 ur grafen till f′ (flerval) | när försäljningen ökar snabbast, terrasspunkt (flerval) |

## Regler

- Facit följer FACITMALL: deriveringsregeln \(\frac{d}{dx}x^n=nx^{n-1}\) står i en rubrik, svarsrad sist.
  Flervalens felaktiga alternativ har kommentarer som förklarar felet.
- Ingen miniräknare och ingen GeoGebra: alla beräkningar är korta.

## Kontroll

Alla svar är omräknade i skriptet och testet. Regelkontrollen och granska-uppgifter gav inga fynd för de nya id:na.
Fråga, ledtråd och facit är renderade och lästa för 3.1410, 3.1411, 3.1413, 3.1418, 3.1420, 3.1422, 3.1425, 3.1428
och 3.1430 (alla figurer, tabellen och flera flerval).
- Efter renderingen börjar x-axeln i 3.1410 och 3.1420 vid 0, så att y-axelns siffror inte hamnar på kurvan.
  3.1420 fick derivatan \(-0{,}5(x-2)^2+2\), svaret \(x>2\), och kurvan i 3.1410 slutar före siffran 5.
- 3.1428 gav först svaret 3, samma som nivå 3-kortet 3.1267 (`tools/ma3-niva3-tunna-2026-10-26.test.js` förbjuder
  det). Funktionen är nu \(S(t)=-t^3+12t^2+10t\) med svaret 4.
- Alla test som läser `uppgiftermato1.js` är körda. Kvar står bara fel som fanns före ändringen (granska-svg,
  svg-bredd, ma3-sinus-c, matematik-formagor, sprak-2026-11-17, verktygspolicy).
