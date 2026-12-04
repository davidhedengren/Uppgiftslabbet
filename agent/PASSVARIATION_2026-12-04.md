# Uppgiftsurval och tunna träningsområden den 4 december 2026

Inventeringen räknade olika huvuduppgifter i elevens faktiska områdeskort för varje kursspår. En kedja med flera delkort räknades en gång. Alla områdesnycklar i de åtta gemensamma bankernas kursstrukturer hade spelbart innehåll i minst ett spår. Historia ingick inte i påfyllnaden.

## 43 nya uppgifter i nio områden

| Kurs och område | Spelbara huvuduppgifter före → efter | Nya ID:n |
|---|---:|---|
| Ma 1c, proportionalitet | 9 → 20 | 0.1388–0.1398 |
| Ma 4, trigonometrisk problemlösning | 18 → 20 | 1.706–1.707 |
| Ma 5, differentialekvationens innebörd | 17 → 20 | 4.666–4.668 |
| Fy 1, Newtons första lag | 19 → 20 | 4.1005 |
| Fy 2, spole och kondensator i växelström | 10 → 20 | 3.585–3.594 |
| AI, grunderna i maskininlärning | 16 → 20 | 4.96–4.99 |
| AI, regression | 16 → 20 | 4.100–4.103 |
| AI, kNN och k-means | 16 → 20 | 4.104–4.107 |
| AI, neurala nätverk | 16 → 20 | 4.108–4.111 |

Proportionalitetsuppgifterna kan också användas i Ma 1a och 1b. Eleven får bland annat tolka en proportionalitetskonstant, jämföra priser och använda skillnader mellan två mätningar. Fysik 2 har fått uppgifter om hur reaktans beror på frekvens, hur man bestämmer en komponent ur mätvärden och vad som händer vid resonans. AI-uppgifterna växlar mellan beräkningar, tolkning av data och metodval, exempelvis hur fågelbilder bör fördelas mellan träning och test. Tabeller används när eleven ska jämföra mätningar. Kraftfiguren i Fy 1 visar krafterna oberoende av vagnens rörelseriktning.

Tre synliga Ma 1a-områden har färre än 20 spelbara huvuduppgifter. De innehåller en trigonometrisk tillämpning, sex uppgifter om linjära olikheter respektive sju om potensregler. Tidigare kursgranskningar beskriver de två första som områden som blivit synliga genom repetition och placerar den systematiska träningen i potensregler i Ma 2a. [Nivåinventeringen](NIVAINVENTERING_2026-10-25.md) · [Tidigare beslut om kursspåren](PAFYLLNAD_LOGG_2026-10-21.md)

## När eleven gör ett nytt pass

Kunskapsgymmet håller reda på vilka huvuduppgifter som har visats i det pågående och föregående passet på samma konto, i samma kurs och webbläsare. Vid ett vanligt nytt val prioriteras uppgifter som eleven ännu inte sett i det pågående passet. Inom det urvalet används andra huvuduppgifter än i föregående pass när det finns sådana. Därefter väljer den adaptiva motorn område, nivå och uppgift inom elevens filter. När urvalet är litet kan uppgifter återkomma. En sammanhängande deluppgift fortsätter från a till b på vanligt sätt. Varje huvuduppgift får en plats i lottningen på den valda nivån oavsett hur många delkort den innehåller. Prov och avsiktlig repetition av felsvar har egna urval.

## Verifiering

- I webbläsaren kördes tolv par av åttapass med olika slumpfrön i vart och ett av de nio områdena. Vid åtta nya uppgiftsval per pass hade alla 108 par olika huvuduppgifter mellan passen. Två ytterligare par kördes via elevens knappar, genom delkedjorna och ända till passrapporten, med omladdning mellan passen.
- Alla 43 nya uppgifter provades med rätt och fel svar på 390 och 1 280 pixlars bredd. Uppgift, alternativ och facit kontrollerades också på lärarbladet. Fysik tillåter miniräknare i alla nya uppgifter. Inget av momenten kräver GeoGebra.
- Regressionstesterna täcker bland annat byte av träningsnivå mellan passen, gamla sparningar, små urval, uppgifter med flera delkort, avsiktlig repetition av felsvar och provets slumpordning. [Test för två områdespass](https://github.com/davidhedengren/kunskapsgymmet/blob/main/tools/tva-omradespass-2026-12-04.test.js)
- Bankvalidatorns utfall var oförändrat efter påfyllnaden. Den gav inga nya anmärkningar.
