"""Fy1 kapitel 4: nya varierade kort i normalkraft och friktion (2026-12-04, omgång 2 efter Newtons lagar).

Användaren 2026-12-04: ”fortsätt lägg till flera uppgifter … variera kontext och vad man ska bestämma … inga
malluppgifter” och sedan ”Ja, fortsätt” (normalkraft och friktion). Normalkraft hade 25/29/18 kort på nivå 1/2/3 och
friktion bara 18 på nivå 1. Facit följer agent/FACITMALL.md. Hjälpfunktionerna kommer från
bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_NORMALKRAFT_FRIKTION_2026-12-04.md.
python tools/bygg-fy1-normalkraft-friktion-2026-12-04.py [--skriv]"""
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
kort, facit, A, svg, mark, lada, pil, etikett = NV.kort, NV.facit, NV.A, NV.svg, NV.mark, NV.lada, NV.pil, NV.etikett
G = 9.82
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
VI = ('Normalkraft vid vila', 'normalkraft__normalkraft_vid_vila')
HI = ('Normalkraft i hiss', 'normalkraft__normalkraft_i_hiss')
VG = ('Vilo- och glidfriktion', 'friktion__vilo_och_glidfriktion')
FN2 = ('Friktion och Newtons andra lag', 'friktion__friktion_och_newtons_andra_lag')
NJ = 'Kraftjämvikt vertikalt: \\(F_N=mg\\)'
N2L = 'Newtons andra lag: \\(F_{\\text{res}}=ma\\)'
NH = 'Newtons andra lag i hissen, uppåt positivt: \\(F_N-mg=ma\\)'
FR = 'Friktionskraft: \\(F_f=\\mu F_N\\)'
sin, cos, rad = math.sin, math.cos, math.radians


def fig_stapel():
    inre = '<rect x="40" y="120" width="280" height="20" fill="#c9a26b" stroke="#203746" stroke-width="1.4"/>'
    inre += lada(120, 50, 110, 70, '6,0 kg', farg='#d9b77e') + lada(140, 5, 70, 45, '4,0 kg', farg='#e6c99a')
    return svg(360, 150, inre, 'En kartong med massan 4,0 kg står ovanpå en kartong med massan 6,0 kg på en hylla.')


def fig_lada_friktion():
    inre = mark(440, 130) + lada(170, 70, 100, 60, '30 kg') + pil(270, 100, 380, 100) + etikett(330, 88, '150 N')
    inre += etikett(330, 158, 'friktionstal 0,35', stl=12)
    return svg(440, 170, inre, 'En låda med massan 30 kg skjuts åt höger med kraften 150 N. Friktionstalet mot golvet är 0,35.')


def fig_pulka_snett():
    inre = mark(440, 122)
    inre += '<path d="M120,100 L230,100 L242,122 L120,122 Z" fill="#5b9bd5" stroke="#203746" stroke-width="1.6"/>'
    inre += etikett(178, 116, '8,0 kg', stl=12)
    x2, y2 = 242 + 150 * cos(rad(35)), 108 - 150 * sin(rad(35))
    inre += pil(242, 108, x2, y2) + etikett(x2 + 10, y2 + 6, '30 N', anchor='start')
    inre += f'<line x1="242" y1="108" x2="330" y2="108" stroke="#8a96a3" stroke-width="1.4" stroke-dasharray="5 4"/>'
    inre += '<path d="M290,108 Q292,94 281.3,80.5" fill="none" stroke="#203746" stroke-width="1.4"/>'
    inre += etikett(306, 96, '35°', stl=12)
    return svg(440, 160, inre, 'En pulka med massan 8,0 kg dras med ett rep. Kraften i repet är 30 N och repet bildar vinkeln 35° med marken.')


def fig_klossar():
    inre = mark(480, 130) + lada(90, 80, 80, 50, '2,0 kg', farg='#7fb3e0') + lada(250, 75, 90, 55, '3,0 kg')
    inre += '<line x1="170" y1="104" x2="250" y2="104" stroke="#b25c17" stroke-width="2"/>' + etikett(210, 96, 'snöre', farg='#b25c17', stl=12)
    inre += pil(340, 104, 440, 104) + etikett(395, 92, '30 N')
    return svg(480, 160, inre, 'Två klossar med massorna 2,0 kg och 3,0 kg sitter ihop med ett snöre. Den främre klossen dras åt höger med 30 N.')


