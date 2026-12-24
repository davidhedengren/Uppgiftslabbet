"""Nya sammanhang i spelträden 3.81–3.255 (minimax och alfa–beta), språkgranskning 2026-12-23.

Användaren bad om en genomgång av hela AI-banken: inget ska kännas maskinskrivet eller krystat. Spelträden hade
ett femtontal mallmeningar där bara substantivet byttes (”Två kusiner/grannar/syskon spelar ett kortspel”), och i
flera framgick det inte vem som var MAX. I 3.111–3.140 stod ”MAX:s poäng” fast löven har negativa tal, och 3.226,
3.228 och 3.231 var samma uppgift med ”sparare”, ”pensionssparare” och ”nybliven sparare”.

Varje uppgift får här ett eget, handskrivet sammanhang: vem som är MAX och MIN, vem som börjar (samma spelare som i
roten) och vad talen i löven betyder. Negativa tal beskrivs bara där trädet har negativa löv. Facitraden under ”Vad
värdet betyder” säger vad rotens värde betyder i just det sammanhanget, och i tillämpningarna där spelarna byts ut
byts de också i ledtråden (”där väljer vädret”). Skriptet kontrollerar rot, tecken och rotvärde mot figuren och
stoppar om något inte stämmer. Idempotent; torrkörning utan --skriv. Kör sedan bygg-ai-nivaer-2026-11-11.py.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BANK = os.path.join(HERE, '..', '..', 'uppgifterai.js')

# id: (rot, har negativa löv, rotvärde, sammanhang, vad rotens värde betyder)
NY = {
    '3.81': ('MAX', False, 5, 'Ett schackprogram (MAX) spelar mot en människa (MIN) och räknar några drag framåt. Programmet börjar. Talen i löven anger hur bra ställningen är för programmet.',
             'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 5.'),
    '3.82': ('MAX', False, 7, 'Maja (MAX) och Leo (MIN) spelar ett kortspel, och Maja börjar. Talen i löven är Majas poäng när korten är slut.',
             'Om båda spelar så bra de kan får Maja 7 poäng.'),
    '3.83': ('MIN', False, 6, 'Elsa (MAX) och Omar (MIN) turas om att ta stickor från en hög, och Omar börjar. Talen i löven är Elsas poäng när stickorna är slut.',
             'Om båda spelar så bra de kan får Elsa 6 poäng.'),
    '3.84': ('MAX', False, 5, 'Nils (MAX) och Sara (MIN) spelar ett räknespel på mattelektionen, och Nils börjar. Talen i löven är Nils poäng.',
             'Om båda spelar så bra de kan får Nils 5 poäng.'),
    '3.85': ('MAX', False, 7, 'Ett program (MAX) spelar kalaha mot en människa (MIN) och börjar. Talen i löven är hur många kulor programmet har i sitt förråd när spelet är slut.',
             'Om båda spelar så bra de kan får programmet 7 kulor.'),
    '3.86': ('MIN', False, 3, 'Alva (MAX) och Hugo (MIN) spelar kort, och Hugo börjar. Talen i löven är hur många stick Alva tar.',
             'Om båda spelar så bra de kan tar Alva 3 stick.'),
    '3.87': ('MAX', False, 10, 'Två robotar turas om att flytta på en bana. Den blå roboten (MAX) börjar, och den röda är MIN. Talen i löven är hur många klossar den blå roboten har samlat.',
             'Om båda robotarna väljer så bra de kan samlar den blå roboten 10 klossar.'),
    '3.88': ('MAX', False, 5, 'Ines (MAX) och Kevin (MIN) spelar ett brädspel, och Ines börjar. Talen i löven är Ines poäng när spelet är slut.',
             'Om båda spelar så bra de kan får Ines 5 poäng.'),
    '3.89': ('MIN', False, 6, 'En dator (MAX) spelar fyra i rad mot en människa (MIN), och människan börjar. Talen i löven anger hur bra ställningen är för datorn.',
             'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 6.'),
    '3.90': ('MAX', False, 7, 'I ett strategispel på datorn möter en AI (MAX) en mänsklig spelare (MIN). AI:n börjar. Talen i löven är hur många områden AI:n har när omgången är slut.',
             'Om båda spelar så bra de kan har AI:n 7 områden.'),
    '3.91': ('MAX', False, 8, 'Ett program (MAX) spelar luffarschack på en stor bräda mot en människa (MIN), och programmet börjar. Talen i löven anger hur bra ställningen är för programmet.',
             'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 8.'),
    '3.92': ('MIN', False, 11, 'Wilma (MAX) och Adam (MIN) spelar ett ordspel med bokstavsbrickor, och Adam börjar. Talen i löven är Wilmas poäng.',
             'Om båda spelar så bra de kan får Wilma 11 poäng.'),
    '3.93': ('MAX', False, 6, 'Siri (MAX) och Ali (MIN) spelar kortspelet kasino, och Siri börjar. Talen i löven är hur många kort Siri tar hem.',
             'Om båda spelar så bra de kan tar Siri hem 6 kort.'),
    '3.94': ('MAX', False, 6, 'Ebba (MAX) och Liam (MIN) turas om att lägga brickor på ett bräde, och Ebba börjar. Talen i löven är hur många rutor Ebba täcker när brädet är fullt.',
             'Om båda spelar så bra de kan täcker Ebba 6 rutor.'),
    '3.95': ('MIN', False, 9, 'Felix (MAX) och Moa (MIN) spelar ett brädspel, och Moa börjar. Talen i löven är Felix poäng när spelet är slut.',
             'Om båda spelar så bra de kan får Felix 9 poäng.'),
    '3.96': ('MAX', False, 9, 'En app för fyra i rad räknar några drag framåt innan den väljer drag. Appen (MAX) börjar mot spelaren (MIN). Talen i löven anger hur bra ställningen är för appen.',
             'Om båda spelar så bra de kan når appen en ställning som den bedömer till 9.'),
    '3.97': ('MAX', False, 5, 'Isak (MAX) och Nora (MIN) turas om att ta en, två eller tre stickor, och Isak börjar. Talen i löven är Isaks poäng när stickorna är slut.',
             'Om båda spelar så bra de kan får Isak 5 poäng.'),
    '3.98': ('MIN', False, 5, 'Ett program (MAX) spelar luffarschack mot en människa (MIN), och människan gör det första draget. Talen i löven anger hur bra ställningen är för programmet.',
             'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 5.'),
    '3.99': ('MAX', False, 4, 'Två robotar spelar schack på en liten bräda. Den vita roboten (MAX) börjar, och den svarta är MIN. Talen i löven är hur många pjäser den vita roboten har kvar.',
             'Om båda robotarna spelar så bra de kan har den vita roboten 4 pjäser kvar.'),
    '3.100': ('MAX', False, 11, 'Syskonen Tove (MAX) och Erik (MIN) spelar ett brädspel, och Tove börjar. Talen i löven är Toves poäng när spelet är slut.',
              'Om båda spelar så bra de kan får Tove 11 poäng.'),
    '3.101': ('MIN', False, 10, 'Linnea (MAX) och Ahmed (MIN) spelar ett strategispel, och Ahmed börjar. Talen i löven är hur många områden Linnea har när spelet är slut.',
              'Om båda spelar så bra de kan har Linnea 10 områden.'),
    '3.102': ('MAX', False, 7, 'I ett äventyrsspel styr en AI (MAX) en drake som slåss mot spelarens riddare (MIN). Draken börjar. Talen i löven är hur många hälsopoäng draken har kvar.',
              'Om båda väljer så bra de kan har draken 7 hälsopoäng kvar.'),
    '3.103': ('MAX', False, 8, 'Ett damprogram (MAX) spelar mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 8.'),
    '3.104': ('MIN', False, 11, 'Hanna (MAX) och Viktor (MIN) spelar kalaha, och Viktor börjar. Talen i löven är hur många kulor Hanna har i sitt förråd när spelet är slut.',
              'Om båda spelar så bra de kan får Hanna 11 kulor.'),
    '3.105': ('MAX', False, 6, 'Ett schackprogram (MAX) analyserar ett slutspel mot en människa (MIN), och programmet är vid draget. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6.'),
    '3.106': ('MAX', False, 6, 'I ett rymdspel styr en AI (MAX) ett rymdskepp mot en mänsklig spelare (MIN). AI:n börjar. Talen i löven är hur många kristaller AI:n har samlat när omgången är slut.',
              'Om båda väljer så bra de kan samlar AI:n 6 kristaller.'),
    '3.107': ('MIN', False, 6, 'Ett schackprogram (MAX) spelar svart mot en människa (MIN), så människan börjar med vit. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6.'),
    '3.108': ('MAX', False, 7, 'Kompisarna Ella (MAX) och Noah (MIN) spelar ett räknespel om godisbitar, och Ella börjar. Talen i löven är hur många godisbitar Ella får.',
              'Om båda spelar så bra de kan får Ella 7 godisbitar.'),
    '3.109': ('MAX', False, 5, 'En app för damspel räknar några drag framåt. Appen (MAX) spelar mot dig (MIN) och börjar. Talen i löven är hur många pjäser appen har kvar.',
              'Om båda spelar så bra de kan har appen 5 pjäser kvar.'),
    '3.110': ('MIN', False, 9, 'Selma (MAX) och Jonatan (MIN) spelar ett räknespel, och Jonatan börjar. Talen i löven är Selmas poäng.',
              'Om båda spelar så bra de kan får Selma 9 poäng.'),
    '3.111': ('MAX', True, 6, 'Kusinerna Agnes (MAX) och Melvin (MIN) spelar kort, och Agnes börjar. Talen i löven är Agnes poäng minus Melvins poäng.',
              'Om båda spelar så bra de kan vinner Agnes med 6 poäng.'),
    '3.112': ('MIN', True, -6, 'Två robotar tävlar om att samla batterier. Den gröna roboten (MIN) börjar, och den gula är MAX. Talen i löven är hur många fler batterier den gula får än den gröna, och ett negativt tal betyder att den gröna får flest.',
              'Om båda robotarna väljer så bra de kan får den gröna roboten 6 fler batterier än den gula.'),
    '3.113': ('MAX', True, 7, 'En dator (MAX) spelar fyra i rad mot en elev (MIN) och börjar. Talen i löven anger hur bra ställningen är för datorn.',
              'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 7, alltså till sin fördel.'),
    '3.114': ('MAX', True, -2, 'Vera (MAX) och Ludvig (MIN) spelar ett ordspel, och Vera börjar. Talen i löven är Veras poäng minus Ludvigs poäng.',
              'Om båda spelar så bra de kan förlorar Vera med 2 poäng.'),
    '3.115': ('MIN', True, 7, 'I ett datorspel möter en AI (MAX) en mänsklig spelare (MIN), och spelaren börjar. Talen i löven är AI:ns poäng minus spelarens poäng.',
              'Om båda spelar så bra de kan vinner AI:n med 7 poäng.'),
    '3.116': ('MAX', True, 3, 'Ture (MAX) och Lisa (MIN) turas om att ta stenar från en hög, och Ture börjar. Talen i löven är Tures poäng minus Lisas poäng när stenarna är slut.',
              'Om båda spelar så bra de kan vinner Ture med 3 poäng.'),
    '3.117': ('MAX', True, 13, 'I ett byggspel på datorn tävlar två lag om att bygga det högsta tornet. Lag Röd (MAX) börjar, och lag Blå är MIN. Talen i löven är hur många våningar högre Röds torn blir än Blås, och ett negativt tal betyder att Blås torn blir högst.',
              'Om båda lagen väljer så bra de kan blir Röds torn 13 våningar högre än Blås.'),
    '3.118': ('MIN', True, -2, 'Ett schackprogram (MAX) spelar svart mot en stormästare (MIN), som börjar med vit. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till −2, alltså lite till stormästarens fördel.'),
    '3.119': ('MAX', True, 10, 'I ett riddarspel möter den blå riddaren (MAX) den röda riddaren (MIN), och den blå börjar. Talen i löven är den blå riddarens poäng minus den rödas.',
              'Om båda väljer så bra de kan vinner den blå riddaren med 10 poäng.'),
    '3.120': ('MAX', True, 0, 'Mira (MAX) och Sam (MIN) turas om att ta kulor ur en skål, och Mira börjar. Kulorna är värda olika många poäng. Talen i löven är Miras poäng minus Sams poäng.',
              'Om båda spelar så bra de kan blir det oavgjort.'),
    '3.121': ('MIN', True, -1, 'Kompisarna Juni (MAX) och Otto (MIN) spelar ett räknespel, och Otto börjar. Talen i löven är Junis poäng minus Ottos poäng.',
              'Om båda spelar så bra de kan förlorar Juni med 1 poäng.'),
    '3.122': ('MAX', True, 12, 'Ett othelloprogram (MAX) spelar mot en människa (MIN) och börjar. Talen i löven är hur många fler brickor programmet har än människan när spelet är slut, och ett negativt tal betyder att människan har flest.',
              'Om båda spelar så bra de kan har programmet 12 fler brickor än människan.'),
    '3.123': ('MAX', True, 13, 'Två robotar spelar kort på en teknikmässa. Den vita roboten (MAX) börjar, och den svarta är MIN. Talen i löven är den vita robotens poäng minus den svartas.',
              'Om båda robotarna spelar så bra de kan vinner den vita roboten med 13 poäng.'),
    '3.124': ('MIN', True, 1, 'Astrid (MAX) och Malte (MIN) spelar ett ordspel i en app, och Malte börjar. Talen i löven är Astrids poäng minus Maltes poäng.',
              'Om båda spelar så bra de kan vinner Astrid med 1 poäng.'),
    '3.125': ('MAX', True, -4, 'Jamal (MAX) och Freja (MIN) provar ett nytt brädspel, och Jamal börjar. Talen i löven är Jamals poäng minus Frejas poäng.',
              'Om båda spelar så bra de kan förlorar Jamal med 4 poäng.'),
    '3.126': ('MAX', True, 9, 'På skolans öppna hus spelar en robotarm (MAX) fyra i rad mot besökare (MIN), och robotarmen börjar. Talen i löven anger hur bra ställningen är för roboten.',
              'Om båda spelar så bra de kan når roboten en ställning som den bedömer till 9, alltså till sin fördel.'),
    '3.127': ('MIN', True, 0, 'Kalle (MAX) och Rut (MIN) turas om att ta stenar från en hög, och Rut börjar. Talen i löven är Kalles poäng minus Ruts poäng.',
              'Om båda spelar så bra de kan blir det oavgjort.'),
    '3.128': ('MAX', True, -2, 'En app för othello (MAX) spelar mot dig (MIN) och börjar. Talen i löven anger hur bra ställningen är för appen.',
              'Om båda spelar så bra de kan når appen en ställning som den bedömer till −2, alltså lite till din fördel.'),
    '3.129': ('MAX', True, 7, 'I ett fotbollsspel på datorn väljer AI:n (MAX) taktik mot en mänsklig spelare (MIN), och AI:n börjar. Talen i löven är hur bra läget är för AI:ns lag, och ett negativt tal betyder att spelarens lag har övertaget.',
              'Om båda väljer så bra de kan blir läget värt 7 för AI:ns lag.'),
    '3.130': ('MIN', True, 1, 'Kusinerna Alicia (MAX) och Gustav (MIN) spelar kort, och Gustav börjar. Talen i löven är Alicias poäng minus Gustavs poäng.',
              'Om båda spelar så bra de kan vinner Alicia med 1 poäng.'),
    '3.131': ('MAX', True, 6, 'Två robotar tävlar i att flytta klossar till sina hörn. Den orange roboten (MAX) börjar, och den lila är MIN. Talen i löven är antalet klossar i den orange robotens hörn minus antalet i den lilas.',
              'Om båda robotarna väljer så bra de kan har den orange roboten 6 fler klossar än den lila.'),
    '3.132': ('MAX', True, 6, 'Ett schackprogram (MAX) ska svara på ett drag av en människa (MIN), och nu är det programmets tur. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6, alltså till sin fördel.'),
    '3.133': ('MIN', True, -1, 'Tilda (MIN) utmanar skolans program för fyra i rad (MAX) och börjar. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till −1, alltså lite till Tildas fördel.'),
    '3.134': ('MAX', True, 7, 'Syskonen Saga (MAX) och Melker (MIN) spelar ett räknespel, och Saga börjar. Talen i löven är Sagas poäng minus Melkers poäng.',
              'Om båda spelar så bra de kan vinner Saga med 7 poäng.'),
    '3.135': ('MAX', True, 4, 'Grannarna Lennart (MAX) och Birgitta (MIN) spelar kort, och Lennart börjar. Talen i löven är Lennarts poäng minus Birgittas poäng.',
              'Om båda spelar så bra de kan vinner Lennart med 4 poäng.'),
    '3.136': ('MIN', True, -2, 'Ett damprogram (MAX) spelar mot en klubbspelare (MIN), som börjar. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till −2, alltså lite till klubbspelarens fördel.'),
    '3.137': ('MAX', True, 6, 'Elvira (MAX) och Kasper (MIN) har hittat på ett eget brädspel, och Elvira börjar. Talen i löven är Elviras poäng minus Kaspers poäng.',
              'Om båda spelar så bra de kan vinner Elvira med 6 poäng.'),
    '3.138': ('MAX', True, 6, 'Ett program för fyra i rad (MAX) möter en världsmästare (MIN) och gör det första draget. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6, alltså till sin fördel.'),
    '3.139': ('MIN', True, 5, 'Syskonen Ida (MAX) och Charlie (MIN) spelar ett brädspel, och Charlie börjar. Talen i löven är Idas poäng minus Charlies poäng.',
              'Om båda spelar så bra de kan vinner Ida med 5 poäng.'),
    '3.140': ('MAX', True, 3, 'Ett program (MAX) spelar kinesiskt schack mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 3, alltså till sin fördel.'),
    # Tillämpningar. Facitraderna stod redan i sammanhanget och ändras bara där sammanhanget byts.
    '3.216': ('MAX', False, 7, 'En vaktrobot (MAX) väljer först var den ska patrullera i ett lager. Sedan väljer en inkräktare (MIN) var den försöker ta sig in. Talen i löven anger hur säkert lagret är, där högre tal betyder säkrare.', None),
    '3.217': ('MAX', False, 8, 'Två företag bestämmer i tur och ordning hur mycket de ska satsa på reklam. Företaget Alfa (MAX) väljer först och Beta (MIN) sedan. Talen i löven är Alfas vinst i miljoner kronor.', None),
    '3.218': ('MIN', False, 5, 'En säljare (MAX) och en köpare (MIN) förhandlar om priset på en begagnad bil, och köparen lägger det första budet. Talen i löven är slutpriset i tiotusentals kronor.',
              'Om båda förhandlar så bra de kan blir priset 50 000 kronor.'),
    '3.219': ('MAX', False, 5, 'En schackdator (MAX) spelar vit mot en människa (MIN) och gör alltså det första draget. Talen i löven anger hur bra ställningen är för datorn.', None),
    '3.220': ('MAX', False, 5, 'Ada (MAX) och Bo (MIN) turas om att ta stickor från en hög, och Ada börjar. Talen i löven är Adas poäng när stickorna är slut.',
              'Om båda spelar så bra de kan får Ada 5 poäng.'),
    '3.221': ('MAX', False, 7, 'En drönare (MAX) väljer först flygväg med ett paket, och sedan kan vinden (MIN) vända på sämsta tänkbara sätt. Drönaren räknar med det. Talen i löven är hur många minuter drönaren kan flyga vidare när paketet är levererat.', None),
    '3.222': ('MAX', False, 6, 'En lagerrobot (MAX) väljer först väg, och sedan kan en annan robot (MIN) ställa sig i vägen. Talen i löven är hur många paket lagerroboten hinner leverera på en timme.', None),
    '3.223': ('MAX', False, 9, 'Två robotar tävlar om att samla batterier på en bana. Den blå roboten (MAX) börjar, och den röda är MIN. Talen i löven är hur många fler batterier den blå roboten får än den röda.', None),
    '3.224': ('MAX', True, 8, 'I robotfotboll turas två robotar om att välja drag. Den gula roboten (MAX) börjar, och den gröna är MIN. Talen i löven anger hur bra läget är för den gula roboten, och ett negativt tal betyder att den gröna har övertaget.', None),
    '3.225': ('MAX', True, 5, 'En butik (MAX) bestämmer först sitt pris, och sedan svarar en konkurrent (MIN) med sitt. Talen i löven är butikens vinst i tusentals kronor, där ett negativt tal betyder förlust.', None),
    '3.226': ('MAX', False, 12, 'En sparare (MAX) väljer först fond och räknar med att börsen (MIN) sedan utvecklas så dåligt som möjligt för just den fonden. Talen i löven är vinsten i hundratals kronor efter ett år.', None),
    '3.227': ('MAX', False, 7, 'Ett program (MAX) spelar luffarschack mot en människa (MIN) och börjar. Talen i löven anger hur bra slutläget är för programmet.',
              'Om båda spelar så bra de kan blir slutläget värt 7 för programmet.'),
    '3.228': ('MAX', True, 6, 'En odlare (MAX) väljer först vilken gröda som ska sås och räknar med att vädret (MIN) sedan blir så ogynnsamt som möjligt för den grödan. Talen i löven är vinsten i tusentals kronor, där ett negativt tal betyder förlust.',
              'Odlaren kan räkna med en vinst på 6 tusen kronor, även om vädret blir så dåligt som möjligt.'),
    '3.229': ('MIN', True, 4, 'I ett tennisspel på datorn väljer AI-spelaren (MAX) och den mänskliga spelaren (MIN) slag i tur och ordning. Den mänskliga spelaren servar och börjar. Talen i löven anger hur bra läget är för AI-spelaren, och ett negativt tal betyder att den mänskliga spelaren har övertaget.',
              'Om båda väljer så bra de kan blir läget värt 4 för AI-spelaren.'),
    '3.230': ('MAX', True, 8, 'Två elbolag sätter sina elpriser i tur och ordning. Norrkraft (MAX) väljer först och Söderel (MIN) svarar. Talen i löven är Norrkrafts vinst i miljoner kronor, där ett negativt tal betyder förlust.',
              'Norrkraft kan räkna med en vinst på 8 miljoner kronor om båda väljer så bra de kan.'),
    '3.231': ('MAX', True, 10, 'I en e-sportturnering väljer det ena laget (MAX) först bana, och sedan väljer motståndarlaget (MIN) sida. Talen i löven är hur många fler rundor det första laget väntas vinna än motståndarna, och ett negativt tal betyder att motståndarna vinner fler.',
              'Om båda lagen väljer så bra de kan vinner det första laget 10 rundor fler än motståndarna.'),
}

# Omgång 2: alfa–beta 3.141–3.215 och tillämpningarna 3.232–3.255. Facit och ledtrådar nämner inga spelare, så bara
# sammanhanget byts. Tillämpningarna var kopior av 3.216–3.231 och får nya situationer. id: (rot, negativa löv, text)
NY_AB = {
    '3.141': ('MAX', False, 'Ett luffarschackprogram (MAX) möter en människa (MIN) på en bräda med 10 × 10 rutor och gör det första draget. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.142': ('MAX', False, 'Clara (MAX) och Elias (MIN) spelar ett pusselspel för två i en app, och Clara börjar. Talen i löven är Claras poäng när spelet är slut.'),
    '3.143': ('MIN', False, 'Ett schackprogram (MAX) har svart mot en klubbspelare (MIN), som börjar med vit. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.144': ('MAX', False, 'Leia (MAX) och Anton (MIN) spelar ett strategispel om öar, och Leia börjar. Talen i löven är hur många öar Leia har erövrat när spelet är slut.'),
    '3.145': ('MAX', False, 'Majken (MAX) och Oskar (MIN) turas om att ta stickor från en hög, och Majken börjar. Talen i löven är Majkens poäng när stickorna är slut.'),
    '3.146': ('MIN', False, 'Lukas (MAX) och Alma (MIN) spelar ett räknespel med kort från en kortlek, och Alma börjar. Talen i löven är Lukas poäng.'),
    '3.147': ('MAX', False, 'Ett program (MAX) spelar kvarnspel mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.148': ('MAX', False, 'Elin (MAX) och Mohammed (MIN) spelar kortspelet femkort, och Elin spelar ut först. Talen i löven är hur många poäng Elin får.'),
    '3.149': ('MIN', False, 'Två robotar målar rutor på en bana i sina färger. Den gröna roboten (MIN) börjar, och den gula är MAX. Talen i löven är hur många rutor den gula roboten har målat.'),
    '3.150': ('MAX', False, 'Ellen (MAX) och Josef (MIN) spelar ett brädspel med pjäser, och Ellen börjar. Talen i löven är Ellens poäng när spelet är slut.'),
    '3.151': ('MAX', False, 'En dator (MAX) spelar fyra i rad på ett extra stort bräde mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för datorn.'),
    '3.152': ('MIN', False, 'I ett kortspel på datorn möter en AI (MAX) en mänsklig spelare (MIN), och spelaren börjar. Talen i löven är AI:ns poäng när spelet är slut.'),
    '3.153': ('MAX', False, 'Edvin (MAX) och Lova (MIN) spelar ett räknespel på rasten, och Edvin börjar. Talen i löven är Edvins poäng.'),
    '3.154': ('MAX', False, 'I ett plattformsspel styr en AI (MAX) en figur som tävlar mot en mänsklig spelare (MIN). AI:n börjar. Talen i löven är hur många mynt AI:n har samlat.'),
    '3.155': ('MIN', False, 'Stina (MAX) och Arvid (MIN) spelar kort, och Arvid börjar. Talen i löven är hur många stick Stina tar.'),
    '3.156': ('MAX', False, 'Två robotar turas om att flytta på en bana med flaggor. Den svarta roboten (MAX) börjar, och den vita är MIN. Talen i löven är hur många flaggor den svarta roboten har tagit.'),
    '3.157': ('MAX', False, 'Ett schackprogram på en surfplatta (MAX) spelar mot sin ägare (MIN) och gör det första draget. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.158': ('MIN', False, 'Ett program för fyra i rad (MAX) spelar mot en elev (MIN), och eleven börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.159': ('MAX', False, 'Ett program (MAX) spelar halma mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.160': ('MAX', False, 'Nova (MAX) och Theo (MIN) spelar kortspelet vändåtta, och Nova börjar. Talen i löven är Novas poäng när korten är slut.'),
    '3.161': ('MIN', False, 'Olle (MAX) och Signe (MIN) spelar ett pusselspel för två, och Signe börjar. Talen i löven är Olles poäng.'),
    '3.162': ('MAX', False, 'Märta (MAX) och Hampus (MIN) spelar ett brädspel med torn och slott, och Märta börjar. Talen i löven är Märtas poäng när spelet är slut.'),
    '3.163': ('MAX', False, 'En robot på ett teknikmuseum (MAX) spelar fyra i rad mot en besökare (MIN) och gör det första draget. Talen i löven anger hur bra ställningen är för roboten.'),
    '3.164': ('MIN', False, 'Linus (MAX) och Ronja (MIN) turas om att ta stickor, och Ronja börjar. Talen i löven är Linus poäng när stickorna är slut.'),
    '3.165': ('MAX', False, 'En app för luffarschack (MAX) spelar mot dig (MIN) och börjar. Talen i löven anger hur bra ställningen är för appen.'),
    '3.166': ('MAX', True, 'Klasskamraterna Ellie (MAX) och Vincent (MIN) spelar ett räknespel, och Ellie börjar. Talen i löven är Ellies poäng minus Vincents poäng.'),
    '3.167': ('MIN', True, 'Ett program (MAX) spelar kvarnspel mot en människa (MIN), och människan börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.168': ('MAX', True, 'Mormor Inger (MAX) och barnbarnet Leon (MIN) spelar kort, och mormor börjar. Talen i löven är Ingers poäng minus Leons poäng.'),
    '3.169': ('MAX', True, 'Två robotar tävlar om att samla bollar på en plan. Den röda roboten (MAX) börjar, och den blå är MIN. Talen i löven är den röda robotens antal bollar minus den blås.'),
    '3.170': ('MIN', True, 'Liv (MAX) och Malik (MIN) spelar ett brädspel, och Malik börjar. Talen i löven är Livs poäng minus Maliks poäng.'),
    '3.171': ('MAX', True, 'En dator (MAX) spelar fyra i rad mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för datorn.'),
    '3.172': ('MAX', True, 'I ett racingspel väljer en AI-förare (MAX) först väg på banan, och sedan väljer en mänsklig förare (MIN). Talen i löven är AI-förarens försprång i sekunder vid målgång, och ett negativt tal betyder att den mänskliga föraren vinner.'),
    '3.173': ('MIN', True, 'Ett luffarschackprogram (MAX) spelar mot en människa (MIN), som börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.174': ('MAX', True, 'Nelly (MAX) och Hassan (MIN) spelar ett pusselspel för två i en app, och Nelly börjar. Talen i löven är Nellys poäng minus Hassans poäng.'),
    '3.175': ('MAX', True, 'Ett schackprogram (MAX) analyserar ett mittspel mot en människa (MIN), och programmet är vid draget. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.176': ('MIN', True, 'Lea (MAX) och Kian (MIN) spelar ett strategispel om områden, och Kian börjar. Talen i löven är hur många fler områden Lea har än Kian, och ett negativt tal betyder att Kian har flest.'),
    '3.177': ('MAX', True, 'Pappa Jonas (MAX) och dottern Amira (MIN) turas om att ta stickor, och pappa börjar. Talen i löven är Jonas poäng minus Amiras poäng när stickorna är slut.'),
    '3.178': ('MAX', True, 'I ett strategispel på datorn styr Nadia (MAX) ett rike mot kompisen Filip (MIN), och Nadia börjar. Talen i löven är Nadias poäng minus Filips poäng.'),
    '3.179': ('MIN', True, 'I ett tornförsvarsspel möter en AI (MAX) en mänsklig spelare (MIN), och spelaren börjar. Talen i löven är AI:ns poäng minus spelarens poäng.'),
    '3.180': ('MAX', True, 'Eleverna på en programmeringskurs har byggt ett luffarschackprogram (MAX) som spelar mot läraren (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.181': ('MAX', True, 'Ett program (MAX) spelar go på en liten bräda mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.182': ('MIN', True, 'Ett schackprogram (MAX) spelar svart i ett blixtparti mot en människa (MIN), som börjar med vit. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.183': ('MAX', True, 'Alice (MAX) och Frans (MIN) spelar ett brädspel med pjäser, och Alice börjar. Talen i löven är Alices poäng minus Frans poäng.'),
    '3.184': ('MAX', True, 'I ett datorspel om rymdhandel möter en AI (MAX) en mänsklig spelare (MIN). AI:n börjar. Talen i löven är AI:ns vinst i spelets valuta, och ett negativt tal betyder förlust.'),
    '3.185': ('MIN', True, 'Love (MAX) och Ester (MIN) spelar ett räknespel på bussen till skolan, och Ester börjar. Talen i löven är Loves poäng minus Esters poäng.'),
    '3.186': ('MAX', True, 'Selin (MAX) och Gabriel (MIN) spelar ett pusselspel för två, och Selin börjar. Talen i löven är Selins poäng minus Gabriels poäng.'),
    '3.187': ('MAX', True, 'Ett schackprogram (MAX) spelar korrespondensschack mot en människa (MIN), och det är programmets tur. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.188': ('MIN', True, 'Två robotar spelar hockey på ett bord. Den gröna roboten (MIN) börjar, och den röda är MAX. Talen i löven anger hur bra läget är för den röda roboten, och ett negativt tal betyder att den gröna har övertaget.'),
    '3.189': ('MAX', True, 'Tvillingarna Sixten (MAX) och Svea (MIN) turas om att ta stickor, och Sixten börjar. Talen i löven är Sixtens poäng minus Sveas poäng.'),
    '3.190': ('MAX', True, 'Yusuf (MAX) och Cornelia (MIN) spelar ett räknespel med spelpengar, och Yusuf börjar. Talen i löven är Yusufs vinst i spelpengar, och ett negativt tal betyder förlust.'),
    '3.191': ('MAX', True, 'Ett program för fyra i rad (MAX) spelar mot en tränare i en spelklubb (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.192': ('MAX', True, 'I ett strategispel om rymdkolonier möter en AI (MAX) en mänsklig spelare (MIN), och AI:n börjar. Talen i löven är AI:ns poäng minus spelarens poäng.'),
    '3.193': ('MIN', True, 'Ett luffarschackprogram (MAX) spelar mot en lärare (MIN) under en lektion, och läraren börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.194': ('MAX', True, 'Tyra (MAX) och Dante (MIN) spelar ett pusselspel för två, och Tyra börjar. Talen i löven är Tyras poäng minus Dantes poäng.'),
    '3.195': ('MAX', True, 'Ett schackprogram (MAX) har vit mot en juniorspelare (MIN), så programmet börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.196': ('MIN', True, 'Mikael (MAX) och Jenny (MIN) spelar ett strategispel på datorn, och Jenny börjar. Talen i löven är Mikaels poäng minus Jennys poäng.'),
    '3.197': ('MAX', True, 'Morfar Göran (MAX) och barnbarnet Iris (MIN) turas om att ta stickor, och morfar börjar. Talen i löven är Görans poäng minus Iris poäng.'),
    '3.198': ('MAX', True, 'Ivar (MAX) och Lykke (MIN) spelar ett räknespel, och Ivar börjar. Talen i löven är Ivars poäng minus Lykkes poäng.'),
    '3.199': ('MIN', True, 'Ett program (MAX) spelar halma mot en människa (MIN), och människan börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.200': ('MAX', True, 'Rumskamraterna Olivia (MAX) och Mattias (MIN) spelar kort, och Olivia börjar. Talen i löven är Olivias poäng minus Mattias poäng.'),
    '3.201': ('MAX', True, 'Två robotar tävlar om att stapla klossar. Den gula roboten (MAX) börjar, och den svarta är MIN. Talen i löven är antalet klossar i den gula robotens stapel minus antalet i den svartas.'),
    '3.202': ('MIN', True, 'Ingrid (MAX) och Sebastian (MIN) spelar ett brädspel, och Sebastian börjar. Talen i löven är Ingrids poäng minus Sebastians poäng.'),
    '3.203': ('MAX', True, 'En spelautomat på ett nöjesfält (MAX) spelar fyra i rad mot besökare (MIN) och börjar. Talen i löven anger hur bra ställningen är för automaten.'),
    '3.204': ('MAX', True, 'Kollegorna Petra (MAX) och Hasse (MIN) turas om att ta stickor på fikarasten, och Petra börjar. Talen i löven är Petras poäng minus Hasses poäng.'),
    '3.205': ('MIN', True, 'Frida (MAX) och Rasmus (MIN) spelar ett räknespel, och Rasmus börjar. Talen i löven är Fridas poäng minus Rasmus poäng.'),
    '3.206': ('MAX', True, 'Ett program (MAX) spelar schack på en liten bräda med 5 × 5 rutor mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.207': ('MAX', True, 'Moster Annika (MAX) och Valter (MIN) spelar kort, och moster börjar. Talen i löven är Annikas poäng minus Valters poäng.'),
    '3.208': ('MIN', True, 'I ett strategispel om handel möter Lisen (MAX) kompisen Mio (MIN), och Mio börjar. Talen i löven är Lisens poäng minus Mios poäng.'),
    '3.209': ('MAX', True, 'Två lag i en klass turas om att ta stickor. Lag Gul (MAX) börjar, och lag Grön är MIN. Talen i löven är lag Guls poäng minus lag Gröns poäng.'),
    '3.210': ('MAX', True, 'Hedda (MAX) och Mats (MIN) spelar ett räknespel om spelmarker, och Hedda börjar. Talen i löven är hur många marker Hedda vinner, och ett negativt tal betyder att Hedda förlorar marker.'),
    '3.211': ('MIN', True, 'Ett program (MAX) spelar dam mot en människa (MIN), och människan börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.212': ('MAX', True, 'Teo (MAX) och Siv (MIN) spelar kort i en app, och Teo börjar. Talen i löven är Teos poäng minus Sivs poäng.'),
    '3.213': ('MAX', True, 'Hamid (MAX) och Lo (MIN) spelar ett pusselspel för två, och Hamid börjar. Talen i löven är Hamids poäng minus Los poäng.'),
    '3.214': ('MIN', True, 'Embla (MAX) och Folke (MIN) spelar ett brädspel med pjäser, och Folke börjar. Talen i löven är Emblas poäng minus Folkes poäng.'),
    '3.215': ('MAX', True, 'Ett program för fyra i rad (MAX) spelar mot sin programmerare (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.232': ('MAX', False, 'En leveransrobot på ett sjukhus (MAX) väljer först korridor, och sedan kan en sängtransport (MIN) blockera en av vägarna. Talen i löven är hur många leveranser roboten hinner göra under en timme.'),
    '3.233': ('MAX', False, 'I ett spel om att samla energi på en bana väljer den blå roboten (MAX) först, och sedan väljer den röda (MIN). Talen i löven är hur många fler energikapslar den blå roboten får än den röda.'),
    '3.234': ('MIN', False, 'I robotfotboll väljer den gröna roboten (MIN) först drag, och sedan väljer den gula (MAX). Talen i löven anger hur bra läget är för den gula roboten.'),
    '3.235': ('MAX', False, 'Ett kafé (MAX) bestämmer först sitt pris på lunch, och sedan svarar kaféet mittemot (MIN) med sitt. Talen i löven är kaféets vinst i tusentals kronor per vecka.'),
    '3.236': ('MAX', False, 'En student (MAX) väljer först hur pengarna på ett sparkonto ska placeras och räknar med att räntan (MIN) sedan ändras så ogynnsamt som möjligt. Talen i löven är avkastningen i hundratals kronor efter ett år.'),
    '3.237': ('MIN', False, 'Ett luffarschackprogram (MAX) spelar mot en människa (MIN), och människan börjar. Talen i löven anger hur bra slutläget är för programmet.'),
    '3.238': ('MAX', False, 'En säkerhetsvakt (MAX) väljer först vilken entré på en konsertarena som ska bevakas, och sedan väljer en person utan biljett (MIN) var den försöker smita in. Talen i löven anger hur säkert insläppet är.'),
    '3.239': ('MAX', False, 'Två mobiloperatörer bestämmer i tur och ordning hur mycket de ska sänka priset. Snabbnät (MAX) väljer först och Mobilia (MIN) sedan. Talen i löven är Snabbnäts vinst i miljoner kronor.'),
    '3.240': ('MAX', True, 'En bokhandel (MAX) bestämmer först sitt pris på en ny bok, och sedan svarar en nätbokhandel (MIN) med sitt. Talen i löven är bokhandelns vinst i tusentals kronor, där ett negativt tal betyder förlust.'),
    '3.241': ('MAX', True, 'Ett fotbollslag (MAX) väljer först uppställning, och sedan väljer motståndarlaget (MIN) sin. Talen i löven anger hur bra matchen ser ut för det första laget, och ett negativt tal betyder att motståndarna har övertaget.'),
    '3.242': ('MIN', True, 'Ett program (MAX) spelar kalaha mot en människa (MIN), som börjar. Talen i löven är hur många fler kulor programmet får än människan, och ett negativt tal betyder att människan får flest.'),
    '3.243': ('MAX', False, 'En räddningsbåt (MAX) väljer först rutt till en båt i nöd, och sedan kan vågorna (MIN) bli så besvärliga som möjligt längs rutten. Talen i löven är hur många minuter före utsatt tid räddningsbåten kommer fram.'),
    '3.244': ('MAX', True, 'Ett program (MAX) spelar schack mot en människa (MIN) och börjar. Talen i löven anger hur bra slutläget är för programmet, och ett negativt tal betyder att människan har övertaget.'),
    '3.245': ('MIN', False, 'En säljare (MAX) och en köpare (MIN) förhandlar om priset på en begagnad cykel, och köparen börjar. Talen i löven är slutpriset i tusentals kronor.'),
    '3.246': ('MAX', True, 'Ett schackprogram (MAX) möter ett annat program (MIN) i en datorturnering och har vit, så det börjar. Talen i löven är bedömningen av ställningen: positiva tal är bra för MAX och negativa för MIN.'),
    '3.247': ('MAX', True, 'Juno (MAX) och Bill (MIN) turas om att ta stickor från en hög, och Juno börjar. Talen i löven är Junos poäng minus Bills poäng när stickorna är slut.'),
    '3.248': ('MAX', False, 'Ett antivirusprogram (MAX) väljer först vilka filer som ska skannas, och sedan väljer ett skadeprogram (MIN) var det gömmer sig. Talen i löven anger hur väl datorn är skyddad.'),
    '3.249': ('MAX', True, 'Två flygbolag bestämmer i tur och ordning hur många avgångar de ska ha på en linje. Nordvind (MAX) väljer först och Sydflyg (MIN) sedan. Talen i löven är Nordvinds vinst i miljoner kronor, där ett negativt tal betyder förlust.'),
    '3.250': ('MIN', False, 'En konstnär (MAX) och en galleriägare (MIN) förhandlar om priset på en tavla, och galleriägaren lägger det första budet. Talen i löven är slutpriset i tusentals kronor.'),
    '3.251': ('MAX', True, 'Ett program (MAX) spelar shogi, japanskt schack, mot en människa (MIN) och börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.252': ('MAX', True, 'Två lag på en lägerskola turas om att ta stenar från en hög. Lag Ek (MAX) börjar, och lag Björk är MIN. Talen i löven är lag Eks poäng minus lag Björks poäng.'),
    '3.253': ('MAX', False, 'En cyklist (MAX) väljer först väg till skolan, och sedan kan trafikljusen (MIN) slå om på sämsta tänkbara sätt. Talen i löven är hur många minuter före lektionsstart cyklisten kommer fram.'),
    '3.254': ('MAX', False, 'En robotgräsklippare (MAX) väljer först i vilken ordning den klipper gräsmattan, och sedan kan en hund (MIN) lägga sig på sämsta tänkbara ställe. Talen i löven är hur många rutor gräsklipparen hinner klippa innan batteriet tar slut.'),
    '3.255': ('MAX', True, 'Två drönare tävlar om att ta flaggor i en hall. Den vita drönaren (MAX) börjar, och den svarta är MIN. Talen i löven är den vita drönarens antal flaggor minus den svartas.'),
}
for _k, (_rot, _neg, _text) in NY_AB.items():
    NY[_k] = (_rot, _neg, None, _text, None)

# Facitraden om vad rotens värde betyder i alfa–beta-tillämpningarna. id: (gammal mening, ny mening)
BET_AB = {
    '3.232': ('Lagerroboten kan räkna med att hinna leverera 7 paket, även om den andra roboten ställer sig så illa som möjligt.',
              'Leveransroboten kan räkna med att hinna göra 7 leveranser, även om sängtransporten blockerar så illa som möjligt.'),
    '3.233': ('Om båda robotarna väljer så bra de kan får den blå roboten 3 fler batterier än den röda.',
              'Om båda robotarna väljer så bra de kan får den blå roboten 3 fler energikapslar än den röda.'),
    '3.235': ('Butiken kan räkna med en vinst på 7 tusen kronor om båda väljer så bra de kan.',
              'Kaféet kan räkna med en vinst på 7 000 kronor i veckan om båda väljer så bra de kan.'),
    '3.236': ('Spararen kan räkna med en vinst på 8 hundra kronor, även om börsen går så dåligt som möjligt.',
              'Studenten kan räkna med en avkastning på 800 kronor, även om räntan ändras så ogynnsamt som möjligt.'),
    '3.237': ('Om båda spelar så bra de kan blir slutläget värt 4 för spelagenten.',
              'Om båda spelar så bra de kan blir slutläget värt 4 för programmet.'),
    '3.238': ('Vaktroboten kan se till att säkerheten blir 5, hur inkräktaren än väljer.',
              'Vakten kan se till att säkerheten blir 5, hur personen utan biljett än väljer.'),
    '3.239': ('Alfa kan räkna med en vinst på 13 miljoner kronor om båda väljer så bra de kan.',
              'Snabbnät kan räkna med en vinst på 13 miljoner kronor om båda väljer så bra de kan.'),
    '3.240': ('Butiken kan räkna med en vinst på 8 tusen kronor om båda väljer så bra de kan.',
              'Bokhandeln kan räkna med en vinst på 8 000 kronor om båda väljer så bra de kan.'),
    '3.241': ('Spararen kan räkna med en vinst på 5 hundra kronor, även om börsen går så dåligt som möjligt.',
              'Om båda lagen väljer så bra de kan ser matchen ut att bli värd 5 för det första laget, alltså till dess fördel.'),
    '3.242': ('Om båda spelar så bra de kan blir slutläget värt −5 för spelagenten.',
              'Om båda spelar så bra de kan får programmet 5 kulor färre än människan.'),
    '3.243': ('Drönaren kan räkna med 14 minuters flygtid kvar, även om vinden blir så dålig som möjligt.',
              'Räddningsbåten kan räkna med att komma fram 14 minuter före utsatt tid, även om vågorna blir så besvärliga som möjligt.'),
    '3.244': ('Om båda spelar så bra de kan blir slutläget värt 5 för spelagenten.',
              'Om båda spelar så bra de kan blir slutläget värt 5 för programmet.'),
    '3.245': ('Om båda förhandlar så bra de kan blir priset 4 tusen kronor.',
              'Om båda förhandlar så bra de kan blir priset 4 000 kronor.'),
    '3.246': ('Om båda spelar så bra de kan blir datorns bedömning av slutläget 2.',
              'Om båda programmen spelar så bra de kan blir ställningen värd 2, alltså lite till MAX fördel.'),
    '3.247': ('Om båda spelar så bra de kan vinner Ada med 6 poäng.',
              'Om båda spelar så bra de kan vinner Juno med 6 poäng.'),
}

# Omgång 3: de äldre tillämpningarna 3.62–3.78, där sammanhanget står efter figuren. Ledtrådarna som nämnde de gamla
# spelarna är ändrade i tools/ai_egna_ledtradar.py. id: (rot, negativa löv, text)
NY_FIG = {
    '3.62': ('MAX', True, 'Vilma (MAX) och Aron (MIN) spelar ett brädspel, och Vilma börjar. Talen i löven är Vilmas poäng minus Arons poäng.'),
    '3.63': ('MIN', True, 'En schackdator (MAX) spelar svart mot en människa (MIN), som börjar med vit. Talen i löven anger hur bra ställningen är för datorn.'),
    '3.64': ('MAX', True, 'Kusinerna Alba (MAX) och Milo (MIN) spelar kort, och Alba börjar. Talen i löven är Albas poäng minus Milos poäng.'),
    '3.65': ('MIN', True, 'Ett luffarschackprogram (MAX) spelar mot en elev (MIN), och eleven börjar. Talen i löven anger hur bra ställningen är för programmet.'),
    '3.66': ('MAX', False, 'Klara (MAX) och Benjamin (MIN) spelar ett räknespel, och Klara börjar. Talen i löven är Klaras poäng.'),
    '3.67': ('MIN', False, 'En dator (MAX) spelar fyra i rad mot en människa (MIN), och människan lägger den första brickan. Talen i löven anger hur bra ställningen är för datorn.'),
    '3.68': ('MAX', False, 'I ett strategispel möter en AI (MAX) en mänsklig spelare (MIN), och AI:n börjar. Talen i löven är AI:ns poäng.'),
    '3.69': ('MIN', False, 'Två robotar turas om att flytta på en bana. Den gröna roboten (MIN) börjar, och den blå är MAX. Talen i löven är den blå robotens poäng.'),
    '3.70': ('MAX', False, 'Ett program (MAX) spelar ett brädspel mot en människa (MIN) och börjar. Talen i löven anger hur bra slutläget är för programmet.'),
    '3.71': ('MIN', False, 'Bella (MAX) och Vidar (MIN) spelar kort, och Vidar börjar. Talen i löven är Bellas poäng.'),
    '3.72': ('MAX', False, 'En dator (MAX) spelar luffarschack mot en människa (MIN) och börjar. Talen i löven anger hur bra slutläget är för datorn.'),
    '3.73': ('MAX', False, 'Sofia (MAX) och Hjalmar (MIN) spelar ett brädspel, och Sofia börjar. Talen i löven är Sofias poäng.'),
    '3.74': ('MAX', False, 'En app (MAX) spelar kort mot dig (MIN) och börjar. Talen i löven är appens poäng.'),
    '3.75': ('MIN', False, 'Rakel (MAX) och Edvard (MIN) spelar ett strategispel, och Edvard börjar. Talen i löven är Rakels poäng.'),
    '3.76': ('MAX', False, 'Ett program för fyra i rad (MAX) spelar mot en lärare (MIN) och börjar. Talen i löven anger hur bra slutläget är för programmet.'),
    '3.77': ('MIN', False, 'Två robotar tävlar på en bana. Den röda roboten (MIN) börjar, och den gula är MAX. Talen i löven är den gula robotens poäng.'),
    '3.78': ('MAX', False, 'Nathalie (MAX) och Jesper (MIN) spelar ett brädspel, och Nathalie börjar. Talen i löven är Nathalies poäng.'),
}


def andra_efter_figur(u):
    id_ = u['id']
    rot, neg, ny = NY_FIG[id_]
    intro = u['spelIntro']
    svg = re.search(r'<svg.*?</svg>', intro, re.S).group(0)
    assert ('MAX i roten' in svg) == (rot == 'MAX'), id_
    assert (min(lov(svg)) < 0) == neg, id_
    assert u['t'].startswith(intro), id_
    m = re.search(r'</div><p>(.*?)</p>', intro, re.S)
    assert not m.group(1).startswith('Spelträdet'), id_
    u['spelIntro'] = intro[:m.start(1)] + ny + intro[m.end(1):]
    u['t'] = u['spelIntro'] + u['t'][len(intro):]


# 3.61 talade om A:s värde i inledningen och frågade sedan efter det i a).
AVSLOJAR = {'3.61': '<p>A undersöks först och får värdet 4.</p>'}

# Alfa–beta 3.141–3.190 hade en allmän facitrad: ”Om båda väljer så bra de kan slutar spelet i ett läge som är värt N för
# MAX.” Den säger nu vad värdet betyder i sammanhanget (huvudfacit och delkort a). id: (rotvärde, ny mening)
BET_ALLM = 'Om båda väljer så bra de kan slutar spelet i ett läge som är värt {} för MAX.'
BET_AB2 = {
    '3.141': (2, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 2.'),
    '3.142': (5, 'Om båda spelar så bra de kan får Clara 5 poäng.'),
    '3.143': (9, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 9.'),
    '3.144': (8, 'Om båda spelar så bra de kan erövrar Leia 8 öar.'),
    '3.145': (12, 'Om båda spelar så bra de kan får Majken 12 poäng.'),
    '3.146': (11, 'Om båda spelar så bra de kan får Lukas 11 poäng.'),
    '3.147': (3, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 3.'),
    '3.148': (8, 'Om båda spelar så bra de kan får Elin 8 poäng.'),
    '3.149': (12, 'Om båda robotarna väljer så bra de kan målar den gula roboten 12 rutor.'),
    '3.150': (11, 'Om båda spelar så bra de kan får Ellen 11 poäng.'),
    '3.151': (5, 'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 5.'),
    '3.152': (6, 'Om båda spelar så bra de kan får AI:n 6 poäng.'),
    '3.153': (6, 'Om båda spelar så bra de kan får Edvin 6 poäng.'),
    '3.154': (6, 'Om båda väljer så bra de kan samlar AI:n 6 mynt.'),
    '3.155': (10, 'Om båda spelar så bra de kan tar Stina 10 stick.'),
    '3.156': (13, 'Om båda robotarna väljer så bra de kan tar den svarta roboten 13 flaggor.'),
    '3.157': (11, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 11.'),
    '3.158': (12, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 12.'),
    '3.159': (5, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 5.'),
    '3.160': (4, 'Om båda spelar så bra de kan får Nova 4 poäng.'),
    '3.161': (7, 'Om båda spelar så bra de kan får Olle 7 poäng.'),
    '3.162': (12, 'Om båda spelar så bra de kan får Märta 12 poäng.'),
    '3.163': (6, 'Om båda spelar så bra de kan når roboten en ställning som den bedömer till 6.'),
    '3.164': (5, 'Om båda spelar så bra de kan får Linus 5 poäng.'),
    '3.165': (5, 'Om båda spelar så bra de kan når appen en ställning som den bedömer till 5.'),
    '3.166': (11, 'Om båda spelar så bra de kan vinner Ellie med 11 poäng.'),
    '3.167': (1, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 1, alltså lite till sin fördel.'),
    '3.168': (0, 'Om båda spelar så bra de kan blir det oavgjort mellan mormor och Leon.'),
    '3.169': (7, 'Om båda robotarna väljer så bra de kan samlar den röda roboten 7 fler bollar än den blå.'),
    '3.170': (-4, 'Om båda spelar så bra de kan förlorar Liv med 4 poäng.'),
    '3.171': (2, 'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 2, alltså lite till sin fördel.'),
    '3.172': (6, 'Om båda väljer så bra de kan kommer AI-föraren i mål 6 sekunder före den mänskliga föraren.'),
    '3.173': (3, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 3, alltså till sin fördel.'),
    '3.174': (3, 'Om båda spelar så bra de kan vinner Nelly med 3 poäng.'),
    '3.175': (7, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 7, alltså till sin fördel.'),
    '3.176': (-1, 'Om båda spelar så bra de kan får Kian ett område mer än Lea.'),
    '3.177': (7, 'Om båda spelar så bra de kan vinner pappa Jonas med 7 poäng.'),
    '3.178': (8, 'Om båda spelar så bra de kan vinner Nadia med 8 poäng.'),
    '3.179': (3, 'Om båda spelar så bra de kan vinner AI:n med 3 poäng.'),
    '3.180': (4, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 4, alltså till sin fördel.'),
    '3.181': (13, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 13, alltså klart till sin fördel.'),
    '3.182': (3, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 3, alltså till sin fördel.'),
    '3.183': (-1, 'Om båda spelar så bra de kan förlorar Alice med 1 poäng.'),
    '3.184': (6, 'Om båda spelar så bra de kan vinner AI:n 6 i spelets valuta.'),
    '3.185': (-4, 'Om båda spelar så bra de kan förlorar Love med 4 poäng.'),
    '3.186': (8, 'Om båda spelar så bra de kan vinner Selin med 8 poäng.'),
    '3.187': (14, 'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 14, alltså klart till sin fördel.'),
    '3.188': (-2, 'Om båda robotarna väljer så bra de kan blir läget värt −2 för den röda roboten, alltså lite till den grönas fördel.'),
    '3.189': (1, 'Om båda spelar så bra de kan vinner Sixten med 1 poäng.'),
    '3.190': (9, 'Om båda spelar så bra de kan vinner Yusuf 9 spelpengar.'),
}

# Spelarna i ledtrådarna där sammanhanget byts ut (”där väljer spararen”).
LED = {
    '3.228': [('där väljer börsen', 'där väljer vädret'), ('där väljer spararen', 'där väljer odlaren')],
    '3.229': [('där väljer den gröna roboten', 'där väljer den mänskliga spelaren'),
              ('där väljer den gula roboten', 'där väljer AI-spelaren')],
    '3.230': [('där väljer butiken', 'där väljer Norrkraft'), ('där väljer konkurrenten', 'där väljer Söderel')],
    '3.231': [('där väljer spararen', 'där väljer det första laget'), ('där väljer börsen', 'där väljer motståndarlaget')],
    '3.227': [('där väljer spelagenten', 'där väljer programmet')],
}


def lov(svg):
    return [int(x.replace('−', '-')) for x in re.findall(r'>(−?\d+)</text>', svg)]


def andra(u):
    id_ = u['id']
    rot, neg, varde, ny, bet = NY[id_]
    intro = u['spelIntro']
    svg = re.search(r'<svg.*?</svg>', intro, re.S).group(0)
    assert ('Spelträd med MAX i roten' in svg) == (rot == 'MAX'), id_
    assert (min(lov(svg)) < 0) == neg, id_
    assert varde is None or u['spelDelar'][0]['rättSvar'] == varde, id_
    gammal = re.match(r'<p>(.*?)</p>', intro).group(1)
    assert u['t'].startswith(intro), id_
    u['spelIntro'] = intro.replace(gammal, ny, 1)
    u['t'] = u['spelIntro'] + u['t'][len(intro):]
    if bet:
        for obj in [u] + u['spelDelar']:
            obj['s'], n = re.subn(r'(Vad värdet betyder</p><p>)(.*?)(</p>)', lambda m: m.group(1) + bet + m.group(3), obj['s'])
            assert n == 1, id_
    if id_ in BET_AB:
        gammal_bet, ny_bet = BET_AB[id_]
        for obj in [u] + u['spelDelar']:
            obj['s'] = obj['s'].replace(gammal_bet, ny_bet)
        assert ny_bet in u['s'] and gammal_bet not in u['s'], id_
    for gammalt, nytt in LED.get(id_, []):
        for obj in [u] + u['spelDelar']:
            obj['ledtrad'] = obj.get('ledtrad', '').replace(gammalt, nytt)
            assert gammalt not in obj['ledtrad'], (id_, gammalt)
    text = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', u['t'] + u['s'] + json.dumps(u['spelDelar'], ensure_ascii=False), flags=re.S))
    for gammalt_ord in ('pensionssparare', 'nybliven sparare', 'skobutik', 'spelagenten'):
        assert gammalt_ord not in text, (id_, gammalt_ord)


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    i, j = src.index('['), src.rindex(']') + 1
    bank = json.loads(src[i:j])
    U = {u['id']: u for u in bank}
    assert len(NY) == 175 and len({v[3] for v in NY.values()}) == 175, 'varje sammanhang ska vara unikt'
    for id_ in NY:
        andra(U[id_])
    for id_ in NY_FIG:
        andra_efter_figur(U[id_])
    assert len({v[2] for v in NY_FIG.values()} | {v[3] for v in NY.values()}) == len(NY) + len(NY_FIG)
    for id_, (varde, ny_bet) in BET_AB2.items():
        u = U[id_]
        gammal_bet = BET_ALLM.format(str(varde).replace('-', '−'))
        assert u['spelDelar'][0]['rättSvar'] in (varde,) or gammal_bet in u['s'] or ny_bet in u['s'], id_
        for obj in [u] + u['spelDelar']:
            obj['s'] = obj['s'].replace(gammal_bet, ny_bet)
        assert ny_bet in u['s'] and 'slutar spelet i ett läge' not in u['s'], id_
    for id_, mening in AVSLOJAR.items():
        u = U[id_]
        u['spelIntro'] = u['spelIntro'].replace(mening, '')
        u['t'] = u['t'].replace(mening, '')
    # ”Gör likadant för B och C, och välj sedan som roten.” är ingen naturlig svenska.
    for u in bank:
        for obj in [u] + (u.get('spelDelar') or []):
            if 'välj sedan som roten' in obj.get('ledtrad', ''):
                obj['ledtrad'] = obj['ledtrad'].replace('och välj sedan som roten.', 'och låt sedan roten välja.')
                assert 'välj sedan som roten' not in obj['ledtrad'], u['id']
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(NY) + len(NY_FIG)} spelträd. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
