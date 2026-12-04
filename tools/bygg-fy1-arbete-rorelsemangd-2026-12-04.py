"""Fy1 kapitel 5: nya varierade kort i arbete och rörelsemängd (2026-12-04, omgång 8).

Användaren 2026-12-04: ”fortsätt där” (arbete och rorelsemangd). fysik1-arbete läser det sista ”= tal” i facits
uträkning (utan att ta bort tunna mellanslag i tal, så stora tal skrivs utan mellanslag eller i grundpotensform) och
fysik1-rorelsemangd det första talet efter ”Svar:”. Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py.
Logg: agent/FY1_ARBETE_RORELSEMANGD_2026-12-04.md. python tools/bygg-fy1-arbete-rorelsemangd-2026-12-04.py [--skriv]"""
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
WF = ('Arbete W = F·s', 'arbete__arbete_w_fs')
LY = ('Lägesenergi och lyftarbete', 'arbete__lagesenergi_och_lyftarbete')
KD = ('Arbete ur kraftdiagram', 'arbete__arbete_ur_kraftdiagram')
PM = ('Rörelsemängd p = mv', 'rorelsemangd__rorelsemangdens_belopp')
IM = ('Impuls och medelkraft', 'rorelsemangd__impuls_och_medelkraft')
ARB = 'Arbete: \\(W=Fs\\)'
SNE = 'Arbete av en sned kraft: \\(W=Fs\\cos\\alpha\\)'
LYF = 'Lyftarbete: \\(W=mgh\\)'
FJA = 'Fjäderns energi: \\(E=\\dfrac{kx^2}{2}\\)'
RM = 'Rörelsemängd: \\(p=mv\\)'
IMP = 'Impuls: \\(I=F\\Delta t=\\Delta p\\)'

# ======================== Arbete ========================
kort('5.780', 'arbete', *WF, 'kundvagn som skjuts', 1,
     '<p>Du skjuter en kundvagn 25 m med kraften 40 N i rörelseriktningen. Hur stort arbete uträttar du?</p>',
     facit([(ARB, '$$W=40\\cdot25=1000\\ \\mathrm J')], '1 000 J.'),
     '<p>Kraften är riktad längs förflyttningen.</p>', P, svar=(1000, 'J', 2))
kort('5.781', 'arbete', *LY, 'flyttkartong upp på en hylla', 1,
     '<p>En flyttkartong med massan 15 kg lyfts upp på en hylla 1,8 m över golvet. Hur stort är lyftarbetet?</p>',
     facit([(LYF, '$$W=15\\cdot9{,}82\\cdot1{,}8\\approx265\\ \\mathrm J')], '265 J.'),
     '<p>Lyftkraften är lika stor som tyngden.</p>', P, svar=(15 * G * 1.8, 'J', 2))
kort('5.782', 'arbete', *WF, 'hund som drar en släde', 1,
     '<p>En hund drar en släde 120 m och uträttar arbetet 3 600 J. Hur stor kraft drar hunden med i rörelseriktningen?</p>',
     facit([(ARB + ', lös ut \\(F\\)', '$$F=\\frac{3600}{120}=30\\ \\mathrm N')], '30 N.'),
     '<p>Lös ut kraften ur formeln för arbete.</p>', P, svar=(30, 'N', 2))
kort('5.783', 'arbete', *WF, 'bära en kasse med konstant fart', 1,
     '<p>Du bär en kasse med konstant fart längs ett horisontellt golv. Hur stort arbete uträttar din kraft uppåt på kassen?</p>',
     facit([(SNE, 'Din kraft är riktad uppåt och förflyttningen horisontell, så vinkeln är 90° och \\(\\cos90^\\circ=0\\).')], 'Inget arbete, 0 J.'),
     '<p>Vilken vinkel bildar kraften med förflyttningen?</p>', B,
     alt=[A('Inget arbete, 0 J', True, 'Rätt. Kraften är vinkelrät mot förflyttningen.'),
          A('Kassens tyngd gånger sträckan', False, 'Kraften uppåt flyttar inte kassen i sin egen riktning.'),
          A('Kassens tyngd gånger höjden över golvet', False, 'Höjden ändras inte.'),
          A('Det beror på hur fort du går', False, 'Arbetet är noll oavsett farten.')])
