"""Fy1 kapitel 5: nya varierade kort i blandat_energi och effekt (2026-12-04, omgång 7).

Användaren 2026-12-04: ”fortsätt”. blandat_energi hade bara 8 kort på nivå 1. fysik1-blandat-energi läser det första
talet efter ”Svar:” och fysik1-effekt det sista ”= tal” i facits uträkning; båda visar svaret med tre värdesiffror.
Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_BLANDAT_ENERGI_EFFEKT_2026-12-04.md.
python tools/bygg-fy1-blandat-energi-effekt-2026-12-04.py [--skriv]"""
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
BE = ('Blandat – energi och rörelsemängd', 'blandat_energi__energi_och_rorelsemangd')
PW = ('Effekt P = W/t', 'effekt__effekt_p_w_t')
PV = ('Effekt och fart (P = F·v)', 'effekt__effekt_och_fart_p_fv')
VG = ('Verkningsgrad', 'effekt__verkningsgrad')
KW = ('Energi i kWh och vardagen', 'effekt__energi_i_kwh_och_vardagen')
RM = 'Rörelsemängd: \\(p=mv\\)'
REK = 'Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)'
LAG = 'Lägesenergi: \\(E_p=mgh\\)'
EFF = 'Effekt: \\(P=\\dfrac{W}{t}\\)'
PFV = 'Effekt vid konstant fart: \\(P=Fv\\)'
ETA = 'Verkningsgrad: \\(\\eta=\\dfrac{P_{\\text{nyttig}}}{P_{\\text{tillförd}}}\\)'
IMP = 'Impuls: \\(I=F\\Delta t=\\Delta p\\)'
RMB = 'Rörelsemängden bevaras: \\(m_1v_1+m_2v_2=m_1u_1+m_2u_2\\)'
HOG = 'Höger räknas som positiv riktning.'
VATTEN = 'Vattnets densitet är 1 000 kg/m³.'

# ======================== Blandat energi och rörelsemängd ========================
kort('5.740', 'blandat_energi', *BE, 'rörelsemängd för en curlingsten', 1,
     '<p>Lisa släpper en curlingsten med massan 20 kg när den glider med farten 0,20 m/s. Hur stor rörelsemängd har stenen?</p>',
     facit([(RM, '$$p=20\\cdot0{,}20=4{,}0\\ \\mathrm{kg\\cdot m/s}')], '4,0 kg·m/s.'),
     '<p>Multiplicera massan med farten.</p>', P, svar=(4.0, 'kg·m/s', 2))
kort('5.741', 'blandat_energi', *BE, 'fart ur rörelsemängd', 1,
     '<p>En cyklist med cykel har massan 80 kg och rörelsemängden 400 kg·m/s. Vilken fart har cyklisten?</p>',
     facit([(RM + ', lös ut \\(v\\)', '$$v=\\frac{400}{80}=5{,}0\\ \\mathrm{m/s}')], '5,0 m/s.'),
     '<p>Dela rörelsemängden med massan.</p>', P, svar=(5.0, 'm/s', 2))
kort('5.742', 'blandat_energi', *BE, 'lyftkranens effekt', 1,
     '<p>En lyftkran lyfter en last med massan 500 kg 12 m rakt uppåt på 20 s. Hur stor effekt utvecklar kranen?</p>',
     facit([(LAG, '$$W=500\\cdot9{,}82\\cdot12=58\\,920\\ \\mathrm J'), (EFF, '$$P=\\frac{58\\,920}{20}=2\\,946\\ \\mathrm W')], '2 950 W.'),
     '<p>Arbetet är lika med ökningen av lägesenergin.</p>', P, svar=(500 * G * 12 / 20, 'W', 2))
kort('5.743', 'blandat_energi', *BE, 'impuls när en boll fångas', 1,
     '<p>En boll med massan 0,20 kg och farten 15 m/s fångas och stannar i handen. Hur stor impuls får bollen?</p>',
     facit([(IMP, '$$I=\\Delta p=0{,}20\\cdot15=3{,}0\\ \\mathrm{Ns}')], '3,0 Ns.'),
     '<p>Impulsen är ändringen i rörelsemängd.</p>', P, svar=(3.0, 'Ns', 2))
