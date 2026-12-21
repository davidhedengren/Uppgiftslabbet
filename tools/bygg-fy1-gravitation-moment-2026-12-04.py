"""Fy1 kapitel 4: nya varierade kort i gravitation och kraftmoment (2026-12-04, omgång 4).

Användaren 2026-12-04: ”snyggt, fortsätt”. Före omgången hade gravitation bara 9 kort på nivå 1 och moment 21.
Gravitationskonstanten och himlakropparnas data slås upp (formelsamlingen); data står i kgInstruktion, och talen är
valda så att svar med G = 6,67·10⁻¹¹ och 6,674·10⁻¹¹ avrundas lika på två värdesiffror. Facit följer agent/FACITMALL.md.
Hjälpfunktionerna kommer från bygg-fy1-newton-variation-2026-12-04.py. Logg: agent/FY1_GRAVITATION_MOMENT_2026-12-04.md.
python tools/bygg-fy1-gravitation-moment-2026-12-04.py [--skriv]"""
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
G, GK = 9.82, 6.674e-11
ME, RE = 5.97e24, 6.371e6
BANK = os.path.join(HERE, '..', 'uppgifter.js')
P, B, PL = ['procedur'], ['begrepp'], ['procedur', 'problemlösning']
sin = lambda d: math.sin(math.radians(d))  # noqa: E731
cos = lambda d: math.cos(math.radians(d))  # noqa: E731
GL = ('Gravitationslagen', 'gravitation__gravitationslagen')
TH = ('Tyngdacceleration på olika höjd och himlakroppar', 'gravitation__tyngdacceleration_pa_olika_hojd_och_himlakroppar')
KM = ('Kraftmoment och momentarm', 'moment__kraftmoment')
MJ = ('Momentjämvikt och hävstänger', 'moment__momentjamvikt_och_havstanger')
SB = ('Stödkrafter och balkar', 'moment__stodkrafter_och_balkar')
TT = ('Tyngdpunkt och tippning', 'moment__tyngdpunkt_och_tippning')
GLAG = 'Gravitationslagen: \\(F=G\\dfrac{m_1m_2}{r^2}\\)'
GYTA = 'Tyngdacceleration: \\(g=\\dfrac{GM}{r^2}\\)'
MOM = 'Kraftmoment: \\(M=Fl\\)'
MJV = 'Momentjämvikt: \\(\\sum M_{\\text{medurs}}=\\sum M_{\\text{moturs}}\\)'
JORD = 'Jordens massa är 5,97·10²⁴ kg och jordens radie är 6 371 km.'


def stod(x, y):
    return f'<polygon points="{x},{y} {x - 12},{y + 20} {x + 12},{y + 20}" fill="#8a96a3" stroke="#203746" stroke-width="1.4"/>'


def fig_gungbrada():
    inre = '<rect x="40" y="100" width="380" height="10" fill="#c9a26b" stroke="#203746" stroke-width="1.4"/>' + stod(230, 110)
    inre += lada(48, 62, 54, 38, '28 kg', farg='#e8a33d') + lada(300, 58, 60, 42, '42 kg')
    inre += '<line x1="75" y1="145" x2="230" y2="145" stroke="#203746" stroke-width="1.4"/>' + etikett(152, 160, '2,1 m', stl=12)
    inre += '<line x1="230" y1="145" x2="330" y2="145" stroke="#203746" stroke-width="1.4" stroke-dasharray="5 4"/>' + etikett(280, 160, '?', stl=12)
    return svg(460, 175, inre, 'En gungbräda med stöd i mitten. Ida med massan 28 kg sitter 2,1 m från stödet. Leo med massan 42 kg ska sitta på andra sidan på okänt avstånd.')


def fig_planka():
    inre = '<rect x="30" y="80" width="400" height="12" fill="#c9a26b" stroke="#203746" stroke-width="1.4"/>'
    inre += stod(30, 92) + stod(430, 92) + lada(100, 40, 60, 40, '50 kg')
    inre += '<line x1="30" y1="135" x2="130" y2="135" stroke="#203746" stroke-width="1.4"/>' + etikett(80, 150, '1,0 m', stl=12)
    inre += '<line x1="30" y1="160" x2="430" y2="160" stroke="#203746" stroke-width="1.4"/>' + etikett(230, 175, '4,0 m', stl=12)
    return svg(460, 185, inre, 'En 4,0 m lång planka vilar på stöd i båda ändarna. En låda med massan 50 kg står 1,0 m från det vänstra stödet.')


