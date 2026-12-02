# Förmågegranskning i matematik, tredje omgången (2 december 2026)

Fortsättning på [granskningen 24 november](MATEMATIK_FORMAGOR_2026-11-24.md), som slutade med att modellering och
strategival på E-nivå återstod. Användaren valde 2026-12-02 att börja med Ma1 och därefter ta en bank i taget.

Urvalet är varje uppgift med taggen modellering och varje E-uppgift med taggen problemlösning. Varje uppgift är läst
och bedömd för sig mot [förmågoreglerna](PEDAGOGISKA_REGLER.md#förmågor-och-provpoäng-i-matematik). Inga heuristiska
massändringar: besluten står per uppgift i `tools/fixtures/matematik-formagor-2026-12-02.json` och verkställs med
`tools/matematik-formagor-2026-12-02.py <bank> --skriv`. Bara `formaga` ändras. Problemlösning tas aldrig bort från en
uppgift som granskningen 24 november behöll som problemlösning, och kommunikation rörs inte.

## Bedömningsgrunder

**Modellering står kvar** när eleven själv formulerar ett samband ur en verklig situation (tecknar ett uttryck, en
ekvation eller en funktion för en kostnad, ålder eller mängd), bestämmer en modell ur mätvärden i ett sammanhang,
väljer modelltyp (linjär eller exponentiell) för en situation, tolkar en parameter i sammanhanget (vad 85 kr betyder)
eller värderar modellens giltighet (definitionsmängd, rimlighet, begränsningar).

**Modellering tas bort** när modellen eller räkneregeln redan är given och eleven bara räknar: given formel eller
funktion (även när den kallas modell), utskriven ekvation, rak amortering, ränta och procentuell förändring med givna
satser, förhållanden och recept, enhets- och prefixbyten, skala, Pythagoras och trigonometri i vardagliga figurer,
överslag och kostnadsberäkningar. Detsamma gäller rena tal- och figuruppgifter utan verklig situation (tänkta tal,
på varandra följande heltal, rektanglar med algebraiska sidor, vågar). Sådana uppgifter får procedur, och begrepp när
en tolkning av ett begrepp prövas.

**Problemlösning på E-nivå står kvar** när en enkel egen idé behövs för att komma vidare: skillnaden mellan två
andelar av samma helhet (tanken som går från 3/5 till 4/5), mönster och figurföljder, att välja lämpliga siffror
eller negativa tal, att räkna ut hur många bitar som ryms på en bräda. **Den tas bort** när en standardmetod direkt
löser uppgiften: enhets- och prefixkedjor med förpackning, kapning med spill per bit, staplade lager, att sätta in en
given lösning i en ekvation eller att lösa en ekvation med givna prisuttryck.

**Resonemang tas bort** där uppgiften inte ber om någon motivering och ett svar räcker (vanligast i E-uppgifter som
hade taggen problemlösning/resonemang). Den läggs till där eleven ska förklara varför eller bedöma ett påstående.

**Tillägg för Ma2.** Normalfördelning med givna parametrar, en given andragrads- eller exponentialmodell, logaritmformler
(pH, dB) och Pythagoras, likformighet eller kordasatsen i vardagsfigurer är procedur. Regression av en tabell utan
sammanhang är procedur och begrepp; modellering står kvar när eleven väljer modelltyp, tolkar en parameter i
sammanhanget, bedömer en prognos utanför mätintervallet eller jämför modellernas antaganden. Linjära modeller ur två
mätvärden i ett sammanhang behåller modellering, medan en förändringsfaktor ur två värden är procedur. Geometriska
textproblem på C- och A-nivå där eleven själv bygger ekvationen ur en beskrivning (ram runt ett foto, gång runt en
gräsyta, skugga från en gatlampa) får problemlösning i stället för modellering.

Taggarna styr förmågefiltret på övningsbladet. Ingen fråga, inget facit, ingen nivå, poäng eller självrättning är
ändrad.

## Per bank

### ma1

683 granskade uppgifter, 490 ändrade. Modellering 562 → 167. Nya taggar per uppgift finns i fixturen.

| Delmoment | Modellering bort | Problemlösning bort (E) | Annan ändring |
|---|---|---|---|
| Addera och subtrahera vektorer | 4.577 | – | – |
| Addition och subtraktion med negativa tal | 0.95 | – | – |
| Amortering och skuld | 3.224, 3.42, 3.94, 3.96 | – | – |
| Andel i procent | 0.810, 0.812, 0.814 | – | – |
| Antal lösningar och parametrar | – | 1.206, 1.475 | – |
| Använda och formulera modeller | – | 6.140, 6.86 | – |
| Använda potensfunktioner | 2.197, 2.545 | – | – |
| Använda potensregler | 3.143 | – | – |
| Arbetslivsuppgifter med ritningar | 4.588, 4.589 | – | – |
| Area- och volymenheter | 0.409, 0.527, 0.530, 0.536, 0.541, 0.551, 0.553, 0.563 | 0.556 | – |
| Avrundning i vardagen | 0.913, 0.997 | – | – |
| Bedöma risk och säkerhet | 5.40, 5.68 | – | – |
| Beräkna risker | 5.229 | – | – |
| Beräkna sidor med sinus, cosinus och tangens | 4.02 | – | – |
| Beräkningar med formler | – | 1.220 | – |
| Beräkningar när procentsatsen är känd | 0.761, 0.780, 0.813, 0.960 | – | 0.784 (P/PL) |
| Bestämma en katet | 4.406 | – | – |
| Bestämma hypotenusan | 4.01, 4.408, 4.409, 4.79 | – | – |
| Bestämma och använda exponentialfunktioner | 2.371, 2.373, 2.374, 2.375, 2.405, 2.452, 2.453 | – | – |
| Blanda i ett givet förhållande | – | 0.1228 | – |
| Bråk i problemlösning | 0.137, 0.139, 0.151, 0.154, 0.69, 0.936, 0.944 | – | – |
| Bråk som del av en helhet | 0.155 | – | – |
| Cirkelns omkrets och area | 4.567 | – | – |
| Dela i ett givet förhållande | 0.766, 0.789, 0.822, 0.970 | – | – |
| Direkt proportionalitet | 0.798, 0.836, 0.837, 0.985, 0.988, 0.800 | – | – |
| Dosering och flöden | 7.37 | – | – |
| Dosering, flöde och volym | 7.36, 7.38, 7.523 | – | – |
| Egenskaper hos linjära funktioner | 2.438 | – | – |
| Ekvationer med nämnare | 1.1350, 1.1351, 1.1355, 1.1361, 1.1363 | – | – |
| Ekvationer med okänd exponent | 3.546 | – | – |
| Ekvationslösning med digitalt verktyg | 2.634, 2.636, 2.637, 2.643, 2.644, 6.32, 6.64, 6.66, 6.68 | – | – |
| Exakt antal träffar | 5.664 | – | – |
| Exponentialfunktioner i graf och formel | 2.404 | – | – |
| Faktorisering i resonemang och problem | 1.161, 1.26, 1.91 | 1.405, 1.435 | – |
| Figurmönster i bilder | 1.1190 | – | – |
| Formler i kalkylprogram | 6.01, 6.09, 6.138, 6.30, 6.43, 6.44, 6.46, 6.47, 6.51 | – | – |
| Formler i yrkesarbete | 7.23 | – | – |
| Förenkla uttryck | 1.142, 1.430 | 1.08, 1.11, 1.198, 1.75 | – |
| Förhållanden i problemlösning | 0.795, 0.978 | 0.1225 | – |
| Förändringsfaktorn i exponentialfunktioner | 2.09 | – | – |
| Hållbar utveckling | 6.105, 6.108 | – | – |
| Jämföra kostnader med ekvationer | 1.1372, 1.1385 | 1.114, 1.224 | – |
| Jämföra linjär och exponentiell tillväxt | 2.11, 2.200, 2.203, 2.204, 2.244, 2.342, 2.344, 2.348, 2.541, 2.542, 2.543 | – | 2.257 (P/M) |
| Jämföra lån och avbetalning | 3.204, 3.97, 3.99 | – | – |
| Jämföra sparformer | 3.111, 3.542, 3.83 | – | – |
| Kombinera intervall och villkor | – | 1.233 | – |
| Kostnad för material och arbete | 7.07, 7.162, 7.163, 7.165, 7.167, 7.20, 7.70 | – | 7.166 (P/M) |
| Kritisk granskning av påståenden | 6.99 | – | – |
| Känna igen linjära, exponentiella och potensmodeller | 2.201, 2.205, 2.532, 2.533, 2.536, 2.537 | – | – |
| Likformighet och areaskala | 7.97 | – | – |
| Linjär funktion från villkor | 2.127, 2.216 | – | – |
| Längd, massa och tid | 0.511, 0.516, 0.522 | – | – |
| Läsa och felsöka program | 6.427 | – | – |
| Matematik i samhällslivet | 6.113, 6.114, 6.115, 6.116, 6.117, 6.119, 6.120, 6.122, 6.21 | – | 6.121 (M/PL) |
| Matematikens historia | 6.136 | – | – |
| Material och förbrukning med ritningar | 4.594, 4.596 | – | – |
| Materialbehov med spill | 7.18, 7.528, 7.539 | 7.756 | – |
| Moms, rabatt och påslag | 7.168, 7.169, 7.170, 7.171, 7.31, 7.531, 7.84 | 7.750 | 7.164 (M/PL) |
| Multiplicera två parenteser | 1.1857 | – | – |
| Multiplikationsprincipen | 5.658 | – | – |
| Mätning och enhetsomvandling | 7.13 | – | – |
| Negativa tal i vardagen | 0.134, 0.140, 0.315, 0.316, 0.317, 0.318, 0.319, 0.406, 0.876, 0.878 | – | – |
| Olikheter i vardagsproblem | – | 1.214, 8.14 | – |
| Positionsvärde och decimalform | – | 0.121, 0.133 | – |
| Potensekvationer i tillämpningar | 3.179, 3.19, 3.194 | – | – |
| Prefix i tillämpningar | – | 0.325, 0.332, 0.417, 0.623, 0.624, 0.625, 0.626, 0.627, 0.628, 0.629, 0.630, 0.631, 0.632, 0.663, 0.664, 0.665, 0.666, 0.667, 0.668, 0.669, 0.670, 0.671, 0.672, 0.683, 0.684, 0.685, 0.686, 0.687, 0.688, 0.689, 0.690, 0.691, 0.692 | – |
| Privatekonomi | 6.130, 6.19, 6.37, 6.419 | – | – |
| Problemlösning i flera steg | 1.1875 | 1.465, 1.466, 1.472, 1.49 | – |
| Problemlösning med förändringar i flera steg | 3.108, 3.162, 3.167, 3.173, 3.174, 3.06, 3.160, 3.164, 3.166, 3.189, 3.190, 3.191, 3.192, 3.199, 3.219, 3.34, 3.35, 3.61, 3.63 | 3.648 | – |
| Procentuell ökning och minskning | 3.23 | – | – |
| Programmering som matematiskt verktyg | 6.33, 6.420 | – | – |
| Proportionalitet i problemlösning | 0.1039, 0.1041, 0.1253, 0.1254, 0.1255, 0.1256, 0.1257, 0.1258, 0.1259, 0.1260, 0.775, 0.802, 0.805, 0.832, 0.992, 0.839, 0.841 | – | – |
| Proportionalitetskonstant och samband | 0.773, 0.835 | – | – |
| Pythagoras och kvadratrötter i arbetslivet | 4.598, 4.599, 4.601 | – | – |
| Pythagoras sats i problemlösning | 4.574 | – | – |
| Rimlighet och avrundade mått | 7.16, 7.529 | – | – |
| Rita grafer med digitala verktyg | 6.79, 6.77, 6.81 | – | – |
| Räkna med bråk | 0.72 | – | – |
| Räkna med decimaltal | 0.889, 0.895 | – | – |
| Räknelagar och uttryck i vardagen | 0.1062, 0.842, 0.846, 0.852, 0.853, 0.857 | – | – |
| Ränta på ränta | 3.08, 3.126, 3.203, 3.217, 3.223, 3.82, 3.80, 3.88 | – | – |
| Ränta under ett år | 3.112, 3.81, 3.85, 3.87, 3.89 | – | – |
| Räntekostnad vid amortering | 3.09, 3.125, 3.185, 3.202, 3.221, 3.245, 3.246, 3.247, 3.248, 3.249, 3.41, 3.43, 3.539, 3.90, 3.91, 3.92, 3.93, 3.95, 3.98 | – | – |
| Sammansatta enheter | 0.565, 0.567, 0.574, 0.577, 0.584 | – | – |
| Sannolikhet med träddiagram | 5.163, 5.171 | – | – |
| Skala på kartor och ritningar | 7.100, 7.101, 7.11, 7.94, 7.95, 7.96, 7.98, 7.99 | – | – |
| Skalning med potensfunktioner | 2.198, 2.455 | – | – |
| Skriva och tolka formler | 1.34 | 1.39 | – |
| Sträckor i tillämpningar | 4.169, 4.182, 4.230, 4.231, 4.232, 4.233, 4.234, 4.443, 4.444, 4.445, 4.446, 4.447, 4.450, 4.452, 4.453, 4.63, 4.66 | – | – |
| Ställa upp ekvationer med parenteser | 1.1191, 1.1192, 1.1197, 1.1198, 1.1330, 1.1331, 1.1337, 1.1339, 1.1342, 1.1396, 1.1759 | 1.1195 | – |
| Ställa upp och lösa ekvationer | 1.1366, 1.1371, 1.1373, 1.1377, 1.1378, 1.1379, 1.1380 | 1.479 | – |
| Säkerhetsfaktor | 7.525 | – | – |
| Säkerhetsmarginal i procent | 7.21, 7.535 | – | – |
| Tabeller och matematiska modeller | – | 2.550, 2.551 | – |
| Teckna och tolka uttryck | 1.254, 1.401 | – | – |
| Tolka korrelation | 5.57 | – | – |
| Tolka och skala förhållanden | 0.790, 0.824, 0.972, 0.973, 0.1029 | – | – |
| Total förändring i flera steg | 3.107, 3.188, 3.222, 3.58 | – | – |
| Trigonometri i flera steg | 4.168, 4.573 | – | – |
| Upprepad procentuell förändring | 3.163, 3.165, 3.168, 3.161, 3.169, 3.36 | – | – |
| Uttryck i resonemang och problem | 1.10 | 1.12, 1.139, 1.205, 1.222, 1.403, 1.431, 1.462, 1.72 | – |
| Uttryck med parenteser | 1.1154, 1.1160, 1.1161, 1.1162, 1.1163, 1.1164, 1.1165, 1.1166 | – | – |
| Uttryck och identiteter med parenteser | 1.149, 1.150, 1.154, 1.16, 1.18, 1.458, 1.79 | 1.203 | – |
| Variabeltermer i båda leden | 1.1301, 1.1305, 1.1312, 1.1313, 1.1318, 1.1319 | – | – |
| Vinklar i tillämpningar | 4.449, 4.451, 4.454, 4.584 | – | – |
| Volym av rätblock, cylinder, kon och klot | 4.570, 4.587 | – | – |
| Välja och kontrollera beräkningar med prefix | – | 0.327, 0.633, 0.634, 0.635, 0.636, 0.637, 0.638, 0.639, 0.640, 0.641, 0.642 | – |
| Överslag i vardagen | 0.1009, 0.1011, 0.1013, 0.1055, 0.1056, 0.1057, 0.1058, 0.921 | – | – |
| Överslag med angiven avrundning | 0.197 | – | – |
| Överslag och rimlighet | 0.1059, 0.203, 0.210, 0.923, 0.924, 0.929 | – | – |

### ma2

664 granskade uppgifter, 387 ändrade. Modellering 634 → 255. Nya taggar per uppgift finns i fixturen.

| Delmoment | Modellering bort | Problemlösning bort (E) | Annan ändring |
|---|---|---|---|
| Andel i ett intervall | 4.286, 4.06, 4.07, 4.105, 4.115, 4.122, 4.155, 4.177, 4.181, 4.184, 4.44, 4.51, 4.66, 4.69, 4.80, 4.94, 4.99, 4.08, 4.106, 4.176, 4.38, 4.72, 4.253, 4.254, 4.255, 4.259, 4.264 | – | – |
| Andragradsekvationer i geometri | 2.102, 2.1082, 2.113, 2.152, 2.21, 2.285, 2.286, 2.287, 2.289, 2.290, 2.292, 2.34, 2.342, 2.503, 2.569, 2.570, 2.61, 2.704, 2.706, 2.709, 2.717, 2.73 | – | – |
| Antal lösningar och tillämpningar med grafer | 2.790, 2.791 | – | – |
| Areaskala | 3.2014, 3.412 | – | – |
| Areor i sammansatta figurer | 3.653 | – | – |
| Avläsa egenskaper ur grafen | 2.740 | – | – |
| Avläsa lådagram | 4.270 | – | – |
| Avläsa skärningspunkt | 1.1178, 1.675, 1.678 | – | – |
| Avstånd, mittpunkt och villkor i koordinatsystem | 3.2111, 3.413 | – | – |
| Avståndsformeln och kombinerade problem | 3.683 | – | – |
| Beräkna lägesmått | 4.240, 4.96 | – | – |
| Beräkna och tolka exponentialfunktioner | 2.1116, 2.1117 | – | – |
| Beräkna och tolka standardavvikelse | – | 4.283 | – |
| Beräkna sidor i rätvinkliga trianglar | 3.2148, 3.2149, 3.635, 3.2154 | – | – |
| Beräkna vinklar med yttervinkelsatsen | 3.2064 | – | – |
| Bestämma exponenter och tillämpningar | 2.679, 2.688 | – | – |
| Bestämma exponentialmodell | 2.1113 | – | – |
| Bestämma gränsvärde och percentil | 4.295, 4.2093, 4.2094, 4.2126, 4.104, 4.116, 4.13, 4.151, 4.153, 4.2090, 4.2123, 4.53, 4.57, 4.70 | – | – |
| Bestämma logaritmvärden | 2.1102, 2.714 | – | – |
| Bestämma och använda regressionsmodellen | 4.136, 4.138, 4.139, 4.141, 4.2099, 4.2104, 4.2119, 4.2059, 4.2101, 4.2116, 4.2117 | – | – |
| Bevis och tillämpningar med likformighet | 3.2087, 3.441, 3.483, 3.2102, 3.485 | – | – |
| Bisektrissatsen | 3.2115 | – | – |
| Blandnings-, rörelse- och talproblem | 1.956 | – | – |
| Diagonaler och tillämpningar | 3.139, 3.2150, 3.2151, 3.349, 3.455, 3.460, 3.461, 3.628, 3.629, 3.630, 3.632, 3.2002, 3.456, 3.503 | – | – |
| Ekonomi: modeller, ekvationssystem och geometri | 5.02, 5.06, 5.16, 5.18, 5.20, 5.21, 5.30, 5.61, 5.63 | – | – |
| Ekonomi: statistik | 5.03, 5.07, 5.10, 5.12, 5.14, 5.17, 5.177, 5.24, 5.28 | – | – |
| Ekonomiska problem med ekvationssystem | 1.960, 1.963 | – | – |
| Ekvationer av typen (x + a)² = b | 2.1135 | – | – |
| Ekvationer av typen x² = a | 2.1137 | – | – |
| Ekvationssystem i text och med parametrar | 1.140, 1.306, 1.940 | – | – |
| Extrempunkt och ekvationer via kvadratkomplettering | 2.1231, 2.718 | – | – |
| Faktorisera och lösa ekvationer med konjugatregeln | 1.22 | – | – |
| Faktorisera och lösa med nollproduktmetoden | 2.1144, 2.1145 | – | – |
| Flera randvinklar på samma båge | 3.2131 | – | – |
| Förenkla och bestämma konstanter | 1.1097, 1.1100 | – | – |
| Förändringsfaktor och procent | 2.457, 2.51, 2.597 | – | – |
| Grafisk lösning med digitalt verktyg | 1.217 | – | – |
| Indirekt mätning | 3.486, 3.2013, 3.2169, 3.399, 3.400, 3.403, 3.411, 3.477, 3.481, 3.643, 3.644 | – | – |
| Isolera potensen och ta roten | 2.1152, 2.1156, 2.625 | – | – |
| Isolera roten och kvadrera | 2.1127, 2.1128, 2.1216, 2.624 | – | – |
| Jämföra och rita lådagram | 4.277 | – | – |
| Jämföra och tolka exponentialgrafer | 2.1224, 2.780, 2.784 | – | – |
| Jämföra spridning och förändring | 4.241 | – | – |
| Klassificera funktionstyp | 2.447 | – | – |
| Kordasatsen i tillämpningar | 3.2024, 3.2118, 3.449, 3.453, 3.617, 3.618, 3.623 | – | – |
| Kvadreringsregler med parametrar och rötter | 1.1110 | – | – |
| Linjär funktion från villkor | 1.138 | – | 1.202 (P/M) |
| Linjära modeller ur två mätningar | – | 1.704 | – |
| Logaritm som invers till exponentialfunktion | 2.1104, 2.754 | – | – |
| Längder i en cirkel | 3.2160 | – | – |
| Lösa exponentialekvationer digitalt eller grafiskt | 2.15 | – | – |
| Lösa med pq-formeln | 2.1217, 2.746 | – | – |
| Mittpunktsformeln | 3.680 | – | – |
| Motsvarande sidor och längdskala | 3.504 | – | – |
| Olikheter och intervall | 2.156, 2.166, 2.24, 2.267, 2.334, 2.35, 2.452, 2.65, 2.708, 2.710, 2.80 | – | – |
| Omvändning, bevis och resonemang | 3.2155, 3.463 | – | – |
| Optimering | 2.1089, 2.1090, 2.1093, 2.155, 2.31, 2.337, 2.340, 2.341, 2.615, 2.619 | – | – |
| Procent och jämförelser i tabeller och diagram | 4.2067 | 4.2006 | – |
| Radier, kordor och tangenter | 3.2104 | – | – |
| Randvinklar i bevis och problemlösning | 3.425 | – | – |
| Räta linjer i grafer | 1.1236, 1.687 | – | – |
| Rörelse- och höjdmodeller | 2.120, 2.338, 2.343, 2.453, 2.517, 2.703 | – | – |
| Samhällsvetenskap: modeller, ekvationssystem och geometri | 5.112, 5.114, 5.116, 5.117, 5.118, 5.121, 5.126, 5.130, 5.134, 5.135 | – | – |
| Samhällsvetenskap: statistik | 5.107, 5.110, 5.115, 5.123, 5.124, 5.125, 5.127, 5.128, 5.136, 5.178 | – | – |
| Sannolikhet över, under och i intervall | 4.100, 4.110, 4.123, 4.124, 4.152, 4.58, 4.81, 4.89, 4.117, 4.178, 4.26, 4.27, 4.45, 4.87, 4.95, 4.2089, 4.2091, 4.2092, 4.2095, 4.2122, 4.2124, 4.288 | – | – |
| Skalning med potensfunktioner | 2.358, 2.758 | – | – |
| Ställa upp ekvationssystem | 1.958 | – | – |
| Ställa upp ekvationssystem i sammanhang | 1.696, 1.697, 1.700, 1.939, 1.945 | 1.698, 1.701 | – |
| Största och minsta area | 3.538 | – | – |
| Svansar och standardavvikelse | 4.285, 4.2051, 4.107, 4.154, 4.20, 4.39, 4.50, 4.2044 | – | – |
| Talproblem och villkor | 2.1079, 2.288, 2.291, 2.501, 2.502 | – | – |
| Textproblem med tre obekanta | 1.345, 1.975, 1.979, 1.980 | – | – |
| Tillämpa logaritmlagarna | 2.626 | – | – |
| Tillämpade exponentialekvationer | 2.510, 2.622, 2.662, 2.665, 2.702, 2.712, 2.713, 2.715 | – | – |
| Tolka grafisk lösning | 1.1175 | 1.1231 | – |
| Tolka och jämföra korrelationskoefficienter | 4.150 | – | – |
| Tolka regressionsmodellen | 4.137, 4.158, 4.160, 4.24 | – | – |
| Tolka tillväxt och avtagande | 2.1228 | – | – |
| Topptriangelsatsen | 3.2019, 3.2140, 3.2142, 3.498, 3.601, 3.605 | – | – |
| Transversalsatsen och delningsförhållanden | 3.2143, 3.610 | – | – |
| Utveckla produkter av parenteser | 1.1092 | – | – |
| VVS och fastighet: modeller, ekvationssystem och geometri | 5.73, 5.79, 5.80, 5.81, 5.85, 5.90, 5.164, 5.69, 5.75, 5.77, 5.82, 5.96, 5.97, 5.99, 5.76, 5.95, 5.101, 5.88 | – | – |
| VVS och fastighet: statistik | 5.70, 5.74, 5.94, 5.71, 5.93, 5.72 | – | – |
| Viktat medelvärde och saknade värden | 4.206, 4.239 | – | – |
| Välja regressionsmodell | 2.112, 2.240, 2.373, 2.370, 2.775 | – | – |
| Växla mellan text, graf och formel | – | 1.1238 | – |
| Vård och omsorg: modeller, ekvationssystem och geometri | 5.146, 5.32, 5.34, 5.37, 5.42, 5.44, 5.45, 5.58, 5.55, 5.68 | – | – |
| Vård och omsorg: statistik | 5.38, 5.41, 5.48, 5.53, 5.65, 5.66, 5.175, 5.180, 5.46, 5.64, 5.47 | – | – |