kort('5.784', 'arbete', *WF, 'sträcka ur arbete och kraft', 1,
     '<p>En kraft på 250 N uträttar arbetet 2 000 J när den flyttar en låda i sin egen riktning. Hur långt flyttas lådan?</p>',
     facit([(ARB + ', lös ut \\(s\\)', '$$s=\\frac{2000}{250}=8{,}0\\ \\mathrm m')], '8,0 m.'),
     '<p>Lös ut sträckan.</p>', P, svar=(8.0, 'm', 2))
kort('5.785', 'arbete', *LY, 'blomkruka på en balkong', 1,
     '<p>En blomkruka med massan 2,4 kg står på en balkong 6,5 m över marken. Hur stor lägesenergi har den i förhållande till marken?</p>',
     facit([('Lägesenergi: \\(E_p=mgh\\)', '$$E_p=2{,}4\\cdot9{,}82\\cdot6{,}5\\approx153\\ \\mathrm J')], '153 J.'),
     '<p>Höjden räknas från marken.</p>', P, svar=(2.4 * G * 6.5, 'J', 2))
kort('5.786', 'arbete', *LY, 'hiss med sex personer', 1,
     '<p>En hiss lyfter sex personer med den totala massan 450 kg 20 m uppåt. Hur stort arbete uträttas på personerna?</p>',
     facit([(LYF, '$$W=450\\cdot9{,}82\\cdot20\\approx8{,}84\\cdot10^{4}\\ \\mathrm J')], '88 400 J.'),
     '<p>Det är personernas massa som ska lyftas.</p>', P, svar=(450 * G * 20, 'J', 2))
kort('5.787', 'arbete', *WF, 'pulka som dras med snett rep', 2,
     '<p>Elsa drar en pulka 50 m med kraften 60 N. Repet bildar vinkeln 30° med marken. Hur stort arbete uträttar Elsa?</p>',
     facit([(SNE, '$$W=60\\cdot50\\cdot\\cos30^\\circ\\approx2{,}60\\cdot10^{3}\\ \\mathrm J')], '2 600 J.'),
     '<p>Bara kraftens komposant längs marken uträttar arbete.</p>', P, svar=(60 * 50 * math.cos(math.radians(30)), 'J', 2))
kort('5.788', 'arbete', *WF, 'skjuta en låda med konstant fart', 2,
     '<p>Du skjuter en låda med massan 40 kg 6,0 m över ett golv med konstant fart. Friktionstalet är 0,30. Hur stort arbete uträttar du?</p>',
     facit([('Konstant fart: din kraft är lika stor som friktionen, \\(F=\\mu mg\\)', '$$F=0{,}30\\cdot40\\cdot9{,}82\\approx117{,}8\\ \\mathrm N'),
            (ARB, '$$W=117{,}8\\cdot6{,}0\\approx707\\ \\mathrm J')], '707 J.'),
     '<p>Hur stor kraft behövs för att hålla konstant fart?</p>', P, svar=(0.3 * 40 * G * 6, 'J', 2))
kort('5.789', 'arbete', *KD, 'energi i en hoptryckt fjäder', 2,
     '<p>En fjäder med fjäderkonstanten 800 N/m trycks ihop 5,0 cm. Hur mycket energi lagras i fjädern?</p>',
     facit([(FJA, '$$E=\\frac{800\\cdot0{,}050^2}{2}=1{,}0\\ \\mathrm J')], '1,0 J.'),
     '<p>Gör om centimeter till meter.</p>', P, svar=(1.0, 'J', 2))
kort('5.790', 'arbete', *LY, 'bergsklättrarens lyftarbete', 2,
     '<p>En bergsklättrare med massan 65 kg klättrar uppför en 120 m hög bergvägg. Hur stort lyftarbete uträttar hon?</p>',
     facit([(LYF, '$$W=65\\cdot9{,}82\\cdot120\\approx7{,}66\\cdot10^{4}\\ \\mathrm J')], '76 600 J.'),
     '<p>Hon lyfter sin egen tyngd 120 m.</p>', P, svar=(65 * G * 120, 'J', 2))