def fig_brygga():
    inre = '<rect x="0" y="110" width="250" height="60" fill="#d9c7a6" stroke="#203746" stroke-width="1.4"/>'
    inre += '<rect x="250" y="140" width="210" height="30" fill="#cfe3f3"/>'
    inre += '<rect x="70" y="98" width="300" height="12" fill="#c9a26b" stroke="#203746" stroke-width="1.4"/>'
    inre += '<line x1="250" y1="60" x2="250" y2="98" stroke="#203746" stroke-width="1.2" stroke-dasharray="4 3"/>' + etikett(250, 52, 'bryggkant', stl=12)
    inre += '<line x1="250" y1="185" x2="370" y2="185" stroke="#203746" stroke-width="1.4"/>' + etikett(310, 200, '1,2 m', stl=12)
    return svg(460, 210, inre, 'En 3,0 m lång planka ligger på en brygga och sticker ut 1,2 m över bryggkanten ovanför vattnet.')


# ======================== Gravitation ========================
kort('4.1220', 'gravitation', *GL, 'två elever drar varandra', 1,
     '<p>Två elever med massorna 55 kg och 70 kg sitter 1,5 m från varandra. Hur stor är gravitationskraften mellan dem?</p>',
     facit([(GLAG, '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{55\\cdot70}{1{,}5^2}\\approx1{,}1\\cdot10^{-7}\\ \\mathrm N')], '\\(1{,}1\\cdot10^{-7}\\) N.'),
     '<p>Slå upp gravitationskonstanten. Avståndet ska i kvadrat.</p>', P, svar=(GK * 55 * 70 / 1.5 ** 2, 'N', 2))
kort('4.1221', 'gravitation', *GL, 'varför vi inte märker gravitationen mellan personer', 1,
     '<p>Två personer drar varandra med gravitationskraft. Varför märker de inte av den?</p>',
     facit([(GLAG, 'Gravitationskonstanten är mycket liten. Mellan två personer blir kraften bara omkring \\(10^{-7}\\) N, mycket mindre än till exempel friktionen mot golvet.')],
           'Kraften är mycket liten.'),
     '<p>Hur stor är gravitationskonstanten?</p>', B,
     alt=[A('Gravitationen verkar bara mellan himlakroppar', False, 'Gravitationen verkar mellan alla föremål med massa.'),
          A('Kraften är mycket liten', True, 'Rätt. G är omkring 6,67·10⁻¹¹ N·m²/kg².'),
          A('Jordens gravitation tar ut den', False, 'Jordens dragning är riktad nedåt och tar inte ut kraften mellan personerna.'),
          A('Luften skärmar av gravitationen', False, 'Gravitation kan inte skärmas av.')])
kort('4.1222', 'gravitation', *GL, 'två fartyg i en hamn', 1,
     '<p>Två fartyg med massorna \\(8{,}0\\cdot10^7\\) kg och \\(6{,}0\\cdot10^7\\) kg ligger i en hamn 200 m från varandra. Hur stor är gravitationskraften mellan fartygen?</p>',
     facit([(GLAG, '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{8{,}0\\cdot10^7\\cdot6{,}0\\cdot10^7}{200^2}\\approx8{,}0\\ \\mathrm N')], '8,0 N.'),
     '<p>Räkna med avståndet mellan fartygens mittpunkter.</p>', P, svar=(GK * 4.8e15 / 4e4, 'N', 2))
kort('4.1223', 'gravitation', *GL, 'jordens dragning ur gravitationslagen', 1,
     '<p>Använd gravitationslagen för att räkna ut jordens dragningskraft på en person med massan 75 kg som står på jordytan.</p>',
     facit([(GLAG + ' med \\(r\\) = jordens radie', '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{5{,}97\\cdot10^{24}\\cdot75}{(6{,}371\\cdot10^6)^2}\\approx736\\ \\mathrm N'),
            ('Jämför med \\(F_g=mg\\)', '$$75\\cdot9{,}82\\approx737\\ \\mathrm N')], 'Ungefär 740 N.'),
     '<p>Avståndet är från jordens mittpunkt till personen.</p>', P, svar=(GK * ME * 75 / RE ** 2, 'N', 2), kg=JORD)
kort('4.1224', 'gravitation', *GL, 'lastbil och bil på en parkering', 1,
     '<p>En lastbil med massan 12 ton och en bil med massan 1 500 kg står 5,0 m från varandra. Hur stor är gravitationskraften mellan dem?</p>',
     facit([(GLAG, '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{12\\,000\\cdot1\\,500}{5{,}0^2}\\approx4{,}8\\cdot10^{-5}\\ \\mathrm N')], '\\(4{,}8\\cdot10^{-5}\\) N.'),
     '<p>Gör om ton till kilogram.</p>', P, svar=(GK * 1.8e7 / 25, 'N', 2))