kort('5.744', 'blandat_energi', *BE, 'vektor eller skalär', 1,
     '<p>Vilken av storheterna har en riktning?</p>',
     facit([('Rörelsemängd: \\(\\vec p=m\\vec v\\)', 'Rörelsemängden har samma riktning som hastigheten. Energi, effekt och massa har ingen riktning.')], 'Rörelsemängd.'),
     '<p>Vilken av storheterna innehåller hastigheten och inte bara farten?</p>', B,
     alt=[A('Rörelseenergi', False, 'Rörelseenergi har ingen riktning.'),
          A('Effekt', False, 'Effekt har ingen riktning.'),
          A('Rörelsemängd', True, 'Rätt. Den har samma riktning som hastigheten.'),
          A('Massa', False, 'Massa har ingen riktning.')])
kort('5.745', 'blandat_energi', *BE, 'äpple som faller', 1,
     '<p>Ett äpple med massan 0,15 kg faller 2,0 m från en gren. Vilken fart har det när det når marken? Bortse från luftmotståndet.</p>',
     facit([('Energiprincipen: \\(mgh=\\dfrac{mv^2}{2}\\)', '$$v=\\sqrt{2\\cdot9{,}82\\cdot2{,}0}\\approx6{,}27\\ \\mathrm{m/s}')], '6,27 m/s.'),
     '<p>Massan tar ut sig.</p>', P, svar=(math.sqrt(2 * G * 2), 'm/s', 2))
kort('5.746', 'blandat_energi', *BE, 'energi från en vattenkokare', 1,
     '<p>En vattenkokare med effekten 2 000 W är påslagen i 3,0 minuter. Hur mycket energi omvandlar den?</p>',
     facit([(EFF + ', lös ut \\(W\\)', '$$W=2\\,000\\cdot180=360\\,000\\ \\mathrm J')], '360 000 J.'),
     '<p>Tiden ska vara i sekunder.</p>', P, svar=(360000, 'J', 2))
kort('5.747', 'blandat_energi', *BE, 'bilens fart ur rörelseenergin', 1,
     '<p>En bil med massan 1 100 kg har rörelseenergin 220 kJ. Vilken fart har bilen?</p>',
     facit([(REK + ', lös ut \\(v\\)', '$$v=\\sqrt{\\frac{2\\cdot220\\,000}{1\\,100}}=20\\ \\mathrm{m/s}')], '20 m/s.'),
     '<p>Gör om kJ till J.</p>', P, svar=(20, 'm/s', 2))
kort('5.748', 'blandat_energi', *BE, 'klubbans medelkraft på en puck', 2,
     '<p>En hockeypuck med massan 0,16 kg ligger stilla. Ett slag ger den farten 30 m/s, och klubban är i kontakt med pucken i 0,012 s. Hur stor är medelkraften från klubban?</p>',
     facit([(IMP + ', lös ut \\(F\\)', '$$F=\\frac{0{,}16\\cdot30}{0{,}012}=400\\ \\mathrm N')], '400 N.'),
     '<p>Impulsen är kraft gånger tid och lika med ändringen i rörelsemängd.</p>', P, svar=(400, 'N', 2))
kort('5.749', 'blandat_energi', *BE, 'impuls när en boll studsar', 2,
     '<p>En boll med massan 0,40 kg träffar en vägg med farten 6,0 m/s och studsar rakt tillbaka med farten 4,0 m/s. Hur stor är impulsen från väggen?</p>',
     facit([(IMP + ', med riktning in mot väggen negativ', '$$I=0{,}40\\cdot4{,}0-0{,}40\\cdot(-6{,}0)=4{,}0\\ \\mathrm{Ns}')], '4,0 Ns.'),
     '<p>Hastigheten byter riktning. Ändringen blir summan av farterna gånger massan.</p>', PL, svar=(4.0, 'Ns', 2))
