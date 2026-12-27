# AI1, från simulering till egen träning

Underlag är [de åtta SCEN-presentationerna](AI_SCEN_2026-12-23.md) och [källkoden till AI-aktiviteter](https://github.com/davidhedengren/AI-aktiviteter/tree/92cf96c2fb17ecef8ab705a5d7c797f7727e52e0). Jag jämförde de svenska aktiviteterna med bankens moment och kontrollerade särskilt regler för grenordning, klassgräns och spelet NIM. Att en aktivitet finns i repot betyder inte att den ingår i genomgångarna.

## Tre lektionsförslag

1. **Bias.** Kör tvillingtestet i [Bias-labbet](https://ai-aktiviteter.se/bias-labbet/). Ändra bara en uppgift i ansökan. Låt eleverna göra 0.92–0.94 och 0.114. Avsluta med 0.97, där flest personer och högst andel ger olika svar. En skillnad mellan två andelar räcker inte för att avgöra orsaken.
2. **Träd.** Börja med 0.106–0.112 och 0.115. Låt eleverna peka ut roten, barnen och löven. Välj sedan vänster gren först i [sökträd](https://ai-aktiviteter.se/sokalgoritmer-trad/) till uppgift 1.05. Byt till höger för att återskapa ordningen i SCEN:s stackexempel. Funktionen stepDFS lägger in barnen i omvänd ordning så att det valda barnet tas ut först.
3. **Klustring.** Öva först på en tallinje med 4.172–4.175. Be eleverna gissa vilken punkt som byter grupp i 4.176. Prova sedan att flytta mittpunkterna i [k-means](https://ai-aktiviteter.se/k-means/) och följ hur grupptillhörigheten ändras.

## Jämförelse med aktiviteterna

| Aktivitet | Koppling till banken |
|---|---|
| [Tidslinjen](https://ai-aktiviteter.se/tidslinjen/) | 0.68–0.82 och 0.113 kopplar idéer till händelser och deras ordning. |
| [Språkmodellen](https://ai-aktiviteter.se/sprakmodellen/) | 0.88–0.90 tränar frekvenser, nästa ord och texturval. I 0.88 anges uttryckligen att modellen väljer det vanligaste ordet. |
| Bias-labbet | 0.91–0.97 och 0.114 tränar skeva data, jämförelser och indirekta effekter. 0.83–0.87 förbereder med digitala spår, etiketter och testdata. |
| Sökträd och [labyrinter](https://ai-aktiviteter.se/sokalgoritmer-labyrinter/) | Tidigare uppgifter täcker själva sökningen. 0.98–0.112 och 0.115 ger förträning med 16 figurer. |
| [Beslutsträd](https://ai-aktiviteter.se/beslutstrad/) | Laborationen använder ormar. 4.112–4.131 använder bland annat apor och hus. Låt eleverna överföra metoden till ett nytt material. |
| [Beslutsgränser](https://ai-aktiviteter.se/beslutsgranser/) | 4.165–4.166 varierar k. Funktionen isCorrect räknar 0,5 som klass 0, som i SCEN och 4.134. |
| k-means | 4.172–4.176 skiljer på att välja närmaste grupp och att flytta dess mittpunkt. 4.162–4.164 gäller modellval och 4.167–4.171 är kompletterande regression från SCEN. |
| [NIM](https://ai-aktiviteter.se/nim/) och [Q-learning](https://ai-aktiviteter.se/q-learning/) | 4.177–4.180 ger en introduktion till självspel, belöning och val av drag. Sista pinnen ger förlust i NIM. Poängen i 4.179 är ett eget räkneexempel. |
| [Luffarschack](https://ai-aktiviteter.se/luffarschack/) och [minimax](https://ai-aktiviteter.se/minimax/) | Använd till miljöers egenskaper respektive befintliga spelträd. Att bara se en del av brädet skiljer sig från att känna till alla möjliga drag i ett givet träd. |
| [Naïve Bayes](https://ai-aktiviteter.se/naive-bayes-lab/) | Banken har skräppostklassificering och utvärdering. Att beräkna klassernas sannolikheter från enskilda ord är en möjlig fortsättning. |
| [Datorseende](https://ai-aktiviteter.se/datorseende-CNN/) och [neurala nätverk](https://ai-aktiviteter.se/neuralt-natverk/) | I banken finns vikter, bias och ReLU. Pixlar och filter är en möjlig praktisk fördjupning. |
| [Träna ett nätverk](https://ai-aktiviteter.se/trana-neuralt-natverk/) och [framåtpass och bakåtpropagering](https://ai-aktiviteter.se/neuralt-natverk-training/) | Befintlig gradientnedstigning ger en ingång. Träning genom flera lager går längre än de granskade SCEN-exemplen. |

## Kontroller

Uppgiftslabbet d878efd innehöll 825 uppgifter. Alla finns kvar oförändrade. De 67 nya ger 892 totalt. Kapitel 1 har 32 nya uppgifter, kapitel 2 har 16 och kapitel 3 har 19. Träningsnivåerna 1, 2 och 3 har fått 32, 27 respektive 8 uppgifter. Alla är fristående och kan göras utan miniräknare eller GeoGebra.

De nya testerna jämför facit och kontrollerar kanterna mot de utritade noderna i alla 16 figurerna. Båda apparna provades lokalt vid 390 och 1366 pixlars bredd. I Kunskapsgymmet kontrollerades ett rätt och ett felaktigt svar per nytt kort och bredd.