# ======================== Normalkraft ========================
kort('4.1100', 'normalkraft', *VI, 'tvättmaskin på golvet', 1,
     '<p>En tvättmaskin med massan 78 kg står på golvet. Hur stor normalkraft verkar från golvet på tvättmaskinen?</p>',
     facit([(NJ, '$$F_N=78\\cdot9{,}82\\approx766\\ \\mathrm N')], 'Ungefär 770 N.'),
     '<p>Tvättmaskinen står stilla. Vilken kraft tar ut tyngdkraften?</p>', P, svar=(78 * G, 'N', 2))
kort('4.1101', 'normalkraft', *VI, 'akvarium på ett bord', 1,
     '<p>Ett akvarium fyllt med vatten har massan 145 kg och står på ett stadigt bord. Hur stor kraft trycker bordet uppåt på akvariet med?</p>',
     facit([(NJ, '$$F_N=145\\cdot9{,}82\\approx1\\,424\\ \\mathrm N')], 'Ungefär 1 420 N.'),
     '<p>Bordets kraft uppåt är normalkraften.</p>', P, svar=(145 * G, 'N', 3))
kort('4.1102', 'normalkraft', *VI, 'en bok till ovanpå', 1,
     '<p>En bok ligger på ett bord. Du lägger ytterligare en bok ovanpå den. Vad händer med normalkraften från bordet på den undre boken?</p>',
     facit([(NJ + ' för båda böckerna', 'Bordet måste nu bära båda böckernas tyngd. Normalkraften på den undre boken ökar med den övre bokens tyngd.')],
           'Den ökar lika mycket som den övre bokens tyngd.'),
     '<p>Vad måste bordet bära efter att du lagt dit den andra boken?</p>', B,
     alt=[A('Den är oförändrad', False, 'Bordet måste bära även den övre boken.'),
          A('Den ökar lika mycket som den övre bokens tyngd', True, 'Rätt.'),
          A('Den minskar', False, 'Mer tyngd ovanifrån ger större normalkraft, inte mindre.'),
          A('Den fördubblas alltid', False, 'Bara om böckerna väger lika mycket.')])
kort('4.1103', 'normalkraft', *VI, 'resväskans massa ur normalkraften', 1,
     '<p>Normalkraften från golvet på en resväska som står stilla är 216 N. Vilken massa har resväskan?</p>',
     facit([(NJ + ', lös ut \\(m\\)', '$$m=\\frac{216}{9{,}82}\\approx22\\ \\mathrm{kg}')], '22 kg.'),
     '<p>Normalkraften är lika stor som tyngdkraften.</p>', P, svar=(216 / G, 'kg', 2))
kort('4.1104', 'normalkraft', *VI, 'två kartonger på en hylla', 1,
     '<p>Två kartonger står ovanpå varandra på en hylla.</p>' + fig_stapel()
     + '<p>Hur stor normalkraft verkar från hyllan på den undre kartongen?</p>',
     facit([(NJ + ' för båda kartongerna', '$$F_N=(6{,}0+4{,}0)\\cdot9{,}82=98{,}2\\ \\mathrm N')], '98 N.'),
     '<p>Hyllan bär båda kartongerna.</p>', P, svar=(10 * G, 'N', 2))
kort('4.1105', 'normalkraft', *VI, 'skrapa mot en fönsterruta', 1,
     '<p>En fönsterputsare trycker en skrapa mot en vertikal fönsterruta med kraften 35 N, vinkelrätt mot rutan. Hur stor normalkraft verkar från rutan på skrapan?</p>',
     facit([('Normalkraften är vinkelrät mot ytan', 'Skrapan rör sig inte in i rutan, så rutan trycker tillbaka lika hårt som skrapan trycks mot den.'),
            ('Kraftjämvikt vinkelrätt mot rutan: \\(F_N=F\\)', '$$F_N=35\\ \\mathrm N')], '35 N.'),
     '<p>Normalkraften behöver inte vara riktad uppåt. Vilken kraft tar den ut här?</p>', B, svar=(35, 'N', 2))
