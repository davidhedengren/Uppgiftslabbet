# Ma2 linjära ekvationssystem: påfyllnad 2026-12-10 (omgång 33)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter enligt användarens ”fortsätt”. Programområden, VVS, speciella
ekvationssystem och ekvationssystem med tre obekanta hoppas över (användarbeslut).

`linjara_ekvationssystem` (Ma2 kapitel 1, `kurs` 2a, 2b och 2c) hade 52 kort. Omgången lägger till 32 nya kort, 1.1561–1.1592,
med `tillagd` ”ma2 linjära ekvationssystem 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har
området 84 kort. Fördelningen på delmoment:

| Delmoment | Antal kort |
|---|---|
| Lösa och kontrollera ekvationssystem | 11 |
| Ställa upp ekvationssystem i sammanhang | 12 |
| Ekvationssystem i text och med parametrar | 9 |

## Innehåll

- **Lösa:**
  - additions- och substitutionsmetoden;
  - två uttryck för \(y\) som sätts lika;
  - multiplikation före subtraktion;
  - negativ lösning;
  - decimaler och bråk som tas bort först.
- **Kontrollera:**
  - vilket talpar som löser systemet (flerval med kommentar till varje fel);
  - om en punkt ligger på två linjer.
- **Antal lösningar:**
  - exakt en lösning (olika lutning);
  - ingen lösning (parallella linjer);
  - \(a\) så att systemet saknar lösning;
  - \(a\) och \(b\) så att det får oändligt många lösningar.
- **Sammanhang:**
  - fika, klass, höns och kaniner (flerval om vilket system som stämmer), likbent triangel, bio, böcker, mynt;
  - saftblandning, flygplan med vind, ålder, nötblandning;
  - pengar som byter ägare mellan Kalle och Lisa.
- **Parametrar:**
  - \(a\) ur en given lösning;
  - \(a\) och \(b\) ur en given lösning;
  - \(k\) och \(m\) för en linje genom två punkter;
  - \(a\) så att lösningen har \(y=3x\).

Inga figurer. Omgången har mest räkning, och korten har olika sammanhang.

## Regler

- Varje facit har minst en rubrik med en formel, till exempel vilken term som försvinner, en substitution eller \(k_1\ne k_2\).
- Svaren är ordnade talpar (`svarsstruktur` ordnad) med etiketter som säger vad varje tal är, till exempel ”vuxen (kr)” och ”barn (kr)”.
- Rätt flervalsalternativ står aldrig först, eftersom det blir A på papper.
- **Miniräknare:** bara böckerna (1.1580, \(89\cdot15\)) och nötblandningen (1.1590) har räknare.
- Stora tal och procent har hårt mellanslag (”1 755 kr”, ”50 % saft”) så att de inte bryts över radslut.
- Byggskriptet löser varje system exakt med bråk och stoppar om svaret inte stämmer.
- Inga FORBJUDET-ord och ingen `kgInstruktion`. Inga svar och inga frågetexter upprepar ett annat kort i området.

## Granskning

Alla kort är renderade och lästa, med fråga, ledtråd, flervalskommentarer och facit. Validatorn har inga anmärkningar.

Ändringar under granskningen:

- 1.1561 liknade 1.29 för mycket och frågar nu om additionsmetoden.
- 1.1591 fick en rubrik med formel.
- Det rätta flervalet flyttades från första plats i 1.1570 och 1.1578.

## Filer

- **Byggskript:** `tools/bygg-ma2-linjara-ekvationssystem-2026-12-10.py`.
- **Test:** `tools/ma2-linjara-ekvationssystem-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test sätter in varje talpar i sitt system och kontrollerar parametrar och flerval.
  - Kunskapsgymmets test rättar varje del av talparen. Talen får inte byta plats, och fel tecken godtas inte.
