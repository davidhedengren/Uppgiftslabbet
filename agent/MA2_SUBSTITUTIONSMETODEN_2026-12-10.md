# Ma2 substitutionsmetoden: påfyllnad 2026-12-10 (omgång 34)

Påfyllnaden av de tunnaste områdena i Ma2 fortsätter (användarens ”fortsätt”). `substitutionsmetoden` (Ma2 kapitel 1,
`kurs` 2a, 2b och 2c) hade 52 kort. Omgången lägger till 32 nya kort, 1.1593–1.1624, med `tillagd`
”ma2 substitutionsmetoden 2026-12-10”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2. Nu har området 84 kort.
Korten är jämnt fördelade:

| Delmoment | Antal kort |
|---|---|
| Lösa med substitutionsmetoden | 16 |
| Substitution med parametrar och resonemang | 16 |

## Innehåll

- **Mängdträning i att ersätta:**
  - \(y=\ldots\) och \(x=\ldots\);
  - två uttryck för \(y\) som sätts lika;
  - ett givet \(x\);
  - minustecken framför parentes;
  - bråk, decimaler och negativa lösningar;
  - \(x=2(y-1)\);
  - att lösa ut \(x\) först.
- **Förstå metoden:**
  - vilken ekvation Omar får efter substitutionen;
  - att lösa ut \(x\) ur \(x-4y=3\);
  - Theos teckenfel \(-2\cdot(-4)\);
  - vad \(0=0\) betyder.
- **Parametrar:**
  - \(k\) eller \(a\) ur en lösning där \(x=2\);
  - \(a\) och \(y\) ur en given lösning;
  - \(a\) så att systemet saknar lösning.
- **Sammanhang:** frukt, rep, tågbiljetter, rektangel och åldrar.
- **Andragradskurvor:**
  - skärningspunkter mellan \(y=x^2\) och en linje;
  - en linje som tangerar \(y=x^2+1\) (dubbelrot);
  - \(x-y=1\) och \(x^2+y^2=25\);
  - \(a\) så att linjen och parabeln har exakt en gemensam punkt med \(x>0\).
  - Ekvationerna löses med pq-formeln.

Omgången har inga figurer.

## Regler

- Varje facit har minst en rubrik med en formel.
- Svaren är ordnade talpar med etiketter, eller mängder av \(x\)-värden.
- Rätt flerval står aldrig först.
- Inga kort har miniräknare.
- Byggskriptet kontrollerar varje talpar i båda ekvationerna.
- Området har många äldre svar lagrade som text (”7”, ”3”). Därför kontrollerar både byggsteget och testet att inget nytt svar
  upprepar ett gammalt, även när det gamla är text.
- Inga FORBJUDET-ord och ingen `kgInstruktion`. Validatorn har inga anmärkningar.

## Granskning

Alla 32 kort är renderade och lästa, med fråga, ledtråd, flervalskommentarer och facit. Inget kort behövde ändras efter
renderingen.

## Filer

- **Byggskript:** `tools/bygg-ma2-substitutionsmetoden-2026-12-10.py`.
- **Test:** `tools/ma2-substitutionsmetoden-2026-12-10.test.js` i båda repona.
  - Uppgiftslabbets test sätter in varje svar i sitt system och kontrollerar dubbletter även mot svar som är lagrade som text.
  - Kunskapsgymmets test rättar talpar del för del, talsvar, mängder och flerval med appens funktioner.
