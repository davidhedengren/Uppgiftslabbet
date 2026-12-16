# Språk i toppklass – tredje språkomgången (2026-12-16)

Användaren 2026-12-16: ”analysera bankerna och se till så uppgifterna inte känns krystade/AI-genererade, alltså
allt! Vi ska göra det top klass. Titta så uppgiftsstruktur, språk osv stämmer med mina tidigare prov och NP.”

Beslut samma dag (AskUserQuestion):
- ordning = det som undervisas nu: Ma3c i planeringens ordning först, sedan Ma2c och aktuellt Fy1-kapitel, därefter
  de sämsta områdena i Ma4/Ma5 och sist resten;
- sammanslagningar av klonade drillkort till uppgifter med a), b), c) är tillåtna, men fråga innan kort tas bort.

## Mätning före omgången

Korpus: lärarens 375 filer (`code/korpus.json`, kopierad till `code/korpus_ej_repo/larare.json`) och NP-uppgifterna
(`korpus_ej_repo/npuppg.json`). Mätskript: `tools/sprak/korpusjamforelse/struktur.py`, `jamfor_sprak.py` och en
profil per område (scratchpad `aiprofil.js`).

| | Ord/mening | Meningar som börjar med ”Bestäm” | Frågor | Meningar ≤ 5 ord |
|---|---:|---:|---:|---:|
| NP matematik | 12,2 | ca 7 % | 6 % | – |
| Lärarens matematik | 17,3 | ca 3 % | 10 % | – |
| Ma1 | 8,1 | 7 % | 25 % | 32 % |
| Ma2 | 8,3 | 22 % | 11 % | 32 % |
| Ma3c | 8,3 | 22 % | 16 % | 29 % |
| Ma4 | 7,5 | 30 % | 10 % | 37 % |
| Ma5 | 9,2 | 12 % | 25 % | 22 % |
| Fy1 / Fy2 | 8,7 / 9,1 | 10 % | 24 % / 23 % | 27 % / 25 % |

Sämst enligt profilen: Ma4 konjugat_raknesatt, enhetscirkeln_*, integraler_primitiva, derivata_sammansatta;
Ma5 partiell_integration, mangdoperatorer, binomialsatsen; Ma2 funktionsskrivsatt_rep, andragradsfunktion_graf,
standardavvikelse; Ma3c deriveringsregler, polynomfunktioner, primitiva.

## Arbetssätt

Samma verktyg som tidigare omgångar (`tools/sprak/apply.py` med `ers`-byten, se SPRAKOMSKRIVNING_INSTRUKTION.md).
Varje område läses i sin helhet (`tools/sprak/dump.py`). Typiska ändringar:
- ”Tabellen visar …”/”Grafen visar …” → ”I tabellen visas …”/”Figuren visar …”;
- ”Den röda/streckade linjen är tangent …” → ”Figuren visar grafen till f och tangenten i punkten P.” (bara där
  figuren har kurvan och en enda linje);
- ”Vad är f(4)?” → ”Bestäm f(4).”; ”tangent till grafen till f” → ”tangerar grafen till f”;
- färre meningar som börjar med ”Bestäm” (”Beräkna”, ”Ange”, en direkt fråga där det passar);
- förklarande slutmeningar bort (”Det värdet är tangentens lutning …”), likaså mellanmeningar som säger metoden;
- sammanhang med person och ”hon/han” där det blir naturligare (Moa, Sara).

Test: `tools/sprak-toppklass-2026-12-16.test.js` (KLARA per bank; borttagna drag får inte komma tillbaka, inga
identiska uppgiftstexter inom området).

## Läge

