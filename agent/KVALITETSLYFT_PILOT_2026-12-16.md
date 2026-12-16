# Kvalitetslyftet fas 1: pilotprov (2026-12-16)

Användarbeslut 2026-12-16: fas 1 avslutas med ett pilotprov, så att användaren ser förbättrade uppgifter direkt och
arbetssättet för fas 5 prövas på två verkliga mallserier. Användaren valde ”Ja, gör det nu”. Session: Claude Code.

- Bygg: `tools/bygg-pilot-kpi-damm-2026-12-16.py --skriv` (på rena bankfiler; skriptet kontrollerar att övriga
  uppgifter är oförändrade och sätter `ändrad: "kvalitetslyft pilot 2026-12-16"`).
- Test: `tools/kvalitetslyft-pilot-2026-12-16.test.js` (7 test).
- Id:n är bevarade. Ingen uppgift har lagts till eller tagits bort.

## Före och efter

### Ma1 Index (`index`, delmoment ”Index och priser”): 3.459–3.463

Före: fem uppgifter med samma mening och nya tal, ”En vara kostade 250 kr när KPI var 100. Nu är KPI 118. Vad borde
varan kosta nu om priset har följt KPI?” (svar 295, 600, 45, 1 300 och 99 kr).

| Id | Efter | Vad eleven gör | Svar |
|---|---|---|---|
| 3.459 | Vinterskor 250 kr vid KPI 100. Vad skulle de kosta vid KPI 118 om priset har följt KPI? | priset framåt | 295 kr |
| 3.460 | Årskort till simhallen kostar nu 2 500 kr. KPI har stigit från 160 till 200. Vad kostade det före höjningen? | baklänges | 2 000 kr |
| 3.461 | Lunchen har stigit från 96 till 120 kr, KPI från 120 till 150. Ali: ”Lunchen har blivit dyrare även om man tar hänsyn till inflationen.” Har Ali rätt? Motivera. | jämföra förändringsfaktorer, resonemang | Nej, båda faktorerna är 1,25 |
| 3.462 | Månadsbiljett 600 kr vid KPI 300, nu 680 kr vid KPI 325. Hur mycket dyrare än om priset hade följt KPI? | jämföra med KPI-priset | 30 kr |
| 3.463 | Moa fick 5 000 kr vid KPI 250, nu är KPI 330. Hur mycket behöver hon i dag för att köpa lika mycket? | penningvärde | 6 600 kr |

- 3.461 är flerval i Kunskapsgymmet (fyra alternativ, varje felsvar har en egen kommentar) och öppen fråga på papper.
  Förmåga begrepp och resonemang, poäng 2/0/0. Övriga har `svarEnhet: "kr"` och `tolerans: 0`.
- Facit enligt FACITMALL: förändringsfaktorn med formeln i rubriken (”Förändringsfaktor = nytt värde / gammalt
  värde”), insättning och svarsrad. Tusentalsavgränsare är hårda mellanslag i löptext, så att 2 500 inte bryts på
  mobilen.

### Ma3c Extrempunkter (`extrempunkter`, delmoment ”Teckenstudium”): 3.877, 3.888, 3.971, 3.980, 3.1055

