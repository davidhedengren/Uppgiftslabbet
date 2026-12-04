"""Fy1 kapitel 6: nya varierade kort i vätsketryck och Arkimedes princip (2026-12-04, omgång 9).

Användaren 2026-12-04: ”fortsätt där” (kapitel 6 och 7). vatsketryck hade 22 kort på nivå 1 och arkimedes 24.
Tabelldensiteter (vatten, havsvatten, is, aluminium, stål, kvicksilver) står bara i kgInstruktion (beslut 2026-11-27);
gasernas och uppgifternas egna densiteter står i texten. fysik1-vatsketryck och fysik1-arkimedes läser det första talet
efter ”Svar:” (mellanslag i tal tolkas, ·10ⁿ inte), så svaren står som hela tal med tre värdesiffror.
Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_VATSKETRYCK_ARKIMEDES_2026-12-04.md.
python tools/bygg-fy1-vatsketryck-arkimedes-2026-12-04.py [--skriv]"""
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
VP = ('Vätsketryck p = ρgh', 'vatsketryck__vatsketryck_p_gh')
AB = ('Absoluttryck, övertryck och lufttryck', 'vatsketryck__absoluttryck_overtryck_och_lufttryck')
UR = ('U-rör och manometrar', 'vatsketryck__u_ror_och_manometrar')
LK = ('Lyftkraft och kraftjämvikt', 'arkimedes__lyftkraft_och_kraftjamvikt')
FK = ('Flytande kroppar', 'arkimedes__flytande_kroppar')
VV = ('Vägning i vätska', 'arkimedes__vagning_i_vatska')
BL = ('Ballonger och lastförmåga', 'arkimedes__ballonger_och_lastformaga')
VT = 'Vätsketryck: \\(p=\\rho gh\\)'
ABS = 'Absoluttryck: \\(p=p_0+\\rho gh\\)'
TRK = 'Tryck: \\(p=\\dfrac{F}{A}\\)'
ARK = 'Arkimedes princip: \\(F_L=\\rho_{\\text{v}}Vg\\)'
W = 'Vattnets densitet är 1000 kg/m³.'

# ======================== Vätsketryck ========================
kort('6.700', 'vatsketryck', *VP, 'trycket i en pool', 1,
     '<p>En pool är 2,5 m djup. Hur stort är vattnets tryck vid botten, utöver lufttrycket?</p>',
     facit([(VT, '$$p=1000\\cdot9{,}82\\cdot2{,}5=24\\,550\\ \\mathrm{Pa}')], '24 550 Pa, alltså ungefär 25 kPa.'),
     '<p>Använd vattnets densitet, tyngdaccelerationen och djupet.</p>', P, svar=(1000 * G * 2.5, 'Pa', 2), kg=W)
kort('6.701', 'vatsketryck', *VP, 'dykare i en sjö', 1,
     '<p>En dykare är på 18 m djup i en sjö. Hur mycket större är trycket där än vid ytan?</p>',
     facit([(VT, '$$p=1000\\cdot9{,}82\\cdot18\\approx177\\,000\\ \\mathrm{Pa}')], '177 000 Pa, alltså 177 kPa.'),
     '<p>Tryckökningen beror bara på djupet och vätskan.</p>', P, svar=(1000 * G * 18, 'Pa', 2), kg=W)
kort('6.702', 'vatsketryck', *VP, 'djup ur vattentryck', 1,
     '<p>På vilket djup under vattenytan är vattnets tryck 50 kPa?</p>',
     facit([(VT + ', lös ut \\(h\\)', '$$h=\\frac{50\\,000}{1000\\cdot9{,}82}\\approx5{,}1\\ \\mathrm m')], '5,1 m.'),
     '<p>Gör om kPa till Pa och lös ut djupet.</p>', P, svar=(50000 / (1000 * G), 'm', 2), kg=W)
