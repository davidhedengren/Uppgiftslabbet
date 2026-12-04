"""Fy1 kapitel 5: nya varierade kort i rörelseenergi och kollisioner (2026-12-04, omgång 6).

Användaren 2026-12-04: ”fortsätt” (efter kapitel 4). rorelseenergi hade 16 kort på nivå 1 och kollisioner 17.
fysik1-rorelseenergi läser det sista ”= tal” i facits uträkning och fysik1-kollisioner det första talet efter
”Svar:”, så båda visar svaret med tre värdesiffror. Kollisionskorten svarar med farter och massor (belopp); riktning
står i kgInstruktion där den behövs. Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py.
Logg: agent/FY1_ENERGI_KOLLISIONER_2026-12-04.md. python tools/bygg-fy1-energi-kollisioner-2026-12-04.py [--skriv]"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
kort, facit, A = NV.kort, NV.facit, NV.A
G = 9.82
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
EK = ('Rörelseenergi Ek = mv²/2', 'rorelseenergi__rorelseenergi_ek_mv2_2')
EP = ('Energiprincipen', 'rorelseenergi__energiprincipen')
NA = ('Nettoarbete och energiförluster', 'rorelseenergi__nettoarbete_och_energiforluster')
FA = ('Stötar där kropparna fastnar', 'kollisioner__stotar_dar_kropparna_fastnar')
RE = ('Rekyl och isärskjutning', 'kollisioner__rekyl_och_isarskjutning')
EL = ('Elastisk stöt och energikontroll', 'kollisioner__elastisk_stot_och_energikontroll')
REK = 'Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)'
LAG = 'Lägesenergi: \\(E_p=mgh\\)'
EPR = 'Energiprincipen: \\(E_{k,1}+E_{p,1}=E_{k,2}+E_{p,2}\\)'
ARB = 'Arbete: \\(W=Fs\\)'
NET = 'Nettoarbetet ändrar rörelseenergin: \\(W_{\\text{netto}}=\\Delta E_k\\)'
RMB = 'Rörelsemängden bevaras: \\(m_1v_1+m_2v_2=m_1u_1+m_2u_2\\)'
RM0 = 'Rörelsemängden bevaras och är noll från början: \\(0=m_1u_1+m_2u_2\\)'
HOG = 'Höger räknas som positiv riktning.'

# ======================== Rörelseenergi ========================
kort('5.700', 'rorelseenergi', *EK, 'tennisboll i en serve', 1,
     '<p>En tennisboll med massan 58 g lämnar racketen med farten 50 m/s. Hur stor rörelseenergi har bollen?</p>',
     facit([(REK, '$$E_k=\\frac{0{,}058\\cdot50^2}{2}=72{,}5\\ \\mathrm J')], '72,5 J.'),
     '<p>Massan ska vara i kilogram.</p>', P, svar=(72.5, 'J', 3))
kort('5.701', 'rorelseenergi', *EK, 'bil i 90 km/h', 1,
     '<p>En bil med massan 1 400 kg kör i 90 km/h. Hur stor rörelseenergi har bilen?</p>',
     facit([('Gör om farten', '$$90\\ \\mathrm{km/h}=25\\ \\mathrm{m/s}'), (REK, '$$E_k=\\frac{1\\,400\\cdot25^2}{2}\\approx4{,}38\\cdot10^{5}\\ \\mathrm J')],
           '\\(4{,}38\\cdot10^{5}\\) J.'),
     '<p>Farten ska vara i m/s.</p>', P, svar=(437500, 'J', 2))
kort('5.702', 'rorelseenergi', *EK, 'löparens fart ur rörelseenergin', 1,
     '<p>En löpare med massan 60 kg har rörelseenergin 1 920 J. Vilken fart har löparen?</p>',
     facit([(REK + ', lös ut \\(v\\)', '$$v=\\sqrt{\\frac{2\\cdot1\\,920}{60}}=8{,}0\\ \\mathrm{m/s}')], '8,0 m/s.'),
     '<p>Lös ut \\(v^2\\) först.</p>', P, svar=(8.0, 'm/s', 2))
kort('5.703', 'rorelseenergi', *EK, 'kulans massa ur rörelseenergin', 1,
     '<p>En kula med farten 400 m/s har rörelseenergin 1 600 J. Vilken massa har kulan?</p>',
     facit([(REK + ', lös ut \\(m\\)', '$$m=\\frac{2\\cdot1\\,600}{400^2}=0{,}020\\ \\mathrm{kg}=20\\ \\mathrm g')], '20 g.'),
     '<p>Lös ut massan ur formeln för rörelseenergi.</p>', P, svar=(20, 'g', 2))
kort('5.704', 'rorelseenergi', *EK, 'dubbel fart och rörelseenergin', 1,
     '<p>En cyklist fördubblar sin fart. Vad händer med rörelseenergin?</p>',
     facit([(REK, 'Rörelseenergin är proportionell mot farten i kvadrat. Dubbel fart ger \\(2^2=4\\) gånger så stor rörelseenergi.')],
           'Den blir fyra gånger så stor.'),
     '<p>Farten står i kvadrat i formeln.</p>', B,
     alt=[A('Den fördubblas', False, 'Farten står i kvadrat i formeln.'),
          A('Den blir fyra gånger så stor', True, 'Rätt.'),
          A('Den är densamma', False, 'Rörelseenergin beror på farten.'),
          A('Den halveras', False, 'Större fart ger större rörelseenergi.')])
kort('5.705', 'rorelseenergi', *EK, 'bowlingklot', 1,
     '<p>Ett bowlingklot med massan 7,0 kg rullar med farten 6,0 m/s. Hur stor rörelseenergi har det?</p>',
     facit([(REK, '$$E_k=\\frac{7{,}0\\cdot6{,}0^2}{2}=126\\ \\mathrm J')], '126 J.'),
     '<p>Sätt in i formeln för rörelseenergi.</p>', P, svar=(126, 'J', 2))
kort('5.706', 'rorelseenergi', *EP, 'boll som släpps', 1,
     '<p>En boll med massan 0,45 kg släpps från höjden 3,2 m. Hur stor rörelseenergi har den precis innan den når marken? Bortse från luftmotståndet.</p>',
     facit([(EPR, 'All lägesenergi blir rörelseenergi.'), (LAG, '$$E_k=E_p=0{,}45\\cdot9{,}82\\cdot3{,}2\\approx14{,}1\\ \\mathrm J')], '14,1 J.'),
     '<p>Vilken energi har bollen från början?</p>', P, svar=(0.45 * G * 3.2, 'J', 2))
kort('5.707', 'rorelseenergi', *EK, 'samma fart men olika massa', 1,
     '<p>Två bilar kör lika fort. Bil A har dubbelt så stor massa som bil B. Hur förhåller sig deras rörelseenergier?</p>',
     facit([(REK, 'Med samma fart är rörelseenergin proportionell mot massan.')], 'Bil A har dubbelt så stor rörelseenergi.'),
     '<p>Hur beror \\(E_k\\) på \\(m\\)?</p>', B,
     alt=[A('Bil A har dubbelt så stor rörelseenergi', True, 'Rätt.'),
          A('Bil A har fyra gånger så stor rörelseenergi', False, 'Det är farten som står i kvadrat, inte massan.'),
          A('De har lika stor rörelseenergi', False, 'Rörelseenergin beror också på massan.'),
          A('Bil B har dubbelt så stor rörelseenergi', False, 'Större massa ger större rörelseenergi.')])
kort('5.708', 'rorelseenergi', *EP, 'skidåkare nedför en backe', 2,
     '<p>En skidåkare startar från vila och åker nedför en backe. Höjdskillnaden är 20 m. Bortse från friktion och luftmotstånd. Vilken fart har skidåkaren nedanför backen?</p>',
     facit([(EPR, '$$mgh=\\frac{mv^2}{2}'), ('Lös ut \\(v\\)', '$$v=\\sqrt{2\\cdot9{,}82\\cdot20}\\approx19{,}8\\ \\mathrm{m/s}')], '19,8 m/s.'),
     '<p>Massan finns på båda sidor och tar ut sig.</p>', P, svar=(math.sqrt(2 * G * 20), 'm/s', 2))
kort('5.709', 'rorelseenergi', *NA, 'nettoarbete när en bil ökar farten', 2,
     '<p>En bil med massan 1 200 kg ökar farten från 10 m/s till 20 m/s. Hur stort nettoarbete har uträttats på bilen?</p>',
     facit([(NET, '$$W=\\frac{1\\,200\\cdot20^2}{2}-\\frac{1\\,200\\cdot10^2}{2}=1{,}8\\cdot10^{5}\\ \\mathrm J')], '\\(1{,}8\\cdot10^{5}\\) J.'),
     '<p>Räkna ut rörelseenergin före och efter.</p>', P, svar=(180000, 'J', 2))
kort('5.710', 'rorelseenergi', *NA, 'vagn som skjuts på ett luftspår', 2,
     '<p>En vagn med massan 2,0 kg står stilla på ett friktionsfritt spår. Den skjuts med kraften 6,0 N längs en sträcka på 1,5 m. Vilken fart får vagnen?</p>',
     facit([(ARB, '$$W=6{,}0\\cdot1{,}5=9{,}0\\ \\mathrm J'), (NET + ', lös ut \\(v\\)', '$$v=\\sqrt{\\frac{2\\cdot9{,}0}{2{,}0}}=3{,}0\\ \\mathrm{m/s}')], '3,0 m/s.'),
     '<p>Arbetet blir rörelseenergi.</p>', P, svar=(3.0, 'm/s', 2))
kort('5.711', 'rorelseenergi', *EP, 'pendelns fart i lägsta läget', 2,
     '<p>En pendel släpps från vila när kulan är 0,45 m högre än i pendelns lägsta läge. Vilken fart har kulan i det lägsta läget? Bortse från luftmotståndet.</p>',
     facit([(EPR, '$$mgh=\\frac{mv^2}{2}'), ('Lös ut \\(v\\)', '$$v=\\sqrt{2\\cdot9{,}82\\cdot0{,}45}\\approx2{,}97\\ \\mathrm{m/s}')], '2,97 m/s.'),
     '<p>Höjdskillnaden räcker. Snörets längd behövs inte.</p>', P, svar=(math.sqrt(2 * G * 0.45), 'm/s', 2))
kort('5.712', 'rorelseenergi', *EP, 'sten som kastas rakt upp', 2,
     '<p>En sten kastas rakt uppåt med farten 12 m/s. Hur högt över utkastet når stenen? Bortse från luftmotståndet.</p>',
     facit([(EPR, '$$\\frac{mv^2}{2}=mgh'), ('Lös ut \\(h\\)', '$$h=\\frac{12^2}{2\\cdot9{,}82}\\approx7{,}33\\ \\mathrm m')], '7,33 m.'),
     '<p>I högsta punkten har all rörelseenergi blivit lägesenergi.</p>', P, svar=(144 / (2 * G), 'm', 2))
kort('5.713', 'rorelseenergi', *NA, 'värme i bromsarna', 2,
     '<p>En bil med massan 1 300 kg kör i 72 km/h och bromsar till stillastående. Hur mycket energi omvandlas till värme i bromsarna? Bortse från luftmotståndet.</p>',
     facit([('Gör om farten', '$$72\\ \\mathrm{km/h}=20\\ \\mathrm{m/s}'), (REK + ', allt blir värme', '$$E=\\frac{1\\,300\\cdot20^2}{2}=2{,}6\\cdot10^{5}\\ \\mathrm J')],
           '\\(2{,}6\\cdot10^{5}\\) J.'),
     '<p>Vart tar bilens rörelseenergi vägen?</p>', P, svar=(260000, 'J', 2))
kort('5.714', 'rorelseenergi', *NA, 'energiförlust för en pulka', 2,
     '<p>En pulka med massan 20 kg glider från vila nedför en backe med höjden 8,0 m. Längst ned har den farten 10 m/s. Hur mycket energi har omvandlats till värme?</p>',
     facit([(LAG + ' i toppen', '$$E_p=20\\cdot9{,}82\\cdot8{,}0\\approx1\\,571\\ \\mathrm J'),
            (REK + ' längst ned', '$$E_k=\\frac{20\\cdot10^2}{2}=1\\,000\\ \\mathrm J'),
            ('Skillnaden har blivit värme', '$$1\\,571-1\\,000\\approx571\\ \\mathrm J')], '571 J.'),
     '<p>Jämför energin i toppen med energin längst ned.</p>', P, svar=(20 * G * 8 - 1000, 'J', 2))
kort('5.715', 'rorelseenergi', *NA, 'motståndskraft på en cyklist i nedförsbacke', 3,
     '<p>En cyklist rullar utan att trampa nedför en 150 m lång backe med höjdskillnaden 12 m. Cyklisten och cykeln har massan 85 kg. Farten ökar från 4,0 m/s till 13 m/s. Hur stor är motståndskraften i medel?</p>',
     facit([('Energi före', '$$E_p+E_k=85\\cdot9{,}82\\cdot12+\\frac{85\\cdot4{,}0^2}{2}\\approx10\\,696\\ \\mathrm J'),
            ('Energi efter', '$$E_k=\\frac{85\\cdot13^2}{2}\\approx7\\,183\\ \\mathrm J'),
            ('Förlusten är motståndets arbete: \\(W=Fs\\)', '$$F=\\frac{10\\,696-7\\,183}{150}\\approx23{,}4\\ \\mathrm N')], '23 N.'),
     '<p>Energin som försvinner är lika med motståndskraften gånger sträckan.</p>', PL,
     svar=((85 * G * 12 + 85 * 16 / 2 - 85 * 169 / 2) / 150, 'N', 2))
kort('5.716', 'rorelseenergi', *NA, 'stålkula som bromsas i sand', 3,
     '<p>En stålkula med massan 0,20 kg släpps från höjden 2,0 m ovanför en sandlåda. Den tränger 5,0 cm ned i sanden. Hur stor är sandens bromsande kraft i medel?</p>',
     facit([(LAG + ' hela vägen ned', '$$E=0{,}20\\cdot9{,}82\\cdot2{,}05\\approx4{,}03\\ \\mathrm J'),
            ('Sandens arbete tar upp energin: \\(W=Fs\\)', '$$F=\\frac{4{,}03}{0{,}050}\\approx80{,}5\\ \\mathrm N')], 'Ungefär 81 N.'),
     '<p>Kulan faller 2,05 m totalt. All den lägesenergin tas upp av sanden.</p>', PL, svar=(0.2 * G * 2.05 / 0.05, 'N', 2))
kort('5.717', 'rorelseenergi', *EP, 'berg-och-dalbana från en topp', 3,
     '<p>En vagn i en berg-och-dalbana passerar en topp 25 m över marken med farten 5,0 m/s. Vilken fart har den när banan når marknivån? Bortse från friktion och luftmotstånd.</p>',
     facit([(EPR, '$$\\frac{v_1^2}{2}+gh=\\frac{v_2^2}{2}'), ('Lös ut \\(v_2\\)', '$$v_2=\\sqrt{5{,}0^2+2\\cdot9{,}82\\cdot25}\\approx22{,}7\\ \\mathrm{m/s}')],
           '22,7 m/s.'),
     '<p>Vagnen har både rörelseenergi och lägesenergi i toppen.</p>', PL, svar=(math.sqrt(25 + 2 * G * 25), 'm/s', 2))
kort('5.718', 'rorelseenergi', *EP, 'bil som rullar uppför en backe', 3,
     '<p>En bil kör i 25 m/s när föraren trycker ned kopplingen och låter bilen rulla uppför en backe. Vilken fart har bilen när den har kommit 15 m högre upp? Bortse från motståndskrafter.</p>',
     facit([(EPR, '$$\\frac{v_1^2}{2}=\\frac{v_2^2}{2}+gh'), ('Lös ut \\(v_2\\)', '$$v_2=\\sqrt{25^2-2\\cdot9{,}82\\cdot15}\\approx18{,}2\\ \\mathrm{m/s}')], '18,2 m/s.'),
     '<p>En del av rörelseenergin blir lägesenergi.</p>', PL, svar=(math.sqrt(625 - 2 * G * 15), 'm/s', 2))

# ======================== Kollisioner ========================
kort('5.720', 'kollisioner', *FA, 'godsvagnar som kopplas ihop', 1,
     '<p>En godsvagn med massan 12 ton rullar med farten 2,0 m/s och kopplas ihop med en stillastående vagn med massan 8,0 ton. Vilken gemensam fart får vagnarna?</p>',
     facit([(RMB, '$$12\\cdot2{,}0=(12+8{,}0)\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{24}{20}=1{,}2\\ \\mathrm{m/s}')], '1,2 m/s.'),
     '<p>Massorna kan stå i ton, bara du använder samma enhet överallt.</p>', P, svar=(1.2, 'm/s', 2))
kort('5.721', 'kollisioner', *FA, 'pil som fastnar i en måltavla', 1,
     '<p>En pil med massan 0,030 kg och farten 60 m/s fastnar i en hängande måltavla med massan 1,5 kg som hänger stilla. Vilken fart får tavlan och pilen tillsammans?</p>',
     facit([(RMB, '$$0{,}030\\cdot60=(0{,}030+1{,}5)\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{1{,}8}{1{,}53}\\approx1{,}18\\ \\mathrm{m/s}')], '1,18 m/s.'),
     '<p>Pilen och tavlan rör sig tillsammans efteråt.</p>', P, svar=(1.8 / 1.53, 'm/s', 2))
kort('5.722', 'kollisioner', *FA, 'hund som hoppar i en eka', 1,
     '<p>En hund med massan 25 kg springer med farten 5,0 m/s och hoppar ned i en eka med massan 125 kg som ligger stilla. Vilken fart får ekan med hunden? Bortse från vattnets motstånd.</p>',
     facit([(RMB, '$$25\\cdot5{,}0=(25+125)\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{125}{150}\\approx0{,}833\\ \\mathrm{m/s}')], '0,833 m/s.'),
     '<p>Hunden och ekan rör sig tillsammans efteråt.</p>', P, svar=(125 / 150, 'm/s', 2))
kort('5.723', 'kollisioner', *RE, 'kanonens rekyl', 1,
     '<p>En kanon på hjul har massan 900 kg och står stilla. Den skjuter iväg en kula med massan 6,0 kg med farten 300 m/s. Vilken fart får kanonen bakåt?</p>',
     facit([(RM0, '$$900\\cdot u=6{,}0\\cdot300'), ('Lös ut \\(u\\)', '$$u=\\frac{1\\,800}{900}=2{,}0\\ \\mathrm{m/s}')], '2,0 m/s.'),
     '<p>Rörelsemängden före skottet är noll.</p>', P, svar=(2.0, 'm/s', 2))
kort('5.724', 'kollisioner', *RE, 'astronaut som kastar en kamera', 1,
     '<p>En astronaut med massan 75 kg svävar stilla i rymden och kastar iväg en kamera med massan 1,5 kg med farten 6,0 m/s. Vilken fart får astronauten?</p>',
     facit([(RM0, '$$75\\cdot u=1{,}5\\cdot6{,}0'), ('Lös ut \\(u\\)', '$$u=\\frac{9{,}0}{75}=0{,}12\\ \\mathrm{m/s}')], '0,12 m/s.'),
     '<p>Kameran och astronauten får lika stora rörelsemängder åt olika håll.</p>', P, svar=(0.12, 'm/s', 2))
kort('5.725', 'kollisioner', *FA, 'vad som gäller när vagnar fastnar', 1,
     '<p>Två vagnar krockar och fastnar i varandra. Inga yttre krafter verkar i rörelseriktningen. Vad gäller?</p>',
     facit([('Rörelsemängden bevaras alltid utan yttre krafter', 'Rörelseenergin minskar när kropparna fastnar, eftersom en del blir värme och deformation.')],
           'Rörelsemängden bevaras men rörelseenergin minskar.'),
     '<p>Vilken storhet bevaras alltid i en stöt utan yttre krafter?</p>', B,
     alt=[A('Både rörelsemängden och rörelseenergin bevaras', False, 'Det gäller bara vid elastiska stötar.'),
          A('Rörelsemängden bevaras men rörelseenergin minskar', True, 'Rätt.'),
          A('Rörelseenergin bevaras men rörelsemängden minskar', False, 'Det är tvärtom.'),
          A('Ingen av dem bevaras', False, 'Rörelsemängden bevaras.')])
kort('5.726', 'kollisioner', *RE, 'fjäder som skjuter isär två vagnar', 1,
     '<p>Två vagnar med massorna 1,0 kg och 3,0 kg står stilla med en hoptryckt fjäder mellan sig. När fjädern släpps får den lätta vagnen farten 1,8 m/s. Vilken fart får den tunga?</p>',
     facit([(RM0, '$$3{,}0\\cdot u=1{,}0\\cdot1{,}8'), ('Lös ut \\(u\\)', '$$u=\\frac{1{,}8}{3{,}0}=0{,}60\\ \\mathrm{m/s}')], '0,60 m/s.'),
     '<p>Vagnarna får lika stora rörelsemängder åt motsatta håll.</p>', P, svar=(0.6, 'm/s', 2))
kort('5.727', 'kollisioner', *FA, 'bil som kör in i en stillastående bil', 1,
     '<p>En bil med massan 1 000 kg kör med farten 15 m/s in i en stillastående bil med massan 1 500 kg. Bilarna fastnar i varandra. Vilken gemensam fart får de?</p>',
     facit([(RMB, '$$1\\,000\\cdot15=(1\\,000+1\\,500)\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{15\\,000}{2\\,500}=6{,}0\\ \\mathrm{m/s}')], '6,0 m/s.'),
     '<p>Den stillastående bilen har ingen rörelsemängd från början.</p>', P, svar=(6.0, 'm/s', 2))
kort('5.728', 'kollisioner', *FA, 'energiförlust när bilarna fastnar', 2,
     '<p>En bil med massan 1 000 kg kör med farten 15 m/s in i en stillastående bil med massan 1 500 kg. Bilarna fastnar i varandra och får farten 6,0 m/s. Hur mycket rörelseenergi försvinner i krocken?</p>',
     facit([(REK + ' före', '$$E_1=\\frac{1\\,000\\cdot15^2}{2}=112\\,500\\ \\mathrm J'),
            (REK + ' efter', '$$E_2=\\frac{2\\,500\\cdot6{,}0^2}{2}=45\\,000\\ \\mathrm J'),
            ('Skillnaden blir värme och deformation', '$$\\Delta E=112\\,500-45\\,000=67\\,500\\ \\mathrm J')], '67 500 J.'),
     '<p>Jämför rörelseenergin före och efter.</p>', P, svar=(67500, 'J', 2))
kort('5.729', 'kollisioner', *FA, 'massan hos en okänd vagn', 2,
     '<p>En vagn med massan 0,50 kg rullar med farten 2,4 m/s och krockar med en stillastående vagn. De fastnar i varandra och rör sig sedan med farten 0,80 m/s. Vilken massa har den andra vagnen?</p>',
     facit([(RMB, '$$0{,}50\\cdot2{,}4=(0{,}50+m)\\cdot0{,}80'), ('Lös ut \\(m\\)', '$$m=\\frac{1{,}2}{0{,}80}-0{,}50=1{,}0\\ \\mathrm{kg}')], '1,0 kg.'),
     '<p>Skriv rörelsemängden före och efter med den okända massan.</p>', P, svar=(1.0, 'kg', 2))
kort('5.730', 'kollisioner', *FA, 'isdansare som krockar', 2,
     '<p>Två isdansare krockar och håller fast i varandra. Hon har massan 50 kg och åker med farten 3,0 m/s åt höger. Han har massan 70 kg och åker med farten 1,5 m/s åt vänster. Vilken fart har de efter krocken, och åt vilket håll rör de sig?</p>',
     facit([(RMB + ', höger positivt', '$$50\\cdot3{,}0+70\\cdot(-1{,}5)=120\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{45}{120}=0{,}375\\ \\mathrm{m/s}')],
           '0,375 m/s åt höger.'),
     '<p>Välj en positiv riktning. Hans fart får minustecken.</p>', P, svar=(0.375, 'm/s', 2), kg=HOG)
kort('5.731', 'kollisioner', *FA, 'bilens fart före krocken', 2,
     '<p>En bil med massan 1 200 kg kör in i en stillastående bil med massan 900 kg. Bilarna fastnar i varandra och glider iväg med farten 8,0 m/s. Vilken fart hade den första bilen?</p>',
     facit([(RMB, '$$1\\,200\\cdot v=(1\\,200+900)\\cdot8{,}0'), ('Lös ut \\(v\\)', '$$v=\\frac{16\\,800}{1\\,200}=14\\ \\mathrm{m/s}')], '14 m/s.'),
     '<p>Rörelsemängden efter krocken är känd.</p>', P, svar=(14, 'm/s', 2))
kort('5.732', 'kollisioner', *RE, 'kulans fart ur gevärets rekyl', 2,
     '<p>Ett gevär med massan 3,5 kg skjuter iväg en kula med massan 10 g. Geväret får rekylfarten 2,4 m/s. Vilken fart har kulan?</p>',
     facit([(RM0, '$$0{,}010\\cdot v=3{,}5\\cdot2{,}4'), ('Lös ut \\(v\\)', '$$v=\\frac{8{,}4}{0{,}010}=840\\ \\mathrm{m/s}')], '840 m/s.'),
     '<p>Kulan och geväret får lika stora rörelsemängder.</p>', P, svar=(840, 'm/s', 2))
kort('5.733', 'kollisioner', *EL, 'är stöten elastisk', 2,
     '<p>En vagn med massan 1,0 kg och farten 4,0 m/s krockar med en likadan vagn som står stilla. Efter stöten står den första vagnen still och den andra rör sig med farten 4,0 m/s. Är stöten elastisk?</p>',
     facit([(REK + ' före och efter', '$$E_{\\text{före}}=\\frac{1{,}0\\cdot4{,}0^2}{2}=8{,}0\\ \\mathrm J=E_{\\text{efter}}'),
            ('Jämför', 'Rörelseenergin är densamma, så stöten är elastisk.')], 'Ja, rörelseenergin är densamma före och efter.'),
     '<p>Räkna ut den totala rörelseenergin före och efter.</p>', ['begrepp', 'procedur'],
     alt=[A('Ja, rörelseenergin är densamma före och efter', True, 'Rätt. 8,0 J både före och efter.'),
          A('Nej, eftersom den första vagnen stannar', False, 'Det är summan av rörelseenergierna som avgör, inte en enskild vagn.'),
          A('Ja, eftersom rörelsemängden bevaras', False, 'Rörelsemängden bevaras även vid oelastiska stötar.'),
          A('Det går inte att avgöra', False, 'Massorna och farterna räcker för att räkna ut rörelseenergin.')])
kort('5.734', 'kollisioner', *FA, 'gevärskula i en hängande kloss', 3,
     '<p>En gevärskula med massan 8,0 g fastnar i en träkloss med massan 2,0 kg som hänger stilla i ett snöre. Klossen med kulan svänger upp så att den hamnar 12 cm högre. Vilken fart hade kulan?</p>',
     facit([(EPR + ' efter stöten', '$$u=\\sqrt{2\\cdot9{,}82\\cdot0{,}12}\\approx1{,}535\\ \\mathrm{m/s}'),
            (RMB + ' i stöten', '$$v=\\frac{2{,}008\\cdot1{,}535}{0{,}0080}\\approx385\\ \\mathrm{m/s}')], '385 m/s.'),
     '<p>Dela upp förloppet: först stöten, sedan svängningen uppåt.</p>', PL, svar=(2.008 * math.sqrt(2 * G * 0.12) / 0.008, 'm/s', 2))
kort('5.735', 'kollisioner', *EL, 'den andra vagnens fart efter en stöt', 3,
     '<p>En vagn med massan 2,0 kg och farten 3,0 m/s krockar med en stillastående vagn med massan 1,0 kg. Efter stöten rör sig den första vagnen med farten 1,0 m/s i samma riktning som förut. Vilken fart får den andra vagnen?</p>',
     facit([(RMB, '$$2{,}0\\cdot3{,}0=2{,}0\\cdot1{,}0+1{,}0\\cdot u'), ('Lös ut \\(u\\)', '$$u=6{,}0-2{,}0=4{,}0\\ \\mathrm{m/s}')],
           '4,0 m/s. Rörelseenergin är 9,0 J både före och efter, så stöten är elastisk.'),
     '<p>Rörelsemängden före ska vara lika med summan efter.</p>', PL, svar=(4.0, 'm/s', 2))
kort('5.736', 'kollisioner', *FA, 'fisk som slukar en mindre fisk', 3,
     '<p>En gädda med massan 2,0 kg simmar med farten 1,5 m/s åt höger. Den slukar en mört med massan 0,25 kg som simmar mot gäddan med farten 3,0 m/s. Vilken fart har gäddan direkt efteråt?</p>',
     facit([(RMB + ', höger positivt', '$$2{,}0\\cdot1{,}5+0{,}25\\cdot(-3{,}0)=2{,}25\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{2{,}25}{2{,}25}=1{,}0\\ \\mathrm{m/s}')],
           '1,0 m/s åt höger.'),
     '<p>Mörten simmar åt motsatt håll och får minustecken.</p>', PL, svar=(1.0, 'm/s', 2), kg=HOG)
kort('5.737', 'kollisioner', *RE, 'skridskoåkare som skjuter ifrån varandra', 3,
     '<p>Två skridskoåkare med massorna 55 kg och 80 kg står stilla och skjuter ifrån varandra. 2,0 s senare är de 6,0 m från varandra. Vilken fart har den lättare åkaren? Bortse från friktionen.</p>'.replace(
         '2,0 s senare är', 'Efter 2,0 s är'),
     facit([('Farterna tillsammans', '$$v_1+v_2=\\frac{6{,}0}{2{,}0}=3{,}0\\ \\mathrm{m/s}'),
            (RM0, '$$55\\,v_1=80\\,v_2'), ('Lös ut \\(v_1\\)', '$$v_1=3{,}0\\cdot\\frac{80}{135}\\approx1{,}78\\ \\mathrm{m/s}')], '1,78 m/s.'),
     '<p>De glider åt varsitt håll. Hur snabbt ökar avståndet mellan dem?</p>', PL, svar=(3.0 * 80 / 135, 'm/s', 2))

for u in NV.NY:
    u['kap'] = 5
NY = NV.NY


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    arr = json.loads(src[src.index('['):src.rindex(']') + 1])
    ids = {u['id'] for u in arr}
    for u in NY:
        assert u['id'] not in ids, u['id']
    sist = {}
    for u in arr:
        sist[u['omr']] = u['id']
    nl = '\r\n' if '\r\n' in src[:2000] else '\n'
    dec = json.JSONDecoder()
    for omr in ('rorelseenergi', 'kollisioner'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('rorelseenergi', 'kollisioner')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_ENERGI_KOLLISIONER_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
