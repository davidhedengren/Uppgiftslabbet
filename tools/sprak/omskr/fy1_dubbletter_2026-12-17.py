# Fy1 arbete och gaslagen: dubblettkort får egna tal, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_dubbletter_2026-12-17.py [--skriv]
#
# Användarbeslut 2026-12-17 (”kör förslagen”) om granskning/2026-12-16/fas5/fy1-arbete-dubbletter.md och
# fy1-gaslagen-dubbletter.md. Flerdelskorten i arbete och serien 6.513–6.548 i gaslagen hade samma sammanhang och
# samma tal som enskilda kort. Sju arbetskort och femton gaslagenkort får här nya tal, nya facit och nya svar.
# rättSvar273 (svaret med 273 i stället för 273,15) och svarTabell (vanliga R- och k-värden) räknas om med de nya talen.
# 6.541 och 6.198 har redan olika tal (25 cm², 40 N, 18 °C mot 20,0 cm², 30,0 N, 24,0 °C) och står kvar.
import os, sys
from math import pi, cos, radians
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import ers_overallt, innehaller

g = 9.82
k_B = 1.381e-23
# Samma konstantval som tools/fy1-granskning-kap6-2026-11-30.py: facit med R = 8,314 och k = 1,381·10⁻²³ tas inte med.
RS = (8.31, 8.314, 8.3145)
KS = (1.38e-23, 1.381e-23, 1.3806e-23, 8.314 / 6.022e23)


def varianter(f):
    facit = f(8.314, k_B)
    return sorted({f(R, k) for R in RS for k in KS if abs(f(R, k) - facit) > 1e-12 * abs(facit)})

