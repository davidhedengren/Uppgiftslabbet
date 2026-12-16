# Kvalitetslyftet fas 4: återkoppling i Ma1 (2026-12-16)

Del av `agent/KVALITETSLYFT_2026-12-16.md`. Session: Claude Code (Opus 5.5), efter Fy1
(`agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md`). Underlag: `granskning/2026-12-16/aterkoppling.md`, där Ma1 hade nio
spelbara flervalskort med 26 felaktiga alternativ utan kommentar. Inga generiska kommentarer fanns i Ma1.

## Vad som gjordes

Bygg: `python tools/bygg-ma1-aterkoppling-2026-12-16.py --skriv`. Den använder Fy1-skriptets `main`, som nu tar
bankfilen som argument, och samma kontroller: bara `kommentar` får ändras och alla andra uppgifter är
oförändrade. 35 kommentarer i 9 kort. Korten saknade kommentar även på det rätta svaret. Eftersom Kunskapsgymmet
alltid visar den kommentaren efter svaret fick det rätta alternativet en kort förklaring.

| Område | Kort | Tankefelen som kommentarerna tar upp |
|---|---|---|
| `bestamma_linjar_funktion` | 2.653 | fel avläsning som startvärde (8,4 km), fel tecken på lutningen, decimalfel 0,8 i stället för 2,4/30 = 0,08 |
| `definitionsmangd_vardemangd` | 2.656 | gränserna bytta, båda gränserna med (2,45 kg visas som 2,5), grannvisningarna 2,30–2,50 i stället för mittvärdena |
| `definitionsmangd_vardemangd` | 2.657 | 0,81 cm² kräver 9 mm (< 10 mm), 146,41 cm² kräver 121 mm (> 120 mm), 10,00 cm² ger sidan √1 000 mm ≈ 31,6 mm |
| `definitionsmangd_vardemangd` | 2.659 | x ≤ 9 ger den andra sidan 0 m, kravet ”minst 2 m” lagt på x, öppna gränser trots ”minst” |
| `proportionalitet_grunder` | 0.1391 | Al och Ek ökar båda med 50 kr (konstant skillnad), men kilopriserna 20/18 och 15/16 kr/kg skiljer sig |
| `proportionalitet_grunder` | 0.1398 | D har samma volym som C och ser avvikande ut, men kvoten 8/16 = 0,5 stämmer; B och A har också 0,5 |
| `representationer` | 2.647 | fel startvärde 80, linjär modell som passar två punkter men ger 0 vid t = 4, halvering varje timme |
| `skala_likformighet` | 7.798 | skillnaden 54 − 18 = 36 i stället för kvoten, förminskning 1:2, omvänd ordning 1:3 |
| `skala_likformighet` | 7.799 | 1:200 och 1:100 får plats men blir onödigt små (6 och 12 cm), 1:50 ger 24 cm > 16 cm |

Räknat: 2.653 (8,4 − 6,0)/30 = 0,08 km/min; 2.657 35² = 1 225, 9² = 81, 121² = 14 641, √1 000 ≈ 31,6;
2.659 9 − x ≥ 2 och x ≥ 9 − x ger 4,5 ≤ x ≤ 7; 0.1391 17/17, 20/18, 15/16 kr/kg; 0.1398 kvoterna 0,5, 0,5, 0,67,
0,5; 2.647 160 − 40·4 = 0 och 160·(1/2)² = 40 vid t = 2; 7.799 1 200 cm / 80 = 15 cm. Facit, text och rättning
är oförändrade.

## Kontroller

- `tools/kvalitetslyft-fas4-ma1-2026-12-16.test.js`: 4 test (egna kommentarer på minst 60 tecken utan generiska
  fraser och utan dubbletter, rättningen oförändrad, inga felaktiga alternativ utan kommentar i spelbara Ma1-kort,
  stickprov). Testet går igenom, men på banken före ändringen faller 3 av 4.
- Webbläsarkontrollen (`tools/kvalitetslyft-fas4-fy1-2026-12-16.browser.cjs`, nu med `KURS`, `BANKFIL` och `KORT`):
  9 kort på mobil och dator, med kommentarerna synliga och facit visat. Skärmbilder av 2.647 (KaTeX i
  alternativen), 2.659 (figur) och 2.657 lästa; sparade som `granskning/2026-12-16/fas4/ma1-mobil-2.647.png` och `ma1-mobil-2.659.png`.
- `kg-sjalvrattning-kontroll.cjs ma1`: 9 kort, 0 fel.
- Validatorn: `MISSING_FEEDBACK` 42 → 33, övriga koder oförändrade. Återkopplingslistan: Ma1 0 | 0 | 0 | 0.
- Äldre tester: 40 Ma1-test och närliggande test ger samma resultat före och efter. 15 av dem faller på en del var
  redan före ändringen (`ma1-dolda-*`, `ma1-korrelation-*`, `ma1-omgang-d/e`, `ma1-verktyg` m.fl.).
- `node --check`, JSON, `git diff --check` och antalet `<p></p>` (0) är oförändrade.

## Nästa steg

Ma3c (`uppgiftermato1.js`): sju kort med 15 felaktiga alternativ utan kommentar (absolutbelopp, exponentiella
tillämpningar, extremvärden, integraler och derivata).