kort('6.703', 'vatsketryck', *VP, 'kärl med olika form', 1,
     '<p>Tre kärl har olika form och olika bottenarea, men vattnet står lika högt i alla. Hur är vattentrycket vid botten?</p>',
     facit([(VT, 'Trycket beror bara på vätskans densitet och djupet, inte på kärlets form eller bottenarea.')], 'Lika stort i alla tre.'),
     '<p>Vilka storheter finns i formeln för vätsketryck?</p>', B,
     alt=[A('Störst i kärlet med störst bottenarea', False, 'Bottenarean påverkar kraften, inte trycket.'),
          A('Störst i kärlet med mest vatten', False, 'Mängden vatten avgör inte trycket, bara djupet.'),
          A('Lika stort i alla tre', True, 'Rätt.'),
          A('Minst i det smalaste kärlet', False, 'Formen spelar ingen roll för trycket.')])
kort('6.704', 'vatsketryck', *AB, 'absoluttryck på fyra meters djup', 1,
     '<p>Lufttrycket vid vattenytan är 101 kPa. Hur stort är det absoluta trycket 4,0 m under ytan?</p>',
     facit([(ABS, '$$p=101\\,000+1000\\cdot9{,}82\\cdot4{,}0=140\\,280\\ \\mathrm{Pa}')], '140 280 Pa, alltså ungefär 140 kPa.'),
     '<p>Lägg vattnets tryck till lufttrycket.</p>', P, svar=(101000 + 1000 * G * 4, 'Pa', 2), kg=W)
kort('6.705', 'vatsketryck', *VP, 'tryck i en oljetank', 1,
     '<p>En tank innehåller olja med densiteten 850 kg/m³. Oljan står 3,0 m högt. Hur stort tryck ger oljan vid botten?</p>',
     facit([(VT, '$$p=850\\cdot9{,}82\\cdot3{,}0\\approx25\\,000\\ \\mathrm{Pa}')], '25 000 Pa, alltså 25 kPa.'),
     '<p>Använd oljans densitet.</p>', P, svar=(850 * G * 3, 'Pa', 2))
kort('6.706', 'vatsketryck', *VP, 'kraft på en lucka', 1,
     '<p>En lucka i en damm har arean 0,20 m² och sitter 3,0 m under vattenytan. Hur stor kraft ger vattentrycket på luckan?</p>',
     facit([(VT, '$$p=1000\\cdot9{,}82\\cdot3{,}0=29\\,460\\ \\mathrm{Pa}'), (TRK + ', lös ut \\(F\\)', '$$F=29\\,460\\cdot0{,}20\\approx5\\,890\\ \\mathrm N')], '5 890 N.'),
     '<p>Räkna först ut trycket, sedan kraften på arean.</p>', P, svar=(1000 * G * 3 * 0.2, 'N', 2), kg=W)
kort('6.707', 'vatsketryck', *VP, 'vattentorn och kran', 1,
     '<p>Vattenytan i ett vattentorn ligger 30 m högre än en kran i ett hus. Hur stort är övertrycket vid kranen när den är stängd?</p>',
     facit([(VT, '$$p=1000\\cdot9{,}82\\cdot30=294\\,600\\ \\mathrm{Pa}')], '294 600 Pa, alltså ungefär 295 kPa.'),
     '<p>Höjdskillnaden mellan vattenytan och kranen avgör trycket.</p>', P, svar=(1000 * G * 30, 'Pa', 2), kg=W)
kort('6.708', 'vatsketryck', *UR, 'olja i ett U-rör', 2,
     '<p>Ett U-rör innehåller vatten. I den ena delen hälls olja med densiteten 800 kg/m³ tills oljepelaren är 10 cm hög. Hur mycket högre står oljeytan än vattenytan i den andra delen?</p>',
     facit([('Lika tryck vid gränsytans nivå: \\(\\rho_o h_o=\\rho_v h_v\\)', '$$h_v=\\frac{800\\cdot10}{1000}=8{,}0\\ \\mathrm{cm}'),
            ('Höjdskillnaden mellan ytorna', '$$10-8{,}0=2{,}0\\ \\mathrm{cm}')], '2,0 cm.'),
     '<p>Jämför trycket i båda delarna på samma nivå som gränsytan mellan olja och vatten.</p>', PL, svar=(2.0, 'cm', 2), kg=W)
