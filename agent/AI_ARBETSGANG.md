# Så arbetar vi med AI-banken

Läs detta vid varje uppdrag om Artificiell intelligens nivå 1. Börja med [senaste granskningen och nästa steg](AI_PROGRESSION.md). Följ även [nivåbesluten](AI_NIVAINDELNING.md) och de gemensamma [arbetsreglerna](ARBETSINSTRUKTION.md). Om användaren säger ”fortsätt”, ta nästa öppna punkt i loggen. Uppdatera loggen efter passet.

## Underlag vid varje granskning

1. Läs motsvarande genomgång i [SCEN](https://github.com/davidhedengren/SCEN/tree/main/presentationer). Utgå från lärarens exempel, begrepp och ordningsföljd. [Kartläggningen av åtta presentationer](AI_SCEN_2026-12-23.md) visar en tidigare version. Kontrollera vad som ändrats.
2. Jämför med [AI-aktiviteter](https://github.com/davidhedengren/AI-aktiviteter) och [aktivitetskartan](AI_AKTIVITETER_2026-12-27.md). Pröva vad eleven ser, gör och kan dra för slutsats. Kontrollera regler som gränsvärden, poäng, ordning mellan grenar och vad figurerna visar. Skapa självständiga övningar med egna exempel. Markera fördjupning när aktiviteten går längre än genomgången.
3. Läs [Skolverkets ämnesplan](https://api.skolverket.se/syllabus/v1/subjects/ARTI). Välj courses-posten med kod ARTI1000X, dess centrala innehåll och ämnets betygskriterier. Skilj mellan vad ämnesplanen kräver, vad som finns i materialet och vad läraren bekräftat att klassen gjort. Notera version och luckor. En simulering i repot visar inte i sig att den ingår på provet.

## Fem arbetsområden

Prioritera **1 och 3 tillsammans**. Använd vardagsfallen i 2 när du fyller luckor. Gå därefter vidare med kopplingar och repetition.

### 1. Kontrollera progressionen i varje område

Kör `node tools/ai-progression.cjs` i Uppgiftslabbet. Läs sedan uppgifterna i stigande svårighet inom varje familj. Kontrollera även delkort, facit, ledtrådar och figurer. Antal är ett urvalsstöd. Läs särskilt det enklaste och det svåraste kortet på vardera nivå 1–3. Leta efter dolda förkunskaper, hopp mellan steg och distraktorer som avslöjar svaret.

| Träningsnivå | Vad eleven ska kunna göra |
|---|---|
| 1 | Känna igen ett begrepp, läsa av en figur eller göra ett enda steg. |
| 2 | Tillämpa en given regel, räkna enkelt eller följa en kort algoritm. |
| 3 | Koppla ihop flera steg, tolka ett resultat eller förklara ett samband. |
| 4 | Jämföra och värdera lösningar med stöd av konkreta exempel. |
| 5 | Resonera nyanserat, pröva antaganden eller generalisera till ett nytt fall. |

Behåll beslutade undantag för bland annat spelträd. Alla områden behöver inte alla fem nivåer. Lägg svårigheten i det som ska prövas. Skriv kort på nivå 1–3, förklara nödvändiga fackord och visa varje gemensam förutsättning en gång. Låt a, b och c tillföra var sin fråga. Ge mängdträning med variation i både situation och tänkande.

### 2. Använd vardagsfall

Välj ett beslut som eleven kan förstå, exempelvis musikförslag, en robotdammsugares väg, ett lån, trafikskyltar eller nästa ord i en text. Skriv vad modellen får veta, vad den ska göra och vem som påverkas. Använd påhittade data. Undvik att tillskriva en verklig tjänst en viss algoritm utan stöd.

### 3. Bygg resonemang för prov och träning

Låt en kort grundtext bära flera frågor. Börja med en observation, be sedan om en förklaring och låt eleven till sist jämföra lösningar, väga följder eller visa hur ett förslag kan prövas. Ett exempel är en modell med 98 % rätt på träning och 62 % på test. Skillnaden kan tyda på överanpassning. Även andra orsaker är möjliga.

- **Uppgiftslabbet** visar öppna frågor i t. Skriv exempel på godtagbara svar och konkreta bedömningsanvisningar i s. Visa vad som gör ett resonemang enkelt, utvecklat eller nyanserat i just detta fall. Godta andra välgrundade svar. Bedöm varje del för sig och följ gällande poängmodell.
- **Kunskapsgymmet** använder spelIntro och spelDelar. Samma situation kan övas med självständiga svarsalternativ och återkoppling för varje alternativ. Undvik bokstavshänvisningar, avslöjanden mellan delar och upprepad grundtext. En flervalsfråga mäter igenkänning av resonemang. Den visar inte ensam att eleven kan formulera ett eget resonemang.
- Kontrollera även jämförelser människa–AI, normer, lagar, transparens och konsekvenser för samhälle och miljö. Kontrollera rättsliga påståenden mot aktuella primärkällor. Lokala E/C/A-poäng är bedömningsstöd för delar och ger inte automatiskt ett ämnesbetyg.

### 4. Koppla ihop plattformarna

Planerad funktion per område är **Se genomgång** i SCEN, **Utforska själv** på ai-aktiviteter.se och **Träna** i Kunskapsgymmet. Kartlägg först rätt publika länkar per område, testa mobil, dator och återgång till vald träning. Visa bara relevanta fungerande länkar. Elever ska kunna lösa fristående uppgifter utan extern inloggning.

### 5. Skapa diagnoser och repetitionspass

Planera 15–25 kort per kapitel inför prov. Börja med en kort diagnos, variera delmoment och låt resultatet styra nästa träning. Ett exempel med 20 kort är 6 på nivå 1, 7 på nivå 2, 5 på nivå 3 och 2 fördjupningar om de ingår i provet. Kontrollera faktisk tidsåtgång och kedjade kort. Komplettera självtestet med en öppen provfråga och anvisningar för läraren.

## Före leverans och vid överlämning

- Utgå från kap, omr och familj. ID-prefixet är historiskt. Skilj huvuduppgifter från elevkort. Bevara befintliga ID:n och elevhistorik.
- Läs tidigare beslut och tester. Följ upp minst fem liknande fall när de finns. Kontrollera byggskript, omgruppering och nivåer. Kör `node --test --test-concurrency=3 tools/ai*.test.js` före och efter och komplettera med tester av nya fall.
- Kontrollera papper och spel i båda bredderna. Prova rätt och fel svar, blandade alternativ, ledtrådar, facit och att figurer går att läsa utan färg.
- Ändra banken i Uppgiftslabbet. Synka uppgifterai.js och strukturai.js byte för byte till Kunskapsgymmet vid bankändring, höj BANK_VERSION och verifiera båda enligt [Git-rutinen](GIT_OCH_BACKUP.md).
- Skriv i [progressionsloggen](AI_PROGRESSION.md) vilka källor, områden, ID:n och tester du kontrollerat, vilka beslut du tagit och exakt vad som återstår. För även in nya felmönster och beslut i de gemensamma loggarna.
