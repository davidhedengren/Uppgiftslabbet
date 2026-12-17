# Ma3c gränsvärde: enklare nivå 1 och 2 utan ensidiga gränsvärden (2026-12-17, Claude Code/Opus 5.5)

Användaren skrev 2026-12-17: ”Många nivå 1 är lite svåra och vi behöver några rakt på enkla, vi behöver inte blanda in höger- och vänstergränsvärde alls i detta skede, det kommer inte förrän man pratar om deriverbarhet.” Hen lade till: ”gäller även nivå 2”.

Banken är `uppgiftermato1.js`, området `gransvarde`. Det hade 152 kort, varav 45 på nivå 1 och 58 på nivå 2.

## Ändringar

Ändringarna i befintliga kort är gjorda med `tools/mato1-gransvarde-nivaer-2026-12-17.py` och de nya korten med `tools/bygg-mato1-gransvarde-enkla-2026-12-17.py`.

- **Ensidiga gränsvärden flyttas till deriverbarhet (16 kort).** Korten flyttas till kapitel 3 och familjen ”Vänster- och högergränsvärden”, och nivåerna står kvar. Det gäller 1.483, 1.941, 1.1568, 1.1661, 1.1666, 1.1670, 1.1502 och 1.1517 på nivå 1, 3.51, 3.816, 1.1516, 1.1579 och 1.1679 på nivå 2 och 1.276, 1.277 och 1.1687 på nivå 3. Korten handlar om styckvisa funktioner, grafer med språng, |x|/x och 1/x från två håll. `omrTidigare` och `familjTidigare` sparar det gamla området och den gamla familjen.
- **Nivå 1 → 2 (10 kort).** Korten kräver mer än insättning eller att c/x går mot 0. Det gäller förkortning med x (1.1567, 1.1667), division med x när x växer (1.1504, 1.1664), exponentiella modeller (1.1501, 1.1506, 1.1565, 1.1665, 1.1668) och en parameter (1.1507).
- **Nivå 2 → 3 (11 kort).** Korten får niva C och poängen 0/1/0, som nivå 3 i övrigt. Det gäller:
  - en parameter som gör gränsvärdet ändligt (3.803, 3.804, 1.1515, 1.1578, 1.1677) och en parameter i ett gränsvärde när x växer (1.436);
  - rot ur en kvot (1.437);
  - konjugatregeln med rötter (1.525, 1.1575);
  - faktorisering av både täljare och nämnare (1.1674);
  - ett tredjegradsuttryck (1.1681).
- **Tolv nya raka kort (1.1693–1.1704):**
  - Nivå 1 (8 kort): insättning i polynom, i potenser och i kvoter, 31 − 4/x när x växer och en flervalsfråga om 5/x.
  - Nivå 2 (4 kort): bryt ut x och förkorta, bryt ut 4 och använd konjugatregeln, (x + 3)/(5x) och (7x + 4)/(4x − 1) när x växer.
  - Inga svar upprepar ett annat kort i området.
- **1.148:** ledtråden handlade om kontinuitet för en styckvis funktion. Nu hjälper den till med själva uppgiften.

Tabellkorten säger fortfarande att värdena närmar sig talet ”från vänster och från höger”. Det beskriver hur man läser tabellen och är inget ensidigt gränsvärde.

## Efter ändringen

- gransvarde har 148 kort: 36 på nivå 1, 55 på nivå 2, 36 på nivå 3, 14 på nivå 4 och 7 på nivå 5.
- deriverbarhet har 107 kort, varav 16 i familjen ”Vänster- och högergränsvärden”.

## Kontroll

- `tools/mato1-gransvarde-enkla-2026-12-17.test.js` låser beslutet. Den kontrollerar att inga ensidiga gränsvärden finns i gransvarde, vilka kort som flyttats och till vilka nivåer, och att de nya svaren stämmer.
- Testerna som låste område och nivå för korten följer beslutet: `ma3-gransvarde-2026-12-09`, `ma3-gransvarde-2-2026-12-10`, `ma3-tangent-gransvarde-3-2026-12-15`, `ma3-gransvarden-2026-10-24` och `ma3-ma4-figurer-2026-10-21`.
- Alla 154 testfiler som läser `uppgiftermato1.js` ger samma resultat som före ändringen. Nio av dem fallerade redan innan.
- Rättningskontrollen i Kunskapsgymmet: 5909 kort, inga fel.

## Kontinuitet: fem kort till deriverbarhet på nivå 3

Användaren beslutade om korten i kontinuitet vars fråga handlar om vänster- och högergränsvärden: ”flytta dem, men lägg dem på nivå 3”. Ändringen är gjord med `tools/mato1-kontinuitet-ensidiga-2026-12-17.py`.

- De fem korten är 1.927 (tabell), 1.1442 (flerval om ett hopp), 1.1447 (båda ensidiga gränsvärdena i en graf), 1.1592 och 1.1611 (ett ensidigt gränsvärde i en graf).
- De ligger nu i deriverbarhet, familjen ”Vänster- och högergränsvärden”, på nivå 3 med niva C och poängen 0/1/0.
- Styckvisa funktioner där en parameter ska göra funktionen kontinuerlig står kvar i kontinuitet.

Efter ändringen har kontinuitet 115 kort (30 på nivå 1 och 39 på nivå 2), och deriverbarhet har 112 kort, varav 21 i familjen ”Vänster- och högergränsvärden”.

Testerna `ma3-kontinuitet-2026-10-24`, `ma3-kontinuitet-2026-12-08`, `ma3-kontinuitet-2-2026-12-10` och `ma3-ma4-figurer-2026-10-21` följer beslutet, liksom Kunskapsgymmets kopior av de tre kontinuitetstesterna. `mato1-gransvarde-enkla-2026-12-17` kontrollerar dessutom att ingen fråga i kontinuitet handlar om ensidiga gränsvärden. Rättningskontrollen: 5909 kort, inga fel.