kort('5.750', 'blandat_energi', *BE, 'energiförlust när en boll studsar', 2,
     '<p>En boll med massan 0,30 kg släpps från höjden 1,8 m och studsar upp till 1,2 m. Hur mycket energi har omvandlats till värme och ljud?</p>',
     facit([(LAG + ' före och efter', '$$\\Delta E=0{,}30\\cdot9{,}82\\cdot(1{,}8-1{,}2)\\approx1{,}77\\ \\mathrm J')], '1,77 J.'),
     '<p>Jämför lägesenergin i de två vändlägena.</p>', P, svar=(0.3 * G * 0.6, 'J', 2))
kort('5.751', 'blandat_energi', *BE, 'hissmotorns effekt', 2,
     '<p>En motor lyfter en hiss med massan 650 kg med den konstanta farten 1,5 m/s. Hur stor effekt utvecklar motorn? Bortse från förluster.</p>',
     facit([(PFV + ' med \\(F=mg\\)', '$$P=650\\cdot9{,}82\\cdot1{,}5\\approx9\\,574\\ \\mathrm W')], '9 570 W.'),
     '<p>Vid konstant fart är dragkraften lika stor som tyngden.</p>', P, svar=(650 * G * 1.5, 'W', 2))
kort('5.752', 'blandat_energi', *BE, 'andel energi som försvinner i en stöt', 2,
     '<p>En vagn med massan 2,0 kg och farten 3,0 m/s krockar med en stillastående vagn med massan 1,0 kg. Vagnarna fastnar i varandra. Hur många procent av rörelseenergin försvinner?</p>',
     facit([(RMB, '$$u=\\frac{2{,}0\\cdot3{,}0}{3{,}0}=2{,}0\\ \\mathrm{m/s}'),
            (REK + ' före och efter', '$$E_1=\\frac{2{,}0\\cdot3{,}0^2}{2}=9{,}0\\ \\mathrm J,\\quad E_2=\\frac{3{,}0\\cdot2{,}0^2}{2}=6{,}0\\ \\mathrm J'),
            ('Andelen som försvinner', '$$\\frac{9{,}0-6{,}0}{9{,}0}\\approx0{,}333=33{,}3\\ \\%')], '33,3 %.'),
     '<p>Räkna först ut farten efter stöten med rörelsemängden.</p>', PL, svar=(100 / 3, '%', 2))
kort('5.753', 'blandat_energi', *BE, 'kula som går igenom en kloss', 3,
     '<p>En kula med massan 10 g och farten 500 m/s går rakt igenom en träkloss med massan 1,0 kg som ligger stilla på is. Kulan kommer ut med farten 200 m/s. Vilken fart får klossen?</p>',
     facit([(RMB, '$$0{,}010\\cdot500=0{,}010\\cdot200+1{,}0\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{5{,}0-2{,}0}{1{,}0}=3{,}0\\ \\mathrm{m/s}')], '3,0 m/s.'),
     '<p>Kulan och klossen rör sig inte tillsammans efteråt.</p>', PL, svar=(3.0, 'm/s', 2))
kort('5.754', 'blandat_energi', *BE, 'kortaste tid att accelerera med given effekt', 3,
     '<p>En bil med massan 1 200 kg har den nyttiga motoreffekten 30 kW. Hur lång tid tar det minst för bilen att nå 20 m/s från stillastående? Bortse från förluster.</p>',
     facit([(REK, '$$E_k=\\frac{1\\,200\\cdot20^2}{2}=240\\,000\\ \\mathrm J'), (EFF + ', lös ut \\(t\\)', '$$t=\\frac{240\\,000}{30\\,000}=8{,}0\\ \\mathrm s')],
           '8,0 s.'),
     '<p>Hur mycket rörelseenergi ska motorn ge bilen?</p>', PL, svar=(8.0, 's', 2))