# uid: (byten i alla textfält, {fält: {index eller None: värde}})
AND = {
    '5.520': ([
        ('En bil bromsas av en konstant friktionskraft på 500 N under 25 m.', 'En lastbil bromsas av en konstant friktionskraft på 6,5 kN under 40 m.'),
        ('Hur mycket rörelseenergi tar friktionen från bilen?', 'Hur mycket rörelseenergi tar friktionen från lastbilen?'),
        (r'E=500\cdot25=12\,500\ \mathrm J\approx1{,}25\cdot10^4\ \mathrm J', r'E=6500\cdot40=260\,000\ \mathrm J=2{,}6\cdot10^5\ \mathrm J'),
        (r'\(1{,}25\cdot10^{4}\) J', r'\(2{,}6\cdot10^{5}\) J'),
    ], {'rättSvar': {1: 6500 * 40}, 'tolerans': {1: 5000}}),
    '5.522': ([
        ('Ett träd med massan 800 kg', 'Ett träd med massan 600 kg'),
        ('Friktionstalet är 0,61. Dragkraften uträttar arbetet 1,2 MJ.', 'Friktionstalet är 0,55. Dragkraften uträttar arbetet 0,90 MJ.'),
        (r'F=0{,}61\cdot800\cdot9{,}82\approx4792\ \mathrm N', r'F=0{,}55\cdot600\cdot9{,}82\approx3241\ \mathrm N'),
        ('1,2 MJ = 1,2·10⁶ J.', '0,90 MJ = 9,0·10⁵ J.'),
        (r'\frac{1{,}2\cdot10^6}{4792}\approx250\ \mathrm m', r'\frac{9{,}0\cdot10^5}{3241}\approx278\ \mathrm m'),
        ('Ungefär 250 m.', 'Ungefär 278 m.'),
    ], {'rättSvar': {None: 0.90e6 / (0.55 * 600 * g)}}),
    '5.524': ([
        ('massan 113 kg och har farten 15 m/s', 'massan 92 kg och har farten 9,0 m/s'),
        (r'\frac{113\cdot15^2}{2}\approx1{,}27\cdot10^4\ \mathrm J', r'\frac{92\cdot9{,}0^2}{2}\approx3{,}73\cdot10^3\ \mathrm J'),
        (r'\(1{,}27\cdot10^{4}\) J', r'\(3{,}73\cdot10^{3}\) J'),
        ('En bil med massan 1,3 ton har farten 21,5 m/s.', 'En bil med massan 1,6 ton har farten 25 m/s.'),
        ('1,3 ton = 1300 kg.', '1,6 ton = 1600 kg.'),
        (r'\frac{1300\cdot21{,}5^2}{2}\approx3{,}00\cdot10^5\ \mathrm J', r'\frac{1600\cdot25^2}{2}=5{,}0\cdot10^5\ \mathrm J'),
        (r'\(3{,}00\cdot10^{5}\) J', r'\(5{,}0\cdot10^{5}\) J'),
    ], {'rättSvar': {0: 92 * 9.0 ** 2 / 2, 1: 1600 * 25 ** 2 / 2}, 'tolerans': {0: 5, 1: 5000}, 'svarVardesiffror': {1: 2}}),
    '5.525': ([
        ('En brandman med massan 75,0 kg klättrar 28,0 m uppåt med 15,0 kg utrustning.', 'En bergsklättrare med massan 62,0 kg klättrar 45,0 m uppåt med 8,0 kg utrustning.'),
        ('brandmannens och utrustningens', 'klättrarens och utrustningens'),
        ('75,0 + 15,0 = 90,0 kg', '62,0 + 8,0 = 70,0 kg'),
        (r'90{,}0\cdot9{,}82\cdot28{,}0\approx2{,}47\cdot10^4', r'70{,}0\cdot9{,}82\cdot45{,}0\approx3{,}09\cdot10^4'),
        (r'\(2{,}47\cdot10^{4}\) J', r'\(3{,}09\cdot10^{4}\) J'),
    ], {'rättSvar': {1: 70.0 * g * 45.0}}),
    '5.526': ([
        ('Lådan skjuts över ett golv. Friktionstalet är 0,55.', 'Lådan skjuts över ett golv. Friktionstalet är 0,35.'),
        ('Lådan skjuts i stället över ett golv. Friktionstalet är 0,55.', 'Lådan skjuts i stället över ett golv. Friktionstalet är 0,35.'),
        (r'F=0{,}55\cdot120\cdot9{,}82\approx648{,}1\ \mathrm N', r'F=0{,}35\cdot120\cdot9{,}82\approx412{,}4\ \mathrm N'),
        (r'W=648{,}1\cdot5{,}0\approx3240\ \mathrm J', r'W=412{,}4\cdot5{,}0\approx2060\ \mathrm J'),
        ('Ungefär 3240 J.', 'Ungefär 2060 J.'),
    ], {'rättSvar': {1: 0.35 * 120 * g * 5.0}}),
    '5.529': ([
        ('Oskar drar en tvättkorg 5,0 m över golvet med kraften 85 N', 'Oskar drar en tvättkorg 3,4 m över golvet med kraften 75 N'),
        (r'W=85\cdot5{,}0\cos60^\circ=212{,}5\ \mathrm J', r'W=75\cdot3{,}4\cos60^\circ=127{,}5\ \mathrm J'),
        ('212,5 J, alltså ungefär 213 J.', '127,5 J, alltså ungefär 128 J.'),
    ], {'rättSvar': {1: 127.5}}),
    '5.533': ([
        ('En hockeypuck med massan 0,25 kg glider på isen med farten 25 m/s. Friktionstalet är 0,030.', 'En hockeypuck med massan 0,17 kg glider på isen med farten 20 m/s. Friktionstalet är 0,050.'),
        (r'f=0{,}030\cdot0{,}25\cdot9{,}82=0{,}07365\ \mathrm N\approx0{,}0737\ \mathrm N', r'f=0{,}050\cdot0{,}17\cdot9{,}82\approx0{,}0835\ \mathrm N'),
        ('</strong> 0,0737 N.', '</strong> 0,0835 N.'),
        (r'a=0{,}030\cdot9{,}82=0{,}2946', r'a=0{,}050\cdot9{,}82=0{,}491'),
        (r'\frac{25}{0{,}2946}\approx84{,}9\ \mathrm s', r'\frac{20}{0{,}491}\approx40{,}7\ \mathrm s'),
        ('</strong> 84,9 s.', '</strong> 40,7 s.'),
        (r'\frac{0{,}25\cdot25^2}{2}\approx78{,}1\ \mathrm J', r'\frac{0{,}17\cdot20^2}{2}=34\ \mathrm J'),
        ('</strong> 78,1 J.', '</strong> 34 J.'),
    ], {'rättSvar': {0: 0.050 * 0.17 * g, 1: 20 / (0.050 * g), 2: 0.17 * 20 ** 2 / 2}, 'tolerans': {2: 0.5}}),

    '6.513': ([
        ('En tank innehåller luft med trycket 8,00 MPa vid 10,0 °C. Temperaturen höjs till 100 °C.', 'En gasflaska innehåller luft med trycket 5,00 MPa vid 15,0 °C. Temperaturen höjs till 80,0 °C.'),
        (r'T_1=10+273{,}15=283{,}15\,\mathrm K\), \(T_2=100+273{,}15=373{,}15', r'T_1=15+273{,}15=288{,}15\,\mathrm K\), \(T_2=80+273{,}15=353{,}15'),
        (r'p_2=8000000\cdot\frac{373{,}15}{283{,}15}', r'p_2=5000000\cdot\frac{353{,}15}{288{,}15}'),
        (r'\(1{,}05\cdot10^{7}\,\mathrm{Pa}\)', r'\(6{,}13\cdot10^{6}\,\mathrm{Pa}\)'),
    ], {'rättSvar': {0: 5.00e6 * 353.15 / 288.15}, 'tolerans': {0: 5000}, 'rättSvar273': {0: 5.00e6 * 353 / 288}}),
    '6.515': ([
        ('Vid 20 °C är det absoluta trycket 6,4 MPa. Bestäm trycket när behållaren har värmts till 250 °C.', 'Vid 22 °C är det absoluta trycket 4,8 MPa. Bestäm trycket när behållaren har värmts till 180 °C.'),
        (r'T_1=20+273{,}15=293{,}15\,\mathrm K\), \(T_2=250+273{,}15=523{,}15', r'T_1=22+273{,}15=295{,}15\,\mathrm K\), \(T_2=180+273{,}15=453{,}15'),
        (r'p_2=6{,}4\cdot10^6\cdot\frac{523{,}15}{293{,}15}', r'p_2=4{,}8\cdot10^6\cdot\frac{453{,}15}{295{,}15}'),
        (r'\(1{,}14\cdot10^{7}\,\mathrm{Pa}\)', r'\(7{,}37\cdot10^{6}\,\mathrm{Pa}\)'),
    ], {'rättSvar': {None: 4.8e6 * 453.15 / 295.15}, 'tolerans': {None: 5000}, 'rättSvar273': {None: 4.8e6 * 453 / 295}}),
    '6.517': ([
        ('En dosa med luft vid 20,0 °C', 'En dosa med luft vid 25,0 °C'),
        ('har det absoluta trycket fördubblats?', 'har det absoluta trycket ökat med 50 %?'),
        (r'T_1=20+273{,}15=293{,}15\,\mathrm K', r'T_1=25+273{,}15=298{,}15\,\mathrm K'),
        ('<p>Dubbelt tryck kräver dubbel temperatur i kelvin.</p>', '<p>Trycket ska bli 1,5 gånger så stort. Då måste också temperaturen i kelvin bli 1,5 gånger så stor.</p>'),
        (r'T_2=2\cdot293{,}15=586{,}30\,\mathrm K\]\[t_2=586{,}30-273{,}15=313{,}15', r'T_2=1{,}5\cdot298{,}15\approx447{,}23\,\mathrm K\]\[t_2=447{,}23-273{,}15\approx174{,}08'),
        (r'\(313\,{}^\circ\mathrm C\)', r'\(174\,{}^\circ\mathrm C\)'),
    ], {'rättSvar': {None: 1.5 * 298.15 - 273.15}, 'rättSvar273': {None: 174}}),
    '6.520': ([
        ('I en sluten flygplanskabin höjs temperaturen från 18 °C till 24 °C.', 'En sluten glasburk står i en varm bil, och luften i burken värms från 20 °C till 60 °C.'),
        (r'T_1=18+273{,}15=291{,}15\,\mathrm K\), \(T_2=24+273{,}15=297{,}15', r'T_1=20+273{,}15=293{,}15\,\mathrm K\), \(T_2=60+273{,}15=333{,}15'),
        (r'\frac{297{,}15}{291{,}15}', r'\frac{333{,}15}{293{,}15}'),
        (r'\(2{,}06\,\%\)', r'\(13{,}6\,\%\)'),
    ], {'rättSvar': {None: (333.15 / 293.15 - 1) * 100}, 'tolerans': {None: 0.05}, 'rättSvar273': {None: (333 / 293 - 1) * 100}}),
    '6.522': ([
        ('har det absoluta trycket 204 atm vid 29 °C. Senare har trycket sjunkit till 191 atm.', 'har det absoluta trycket 210 atm vid 32 °C. Flaskan sänks ned i kallt vatten, och trycket sjunker till 196 atm.'),
        (r'T_1=29+273{,}15=302{,}15', r'T_1=32+273{,}15=305{,}15'),
        (r'T_2=302{,}15\cdot\frac{191}{204}\approx282{,}895', r'T_2=305{,}15\cdot\frac{196}{210}\approx284{,}807'),
        (r't_2=T_2-273{,}15\approx9{,}745', r't_2=T_2-273{,}15\approx11{,}657'),
        (r'\(9{,}75\,{}^\circ\mathrm C\)', r'\(11{,}7\,{}^\circ\mathrm C\)'),
    ], {'rättSvar': {None: 305.15 * 196 / 210 - 273.15}, 'tolerans': {None: 0.05}, 'rättSvar273': {None: 305 * 196 / 210 - 273}}),
    '6.523': ([
        ('En lufttät glaskula med helium har konstant volym. Gasen värms från −33 °C till 100 °C.', 'En lufttät glaskula med neon har konstant volym. Gasen värms från −20 °C till 150 °C.'),
        (r'T_1=-33+273{,}15=240{,}15\,\mathrm K\), \(T_2=100+273{,}15=373{,}15', r'T_1=-20+273{,}15=253{,}15\,\mathrm K\), \(T_2=150+273{,}15=423{,}15'),
        (r'\frac{373{,}15}{240{,}15}', r'\frac{423{,}15}{253{,}15}'),
        (r'\(55{,}4\,\%\)', r'\(67{,}2\,\%\)'),
    ], {'rättSvar': {None: (423.15 / 253.15 - 1) * 100}, 'rättSvar273': {None: (423 / 253 - 1) * 100}}),
    '6.524': ([
        ('från början 46,0 cm lång', 'från början 40,0 cm lång'),
        ('när trycket når 0,280 MPa', 'när trycket når 0,250 MPa'),
        (r'0{,}280\,\mathrm{MPa}=280\,\mathrm{kPa}', r'0{,}250\,\mathrm{MPa}=250\,\mathrm{kPa}'),
        (r'L_2=46{,}0\cdot\frac{101{,}3}{280}\approx16{,}6421', r'L_2=40{,}0\cdot\frac{101{,}3}{250}\approx16{,}208'),
        (r'x=46{,}0-L_2\approx29{,}3579', r'x=40{,}0-L_2\approx23{,}792'),
        (r'\(0{,}294\,\mathrm{m}\)', r'\(0{,}238\,\mathrm{m}\)'),
    ], {'rättSvar': {None: (40.0 - 40.0 * 101.3 / 250) / 100}}),
    '6.526': ([
        (r'volymen \(6{,}15\cdot10^{-2}\) m³ innehåller luft vid 101,3 kPa och 15 °C. Lådan försluts och värms till 165 °C.', r'volymen \(2{,}70\cdot10^{-2}\) m³ innehåller luft vid 101,3 kPa och 20 °C. Lådan försluts och värms till 120 °C.'),
        (r'T_1=15+273{,}15=288{,}15\,\mathrm K\), \(T_2=165+273{,}15=438{,}15', r'T_1=20+273{,}15=293{,}15\,\mathrm K\), \(T_2=120+273{,}15=393{,}15'),
        (r'A=V^{2/3}=0{,}0615^{2/3}\,\mathrm{m^2}', r'A=V^{2/3}=0{,}0270^{2/3}=0{,}0900\,\mathrm{m^2}'),
        (r'\frac{438{,}15}{288{,}15}', r'\frac{393{,}15}{293{,}15}'),
        (r'F=(p_2-101300)\cdot0{,}0615^{2/3}\,\mathrm N', r'F=(p_2-101300)\cdot0{,}0900\,\mathrm N'),
        (r'\(8{,}22\cdot10^{3}\,\mathrm{N}\)', r'\(3{,}11\cdot10^{3}\,\mathrm{N}\)'),
    ], {'rättSvar': {None: 101300 * (393.15 / 293.15 - 1) * 0.0270 ** (2 / 3)}, 'rättSvar273': {None: 101300 * (393 / 293 - 1) * 0.0270 ** (2 / 3)}}),
    '6.529': ([
        ('Det absoluta trycket i en tryckkokare är 200 kPa.', 'Det absoluta trycket i en tryckkokare är 180 kPa.'),
        ('ett runt hål med diametern 3,0 mm', 'ett runt hål med diametern 2,5 mm'),
        (r'\Delta p=(200-101)\cdot1000=99000', r'\Delta p=(180-101)\cdot1000=79000'),
        (r'A=\pi(0{,}0030/2)^2\approx0{,}00000706858', r'A=\pi(0{,}0025/2)^2\approx0{,}00000490874'),
        (r'\frac{99000\cdot\pi\cdot0{,}0015^2}{9{,}82}', r'\frac{79000\cdot\pi\cdot0{,}00125^2}{9{,}82}'),
        (r'\(0{,}0713\,\mathrm{kg}\)', r'\(0{,}0395\,\mathrm{kg}\)'),
    ], {'rättSvar': {None: 79000 * pi * 0.00125 ** 2 / g}}),
    '6.533': ([
        ('En väderballong växer från 4,0 m³ till 12 m³ samtidigt som temperaturen sjunker från 20 °C till −10 °C.', 'En väderballong växer från 3,0 m³ till 7,5 m³ samtidigt som temperaturen sjunker från 15 °C till −25 °C.'),
        (r'T_1=20+273{,}15=293{,}15\,\mathrm K\), \(T_2=-10+273{,}15=263{,}15', r'T_1=15+273{,}15=288{,}15\,\mathrm K\), \(T_2=-25+273{,}15=248{,}15'),
        (r'\frac4{12}\cdot\frac{263{,}15}{293{,}15}', r'\frac{3{,}0}{7{,}5}\cdot\frac{248{,}15}{288{,}15}'),
        (r'\(3{,}03\cdot10^{4}\,\mathrm{Pa}\)', r'\(3{,}49\cdot10^{4}\,\mathrm{Pa}\)'),
    ], {'rättSvar': {None: 101300 * 3.0 / 7.5 * 248.15 / 288.15}, 'rättSvar273': {None: 101300 * 3.0 / 7.5 * 248 / 288}}),
    '6.537': ([
        ('En dykflaska rymmer 10,0 liter och har starttrycket 10,0 MPa absolut. Dykaren använder 0,500 liter luft per sekund,', 'En dykflaska rymmer 12,0 liter och har starttrycket 20,0 MPa absolut. Dykaren använder 0,400 liter luft per sekund,'),
        ('Hur länge räcker luften på 2,0 m djup?', 'Hur länge räcker luften på 5,0 m djup?'),
        ('Hur länge räcker luften på 20 m djup?', 'Hur länge räcker luften på 15 m djup?'),
        ('Beräkna trycket på 2,0 m djup.', 'Beräkna trycket på 5,0 m djup.'),
        ('Beräkna trycket på 20 m djup.', 'Beräkna trycket på 15 m djup.'),
        (r'p=101300+1000\cdot9{,}82\cdot2\\=120940', r'p=101300+1000\cdot9{,}82\cdot5\\=150400'),
        (r'p=101300+1000\cdot9{,}82\cdot20\\=297700', r'p=101300+1000\cdot9{,}82\cdot15\\=248600'),
        (r'\frac{10000000}{120940}-1\right)\cdot10{,}0\,\mathrm{liter}', r'\frac{20000000}{150400}-1\right)\cdot12{,}0\,\mathrm{liter}'),
        (r'\frac{10000000}{297700}-1\right)\cdot10{,}0\,\mathrm{liter}', r'\frac{20000000}{248600}-1\right)\cdot12{,}0\,\mathrm{liter}'),
        ('Minustecknet tar bort de 10,0 liter som blir kvar vid sluttrycket. Dividera med 0,500 liter per sekund', 'Minustecknet tar bort de 12,0 liter som blir kvar vid sluttrycket. Dividera med 0,400 liter per sekund'),
        (r't=\frac V{0{,}500\cdot60}', r't=\frac V{0{,}400\cdot60}'),
        (r'\(27{,}2\,\mathrm{min}\)', r'\(66{,}0\,\mathrm{min}\)'),
        (r'\(10{,}9\,\mathrm{min}\)', r'\(39{,}7\,\mathrm{min}\)'),
    ], {'rättSvar': {0: (20e6 / (101300 + 1000 * g * 5) - 1) * 12.0 / (0.400 * 60),
                     1: (20e6 / (101300 + 1000 * g * 15) - 1) * 12.0 / (0.400 * 60)}}),
    '6.542': ([
        ('En lufttät cylinder är 1,00 m lång', 'En lufttät cylinder är 1,20 m lång'),
        ('kolv mellan kvävgas och vätgas', 'kolv mellan syrgas och helium'),
        ('På ena sidan finns kvävgas med molmassan 28 g/mol och på den andra vätgas med molmassan 2,0 g/mol.', 'På ena sidan finns syrgas med molmassan 32 g/mol och på den andra helium med molmassan 4,0 g/mol.'),
        ('från cylinderänden på kvävesidan', 'från cylinderänden på syrgassidan'),
        (r'\frac{n_{\mathrm{H_2}}}{n_{\mathrm{N_2}}}=\frac{28}{2{,}0}=14.', r'\frac{n_{\mathrm{He}}}{n_{\mathrm{O_2}}}=\frac{32}{4{,}0}=8{,}0.'),
        ('Vätgasen tar därför 14 gånger så stor volym som kvävgasen. Eftersom cylinderns area är konstant blir förhållandet mellan längderna också 14:1. Kvävgasens del är 1 av totalt 15 delar.',
         'Heliumet tar därför 8 gånger så stor volym som syrgasen. Eftersom cylinderns area är konstant blir förhållandet mellan längderna också 8:1. Syrgasens del är 1 av totalt 9 delar.'),
        (r'x=\frac{1{,}00}{14+1}', r'x=\frac{1{,}20}{8+1}'),
        (r'\(0{,}0667\,\mathrm{m}\)', r'\(0{,}133\,\mathrm{m}\)'),
    ], {'rättSvar': {None: 1.20 / 9}, 'tolerans': {None: 0.0005}}),
    '6.545': ([
        ('En behållare på 2,00 liter innehåller 3,00 mol gas vid −120 °C.', 'En behållare på 5,00 liter innehåller 2,50 mol gas vid −50 °C.'),
        (r'T_1=-120+273{,}15=153{,}15', r'T_1=-50+273{,}15=223{,}15'),
        ('Volymen 2,00 liter är 0,00200 m³.', 'Volymen 5,00 liter är 0,00500 m³.'),
        (r'\frac{3{,}00\cdot8{,}314\cdot153{,}15}{0{,}00200}', r'\frac{2{,}50\cdot8{,}314\cdot223{,}15}{0{,}00500}'),
        (r'\(1{,}91\cdot10^{6}\,\mathrm{Pa}\)', r'\(9{,}28\cdot10^{5}\,\mathrm{Pa}\)'),
    ], {'rättSvar': {1: 2.50 * 8.314 * 223.15 / 0.00500}, 'tolerans': {1: 500}, 'rättSvar273': {1: 2.50 * 8.314 * 223 / 0.00500},
                     'svarTabell': {'1': varianter(lambda R, k: 2.50 * R * 223.15 / 0.00500)}}),
    '6.547': ([
        ('Ett rum är 6,0 m × 3,0 m × 2,5 m. Luften i rummet har trycket 101,3 kPa och temperaturen 22 °C.', 'Ett klassrum är 8,0 m × 7,0 m × 3,0 m. Luften i rummet har trycket 101,3 kPa och temperaturen 20 °C.'),
        (r'T_1=22+273{,}15=295{,}15', r'T_1=20+273{,}15=293{,}15'),
        (r'\(6{,}0\cdot3{,}0\cdot2{,}5=45\,\mathrm{m^3}\)', r'\(8{,}0\cdot7{,}0\cdot3{,}0=168\,\mathrm{m^3}\)'),
        (r'\frac{101300\cdot45}{1{,}381\cdot10^{-23}\cdot295{,}15}', r'\frac{101300\cdot168}{1{,}381\cdot10^{-23}\cdot293{,}15}'),
        (r'\(1{,}12\cdot10^{27}\)', r'\(4{,}20\cdot10^{27}\)'),
        ('I rymden finns ungefär 1 atom per cm³ och temperaturen är 3 K.', 'Ett gasmoln mellan stjärnorna innehåller ungefär 30 atomer per cm³ och har temperaturen 80 K.'),
        (r'<p>En atom per cm³ är \(10^6\) atomer per m³.', r'<p>30 atomer per cm³ är \(3{,}0\cdot10^7\) atomer per m³.'),
        (r'=10^6\cdot1{,}381\cdot10^{-23}\cdot3\\=4{,}143\cdot10^{-17}\,\mathrm{Pa}.', r'=3{,}0\cdot10^7\cdot1{,}381\cdot10^{-23}\cdot80\\\approx3{,}31\cdot10^{-14}\,\mathrm{Pa}.'),
        (r'\(4{,}14\cdot10^{-17}\,\mathrm{Pa}\)', r'\(3{,}31\cdot10^{-14}\,\mathrm{Pa}\)'),
    ], {'rättSvar': {0: 101300 * 168 / (k_B * 293.15), 1: 3.0e7 * k_B * 80}, 'tolerans': {1: 5e-17}, 'rättSvar273': {0: 101300 * 168 / (k_B * 293)},
                     'svarTabell': {'0': varianter(lambda R, k: 101300 * 168 / (k * 293.15)), '1': varianter(lambda R, k: 3.0e7 * k * 80)}}),
    '6.548': ([
        ('när temperaturen höjs från 16,0 °C till 20,0 °C', 'när temperaturen höjs från 12,0 °C till 21,0 °C'),
        (r'T_1=16+273{,}15=289{,}15\,\mathrm K\), \(T_2=20+273{,}15=293{,}15', r'T_1=12+273{,}15=285{,}15\,\mathrm K\), \(T_2=21+273{,}15=294{,}15'),
        (r'\frac{289{,}15}{293{,}15}', r'\frac{285{,}15}{294{,}15}'),
        (r'\(1{,}36\,\%\)', r'\(3{,}06\,\%\)'),
    ], {'rättSvar': {0: (1 - 285.15 / 294.15) * 100}, 'rättSvar273': {0: (1 - 285 / 294) * 100}}),
}


def main():
    k = Kortbyte('fy1')
    for uid, (par, falt) in AND.items():
        q = k.kopia(uid)
        for a, c in par:
            tr = [0]
            q = ers_overallt(q, a, c, tr)
            assert tr[0] or innehaller(q, c), (uid, a[:70])
            if '-v' in sys.argv:
                print(uid, tr[0], a[:50])
        for f, idx in falt.items():
            for i, v in idx.items():
                if i is None:
                    assert not isinstance(q[f], list), (uid, f)
                    q[f] = v
                else:
                    q[f][i] = v
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
