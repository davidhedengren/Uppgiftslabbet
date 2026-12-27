# AI1 – överlämning mellan sessioner

Följ [arbetsgången för AI](AI_ARBETSGANG.md). Lägg senaste passet överst och ersätt nästa steg med den mest angelägna öppna punkten.

## Nästa steg

1. Fortsätt med familjen **Vägkostnad i labyrinter**. Vid senaste mätningen låg alla 48 elevkort på nivå 3. Kontrollera om de enklare korten i angränsande familjer räcker som förövning. Läs minst fem exempel. Om steget är för stort, bygg kort på nivå 1–2 där eleven läser en enda vikt och summerar två steg. Kontrollera om start och mål kostar något. Sänk inte nivån på befintliga uppgifter enbart för att jämna ut tabellen.
2. Fortsätt parallellt med öppna provfall enligt 0.116–0.121. Prioritera samhällskonsekvenser och aktuella regler. Jämför först med lärarens genomgångar och kontrollera rättsliga källor. Skilj på rättsliga krav, etiska avvägningar och egna förslag. Nästa lämpliga fall är en bildgenerator, upphovsrätt och påverkan på människors arbete.
3. Fortsätt därefter område för område med en manuell granskning av nivåövergångar, språk, ledtrådar och typer av resonemang. Markera granskade familjer och ange ID:n. Kopplingen mellan plattformarna och färdiga kapitelpass återstår. Avsnitt 4–5 i arbetsgången beskriver de planerade funktionerna.

## 2026-12-27 – första inventeringen och sex provfall

**Underlag.** [Skolverkets ämnesplan ARTI](https://api.skolverket.se/syllabus/v1/subjects/ARTI), version 2 från 2025-07-01, nivå ARTI1000X. [SCEN-genomgångarna](AI_SCEN_2026-12-23.md) och [jämförelsen med AI-aktiviteter](AI_AKTIVITETER_2026-12-27.md) ger kopplingar till träningsdata, testdata, överanpassning, digitala spår, språk, ojämlika utfall och insyn. Nya tillämpningar använder påhittade situationer och resultat.

**Omfattning.** Nivåerna räknades för samtliga 25 områden och 50 familjer. Detta är en inventering av metadata. Den manuella granskningen har börjat med AI och data samt valda jämförelser i maskininlärning, bland annat 0.92–0.94, 0.97, 4.15–4.16, 4.98 och 4.157. Äldre fall behandlade bland annat ett träds djup, val av träningstillfälle och olika träffsäkerhet för grupper. Nu får eleverna också formulera egna förklaringar och föreslå hur ett beslut kan utvärderas.

Före passet hade alla områden minst ett kort vardera på nivå 1, 2 och 3. 118 av 147 kort på nivå 4–5 hörde till alfa–beta. Det säger något om vilka uppgifter som ger poäng på hög nivå, men inte hur bra eleverna resonerar. Efter passet finns 978 huvuduppgifter och 2 132 elevkort. Kör `node tools/ai-progression.cjs --familjer` för dagens siffror.

**Bedömning mot ämnesplanen.** Sökning, klassificering och modeller är lätta att hitta i banken. Praktisk träning måste också observeras i laborationer. En elev som väljer en lämplig modell har ännu inte visat att hen kan träna den. De nya fallen ger underlag för jämförelser mellan människor och AI samt resonemang om risker och konsekvenser. Sökning i huvudfrågorna gav inga träffar på exempelvis ”upphovsrätt”, ”dataskydd”, ”demokrati” eller ”energianvändning”. Det är skäl för närläsning, inte ett bevis för att innehållet saknas i alla former.

| AI och data | Första frågan | Fördjupning på papper |
|---|---|---|
| 0.116 Trafikskyltar | Skilj träning från test | Undersök om mörker påverkar resultatet och pröva en åtgärd. |
| 0.117 Musikapp | Skilj uppspelning från gillande | Väg många osäkra signaler mot få tydliga markeringar. |
| 0.118 Chattbot | Identifiera en praktisk nytta | Fördela ansvar mellan bot och personal och beskriv en kvarstående risk. |
| 0.119 Lån | Identifiera vilken uppgift som ger avdrag | Jämför två sätt att undvika att en grupp missgynnas. |
| 0.120 Talverktyg | Räkna ut antalet rätt för barn | Utforma ett rättvist test och diskutera begränsningar. |
| 0.121 Trafikljus | Beskriv nyttan för cyklisten | Väg upptäckt av missar mot skydd av privatlivet. |

**Kontroll.** De sex grundtexterna visas en gång med tre öppna frågor och bedömningsstöd i Uppgiftslabbet. I Kunskapsgymmet finns 18 frågor med svarsalternativ och återkoppling. Kontrollerade lokalt vid 390 och 1366 pixlars bredd i båda apparna. Ett rätt och ett felaktigt svar provades per spelkort och bredd. Regressionstester finns i tools/ai-resonemang-2026-12-27.test.js.
