# Ma2 kvadratkomplettering: påfyllnad och språkgranskning 2026-12-09

Detta är omgång 9 i den löpande Ma2-påfyllnaden (se `agent/MA2_EXPONENTIALFUNKTIONER_2026-12-09.md`). Området
`kvadratkomplettering` (bara Ma2c) hade 40 kort. Nu finns 32 nya kort, 2.1582–2.1613, med `tillagd` ”ma2
kvadratkomplettering 2026-12-09”. Efter omgången har området 72 kort (nivå 1–5: 22/23/17/3/5 räknat på uppgift och
delkort). Två av de nya korten har en figur: en areafigur för \(x^2+4x\) och en hage mot en vägg.

- Byggskript: `tools/bygg-ma2-kvadratkomplettering-2026-12-09.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-kvadratkomplettering-2026-12-09.test.js` i båda repona. Uppgiftslabbets test räknar om varje
  kvadratkompletterad form som en funktion och jämför med uttrycket. Kunskapsgymmets test kontrollerar förenklat polynom,
  olikheten \(k\gt9\), talsvar, punkter och exakta rötter. Formatet `kvadratkompletterat` rättas i appen med nerdamer, som
  laddas från CDN och inte finns lokalt. Där kontrollerar testet bara formatet och facits form.
- Svarsformat: `kvadratkompletterat` för fem kort (även \((x+2{,}5)^2-2{,}25\) och \(2(x+3)^2-11\)), `förenklat_polynom`
  när en form ska utvecklas (2.1593) och `intervall` för \(k\gt9\) (2.1610).
- Ma2-undantaget i FACITMALL gäller: kvadratkompletteringen är metoden, utan grafisk huvudlösning. Rubriken
  ”Kvadratkomplettering: \(x^2+bx=\left(x+\frac b2\right)^2-\left(\frac b2\right)^2\)” står i de flesta facit.

| Nivå | Skriva på kvadratkompletterad form (12) | Extrempunkt och ekvationer via kvadratkomplettering (20) |
|---|---|---|
| 1 | tal i rutan för \((x-7)^2\), \(x^2+8x+20\), \(x^2-2x+6\), areafigur, rätt omskrivning (flerval), tal för jämn kvadrat till \(x^2+16x\), utveckla \((x-6)^2+2\) | minimipunkt ur \((x+5)^2-3\), minsta värde, \((x-1)^2=25\), var minsta värdet antas, största värdet av \(10-(x+2)^2\) |
| 2 | \(x^2+5x+4\) med decimaler, \(a\) och \(b\) i \((x+b)^2-1\), \(b\) för en jämn kvadrat, \(x^2+18x+90\) | lös \(x^2+2x-8=0\), minimipunkt, minsta värde, exakta rötter \(3\pm\sqrt5\), \(b\) ur minimipunkten, ekvation utan lösning (flerval) |
| 3 | \(2x^2+12x+7\) | kastbana, \(k\) så att minimipunkten ligger på \(y=3\), hage mot en vägg, \(2x^2-8x-10=0\) |
| 4 | | största värde med \(-2x^2\), \(k\gt9\) för ingen lösning, minsta summan av två kvadrater |
| 5 | | minsta värdet av \(x^4-4x^2+10\), minsta avståndet i \(y\)-led mellan parabel och linje |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel och en svarsrad.

## Äldre kort i området

- **Uppgiftstexter** (`tools/sprak/omskr/ma2_kvadratkomplettering_2026-12-09.py`): sex kort skrev ”Funktionen \(f\) ges
  av”, i 2.88 och 2.195 även i delkort b. Nu står ”Funktionen är”. 2.190 slutade med ”Endast svar krävs.”, som är
  borttaget, och 2.1233 skriver ”med minimipunkten utsatt” i stället för ”där minimipunkten är markerad”.
- **18 ledtrådar i 17 kort** (`tools/sprak/led/ma2_kvadratkomplettering_2026-12-09.py`). Många skrev \(x\) och
  \((x+4)^2\) utan LaTeX. 2.1001, 2.584 och 2.1007 var mycket korta, och 2.190, 2.1005 och 2.1006 gav hela omskrivningen.
- Dubbletter som står kvar: 2.19 och 2.376 (\(x^2-6x+13\)) och 2.71 och 2.546 (\(x^2+4x+1\)) är samma uppgift. De tas
  inte bort utan uttryckligt godkännande.

## Kontroll

- Varje kvadratkompletterad form kontrolleras i skriptet genom att båda uttrycken räknas ut för sex \(x\)-värden. Varje
  lösning satisfierar sin ekvation. Hjälpmodulen hittade inga svar som redan fanns i området.
- Regelkontrollen gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Före bygget rensades fyra rader i skriptet, där
  text hade byggts med `.replace` i stället för att skrivas ut. Testet stoppar nu `.replace` i elevtext.
- De Ma2-tester som faller gjorde det redan före omgångarna.
