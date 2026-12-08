# Ma2 enkla andragradsekvationer: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 6 i den löpande Ma2-påfyllnaden (se `agent/MA2_NOLLPRODUKT_2026-12-08.md`). Området
`enkla_andragradsekvationer` hade 38 kort, och \(x^2=49\) fanns i fyra nästan likadana versioner. Nu finns 32 nya kort,
2.1486–2.1517, med `tillagd` ”ma2 enkla andragrad 2026-12-08”, för kurs 2a, 2b och 2c. Efter omgången har området 70 kort.
Sex av de nya korten har en figur: en graf med \(y=x^2\), en kvadrat, en cirkel, en tavla med ram, en triangel och två
kvadrater.

- Byggskript: `tools/bygg-ma2-enkla-andragrad-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-enkla-andragrad-2026-12-08.test.js` i båda repona. Uppgiftslabbets test kontrollerar att varje
  lösning satisfierar sin ekvation. Kunskapsgymmets test visar att exakta rötter godtas som `sqrt(7)`, `√7`, `2√5` och
  `5+sqrt(2)`, och att korrekt avrundade närmevärden också godtas.
- Ma2-undantaget i FACITMALL avsnitt 4 gäller: kvadratrotsmetoden används, utan grafisk huvudlösning.
- Exakta rötter: `rättSvar` är decimaltal, och `kgInstruktion` säger att eleven kan svara exakt (till exempel sqrt(7)) eller med närmevärde. Ordet ”tecken” står inte i `kgInstruktion` (sprak-2026-11-17).
  Uppgiftstexten har ingen svarsinstruktion.

| Nivå | Ekvationer av typen x² = a (16) | Ekvationer av typen (x + a)² = b (16) |
|---|---|---|
| 1 | \(x^2=64\), \(x^2-25=0\), \(3x^2=12\), vilken ekvation saknar lösning (flerval), \(x^2+7=43\), \(x^2=9\) med graf, kvadrat med arean 49 cm², \(x^2=0{,}25\) | \((x-1)^2=36\), \((x+2)^2=1\), \((x-4)^2=0\), Kims fel: bara den positiva roten (flerval) |
| 2 | \(2x^2-242=0\), \(\frac{x^2}{2}=50\), \(4x^2=9\), \(x^2=7\) (exakt), cirkel med arean \(144\pi\), fall \(s=5t^2\) | \((x+3)^2=25\), \(2(x-1)^2=18\), \((2x-1)^2=9\), \((x-5)^2=2\) (exakt) |
| 3 | Pythagoras med kateterna \(x\) och \(2x\), värdeminskning på två år | \(4(x+5)^2-1=99\), tavla med ram, \(a\) när en lösning är 2 och den andra negativ |
| 4 | | \((x^2-10)^2=36\), \((3x-1)^2=(x+5)^2\), två kvadrater där den stora har 4 gånger så stor area |
| 5 | | \(k\) när \((x-k)^2=k+6\) har lösningen 0, \((x-3)^2=c\) när rötterna till \(x^2=c\) ligger 10 isär |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel eller ett samband och en svarsrad.

## Äldre kort i området

- **2.128** slutade med ”Endast svar krävs.”, en provinstruktion som inte passar i ett träningskort. Den är borttagen.
- **8 ledtrådar** är omskrivna, se `tools/sprak/led/ma2_enkla_andragrad_2026-12-08.py`. 2.483 började med ”Svara exakt”,
  som är en svarsinstruktion och inte en ledtråd. 2.562, 2.563, 2.608 och 6.01 hade korta allmänna ledtrådar, och 2.1131
  skrev π utan LaTeX.

Svaren i de äldre korten är oförändrade. Flera äldre kort har samma lösningsmängd (\(\pm7\) i 2.128, 2.562 och 6.01).
De står kvar, eftersom inga uppgifter tas bort utan uttryckligt godkännande.

## Kontroll

- Alla lösningar kontrolleras i skriptet och i testet. Hjälpmodulen stoppade en krock: \(\pm4\) fanns redan i 2.49.
  Därför har grafkortet nu \(y=9\), och talen i två andra kort ändrades så att inga lösningsmängder upprepas.
- Regelkontrollen gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort.
  Efter renderingen flyttades etiketten ”y = 9” bort från parabeln i 2.1491.
- De Ma2-tester som faller gjorde det redan före omgångarna.
