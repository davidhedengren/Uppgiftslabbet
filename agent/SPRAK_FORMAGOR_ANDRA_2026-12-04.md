# Andra språkgenomläsningen och förmågekontroll i matematikbankerna (från 2026-12-04)

Användaren 2026-12-04: ”Fortsätt granska språket och uppgifterna i matematikbankerna, gör även en extra kontroll att
förmågorna är korrekt taggade i varje uppgift.” Ordning: Ma2 först (undervisas nu), sedan Ma1, Ma3c, Ma4 och Ma5.

## Arbetssätt

- Ett område (`omr`) i taget. Varje uppgift och delkort läses för hand med text, nivå och förmågor samtidigt.
- **Språk** följer stilguiden i [SPRAKOMSKRIVNING_INSTRUKTION.md](SPRAKOMSKRIVNING_INSTRUKTION.md). Ändringarna står
  per uppgift i `tools/sprak/omskr/<bank>_andra_kap<n>.py` (nyckeln `ers`: exakta delsträngsbyten i `t`,
  `spelIntro` och delkortens text) och förs in med `tools/sprak/apply.py`. Facit, svar, nivåer och ID:n ändras inte.
- **Förmågor** följer [förmågoreglerna](PEDAGOGISKA_REGLER.md#förmågor-och-provpoäng-i-matematik) och bedömningsgrunderna
  i [MATEMATIK_FORMAGOR_2026-12-02.md](MATEMATIK_FORMAGOR_2026-12-02.md). Den här omgången gäller alla taggar:
  resonemang bara där uppgiften ber om en motivering, ett bevis eller en bedömning; begrepp där en tolkning eller ett
  begrepp prövas; procedur där eleven räknar (även i bevis och problemlösning). Besluten står i
  `tools/fixtures/matematik-formagor-2026-12-04.json` och förs in med `tools/matematik-formagor-2026-12-04.py`.
  Problemlösning tas inte bort där granskningen 2026-11-24 behöll den, och kommunikation rörs inte.
- Skydd: `tools/sprak-2026-11-17.test.js` och `tools/matematik-formagor-2026-12-04.test.js`.

## Läge

| Datum | Bank | Område | Språk | Förmågor | Anmärkning |
|---|---|---|---:|---:|---|
| 2026-12-04 | ma2 | multiplicera_parenteser | 5 | 5 av 46 | Endast svar krävs (1.83), x-termen som direkt fråga (1.1004), enhet ur frågan (1.1007, 1.1092), ramen utan parentes (1.1100). Resonemang bort där ingen motivering efterfrågas (1.02, 1.04, 1.244, 1.330), procedur till i beviset 1.331. 1.1096 och 1.1099 behåller problemlösning (2026-11-24). |
| 2026-12-04 | ma2 | konjugatregeln | 6 | 8 av 45 | ”miniräknare” heter ”räknare” (1.338, 1.339, 1.1115, 1.1117), 1.1219 är en direkt uppmaning, svarsordningen i 1.333 står i kgInstruktion. Resonemang bort där ingen motivering efterfrågas (2.666, 2.670, 2.672, 1.1119, 1.333, 1.338); procedur till i problemlösningsuppgifterna 1.333, 1.338, 1.339 och 1.1120. |
| 2026-12-04 | ma2 | rata_linjens_ekvation | 3 | 4 av 50 | Endast svar krävs (1.66), Motivera ditt svar (1.58, 1.1083 som är en ja/nej-fråga). Resonemang bort i A-uppgifterna 1.17 och 1.90 där ingen motivering efterfrågas; där krävs en egen strategi (problemlösning). Procedur till i 1.349. |
| 2026-12-04 | ma2 | bestamma_linjara_funktioner | 5 | 6 av 51 | 1.1071 som en mening (”För den linjära funktionen f gäller att …”), Motivera ditt svar (1.138), ”Priset beror linjärt på sträckan” (1.1067), enhetsinstruktionerna i kgInstruktion borttagna där svarsrutan visar enheten (1.1069, 1.706). Resonemang bort där ingen motivering efterfrågas (1.11, 1.16, 1.82, 1.87, 1.105, 1.193); A-uppgifterna 1.11, 1.16 och 1.82 kräver en egen strategi. |
| 2026-12-04 | ma2 | linjara_representationer | 5 | 6 av 52 | Motivera ditt svar (1.123), tabellen nämns i 1.232, ”beror på” och x/y i LaTeX (1.1058), ”totalt” i stället för ”sammanlagt” (1.1238), ”g ges av” (1.1240). Modellering till där eleven själv tecknar en funktion ur en situation (1.1049, 1.1059) eller tolkar en konstant i sammanhanget (1.234 b, 1.1056). Resonemang bort i A-uppgifterna 1.233 och 1.340, som kräver en egen strategi. |
| 2026-12-04 | ma2 | kvadreringsreglerna | 5 | 9 av 49 | Endast svar krävs (1.222), ”räknare” i stället för ”miniräknare” (1.1021–1.1023, 1.1106). Resonemang bort där ingen motivering efterfrågas (1.24, 1.69, 1.95, 1.135, 1.212, 2.669, 2.673); i 1.95 och 1.212 prövas att båda tecknen ger en kvadrat (begrepp), A-uppgifterna kräver en egen strategi. Procedur till i 1.1108 och 1.1109. |
| 2026-12-04 | ma2 | linjara_ekvationssystem | 6 | 9 av 52 | Motivera ditt svar (1.198, och ja/nej-frågorna 1.936 och 1.937), x och y i LaTeX (1.946, 1.1194), ”Fem gånger det första talet minus det andra talet är 23” (1.1195). Oändligt många eller inga lösningar prövar begreppet (1.30, 1.79, 1.260, 1.279: begrepp i stället för resonemang). Resonemang bort i A-uppgifterna 1.257 och 1.306 där ingen motivering efterfrågas; procedur till i 1.351. |
| 2026-12-04 | ma2 | substitutionsmetoden | 11 | 9 av 52 | x, y, a, b och k i LaTeX (1.318, 1.320, 1.904, 1.905, 1.909, 1.911, 1.913, 1.915, 1.1210), ”Använd substitutionsmetoden” (1.913), Motivera ditt svar där eleven ska avgöra något (1.60, ja/nej-frågan 1.916). Felsökningen 1.319 och tolkningen av 0 = 5 i 1.1213 prövar begrepp; 1.320 och 1.1214 kräver ingen motivering. A-uppgifterna 1.327, 1.328 och 1.341 kräver en egen strategi (problemlösning) och räkning. Att lösa ut y (1.911) är procedur. |
| 2026-12-04 | ma2 | additionsmetoden | 7 | 2 av 43 | 1.145 börjar med Ahmed och Sara i stället för ”Betrakta systemet”, x och y i LaTeX (1.920, 1.923, 1.926, 1.930, 1.933, 1.935), ”Bestäm x och y så att båda ekvationerna stämmer” (1.933). A-uppgifterna 1.61 och 1.149 frågar efter antal lösningar utan motivering: begrepp och problemlösning i stället för resonemang. |
| 2026-12-04 | ma2 | grafisk_losning_ekvationssystem | 5 | 14 av 53 | x och y i LaTeX (1.225, 1.1179, 1.1181, 1.1232), Motivera ditt svar i ja/nej-frågan 1.992. Avläsning och tolkning av skärningspunkten är begrepp, inte procedur (1.28, 1.62, 1.107, 1.228, 1.229). Resonemang bort där ingen motivering efterfrågas (1.28, 1.118, 1.225, 1.230, 1.1234); kvar där eleven ska förklara eller bedöma. 1.217 tolkar prismodellerna i sammanhanget (modellering). A-uppgifterna 1.230, 1.329 och 1.342 kräver en egen strategi. |
| 2026-12-04 | ma2 | speciella_ekvationssystem | 5 | 17 av 47 | 1.89 börjar ”Ekvationssystemet nedan innehåller konstanten a” i stället för ”Betrakta”, a, c och m i LaTeX (1.323, 1.324, 1.1163), Motivera ditt svar i ja/nej-frågan 1.693. Att avgöra antalet lösningar eller bestämma en parameter för ett visst fall prövar begrepp och räkning, inte resonemang, när ingen motivering efterfrågas (16 uppgifter); kvar i 1.89 b och 1.141 som ber om en förklaring. A-uppgifterna 1.31, 1.115 och 1.343 kräver en egen strategi. |
| 2026-12-04 | ma2 | ekvationssystem_tre_obekanta | 7 | 5 av 51 | 1.131 börjar ”Ekvationssystemet nedan innehåller konstanten c” i stället för ”Betrakta”, ”Lös systemet algebraiskt” (1.272), a, b, c, x, y och z i LaTeX (1.976, 1.979, 1.1183), Motivera ditt svar i ja/nej-frågorna 1.972 och 1.973. A-uppgifterna 1.77 och 1.344 kräver en egen strategi (problemlösning); 1.77 ber inte om någon motivering. 1.976 är ren räkning. |
| 2026-12-04 | ma2 | ekvationssystem_tillampningar | 5 | 3 av 56 | Motivera ditt svar (1.38 b), x och y i LaTeX (1.951, 1.960, 1.963, 1.966). Resonemang bort i 1.117 och 1.223 där ingen motivering efterfrågas; procedur till i 6.04 där eleven också löser systemet. Noterat men inte ändrat: 1.88 och 1.312 har samma text (E respektive C), liksom 1.291/1.293 och 1.292/1.294 i tre obekanta. |
| 2026-12-04 | ma2 | faktorisering | 5 | 2 av 50 | Endast svar krävs (1.280), ”räknare” i stället för ”miniräknare” (1.307, 1.1045, 1.1131), x i LaTeX (1.1040). Procedur till i 1.1129, där motiveringen bygger på faktoriseringen n(n − 1); problemlösning till i 1.253 b, som kräver en egen strategi. |
