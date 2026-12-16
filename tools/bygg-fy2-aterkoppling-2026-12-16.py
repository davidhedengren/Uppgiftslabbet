"""Fy2, fas 4. Granska med python tools/bygg-fy2-aterkoppling-2026-12-16.py och lägg till --skriv för att spara."""
import argparse
import json
from pathlib import Path

# Kort och svarstext → gammal och ny kommentar. Rätt svar står först per kort.
SVAR = {
    '2.90': {
        'Förstärkt (maximum)': (None,
            'Ljudet från den ena högtalaren går 0,50 m längre. Det är precis en våglängd, så vågtopparna når P samtidigt.'),
        'Försvagat (minimum)': ('Vägskillnaden delat med våglängden är 0,50/0,50 = 1, ett heltal. Vågorna förstärker varandra.',
            'För att få ett minimum behöver den ena vågen färdas en halv våglängd extra utöver ett helt antal våglängder.'),
    },
    '2.116': {
        'Amplituden fördubblas': (None,
            'Om varje vågtopp är 1 cm hög blir den gemensamma toppen 2 cm hög. Båda vågorna bidrar lika mycket.'),
        'Amplituden blir noll': ('Två toppar som sammanfaller ger en dubbelt så hög topp, inte noll.',
            'För fullständig utsläckning behöver en topp möta en lika djup dal.'),
        'Amplituden är oförändrad': ('När två toppar sammanfaller adderas de.',
            'Om amplituden var oförändrad skulle bara en av topparna bidra. Här ger båda vågorna ett utslag uppåt.'),
        'Amplituden halveras': ('När två toppar sammanfaller adderas de, så amplituden blir större.',
            'För att toppen ska bli lägre behöver den andra vågen ge ett utslag nedåt. Här är båda utslagen uppåt.'),
    },
    '2.117': {
        'Konstruktiv': (None,
            'På 0,80 m ryms två hela våglängder. Vågorna är därför i fas även när de kommer fram.'),
        'Destruktiv': ('Vägskillnaden delat med våglängden är 0,80/0,40 = 2, ett heltal. Vågorna förstärker varandra.',
            'Utsläckning kräver att en vågtopp möter en vågdal. En förskjutning med två hela perioder ger topp mot topp.'),
    },
    '2.118': {
        'Destruktiv': (None,
            'En vågtopp från den ena källan möter en vågdal från den andra. Den extra sträckan 0,25 m är en halv våglängd.'),
        'Konstruktiv': ('Vägskillnaden delat med våglängden är 0,25/0,50 = 0,5, alltså en halv våglängd extra. Vågorna släcker ut varandra.',
            'Förstärkning får man här vid vägskillnaderna 0 m, 0,50 m, 1,00 m och så vidare. Punkten ligger mitt emellan två sådana värden.'),
    },
    '2.121': {
        'Minimum': (None,
            'Vägskillnaden är 0,90 m, alltså en och en halv våglängd. Den sista halva våglängden gör att vågorna kommer fram i motfas.'),
        'Maximum': ('Vägskillnaden delat med våglängden är 0,90/0,60 = 1,5, alltså en halv våglängd extra. Vågorna släcker ut varandra.',
            'För ett maximum skulle vägskillnaden behöva vara till exempel 0,60 m eller 1,20 m.'),
    },
    '2.151': {
        'Vägskillnaden är 0. I fas hörs ett maximum, i motfas ett minimum.': (None,
            'Ljudet tar lika lång tid från båda högtalarna till C. Den fasskillnad som finns vid högtalarna finns därför kvar i C.'),
        'Vägskillnaden är 0. I fas hörs ett minimum, i motfas ett maximum.': ('Det är omvänt. I fas och med samma väg möts topp mot topp, så det blir maximum.',
            'När högtalarna spelar i fas når två trycktoppar C samtidigt. Det ger ett starkare ljud.'),
        'Vägskillnaden är en halv våglängd. I fas hörs ett minimum.': ('C ligger mitt emellan högtalarna, så vägskillnaden är 0.',
            'Mät från vardera högtalaren till C. För att få en halv våglängd i skillnad måste den ena vägen vara längre.'),
        'Vägskillnaden är 0. Maximum hörs i båda fallen.': ('I motfas möts topp mot dal när vägskillnaden är 0. Det ger ett minimum.',
            'När sladdarna kastas om ger den ena högtalaren ett undertryck samtidigt som den andra ger ett övertryck.'),
    },
    '2.152': {
        'Interferensmaximum': (None,
            'Det ena ljudet går 7,2 − 6,4 = 0,8 m längre till P. Det är en hel våglängd, så trycktopparna kommer fram samtidigt.'),
        'Interferensminimum': ('Vägskillnaden delat med våglängden är 0,8/0,80 = 1, ett heltal. Vågorna förstärker varandra.',
            'På en halv period färdas ljudet 0,40 m. Här är skillnaden mellan vägarna dubbelt så stor.'),
    },
    '2.156': {
        'Försvagat, P ligger i ett minimum': (None,
            'Våglängden är 340/680 = 0,50 m. På den extra sträckan 0,75 m ryms en och en halv våglängd. Ljudet försvagas därför i P.'),
        'Förstärkt, P ligger i ett maximum': ('Vägskillnaden delat med våglängden är 0,75/0,50 = 1,5, alltså en halv våglängd extra. Vågorna släcker ut varandra.',
            'Högtalarna spelar i fas, men ljudet tar olika lång tid till P. För ett maximum måste tidsskillnaden vara ett helt antal perioder.'),
    },
    '2.164': {
        'Minimum': (None,
            'Från källorna till P är det ungefär 2,83 m och 2,24 m. Skillnaden 0,59 m är halva våglängden, så topp möter dal.'),
        'Maximum': ('Vägskillnaden är \\(\\sqrt8-\\sqrt5\\approx0{,}59\\) m, ungefär en halv våglängd. Det ger ett minimum.',
            'Avståndet 0,50 m går från M till P. För interferensen behöver du i stället jämföra de två sneda vägarna från källorna.'),
    },
    '2.165': {
        'Starkt, P ligger i ett maximum': (None,
            'Ljudet går ungefär 0,46 m längre från den ena högtalaren. Det är en hel våglängd vid 735 Hz, så ljuden förstärker varandra.'),
        'Svagt, P ligger i ett minimum': ('Vägskillnaden är ungefär 0,46 m, och våglängden är 340/735 ≈ 0,46 m. En hel våglängd ger ett maximum.',
            'För det första minimumet skulle vägarna skilja sig med ungefär 0,23 m. Här är skillnaden dubbelt så stor.'),
    },
    '2.166': {
        'Minimum': (None,
            'Vägarna till P skiljer sig med 0,76 m. Det är hälften av våglängden 1,52 m, så ljudvågorna når P i motfas.'),
        'Maximum': ('Vägskillnaden är ungefär 0,76 m, och våglängden är 340/223 ≈ 1,52 m. En halv våglängd ger ett minimum.',
            'Ett maximum kräver att ett helt antal våglängder ryms i vägskillnaden. Här ryms mindre än en hel våglängd och vägarna är olika långa.'),
    },
    '3.161': {
        'nedåt': (None,
            'Rikta höger tumme åt höger och fingrarna ut ur papperet, mot dig. Handflatan visar att kraften är riktad nedåt.'),
        'uppåt': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Uppåt skulle kraften peka om fältet gick in i papperet. Punkterna visar att det kommer mot dig.'),
        'höger': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Pilen åt höger visar hur strömmen går. Den magnetiska kraften verkar tvärs över ledaren.'),
        'vänster': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Åt vänster skulle kraften verka längs ledaren, fast mot strömmen. Här ska den bilda rät vinkel med ledaren.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft in i papperet skulle vara motriktad fältet. Kraften ska stå vinkelrätt mot fältet.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Punkterna visar magnetfältet. Eftersom det pekar mot dig måste kraften ligga i papperets plan.'),
    },
    '3.162': {
        'uppåt': (None,
            'Punkterna visar att fältet går mot dig. Med höger tumme åt vänster och fingrarna mot dig vänds handflatan uppåt.'),
        'nedåt': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Nedåt stämmer för ström åt höger i det här fältet. Titta på åt vilket håll pilen på staven pekar.'),
        'höger': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Höger och vänster ligger båda längs staven. Kraften ska vara vinkelrät mot den.'),
        'vänster': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Åt vänster går strömmen. Titta på vart handflatan är vänd när tummen pekar åt vänster.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Då skulle kraften peka rakt mot magnetfältet. Tänk på att vinkeln mellan dem ska vara 90°.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Fältet pekar ut ur papperet. En kraft i samma riktning skulle sakna den räta vinkeln mot fältet.'),
    },
    '3.163': {
        'höger': (None,
            'Håll höger tumme uppåt längs ledaren. När fingrarna pekar mot dig är handflatan vänd åt höger.'),
        'vänster': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Med strömmen uppåt skulle ett fält in i papperet ge kraft åt vänster. Här visar punkterna motsatt fältriktning.'),
        'uppåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Tummen pekar uppåt i strömmens riktning. Handflatan visar kraftens riktning.'),
        'nedåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Nedåt är motsatt strömriktningen. Kraften verkar i stället åt sidan, vinkelrätt mot ledaren.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft bort från dig skulle vara parallell med fältlinjerna och riktad mot fältet.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Ut ur papperet är magnetfältets riktning. Den magnetiska kraften är vinkelrät mot den.'),
    },
    '3.164': {
        'vänster': (None,
            'Följ strömpilen nedåt med höger tumme. Låt fingrarna peka ut ur papperet. Då visar handflatan åt vänster.'),
        'höger': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'En kraft åt höger får man om strömmen går uppåt i det här fältet. Följ pilen på staven med tummen.'),
        'uppåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Rakt uppåt är längs staven. Fältet ger en kraft tvärs över den.'),
        'nedåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Strömpilen pekar nedåt. Använd den för att placera tummen och läs sedan av handflatans riktning.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'In i papperet är motsatt fältets riktning. En vinkelrät kraft måste här ligga i papperets plan.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Punkterna visar vart de övriga fingrarna ska peka. Det är handflatan som visar kraftens riktning.'),
    },
    '3.165': {
        'uppåt': (None,
            'Kryssen visar att fältet går bort från dig. Pekar höger tumme åt höger och fingrarna bort från dig, blir kraften riktad uppåt.'),
        'nedåt': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Om kryssen byttes mot punkter skulle kraften bli riktad nedåt. Ett byte av fältriktning vänder kraften.'),
        'höger': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Strömmen går åt höger genom kopparstaven. Vilka riktningar är vinkelräta mot staven?'),
        'vänster': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'En kraft åt vänster skulle ligga i stavens längdriktning. Magnetfältet trycker staven åt sidan.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Kryssen visar magnetfältets riktning in i papperet. Kraften ska bilda 90° med den riktningen.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Ut ur papperet skulle ge 180° mellan kraften och fältet. Vinkeln ska vara 90°.'),
    },
    '3.166': {
        'vänster': (None,
            'Med höger tumme uppåt och fingrarna in i papperet pekar handflatan åt vänster. Det är åt det hållet ledaren trycks.'),
        'höger': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Åt höger vore rätt om fältet pekade mot dig. Ett kryss visar bakänden av en pil som går bort från dig.'),
        'uppåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Strömmen följer ledaren uppåt. Kraften måste verka tvärs över den.'),
        'nedåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Nedåt skulle kraften verka rakt mot strömmen. Pröva en riktning som bildar 90° med strömpilen.'),
        'in i pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Det är fältet som pekar in i papperet. Kraften är vinkelrät mot fältet och syns därför som en pil i papperets plan.'),
        'ut ur pappret': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft mot dig skulle ligga längs en fältlinje. Den magnetiska kraften verkar tvärs mot fältlinjerna.'),
    },
    '3.167': {
        'uppåt': (None,
            'Här visar punkten strömmen. Rikta höger tumme mot dig och fingrarna åt höger längs fältet. Handflatan är då vänd uppåt.'),
        'nedåt': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Nedåt får du om tummen pekar in i papperet. Punkten i ledarens mitt visar att strömmen går ut ur papperet.'),
        'höger': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Pilarna åt höger visar fältet. Kraften ska stå vinkelrätt mot dessa pilar.'),
        'vänster': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Åt vänster är rakt mot fältpilarna. Kraften måste vara vinkelrät mot dem.'),
        'in i pappret': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'En kraft in i papperet skulle ligga längs ledaren och peka mot strömmen.'),
        'ut ur pappret': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Punkten visar strömmen mot dig. Kraften ska bilda rät vinkel med strömmen och ligger därför i papperets plan.'),
    },
    '3.168': {
        'uppåt': (None,
            'Strömmen går bort från dig. Rikta höger tumme in i papperet och följ fältpilarna åt vänster med fingrarna. Handflatan pekar då uppåt.'),
        'nedåt': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Om strömmen kom ut ur papperet skulle kraften peka nedåt. Krysset visar att strömmen går in i papperet.'),
        'höger': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft åt höger skulle peka rakt mot magnetfältet. Fältlinjerna och kraften ska bilda en rät vinkel.'),
        'vänster': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Fältpilarna pekar åt vänster. Den magnetiska kraften måste här gå antingen uppåt eller nedåt.'),
        'in i pappret': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Krysset visar att strömmen går in i papperet. Riktningen hör alltså till tummen i högerhandsregeln.'),
        'ut ur pappret': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Ut ur papperet är rakt mot strömmen. Kraften måste ligga i det plan som är vinkelrätt mot ledaren.'),
    },
    '3.169': {
        'ut ur pappret': (None,
            'Strömmen går åt höger och fältet uppåt. Lägg höger hand så att tummen följer strömmen och fingrarna följer fältet. Handflatan vetter mot dig.'),
        'in i pappret': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'En kraft in i papperet skulle man få med ström åt vänster. Här går strömmen åt höger.'),
        'höger': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Strömmen går åt höger genom ledaren. Kraften verkar tvärs mot strömmen.'),
        'vänster': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Vänster är vinkelrätt mot fältet men längs ledaren. Kraften ska bilda en rät vinkel med båda.'),
        'uppåt': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Uppåt är fältets riktning. Håll fingrarna uppåt och använd handflatan för att hitta kraftens riktning.'),
        'nedåt': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Rakt nedåt skulle ge en kraft längs fältlinjerna. Kraften ska vara vinkelrät mot dem.'),
    },
    '3.170': {
        'ut ur pappret': (None,
            'Låt höger tumme peka åt vänster och fingrarna nedåt. Handflatan är vänd mot dig, så kraften går ut ur papperet.'),
        'in i pappret': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'En kraft bort från dig skulle stämma om fältet pekade uppåt. Här pekar fältpilarna nedåt.'),
        'höger': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Åt höger är motsatt strömpilen. Även den riktningen ligger längs ledaren.'),
        'vänster': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Pilen åt vänster hör till strömmen. Kraften kan varken gå med eller mot strömmen.'),
        'uppåt': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft uppåt skulle vara motriktad magnetfältet. Sök en riktning som bildar rät vinkel med fältpilarna.'),
        'nedåt': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Det är magnetfältet som är riktat nedåt. Kraften ska vara vinkelrät även mot det fältet.'),
    },
    '3.171': {
        'ut ur pappret': (None,
            'Höger tumme ska följa strömmen nedåt. När fingrarna samtidigt pekar åt höger är handflatan vänd ut ur papperet.'),
        'in i pappret': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'Pekar tummen uppåt blir kraften riktad in i papperet. Strömpilen mellan kontakterna pekar nedåt.'),
        'höger': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Pilarna åt höger visar fältets riktning. De anger hur du ska hålla fingrarna när tummen pekar nedåt.'),
        'vänster': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'En kraft åt vänster skulle bilda 180° med fältet i stället för 90°.'),
        'uppåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Uppåt går längs ledaren från den nedre kontakten till den övre. Kraften ska stå vinkelrätt mot ledaren.'),
        'nedåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Strömmen går nedåt mellan kontakterna. Kraften kan därför inte gå nedåt längs samma ledare.'),
    },
    '3.172': {
        'ut ur pappret': (None,
            'Rikta höger tumme uppåt längs staven och fingrarna åt vänster. Handflatan visar att kraften är riktad mot dig.'),
        'in i pappret': ('Kraften pekar åt motsatt håll. Kontrollera med högerhandsregeln.',
            'En kraft in i papperet skulle passa om fältet gick åt höger. Följ fältpilarna åt vänster med fingrarna.'),
        'höger': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Höger är motsatt fältets riktning. Leta efter en riktning vinkelrät mot både staven och fältet.'),
        'vänster': ('Kraften är vinkelrät mot magnetfältet, så den kan inte peka längs fältet.',
            'Magnetfältet är riktat åt vänster. Kraften får du genom att se åt vilket håll handflatan är vänd.'),
        'uppåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Uppåt längs staven går strömmen. Kraften ska vara vinkelrät mot staven.'),
        'nedåt': ('Kraften är vinkelrät mot strömmen, så den kan inte peka längs ledaren.',
            'Då skulle kraften peka längs staven. Den magnetiska kraften måste vara vinkelrät mot strömpilen.'),
    },
    '5.24a': {
        'A': ('Lägre magnitud betyder ljusare.',
            'Jämför de apparenta magnituderna +3,2 och +9,1. På magnitudskalan motsvarar det lägre talet den ljusare stjärnan.'),
        'B': ('+9,1 är ett större tal och betyder svagare.',
            'En stjärna med magnitud +9,1 är så ljussvag att den normalt inte syns för blotta ögat.'),
    },
    '5.24b': {
        'Närmare än 10 pc': ('A ser ljusare ut (m < M) än den skulle göra på 10 pc.',
            'A ser ljusare ut från jorden än den skulle göra på 10 pc. Den måste alltså ligga närmare oss än så.'),
        'Längre bort än 10 pc': ('Då skulle m vara större än M.',
            'På större avstånd än 10 pc skulle A se ljussvagare ut och ha en apparent magnitud över +5,0.'),
        'Precis 10 pc': ('Då skulle m och M vara lika.',
            'På just det avståndet skulle båda magnituderna för A vara +5,0.'),
    },
    '5.24c': {
        'Apparent magnitud är hur ljus stjärnan ser ut härifrån, absolut magnitud hur ljus den skulle se ut på 10 pc': (None,
            'Med absolut magnitud jämför vi stjärnor på samma tänkta avstånd. Då påverkar deras olika avstånd till jorden inte jämförelsen.'),
        'Apparent magnitud gäller blått ljus, absolut magnitud rött ljus': (None,
            'Man kan ange både apparent och absolut magnitud för samma färg på ljuset.'),
        'Absolut magnitud är alltid större än apparent magnitud': ('Det beror på avståndet.',
            'För en stjärna på 10 pc är magnituderna lika. Längre bort blir den apparenta magnituden större än den absoluta.'),
        'De är samma sak men mäts med olika teleskop': (None,
            'Ett större teleskop samlar in mer ljus, men ett byte av teleskop ändrar inte stjärnans magnitud.'),
    },
    '2.539': {
        'Minimum i P och maximum i Q': ('Topp + dal släcker ut, topp + topp förstärker.',
            'I P möts en topp och en dal, så vågorna försvagar varandra. I Q möts två toppar och vågorna förstärker varandra.'),
        'Maximum i P och minimum i Q': ('Det är tvärtom.',
            'Följ linjerna till P. Där är den ena streckad. I Q är båda heldragna.'),
        'Maximum i båda punkterna': ('I P möter en topp en dal.',
            'I Q stämmer det. Titta på den streckade linjen som går genom P. Den visar en vågdal.'),
        'Minimum i båda punkterna': ('I Q möts två toppar.',
            'Titta särskilt på Q. Där finns ingen streckad linje som visar en vågdal.'),
    },
    '3.464': {
        'uppåt': (None,
            'Håll höger tumme åt höger längs strömpilen. När fingrarna pekar in i papperet är handflatan vänd uppåt.'),
        'nedåt': ('Kontrollera högerhandsregeln igen.',
            'Nedåt skulle stämma om fältet gick ut ur papperet. Kryssen visar att det går in i papperet.'),
        'åt höger': ('Kontrollera högerhandsregeln igen.',
            'Pilen åt höger visar strömmen. Kraften ska vara vinkelrät mot ledaren.'),
        'åt vänster': ('Kontrollera högerhandsregeln igen.',
            'Åt vänster är längs ledaren, mot strömmen. Kraften verkar tvärs över ledaren.'),
        'in i pappret': ('Kontrollera högerhandsregeln igen.',
            'Kryssen visar magnetfältets riktning. Kraften måste vara vinkelrät mot fältet.'),
        'ut ur pappret': ('Kontrollera högerhandsregeln igen.',
            'En kraft ut ur papperet skulle vara riktad rakt mot fältet. Här måste kraften ligga i papperets plan.'),
    },
    '3.465': {
        'Noll': (None,
            'Fältet går längs ledaren. Det finns därför ingen del av magnetfältet som är vinkelrät mot strömmen.'),
        'Hälften av den största kraften': ('Vid parallell ström och fält blir kraften noll.',
            'Halva den största kraften får du till exempel vid 30° mellan ström och fält. Här är vinkeln 0°.'),
        'Det beror på strömmens storlek': ('Oavsett ström blir kraften noll när de är parallella.',
            'Även om strömmen ökar är vinkeln fortfarande 0°. Faktorn sin 0° är noll.'),
    },
    '3.467': {
        'åt vänster': (None,
            'Med höger tumme nedåt längs ledaren och fingrarna ut mot dig är handflatan vänd åt vänster.'),
        'uppåt': ('Kontrollera högerhandsregeln igen.',
            'Uppåt är längs ledaren, fast mot strömmen. Kraften måste verka tvärs över ledaren.'),
        'nedåt': ('Kontrollera högerhandsregeln igen.',
            'Nedåt visar hur strömmen går. Den magnetiska kraften bildar rät vinkel med strömmen.'),
        'åt höger': ('Kontrollera högerhandsregeln igen.',
            'En kraft åt höger skulle kräva att fältet gick in i papperet. Punkterna visar ett fält som kommer mot dig.'),
        'in i pappret': ('Kontrollera högerhandsregeln igen.',
            'En pil in i papperet skulle peka rakt mot fältet. Kraften ska bilda rät vinkel med det.'),
        'ut ur pappret': ('Kontrollera högerhandsregeln igen.',
            'Punkterna visar att magnetfältet är riktat mot dig. Kraften ligger därför i papperets plan.'),
    },
    '3.568': {
        'A uppåt, B snett nedåt åt höger': (None,
            'I A ger högerhandsregeln en kraft uppåt. I B går fältet ut ur papperet. Vrid strömpilen ett kvarts varv medurs för att få kraftens riktning där.'),
        'A nedåt, B snett uppåt åt vänster': ('Båda dessa riktningar fås om kraftens riktning vänds.',
            'Kryssen i A visar fält in i papperet och punkterna i B visar fält ut ur papperet. Byter man plats på dem vänder båda krafterna.'),
        'A nedåt, B snett nedåt åt vänster': ('I A går fältet in i papperet. Kontrollera vilken sida av ledaren kraften pekar mot.',
            'I B skulle en kraft snett nedåt åt vänster verka längs ledaren, rakt mot strömmen.'),
    },
    '3.569': {
        'A åt höger, B nedåt': (None,
            'Rikta höger tumme mot dig i A och bort från dig i B. När fingrarna följer fältpilarna visar handflatan åt höger i A och nedåt i B.'),
        'A åt vänster, B uppåt': ('Båda krafterna har här vänts åt motsatt håll.',
            'Det här blir riktningarna om man vänder på båda strömmarna. Punkten i A föreställer spetsen på en pil som kommer mot dig.'),
    },
    '3.570': {
        'Lodrätt uppåt': (None,
            'I vyn uppifrån ger ström åt höger och fält uppåt en kraft ut ur bilden. Det motsvarar lodrätt uppåt i verkligheten.'),
    },
    '3.572': {
        '59 mN åt väster': (None,
            'Bara fältets lodräta del bidrar. Den är ungefär 49 µT. Med strömmen mot norr och fältet nedåt blir kraften 59 mN åt väster.'),
        '59 mN åt öster': ('Storleken stämmer. Prova högerhandsregeln med ström mot norr och fält nedåt.',
            'Storleken stämmer. En kraft åt öster skulle man få om den lodräta delen av jordfältet pekade uppåt.'),
    },
    '3.573': {
        '0,10 mN uppåt': (None,
            'I ett homogent fält ger bågen samma totala kraft som en rak ledare från A till B. Avståndet är tre skalstreck, alltså 3,0 cm. Ström åt höger ger här kraft uppåt.'),
    },
    '3.574': {
        'Kraften på PQ går ut ur papperet och kraften på RS in i papperet. Nettokraften är noll.': (None,
            'I PQ och RS går samma ström åt motsatta håll över lika långa sträckor. Krafterna tar ut varandra och QR ligger längs fältet.'),
    },
    '3.579': {
        '6,0 mN uppåt': (None,
            'Den vänstra zonen ger 10,8 mN uppåt och den högra 4,8 mN nedåt. Skillnaden blir 6,0 mN uppåt.'),
        '6,0 mN nedåt': ('Kraften är störst i den vänstra zonen. Använd högerhandsregeln där.',
            'Kryssen i vänstra zonen visar fält in i papperet. Med ström åt höger pekar kraften i den zonen uppåt.'),
    },
    '3.580': {
        'Den ökar med 2,0 g': (None,
            'Magneten trycks nedåt med 19,6 mN. Det är lika mycket som tyngden av en massa på 2,0 g.'),
        'Den minskar med 2,0 g': ('Magneten påverkas av motkraften till kraften på ledaren.',
            'Det är ledaren som påverkas av en kraft uppåt. På vågen står magneten, som påverkas av motkraften.'),
    },
    '3.581': {
        '140°': (None,
            'Vid 40° och 140° lutar ledaren lika mycket åt var sitt håll från 90°. Den del av fältet som är vinkelrät mot ledaren blir lika stor.'),
        '50°': ('Den kompletterande vinkeln till 90° ger i allmänhet en annan sinus.',
            'Vid 50° är ledaren närmare att vara vinkelrät mot fältet än vid 40°. Då blir kraften större.'),
    },
    '4.544': {
        'Fyrdubbla accelerationsspänningen.': (None,
            'När radien halveras måste våglängden halveras och rörelsemängden fördubblas. Rörelseenergin beror på rörelsemängden i kvadrat. Därför behövs fyra gånger så hög spänning.'),
        'Fördubbla accelerationsspänningen.': (None,
            'Dubbel spänning ger dubbel rörelseenergi. Ringens radie blir då 18/√2 mm, ungefär 13 mm.'),
        'Halvera accelerationsspänningen.': (None,
            'Vid lägre spänning får elektronerna mindre rörelsemängd. Då ökar våglängden och ringen blir större.'),
        'Sänk accelerationsspänningen till en fjärdedel.': (None,
            'En fjärdedel så stor spänning ger halva rörelsemängden. Radien skulle då öka till 36 mm.'),
    },
    '4.546': {
        'Bara ljuset med frekvensen 500 THz.': (None,
            'Ljus med frekvensen 500 THz har våglängden 600 nm. Den ligger mitt i det intervall som filtret släpper igenom.'),
        'Båda delarna av ljuset.': (None,
            'Ljuset med frekvensen 600 THz har våglängden 500 nm. Det ligger under filtrets nedre gräns på 550 nm.'),
        'Ingen av de två delarna.': (None,
            'Pröva den lägre frekvensen i sambandet λ = c/f. Svaret i meter behöver räknas om till nanometer innan du jämför.'),
        'Bara ljuset med frekvensen 600 THz.': (None,
            'Filtret släpper igenom ljus med våglängden 600 nm. Vid frekvensen 600 THz är våglängden 500 nm.'),
    },
}