kort('4.1106', 'normalkraft', *VI, 'normalkraft på varje hov', 2,
     '<p>En häst med massan 540 kg står stilla med alla fyra hovarna på marken. Anta att tyngden fördelas lika på hovarna. Hur stor normalkraft verkar på varje hov?</p>',
     facit([(NJ + ' för hela hästen', '$$F_N=540\\cdot9{,}82\\approx5\\,303\\ \\mathrm N'),
            ('Dela på fyra hovar', '$$\\frac{5\\,303}{4}\\approx1\\,326\\ \\mathrm N')], 'Ungefär 1 300 N.'),
     '<p>Räkna ut den totala normalkraften först.</p>', P, svar=(540 * G / 4, 'N', 2))
kort('4.1107', 'normalkraft', *VI, 'kasse som lyfts utan att lämna golvet', 2,
     '<p>Du drar rakt uppåt i en kasse med massan 9,0 kg med kraften 50 N, men kassen lämnar inte golvet. Hur stor är normalkraften från golvet på kassen?</p>',
     facit([('Kraftjämvikt vertikalt: \\(F_N+F=mg\\)', '$$F_N=9{,}0\\cdot9{,}82-50\\approx38\\ \\mathrm N')], '38 N.'),
     '<p>Både golvet och du hjälper till att hålla upp kassen.</p>', P, svar=(9 * G - 50, 'N', 2))
kort('4.1108', 'normalkraft', *VI, 'resväska som trycks ihop', 2,
     '<p>För att få igen locket trycker du rakt nedåt på en resväska med kraften 120 N. Resväskan har massan 14 kg och står på golvet. Hur stor är normalkraften från golvet?</p>',
     facit([('Kraftjämvikt vertikalt: \\(F_N=mg+F\\)', '$$F_N=14\\cdot9{,}82+120\\approx257\\ \\mathrm N')], 'Ungefär 260 N.'),
     '<p>Golvet måste ta upp både tyngden och din kraft nedåt.</p>', P, svar=(14 * G + 120, 'N', 2))
kort('4.1109', 'normalkraft', *HI, 'hiss som accelererar uppåt', 2,
     '<p>Leo har massan 48 kg och står i en hiss som accelererar uppåt med 1,2 m/s². Hur stor är normalkraften från hissgolvet på Leo?</p>',
     facit([(NH, '$$F_N=m(g+a)=48\\cdot(9{,}82+1{,}2)\\approx529\\ \\mathrm N')], 'Ungefär 530 N.'),
     '<p>Golvet måste både bära Leo och ge honom accelerationen uppåt.</p>', P, svar=(48 * (G + 1.2), 'N', 2))
kort('4.1110', 'normalkraft', *HI, 'låda i hiss som startar nedåt', 2,
     '<p>En låda med massan 25 kg står på golvet i en hiss. Hissen börjar åka nedåt med accelerationen 0,80 m/s². Hur stor normalkraft verkar på lådan?</p>',
     facit([('Newtons andra lag, nedåt positivt: \\(mg-F_N=ma\\)', '$$F_N=m(g-a)=25\\cdot(9{,}82-0{,}80)\\approx226\\ \\mathrm N')], 'Ungefär 230 N.'),
     '<p>Accelerationen är riktad nedåt. Blir normalkraften större eller mindre än tyngden?</p>', P, svar=(25 * (G - 0.8), 'N', 2))
kort('4.1111', 'normalkraft', *VI, 'låda på en ramp', 2,
     '<p>En låda med massan 12 kg står stilla på en ramp som lutar 25°. Hur stor är normalkraften från rampen?</p>',
     facit([('Tyngdkraftens komposant vinkelrätt mot rampen: \\(F_N=mg\\cos\\alpha\\)', '$$F_N=12\\cdot9{,}82\\cdot\\cos25^\\circ\\approx107\\ \\mathrm N')],
           'Ungefär 110 N.'),
     '<p>Dela upp tyngdkraften i en del längs rampen och en del vinkelrätt mot den.</p>', P, svar=(12 * G * cos(rad(25)), 'N', 2))
kort('4.1112', 'normalkraft', *VI, 'pulka som dras snett uppåt', 2,
     '<p>Ida drar sin pulka, som har massan 15 kg, med ett rep. Repet bildar vinkeln 30° med marken och kraften i repet är 60 N. Hur stor är normalkraften från marken på pulkan?</p>',
     facit([('Repets vertikala komposant: \\(F_y=F\\sin\\alpha\\)','$$F_y=60\\cdot\\sin30^\\circ=30\\ \\mathrm N'),
            ('Kraftjämvikt vertikalt: \\(F_N+F_y=mg\\)', '$$F_N=15\\cdot9{,}82-30\\approx117\\ \\mathrm N')], 'Ungefär 120 N.'),
     '<p>Repet drar lite uppåt. Hur stor är den vertikala delen av repkraften?</p>', P, svar=(15 * G - 30, 'N', 2))