kort('4.1225', 'gravitation', *GL, 'båda massorna fördubblas', 1,
     '<p>Två klot drar varandra med gravitationskraften \\(4{,}0\\cdot10^{-6}\\) N. Båda klotens massor fördubblas men avståndet är detsamma. Hur stor blir kraften?</p>',
     facit([(GLAG, 'Kraften är proportionell mot produkten av massorna. Båda fördubblas, så produkten blir fyra gånger så stor.'),
            ('Ny kraft', '$$F=4\\cdot4{,}0\\cdot10^{-6}=1{,}6\\cdot10^{-5}\\ \\mathrm N')], '\\(1{,}6\\cdot10^{-5}\\) N.'),
     '<p>Hur många gånger större blir \\(m_1m_2\\)?</p>', ['begrepp', 'procedur'], svar=(1.6e-5, 'N', 2))
kort('4.1226', 'gravitation', *GL, 'fyra gånger så stor kraft', 1,
     '<p>Vilken ändring gör att gravitationskraften mellan två klot blir fyra gånger så stor?</p>',
     facit([(GLAG, 'Kraften är omvänt proportionell mot avståndet i kvadrat. Halverat avstånd ger \\(2^2=4\\) gånger så stor kraft.')], 'Avståndet halveras.'),
     '<p>Hur beror kraften på avståndet?</p>', B,
     alt=[A('Massan hos det ena klotet fördubblas', False, 'Det ger dubbelt så stor kraft.'),
          A('Avståndet fördubblas', False, 'Det ger en fjärdedel av kraften.'),
          A('Avståndet halveras', True, 'Rätt.'),
          A('Båda massorna halveras', False, 'Det ger en fjärdedel av kraften.')])
kort('4.1227', 'gravitation', *GL, 'halv massa och halvt avstånd', 2,
     '<p>Massan hos det ena av två klot halveras, och samtidigt halveras avståndet mellan dem. Vad händer med gravitationskraften?</p>',
     facit([(GLAG, 'Halverad massa ger faktorn \\(\\tfrac12\\). Halverat avstånd ger faktorn \\(\\tfrac{1}{(1/2)^2}=4\\).'),
            ('Sammantaget', '$$\\frac12\\cdot4=2')], 'Den fördubblas.'),
     '<p>Ta en faktor i taget och multiplicera dem.</p>', ['begrepp', 'procedur'],
     alt=[A('Den är oförändrad', False, 'Avståndet påverkar i kvadrat, så ändringarna tar inte ut varandra.'),
          A('Den fördubblas', True, 'Rätt. ½ · 4 = 2.'),
          A('Den halveras', False, 'Halverat avstånd ger fyra gånger så stor kraft.'),
          A('Den blir fyra gånger så stor', False, 'Glöm inte att massan halveras.')])
kort('4.1228', 'gravitation', *TH, 'tyngdacceleration 1 000 km upp', 2,
     '<p>Hur stor är tyngdaccelerationen 1 000 km ovanför jordytan?</p>',
     facit([('Avståndet till jordens mitt', '$$r=6\\,371+1\\,000=7\\,371\\ \\mathrm{km}'),
            (GYTA, '$$g=\\frac{6{,}67\\cdot10^{-11}\\cdot5{,}97\\cdot10^{24}}{(7{,}371\\cdot10^6)^2}\\approx7{,}3\\ \\mathrm{m/s^2}')], '7,3 m/s².'),
     '<p>Räkna avståndet från jordens mitt, inte från ytan.</p>', P, svar=(GK * ME / (RE + 1e6) ** 2, 'm/s²', 2), kg=JORD)
kort('4.1229', 'gravitation', *TH, 'satellitens tyngd 2 000 km upp', 2,
     '<p>En satellit med massan 450 kg går i bana 2 000 km ovanför jordytan. Hur stor är gravitationskraften från jorden på satelliten?</p>',
     facit([('Avståndet till jordens mitt', '$$r=6\\,371+2\\,000=8\\,371\\ \\mathrm{km}'),
            (GLAG, '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{5{,}97\\cdot10^{24}\\cdot450}{(8{,}371\\cdot10^6)^2}\\approx2{,}6\\cdot10^3\\ \\mathrm N')],
           'Ungefär 2 600 N.'),
     '<p>Avståndet är radien plus höjden.</p>', P, svar=(GK * ME * 450 / (RE + 2e6) ** 2, 'N', 2), kg=JORD)
kort('4.1230', 'gravitation', *TH, 'tyngdacceleration på Mars', 2,
     '<p>Använd Mars massa och radie för att bestämma tyngdaccelerationen vid Mars yta.</p>',
     facit([(GYTA, '$$g=\\frac{6{,}67\\cdot10^{-11}\\cdot6{,}42\\cdot10^{23}}{(3{,}39\\cdot10^6)^2}\\approx3{,}7\\ \\mathrm{m/s^2}')], '3,7 m/s².'),
     '<p>Slå upp Mars massa och radie.</p>', P, svar=(GK * 6.42e23 / 3.39e6 ** 2, 'm/s²', 2), kg='Mars massa är 6,42·10²³ kg och Mars radie är 3 390 km.')