kort('6.709', 'vatsketryck', *VP, 'ubåtsfönster i havet', 2,
     '<p>En ubåt är på 120 m djup i havet. Luften inne i ubåten har samma tryck som vid havsytan. Hur stor är tryckskillnaden över ett fönster?</p>',
     facit([(VT + ' med havsvatten', '$$p=1025\\cdot9{,}82\\cdot120\\approx1\\,210\\,000\\ \\mathrm{Pa}')], '1 210 000 Pa, alltså ungefär 1,2 MPa.'),
     '<p>Lufttrycket finns på båda sidor och tar ut sig.</p>', P, svar=(1025 * G * 120, 'Pa', 2), kg='Havsvattnets densitet är 1025 kg/m³.')
kort('6.710', 'vatsketryck', *UR, 'övertryck i en gasledning', 2,
     '<p>Ett U-rör med vatten kopplas till en gasledning. Vattnet i den öppna delen står 12 cm högre än i den del som är kopplad till ledningen. Hur stort är övertrycket i gasen?</p>',
     facit([(VT + ' för höjdskillnaden', '$$p=1000\\cdot9{,}82\\cdot0{,}12\\approx1\\,180\\ \\mathrm{Pa}')], '1 180 Pa.'),
     '<p>Höjdskillnaden i röret visar övertrycket.</p>', P, svar=(1000 * G * 0.12, 'Pa', 2), kg=W)
kort('6.711', 'vatsketryck', *AB, 'dubbla lufttrycket i en sjö', 2,
     '<p>Lufttrycket vid ytan av en sjö är 101 kPa. På vilket djup är det absoluta trycket dubbelt så stort?</p>',
     facit([(ABS, 'Vattnets tryck ska vara lika stort som lufttrycket.'),
            ('Lös ut \\(h\\)', '$$h=\\frac{101\\,000}{1000\\cdot9{,}82}\\approx10{,}3\\ \\mathrm m')], '10,3 m.'),
     '<p>Hur stort ska vattnets eget tryck vara?</p>', P, svar=(101000 / (1000 * G), 'm', 2), kg=W)
kort('6.712', 'vatsketryck', *VP, 'hur högt man kan suga vatten', 2,
     '<p>Du suger i ett långt sugrör och sänker trycket i munnen 8,0 kPa under lufttrycket. Hur högt kan vattnet som mest stiga i röret?</p>',
     facit([('Lufttrycket trycker upp vattnet tills \\(\\rho gh=\\Delta p\\)', '$$h=\\frac{8\\,000}{1000\\cdot9{,}82}\\approx0{,}81\\ \\mathrm m')], '0,81 m.'),
     '<p>Tryckskillnaden kan bära en vattenpelare med samma tryck.</p>', P, svar=(8000 / (1000 * G), 'm', 2), kg=W)
kort('6.713', 'vatsketryck', *VP, 'kraft på botten av ett glas', 2,
     '<p>I ett dricksglas står vattnet 12 cm högt. Glasets bottenarea är 30 cm². Hur stor kraft ger vattentrycket på botten?</p>',
     facit([(VT, '$$p=1000\\cdot9{,}82\\cdot0{,}12\\approx1\\,178\\ \\mathrm{Pa}'), (TRK + ', lös ut \\(F\\)', '$$F=1\\,178\\cdot0{,}0030\\approx3{,}5\\ \\mathrm N')], '3,5 N.'),
     '<p>30 cm² är 0,0030 m².</p>', P, svar=(1000 * G * 0.12 * 0.003, 'N', 2), kg=W)
kort('6.714', 'vatsketryck', *VP, 'kraft på en dammlucka', 3,
     '<p>En rektangulär dammlucka är 3,0 m bred. Vattnet står 4,0 m djupt mot luckan. Medeltrycket på luckan är hälften av trycket vid botten. Hur stor kraft ger vattnet på luckan?</p>',
     facit([('Medeltrycket', '$$\\bar p=\\frac{1000\\cdot9{,}82\\cdot4{,}0}{2}=19\\,640\\ \\mathrm{Pa}'),
            (TRK + ', lös ut \\(F\\)', '$$F=19\\,640\\cdot3{,}0\\cdot4{,}0\\approx236\\,000\\ \\mathrm N')], '236 000 N.'),
     '<p>Trycket ökar från noll vid ytan. Använd medeltrycket och luckans area under vattnet.</p>', PL, svar=(1000 * G * 2 * 12, 'N', 2), kg=W)
