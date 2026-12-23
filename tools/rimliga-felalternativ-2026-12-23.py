# -*- coding: utf-8 -*-
"""Omgång 99: rimliga felalternativ i Fy1, Fy2 och Ma1.

Alternativ som "Radien är alltid noll" eller "Polspänningen beror bara på batteriets massa" väljer ingen.
Frågan går då att lösa genom uteslutning. De är bytta mot vanliga missuppfattningar med en förklaring till varje.
I Fy2 6.347 var ett felalternativ dessutom sant: ett föremål som värms får lite större massa.

Facit till de kort där det rätta alternativet fick ny lydelse följer med. Ma1 0.744 säger "en tiondel av" i stället för
"tio gånger mindre", och tre delar i Ma1 som var lika med andra kort har egna tal.

Kör:  python -X utf8 tools/rimliga-felalternativ-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
from nyatal import Nyatal  # noqa: E402

# id -> {gammal text: (ny text, ny kommentar)}; kommentaren None = behåll den gamla.
BYT = {
    'fy2': {
        '5.302': {'Den blir alltid noll direkt': ('Den minskar först och ökar sedan igen', 'Tätheten ökar bara om universum börjar dra ihop sig. Så länge det expanderar minskar den.')},
        '5.303': {'Solvind': ('Supernova', 'En supernova är en enda stjärna som exploderar.')},
        '5.304': {
            'Att alla stjärnor blir blå': ('Att den mörka energin dominerar allt mer', 'Då går expansionen allt fortare, alltså tvärtom.'),
            'Att ljushastigheten minskar': ('Att materien i universum blir glesare', 'Då blir gravitationen svagare och får svårare att bromsa expansionen.'),
            'Att Hubbles konstant blir exakt 70 för alltid': ('Att universum fortsätter att expandera med konstant fart', 'Då fortsätter avstånden att växa, och ingen kollaps sker.'),
        },
        '5.305': {
            'Den bestämmer ljusets färg': ('Den bromsar expansionen med sin gravitation', 'Det är materien som bromsar. Den mörka energin gör att expansionen går fortare.'),
            'Den finns endast inne i stjärnor': ('Den gör att stjärnorna lyser längre', 'Stjärnorna får sin energi från fusion, inte från mörk energi.'),
        },
        '5.306': {
            'Det minskar alltid': ('Det minskar', None),
            'Det blir exakt noll': ('Det ökar först och blir sedan konstant', 'Avståndet fortsätter att öka så länge universum expanderar.'),
        },
        '5.307': {
            'Att alla atomer omedelbart sönderfaller': ('Att universum kollapsar till en het punkt', 'Det liknar Big Crunch. Vid värmedöden är universum i stället mycket stort och kallt.'),
            'Att gravitation upphör': ('Att all energi försvinner', 'Energin finns kvar, men den är så jämnt fördelad att den inte går att utnyttja.'),
        },
        '5.309': {'Pulsar direkt': ('Pulsar', None)},
        '5.310': {
            'Den övergår direkt till en vit dvärg utan kraftig explosion': ('Den svalnar långsamt som en vit dvärg', 'Så slutar lätta stjärnor som solen. Mycket massiva stjärnor exploderar.'),
            'Den blir alltid en planet': ('Den krymper till en brun dvärg', 'En brun dvärg har aldrig haft tillräckligt stor massa för att fusionera vanligt väte.'),
            'Den slutar fusionera efter en dag': ('Den kastar av sig de yttre lagren som en planetarisk nebulosa', 'Det gör stjärnor med ungefär solens massa.'),
            'Supernova': ('Den exploderar som en supernova', None),
        },
        '5.311': {'Den visas inte': ('Uppåt', 'Uppåt ökar luminositeten.')},
        '5.312': {
            'Radien är alltid noll': ('Den måste vara ungefär lika stor som solens', 'Med solens radie skulle den svala ytan ge mindre ljus än solen.'),
            'Luminositet säger inget alls': ('Radien går inte att uttala sig om', 'Luminositeten beror på både temperatur och radie. Därför säger de två värdena något om radien.'),
        },
        '5.313': {
            'Den saknar all massa': ('Den har mycket liten massa', None),
            'Den ligger alltid bakom stoft': ('Den ligger mycket långt bort', 'Avståndet påverkar hur ljusstark stjärnan ser ut från jorden, inte luminositeten.'),
            'Den avger bara radiovågor': ('Den sänder nästan bara ut ultraviolett ljus', 'Luminositeten räknar med all strålning, även den ultravioletta.'),
        },
        '5.315': {
            'De har ingen fusion': ('Fusionen går långsammare i dem', 'Kärnan är hetare än solens, så fusionen går mycket snabbare.'),
            'De innehåller inget väte': ('De innehåller mindre väte än solen', 'De har mer väte än solen, men det tar slut fortare.'),
            'De är kallare än alla andra stjärnor': ('De är kallare än solen', None),
        },
        '5.325': {'Universums skala börjar oscillera regelbundet.': ('Universum växlar mellan att växa och krympa.', None)},
        '6.347': {
            'Massa och energi är ekvivalenta: massa motsvarar energin \\(mc^2\\)': ('Det har energin \\(mc^2\\) även när det ligger stilla', 'Energin kallas viloenergi. Eftersom \\(c^2\\) är ett så stort tal motsvarar även en liten massa mycket energi.'),
            'Energi kan bara finnas hos föremål som rör sig med farten c': ('Det får energin \\(mc^2\\) först när det rör sig med farten \\(c\\)', 'Viloenergin finns redan när föremålet ligger stilla. Ett föremål med massa kan inte nå farten \\(c\\).'),
            'Massan ökar alltid när ett föremål värms': ('Det har ingen energi eftersom det ligger stilla', 'Rörelseenergin är noll, men viloenergin finns kvar.'),
            'Formeln gäller bara för ljus': ('Inget, eftersom sambandet bara gäller ljus', 'Sambandet gäller föremål med massa. Ljus har ingen massa.'),
        },
    },
    'fy1': {
        '8.211': {
            'Polspänningen är alltid noll.': ('Polspänningen är noll eftersom ingen ström går.', 'Spänningen finns mellan polerna även utan ström. Det är den som driver strömmen när en krets kopplas in.'),
            'Polspänningen är dubbelt så stor som ems.': ('Polspänningen är högre än ems.', 'Ems är den högsta polspänning som batteriet kan ge.'),
            'Polspänningen beror bara på batteriets massa.': ('Polspänningen är mycket lägre än ems på grund av den inre resistansen.', 'Spänningsfallet i batteriet är \\(Ir\\), och här är strömmen noll.'),
        },
        '8.212': {
            'Polspänningen är alltid högre än ems.': ('Polspänningen är högre än ems.', None),
            'Polspänningen är alltid exakt noll.': ('Polspänningen ökar när strömmen ökar.', 'Större ström ger större spänningsfall i batteriet, så polspänningen sjunker.'),
        },
        '8.295': {
            'Alltid noll.': ('Inget, föremålet är fortfarande neutralt.', 'Ett neutralt föremål har lika många elektroner som protoner. Här finns fler elektroner.'),
            'Tecknet beror på föremålets massa.': ('Det beror på hur många elektroner det får.', 'Antalet avgör hur stor laddningen blir, inte vilket tecken den får.'),
        },
        '8.324': {
            'Alltid vinkelrätt mot fältet.': ('Vinkelrätt mot fältet.', None),
            'Riktningen beror bara på laddningens massa.': ('Det beror på hur stor laddningen är.', 'Laddningens storlek avgör hur stor kraften blir, inte åt vilket håll den verkar.'),
        },
        '8.325': {
            'Alltid uppåt.': ('Vinkelrätt mot fältet.', 'Den elektriska kraften är alltid parallell med fältet.'),
            'Kraften är alltid noll.': ('Det beror på hur stor laddningen är.', 'Laddningens storlek avgör hur stor kraften blir. Tecknet avgör åt vilket håll den verkar.'),
        },
        '8.263': {'Den är alltid oförändrad.': ('Den är oförändrad.', None)},
        '8.264': {'Den är alltid noll.': ('Den är oförändrad.', 'Energin ändras när en laddning flyttas mellan punkter med olika potential.')},
        '8.506': {'Det beror bara på kulans massa.': ('Det beror på hur stor kulan är.', 'Kulans storlek påverkar hur mycket laddning den får, inte vilket tecken laddningen har.')},
        '8.47': {
            'Elektronen har ingen massa.': ('Elektronen rör sig så fort att tyngdkraften inte hinner verka.', 'Tyngdkraften verkar hela tiden, oavsett farten. Den är bara mycket mindre än den elektriska kraften.'),
            'Tyngdkraften blir alltid noll mellan metallplattor.': ('Tyngdkraften och den elektriska kraften tar ut varandra.', 'Krafterna måste vara lika stora för att ta ut varandra. Här är den elektriska kraften ungefär 9·10¹³ gånger så stor.'),
        },
        '8.95': {'Spänningen över resistorn är alltid noll.': ('Spänningen över resistorn är större eftersom resistorn har störst resistans.', 'Resistorn får den största delen av ems, men polspänningen är spänningen mellan samma två punkter.')},
        '9.33': {
            'Kärnan delar sig alltid utan energiöverföring.': ('Kärnan innehåller mycket energi som lätt kan frigöras.', 'Det är tvärtom. En hårt bunden kärna har redan avgett energi, och det krävs energi för att ta isär den.'),
            'Kärnan måste innehålla fler elektroner.': ('Kärnan har fler nukleoner än andra kärnor.', 'Värdet gäller varje nukleon för sig. Uran har många nukleoner men lägre bindningsenergi per nukleon än järn.'),
            'Den skapas ur ingenting.': ('Den lagras som extra massa i produkten.', 'Produkten har mindre massa än de två kärnorna tillsammans. Skillnaden motsvarar den energi som avges.'),
            'Den avgörs bara av antalet elektroner.': ('Den är noll, eftersom antalet nukleoner är detsamma.', 'Antalet nukleoner ändras inte, men de är hårdare bundna efter klyvningen. Då avges energi.'),
            'Den måste alltid tillföras.': ('Den måste tillföras.', None),
        },
        '8.2': {
            'Resistorn ändrar alltid batteriets ems till noll.': ('Batteriets ems minskar när strömmen ökar.', 'Emsen är densamma hela tiden. Det är polspänningen som sjunker, eftersom en del av spänningen faller över den inre resistansen.'),
            'Ohms lag gäller aldrig för resistorer.': ('Ohms lag gäller inte för så stora strömmar.', None),
        },
        '8.296': {'Det går aldrig att avgöra.': ('Det beror på hur många elektroner det förlorar.', 'Antalet avgör hur stor laddningen blir, inte vilket tecken den får.')},
        '8.218': {
            'Att batteriet alltid har noll spänning utan belastning.': ('Att batteriet saknar spänning när det inte används.', 'Utan belastning är polspänningen lika med ems. Den inre resistansen märks först när det går ström.'),
            'Att strömmen genom batteriet alltid är konstant.': ('Att strömmen genom batteriet är lika stor i alla kretsar.', None),
        },
        '8.46': {'Hög spänning är alltid ofarlig om den anges i kV.': ('Ju högre spänningen är, desto mindre blir strömmen.', 'Med samma resistans blir strömmen större när spänningen ökar. Elstängslet är ganska ofarligt för att pulsen är kort och överför lite energi.')},
        '8.221': {
            'Den är alltid exakt lika med ems.': ('Den är oförändrad, eftersom ems är oförändrad.', 'Ems är oförändrad, men en större del av den faller över den inre resistansen.'),
            'Den byter alltid tecken.': ('Den blir lika med ems.', 'Det gäller bara när det inte går någon ström.'),
        },
        '8.265': {
            'Batteriet skickar alltid 12 C laddning per sekund.': ('Batteriet skickar 12 C laddning per sekund.', None),
            'Batteriet utvecklar alltid 12 W.': ('Batteriet utvecklar effekten 12 W.', None),
        },
        '8.54': {
            'Summan ut är alltid hälften av summan in.': ('Summan ut är mindre än summan in, eftersom ström förbrukas.', 'Ström förbrukas inte. Laddning bevaras, så allt som kommer in måste gå ut genom någon av grenarna.'),
            'De blir alltid dubbelt så stora.': ('De blir större, eftersom strömmen fördelas på färre grenar.', None),
        },
        '8.67': {'Ja, båda kulorna blir alltid oladdade.': ('Ja, kulorna laddades ur när de nuddade varandra.', None)},
        '8.76': {'Spänningen blir alltid högre när huden är våt.': ('Spänningen blir högre när huden är våt.', None)},
        '8.96': {'Den gör att ström aldrig kan värma en ledning.': ('Den hindrar strömmen från att värma ledningen.', None)},
        '8.126': {'Alla lampor slocknar alltid i båda kopplingarna.': ('Alla lampor slocknar i båda kopplingarna.', None)},
        '8.162': {'Startmotorn får alltid större ström.': ('Startmotorn får större ström.', None)},
        '8.164': {'Polspänningen ökar alltid med antalet lampor.': ('Polspänningen ökar när fler lampor kopplas in.', None)},
        '8.93': {'All laddning försvinner utan energiöverföring.': ('Laddningen förbrukas och blir värme.', None)},
        '8.847': {'Väggen är alltid positivt laddad': ('Väggen är positivt laddad från början', None)},
        '9.12': {
            'Fotoner har alltid samma energi.': ('Alla fotoner från röntgenröret har samma energi.', None),
            'Elektronen kan skapa obegränsat med energi.': ('Det finns en största energi som en foton kan ha.', 'Det finns ingen sådan gräns för fotoner. Här är det elektronens rörelseenergi som sätter gränsen.'),
        },
        '9.163': {
            'De får alltid exakt samma ekvivalenta dos.': ('De får samma ekvivalenta dos.', None),
            'Det beror bara på vävnadens massa.': ('Det beror på vävnadernas massa.', None),
        },
        '9.24': {'De stoppar alltid alla följande klyvningar.': ('De bromsar klyvningen av andra kärnor.', 'Neutronerna startar nya klyvningar. Varje klyvning ger fler neutroner än den förbrukar.')},
        '9.26': {'Elektroner har ingen massa.': ('Elektronens massa är så liten att den kan försummas.', 'Elektronens massa 0,00055 u motsvarar 0,51 MeV och går inte att försumma här. Den ingår redan i järnatomens massa.')},
        '9.49': {'Produkterna får alltid lika stor fart.': ('Produkterna får lika stor fart.', None)},
        '9.73': {
            'Ja, alfa måste alltid komma först.': ('Ja, alfa måste komma först.', None),
            'Ja, beta-minus måste alltid komma först.': ('Ja, beta-minus måste komma först.', None),
        },
        '9.111': {'De får alltid samma fart.': ('De får samma fart.', None)},
        '9.245': {'Den har alltid lika många protoner som neutroner.': ('Den har lika många protoner som neutroner.', None)},
        '9.260': {
            'Den är alltid synlig för ögat.': ('Den gör de ämnen den träffar radioaktiva.', 'Föremål som bestrålas blir normalt inte radioaktiva.'),
            'Den består alltid av elektroner.': ('Den består bara av laddade partiklar.', 'Gamma- och röntgenstrålning är joniserande men består av oladdade fotoner.'),
        },
        '4.457': {'Motkraften är alltid lite mindre.': ('Motkraften är lite mindre.', None)},
        '4.828': {'Motkraften är alltid lite mindre': ('Motkraften är lite mindre', None)},
        '4.462': {'Tredje lagen gäller inte för djur.': ('Tredje lagen gäller bara när vagnen står stilla.', 'Lagen gäller hela tiden, även när föremålen accelererar.')},
        '6.549': {'Trycket är noll i båda lägena.': ('Det går inte att avgöra utan att känna till areorna.', 'Figuren visar vilken sida som har störst area, och det räcker för att jämföra trycken.')},
        '7.267': {'Vinden är alltid kallare än vattnet': ('Vinden är kallare än vattnet', None)},
    },
    'ma1': {
        '5.61': {
            'Båda ger alltid exakt lika starkt underlag': ('Båda är lika bra, eftersom skillnaden är lika stor', None),
            'Det mindre stickprovet ger alltid mindre slumpvariation': ('Det går inte att säga, eftersom slumpen påverkar båda', 'Slumpen påverkar båda, men den påverkar medelvärdet mindre när deltagarna är många.'),
        },
        '5.107': {
            'Problemet är bara att simhallen har för få omklädningsrum, inte vilka personer som väljs.': ('Simhallen har för få besökare för att det ska gå att göra en undersökning där.', 'Antalet besökare är inte problemet. Problemet är vilka som tillfrågas.'),
            'Simhallsbesökare är alltid exakt lika aktiva som övriga invånare, så urvalet blir slumpmässigt.': ('Simhallsbesökare kan vara mindre aktiva än andra invånare, så motion riskerar att underskattas.', 'Den som besöker simhallen motionerar troligen mer än andra. Då överskattas motionen.'),
        },
        '5.112': {'Räknaren visar alltid ett konstant fel': ('De som bara tittar in en kort stund räknas inte', 'Alla som går in räknas. Problemet är att samma person räknas flera gånger.')},
        '5.184': {
            'Löparskorna tvingar alla ägare att springa lika mycket.': ('Personer som köper löparskor blir inspirerade att springa mer.', 'Då är det skorna som leder till löpningen. Omvänd kausalitet betyder att löpningen leder till köpet.'),
            'Skornas färg bestämmer både köpbeslut och löpmängd.': ('Personer som är intresserade av hälsa både köper löparskor och springer mer.', None),
            'Sambandet måste bero på slumpen eftersom två variabler aldrig kan påverka varandra.': ('Det är en slump att personerna i undersökningen både äger löparskor och springer mycket.', 'Då finns inget orsakssamband åt något håll.'),
        },
        '5.187': {'Högre provresultat orsakar alltid längre sömn.': ('Högre provresultat gör att eleverna sover längre.', None)},
        '5.192': {'Korrelation bevisar alltid orsak': ('En stark korrelation bevisar orsak', None)},
        '5.200': {'Den försvinner alltid.': ('Den försvinner.', None)},
        '5.204': {'Den avvikande punkten ska alltid tas bort utan vidare kontroll.': ('Den avvikande punkten ska tas bort, eftersom den måste vara ett mätfel.', None)},
        '5.224': {'Det ger alltid exakt resultat': ('Det ger samma resultat som om alla hade svarat', None)},
        '5.281': {'Fler svar ökar alltid den systematiska snedvridningen lika mycket som stickprovet ökar.': ('Den systematiska snedvridningen blir 20 gånger så stor när antalet svar blir det.', None)},
        '5.432': {'Att den ena alltid inträffar före den andra': ('Att den ena inträffar före den andra', None)},
        '5.448': {'Aldrig': ('När alla kulor i påsen har olika färg', 'Färgerna spelar ingen roll. Det avgörande är om påsen har samma innehåll vid andra dragningen.')},
        '5.499': {'Den ena variabeln är alltid noll': ('Den ena variabeln minskar när den andra ökar', 'Då är \\(r\\) negativt.')},
        '5.508': {'Frukost ger alltid högre betyg': ('Frukost ger högre betyg', 'Det är en möjlig förklaring, men en korrelation bevisar inte orsaken.')},
        '5.512': {'Kausalitet kan aldrig undersökas': ('Om \\(r=0\\) är det bevisat att variablerna inte påverkar varandra', '\\(r=0\\) visar bara att det inte finns något linjärt samband.')},
        '5.513': {'Sambandet är omöjligt': ('Sambandet beror på slumpen', 'Ett samband som syns i många länder beror knappast på slumpen. Det har en bakomliggande förklaring.')},
        '5.524': {
            'Stickprovet är alltid för stort': ('För många läsare röstar', None),
            'Omröstningar på webben är alltid exakta': ('Rösterna räknas av en dator', 'En dator räknar rösterna rätt. Problemet är vilka som har röstat.'),
        },
        '5.525': {
            'Totalundersökningar är förbjudna': ('Alla röstberättigade har inte bestämt sig', 'Det gäller även personerna i stickprovet.'),
            'Stickprov ger alltid exakt samma resultat som en totalundersökning': ('Ett stickprov ger säkrare resultat än att fråga alla', 'Att fråga alla ger ett säkrare resultat, men det kostar mycket mer.'),
        },
        '5.536': {'Bortfall påverkar aldrig resultatet': ('De som svarar är mindre ärliga', 'Bortfallet säger inget om hur ärliga svaren är. Problemet är att vissa grupper kan saknas.')},
        '5.542': {
            'Eftersom felkällor alltid gör resultatet oanvändbart': ('Eftersom felkällor gör resultatet oanvändbart', None),
            'För att göra rapporten längre': ('För att visa att undersökningen saknar fel', 'De flesta undersökningar har felkällor. Att redovisa dem hjälper läsaren att bedöma resultatet.'),
        },
        '5.547': {'Det går aldrig att jämföra undersökningar': ('Stödet är lika stort, eftersom felmarginalerna är lika stora', 'Felmarginalen visar hur säkert värdet är. Intervallen 40–44 % och 47–51 % överlappar inte.')},
        '5.548': {'Signifikanta skillnader är alltid stora': ('Undersökningen har för många deltagare', 'Många deltagare gör resultatet säkrare. Men då kan även mycket små skillnader bli signifikanta.')},
        '5.567': {'Ett större urval gör alltid resultatet sämre.': ('Resultatet blir osäkrare, eftersom fler svar ger mer slump.', 'Fler svar ger mindre slumpmässig osäkerhet, inte mer.')},
        '6.23': {'Diagrammet är missvisande eftersom \\(y\\)-axlar alltid måste sluta vid 100.': ('Skillnaden ser mindre ut än den är, eftersom \\(y\\)-axeln inte börjar vid 0.', 'Det är tvärtom. När axeln börjar vid 94 blir den ena stapeln tre gånger så hög som den andra.')},
        '6.27': {'Linjära modeller får aldrig användas för höjd.': ('Höjd går inte att beskriva med en linjär modell.', None)},
        '6.42': {
            'För att mätning gör positionssystem onödiga.': ('För att det inte fanns några tal innan man började mäta.', 'Människor räknade föremål långt innan de hade gemensamma mått.'),
            'För att naturen alltid använder samma lokala måttenheter.': ('För att varje plats skulle kunna ha sina egna mått.', 'Då blir måtten svåra att jämföra. Standardiserade mått är lika överallt.'),
        },
        '6.54': {
            'Modellen går inte att beräkna när \\(t\\) är heltal.': ('Modellen säger att tanken fylls på igen när den blivit tom.', 'I modellen minskar volymen med 15 liter varje minut. Den ökar aldrig.'),
            'Modellen är exponentiell och måste därför alltid vara positiv.': ('Modellen ger samma volym som vid start.', '\\(V(0)=180\\), men \\(V(20)=-120\\).'),
        },
        '6.56': {
            'Negativa tal får aldrig användas i linjära funktioner.': ('Linjära funktioner är inte definierade för negativa tal.', None),
            'Taxikostnader måste alltid modelleras exponentiellt.': ('Priset per kilometer måste vara positivt.', 'Priset är 18 kr per kilometer oavsett \\(x\\). Det är körsträckan som inte kan vara negativ.'),
        },
        '6.59': {
            'Modellen är ogiltig eftersom temperatur aldrig får vara positiv.': ('Modellen ger negativa temperaturer efter några timmar.', 'Temperaturen ökar i modellen, så den blir inte negativ.'),
            'Tre mätningar gör att modellen automatiskt blir exponentiell.': ('Modellen gäller bara när temperaturen är över 8 °C.', '8 °C är temperaturen vid starten. Det är tiden som begränsar modellen.'),
        },
        '6.61': {
            'Modellen kan inte användas alls, eftersom bilar aldrig minskar i värde.': ('Modellen säger att värdet minskar mer och mer för varje år.', 'I modellen minskar värdet lika mycket varje år.'),
            'Modellen är fel eftersom en värdeminskning alltid måste anges i procent.': ('Modellen är fel, eftersom en värdeminskning måste anges i procent.', None),
        },
        '7.91': {
            'Den ersätter behovet av enheter eftersom kolumner alltid betyder samma sak.': ('Den gör att man inte behöver tänka på enheterna.', None),
            'Den gör uppskattningar onödiga eftersom rimlighetskontroll aldrig behövs.': ('Den gör att man inte behöver bedöma om svaren är rimliga.', None),
        },
        '7.501': {
            'Eftersom beräkningar alltid är fel': ('För att kunna använda svagare material', 'Säkerhetsfaktorn gör att materialet måste tåla mer, inte mindre.'),
            'För att göra byggnader dyrare': ('För att beräkningarna ska bli enklare', 'Beräkningen får ett steg till. Syftet är att byggnaden ska hålla även om lasten blir större än väntat.'),
        },
        '7.522': {'Arean ska alltid vara större än 1 000 m²': ('Formeln är rätt, eftersom ett kalkylblad inte räknar fel', 'Kalkylbladet räknar rätt med de tal det får, men talen eller formeln kan vara fel.')},
        '8.17': {
            'Mer sömn gör alltid att elever börjar cykla.': ('Mer sömn gör att elever börjar cykla.', 'Enkäten visar inte orsakens riktning.'),
            'Resvanor och sömn kan aldrig hänga ihop.': ('Det finns inget samband mellan resvanor och sömn.', None),
        },
    },
}

# id -> [(gammal text i facit, ny text)]
FACIT = {
    'fy2': {
        '6.347': [
            ('Sambandet lovar ingen valfri fullständig omvandling</p><p>Formeln anger ekvivalensen mellan massa och energi. Den säger inte att alla material enkelt kan omvandlas helt till användbar energi.',
             'All viloenergi går inte att utnyttja</p><p>Sambandet anger hur mycket energi som massan motsvarar. I en kärnreaktor frigörs mindre än en tusendel av bränslets viloenergi.'),
            ('</strong> Massa motsvarar energi. Viloenergin är massan multiplicerad med ljusfarten i kvadrat.', '</strong> Föremålet har energin \\(mc^2\\) även när det ligger stilla.'),
        ],
        '5.310': [('</strong> Supernova</p>', '</strong> Den exploderar som en supernova.</p>')],
    },
}
MA1_0744 = {
    'Eftersom 0,52 är mindre än 1 är produkten mindre än 810, men ungefär hälften av 810.': 'Eftersom 0,52 är mindre än 1 är produkten mindre än 810. Den är ungefär hälften av 810.',
    'Svaret är ungefär tio gånger mindre än överslaget.': 'Omars svar är bara ungefär en tiondel av överslaget.',
}


def ga(v, par, traffar):
    if isinstance(v, list):
        for x in v:
            ga(x, par, traffar)
    elif isinstance(v, dict):
        if 'txt' in v and v['txt'] in par:
            gammal = v['txt']
            ny, kommentar = par[gammal]
            v['txt'] = ny
            if kommentar:
                v['kommentar'] = kommentar
            traffar.add(gammal)
        for k, x in v.items():
            if isinstance(x, str) and k == 'rättSvar' and x in par:
                v[k] = par[x][0]
            elif not isinstance(x, str):
                ga(x, par, traffar)


if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            traffar = set()
            ga(q, par, traffar)
            if not traffar:
                continue  # redan inkört
            assert traffar == set(par), (uid, set(par) - traffar)
            for a, b in FACIT.get(kurs, {}).get(uid, []):
                assert q['s'].count(a) == 1, (uid, a)
                q['s'] = q['s'].replace(a, b)
            k.byt(q)
        k.spara('--skriv' in sys.argv)

    n = Nyatal('ma1')
    q = n.kopia('0.744')
    for a in q['alternativ']:
        a['kommentar'] = MA1_0744.get(a['kommentar'], a['kommentar'])
    if q != n.Q['0.744']:
        n.byt(q)
    n.del_('0.1270', 'a', (r'\frac{1}{3}+\frac{1}{4}', r'\frac{1}{4}+\frac{1}{5}'), [
        ('nämnaren för 3 och 4 är 12', 'nämnaren för 4 och 5 är 20'), ('tolftedelar', 'tjugondelar'),
        (r'\frac{1}{3}=\frac{1\cdot4}{3\cdot4}=\frac{4}{12}', r'\frac{1}{4}=\frac{1\cdot5}{4\cdot5}=\frac{5}{20}'),
        (r'\frac{1}{4}=\frac{1\cdot3}{4\cdot3}=\frac{3}{12}', r'\frac{1}{5}=\frac{1\cdot4}{5\cdot4}=\frac{4}{20}'),
        (r'\frac{4+3}{12}=\frac{7}{12}', r'\frac{5+4}{20}=\frac{9}{20}'), (r'</strong> \(\frac{7}{12}\)', r'</strong> \(\frac{9}{20}\)'),
        ('både 3 och 4 går', 'både 4 och 5 går')], ratt='9/20')
    n.del_('0.1275', 'a', (r'1-\frac{2}{5}', r'1-\frac{2}{7}'), [
        ('femtedelar', 'sjundedelar'), (r'1=\frac{1\cdot5}{1\cdot5}=\frac{5}{5}', r'1=\frac{1\cdot7}{1\cdot7}=\frac{7}{7}'),
        (r'\frac{5-2}{5}=\frac{3}{5}', r'\frac{7-2}{7}=\frac{5}{7}'), (r'</strong> \(\frac{3}{5}\)', r'</strong> \(\frac{5}{7}\)')], ratt='5/7')
    n.del_('1.1883', 'b', (r'P=2(a+b)', r'K=3(a+b)'), [
        ('Dela båda leden med 2', 'Dela båda leden med 3'), (r'\frac{P}{2}', r'\frac{K}{3}'), (r'\dfrac{P}{2}', r'\dfrac{K}{3}'),
        (r'om dubbla det är \(P\)', r'om tre gånger det är \(K\)')], ratt='K/3-a')
    n.spara('--skriv' in sys.argv)
