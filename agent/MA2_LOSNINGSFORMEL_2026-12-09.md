# Ma2 lösningsformeln: påfyllnad 2026-12-09 (omgång 21)

Omgång 21 i den löpande Ma2-påfyllnaden; föregående omgång finns i `agent/MA2_ROTEKVATIONER_2026-12-09.md`. Användaren bad om
området efter omgång 20 (”kör lösningsformeln nu”).

Området `losningsformel_andragrad` (Ma2a/2b/2c, kapitel 2) hade 47 kort. Omgången lägger till 32 nya kort, 2.1870–2.1901, med
`tillagd` ”ma2 losningsformel 2026-12-09”. Nu har området 79 kort.

## Regler som har följts

- Alla ekvationer löses med pq-formeln, aldrig med abc-formeln. Facit visar ingen grafisk huvudlösning, enligt undantaget för Ma2 i
  avsnitt 4 i FACITMALL.
- Nivå 1 har ingen koefficient framför \(x^2\) och har heltalsrötter. Kort med en koefficient ligger på nivå 2 eller högre.
- Kort med exakta rötter har `kgInstruktion` ”Svara exakt.”, som 2.1019 i samma område. Inga andra kort har `kgInstruktion`.
- Bara 2.1890 har miniräknare, eftersom där behövs \(\sqrt{4{,}25}\).

## Filer

- **Byggskript:** `tools/bygg-ma2-losningsformel-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`.
  - Varje rot kontrolleras i skriptet genom att den sätts in i ekvationen.
  - Ekvationer med flera lösningar har svarsstrukturen mängd. Exakta rötter har formatet `uttryck`.
- **Test:** `tools/ma2-losningsformel-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test:
    - sätter in varje svar i sin ekvation, också exakta rötter och lösningen uttryckt i \(a\);
    - kontrollerar för \(-20\le p\le20\) att svaret i 2.1900 är exakt rätt mängd;
    - kontrollerar reglerna för nivå 1 och pq-formeln, att facit inte har någon figur och att inga svar upprepas.
  - Kunskapsgymmets test:
    - kontrollerar med appens egna rättningsfunktioner heltal, bråk och decimaler, exakta rötter (även skrivna som
      \(\sqrt8\) eller \(-0{,}5-\frac{\sqrt{13}}{2}\)), ordnade svar, talsvar med enhet och flerval;
    - kontrollerar uttryckssvar med en numerisk ersättning för nerdamer, eftersom appen laddar nerdamer från en CDN.

## Korten

| Nivå | Innehåll |
|---|---|
| 1 (12) | \(x^2+3x-10=0\), \(x^2-9x+14=0\), \(x^2+10x+21=0\), \(x^2-2x-24=0\), \(p\) och \(q\) ur \(x^2=5x+6\), rätt insättning i formeln (flerval), \(x^2+x-30=0\), \(x^2-12x+35=0\), dubbelroten \(x^2+14x+49=0\), produkten av två tal, \(x^2+4x=32\), antal lösningar till \(x^2-6x+10=0\) (flerval) |
| 2 (10) | \(2x^2+2x-24=0\), \(3x^2-6x-45=0\), \(2x^2-x-3=0\), \(4x^2-8x+3=0\), exakta rötter \(3\pm\sqrt2\) och \(-1\pm\sqrt5\), \(x(x-3)=28\), \(x^2+9=10x\), \(x^2+5x+2=0\) (räknare), gräsmatta som görs större |
| 3 (5) | \((x+2)^2=2x+11\) med \(\sqrt8=2\sqrt2\), \(x^2+kx+9=0\) med exakt en lösning, \(p\) och \(q\) ur lösningarna 4 och −6, boll \(h(t)=20t-5t^2\), \((x+1)(x-5)=x-9\) |
| 4 (3) | summan av ett tal och dess kvadrat (exakt svar), hage mot en vägg (figur), \(x^2-2ax+a^2-9=0\) |
| 5 (2) | heltal \(p\) så att \(x^2+px+6=0\) har heltalsrötter, \(\left(x^2+x\right)^2-8\left(x^2+x\right)+12=0\) med \(u=x^2+x\) |

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, figur, ledtråd, flervalskommentarer och facit.

- **2.1900:** Kortet var först en kopia av 2.1772 i omgång 15, med rötter i förhållandet 1 : 3. Validatorn hittade dubbletten.
  Kortet byttes mot uppgiften om heltal \(p\) med heltalsrötter.
- **Appens avrundningsregel:** Appen godtar svar som är avrundade till färre decimaler (`rimligAvrundningRatt`). Därför använder
  testerna felexempel som inte kan uppstå genom avrundning.

Validatorn har inga anmärkningar. Följande tester går igenom:

- `lektionsomraden`
- `ma2-omgang-4`, `ma2-omgang-6` och `ma2-omgang-9`
- `ma2-pq-metod`