kort('6.715', 'vatsketryck', *UR, 'vatten ovanpå kvicksilver', 3,
     '<p>Ett U-rör innehåller kvicksilver. I den ena delen hälls vatten till höjden 27,2 cm. Hur mycket högre står kvicksilvret i den andra delen än gränsytan mellan vatten och kvicksilver?</p>',
     facit([('Lika tryck på gränsytans nivå: \\(\\rho_k h_k=\\rho_v h_v\\)', '$$h_k=\\frac{1000\\cdot27{,}2}{13\\,600}=2{,}0\\ \\mathrm{cm}')], '2,0 cm.'),
     '<p>Kvicksilvret är mycket tätare, så det behövs en kort pelare.</p>', PL, svar=(2.0, 'cm', 2),
     kg='Vattnets densitet är 1000 kg/m³ och kvicksilvrets 13 600 kg/m³.')
kort('6.716', 'vatsketryck', *AB, 'luften i lungorna på 25 meters djup', 3,
     '<p>En dykare andas luft som har samma tryck som vattnet omkring. Lufttrycket vid ytan är 101 kPa. Hur många gånger större är trycket i lungorna på 25 m djup än vid ytan?</p>',
     facit([(ABS, '$$p=101\\,000+1000\\cdot9{,}82\\cdot25=346\\,500\\ \\mathrm{Pa}'), ('Kvoten', '$$\\frac{346\\,500}{101\\,000}\\approx3{,}43')], '3,43 gånger.'),
     '<p>Räkna ut det absoluta trycket på djupet.</p>', PL, svar=(346500 / 101000, None, 2), kg=W)
kort('6.717', 'vatsketryck', *VP, 'olja ovanpå vatten i ett kar', 3,
     '<p>I ett kar finns 0,50 m vatten och ovanpå det 0,20 m olja med densiteten 850 kg/m³. Hur stort tryck ger vätskorna vid botten av karet?</p>',
     facit([(VT + ' för varje lager', '$$p=850\\cdot9{,}82\\cdot0{,}20+1000\\cdot9{,}82\\cdot0{,}50\\approx6\\,580\\ \\mathrm{Pa}')], '6 580 Pa.'),
     '<p>Lägg ihop trycket från oljan och trycket från vattnet.</p>', PL, svar=(850 * G * 0.2 + 1000 * G * 0.5, 'Pa', 2), kg=W)

# ======================== Arkimedes princip ========================
kort('6.720', 'arkimedes', *LK, 'sten under vatten', 1,
     '<p>En sten med volymen 0,80 dm³ ligger helt under vatten. Hur stor lyftkraft verkar på stenen?</p>',
     facit([(ARK, '$$F_L=1000\\cdot0{,}00080\\cdot9{,}82\\approx7{,}86\\ \\mathrm N')], '7,86 N.'),
     '<p>0,80 dm³ är 0,00080 m³.</p>', P, svar=(0.0008 * 1000 * G, 'N', 2), kg=W)
kort('6.721', 'arkimedes', *LK, 'badboll som trycks ned', 1,
     '<p>En badboll med volymen 6,0 liter trycks helt ned under vattenytan. Hur stor lyftkraft verkar på bollen?</p>',
     facit([(ARK, '$$F_L=1000\\cdot0{,}0060\\cdot9{,}82\\approx58{,}9\\ \\mathrm N')], '58,9 N.'),
     '<p>6,0 liter är 0,0060 m³.</p>', P, svar=(0.006 * 1000 * G, 'N', 2), kg=W)
kort('6.722', 'arkimedes', *FK, 'lyftkraften på en flytande kloss', 1,
     '<p>En träkloss flyter stilla i vatten. Hur stor är lyftkraften jämfört med klossens tyngd?</p>',
     facit([('Klossen flyter stilla: kraftjämvikt \\(F_L=mg\\)', 'Lyftkraften är lika stor som tyngden.')], 'Lika stor som tyngden.'),
     '<p>Klossen accelererar inte. Vad gäller då för krafterna?</p>', B,
     alt=[A('Större än tyngden', False, 'Då skulle klossen stiga uppåt.'),
          A('Lika stor som tyngden', True, 'Rätt.'),
          A('Mindre än tyngden', False, 'Då skulle klossen sjunka.'),
          A('Noll, eftersom klossen flyter', False, 'Det är lyftkraften som håller klossen uppe.')])
