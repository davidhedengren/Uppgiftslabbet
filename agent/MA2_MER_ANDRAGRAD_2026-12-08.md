# Ma2 mer om andragradsekvationer: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 7 i den löpande Ma2-påfyllnaden (se `agent/MA2_ENKLA_ANDRAGRAD_2026-12-08.md`). Området
`mer_om_andragradsekvationer` hade 39 kort. Nu finns 32 nya kort, 2.1518–2.1549, med `tillagd` ”ma2 mer andragrad
2026-12-08”, för kurs 2a, 2b och 2c. Efter omgången har området 71 kort (nivå 1–5: 21/21/19/4/5 räknat på uppgift och
delkort). Fem av de nya korten har en figur: två grafer med rutnät, en fontän och en parabel med linjen \(y=k\) utan skala,
och en hage mot en vägg. Ett kort har en värdetabell.

- Byggskript: `tools/bygg-ma2-mer-andragrad-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Test: `tools/ma2-mer-andragrad-2026-12-08.test.js` i båda repona. Uppgiftslabbets test kontrollerar att varje
  lösning satisfierar sin ekvation. Kunskapsgymmets test visar att olikheterna rättas rätt: `k<4`, `k < 4` och `4>k`
  godtas, medan `k>4`, `k<=4` och `-6<=k<=6` underkänns. Testet laddar därför också `intervallAv`, `sammaIntervall`,
  `olikhetsDelar`, `talLika`, `textNyckel` och `SPEGLA` ur appen.
- Olikhetssvar (2.1540 och 2.1546) har `svarstyp` uttryck och `svarFormat` intervall, som 2.201. Instruktionen ”Skriv
  svaret som en olikhet” står bara i `kgInstruktion`.
- pq-formeln används genomgående, även i parametrarna (rotuttrycket \(\left(\frac p2\right)^2-q\)).

| Nivå | Parametrar och villkor på rötterna (10) | Sammansatta andragradsekvationer (9) | Antal lösningar och tillämpningar med grafer (13) |
|---|---|---|---|
| 1 | \(k\) när 3 är en lösning, \(q\) när 2 är en lösning, ekvation med rötterna \(-2\) och 5 (flerval) | \(x^4=16\), \((x^2-1)(x+5)=0\), \(x^2(x+7)=0\) | antal lösningar till \(x^2+6x+9=0\) (flerval), lösning med tabell, \(k\) så att \(f(x)=k\) har en lösning (graf), talet vars kvadrat minus talet är 12, negativt rotuttryck (flerval), \(f(x)=5\) med graf |
| 2 | \(c\) för en lösning, \(a\) när \(-2\) är en lösning, den andra lösningen när 3 är en | \(x-4=\frac{12}x\), \(x^4-10x^2+9=0\), \((2x-1)^2-4(2x-1)-5=0\), \(x^3-4x^2-5x=0\) | rum med omkrets och area, fontän, skärning mellan \(y=x^2\) och \(y=x+6\) |
| 3 | \(k\lt4\) för två lösningar (olikhet), \(k\) i både \(p\) och \(q\) | \(x-5\sqrt x+6=0\) | linje som nuddar \(y=x^2\), hage mot en vägg |
| 4 | \(-6\lt k\lt6\) för inga lösningar (olikhet) | \((x^2-2x)^2-11(x^2-2x)+24=0\) | linje \(y=kx-9\) som nuddar \(y=x^2+7\) |
| 5 | \(q\) när ena roten är dubbelt så stor som den andra | | \(k\) när skärningspunkterna med \(y=k\) ligger 6 isär |

Inget kort kräver miniräknare. Varje facit har en rubrik med en formel eller ett samband och en svarsrad. Figurerna utan
skala (fontänen och 2.1549) har inga siffror på axlarna, så att svaret inte kan läsas av.

## Äldre kort i området

- **13 ledtrådar** är omskrivna, se `tools/sprak/led/ma2_mer_andragrad_2026-12-08.py`. 2.787 skrev ”vågrät linje”.
  Nio ledtrådar skrev \(x\), \(t\), \(h(t)\) och \(x=0\) utan LaTeX, och 2.30, 6.14 och 2.1036 var korta och allmänna.
- Uppgiftstexterna behövde inga ändringar. Äldre facit med ”alltså” (2.30, 2.131, 2.153, 2.620, 2.630) och ”den vågräta
  linjen” (2.787) står kvar, eftersom språkomskrivningen gäller texter och ledtrådar.
- 2.630 har två delkort utan egen ledtråd. Ledtrådsverktyget byter bara befintliga ledtrådar, så de lämnas orörda.

## Kontroll

- Alla lösningar kontrolleras i skriptet och i testet. Hjälpmodulen hittade inga svar som redan fanns i området.
  Två planerade kort hade samma ekvation, \(x^2-3x-10=0\) och \(x^2-x-12=0\). Talen ändrades innan korten byggdes.
- Regelkontrollen gav inga fynd. Den kontrollerar nu också att `kgInstruktion` inte innehåller ”tecken” och är kortare
  än 320 tecken, eftersom omgång 6 först hade ”rottecken” där (rättat före push, sprak-2026-11-17).
- Fråga, ledtråd och facit är renderade och lästa för alla 32 kort. Efter renderingen flyttades etiketten ”y = 5” i
  2.1529 in mellan parabelns grenar, och gränsfallet i 2.1546 skrivs nu ”exakt en lösning”.
- De Ma2-tester som faller gjorde det redan före omgångarna.