kort('4.1113', 'normalkraft', *HI, 'massa ur vågen i en accelererande hiss', 2,
     '<p>En person står på en våg i en hiss som accelererar uppåt med 2,0 m/s². Vågen mäter normalkraften och visar 828 N. Vilken massa har personen?</p>',
     facit([(NH + ', lös ut \\(m\\)', '$$m=\\frac{F_N}{g+a}=\\frac{828}{9{,}82+2{,}0}\\approx70\\ \\mathrm{kg}')], '70 kg.'),
     '<p>Skriv normalkraften med massan som okänd.</p>', P, svar=(828 / (G + 2.0), 'kg', 2))
kort('4.1114', 'normalkraft', *VI, 'när normalkraften blir minst', 2,
     '<p>En låda med massan 10 kg står på ett horisontellt golv. I vilket fall är normalkraften från golvet minst?</p>',
     facit([('Vertikala krafter avgör normalkraften: \\(F_N=mg-F_y\\)', 'Bara en kraft med en del riktad uppåt minskar normalkraften. Ett drag snett uppåt lyfter lite i lådan.')],
           'När lådan dras med 40 N snett uppåt.'),
     '<p>Vilken av krafterna har en del som är riktad uppåt?</p>', B,
     alt=[A('När ingen annan kraft verkar', False, 'Då är normalkraften lika stor som tyngden.'),
          A('När lådan skjuts med 40 N snett nedåt', False, 'En kraft snett nedåt ökar normalkraften.'),
          A('När lådan dras med 40 N horisontellt', False, 'En horisontell kraft ändrar inte normalkraften.'),
          A('När lådan dras med 40 N snett uppåt', True, 'Rätt. Repets vertikala del bär en del av tyngden.')])
kort('4.1115', 'normalkraft', *HI, 'vågen när hissen bromsar på väg nedåt', 3,
     '<p>En våg i en hiss visar 64 kg när hissen står stilla. Vågen räknar om kraften till kilogram genom att dela med 9,82. Vad visar vågen när hissen bromsar in på väg nedåt med retardationen 1,5 m/s²?</p>',
     facit([('Accelerationen är riktad uppåt när hissen bromsar på väg nedåt', 'Uppåt positivt: \\(a=+1{,}5\\ \\mathrm{m/s^2}\\).'),
            (NH, '$$F_N=64\\cdot(9{,}82+1{,}5)\\approx724\\ \\mathrm N'),
            ('Vågens visning i kilogram', '$$\\frac{724}{9{,}82}\\approx74\\ \\mathrm{kg}')], 'Ungefär 74 kg.'),
     '<p>Åt vilket håll är accelerationen riktad när hissen bromsar på väg nedåt?</p>', PL, svar=(64 * (G + 1.5) / G, 'kg', 2))
kort('4.1116', 'normalkraft', *HI, 'vågen ur kabelkraften', 3,
     '<p>En hiss med passagerare har den totala massan 900 kg. Kabeln drar hissen uppåt med 10,5 kN. En passagerare med massan 75 kg står på en våg i hissen. Hur stor kraft visar vågen?</p>',
     facit([(N2L + ' för hela hissen', '$$a=\\frac{10\\,500-900\\cdot9{,}82}{900}\\approx1{,}85\\ \\mathrm{m/s^2}'),
            (NH + ' för passageraren', '$$F_N=75\\cdot(9{,}82+1{,}85)\\approx875\\ \\mathrm N')], 'Ungefär 880 N.'),
     '<p>Räkna först ut hissens acceleration med hela massan.</p>', PL, svar=(75 * (G + (10500 - 900 * G) / 900), 'N', 2))
kort('4.1117', 'normalkraft', *HI, 'största acceleration för ett hissgolv', 3,
     '<p>En låda med massan 40 kg står på golvet i en hiss. Golvplattan under lådan tål högst normalkraften 520 N. Hur stor acceleration uppåt får hissen högst ha?</p>',
     facit([(NH + ', lös ut \\(a\\)', '$$a=\\frac{F_N}{m}-g=\\frac{520}{40}-9{,}82\\approx3{,}2\\ \\mathrm{m/s^2}')], '3,2 m/s².'),
     '<p>Sätt normalkraften till sitt största värde och lös ut accelerationen.</p>', PL, svar=(520 / 40 - G, 'm/s²', 2))
