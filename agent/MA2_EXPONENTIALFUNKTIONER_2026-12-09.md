# Ma2 exponentialfunktioner: påfyllnad och språkgranskning 2026-12-09

Detta är omgång 8 i den löpande Ma2-påfyllnaden (se `agent/MA2_MER_ANDRAGRAD_2026-12-08.md`). Området
`exponentialfunktioner` hade 40 kort. Nu finns 32 nya kort, 2.1550–2.1581, med `tillagd` ”ma2 exponentialfunktioner
2026-12-09”, för kurs 2a, 2b och 2c. Efter omgången har området 72 kort (nivå 1–5: 23/18/19/4/4 räknat på uppgift och
delkort). Ett kort har en graf, och två har en värdetabell.

- Byggskript: `tools/bygg-ma2-exponentialfunktioner-2026-12-09.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-exponentialfunktioner-2026-12-09.test.js` i båda repona. Uppgiftslabbets test räknar om varje svar ur
  modellen och kontrollerar räknarflaggorna. Kunskapsgymmets test visar att modellerna godtas som formelsvar
  (`400*1,05^t`, `f(x)=8*1,25^x`), att tal godtas med och utan enhet och korrekt avrundade, och att \(C\) och \(a\) måste
  stå i rätt fält.
- Inga logaritmer: de har egna områden. Frågor om tid (”efter hur många hela år”) löses genom att pröva heltal.
- Miniräknare (`miniräknare: true`) i de nio kort där potenser med decimaler eller rötter behövs: 2.1562, 2.1570 och
  2.1573–2.1579. Övriga kort går att räkna i huvudet.
- 2.1562 (13 916 kr) och 2.1570 (54 855 invånare) har toleransen 0,5. Kunskapsgymmets avrundningsregel underkänner annars
  ett avrundat tal med mellanslag, som ”13 916”. Felet i appen är föreslaget som en egen uppgift.

| Nivå | Förändringsfaktor och procent (11) | Bestämma exponentialmodell (9) | Beräkna och tolka exponentialfunktioner (12) |
|---|---|---|---|
| 1 | faktor vid 12 % ökning och 30 % minskning, faktorn 1,35 (flerval), procent ur 0,93, faktor ur 200 → 230 | faktor ur tabell, modell för hjortar, faktor ur graf | \(f(4)\), surfplattans värde efter två år, avtagande exponentialfunktion (flerval), bakterier som fördubblas |
| 2 | hyra +10 % två år, aktie +25 % och −20 % (flerval), pris före 20 % rea | \(f(x)\) ur \(f(0)\) och \(f(1)\), fiskar ur tabell, \(a\) ur \(f(0)\) och \(f(2)\) | sparkonto, läkemedel som halveras, lastbilens värdeminskning första året, stad med 2 % ökning |
| 3 | procent per månad när ökningen är 30 % per år | \(C\) och \(a\) ur \(f(1)\) och \(f(3)\) | år tills 10 000 kr blir 16 000 kr, halveringstid 8 år, när Sara har mer än Amir |
| 4 | fördubbling på 5 år, total förändring med höjningar och rea | medlemmar 2019 ur 2018 och 2021 | |
| 5 | | \(C\) och \(a\) ur två summor | läkemedel varje morgon |

Varje facit har en rubrik med en formel och en svarsrad. Kort med tid eller pengar tolkar svaret i sammanhanget.

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_exponentialfunktioner_2026-12-09.py`): 2.539 och 2.556 skrev ”Funktionen
  \(f\) ges av”, nu ”Funktionen är”. 2.618 hade ”Dessutom gäller att”, nu ”Det gäller också att”.
- **17 ledtrådar i 16 kort** (`tools/sprak/led/ma2_exponentialfunktioner_2026-12-09.py`). 2.108 skrev ”Om
  Förändringsfaktorn” med versal och gav hela ekvationen. Flera ledtrådar skrev \(t=0\), \(x=3\), \(f(5)\), \(a\), \(C\)
  och \(n\) utan LaTeX. 2.278 och 2.605 sa svaret direkt.
- Delkort utan egen ledtråd (2.11 a, 2.36, 2.66, 2.76, 2.549) lämnas orörda, eftersom ledtrådsverktyget bara byter
  befintliga ledtrådar.

## Kontroll

- Hjälpmodulen stoppade två krockar: procent ur faktorn 0,97 gav 3, som 2.1116, och jackans pris gav 400, som
  bakterierna i 2.1561. Talen ändrades till 0,93 (7 %) och 20 % rea till 360 kr (450 kr).
- Regelkontrollen gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Efter renderingen fick 2.1569 och 2.1572 rubriker
  som säger vad steget gör, i stället för bara en formel som \(a\gt0\).
- De Ma2-tester som faller gjorde det redan före omgångarna.
