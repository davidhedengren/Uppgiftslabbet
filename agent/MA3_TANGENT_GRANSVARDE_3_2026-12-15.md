# Ma3c: tangent och sekant samt gränsvärde, tredje påfyllnaden (2026-12-15)

Användaren skrev 2026-12-15: ”ska vi kanske lägga till lite fler uppgifter i ma3 på gränsvärde, sekanter och tangenter”.
Två omgångar med 32 handskrivna kort var lades till enligt samma upplägg som omgång 44–45 (2026-12-10).

| Omgång | Område | Id | Nivå 1/2/3/4/5 | Kort före → efter |
|---|---|---|---|---|
| 52 | `tangent_sekant` | 1.1629–1.1660 | 12/10/5/3/2 | 106 → 138 |
| 53 | `gransvarde` | 1.1661–1.1692 | 12/10/5/3/2 | 126 → 158 |

Kurs `['1b','1c']`, kap 1, nivå 3 = C 0/1/0, nivå 4 = C 0/2/0, nivå 5 = A 0/1/2. Byggskript:
`tools/bygg-ma3-tangent-sekant-3-2026-12-15.py` och `tools/bygg-ma3-gransvarde-3-2026-12-15.py` (`--skriv`; vid
ombyggnad först `git checkout uppgiftermato1.js`).

## Innehåll

**Tangent och sekant:** Ingen deriveringsregel används, eftersom lektionen kommer före derivatan. Tangentens lutning tas fram som ett gränsvärde av sekantens lutning.
- **Grafer (sju figurer):** sekant genom rutkryss, tangent med negativ lutning, luftballong, mobilbatteri, tangent till en bakterieodling, tangentens ekvation ur en graf, samt flerval som jämför \(k_A\), \(k_{AB}\) och \(k_B\).
- **Tabeller:** biljettförsäljning, och en sprinter där en symmetrisk sekant används.
- **Begrepp:** vad sekantens lutning betyder i en graf över sträcka och tid, och vad en given sekantlutning säger säkert.
- **Övrigt:** f(4) ur tangentens ekvation, sekanter till 12/x, 20 − x² och 2^x, förenklade sekantuttryck (h + 1), tangentens ekvation ur punkt och lutning, triangelarean under en tangent, och bromssträcka som gränsvärde.
- **Nivå 4:** bollens fart på väg ned, med gränsvärde och pq-formeln; symmetrisk sekant till x³; medelförändring mot momentan förändring i ett vattenmagasin.
- **Nivå 5:** en sekant parallell med en tangent, och två tangenter genom en punkt under x².

**Gränsvärde:**
- **Grafer:** högergränsvärde i en graf med språng och en fylld punkt, och gränsvärdet av f·g ur två grafer.
- **Insättning:** polynom, 5^x och kvoter.
- **Tabell:** värden nära 2 som närmar sig 2,4.
- **Faktorisering:** andragradsuttryck, x³ + x² − 12x och x⁴ − 1, plus rot med konjugat och liknämnighet med 1/x².
- **När x växer:** rationella uttryck, ugn, begagnat pris, koldioxid i ett klassrum (start och gräns), ränta som läggs till allt oftare (1 000 · e i en tabell) och fotosyntes (gräns och halva värdet).
- **Flerval:** olika ensidiga gränsvärden, och vad lim (2 + 3/x) betyder.
- **Parametrar:** k och a, a och b med två villkor, och a och b med (x² − 9) i nämnaren.
- **Nivå 4:** svalnande te med okända a och b.
- **Nivå 5:** √(x² + ax + 3) − bx → 2,5, och upprepade doser utan given formel (jämvikt 120 mg).

## Kontroller

- **Svaren:** byggskripten räknar om varje svar numeriskt (assert). `Omgang.main` stoppar svar som upprepar ett annat kort i området, och fångade 7,5 två gånger, som sedan ändrades.
- **Rendering:** alla 64 kort renderades och lästes, med fråga, ledtråd, facit och flervalskommentarer.
- **Rättat efter läsningen:**
  - 6 och x krockade vid x-axelns slut (1.1632 och 1.1661), och rutsteget i facit för 1.1661 var felformulerat.
  - Axeltalet 4 saknades där tangenten skär y-axeln (1.1642).
  - Frågan i 1.1638 sa procent i stället för procentenheter.
  - Allmänna rubriker (”Förenkla”, ”Första villkoret”, ”Faktorisera nämnaren”) blev specifika, och svarsraden i 1.1656 visar 5,42.
- **Figurer:** `granska-svg` gav bara fynd som är kurvornas omslutande rutor. De visuella kontrollerna visar inga krockar.
- **Validatorn:** samma antal fynd som före ändringen (ERROR 1322, WARNING 133, INFO 1447), och inget fynd gäller de nya id:na.
- **Tester:**
  - `tools/ma3-tangent-gransvarde-3-2026-12-15.test.js` går igenom (8/8). Det kontrollerar metadata, nivåer, förbjudna ord, allmänna rubriker, formelrubriker, flerval, namngivna svarsrutor, dubbletter och svaren.
  - Kunskapsgymmets `tools/ma3-tangent-gransvarde-3-2026-12-15.test.js` provar appens rättning med rätta och felaktiga svar.
  - Alla 146 Ma3-tester har samma resultat före och efter ändringen.
- **kgInstruktion:** inget kort har någon. Ett utkast för 1.1638 om minustecken togs bort, eftersom `sprak-2026-11-17` stoppar ord om tecken (användarbeslut 2026-11-17).
- **`sprak-2026-11-17`:** testet har ett äldre fel som inte gäller de nya korten (”sammanlagd” i 1.1624 och 3.1278).