kort('4.1118', 'normalkraft', *VI, 'dammsugare som skjuts snett nedåt', 3,
     '<p>Du skjuter en dammsugare med massan 8,0 kg framåt med kraften 45 N längs skaftet. Skaftet bildar vinkeln 40° med golvet. Hur stor är normalkraften från golvet?</p>',
     facit([('Kraftens vertikala del: \\(F_y=F\\sin\\alpha\\)', '$$F_y=45\\cdot\\sin40^\\circ\\approx28{,}9\\ \\mathrm N\\ \\text{nedåt}'),
            ('Kraftjämvikt vertikalt: \\(F_N=mg+F_y\\)', '$$F_N=8{,}0\\cdot9{,}82+28{,}9\\approx107\\ \\mathrm N')], 'Ungefär 110 N.'),
     '<p>Skaftet trycker både framåt och nedåt.</p>', PL, svar=(8 * G + 45 * sin(rad(40)), 'N', 2))
kort('4.1119', 'normalkraft', *VI, 'vågen när en hantel lyfts', 3,
     '<p>Sam har massan 60 kg och står på en våg som mäter kraft. Han lyfter en hantel med massan 12 kg så att den accelererar uppåt med 1,5 m/s². Vad visar vågen?</p>',
     facit([(N2L + ' för hanteln: \\(F-mg=ma\\)', '$$F=12\\cdot(9{,}82+1{,}5)\\approx136\\ \\mathrm N'),
            ('Newtons tredje lag', 'Hanteln trycker lika hårt nedåt på Sams händer.'),
            ('Kraftjämvikt för Sam: \\(F_N=mg+F\\)', '$$F_N=60\\cdot9{,}82+136\\approx725\\ \\mathrm N')], 'Ungefär 730 N.'),
     '<p>Hur hårt måste Sam lyfta i hanteln? Den kraften trycker också ned Sam mot vågen.</p>', PL, svar=(60 * G + 12 * (G + 1.5), 'N', 2))

# ======================== Friktion ========================
kort('4.1130', 'friktion', *VG, 'bokhylla som skjuts över golvet', 1,
     '<p>En bokhylla med massan 45 kg skjuts över golvet. Glidfriktionstalet är 0,30. Hur stor är friktionskraften?</p>',
     facit([(NJ, '$$F_N=45\\cdot9{,}82\\approx442\\ \\mathrm N'), (FR, '$$F_f=0{,}30\\cdot442\\approx133\\ \\mathrm N')], 'Ungefär 130 N.'),
     '<p>Börja med normalkraften.</p>', P, svar=(0.3 * 45 * G, 'N', 2))
kort('4.1131', 'friktion', *VG, 'friktionstal ur två krafter', 1,
     '<p>En låda glider över ett golv. Normalkraften på lådan är 240 N och friktionskraften är 72 N. Hur stort är friktionstalet?</p>',
     facit([(FR + ', lös ut \\(\\mu\\)', '$$\\mu=\\frac{72}{240}=0{,}30')], '0,30.'),
     '<p>Dela friktionskraften med normalkraften.</p>', P, svar=(0.3, None, 2))
kort('4.1132', 'friktion', *VG, 'friktion när lådan inte rör sig', 1,
     '<p>En tung låda står på golvet. Du drar horisontellt i den, men den rör sig inte. Hur stor är friktionskraften från golvet?</p>',
     facit([('Lådan står still, kraftjämvikt: \\(F_f=F\\)', 'Vilofriktionen anpassar sig och blir lika stor som dragkraften, så länge den inte överstiger sitt största värde.')],
           'Lika stor som din dragkraft.'),
     '<p>Lådan står still. Vad säger det om de horisontella krafterna?</p>', B,
     alt=[A('Noll, eftersom lådan inte rör sig', False, 'Då skulle din kraft få lådan att röra sig.'),
          A('Lika stor som din dragkraft', True, 'Rätt. Kraftjämvikt gäller.'),
          A('Alltid lika stor som μ gånger normalkraften', False, 'Det är vilofriktionens största värde, inte dess storlek nu.'),
          A('Större än din dragkraft', False, 'Då skulle lådan börja röra sig mot dig.')])