kort('5.791', 'arbete', *KD, 'kraft som ökar jämnt', 2,
     '<p>En kraft ökar jämnt från 0 till 40 N medan ett föremål flyttas 0,50 m i kraftens riktning. Hur stort arbete uträttar kraften?</p>',
     facit([('Arbetet är arean under kraft–sträcka-grafen', 'Grafen är en triangel med basen 0,50 m och höjden 40 N.'),
            ('Triangelns area: \\(W=\\dfrac{Fs}{2}\\)', '$$W=\\frac{40\\cdot0{,}50}{2}=10\\ \\mathrm J')], '10 J.'),
     '<p>Rita grafen. Vilken form får området under den?</p>', P, svar=(10, 'J', 2))
kort('5.792', 'arbete', *LY, 'hur högt en kanelbulle räcker', 2,
     '<p>En kanelbulle ger kroppen energin 1,2 MJ. Hur högt skulle en person med massan 70 kg kunna lyfta sig själv med all den energin?</p>',
     facit([(LYF + ', lös ut \\(h\\)', '$$h=\\frac{1{,}2\\cdot10^6}{70\\cdot9{,}82}\\approx1{,}75\\cdot10^{3}\\ \\mathrm m')], 'Ungefär 1 700 m.'),
     '<p>Sätt lyftarbetet lika med energin från bullen.</p>', P, svar=(1.2e6 / (70 * G), 'm', 2))
kort('5.793', 'arbete', *LY, 'tyngdkraftens arbete i en rutschkana', 2,
     '<p>Ett barn med massan 30 kg åker nedför en rutschkana. Kanans topp ligger 2,2 m högre än slutet. Hur stort arbete uträttar tyngdkraften på barnet?</p>',
     facit([('Tyngdkraftens arbete beror bara på höjdskillnaden: \\(W=mgh\\)', '$$W=30\\cdot9{,}82\\cdot2{,}2\\approx648\\ \\mathrm J')], '648 J.'),
     '<p>Kanans form och längd spelar ingen roll.</p>', P, svar=(30 * G * 2.2, 'J', 2))
kort('5.794', 'arbete', *WF, 'dra en låda uppför ett strävt plan', 3,
     '<p>En låda med massan 25 kg dras 4,0 m uppför ett plan som lutar 20° med konstant fart. Dragkraften är parallell med planet och friktionstalet är 0,25. Hur stort arbete uträttar dragkraften?</p>',
     facit([('Dragkraften: \\(F=mg\\sin\\alpha+\\mu mg\\cos\\alpha\\)', '$$F=25\\cdot9{,}82\\cdot(\\sin20^\\circ+0{,}25\\cos20^\\circ)\\approx141{,}6\\ \\mathrm N'),
            (ARB, '$$W=141{,}6\\cdot4{,}0\\approx567\\ \\mathrm J')], '567 J.'),
     '<p>Dragkraften ska övervinna både tyngdkraftens komposant och friktionen.</p>', PL,
     svar=(25 * G * (math.sin(math.radians(20)) + 0.25 * math.cos(math.radians(20))) * 4, 'J', 2))
kort('5.795', 'arbete', *WF, 'bromsarbete för en bil', 3,
     '<p>En bil med massan 1 200 kg bromsar från 20 m/s till stillastående. Hur stort arbete uträttar bromsarna?</p>',
     facit([('Bromsarbetet tar bort rörelseenergin: \\(W=\\dfrac{mv^2}{2}\\)', '$$W=\\frac{1200\\cdot20^2}{2}=2{,}4\\cdot10^{5}\\ \\mathrm J')], '240 000 J.'),
     '<p>Vart tar bilens rörelseenergi vägen?</p>', PL, svar=(240000, 'J', 2))
kort('5.796', 'arbete', *KD, 'arbete mellan två fjäderlägen', 3,
     '<p>En fjäder med fjäderkonstanten 500 N/m är utdragen 4,0 cm. Du drar ut den ytterligare till 10 cm. Hur stort arbete uträttar du?</p>',
     facit([(FJA + ' i båda lägena', '$$W=\\frac{500\\cdot(0{,}10^2-0{,}040^2)}{2}=2{,}1\\ \\mathrm J')], '2,1 J.'),
     '<p>Arbetet är skillnaden i fjäderenergi mellan lägena.</p>', PL, svar=(2.1, 'J', 2))
