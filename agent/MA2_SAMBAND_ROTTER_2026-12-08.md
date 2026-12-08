# Ma2 samband mellan rötter och koefficienter: påfyllnad och språkgranskning 2026-12-08

Detta är omgång 2 i den löpande Ma2-påfyllnaden (se `agent/MA2_NOLLPRODUKT_2026-12-08.md`). Området hade 36 kort, de
flesta utan sammanhang och många med samma mall. Nu finns 32 nya kort, 2.1358–2.1389, med `tillagd` ”ma2 samband
rötter 2026-12-08”, för kurs 2b och 2c. Efter omgången har området 68 kort.

- Byggskript: `tools/bygg-ma2-samband-rotter-2026-12-08.py`, som bygger på `tools/ma2_omgang_hjalp.py`.
- Hjälpmodulen stoppar nu bygget om ett nytt kort har samma `rättSvar` som ett annat kort i området, eftersom
  `ma2-omgang-6` och liknande tester kräver det.
- Test: `tools/ma2-samband-rotter-2026-12-08.test.js` i båda repona. Kunskapsgymmets test rättar talsvar, ordnade svar
  \(p\) och \(q\) (även bråk), lösningsmängder och ekvationssvar. Testets ersättning för nerdamer jämför ekvationer som
  vänsterled minus högerled.

| Nivå | Rötternas summa och produkt (15) | Från rötter till ekvation (12) | Grafer (5) |
|---|---|---|---|
| 1 | summa, produkt, ekvation med summa 6 och produkt −7 (flerval), andra roten ur summan, andra roten ur produkten, jämför \(x_1+x_2\) och \(x_1x_2\) med koefficienterna (tabell) | \(p\) och \(q\) ur rötterna 4 och 7, ekvation ur −3 och −6, ekvation ur 5 och −5, ekvation ur 2 och −9 (flerval) | \(q\) ur nollställena, \(p\) ur nollställena |
| 2 | andra roten och \(p\) när \(q=-24\), medelvärdet av rötterna, tecken på \(p\) och \(q\) vid två positiva rötter (flerval), \(2x^2-8x+6=0\) (normalform först) | rötterna \(\frac12\) och 4, två tal med summa 10 och produkt 21, rötterna \(\pm\sqrt5\), rektangel med omkrets 18 och area 20 | dolt nollställe ur \(q\), \(p\) och \(q\) ur symmetrilinjen |
| 3 | en rot dubbelt så stor som den andra, \(x_1^2x_2+x_1x_2^2\), \((x_1+1)(x_2+1)\) | dubbelrot i \(x^2+ax+9=0\) | dolt nollställe ur symmetrilinjen |
| 4 | \(x_1^2+x_2^2=29\), två positiva rötter när \(q\lt0\)? (flerval) | ekvation med rötterna \(2x_1\) och \(2x_2\) | |
| 5 | | alla \(p\) som ger heltalsrötter till \(x^2+px+12=0\), ekvation med rötterna \(x_1^2\) och \(x_2^2\) | |

Inget kort kräver miniräknare. Varje facit har en rubrik med sambandet \(x_1+x_2=-p\), \(x_1x_2=q\) eller en annan
formel, och en svarsrad.

## Äldre kort i området

- **2.22:** ”Dessutom gäller” är ersatt av ”Det gäller också att”.
- **2.795 och 2.1035** är flerval men slutade med ”Motivera ditt svar.”. Meningen är borttagen.
- **20 ledtrådar** är omskrivna, se `tools/sprak/led/ma2_samband_rotter_2026-12-08.py`. Bland dem fanns mallar som
  ”Produkten är q.”, samma mening om rötterna a och b i 2.1024 och 2.1025, och 2.1031, vars ledtråd gav både summan och
  produkten (det vill säga svaret).

Svaren i de äldre korten är oförändrade.

## Kontroll

- Alla svar räknas om i skriptet med `assert` och i testet med pq-formeln.
- Regelkontroll och granska-uppgifter gav inga fynd.
- Fråga, ledtråd och facit är renderade och lästa för 2.1364, 2.1367, 2.1373, 2.1375, 2.1383, 2.1387 och 2.1388.
  Efter renderingen flyttades symmetrilinjens etikett till höger om linjen, och flervalet i 2.1387 fick \(p\) och
  \(q\) i LaTeX.
- De Ma2-tester som faller gjorde det redan före omgången.