kort('4.1133', 'friktion', *VG, 'curlingsten på isen', 1,
     '<p>En curlingsten med massan 20 kg glider på isen. Friktionstalet mellan stenen och isen är 0,010. Hur stor är friktionskraften?</p>',
     facit([(NJ, '$$F_N=20\\cdot9{,}82=196{,}4\\ \\mathrm N'), (FR, '$$F_f=0{,}010\\cdot196{,}4\\approx2{,}0\\ \\mathrm N')], '2,0 N.'),
     '<p>Normalkraften är lika stor som tyngdkraften.</p>', P, svar=(0.010 * 20 * G, 'N', 2))
kort('4.1134', 'friktion', *VG, 'skåp som dras med konstant fart', 1,
     '<p>Ett skåp dras över golvet med konstant fart av en horisontell kraft på 180 N. Hur stor är friktionskraften?</p>',
     facit([('Konstant fart ger kraftjämvikt: \\(F_f=F\\)', '$$F_f=180\\ \\mathrm N')], '180 N.'),
     '<p>Vad säger Newtons första lag om krafterna när farten är konstant?</p>', B, svar=(180, 'N', 2))
kort('4.1135', 'friktion', *VG, 'vad glidfriktionen beror på', 1,
     '<p>Vilket påstående om glidfriktionen mellan en låda och ett golv stämmer bäst?</p>',
     facit([(FR, 'Friktionskraften beror på normalkraften och på friktionstalet, som bestäms av ytornas material.')],
           'Den beror på normalkraften och på materialen i ytorna.'),
     '<p>Vilka storheter finns med i formeln för friktionskraften?</p>', B,
     alt=[A('Den beror på hur stor kontaktytan är', False, 'I vår modell beror friktionen inte på kontaktytans storlek.'),
          A('Den beror på normalkraften och på materialen i ytorna', True, 'Rätt.'),
          A('Den blir större ju fortare lådan glider', False, 'I vår modell är glidfriktionen oberoende av farten.'),
          A('Den är alltid lika stor som tyngdkraften', False, 'Friktionskraften är normalkraften gånger friktionstalet.')])
kort('4.1136', 'friktion', *VG, 'löparens största friktionskraft', 1,
     '<p>Friktionstalet mellan en löparsko och torr asfalt är 0,80. Hur stor friktionskraft kan högst verka på en löpare med massan 62 kg?</p>',
     facit([(NJ, '$$F_N=62\\cdot9{,}82\\approx609\\ \\mathrm N'), (FR + ' ger det största värdet', '$$F_f=0{,}80\\cdot609\\approx487\\ \\mathrm N')],
           'Ungefär 490 N.'),
     '<p>Den största vilofriktionen är friktionstalet gånger normalkraften.</p>', P, svar=(0.8 * 62 * G, 'N', 2))
kort('4.1137', 'friktion', *VG, 'normalkraft ur friktionen på en puck', 1,
     '<p>Friktionskraften på en glidande puck är 0,085 N och friktionstalet är 0,050. Hur stor är normalkraften på pucken?</p>',
     facit([(FR + ', lös ut \\(F_N\\)', '$$F_N=\\frac{0{,}085}{0{,}050}=1{,}7\\ \\mathrm N')], '1,7 N.'),
     '<p>Lös ut normalkraften ur formeln för friktionskraften.</p>', P, svar=(1.7, 'N', 2))
kort('4.1138', 'friktion', *VG, 'bil med låsta hjul', 1,
     '<p>En bil med massan 1 300 kg glider med låsta hjul på en våt väg. Friktionstalet är 0,45. Hur stor är friktionskraften?</p>',
     facit([(NJ, '$$F_N=1\\,300\\cdot9{,}82=12\\,766\\ \\mathrm N'), (FR, '$$F_f=0{,}45\\cdot12\\,766\\approx5\\,745\\ \\mathrm N')], 'Ungefär 5 700 N.'),
     '<p>Räkna först ut normalkraften på bilen.</p>', P, svar=(0.45 * 1300 * G, 'N', 2))
kort('4.1139', 'friktion', *VG, 'hund som drar en släde', 2,
     '<p>En hund drar en släde med konstant fart över snön. Släden har massan 25 kg och friktionstalet mot snön är 0,12. Hur stor kraft drar hunden med?</p>',
     facit([(FR, '$$F_f=0{,}12\\cdot25\\cdot9{,}82\\approx29\\ \\mathrm N'), ('Konstant fart ger kraftjämvikt', 'Hunden drar lika hårt som friktionen bromsar.')],
           '29 N.'),
     '<p>Konstant fart betyder att dragkraften och friktionen är lika stora.</p>', P, svar=(0.12 * 25 * G, 'N', 2))
