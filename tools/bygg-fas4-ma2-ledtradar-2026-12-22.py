r"""Kvalitetslyft fas 4, Ma2: egna ledtrådar i stället för ledtrådar som delas av många uppgifter (2026-12-22).

Efter fas 5 användes 32 ledtrådar på fler än två uppgifter i Ma2, sammanlagt 135 uppgifter. Regeln är att ledtråden är
specifik för uppgiften och pekar mot nästa tanke utan att ge svaret. Varje ledtråd nedan är skriven för hand.
Facit, svar och alternativ ändras inte.

Varje rad: (id, en bit av den gamla ledtråden, ny ledtråd). Skriptet kontrollerar att den gamla ledtråden finns kvar,
så att en ledtråd som redan har ändrats inte skrivs över. Det kan köras om (en redan ny ledtråd hoppas över).

Kör: python3 tools/bygg-fas4-ma2-ledtradar-2026-12-22.py [--skriv]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fas5_hjalp import span  # noqa: E402

FIL = Path(__file__).parent.parent / 'uppgifterma2.js'

KOR1 = 'Värden nära \\(1\\) eller \\(-1\\)'
KOR2 = 'mäter styrkan i ett linjärt samband'
KOR3 = 'Tecknet på \\(r\\) ger riktningen'
KOR4 = 'visa statistiken med Σx'
REG1 = 'Läs av lutning och konstantterm innan du gör prognosen'
REG2 = 'Skilj mellan vad modellen säger'
REG3 = 'Utgå från modellens lutning och konstantterm'
REG4 = 'Sätt in \\(x=4\\) i modellen'
REG5 = 'Vad händer med y när x ökar med 1?'
NF1 = 'Läs av motsvarande gräns med μ = 0 och σ = 1'
NF2 = 'Hur stor andel ligger under respektive över de mittersta 95,4 procenten?'
NF3 = 'I Sannolikhetskalkylatorn: välj Normal'
NF4 = 'Markera först gränserna som antal standardavvikelser'
NF5 = 'ange \\(\\mu\\) och \\(\\sigma\\) och markera'
NF6 = 'markera området till vänster eller hög'
NF7 = 'Kontrollera om frågan gäl'
NF8 = 'Använd formelbladets normalfördelningsfigur'
AREA = 'uttryck den andra längden med hjälp av villkoret'
MITT = 'Ta medelvärdet av x-koordinaterna och av y-koordinaterna var för sig.'

LED = [
    # Korrelationskoefficient
    ('4.126', KOR1, r'Titta på två saker i \(r=-0{,}92\): tecknet och hur nära \(-1\) värdet ligger. Kan ett tal räknat ur mätvärden visa vad som orsakar vad?'),
    ('4.131', KOR1, r'I vilket diagram ligger punkterna tätast kring en tänkt rät linje? För b): stiger eller faller punkterna i diagram A när du går åt höger?'),
    ('4.132', KOR1, r'Minustecknet säger något om riktningen och \(0{,}88\) något om styrkan. Säger ett starkt samband i en studie vad som är orsaken?'),
    ('4.133', KOR1, r'Ligger punkterna nära en stigande linje, eller är de utspridda? Välj värdet som passar hur tätt de ligger.'),
    ('4.130', KOR2, r'Tänk på punkter som bildar en tydlig båge, till exempel en parabel. Passar en rät linje dem? Vad händer då med \(r\)?'),
    ('4.134', KOR2, r'\(r\) mäter hur väl punkterna följer en rät linje. Följer ett böjt mönster en rät linje, även om det stiger hela tiden?'),
    ('4.135', KOR2, r'Tänk på punkter som först faller och sedan stiger igen. Vilken form har ett sådant diagram, och hur väl passar en rät linje?'),
    ('4.161', KOR3, r'Stryk först värdet som inte är positivt. Vilket av de två som är kvar ligger närmast 1?'),
    ('4.162', KOR3, r'Hur mycket ändras \(y\) varje gång \(x\) ökar med 1? Ligger alla punkterna på en och samma räta linje?'),
    ('4.167', KOR3, r'Stryk först värdet som inte är negativt. Vilket av de två som är kvar ligger närmast \(-1\)?'),
    ('4.168', KOR3, r'Rita gärna ett diagram med en punkt långt från linjen. Hamnar punkterna närmare eller längre från en rät linje? Drar punkten linjen åt sitt håll?'),
    ('4.169', KOR3, r'Hur långt från linjen ligger \(P\) jämfört med de andra punkterna? Tänk på hur mycket en enda sådan punkt kan ändra hur väl en rät linje passar.'),
    ('4.170', KOR3, r'Stiger eller faller punkterna när du går åt höger? Ligger de tätt längs en linje eller utspridda?'),
    ('4.179', KOR3, r'I vilket material ligger punkterna tätast längs en stigande linje? För b): blir resten av punkterna i A mer eller mindre lika en rät linje utan den avvikande punkten?'),
    ('4.180', KOR3, r'Fundera på vad som händer på varma sommardagar. Finns det något som kan få både glassförsäljningen och badandet att öka?'),
    ('4.185', KOR3, r'Stiger eller faller punkterna? Ligger de nära en linje eller ganska utspridda? Välj värdet som passar båda.'),
    ('4.186', KOR3, r'Bestäm först om punkterna stiger eller faller åt höger. Det stryker ett eller två av värdena.'),
    ('4.187', KOR3, r'Beskriv först riktningen och sedan hur utspridda punkterna är kring en tänkt linje. Vilket värde passar ett tydligt men inte starkt samband?'),
    ('4.188', KOR3, r'Syns någon tydlig riktning alls i diagrammet? Ett värde nära 0 betyder att punkterna inte följer någon rät linje.'),
    ('4.189', KOR3, r'Är \(0{,}32\) närmare 0 eller närmare 1? Tecknet ger riktningen.'),
    ('4.190', KOR3, r'Båda värdena är positiva. Vilket av dem ligger närmast 1?'),
    ('4.2272', KOR4, r'Skriv priserna i kolumn A och antalet bullar i kolumn B i GeoGebras kalkylblad. Välj Tvåvariabels regressionsanalys och Linjär. Var står \(r\)?'),
    ('4.2276', KOR4, r'Skriv antalet personer i kolumn A och litrarna i kolumn B i GeoGebras kalkylblad. Gör en linjär regressionsanalys och leta upp raden \(r\) i statistiken.'),
    ('4.2277', KOR4, r'Pappornas längder är \(x\) och sönernas längder \(y\). Skriv in dem i två kolumner i GeoGebra och gör en linjär regressionsanalys. Var står \(r\)?'),
    ('4.2282', KOR4, r'Skriv in böckerna och poängen i GeoGebra och läs av \(r\). Ser punkterna ut att följa en linje, eller hoppar poängen upp och ner?'),
    # Linjär regression
    ('4.136', REG1, r'Skriv \(x\) och \(y\) i två kolumner i GeoGebra och använd linjär regression. Sätt sedan in \(x=6\) i linjens ekvation.'),
    ('4.138', REG1, r'Gör en linjär regression i GeoGebra och skriv modellen som \(y=kx+m\). Sätt sedan in \(x=6\).'),
    ('4.141', REG1, r'Gör två regressioner i GeoGebra, en med alla fem punkter och en utan \((5,\,20)\). Hur mycket ändras lutningen?'),
    ('4.145', REG2, r'Mätningarna gäller \(0\le n\le10\). Vet vi hur batteriet beter sig långt efter det? Och visar ett högt \(|r|\) vad som orsakar minskningen?'),
    ('4.147', REG2, r'Data finns bara för 2 till 8 utbildningstimmar. Hur långt ifrån ligger 30 timmar? Kan något annat förklara att vissa både utbildar sig mer och producerar mer?'),
    ('4.159', REG2, r'Kontrollera först uträkningen. Fundera sedan på om ett kylrum kan fortsätta bli 1,6 grader kallare i timmen i mer än ett dygn.'),
    ('4.146', REG3, r'Gör en linjär regression i GeoGebra och sätt in \(x=8\) i modellen. För c): mellan vilka \(x\)-värden finns det mätvärden?'),
    ('4.158', REG3, r'Sätt in \(x=15\) i modellen. För b): hur mycket ändras \(y\) när \(x\) ökar med 1?'),
    ('4.160', REG3, r'Sätt in \(x=12\) i modellen. För b): vilket värde får modellen när \(x=0\)?'),
    ('4.182', REG3, r'Hur mycket ökar testresultatet per vecka enligt modellen? För b): jämför 30 veckor med de veckor som det finns mätvärden för i diagrammet.'),
    ('4.222', REG4, r'Byt ut \(x\) mot 4 i \(y=2{,}5x+6\). Räkna multiplikationen först.'),
    ('4.229', REG4, r'Modellvärdet får du genom att byta ut \(x\) mot 4 i \(y=3{,}5x+12\).'),
    ('2.903', REG4, r'Här är \(x\) antalet minuter. Byt ut \(x\) mot 4 i \(y=3{,}5x+12\).'),
    ('4.2057', REG5, r'Jämför plantans vikt efter till exempel 3 och 4 dagar. Hur mycket skiljer det?'),
    ('4.2113', REG5, r'Räkna ut temperaturen efter 10 och 11 minuter. Hur mycket har den ändrats på en minut?'),
    ('2.1943', REG5, r'Hur mycket högre blir solrosen när \(x\) ökar från 2 till 3 veckor?'),
    ('4.2244', KOR4, r'Skriv läxtimmarna i kolumn A och poängen i kolumn B i GeoGebras kalkylblad. Välj Tvåvariabels regressionsanalys och Linjär, och leta upp \(r\) i statistiken.'),
    # Runda 2: normalfördelning, programområdenas normalfördelning, areor och mittpunkter
    ('5.44', 'Uttryck längden med hjälp av bredden', r'Kalla bredden \(x\). Hur skriver du då längden? Ställ upp en ekvation för arean och lös den med pq-formeln.'),
    ('4.19', NF1, r'68,2 % ligger mellan 64 s och 76 s, lika långt på var sida om 70 s. Hur stor andel ligger då under 76 s? Sök den gränsen i GeoGebra med μ = 0 och σ = 1.'),
    ('4.37', NF1, r'99,7 % ligger mellan 68 g och 92 g. Hur stor andel ligger under 92 g? Sök den gränsen med μ = 0 och σ = 1 och jämför med avståndet från 80 g.'),
    ('4.69', NF1, r'Gränserna 188 och 212 ligger lika långt från 200. Hur stor andel av dagarna har färre än 212 resenärer? Sök gränsen med μ = 0 och σ = 1 i GeoGebra.'),
    ('4.2045', NF1, r'Räkna först ut hur stor andel 1 023 av 1 500 är. Hur stor andel är då kortare än 51 mm? Sök gränsen med μ = 0 och σ = 1 i GeoGebra.'),
    ('4.38', NF2, r'De mittersta 95,4 % lämnar lika mycket i varje ände. Hur stor andel av makrillarna är kortare än den nedre gränsen? Använd vänsterarean i Sannolikhetskalkylatorn.'),
    ('4.176', NF2, r'Resten av dagarna, utanför de mittersta 95,4 %, delas lika mellan svala och heta dagar. Hur stor är varje del? Sök sedan gränserna med vänsterarean.'),
    ('4.216', NF2, r'Hur stor andel av påsarna är lättare än den nedre gränsen, och hur stor andel är lättare än den övre? Sök båda vikterna med vänsterarean i GeoGebra.'),
    ('4.45', NF3, r'För a): de 10 % högsta har 90 % av resultaten under sig. För b): välj intervallknappen och skriv in båda poänggränserna.'),
    ('4.53', NF3, r'Den 90:e percentilen har 90 % av eleverna under sig. Sök antalet situps där vänsterarean är 0,9.'),
    ('4.57', NF3, r'Den nedre gränsen har 8 % av resultaten under sig. Om 12 % ligger över den övre gränsen, hur stor andel ligger då under den?'),
    ('4.58', NF3, r'De tyngsta 10 % ligger över viktgränsen. Hur stor andel väger då mindre? Sök vikten med vänsterarean i GeoGebra.'),
    ('4.95', NF3, r'Gränserna i a) och b) ligger lika långt från 75 min, en på var sida. För c): hur mycket blir kvar mellan dem när 10 % tagits bort i varje ände?'),
    ('4.116', NF3, r'Den 10:e percentilen har 10 % av resultaten under sig och den 90:e har 90 % under sig. Sök båda med vänsterarean i Sannolikhetskalkylatorn.'),
    ('4.66', NF4, r'40 s och 80 s ligger två standardavvikelser från 60 s. Hur långt är det från 60 s till 80 s? För b): vilken andel hör till två standardavvikelser åt båda hållen?'),
    ('4.80', NF4, r'488 g ligger en standardavvikelse under 500 g. Hur många standardavvikelser över 500 g ligger 524 g? Lägg ihop andelarna på båda sidor om medelvärdet.'),
    ('4.94', NF4, r'Hur många standardavvikelser från 70 cm ligger 66 cm och 74 cm? Vilken andel hör till det intervallet?'),
    ('4.99', NF4, r'Räkna ut hur många standardavvikelser 100 g och 130 g ligger från 120 g. Gränserna ligger olika långt bort, så lägg ihop två olika delar.'),
    ('4.105', NF4, r'480 g och 520 g ligger lika långt från 500 g. Hur många standardavvikelser är det?'),
    ('4.115', NF4, r'Hur många standardavvikelser under och över 820 g ligger gränserna? Ta fram andelen och multiplicera den med antalet fiskar.'),
    ('4.122', NF4, r'65 km/h och 75 km/h ligger lika långt från 70 km/h. Hur många standardavvikelser är det, och vilken andel hör till intervallet?'),
    ('4.70', NF5, r'De 10 % bästa har 90 % av resultaten under sig. Sök gränsen med vänsterarean och fundera på om resultatet behöver vara ett heltal.'),
    ('4.81', NF5, r'Välj intervallknappen i Sannolikhetskalkylatorn och skriv in pulsgränserna 65 och 80.'),
    ('4.110', NF5, r'Mellanstora potatisar ligger mellan 105 g och 135 g. Hur långt från 120 g ligger gränserna, räknat i standardavvikelser?'),
    ('4.117', NF5, r'10 % av monteringarna ligger under den nedre gränsen och 10 % över den övre. Vilken vänsterarea hör till varje gräns?'),
    ('4.124', NF5, r'Högst 15 minuter betyder 15 minuter eller kortare. Hur många standardavvikelser över medelvärdet ligger 15 minuter?'),
    ('4.89', NF6, r'Kortare än 62 mm är arean till vänster om 62 under kurvan. Skriv in medelvärdet och standardavvikelsen i Sannolikhetskalkylatorn först.'),
    ('4.100', NF6, r'Plantor lägre än 120 cm motsvarar arean till vänster om 120 under kurvan.'),
    ('4.123', NF6, r'Resor kortare än 60 min ger vänsterarean vid 60. Skriv in restidens medelvärde och standardavvikelse först.'),
    ('4.151', NF7, r'För a): om 5 % ligger över diplomgränsen, hur stor andel ligger under den? För b): den 20:e percentilen har 20 % under sig.'),
    ('4.152', NF7, r'Hur många standardavvikelser över 40 liter ligger 45 liter? Hur stor andel av duscharna ligger under den gränsen?'),
    ('4.154', NF7, r'En standardavvikelse är 8 besökare. Gå två sådana steg nedåt från medelvärdet.'),
    ('4.155', NF7, r'484 g och 516 g ligger lika långt från 500 g. Hur många standardavvikelser är det? Multiplicera sedan andelen med antalet produkter i lådan.'),
    ('4.178', NF7, r'För a): använd högerarean från 95 poäng i skola A. För b): samma andel ska ligga över gränsen i skola B, som har ett annat medelvärde och en annan standardavvikelse.'),
    ('4.181', NF7, r'70 mmHg och 90 mmHg ligger lika långt från medelvärdet. Hur många standardavvikelser är det?'),
    ('4.184', NF7, r'Hur många standardavvikelser över 100 g ligger 112 g? Vilken andel av portionerna ligger ovanför den gränsen?'),
    ('5.17', NF8, r'Använd högerarean från 24 minuter i a) och vänsterarean 0,9 i b). I c) räknar du med andelen från a).'),
    ('5.38', NF8, r'Hur många standardavvikelser från medelvärdet sträcker sig de mittersta 95,4 %? Gå lika långt åt båda hållen från 14 minuter.'),
    ('5.48', NF8, r'Hur många standardavvikelser från medelvärdet sträcker sig de mittersta 68,2 %? Gå lika långt åt båda hållen från 30 minuter.'),
    ('5.53', NF8, r'De mittersta 95,4 % ligger lika många standardavvikelser åt båda hållen. För c): hur stor andel ligger över den övre gränsen?'),
    ('5.33', AREA, r'Den långa sidan får det som blir kvar av 24 m när de två kortsidorna är tagna. Hur lång blir den? Ställ upp arean och lös olikheten.'),
    ('5.34', AREA, r'Om ena sidan är \(x\) och halva omkretsen är 15 m, hur lång är den andra sidan? Var har areafunktionen sitt största värde?'),
    ('5.45', AREA, r'Halva omkretsen är 16 m. Uttryck den andra sidan med \(x\) och ställ upp villkoret att arean är minst 60 m².'),
    ('5.50', AREA, r'Uttryck den andra yttersidan med \(x\). Passagen tar 1 m på varje sida, så hur mycket kortare blir de inre sidorna?'),
    ('5.116', MITT, r'Vilket tal ligger mitt emellan 2 och 10? Gör likadant med \(y\)-koordinaterna.'),
    ('5.148', MITT, r'Ta medelvärdet av A:s och B:s \(x\)-koordinater. Gör sedan samma sak med \(y\)-koordinaterna.'),
    ('5.166', MITT, r'Mittpunkten har \(x\)-koordinaten mitt emellan givarnas \(x\)-värden och \(y\)-koordinaten mitt emellan deras \(y\)-värden.'),
    # Runda 3: ekvationssystem, geometri, koordinater, diagram och räta linjer
    ('1.27', 'om du adderar ekvationerna', r'Titta på \(y\)-termerna i de två ekvationerna. Vad blir \(3y+(-3y)\)?'),
    ('1.29', 'om du adderar ekvationerna', r'Lägg ihop ekvationerna led för led. Vilken variabel försvinner?'),
    ('1.1561', 'om du adderar ekvationerna', r'Addera vänsterleden för sig och högerleden för sig. Vad händer med \(+y\) och \(-y\)?'),
    ('1.91', 'Jämför \\(k\\) och \\(m\\)', r'Båda linjerna har lutningen \(-3\). Skär de varandra någon gång, om de börjar på olika höjd?'),
    ('1.130', 'Jämför \\(k\\) och \\(m\\)', r'Har linjerna samma lutning? Skär de \(y\)-axeln i samma punkt?'),
    ('1.286', 'Jämför \\(k\\) och \\(m\\)', r'Sätt högerleden lika med varandra. Går det att hitta ett \(x\) som gör likheten sann?'),
    ('1.296', 'Låt två variabler beteckna antalen', r'Kalla antalet vuxenbiljetter \(x\) och barnbiljetterna \(y\). En ekvation gäller antalet biljetter och en gäller vad de kostar sammanlagt.'),
    ('1.298', 'Låt två variabler beteckna antalen', r'Kalla antalet äpplen \(x\) och antalet päron \(y\). Vad vet du om \(x+y\)? Vad kostar \(x\) äpplen?'),
    ('1.300', 'Låt två variabler beteckna antalen', r'Inför en variabel för vuxenbiljetterna och en för ungdomsbiljetterna. Ställ upp en ekvation för antalet och en för intäkten 2 100 kr.'),
    ('1.301', 'Låt två variabler beteckna antalen', r'Kalla antalet smörgåsar \(s\) och antalet glas juice \(j\). Vad blir \(s+j\)? Vad kostar \(s\) smörgåsar och \(j\) glas?'),
    ('3.02', 'Yttervinkeln är summan', r'Kalla den inre vinkel som jämförs med yttervinkeln för \(x\). Hur skriver du yttervinkeln? Använd sedan att den är summan av de två motstående inre vinklarna.'),
    ('3.16', 'Yttervinkeln är summan', r'Yttervinkeln 137° är summan av två inre vinklar, och du vet den ena. Hur mycket fattas?'),
    ('3.46', 'Yttervinkeln är summan', r'Yttervinkeln vid det tredje hörnet ligger mitt emot vinklarna 36° och 74°. Hur hänger de ihop?'),
    ('3.120', 'Yttervinkeln är summan', r'Vilka två inre vinklar ligger mitt emot yttervinkeln vid det tredje hörnet? Behöver du räkna ut den tredje inre vinkeln?'),
    ('3.181', 'Yttervinkeln är summan', r'Yttervinkeln vid \(C\) är lika med summan av vinklarna vid \(A\) och \(B\). Ställ upp en ekvation i \(x\).'),
    ('3.234', 'Yttervinkeln är summan', r'De lika långa sidorna ger två lika stora vinklar. Vilka två inre vinklar ligger mitt emot yttervinkeln?'),
    ('3.292', 'Yttervinkeln är summan', r'Yttervinkeln 125° är lika med summan av de två motstående inre vinklarna. Den ena är 55°. Vad blir kvar?'),
    ('3.38', 'är kateter i en rätvinklig triangel', r'Hur långt är det från \(A\) till \(B\) i \(x\)-led och i \(y\)-led? Sträckan \(AB\) är hypotenusan i en rätvinklig triangel.'),
    ('3.58', 'är kateter i en rätvinklig triangel', r'Läs av koordinaterna för \(A\) och \(B\) i figuren. Rita en rätvinklig triangel med \(AB\) som hypotenusa och räkna rutor.'),
    ('3.264', 'är kateter i en rätvinklig triangel', r'Från \(A\) till \(B\) går du 3 steg åt höger. Hur många steg uppåt? Använd Pythagoras sats.'),
    ('3.47', 'Medelpunktsvinkeln är dubbelt så stor', r'Randvinkeln \(ACB\) och medelpunktsvinkeln \(AMB\) står på samma båge \(AB\). Hur förhåller de sig till varandra?'),
    ('3.307', 'Medelpunktsvinkeln är dubbelt så stor', r'Är medelpunktsvinkeln större eller mindre än randvinkeln på samma båge? Hur många gånger?'),
    ('3.345', 'Medelpunktsvinkeln är dubbelt så stor', r'Rita en cirkel med randvinkeln och medelpunktsvinkeln på samma båge. Vilken av dem är störst, och hur mycket?'),
    ('3.75', 'Ta medelvärdet av \\(x\\)-koordinaterna', r'Vilket tal ligger mitt emellan \(-6\) och 2? Gör likadant med \(y\)-koordinaterna 4 och \(-8\).'),
    ('3.289', 'Ta medelvärdet av \\(x\\)-koordinaterna', r'\(A\) och \(B\) har samma \(y\)-koordinat. Vilket \(x\) ligger mitt emellan \(-3\) och 5?'),
    ('3.341', 'Ta medelvärdet av \\(x\\)-koordinaterna', r'Lyktan hänger mitt mellan stolptopparna. Ta medelvärdet av deras \(x\)-koordinater och av deras \(y\)-koordinater.'),
    ('3.2210', 'Ta medelvärdet av \\(x\\)-koordinaterna', r'Mittpunktens \(x\)-koordinat ligger mitt emellan 3 och 9. Var ligger \(y\)-koordinaten?'),
    ('3.133', 'produkterna av delsträckorna lika', r'Multiplicera delarna på varje korda för sig. Produkterna är lika, vilket ger en andragradsekvation. Kan en längd vara negativ?'),
    ('3.166', 'produkterna av delsträckorna lika', r'Läs av de fyra delsträckorna i figuren. Vilka två delar hör till samma korda?'),
    ('3.170', 'produkterna av delsträckorna lika', r'Multiplicera de två delarna av den korda där båda längderna är kända. Vad ska \(4x\) vara lika med?'),
    ('3.179', 'produkterna av delsträckorna lika', r'Ställ upp kordasatsen med delarna \(x\), \(x+5\), 6 och 14. Lös andragradsekvationen och välj roten som kan vara en längd.'),
    ('3.154', 'En yttervinkel är summan', r'Yttervinkeln vid \(R\) ligger mitt emot vinklarna vid \(P\) och \(Q\). Hur hänger de ihop?'),
    ('3.155', 'En yttervinkel är summan', r'Kalla den mindre motstående vinkeln \(v\). Hur skriver du den andra, och vad är deras summa? Den tredje inre vinkeln ligger intill yttervinkeln.'),
    ('3.172', 'En yttervinkel är summan', r'Kalla den första inre vinkeln \(x\). Uttryck den andra inre vinkeln och yttervinkeln med \(x\), och ställ upp yttervinkelsatsen.'),
    ('3.162', 'Parallella sidor ger likformiga trianglar', r'\(DE\parallel BC\) gör triangel \(ADE\) likformig med \(ABC\). Vad är skalan \(\frac{AB}{AD}\)? Arean ändras med skalan i kvadrat.'),
    ('3.164', 'Parallella sidor ger likformiga trianglar', r'Hur många gånger längre är \(CA\) än \(CD\)? Samma skala gäller \(AB\) och \(DE\), och arean ändras med skalan i kvadrat.'),
    ('3.165', 'Parallella sidor ger likformiga trianglar', r'Triangel \(ADE\) är en förminskning av \(ABC\). Hur lång är hela \(AB\), och hur många gånger längre än \(AD\) är den?'),
    ('3.185', 'Parallella sidor ger likformiga trianglar', r'\(D\) ligger mitt på \(AB\). Hur stor del av \(AB\) är \(AD\)? Samma förhållande gäller \(DE\) och \(BC\).'),
    ('4.308', 'Läs rubrikerna och skalorna', r'Hur stora är stegen på axeln med antal elever? Följ toppen av stapeln för buss till axeln.'),
    ('4.309', 'Läs rubrikerna och skalorna', r'Leta upp den högsta punkten i diagrammet. Vilken dag står under den?'),
    ('4.312', 'Läs rubrikerna och skalorna', r'Klasserna är olika stora, så jämför andelar och inte antal. Skillnaden i procentenheter är skillnaden mellan två procentsatser.'),
    ('1.1061', 'Beräkna först \\(k=', r'Hur mycket ökar \(y\) när \(x\) går från 1 till 3? Dela med ökningen i \(x\). Sätt sedan in en av punkterna för att få \(m\).'),
    ('1.1063', 'Beräkna först \\(k=', r'Räkna ut \(k\) med punkterna \((-2,\ 1)\) och \((2,\ 9)\). Vilken av punkterna är lättast att sätta in för att få \(m\)?'),
    ('1.1142', 'Beräkna först \\(k=', r'Här minskar \(y\) när \(x\) ökar, så \(k\) blir negativt. Sätt sedan in en punkt för att få \(m\) och kontrollera med den andra.'),
    # Runda 4: den ena uppgiften i varje par som delade ledtråd (2.38/2.251 väntar på användarens beslut)
    ('1.1498', 'En av punkterna ligger på \\(y\\)-axeln. V', r'Vilken av punkterna ligger på \(y\)-axeln? Hur mycket ändras \(y\) när \(x\) går från 0 till 2?'),
    ('1.1516', 'Skriv skärningarna med axlarna som två p', r'Linjen går genom \((6,\ 0)\) och \((0,\ -3)\). Vilken av punkterna ger \(m\), och hur stor är lutningen mellan dem?'),
    ('1.171', 'Addera ekvationerna direkt så försvinner', r'Vad blir \(2y+(-2y)\)? Addera ekvationerna och lös ut \(x\).'),
    ('1.174', 'Minsta gemensamma multipel för 3 och 5 ä', r'Vilken variabel är lättast att eliminera: \(x\) med koefficienterna 4 och 6, eller \(y\) med 3 och \(-5\)? Välj de minsta talen som gör koefficienterna motsatta.'),
    ('1.176', 'Multiplicera en av ekvationerna så att \\', r'Vilket tal ska du multiplicera den andra ekvationen med för att få \(-2y\) där?'),
    ('1.237', 'Låt \\(v\\) vara antalet vuxenbiljetter oc', r'Kalla antalet vuxenbiljetter \(v\) och antalet barnbiljetter \(b\). En ekvation gäller de 6 biljetterna och en gäller 760 kr.'),
    ('1.274', 'Sätt \\(2x+1\\) i stället för \\(y\\) i den ', r'\(y\) står redan ensamt i den första ekvationen. Ersätt \(y\) i \(x+y=10\) och lös ut \(x\).'),
    ('1.295', 'Eliminera samma variabel ur två par av e', r'Vilken variabel försvinner om du adderar den första och den tredje ekvationen? Gör likadant med den andra och den tredje.'),
    ('1.305', 'Leta upp punkten där linjerna korsar var', r'Vid skärningspunkten har båda linjerna samma \(x\) och samma \(y\). Läs av koordinaterna och kontrollera dem mot rutnätet.'),
    ('2.790', 'Uttryck längden med hjälp av bredden. An', r'Kalla bredden \(x\) meter. Hur lång är rabatten då? Arean ger en andragradsekvation.'),
    ('2.345', 'Samma bas: addera exponenterna.', r'\(x^3\) betyder \(x\cdot x\cdot x\). Hur många faktorer \(x\) blir det sammanlagt i \(x^3\cdot x^5\)?'),
    ('2.586', 'Skriv 32 som en potens med basen 2.', r'Räkna 2, 4, 8, … Hur många tvåor ska multipliceras ihop för att det ska bli 32?'),
    ('2.1556', 'Dividera ett \\(y\\)-värde med värdet före', r'Hur många gånger större blir \(y\) när \(x\) ökar med 1? Kontrollera med nästa par i tabellen.'),
    ('1.1380', 'Vilket \\(y\\)-värde har alla punkter på \\', r'På \(x\)-axeln är \(y=0\). Sätt \(y=0\) i \(y=-2x+5\) och lös ut \(x\).'),
    ('3.175', '<strong>a)</strong> Ta medelvärdet av \\(', r'a) Läs av koordinaterna för \(A\) och \(B\) och ta medelvärdet av \(x\)- och \(y\)-koordinaterna. b) Räkna rutorna i \(x\)-led och \(y\)-led och använd Pythagoras sats.'),
    ('3.89', 'Två kordor skär varandra. Vilka två dela', r'Läs av delsträckorna i figuren. Multiplicera delarna på samma korda och sätt produkterna lika.'),
    ('3.73', 'Areaskalan är kvadraten på längdskalan.', r'Hur många gånger större är arean 81 cm² än 36 cm²? Längdskalan är roten ur areaskalan.'),
    ('3.62', 'Hypotenusan ligger mittemot den räta vin', r'Hypotenusan är den längsta sidan. Kateterna 7 cm och 24 cm sätts in i Pythagoras sats.'),
    ('3.257', 'Para ihop sidorna i storleksordning och ', r'Para ihop den kortaste sidan med den kortaste, den mellersta med den mellersta och den längsta med den längsta. Är kvoterna lika?'),
    ('3.129', 'Använd Pythagoras sats.', r'Kateterna är 9,0 cm och 12,0 cm. Hypotenusan \(c\) får du ur \(c^2=a^2+b^2\).'),
    ('3.309', 'Använd Pythagoras sats.', r'Kvadrera 6 och 8 och lägg ihop. Vilket tal i kvadrat blir summan?'),
    ('3.207', 'Kontrollera påståendet i båda riktningar', r'Gäller det att \(2x=6\) om \(x=3\)? Gäller det också att \(x=3\) om \(2x=6\)?'),
    ('3.142', 'Rita ut den räta vinkeln och identifiera', r'Hypotenusan \(c\) ligger mitt emot den räta vinkeln. Sätt in kateterna 8 cm och 15 cm i Pythagoras sats.'),
    ('3.209', 'Identifiera motsvarande sidor och använd', r'Vilka sidor hör ihop fast triangeln är vriden? Leta efter sidor som ligger mitt emot lika stora vinklar.'),
    ('3.354', 'Multiplicera längden i den mindre triang', r'Längdskalan 2,5 betyder att varje sida i den större triangeln är 2,5 gånger så lång som motsvarande sida i den mindre.'),
    ('3.355', 'Subtrahera den kända motstående vinkeln ', r'Yttervinkeln 132° är summan av de två motstående inre vinklarna. Hur mycket är kvar när 57° är borträknat?'),
    ('3.678', 'Ta medelvärdet av x-koordinaterna och av', r'Vilket tal ligger mitt emellan \(-5\) och 2? Gör likadant med \(y\)-koordinaterna 2 och \(-6\).'),
    ('4.215', '68,2 % motsvarar intervallet \\(\\mu\\pm\\si', r'De mittersta 68,2 % ligger inom en standardavvikelse från medelvärdet. Gå lika långt åt båda hållen från 44.'),
    ('4.226', 'Standardavvikelsen beskriver spridningen', r'Ju smalare och högre kurvan är, desto mindre är spridningen. Vilken av kurvorna A och B är smalast?'),
    ('4.128', 'Tecknet visar riktningen. Absolutbeloppe', r'Vad betyder plus- och minustecknet för sambandets riktning? Vad säger lika stort \(|r|\) om styrkan?'),
    ('5.168', 'Använd intervallet \\(\\mu\\pm\\sigma\\).', r'Hur många standardavvikelser åt varje håll från 100 sträcker sig de mittersta 68,2 %?'),
    ('1.1234', 'Skriv båda ekvationerna på formen \\(y=kx', r'Multiplicera den första ekvationen med 2 och jämför med den andra. När blir linjerna samma linje, och när blir de parallella?'),
    ('2.1569', 'Från \\(x=0\\) till \\(x=2\\) multipliceras ', r'\(f(0)=20\) ger \(C\). Hur många gånger större är 45 än 20? Från \(x=0\) till \(x=2\) har värdet multiplicerats med \(a\) två gånger.'),
    ('2.780', 'Hur lång tid tar det för mängden att hal', r'Läs av startmängden och hur lång tid en halvering tar. Hur många halveringar behövs för att komma ned till 25 mg?'),
    ('3.2027', 'Bisektrisen delar motstående sida i samm', r'\(BD\) och \(DC\) förhåller sig som \(AB\) och \(AC\). Hur skriver du \(DC\) om \(BD\) är \(x\)?'),
    ('1.1077', 'Subtrahera \\(2x\\) från båda leden.', r'Få \(y\) ensamt i vänsterledet. Vilken term ska bort från vänsterledet?'),
    ('1.968', 'Skriv en ekvation för summan och en för ', r'Kalla timmarna på söndagen \(s\). Hur många timmar blev det då på lördagen? Tillsammans blir det 10 timmar.'),
    ('1.1169', 'Jämför riktningskoefficienterna.', r'Exakt en lösning betyder att linjerna skär varandra. Vilken av ekvationerna ger en annan lutning än \(y=x+2\)?'),
    ('1.1145', 'För vinkelräta linjer är \\(k_1\\cdot k_2=', r'Vilken lutning \(k\) ger \(k\cdot0{,}5=-1\)? Sätt sedan in punkten \((1,\ 4)\) för att få \(m\).'),
    ('2.1585', 'Vilka mått har hörnet? Titta på de korta', r'Rektanglarnas korta sida är 2. Vilka mått har det saknade hörnet?'),
    ('2.1592', 'Ta halva koefficienten framför \\(x\\) och', r'Vad är hälften av talet framför \(x\)? Kvadrera det.'),
    ('2.1489', 'Kan ett tal i kvadrat bli negativt?', r'Skriv varje ekvation som \(x^2=\) ett tal. För vilken ekvation blir talet negativt?'),
    ('2.1069', 'Symmetrilinjen ligger mitt emellan nolls', r'Den lägsta punkten ligger på symmetrilinjen. Var ligger den i förhållande till nollställena \(-3\) och 5?'),
    ('1.1352', 'Utveckla båda kvadraterna. Vilka termer ', r'Utveckla \((x-1)^2\) och \((x+1)^2\) var för sig. Vad händer med \(-2x\) och \(+2x\) när du lägger ihop?'),
    ('1.1166', 'Parallella linjer har samma \\(k\\).', r'Ingen lösning betyder parallella linjer som inte sammanfaller. Vilket \(k\) behöver den första linjen då?'),
    ('4.2128', 'Lutar punkterna uppåt eller nedåt? Ligge', r'Sover eleverna mer eller mindre när skärmtiden ökar? Ligger punkterna nära en linje eller utspridda?'),
    ('4.2129', 'Använd Tvåvariabelanalys i GeoGebra.', r'Skriv timmarna i kolumn A och poängen i kolumn B i GeoGebras kalkylblad. Gör en linjär regressionsanalys och läs av \(r\).'),
    ('1.1573', 'Titta på \\(y\\)-termerna. Vad händer om d', r'Ekvationerna har \(+2y\) och \(-2y\). Lägg ihop dem så får du en ekvation med bara \(x\).'),
    ('1.1353', 'Utveckla vänsterledet. Vad händer med \\(', r'Utveckla \((x-2)^2\) med kvadreringsregeln. Vad händer med \(x^2\) när du jämför med högerledet?'),
    ('1.1660', 'Leta upp punkten där linjerna korsar var', r'Var korsar linjerna för firma A och firma B varandra? Läs av \(x\)-värdet, som är antalet mil.'),
    ('4.2239', 'Vilka åldrar bygger modellen på?', r'Mellan vilka åldrar finns det mätningar? Var i det intervallet är modellen säkrast?'),
    ('4.2311', 'Vilken knapp passar när andelen ligger m', r'Välj intervallknappen i Sannolikhetskalkylatorn och skriv in 100 och 150 som gränser.'),
]

# Delkort som annars ärver huvuduppgiftens ledtråd: (id, delens index, ledtråd).
DELLED = [
    ('4.131', 0, r'I vilket diagram ligger punkterna tätast kring en tänkt rät linje?'),
    ('4.131', 1, r'Följ punkterna i diagram A från vänster till höger. Stiger de eller faller de?'),
    ('4.136', 0, r'Skriv \(x\) och \(y\) i två kolumner i GeoGebra och använd linjär regression. Lutningen är talet framför \(x\).'),
    ('4.136', 1, r'Använd samma regression. \(m\) är konstanttermen i \(y=kx+m\).'),
    ('4.136', 2, r'Sätt in \(x=6\) i regressionslinjens ekvation.'),
    ('4.138', 0, r'Gör en linjär regression i GeoGebra. Lutningen \(k\) är talet framför \(x\).'),
    ('4.138', 1, r'Konstanttermen \(m\) är det tal i modellen som står utan \(x\).'),
    ('4.138', 2, r'Byt ut \(x\) mot 6 i modellen \(y=kx+m\).'),
    ('4.45', 0, r'De 10 % högsta har 90 % av resultaten under sig. Sök den gränsen med vänsterarean i Sannolikhetskalkylatorn.'),
    ('4.45', 1, r'Välj intervallknappen i Sannolikhetskalkylatorn och skriv in 65 och 86 som gränser.'),
    ('4.57', 0, r'Gränsen har 8 % av resultaten under sig. Sök den med vänsterarean i Sannolikhetskalkylatorn.'),
    ('4.57', 1, r'Om 12 % ligger över gränsen, hur stor andel ligger under? Sök gränsen med vänsterarean.'),
    ('4.95', 0, r'De kortaste 10 % har vänsterarean 0,1. Sök körtiden i Sannolikhetskalkylatorn.'),
    ('4.95', 1, r'Om 10 % av körtiderna ligger över gränsen, hur stor andel ligger under? Sök körtiden med vänsterarean.'),
    ('4.116', 0, r'Den 10:e percentilen har 10 % av resultaten under sig. Vilken vänsterarea ska du skriva in?'),
    ('4.116', 1, r'Den 90:e percentilen har 90 % av resultaten under sig. Sök poängen med vänsterarean.'),
    ('4.66', 0, r'Avståndet från 60 s till 80 s är två standardavvikelser. Hur lång är en?'),
    ('4.66', 1, r'40 s och 80 s ligger två standardavvikelser på var sida om medelvärdet. Hur stor andel ligger där enligt formelbladets figur?'),
    ('4.117', 0, r'Bara 10 % av monteringarna går snabbare. Vilken vänsterarea hör till den nedre gränsen?'),
    ('4.117', 1, r'10 % tar längre tid än den övre gränsen. Hur stor andel tar då kortare tid?'),
    ('4.151', 0, r'Om 5 % ligger över diplomgränsen, hur stor andel ligger under den? Sök gränsen med vänsterarean.'),
    ('4.151', 1, r'Den 20:e percentilen har vänsterarean 0,20 i Sannolikhetskalkylatorn.'),
    ('5.53', 0, r'Hur många standardavvikelser under 24 minuter ligger den nedre gränsen för de mittersta 95,4 %?'),
    ('5.53', 1, r'Gå lika långt över 24 minuter som den nedre gränsen ligger under.'),
    ('5.53', 2, r'Räkna ut 95,4 % av 500.'),
    ('5.53', 3, r'32 minuter är den övre gränsen. Hur stor andel ligger över den, och hur många av 500 ärenden är det?'),
]


def skriv_objekt(src, uid, q):
    """Byt objektet i bankfilen och behåll dess format (samma logik som `kor` i fas5_hjalp)."""
    a, b, kompakt = span(src, uid, med_form=True)
    if kompakt:
        return src[:a] + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + src[b:]
    rad = src[src.rfind('\n', 0, a) + 1:a]
    indrag = rad[:len(rad) - len(rad.lstrip())]
    if '\n' not in src[a:b] and rad.strip():
        return src[:a] + json.dumps(q, ensure_ascii=False) + src[b:]
    return src[:a] + json.dumps(q, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag) + src[b:]


def main(skriv):
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    ids = [u for u, _, _ in LED]
    assert len(ids) == len(set(ids)), 'dubbla id'
    nya = [n for _, _, n in LED]
    assert len(nya) == len(set(nya)), 'två uppgifter får samma ledtråd'
    andrade = 0
    for uid, gammal, ny in LED:
        q = json.loads(json.dumps(finns[uid]))
        ny_html = '<p>' + ny + '</p>'
        if q['ledtrad'] == ny_html:
            continue
        assert gammal in q['ledtrad'], (uid, q['ledtrad'])
        q['ledtrad'] = ny_html
        src = skriv_objekt(src, uid, q)
        andrade += 1
    for uid in sorted({u for u, _, _ in DELLED}):
        q = json.loads(json.dumps(json.loads(src[src.index('['):src.rindex(']') + 1])[[x['id'] for x in bank].index(uid)]))
        for u, j, ny in DELLED:
            if u == uid:
                assert q['spelDelar'][j].get('ledtrad') in (None, '<p>' + ny + '</p>'), (uid, j)
                q['spelDelar'][j]['ledtrad'] = '<p>' + ny + '</p>'
        src = skriv_objekt(src, uid, q)
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    for q0, q1 in zip(bank, ut):
        d = {k for k in set(q0) | set(q1) if q0.get(k) != q1.get(k)}
        assert d <= {'ledtrad', 'spelDelar'}, (q0['id'], d)
        if 'spelDelar' in d:
            for d0, d1 in zip(q0['spelDelar'], q1['spelDelar']):
                assert {k: v for k, v in d1.items() if k != 'ledtrad'} == {k: v for k, v in d0.items() if k != 'ledtrad'}
    print(f'{andrade} ledtrådar ändrade')
    if skriv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