kort('4.1231', 'gravitation', *GL, 'avstånd mellan två klot ur kraften', 2,
     '<p>Två klot med massorna 5,0 kg och 8,0 kg drar varandra med gravitationskraften \\(2{,}0\\cdot10^{-9}\\) N. Hur långt är det mellan klotens mittpunkter?</p>',
     facit([(GLAG + ', lös ut \\(r\\)', '$$r=\\sqrt{\\frac{Gm_1m_2}{F}}=\\sqrt{\\frac{6{,}67\\cdot10^{-11}\\cdot5{,}0\\cdot8{,}0}{2{,}0\\cdot10^{-9}}}\\approx1{,}2\\ \\mathrm m')], '1,2 m.'),
     '<p>Lös ut \\(r^2\\) först.</p>', P, svar=(math.sqrt(GK * 40 / 2e-9), 'm', 2))
kort('4.1232', 'gravitation', *GL, 'asteroidens massa ur kraften', 2,
     '<p>En rymdsond med massan 600 kg är 2,0 km från en asteroids mittpunkt. Gravitationskraften mellan dem är \\(1{,}5\\cdot10^{-4}\\) N. Vilken massa har asteroiden?</p>',
     facit([(GLAG + ', lös ut \\(M\\)', '$$M=\\frac{Fr^2}{Gm}=\\frac{1{,}5\\cdot10^{-4}\\cdot(2{,}0\\cdot10^3)^2}{6{,}67\\cdot10^{-11}\\cdot600}\\approx1{,}5\\cdot10^{10}\\ \\mathrm{kg}')],
           '\\(1{,}5\\cdot10^{10}\\) kg.'),
     '<p>Avståndet ska vara i meter.</p>', P, svar=(1.5e-4 * 4e6 / (GK * 600), 'kg', 2))
kort('4.1233', 'gravitation', *TH, 'tre jordradier från jordens mitt', 2,
     '<p>En satellit är tre jordradier från jordens mitt. Hur många gånger mindre är gravitationskraften på den där än vid jordytan?</p>',
     facit([(GLAG, 'Kraften är omvänt proportionell mot avståndet i kvadrat.'),
            ('Jämför med jordytan, där avståndet är en jordradie', '$$\\frac{F_{\\text{yta}}}{F}=\\left(\\frac{3R}{R}\\right)^2=9')], '9 gånger mindre.'),
     '<p>Vid jordytan är avståndet till jordens mitt en jordradie.</p>', ['begrepp', 'procedur'], svar=(9, None, 2))
kort('4.1234', 'gravitation', *GL, 'kraften mellan jorden och månen', 2,
     '<p>Hur stor är gravitationskraften mellan jorden och månen?</p>',
     facit([(GLAG, '$$F=6{,}67\\cdot10^{-11}\\cdot\\frac{5{,}97\\cdot10^{24}\\cdot7{,}35\\cdot10^{22}}{(3{,}84\\cdot10^8)^2}\\approx2{,}0\\cdot10^{20}\\ \\mathrm N')],
           '\\(2{,}0\\cdot10^{20}\\) N.'),
     '<p>Slå upp massorna och avståndet mellan jordens och månens mittpunkter.</p>', P, svar=(GK * ME * 7.35e22 / 3.84e8 ** 2, 'N', 2),
     kg='Jordens massa är 5,97·10²⁴ kg, månens massa 7,35·10²² kg och avståndet mellan deras mittpunkter 3,84·10⁸ m.')
kort('4.1235', 'gravitation', *TH, 'planet med dubbel massa och större radie', 3,
     '<p>En planet har dubbelt så stor massa som jorden och 1,5 gånger så stor radie. Hur stor är tyngdaccelerationen vid planetens yta?</p>',
     facit([(GYTA, 'Jämför med jorden: massan ger faktorn 2 och radien faktorn \\(\\tfrac{1}{1{,}5^2}\\).'),
            ('Skala jordens tyngdacceleration', '$$g=9{,}82\\cdot\\frac{2}{1{,}5^2}\\approx8{,}7\\ \\mathrm{m/s^2}')], '8,7 m/s².'),
     '<p>Skriv kvoten mellan planetens och jordens tyngdacceleration.</p>', PL, svar=(G * 2 / 2.25, 'm/s²', 2))
kort('4.1236', 'gravitation', *TH, 'höjd där tyngdaccelerationen är 9,00 m/s²', 3,
     '<p>På vilken höjd över jordytan är tyngdaccelerationen 9,00 m/s²?</p>',
     facit([(GYTA + ', lös ut \\(r\\)', '$$r=\\sqrt{\\frac{GM}{g}}=\\sqrt{\\frac{6{,}67\\cdot10^{-11}\\cdot5{,}97\\cdot10^{24}}{9{,}00}}\\approx6{,}65\\cdot10^6\\ \\mathrm m'),
            ('Dra bort jordens radie', '$$h=6{,}65\\cdot10^6-6{,}371\\cdot10^6\\approx2{,}8\\cdot10^5\\ \\mathrm m')], 'Ungefär 280 km.'),
     '<p>Räkna först ut avståndet till jordens mitt.</p>', PL, svar=((math.sqrt(GK * ME / 9.0) - RE) / 1000, 'km', 2), kg=JORD)