kort('4.1140', 'friktion', *VG, 'friktionstal ur en dynamometer', 2,
     '<p>Hanna drar en kloss med massan 0,50 kg längs ett bord med en dynamometer. Klossen glider med konstant fart och dynamometern visar 1,9 N. Hur stort är friktionstalet?</p>',
     facit([('Konstant fart: friktionskraften är 1,9 N', '$$F_N=0{,}50\\cdot9{,}82=4{,}91\\ \\mathrm N'),
            (FR + ', lös ut \\(\\mu\\)', '$$\\mu=\\frac{1{,}9}{4{,}91}\\approx0{,}39')], '0,39.'),
     '<p>Vad visar dynamometern när farten är konstant?</p>', P, svar=(1.9 / (0.5 * G), None, 2))
kort('4.1141', 'friktion', *FN2, 'låda som skjuts över ett golv', 2,
     '<p>En låda skjuts över ett golv.</p>' + fig_lada_friktion() + '<p>Hur stor acceleration får lådan?</p>',
     facit([(FR, '$$F_f=0{,}35\\cdot30\\cdot9{,}82\\approx103\\ \\mathrm N'),
            (N2L, '$$a=\\frac{150-103}{30}\\approx1{,}6\\ \\mathrm{m/s^2}')], '1,6 m/s².'),
     '<p>Räkna ut friktionskraften och sedan den resulterande kraften.</p>', P, svar=((150 - 0.35 * 30 * G) / 30, 'm/s²', 2))
kort('4.1142', 'friktion', *FN2, 'skidåkare som bromsas av friktion', 2,
     '<p>En skidåkare med massan 70 kg glider på plan mark. Friktionen bromsar med 34 N. Hur stor är retardationen?</p>',
     facit([(N2L + ', lös ut \\(a\\)', '$$a=\\frac{34}{70}\\approx0{,}49\\ \\mathrm{m/s^2}')], '0,49 m/s².'),
     '<p>Friktionen är den enda kraften i rörelseriktningen.</p>', P, svar=(34 / 70, 'm/s²', 2))
kort('4.1143', 'friktion', *VG, 'kylskåp som börjar glida', 2,
     '<p>Ett kylskåp med massan 85 kg står på golvet. Det börjar glida först när Omar skjuter horisontellt med 330 N. Hur stort är vilofriktionstalet?</p>',
     facit([(NJ, '$$F_N=85\\cdot9{,}82\\approx835\\ \\mathrm N'),
            ('Största vilofriktion: \\(F_f=\\mu_s F_N\\)', '$$\\mu_s=\\frac{330}{835}\\approx0{,}40')], '0,40.'),
     '<p>Precis när skåpet börjar glida är vilofriktionen som störst.</p>', P, svar=(330 / (85 * G), None, 2))
kort('4.1144', 'friktion', *FN2, 'pulka som dras snett med konstant fart', 2,
     '<p>En pulka dras med konstant fart över snön.</p>' + fig_pulka_snett() + '<p>Hur stor är friktionskraften på pulkan?</p>',
     facit([('Repets horisontella komposant: \\(F_x=F\\cos\\alpha\\)', '$$F_x=30\\cdot\\cos35^\\circ\\approx24{,}6\\ \\mathrm N'),
            ('Konstant fart ger kraftjämvikt: \\(F_f=F_x\\)', 'Friktionen är lika stor som repkraftens horisontella del.')], 'Ungefär 25 N.'),
     '<p>Bara den horisontella delen av repkraften drar pulkan framåt.</p>', P, svar=(30 * cos(rad(35)), 'N', 2))
kort('4.1145', 'friktion', *FN2, 'hur långt en curlingsten glider', 3,
     '<p>En curlingsten släpps med farten 3,0 m/s. Friktionstalet mot isen är 0,015. Hur långt glider stenen innan den stannar?</p>',
     facit([('Friktionen ger retardationen: \\(a=\\mu g\\)', '$$a=0{,}015\\cdot9{,}82\\approx0{,}147\\ \\mathrm{m/s^2}'),
            ('Tidlösa formeln: \\(v^2=v_0^2+2as\\)', '$$s=\\frac{v_0^2}{2a}=\\frac{3{,}0^2}{2\\cdot0{,}147}\\approx31\\ \\mathrm m')], '31 m.'),
     '<p>Massan tar ut sig: \\(\\mu mg=ma\\). Använd sedan en rörelseformel utan tid.</p>', PL, svar=(9 / (2 * 0.015 * G), 'm', 2))
