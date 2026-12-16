# Mallserier i bankerna (kvalitetslyftet fas 1)

Byggd med `node tools/bygg-mallserier.js` ur bankerna i Uppgiftslabbet. Variantnyckeln definieras i
`tools/variantnyckel.js` (version 1). Se `agent/KVALITETSLYFT_FAS1_2026-12-16.md`.

**En mallserie är en anledning att läsa uppgifterna tillsammans, inte ett bevis för att de måste skrivas om.**
Behåll mängdträningen men variera vad eleven gör (beräkna baklänges, granska ett påstående, tolka ett diagram).

## Metod

- **Mallserie:** minst tre uppgifter i samma bank och område (`omr`) vars huvudtext `t` har minst 90 tecken, saknar
  tabell och figur, och blir likadan när talen ersätts med `#` och mellanrum jämnas ut.
- **Användarens metod** (granskningen 2026-12-16) ersätter bara tal av formen `12` och `1,5`. Den gav 61 grupper och
  203 uppgifter på commit e864629 (27 664 huvuduppgifter i Ma1–Ma5 och Fy1–Fy2), och samma skript ger samma siffror
  där. **Variantnyckeln** behandlar dessutom tusentalsavgränsare (`1 200`, `1\,200`) och LaTeX-decimaler (`1{,}5`)
  som ett tal och skiljer inte på versaler. Den hittar därför några fler grupper.
- **Kortserie:** samma sak för korten som Kunskapsgymmet visar (delkort räknas för sig, med inledning och fråga),
  utan längdkrav och med figurer som ordet [figur]. Minst tre olika uppgifter i samma område. Det är underlaget för
  slumpningen i fas 3.

## Sammanfattning

| Bank | Uppgifter | Användarens metod: grupper | uppgifter | Variantnyckel: grupper | uppgifter | Kortserier | kort |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ma1 | 5320 | 23 | 80 | 26 | 92 | 107 | 512 |
| Ma2 | 4793 | 1 | 3 | 1 | 4 | 47 | 195 |
| Ma3c | 5297 | 22 | 75 | 23 | 78 | 87 | 299 |
| Ma4 | 2581 | 0 | 0 | 0 | 0 | 26 | 132 |
| Ma5 | 1784 | 7 | 21 | 7 | 21 | 28 | 93 |
| Fy1 | 5950 | 4 | 12 | 4 | 12 | 7 | 21 |
| Fy2 | 1928 | 4 | 12 | 4 | 12 | 10 | 31 |
| AI1 (utanför jämförelsen) | 718 | 0 | 0 | 0 | 0 | 27 | 149 |
| **Ma1–Ma5, Fy1–Fy2** | 27653 | 61 | 203 | 65 | 219 | 312 | 1283 |

## Mallserier per bank och område

### Ma1 (`uppgifterma1.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Andelar i procent (`andelar`) | 0.1290, 0.1291, 0.1292, 0.1293 | 1, 2 | Beräkningar när procentsatsen är känd | a) Hur mycket är \(10\,\%\) av \(80\)? b) Hur mycket är \(50\,\%\) av \(36\)? c) Hur mycket är \(25\,\%\) av \(120\)? |
| Andelar i procent (`andelar`) | 0.1294, 0.1295, 0.1296, 0.1297 | 1, 2 | Andel i procent | a) Hur många procent är \(6\) av \(24\)? b) Hur många procent är \(15\) av \(30\)? c) Hur många procent är \(8\) av \(40\)? |
| Andelar i procent (`andelar`) | 0.1298, 0.1299, 0.1300, 0.1301 | 1, 2 | Beräkningar när procentsatsen är känd | a) \(50\,\%\) av ett tal är \(18\). Vilket är talet? b) \(25\,\%\) av ett tal är \(15\). Vilket är talet? c) \(10\,\%\) av ett tal är \(24\). Vilket är talet? |
| Beroende händelser (`beroende_handelser`) | 5.433, 5.434, 5.435 | 1 | Dragning utan återläggning | I en påse finns 4 röda och 6 blå kulor. En röd kula dras och läggs inte tillbaka. Hur stor är sannolikheten att nästa kula också är röd? |
| Beroende händelser (`beroende_handelser`) | 5.436, 5.437, 5.438 | 1 | Dragning utan återläggning | I en påse finns 2 röda och 8 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att båda är röda? |
| Beroende händelser (`beroende_handelser`) | 5.439, 5.440, 5.441 | 2 | Dragning utan återläggning | I en påse finns 4 röda och 6 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att den första är röd och den andra blå? |
| Beroende händelser (`beroende_handelser`) | 5.442, 5.443, 5.444 | 2 | Dragning utan återläggning | I en påse finns 2 röda och 8 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att det blir en kula av varje färg? |
| Beräkningar med tal i bråkform (`brakrakning`) | 0.1266, 0.1267, 0.1268, 0.1269, 0.1270 | 1, 2 | Räkna med bråk | Beräkna. a) \(\frac{1}{5}+\frac{2}{5}\) b) \(\frac{3}{7}+\frac{2}{7}\) c) \(\frac{1}{9}+\frac{4}{9}\) |
| Beräkningar med tal i bråkform (`brakrakning`) | 0.1272, 0.1273, 0.1274, 0.1276, 0.1277 | 1, 2 | Räkna med bråk | Beräkna. a) \(\frac{4}{5}-\frac{1}{5}\) b) \(\frac{6}{7}-\frac{2}{7}\) c) \(\frac{7}{9}-\frac{2}{9}\) |
| Beräkningar med tal i bråkform (`brakrakning`) | 0.1278, 0.1279, 0.1280, 0.1281 | 1, 2 | Räkna med bråk | Beräkna. a) \(\frac{1}{2}\cdot\frac{1}{3}\) b) \(\frac{1}{4}\cdot\frac{1}{5}\) c) \(\frac{2}{3}\cdot\frac{1}{5}\) |
| Beräkningar med tal i bråkform (`brakrakning`) | 0.1284, 0.1285, 0.1288, 0.1289 | 2 | Räkna med bråk | Beräkna. a) \(\frac{1}{2}\div\frac{1}{4}\) b) \(\frac{1}{3}\div\frac{1}{6}\) c) \(\frac{3}{4}\div\frac{1}{8}\) |
| Tal i decimalform (`decimaltal_positionssystem`) | 0.1088, 0.1089, 0.1090 | 2 | Jämföra decimaltal | Skriv talen i storleksordning. Börja med det minsta. \[0{,}7\qquad0{,}07\qquad0{,}707\qquad0{,}77\] |
| Tal i decimalform (`decimaltal_positionssystem`) | 0.1127, 0.1128, 0.1129 | 2 | Jämföra decimaltal | Vilket alternativ visar rätt storleksordning och förklaring? Börja med det minsta. Räkna inte ut värdena. \(0{,}98\cdot45\), \(45\), \(\frac{45}{0{,}98}\) |
| Enhetsbyten (`enhetsbyten`) | 0.1118, 0.1119, 0.1120 | 2 | Enhetsbyten i tillämpningar | Jämför längderna \(0{,}4\,\text{m}\), \(8\,\text{cm}\), \(70\,\text{mm}\), \(1{,}2\,\text{dm}\) och \(5\,\text{dm}\). a) Vilken längd är längst? Skriv den i meter. b) Vilken längd är kortast? Skriv den i meter. |
| Genomsnittlig procentuell förändring (`genomsnittlig_forandring`) | 3.498, 3.500, 3.502 | 1 | Beräkna genomsnittlig procentuell förändring | Ett värde ökar från 200 till 242 på 2 år. Bestäm den genomsnittliga årliga förändringsfaktorn. |
| Genomsnittlig procentuell förändring (`genomsnittlig_forandring`) | 3.503, 3.504, 3.506, 3.508 | 2 | Beräkna genomsnittlig procentuell förändring | Ett värde ökade från 50 000 till 65 000 på 5 år. Hur stor var den genomsnittliga årliga ökningen i procent? |
| Index (`index`) | 3.455, 3.456, 3.458 | 1 | Procentuell förändring av index | Ett prisindex har basåret 2010, där indexet är 100. År 2024 är indexet 118. Hur många procent har priserna ökat sedan basåret? |
| Index (`index`) | 3.459, 3.460, 3.461, 3.462, 3.463 | 2 | Index och priser | En vara kostade 250 kr när KPI var 100. Nu är KPI 118. Vad borde varan kosta nu om priset har följt KPI? |
| Matematiska modeller (`jamfora_modeller`) | 2.538, 2.539, 2.540 | 1, 2 | Jämföra linjär och exponentiell tillväxt | Två sparplaner startar med 1000 kr. Plan A ökar med 50 kr per år. Plan B ökar med 8 % per år. Beräkna värdet av varje plan efter 3 år. |
| Potensfunktioner (`potensfunktioner`) | 2.362, 2.363, 2.364, 2.365 | 2 | Skalning med potensfunktioner | En storhet beskrivs av en potensfunktion \(y=Cx^{2}\). x-värdet multipliceras med 2. Med vilken faktor multipliceras y-värdet? |
| Procentuella förändringar och jämförelser (`procent`) | 3.547, 3.548, 3.549 | 2 | Procent i tillämpningar | En månadslön är 34 750 kr före skatt. Efter skatt betalas 25 466 kr ut. Hur många procent av lönen går till skatt? |
| Proportionalitet (`proportionalitet_grunder`) | 0.1130, 0.1131, 0.1132 | 2 | Proportionella samband | En löneökning på 1,5 % motsvarar 300 kr. Hur många kronor skulle en ökning på 4 % av samma lön motsvara? |
| Ränta (`ranta`) | 3.514, 3.515, 3.516 | 1 | Ränta under ett år | Du sätter in 12 000 kr på ett konto med räntan 2,5 % per år. Hur mycket ränta får du efter ett år? |
| Ränta (`ranta`) | 3.518, 3.519, 3.520, 3.521 | 2 | Ränta på ränta | 10 000 kr sätts in på ett konto med räntan 3 % per år. Räntan läggs till kapitalet varje år. Hur mycket finns på kontot efter 5 år? |
| Ränta (`ranta`) | 3.522, 3.523, 3.524 | 2 | Ränta på ränta | 20 000 kr sätts in till räntan 4 % per år. Hur mycket ränta har insättningen gett totalt efter 3 år? |
| Förändringar i flera steg (`upprepade_forandringar`) | 3.486, 3.487, 3.488 | 1 | Total förändring i flera steg | Ett pris höjs först med 20 % och sänks sedan med 20 %. Med hur många procent har priset totalt minskat? |

### Ma2 (`uppgifterma2.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Potensfunktioner (`potensfunktioner`) | 2.1182, 2.1729, 2.1732, 2.1738 | 2, 3, 4 | Tolka och använda potensfunktioner | En potensfunktion \(y=ax^n\) går genom punkterna \((2,\ 24)\) och \((4,\ 192)\). Bestäm \(a\) och \(n\). |

