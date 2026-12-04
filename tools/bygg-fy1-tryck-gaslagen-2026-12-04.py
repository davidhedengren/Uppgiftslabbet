"""Fy1 kapitel 6: nya varierade kort i tryck och gaslagen (2026-12-04, omgång 11).

Användaren 2026-12-04: ”fortsätt”. tryck hade 28 kort på nivå 1. fysik1-gaslagen jämför rättSvar exakt med en beräkning
där 0 °C = 273,15 K och rättSvar273 med 273 K (Kunskapsgymmet godtar båda), så kort med °C får rättSvar273 när svaret
skiljer sig. Alla tryck i gaslagarna är absoluta. Svaren lagras oavrundade. Hjälpfunktionerna kommer från
bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_TRYCK_GASLAGEN_2026-12-04.md.
python tools/bygg-fy1-tryck-gaslagen-2026-12-04.py [--skriv]"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
facit, A, svg, mark, lada, pil, etikett = NV.facit, NV.A, NV.svg, NV.mark, NV.lada, NV.pil, NV.etikett
G = 9.82
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
TP = ('Tryck p = F/A', 'tryck__tryck_kraft_och_area')
HY = ('Hydraulik', 'tryck__hydraulik')
BO = ('Boyles lag', 'gaslagen__boyles_lag')
PVT = ('Tryck, volym och temperatur', 'gaslagen__tryck_volym_och_temperatur')
KG = ('Allmänna gaslagen', 'gaslagen__kombinerade_gaslagen')
TRK = 'Tryck: \\(p=\\dfrac{F}{A}\\)'
HYD = 'Samma tryck i hela vätskan: \\(\\dfrac{F_1}{A_1}=\\dfrac{F_2}{A_2}\\)'
BOY = 'Boyles lag: \\(p_1V_1=p_2V_2\\)'
VT = 'Konstant tryck: \\(\\dfrac{V_1}{T_1}=\\dfrac{V_2}{T_2}\\)'
PT = 'Konstant volym: \\(\\dfrac{p_1}{T_1}=\\dfrac{p_2}{T_2}\\)'
ALL = 'Allmänna gaslagen: \\(\\dfrac{p_1V_1}{T_1}=\\dfrac{p_2V_2}{T_2}\\)'


def kort(id_, omr, familj, nyckel, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None, r273=None):
    NV.kort(id_, omr, familj, nyckel, typ, tn, t, s, h, formaga, svar=svar, alt=alt, kg=kg)
    u = NV.NY[-1]
    u['kap'] = 6
    if svar:
        u['rättSvar'] = svar[0] if svar[1] is not None or not float(svar[0]).is_integer() else int(svar[0])
        if r273 is not None and abs(r273 - svar[0]) > 1e-12 * max(1, abs(svar[0])):
            u['rättSvar273'] = r273


def fig_hydraulik():
    inre = '<path d="M60,80 L60,170 L380,170 L380,60 L300,60 L300,150 L120,150 L120,80" fill="#cfe3f3" stroke="#203746" stroke-width="1.6"/>'
    inre += '<rect x="62" y="70" width="56" height="12" fill="#8a96a3" stroke="#203746" stroke-width="1.2"/>'
    inre += '<rect x="302" y="48" width="76" height="14" fill="#8a96a3" stroke="#203746" stroke-width="1.2"/>'
    inre += pil(90, 20, 90, 66) + etikett(130, 30, '150 N', anchor='start')
    inre += etikett(90, 112, '4,0 cm²', stl=12) + etikett(340, 112, '400 cm²', stl=12)
    return svg(440, 190, inre, 'En hydraulisk lyft. Den lilla kolven har arean 4,0 cm² och trycks ned med 150 N. Den stora kolven har arean 400 cm².')


# ======================== Tryck ========================
kort('6.740', 'tryck', *TP, 'elefant på fyra fötter', 1,
     '<p>En elefant med massan 5 400 kg står på alla fyra fötterna. Varje fot har kontaktytan 0,10 m² mot marken. Hur stort tryck ger elefanten mot marken?</p>',
     facit([(TRK, '$$p=\\frac{5\\,400\\cdot9{,}82}{4\\cdot0{,}10}\\approx133\\,000\\ \\mathrm{Pa}')], '133 000 Pa, alltså ungefär 133 kPa.'),
     '<p>Kraften är elefantens tyngd. Arean är alla fyra fötterna tillsammans.</p>', P, svar=(5400 * G / 0.4, 'Pa', 2))
kort('6.741', 'tryck', *TP, 'tryck under en knivegg', 1,
     '<p>Du trycker en kniv mot en tomat med kraften 40 N. Eggens kontaktyta är 0,20 mm². Hur stort tryck ger eggen?</p>',
     facit([('Gör om arean', '$$0{,}20\\ \\mathrm{mm^2}=0{,}20\\cdot10^{-6}\\ \\mathrm{m^2}'), (TRK, '$$p=\\frac{40}{0{,}20\\cdot10^{-6}}=2{,}0\\cdot10^{8}\\ \\mathrm{Pa}')],
           '\\(2{,}0\\cdot10^{8}\\) Pa.'),
     '<p>1 mm² är \\(10^{-6}\\) m².</p>', P, svar=(2.0e8, 'Pa', 2))
kort('6.742', 'tryck', *TP, 'kraft på ett fönster', 1,
     '<p>En blåsig dag är trycket utanför ett fönster 200 Pa högre än inomhus. Fönstret har arean 1,5 m². Hur stor kraft ger tryckskillnaden på fönstret?</p>',
     facit([(TRK + ', lös ut \\(F\\)', '$$F=200\\cdot1{,}5=300\\ \\mathrm N')], '300 N.'),
     '<p>Multiplicera trycket med arean.</p>', P, svar=(300, 'N', 2))
kort('6.743', 'tryck', *TP, 'skridskor på isen', 1,
     '<p>En skridskoåkare med massan 45 kg står på båda skridskorna. Skärens kontaktyta mot isen är sammanlagt 8,0 cm². Hur stort tryck ger hon mot isen?</p>'.replace('sammanlagt', 'totalt'),
     facit([(TRK, '$$p=\\frac{45\\cdot9{,}82}{0{,}00080}\\approx552\\,000\\ \\mathrm{Pa}')], '552 000 Pa.'),
     '<p>8,0 cm² är 0,00080 m².</p>', P, svar=(45 * G / 0.0008, 'Pa', 2))
kort('6.744', 'tryck', *TP, 'snöskor', 1,
     '<p>Varför sjunker man mindre ned i djup snö med snöskor än med vanliga kängor?</p>',
     facit([(TRK, 'Tyngden är densamma, men snöskorna har mycket större area. Trycket mot snön blir därför mindre.')], 'Större area ger mindre tryck.'),
     '<p>Vad ändras i formeln för tryck när du tar på snöskor?</p>', B,
     alt=[A('Snöskorna gör dig lättare', False, 'Tyngden är densamma.'),
          A('Större area ger mindre tryck', True, 'Rätt.'),
          A('Snöskorna ökar friktionen mot snön', False, 'Friktionen avgör inte hur djupt man sjunker.'),
          A('Snön blir hårdare under snöskorna', False, 'Det är trycket mot snön som minskar.')])
kort('6.745', 'tryck', *TP, 'kraft ur tryck och area', 1,
     '<p>Trycket 2,5 kPa verkar på en yta med arean 0,60 m². Hur stor kraft verkar på ytan?</p>',
     facit([(TRK + ', lös ut \\(F\\)', '$$F=2\\,500\\cdot0{,}60=1\\,500\\ \\mathrm N')], '1 500 N.'),
     '<p>Gör om kPa till Pa.</p>', P, svar=(1500, 'N', 2))
kort('6.746', 'tryck', *TP, 'area för ett visst tryck', 1,
     '<p>Hur stor area behövs för att kraften 900 N ska ge trycket 15 kPa?</p>',
     facit([(TRK + ', lös ut \\(A\\)', '$$A=\\frac{900}{15\\,000}=0{,}060\\ \\mathrm{m^2}')], '0,060 m².'),
     '<p>Lös ut arean ur formeln.</p>', P, svar=(0.06, 'm²', 2))
kort('6.747', 'tryck', *TP, 'häftstiftets spets', 1,
     '<p>Du trycker ett häftstift mot en anslagstavla med kraften 30 N. Spetsen har arean 0,050 mm². Hur stort tryck ger spetsen?</p>',
     facit([(TRK, '$$p=\\frac{30}{0{,}050\\cdot10^{-6}}=6{,}0\\cdot10^{8}\\ \\mathrm{Pa}')], '\\(6{,}0\\cdot10^{8}\\) Pa.'),
     '<p>1 mm² är \\(10^{-6}\\) m².</p>', P, svar=(6.0e8, 'Pa', 2))
kort('6.748', 'tryck', *TP, 'låda på ett golv', 2,
     '<p>En låda med massan 12 kg har bottenytan 0,40 m × 0,30 m och står på ett golv. Hur stort tryck ger lådan mot golvet?</p>',
     facit([('Bottenytans area', '$$A=0{,}40\\cdot0{,}30=0{,}12\\ \\mathrm{m^2}'), (TRK, '$$p=\\frac{12\\cdot9{,}82}{0{,}12}=982\\ \\mathrm{Pa}')], '982 Pa.'),
     '<p>Räkna ut arean först.</p>', P, svar=(12 * G / 0.12, 'Pa', 2))
kort('6.749', 'tryck', *TP, 'cykeldäckets kontaktyta', 2,
     '<p>En cyklist och cykeln har massan 90 kg tillsammans. Övertrycket i däcken är 400 kPa. Ungefär hur stor är varje däcks kontaktyta mot marken, om tyngden fördelas lika på däcken och trycket mot marken är lika med övertrycket?</p>',
     facit([('Kraften på ett däck', '$$F=\\frac{90\\cdot9{,}82}{2}=441{,}9\\ \\mathrm N'), (TRK + ', lös ut \\(A\\)', '$$A=\\frac{441{,}9}{400\\,000}\\approx1{,}10\\cdot10^{-3}\\ \\mathrm{m^2}=11{,}0\\ \\mathrm{cm^2}')],
           '11,0 cm².'),
     '<p>Varje däck bär halva tyngden.</p>', PL, svar=(90 * G / 2 / 400000 * 1e4, 'cm²', 2))
kort('6.750', 'tryck', *HY, 'hydraulisk lyft', 2,
     '<p>En hydraulisk lyft fungerar som i figuren.</p>' + fig_hydraulik() + '<p>Hur stor kraft verkar på den stora kolven?</p>',
     facit([(HYD, '$$F_2=150\\cdot\\frac{400}{4{,}0}=15\\,000\\ \\mathrm N')], '15 000 N.'),
     '<p>Areornas kvot är lika med krafternas kvot.</p>', P, svar=(15000, 'N', 2))
kort('6.751', 'tryck', *HY, 'massa som lyfts hydrauliskt', 2,
     '<p>I en hydraulisk domkraft har den lilla kolven arean 0,0010 m² och den stora 0,050 m². Den lilla kolven trycks ned med 200 N. Hur stor massa kan den stora kolven lyfta?</p>',
     facit([(HYD, '$$F_2=200\\cdot\\frac{0{,}050}{0{,}0010}=10\\,000\\ \\mathrm N'), ('Massan: \\(m=\\dfrac{F}{g}\\)', '$$m=\\frac{10\\,000}{9{,}82}\\approx1\\,020\\ \\mathrm{kg}')], '1 020 kg.'),
     '<p>Räkna ut kraften på den stora kolven först.</p>', P, svar=(10000 / G, 'kg', 2))
kort('6.752', 'tryck', *TP, 'tegelstenens största tryck', 2,
     '<p>En tegelsten med massan 2,5 kg är 22 cm lång, 11 cm bred och 6,5 cm hög. Hur stort är det största tryck den kan ge mot ett golv?</p>',
     facit([('Störst tryck på minsta sidan', '$$A=0{,}11\\cdot0{,}065=0{,}00715\\ \\mathrm{m^2}'), (TRK, '$$p=\\frac{2{,}5\\cdot9{,}82}{0{,}00715}\\approx3\\,430\\ \\mathrm{Pa}')], '3 430 Pa.'),
     '<p>Vilken sida ska stenen stå på för att trycket ska bli störst?</p>', PL, svar=(2.5 * G / 0.00715, 'Pa', 2))
kort('6.753', 'tryck', *HY, 'hur högt den stora kolven lyfts', 3,
     '<p>I en hydraulisk lyft har den lilla kolven arean 5,0 cm² och den stora 250 cm². Den lilla kolven trycks ned 20 cm. Hur mycket lyfts den stora kolven?</p>',
     facit([('Samma volym vätska flyttas: \\(A_1s_1=A_2s_2\\)', '$$s_2=\\frac{5{,}0\\cdot20}{250}=0{,}40\\ \\mathrm{cm}')], '0,40 cm.'),
     '<p>Vätskan som trycks bort under den lilla kolven hamnar under den stora.</p>', PL, svar=(0.4, 'cm', 2))
kort('6.754', 'tryck', *TP, 'tryck från en järnkub', 3,
     '<p>En massiv järnkub med sidan 10 cm står på ett bord. Hur stort tryck ger kuben mot bordet?</p>',
     facit([('Massan: \\(m=\\rho V\\)', '$$m=7\\,870\\cdot0{,}10^3=7{,}87\\ \\mathrm{kg}'), (TRK, '$$p=\\frac{7{,}87\\cdot9{,}82}{0{,}010}\\approx7\\,730\\ \\mathrm{Pa}')], '7 730 Pa.'),
     '<p>Räkna ut kubens massa ur volymen och densiteten.</p>', PL, svar=(7870 * 0.001 * G / 0.01, 'Pa', 2), kg='Järnets densitet är 7870 kg/m³.')
kort('6.755', 'tryck', *TP, 'högsta tornet av betongblock', 3,
     '<p>Ett torn byggs av betongblock med densiteten 2 400 kg/m³. Betongen i det nedersta lagret tål trycket 5,0 MPa. Hur högt kan tornet bli innan det trycket nås?</p>',
     facit([('Trycket under en pelare: \\(p=\\dfrac{mg}{A}=\\rho gh\\)', 'Arean tar ut sig.'), ('Lös ut \\(h\\)', '$$h=\\frac{5{,}0\\cdot10^6}{2\\,400\\cdot9{,}82}\\approx212\\ \\mathrm m')], '212 m.'),
     '<p>Skriv massan som densitet gånger volym, alltså gånger arean och höjden.</p>', PL, svar=(5e6 / (2400 * G), 'm', 2))

# ======================== Gaslagen ========================
kort('6.760', 'gaslagen', *BO, 'luft i en spruta', 1,
     '<p>En stängd spruta innehåller 30 mL luft vid det absoluta trycket 100 kPa. Kolven trycks in tills volymen är 12 mL. Temperaturen ändras inte. Vilket blir trycket?</p>',
     facit([(BOY, '$$p_2=\\frac{100\\cdot30}{12}=250\\ \\mathrm{kPa}')], '250 kPa.'),
     '<p>Mindre volym ger större tryck.</p>', P, svar=(250, 'kPa', 2))
kort('6.761', 'gaslagen', *BO, 'ballong som förs ned i vatten', 1,
     '<p>En ballong innehåller 2,0 liter luft vid 101 kPa. Den förs ned i vatten till ett ställe där trycket är 202 kPa. Temperaturen är densamma. Vilken volym får ballongen?</p>',
     facit([(BOY, '$$V_2=\\frac{101\\cdot2{,}0}{202}=1{,}0\\ \\text{liter}')], '1,0 liter.'),
     '<p>Trycket fördubblas.</p>', P, svar=(1.0, 'liter', 2))
kort('6.762', 'gaslagen', *PVT, 'absoluta nollpunkten', 1,
     '<p>Vid vilken temperatur skulle volymen hos en idealgas med konstant tryck bli noll?</p>',
     facit([('Volymen är proportionell mot den absoluta temperaturen: \\(V\\propto T\\)', 'Volymen blir noll vid \\(T=0\\) K, som är −273 °C.')], '0 K, alltså −273 °C.'),
     '<p>Vad betyder 0 K?</p>', B,
     alt=[A('0 °C', False, 'Vid 0 °C är den absoluta temperaturen 273 K.'),
          A('−100 °C', False, 'Gasens volym är inte noll där.'),
          A('0 K, alltså −273 °C', True, 'Rätt.'),
          A('Volymen kan aldrig bli noll vid någon tänkbar temperatur', False, 'Modellen ger volymen noll vid den absoluta nollpunkten.')])
kort('6.763', 'gaslagen', *PVT, 'gas som värms vid konstant tryck', 1,
     '<p>En gas har volymen 3,0 liter vid temperaturen 300 K. Den värms till 400 K medan trycket är konstant. Vilken volym får gasen?</p>',
     facit([(VT, '$$V_2=3{,}0\\cdot\\frac{400}{300}=4{,}0\\ \\text{liter}')], '4,0 liter.'),
     '<p>Volymen ökar i samma proportion som den absoluta temperaturen.</p>', P, svar=(4.0, 'liter', 2))
kort('6.764', 'gaslagen', *PVT, 'sprayburk som värms', 1,
     '<p>En sprayburk har det absoluta trycket 300 kPa vid temperaturen 290 K. Den värms till 348 K. Vilket blir trycket? Burkens volym ändras inte.</p>',
     facit([(PT, '$$p_2=300\\cdot\\frac{348}{290}=360\\ \\mathrm{kPa}')], '360 kPa.'),
     '<p>Trycket ökar i samma proportion som den absoluta temperaturen.</p>', P, svar=(300 * 348 / 290, 'kPa', 2))
kort('6.765', 'gaslagen', *BO, 'gas som expanderar när trycket sjunker', 1,
     '<p>En gas har volymen 4,0 liter vid trycket 120 kPa. Trycket sjunker till 80 kPa medan temperaturen är densamma. Vilken volym får gasen?</p>',
     facit([(BOY, '$$V_2=\\frac{120\\cdot4{,}0}{80}=6{,}0\\ \\text{liter}')], '6,0 liter.'),
     '<p>Lägre tryck ger större volym.</p>', P, svar=(6.0, 'liter', 2))
kort('6.766', 'gaslagen', *BO, 'cykelpump', 1,
     '<p>I en cykelpump finns 0,50 liter luft vid 100 kPa. Ventilen är stängd och kolven trycks in tills volymen är 0,25 liter. Temperaturen ändras inte. Vilket blir trycket?</p>',
     facit([(BOY, '$$p_2=\\frac{100\\cdot0{,}50}{0{,}25}=200\\ \\mathrm{kPa}')], '200 kPa.'),
     '<p>Volymen halveras.</p>', P, svar=(200, 'kPa', 2))
kort('6.767', 'gaslagen', *PVT, 'bildäck efter körning', 2,
     '<p>Luften i ett bildäck har det absoluta trycket 300 kPa vid 10 °C. Efter en lång körning har luften temperaturen 40 °C. Vilket blir trycket? Däckets volym ändras inte.</p>',
     facit([('Absoluta temperaturer', '$$T_1=283{,}15\\ \\mathrm K,\\quad T_2=313{,}15\\ \\mathrm K'), (PT, '$$p_2=300\\cdot\\frac{313{,}15}{283{,}15}\\approx332\\ \\mathrm{kPa}')], '332 kPa.'),
     '<p>Gör om temperaturerna till kelvin.</p>', P, svar=(300 * 313.15 / 283.15, 'kPa', 2), r273=300 * 313 / 283)
kort('6.768', 'gaslagen', *PVT, 'ballong som kyls', 2,
     '<p>En ballong innehåller 5,0 liter luft vid 20 °C. Den tas ut i kylan, där temperaturen är −10 °C. Trycket är detsamma. Vilken volym får ballongen?</p>',
     facit([('Absoluta temperaturer', '$$T_1=293{,}15\\ \\mathrm K,\\quad T_2=263{,}15\\ \\mathrm K'), (VT, '$$V_2=5{,}0\\cdot\\frac{263{,}15}{293{,}15}\\approx4{,}49\\ \\text{liter}')], '4,49 liter.'),
     '<p>Räkna med kelvin.</p>', P, svar=(5 * 263.15 / 293.15, 'liter', 2), r273=5 * 263 / 293)
kort('6.769', 'gaslagen', *KG, 'tryck efter två ändringar', 2,
     '<p>En gas har volymen 2,0 liter, trycket 100 kPa och temperaturen 300 K. Den trycks ihop till 1,5 liter och värms till 400 K. Vilket blir trycket?</p>',
     facit([(ALL, '$$p_2=100\\cdot\\frac{2{,}0}{1{,}5}\\cdot\\frac{400}{300}\\approx178\\ \\mathrm{kPa}')], '178 kPa.'),
     '<p>Lös ut \\(p_2\\) ur den allmänna gaslagen.</p>', P, svar=(100 * 2 / 1.5 * 400 / 300, 'kPa', 2))
kort('6.770', 'gaslagen', *PVT, 'absoluttryck ur övertryck', 2,
     '<p>En tryckmätare på en gasflaska visar övertrycket 180 kPa. Lufttrycket är 100 kPa. Hur stort är det absoluta trycket i flaskan?</p>',
     facit([('Absoluttryck: \\(p=p_{\\text{över}}+p_{\\text{luft}}\\)', '$$p=180+100=280\\ \\mathrm{kPa}')], '280 kPa.'),
     '<p>Tryckmätaren visar hur mycket större trycket är än lufttrycket.</p>', P, svar=(280, 'kPa', 2))
kort('6.771', 'gaslagen', *BO, 'luftbubbla som stiger', 2,
     '<p>En luftbubbla har volymen 1,0 cm³ på 20 m djup i en sjö. Den stiger till ytan, där lufttrycket är 101 kPa. Temperaturen och luftmängden ändras inte. Vilken volym har bubblan vid ytan?</p>',
     facit([('Trycket på 20 m djup', '$$p_1=101\\,000+1000\\cdot9{,}82\\cdot20=297\\,400\\ \\mathrm{Pa}'), (BOY, '$$V_2=\\frac{297\\,400\\cdot1{,}0}{101\\,000}\\approx2{,}94\\ \\mathrm{cm^3}')],
           '2,94 cm³.'),
     '<p>Bubblans tryck är lika med vattnets absoluta tryck.</p>', PL, svar=(297400 / 101000, 'cm³', 2), kg='Vattnets densitet är 1000 kg/m³.')
kort('6.772', 'gaslagen', *PVT, 'temperatur för dubbel volym', 2,
     '<p>En gas har temperaturen 15 °C. Till vilken temperatur måste den värmas, vid konstant tryck, för att volymen ska fördubblas? Svara i grader Celsius.</p>'.replace(' Svara i grader Celsius.', ''),
     facit([('Absolut temperatur', '$$T_1=15+273{,}15=288{,}15\\ \\mathrm K'), (VT, '$$T_2=2\\cdot288{,}15=576{,}3\\ \\mathrm K'),
            ('Tillbaka till Celsius', '$$t_2=576{,}3-273{,}15\\approx303\\ ^\\circ\\mathrm C')], '303 °C.'),
     '<p>Det är den absoluta temperaturen som ska fördubblas, inte celsiustemperaturen.</p>', PL, svar=(2 * 288.15 - 273.15, '°C', 2), r273=2 * 288 - 273,
     kg='Svara i grader Celsius.')
kort('6.773', 'gaslagen', *KG, 'väderballong som stiger', 3,
     '<p>En väderballong innehåller 4,0 m³ gas vid trycket 100 kPa och temperaturen 15 °C. Högre upp är trycket 50 kPa och temperaturen −20 °C. Vilken volym har gasen där?</p>',
     facit([('Absoluta temperaturer', '$$T_1=288{,}15\\ \\mathrm K,\\quad T_2=253{,}15\\ \\mathrm K'),
            (ALL, '$$V_2=4{,}0\\cdot\\frac{100}{50}\\cdot\\frac{253{,}15}{288{,}15}\\approx7{,}03\\ \\mathrm{m^3}')], '7,03 m³.'),
     '<p>Lös ut \\(V_2\\). Tänk på kelvin.</p>', PL, svar=(4 * 100 / 50 * 253.15 / 288.15, 'm³', 2), r273=4 * 100 / 50 * 253 / 288)
kort('6.774', 'gaslagen', *BO, 'antal pumptag', 3,
     '<p>Ett cykeldäck har volymen 2,0 liter och innehåller luft vid det absoluta trycket 100 kPa. Varje pumptag trycker in 0,40 liter luft som har trycket 100 kPa. Hur många pumptag behövs för att trycket i däcket ska bli 300 kPa? Temperaturen och däckets volym ändras inte.</p>',
     facit([('Luften som behövs, räknad vid 100 kPa', 'Vid 300 kPa innehåller däcket lika mycket luft som 6,0 liter vid 100 kPa (Boyles lag). Det finns redan 2,0 liter.'),
            (BOY + ' för den extra luften', '$$\\frac{(300-100)\\cdot2{,}0}{100}=4{,}0\\ \\text{liter}'), ('Antal pumptag', '$$\\frac{4{,}0}{0{,}40}=10')], '10 pumptag.'),
     '<p>Hur mycket luft vid 100 kPa motsvarar däckets innehåll vid 300 kPa?</p>', PL, svar=(10, None, None))
kort('6.775', 'gaslagen', *BO, 'hur länge syrgastuben räcker', 3,
     '<p>En syrgastub rymmer 10 liter och har det absoluta trycket 15 MPa. En patient använder 5,0 liter syrgas per minut räknat vid 100 kPa. Tuben kan användas tills trycket har sjunkit till 100 kPa. Hur många minuter räcker den? Temperaturen är konstant.</p>',
     facit([(BOY + ', gasen vid 100 kPa', '$$V=\\frac{15\\,000\\cdot10}{100}=1\\,500\\ \\text{liter}'), ('Det som kan användas', '$$1\\,500-10=1\\,490\\ \\text{liter}'),
            ('Tiden', '$$t=\\frac{1\\,490}{5{,}0}=298\\ \\text{min}')], '298 minuter.'),
     '<p>Tubens egna 10 liter vid 100 kPa blir kvar.</p>', PL, svar=(298, 'min', 2))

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
    for omr in ('tryck', 'gaslagen'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('tryck', 'gaslagen')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_TRYCK_GASLAGEN_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
