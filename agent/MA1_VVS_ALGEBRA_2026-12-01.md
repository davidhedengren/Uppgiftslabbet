# Ma1a: lärarens repetitionsblad i algebra (VVS & ventilation), 2026-12-01

## Källa och omfattning

Användaren laddade upp ”Repetition algebra – grund” (tio blad med facit, 134 uppgifter) och ”Repetition algebra –
C–A” (blad 1–4 och ”Uppgifter på C–A-nivå”, 56 uppgifter) med uppdraget ”Lägg in dessa uppgifter i banken, det är
framförallt till Ma1a för VF” (VVS & ventilation, år 1). PDF-filerna sparas inte i repot.

189 nya uppgifter, 1.1705–1.1893, i Ma1 kapitel 1 (Algebra och ekvationer). Alla har `kurs: ["1a"]` och
källspårning i `kallaBlad` (prov, blad, uppgiftsnummer). Fältet heter inte `kallaProv`, eftersom det fältet hör till
provvarianterna 2026-10-09 och deras test räknar alla uppgifter som har det. Uppgifterna ligger i befintliga
områden och delmoment efter sitt matematiska innehåll. Bankens tidigare uppgifter är oförändrade.

- 134 E-uppgifter (grund), 29 C och 26 A (C–A-bladen, enligt lärarens märkning per uppgift). Träningsnivå:
  E 1–2, C 3, A 4–5, bedömd per delkort.
- 47 uppgifter har deluppgifter, sammanlagt 256 elevkort. Förklaringsfrågor (”Förklara varför …”, ”Beskriv …”,
  ”Är 100 ett tal i talföljden?”) är öppna på papper och har klickbara alternativ med kommentarer i Kunskapsgymmet.
- Miniräknare följer lärarens märkning ”Utan räknare”/”Med räknare” (13 uppgifter med räknare). GeoGebra är av.
- 13 egna SVG-figurer: röret AC, ventilationsgallret, plåtar och kanaltvärsnitt, plåtdetaljen (parallelltrapets),
  trianglarna (ritade med rätt vinklar), rörstället och upphängningarna. Trapetset och plåten med urklippt hörn är
  ritade i skala.
- Varje facit är skrivet för hand enligt `agent/FACITMALL.md`: numrerad steglista med rubriker för just uppgiften,
  utskriven regel (kvadrerings-, konjugat- och pq-regeln står i rubriken där den används) och en svarsrad. Svaren
  är kontrollerade med sympy i byggskriptet.

## Avvikelser från lärarens blad

- **Grund, Lösa problem med ekvationer 4 (1.1776):** figuren gick inte ihop. Med överkant 7, sned sida 5, lodrät sida
  x och underkant 2x ger omkretsen 36 cm x = 8, men då är den sneda sidan √(9² + 8²) ≈ 12 cm, inte 5. Nu är
  överkanten 4 cm och den sneda sidan 10 cm, så att x = 6 ger en riktig figur (8² + 6² = 10²). a) 3x + 14,
  b) omkretsen 32 cm och den längsta sidan 12 cm.
- **Lärarens facit hade trasiga exponenter:** ”7 − 3x^{3y2} + 6xy³” (Uttryck med parenteser 4 d) är 7 − 3x³y² + 6xy³,
  ”9x² − 3xy − 3x^{2y} + xy²” (Multiplikation 9) är 9x² − 3xy − 3x²y + xy², och i C–A blad 2 uppgift 9 ska det
  stå −x²y. I C–A blad 2 uppgift 10 stod ”6x^{2y} − 9xy” i själva frågan; den lyder nu 6x²y − 9xy (svar 3xy(2x − 3)).
- **C–A blad 4 uppgift 3** (serviceavtal A och B) är samma uppgift som grund ”Lösa problem med ekvationer” 12 och
  ingår en gång (1.1784).
- **Lösa problem med ekvationer 2:** ”Tillsammans med lärlingen Dan … har de tre gånger så mycket erfarenhet som
  Bea” kunde läsas som ”de tre”. Nu: ”Lärlingen Dan har 2 års erfarenhet. Tillsammans har de fyra tre gånger så
  mycket erfarenhet som Bea.” Svaret är detsamma som i lärarens facit.
- **Uttryck med parenteser 8:** ”den sammanlagda längden” är omskriven enligt stilguiden (”hur långa … är
  tillsammans”).