| Bank | Område | Uppgifter ändrade | Anmärkning |
|---|---|---:|---|
| mato1 | tangent_sekant | 71 + 21 | ”Bestäm”-andel 29 % → 20 %; inledningen ”För funktionen f gäller att” 46 → 25 av 138 (”Kurvan y = …”, ”Grafen till f(x) = … har en tangent i punkten där …”, ”En sekant till kurvan …”), `mato1_topp_tangent_sekant_3.py`; 1.1211/1.1221 fick egna formuleringar (identiska texter stoppas av ma3-tangent-sekant-2). Kloner 1.1070–1.1077 (åtta kort med samma mall) föreslås slås ihop – fråga användaren. |
| mato1 | gransvarde | 33 | Redan nära NP (”Beräkna lim …”). Ändrat: ”Tabellen/Grafen visar”, ”modelleras av” (fiskar, harar, bävrar, jordens befolkning), metatext (”visa hur du tänker”, ”Visa hur du kommer fram till det.”), ”Vad är lim …?”, ”skriva maskin”, samma ring-förklaring i fyra kort. Kloner att fråga om: 1.29 = 3.03 och 1.09 = 1.488 (samma gränsvärde), 1.44 = 1.136, och fem triviala lim(x + a) 1.103–1.115. |
| mato1 | kontinuitet | 55 + 1 ledtråd | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (120 kort) läst. `mato1_topp_kontinuitet.py` och `tools/ma3c-kontinuitet-sprak-2026-12-16.py`. Ändrat: ”Grafen/Tabellen visar” (8), samma ringförklaring i fem kort (kvar i två, kortare), ”Vilket värde ska f(a) få …” i tio kort varierat (”Definiera f(−2) så att …”, ”Hur ska f(3) definieras …”, ”Vilket värde måste f(3) ha …”), mall ”man kan välja f(3) och få en kontinuerlig funktion” i fyra kort, ”Finns en unik lösning?”, ”höjden 1”, ”Rita f(x) = …”, ”Kontrollera sedan svaret algebraiskt”, numrerade villkor i 1.24, ”ett polynom och därför kontinuerlig”. Sammanhang: ugn som når 35 °C → växthus i timmar (1.1609), ”En temperaturmodell använder två uttryck” → kastrull på spisen (1.929), två bilar → bil och motorcykel (1.1616). NP:s ”Bestäm a så att funktionen … blir kontinuerlig” i 1.416, 1.503, 1.1450. ”För funktionen f gäller att” står kvar (användarens felrapport 1.65: inte ”ges av”; ”dessutom” bort). Facit, svar och tal oförändrade. Kloner kvar att fråga om: 1.260/1.278/1.133 (samma funktion), 1.118/1.157/3.39 (samma (x² − 9)/(x − 3)), 1.1452/1.1616 (samma mall). |
| mato1 | andringskvoter | 38 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (109 kort) läst. `mato1_topp_andringskvoter.py`. Ändrat: ”Grafen/Tabellen visar” i 26 kort (”Diagrammet visar” för sammanhang, annars ”Figuren visar grafen till f” och ”I tabellen visas”), samma vaga inledning ”Tabellen visar värden nära en punkt.” i 2.49 och 2.53, tre kort med samma tabellmening, x=2 utan formelsättning (2.1176, 2.1179, 2.1181), ”modelleras av”, ”en viss lutning” (2.810), ”ändringskvoten” för en cyklists medelhastighet (2.96), sex ”Bestäm” → ”Beräkna”/en fråga. Sammanhang: löparen med medelhastigheten 12,5 m/s i fyra sekunder (snabbare än världsrekordets toppfart) blev en galopperande häst (2.1143). Facit, svar och tal oförändrade. Rimlighet i övrigt kontrollerad (barnets viktminskning 7,7 % de tre första dygnen, bensin 7 l/h, Lisas varv). |
| mato1 | begreppet_derivata | 47 + 3 facitsvar | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (120 kort) läst. `mato1_topp_begreppet_derivata.py`. Mallserien ”En rörelse beskrivs av s(t) = … meter. Bestäm hastigheten vid t = … s.” (14 kort) fick egna sammanhang med samma tal och facit: sportbil, motorcykel, tåg, skidåkare, pulka, bob, cyklist, moped, löpare, rullskridskoåkare, leksaksbil, kälke, accelerationstävling och en robot som vänder (3.649); farterna är rimliga (3–22 m/s). Orimliga storlekar: ugnen som bara når 28–38 °C (3.952, 3.989, 2.763) blev sommardag, klassrum och växthus i timmar (facitsvaret ”°C per minut” → ”°C per timme”), cyklisten i 151 km/h (2.620) en leksaksraket, hissen i 26 m/s (2.131) en drönare. Språk: ”ges av”/”modelleras av”, ”Grafen/Tabellen visar”, ”den blå kurvan”/”den orange tangenten” (5.04, 2.1241, 2.1249), decimalkomma utan {,} i LaTeX (−1,5 visades som ”−1, 5” i fem kort), ”För en funktion gäller” utan f, ”definieras av”. Inga kort borttagna. Kloner kvar att fråga om: tank 3.953/3.987/3.1105, vagn 3.955/3.990, invånare 3.956/3.1044, stolar 3.957/3.1045, boll 3.984/2.754, cyklist 3.985/2.755. |
| mato1 | numerisk_derivering | 56 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (111 kort) läst. `mato1_topp_numerisk_derivering.py`. ”Rita f(x) = …” → ”Rita grafen/graferna till …” (17 kort), omvänd ordföljd ”För f(x) = …, bestäm …” och ”För familjen …, undersök …”, ”Funktionerna ges av”, ”Tabellen visar”, decimalkomma i LaTeX (f′(1,5), t = 5,0, s(2,99)), ”där funktionen har maximi- eller minimipunkt”, två matematikuttryck i följd (2.1840, och 2.1817 i begreppet_derivata). Klonserierna 2.334–2.338, 2.360–2.364, 2.369–2.373 och 2.712/2.713 fick olika formuleringar. 2.347: tredje fallet är nu ”ingen punkt med horisontell tangent” (a < 0), eftersom även a = 0 saknar extrempunkter. Sammanhang: kulan som rullar i 24 m/s efter 3 s (2.1277) blev en sportbil, leksaksbilen som rullar 7 m/s på golvet (2.1828) en radiostyrd bil. Facit och tal oförändrade. Noterat, inte ändrat: området innehåller många kort om extrempunkter och största/minsta värde (2.324–2.373) som hör hemma i derivatans tillämpningar; flytt av område är lärarens beslut. |
| mato1 | derivatans_definition | 6 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (101 kort) läst; redan i gott skick. `mato1_topp_derivatans_definition.py`. ”Tabellen visar”/”Grafen visar kvoten”, punkter som ”ligger vid” ett x-värde (2.1144, 2.1145), två kort med samma ”Ett föremål rör sig så att sträckan …” (2.1646 blir en cyklist). Fråga läraren: 2.806 och 2.817 är samma uppgift (f′(2) för f(x) = 1/x med definitionen). |
| mato1 | deriveringsregler | 31 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (143 kort) läst. `mato1_topp_deriveringsregler.py`. 15 kort med omvänd ordföljd ”För f(x) = …, bestäm f′(a).” växlar nu mellan ”Bestäm f′(a) för …”, ”För funktionen f gäller att … Beräkna f′(a).” och ”Beräkna f′(a) när …”. ”ges av” (2.623, 2.1169), ”Grafen visar f(x) = …”, tomma ”Bestäm värdet.” i 2.210 och dess delkort, ”För polynomfunktionen gäller”, ”Funktionen kan skrivas”, ”För x ≠ 0 gäller”. Drillserien 2.285–2.300 behåller ”Bestäm f′(x) då”, varannan säger ”Derivera”. |
| mato1 | derivata_polynom | 23 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (123 kort) läst. `mato1_topp_derivata_polynom.py`. x utan formelsättning (”x-värden”, ”För vilka x”), ”f(x) har lutningen” (det är grafen som lutar), ”Derivatan är f′(x) = …” utan funktion, ”För en funktion gäller” utan f, ”Bestäm a,b”, ”För a ≠ −2 definieras”, ”På vilket område”, ”Tabellen visar”, ”Funktionerna … har samma lutning” (graferna); samma inledning i 2.42/2.46 och 2.422/2.423 varierad. Fråga läraren: 2.237 och 2.253 är nästan samma uppgift. |
| mato1 | derivata_potens | 22 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (142 kort) läst. `mato1_topp_derivata_potens.py`. ”Funktionen … går genom punkten” (grafen), ”tangent till y = …” utan ”kurvan” (12 kort), ”Funktionerna är …”, ”horisontell tangent i x = 2”, ”Identifiera felet”, ”Efterfrågan beskrivs av”; 2.1545 fick ett sammanhang (en hockeypuck som bromsas in, 3 m/s efter 1 s). Fråga läraren: mallserien 2.62/2.66/2.70/2.74/2.78 (samma polynom där bara två koefficienter byts) och 2.14–2.26 med samma ”Derivera. Endast svar krävs.”. |
| mato1 | tangenter | 84 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (186 kort) läst. `mato1_topp_tangenter.py`. Mallserien ”Vi drar en tangent till kurvan … Tangentens ekvation kan skrivas y = kx + m. Bestäm m.” (18 kort) växlar nu mellan fyra formuleringar, serien ”Bestäm tangentens riktningskoefficient vid x = …” (8 kort) mellan tre. x och y utan formelsättning i ett trettiotal kort, ”ges av”/”ges funktionen”, ”Grafen/Figuren visar f(x) = …”, ”Låt”, ”betraktas”, ”i termer av”, ”tangent till y = …” utan ”kurvan”, identisk text i 2.39/2.43, decimalkomma i LaTeX (2.553), ”har en tangent lutningen” (2.61), ”Tangenten till en graf … funktionens värde i tangeringspunkten” → f(2) (2.767/2.768). Facit och tal oförändrade. Fråga läraren (samma uppgift två gånger): 2.11/2.400, 2.15/2.402, 2.23/2.403, 2.218/2.260, 2.568/3.210, 2.629/2.764, 2.742/3.1094 och 3.211/2.567 (derivata_polynom). |
| mato1 | derivata_a_x | 11 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (103 kort) läst; redan i gott skick. `mato1_topp_derivata_a_x.py`. Omvänd ordföljd ”För f(x) = …, bestäm …” och ”För f(x) = 7^x:”, x/y utan formelsättning, ”beskriver en tillväxt”, ”har formen”; två av de fyra klonerna 2.28–2.40 varierade. Behållet: ”En storhet ökar med 3 % per tidsenhet” (2.511, 2.512, 2.1676), eftersom ledtråd och facit bygger på tidsenheten. Fråga läraren: 2.109 och 2.408 är samma uppgift. |
| mato1 | talet_e | 19 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (80 kort) läst. `mato1_topp_talet_e.py`. x, A, k, M, t och punkter utan formelsättning, ”tangenten vid x = 0”, ”Grafen/Figuren visar f(x) = …”, ”Funktionerna … har samma funktionsvärde” (graferna skär varandra), ”En funktion har formen”, ”ges av”, ”Derivatan är …” utan funktion, ”funktionen … har punkterna … på grafen”. Fråga läraren: 2.427 och 2.707 är samma uppgift. |
| mato1 | naturliga_logaritmer | 20 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (82 kort) läst. `mato1_topp_naturliga_logaritmer.py`. Variabler och punkter utan formelsättning (a, b, p, q, x, S, U, T, t, M, ”−2”, ”0 &lt; p &lt; 100”), ”modelleras av”/”ges av” (bakterier, celler, pojkars längd, elefantfoster), ”Grafen/Tabellen visar”, ”En funktion har formen”. |
| mato1 | exp_tillampningar | 11 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (89 kort) läst; modelleringsuppgifterna 2.780–2.799 redan i gott skick. `mato1_topp_exp_tillampningar.py`. ”t = 1” och ”Vid t = 0” formelsatta, ”Tabellen visar” i början av meningen, ”ges av”, ”Derivatan är” utan funktion, ”En exponentialfunktion … uppfyller”; fyra av elva ”modelleras av” varierade. |
| mato1 | derivata_exponential | 22 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (94 kort) läst. `mato1_topp_derivata_exponential.py`. ”Tabellen/Grafen visar” i början av meningen (nio kort), ”Kurvan … innehåller en punkt”, x/y utan formelsättning, ”Funktionen … är given”, ”Funktionen g är g(x) = …”, ”För f(x) = … har en räknare gett”, ”har samma värde vid x = 0” (graferna skär varandra). |
| mato1 | andraderivatan | 29 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (83 kort) läst. `mato1_topp_andraderivatan.py`. Åtta identiska texter (2.85–2.120) fick två inledningar och fyra frågeformuleringar, så att alla blir olika. ”Grafen visar f” → ”Figuren visar grafen till f”, x utan formelsättning, ”Dessutom är”, ”Funktionen … är given”, ”Tabellen visar”, ”gäller” → ”gäller att”. Fråga läraren: ett tiotal kort (2.85–2.120, 2.266, 2.273, 2.374, 2.380, 2.418, 3.221, 3.245, 3.611, 3.612) handlar om växande/avtagande och extrempunkter snarare än andraderivatan. |
| mato1 | extrempunkter | 126 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (273 kort) läst. `mato1_topp_extrempunkter.py` (en del byten genererade ur områdesdumpen). ”Derivatan är f′(x) = …” utan att funktionen nämns (51 kort) fick tre växlande formuleringar; x, y och f utan formelsättning (”x-värde”, ”x-koordinat”, ”har f en”); ”separata x-områden” → ”skilda intervall”; ”Grafen/Figuren visar f′” → ”Figuren visar grafen till f′”; ”För funktionen gäller”, ”Derivatan är positiv före …”. Fråga läraren: nio kort ”Hur många nollställen har derivatan?” för en faktoriserad andragradsderivata (3.829, 3.835, 3.837, 3.844, 3.854, 3.866, 3.873, 3.881, 3.915) har alla svaret 2. 2.691 och 2.718 är samma uppgift. |
| mato1 | derivatan_och_grafen | 38 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (99 kort) läst. `mato1_topp_derivatan_och_grafen.py`. x, f, f′ och punkter utan formelsättning (särskilt 3.1233–3.1245), ”Grafen visar f′” → ”Figuren visar grafen till f′”, ”separata x-områden” → ”skilda intervall”, ”Funktionen … är given”, ”För f(x) = …, ge …”, ”Beskriv f:s växande … intervall”. Tre par identiska texter skildes åt (3.363/3.780, 3.644/2.610, 2.647/2.655). |
| mato1 | problemlosning_derivata | 12 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (83 kort) läst; tillämpningarna är redan i gott skick. `mato1_topp_problemlosning_derivata.py`. x och a utan formelsättning, ”För funktionerna (f(x) = …), bestäm …”, modeller utan sammanhang (”En intäktsmodell är”, ”En kostnadsmodell är”, ”Temperaturen modelleras av”), ”Kurvan är y = …”, en mening som börjar med en formel. |
| mato1 | storsta_minsta | 24 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (98 kort) läst. `mato1_topp_storsta_minsta.py`. x utan formelsättning (”x-värde”, ”x-koordinaten”, ”x-axeln”), ”Bestäm största värdet” → ”Bestäm det största värdet”, ”En kostnadsmodell är”, ”med definitionsintervallet …, bestäm”, ”grafen till f(x)”. Fråga läraren: drillmallarna ”f(x) = −(x − a)² + b, vilket är funktionens största värde?” och ”Ange värdemängden till …” finns i 5–6 nästan likadana exemplar vardera. |
| mato1 | extremvarde_modellering | 19 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (149 kort) läst; optimeringsproblemen är redan i gott skick. `mato1_topp_extremvarde_modellering.py`. x och y utan formelsättning (”x-axeln”, ”y-axeln”, ”y-led”, ”det x som”), ”grafen y = …” → ”kurvan y = …”, ”Funktionerna … är givna”, ”Bestäm största area”, ”maxarean i termer av a”, ”Tabellen visar”. Fråga läraren: drillmallen ”En rektangel har omkretsen … Om ena sidan är x cm …” finns i sju exemplar (2.689, 3.868, 3.879, 3.883, 3.933, 3.935, 3.1049), hagen mot en vägg i fyra (3.345, 3.885, 3.911, 3.1065). |
| mato1 | fler_extremvarde | 11 | Kvalitetslyft fas 5 (Claude Opus 5.5), hela området (94 kort) läst; tillämpningarna är redan i gott skick. `mato1_topp_fler_extremvarde.py`. ”Grafen visar” i början av meningen, modeller där en variabel saknar betydelse (t, x), ”Två modeller ges av”, ”i x = 5” → ”i punkten där x = 5”, ”För f(x) = … gäller”. |