kort('5.797', 'arbete', *LY, 'kranens verkningsgrad', 3,
     '<p>En kran lyfter en container med massan 1,2 ton 18 m uppåt. Kranens motor förbrukar 300 kJ under lyftet. Hur stor är kranens verkningsgrad?</p>',
     facit([(LYF, '$$W=1200\\cdot9{,}82\\cdot18\\approx2{,}12\\cdot10^5\\ \\mathrm J'),
            ('Verkningsgrad: \\(\\eta=\\dfrac{W_{\\text{nyttig}}}{W_{\\text{tillförd}}}\\)', '$$\\eta=\\frac{2{,}12\\cdot10^5}{3{,}00\\cdot10^5}\\approx70{,}7\\ \\%')], '70,7 %.'),
     '<p>Den nyttiga energin är lyftarbetet.</p>', PL, svar=(1200 * G * 18 / 300000 * 100, '%', 2))

# ======================== Rörelsemängd ========================
kort('5.800', 'rorelsemangd', *PM, 'lastbilens rörelsemängd', 1,
     '<p>En lastbil med massan 9 000 kg kör i 20 m/s. Hur stor rörelsemängd har lastbilen?</p>',
     facit([(RM, '$$p=9\\,000\\cdot20=1{,}8\\cdot10^{5}\\ \\mathrm{kg\\cdot m/s}')], '1,8·10⁵ kg·m/s.'),
     '<p>Multiplicera massan med farten.</p>', P, svar=(180000, 'kg·m/s', 2))
kort('5.801', 'rorelsemangd', *PM, 'fotbollens fart ur rörelsemängden', 1,
     '<p>En fotboll med massan 0,43 kg har rörelsemängden 9,0 kg·m/s. Vilken fart har bollen?</p>',
     facit([(RM + ', lös ut \\(v\\)', '$$v=\\frac{9{,}0}{0{,}43}\\approx20{,}9\\ \\mathrm{m/s}')], '20,9 m/s.'),
     '<p>Dela rörelsemängden med massan.</p>', P, svar=(9 / 0.43, 'm/s', 2))
kort('5.802', 'rorelsemangd', *PM, 'gevärskulans rörelsemängd', 1,
     '<p>En gevärskula med massan 8,0 g har farten 900 m/s. Hur stor rörelsemängd har kulan?</p>',
     facit([(RM, '$$p=0{,}0080\\cdot900=7{,}2\\ \\mathrm{kg\\cdot m/s}')], '7,2 kg·m/s.'),
     '<p>Massan ska vara i kilogram.</p>', P, svar=(7.2, 'kg·m/s', 2))
kort('5.803', 'rorelsemangd', *PM, 'isbjörnens massa', 1,
     '<p>En isbjörn springer med farten 8,0 m/s och har rörelsemängden 3 600 kg·m/s. Vilken massa har isbjörnen?</p>',
     facit([(RM + ', lös ut \\(m\\)', '$$m=\\frac{3\\,600}{8{,}0}=450\\ \\mathrm{kg}')], '450 kg.'),
     '<p>Lös ut massan.</p>', P, svar=(450, 'kg', 2))
kort('5.804', 'rorelsemangd', *IM, 'vagn som får en impuls', 1,
     '<p>En vagn med massan 3,0 kg står stilla. Den får impulsen 12 Ns. Vilken fart får vagnen?</p>',
     facit([(IMP + ', från vila', '$$v=\\frac{12}{3{,}0}=4{,}0\\ \\mathrm{m/s}')], '4,0 m/s.'),
     '<p>Impulsen blir vagnens rörelsemängd.</p>', P, svar=(4.0, 'm/s', 2))
kort('5.805', 'rorelsemangd', *IM, 'impuls ur kraft och tid', 1,
     '<p>En kraft på 25 N verkar på en låda i 0,40 s. Hur stor impuls får lådan?</p>',
     facit([(IMP, '$$I=25\\cdot0{,}40=10\\ \\mathrm{Ns}')], '10 Ns.'),
     '<p>Multiplicera kraften med tiden.</p>', P, svar=(10, 'Ns', 2))
kort('5.806', 'rorelsemangd', *PM, 'samma rörelsemängd men olika massa', 1,
     '<p>Två föremål har lika stor rörelsemängd. Föremål A har dubbelt så stor massa som föremål B. Vad gäller för farterna?</p>',
     facit([(RM, 'Med samma rörelsemängd blir farten mindre om massan är större. Dubbel massa ger halva farten.')], 'A har halva farten jämfört med B.'),
     '<p>Hur måste farten ändras för att \\(mv\\) ska vara densamma?</p>', B,
     alt=[A('A har dubbelt så stor fart som B', False, 'Större massa betyder mindre fart om rörelsemängden är lika.'),
          A('A har halva farten jämfört med B', True, 'Rätt.'),
          A('De har samma fart', False, 'Då skulle A ha dubbelt så stor rörelsemängd.'),
          A('A har en fjärdedel av B:s fart', False, 'Rörelsemängden är proportionell mot farten, inte mot farten i kvadrat.')])