- **C–A blad 3 uppgift 8:** ”Vilken av ekvationerna saknar lösning?” var ordagrant samma text som 1.1565; nu
  ”En av ekvationerna nedan saknar lösning. Vilken?”.
- **Svarsinstruktioner** står i `kgInstruktion` (beslut 2026-11-23): ”Svara exakt.” (Lösa ekvationer 1),
  ”Svara med en decimal.” (Formler 14 c). ”Och svara exakt” i Lösa ekvationer 15 är borttaget, eftersom svaren är
  heltal. ”Endast svar krävs/fordras” och ”Redovisa din lösning” står kvar som i lärarens blad.
- **Visa att …** (Förenkla 15 b, Lösa problem 3 a) frågar i Kunskapsgymmet efter beloppet, så att kortet kan rättas.

## Kontroller

- `kg-sjalvrattning-kontroll.cjs`: Kunskapsgymmets egen facitkontroll (`kvFacit`) passerar alla 303 kort i de nya
  uppgifterna. Rätt svar godtas och fel svar underkänns för 233 kort. 46 kort är prövade med elevnära skrivsätt
  (x = 9/4 och 2,25, ”4 timmar”, ”80 liter”, ”K = 500 + 700t”, (y + 4)/5 och 0,2y + 0,8, 3x/2 − 1500, −35/4 och
  −8,75, ”T = Q/(UA)”). Medvetet underkända: (x + 2)(x + 4) när uppgiften säger förenkla, och ”ΔT = …” (eleven
  ombeds skriva T).
- Alla 2 658 matematikuttryck i text, facit, ledtrådar och alternativ renderas av KaTeX. I 390 px bredd flödar inga
  facitrader eller figurer över (tio för långa rader är uppdelade).
- Validatorn: ERROR och WARNING oförändrade, åtta nya INFO om liknande texter (lärarens rutuppgifter och procentuppgiften).
- Skydd: `tools/ma1-vvs-algebra-2026-12-01.test.js`. Byggskript: `tools/bygg-ma1-vvs-algebra-2026-12-01.py` med
  uppgifterna i `tools/ma1_vvs_algebra/`.

## Uppgifts-ID:n

| Blad | ID:n | Områden |
|---|---|---|
| Grund · Förenkla och tolka uttryck | 1.1705–1.1719 (15) | algebraiska_uttryck, forenkla_uttryck, formler |
| Grund · Lösa ekvationer | 1.1720–1.1739 (20) | linjara_ekvationer, ekv_flera_variabeltermer |
| Grund · Uttryck med parenteser | 1.1740–1.1751 (12) | forenkla_uttryck, multiplicera_uttryck |
| Grund · Ekvationer med parenteser | 1.1752–1.1762 (11) | ekv_parenteser |
| Grund · Ekvationer med bråk | 1.1763–1.1772 (10) | ekv_brak, ekv_problemlosning |
| Grund · Lösa problem med ekvationer | 1.1773–1.1784 (12) | ekv_problemlosning |
| Grund · Multiplikation av flera parenteser | 1.1785–1.1804 (20) | multiplicera_uttryck |
| Grund · Faktorisering | 1.1805–1.1816 (12) | faktorisering, ekv_brak |
| Grund · Formler | 1.1817–1.1833 (17) | formler |
| Grund · Mönster och talföljder | 1.1834–1.1838 (5) | monster_samband |
| C–A · Blad 1 – Uttryck och förenkling | 1.1839–1.1849 (11) | algebraiska_uttryck, ekv_brak |
| C–A · Blad 2 – Parenteser och faktorisering | 1.1850–1.1859 (10) | forenkla_uttryck, multiplicera_uttryck, faktorisering |
| C–A · Blad 3 – Ekvationer | 1.1860–1.1868 (9) | linjara_ekvationer, ekv_brak |
| C–A · Blad 4 – Mönster, formler och problemlösning | 1.1869–1.1876 (8) | monster_samband, formler, ekv_problemlosning |
| C–A · Uppgifter på C–A-nivå | 1.1877–1.1893 (17) | ekv_flera_variabeltermer, ekv_parenteser, algebraiska_uttryck, forenkla_uttryck, multiplicera_uttryck, formler, ekv_problemlosning, monster_samband, ekv_brak |
