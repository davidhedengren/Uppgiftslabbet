# Ma3 derivata_a_x – påfyllnad 2026-12-09 (omgång 38)

Det här är omgång 38 i den löpande Ma3-påfyllnaden, som användaren bad om med orden ”fortsätt bygg mängdträningsuppgifter”.

Före omgången hade området 71 kort, fördelade så här på nivå 1–5: 18/31/16/5/1. Nu har 32 kort lagts till, 2.1666–2.1697 (tillagd `ma3 derivata_a_x 2026-12-09`). Byggskriptet är `tools/bygg-ma3-derivata-a-x-2026-12-09.py`.

| nivå | antal | innehåll |
|---|---|---|
| 1 | 8 | derivera 9ˣ och −2 · 3ˣ, vilken funktion som har derivatan 2ˣ ln 2 (flerval), 3ˣ med basen e, a ur e^(x ln 5), exakt f′(0) för 4 · 2ˣ, populationens tillväxt vid t = 0, när derivatan av aˣ är negativ (flerval) |
| 2 | 10 | 5 · 2ˣ − 3x, 2^(3x), procentuell ökning ur 800e^(0,2t), exakt f′(2) för 10ˣ, tangent till 0,5ˣ i figur, derivera e^(x ln 3), sparkonto, läkemedel, a ur 6e^(0,5t), f′(1) ur tabell |
| 3 | 9 | deluppgifter om 2 · 6ˣ (f′(0), f′(1), när f′ = 100), följare, tangentens skärning med y-axeln, k och halveringstid, tangent parallell med en linje, bilens värde, två tillväxtmodeller (flerval), f′ = −f, f′(0) som en logaritm |
| 4 | 5 | lika snabb tillväxt för två populationer, tangent genom (1, 0), C och a ur f(0) och f′(2), a ur tangentens nollställe, startbelopp ur tillväxthastighet |

Kurs 1b och 1c, kapitel 2. Familjerna fördelar sig så här: Derivera a^x 24 och Skriva a^x med basen e 8.

## Regler som följts

- Inga svar upprepar ett befintligt svar i området. Skriptet stoppar om något gör det.
- Exakta uttryckssvar är utan räknare, och närmevärden tillåter räknare.
- Rubrikerna innehåller formeln:
  - \(D(a^x)=a^x\ln a\)
  - \(D(C\cdot a^x)=C\cdot a^x\ln a\)
  - basbytet \(a^x=e^{x\ln a}\)
  - \(D(e^{kx})=ke^{kx}\)
  - logaritmlagarna
- Stilguiden följs (”För funktionen f gäller att …”, ”I tabellen visas …”, ”Figuren visar grafen till …”), och inga FORBJUDET-ord förekommer.
- Delkorten i 2.1684 har samma inledning, och nivån stiger 1 → 2 → 3.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, facit och delkort. Efter genomläsningen ändrades följande:

- `rättSvar` i 2.1688 har fem decimaler (0,13499), så att 0,13 avrundas rätt.
- Rubriken i 2.1696 skrevs om.
- Rubriken ”Logaritmera” i 2.1693 fick ekvationen.
- Svarsraden i 2.1680 rättades till 794 kr per år. Den stod först som 795, men 794,49 avrundas nedåt.

Tester:

- `tools/ma3-derivata-a-x-2026-12-09.test.js` har 6 tester. Alla svar räknas om, och uttryck jämförs numeriskt.
- Kunskapsgymmets test kontrollerar självrättningen med uttryck i olika former, avrundade svar, ordnade svar, deluppgifter och flerval.
- `ma3-derivata-a-x-2026-12-08`, `facit-rubriker` och `ma3-niva3-tunna` går också igenom.

Validatorn har inga anmärkningar.

Iakttagelser om självrättningen, som inte har ändrats:

- Enheten ”kr per år” godtas inte som skriven enhet. Svaret godtas utan enhet. Det gäller också det äldre kortet 2.1424.
- Grova avrundningar godtas, till exempel 20 för 22,14 %.

Efter omgången har området 103 kort, fördelade så här på nivå 1–5: 26/41/25/10/1.
