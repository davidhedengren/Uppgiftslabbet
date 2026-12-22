# Ledtrådar och svarsform (kvalitetslyftet fas 5, 2026-12-22)

## Omgång 1: ledtrådar som bara var en formel

453 ledtrådar visade bara formeln, till exempel \(F_R=ma\), och gav då bort hela metoden. De är nu en eller två frågor som
utgår från just den uppgiften.

| Bank | Ledtrådar |
|---|---|
| Fy1 | 393 |
| Fy2 | 37 |
| Ma1 | 9 |
| Matematik fortsättning | 3 |
| Ma3c | 1 |
| Ma4 | 10 |

Texten står i `tools/ledtradar-<bank>-2026-12-22.txt` och skrivs in av `tools/ledtradar-2026-12-22.py`.
`tools/ledtradar-2026-12-22.test.js` ser till att ingen ledtråd åter blir bara en formel. Ma2-banken ingår inte, eftersom en
annan session arbetar med den.

## Omgång 2: svarsformen står i instruktionen

67 frågor hade texter som ”Svara i centimeter”, ”Svara med ett bråk” och ”Ange svaret med en decimal”. Enheten syns redan från
`svarEnhet`, och övriga krav ligger nu i `kgInstruktion`. Avrundningskrav i fysikfrågor är borttagna.

- 1.35, 2.699, 1.696, 1.708, 1.725 och 1.728 i Matematik fortsättning, 2.25 i Ma3c och 1.487, 2.282 och 2.109 i Ma4 har fått
  instruktionen på delkorten, där den saknades.
- Fy1 2.11 godtar svar med avrundade mellanled, eftersom modellens diameter bara är given som 22 cm.
- Fy2 3.602 och 4.547 hade toleransen 0.
- Ma1 0.66, 0.309, 7.105, 5.142 och 7.509 är kvar, eftersom formuleringen är själva uppgiften där.

`tools/svarsform-i-instruktion-2026-12-22.py` gör ändringarna och `.test.js` hittar nya sådana texter.
