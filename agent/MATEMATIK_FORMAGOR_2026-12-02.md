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

