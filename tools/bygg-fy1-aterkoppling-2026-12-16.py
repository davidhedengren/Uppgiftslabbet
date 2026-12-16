# -*- coding: utf-8 -*-
"""Kvalitetslyftet fas 4 (2026-12-16): pedagogisk återkoppling i Fy1, första omgången.

Ersätter de generiska flervalskommentarerna ”Pröva sambandet för de givna villkoren.” och
”Se förklaringen i facit.” i 33 spelbara delkort (kopplingar 16, kretsar 4, nuklider 13) med
kommentarer som är skrivna för hand för just det svaret. Varje kommentar på ett fel svar säger
vilket tankefel som ger svaret och vad eleven ska tänka på i stället, utan att avslöja svaret på
andra delar. Kommentaren på det rätta svaret förklarar kort varför det stämmer.

Bara fältet `kommentar` ändras. Text, alternativ, rättning och id:n är oförändrade, och skriptet
kontrollerar det. Logg: agent/KVALITETSLYFT_FAS4_FY1_2026-12-16.md.

    python tools/bygg-fy1-aterkoppling-2026-12-16.py          # kontrollera
    python tools/bygg-fy1-aterkoppling-2026-12-16.py --skriv  # skriv uppgifter.js
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIL = HERE.parent / 'uppgifter.js'

PROVA = 'Pröva sambandet för de givna villkoren.'
SE = 'Se förklaringen i facit.'

# kort-id -> lista med (alternativets text, gammal kommentar, ny kommentar)
KOMMENTARER = {
    # ---------------- kopplingar ----------------
    '8.5c': [
        ('Kylskåpet tillför värme till rummet.', SE,
         'Kylskåpet flyttar värme från insidan ut genom baksidan, och med öppen dörr ligger båda i samma rum. '
         'Dessutom blir elenergin som kompressorn tar från nätet värme i rummet.'),
        ('Kylskåpet kyler hela rummet.', PROVA,
         'Luften som strömmar ut ur skåpet är kall, men vart tar värmen vägen? Kylskåpet lämnar den genom '
         'baksidan, alltså i samma rum. Dessutom blir elenergin som kompressorn använder värme. Rummet blir därför varmare.'),
        ('Rummets energi påverkas inte.', PROVA,
         'Det hade stämt om kylskåpet bara flyttade värme inom rummet. Men kompressorn tar också elenergi från '
         'nätet, och den energin blir till slut värme i rummet. Rummets energi ökar alltså.'),
    ],
    '8.37c': [
        ('Skillnaden är för liten för en säker slutsats med dessa avrundade uppgifter.', SE,
         '0,1 Wh är mindre än osäkerheten i de avrundade märkvärdena. Batteriet kan inte lagra mer energi än '
         'laddaren ger, och vid en verklig laddning blir en del av energin värme.'),
        ('Batteriet skapar extra energi när det laddas.', PROVA,
         'Energi kan inte skapas, bara omvandlas. Att märkvärdena ger 0,1 Wh mer beror på avrundning, inte på '
         'att batteriet tillför energi. Batteriet kan som mest lagra den energi laddaren ger.'),
        ('Ingen energi kan bli värme under laddning.', PROVA,
         'Både laddare och batteri blir ofta varma när en mobil laddas. En del av elenergin blir alltså värme, '
         'så batteriet lagrar mindre energi än laddaren ger, inte mer.'),
    ],
    '8.46b': [
        ('Strömmen, tiden och energin spelar också roll.', SE,
         'Det är strömmen genom kroppen som skadar, och hur länge den går. Stängslets puls har hög spänning men '
         'varar en mycket kort stund och överför bara 0,20 J.'),
        ('Hög spänning är alltid ofarlig om den anges i kV.', PROVA,
         'Enheten ändrar inte storleken: 5,0 kV är 5 000 V. Hög spänning kan vara mycket farlig. Elstängslet är '
         'ganska ofarligt för att pulsen är kort och överför lite energi, inte för att spänningen anges i kV.'),
        ('Spänningen avgör ensam hur mycket energi kroppen får.', PROVA,
         r'Energin beror också på strömmen och tiden: \(E=UIt\). En puls på 5,0 kV överför bara 0,20 J, '
         'eftersom den varar en mycket kort stund.'),
    ],
    '8.54a': [
        ('Summan av strömmarna in är lika stor som summan ut.', SE,
         'Laddning kan inte samlas i knutpunkten. Varje sekund måste därför lika mycket laddning lämna '
         'knutpunkten som kommer in.'),
        ('Varje utgående ström är lika stor som hela den inkommande.', PROVA,
         'Strömmen delar upp sig mellan grenarna, ungefär som vatten i ett grenrör. Om varje gren fick hela '
         'strömmen skulle det gå ut tre gånger så mycket laddning som det kommer in. Titta i figuren: '
         '180 mA och 120 mA är båda mindre än 450 mA.'),
        ('Summan ut är alltid hälften av summan in.', PROVA,
         'Då skulle hälften av laddningen samlas i knutpunkten varje sekund. Laddning bevaras, så allt som '
         'kommer in måste gå ut genom någon av grenarna.'),
    ],
    '8.54d': [
        ('De är oförändrade.', SE,
         r'Varje kvarvarande gren har samma spänning och samma resistans som förut, så \(I=U/R\) ger samma '
         'ström. Det är bara totalströmmen som minskar.'),
        ('De blir alltid dubbelt så stora.', PROVA,
         'Strömmen från den brutna grenen flyttar inte över till de andra. Strömmen i en gren bestäms av '
         r'spänningen över den och dess resistans, \(I=U/R\), och båda är oförändrade.'),
        ('De blir noll eftersom en annan gren har brutits.', PROVA,
         'Så blir det i en seriekoppling, där all ström går samma väg. I en parallellkoppling har varje gren en '
         'egen sluten väg till spänningskällan, så de andra grenarna påverkas inte av avbrottet.'),
    ],
    '8.93d': [
        ('Den stora strömmen utvecklar värme i batteriets inre resistans.', SE,
         'Vid kortslutning begränsas strömmen nästan bara av den lilla inre resistansen. Värmeeffekten '
         r'\(P=I^2r\) växer med strömmen i kvadrat och utvecklas inne i batteriet.'),
        ('All laddning försvinner utan energiöverföring.', PROVA,
         'Laddningen försvinner inte, den strömmar runt i kretsen. Batteriets kemiska energi omvandlas, och när '
         'kretsen saknar en lampa eller annan komponent blir energin värme inne i batteriet.'),
        ('Ingen ström går vid kortslutning.', PROVA,
         'En kortslutning är en ledning nästan utan resistans mellan polerna. Då blir strömmen i stället mycket '
         'stor, och bara batteriets inre resistans begränsar den.'),
    ],
    '8.95c': [
        ('De är lika stora.', SE,
         'Resistorn sitter direkt mellan batteriets poler. Polspänningen och spänningen över resistorn är då '
         'potentialskillnaden mellan samma två punkter.'),
        ('Spänningen över resistorn är alltid noll.', PROVA,
         r'Det går ström genom resistorn, och då finns det en spänning över den, \(U=RI\). Spänningen vore noll '
         'bara om strömmen eller resistansen var noll.'),
        ('Resistorns spänning är ems plus batteriets inre spänningsfall.', PROVA,
         'Det inre spänningsfallet ska dras ifrån, inte läggas till. En del av emsen går åt inne i batteriet, så '
         r'resistorn får polspänningen \(U=\mathcal E-rI\), som är mindre än emsen.'),
    ],
    '8.96b': [
        ('Ja, totalströmmen är cirka 12,2 A.', SE,
         'Apparaterna är parallellkopplade, så deras strömmar adderas. Totaleffekten 2 800 W vid 230 V ger '
         r'\(I=P/U\approx12{,}2\) A, vilket är mer än 10 A.'),
        ('Nej, totalströmmen är cirka 2,8 A.', PROVA,
         r'2,8 är totaleffekten i kilowatt, inte strömmen i ampere. Strömmen får du ur \(P=UI\): dela '
         'totaleffekten i watt med spänningen 230 V.'),
        ('Nej, varje apparat får räknas för sig utan att strömmarna adderas.', PROVA,
         'Alla apparater i gruppen får ström genom samma säkring. Grenströmmarna adderas därför, som i en '
         'knutpunkt, och det är summan som går genom säkringen.'),
    ],
    '8.96c': [
        ('Den skyddar ledningarna mot överhettning genom att bryta vid överström.', SE,
         'Ju större ström, desto mer värme utvecklas i ledningarna. Säkringen bryter innan ledningarna blir så '
         'varma att isoleringen skadas eller att det börjar brinna.'),
        ('Den gör att ström aldrig kan värma en ledning.', PROVA,
         'All ström värmer ledningen lite, eftersom ledningen har resistans. Det hindrar inte säkringen. Den '
         'bryter först när strömmen blir så stor att ledningen riskerar att bli farligt varm.'),
        ('Den höjer spänningen när fler apparater ansluts.', PROVA,
         'Spänningen i uttaget är 230 V och ändras inte av säkringen. Säkringen kan bara släppa igenom strömmen '
         'eller bryta den, och den bryter när strömmen blir för stor.'),
    ],
    '8.98d': [
        ('Nej, värmeeffekten kan inte överstiga den tillförda effekten.', SE,
         'Ledningen kan inte avge mer energi per sekund än den får in. Att beräkningen ger 250 MW visar att '
         'modellens värden inte kan gälla samtidigt i verkligheten.'),
        ('Ja, ledningen skapar extra energi.', PROVA,
         'En ledning kan inte skapa energi, bara omvandla elenergi till värme. Mer än 100 MW värme är därför '
         'omöjligt när 100 MW tillförs. Resultatet visar att något i modellen inte stämmer med verkligheten.'),
        ('Ja, eftersom hög ström gör energibevarande ogiltigt.', PROVA,
         'Energin bevaras alltid, hur stor strömmen än är. När en beräkning bryter mot det är det modellen som '
         'är fel, inte energiprincipen. Här kan inte alla antagna värden gälla samtidigt.'),
    ],
    '8.99c': [
        ('Seriekopplingen.', SE,
         r'Resistorn är densamma i båda fallen, så effekten \(P=I^2R\) blir störst där strömmen är störst. '
         '0,625 A är större än 0,245 A.'),
        ('Parallellkopplingen.', PROVA,
         'Parallellkopplade batterier ger mindre inre resistans, men emsen är fortfarande bara 1,5 V. I serie '
         'adderas emsen till 4,5 V. Jämför strömmarna: med samma resistor blir effekten '
         r'\(P=I^2R\) störst där strömmen är störst.'),
        ('Effekterna är lika eftersom resistorn är samma.', PROVA,
         r'Samma resistans betyder inte samma effekt. Effekten beror också på strömmen, \(P=I^2R\), och '
         'strömmen genom resistorn är olika i de två kopplingarna.'),
    ],
    '8.126a': [
        ('Krets B, med parallellkopplade lampor.', SE,
         'I parallellkopplingen får varje lampa hela batteriets spänning. I serie delar de tre lamporna på '
         'spänningen, så varje lampa får bara en tredjedel och lyser svagare.'),
        ('Krets A, med seriekopplade lampor.', PROVA,
         'I seriekopplingen delar de tre lamporna på batteriets spänning, så varje lampa får bara en '
         'tredjedel. I parallellkopplingen får varje lampa hela spänningen och därmed större effekt.'),
        ('Lamporna lyser lika starkt i båda kretsarna.', PROVA,
         'Lamporna är likadana, men de får olika spänning. I serie delar de på batteriets spänning, medan varje '
         'lampa i parallellkopplingen får hela spänningen. Större spänning ger större effekt i samma lampa.'),
    ],
    '8.126b': [
        ('Parallellkopplingen.', SE,
         'Varje lampa i parallellkopplingen drar mer ström än en lampa i serien, och de tre grenströmmarna '
         'adderas. Batteriet ger då större effekt och tar slut fortare.'),
        ('Seriekopplingen.', PROVA,
         'Tre lampor i serie ger stor total resistans, så strömmen från batteriet blir liten. I '
         'parallellkopplingen har strömmen tre vägar och totalströmmen blir större. Det är effekten '
         r'\(P=UI\) som avgör hur fort batteriet töms.'),
        ('Båda tömmer batteriet lika snabbt.', PROVA,
         'Lamporna och batteriet är desamma, men totalströmmen är det inte. Jämför den totala resistansen i '
         r'kopplingarna: vid samma spänning töms batteriet fortast där strömmen och effekten \(P=UI\) är störst.'),
    ],
    '8.126c': [
        ('I serie slocknar alla. I parallellkopplingen lyser de andra vidare.', SE,
         'I serie finns bara en strömväg, så ett avbrott stoppar strömmen genom alla lampor. I '
         'parallellkopplingen har varje lampa en egen sluten väg till batteriet.'),
        ('I serie lyser de andra vidare. I parallellkopplingen slocknar alla.', PROVA,
         'Du har bytt plats på kopplingarna. I serie går all ström samma väg genom alla lampor, så ett avbrott '
         'stoppar den överallt. I parallellkopplingen finns andra slutna vägar kvar.'),
        ('Alla lampor slocknar alltid i båda kopplingarna.', PROVA,
         'Det stämmer för seriekopplingen, där all ström går samma väg. I parallellkopplingen är varje lampa '
         'kopplad direkt till batteriet, så de andra grenarna är fortfarande slutna och lamporna lyser vidare.'),
    ],
    '8.162c': [
        ('Startmotorn får mindre ström och mindre effekt.', SE,
         r'Den större inre resistansen gör strömmen mindre, \(I=\mathcal E/(R+r)\). Startmotorns resistans är '
         r'densamma, så den får mindre effekt, \(P=I^2R\).'),
        ('Startmotorn får alltid större ström.', PROVA,
         'Den inre resistansen sitter i serie med startmotorn. När den ökar blir den totala resistansen större '
         r'och strömmen mindre, \(I=\mathcal E/(R+r)\).'),
        ('Batteriets inre resistans påverkar inte startmotorn.', PROVA,
         'Hela strömmen går genom batteriets inre resistans, och spänningsfallet där, '
         r'\(rI\), blir inte kvar åt motorn. Här är den inre resistansen ungefär lika stor som motorns, så den '
         'spelar stor roll.'),
    ],
    '8.164c': [
        ('Större totalström ger större inre spänningsfall och lägre polspänning.', SE,
         'Varje ny lampa ger strömmen en väg till, så totalströmmen ökar. Då blir spänningsfallet '
         r'\(rI\) inne i batteriet större, och lamporna får lägre spänning.'),
        ('Polspänningen ökar alltid med antalet lampor.', PROVA,
         'Fler parallella lampor ger mindre total resistans och större ström. Då går mer av emsen åt inne i '
         r'batteriet, så polspänningen \(U=\mathcal E-rI\) minskar, inte ökar.'),
        ('Det går ingen ström genom parallella lampor.', PROVA,
         'Varje lampa sitter i en egen gren mellan batteriets poler, och ström går genom alla grenar, annars '
         'skulle lamporna inte lysa. Grenströmmarna adderas till en större ström genom batteriet.'),
    ],
    # ---------------- kretsar ----------------
    '8.8d': [
        ('Den hoprullade kabeln avger värmen sämre.', SE,
         'Värmen som utvecklas i ledarna måste lämna kabeln genom ytan. I en hoprullad kabel värmer varven '
         'varandra och luften kommer inte åt, så temperaturen stiger mer.'),
        ('Strömmen slutar gå tillbaka till spänningskällan.', PROVA,
         'Strömmen går fortfarande fram i den ena ledaren och tillbaka i den andra, hoprullad eller inte. Det '
         'som ändras är hur lätt värmen kan lämna kabeln.'),
        ('Kabelns material får lägre resistivitet när den rullas ihop.', PROVA,
         'Resistiviteten är en egenskap hos kopparn och ändras inte när kabeln rullas ihop. Lägre resistans '
         'skulle dessutom ge mindre värme, inte mer. Tänk i stället på vart värmen tar vägen.'),
    ],
    '8.76b': [
        ('Fallet med våt hud.', SE,
         '230 mA är större än 100 mA, men 2,3 mA är det inte. Även strömmar under 100 mA kan vara farliga, så '
         'gränsen säger inte att det andra fallet är ofarligt.'),
        ('Fallet med torr hud.', PROVA,
         'Torr hud har den största resistansen och ger därför den minsta strömmen, 2,3 mA. Jämför båda '
         'strömmarna med 100 mA.'),
        ('Båda fallen.', PROVA,
         '2,3 mA är mycket mindre än 100 mA. Jämför varje ström med gränsen för sig: bara en av dem är större.'),
        ('Inget av fallen.', PROVA,
         '230 mA är mer än dubbelt så mycket som 100 mA. Kontrollera att du jämför i samma enhet: 230 mA är '
         '0,230 A och 100 mA är 0,100 A.'),
    ],
    '8.76c': [
        ('Våt hud har lägre resistans.', SE,
         'Vatten med salter från svett leder ström, så våt hud har lägre resistans. Vid samma spänning ger '
         r'mindre resistans större ström, \(I=U/R\).'),
        ('Våt hud har högre resistans.', PROVA,
         r'Högre resistans skulle ge mindre ström, inte större, eftersom \(I=U/R\). Vatten med salter från '
         'svett leder ström bra, så våt hud har lägre resistans.'),
        ('Spänningen blir alltid högre när huden är våt.', PROVA,
         'Spänningen bestäms av eluttaget och är 230 V i båda fallen. Det som ändras är kroppens resistans, och '
         'det är den som gör att strömmen blir olika.'),
    ],
    '8.82c': [
        ('Halvera längden.', SE,
         r'Längden står i täljaren i \(R=\rho L/A\). Halva längden ger halva resistansen när material och '
         'area är desamma.'),
        ('Dubbla arean.', PROVA,
         r'Arean står i nämnaren i \(R=\rho L/A\). En tråd med dubbelt så stor tvärsnittsarea har halva '
         'resistansen när längden och materialet är desamma.'),
        ('Välj ett material med halva resistiviteten.', PROVA,
         r'Resistansen är proportionell mot resistiviteten \(\rho\). Med samma längd och area ger halva '
         'resistiviteten halva resistansen.'),
        ('Dubbla längden.', PROVA,
         'En längre tråd har större resistans, eftersom strömmen ska gå en längre väg genom materialet. '
         'Resistansen ökar alltså i stället för att halveras.'),
        ('Halvera arean.', PROVA,
         r'En smalare tråd har större resistans, eftersom arean står i nämnaren i \(R=\rho L/A\). '
         'Resistansen ökar alltså i stället för att halveras.'),
    ],
    # ---------------- nuklider ----------------
    '9.21c': [
        ('Den är oförändrad.', SE,
         'Elektronerna finns utanför kärnan. Att atomen blir en jon ändrar inte antalet protoner eller '
         'neutroner, så den är fortfarande syre-16.'),
        ('Den förlorar två protoner.', PROVA,
         'Det är elektroner som lämnar atomen, och de finns utanför kärnan. Om kärnan förlorade två protoner '
         'skulle atomnumret ändras, och atomen skulle inte längre vara syre.'),
        ('Den förlorar två neutroner.', PROVA,
         'Neutronerna sitter i kärnan och påverkas inte när atomen avger elektroner. Det är elektronhöljet som '
         'ändras när en jon bildas.'),
    ],
    '9.33a': [
        ('Mycket energi krävs per partikel för att dela kärnan helt i fria protoner och neutroner.', SE,
         'Bindningsenergin är den energi som måste tillföras för att ta isär kärnan. Hög bindningsenergi per '
         'nukleon betyder att varje nukleon sitter hårt bunden.'),
        ('Kärnan delar sig alltid utan energiöverföring.', PROVA,
         'Hög bindningsenergi betyder att kärnan sitter hårt ihop. Det krävs mycket energi för att dela den, så '
         'den delar sig inte av sig själv.'),
        ('Kärnan måste innehålla fler elektroner.', PROVA,
         'Elektroner finns inte i kärnan, och bindningsenergin handlar inte om dem. Den gäller protonerna och '
         'neutronerna och hur mycket energi som krävs för att skilja dem åt.'),
    ],
    '9.33b': [
        ('Den frigörs.', SE,
         'När de lätta kärnorna slås ihop blir nukleonerna hårdare bundna, och produkten får lägre energi än '
         'kärnorna hade tillsammans. Skillnaden avges, till exempel som rörelseenergi.'),
        ('Den skapas ur ingenting.', PROVA,
         'Energi kan inte skapas ur ingenting. Energin fanns redan i de två kärnorna. När nukleonerna binds '
         'hårdare får produkten lägre energi, och skillnaden avges.'),
        ('Den måste alltid tillföras.', PROVA,
         'Energi måste tillföras för att bryta bindningar, inte när de bildas. Här blir nukleonerna hårdare '
         'bundna, så systemet får lägre energi och skillnaden avges.'),
    ],
    '9.33c': [
        ('Den frigörs.', SE,
         'Klyvningsprodukterna är hårdare bundna än den tunga kärnan var, så systemet får lägre energi. '
         'Skillnaden avges, främst som rörelseenergi hos produkterna.'),
        ('Den måste alltid tillföras.', PROVA,
         'Det skulle gälla om produkterna hade mindre total bindningsenergi. Här har de större, alltså är de '
         'hårdare bundna, och då avges energiskillnaden i stället.'),
        ('Den avgörs bara av antalet elektroner.', PROVA,
         'Klyvningen sker i kärnan, och elektronerna påverkar inte bindningsenergin. Det som avgör är hur hårt '
         'protonerna och neutronerna är bundna före och efter.'),
    ],
    '9.36b': [
        ('De har samma protonantal men olika neutronantal.', SE,
         'Alla tre är syre och har därför samma atomnummer, alltså samma protonantal. Masstalen skiljer sig, '
         'och det beror på olika antal neutroner.'),
        ('De har samma neutronantal men olika protonantal.', PROVA,
         'Du har bytt plats på protoner och neutroner. Olika protonantal skulle betyda olika grundämnen, men '
         'alla tre är syre.'),
        ('De har samma masstal men olika grundämnen.', PROVA,
         'Talen 16, 17 och 18 i namnen är masstalen, och de är olika. Alla tre är syre, alltså samma grundämne.'),
    ],
    '9.36c': [
        ('De har samma antal och fördelning av elektroner.', SE,
         'Kemiska reaktioner handlar om elektronerna i atomens yttre del. Neutrala atomer av samma grundämne '
         'har lika många elektroner, oavsett hur många neutroner kärnan har.'),
        ('De har exakt samma massa.', PROVA,
         'Syre-16, syre-17 och syre-18 har olika masstal och därför olika massa. Det är inte massan som styr '
         'kemin, utan elektronerna.'),
        ('De har olika antal protoner.', PROVA,
         'Då hade de inte varit samma grundämne. Alla tre är syre, och det är protonantalet som bestämmer hur '
         'många elektroner en neutral atom har.'),
    ],
    '9.40a': [
        ('Isotoper.', SE,
         'Isotoper av ett grundämne har samma antal protoner men olika antal neutroner. ¹H, ²H och ³H är tre '
         'isotoper av väte.'),
        ('Joner.', PROVA,
         'En jon har fått eller förlorat elektroner och är därför laddad. Här skiljer sig kärnorna åt, inte '
         'elektronerna.'),
        ('Elektroner.', PROVA,
         'Elektroner är partiklar i atomens yttre del, inte varianter av ett grundämne. Ordet som söks '
         'beskriver atomer med samma protonantal men olika neutronantal.'),
    ],
    '9.40c': [
        ('Alla har en elektron.', SE,
         'Kemiska egenskaper styrs av elektronerna. En neutral väteatom har lika många elektroner som '
         'protoner, alltså en, oavsett hur många neutroner kärnan har.'),
        ('Alla har samma massa.', PROVA,
         'Masstalen i ¹H, ²H och ³H är olika, så massorna skiljer sig. Det är inte massan som styr kemin, '
         'utan elektronerna.'),
        ('Alla har samma neutronantal.', PROVA,
         'Masstalen är olika fast protonantalet är detsamma, så neutronantalen skiljer sig. Det är elektronerna, '
         'inte neutronerna, som styr kemin.'),
    ],
    '9.59b': [
        ('Den ger hanterliga tal som är lättare att jämföra.', SE,
         'I kilogram blir atommassor tal med en stor negativ tiopotens. I u blir de tal nära masstalet, till '
         'exempel 12,000 u för kol-12, och då är de lätta att jämföra.'),
        ('Den betyder att atomers massor ändras.', PROVA,
         'Att byta enhet ändrar inte massan, bara talet man skriver. Precis som 1 km och 1 000 m är samma '
         'sträcka är massan densamma i u och i kg.'),
        ('Den betyder att alla atomer har samma massa.', PROVA,
         'Atomer av olika slag har olika massa även i u, till exempel ungefär 1 u för väte och 12 u för kol. '
         'Enheten u gör bara talen lättare att hantera.'),
    ],
    '9.64a': [
        ('Antalet protoner och neutroner tillsammans.', SE,
         'Det övre talet är masstalet, antalet nukleoner i kärnan. Det nedre talet är atomnumret, antalet '
         'protoner.'),
        ('Antalet elektroner och neutroner tillsammans.', PROVA,
         'Elektronerna finns utanför kärnan och räknas inte i masstalet. Masstalet räknar partiklarna i '
         'kärnan: protoner och neutroner.'),
        ('Enbart antalet neutroner.', PROVA,
         'Masstalet räknar alla partiklar i kärnan, inte bara neutronerna. Protonerna ingår också, och deras '
         'antal är det nedre talet.'),
    ],
    '9.65c': [
        ('Båda kan ge produkter med större total bindningsenergi.', SE,
         'Kärnor nära järn är hårdast bundna. Lätta kärnor som slås ihop och tunga kärnor som klyvs hamnar '
         'båda närmare järn, så den totala bindningsenergin ökar och skillnaden frigörs.'),
        ('Alla reaktioner frigör energi oavsett produkter.', PROVA,
         'Om produkterna har mindre total bindningsenergi måste energi tillföras i stället. Att slå ihop två '
         'järnkärnor skulle till exempel kräva energi. Det är produkternas bindningsenergi som avgör.'),
        ('Bindningsenergin beror bara på antalet elektroner.', PROVA,
         'Bindningsenergin gäller kärnan, alltså protonerna och neutronerna. Elektronerna finns utanför kärnan '
         'och påverkar inte energin vid fusion eller fission.'),
    ],
    '9.67b': [
        ('Den starka kärnkraften.', SE,
         'Den starka kärnkraften verkar mellan alla nukleoner, men bara på mycket korta avstånd. Där är den '
         'mycket starkare än den elektriska bortstötningen mellan protonerna.'),
        ('Enbart tyngdkraften.', PROVA,
         'Tyngdkraften mellan partiklarna i en kärna är alldeles för svag, mycket svagare än den elektriska '
         'bortstötningen. Det behövs en annan kraft som verkar på korta avstånd.'),
        ('Det är elektronernas friktion.', PROVA,
         'Elektronerna finns utanför kärnan, och friktion verkar inte mellan partiklar i en kärna. Det är en av '
         'naturens grundläggande krafter som håller ihop protoner och neutroner.'),
    ],
    '9.67c': [
        ('De bidrar till bindningen utan att öka protonernas elektriska bortstötning.', SE,
         'Neutroner dras till de andra nukleonerna av den starka kärnkraften men har ingen laddning. Fler '
         'neutroner ger alltså mer bindning utan mer elektrisk bortstötning.'),
        ('Varje neutron tar bort en proton.', PROVA,
         'Antalet protoner är detsamma, 82 i bly. Neutronerna tar inte bort protoner. De finns i kärnan '
         'bredvid protonerna och bidrar till bindningen.'),
        ('Neutronerna gör alla protoner elektriskt neutrala.', PROVA,
         'Protonerna är fortfarande positiva och stöter bort varandra. Neutronerna är oladdade och ändrar inte '
         'protonernas laddning, men de bidrar till bindningen genom den starka kärnkraften.'),
    ],
}


def span(src, uid):
    """Start och slut för uppgiftsobjektet med id uid i bankfilen."""
    nyckel = '"id": ' + json.dumps(uid, ensure_ascii=False) + ','
    i = src.index(nyckel)
    assert src.count(nyckel) == 1, uid
    a = src.rindex('{', 0, i)
    djup, j, istr, esc = 0, a, False, False
    while True:
        c = src[j]
        if istr:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                istr = False
        elif c == '"':
            istr = True
        elif c == '{':
            djup += 1
        elif c == '}':
            djup -= 1
            if djup == 0:
                return a, j + 1
        j += 1


def dela(kid):
    return kid[:-1], kid[-1]


def main(kommentarer=None, fil=None):
    """fil: annan bankfil än uppgifter.js (till exempel uppgifterma1.js i fas 4:s Ma1-omgång)."""
    KOMMENTARER = kommentarer or globals()['KOMMENTARER']
    FIL = fil or globals()['FIL']
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    finns = {q['id']: q for q in bank}
    per_uppgift = {}
    for kid in KOMMENTARER:
        uid, et = (kid, '') if kid in finns else dela(kid)
        per_uppgift.setdefault(uid, []).append(et)
    antal = 0
    for uid, etiketter in per_uppgift.items():
        q = finns[uid]
        a, b = span(src, uid)
        indrag = src[src.rindex('\n', 0, a) + 1:a]
        dump = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2).replace('\n', '\n' + indrag)
        assert dump(q) == src[a:b], f'{uid}: omformatering ändrar texten'
        ny = json.loads(json.dumps(q, ensure_ascii=False))
        for et in etiketter:
            if et == '':
                alt = ny['alternativ']  # fristående uppgift med egna alternativ
            else:
                delar = [d for d in ny['spelDelar'] if d.get('etikett') == et]
                assert len(delar) == 1, (uid, et)
                alt = delar[0]['alternativ']
            rader = KOMMENTARER[uid + et]
            assert sorted(r[0] for r in rader) == sorted(x['txt'] for x in alt), (uid, et, 'alla alternativ ska ha en rad')
            for txt, gammal, nyk in rader:
                x = [y for y in alt if y['txt'] == txt]
                assert len(x) == 1, (uid, et, txt)
                x = x[0]
                if x.get('kommentar') == nyk:
                    continue
                assert x.get('kommentar') == gammal, (uid, et, txt, x.get('kommentar'))
                assert nyk != gammal and len(nyk) > 40
                x['kommentar'] = nyk
                antal += 1
        src = src[:a] + dump(ny) + src[b:]
    ut = json.loads(src[src.index('['):src.rindex(']') + 1])
    assert [q['id'] for q in ut] == [q['id'] for q in bank]
    # Bara kommentarerna får skilja sig.
    def utan_kommentar(obj):
        if isinstance(obj, dict):
            return {k: utan_kommentar(v) for k, v in obj.items() if k != 'kommentar'}
        if isinstance(obj, list):
            return [utan_kommentar(v) for v in obj]
        return obj
    for q0, q1 in zip(bank, ut):
        if q0['id'] in per_uppgift:
            assert utan_kommentar(q0) == utan_kommentar(q1), q0['id']
        else:
            assert q0 == q1, q0['id']
    print(f'{len(KOMMENTARER)} kort, {antal} kommentarer ändrade')
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(src)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main()