kort('4.1237', 'gravitation', *GL, 'jordens och solens dragning i dig', 3,
     '<p>Hur många gånger större är jordens gravitationskraft på dig än solens, när du står på jordytan?</p>',
     facit([(GLAG + ' för båda', 'Din massa finns i båda krafterna och tar ut sig.'),
            ('Kvoten', '$$\\frac{F_J}{F_S}=\\frac{5{,}97\\cdot10^{24}/(6{,}371\\cdot10^6)^2}{1{,}989\\cdot10^{30}/(1{,}496\\cdot10^{11})^2}\\approx1{,}7\\cdot10^3')],
           'Ungefär 1 700 gånger.'),
     '<p>Skriv kvoten mellan krafterna. Vad tar ut sig?</p>', PL,
     svar=((ME / RE ** 2) / (1.989e30 / 1.496e11 ** 2), None, 2),
     kg='Jordens massa är 5,97·10²⁴ kg och dess radie 6 371 km. Solens massa är 1,989·10³⁰ kg och avståndet till solen 1,496·10¹¹ m.')
kort('4.1238', 'gravitation', *TH, 'satellitens tyngd på 6 000 km höjd', 3,
     '<p>En satellit har tyngden 3 600 N vid jordytan. Hur stor är gravitationskraften på den när den är 6 000 km ovanför jordytan?</p>',
     facit([(GLAG + ', kraften avtar med avståndet i kvadrat', '$$F=3\\,600\\cdot\\left(\\frac{6\\,371}{6\\,371+6\\,000}\\right)^2\\approx950\\ \\mathrm N')], 'Ungefär 950 N.'),
     '<p>Hur många gånger längre från jordens mitt är satelliten?</p>', PL, svar=(3600 * (RE / (RE + 6e6)) ** 2, 'N', 2), kg='Jordens radie är 6 371 km.')
kort('4.1239', 'gravitation', *GL, 'massa för kraften 1 N på en meters avstånd', 3,
     '<p>Två likadana klot har mittpunkterna 1,0 m från varandra. Vilken massa skulle varje klot behöva för att de ska dra varandra med kraften 1,0 N?</p>',
     facit([(GLAG + ' med \\(m_1=m_2=m\\)', '$$1{,}0=6{,}67\\cdot10^{-11}\\cdot\\frac{m^2}{1{,}0^2}'),
            ('Lös ut \\(m\\)', '$$m=\\sqrt{\\frac{1{,}0}{6{,}67\\cdot10^{-11}}}\\approx1{,}2\\cdot10^5\\ \\mathrm{kg}')], '\\(1{,}2\\cdot10^{5}\\) kg.'),
     '<p>Båda massorna är lika, så produkten blir \\(m^2\\).</p>', PL, svar=(math.sqrt(1 / GK), 'kg', 2))

# ======================== Kraftmoment ========================
kort('4.1240', 'moment', *KM, 'skiftnyckel på en mutter', 1,
     '<p>Du drar i en skiftnyckel med kraften 60 N vinkelrätt mot nyckeln, 0,25 m från muttern. Hur stort är kraftmomentet kring muttern?</p>',
     facit([(MOM, '$$M=60\\cdot0{,}25=15\\ \\mathrm{Nm}')], '15 Nm.'),
     '<p>Momentarmen är avståndet från muttern till kraften.</p>', P, svar=(15, 'Nm', 2))
kort('4.1241', 'moment', *KM, 'dörr som öppnas', 1,
     '<p>Du trycker på en dörr med kraften 18 N vinkelrätt mot dörren, 0,80 m från gångjärnen. Hur stort är kraftmomentet kring gångjärnen?</p>',
     facit([(MOM, '$$M=18\\cdot0{,}80=14{,}4\\ \\mathrm{Nm}')], '14,4 Nm.'),
     '<p>Multiplicera kraften med momentarmen.</p>', P, svar=(18 * 0.8, 'Nm', 2))
kort('4.1242', 'moment', *KM, 'cykelpedal', 1,
     '<p>En cyklist trycker med foten på en pedal med kraften 400 N vinkelrätt mot vevarmen. Vevarmen är 17 cm lång. Hur stort är kraftmomentet kring vevaxeln?</p>',
     facit([(MOM, '$$M=400\\cdot0{,}17=68\\ \\mathrm{Nm}')], '68 Nm.'),
     '<p>Gör om centimeter till meter.</p>', P, svar=(68, 'Nm', 2))