TIPS = {
    '2.116': ('<p>Vid superposition adderas vågornas elongationer punkt för punkt.</p>',
        '<p>Tänk dig att varje våg ger ett utslag på 1 cm uppåt. Hur stort blir det gemensamma utslaget?</p>'),
    '2.117': ('<p>För vågor som startar i fas fås konstruktiv interferens när vägskillnaden är ett helt antal våglängder.</p>',
        '<p>Hur många hela våglängder ryms i vägskillnaden? Blir det någon del av en våglängd över?</p>'),
    '2.118': ('<p>För vågor som startar i fas fås destruktiv interferens vid en udda multipel av en halv våglängd.</p>',
        '<p>Hur stor del av en våglängd är 0,25 m? Tänk på hur långt det är mellan en topp och nästa dal.</p>'),
    '2.151': ('<p>C ligger på symmetrilinjen, så avstånden till högtalarna är lika.</p>',
        '<p>Jämför först avstånden till C. Vad ändras när sladdarna till den ena högtalaren byter plats?</p>'),
    '2.164': ('<p>Beräkna avstånden från källorna till P. Beräkna vägskillnaden.</p>',
        '<p>Rita en rätvinklig triangel för varje väg till P. Hur långt är det från vardera källan till punkten mitt för P?</p>'),
    '2.166': ('<p>Beräkna vägskillnaden. För källor i fas ger heltalsmultiplar av \\(\\lambda\\) maximum och halvtalsmultiplar minimum; för gitter kan du använda \\(d\\sin\\theta=m\\lambda\\).</p>',
        '<p>Använd Pythagoras sats för att få de båda avstånden till P. Jämför skillnaden med våglängden för tonen på 223 Hz.</p>'),
    '3.161': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Följ strömpilen med höger tumme. Åt vilket håll ska de andra fingrarna peka när fältet går mot dig?</p>'),
    '3.162': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Håll höger tumme längs staven i strömmens riktning. Vad betyder punkterna i figuren?</p>'),
    '3.163': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Kraften ska vara vinkelrät mot både ledaren och fältet. Vilka två riktningar återstår?</p>'),
    '3.164': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Börja med höger tumme längs strömpilen. Vrid sedan handen så att fingrarna pekar mot dig.</p>'),
    '3.165': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Tänk på kryssen som bakänden av pilar. Går magnetfältet mot dig eller bort från dig?</p>'),
    '3.166': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Låt höger tumme följa strömmen uppåt. Hur måste du vrida handen för att fingrarna ska följa fältet?</p>'),
    '3.167': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Vad visar punkten mitt i ledaren? Här ska tummen följa strömmen och de övriga fingrarna följa fältpilarna.</p>'),
    '3.168': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Titta först på krysset i ledaren. Visar det en ström mot dig eller bort från dig?</p>'),
    '3.169': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Både strömmen och magnetfältet ligger i papperets plan. Vilka riktningar är vinkelräta mot båda?</p>'),
    '3.170': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Lägg höger tumme längs strömpilen och rikta fingrarna nedåt. Vart är handflatan vänd?</p>'),
    '3.171': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Skilj på pilen mellan kontakterna och de vågräta pilarna. Vilken pil ska höger tumme följa?</p>'),
    '3.172': ('<p>För en strömförande ledare gäller \\(F=BIL\\sin\\theta\\). Bestäm riktningen med högerhandsregeln och håll isär strömriktning, magnetfält och kraft.</p>',
        '<p>Håll höger tumme uppåt längs strömmen. Låt fingrarna följa fältpilarna. Är handflatan vänd mot dig eller bort från dig?</p>'),
    '5.24': ('<p>På magnitudskalan betyder ett lägre tal större observerad ljusstyrka. Absolut magnitud är den magnitud stjärnan skulle ha på avståndet 10 pc.</p>',
        '<p>Vilka två tal beskriver hur ljusa stjärnorna ser ut från jorden? Börja med att jämföra dem.</p>'),
    '5.24a': ('<p>På magnitudskalan betyder ett lägre tal större observerad ljusstyrka. Absolut magnitud är den magnitud stjärnan skulle ha på avståndet 10 pc.</p>',
        '<p>Vilka värden i uppgiften är apparenta magnituder? På magnitudskalan motsvarar ett lägre tal en ljusare stjärna.</p>'),
    '5.24b': ('<p>På magnitudskalan betyder ett lägre tal större observerad ljusstyrka. Absolut magnitud är den magnitud stjärnan skulle ha på avståndet 10 pc.</p>',
        '<p>Jämför hur ljus A ser ut från jorden med hur ljus den skulle se ut på 10 pc. Vad händer med ljusstyrkan när avståndet ökar?</p>'),
    '5.24c': ('<p>På magnitudskalan betyder ett lägre tal större observerad ljusstyrka. Absolut magnitud är den magnitud stjärnan skulle ha på avståndet 10 pc.</p>',
        '<p>Tänk dig att två lika ljusstarka stjärnor ligger olika långt bort. Vilken magnitud skulle vara densamma för båda?</p>'),
    '3.464': ('<p>Högerhandsregeln: tummen längs strömmen, fingrarna längs fältet.</p>',
        '<p>Vad betyder kryssen? Rikta höger tumme längs strömmen och de andra fingrarna längs magnetfältet.</p>'),
    '3.467': ('<p>Högerhandsregeln: tummen längs strömmen, fingrarna längs fältet.</p>',
        '<p>Tänk dig att du ser spetsen på en pil i varje punkt. Åt vilket håll ska fingrarna peka om tummen följer strömmen?</p>'),
}


