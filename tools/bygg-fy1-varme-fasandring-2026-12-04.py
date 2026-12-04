"""Fy1 kapitel 7: nya varierade kort i värme och fasändring (2026-12-04, omgång 10).

Användaren 2026-12-04: ”fortsätt där” (kapitel 6 och 7). varme hade 23 kort på nivå 1 och fasandring 27. Tabellvärden
(specifik värmekapacitet, smältvärme, ångbildningsvärme) står bara i kgInstruktion (beslut 2026-11-23). Testerna
fysik1-varme och fysik1-fasandring jämför rättSvar exakt med oberoende beräkningar, så rättSvar lagras oavrundat, och de
läser det första talet efter ”Svar:”. Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py.
Logg: agent/FY1_VARME_FASANDRING_2026-12-04.md. python tools/bygg-fy1-varme-fasandring-2026-12-04.py [--skriv]"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('nv', os.path.join(HERE, 'bygg-fy1-newton-variation-2026-12-04.py'))
NV = importlib.util.module_from_spec(_s)
_s.loader.exec_module(NV)
NV.NY.clear()
facit, A = NV.facit, NV.A
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
SV = ('Specifik värmekapacitet', 'varme__specifik_varmekapacitet')
VB = ('Värmebalans och termisk jämvikt', 'varme__varmebalans_och_termisk_jamvikt')
EV = ('Effekt och verkningsgrad vid uppvärmning', 'varme__effekt_och_verkningsgrad_vid_uppvarmning')
LV = ('Latent värme', 'fasandring__latent_varme')
EK = ('Energikedjor och värmebalans med fasövergång', 'fasandring__energikedjor_och_varmebalans_med_fasovergang')
CMT = 'Energi vid temperaturändring: \\(E=cm\\Delta T\\)'
BAL = 'Värmebalans: \\(E_{\\text{avgiven}}=E_{\\text{upptagen}}\\)'
EFF = 'Effekt: \\(P=\\dfrac{E}{t}\\)'
ETA = 'Verkningsgrad: \\(\\eta=\\dfrac{E_{\\text{nyttig}}}{E_{\\text{tillförd}}}\\)'
SM = 'Smältning: \\(E=l_s m\\)'
AN = 'Förångning: \\(E=l_å m\\)'
CV = 'Vattnets specifika värmekapacitet är 4180 J/(kg·K).'
CVK = 'Vattnets specifika värmekapacitet är 4,18 kJ/(kg·K).'
LS = 'Isens smältvärme är 334 kJ/kg.'
LA = 'Vattnets ångbildningsvärme är 2260 kJ/kg.'
CIS = 'Isens specifika värmekapacitet är 2,10 kJ/(kg·K).'


def kort(id_, omr, familj, nyckel, typ, tn, t, s, h, formaga, svar=None, alt=None, kg=None):
    NV.kort(id_, omr, familj, nyckel, typ, tn, t, s, h, formaga, svar=svar, alt=alt, kg=kg)
    u = NV.NY[-1]
    u['kap'] = 7
    if svar:
        u['rättSvar'] = svar[0]  # oavrundat: testerna jämför exakt


# ======================== Värme ========================
kort('7.240', 'varme', *SV, 'vatten i en kastrull', 1,
     '<p>Man värmer 2,0 kg vatten i en kastrull från 20 °C till 70 °C. Hur mycket energi tar vattnet upp?</p>',
     facit([(CMT, '$$E=4180\\cdot2{,}0\\cdot50=418\\,000\\ \\mathrm J=418\\ \\mathrm{kJ}')], '418 kJ.'),
     '<p>Temperaturändringen är 50 K.</p>', P, svar=(2.0 * 4180 * 50 / 1000, 'kJ', 2), kg=CV)
kort('7.241', 'varme', *SV, 'kopparkastrull som värms', 1,
     '<p>En kopparkastrull med massan 1,2 kg värms 80 K. Hur mycket energi tar kastrullen upp?</p>',
     facit([(CMT, '$$E=385\\cdot1{,}2\\cdot80=36\\,960\\ \\mathrm J\\approx37{,}0\\ \\mathrm{kJ}')], '37,0 kJ.'),
     '<p>Slå upp kopparns specifika värmekapacitet.</p>', P, svar=(1.2 * 385 * 80 / 1000, 'kJ', 2), kg='Kopparns specifika värmekapacitet är 385 J/(kg·K).')
kort('7.242', 'varme', *SV, 'temperaturökning ur tillförd energi', 1,
     '<p>Vatten med massan 0,50 kg tar upp 20,9 kJ. Hur mycket ökar vattnets temperatur?</p>',
     facit([(CMT + ', lös ut \\(\\Delta T\\)', '$$\\Delta T=\\frac{20\\,900}{4180\\cdot0{,}50}=10{,}0\\ \\mathrm K')], '10,0 K.'),
     '<p>Lös ut temperaturändringen.</p>', P, svar=(20900 / (4180 * 0.5), 'K', 2), kg=CV)
kort('7.243', 'varme', *SV, 'vilket ämne blir varmast', 1,
     '<p>Lika stora massor av vatten, aluminium, järn och koppar tar upp lika mycket energi. Vilket ämne får störst temperaturökning?</p>',
     facit([(CMT + ', lös ut \\(\\Delta T=\\dfrac{E}{cm}\\)', 'Med samma energi och massa blir temperaturökningen störst för ämnet med minst specifik värmekapacitet, alltså koppar.')],
           'Koppar.'),
     '<p>Jämför de specifika värmekapaciteterna.</p>', B,
     alt=[A('Vatten', False, 'Vatten har störst specifik värmekapacitet och får minst temperaturökning.'),
          A('Aluminium', False, 'Aluminium har större specifik värmekapacitet än järn och koppar.'),
          A('Järn', False, 'Järn har lite större specifik värmekapacitet än koppar.'),
          A('Koppar', True, 'Rätt. Koppar har minst specifik värmekapacitet.')],
     kg='Specifik värmekapacitet i J/(kg·K): vatten 4180, aluminium 900, järn 450, koppar 385.')
kort('7.244', 'varme', *SV, 'järnspik som svalnar', 1,
     '<p>En järnspik med massan 12 g svalnar från 220 °C till 20 °C. Hur mycket energi avger den?</p>',
     facit([(CMT, '$$E=450\\cdot0{,}012\\cdot200=1\\,080\\ \\mathrm J')], '1 080 J.'),
     '<p>Massan ska vara i kilogram.</p>', P, svar=(0.012 * 450 * 200, 'J', 2), kg='Järnets specifika värmekapacitet är 450 J/(kg·K).')
kort('7.245', 'varme', *SV, 'specifik värmekapacitet ur ett försök', 1,
     '<p>Ett ämne med massan 0,40 kg tar upp 6,0 kJ när temperaturen ökar 25 K. Vilken specifik värmekapacitet har ämnet?</p>',
     facit([(CMT + ', lös ut \\(c\\)', '$$c=\\frac{6\\,000}{0{,}40\\cdot25}=600\\ \\mathrm{J/(kg\\cdot K)}')], '600 J/(kg·K).'),
     '<p>Lös ut \\(c\\) ur formeln.</p>', P, svar=(6000 / (0.4 * 25), 'J/(kg·K)', 2))
kort('7.246', 'varme', *SV, 'hur mycket vatten som kan värmas', 1,
     '<p>Hur stor massa vatten kan värmas 30 K med energin 250 kJ?</p>',
     facit([(CMT + ', lös ut \\(m\\)', '$$m=\\frac{250\\,000}{4180\\cdot30}\\approx1{,}99\\ \\mathrm{kg}')], '1,99 kg.'),
     '<p>Lös ut massan ur formeln.</p>', P, svar=(250000 / (4180 * 30), 'kg', 2), kg=CV)
kort('7.247', 'varme', *SV, 'aluminiumform i ugnen', 1,
     '<p>En form av aluminiumfolie har massan 0,050 kg och värms i ugnen från 20 °C till 200 °C. Hur mycket energi tar formen upp?</p>',
     facit([(CMT, '$$E=900\\cdot0{,}050\\cdot180=8\\,100\\ \\mathrm J')], '8 100 J.'),
     '<p>Temperaturändringen är 180 K.</p>', P, svar=(0.05 * 900 * 180, 'J', 2), kg='Aluminiumets specifika värmekapacitet är 900 J/(kg·K).')
kort('7.248', 'varme', *EV, 'vattenkokarens tid', 2,
     '<p>En vattenkokare med effekten 2,0 kW värmer 1,2 kg vatten från 15 °C till 100 °C. Hur lång tid tar det, om all energi går till vattnet?</p>',
     facit([(CMT, '$$E=4180\\cdot1{,}2\\cdot85=426\\,360\\ \\mathrm J'), (EFF + ', lös ut \\(t\\)', '$$t=\\frac{426\\,360}{2\\,000}\\approx213\\ \\mathrm s')], '213 s.'),
     '<p>Räkna ut energin först.</p>', P, svar=(1.2 * 4180 * 85 / 2000, 's', 2), kg=CV)
kort('7.249', 'varme', *VB, 'blanda varmt och kallt vatten', 2,
     '<p>Man blandar 3,0 kg vatten vid 60 °C med 1,0 kg vatten vid 20 °C. Ingen värme går förlorad. Vilken blir sluttemperaturen?</p>',
     facit([(BAL, '$$4180\\cdot3{,}0\\cdot(60-T)=4180\\cdot1{,}0\\cdot(T-20)'), ('Lös ut \\(T\\)', '$$T=\\frac{3{,}0\\cdot60+1{,}0\\cdot20}{4{,}0}=50\\ ^\\circ\\mathrm C')], '50 °C.'),
     '<p>Det varma vattnet avger lika mycket energi som det kalla tar upp.</p>', P, svar=(50, '°C', 2), kg=CV)
kort('7.250', 'varme', *VB, 'kopparbit i vatten', 2,
     '<p>En kopparbit med massan 0,20 kg och temperaturen 100 °C läggs i 0,50 kg vatten vid 20 °C. Ingen värme går förlorad. Vilken blir sluttemperaturen?</p>',
     facit([(BAL, '$$385\\cdot0{,}20\\cdot(100-T)=4180\\cdot0{,}50\\cdot(T-20)'), ('Lös ut \\(T\\)', '$$T=\\frac{7\\,700+41\\,800}{77+2\\,090}\\approx22{,}8\\ ^\\circ\\mathrm C')], '22,8 °C.'),
     '<p>Kopparn avger lika mycket energi som vattnet tar upp.</p>', P, svar=(49500 / 2167, '°C', 2),
     kg='Specifik värmekapacitet: koppar 385 och vatten 4180 J/(kg·K).')
kort('7.251', 'varme', *EV, 'spisplattans verkningsgrad', 2,
     '<p>En spisplatta med effekten 1,5 kW värmer 1,0 kg vatten från 20 °C till 100 °C på 5,0 minuter. Hur stor är verkningsgraden?</p>',
     facit([(CMT, '$$E_{\\text{nyttig}}=4180\\cdot1{,}0\\cdot80=334\\,400\\ \\mathrm J'),
            ('Tillförd energi: \\(E=Pt\\)', '$$E=1\\,500\\cdot300=450\\,000\\ \\mathrm J'), (ETA, '$$\\eta=\\frac{334\\,400}{450\\,000}\\approx74{,}3\\ \\%')], '74,3 %.'),
     '<p>Jämför energin som vattnet tar upp med energin plattan använder.</p>', P, svar=(334400 / 450000 * 100, '%', 2), kg=CV)
kort('7.252', 'varme', *EV, 'akvariets värmare', 2,
     '<p>Ett akvarium innehåller 60 kg vatten. Under en timme blir vattnet 2,0 °C varmare. Hur stor effekt tar vattnet upp i medel?</p>',
     facit([(CMT, '$$E=4180\\cdot60\\cdot2{,}0=501\\,600\\ \\mathrm J'), (EFF, '$$P=\\frac{501\\,600}{3\\,600}\\approx139\\ \\mathrm W')], '139 W.'),
     '<p>En timme är 3 600 s.</p>', P, svar=(4180 * 60 * 2 / 3600, 'W', 2), kg=CV)
kort('7.253', 'varme', *SV, 'okänd vätska och doppvärmare', 2,
     '<p>En doppvärmare ger effekten 150 W till 0,30 kg av en vätska under 2,0 minuter. Vätskans temperatur ökar 20 K. Vilken specifik värmekapacitet har vätskan?</p>',
     facit([('Tillförd energi: \\(E=Pt\\)', '$$E=150\\cdot120=18\\,000\\ \\mathrm J'), (CMT + ', lös ut \\(c\\)', '$$c=\\frac{18\\,000}{0{,}30\\cdot20}=3\\,000\\ \\mathrm{J/(kg\\cdot K)}')],
           '3 000 J/(kg·K).'),
     '<p>Räkna först ut hur mycket energi värmaren ger.</p>', P, svar=(18000 / (0.3 * 20), 'J/(kg·K)', 2))
kort('7.254', 'varme', *VB, 'hur mycket kallt vatten som behövs', 3,
     '<p>Du har 2,5 kg vatten vid 80 °C och vill få vatten vid 35 °C genom att hälla i kallt vatten vid 10 °C. Hur mycket kallt vatten behövs? Ingen värme går förlorad.</p>',
     facit([(BAL, '$$4180\\cdot2{,}5\\cdot(80-35)=4180\\cdot m\\cdot(35-10)'), ('Lös ut \\(m\\)', '$$m=\\frac{2{,}5\\cdot45}{25}=4{,}5\\ \\mathrm{kg}')], '4,5 kg.'),
     '<p>Den specifika värmekapaciteten tar ut sig.</p>', PL, svar=(2.5 * 45 / 25, 'kg', 2), kg=CV)
kort('7.255', 'varme', *VB, 'järnbit i en aluminiumbägare', 3,
     '<p>En aluminiumbägare med massan 0,10 kg innehåller 0,30 kg vatten. Bägaren och vattnet har temperaturen 18 °C. En järnbit med massan 0,25 kg och temperaturen 95 °C läggs i vattnet. Ingen värme går förlorad till omgivningen. Vilken blir sluttemperaturen?</p>',
     facit([(BAL, '$$450\\cdot0{,}25\\cdot(95-T)=(900\\cdot0{,}10+4180\\cdot0{,}30)\\cdot(T-18)'),
            ('Lös ut \\(T\\)', '$$112{,}5\\cdot(95-T)=1\\,344\\cdot(T-18)\\quad\\Rightarrow\\quad T\\approx23{,}9\\ ^\\circ\\mathrm C')], '23,9 °C.'),
     '<p>Både bägaren och vattnet värms.</p>', PL, svar=((112.5 * 95 + 1344 * 18) / (112.5 + 1344), '°C', 2),
     kg='Specifik värmekapacitet: järn 450, aluminium 900 och vatten 4180 J/(kg·K).')
kort('7.256', 'varme', *EV, 'varmvattenberedarens uppvärmningstid', 3,
     '<p>En varmvattenberedare innehåller 150 kg vatten. Elementet har effekten 2,0 kW, och 80 % av energin går till vattnet. Hur många timmar tar det att värma vattnet från 10 °C till 60 °C?</p>',
     facit([(CMT, '$$E=4180\\cdot150\\cdot50=3{,}135\\cdot10^7\\ \\mathrm J'), ('Effekten till vattnet', '$$P=0{,}80\\cdot2\\,000=1\\,600\\ \\mathrm W'),
            (EFF + ', lös ut \\(t\\)', '$$t=\\frac{3{,}135\\cdot10^7}{1\\,600}\\approx19\\,600\\ \\mathrm s\\approx5{,}44\\ \\mathrm h')], '5,44 h.'),
     '<p>Bara 80 % av elementets effekt värmer vattnet.</p>', PL, svar=(4180 * 150 * 50 / 1600 / 3600, 'h', 2), kg=CV)
kort('7.257', 'varme', *EV, 'bromsskivor som värms', 3,
     '<p>En bil med massan 1 200 kg bromsar från 25 m/s till stillastående. 60 % av rörelseenergin värmer bromsskivorna, som är av järn och har massan 8,0 kg tillsammans. Hur mycket ökar skivornas temperatur?</p>',
     facit([('Rörelseenergi: \\(E_k=\\dfrac{mv^2}{2}\\)', '$$E_k=\\frac{1\\,200\\cdot25^2}{2}=375\\,000\\ \\mathrm J'),
            ('Energin till skivorna', '$$E=0{,}60\\cdot375\\,000=225\\,000\\ \\mathrm J'), (CMT + ', lös ut \\(\\Delta T\\)', '$$\\Delta T=\\frac{225\\,000}{450\\cdot8{,}0}=62{,}5\\ \\mathrm K')],
           '62,5 K.'),
     '<p>Bilens rörelseenergi blir värme.</p>', PL, svar=(0.6 * 375000 / (450 * 8), 'K', 2), kg='Järnets specifika värmekapacitet är 450 J/(kg·K).')

# ======================== Fasändring ========================
kort('7.260', 'fasandring', *LV, 'is som smälter', 1,
     '<p>Hur mycket energi behövs för att smälta 0,25 kg is som har temperaturen 0 °C?</p>',
     facit([(SM, '$$E=334\\cdot0{,}25=83{,}5\\ \\mathrm{kJ}')], '83,5 kJ.'),
     '<p>Slå upp isens smältvärme.</p>', P, svar=(334 * 0.25, 'kJ', 2), kg=LS)
kort('7.261', 'fasandring', *LV, 'vattenånga som kondenserar', 1,
     '<p>I en ångkokare kokas potatis. Under tillagningen kondenserar 0,40 kg ånga med temperaturen 100 °C mot potatisen. Hur mycket energi avger ångan när den kondenserar?</p>',
     facit([(AN, '$$E=2\\,260\\cdot0{,}40=904\\ \\mathrm{kJ}')], '904 kJ.'),
     '<p>Kondensation avger lika mycket energi som förångning kräver.</p>', P, svar=(2260 * 0.4, 'kJ', 2), kg=LA)
kort('7.262', 'fasandring', *LV, 'is som smälter av 50 kJ', 1,
     '<p>Is med temperaturen 0 °C tar upp 50 kJ. Hur mycket is smälter?</p>',
     facit([(SM + ', lös ut \\(m\\)', '$$m=\\frac{50}{334}\\approx0{,}150\\ \\mathrm{kg}')], '0,150 kg.'),
     '<p>Lös ut massan.</p>', P, svar=(50 / 334, 'kg', 2), kg=LS)
kort('7.263', 'fasandring', *LV, 'temperaturen när is smälter', 1,
     '<p>Is med temperaturen 0 °C värms och börjar smälta. Vad händer med temperaturen medan isen smälter?</p>',
     facit([('Energin går åt till fasövergången', 'Under smältningen används den tillförda energin till att bryta bindningarna i isen. Temperaturen är 0 °C tills all is har smält.')],
           'Den är oförändrad, 0 °C.'),
     '<p>Vart tar energin vägen under smältningen?</p>', B,
     alt=[A('Den stiger hela tiden', False, 'Energin går till smältningen, inte till att höja temperaturen.'),
          A('Den är oförändrad, 0 °C', True, 'Rätt.'),
          A('Den sjunker', False, 'Temperaturen sjunker inte när energi tillförs.'),
          A('Den stiger först och sjunker sedan', False, 'Temperaturen är konstant under hela smältningen.')])
kort('7.264', 'fasandring', *LV, 'smältvärme ur ett försök', 1,
     '<p>Ett ämne med massan 0,20 kg är vid sin smältpunkt. Det smälter helt när det tar upp 18 kJ. Hur stort är ämnets smältvärme?</p>',
     facit([(SM + ', lös ut \\(l_s\\)', '$$l_s=\\frac{18}{0{,}20}=90\\ \\mathrm{kJ/kg}')], '90 kJ/kg.'),
     '<p>Dela energin med massan.</p>', P, svar=(90, 'kJ/kg', 2))
kort('7.265', 'fasandring', *LV, 'vatten som kokar bort', 1,
     '<p>Vatten med temperaturen 100 °C tillförs 1,13 MJ. Hur mycket vatten kokar bort?</p>',
     facit([(AN + ', lös ut \\(m\\)', '$$m=\\frac{1\\,130}{2\\,260}=0{,}500\\ \\mathrm{kg}')], '0,500 kg.'),
     '<p>Gör om MJ till kJ.</p>', P, svar=(1130 / 2260, 'kg', 2), kg=LA)
kort('7.266', 'fasandring', *LV, 'bly som smälter', 1,
     '<p>En blybit med massan 2,0 kg har nått sin smältpunkt. Hur mycket energi behövs för att den ska smälta helt?</p>',
     facit([(SM, '$$E=23\\cdot2{,}0=46\\ \\mathrm{kJ}')], '46 kJ.'),
     '<p>Slå upp blyets smältvärme.</p>', P, svar=(46, 'kJ', 2), kg='Blyets smältvärme är 23 kJ/kg.')
kort('7.267', 'fasandring', *LV, 'kallt efter ett bad', 1,
     '<p>Varför känns det kallt när man kommer upp ur vattnet en blåsig sommardag?</p>',
     facit([('Avdunstning kräver energi', 'Vattnet på huden förångas. Energin till förångningen tas från huden, som då kyls.')], 'Vattnet avdunstar och tar energi från huden.'),
     '<p>Vad behövs för att vatten ska övergå till ånga?</p>', B,
     alt=[A('Vattnet avdunstar och tar energi från huden', True, 'Rätt.'),
          A('Vinden är alltid kallare än vattnet', False, 'Det kan kännas kallt även när luften är varmare än vattnet.'),
          A('Huden blir blöt och leder bort kyla', False, 'Kyla leds inte. Det är energi som förs bort från huden.'),
          A('Vattnet kondenserar på huden', False, 'Kondensation avger energi och värmer i stället.')])
kort('7.268', 'fasandring', *EK, 'is från −10 °C till vatten', 2,
     '<p>Is med massan 0,30 kg och temperaturen −10 °C ska värmas och smälta till vatten med temperaturen 0 °C. Hur mycket energi behövs?</p>',
     facit([('Värm isen: \\(E=cm\\Delta T\\)', '$$E_1=2{,}10\\cdot0{,}30\\cdot10=6{,}3\\ \\mathrm{kJ}'), (SM, '$$E_2=334\\cdot0{,}30=100{,}2\\ \\mathrm{kJ}'),
            ('Lägg ihop', '$$E=6{,}3+100{,}2=106{,}5\\ \\mathrm{kJ}')], '106,5 kJ.'),
     '<p>Dela upp i två steg: uppvärmning av isen och smältning.</p>', P, svar=(2.1 * 0.3 * 10 + 334 * 0.3, 'kJ', 2), kg=CIS + ' ' + LS)
kort('7.269', 'fasandring', *EK, 'värma och förånga vatten', 2,
     '<p>Hur mycket energi behövs för att värma 0,50 kg vatten från 20 °C till 100 °C och sedan förånga allt?</p>',
     facit([('Värm vattnet: \\(E=cm\\Delta T\\)', '$$E_1=4{,}18\\cdot0{,}50\\cdot80=167{,}2\\ \\mathrm{kJ}'), (AN, '$$E_2=2\\,260\\cdot0{,}50=1\\,130\\ \\mathrm{kJ}'),
            ('Lägg ihop', '$$E=167{,}2+1\\,130\\approx1\\,300\\ \\mathrm{kJ}')], '1 300 kJ.'),
     '<p>Förångningen kräver mycket mer energi än uppvärmningen.</p>', P, svar=(4.18 * 0.5 * 80 + 2260 * 0.5, 'kJ', 2), kg=CVK + ' ' + LA)
kort('7.270', 'fasandring', *EK, 'vattenkokare som kokar bort vatten', 2,
     '<p>En vattenkokare med effekten 2,2 kW innehåller 0,40 kg vatten som redan har temperaturen 100 °C. Hur lång tid tar det att koka bort allt vatten?</p>',
     facit([(AN, '$$E=2\\,260\\cdot0{,}40=904\\ \\mathrm{kJ}'), (EFF + ', lös ut \\(t\\)', '$$t=\\frac{904\\,000}{2\\,200}\\approx411\\ \\mathrm s')], '411 s.'),
     '<p>Räkna ut energin för förångningen.</p>', P, svar=(2260 * 0.4 * 1000 / 2200, 's', 2), kg=LA)
kort('7.271', 'fasandring', *EK, 'isbit i en dryck', 2,
     '<p>En isbit med massan 40 g och temperaturen 0 °C läggs i en dryck. Hur mycket energi tar isbiten upp när den smälter och smältvattnet värms till 8,0 °C?</p>',
     facit([(SM, '$$E_1=334\\cdot0{,}040=13{,}36\\ \\mathrm{kJ}'), ('Värm smältvattnet: \\(E=cm\\Delta T\\)', '$$E_2=4{,}18\\cdot0{,}040\\cdot8{,}0\\approx1{,}34\\ \\mathrm{kJ}'),
            ('Lägg ihop', '$$E\\approx14{,}7\\ \\mathrm{kJ}')], '14,7 kJ.'),
     '<p>Först smälter isen, sedan värms vattnet.</p>', P, svar=(334 * 0.04 + 4.18 * 0.04 * 8, 'kJ', 2), kg=LS + ' ' + CVK)
kort('7.272', 'fasandring', *EK, 'ånga som kondenserar och svalnar', 2,
     '<p>Vattenånga med massan 20 g och temperaturen 100 °C kondenserar och svalnar till vatten med temperaturen 40 °C. Hur mycket energi avges?</p>',
     facit([(AN, '$$E_1=2\\,260\\cdot0{,}020=45{,}2\\ \\mathrm{kJ}'), ('Vattnet svalnar: \\(E=cm\\Delta T\\)', '$$E_2=4{,}18\\cdot0{,}020\\cdot60\\approx5{,}02\\ \\mathrm{kJ}'),
            ('Lägg ihop', '$$E\\approx50{,}2\\ \\mathrm{kJ}')], '50,2 kJ.'),
     '<p>Dela upp i kondensation och avsvalning.</p>', P, svar=(2260 * 0.02 + 4.18 * 0.02 * 60, 'kJ', 2), kg=LA + ' ' + CVK)
kort('7.273', 'fasandring', *EK, 'is i en mikrovågsugn', 2,
     '<p>En mikrovågsugn ger effekten 600 W till 0,20 kg is med temperaturen 0 °C. Hur lång tid tar det innan all is har smält?</p>',
     facit([(SM, '$$E=334\\cdot0{,}20=66{,}8\\ \\mathrm{kJ}'), (EFF + ', lös ut \\(t\\)', '$$t=\\frac{66\\,800}{600}\\approx111\\ \\mathrm s')], '111 s.'),
     '<p>Räkna ut energin för smältningen.</p>', P, svar=(334 * 0.2 * 1000 / 600, 's', 2), kg=LS)
kort('7.274', 'fasandring', *EK, 'isens temperatur i en frys', 3,
     '<p>En frys tar bort 120 kJ från 0,30 kg vatten som har temperaturen 0 °C. Vilken temperatur får isen?</p>',
     facit([('Allt vatten fryser: \\(E=l_s m\\)', '$$E_1=334\\cdot0{,}30=100{,}2\\ \\mathrm{kJ}'),
            ('Resten kyler isen: \\(E=cm\\Delta T\\)', '$$\\Delta T=\\frac{120-100{,}2}{2{,}10\\cdot0{,}30}\\approx31{,}4\\ \\mathrm K'),
            ('Sluttemperaturen', '$$T=0-31{,}4=-31{,}4\\ ^\\circ\\mathrm C')], '−31,4 °C.'),
     '<p>Räcker energin för att frysa allt vatten? Vad händer med resten?</p>', PL, svar=(-(120 - 334 * 0.3) / (2.1 * 0.3), '°C', 2), kg=LS + ' ' + CIS)
kort('7.275', 'fasandring', *EK, 'is som kyler en läsk', 3,
     '<p>Hur mycket is med temperaturen 0 °C behövs för att kyla 0,50 kg läsk från 25 °C till 5,0 °C? Räkna med att läsken har samma specifika värmekapacitet som vatten och att ingen värme går förlorad.</p>',
     facit([('Läsken avger: \\(E=cm\\Delta T\\)', '$$E=4{,}18\\cdot0{,}50\\cdot20=41{,}8\\ \\mathrm{kJ}'),
            (BAL + ': isen smälter och värms till 5,0 °C', '$$m\\cdot(334+4{,}18\\cdot5{,}0)=41{,}8'), ('Lös ut \\(m\\)', '$$m\\approx0{,}118\\ \\mathrm{kg}')], '0,118 kg.'),
     '<p>Isen ska både smälta och värmas till sluttemperaturen.</p>', PL, svar=(41.8 / (334 + 4.18 * 5), 'kg', 2), kg=LS + ' ' + CVK)
kort('7.276', 'fasandring', *EK, 'ånga som värmer vatten', 3,
     '<p>Vattenånga med temperaturen 100 °C leds ned i 2,0 kg vatten med temperaturen 15 °C tills vattnet har temperaturen 60 °C. Hur stor massa ånga har kondenserat? Ingen värme går förlorad.</p>',
     facit([(BAL, '$$m\\cdot(2\\,260+4{,}18\\cdot40)=4{,}18\\cdot2{,}0\\cdot45'), ('Lös ut \\(m\\)', '$$m=\\frac{376{,}2}{2\\,427{,}2}\\approx0{,}155\\ \\mathrm{kg}')], '0,155 kg.'),
     '<p>Ångan kondenserar och svalnar sedan från 100 °C till 60 °C.</p>', PL, svar=(4.18 * 2 * 45 / (2260 + 4.18 * 40), 'kg', 2), kg=LA + ' ' + CVK)
kort('7.277', 'fasandring', *EK, 'från is till ånga', 3,
     '<p>Hur mycket energi behövs för att omvandla 1,5 kg is med temperaturen −20 °C till vattenånga med temperaturen 100 °C?</p>',
     facit([('Fyra steg per kilogram', '$$2{,}10\\cdot20+334+4{,}18\\cdot100+2\\,260=3\\,054\\ \\mathrm{kJ/kg}'), ('Multiplicera med massan', '$$E=1{,}5\\cdot3\\,054\\approx4\\,580\\ \\mathrm{kJ}')],
           '4 580 kJ.'),
     '<p>Isen värms, smälter, vattnet värms och förångas.</p>', PL, svar=(1.5 * (2.1 * 20 + 334 + 4.18 * 100 + 2260), 'kJ', 2), kg=CIS + ' ' + LS + ' ' + CVK + ' ' + LA)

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
    for omr in ('varme', 'fasandring'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        _, slut = dec.raw_decode(src, src.rindex('{', 0, m))
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('varme', 'fasandring')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_VARME_FASANDRING_2026-12-04.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