kort('4.1146', 'friktion', *VG, 'bok som hålls mot en vägg', 3,
     '<p>Du håller fast en bok med massan 1,2 kg mot en vertikal vägg genom att trycka vinkelrätt mot den med handen. Vilofriktionstalet mellan boken och väggen är 0,40. Hur hårt måste du minst trycka?</p>',
     facit([('Friktionen uppåt ska bära tyngden', '$$F_f=1{,}2\\cdot9{,}82\\approx11{,}8\\ \\mathrm N'),
            ('Normalkraften kommer från din tryckkraft: \\(F_f=\\mu F_N\\)', '$$F_N=\\frac{11{,}8}{0{,}40}\\approx29\\ \\mathrm N')], '29 N.'),
     '<p>Vilken kraft håller boken uppe? Vilken kraft bestämmer hur stor den kan bli?</p>', PL, svar=(1.2 * G / 0.40, 'N', 2))
kort('4.1147', 'friktion', *FN2, 'låda på ett lastbilsflak', 3,
     '<p>En låda står löst på flaket till en lastbil. Vilofriktionstalet mellan lådan och flaket är 0,35. Hur stor acceleration kan lastbilen högst ha utan att lådan börjar glida?</p>',
     facit([('Det är friktionen som accelererar lådan', 'Lådan följer med bara om vilofriktionen räcker till.'),
            (N2L + ' med största vilofriktion: \\(\\mu mg=ma\\)', '$$a=\\mu g=0{,}35\\cdot9{,}82\\approx3{,}4\\ \\mathrm{m/s^2}')], '3,4 m/s².'),
     '<p>Vilken kraft får lådan att följa med när lastbilen accelererar?</p>', PL, svar=(0.35 * G, 'm/s²', 2))
kort('4.1148', 'friktion', *FN2, 'två klossar med snöre och friktion', 3,
     '<p>Två klossar dras över ett bord. Friktionstalet mot bordet är 0,20 för båda.</p>' + fig_klossar()
     + '<p>Hur stor är kraften i snöret?</p>',
     facit([(N2L + ' för båda klossarna', '$$a=\\frac{30-0{,}20\\cdot5{,}0\\cdot9{,}82}{5{,}0}\\approx4{,}04\\ \\mathrm{m/s^2}'),
            (N2L + ' för den bakre klossen: \\(S-\\mu mg=ma\\)', '$$S=2{,}0\\cdot4{,}04+0{,}20\\cdot2{,}0\\cdot9{,}82\\approx12\\ \\mathrm N')], '12 N.'),
     '<p>Räkna först ut den gemensamma accelerationen. Frilägg sedan den bakre klossen.</p>', PL, svar=(12.0, 'N', 2))
kort('4.1149', 'friktion', *FN2, 'bromssträcka med låsta hjul', 3,
     '<p>En bil kör i 72 km/h på torr asfalt när föraren tvärbromsar så att hjulen låser sig. Friktionstalet är 0,75. Hur lång blir bromssträckan?</p>',
     facit([('Givet och sökt', ['$$\\begin{aligned}&v_0=72\\ \\mathrm{km/h}=20\\ \\mathrm{m/s}\\\\&v=0\\\\&\\mu=0{,}75\\end{aligned}', 'Sökt: bromssträckan \\(s\\).']),
            ('Friktionen ger retardationen: \\(a=\\mu g\\)', '$$a=0{,}75\\cdot9{,}82\\approx7{,}37\\ \\mathrm{m/s^2}'),
            ('Tidlösa formeln: \\(v^2=v_0^2+2as\\)', '$$s=\\frac{20^2}{2\\cdot7{,}37}\\approx27\\ \\mathrm m')], '27 m.'),
     '<p>Bilens massa behövs inte. Varför?</p>', PL, svar=(400 / (2 * 0.75 * G), 'm', 2))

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
    for omr in ('normalkraft', 'friktion'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        start = src.rindex('{', 0, m)
        _, slut = dec.raw_decode(src, start)
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('normalkraft', 'friktion')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_NORMALKRAFT_FRIKTION_2026-12-04.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