Före: fem uppgifter med samma text, ”Vattennivån i en damm under ett dygn … \(h'(t)=(t-a)(t-b)\) cm/h. Vid vilken
tidpunkt har vattennivån ett lokalt minimum?”. Modellen var orimlig: med \((t-3)(t-4)\) cm/h stiger nivån
\(\int_0^{24}(t-3)(t-4)\,dt=2\,880\) cm, alltså 28,8 m på ett dygn, och vid \(t=24\) ändras den med 4,2 m/h.

| Id | Efter | Vad eleven gör | Ändring av nivån | Svar |
|---|---|---|---|---|
| 3.877 | sex timmar, \((t-3)(t-4)\) cm/h. När går nivån från att sjunka till att stiga? | teckenbyte − till + | +18 cm | 4 h |
| 3.888 | reglerad damm, tolv timmar, \((t-6)(t-9)\) mm/h. Under vilken del av mätningen sjunker nivån? | intervall där \(h'<0\) | +144 mm | från 6 h till 9 h |
| 3.971 | graf över \(h'(t)=(t-3)(t-9)\) mm/h, 0–12 h. När slutar nivån stiga och börjar sjunka? | läsa tecknet i grafen | +36 mm | 3 h |
| 3.980 | kraftverk från kl. 12.00 till midnatt, \((t-8)(t-9)\) mm/h. Vilken tid på dygnet har nivån ett lokalt minimum? | teckenbyte och klockslag | +216 mm | kl. 21.00 |
| 3.1055 | tio timmar, \(h'(t)=(t-5)(t-8)\) mm/h. Kalle: ”Eftersom \(h'(5)=0\) har nivån ett lokalt minimum efter fem timmar.” Har Kalle rätt? Motivera. | resonemang om \(h'=0\) | cirka +83 mm | Nej, maximum |

- Förändringshastigheterna ligger mellan −9 och 72 mm/h (3.877: högst 12 cm/h), och nivån ändras högst cirka 2 dm
  under mätningen, en rimlig storlek för en reglerad damm.
- 3.888 har två numeriska fält (”Från t =”, ”Till t =”, h) i stället för `intervall`, eftersom Kunskapsgymmets
  intervallrättning är strikt på öppna och slutna gränser. 6 och 9 godtas, 9 och 6 inte (provat i webbläsaren).
- 3.980 rättas som klockslag (`rättSvar: "21.00"`, `kort_text`).
- 3.1055 är flerval i Kunskapsgymmet med fyra kommenterade alternativ.
- Facit har teckentabell för \(h'(t)\) och en kontrollpunkt. 3.971 har en SVG-graf (rutnät 0–12 h och −10–30 mm/h).

## Nivå och hjälpmedel

- Alla tio är E. Träningsnivå 2 (dammserien hade 3, men varje uppgift är ett teckenstudium av en faktoriserad derivata
  med ett tydligt steg till, vilket motsvarar nivå 2 i Ma3c `extrempunkter`).
- Miniräknare som tidigare. GeoGebra behövs inte.

## Kontroller

- 7 nya test och de 36 i fas 1 (`granska-uppgifter`, `variantnyckel`, `ma3-mallkloner`) går igenom. Testet faller på
  bankerna före pilotprovet (6 av 7).
- Validatorn: ERROR och WARNING oförändrade, inga fynd för pilotuppgifterna. Mallserielistan med användarens metod:
  61 grupper och 203 uppgifter → 59 och 193 (Ma1 Index och Ma3c dammen borta).
- `tools/kg-sjalvrattning-kontroll.cjs`: inga fel för de tio korten.
- SVG-granskningen: bara INFO `EDGE_CLIPPING` för 3.971.
- Skärmbilder i mobil och på dator av uppgift, ledtråd och facit, genomlästa.
- JSON, `node --check`, `git diff --check`, inga tomma `<p></p>`.

## Lärdomar för fas 5

1. Läs hela serien och ta fram modellens storlekar innan texten skrivs om: det var det orimliga dygnet (28,8 m) som
   gjorde att dammserien måste byggas om, inte bara formuleringen.
2. Variation fås genom att byta vad eleven gör (framåt, baklänges, jämföra, resonera, läsa en graf, klockslag), inte
   bara sammanhang. Fem uppgifter räckte för fem olika frågetyper.
3. En ändrad frågetyp kräver nytt svarsformat. Kontrollera Kunskapsgymmets rättning i webbläsaren (intervall,
   klockslag, flerval) innan formatet väljs.
4. Byggskript som gör om text får inte röra taggar: ett hårt mellanslag mellan koordinater i en SVG-polylinje gjorde
   att kurvan försvann. Testet kontrollerar nu att inga taggar har hårda mellanslag.
5. Facitrubriker på en rad (utan `\dfrac`) håller höjden nere på mobilen.
