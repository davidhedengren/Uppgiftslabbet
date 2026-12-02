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

**Tillägg för Ma3c.** Derivata, integral och extremvärden i en given modell (höjd, vinst, flöde, hastighet) är
procedur, och begrepp när derivatans eller integralens betydelse prövas. Modellering står kvar när eleven tolkar
\(f'(a)\), en integral eller en definitionsmängd i sammanhanget, bestämmer en exponentialmodell ur mätvärden,
värderar modellens giltighet eller själv bygger en funktion för ett verkligt föremål (låda, burk, hage, affisch,
fönster, ränna) eller ett linjärt optimeringsproblem ur en beskrivning. Rena geometriska optimeringar (rektangel under
en parabel, två tal med given summa, en tråd till kvadrat och cirkel) och trianglar i vardagsfigurer får procedur,
med problemlösning på C och A. Sinus-, cosinus- och areasatsen i tillämpningar är procedur.

**Tillägg för Ma4.** Samband mellan förändringshastigheter (ballong, oljefläck), integraler av effekt, flöde och
hastighet, täthetsfunktioner och en given trigonometrisk modell (pariserhjul, tidvatten, temperatur) är procedur, och
begrepp när amplitud, period eller medellinje tolkas. Modellering står kvar när eleven själv ställer upp en sinusmodell
ur en beskrivning eller en graf av en verklig situation, bygger en funktion för ett verkligt föremål (låda, burk, hage,
kabel, livräddare) eller jämför och värderar modeller. Rotationsvolymer och geometriska optimeringar utan verkligt
föremål får procedur, med problemlösning på C och A.

**Tillägg för Ma5.** En given differentialekvation eller en namngiven modell (Newtons avsvalningslag, logistisk
tillväxt med given bärförmåga, y' = ky) är procedur, och begrepp när jämvikt, bärförmåga eller en konstant tolkas.
Modellering står kvar när eleven själv ställer upp differentialekvationen ur en beskrivning (”proportionell mot”,
blandningstankar, fjäder med yttre kraft), skriver en rekursionsformel eller ett uttryck för ett verkligt förlopp, tolkar
en digital lösning i sammanhanget eller värderar modellens antaganden. Relaterade förändringshastigheter och aritmetiska
och geometriska talföljder med given regel är procedur, med problemlösning kvar på C och A.

Granskningen är nu klar i alla fem matematikbankerna.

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

### mato1

535 granskade uppgifter, 381 ändrade. Modellering 522 → 143. Nya taggar per uppgift finns i fixturen.

| Delmoment | Modellering bort | Problemlösning bort (E) | Annan ändring |
|---|---|---|---|
| Ackumulerad mängd från förändringshastighet | 3.777, 3.431, 3.48 | – | – |
| Analysera funktioner med digitalt verktyg | 2.320, 2.321 | – | – |
| Andraderivatans tecken och grafens form | 3.1180 | – | – |
| Använda cosinussatsen | 4.309, 4.312 | – | – |
| Använda sinussatsen | 4.273, 4.310 | – | – |
| Area med integraler | 3.280 | – | – |
| Areasatsen | 4.311, 4.567 | – | – |
| Areasatsen i sammansatta figurer och omvända problem | 4.508 | – | – |
| Areor i tillämpningar | 4.110, 4.13, 4.274, 4.315, 4.78, 4.83, 4.98 | – | – |
| Avstånd och triangulering | 4.03, 4.08, 4.106, 4.116, 4.126, 4.248, 4.275, 4.58, 4.480, 4.598 | – | – |
| Beräkna derivatans värde | 2.1262 | – | – |
| Beräkna geometriska summor | 4.80 | – | – |
| Bestämma primitiva funktioner | 3.1014, 3.1016 | – | – |
| Derivata i exponentialmodeller | 2.544, 2.720, 2.721, 2.790, 2.794, 2.795 | – | – |
| Derivata som förändringshastighet | 2.601, 2.620, 2.708, 2.736, 3.1044, 3.649, 3.956, 2.814 | – | – |
| Derivatan är proportionell mot funktionsvärdet | 2.1120 | – | – |
| Derivatans definition | 2.808 | – | – |
| Derivera a^x | 2.1265, 2.1270 | – | – |
| Derivera e^kx | 2.757, 3.1079, 3.1080 | – | – |
| Ekonomisk optimering | 3.348, 3.350, 3.373, 3.378, 3.384, 3.400, 3.409, 3.414, 3.436, 3.453, 3.521, 3.527, 3.563, 3.811, 3.98, 3.68 | 3.38 | – |
| Ekvationer med absolutbelopp | 1.1001 | – | – |
| Exponentialmodeller med e och ln | 2.164, 2.240, 2.588, 2.733, 2.734, 2.781, 2.783, 2.784, 3.655, 3.656, 2.793, 2.796, 2.798, 3.454 | – | – |
| Extrempunkter med parameter | 3.775 | – | – |
| Extremvärden och värdemängd | 3.1001, 3.1048, 3.1091, 3.892, 3.896, 3.912, 3.917 | – | – |
| Fördjupad linjär optimering | 4.34 | – | – |
| Fördjupade tangentproblem | 3.774, 3.776 | – | – |
| Genomsnittlig förändringshastighet i sammanhang | 2.1271, 2.1273, 2.551, 2.385 | – | – |
| Geometriska summor i tillämpningar | 4.602, 4.170, 4.173, 4.179, 4.228, 4.229, 4.230, 4.234, 4.235, 4.236, 4.299, 4.30, 4.35, 4.75, 4.95, 4.233 | – | – |
| Geometriska talföljder | 4.231 | – | – |
| Grafisk optimering | 4.172, 4.19, 4.255, 4.307, 5.17 | – | – |
| Gränsvärden med parameter | – | 1.436 | – |
| Integral som area under en graf | 3.1255 | – | – |
| Integraler med digitalt verktyg | 3.590, 3.592 | – | – |
| Integralkalkylens huvudsats | 3.1100 | – | – |
| Läsa av sekanter och tangenter i grafer | 1.828 | – | – |
| Lådor, burkar och volymer | 3.271, 3.393, 3.442, 3.230, 3.446 | – | – |
| Lösa ekvationer med derivata | 2.1188 | – | – |
| Lösa trigonometriska ekvationer | 4.582, 4.607 | – | – |
| Naturliga logaritmer och ekvationer | 2.144, 2.149, 2.234, 2.543 | – | – |
| Optimering i givna modeller | 3.165, 3.349, 3.371, 3.372, 3.374, 3.377, 3.379, 3.381, 3.382, 3.439, 3.441, 3.456, 3.460, 3.561, 3.570, 3.821, 3.438, 3.445, 3.529, 3.383, 3.523, 3.576, 3.736, 3.797 | – | – |
| Polynom i figurer och begrepp | 1.861, 1.986, 1.893 | – | – |
| Primitiv funktion genom en given punkt | 3.944 | – | – |
| Rationella uttryck i problemlösning | 1.141, 1.492, 1.510 | – | – |
| Rationella uttryck i tillämpningar och grafer | 1.851, 1.854 | – | – |
| Rektanglar och trianglar i figurer | 2.689, 3.153, 3.20, 3.169, 3.177, 3.181, 3.189, 3.193, 3.296, 3.297, 3.341, 3.342, 3.344, 3.398, 3.437, 3.26, 3.401, 3.406, 3.415, 3.450, 3.451, 3.558, 3.568, 3.569, 3.571, 3.62, 3.787, 3.86, 3.234, 3.394, 3.395, 3.455, 3.524 | – | – |
| Räkna med rationella uttryck | 1.973 | – | – |
| Rörelse och hastighet | 2.351, 3.1250, 3.447, 3.522, 3.526, 3.560, 3.564, 3.578, 3.650, 3.652, 3.653, 3.266, 3.294 | – | – |
| Sekant, tangent och gränsvärde | 1.572 | – | – |
| Sinussatsen med två fall | 4.38 | – | – |
| Skriva a^x med basen e | 2.04 | – | – |
| Sträcka och förflyttning från hastighet | 3.06, 3.102, 3.108, 3.114, 3.124, 3.128, 3.136, 3.140, 3.144, 3.148, 3.164, 3.176, 3.180, 3.188, 3.248, 3.252, 3.264, 3.270, 3.12, 3.132, 3.152, 3.18, 3.24, 3.256, 3.172, 3.192, 3.290, 3.291, 3.293, 3.30, 3.325, 3.326, 3.329, 3.330, 3.331, 3.36, 3.433, 3.435, 3.481, 3.482, 3.483, 3.484, 3.488, 3.490, 3.492, 3.493, 3.494, 3.495, 3.496, 3.498, 3.499, 3.546, 3.549, 3.550, 3.593, 3.594, 3.595, 3.596, 3.597, 3.598, 3.60, 3.600, 3.601, 3.603, 3.604, 3.605, 3.608, 3.609, 3.66, 3.72, 3.783, 3.796, 3.806, 3.90, 3.96, 3.292, 3.432, 3.542, 3.332, 3.434, 3.735, 3.794 | – | – |
| Ställa upp optimeringsproblem | 4.181, 4.220, 4.222, 4.253, 4.254, 4.258, 4.259, 4.260, 4.266, 4.267, 4.268, 4.269, 4.187 | – | – |
| Stängsel och inhägnader | 3.272 | – | – |
| Största och minsta värde på ett intervall | 3.1263, 3.380, 3.197, 3.403, 3.452 | – | – |
| Talet e i grafer och modeller | 2.1284 | – | – |
| Teckenstudium | 3.1055, 3.877, 3.888, 3.971, 3.980 | – | – |
| Tolka derivata i modeller | 3.651, 3.654 | – | – |
| Tolka integraler i tillämpningar | 3.168, 3.42, 3.485, 3.486, 3.487, 3.491, 3.500, 3.602, 3.606, 3.607, 3.815, 3.200, 3.78 | – | – |
| Tolka och jämföra funktioner | 1.269, 1.270, 1.273 | – | – |
| Trigonometri i rätvinkliga trianglar | 4.102, 4.104, 4.114, 4.118, 4.18, 4.250, 4.308, 4.313, 4.43, 4.48, 4.487, 4.488, 4.489, 4.53, 4.585, 4.68, 4.485, 4.490, 4.586, 4.589 | – | – |
| Välja metod | 4.108, 4.23, 4.249, 4.314, 4.63, 4.73 | – | – |
| Återskapa funktion från derivata | 3.1258, 3.898, 3.899, 3.1261 | – | – |

### mato2

265 granskade uppgifter, 211 ändrade. Modellering 251 → 41. Nya taggar per uppgift finns i fixturen.

| Delmoment | Modellering bort | Problemlösning bort (E) | Annan ändring |
|---|---|---|---|
| Areor och integraler ur grafer | 4.581 | – | – |
| Bestäm trigonometrisk funktion från graf och egenskaper | 1.14, 1.292 | – | – |
| Båglängd, sektorarea och radianer | 1.462, 1.471, 1.472, 1.474, 1.118, 1.456, 2.561, 2.573 | – | – |
| Derivering av trigonometriska funktioner | 2.72, 2.477, 2.574 | – | – |
| Derivering med produktregeln | 3.533, 3.534, 3.535, 3.536 | – | – |
| Energi som integral av effekt | 3.08, 3.137, 3.17, 3.210, 3.476, 3.477, 3.478, 3.499, 3.69, 3.76, 3.84, 4.631, 3.125, 3.425 | – | – |
| Fasförskjutning i trigonometriska funktioner | 1.545 | – | – |
| Geometrisk area och area från graf med integral | 3.522, 3.462 | – | – |
| Geometrisk optimering med derivata | 2.529, 2.173, 2.498 | – | 2.139 (P/PL) |
| Kedjeregeln för trigonometriska och exponentiella funktioner | 2.485 | – | – |
| Omvandling mellan grader och radianer | 2.575, 2.559 | – | – |
| Parameterproblem med area och integral | 3.405 | – | – |
| Period och asymptoter för tangensfunktioner | 1.527 | – | – |
| Rotationsvolymer | 6.09, 3.151, 3.152, 3.153, 3.154, 3.155, 3.46, 3.59 | – | – |
| Räkna med komplexa tal som vektorer | 4.570 | – | – |
| Samband mellan förändringshastigheter | 2.100, 2.125, 2.179, 2.180, 2.181, 2.182, 2.183, 2.184, 2.188, 2.206, 2.231, 2.248, 2.249, 2.26, 2.456, 2.458, 3.525, 3.528, 2.523, 2.526, 2.527, 2.556, 2.19, 3.526, 3.527, 3.529 | – | – |
| Sannolikhet och kvantiler från täthetsfunktion | 4.534, 4.535, 4.536, 4.537, 4.543, 3.132, 3.159, 3.160, 3.162, 3.223, 3.257, 3.161 | – | – |
| Skriva om kombinationer av sinus och cosinus | 2.590, 2.594, 1.551 | – | – |
| Sträcka som integral av hastighet | 3.182, 3.214, 3.221, 3.26, 3.495, 3.496, 3.502, 4.629, 3.423, 3.426, 3.428 | – | – |
| Summor av svängningar i grafer | 2.639 | – | – |
| Tangenter och optimering med trigonometriska funktioner | 2.132 | – | – |
| Tangentproblem i tillämpningar | 2.490, 2.524, 2.489, 2.491 | – | – |
| Tidpunkter och intervall i trigonometriska modeller | 1.310, 1.338, 1.493, 1.496, 1.606, 1.02, 1.265, 1.336, 1.314, 1.340, 1.88, 1.492, 1.504, 1.505 | – | – |
| Tillämpa integraler i modeller | 3.117, 3.135, 3.244, 3.245, 3.246, 3.247, 3.469, 3.500, 3.501, 4.630, 3.470, 3.472, 3.248, 3.471 | – | – |
| Tillämpad optimering med derivata | 2.525, 2.528, 2.530, 2.97, 2.269, 2.272, 2.273, 2.455, 2.58, 2.459 | – | – |
| Tillämpningar med trigonometriska formler | 1.686, 1.692, 1.685 | – | – |
| Tolka förskjutna kurvor i grafer | 2.619 | – | – |
| Tolka och använda tangenskurvan | 2.611, 2.703, 2.704 | – | – |
| Tolka och bestämma trigonometriska modeller | 1.176, 1.337, 1.128, 1.174, 1.279, 1.175, 1.311, 1.328, 1.127, 1.177, 1.283, 1.486, 1.497, 1.600, 1.601, 1.602, 1.603, 1.604, 1.605, 1.607, 1.500, 1.501, 1.502, 1.503, 1.506, 1.507, 1.339, 1.487, 1.655, 1.76 | – | – |
| Tolka sneda asymptoter i grafer och tillämpningar | 2.627 | – | – |
| Trigonometriska ekvationer med multipel vinkel och fas | 1.532, 1.530 | – | – |
| Volym som integral av flöde | 3.183, 3.209, 3.497, 3.498, 3.61, 3.83, 3.105, 3.120, 3.121, 3.424, 3.427, 3.87, 3.95, 3.106, 3.189, 3.202, 3.231, 3.51, 3.81, 3.10, 3.225, 4.632 | – | – |

### matf1

246 granskade uppgifter, 187 ändrade. Modellering 229 → 45. Nya taggar per uppgift finns i fixturen.

| Delmoment | Modellering bort | Problemlösning bort (E) | Annan ändring |
|---|---|---|---|
| Ansatser, superposition och långsiktigt beteende | 4.601 | – | – |
| Begynnelsevärdesproblem | 4.121 | – | – |
| Eulers metod | 4.139 | – | – |
| Grundläggande analys av differentialekvationer | 4.16, 4.66 | – | – |
| Inhomogena differentialekvationer av andra ordningen | 4.42, 4.650 | – | – |
| Integraler med e, ln, sinus och tabeller | 3.348, 3.350 | – | – |
| Jämviktslösningar, ansatser och grafer | 4.594 | – | – |
| Kombinatorisk sannolikhet | 1.719, 1.722, 1.725, 1.473 | – | – |
| Linjär approximation med derivata | 3.316, 3.317 | – | – |
| Logistisk tillväxt | 4.466, 4.527, 4.528, 4.529, 4.530, 4.532, 4.533, 4.534, 4.535, 4.309, 4.492, 4.493, 4.494, 4.495, 4.496, 4.497, 4.498, 4.499, 4.663, 4.359 | – | – |
| Lösa inhomogena ekvationer av första ordningen | 4.521, 4.517 | – | – |
| Lösa y' = ky och begynnelsevärdesproblem | 4.515, 4.520, 4.556, 4.558, 4.559, 4.560, 4.615 | – | – |
| Modellering med differentialekvationer | 4.24, 4.176, 4.164, 4.467, 4.308, 4.310, 4.487, 4.555, 4.566, 4.508, 4.509, 4.510, 4.511, 4.513, 4.96 | – | – |
| Negation, lådprincip och bevissteg | – | 2.718 | – |
| Rekursiva talföljder och modeller | 2.648, 2.700, 2.15, 2.203 | – | – |
| Relaterade förändringshastigheter | 3.09, 3.10, 3.100, 3.11, 3.112, 3.114, 3.115, 3.19, 3.47, 3.68, 3.191, 3.261, 3.262, 3.263, 3.264, 3.265, 3.266, 3.289, 3.290, 3.291, 3.292, 3.293, 3.294, 3.299, 3.300, 3.301, 3.305, 3.307, 3.308, 3.309, 3.244, 3.245, 3.302, 3.303, 3.311, 3.193, 3.205, 3.267, 3.268 | – | – |
| Största gemensamma delare och minsta gemensamma multipel | 2.516, 2.524, 2.556, 2.585 | – | – |
| Talföljder i ekonomi, natur och samhälle | 2.441, 2.442, 2.592, 2.594, 2.595, 2.596, 2.598, 2.599, 2.602, 2.604, 2.606, 2.06, 2.104, 2.443, 2.582, 2.605, 2.632, 2.630, 2.631, 2.635, 2.637, 2.607, 2.608, 2.610, 2.616, 2.617, 2.619, 2.620, 2.623, 2.624, 2.627, 2.633, 2.634, 2.636, 2.638, 2.609, 2.612, 2.615 | – | – |
| Talföljder och sigmanotation | 2.698 | – | – |
| Tillväxt, sönderfall och avsvalning med differentialekvationer | 4.324, 4.325, 4.538, 4.539, 4.540, 4.541, 4.547, 4.549, 4.550, 4.551, 4.116, 4.165, 4.166, 4.175, 4.93, 4.500, 4.501, 4.502, 4.503, 4.504, 4.505, 4.507, 4.542, 4.543, 4.544, 4.553, 4.17, 4.52, 4.360, 4.506 | 4.113, 4.86 | – |
| Tolka och kontrollera digitala differentialekvationslösningar | 4.118, 4.167, 4.60, 4.25, 4.26, 4.45, 4.87 | – | – |
| Tolka y' = ky i grafer och sammanhang | 4.611 | – | – |