kort('5.807', 'rorelsemangd', *IM, 'tennisboll som fångas', 1,
     '<p>En tennisboll med massan 58 g och farten 40 m/s fångas och stannar. Hur stor impuls får bollen?</p>',
     facit([(IMP, '$$I=\\Delta p=0{,}058\\cdot40=2{,}32\\ \\mathrm{Ns}')], '2,32 Ns.'),
     '<p>Impulsen är ändringen i rörelsemängd.</p>', P, svar=(2.32, 'Ns', 2))
kort('5.808', 'rorelsemangd', *IM, 'krockkudde', 2,
     '<p>En krockkudde bromsar en förare med massan 75 kg från 15 m/s till stillastående på 0,15 s. Hur stor är medelkraften på föraren?</p>',
     facit([(IMP + ', lös ut \\(F\\)', '$$F=\\frac{75\\cdot15}{0{,}15}=7\\,500\\ \\mathrm N')], '7,5·10³ N.'),
     '<p>Längre bromstid ger mindre kraft för samma ändring i rörelsemängd.</p>', P, svar=(7500, 'N', 2))
kort('5.809', 'rorelsemangd', *IM, 'golfslag', 2,
     '<p>En golfboll med massan 46 g ligger stilla. Efter ett slag som varar 0,50 ms har den farten 70 m/s. Hur stor är medelkraften från klubban?</p>',
     facit([(IMP + ', lös ut \\(F\\)', '$$F=\\frac{0{,}046\\cdot70}{0{,}00050}=6\\,440\\ \\mathrm N')], '6,44·10³ N.'),
     '<p>0,50 ms är 0,00050 s.</p>', P, svar=(6440, 'N', 2))
kort('5.810', 'rorelsemangd', *IM, 'boll som studsar mot en vägg', 2,
     '<p>En boll med massan 0,60 kg kastas mot en vägg med farten 10 m/s och studsar rakt tillbaka med farten 8,0 m/s. Hur stor impuls får bollen?</p>',
     facit([(IMP + ', ut från väggen positivt', '$$I=0{,}60\\cdot8{,}0-0{,}60\\cdot(-10)=10{,}8\\ \\mathrm{Ns}')], '10,8 Ns, riktad ut från väggen.'),
     '<p>Hastigheten byter riktning. Tänk på tecknen.</p>', PL, svar=(10.8, 'Ns', 2), kg='Riktningen ut från väggen räknas som positiv.')
kort('5.811', 'rorelsemangd', *IM, 'tåg som saktar in', 2,
     '<p>Ett tåg med massan 400 ton saktar in från 25 m/s till 15 m/s på 50 s. Hur stor är den bromsande medelkraften?</p>',
     facit([(IMP + ', lös ut \\(F\\)', '$$F=\\frac{400\\,000\\cdot(25-15)}{50}=80\\,000\\ \\mathrm N')], '8,0·10⁴ N.'),
     '<p>Räkna ut ändringen i rörelsemängd.</p>', P, svar=(80000, 'N', 2))
kort('5.812', 'rorelsemangd', *IM, 'ny fart efter en knuff', 2,
     '<p>En vagn med massan 2,0 kg rullar med farten 1,5 m/s. Den knuffas med kraften 4,0 N i rörelseriktningen i 0,50 s. Vilken fart får vagnen?</p>',
     facit([(IMP, '$$\\Delta p=4{,}0\\cdot0{,}50=2{,}0\\ \\mathrm{Ns}'), ('Den nya farten', '$$v=1{,}5+\\frac{2{,}0}{2{,}0}=2{,}5\\ \\mathrm{m/s}')], '2,5 m/s.'),
     '<p>Impulsen ändrar rörelsemängden, inte farten direkt.</p>', P, svar=(2.5, 'm/s', 2))
