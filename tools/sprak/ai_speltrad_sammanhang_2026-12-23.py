"""Nya sammanhang i spelträden 3.81–3.140 och 3.216–3.231 (minimax), språkgranskning 2026-12-23.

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
    '3.81': ('MAX', False, 5, 'Ett schackprogram (MAX) spelar mot en människa (MIN) och räknar några drag framåt. Programmet börjar. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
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
    '3.89': ('MIN', False, 6, 'En dator (MAX) spelar fyra i rad mot en människa (MIN), och människan börjar. Talen i löven är datorns bedömning av ställningen, där högre tal är bättre för datorn.',
             'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 6.'),
    '3.90': ('MAX', False, 7, 'I ett strategispel på datorn möter en AI (MAX) en mänsklig spelare (MIN). AI:n börjar. Talen i löven är hur många områden AI:n har när omgången är slut.',
             'Om båda spelar så bra de kan har AI:n 7 områden.'),
    '3.91': ('MAX', False, 8, 'Ett program (MAX) spelar luffarschack på en stor bräda mot en människa (MIN), och programmet börjar. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
             'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 8.'),
    '3.92': ('MIN', False, 11, 'Wilma (MAX) och Adam (MIN) spelar ett ordspel med bokstavsbrickor, och Adam börjar. Talen i löven är Wilmas poäng.',
             'Om båda spelar så bra de kan får Wilma 11 poäng.'),
    '3.93': ('MAX', False, 6, 'Siri (MAX) och Ali (MIN) spelar kortspelet kasino, och Siri börjar. Talen i löven är hur många kort Siri tar hem.',
             'Om båda spelar så bra de kan tar Siri hem 6 kort.'),
    '3.94': ('MAX', False, 6, 'Ebba (MAX) och Liam (MIN) turas om att lägga brickor på ett bräde, och Ebba börjar. Talen i löven är hur många rutor Ebba täcker när brädet är fullt.',
             'Om båda spelar så bra de kan täcker Ebba 6 rutor.'),
    '3.95': ('MIN', False, 9, 'Felix (MAX) och Moa (MIN) spelar ett brädspel, och Moa börjar. Talen i löven är Felix poäng när spelet är slut.',
             'Om båda spelar så bra de kan får Felix 9 poäng.'),
    '3.96': ('MAX', False, 9, 'En app för fyra i rad räknar några drag framåt innan den väljer drag. Appen (MAX) börjar mot spelaren (MIN). Talen i löven är appens bedömning av ställningen, där högre tal är bättre för appen.',
             'Om båda spelar så bra de kan når appen en ställning som den bedömer till 9.'),
    '3.97': ('MAX', False, 5, 'Isak (MAX) och Nora (MIN) turas om att ta en, två eller tre stickor, och Isak börjar. Talen i löven är Isaks poäng när stickorna är slut.',
             'Om båda spelar så bra de kan får Isak 5 poäng.'),
    '3.98': ('MIN', False, 5, 'Ett program (MAX) spelar luffarschack mot en människa (MIN), och människan gör det första draget. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
             'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 5.'),
    '3.99': ('MAX', False, 4, 'Två robotar spelar schack på en liten bräda. Den vita roboten (MAX) börjar, och den svarta är MIN. Talen i löven är hur många pjäser den vita roboten har kvar.',
             'Om båda robotarna spelar så bra de kan har den vita roboten 4 pjäser kvar.'),
    '3.100': ('MAX', False, 11, 'Syskonen Tove (MAX) och Erik (MIN) spelar ett brädspel, och Tove börjar. Talen i löven är Toves poäng när spelet är slut.',
              'Om båda spelar så bra de kan får Tove 11 poäng.'),
    '3.101': ('MIN', False, 10, 'Linnea (MAX) och Ahmed (MIN) spelar ett strategispel, och Ahmed börjar. Talen i löven är hur många områden Linnea har när spelet är slut.',
              'Om båda spelar så bra de kan har Linnea 10 områden.'),
    '3.102': ('MAX', False, 7, 'I ett äventyrsspel styr en AI (MAX) en drake som slåss mot spelarens riddare (MIN). Draken börjar. Talen i löven är hur många hälsopoäng draken har kvar.',
              'Om båda väljer så bra de kan har draken 7 hälsopoäng kvar.'),
    '3.103': ('MAX', False, 8, 'Ett damprogram (MAX) spelar mot en människa (MIN) och börjar. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 8.'),
    '3.104': ('MIN', False, 11, 'Hanna (MAX) och Viktor (MIN) spelar kalaha, och Viktor börjar. Talen i löven är hur många kulor Hanna har i sitt förråd när spelet är slut.',
              'Om båda spelar så bra de kan får Hanna 11 kulor.'),
    '3.105': ('MAX', False, 6, 'Ett schackprogram (MAX) analyserar ett slutspel mot en människa (MIN), och programmet är vid draget. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6.'),
    '3.106': ('MAX', False, 6, 'I ett rymdspel styr en AI (MAX) ett rymdskepp mot en mänsklig spelare (MIN). AI:n börjar. Talen i löven är hur många kristaller AI:n har samlat när omgången är slut.',
              'Om båda väljer så bra de kan samlar AI:n 6 kristaller.'),
    '3.107': ('MIN', False, 6, 'Ett schackprogram (MAX) spelar svart mot en människa (MIN), så människan börjar med vit. Talen i löven är programmets bedömning av ställningen, där högre tal är bättre för programmet.',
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
    '3.113': ('MAX', True, 7, 'En dator (MAX) spelar fyra i rad mot en elev (MIN) och börjar. Talen i löven är datorns bedömning av ställningen: positiva tal är bra för datorn och negativa för eleven.',
              'Om båda spelar så bra de kan når datorn en ställning som den bedömer till 7, alltså till sin fördel.'),
    '3.114': ('MAX', True, -2, 'Vera (MAX) och Ludvig (MIN) spelar ett ordspel, och Vera börjar. Talen i löven är Veras poäng minus Ludvigs poäng.',
              'Om båda spelar så bra de kan förlorar Vera med 2 poäng.'),
    '3.115': ('MIN', True, 7, 'I ett datorspel möter en AI (MAX) en mänsklig spelare (MIN), och spelaren börjar. Talen i löven är AI:ns poäng minus spelarens poäng.',
              'Om båda spelar så bra de kan vinner AI:n med 7 poäng.'),
    '3.116': ('MAX', True, 3, 'Ture (MAX) och Lisa (MIN) turas om att ta stenar från en hög, och Ture börjar. Talen i löven är Tures poäng minus Lisas poäng när stenarna är slut.',
              'Om båda spelar så bra de kan vinner Ture med 3 poäng.'),
    '3.117': ('MAX', True, 13, 'I ett byggspel på datorn tävlar två lag om att bygga det högsta tornet. Lag Röd (MAX) börjar, och lag Blå är MIN. Talen i löven är hur många våningar högre Röds torn blir än Blås, och ett negativt tal betyder att Blås torn blir högst.',
              'Om båda lagen väljer så bra de kan blir Röds torn 13 våningar högre än Blås.'),
    '3.118': ('MIN', True, -2, 'Ett schackprogram (MAX) spelar svart mot en stormästare (MIN), som börjar med vit. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för stormästaren.',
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
    '3.126': ('MAX', True, 9, 'På skolans öppna hus spelar en robotarm (MAX) fyra i rad mot besökare (MIN), och robotarmen börjar. Talen i löven är robotens bedömning av ställningen: positiva tal är bra för roboten och negativa för besökaren.',
              'Om båda spelar så bra de kan når roboten en ställning som den bedömer till 9, alltså till sin fördel.'),
    '3.127': ('MIN', True, 0, 'Kalle (MAX) och Rut (MIN) turas om att ta stenar från en hög, och Rut börjar. Talen i löven är Kalles poäng minus Ruts poäng.',
              'Om båda spelar så bra de kan blir det oavgjort.'),
    '3.128': ('MAX', True, -2, 'En app för othello (MAX) spelar mot dig (MIN) och börjar. Talen i löven är appens bedömning av ställningen: positiva tal är bra för appen och negativa för dig.',
              'Om båda spelar så bra de kan når appen en ställning som den bedömer till −2, alltså lite till din fördel.'),
    '3.129': ('MAX', True, 7, 'I ett fotbollsspel på datorn väljer AI:n (MAX) taktik mot en mänsklig spelare (MIN), och AI:n börjar. Talen i löven är hur bra läget är för AI:ns lag, och ett negativt tal betyder att spelarens lag har övertaget.',
              'Om båda väljer så bra de kan blir läget värt 7 för AI:ns lag.'),
    '3.130': ('MIN', True, 1, 'Kusinerna Alicia (MAX) och Gustav (MIN) spelar kort, och Gustav börjar. Talen i löven är Alicias poäng minus Gustavs poäng.',
              'Om båda spelar så bra de kan vinner Alicia med 1 poäng.'),
    '3.131': ('MAX', True, 6, 'Två robotar tävlar i att flytta klossar till sina hörn. Den orange roboten (MAX) börjar, och den lila är MIN. Talen i löven är hur många fler klossar den orange roboten har i sitt hörn än den lila, och ett negativt tal betyder att den lila har flest.',
              'Om båda robotarna väljer så bra de kan har den orange roboten 6 fler klossar än den lila.'),
    '3.132': ('MAX', True, 6, 'Ett schackprogram (MAX) ska svara på ett drag av en människa (MIN), och nu är det programmets tur. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för människan.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6, alltså till sin fördel.'),
    '3.133': ('MIN', True, -1, 'Tilda (MIN) utmanar skolans program för fyra i rad (MAX) och börjar. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för Tilda.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till −1, alltså lite till Tildas fördel.'),
    '3.134': ('MAX', True, 7, 'Syskonen Saga (MAX) och Melker (MIN) spelar ett räknespel, och Saga börjar. Talen i löven är Sagas poäng minus Melkers poäng.',
              'Om båda spelar så bra de kan vinner Saga med 7 poäng.'),
    '3.135': ('MAX', True, 4, 'Grannarna Lennart (MAX) och Birgitta (MIN) spelar kort, och Lennart börjar. Talen i löven är Lennarts poäng minus Birgittas poäng.',
              'Om båda spelar så bra de kan vinner Lennart med 4 poäng.'),
    '3.136': ('MIN', True, -2, 'Ett damprogram (MAX) spelar mot en klubbspelare (MIN), som börjar. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för klubbspelaren.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till −2, alltså lite till klubbspelarens fördel.'),
    '3.137': ('MAX', True, 6, 'Elvira (MAX) och Kasper (MIN) har hittat på ett eget brädspel, och Elvira börjar. Talen i löven är Elviras poäng minus Kaspers poäng.',
              'Om båda spelar så bra de kan vinner Elvira med 6 poäng.'),
    '3.138': ('MAX', True, 6, 'Ett program för fyra i rad (MAX) möter en världsmästare (MIN) och gör det första draget. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för världsmästaren.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 6, alltså till sin fördel.'),
    '3.139': ('MIN', True, 5, 'Syskonen Ida (MAX) och Charlie (MIN) spelar ett brädspel, och Charlie börjar. Talen i löven är Idas poäng minus Charlies poäng.',
              'Om båda spelar så bra de kan vinner Ida med 5 poäng.'),
    '3.140': ('MAX', True, 3, 'Ett program (MAX) spelar kinesiskt schack mot en människa (MIN) och börjar. Talen i löven är programmets bedömning av ställningen: positiva tal är bra för programmet och negativa för människan.',
              'Om båda spelar så bra de kan når programmet en ställning som det bedömer till 3, alltså till sin fördel.'),
    # Tillämpningar. Facitraderna stod redan i sammanhanget och ändras bara där sammanhanget byts.
    '3.216': ('MAX', False, 7, 'En vaktrobot (MAX) väljer först var den ska patrullera i ett lager. Sedan väljer en inkräktare (MIN) var den försöker ta sig in. Talen i löven anger hur säkert lagret är, där högre tal betyder säkrare.', None),
    '3.217': ('MAX', False, 8, 'Två företag bestämmer i tur och ordning hur mycket de ska satsa på reklam. Företaget Alfa (MAX) väljer först och Beta (MIN) sedan. Talen i löven är Alfas vinst i miljoner kronor.', None),
    '3.218': ('MIN', False, 5, 'En säljare (MAX) och en köpare (MIN) förhandlar om priset på en begagnad bil, och köparen lägger det första budet. Talen i löven är slutpriset i tiotusentals kronor.',
              'Om båda förhandlar så bra de kan blir priset 50 000 kronor.'),
    '3.219': ('MAX', False, 5, 'En schackdator (MAX) spelar vit mot en människa (MIN) och gör alltså det första draget. Talen i löven är datorns bedömning av ställningen, där högre tal är bättre för datorn.', None),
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
    assert u['spelDelar'][0]['rättSvar'] == varde, id_
    gammal = re.match(r'<p>(.*?)</p>', intro).group(1)
    assert u['t'].startswith(intro), id_
    u['spelIntro'] = intro.replace(gammal, ny, 1)
    u['t'] = u['spelIntro'] + u['t'][len(intro):]
    if bet:
        for obj in [u] + u['spelDelar']:
            obj['s'], n = re.subn(r'(Vad värdet betyder</p><p>)(.*?)(</p>)', lambda m: m.group(1) + bet + m.group(3), obj['s'])
            assert n == 1, id_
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
    assert len(NY) == 76 and len({v[3] for v in NY.values()}) == 76, 'varje sammanhang ska vara unikt'
    for id_ in NY:
        andra(U[id_])
    # ”Gör likadant för B och C, och välj sedan som roten.” är ingen naturlig svenska.
    for u in bank:
        for obj in [u] + (u.get('spelDelar') or []):
            if 'välj sedan som roten' in obj.get('ledtrad', ''):
                obj['ledtrad'] = obj['ledtrad'].replace('och välj sedan som roten.', 'och låt sedan roten välja.')
                assert 'välj sedan som roten' not in obj['ledtrad'], u['id']
    ut = src[:i] + json.dumps(bank, ensure_ascii=False, indent=2) + src[j:]
    print(f'{len(NY)} spelträd. Ändrad: {ut != src}')
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)


if __name__ == '__main__':
    main()
