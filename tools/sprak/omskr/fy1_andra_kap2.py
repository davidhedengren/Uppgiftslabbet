# Fy1 kapitel 2 (densitet, enheter, mätnoggrannhet, medelhastighet), andra språkgenomläsningen (2026-12-04).
# Logg: agent/FY1_SPRAK_ANDRA_2026-12-04.md. Meningar som började med ett tal får ett subjekt, omvandlingsdrillen
# ”X har densiteten … Ange densiteten i kg/m³.” varieras, och telegramstilen i medelhastighet 2.291–2.319 (”Rita
# (15 km/h) och Frida (12 km/h) …”, ”5,0 km med 14,5 km/h respektive 12,0 km/h.”) skrivs som hela meningar. 2.291 hade en
# avbruten inledning (”Hur lång tid tar resan om man”). Tal, svar och facit är oförändrade.
R = {
    # densitet: meningar som började med ett tal
    '2.27': {'ers': [('1,0 g guld hamras till en jämntjock folie med arean 0,50 m².', 'En guldsmed hamrar 1,0 g guld till en jämntjock folie med arean 0,50 m².')]},
    '2.161': {'ers': [('5,00 liter glykol har massan 5600 g.', 'Glykolen i en dunk har volymen 5,00 liter och massan 5600 g.')]},
    '2.189': {'ers': [('4,0 liter spolarvätska med densiteten 0,80 g/cm³ blandas med 5,0 liter vatten. Anta att vätskornas volymer kan adderas.',
                       'Nora blandar 4,0 liter spolarvätska, som har densiteten 0,80 g/cm³, med 5,0 liter vatten. Räkna med att blandningens volym är summan av de två volymerna.')]},
    '2.197': {'ers': [('50,0 g guld och 50,0 g silver smälts ihop.', 'En guldsmed smälter ihop 50,0 g guld och 50,0 g silver.'),
                      ('Bestäm legeringens densitet.<br>', 'Bestäm legeringens densitet.')]},
    '2.198': {'ers': [('30 cm³ etanol blandas med 50 cm³ glycerol.', 'I en bägare blandas 30 cm³ etanol med 50 cm³ glycerol.')]},
    '2.199': {'ers': [('5,0 liter vatten fryser till is.', 'En hink med 5,0 liter vatten står ute en kall natt, och allt vatten fryser till is.')]},
    '2.202': {'ers': [('200 ml glycerol blandas med metanol så att blandningen får densiteten 1,00 g/cm³.',
                       'Man blandar 200 ml glycerol med metanol så att blandningen får densiteten 1,00 g/cm³.')]},
    '2.288': {'ers': [('1,5 liter av en vätska har massan 1,2 kg.', 'I en flaska finns 1,5 liter av en vätska. Vätskan har massan 1,2 kg.')]},
    # densitet: omvandlingsdrillen
    '2.111': {'ers': [('Ange densiteten i kg/m³.', 'Hur stor är densiteten i kg/m³?')]},
    '2.113': {'ers': [('Koppar har densiteten 8,96 g/cm³. Ange densiteten i kg/m³.', 'I en tabell står att koppar har densiteten 8,96 g/cm³. Skriv densiteten i kg/m³.')]},
    '2.115': {'ers': [('Akryl har densiteten 1,18 g/cm³. Ange densiteten i kg/m³.', 'Akrylplast har densiteten 1,18 g/cm³. Hur många kg/m³ är det?')]},
    '2.118': {'ers': [('Ange densiteten i g/cm³.', 'Hur många g/cm³ är det?')]},
    '2.283': {'ers': [('Ange densiteten i g/cm³.', 'Vilken densitet har träet uttryckt i g/cm³?')]},
    # enheter
    '2.68': {'ers': [(' till m/s. Ange två decimaler.', ' till m/s')]},
    # medelhastighet
    '2.291': {'ers': [
        ('Avståndet mellan två orter är 2,5 mil. Hur lång tid tar resan om man', 'Avståndet mellan två orter är 2,5 mil. Farten är konstant under hela resan.'),
        ('En sträcka är 25 km. Anta konstant fart i varje fall.', 'Avståndet mellan två orter är 2,5 mil. Farten är konstant under hela resan.'),
        ('Hur lång tid tar 25 km om du går med 1,5 m/s?', 'Hur lång tid tar resan om du går med 1,5 m/s?'),
        ('Hur lång tid tar 25 km om du springer med 18 km/h?', 'Hur lång tid tar resan om du springer med 18 km/h?'),
        ('Hur lång tid tar 25 km om du åker med 70 km/h?', 'Hur lång tid tar resan om du åker bil med 70 km/h?'),
        ('Hur lång tid tar 25 km med farten 0,69 km/s?', 'Hur lång tid skulle resan ta med ett jaktplan som flyger med 0,69 km/s?')]},
    '2.293': {'ers': [
        ('Johan kör med konstant 110 km/h. Han passerar Mjölby 11.34 och Linköping 11.51.',
         'Johan kör med den konstanta farten 110 km/h. Han passerar Mjölby klockan 11.34 och Linköping klockan 11.51.'),
        ('Johan kör med konstant fart 110 km/h. Han passerar Mjölby klockan 11.34 och Linköping klockan 11.51.',
         'Johan kör med den konstanta farten 110 km/h. Han passerar Mjölby klockan 11.34 och Linköping klockan 11.51.'),
        ('Hur lång tid tar en sträcka på 42,5 km med konstant fart 110 km/h?', 'Hur lång tid tar det att köra 42,5 km med den konstanta farten 110 km/h?')]},
    '2.298': {'ers': [('Gerd springer 100 m på 24 s i snitt. Hur många timmar tar ett maraton på 42 km?',
                       'Gerd springer i genomsnitt 100 m på 24 s. Hur många timmar tar ett maraton på 42 km i samma tempo?')]},
    '2.300': {'ers': [('Rita (15 km/h) och Frida (12 km/h) springer 400 m och ska gå i mål samtidigt.',
                       'Rita springer med farten 15 km/h och Frida med 12 km/h. De springer 400 m och ska gå i mål samtidigt.')]},
    '2.301': {'ers': [('Två tåg kör samma sträcka på 5,0 h och 4,0 h, och det snabbare kör 18 km/h fortare.',
                       'Två tåg kör samma sträcka. Det ena tar 5,0 h, och det andra, som kör 18 km/h fortare, tar 4,0 h.')]},
    '2.302': {'ers': [('En kula rullar med 0,850 m/s. 5,00 s senare släpps en kula med 1,25 m/s i samma riktning från samma punkt.',
                       'En kula rullar med farten 0,850 m/s. Efter 5,00 s släpps en andra kula från samma punkt. Den rullar i samma riktning med farten 1,25 m/s.'),
                      ('krockar?<br>', 'krockar?')]},
    '2.303': {'ers': [('Vattnet strömmar 3,0 km/h. Jonna ror 3,0 km uppströms och tillbaka på 1 h 20 min.',
                       'Jonna ror 3,0 km uppströms i en älv och sedan tillbaka. Det tar 1 h 20 min, och vattnet strömmar med 3,0 km/h.')]},
    '2.304': {'ers': [('Bestäm ljudets fart i järn.<br>', 'Bestäm ljudets fart i järn.')]},
    '2.307': {'ers': [
        ('Löpare A startar 10.00 med 4,2 m/s. Löpare B startar från samma ställe 5,0 minuter senare med 5,0 m/s.',
         'Löpare A startar klockan 10.00 och springer med farten 4,2 m/s. Löpare B startar från samma ställe 5,0 minuter senare och springer med 5,0 m/s.'),
        ('De springer åt samma håll. Efter att B har börjat springa: hur många minuter efter 10.00 är B 1,0 km bakom A?',
         'De springer åt samma håll. Efter att B har börjat springa minskar avståndet mellan dem. Hur många minuter efter 10.00 är B 1,0 km bakom A?')]},
    '2.309': {'ers': [('Åke startar 08.00 och kör 360 km med 85 km/h. Sanna startar 09.00 och kör',
                       'Åke startar klockan 08.00 och kör 360 km med 85 km/h. Sanna startar klockan 09.00 och kör')]},
    '2.310': {'ers': [
        ('En båt kör österut. 20 minuter senare kör en båt västerut från samma punkt med 12 km/h högre fart. När den första kört 90 minuter är de 90 km isär.',
         'En båt kör österut. Efter 20 minuter startar en andra båt från samma punkt och kör västerut med 12 km/h högre fart. När den första båten har kört i 90 minuter är båtarna 90 km från varandra.'),
        ('Pelle kör 85 km/h.', 'Pelle kör med farten 85 km/h.')]},
    '2.312': {'ers': [('I luft (343,0 m/s) tar det 23,32 ms.', 'I luft, där ljudets fart är 343,0 m/s, tar det 23,32 ms.')]},
    '2.313': {'ers': [('Ett båtrace är 2,0 km.', 'Ett båtrace är 2,0 km långt.'), ('vinner den snabbare båten?<br>', 'vinner den snabbare båten?')]},
    '2.314': {'ers': [
        ('Bertil och Karl startar samtidigt i ett terränglopp och håller sina angivna farter.',
         'Bertil och Karl startar samtidigt i ett terränglopp och håller samma fart hela vägen.'),
        ('Bertil och Karl springer terränglopp.', 'Bertil och Karl startar samtidigt i ett terränglopp och håller samma fart hela vägen.'),
        ('<p>Båda startar samtidigt och håller sin angivna fart hela vägen.</p>', ''),
        ('5,0 km med 14,5 km/h respektive 12,0 km/h. Hur många minuter väntar Bertil på Karl?',
         'Loppet är 5,0 km. Bertil springer med 14,5 km/h och Karl med 12,0 km/h. Hur många minuter väntar Bertil på Karl i mål?'),
        ('8,0 km där Bertil springer 11,0 km/h och Karl 14,0 km/h.', 'Loppet är 8,0 km. Bertil springer med 11,0 km/h och Karl med 14,0 km/h.')]},
    '2.315': {'ers': [('Om en bil körde 5 km/h snabbare skulle 150 km ta 1,5 h kortare tid. Bestäm farten.',
                       'En bil kör 150 km. Om den hade kört 5 km/h snabbare hade resan tagit 1,5 h kortare tid. Vilken fart har bilen?')]},
    '2.316': {'ers': [
        ('De första 2 h kör han långsamt, sedan 2,5 h med 1,75 gånger den farten. Bestäm den låga farten.',
         'De första 2 h kör han med en låg fart och de följande 2,5 h med 1,75 gånger så hög fart. Vilken är den låga farten?'),
        ('Ett tåg kör 80 km/h mellan stationerna men står still totalt 1,0 h. Medelfarten blir 60 km/h. Hur långt är det?',
         'Ett tåg kör med farten 80 km/h mellan stationerna, men under resan står det still i totalt 1,0 h. Medelfarten för hela resan blir 60 km/h. Hur lång är resan?')]},
    '2.317': {'ers': [('En passagerare i ett tåg (72 km/h) ser ett mötande tåg (32,4 km/h) passera på 10 s.',
                       'En passagerare sitter i ett tåg som kör med 72 km/h. Ett mötande tåg kör med 32,4 km/h och passerar passageraren på 10 s.')]},
    '2.319': {'ers': [('En bil kör 40 km/h.', 'En bil kör med farten 40 km/h.')]},
}