Samordning: `agent/KVALITETSLYFT_2026-12-16.md` (fas 5, redaktionell granskning) är samma arbete; den här sessionen för in sina områden där.

## Mallkloner sammanslagna (användarbeslut 2026-12-16: ”ja, jag håller med ditt förslag”)

Byggskript `tools/bygg-ma3-mallkloner-2026-12-16.py` (byter objekten textuellt, kan köras om), test
`tools/ma3-mallkloner-2026-12-16.test.js`; `tools/ma3-gransvarden-2026-10-24.test.js` ändrat med kommentar.

- tangent_sekant: 1.1070 kvar (algebraisk grundversion). 1.1073 blev figuruppgift (graf till f(x) = x²/4 + 1 med
  A, P, B och tangenten y = x: sekant AB = 1, sekant PB = 1,5, tangent i P = 1; facit påpekar att tangenten är
  parallell med AB). 1.1075 fick sammanhang (Lina cyklar, s(t) = t² + 2t: 6 m/s, 10,1 m/s, h + 10, 10 m/s med
  rimlighetskontroll 36 km/h). Borttagna: 1.1071, 1.1072, 1.1074, 1.1076, 1.1077.
- gransvarde: 1.103 fick a)–c) (lim(x + 1), lim(x − 3), lim(x + 4)); borttagna 1.106, 1.109, 1.112, 1.115.
  Borttagna dubbletter: 3.03 (= 1.29) och 1.488 (= 1.09 utan förklaringsdelen).
- 1.44 (tabell) och 1.136 (algebraiskt) står kvar: samma gränsvärde men olika representation och metod.
- Renderat och läst: fråga, figur, facit och ledtrådar för 1.1073, 1.1075 och 1.103.