### Ma3c (`uppgiftermato1.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Begreppet derivata (`begreppet_derivata`) | 3.952, 3.989, 2.763 | 2 | Derivata som förändringshastighet | Temperaturen i en ugn är \(T(t)=20+4t-0{,}5t^2\) °C efter \(t\) minuter. Hur snabbt ökar temperaturen när \(t=2\)? |
| Begreppet derivata (`begreppet_derivata`) | 3.953, 3.987, 3.1105 | 2 | Derivata som förändringshastighet | En tank töms. Vattenvolymen är \(V(t)=500-3t^2\) liter efter \(t\) minuter. Med vilken hastighet minskar volymen när \(t=4\)? |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.840, 3.925, 3.1056 | 2 | Teckenstudium | Funktionen \(f\) har derivatan \(f'(x)=(x+6)(x-7)\). Bestäm x-koordinaten för funktionens lokala maximipunkt. |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.843, 3.931, 3.975, 2.775, 3.1102 | 2 | Teckenstudium | Funktionen \(f\) har derivatan \(f'(x)=(x-5)(x-7)\). Bestäm x-koordinaten för funktionens lokala minimipunkt. |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.853, 3.979, 3.1112 | 2 | Teckenstudium | För en funktion \(f\) gäller \(f'(x)=(x+5)^2\). Vilken sorts punkt har grafen där \(x=-5\)? |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.865, 3.889, 3.981 | 3 | Teckenstudium | För en funktion \(f\) gäller \(f'(x)=(x-2)^2(x-4)\). Hur många lokala extrempunkter har \(f\)? |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.877, 3.888, 3.971, 3.980, 3.1055 | 3 | Teckenstudium | Vattennivån i en damm under ett dygn beskrivs av \(h(t)\), där \(t\) är tiden i timmar. Nivåns förändringshastighet är \(h'(t)=(t-3)(t-4)\) cm/h. Vid vilken tidpunkt har vattennivån ett lokalt minimum? |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.880, 3.970, 3.974, 3.1086 | 1 | Teckenstudium | För en funktion gäller \(f'(x)=3(x+4)\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x=-4\)? |
| Extrempunkter och terrasspunkter (`extrempunkter`) | 3.924, 3.976, 2.778, 2.779 | 3 | Teckenstudium | Funktionen \(g\) har derivatan \(g'(x)=-(x+5)(x-3)\). Bestäm x-koordinaten för funktionens lokala minimipunkt. |
| Extremvärdesproblem med modellering (`extremvarde_modellering`) | 3.868, 3.879, 3.883, 3.933, 3.935 | 2 | Rektanglar och trianglar i figurer | En rektangel har omkretsen \(40\) cm. Om ena sidan är \(x\) cm blir den andra \(20-x\) cm. Vilket x-värde ger störst area? |
| Extremvärdesproblem med modellering (`extremvarde_modellering`) | 3.885, 3.911, 3.1065 | 3 | Rektanglar och trianglar i figurer | En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 80 m stängsel räcker till de tre andra sidorna. Hur långa ska sidorna vinkelräta mot väggen vara för att arean ska bli så stor som möjligt? |
| Geometriska summor (`geometriska_summor`) | 4.223, 4.224, 4.297 | 2 | Beräkna geometriska summor | En geometrisk summa har första termen \(a=2000\), kvoten \(k=1{,}05\) och \(n=6\) termer. Bestäm summan. |
| Integraler – tillämpningar och problemlösning (`integral_tillampningar`) | 3.904, 3.1041, 3.1051 | 2 | Ackumulerad mängd från förändringshastighet; Sträcka och fö… | Ett flöde beskrivs av \(q(t)=t+1\) liter/minut för \(0\le t\le 2\). Hur många liter passerar under tiden? |
| Integraler – tillämpningar och problemlösning (`integral_tillampningar`) | 3.1024, 3.1037, 3.1047 | 2 | Ackumulerad mängd från förändringshastighet; Sträcka och fö… | Ett flöde beskrivs av \(q(t)=2t+2\) liter/minut för \(0\le t\le 2\). Hur många liter passerar under tiden? |
| Integraler – tillämpningar och problemlösning (`integral_tillampningar`) | 3.1036, 3.1095, 3.1118 | 2 | Ackumulerad mängd från förändringshastighet | Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Hur många liter passerar under de första 4 minuterna? |
| Integraler – tillämpningar och problemlösning (`integral_tillampningar`) | 3.1040, 3.1096, 3.1107 | 2 | Ackumulerad mängd från förändringshastighet; Sträcka och fö… | En slang ger först 3 liter/minut i 5 minuter och sedan 1 liter/minut i 4 minuter. Hur många liter har runnit ut totalt? |
| Primitiva funktioner med villkor (`primitiva_villkor`) | 3.832, 3.861, 3.1074 | 2 | Primitiv funktion genom en given punkt; Återskapa funktion … | Funktionen \(F\) är en primitiv funktion till \(f(x)=2x\) och \(F(0)=1\). Bestäm \(F(1)\). |
| Multiplicera och dividera rationella uttryck (`rakna_rationella`) | 1.1092, 1.1094, 1.1097, 1.1099 | 3 | Räkna med rationella uttryck | a) Förenkla \(\dfrac{x^2-9}{x+2}\cdot\dfrac{x+2}{x-3}\) b) Förenkla \(\dfrac{x^2-16}{x+1}\div\dfrac{x-4}{x+1}\) c) Skriv som ett enda bråk: \(\dfrac{2}{x-1}+\dfrac{3}{x+2}\) |
| Multiplicera och dividera rationella uttryck (`rakna_rationella`) | 1.1093, 1.1096, 1.1098 | 3 | Räkna med rationella uttryck | a) Förenkla \(\dfrac{x^2-25}{x+1}\cdot\dfrac{x+1}{x-5}\) b) Förenkla \(\dfrac{x^2-4}{x+3}\div\dfrac{x-2}{x+3}\) c) Skriv som ett enda bråk: \(\dfrac{1}{x-2}+\dfrac{4}{x-1}\) |
| Största och minsta värde (`storsta_minsta`) | 3.845, 3.848, 3.867 | 1 | Extremvärden och värdemängd | För funktionen \(f\) gäller att \(f(x)=-(x-18)^2+5\). Vid vilket x-värde får funktionen sitt största värde? |
| Största och minsta värde (`storsta_minsta`) | 3.893, 3.919, 3.920 | 1, 2 | Extremvärden och värdemängd | För funktionen \(f\) gäller att \(f(x)=(x-2)^2+6\). Vid vilket x-värde får funktionen sitt minsta värde? |
| Största och minsta värde (`storsta_minsta`) | 3.905, 3.932, 3.1053 | 1 | Extremvärden och värdemängd | För funktionen \(f\) gäller att \(f(x)=-(x-3)^2+12\). Vilket är funktionens största värde? |
| Största och minsta värde (`storsta_minsta`) | 3.910, 3.938, 3.1075 | 3 | Extremvärden och värdemängd | Funktionen \(f(x)=-(x-6)^2+8\) används bara för \(1\le x\le4\). Bestäm funktionens största värde i intervallet. |

### Ma5 (`uppgiftermatf1.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Sannolikhetslära och kombinatorik (`kombinatorik_sannolikhet`) | 1.560, 1.561, 1.562 | 3 | Kombinatorisk sannolikhet | En grupp har 8 personer, varav 3 tillhör grupp A. 2 personer väljs slumpmässigt utan återläggning. Bestäm sannolikheten att exakt 1 av de valda tillhör A. |
| Venndiagram (`venndiagram`) | 1.309, 1.319, 1.334 | 2 | Inklusion–exklusion och antal i mängder | I en grupp med 43 personer tillhör 21 mängden \(A\), 20 mängden \(B\) och 6 båda. Hur många tillhör varken \(A\) eller \(B\)? |
| Venndiagram (`venndiagram`) | 1.310, 1.320, 1.330 | 2 | Inklusion–exklusion och antal i mängder | För två mängder gäller \(\|A\|=24\) och \(\|A\cap B\|=8\). Hur många element ligger i \(A\) men inte i \(B\)? |
| Venndiagram (`venndiagram`) | 1.336, 1.348, 1.360 | 3 | Inklusion–exklusion och antal i mängder | I en grupp på 84 personer tillhör 46 mängden \(A\) och 40 mängden \(B\). 11 personer tillhör ingen av mängderna. Bestäm \(\|A\cap B\|\). |
| Venndiagram (`venndiagram`) | 1.337, 1.349, 1.367 | 3 | Inklusion–exklusion och antal i mängder | \(\|A\|=37\), \(\|B\|=35\) och \(\|A\cap B\|=10\). Hur många element ligger i exakt en av mängderna? |
| Venndiagram (`venndiagram`) | 1.338, 1.350, 1.368 | 4 | Inklusion–exklusion och antal i mängder | Tre grupper har storlekarna 57, 54 och 51. Parvisa snitt har storlekarna 21, 17 och 19, och 5 personer finns i alla tre. Hur många finns i minst en grupp? |
| Venndiagram (`venndiagram`) | 1.339, 1.351, 1.369 | 4 | Inklusion–exklusion och antal i mängder | För tre mängder gäller \(\|A\|=58\), \(\|B\|=56\), \(\|C\|=44\), \(\|A\cap B\|=22\), \(\|A\cap C\|=14\), \(\|B\cap C\|=20\) och \(\|A\cup B\cup C\|=108\). Bestäm \(\|A\cap B\cap C\|\). |

### Fy1 (`uppgifter.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Aktivitet och halveringstid (`aktivitet`) | 9.122, 9.132, 9.255 | 1 | Halveringstid i hela steg | Hur många procent av den ursprungliga mängden radioaktiva kärnor återstår efter 3 halveringstider? |
| Aktivitet och halveringstid (`aktivitet`) | 9.144, 9.147, 9.149 | 3 | Sönderfallslagen och datering | Ett prov innehåller två radioaktiva ämnen. Från början ger det ena aktiviteten 1000 Bq och det andra 500 Bq. Halveringstiderna är 4 respektive 10 timmar. Bestäm den totala aktiviteten efter 12 timmar. |
| Stråldoser (`straldoser`) | 9.160, 9.172, 9.177 | 1 | Ekvivalent dos (Sv) | En vävnad får den absorberade dosen 0,23 mGy från alfastrålning. Bestäm den ekvivalenta dosen i mSv. |
| Stråldoser (`straldoser`) | 9.169, 9.171, 9.175 | 2 | Dosrat, avstånd och strålskydd | En liten strålkälla ger 100 µSv per timme på avståndet 1 m. Dosen per timme avtar med avståndet i kvadrat. Hur stor är dosen per timme på avståndet 2,2 m? |

### Fy2 (`uppgifter2.js`)

| Område | Uppgifter | Nivå | Familj | Exempel |
|---|---|---|---|---|
| Induktion i spole (`induktion`) | 3.130, 3.131, 3.132 | 1 | Magnetiskt flöde och Faradays lag | Magnetflödet genom en spole med 250 varv ändras med \(3{,}0\cdot10^{-4}\,\mathrm{Wb}\) på 0,040 s. Bestäm den inducerade spänningens storlek. Flödet gäller ett varv och ändras jämnt. |
| Magnetfält kring strömledare (`orsted`) | 3.123, 3.124, 3.125 | 1 | Magnetfält kring raka ledare | En lång rak ledare leder strömmen 8 A. Bestäm magnetfältets storlek på avståndet 4 cm från ledaren. |
| Temperaturstrålning (`temperaturstralning`) | 4.349, 4.350, 4.351 | 1 | Wiens förskjutningslag | En kropp kan approximeras som en svartkropp med temperaturen 5800 K. Vid vilken våglängd ligger strålningsmaximum? |
| Dubbelspalt och gitter (`vagrorelselara`) | 4.64, 4.65, 4.66 | 2 | Gitterekvationen | Ett gitter har 500 linjer/mm och belyses vinkelrätt med ljus av våglängden 600 nm. Bestäm vinkeln till maximum av ordning 1. |

## Samma inledning många gånger i ett område

De fyra första orden med matematik som § och tal som #. Flaggas när minst 8 uppgifter och minst 20 % av området
delar inledningen. Inledningar som börjar med en vanlig instruktion (Lös, Beräkna, Bestäm …) räknas inte.
Behåll inledningen när den behövs; i en kort fråga kan funktionen ofta stå direkt.