kort('6.723', 'arkimedes', *VV, 'lyftkraft ur två vägningar', 1,
     '<p>En sten väger 15 N i luft. När den hänger helt under vatten visar kraftmätaren 9,6 N. Hur stor är lyftkraften?</p>',
     facit([('Lyftkraften är skillnaden mellan vägningarna: \\(F_L=F_{\\text{luft}}-F_{\\text{vatten}}\\)', '$$F_L=15-9{,}6=5{,}4\\ \\mathrm N')], '5,4 N.'),
     '<p>Vattnet bär en del av stenens tyngd.</p>', P, svar=(5.4, 'N', 2))
kort('6.724', 'arkimedes', *FK, 'vatten som en båt tränger undan', 1,
     '<p>En båt med massan 350 kg flyter i en sjö. Hur stor volym vatten tränger båten undan?</p>',
     facit([('Båten flyter: \\(F_L=mg\\), alltså \\(\\rho_v V=m\\)', '$$V=\\frac{350}{1000}=0{,}35\\ \\mathrm{m^3}')], '0,35 m³.'),
     '<p>Den undanträngda vattnets massa är lika stor som båtens massa.</p>', P, svar=(0.35, 'm³', 2), kg=W)
kort('6.725', 'arkimedes', *FK, 'varför ett stålfartyg flyter', 1,
     '<p>Stål har mycket större densitet än vatten. Varför kan ett fartyg av stål ändå flyta?</p>',
     facit([(ARK, 'Fartyget är ihåligt och tränger undan mycket vatten. Dess medeldensitet, med all luft inuti, är mindre än vattnets.')],
           'Fartygets medeldensitet är mindre än vattnets.'),
     '<p>Tänk på hela fartyget, inte bara på stålet.</p>', B,
     alt=[A('Fartygets medeldensitet är mindre än vattnets', True, 'Rätt. Luften inuti räknas med.'),
          A('Stålet blir lättare i vatten', False, 'Stålets densitet ändras inte.'),
          A('Motorn håller fartyget uppe', False, 'Fartyget flyter även när motorn är avstängd.'),
          A('Saltvatten bär allt som flyter i havet', False, 'Föremål med större medeldensitet än havsvatten sjunker.')])
kort('6.726', 'arkimedes', *BL, 'luftens lyftkraft på en heliumballong', 1,
     '<p>En heliumballong har volymen 0,014 m³. Luften har densiteten 1,29 kg/m³. Hur stor lyftkraft ger luften på ballongen?</p>',
     facit([(ARK + ' med luft', '$$F_L=1{,}29\\cdot0{,}014\\cdot9{,}82\\approx0{,}177\\ \\mathrm N')], '0,177 N.'),
     '<p>Lyftkraften kommer från luften som ballongen tränger undan.</p>', P, svar=(1.29 * 0.014 * G, 'N', 2))
kort('6.727', 'arkimedes', *VV, 'kraftmätarens utslag under vatten', 1,
     '<p>Ett föremål med volymen 2,0 dm³ väger 30 N i luft. Vad visar kraftmätaren när föremålet hänger helt under vatten?</p>',
     facit([(ARK, '$$F_L=1000\\cdot0{,}0020\\cdot9{,}82=19{,}64\\ \\mathrm N'), ('Kraftmätaren visar tyngden minus lyftkraften', '$$30-19{,}64\\approx10{,}4\\ \\mathrm N')], '10,4 N.'),
     '<p>Lyftkraften bär en del av tyngden.</p>', P, svar=(30 - 0.002 * 1000 * G, 'N', 2), kg=W)
