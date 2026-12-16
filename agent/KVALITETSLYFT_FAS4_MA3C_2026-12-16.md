# Kvalitetslyftet fas 4: återkoppling i Ma3c (2026-12-16)

Del av `agent/KVALITETSLYFT_2026-12-16.md`. Session: Claude Code (Opus 5.5), efter Fy1 och Ma1
(`agent/KVALITETSLYFT_FAS4_MA1_2026-12-16.md`). Underlag: `granskning/2026-12-16/aterkoppling.md`, där Ma3c hade sju
spelbara flervalskort med 15 felaktiga alternativ utan kommentar. Inga generiska kommentarer fanns.

Arbetet följer överlämningen `agent/KVALITETSLYFT_ATERKOPPLING_UTAN_AI.md`, som kom under sessionen. Varje kommentar
utgår från det rimliga i alternativet och säger var det brister, utan ”du har …”. Det rätta alternativet får den
avgörande principen kort, eftersom Kunskapsgymmet visar den tillsammans med det valda felet.

## Vad som gjordes

Bygg: `python tools/bygg-ma3c-aterkoppling-2026-12-16.py --skriv` (samma `main` och kontroller som Fy1 och Ma1).
22 kommentarer i 7 kort. Alla har spåret `1c` (Ma3c, standardspåret i Kunskapsgymmet); alla utom 1.164 har också `1b`.

| Område | Kort | Felen som kommentarerna tar upp |
|---|---|---|
| `absolutbelopp` | 1.164 | absolutbeloppet tar bort tecknet (även 19,7 mm); ”exakt 0,3” är inte ”högst 0,3” |
| `exp_tillampningar` | 2.415b | en fördubbling är inte omöjlig i sig; mer än hälften sålt är möjligt, gränsen är 500 platser |
| `exp_tillampningar` | 2.770 | modellen ändras varje minut (−5 %); efter 20 minuter ger den ungefär 29 °C, inte 0 °C |
| `extremvarde_modellering` | 3.912 | t = 5 är fem timmar efter 07.00; 07.00 är t = 0 utanför intervallet; 16.00 är t = 9 med 180 W |
| `integral_tillampningar` | 3.1027 | P(2) är ett funktionsvärde; medeleffekten kräver division med 2 h |
| `integral_tillampningar` | 3.1115 | −6 liter klockan 10.08 är omöjligt; 18 är liter, inte minuter |
| `problemlosning_derivata` | 3.1026 | temperaturen var inte konstant; 2 % per minut vore exponentiellt (cirka 219 °C) |

Räknat: 80 · 0,95²⁰ ≈ 28,7; 420 − 15 · 4² = 180; 18/3 = 6 minuter; 180 · 1,02¹⁰ ≈ 219,4; 80 · 2³ = 640.
Facit, text och rättning är oförändrade.

## Trasigt absolutbelopp i 1.164 (rättat)

1.164 visade frågan trasigt. Absolutbeloppstecknen hade blivit styckebrytningar (`\(d=</p><p>x-20</p><p>\)`), så
eleven såg ”\(d=”, ”x-20” och ”\)” på egna rader. Rättat till `\(d=|x-20|\)` efter användarens ”fortsätt” på frågan om
att rätta det (`tools/bygg-ma3c-absolutbelopp-1-164-2026-12-16.py`, test i `tools/kvalitetslyft-fas4-ma3c-2026-12-16.test.js`).
Bara `t` ändrades, och frågan renderas nu som en formel på mobil och dator. De andra fyra träffarna från sökningen
(Ma3c 2.1263, Ma1 0.56, Fy1 5.293, Ma2 1.1008) var falsklarm: mönstret gick över två formler i facit, och texterna är
hela.

## Kontroller

- `tools/kvalitetslyft-fas4-ma3c-2026-12-16.test.js`: 4 test (egna kommentarer på minst 60 tecken utan generiska
  fraser, dubbletter eller ”du har”, rättningen oförändrad, inga felaktiga alternativ utan kommentar i
  `uppgiftermato1.js`, stickprov). Testet går igenom; på banken före ändringen faller 3 av 4.
- Webbläsarkontrollen har nu också enskilda felval (enligt överlämningen). Före rättningen syns ingen kommentar,
  och efter rättningen syns bara det valda felets och det rätta svarets kommentarer. Ma3c gav 7 kort och Ma1 9 kort
  på mobil och dator, och Fy1 körde om alla 94 kort med de nya kontrollerna. Skärmbilder av 1.164 och 3.912 lästa;
  de visar felval och rätt svar tillsammans.
- `kg-sjalvrattning-kontroll.cjs mato1`: 9 kort, 0 fel.
- Validatorn: `MISSING_FEEDBACK` 33 → 26, övriga koder oförändrade. Återkopplingslistan: Ma3c 0 | 0 | 0 | 0.
- Äldre tester: 101 Ma3-test och närliggande test ger samma resultat före och efter. `felrapporter-2026-10-13`,
  `ma3-ma4-flytt-2026-10-26` och `ma3-sinus-c-2026-10-25` föll redan.

## Nästa steg i fas 4

1. Dubbla förklaringar (användarens finslipning 2026-12-16): läs felval och rätt svar tillsammans i Fy1, Ma1 och
   Ma3c och korta den rätta kommentaren där den upprepar felkommentaren (exempel i överlämningen: Fy1 8.5c).
2. ”Rätt.” på rätt svar i 66 Fy1-kort.
3. Fy2: 4 kort med generisk kommentar och 17 felaktiga alternativ utan kommentar.