| Bank | Område | Inledning | Antal | av | Första id:n |
|---|---|---|---:|---:|---|
| Ma1 | Amortering och lån (`amortering`) | ett lån på # … | 23 | 50 | 3.09, 3.92, 3.93, 3.95, 3.96, 3.185, 3.202, 3.221, 3.224, 3.249, 3.52… |
| Ma1 | Beroende händelser (`beroende_handelser`) | i en påse finns … | 21 | 62 | 5.54, 5.149, 5.246, 5.247, 5.248, 5.249, 5.251, 5.252, 5.253, 5.433, … |
| Ma1 | Programmering (`programmering`) | vad skriver programmet ut … | 10 | 34 | 6.417, 6.418, 6.420, 6.421, 6.423, 6.430, 6.432, 6.434, 6.436, 6.439 |
| Ma1 | Pythagoras sats (`pythagoras`) | en rätvinklig triangel har … | 15 | 48 | 4.11, 4.71, 4.73, 4.75, 4.76, 4.197, 4.198, 4.200, 4.202, 4.203, 4.20… |
| Ma1 | Ränta (`ranta`) | # kr sätts in … | 11 | 51 | 3.80, 3.217, 3.518, 3.519, 3.520, 3.521, 3.522, 3.523, 3.524, 3.674, … |
| Ma1 | Sinus, cosinus och tangens (`sinus_cosinus_tangens`) | i en rätvinklig triangel … | 18 | 58 | 4.14, 4.32, 4.38, 4.43, 4.46, 4.48, 4.160, 4.161, 4.171, 4.186, 4.211… |
| Ma2 | Andragradsfunktionens graf (`andragradsfunktion_graf`) | figuren visar grafen till … | 28 | 69 | 2.310, 2.734, 2.1390, 2.1391, 2.1392, 2.1393, 2.1394, 2.1395, 2.1396,… |
| Ma2 | Andragradsfunktionens graf (`andragradsfunktion_graf`) | grafen visar en andragradsfunktion … | 17 | 69 | 2.06, 2.86, 2.107, 2.140, 2.144, 2.145, 2.244, 2.273, 2.305, 2.307, 2… |
| Ma2 | Från graf till formel (`fran_graf_till_formel`) | figuren visar grafen till … | 16 | 69 | 2.736, 2.1049, 2.1050, 2.1060, 2.1422, 2.1425, 2.1427, 2.1429, 2.1431… |
| Ma2 | Funktioner och funktionsskrivsätt – repetition (`funktionsskrivsatt_rep`) | figuren visar grafen till … | 21 | 82 | 2.176, 2.178, 2.385, 2.393, 2.395, 2.397, 2.399, 2.402, 2.404, 2.411,… |
| Ma2 | Funktioner och funktionsskrivsätt – repetition (`funktionsskrivsatt_rep`) | för funktionen § gäller … | 27 | 82 | 2.177, 2.179, 2.205, 2.207, 2.209, 2.210, 2.211, 2.255, 2.383, 2.386,… |
| Ma2 | Kordasatsen och bisektrissatsen (`kordasatsen_biskarningssatsen`) | två kordor skär varandra … | 27 | 76 | 3.09, 3.10, 3.20, 3.37, 3.44, 3.49, 3.59, 3.70, 3.89, 3.119, 3.122, 3… |
| Ma2 | Potensfunktioner (`potensfunktioner`) | för funktionen § gäller … | 14 | 69 | 2.352, 2.464, 2.553, 2.573, 2.595, 2.1174, 2.1175, 2.1176, 2.1710, 2.… |
| Ma2 | Samband mellan rötter och koefficienter (`samband_roter_koefficienter`) | ekvationen § har rötterna … | 14 | 68 | 2.33, 2.489, 2.719, 2.756, 2.797, 2.1361, 2.1367, 2.1370, 2.1377, 2.1… |
| Ma2 | Samband mellan rötter och koefficienter (`samband_roter_koefficienter`) | ekvationen § har två … | 15 | 68 | 2.22, 2.63, 2.75, 2.104, 2.114, 2.272, 2.492, 2.794, 2.795, 2.1030, 2… |
| Ma3c | Andraderivatan och funktionens graf (`andraderivatan`) | figuren visar grafen till … | 26 | 83 | 2.85, 2.90, 2.95, 2.100, 2.105, 2.110, 2.115, 2.120, 2.266, 2.268, 2.… |
| Ma3c | Mer om derivatan av polynomfunktioner (`derivata_polynom`) | för funktionen § gäller … | 60 | 123 | 2.50, 2.65, 2.106, 2.307, 2.513, 2.514, 2.515, 2.516, 2.517, 2.554, 2… |
| Ma3c | Vad säger derivatan om funktionens graf? (`derivatan_och_grafen`) | figuren visar grafen till … | 27 | 99 | 2.125, 2.267, 3.31, 3.237, 3.336, 3.363, 3.553, 3.554, 3.786, 2.610, … |
| Ma3c | Derivatans definition (`derivatans_definition`) | för funktionen § gäller … | 29 | 101 | 2.1126, 2.1146, 2.1349, 2.1350, 2.1352, 2.1354, 2.1358, 2.1359, 2.136… |
| Ma3c | Deriverbarhet (`deriverbarhet`) | för funktionen § gäller … | 38 | 91 | 3.1161, 3.1162, 3.1163, 3.1192, 3.1211, 3.1212, 3.1213, 3.1269, 3.127… |
| Ma3c | Kontinuerliga funktioner (`kontinuitet`) | för funktionen § gäller … | 33 | 120 | 1.59, 1.64, 1.260, 1.263, 1.278, 1.416, 3.09, 3.39, 1.482, 1.484, 1.5… |
| Ma3c | Polynom (`polynom`) | för polynomet § gäller … | 21 | 82 | 1.284, 1.531, 1.990, 1.1018, 1.1019, 1.1020, 1.1021, 1.1022, 1.1023, … |
| Ma3c | Polynomfunktioner (`polynomfunktioner`) | för funktionen § gäller … | 19 | 84 | 1.57, 1.62, 1.67, 1.82, 1.92, 1.171, 1.486, 1.493, 1.1056, 1.1057, 1.… |
| Ma3c | Sinussatsen (`sinussatsen`) | i en triangel är … | 21 | 81 | 4.72, 4.310, 4.493, 4.494, 4.538, 4.542, 4.544, 4.546, 4.733, 4.735, … |
| Ma3c | Talet e och derivatan av e^kx (`talet_e`) | för funktionen § gäller … | 16 | 80 | 2.20, 2.80, 2.179, 2.254, 2.707, 2.738, 2.748, 2.752, 2.758, 2.771, 2… |
| Ma5 | Rekursionsformler (`rekursionsformler`) | en talföljd definieras av … | 8 | 38 | 2.56, 2.74, 2.156, 2.173, 2.179, 2.180, 2.202, 2.204 |
| Fy2 | Jordens magnetfält (`jordens_magnetfalt`) | figuren visar en stavmagnet … | 12 | 40 | 3.35, 3.230, 3.231, 3.232, 3.233, 3.234, 3.235, 3.236, 3.237, 3.238, … |
| Fy2 | Kaströrelse i elektriska fält (`kast_elfalt`) | en elektron skjuts in … | 9 | 43 | 3.85, 3.344, 3.429, 3.432, 3.433, 3.556, 3.558, 3.635, 3.636 |
| Fy2 | Harmonisk svängning (`svangningar`) | en vikt med massan … | 17 | 84 | 2.16, 2.24, 2.304, 2.305, 2.313, 2.466, 2.471, 2.476, 2.480, 2.482, 2… |

## Kortserier per bank och område

Kort i Kunskapsgymmet med samma text när talen bortses från, från minst tre olika uppgifter i samma område.
Många är avsiktlig mängdträning (”Lös ekvationen …”). Slumpningen i fas 3 ska sprida dem, inte ta bort dem.

