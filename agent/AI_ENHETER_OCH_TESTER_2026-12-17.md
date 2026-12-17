# AI-kursen – svarsenheter och tester den 17 december

Åtta huvuduppgifter och elva elevkort ändrades. Alla id:n, svarsvärden, toleranser, nivåer och poäng är kvar.

## Svar, facit och ledtrådar

På 4.100 var resan fem minuter längre än modellens 23 minuter. Kunskapsgymmet godtog
”5 sekunder” och ”5 timmar” men underkände ”300 s”. Bara instruktionen angav enheten.
Samma fel bekräftades på 2.117d, 2.120b, 2.120c, 2.122b och 4.69b. Fältet svarEnhet anger nu
min på dessa kort och i båda rutorna på 2.117a. Huvuduppgiftens och delkortets enheter
stämmer överens. Den dubbla instruktionen på 4.100 behövs inte när min står vid rutan.

| Kort | Oberoende kontroll |
|---|---|
| 2.117a och d | 4 + 5 = 3 + 6 = 9 min. Ledtråden räknar även h i minuter. Via B och C tar resan 3 + 3 + 3 = 9 min, via A 12 min och via D 10 min. |
| 2.120b och c | Girig bäst först går via A på 6 + 15 = 21 min. A* hittar vägen via B och C på 4 + 4 + 4 = 12 min. |
| 2.122b | A, C, E, D, G och F går före B. B väntar från 08.02 till 09.00, vilket ger 58 min. |
| 4.69a och b | 2, 3 och 4 ligger närmast 3. Svaret är tre kunder. Nästa fråga gäller tid och medelvärdet (10 + 11 + 15)/3 = 12 min. Ledtråden anger vad som ska medelvärdesbildas. |
| 4.100 | 28 − 23 = 5 min = 300 s. |
| 4.101 | Medelkvadratfelen är 12/3 och 16/3. Frågan efterfrågar det lägre värdet 4 i den enda rutan. |
| 4.102 och 4.103 | 3 − 0,25 · (−4) = 4. Lutningen anger riktningen lokalt. En positiv lutning innebär att ett tillräckligt litet steg mot lägre w minskar felet. Ett för stort steg kan gå förbi minimum. |

Miniräknare tillåts på de fyra flerdelade uppgifterna och deras delkort.
4.100–4.103 har enkla tal, jämförelser eller en fråga om riktning. I 4.101 räcker det att jämföra
12 och 16 före division med 3. Verktygsvalen behålls. Ingen uppgift kräver GeoGebra.
Befintliga kartor och tabeller ger de data som behövs. Ingen ny figur behövs för de korta beräkningarna.

## Ändrade fält och förslag till återkoppling

| Uppgift | Fält i uppgifterai.js | Kommentar till eleven |
|---|---|---|
| 2.117 a och d | s och svarEnhet på båda nivåerna, ledtrad i a | I a ger både 4 + 5 och 3 + 6 en uppskattad total restid på 9 minuter. I d är den kortaste restiden 9 minuter. |
| 2.120 b och c | s och svarEnhet på båda nivåerna | Den giriga sökningen ger 21 minuter. A* hittar en kortare väg på 12 minuter. |
| 2.122 b | s och svarEnhet på båda nivåerna | Från 08.02 till 09.00 är det 58 minuter. |
| 4.69 a och b | s och svarEnhet på båda nivåerna, ledtrad i b | Ange antalet kunder i a. I b ger de tre kundernas tider medelvärdet 12 minuter. |
| 4.100 | t, svarEnhet och kgInstruktion | Skillnaden är 5 minuter. Både 5 min och 300 s fungerar nu. |
| 4.101 | t | Ange det lägre medelkvadratfelet. Det är 4, eftersom 12/3 är mindre än 16/3. |
| 4.102 och 4.103 | s i båda, t, ledtrad och alternativ i 4.103 | Lutningen visar åt vilket håll felet minskar i närheten av startpunkten. Ett för stort steg kan ge högre fel. |

4.101–4.103 är pedagogiska förtydliganden. Inga elevrapporter har besvarats eller avslutats.

## Granskad – inget fel

För jämförelse med de fristående korten kontrollerades 4.96–4.99 och 4.104–4.106.
Gruppering utan etiketter är oövervakad inlärning. Alla bilder av samma fågel bör ligga i samma
datamängd. Träning 2 ger lägst testfel (9 procent). Poängen är belöningen. Vid k = 3 är två
av tre grannar blå. Omvandling från meter till centimeter multiplicerar längdskillnaderna
med 100. Det nya klustercentrumet blir (3 · 8 + 14)/4 = 9,5. Dessa kort kan lösas utan hjälpmedel.

## Varför testerna ändrades

Fjorton tidigare testfel har följts upp. De äldre testerna antog att alla uppgifter
hade spelDelar och att maskininlärning hade 84 uppgifter. [Påfyllnaden den 4 december](PASSVARIATION_2026-12-04.md)
lade till 16 fristående uppgifter med egna fält. Nu granskas både de 84 tidigare uppgifterna
och 4.96–4.111. Varje delmoment har tio uppgifter. Rätt alternativ kontrolleras mot
svarsraden, eftersom kollaAlt använder alternativets ratt-flagga. En trasig eller tom
delkortslista får inte passera som fristående. För 1.28 jämförs hela tabellen efter att
pappersinstruktionen ”Fyll i tabellen” kontrollerats separat. Eleven anger stackens slutläge
i spelet. Se [granskningen av delkort](AI_DELKORT_GRANSKNING_2026-12-17.md).

## Verifiering

- Alla 187 tester i `node --test tools/ai*.test.js` godkändes. Den tidigare körningen gav 167 av 181.
  En testfil som avbröts innan fem tester registrerades fungerar nu. Två tester har tillkommit.
- I Chromium kontrollerades 1 734 unika elevkort med kvFacit utan anmärkning. De elva berörda korten
  provades med 68 svar vid vardera 390 och 1 366 pixlars bredd. Alla 136 försök gav förväntat resultat,
  inklusive en felaktig enhet i en av två rutor. Inga sidfel eller horisontella sidöverflöden.
- 54 svar i [testfilen](../tools/ai-svarsenheter-2026-12-17.varianter.json) prövas med
  `node tools/kg-sjalvrattning-kontroll.cjs ai uppgifterai.js tools/ai-svarsenheter-2026-12-17.varianter.json 2.117 2.120 2.122 4.69 4.100 4.101 4.102 4.103`
  med KG och DEPS enligt skriptet. Validatorn gav inga fynd i AI-banken.
- Bygg om med `python3 tools/ai-ml-sprak-2026-12-14.py --fristaende --skriv` och
  `python3 tools/bygg-ai-nivaer-2026-11-11.py`. En andra körning gav identisk kontrollsumma.
  Använd flaggan för fristående uppgifter. Det äldre språksteget för hela kapitlet stannar
  på en tidigare formulering i 4.04 som ersattes i [föregående omgång](KVALITETSLYFT_AI_2026-12-17.md).
