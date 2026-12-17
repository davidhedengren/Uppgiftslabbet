# Fy1: delkort som visade samma data två gånger (2026-12-17, Claude Code/Opus 5.5)

Kunskapsgymmets `tools/delkort.test.js` föll på 27 punkter med dagens banker.

## Orsaker

- 21 fel hade en och samma orsak: testet läste inte in `arTecken`, som `expectedAnswersForTask` anropar sedan svarstypen teckentabell kom till (de8804b). Funktionen är nu tillagd i testets lista.
- 5.133 a och 5.575 a var verkliga brister för eleverna. Delkortets text började med hela inledningen och följdes av en självständig fråga som upprepade samma data. Eleven läste till exempel om bilen, släpet, 22 kW och 60 m, och direkt efteråt ”En bil som har massan 1500 kg och ett släp med massan 800 kg kör tillsammans i 25 m/s. Hur stor är deras totala rörelsemängd?”.
- Resten var textkrav i testet som blivit inaktuella efter tidigare språkpass. Dagens formuleringar behålls, och testet kräver dem inte längre:
  - ”Svara i kg”: enheten visas efter svarsfältet.
  - ”x=\ldots” och fältordningen: fälten har etiketter.
  - ”mätt från marken/bryggan/skeppet”: borttaget 2026-11-17 som läroboksspråk. Svaren räknas som förut.
  - Isens densitet står i `kgInstruktion`, som Kunskapsgymmet lägger till i texten.
  - 2.261 har det oavrundade svaret.
  - 1.124 har en ny formulering.

## Ändrat i Fy1 (`tools/fy1-delkort-utan-upprepad-inledning-2026-12-17.py`)

Urvalet är delkort vars fråga innehåller alla tal i inledningen. Det gav 63 delkort, och alla lästes för hand.

- **Inledningen borttagen i 46 delkort**, där resten är en självständig uppgift. Exempel: 3.82 b, 4.545 c–d, 5.4 b–c, 6.51 b, 7.6 a, 8.90 a och c, 9.56 a och 9.84 a–c.
- I 7.209 b och 6.220 a stämde inledningen inte helt med frågan; i 7.209 b nämnde bara frågan kopparkärlet. Nu syns bara frågan.
- **Undantagna, 17 delkort:**
  - Inledningens figur behövs eller hör till uppgiften: 3.301–3.308, 4.201, 4.237, 7.30, 8.127, 8.164, 9.36 b–c och 9.49 a.
  - 6.72 a: frågan börjar ”Mätaren visar …” och syftar på inledningen.
- **För hand:**
  - 5.133 a och c fick bara frågan.
  - 5.133 b saknade motorns effekt och har fått den: ”En bil med släp kör med den konstanta farten 25 m/s på en plan väg. Motorns nyttiga effekt är 22 kW. Hur stor är motståndskraften?”.
  - 5.575 a visar inte längre massan 60 kg, som inte behövs för motståndskraften. Delarna b och c behåller den.
  - 7.36 c saknade egen text och fick därför bastuinledningen (12 m³, 1005 J/(kg·K)). Nu visas bara frågan, som redan anger energin och effekten.

Huvuduppgiften, facit, svar och rättning är oförändrade.

## Kontroll

- `tools/fy1-delkort-utan-upprepad-inledning-2026-12-17.test.js` har 3 tester.
- KG:s `tools/delkort.test.js` ger nu 38 godkända och 0 fel; tidigare var det 27 fel.
- Av 201 UL-tester som läser Fy1-banken faller 19, och exakt samma 19 faller med banken från före ändringen.
- Rättningskontrollen för Fy1 ger 9627 kort och 2 fel, alltså oförändrat.
