# Deluppgifter i Uppgiftslabbet och Kunskapsgymmet

## Omfattning den 4 december 2026

De åtta gemensamma bankerna innehåller 4 023 kedjor med 11 286 delkort. Granskningen omfattade också samlade frågor med flera svarsfält eller deluppgifter i löptext. Kunskapsgymmets historiebank innehåller 96 kort. Alla 96 visades och inget av dem använder delkort.

| Bank | Kedjor | Delkort | Uppgifter med ändrat innehåll eller svarsformat |
|---|---:|---:|---:|
| Matematik 1 | 563 | 1505 | 30 |
| Matematik 2 | 322 | 772 | 19 |
| Matematik 3 | 194 | 563 | 52 |
| Matematik 4 | 550 | 1765 | 4 |
| Matematik 5 | 232 | 604 | 4 |
| Fysik 1 | 1277 | 3595 | 5 |
| Fysik 2 | 379 | 960 | 8 |
| Artificiell intelligens | 506 | 1522 | 2 |

## Vad som rättades

- I AI 1.28 läser eleven av en följd av operationer på en stack. Följden ligger nu i den gemensamma tabellen och är synlig även när eleven återupptar del b. På en smal skärm kan breda tabeller rullas i sidled inom kortet.
- I fysik och matematik fick delkort med avhuggna meningar en fullständig fråga. Det gäller till exempel de fyra enhetscirkeluppgifterna Ma 3 4.209–4.211 och 4.215. I flera Ma 2- och Ma 3-kort återställdes också ett krav på förklaring eller metod från provbladet.
- På 53 delkort fick varje namngiven storhet ett eget svarsfält med bestämd ordning. I Ma 1 2.179 kan ett korrekt värde på lutningen bara ge rätt i fältet för k. I Ma 2 2.292 gäller samma princip för bredd och längd. I Ma 1 4.138 får eleven ange ekvationens två lösningar i valfri ordning.
- I uppgifter med flera tal och en gemensam motivering jämför eleven sitt resonemang med facit efter det sista talet. Den som kommer till en avslutande självbedömd förklaring får nu se den lösning som finns. Ma 2 2.718 och Ma 1 2.58 täcker de båda fallen.
- I Fysik 1 stack figuren i 57 uppgifter utanför provbladets textkolumn. Fristående figurer skalas nu till spaltens bredd med proportionerna bevarade. Långa listor med tal och komplexa rötter i tre matematikuppgifter kan också radbrytas på mobil.

## Kontroller

Alla åtta gemensamma bankfiler jämfördes byte för byte mellan repona. Webbläsarkontrollen kördes vid 390 och 1 280 pixlars bredd. Vid vardera bredden visades 13 503 elevvyer i Kunskapsgymmet och 6 945 uppgifter på Uppgiftslabbets provblad. Urvalet av provuppgifter tog även med listor och flersvarsuppgifter som delar visningskod med deluppgifter. Kontrollen följde delarnas bokstäver, antal svarsfält, tabeller, figurer, formelrendering, facit och innehållets bredd. I elevvyn återupptogs varje del separat med tidigare delar hopfällda. Alla berörda huvuduppgifter kontrollerades igen efter den sista ändringen.

Rättningsproven omfattade de 119 etiketterna på de 53 delkorten. Vid varje bredd provades sammanlagt 105 inskickade svar, inklusive förväxlade värden där de går att skilja åt. Inga nya visnings- eller rättningsfel upptäcktes i dessa kontroller. ID, numeriska facit och verktygstaggar är identiska före och efter ändringarna. Webbläsarkontrollen mäter visning och elevflöde. Den utgör ingen fullständig matematisk omprövning av alla facit.

[Regressionstest för provbladets figurer](../tools/deluppgifter-provblad-2026-12-04.browser.cjs) · [Regressionstest för elevflödet i Kunskapsgymmet](https://github.com/davidhedengren/kunskapsgymmet/blob/main/tools/delfacitkedjor-2026-11-01.browser.cjs)

Bankvalidatorn gav samma utfall före och efter genomgången. Den rapporterar sedan tidigare 1 320 fel om hjälpmedelsmetadata i Fysik 2 och två områdesreferenser i Matematik 4. Tio redan kända testfel återkom också vid jämförelse med tidigare versioner.

## Ändrade uppgifts-ID:n

- **Matematik 1** · 0.99, 2.16, 2.37, 2.43, 2.70, 2.82, 2.166, 2.179, 2.210, 2.257, 2.446, 3.30, 3.221, 4.38, 4.64, 4.91, 4.125, 4.136, 4.138, 5.123, 5.154, 6.08, 6.15, 6.52, 7.29, 7.75, 7.132, 7.135, 7.136, 7.143.
- **Matematik 2** · 2.292, 2.630, 1.314, 1.315, 2.707, 2.708, 2.710, 2.712, 2.713, 2.714, 2.715, 2.716, 2.717, 2.718, 4.239, 4.240, 4.241, 4.296, 4.2036.
- **Matematik 3** · 1.02, 1.12, 1.15, 1.17, 1.19, 1.22, 1.32, 1.36, 1.41, 1.46, 1.51, 1.82, 1.92, 1.93, 1.98, 1.165, 1.167, 1.169, 2.03, 2.14, 2.18, 2.22, 2.25, 2.26, 2.56, 2.80, 2.202, 2.204, 2.207, 2.210, 2.220, 2.248, 3.04, 3.10, 3.16, 4.01, 4.60, 4.158, 4.209, 4.210, 4.211, 4.215, 4.296, 2.782, 2.785, 2.787, 2.790, 2.793, 2.794, 2.797, 2.798, 2.799.
- **Matematik 4** · 1.53, 1.151, 4.208, 4.111.
- **Matematik 5** · 1.08, 2.67, 2.07, 2.156.
- **Fysik 1** · 4.742, 4.751, 4.704, 4.705, 4.712.
- **Fysik 2** · 2.475, 2.162, 2.391, 4.500, 4.503, 4.474, 4.378, 2.494.
- **Artificiell intelligens** · 1.21, 1.28.