kort('4.1243', 'moment', *KM, 'minsta kraft för att lossa en bult', 1,
     '<p>Det behövs kraftmomentet 30 Nm för att lossa en bult. Nyckeln är 0,40 m lång. Hur stor kraft behövs minst längst ut på nyckeln?</p>',
     facit([(MOM + ', lös ut \\(F\\)', '$$F=\\frac{30}{0{,}40}=75\\ \\mathrm N')], '75 N.'),
     '<p>Kraften blir minst om den verkar vinkelrätt längst ut.</p>', P, svar=(75, 'N', 2))
kort('4.1244', 'moment', *KM, 'skruvmejsel med tjockt handtag', 1,
     '<p>Varför är det lättare att skruva med en skruvmejsel som har ett tjockt handtag än med en som har ett tunt?</p>',
     facit([(MOM, 'Handens kraft verkar längre från skruvmejselns mittlinje när handtaget är tjockt. Momentarmen blir större, så samma kraft ger större moment.')],
           'Momentarmen för handens kraft blir större.'),
     '<p>Var verkar handens kraft i förhållande till skruvens mittlinje?</p>', B,
     alt=[A('Handen får bättre grepp, men momentet blir lika stort', False, 'Momentet blir faktiskt större med större momentarm.'),
          A('Momentarmen för handens kraft blir större', True, 'Rätt.'),
          A('Skruvmejseln blir tyngre', False, 'Tyngden påverkar inte vridningen kring mittlinjen.'),
          A('Kraften från handen blir större av sig själv', False, 'Det är momentarmen, inte kraften, som ändras.')])
kort('4.1245', 'moment', *MJ, 'gungbräda i jämvikt', 1,
     '<p>Ida och Leo gungar på en gungbräda.</p>' + fig_gungbrada() + '<p>Hur långt från stödet ska Leo sitta för att gungbrädan ska vara i jämvikt?</p>',
     facit([(MJV, '$$28\\cdot9{,}82\\cdot2{,}1=42\\cdot9{,}82\\cdot x'),
            ('Lös ut \\(x\\)', '$$x=\\frac{28\\cdot2{,}1}{42}=1{,}4\\ \\mathrm m')], '1,4 m.'),
     '<p>Den tyngre personen ska sitta närmare stödet.</p>', P, svar=(1.4, 'm', 2))
kort('4.1246', 'moment', *MJ, 'hävstång som lyfter en sten', 1,
     '<p>En sten som trycker med 450 N ligger på en spett 0,20 m från vridpunkten. Hur stor kraft behövs på andra sidan, 1,2 m från vridpunkten, för jämvikt?</p>',
     facit([(MJV, '$$450\\cdot0{,}20=F\\cdot1{,}2'), ('Lös ut \\(F\\)', '$$F=\\frac{90}{1{,}2}=75\\ \\mathrm N')], '75 N.'),
     '<p>Momenten på båda sidor om vridpunkten ska vara lika stora.</p>', P, svar=(450 * 0.2 / 1.2, 'N', 2))
kort('4.1247', 'moment', *KM, 'lastkran med last', 1,
     '<p>En byggkran håller en last som drar nedåt med 12 kN. Lasten hänger 8,0 m från kranens torn. Hur stort är lastens kraftmoment kring tornet?</p>',
     facit([(MOM, '$$M=12\\,000\\cdot8{,}0=9{,}6\\cdot10^{4}\\ \\mathrm{Nm}')], '96 000 Nm.'),
     '<p>Gör om kN till N.</p>', P, svar=(96000, 'Nm', 2))
kort('4.1248', 'moment', *KM, 'nyckel som dras snett', 2,
     '<p>Du drar i en 0,35 m lång nyckel med kraften 80 N. Kraften bildar vinkeln 60° med nyckeln. Hur stort är kraftmomentet kring muttern?</p>',
     facit([('Bara den vinkelräta delen vrider: \\(M=Fl\\sin\\alpha\\)', '$$M=80\\cdot0{,}35\\cdot\\sin60^\\circ\\approx24{,}2\\ \\mathrm{Nm}')], '24,2 Nm.'),
     '<p>Dela upp kraften i en del längs nyckeln och en del vinkelrätt mot den.</p>', P, svar=(80 * 0.35 * sin(60), 'Nm', 2))
kort('4.1249', 'moment', *SB, 'planka med låda på två stöd', 2,
     '<p>En planka med massan 20 kg vilar på två stöd.</p>' + fig_planka() + '<p>Hur stor kraft verkar från det vänstra stödet?</p>',
     facit([(MJV + ' kring det vänstra stödet', '$$F_H\\cdot4{,}0=20\\cdot9{,}82\\cdot2{,}0+50\\cdot9{,}82\\cdot1{,}0\\quad\\Rightarrow\\quad F_H\\approx221\\ \\mathrm N'),
            ('Kraftjämvikt vertikalt: \\(F_V+F_H=mg\\)', '$$F_V=70\\cdot9{,}82-221\\approx466\\ \\mathrm N')], '466 N.'),
     '<p>Välj det vänstra stödet som vridpunkt. Plankans tyngd verkar i mitten.</p>', ['procedur', 'problemlösning'],
     svar=(70 * G - (20 * G * 2 + 50 * G * 1) / 4, 'N', 2))