kort('5.813', 'rorelsemangd', *IM, 'tid för att ge en bil fart', 2,
     '<p>En bil med massan 1 200 kg står stilla. Hur länge måste den resulterande kraften 300 N verka för att bilen ska få farten 5,0 m/s?</p>',
     facit([(IMP + ', lös ut \\(\\Delta t\\)', '$$\\Delta t=\\frac{1\\,200\\cdot5{,}0}{300}=20\\ \\mathrm s')], '20 s.'),
     '<p>Vilken rörelsemängd ska bilen få?</p>', P, svar=(20, 's', 2))
kort('5.814', 'rorelsemangd', *IM, 'landning efter ett hopp', 3,
     '<p>En person med massan 70 kg hoppar ned från en mur som är 1,25 m hög. När personen landar böjer hon knäna, och inbromsningen tar 0,25 s. Hur stor är medelkraften från marken?</p>',
     facit([('Farten vid landningen: \\(v=\\sqrt{2gh}\\)', '$$v=\\sqrt{2\\cdot9{,}82\\cdot1{,}25}\\approx4{,}95\\ \\mathrm{m/s}'),
            (IMP + ' med tyngden, uppåt positivt: \\((F-mg)\\Delta t=mv\\)', '$$F=70\\cdot\\left(\\frac{4{,}95}{0{,}25}+9{,}82\\right)\\approx2\\,075\\ \\mathrm N')],
           '2,07·10³ N.'),
     '<p>Marken ska både bromsa personen och bära tyngden.</p>', PL, svar=(70 * (math.sqrt(2 * G * 1.25) / 0.25 + G), 'N', 2))
kort('5.815', 'rorelsemangd', *IM, 'ägg som landar på en kudde', 3,
     '<p>Ett ägg med massan 60 g släpps från höjden 1,0 m och landar på en kudde. Kudden bromsar ägget på 0,10 s. Hur stor är medelkraften från kudden?</p>',
     facit([('Farten vid landningen: \\(v=\\sqrt{2gh}\\)', '$$v=\\sqrt{2\\cdot9{,}82\\cdot1{,}0}\\approx4{,}43\\ \\mathrm{m/s}'),
            (IMP + ' med tyngden: \\((F-mg)\\Delta t=mv\\)', '$$F=0{,}060\\cdot\\left(\\frac{4{,}43}{0{,}10}+9{,}82\\right)\\approx3{,}25\\ \\mathrm N')],
           '3,25 N.'),
     '<p>Glöm inte att kudden också bär äggets tyngd under inbromsningen.</p>', PL, svar=(0.06 * (math.sqrt(2 * G) / 0.1 + G), 'N', 2))
kort('5.816', 'rorelsemangd', *IM, 'raketmotorns dragkraft', 3,
     '<p>En raketmotor stöter ut 12 kg gas varje sekund. Gasen får farten 2 500 m/s i förhållande till raketen. Hur stor kraft ger gasen på raketen?</p>',
     facit([(IMP + ' för gasen under en sekund', '$$F=\\frac{\\Delta p}{\\Delta t}=\\frac{12\\cdot2\\,500}{1{,}0}=30\\,000\\ \\mathrm N'),
            ('Newtons tredje lag', 'Gasen trycker raketen framåt med lika stor kraft.')], '3,0·10⁴ N.'),
     '<p>Hur stor rörelsemängd får gasen varje sekund?</p>', PL, svar=(30000, 'N', 2))
kort('5.817', 'rorelsemangd', *IM, 'hagel mot ett tak', 3,
     '<p>Under en hagelskur träffar 500 hagelkorn ett tak varje sekund. Varje korn har massan 2,0 g och farten 8,0 m/s, och de stannar när de träffar. Hur stor medelkraft ger haglet på taket?</p>',
     facit([('Rörelsemängd per korn', '$$p=0{,}0020\\cdot8{,}0=0{,}016\\ \\mathrm{kg\\cdot m/s}'),
            (IMP + ' under en sekund', '$$F=\\frac{500\\cdot0{,}016}{1{,}0}=8{,}0\\ \\mathrm N')], '8,0 N.'),
     '<p>Hur mycket rörelsemängd tar taket emot varje sekund?</p>', PL, svar=(8.0, 'N', 2))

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
    for omr in ('arbete', 'rorelsemangd'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('arbete', 'rorelsemangd')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_ARBETE_RORELSEMANGD_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
