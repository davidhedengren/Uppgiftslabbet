# Ma2 multiplicera parenteser: påfyllnad 2026-12-09 (omgång 19)

Det här är omgång 19 i den löpande Ma2-påfyllnaden. Föregående omgång finns i `agent/MA2_POTENSEKVATIONER_2026-12-09.md`.

Området `multiplicera_parenteser` (Ma2a/2b/2c, kapitel 1) hade 46 kort. Omgången lägger till 32 nya kort, 1.1305–1.1336, med
`tillagd` ”ma2 multiplicera parenteser 2026-12-09”. Nu har området 78 kort.

## Filer

- **Byggskript:** `tools/bygg-ma2-multiplicera-parenteser-2026-12-09.py`, som använder `tools/ma2_omgang_hjalp.py`.
  - Utvecklade uttryck har formatet `förenklat_polynom`, som i områdets äldre kort.
  - Kort där flera konstanter ska bestämmas har svarsstrukturen ordnad.
- **Test:** `tools/ma2-multiplicera-parenteser-2026-12-09.test.js` finns i båda repona.
  - Uppgiftslabbets test:
    - jämför varje uttryckssvar numeriskt med uppgiftens produkt;
    - räknar om talsvaren och konstanterna;
    - kontrollerar metadata, nivåer, facitregler och flerval;
    - kontrollerar att figurernas texter ligger inom bilden;
    - kontrollerar att inga svar upprepas i området.
  - Kunskapsgymmets test kontrollerar med appens egna rättningsfunktioner att följande rättas rätt:
    - utvecklade uttryck, där vanliga fel underkänns;
    - talsvar, bråksvar som 4/3 och −1/8, och svar med enhet;
    - ordnade svar och flervalet.

## Korten

| Nivå | Utveckla produkter av parenteser (17) | Förenkla och bestämma konstanter (15) |
|---|---|---|
| 1 (12) | \((x+6)(x+1)\), \((y-5)(y+8)\), \((3x+2)(x+4)\), \((a+1)(a-9)\), areamodell (figur), vilken utveckling som är rätt (flerval), \((2-x)(4+x)\), \((5a+2)(a-1)\), trädgård \((x+7)(x-2)\) | \((x+5)(x+2)-x^2\), talet framför \(x^2\), \(2(x+3)+(x+1)(x+2)\) |
| 2 (10) | \((2x+3)(3x-4)\), \(-2(x-4)(x+1)\), \(x(x+2)(x-5)\), \(\left(x^2+1\right)(x-3)\), gräsmatta som ändras, \((a+2b)(3a-b)\) | skillnad av produkter (svar \(x\)), ekvation där \(x^2\) tar ut varandra, bestäm \(b\), \((3x-1)(x+2)-3\left(x^2+1\right)\) |
| 3 (5) | tre parenteser \((x+1)(x+2)(x-3)\) | \(x\)-koefficient lika med konstantterm, ekvation med produkter i båda leden, kvadrat mot rektangel (alltid 1 cm²), bestäm \(a\) och \(b\) |
| 4 (3) | öppen låda av ett papper (figur) | \((x+a)\left(x^2-2x+b\right)\), ekvation med skillnad av produkter |
| 5 (2) | – | fyra heltal i följd, bestäm \(a\), \(b\) och \(c\) i en produkt av tredje graden |

Inga kort har miniräknare eller `kgInstruktion`.

## Granskning

Alla 32 kort har renderats och lästs igenom: fråga, figurer, ledtråd, flervalskommentarer och facit. Ändringar efter genomläsningen:

- **Lika texter:** Validatorn hittade samma eller nästan samma uppgiftstext som i 1.1014, 1.03 och 1.41. Därför fick tre kort nya
  formuleringar:
  - 1.1331: ”Multiplicera ihop de tre parenteserna …”
  - 1.1314: ”Multiplicera \((5a+2)\) med \((a-1)\) …”
  - 1.1307: ”Ta bort parenteserna …”
- **Lådfiguren i 1.1333:** Etiketterna \(x\) stod inne på papperet. Nu står de utanför hörnkvadratens kanter.
- **1.1313:** Samma produkt stod två gånger i rubriken.

Validatorn har inga anmärkningar. Följande tester går igenom:

- `lektionsomraden`
- `ma2-omgang-4`, `ma2-omgang-6` och `ma2-omgang-9`
- `ma2-pq-metod`