kort('6.728', 'arkimedes', *VV, 'nyckelns densitet ur vägning', 2,
     '<p>En nyckel väger 0,85 N i luft och 0,74 N när den hänger helt under vatten. Vilken densitet har nyckeln?</p>',
     facit([('Lyftkraften', '$$F_L=0{,}85-0{,}74=0{,}11\\ \\mathrm N'),
            (ARK + ', samma volym som nyckeln', '$$\\rho=\\frac{0{,}85}{0{,}11}\\cdot1000\\approx7\\,730\\ \\mathrm{kg/m^3}')], '7 730 kg/m³.'),
     '<p>Kvoten mellan tyngden och lyftkraften är kvoten mellan nyckelns och vattnets densitet.</p>', PL, svar=(0.85 / 0.11 * 1000, 'kg/m³', 2), kg=W)
kort('6.729', 'arkimedes', *FK, 'träkloss som flyter', 2,
     '<p>En träkloss med densiteten 640 kg/m³ flyter i vatten. Hur stor del av klossens volym ligger under vattenytan?</p>',
     facit([('Flyter: \\(\\rho_v V_u g=\\rho V g\\)', '$$\\frac{V_u}{V}=\\frac{640}{1000}=0{,}64=64\\ \\%')], '64 %.'),
     '<p>Andelen under ytan är kvoten mellan densiteterna.</p>', P, svar=(64, '%', 2), kg=W)
kort('6.730', 'arkimedes', *FK, 'isflak i havet', 2,
     '<p>Ett isflak flyter i havet. Hur många procent av isflakets volym ligger ovanför vattenytan?</p>',
     facit([('Andel under ytan: \\(\\dfrac{V_u}{V}=\\dfrac{\\rho_{\\text{is}}}{\\rho_{\\text{hav}}}\\)', '$$\\frac{917}{1025}\\approx0{,}895'),
            ('Andel ovanför ytan', '$$1-0{,}895\\approx0{,}105=10{,}5\\ \\%')], '10,5 %.'),
     '<p>Räkna först ut andelen under ytan.</p>', P, svar=((1 - 917 / 1025) * 100, '%', 2), kg='Isens densitet är 917 kg/m³ och havsvattnets 1025 kg/m³.')
kort('6.731', 'arkimedes', *FK, 'last på en pråm', 2,
     '<p>En pråm med raka sidor har bottenarean 40 m². När den lastas sjunker den 0,15 m djupare ned i vattnet. Hur stor massa har lasten?</p>',
     facit([('Extra undanträngd volym', '$$\\Delta V=40\\cdot0{,}15=6{,}0\\ \\mathrm{m^3}'), (ARK + ', lastens massa', '$$m=1000\\cdot6{,}0=6\\,000\\ \\mathrm{kg}')], '6 000 kg.'),
     '<p>Lasten väger lika mycket som det extra vattnet som trängs undan.</p>', P, svar=(6000, 'kg', 2), kg=W)
kort('6.732', 'arkimedes', *BL, 'heliumballongens last', 2,
     '<p>En heliumballong har volymen 3,0 m³. Luften har densiteten 1,29 kg/m³ och heliumet 0,18 kg/m³. Hur stor massa kan ballongen bära, hölje och last tillsammans?</p>',
     facit([('Kraftjämvikt: \\(\\rho_{\\text{luft}}Vg=\\rho_{\\text{He}}Vg+mg\\)', '$$m=(1{,}29-0{,}18)\\cdot3{,}0\\approx3{,}33\\ \\mathrm{kg}')], '3,33 kg.'),
     '<p>Lyftkraften ska bära både heliumet och lasten.</p>', P, svar=((1.29 - 0.18) * 3, 'kg', 2))
kort('6.733', 'arkimedes', *LK, 'aluminiumklot i en tråd', 2,
     '<p>Ett massivt aluminiumklot med radien 5,0 cm hänger i en tråd helt under vatten. Hur stor är kraften i tråden?</p>',
     facit([('Klotets volym: \\(V=\\tfrac43\\pi r^3\\)', '$$V=\\tfrac43\\pi\\cdot0{,}050^3\\approx5{,}24\\cdot10^{-4}\\ \\mathrm{m^3}'),
            ('Kraftjämvikt: \\(S=mg-F_L=(\\rho_{\\text{Al}}-\\rho_v)Vg\\)', '$$S=(2700-1000)\\cdot5{,}24\\cdot10^{-4}\\cdot9{,}82\\approx8{,}74\\ \\mathrm N')], '8,74 N.'),
     '<p>Tråden bär det som lyftkraften inte bär.</p>', PL, svar=((2700 - 1000) * 4 / 3 * math.pi * 0.05 ** 3 * G, 'N', 2),
     kg='Aluminiumets densitet är 2700 kg/m³ och vattnets 1000 kg/m³.')