kort('5.755', 'blandat_energi', *BE, 'elastisk stöt där vagnen studsar tillbaka', 3,
     '<p>En vagn med massan 1,0 kg och farten 6,0 m/s åt höger krockar elastiskt med en stillastående vagn med massan 3,0 kg. Efter stöten rör sig den lätta vagnen med farten 3,0 m/s åt vänster. Vilken fart får den tunga vagnen?</p>',
     facit([(RMB + ', höger positivt', '$$1{,}0\\cdot6{,}0=1{,}0\\cdot(-3{,}0)+3{,}0\\cdot u'), ('Lös ut \\(u\\)', '$$u=\\frac{9{,}0}{3{,}0}=3{,}0\\ \\mathrm{m/s}'),
            ('Kontroll av rörelseenergin', '$$18\\ \\mathrm J=4{,}5\\ \\mathrm J+13{,}5\\ \\mathrm J')], '3,0 m/s åt höger.'),
     '<p>Den lätta vagnens fart efter stöten får minustecken.</p>', PL, svar=(3.0, 'm/s', 2), kg=HOG)

# ======================== Effekt ========================
kort('5.760', 'effekt', *PW, 'elsparkcykelns motor', 1,
     '<p>Motorn i en elsparkcykel uträttar arbetet 18 kJ på 60 s. Hur stor effekt har motorn?</p>',
     facit([(EFF, '$$P=\\frac{18\\,000}{60}=300\\ \\mathrm W')], '300 W.'),
     '<p>Gör om kJ till J.</p>', P, svar=(300, 'W', 2))
kort('5.761', 'effekt', *KW, 'energi för en LED-lampa', 1,
     '<p>En LED-lampa med effekten 9,0 W lyser i 5,0 timmar. Hur mycket energi använder den, i kWh?</p>',
     facit([(EFF + ', lös ut \\(W\\)', '$$W=0{,}0090\\ \\mathrm{kW}\\cdot5{,}0\\ \\mathrm h=0{,}045\\ \\mathrm{kWh}')], '0,045 kWh.'),
     '<p>Räkna med effekten i kW och tiden i timmar.</p>', P, svar=(0.045, 'kWh', 2))
kort('5.762', 'effekt', *PW, 'tid för en motor', 1,
     '<p>Hur lång tid tar det för en motor med effekten 1,5 kW att uträtta arbetet 45 kJ?</p>',
     facit([(EFF + ', lös ut \\(t\\)', '$$t=\\frac{45\\,000}{1\\,500}=30\\ \\mathrm s')], '30 s.'),
     '<p>Lös ut tiden ur formeln för effekt.</p>', P, svar=(30, 's', 2))
kort('5.763', 'effekt', *KW, 'dammsugare under en vecka', 1,
     '<p>En dammsugare med effekten 1 200 W används 40 minuter i veckan. Hur mycket energi använder den per vecka, i kWh?</p>',
     facit([(EFF + ', lös ut \\(W\\)', '$$W=1{,}2\\ \\mathrm{kW}\\cdot\\frac{40}{60}\\ \\mathrm h=0{,}80\\ \\mathrm{kWh}')], '0,80 kWh.'),
     '<p>40 minuter är två tredjedelar av en timme.</p>', P, svar=(0.8, 'kWh', 2))
kort('5.764', 'effekt', *VG, 'motorns verkningsgrad', 1,
     '<p>En elmotor tillförs effekten 2,5 kW och ger den nyttiga effekten 2,0 kW. Hur stor är verkningsgraden?</p>',
     facit([(ETA, '$$\\eta=\\frac{2{,}0}{2{,}5}=0{,}80=80\\ \\%')], '80 %.'),
     '<p>Dela den nyttiga effekten med den tillförda.</p>', P, svar=(80, '%', 2))
kort('5.765', 'effekt', *PV, 'bil med konstant fart', 1,
     '<p>En bil kör med den konstanta farten 25 m/s. Den drivande kraften är 600 N. Hur stor effekt utvecklar motorn?</p>',
     facit([(PFV, '$$P=600\\cdot25=1{,}5\\cdot10^{4}\\ \\mathrm W')], '15 000 W.'),
     '<p>Multiplicera kraften med farten.</p>', P, svar=(15000, 'W', 2))
