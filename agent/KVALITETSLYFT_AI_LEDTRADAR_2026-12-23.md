# AI-banken: egna ledtrådar i delkorten (fas 4, 2026-12-23)

Användaren godkände 2026-12-23 att delkortens ledtrådar i AI-banken skrivs om. Efter fas 4 och 5 i december delade 690
delkort sin ledtråd med minst två andra delkort, och 102 delkort delade ledtråd parvis. Ett exempel är ”Räkna rader och
kolumner från P till målet …”, som stod på 24 delkort. Huvuduppgiftens ledtråd syns inte, eftersom Uppgiftslabbet visar
bara `t` och `s` och Kunskapsgymmet visar delkortens ledtrådar.

Ledtrådarna läggs i `tools/ai_egna_ledtradar.py`, med en nyckel per delkort (id + etikett). Det betyder att en ombyggnad
av banken behåller dem: `ai_kvalitetslyft.granska` läser tabellen, och byggkedjan
(`tools/bygg-ai-nivaer-2026-11-11.py`) skriver dem till delkorten. Varje ledtråd är skriven för hand. Den använder
uppgiftens egna noder, rutor och tal och pekar mot nästa steg utan att ge svaret. Notationen följer AI-reglerna:
f(n), g(n) och h(n), g(P) för en bestämd nod.

## Hjälpmedel

Labyrinternas start, mål, utmärkta rutor, kostnader och kortaste vägar läses ur SVG-figurerna med ett hjälpskript i
sessionens arbetsmapp. Faktan används bara som underlag. Varje ledtråd är skriven för hand och kontrollerad mot kartan,
till exempel vilken vägg som tvingar fram en omväg och i vilken riktning målet ligger.

Kontroller i varje runda:
- Bara ledtrådar ändras. Allt annat i banken är oförändrat, och en ny ombyggnad ger samma bank.
- AI-testerna har inga nya fel, och validatorn är oförändrad.
- Kunskapsgymmet visar alla berörda kort utan fel, och några kort skärmbildas på mobil.
- `tools/ai-egna-ledtradar-2026-12-23.test.js` kontrollerar att tabellens ledtrådar står i delkorten och att inget delkort i ett
  klart område delar ledtråd med ett annat.

## Runda 1: `astar_varden` (2026-12-23)

265 delkort i 83 uppgifter. Ledtrådarna säger vilken vägg eller dyr ruta som styr vägen till P, i vilken riktning målet ligger
(utan antalet steg) och vad som jämförs när girig bäst först och A* väljer ruta. Uppgiftens sammanhang, som lagerroboten,
musen och lastkajen, står med där det hjälper. Inget delkort i området delar längre ledtråd. I hela AI-banken delar
fortfarande 528 delkort ledtråd.

## Runda 2: `alfa_beta` och `minimax` (2026-12-23)

142 delkort i 63 uppgifter: 87 i alfa–beta och 55 i minimax. Träden lästes ur figurerna, och rotvärden och beskärningar räknades om
och jämfördes med `rättSvar`. Ledtrådarna säger vilka noder som är MAX och MIN, i vilken ordning värdena bestäms och var
eleven ska jämföra α och β (”Efter A vet roten vad den minst får. Kan B efter L3 bli bättre för roten än A?”). De anger inga
beskurna löv eller värden som är svaret. I uppgifter med sammanhang (schackdatorn, kortspelet, robotarna) står vem som väljer.
Den breda figuren i 3.05 (16 löv, rullbar på mobil) fanns redan före rundan.

## Runda 3: `dfs` och `bfs` (2026-12-23)

145 delkort i 49 uppgifter: 83 i DFS och 62 i BFS. Labyrinterna lästes ur figurerna, och DFS (besök vid inträde) och BFS
(uttag ur kön) kördes om med grannordningen ↑ → ↓ ←. Besöksordning, vägar, antal och skillnader stämmer med `rättSvar` i alla
uppgifter. Sökträden i 1.04–1.96 lästes också ur figurerna. Ledtrådarna nämner var gången delar sig, vilken återvändsgränd
DFS går in i och vilken genväg BFS hittar, men inte den ruta eller det antal som är svaret.

## Runda 4: `agenter_miljoer` och `astar_sokning` (2026-12-23)

119 delkort i 38 uppgifter: 67 om algoritmer, sensorer och miljöns egenskaper och 52 om girig bäst först och A*. I
miljöuppgifterna frågar ledtråden om just det i situationen som avgör egenskapen (”Kan pokerboten se motspelarnas kort?”,
”Vad händer med biten medan programmet funderar?”) utan att ge svaret. I A*-uppgifterna lästes labyrinterna ur figurerna, och
grannar, väggar och vägar kontrollerades mot `rättSvar`.

## Runda 5: resten av banken (2026-12-23)

114 delkort i åtta mindre områden: viktade vägar (25), sökproblem (11), köer och stackar (13), prioritetsköer (14),
grunder i maskininlärning (18), klassificeringsmatris (11), kNN och k-means (13) och neurala nätverk (9). Kostnaderna i de
viktade labyrinterna, köernas innehåll och punkterna i kNN-figurerna lästes ur figurerna. Ledtrådarna i ML-uppgifterna frågar
efter det i situationen som avgör typen av inlärning (”Användarna har redan märkt varje mejl”), och i matriserna säger de vilka
rutor som är rätt klassade, utan summan.

## Läge

Klart. Alla 1 718 delkort i AI-banken har en egen ledtråd, sammanlagt 785 handskrivna (690 som delade med minst två andra och 95 av de 102 i par; de övriga sju blev ensamma när deras par fick ny text) i `tools/ai_egna_ledtradar.py`.
`tools/ai-egna-ledtradar-2026-12-23.test.js` stoppar en ledtråd som delas mellan två delkort, och kontrollerar att varje
delkort har en ledtråd och att tabellen står i banken.