kort('6.734', 'arkimedes', *FK, 'okänd vätskas densitet', 3,
     '<p>En kropp flyter i vatten med 80 % av volymen under ytan. I en okänd vätska flyter den med 90 % under ytan. Vilken densitet har vätskan?</p>',
     facit([('Lyftkraften är lika stor i båda vätskorna', '$$1000\\cdot0{,}80V=\\rho\\cdot0{,}90V'), ('Lös ut \\(\\rho\\)', '$$\\rho=\\frac{800}{0{,}90}\\approx889\\ \\mathrm{kg/m^3}')], '889 kg/m³.'),
     '<p>Kroppen har samma tyngd i båda vätskorna.</p>', PL, svar=(800 / 0.9, 'kg/m³', 2), kg=W)
kort('6.735', 'arkimedes', *FK, 'flotte som ska bära en last', 3,
     '<p>En flotte byggs av trä med densiteten 600 kg/m³. Den ska kunna bära 120 kg last utan att sjunka helt ned under vattenytan. Hur stor volym trä behövs minst?</p>',
     facit([('Helt nedsänkt flotte: \\(\\rho_v Vg=\\rho_{\\text{trä}}Vg+mg\\)', '$$V(1000-600)=120'), ('Lös ut \\(V\\)', '$$V=\\frac{120}{400}=0{,}30\\ \\mathrm{m^3}')], '0,30 m³.'),
     '<p>Vid gränsen ligger hela flotten under ytan.</p>', PL, svar=(0.3, 'm³', 2), kg=W)
kort('6.736', 'arkimedes', *LK, 'stålkula som släpps i vatten', 3,
     '<p>En stålkula släpps i vatten. Hur stor är dess acceleration nedåt i början, innan vattnets motstånd har börjat verka?</p>',
     facit([('Resulterande kraft: \\(mg-F_L=(\\rho_s-\\rho_v)Vg\\)', 'Massan är \\(\\rho_sV\\).'),
            ('Newtons andra lag', '$$a=g\\left(1-\\frac{\\rho_v}{\\rho_s}\\right)=9{,}82\\cdot\\left(1-\\frac{1000}{7800}\\right)\\approx8{,}56\\ \\mathrm{m/s^2}')], '8,56 m/s².'),
     '<p>Kulans volym tar ut sig. Skriv massan och lyftkraften med volymen.</p>', PL, svar=(G * (1 - 1000 / 7800), 'm/s²', 2),
     kg='Stålets densitet är 7800 kg/m³ och vattnets 1000 kg/m³.')
kort('6.737', 'arkimedes', *BL, 'varmluftsballongens bärförmåga', 3,
     '<p>En varmluftsballong har volymen 2 500 m³. Uteluften har densiteten 1,25 kg/m³ och den varma luften inuti 0,95 kg/m³. Hur stor massa kan ballongen bära, hölje, korg och passagerare tillsammans?</p>',
     facit([('Kraftjämvikt: \\(\\rho_{\\text{ute}}Vg=\\rho_{\\text{inne}}Vg+mg\\)', '$$m=(1{,}25-0{,}95)\\cdot2\\,500=750\\ \\mathrm{kg}')], '750 kg.'),
     '<p>Lyftkraften ska bära den varma luften och allt annat.</p>', PL, svar=(750, 'kg', 2))

for u in NV.NY:
    u['kap'] = 6
    if u['id'] == '6.730':  # testet jämför exakt; lagra oavrundat
        u['rättSvar'] = (1 - 917 / 1025) * 100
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
    for omr in ('vatsketryck', 'arkimedes'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('vatsketryck', 'arkimedes')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_VATSKETRYCK_ARKIMEDES_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