kort('5.766', 'effekt', *PW, 'vad effekt betyder', 1,
     '<p>Vad menas med effekt?</p>',
     facit([(EFF, 'Effekt är hur mycket arbete som uträttas, eller hur mycket energi som omvandlas, per sekund.')], 'Energi per tidsenhet.'),
     '<p>Titta på enheten watt: 1 W = 1 J/s.</p>', B,
     alt=[A('Hur stor kraft något kan ge', False, 'Kraft mäts i newton. Effekt mäts i watt.'),
          A('Energi per tidsenhet', True, 'Rätt. 1 W = 1 J/s.'),
          A('Hur mycket energi något har totalt', False, 'Det är energi, inte effekt.'),
          A('Arbete gånger tid', False, 'Effekt är arbete delat med tid.')])
kort('5.767', 'effekt', *PW, 'byggkranens effekt', 2,
     '<p>En byggkran lyfter en betongbalk med massan 800 kg 15 m rakt uppåt på 25 s. Hur stor effekt utvecklar kranen? Bortse från förluster.</p>',
     facit([(LAG, '$$W=800\\cdot9{,}82\\cdot15=117\\,840\\ \\mathrm J'), (EFF, '$$P=\\frac{117\\,840}{25}\\approx4{,}71\\cdot10^{3}\\ \\mathrm W')], '4 710 W.'),
     '<p>Arbetet är lika med ökningen av lägesenergin.</p>', P, svar=(800 * G * 15 / 25, 'W', 2))
kort('5.768', 'effekt', *VG, 'tillförd effekt till en elmotor', 2,
     '<p>En elmotor med verkningsgraden 75 % lyfter en låda med massan 40 kg 6,0 m på 8,0 s. Hur stor effekt tillförs motorn?</p>',
     facit([('Nyttig effekt: \\(P=\\dfrac{mgh}{t}\\)', '$$P_{\\text{nyttig}}=\\frac{40\\cdot9{,}82\\cdot6{,}0}{8{,}0}\\approx294{,}6\\ \\mathrm W'),
            (ETA + ', lös ut den tillförda', '$$P_{\\text{tillförd}}=\\frac{294{,}6}{0{,}75}\\approx393\\ \\mathrm W')], '393 W.'),
     '<p>Den tillförda effekten är större än den nyttiga.</p>', P, svar=(40 * G * 6 / 8 / 0.75, 'W', 2))
kort('5.769', 'effekt', *KW, 'vad bastun kostar', 2,
     '<p>En elbastu med effekten 6,0 kW är på i 2,5 timmar. Elpriset är 1,80 kr/kWh. Vad kostar bastubadet?</p>',
     facit([(EFF + ', lös ut \\(W\\)', '$$W=6{,}0\\cdot2{,}5=15\\ \\mathrm{kWh}'), ('Kostnaden', '$$15\\cdot1{,}80=27\\ \\mathrm{kr}')], '27 kr.'),
     '<p>Räkna ut energin i kWh först.</p>', P, svar=(27, 'kr', 2))
kort('5.770', 'effekt', *PW, 'springa uppför en trappa', 2,
     '<p>Ida har massan 52 kg och springer uppför en trappa med höjden 4,5 m på 3,0 s. Hur stor effekt utvecklar hon för att lyfta sig själv?</p>',
     facit([(LAG, '$$W=52\\cdot9{,}82\\cdot4{,}5\\approx2\\,298\\ \\mathrm J'), (EFF, '$$P=\\frac{2\\,298}{3{,}0}\\approx766\\ \\mathrm W')], '766 W.'),
     '<p>Det är höjden, inte trappans längd, som avgör lägesenergin.</p>', P, svar=(52 * G * 4.5 / 3, 'W', 2))
kort('5.771', 'effekt', *PV, 'motstånd för en cyklist', 2,
     '<p>En cyklist håller den konstanta farten 9,0 m/s med effekten 180 W. Hur stora är motståndskrafterna tillsammans?</p>',
     facit([(PFV + ', lös ut \\(F\\)', '$$F=\\frac{180}{9{,}0}=20\\ \\mathrm N')], '20 N.'),
     '<p>Vid konstant fart är drivkraften lika stor som motståndet.</p>', P, svar=(20, 'N', 2))