def render(q, indrag, kompakt):
    def dump(data, extra=0):
        return json.dumps(data, ensure_ascii=False, indent=2).replace('\n', '\n' + ' '*(indrag+extra))
    text = dump(q)
    if kompakt:
        text = text.replace(dump(q['alternativ'], 2), json.dumps(q['alternativ'], ensure_ascii=False))
    return text


def main():
    if not __debug__:
        raise RuntimeError('Kör utan -O så att alla kontroller är aktiva.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skriv', action='store_true')
    skriv = parser.parse_args().skriv
    fil = Path(__file__).resolve().parents[1] / 'uppgifter2.js'
    src = fil.read_bytes().decode('utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']')+1])
    berörda = {kid.rstrip('abc') for kid in SVAR}
    antal = 0
    sedda = set()
    for q in bank:
        uid = q['id']
        if uid not in berörda:
            continue
        indrag = 2 if ('\n  {\n    "id": "' + uid + '",') in src else 0
        kompakt = uid in {f'3.{i}' for i in range(161,173)}
        före = render(q, indrag, kompakt)
        assert src.count(före) == 1, uid
        for d in [q, *q.get('spelDelar', [])]:
            kid = uid if d is q else uid + d['etikett']
            # Fysik tillåter alltid räknare. Ingen av de här frågorna kräver grafverktyg.
            d.setdefault('miniräknare', True)
            d.setdefault('geogebra', False)
            assert d['miniräknare'] is True and d['geogebra'] is False, kid
            if kid in TIPS:
                gammalt, nytt = TIPS[kid]
                assert d['ledtrad'] in (gammalt, nytt), kid
                d['ledtrad'] = nytt
            if kid == '5.24b':
                d['s'] = d['s'].replace(r'm_A\\lt M_A', r'm_A\lt M_A')
                assert r'm_A\lt M_A' in d['s']
            if kid not in SVAR:
                assert kid == '5.24'
                continue
            sedda.add(kid)
            rader = SVAR[kid]
            alt = {a['txt']:a for a in d['alternativ']}
            assert len(alt) == len(d['alternativ']) and set(rader) <= set(alt), kid
            assert [a['txt'] for a in alt.values() if a['ratt']] == [next(iter(rader))], kid
            for txt, (gammal, ny) in rader.items():
                a = alt[txt]
                assert a.get('kommentar') in (gammal, ny), (kid, txt)
                if a.get('kommentar') != ny:
                    a['kommentar'] = ny
                    antal += 1
        src = src.replace(före, render(q, indrag, kompakt), 1)
    assert sedda == SVAR.keys()
    assert json.loads(src[src.index('['):src.rindex(']')+1]) == bank
    if skriv:
        with fil.open('w', encoding='utf-8', newline='') as f:
            f.write(src)
    print(f'{len(sedda)} kort, {antal} ändrade kommentarer.')


if __name__ == '__main__':
    main()