kort('4.1250', 'moment', *MJ, 'okänd vikt på en linjal', 2,
     '<p>En linjal balanserar på sin mittpunkt. En vikt med massan 50 g ligger 20 cm från mitten på ena sidan. En okänd vikt ligger 8,0 cm från mitten på andra sidan, och linjalen är i jämvikt. Vilken massa har den okända vikten?</p>',
     facit([(MJV + ' (g tar ut sig)', '$$50\\cdot20=m\\cdot8{,}0'), ('Lös ut \\(m\\)', '$$m=\\frac{1\\,000}{8{,}0}=125\\ \\mathrm g')], '125 g.'),
     '<p>Tyngdaccelerationen finns på båda sidor och tar ut sig.</p>', P, svar=(125, 'g', 3))
kort('4.1251', 'moment', *KM, 'resulterande moment av två krafter', 2,
     '<p>På en stång som kan vridas kring en axel verkar två krafter. Kraften 35 N vrider medurs med momentarmen 0,40 m, och kraften 20 N vrider moturs med momentarmen 0,50 m. Hur stort är det resulterande momentet?</p>',
     facit([(MOM + ' för varje kraft', '$$M_1=35\\cdot0{,}40=14\\ \\mathrm{Nm},\\quad M_2=20\\cdot0{,}50=10\\ \\mathrm{Nm}'),
            ('Moment åt olika håll subtraheras', '$$M=14-10=4\\ \\mathrm{Nm}\\ \\text{medurs}')], '4 Nm medurs.'),
     '<p>Momenten vrider åt olika håll.</p>', P, svar=(4, 'Nm', 1))
kort('4.1252', 'moment', *KM, 'barn längst ut på en vägghängd bänk', 2,
     '<p>En 1,6 m lång bänk sitter fast i en vägg bara i ena änden. Ett barn med massan 25 kg sitter längst ut. Hur stort kraftmoment ger barnet kring infästningen i väggen?</p>',
     facit([(MOM + ' med barnets tyngd', '$$M=25\\cdot9{,}82\\cdot1{,}6\\approx393\\ \\mathrm{Nm}')], '393 Nm.'),
     '<p>Kraften är barnets tyngd och momentarmen bänkens längd.</p>', P, svar=(25 * G * 1.6, 'Nm', 2))
kort('4.1253', 'moment', *MJ, 'skottkärra med last', 2,
     '<p>Lasten i en skottkärra trycker nedåt med 600 N, 0,45 m från hjulaxeln. Händerna lyfter i handtagen 1,4 m från hjulaxeln. Hur stor kraft lyfter händerna med när skottkärran hålls stilla?</p>',
     facit([(MJV + ' kring hjulaxeln', '$$600\\cdot0{,}45=F\\cdot1{,}4'), ('Lös ut \\(F\\)', '$$F=\\frac{270}{1{,}4}\\approx193\\ \\mathrm N')], '193 N.'),
     '<p>Hjulaxeln är vridpunkt.</p>', P, svar=(270 / 1.4, 'N', 2))
kort('4.1254', 'moment', *TT, 'tyngdpunkten hos en ojämn hantel', 2,
     '<p>En hantel består av en vikt på 6,0 kg och en vikt på 2,0 kg i var sin ände av en 0,60 m lång stång. Stångens massa är försumbar. Hur långt från den tyngre vikten ligger tyngdpunkten?</p>',
     facit([('I tyngdpunkten balanserar hanteln: ' + MJV, '$$6{,}0\\cdot x=2{,}0\\cdot(0{,}60-x)'),
            ('Lös ut \\(x\\)', '$$x=\\frac{2{,}0\\cdot0{,}60}{8{,}0}=0{,}15\\ \\mathrm m=15\\ \\mathrm{cm}')], '15 cm.'),
     '<p>Tyngdpunkten är den punkt där hanteln skulle balansera.</p>', P, svar=(15, 'cm', 2))
kort('4.1255', 'moment', *MJ, 'var mobilen ska hängas upp', 2,
     '<p>En mobil hänger i taket. Den består av en lätt pinne som är 0,60 m lång, med en fågel på 0,30 kg i vänstra änden och en fisk på 0,20 kg i högra. Hur långt från vänstra änden ska tråden till taket sitta för att pinnen ska hänga horisontellt?</p>',
     facit([(MJV + ' kring upphängningen', '$$0{,}30\\cdot x=0{,}20\\cdot(0{,}60-x)'), ('Lös ut \\(x\\)', '$$x=\\frac{0{,}12}{0{,}50}=0{,}24\\ \\mathrm m=24\\ \\mathrm{cm}')], '24 cm.'),
     '<p>Upphängningen ska sitta närmast den tyngre figuren.</p>', P, svar=(24, 'cm', 2))
