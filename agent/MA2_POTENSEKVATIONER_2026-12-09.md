# Ma2 potensekvationer: påfyllnad 2026-12-09 (omgång 18)

Det här är omgång 18 i den löpande Ma2-påfyllnaden. Föregående omgång finns i `agent/MA2_KONJUGATREGELN_2026-12-09.md`.

Området `potensekvationer` (Ma2a/2b/2c, kapitel 2) hade 45 kort, varav bara två på nivå 4. Omgången lägger till 32 nya kort,
2.1806–2.1837, med `tillagd` ”ma2 potensekvationer 2026-12-09”. Nu har området 77 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-potensekvationer-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`.
  - Ekvationer med flera lösningar har svarsstrukturen mängd.
  - 2.1832 (bestäm \(a\) och \(k\)) har svarsstrukturen ordnad.
- **Test:** `tools/ma2-potensekvationer-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test:
    - sätter in varje svar i sin ekvation och kontrollerar att antalet lösningar stämmer;
    - kontrollerar metadata, nivåer och vilka kort som har räknare;
    - kontrollerar facitregler och flerval;
    - kontrollerar att inga svar upprepas i området.
  - Kunskapsgymmets test kontrollerar med appens egna rättningsfunktioner att talsvar med och utan enhet, decimalsvar, alla
    lösningar, ordnade svar och flervalet rättas rätt.
- **Hjälpmodulen:** `--skriv` lägger till korten på nytt i stället för att ersätta dem. Vid en ombyggnad återställs först
  `uppgifterma2.js` med `git checkout`.

## Korten

| Nivå | Isolera potensen och ta roten (23) | Skiftade potensekvationer och två rötter (9) |
|---|---|---|
| 1 (12) | \(x^2=121\), \(x^3=1\,000\), \(x^3=0{,}001\), \(2x^3=-128\), \(x^4=625\), kvadratisk matta, antal lösningar till \(x^3=-5\) (flerval), \(x^{1/2}=11\), kubformad låda, \(x^2=0{,}49\) | \((x-5)^3=27\), \((x+1)^2=36\) |
| 2 (10) | \(5x^2=180\), \(x^3=50\), \(2x^5=400\), \(x^{2/3}=25\), sparkonto (förändringsfaktor), klot med volymen \(288\pi\), \(x^3+10=-115\), vattentank på 3 liter | \(2(x-3)^2=50\), \((2x-1)^2=81\) |
| 3 (5) | \(x^5=9x^3\) (bryt ut i stället för att dela), klotformad behållare, maskin som minskar i värde (procent per år) | \(\left(x^2-13\right)^2=144\) (fyra lösningar), bestäm \(a\) och \(k\) i \((x-a)^2=k\) |
| 4 (3) | kub vars volym ökar med 50 %, klot med samma volym som en kub | \(2(x-1)^4-30=132\) |
| 5 (2) | – | \(x^6-9x^3+8=0\) (byte \(t=x^3\) och pq-formeln), \(\left(x^2-2x\right)^2=9\) (ett fall utan reella lösningar) |

Miniräknare är tillåten på de åtta kort där roten inte går jämnt upp. Inga kort har `kgInstruktion`.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- **2.1828:** Validatorn hittade samma uppgiftstext som i 2.1513 (enkla andragradsekvationer), \((x^2-10)^2=36\). Ekvationen byttes
  mot \(\left(x^2-13\right)^2=144\).
- **2.1813:** ”alltså” togs bort ur en flervalskommentar.
- **2.1827:** ”alltså” togs bort ur ledtråden.

Validatorn har inga anmärkningar. Följande tester går igenom:

- `lektionsomraden`
- `ma2-omgang-4`, `ma2-omgang-6` och `ma2-omgang-9`
- `ma2-pq-metod`
