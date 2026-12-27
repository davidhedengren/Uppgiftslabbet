# Grafisk mängdträning i AI1

80 nya fristående uppgifter i kapitel 3. Underlaget är [jämförelsen med SCEN och simuleringarna](AI_AKTIVITETER_2026-12-27.md) och [AI-aktiviteter](https://github.com/davidhedengren/AI-aktiviteter/tree/92cf96c2fb17ecef8ab705a5d7c797f7727e52e0). Figurer och tal är egna exempel. Alla kan lösas utan konto på aktivitetssidan, miniräknare eller GeoGebra. 27 uppgifter ligger på träningsnivå 1, 37 på nivå 2 och 16 på nivå 3.

| Område | Börja med | Gå vidare med |
|---|---|---|
| Beslutsgränser | 4.181–4.190. Följ en punkt till rätt klass och räkna punkter på samma sida. | 4.191–4.200. Formen visar facit. Jämför med området och räkna rätt, fel eller andel rätt. |
| Q-learning | 4.201–4.210. Läs av Q-värden. Jämför även negativa värden och välj bland tillåtna drag. | 4.211–4.220. Räkna belöningen längs en väg och dra av stegens kostnad när den anges. |
| Bilder och neuroner | 4.221–4.230. Läs gråvärden och koppla varje pixel till samma ruta i ett filter. | 4.231–4.240. Följ en gren i taget. Räkna sedan med båda vikterna, bias och ReLU. |
| Språkmodeller och Naïve Bayes | 4.241–4.250. Läs ordfrekvenser i diagram, räkna andelar och undersök effekten av fler exempel. | 4.251–4.260. Använd en tabell med ord från mejl. Jämför antal, lägg till en träff per ord och räkna poäng. |

## Avgränsningar för undervisningen

- Två områden heter fördjupning eftersom delar av aktiviteterna går längre än presentationerna i SCEN.
- Q-värdena i första delmomentet är givna uppskattningar. Det andra delmomentet gäller summan av faktiska belöningar och kostnader på en väg. Korten tränar förkunskaper för att senare uppdatera Q-värden i simuleringen.
- I 4.259–4.260 jämför eleverna poäng för två ord. Kolumnerna har lika många ord. Med lika vanliga mejlklasser och utan utjämning ger produkterna samma rangordning som när man multiplicerar ordens relativa frekvenser. Poängtalen är inga sannolikheter för att mejlet är skräp.
- Exempel på kort följd efter en demonstration av beslutsgränser är 4.181, 4.187, 4.191 och 4.199. I 4.191 är noll ett möjligt och korrekt svar.

## Kvalitetskontroll

De 892 äldre uppgifterna är oförändrade. I tools/ai-figurer-2026-12-27.test.js räknas svaren om från bland annat punktkoordinater, linjer, stapellängder och de synliga talen i figurerna. Varje figur har ett textalternativ. Klasser kan särskiljas även utan färg. Samtliga 80 uppgifter visades i båda apparna lokalt vid 390 och 1366 pixlars bredd. Kunskapsgymmets rättning kontrollerades med ett korrekt och ett felaktigt svar per kort och bredd.