kort('4.1256', 'moment', *TT, 'katt på en planka över vattnet', 3,
     '<p>En planka med massan 8,0 kg ligger på en brygga.</p>' + fig_brygga()
     + '<p>En katt med massan 4,0 kg går ut på plankan. Hur långt ut från bryggkanten kan katten gå innan plankan börjar tippa?</p>',
     facit([('Plankans tyngdpunkt', 'Mitten ligger 1,5 m från ändarna, alltså 1,5 − 1,2 = 0,3 m innanför bryggkanten.'),
            ('Vid tippgränsen vrider plankan kring bryggkanten: ' + MJV, '$$4{,}0\\cdot9{,}82\\cdot x=8{,}0\\cdot9{,}82\\cdot0{,}30'),
            ('Lös ut \\(x\\)', '$$x=\\frac{8{,}0\\cdot0{,}30}{4{,}0}=0{,}60\\ \\mathrm m')], '0,60 m.'),
     '<p>Vid tippgränsen bär bryggkanten hela plankan. Var ligger plankans tyngdpunkt?</p>', PL, svar=(0.6, 'm', 2))
kort('4.1257', 'moment', *TT, 'kylskåp som tippar', 3,
     '<p>Ett kylskåp med massan 70 kg är 0,60 m djupt och har tyngdpunkten i mitten. Du skjuter horisontellt på kylskåpet 1,5 m över golvet. Det glider inte. Hur stor kraft behövs för att det ska börja tippa?</p>',
     facit([('Vid tippgränsen vrider kylskåpet kring den bortre nederkanten', 'Tyngdpunkten ligger 0,30 m från kanten i horisontell led.'),
            (MJV, '$$F\\cdot1{,}5=70\\cdot9{,}82\\cdot0{,}30'), ('Lös ut \\(F\\)', '$$F\\approx137\\ \\mathrm N')], '137 N.'),
     '<p>Vilken kant vrider sig kylskåpet kring när det börjar tippa?</p>', PL, svar=(70 * G * 0.3 / 1.5, 'N', 2))
kort('4.1258', 'moment', *SB, 'stege mot en slät vägg', 3,
     '<p>En 4,0 m lång stege med massan 15 kg lutar mot en slät vägg. Stegen bildar vinkeln 70° med golvet. Hur stor är kraften från väggen på stegen?</p>',
     facit([('Den släta väggen ger bara en horisontell kraft \\(N\\)', 'Välj stegens fot som vridpunkt.'),
            (MJV, '$$N\\cdot4{,}0\\sin70^\\circ=15\\cdot9{,}82\\cdot2{,}0\\cos70^\\circ'),
            ('Lös ut \\(N\\)', '$$N\\approx26{,}8\\ \\mathrm N')], '26,8 N.'),
     '<p>Momentarmen för en kraft är det vinkelräta avståndet från vridpunkten till kraftens verkningslinje.</p>', PL,
     svar=(15 * G * 2.0 * cos(70) / (4.0 * sin(70)), 'N', 2))
kort('4.1259', 'moment', *MJ, 'bicepsmuskelns kraft', 3,
     '<p>Underarmen hålls horisontell. Handen håller en vikt med massan 5,0 kg, 0,35 m från armbågsleden. Bicepsmuskeln fäster 4,0 cm från leden och drar rakt uppåt. Bortse från underarmens egen tyngd. Hur stor kraft drar muskeln med?</p>',
     facit([(MJV + ' kring armbågsleden', '$$F\\cdot0{,}040=5{,}0\\cdot9{,}82\\cdot0{,}35'),
            ('Lös ut \\(F\\)', '$$F\\approx430\\ \\mathrm N')], 'Ungefär 430 N.'),
     '<p>Muskeln har mycket kortare momentarm än vikten.</p>', PL, svar=(5 * G * 0.35 / 0.04, 'N', 2))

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
    for omr in ('gravitation', 'moment'):
        nya = [u for u in NY if u['omr'] == omr]
        m = src.index(f'"id": "{sist[omr]}"')
        start = src.rindex('{', 0, m)
        _, slut = dec.raw_decode(src, start)
        txt = ''.join(',' + nl + '  ' + json.dumps(u, ensure_ascii=False, indent=2).replace('\n', nl + '  ') for u in nya)
        src = src[:slut] + txt + src[slut:]
    json.loads(src[src.index('['):src.rindex(']') + 1])
    print(len(NY), 'nya kort:', {o: sum(1 for u in NY if u['omr'] == o) for o in ('gravitation', 'moment')})
    if '--skriv' in sys.argv:
        open(BANK, 'w', encoding='utf-8', newline='').write(src)
        json.dump(NY, open(os.path.join(HERE, '..', 'agent', 'FY1_GRAVITATION_MOMENT_2026-12-04.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