### Ma1

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `andelar` | 0.1106, 0.1107, 0.1108 (3) | 3 | 1 | Hur många procent är 15 av 60? |
| `andelar` | 0.1290a, 0.1290b, 0.1290c, 0.1291a, 0.1291b, 0.1291c, 0.1292a, 0.1292b, 0.1292c, 0.1293a, 0.1293b, 0.1293c (12) | 4 | 1, 2 | Hur mycket är \(10\,\%\) av \(80\)? |
| `andelar` | 0.1294a, 0.1294b, 0.1294c, 0.1295a, 0.1295b, 0.1295c, 0.1296a, 0.1296b, 0.1296c, 0.1297a, 0.1297b, 0.1297c, 0.1370a, 0.… (19) | 7 | 1, 2, 3 | Hur många procent är \(6\) av \(24\)? |
| `andelar` | 0.1298a, 0.1298b, 0.1298c, 0.1299a, 0.1299b, 0.1299c, 0.1300a, 0.1300b, 0.1300c, 0.1301a, 0.1301b, 0.1301c (12) | 4 | 1, 2 | \(50\,\%\) av ett tal är \(18\). Vilket är talet? |
| `andelar` | 0.1363a, 0.1363b, 0.1363c, 0.1363d, 0.1364a, 0.1364b, 0.1365, 0.1366a, 0.1366b, 0.1366c, 0.1367 (11) | 5 | 1, 2, 3 | Beräkna \(10\,\%\) av \(80\). |
| `arcusfunktioner` | 4.436, 4.437, 4.438, 4.439, 4.440, 4.441, 4.442 (7) | 7 | 1, 2 | Hur många grader är vinkeln \(v\) i triangeln? Figuren är inte skalenlig. |
| `avrundning` | 0.178, 0.179, 0.718, 0.719, 0.1000, 0.1085, 0.1086 (7) | 7 | 1, 2, 3 | Avrunda 6,748 till en decimal. |
| `avrundning` | 0.180, 0.185, 0.189, 0.717, 0.721, 0.908, 0.1087 (7) | 7 | 1, 2, 3 | Avrunda 12,486 till två decimaler. |
| `avrundning` | 0.183, 0.723, 0.726 (3) | 3 | 1, 2 | Avrunda 8 651 till närmaste tusental. |
| `avrundning` | 0.184, 0.724, 0.725 (3) | 3 | 1, 2 | Avrunda 149,6 till närmaste tiotal. |
| `beroende_handelser` | 5.433, 5.434, 5.435 (3) | 3 | 1 | I en påse finns 4 röda och 6 blå kulor. En röd kula dras och läggs inte tillbaka. Hur stor är sannolikheten a… |
| `beroende_handelser` | 5.436, 5.437, 5.438 (3) | 3 | 1 | I en påse finns 2 röda och 8 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att båda … |
| `beroende_handelser` | 5.439, 5.440, 5.441 (3) | 3 | 2 | I en påse finns 4 röda och 6 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att den f… |
| `beroende_handelser` | 5.442, 5.443, 5.444 (3) | 3 | 2 | I en påse finns 2 röda och 8 blå kulor. Två kulor dras utan återläggning. Hur stor är sannolikheten att det b… |
| `bestamma_linjar_funktion` | 2.489, 2.490, 2.491 (3) | 3 | 1 | Tabellen visar värden för en linjär funktion \(y=kx+m\). Bestäm k och m. x 0 1 2 3 y 3 7 11 15 |
| `brakform` | 0.30, 0.932, 0.943 (3) | 3 | 1, 2 | Skriv 0,125 som ett bråk i enklaste form. |
| `brakform` | 0.1133, 0.1134, 0.1135 (3) | 3 | 2, 3 | Ge ett bråktal som är större än \(\frac{3}{5}\) och mindre än \(\frac{2}{3}\). |
| `brakform` | 0.1373a, 0.1373b, 0.1373c, 0.1373d, 0.1374, 0.1375a, 0.1375b, 0.1375c, 0.1376a, 0.1376b (10) | 4 | 1, 2, 3 | Förkorta \(\frac{6}{8}\) så långt som möjligt. |
| `brakrakning` | 0.300, 0.303, 0.304 (3) | 3 | 2 | Förkorta \(\frac{42}{63}\) så långt som möjligt. |
| `brakrakning` | 0.705, 0.1266a, 0.1266b, 0.1266c, 0.1267a, 0.1267b, 0.1267c, 0.1268a, 0.1268b, 0.1268c, 0.1269a, 0.1269b, 0.1269c, 0.12… (18) | 8 | 1, 2 | Beräkna \(\frac{2}{3}+\frac{1}{6}\). |
| `brakrakning` | 0.707, 0.1272a, 0.1272b, 0.1272c, 0.1273a, 0.1273b, 0.1273c, 0.1274a, 0.1274b, 0.1274c, 0.1276a, 0.1276b, 0.1276c, 0.12… (17) | 7 | 1, 2 | Beräkna \(\frac{5}{6}-\frac{3}{4}\). |
| `brakrakning` | 0.708, 0.1278a, 0.1278b, 0.1278c, 0.1279a, 0.1279b, 0.1279c, 0.1280a, 0.1280b, 0.1280c, 0.1281a, 0.1281b, 0.1281c, 0.12… (14) | 6 | 1, 2 | Beräkna \(\frac{2}{5}\cdot\frac{15}{4}\). |
| `brakrakning` | 0.1103b, 0.1104b, 0.1105b (3) | 3 | 2 | Beräkna och svara med ett förkortat bråk. \[\frac{3}{4}\cdot\frac{2}{7}\] |
| `brakrakning` | 0.1284a, 0.1284b, 0.1284c, 0.1285a, 0.1285b, 0.1285c, 0.1288a, 0.1288b, 0.1288c, 0.1289a, 0.1289b, 0.1289c (12) | 4 | 2 | Beräkna \(\frac{1}{2}\div\frac{1}{4}\). |
| `brakrakning` | 0.1330a, 0.1330b, 0.1330c, 0.1333a, 0.1333b, 0.1335a, 0.1336b (7) | 4 | 1, 2, 3 | Beräkna. \(\frac{1}{5}+\frac{2}{5}\) |
| `brakrakning` | 0.1330d, 0.1331a, 0.1331b, 0.1333c, 0.1335b (5) | 4 | 1, 2, 3 | Beräkna. \(\frac{5}{6}-\frac{3}{8}\) |
| `decimaltal_positionssystem` | 0.696, 0.697, 0.698 (3) | 3 | 1 | Skriv talet som består av 4 ental, 0 tiondelar och 6 hundradelar. |
| `decimaltal_positionssystem` | 0.1088, 0.1089, 0.1090 (3) | 3 | 2 | Skriv talen i storleksordning. Börja med det minsta. \[0{,}7\qquad0{,}07\qquad0{,}707\qquad0{,}77\] |
| `decimaltal_positionssystem` | 0.1127, 0.1128, 0.1129 (3) | 3 | 2 | Vilket alternativ visar rätt storleksordning och förklaring? Börja med det minsta. Räkna inte ut värdena. \(0… |
| `decimaltal_positionssystem` | 0.1343b, 0.1343d, 0.1349b, 0.1352a (4) | 3 | 1, 2, 3 | Beräkna utan räknare. \(7{,}2-4{,}8\) |
| `decimaltal_positionssystem` | 0.1344a, 0.1345a, 0.1345b, 0.1345c, 0.1349c, 0.1350a, 0.1352b (7) | 5 | 1, 2, 3 | Beräkna utan räknare. \(0{,}45\cdot 100\) |
| `decimaltal_positionssystem` | 0.1344b, 0.1346a, 0.1346b, 0.1346c, 0.1349d, 0.1350b, 0.1350c (7) | 4 | 1, 2, 3, 4 | Beräkna utan räknare. \(62{,}5\div 1000\) |
| `ekv_brak` | 1.1348, 1.1359, 1.1364 (3) | 3 | 1 | Lös ekvationen \(\frac{2x}{3}=8\). |
| `ekv_brak` | 1.1570, 1.1573, 1.1600 (3) | 3 | 2 | Förenkla uttrycket. \[\frac{2x}{3}+\frac{x}{6}\] |
| `ekv_brak` | 1.1571, 1.1574, 1.1598, 1.1599, 1.1603 (5) | 5 | 2 | Förenkla uttrycket. \[\frac{3x}{4}-\frac{x}{6}\] |
| `ekv_brak` | 1.1587, 1.1614, 1.1616 (3) | 3 | 2 | Lös ekvationen. \[\frac{2x}{3}-\frac{x}{4}=-5\] |
| `ekv_flera_variabeltermer` | 1.207, 1.1076, 1.1081, 1.1736, 1.1877 (5) | 5 | 2, 3 | Lös ekvationen \(7x-4=3x+20\). |
| `ekv_flera_variabeltermer` | 1.1059, 1.1080, 1.1314 (3) | 3 | 1, 2, 3 | Lös ekvationen \(5x+3=2x+18\). |
| `ekv_flera_variabeltermer` | 1.1631b, 1.1633b, 1.1634a (3) | 3 | 2 | Lös ekvationen. \(7x-4=3x+16\) |
| `ekv_parenteser` | 1.111, 1.1060, 1.1754, 1.1755 (4) | 4 | 1, 2 | Lös ekvationen \(4(x-3)=28\). |
| `ekv_parenteser` | 1.1324, 1.1333, 1.1344, 1.1753 (4) | 4 | 1 | Lös ekvationen \(2(x+3)=14\). |
| `enhetsbyten` | 0.1118a, 0.1119a, 0.1120a (3) | 3 | 2 | Jämför längderna \(0{,}4\,\text{m}\), \(8\,\text{cm}\), \(70\,\text{mm}\), \(1{,}2\,\text{dm}\) och \(5\,\tex… |
| `enhetsbyten` | 0.1118b, 0.1119b, 0.1120b (3) | 3 | 2 | Jämför längderna \(0{,}4\,\text{m}\), \(8\,\text{cm}\), \(70\,\text{mm}\), \(1{,}2\,\text{dm}\) och \(5\,\tex… |
| `faktorisering` | 1.25, 1.31, 1.217, 1.911, 1.912, 1.918, 1.1687 (7) | 7 | 1, 2 | Bryt ut största möjliga faktor ur \(8x+32\). |
| `faktorisering` | 1.94, 1.165, 1.913 (3) | 3 | 1, 2 | Bryt ut största möjliga faktor ur \(14x-35\). |
| `faktorisering` | 1.1685a, 1.1685b, 1.1688a, 1.1691a, 1.1693a, 1.1698a, 1.1700a, 1.1808a (8) | 7 | 1, 2 | Bryt ut största möjliga faktor. \(5x+15\) |
| `faktorisering` | 1.1685c, 1.1689c, 1.1698c (3) | 3 | 3 | Bryt ut största möjliga faktor. \(8x^{2}-12x\) |
| `faktorisering` | 1.1686a, 1.1686b, 1.1689a, 1.1698b (4) | 3 | 1, 2 | Bryt ut största möjliga faktor. \(4x-12\) |
| `funktionsbegreppet` | 2.12a, 2.13a, 2.13b, 2.59a, 2.59b, 2.65a, 2.245a, 2.270a (8) | 6 | 1, 2, 3 | Grafen visar \(y=f(x)\). Bestäm \(f(0)\). |
| `funktionsbegreppet` | 2.13c, 2.14b, 2.65b (3) | 3 | 2 | Grafen visar \(y=f(x)\). Lös \(f(x)=3\). |
| `genomsnittlig_forandring` | 3.498, 3.500, 3.502 (3) | 3 | 1 | Ett värde ökar från 200 till 242 på 2 år. Bestäm den genomsnittliga årliga förändringsfaktorn. |
| `genomsnittlig_forandring` | 3.503, 3.504, 3.506, 3.508 (4) | 4 | 2 | Ett värde ökade från 50 000 till 65 000 på 5 år. Hur stor var den genomsnittliga årliga ökningen i procent? |
| `grafisk_ekvationslosning` | 2.458, 2.459, 2.460 (3) | 3 | 1 | Lös ekvationen \(f(x)=5\) med hjälp av grafen. Den streckade linjen markerar \(y=5\). |
| `grafisk_ekvationslosning` | 2.463, 2.469, 2.470 (3) | 3 | 1 | Lös ekvationen \(f(x)=0\) med hjälp av grafen. |
| `grafisk_ekvationslosning` | 2.464, 2.465, 2.466, 2.467, 2.468 (5) | 5 | 2 | Figuren visar graferna till f och g. Lös ekvationen \(f(x)=g(x)\). |
| `grafisk_ekvationslosning` | 2.471, 2.472, 2.473 (3) | 3 | 2 | Lös ekvationen \(f(x)=3\) med hjälp av grafen. Den streckade linjen är \(y=3\). |
| `index` | 3.455, 3.456, 3.458 (3) | 3 | 1 | Ett prisindex har basåret 2010, där indexet är 100. År 2024 är indexet 118. Hur många procent har priserna ök… |
| `index` | 3.459, 3.460, 3.461, 3.462, 3.463 (5) | 5 | 2 | En vara kostade 250 kr när KPI var 100. Nu är KPI 118. Vad borde varan kosta nu om priset har följt KPI? |
| `index` | 3.464, 3.466, 3.467 (3) | 3 | 2 | Ett index ökade från 120 till 132. Hur många procent var ökningen? |
| `jamfora_modeller` | 2.538, 2.539, 2.540 (3) | 3 | 1, 2 | Två sparplaner startar med 1000 kr. Plan A ökar med 50 kr per år. Plan B ökar med 8 % per år. Beräkna värdet … |
| `komplementhandelse` | 5.449, 5.450, 5.451 (3) | 3 | 1 | Sannolikheten för händelsen A är 0,35. Hur stor är sannolikheten att A inte inträffar? |
| `korrelation` | 5.71, 5.75, 5.77, 5.166 (4) | 4 | 1 | Beskriv korrelationen i punktdiagrammet. |
| `kvadratrotter` | 4.551, 4.554, 4.752 (3) | 3 | 1, 2 | Beräkna \(\sqrt{144}\). |
| `linjara_ekvationer` | 1.41, 1.942, 1.1056, 1.1720 (4) | 4 | 1 | Lös ekvationen \(5x=45\). |
| `linjara_ekvationer` | 1.179, 1.944, 1.1062, 1.1721, 1.1725, 1.1739 (6) | 6 | 1, 2 | Lös ekvationen \(7x+16=51\). |
| `linjara_ekvationer` | 1.268, 1.943, 1.1057 (3) | 3 | 1 | Lös ekvationen \(\frac{x}{4}=7\). |
| `linjara_ekvationer` | 1.945, 1.1058, 1.1531, 1.1625 (4) | 4 | 1, 2, 4 | Lös ekvationen \(5x-3=12\). |
| `linjara_ekvationer` | 1.1724, 1.1726, 1.1733, 1.1737 (4) | 4 | 1 | Vilket tal ska stå i rutan för att likheten ska gälla? \(5{,}12+\square+3{,}38=11{,}70\) |
| `linjara_funktioner` | 2.477, 2.478, 2.479 (3) | 3 | 2 | Bestäm k-värdet och m-värdet för den räta linjen i figuren. |
| `multiplicera_uttryck` | 1.17b, 1.960, 1.961 (3) | 3 | 1 | Förenkla \(9(x+3)\). |
| `negativa_tal` | 0.02a, 0.1302a, 0.1303a, 0.1307a, 0.1309a (5) | 5 | 1 | Beräkna. \(-8+5\) |
| `negativa_tal` | 0.02c, 0.32c, 0.1302c (3) | 3 | 2 | Beräkna. \(-3-7+12\) |
| `negativa_tal` | 0.08a, 0.08c, 0.35a, 0.1302d (4) | 3 | 2, 3 | Beräkna. \(-4-(-7)+2\) |
| `negativa_tal` | 0.32a, 0.35c, 0.1308a (3) | 3 | 2 | Beräkna. \(-1{,}5+0{,}8-0{,}6\) |
| `negativa_tal` | 0.1121, 0.1122, 0.1123 (3) | 3 | 2 | Välj två negativa tal \(a\) och \(b\) så att \(a-b=6\). Svara med \((a;b)\). |
| `negativa_tal` | 0.1302b, 0.1305a, 0.1307b (3) | 3 | 1 | Beräkna. \(3-9\) |
| `potensekvationer` | 3.17a, 3.17b, 3.17c, 3.52a, 3.52b, 3.56a, 3.56b (7) | 3 | 1, 2 | Lös ekvationerna. \(x^4=16\) |
| `potensekvationer` | 3.426, 3.428, 3.432, 3.623 (4) | 4 | 1, 2 | Lös ekvationen \(x^2=49\), där \(x>0\). |
| `potensekvationer` | 3.427, 3.429, 3.431, 3.436, 3.437, 3.438, 3.621 (7) | 7 | 1, 2 | Lös ekvationen \(x^3=125\). |
| `potensekvationer` | 3.430, 3.439, 3.624 (3) | 3 | 2 | Lös ekvationen \(2x^3=54\). |
| `potensfunktioner` | 2.350, 2.352, 2.353 (3) | 3 | 1, 2 | Funktionen \(f\) ges av \(f(x)=2x^{2}\). Beräkna \(f(3)\). |
| `potensfunktioner` | 2.362, 2.363, 2.364, 2.365 (4) | 4 | 2 | En storhet beskrivs av en potensfunktion \(y=Cx^{2}\). x-värdet multipliceras med 2. Med vilken faktor multip… |
| `potensfunktioner` | 2.526, 2.527, 2.607 (3) | 3 | 1 | Beräkna \(f(3)\) då \(f(x)=2x^3\). |
| `prefix` | 0.1097b, 0.1098b, 0.1099b (3) | 3 | 2 | Omvandla \(6{,}2\cdot10^{-2}\,\text{s}\) till ms. |
| `procent` | 3.547, 3.548, 3.549 (3) | 3 | 2 | En månadslön är 34 750 kr före skatt. Efter skatt betalas 25 466 kr ut. Hur många procent av lönen går till s… |
| `proportionalitet_grunder` | 0.1130, 0.1131, 0.1132 (3) | 3 | 2 | En löneökning på 1,5 % motsvarar 300 kr. Hur många kronor skulle en ökning på 4 % av samma lön motsvara? |
| `pythagoras` | 4.73, 4.75, 4.197, 4.198 (4) | 4 | 1 | En rätvinklig triangel har kateterna 5 cm och 12 cm. Bestäm hypotenusan. |
| `pythagoras` | 4.200, 4.203, 4.204 (3) | 3 | 2 | En rätvinklig triangel har hypotenusan 20 cm och en katet 12 cm. Bestäm den andra kateten. |
| `ranta` | 3.514, 3.515, 3.516 (3) | 3 | 1 | Du sätter in 12 000 kr på ett konto med räntan 2,5 % per år. Hur mycket ränta får du efter ett år? |
| `ranta` | 3.518, 3.519, 3.520, 3.521 (4) | 4 | 2 | 10 000 kr sätts in på ett konto med räntan 3 % per år. Räntan läggs till kapitalet varje år. Hur mycket finns… |
| `ranta` | 3.522, 3.523, 3.524 (3) | 3 | 2 | 20 000 kr sätts in till räntan 4 % per år. Hur mycket ränta har insättningen gett totalt efter 3 år? |
| `representationer` | 2.501, 2.502, 2.503 (3) | 3 | 2 | Tabellen visar ett linjärt samband. x 1 2 3 4 y 12 19 26 33 Vilket värde har y när x = 7? |
| `sinus_cosinus_tangens` | 4.423, 4.424, 4.425, 4.426, 4.427 (5) | 5 | 1, 2 | Hur lång är sidan x? Figuren är inte skalenlig. |
| `tal_rakneordning` | 0.156, 0.261, 0.711 (3) | 3 | 1 | Beräkna \(6+3\cdot4\). |
| `tal_rakneordning` | 0.1079a, 0.1080a, 0.1081a (3) | 3 | 1 | Beräkna \[16-3\cdot4\] |
| `tal_rakneordning` | 0.1079b, 0.1080b, 0.1081b (3) | 3 | 2 | Beräkna \[(-4)\cdot(-5)-7\] |
| `tal_rakneordning` | 0.1079c, 0.1080c, 0.1081c (3) | 3 | 2 | Beräkna \[100-11+4\cdot2\] |
| `tal_rakneordning` | 0.1079d, 0.1080d, 0.1081d (3) | 3 | 2 | Beräkna \[\frac{-24}{-6}+(-3)\] |
| `tiopotenser_prefix` | 0.232, 0.233, 0.234, 0.235, 0.413, 0.414, 0.593, 0.594, 0.596, 0.597, 0.598, 0.600, 0.601, 0.1109, 0.1110, 0.1111 (16) | 16 | 2 | Skriv 4 500 i grundpotensform. |
| `tiopotenser_prefix` | 0.237, 0.239, 0.331, 0.333, 0.604, 0.606 (6) | 6 | 1, 2 | Skriv \(3{,}5\cdot10^{-3}\) i vanlig decimalform. |
| `tiopotenser_prefix` | 0.607, 0.609, 0.611 (3) | 3 | 1 | Skriv \(2{,}5\cdot10^{6}\) som ett vanligt tal utan potenser. |
| `tiopotenser_prefix` | 0.608, 0.610, 0.612 (3) | 3 | 1 | Skriv \(4{,}03\cdot10^{-2}\) som ett vanligt tal utan potenser. |
| `upprepade_forandringar` | 3.482, 3.483, 3.485 (3) | 3 | 1 | Ett pris höjs med 10 % två gånger i rad. Vilken är den totala förändringsfaktorn? |
| `upprepade_forandringar` | 3.486, 3.487, 3.488 (3) | 3 | 1 | Ett pris höjs först med 20 % och sänks sedan med 20 %. Med hur många procent har priset totalt minskat? |
| `upprepade_forandringar` | 3.494, 3.495, 3.497 (3) | 3 | 2 | Ett värde ökar med 6 % per år i 3 år. Hur många procent är den totala ökningen? |
| `vektor_absolutbelopp` | 4.493, 4.495, 4.498 (3) | 3 | 1, 2 | Beräkna \(\|\vec v\|\) då \(\vec v=(3,4)\). |
| `vektor_addition_subtraktion` | 4.25, 4.124, 4.483 (3) | 3 | 1 | \(\vec u=(3,-1)\) och \(\vec v=(-2,4)\). Bestäm \(\vec u+\vec v\). |

### Ma2

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `additionsmetoden` | 1.146, 1.175, 1.275 (3) | 3 | 2 | Lös systemet med additionsmetoden. \(\begin{cases}7x+y=31\\3x-y=9\end{cases}\) |
| `andragradsfunktion_graf` | 2.107a, 2.140a, 2.146a (3) | 3 | 2 | Utgå från grafen. Bestäm nollställena. |
| `ekvationssystem_tre_obekanta` | 1.164, 1.289, 1.290 (3) | 3 | 2 | Lös ekvationssystemet. \[\begin{cases}x+y+z=15\\x+y=9\\y+z=11\end{cases}\] |
| `ekvationssystem_tre_obekanta` | 1.167, 1.291, 1.295 (3) | 3 | 2, 3 | Lös ekvationssystemet. \[\begin{cases}x+y+z=9\\2x-y+z=8\\x+2y-z=3\end{cases}\] |
| `enkla_andragradsekvationer` | 2.10a, 2.16a, 2.41a (3) | 3 | 1 | Lös ekvationen. \(x^2=81\) |
| `enkla_andragradsekvationer` | 2.10c, 2.16c, 2.50c (3) | 3 | 2 | Lös ekvationen. \(2x^2=50\) |
| `enkla_andragradsekvationer` | 2.128, 2.532, 6.01, 2.1486, 2.1496, 2.1501 (6) | 6 | 1, 2 | Lös ekvationen \(x^2=49\). |
| `enkla_andragradsekvationer` | 2.129, 2.1136, 2.1493, 2.1502 (4) | 4 | 1, 2 | Lös ekvationen \((x+3)^2=16\). |
| `enkla_andragradsekvationer` | 2.269, 2.551, 2.1492, 2.1494, 2.1507 (5) | 5 | 1, 2 | Lös ekvationen \((x-4)^2=18\). |
| `exponentialekvationer` | 2.14, 2.221, 2.249, 2.379, 2.552, 2.699 (6) | 6 | 1, 2, 3 | Lös ekvationen \(500\cdot1{,}12^x=900\). |
| `exponentialekvationer` | 2.223, 2.279, 2.443 (3) | 3 | 2 | Lös \(2\cdot1{,}15^x=5\). |
| `exponentialekvationer` | 2.542, 2.1237, 2.1240, 2.1243 (4) | 4 | 1, 2 | Lös ekvationen \(2^x=32\). |
| `exponentialekvationer` | 2.576, 2.586, 2.588, 2.611 (4) | 4 | 1 | Lös \(2^x=8\). |
| `exponentialgraf` | 2.1918, 2.1922, 2.1926 (3) | 3 | 2, 3 | Grafen till \(f(x)=C\cdot a^x\) går genom punkterna \((0,\ 2)\) och \((1,\ 3)\). Bestäm \(f(2)\). |
| `faktorisering` | 1.44, 1.1034, 1.1436 (3) | 3 | 1 | Faktorisera \(x^2-25\). |
| `faktorisering` | 1.52a, 1.254, 1.1478 (3) | 3 | 1, 2, 3 | Faktorisera \(12x^2-18x\) så långt som möjligt. |
| `faktorisering` | 1.52b, 1.310, 1.1446, 1.1488 (4) | 4 | 1, 2, 3 | Faktorisera \(9x^2-25\) så långt som möjligt. |
| `faktorisering` | 1.1127, 1.1472, 1.1489 (3) | 3 | 1, 3 | Lös ekvationen \(x^3=25x\). |
| `fran_graf_till_formel` | 2.1423, 2.1428, 2.1440 (3) | 3 | 1, 2 | Figuren visar en parabel. Vilken formel hör till grafen? |
| `funktionsskrivsatt_rep` | 2.255a, 2.420b, 2.430b (3) | 3 | 1 | För funktionen \(f\) gäller att \(f(x)=3x-5\). Bestäm \(f(7)\). |
| `funktionsskrivsatt_rep` | 2.393a, 2.397a, 2.402a, 2.402b, 2.404a, 2.404b, 2.414a, 2.416a, 2.425a, 2.425b, 2.427a, 2.429a, 2.431a, 2.431b, 2.434b,… (17) | 13 | 1, 2 | Bestäm \(f(3)\). |
| `funktionsskrivsatt_rep` | 2.402c, 2.411b, 2.416c, 2.425c, 2.427c, 2.434c, 2.439b (7) | 7 | 1, 2 | Lös \(f(x)=6\). |
| `funktionsskrivsatt_rep` | 2.404c, 2.414c, 2.429b, 2.437c (4) | 4 | 2 | Bestäm alla lösningar till \(f(x)=3\). |
| `funktionsskrivsatt_rep` | 2.414b, 2.416b, 2.427b, 2.434a, 2.437a (5) | 5 | 1 | Bestäm \(f(-2)\). |
| `grafisk_losning_ekvationssystem` | 1.226, 1.303, 1.304 (3) | 3 | 1 | Lös ekvationssystemet genom att läsa av linjernas skärningspunkt. |
| `konjugatregeln` | 1.1117, 1.1290, 1.1294 (3) | 3 | 2 | Beräkna \(2026^2-2024^2\) utan räknare. |
| `konjugatregeln` | 1.1219, 1.1278, 1.1279, 1.1289 (4) | 4 | 1, 2 | Beräkna \(1{,}1\cdot0{,}9\) med hjälp av konjugatregeln. |
| `kordasatsen_biskarningssatsen` | 3.10, 3.20, 3.49, 3.70, 3.89, 3.166 (6) | 6 | 2, 3 | Två kordor skär varandra i punkten \(P\). Bestäm \(x\). |
| `kvadratkomplettering` | 2.449, 2.546, 2.584, 2.1583, 2.1594, 2.1602 (6) | 6 | 1, 2 | Skriv \(x^2+8x+19\) på formen \((x+a)^2+b\). |
| `likformighet` | 3.475, 3.476, 3.2170 (3) | 3 | 3, 4 | Bestäm \(x\). |
| `linjara_representationer` | 1.1048, 1.1529, 1.1530 (3) | 3 | 1 | Tabellen visar ett linjärt samband. \(x\) 0 1 2 3 \(y\) 5 8 11 14 Skriv sambandet på formen \(y=kx+m\). |
| `logaritmbegreppet` | 2.13, 2.181, 2.184, 2.216, 2.1678, 2.1680, 2.1691 (7) | 7 | 1, 2 | Bestäm \(\lg 0{,}0001\). |
| `logaritmbegreppet` | 2.93, 2.214, 2.1687 (3) | 3 | 1 | Bestäm \(10^{\lg 18}\). |
| `logaritmbegreppet` | 2.186, 2.603, 2.1681 (3) | 3 | 1 | Bestäm \(x\) om \(\lg x=3\). |
| `logaritmbegreppet` | 2.262, 2.752, 2.1693 (3) | 3 | 1, 2, 3 | Lös ekvationen \(\lg x=2\). |
| `logaritmbegreppet` | 2.1097, 2.1683, 2.1689, 2.1692 (4) | 4 | 1, 2 | Lös ekvationen \(10^x=500\). |
| `logaritmlagar` | 2.94, 2.602, 2.1294 (3) | 3 | 1 | Beräkna \(\lg20+\lg5\) utan räknare. |
| `losningsformel_andragrad` | 2.257, 2.1019, 2.1873 (3) | 3 | 1, 2 | Lös ekvationen \(x^2-5x-24=0\). |
| `losningsformel_andragrad` | 2.766, 2.1878, 2.1890 (3) | 3 | 1, 2 | Lös ekvationen \(x^2+6x+5=0\). |
| `potensekvationer` | 2.231, 2.350, 2.1811 (3) | 3 | 1, 2 | Lös ekvationen \((x-2)^3=64\). |
| `potensekvationer` | 2.234, 2.252, 2.700 (3) | 3 | 1, 2 | Lös \(4x^2=49\). |
| `potensekvationer` | 2.236, 2.1818, 2.1819, 2.1820 (4) | 4 | 2 | Lös ekvationen \(3x^4=48\). |
| `potensekvationer` | 2.543, 2.1149, 2.1806, 2.1807, 2.1808, 2.1810, 2.1817 (7) | 7 | 1, 2 | Lös ekvationen \(x^3=125\). |
| `potensekvationer` | 2.1153, 2.1154, 2.1255, 2.1814 (4) | 4 | 1, 2, 3 | Lös ekvationen \(x^{1/2}=6\). |
| `potensfunktioner` | 2.352, 2.464a, 2.573, 2.1174, 2.1710 (5) | 5 | 1 | För funktionen \(f\) gäller att \(f(x)=3x^2\). Bestäm \(f(4)\). |
| `potensfunktioner` | 2.1182, 2.1729, 2.1732, 2.1738 (4) | 4 | 2, 3, 4 | En potensfunktion \(y=ax^n\) går genom punkterna \((2,\ 24)\) och \((4,\ 192)\). Bestäm \(a\) och \(n\). |
| `rotekvationer` | 2.251, 2.697, 2.1124 (3) | 3 | 3 | Lös ekvationen \(\sqrt{x+5}=x-1\). |

### Ma3c

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `absolutbelopp` | 1.20, 1.25, 1.30 (3) | 3 | 1, 2 | Lös ekvationen \[\|x-3\|=5.\] |
| `absolutbelopp` | 1.90, 1.236, 1.996 (3) | 3 | 2, 3 | Lös ekvationen \(\|2x-6\|=10\). |
| `andraderivatan` | 2.85, 2.90, 2.95, 2.100, 2.105, 2.110, 2.115, 2.120 (8) | 8 | 2, 4 | Figuren visar grafen till \(f\). a) Bestäm ungefär var \(f^{\prime}(x)=0\). b) Ange, inom det visade området,… |
| `areasatsen` | 4.436, 4.450, 4.451 (3) | 3 | 1, 2 | Två sidor i en triangel är 6 cm och 4 cm och vinkeln mellan dem är \(90^\circ\). Bestäm arean. |
| `areasatsen` | 4.438, 4.462, 4.467 (3) | 3 | 2 | Två sidor i en triangel är 8 cm och 5 cm och vinkeln mellan dem är \(50^\circ\). Bestäm triangelns area. |
| `begreppet_derivata` | 2.1794, 2.1800, 2.1807 (3) | 3 | 1, 2 | Figuren visar grafen till \(f\) och tangenten i punkten \(P\), där \(x=2\). Bestäm \(f^{\prime}(2)\). |
| `begreppet_derivata` | 3.841, 3.939, 3.941 (3) | 3 | 2 | En rörelse beskrivs av \(s(t)=3t^2+t+2\) meter. Bestäm hastigheten vid \(t=2\) s. |
| `begreppet_derivata` | 3.952, 3.989, 2.763 (3) | 3 | 2 | Temperaturen i en ugn är \(T(t)=20+4t-0{,}5t^2\) °C efter \(t\) minuter. Hur snabbt ökar temperaturen när \(t… |
| `begreppet_derivata` | 3.953, 3.987, 3.1105 (3) | 3 | 2 | En tank töms. Vattenvolymen är \(V(t)=500-3t^2\) liter efter \(t\) minuter. Med vilken hastighet minskar voly… |
| `begreppet_derivata` | 3.954, 3.983, 3.986 (3) | 3 | 2 | En rörelse beskrivs av \(s(t)=t^2+2t+2\) meter. Bestäm hastigheten vid \(t=2\) s. |
| `cosinussatsen` | 4.02, 4.111, 4.115 (3) | 3 | 2 | I triangeln är två sidor 7 cm och 9 cm och vinkeln mellan dem är \(48^\circ\). Bestäm den tredje sidan. |
| `cosinussatsen` | 4.446, 4.447, 4.461, 4.464 (4) | 4 | 1, 2 | Två sidor i en triangel är 6 cm och 8 cm. Vinkeln mellan dem är \(90^\circ\). Bestäm den tredje sidan med cos… |
| `derivata_a_x` | 2.28, 2.32, 2.36, 2.40 (4) | 4 | 2 | Skriv om \(f(x)=3\cdot 2^x\) på formen \(f(x)=3e^{kx}\). Bestäm \(k\). |
| `derivata_a_x` | 2.84, 2.89, 2.94, 2.99 (4) | 4 | 1 | Derivera \(f(x)=3 \cdot 2^{x}\). |
| `derivata_a_x` | 2.1410, 2.1421, 2.1666 (3) | 3 | 1 | Derivera \(f(x)=6^x\). |
| `derivata_a_x` | 2.1413, 2.1423, 2.1677 (3) | 3 | 1, 2 | För funktionen \(f\) gäller att \(f(x)=8^x\). Bestäm \(f^{\prime}(0)\) exakt. |
| `derivata_polynom` | 2.1570, 2.1576, 2.1859 (3) | 3 | 1 | För funktionen \(f\) gäller att \(f(x)=x^2-6x\). Lös ekvationen \(f^{\prime}(x)=0\). |
| `derivata_potens` | 2.66, 2.70, 2.78 (3) | 3 | 2 | Derivera \[f(x)=3 x^{4} - 2 x^{3} + 2 x^{2} - 5 x + 3.\] |
| `deriveringsregler` | 2.582, 3.849, 2.769 (3) | 3 | 2 | Bestäm \(f'(1)\) då \(f(x)=2x^4\). |
| `enhetscirkeln` | 4.06a, 4.11a, 4.16a (3) | 3 | 2 | Figuren visar en punkt \(P\) på enhetscirkeln. Bestäm exakt \(\cos 120^\circ\), |
| `enhetscirkeln` | 4.06b, 4.11b, 4.16b (3) | 3 | 2 | Figuren visar en punkt \(P\) på enhetscirkeln. Bestäm exakt \(\sin 120^\circ\). |
| `enhetscirkeln` | 4.141, 4.144, 4.147, 4.150 (4) | 4 | 2 | Figuren visar vinkeln \(150^\circ\) i enhetscirkeln. Bestäm exakt \(\cos 150^\circ\) och \(\sin 150^\circ\). |
| `enhetscirkeln` | 4.209a, 4.210b, 4.211a, 4.215a (4) | 4 | 1, 2 | Figuren visar en enhetscirkel där en punkt och vinkeln \(40^\circ\) är markerade. Bestäm \(\sin 40^\circ\) me… |
| `enhetscirkeln` | 4.209b, 4.210a, 4.211b, 4.215b (4) | 4 | 1, 2 | Figuren visar en enhetscirkel där en punkt och vinkeln \(40^\circ\) är markerade. Bestäm \(\cos 220^\circ\) m… |
| `enhetscirkeln` | 4.276, 4.277, 4.278, 4.279 (4) | 4 | 2 | Figuren visar en punkt på enhetscirkeln. Bestäm \(\cos 30^\circ\) och \(\sin 30^\circ\). |
| `extrempunkter` | 3.829, 3.881, 3.915 (3) | 3 | 2 | Derivatan är \(f'(x)=(x-2)(x-9)\). Hur många nollställen har derivatan? |
| `extrempunkter` | 3.835, 3.854, 3.866 (3) | 3 | 2 | Derivatan är \(f'(x)=(x+6)(x-2)\). Hur många nollställen har derivatan? |
| `extrempunkter` | 3.837, 3.844, 3.873 (3) | 3 | 2 | Derivatan är \(f'(x)=(x+9)(x+3)\). Hur många nollställen har derivatan? |
| `extrempunkter` | 3.840, 3.925, 3.1056 (3) | 3 | 2 | Funktionen \(f\) har derivatan \(f'(x)=(x+6)(x-7)\). Bestäm x-koordinaten för funktionens lokala maximipunkt. |
| `extrempunkter` | 3.843, 3.931, 3.975, 2.775, 3.1102 (5) | 5 | 2 | Funktionen \(f\) har derivatan \(f'(x)=(x-5)(x-7)\). Bestäm x-koordinaten för funktionens lokala minimipunkt. |
| `extrempunkter` | 3.853, 3.979, 3.1112 (3) | 3 | 2 | För en funktion \(f\) gäller \(f'(x)=(x+5)^2\). Vilken sorts punkt har grafen där \(x=-5\)? |
| `extrempunkter` | 3.865, 3.889, 3.981 (3) | 3 | 3 | För en funktion \(f\) gäller \(f'(x)=(x-2)^2(x-4)\). Hur många lokala extrempunkter har \(f\)? |
| `extrempunkter` | 3.872, 3.1000, 3.1111 (3) | 3 | 2 | Funktionen \(f\) har derivatan \(f'(x)=(x-2)(x-7)\). För vilka x är \(f\) avtagande? |
| `extrempunkter` | 3.877, 3.888, 3.971, 3.980, 3.1055 (5) | 5 | 3 | Vattennivån i en damm under ett dygn beskrivs av \(h(t)\), där \(t\) är tiden i timmar. Nivåns förändringshas… |
| `extrempunkter` | 3.880, 3.970, 3.974, 3.1086 (4) | 4 | 1 | För en funktion gäller \(f'(x)=3(x+4)\). Har \(f\) ett lokalt maximum eller ett lokalt minimum där \(x=-4\)? |
| `extrempunkter` | 3.924, 3.976, 2.778, 2.779 (4) | 4 | 3 | Funktionen \(g\) har derivatan \(g'(x)=-(x+5)(x-3)\). Bestäm x-koordinaten för funktionens lokala minimipunkt. |
| `extrempunkter` | 3.1310, 3.1313, 3.1319 (3) | 3 | 2, 3 | Gör en teckentabell för \(f'(x)\) och \(f(x)\) när \(f(x)=x^4-8x^2\). |
| `extremvarde_modellering` | 3.868, 3.879, 3.883, 3.933, 3.935 (5) | 5 | 2 | En rektangel har omkretsen \(40\) cm. Om ena sidan är \(x\) cm blir den andra \(20-x\) cm. Vilket x-värde ger… |
| `extremvarde_modellering` | 3.885, 3.911, 3.1065 (3) | 3 | 3 | En rektangulär hage ska byggas mot en vägg. Väggen ersätter en långsida, och 80 m stängsel räcker till de tre… |
| `forkorta_rationella` | 1.1078a, 1.1081a, 1.1084a (3) | 3 | 2 | Förkorta så långt som möjligt. \(\dfrac{x^2-9}{x+3}\) |
| `forkorta_rationella` | 1.1078c, 1.1081c, 1.1084c (3) | 3 | 3 | Förkorta så långt som möjligt. \(\dfrac{2x^2-6x}{x^2-6x+9}\) |
| `forkorta_rationella` | 1.1079a, 1.1082a, 1.1085a (3) | 3 | 2 | Förenkla uttrycken genom att förkorta. \(\dfrac{x^2-16}{x+4}\) |
| `forkorta_rationella` | 1.1079c, 1.1082c, 1.1085c (3) | 3 | 3 | Förenkla uttrycken genom att förkorta. \(\dfrac{3x^2-15x}{x^2-10x+25}\) |
| `geometriska_summor` | 4.05, 4.10, 4.15 (3) | 3 | 2 | Beräkna den geometriska summan \[3+6+12+\cdots\] med totalt 6 termer och kvoten \(k=2\). |
| `geometriska_summor` | 4.223, 4.224, 4.297 (3) | 3 | 2 | En geometrisk summa har första termen \(a=2000\), kvoten \(k=1{,}05\) och \(n=6\) termer. Bestäm summan. |
| `geometriska_summor` | 4.433, 4.441, 4.456 (3) | 3 | 1 | Beräkna summan av de tre första termerna i följden \(2, 4, 8,\ldots\). |
| `integral_area` | 3.950, 3.998, 3.1103 (3) | 3 | 2 | Beräkna \(\int_1^3 3x^2\,dx\). |
| `integral_tillampningar` | 3.902, 3.903, 3.1023 (3) | 3 | 1 | Ett flöde är konstant 2 liter/minut under 4 minuter. Hur många liter har passerat totalt? |
| `integral_tillampningar` | 3.904, 3.1041, 3.1051 (3) | 3 | 2 | Ett flöde beskrivs av \(q(t)=t+1\) liter/minut för \(0\le t\le 2\). Hur många liter passerar under tiden? |
| `integral_tillampningar` | 3.1024, 3.1037, 3.1047 (3) | 3 | 2 | Ett flöde beskrivs av \(q(t)=2t+2\) liter/minut för \(0\le t\le 2\). Hur många liter passerar under tiden? |
| `integral_tillampningar` | 3.1036, 3.1095, 3.1118 (3) | 3 | 2 | Ett flöde ökar med tiden och är \(q(t)=2t+1\) liter/minut. Hur många liter passerar under de första 4 minuter… |
| `integral_tillampningar` | 3.1040, 3.1096, 3.1107 (3) | 3 | 2 | En slang ger först 3 liter/minut i 5 minuter och sedan 1 liter/minut i 4 minuter. Hur många liter har runnit … |
| `integralberakning` | 3.833, 3.958, 3.991, 3.993 (4) | 4 | 1 | Beräkna \(\int_0^9 12\,dx\). |
| `integralberakning` | 3.839, 3.946, 3.1028 (3) | 3 | 2 | Beräkna \(\int_0^4(2x+3)\,dx\). |
| `integralberakning` | 3.886, 3.942, 3.964 (3) | 3 | 2 | Beräkna \(\int_1^2 3x^2\,dx\). |
| `integralberakning` | 3.887, 3.959, 3.994 (3) | 3 | 2 | Beräkna \(\int_0^8 7x\,dx\). |
| `integralberakning` | 3.890, 3.1054, 3.1109 (3) | 3 | 2 | Beräkna \(\int_0^4 (-2)\,dx\) och förklara varför svaret blir negativt. |
| `integralberakning` | 3.900, 3.962, 3.1021, 3.1060 (4) | 4 | 2 | Bestäm den övre gränsen \(b\) så att \(\int_0^b 3\,dx=24\). |
| `integralberakning` | 3.943, 3.963, 3.1031 (3) | 3 | 2 | Bestäm \(\int_{-4}^{4} 3x\,dx\) utan att beräkna någon primitiv funktion. |
| `integralberakning` | 3.947, 3.1043, 3.1116 (3) | 3 | 2 | Bestäm \(\int_{-3}^{0} 2x\,dx\). |
| `naturliga_logaritmer` | 2.44, 2.48, 2.52 (3) | 3 | 2 | Lös ekvationen \[2e^{0{,}4x}=7.\] |
| `naturliga_logaritmer` | 2.114, 2.119, 2.124, 2.139 (4) | 4 | 1, 2 | Lös ekvationen \(2^x=16\). |
| `polynomfunktioner` | 1.1064a, 1.1066a, 1.1069a (3) | 3 | 2 | En andragradsfunktion har nollställena \(x=-2\) och \(x=3\), och koefficienten framför \(x^2\) är 1. Bestäm \… |
| `primitiva` | 3.100, 3.112, 3.357 (3) | 3 | 2 | Bestäm alla primitiva funktioner till \[f(x)=5 x^{3} - 3 x + 2.\] |
| `primitiva_villkor` | 3.832, 3.861, 3.1074 (3) | 3 | 2 | Funktionen \(F\) är en primitiv funktion till \(f(x)=2x\) och \(F(0)=1\). Bestäm \(F(1)\). |
| `rakna_rationella` | 1.1092a, 1.1093a, 1.1094a, 1.1095a, 1.1096a, 1.1097a, 1.1098a, 1.1099a (8) | 8 | 2 | Förenkla \(\dfrac{x^2-9}{x+2}\cdot\dfrac{x+2}{x-3}\) |
| `rakna_rationella` | 1.1092b, 1.1093b, 1.1094b, 1.1095b, 1.1096b, 1.1097b, 1.1098b, 1.1099b (8) | 8 | 2 | Förenkla \(\dfrac{x^2-16}{x+1}\div\dfrac{x-4}{x+1}\) |
| `rakna_rationella` | 1.1092c, 1.1094c, 1.1097c, 1.1099c (4) | 4 | 3 | Skriv som ett enda bråk: \(\dfrac{2}{x-1}+\dfrac{3}{x+2}\) |
| `rakna_rationella` | 1.1093c, 1.1096c, 1.1098c (3) | 3 | 3 | Skriv som ett enda bråk: \(\dfrac{1}{x-2}+\dfrac{4}{x-1}\) |
| `rationella_ekvationer` | 1.509, 1.557, 1.558 (3) | 3 | 1, 2 | För funktionen \(K\) gäller att \(K(x)=\frac{20}{x+2}\). Bestäm \(K(2)\). |
| `sinussatsen_tva_fall` | 4.498, 4.499, 4.500, 4.501 (4) | 4 | 2 | I en triangel är \(A=30^\circ\), \(b=8\) och \(a=5\), där sidan \(a\) står mitt emot vinkeln \(A\). Hur många… |
| `storsta_minsta` | 3.845, 3.848, 3.867 (3) | 3 | 1 | För funktionen \(f\) gäller att \(f(x)=-(x-18)^2+5\). Vid vilket x-värde får funktionen sitt största värde? |
| `storsta_minsta` | 3.878, 3.905, 3.932, 3.936, 3.1053 (5) | 5 | 1 | För funktionen \(f\) gäller att \(f(x)=-(x-4)^2+5\). Vilket är funktionens största värde? |
| `storsta_minsta` | 3.893, 3.919, 3.920 (3) | 3 | 1, 2 | För funktionen \(f\) gäller att \(f(x)=(x-2)^2+6\). Vid vilket x-värde får funktionen sitt minsta värde? |
| `storsta_minsta` | 3.894, 3.916, 3.1025, 3.1113 (4) | 4 | 2 | Ange värdemängden till \(f(x)=-(x-6)^2+7\). |
| `storsta_minsta` | 3.908, 3.934, 3.937 (3) | 3 | 2 | Bestäm det x-värde där \(f(x)=-x^2+4x-1\) har sitt största värde. |
| `storsta_minsta` | 3.910, 3.938, 3.1075 (3) | 3 | 3 | Funktionen \(f(x)=-(x-6)^2+8\) används bara för \(1\le x\le4\). Bestäm funktionens största värde i intervalle… |
| `talet_e` | 2.581, 2.746, 2.747 (3) | 3 | 2 | Bestäm \(f'(0)\) då \(f(x)=6e^{4x}\). |
| `tangenter` | 2.580, 3.857, 2.756 (3) | 3 | 2 | För funktionen \(f\) gäller att \(f(x)=4x^2+7\). Bestäm tangentens riktningskoefficient vid \(x=3\). |
| `tangenter` | 2.706, 3.856, 3.860 (3) | 3 | 2 | Vi drar en tangent till kurvan \(y=3x^2-1\) i den punkt där \(x=5\). Tangentens ekvation kan skrivas \(y=kx+m… |
| `tangenter` | 3.855, 3.859, 3.869 (3) | 3 | 2 | Vi drar en tangent till kurvan \(y=4x^2-3\) i den punkt där \(x=-2\). Tangentens ekvation kan skrivas \(y=kx+… |
| `tangenter` | 3.871, 3.1089, 3.1093 (3) | 3 | 2 | Bestäm tangentens ekvation till \(f(x)=x^2+1\) i punkten där \(x=2\). Ange \(k\) och \(m\) i \(y=kx+m\). |
| `tangenter` | 3.1035, 3.1066, 3.1067 (3) | 3 | 1, 2 | Vi drar en tangent till kurvan \(y=4x^2+4\) i den punkt där \(x=0\). Tangentens ekvation kan skrivas \(y=kx+m… |
| `trig_ekvationer` | 4.46, 4.893, 4.904 (3) | 3 | 1, 2 | Lös ekvationen \(\cos x=0\) för \(0^\circ\le x\lt360^\circ\). |
| `trig_ekvationer` | 4.668, 4.681, 4.691 (3) | 3 | 1, 2, 3 | Lös ekvationen \(\sin x=1\) för \(0^\circ\le x\lt360^\circ\). |
| `trig_ratvinkliga` | 4.434, 4.442, 4.470 (3) | 3 | 1, 2 | Bestäm det exakta värdet av \(\sin 90^\circ\). |
| `trig_ratvinkliga` | 4.466, 4.469, 4.471 (3) | 3 | 1, 2 | Bestäm det exakta värdet av \(\cos 0^\circ\). |

### Ma4

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `additionsformler` | 1.38a, 1.38c, 1.39b, 1.39c, 1.49a (5) | 3 | 2 | Bestäm exakt med additions- eller subtraktionsformler. \(\sin75^\circ\) |
| `additionsformler` | 1.38b, 1.38d, 1.39a, 1.39d, 1.49b, 1.49c (6) | 3 | 2 | Bestäm exakt med additions- eller subtraktionsformler. \(\cos75^\circ\) |
| `derivata_sammansatta` | 2.92a, 2.56a, 2.255c (3) | 3 | 1 | Derivera. \(\sin(4x)\) |
| `derivatan_sin_cos` | 2.38a, 2.127a, 2.151a (3) | 3 | 1 | Derivera. \(4\sin x\) |
| `ekvationen_zn` | 4.156, 4.158, 4.160 (3) | 3 | 1 | Ange en icke-reell rot till ekvationen \[z^8=1.\] |
| `enhetscirkeln_trianglar` | 1.05a, 1.05d, 1.08b, 1.08c, 1.112c, 1.140a (6) | 4 | 1, 2 | Bestäm exakt. \(\sin 30^\circ\) |
| `enhetscirkeln_trianglar` | 1.05b, 1.08a, 1.08d, 1.12a, 1.12b, 1.12d, 1.95a, 1.112d, 1.140b (9) | 6 | 1, 2 | Bestäm exakt. \(\cos 120^\circ\) |
| `enhetscirkeln_trianglar` | 1.05c, 1.12c, 1.95c, 1.112a, 1.112b, 1.140c (6) | 5 | 1, 2 | Bestäm exakt. \(\tan 225^\circ\) |
| `enhetscirkeln_trianglar` | 1.281a, 1.285a, 1.313a, 1.313d, 1.323a, 1.323b (6) | 4 | 2 | Bestäm exakt. \(\sin(210^\circ)\) |
| `enhetscirkeln_trianglar` | 1.281b, 1.285b, 1.285d, 1.313b, 1.323d (5) | 4 | 1, 2 | Bestäm exakt. \(\cos(210^\circ)\) |
| `enhetscirkeln_trianglar` | 1.285c, 1.313c, 1.323c (3) | 3 | 2 | Bestäm exakt. \(\tan(315^\circ)\) |
| `enhetscirkeln_trianglar` | 1.429, 1.431, 1.434 (3) | 3 | 2 | Bestäm exakt värdet av \(\sin 150^\circ\). |
| `enhetscirkeln_trianglar` | 1.430, 1.433, 1.435 (3) | 3 | 2 | Bestäm exakt värdet av \(\cos 210^\circ\). |
| `exp_log_derivata` | 2.13a, 2.113b, 2.191d (3) | 3 | 1 | Derivera. \(\ln(2x)\) |
| `exp_log_derivata` | 2.27a, 2.191c, 2.215a (3) | 3 | 1 | Derivera. \(e^{5x}\) |
| `imaginara_tal` | 4.01b, 4.57a, 4.57b, 4.57c, 4.57d, 4.71b, 4.71c, 4.71d, 4.185a, 4.185b, 4.185c, 4.185d, 4.273a, 4.273b, 4.273c, 4.273d (16) | 5 | 2 | Beräkna. \(i^{19}\) |
| `imaginara_tal` | 4.02a, 4.02b, 4.02c, 4.02d, 4.23a, 4.23b, 4.23c, 4.23d, 4.26a, 4.26b, 4.26c, 4.135a, 4.135b (13) | 4 | 2 | Förenkla. \(i^{18}\) |
| `integraler_primitiva` | 3.09d, 3.72d, 3.82d, 3.115d (4) | 4 | 1 | Bestäm en primitiv funktion. \(p(x)=1/x\) för \(x>0\) |
| `integraler_primitiva` | 3.167b, 3.170c, 3.171c (3) | 3 | 1 | Bestäm en primitiv funktion till funktionen. \(5e^x\) |
| `integraler_primitiva` | 3.168b, 3.172b, 3.176b (3) | 3 | 2 | Bestäm en primitiv funktion till funktionen. \(e^{3x}\) |
| `konjugat_raknesatt` | 4.122a, 4.123a, 4.287a (3) | 3 | 1 | Beräkna och skriv svaret på formen \(a+bi\). \((5-3i)+(2+7i)\) |
| `konjugat_raknesatt` | 4.240, 4.241, 4.243, 4.246 (4) | 4 | 2 | Beräkna och skriv svaret på formen \(a+bi\): \[\frac{4+2i}{2-1i}.\] |
| `radianbegreppet` | 1.27a, 1.27b, 1.171c, 1.171d, 1.286a, 1.286b, 2.588a (7) | 4 | 1 | Omvandla mellan grader och radianer. Omvandla \(30^\circ\) till radianer. |
| `radianbegreppet` | 1.259, 1.260, 1.261, 1.262, 1.592, 1.594 (6) | 6 | 1 | Skriv \(15^\circ\) i radianer. |
| `skivmetoden` | 3.155, 3.152, 3.151 (3) | 3 | 3 | Ett område i första kvadranten begränsas av kurvan \(y=x^4\), linjen \(y=2\) och y-axeln. Området roteras kri… |
| `skivmetoden` | 3.430, 3.432, 3.433 (3) | 3 | 1 | Området under \(y=2x\) mellan x=0 och x=1 roteras kring x-axeln. Bestäm volymen. |

### Ma5

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `binomialsatsen` | 1.533, 1.534, 1.535 (3) | 3 | 1, 2 | Utveckla \(\left(x + 1\right)^{2}\). |
| `delbarhet_primtal` | 2.79, 2.157, 2.209 (3) | 3 | 2 | Skriv 360 som en produkt av primtal. Du får använda potenser eller upprepa faktorerna. |
| `delbarhet_primtal` | 2.164, 2.517, 2.549, 2.584 (4) | 4 | 3, 4 | Hur många positiva delare har talet 720? |
| `delbarhet_primtal` | 2.511, 2.512, 2.513 (3) | 3 | 1 | Är 711 delbart med 3? Motivera ditt svar. |
| `forandringshastigheter` | 3.246, 3.247, 3.248 (3) | 3 | 1 | Radien i en cirkel är 60 cm och ökar med 30 cm/s. Hur snabbt ökar arean just då? |
| `forandringshastigheter` | 3.252, 3.253, 3.254 (3) | 3 | 1 | Sidan i en kub är 3 cm och ökar med 4 cm/s. Hur snabbt ökar volymen? |
| `gemensamma_faktorer` | 2.61, 2.80, 2.207 (3) | 3 | 1, 2 | Bestäm \(\mathrm{sgd}(84,126)\). |
| `homogena_andra` | 4.74, 4.75, 4.99, 4.77 (4) | 4 | 1, 2 | Lös \(y''+5y'+6y=0\). |
| `inledning_talfoljder` | 2.107, 2.154, 2.189 (3) | 3 | 1, 2, 3 | Beräkna \[\sum_{k=1}^{20}(4k-3).\] |
| `inledning_talfoljder` | 2.405, 2.415, 2.430 (3) | 3 | 2 | Beräkna \(\sum_{k=1}^{6}(2+2(k-1))\). |
| `kombinatorik_sannolikhet` | 1.548, 1.549, 1.550, 1.552 (4) | 4 | 1, 2 | Ett rättvist mynt kastas 4 gånger. Bestäm sannolikheten för exakt 4 kronor. |
| `kombinatorik_sannolikhet` | 1.560, 1.561, 1.562 (3) | 3 | 3 | En grupp har 8 personer, varav 3 tillhör grupp A. 2 personer väljs slumpmässigt utan återläggning. Bestäm san… |
| `kongruens` | 2.30, 2.121, 2.561, 2.562 (4) | 4 | 2, 3 | Bestäm slutsiffran i \(7^{2026}\). |
| `kongruens` | 2.195, 2.557, 2.558 (3) | 3 | 1 | Bestäm resten när 347 divideras med 12. |
| `kongruens` | 2.197, 2.318, 2.319, 2.320, 2.567 (5) | 5 | 2 | Bestäm resten när \(17^2\) divideras med 5. |
| `kongruens` | 2.387, 2.93, 2.559, 2.560 (4) | 4 | 2, 3 | Bestäm resten när \(2^{20}\) divideras med 7. |
| `kongruens` | 2.525, 2.526, 2.527, 2.528 (4) | 4 | 1 | Bestäm den minsta icke-negativa resten då 38 divideras med 7. |
| `linjar_approximation` | 3.192, 3.196, 3.99 (3) | 3 | 2 | Använd linjär approximation kring \(x=49\) för att uppskatta \(\sqrt{49{,}4}\). |
| `talbaser` | 2.63, 2.83, 2.85, 2.116 (4) | 4 | 1, 2 | Omvandla \(101101_2\) till bas tio. |
| `talbaser` | 2.350, 2.355, 2.365 (3) | 3 | 1, 2 | Skriv talet 20 i bas 2. |
| `talbaser` | 2.351, 2.356, 2.366 (3) | 3 | 1 | Omvandla \((210)_4\) till bas tio. |
| `venndiagram` | 1.308, 1.318, 1.333 (3) | 3 | 2 | Två ändliga mängder har \(\|A\|=18\), \(\|B\|=15\) och \(\|A\cap B\|=4\). Bestäm \(\|A\cup B\|\). |
| `venndiagram` | 1.309, 1.319, 1.334 (3) | 3 | 2 | I en grupp med 43 personer tillhör 21 mängden \(A\), 20 mängden \(B\) och 6 båda. Hur många tillhör varken \(… |
| `venndiagram` | 1.310, 1.320, 1.330 (3) | 3 | 2 | För två mängder gäller \(\|A\|=24\) och \(\|A\cap B\|=8\). Hur många element ligger i \(A\) men inte i \(B\)? |
| `venndiagram` | 1.336, 1.348, 1.360 (3) | 3 | 3 | I en grupp på 84 personer tillhör 46 mängden \(A\) och 40 mängden \(B\). 11 personer tillhör ingen av mängder… |
| `venndiagram` | 1.337, 1.349, 1.367 (3) | 3 | 3 | \(\|A\|=37\), \(\|B\|=35\) och \(\|A\cap B\|=10\). Hur många element ligger i exakt en av mängderna? |
| `venndiagram` | 1.338, 1.350, 1.368 (3) | 3 | 4 | Tre grupper har storlekarna 57, 54 och 51. Parvisa snitt har storlekarna 21, 17 och 19, och 5 personer finns … |
| `venndiagram` | 1.339, 1.351, 1.369 (3) | 3 | 4 | För tre mängder gäller \(\|A\|=58\), \(\|B\|=56\), \(\|C\|=44\), \(\|A\cap B\|=22\), \(\|A\cap C\|=14\), \(\|B\cap C\|=20… |

### Fy1

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `aktivitet` | 9.122, 9.132, 9.255 (3) | 3 | 1 | Hur många procent av den ursprungliga mängden radioaktiva kärnor återstår efter 3 halveringstider? |
| `aktivitet` | 9.144, 9.147, 9.149 (3) | 3 | 3 | Ett prov innehåller två radioaktiva ämnen. Från början ger det ena aktiviteten 1000 Bq och det andra 500 Bq. … |
| `kopplingar` | 8.193, 8.183, 8.184 (3) | 3 | 1 | En apparat ansluts till 12 V och drar 2,0 A. Vilken effekt har den? |
| `nuklider` | 9.224, 9.228, 9.388b (3) | 3 | 1 | En kärna har bindningsenergin 127,6 MeV. Bestäm massdefekten i u. |
| `straldoser` | 9.160, 9.172, 9.177 (3) | 3 | 1 | En vävnad får den absorberade dosen 0,23 mGy från alfastrålning. Bestäm den ekvivalenta dosen i mSv. |
| `straldoser` | 9.165, 9.179, 9.259 (3) | 3 | 1 | Dosen per timme är 20 µSv. Hur stor dos får en person på 3 timmar? |
| `straldoser` | 9.169, 9.171, 9.175 (3) | 3 | 2 | En liten strålkälla ger 100 µSv per timme på avståndet 1 m. Dosen per timme avtar med avståndet i kvadrat. Hu… |

### Fy2

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `em_vagor` | 4.334, 4.335, 4.336 (3) | 3 | 1 | En elektromagnetisk våg har frekvensen \(1{,}00\cdot10^{8}\,\mathrm{Hz}\). Bestäm våglängden i vakuum. |
| `exoplaneter` | 5.327, 5.328, 5.329 (3) | 3 | 1, 2 | Vid en transit minskar en stjärnas ljusstyrka med 1,0 %. Antag att planeten passerar framför en jämnt lysande… |
| `induktion` | 3.130, 3.131, 3.132 (3) | 3 | 1 | Magnetflödet genom en spole med 250 varv ändras med \(3{,}0\cdot10^{-4}\,\mathrm{Wb}\) på 0,040 s. Bestäm den… |
| `ljus_partikelstrom` | 4.72, 4.73, 4.339, 4.341 (4) | 4 | 2 | En foton har våglängden 450 nm. Bestäm fotonens energi i eV. |
| `orsted` | 3.123, 3.124, 3.125 (3) | 3 | 1 | En lång rak ledare leder strömmen 8 A. Bestäm magnetfältets storlek på avståndet 4 cm från ledaren. |
| `staende_vagor` | 2.189, 2.190, 2.191 (3) | 3 | 2 | En sträng med längden 1,2 m är fast i båda ändar. Våghastigheten är 36 m/s. Bestäm frekvensen för den 4:e har… |
| `straloptik` | 4.344, 4.345, 4.346 (3) | 3 | 1 | Ljus går från ett medium med brytningsindex 1,0 till ett medium med brytningsindex 1,5. Infallsvinkeln är 30°… |
| `temperaturstralning` | 4.349, 4.350, 4.351 (3) | 3 | 1 | En kropp kan approximeras som en svartkropp med temperaturen 5800 K. Vid vilken våglängd ligger strålningsmax… |
| `vagrorelselara` | 4.64, 4.65, 4.66 (3) | 3 | 2 | Ett gitter har 500 linjer/mm och belyses vinkelrätt med ljus av våglängden 600 nm. Bestäm vinkeln till maximu… |
| `vagrorelselara` | 4.329, 4.330, 4.331 (3) | 3 | 1, 2 | Monokromatiskt ljus med våglängden 600 nm passerar en dubbelspalt med spaltavståndet 20 μm. Skärmen står 1,5 … |

### AI1

| Område | Kort | Uppgifter | Nivå | Exempel |
|---|---|---:|---|---|
| `alfa_beta` | 3.03c, 3.09c, 3.14a, 3.16c, 3.35c (5) | 5 | 4 | Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först). Hur många löv utvärderas? |
| `alfa_beta` | 3.03d, 3.05a, 3.09a, 3.13c, 3.15a, 3.16a, 3.17a, 3.18a, 3.19a, 3.20a, 3.21a, 3.22a, 3.23a, 3.24a, 3.25a, 3.26a, 3.34a, … (22) | 22 | 1, 2, 3 | Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först). Vilket värde får roten? |
| `alfa_beta` | 3.15b, 3.16b, 3.17b, 3.18b, 3.19b, 3.20b, 3.21b, 3.22b, 3.23b, 3.24b, 3.25b, 3.26b (12) | 12 | 4, 5 | Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först). Vilka grenar kan beskäras? Ange de löv … |
| `alfa_beta` | 3.34b, 3.35b, 3.36b (3) | 3 | 4 | Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först). Hur många löv beskärs? |
| `alfa_beta` | 3.40b, 3.41b, 3.42b (3) | 3 | 4, 5 | Spelträdet söks igenom med alfa–beta-beskärning (vänster gren först). Hur många löv utvärderas inte? |
| `astar_sokning` | 2.02d, 2.41b, 2.43b, 2.74b (4) | 4 | 3 | Labyrinten söks igenom med A*. Hur många rutor tas ut ur öppna listan, inklusive start och mål? (h(n) är Manh… |
| `astar_sokning` | 2.27c, 2.42a, 2.108a (3) | 3 | 3 | Labyrinten söks igenom med girig bäst först och med A*. Talet i en ruta är kostnaden för att gå in i den. And… |
| `astar_sokning` | 2.41c, 2.43c, 2.74c (3) | 3 | 2 | Labyrinten söks igenom med A*. Vad kostar vägen som A* hittar? (h(n) är Manhattanavståndet till målet) |
| `astar_varden` | 2.38a, 2.40a, 2.61a (3) | 3 | 2, 3 | Labyrinten söks igenom med A*. Bestäm g(P). (h(n) är Manhattanavståndet till målet) |
| `astar_varden` | 2.38b, 2.40b, 2.49a, 2.68b (4) | 4 | 1 | Labyrinten söks igenom med A*. Bestäm h(P). (h(n) är Manhattanavståndet till målet) |
| `bfs` | 1.01d, 1.24c, 1.38c, 1.40b, 1.50c (5) | 5 | 2 | Labyrinten söks igenom med BFS. Hur många rutor tas ut ur kön, inklusive start och mål? |
| `bfs` | 1.24b, 1.38a, 1.39b, 1.61c (4) | 4 | 2 | Labyrinten söks igenom med BFS. Hur många steg har vägen som BFS hittar? |
| `bfs` | 1.39a, 1.40c, 1.50b, 1.61a (4) | 4 | 1, 2 | Labyrinten söks igenom med BFS. Hur många rutor ligger exakt 2 steg från start? |
| `dfs` | 1.02a, 1.07a, 1.17a, 1.31a (4) | 4 | 2, 3 | Labyrinten söks igenom med DFS. Ange besöksordningen. |
| `dfs` | 1.02b, 1.07b, 1.17b (3) | 3 | 2, 3 | Labyrinten söks igenom med DFS. Ange vägen till målet. |
| `dfs` | 1.07e, 1.31d, 1.43e, 1.53e, 1.62e, 1.63e (6) | 6 | 3 | Labyrinten söks igenom med DFS. Labyrinten söks också igenom med BFS. Vilken av sökningarna undersöker flest … |
| `dfs` | 1.41b, 1.43b, 1.52b, 1.53b, 1.62b, 1.63b (6) | 6 | 2 | Labyrinten söks igenom med DFS. Hur många rutor besöker DFS, inklusive start och mål? |
| `dfs` | 1.41c, 1.43c, 1.52c, 1.53c, 1.62c, 1.63c (6) | 6 | 2 | Labyrinten söks igenom med DFS. Hur många steg har vägen som DFS hittar? |
| `dfs` | 1.41d, 1.43d, 1.52d, 1.53d, 1.62d, 1.63d (6) | 6 | 3 | Labyrinten söks igenom med DFS. Är vägen som DFS hittar en av de kortaste vägarna? |
| `minimax` | 3.01b, 3.02b, 3.31b, 3.32b, 3.33b, 3.37b, 3.38b, 3.39b, 3.46a, 3.47b, 3.48b, 3.51b, 3.52a, 3.53c, 3.55c (15) | 15 | 1, 2 | Spelträdet söks igenom med minimax. Vilket värde får roten? |
| `minimax` | 3.06a, 3.31a, 3.55b (3) | 3 | 1, 2 | Spelträdet söks igenom med minimax. Vilket värde får B? |
| `minimax` | 3.08c, 3.31c, 3.32c, 3.33c, 3.37c, 3.38c, 3.47c, 3.48c, 3.51c (9) | 9 | 1, 2 | Spelträdet söks igenom med minimax. Vilket drag väljer roten? |
| `minimax` | 3.11a, 3.27b, 3.29c (3) | 3 | 1, 2 | Spelträdet söks igenom med minimax. Vilket värde får roten, och vilket drag väljer den? |
| `minimax` | 3.12a, 3.28b, 3.30b (3) | 3 | 2 | Spelträdet söks igenom med minimax. Bestäm värdena i A och B. |
| `minimax` | 3.12b, 3.28c, 3.30c (3) | 3 | 2 | Spelträdet söks igenom med minimax. Ange vägen genom trädet när båda spelarna spelar så bra som möjligt (R → … |
| `sokproblem` | 0.45c, 0.46c, 0.47b, 0.48c (4) | 4 | 3 | Du har en hink som rymmer 4 liter och en som rymmer 3 liter, båda tomma, och en kran. Du kan fylla en hink, t… |
| `viktade_vagar` | 2.29a, 2.44b, 2.64b (3) | 3 | 3 | Talet i en ruta är kostnaden för att gå in i den. Andra rutor kostar 1. Vad kostar den billigaste vägen från … |