kort('5.772', 'effekt', *PV, 'hissens fart ur motoreffekten', 2,
     '<p>En hiss med massan 500 kg drivs av en motor med effekten 12 kW. Vilken fart kan hissen högst ha uppåt med konstant fart? Bortse från förluster.</p>',
     facit([(PFV + ' med \\(F=mg\\), lös ut \\(v\\)', '$$v=\\frac{12\\,000}{500\\cdot9{,}82}\\approx2{,}44\\ \\mathrm{m/s}')], '2,44 m/s.'),
     '<p>Dragkraften är lika stor som tyngden.</p>', P, svar=(12000 / (500 * G), 'm/s', 2))
kort('5.773', 'effekt', *VG, 'vattenkraftverk', 3,
     '<p>I ett vattenkraftverk faller 120 m³ vatten per sekund 40 m ned genom turbinerna. Verkningsgraden är 90 %. Hur stor elektrisk effekt ger kraftverket?</p>',
     facit([('Massan som faller varje sekund', '$$m=120\\cdot1\\,000=1{,}2\\cdot10^5\\ \\mathrm{kg}'),
            (LAG + ' per sekund', '$$P_{\\text{tillförd}}=1{,}2\\cdot10^5\\cdot9{,}82\\cdot40\\approx4{,}71\\cdot10^{7}\\ \\mathrm W'),
            (ETA, '$$P=0{,}90\\cdot4{,}71\\cdot10^{7}\\approx4{,}24\\cdot10^{7}\\ \\mathrm W')], '\\(4{,}24\\cdot10^{7}\\) W, alltså 42 MW.'),
     '<p>Hur mycket lägesenergi förlorar vattnet varje sekund?</p>', PL, svar=(120000 * G * 40 * 0.9, 'W', 2), kg=VATTEN)
kort('5.774', 'effekt', *PV, 'bil uppför en backe', 3,
     '<p>En bil med massan 1 300 kg kör uppför en backe som lutar 5,0° med den konstanta farten 20 m/s. Motståndskrafterna är tillsammans 500 N. Hur stor effekt utvecklar motorn?</p>',
     facit([('Drivkraften: \\(F=mg\\sin\\alpha+F_m\\)', '$$F=1\\,300\\cdot9{,}82\\cdot\\sin5{,}0^\\circ+500\\approx1\\,613\\ \\mathrm N'),
            (PFV, '$$P=1\\,613\\cdot20\\approx3{,}23\\cdot10^{4}\\ \\mathrm W')], '32 300 W, alltså 32 kW.'),
     '<p>Motorn ska övervinna både tyngdkraftens komposant längs backen och motståndet.</p>', PL,
     svar=((1300 * G * math.sin(math.radians(5)) + 500) * 20, 'W', 2))
kort('5.775', 'effekt', *VG, 'pumpens flöde', 3,
     '<p>En pump lyfter vatten 8,0 m upp till en tank. Pumpen tillförs effekten 1,2 kW och har verkningsgraden 60 %. Hur många liter vatten pumpas upp varje minut?</p>',
     facit([(ETA, '$$P_{\\text{nyttig}}=0{,}60\\cdot1\\,200=720\\ \\mathrm W'),
            ('Massa per sekund: \\(P=\\dfrac{mgh}{t}\\)', '$$\\frac{m}{t}=\\frac{720}{9{,}82\\cdot8{,}0}\\approx9{,}17\\ \\mathrm{kg/s}'),
            ('Per minut, 1 kg vatten är 1 liter', '$$9{,}17\\cdot60\\approx550\\ \\text{liter}')], 'Ungefär 550 liter.'),
     '<p>Hur stor massa kan den nyttiga effekten lyfta 8,0 m varje sekund?</p>', PL, svar=(720 / (G * 8) * 60, 'liter', 2), kg=VATTEN)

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
    for omr in ('blandat_energi', 'effekt'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('blandat_energi', 'effekt')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_BLANDAT_ENERGI_EFFEKT_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
