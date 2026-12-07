# Ma2c: tolv nya A-uppgifter (2026-12-07)

Användaren: ”lägg till fler A-uppgifter i Ma2c … följ tidigare instruktioner på hur vi bygger uppgifter med språk,
format osv”. Användaren föreslog också att ta uppgifter från frisläppta nationella prov och märka dem ”NP Vt22”.
NP-uppgifterna är upphovsrättsskyddade, så de kopieras inte. Uppgifterna nedan är egna, med egna tal och sammanhang,
men byggda efter samma uppgiftstyper som NP och lärarens A-uppgifter (”Bestäm vart hörnet C kan finnas …”).

Byggskript: `tools/bygg-a-uppgifter-ma2c-2026-12-07.py` (använder `tools/a_uppgifter_hjalp.py`).
Regressionstest: `tools/a-uppgifter-ma2c-2026-12-07.test.js` (svaren räknas om oberoende) och Kunskapsgymmets
`tools/a-uppgifter-ma2c-rattning-2026-12-07.test.js` (rättningen godtar rätt svar och nekar typiska fel).

## Urval

Områdena med minst A-uppgifter fick två var (tabeller och diagram hade 0, topptriangel 1, övriga 2–3).
Varje idé jämfördes med befintliga C- och A-uppgifter i området för att undvika dubbletter.

| ID | Område | Idé | Poäng | Nivå | Svar |
|---|---|---|---|---|---|
| 2.1235 | nollproduktmetoden | \((x-3)(x^2+px+8)=0\) har lösningen −2: bestäm p och lös | 0/1/1 | 4 | 3, −2, −4 |
| 2.1236 | nollproduktmetoden | \(x^2-8x+q=0\), ena roten tre gånger den andra | 0/0/2 | 5 | q = 12 |
| 3.2174 | topptriangel_transversal | a) kvadrat i triangel, b) största rektangel | 0/1/2 | 4, 5 | 4,8 cm; 24 cm² |
| 3.2175 | topptriangel_transversal | transversalsatsen ger \(x(x+2)=24\) | 0/1/1 | 4 | x = 4 |
| 3.2176 | avstandsformeln_mittpunktsformeln | C på y = x + 3 med AC = BC, triangelns area | 0/1/2 | 5 | 20 a.e. |
| 3.2177 | avstandsformeln_mittpunktsformeln | P på x-axeln dubbelt så långt från A som från B | 0/1/2 | 5 | (4, 0), (8, 0) |
| 4.2160 | tabeller_diagram | andel yrkeselever bland dem med körkort (omvänd andel) | 0/1/1 | 4 | 62,5 % |
| 4.2161 | tabeller_diagram | saknat antal elever ur medelpoäng i en tabell | 0/1/1 | 4 | 18 |
| 4.2162 | linjar_regression | a) elbilar 2028, b) första året med fler elbilar (två regressioner) | 0/1/2 | 3, 5 | 65,8; 2027 |
| 4.2163 | standardavvikelse | vilket värde ger minst Sx (medelvärdet, inte medianen) | 0/1/1 | 4 | 6 |
| 4.2164 | standardavvikelse | största möjliga Sx för fyra heltal 1–10 med medelvärdet 5 | 0/0/2 | 5 | √22 ≈ 4,69 |
| 4.2165 | kvartiler_percentiler | lådagram och medelvärde ger alla sju värdena | 0/1/2 | 5 | 9 och 12 (3, 5, 9, 9, 12, 12, 20) |

## Regler som följts

- Stilguiden i `SPRAKOMSKRIVNING_INSTRUKTION.md`: hela meningar, ”Se figur.”, varierade uppmaningar (”Bestäm” i tre
  av tolv), inga förbehåll, ingen metatext, inget ”ungefär”, ”alltså” eller ”Använd GeoGebra”.
- Svarsinstruktioner bara i `kgInstruktion` (avrundning i 4.2162 a och 4.2164, svarsfälten i 2.1235, 3.2177, 4.2165).
- Facit enligt `FACITMALL.md`: specifika rubriker, formel eller regel i rubrik, pq-formeln (aldrig abc), svarsrad som
  stämmer med `rättSvar`. Standardavvikelse utan formel i Ma2: Sx läses i GeoGebra (Envariabelanalys, raden s).
- Figurer i frågan där de hjälper (geometri, koordinatsystem, regressionsdata, lådagram). Ingen figur i
  nollproduktuppgifterna, procentuppgiften och de två Sx-uppgifterna: där är algebra eller resonemang poängen, och en
  figur skulle visa lösningen. Facit har figurer där de förklarar (rektangelns mått, C och M, de två P, regressionslinjerna,
  parabeln i 2.1236).
- Rutnät #A29EA8 med bredd 1,2 (beslut 2026-12-01). Inga prickar vid punkter som eleven ska bestämma.
- Delkorten i 3.2174 och 4.2162 delar `spelIntro` (kedjan a → b).
- Verktyg: GeoGebra och räknare i regression och Sx, räknare i procent- och medelvärdesuppgifterna, inget verktyg i
  algebra och geometri (heltal och enkla rötter).

## Granskning

Alla tolv kort renderades med facit (KaTeX) och lästes. Etiketter som låg på linjer eller axelsiffror flyttades.
`granska-uppgifter.js` gav inga fynd för de nya ID:na. `granska-svg.js` avbröts av Chrome-timeout på hela
bankerna, så figurerna kontrollerades i stället i renderade bilder. Testerna som läser Ma2-banken har samma
fel som före ändringen (tidigare kända), och inget nytt.

Rättningen i Kunskapsgymmet: 4,8 cm godtas även som 5 (en värdesiffra), enligt avrundningsregeln 2026-11-24, och
62,5 % godtas även som 0,625.
