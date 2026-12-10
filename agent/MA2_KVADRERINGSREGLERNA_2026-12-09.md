# Ma2 kvadreringsreglerna: påfyllnad 2026-12-09 (omgång 22)

Omgång 22 i den löpande Ma2-påfyllnaden; föregående omgång finns i `agent/MA2_LOSNINGSFORMEL_2026-12-09.md`. Användaren bad om
området (”kör kvadreringsreglerna”) och bad om att speciella_ekvationssystem skulle hoppas över.

Området `kvadreringsreglerna` (Ma2a/2b/2c, kapitel 1) hade 49 kort, bara två på nivå 4. Omgången lägger till 32 nya kort,
1.1337–1.1368, med `tillagd` ”ma2 kvadreringsreglerna 2026-12-09”: nivå 1: 12, nivå 2: 10, nivå 3: 5, nivå 4: 3, nivå 5: 2.
Nu har området 81 kort.

## Innehåll

- Utveckla med första och andra kvadreringsregeln, även med koefficient, två variabler, bråk, \(x^2\) och rötter.
- Huvudräkning med kvadreringsreglerna: \(21^2\), \(99^2\), \(48^2\), konstanttermen i \((x-7)^2\).
- Flerval om den glömda mellantermen, mattans area, arean som ökar, tomterna och ramen runt tavlan (figur).
- Ekvationer där \(x^2\) tar ut varandra, bestämma \(a\) och \(b\) (även kvadratkomplettering), \(x^2+y^2\) och produkt ur
  summa och differens, två heltal i följd med kvadratsumman 365 (pq-formeln) och \(\left(x-\frac1x\right)^2\).

## Regler som har följts

- Varje facit har kvadreringsregeln utskriven i en rubrik. Inga FORBJUDET-ord, ingen `kgInstruktion`, inga upprepade svar
  i området, och validatorn har inga anmärkningar på de nya korten.
- Inget kort kräver miniräknare. Ekvationen i nivå 5 löses med pq-formeln.
- Alla kort är renderade och lästa (fråga, ledtråd och facit). Ramfigurens mått flyttades under ramen så att ingen text
  överlappar figuren; `granska-svg.js` ger bara bakgrundsrektangelns kantnotis för figurerna i omgångarna 17–22.

## Filer

- **Byggskript:** `tools/bygg-ma2-kvadreringsreglerna-2026-12-09.py` (med `tools/ma2_omgang_hjalp.py`), som räknar om svaren.
- **Test:** `tools/ma2-kvadreringsreglerna-2026-12-09.test.js` i båda repona. Uppgiftslabbets test jämför uttryckssvaren
  numeriskt med de ursprungliga uttrycken, kontrollerar regler, ramfigurens textplacering och unika svar. Kunskapsgymmets test
  kontrollerar med appens rättningsfunktioner polynom, exakta rötter, talsvar med enhet, ordnade svar och flervalet.
