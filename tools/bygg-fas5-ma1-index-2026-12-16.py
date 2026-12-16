r"""Kvalitetslyftet fas 5, Ma1a (2026-12-16): område `index` (Index, 52 uppgifter).

Brister:
- 18 uppgifter hade mallfacit utan rubriker för uppgiften: ”Index: värde/basvärde = index/100” följt av en enda
  formel, ”Jämför två index med en kvot” och ”Nytt basår: dela med det nya basårets index”. 3.109 hade ”Steg 1:”,
  3.73 hade en del av lösningen utanför deluppgiften c), och 3.639 hade en trasig mening (”Läs av i diagrammet Högst
  index har 2022.”).
- Delkorten i 3.25, 3.26 och 3.73 hade huvuduppgiftens ledtråd, som hänvisar till andra delar (”I c behöver du …”).
- Kloner: 3.455–3.458 (”Ett prisindex har basåret 2010 … Hur många procent har priserna ökat?”) och 3.464–3.467
  (”Ett index ökade från 120 till 132.”) hade samma text, ledtråd och lösning med nya tal. Abstrakta uppgifter
  (”Basårets värde är 200 och årets värde är 230.”) i 3.225–3.232. 3.468–3.470 hade samma ledtråd.

Nu har varje uppgift ett eget sammanhang och en lösning med rubriker för just den uppgiften. Svaren är oförändrade
utom där sammanhanget gav nya storheter: 3.229 (1 200 laxar), 3.231 (72 000 besökare) och 3.230 (exakt värde, så att
både 87 och 86,96 godtas). 3.76 har rättSvar 307,2 i stället för texten ”307.20”, så att 307 kr godtas. Delkortet 3.73 c)
frågar med hur många procent köpkraften har minskat (det visas efter b), i stället för ”förändrats”, där eleven inte vet
om svaret ska vara negativt.

Lämnat: pilotuppgifterna 3.459–3.463 (gjorda i pilotprovet).

Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test: tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-index-2026-12-16.py [--skriv]
"""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, al, p, li  # noqa: E402
from fas5_hjalp import lika, nara, har, enkel, flerdel, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'index'
BAS = 'Basåret har index 100'


# ================================================================== tolka index mot basåret (nivå 1)
def u_3_04(g):
    har(g, 'Ett prisindex är 100 basåret och 124 ett senare år.')
    return enkel([li(f'{BAS}, alltså 100 %', p('Index 124 betyder att priserna är 124 % av priserna basåret.'),
                     mt(r'124\ \%-100\ \%=24\ \%'))], 'Priserna har ökat med 24 %.',
                 'Hur många procent av basårets priser är index 124?',
                 'Ett index för priset på kaffe var 100 basåret och 124 ett senare år. Hur många procent hade kaffet '
                 'blivit dyrare?')


def u_3_74(g):
    har(g, 'Ett index är 100 år 2020 och 115 år 2025.')
    return enkel([li('År 2020 är basår med index 100',
                     p('Index 115 år 2025 betyder 115 % av antalet resenärer år 2020.'),
                     mt(r'115\ \%-100\ \%=15\ \%'))], 'Det var 15 % fler resenärer år 2025.',
                 'Vilket år är basår? Hur många procent över 100 ligger index 115?',
                 'Ett index för antalet resenärer med stadens bussar var 100 år 2020 och 115 år 2025. Hur många procent '
                 'fler resenärer var det år 2025 än år 2020?')


def u_3_455(g):
    har(g, 'År 2024 är indexet 118.')
    return enkel([li('Index 118 betyder 118 % av priserna år 2010', mt(r'118\ \%-100\ \%=18\ \%'))],
                 'Livsmedelspriserna har ökat med 18 %.', 'Vilket index har basåret?',
                 'Ett index för livsmedelspriser har basåret 2010, med index 100. År 2024 är indexet 118. Hur många '
                 'procent har livsmedelspriserna ökat sedan 2010?')


def u_3_456(g):
    har(g, 'År 2023 är indexet 135.')
    return enkel([li('Jämför index 135 med basårets 100', p('Hyrorna år 2023 är 135 % av hyrorna år 2010.'),
                     mt(r'135-100=35'))], 'Hyrorna har stigit med 35 %.',
                 'Hur långt över 100 ligger indexet år 2023?',
                 'Ett index för hyror i en stad har basåret 2010, med index 100. År 2023 är indexet 135. Med hur många '
                 'procent har hyrorna stigit sedan 2010?')


def u_3_457(g):
    har(g, 'År 2021 är indexet 96.')
    return enkel([li('Index under 100 betyder att priserna har sjunkit',
                     p('Index 96 betyder att tv-apparaterna kostar 96 % av vad de kostade 2010.'),
                     mt(r'100\ \%-96\ \%=4\ \%'))], 'Priserna har sjunkit med 4 %.',
                 'Indexet är lägre än 100. Hur många procent saknas till 100?',
                 'Ett index för priset på tv-apparater har basåret 2010, med index 100. År 2021 är indexet 96. Hur '
                 'många procent har priserna sjunkit sedan 2010?')


def u_3_458(g):
    har(g, 'År 2025 är indexet 152.')
    return enkel([li('Ökningen är det som ligger över 100', mt(r'152-100=52'),
                     p('Att bygga ett hus kostar alltså 152 % av vad det kostade 2010.'))],
                 'Byggkostnaderna har ökat med 52 %.', 'Vad betyder index 152 jämfört med basårets 100?',
                 'Ett byggkostnadsindex visar vad det kostar att bygga ett hus. Basåret är 2010, med index 100. År 2025 '
                 'är indexet 152. Hur många procent har byggkostnaderna ökat sedan 2010?')


def u_3_632(g):
    har(g, 'Diagrammet visar ett prisindex med basåret 2020.')
    return enkel([li('Läs av index för 2024 i diagrammet', p('Stapeln för 2024 når 116. År 2020 har index 100.')),
                  li('Ökningen är det som ligger över 100', mt(r'116-100=16'))], 'Priserna har ökat med 16 %.',
                 'Vilket index har 2024? Jämför med basårets 100.')


def u_3_633(g):
    har(g, 'Diagrammet visar ett index för bostadspriser med basåret 2015.')
    return enkel([li('Läs av index för 2025', p('Index 2025 är 165, och basåret 2015 har index 100.')),
                  li('Index 165 betyder 165 % av priset 2015', mt(r'165\ \%-100\ \%=65\ \%'),
                     p('Värdena för 2019 och 2022 behövs inte.'))], 'Bostäderna var 65 % dyrare 2025.',
                 'Vilka två år jämför frågan? Vilket av dem är basår?')


# ================================================================== beräkna index (nivå 1–2)
def u_3_225(g):
    har(g, 'Basårets värde är 200 och årets värde är 230.')
    lika(Fr(230, 200) * 100, 115)
    return enkel([li(r'Index är priset i procent av priset basåret',
                     mt(r'\text{index}=\frac{\text{pris i år}}{\text{pris basåret}}\cdot100')),
                  li('Sätt in priserna för busskortet', mt(r'\frac{230}{200}\cdot100=1{,}15\cdot100=115'))],
                 'Indexet är 115.', 'Hur många procent av priset basåret är 230 kr?',
                 'Ett busskort kostade 200 kr basåret och kostar 230 kr i år. Beräkna ett prisindex för busskortet i år, '
                 'när basåret har index 100.')


def u_3_226(g):
    har(g, 'Basårets värde är 400 och årets värde är 360.')
    lika(Fr(360, 400) * 100, 90)
    return enkel([li('Jämför antalet elever i år med antalet basåret', mt(r'\frac{360}{400}=0{,}90')),
                  li('Basåret ska ha index 100, så multiplicera med 100', mt(r'0{,}90\cdot100=90'),
                     p('Index under 100 visar att antalet elever har minskat, med 10 %.'))], 'Indexet är 90.',
                 'Vilken andel av antalet elever basåret är 360 elever?',
                 'En skola hade 400 elever basåret och har 360 elever i år. Beräkna ett index för antalet elever i år, '
                 'när basåret har index 100.')


def u_3_636(g):
    har(g, 'En liter mjölk kostade 12,50 kr basåret och kostar nu 16,25 kr.')
    lika(Fr(1625, 1250) * 100, 130)
    return enkel([li('Dela dagens pris med priset basåret', mt(r'\frac{16{,}25}{12{,}50}=1{,}30')),
                  li('Index är kvoten gånger 100', mt(r'1{,}30\cdot100=130'),
                     p('Mjölken kostar alltså 130 % av vad den kostade basåret.'))], 'Prisindex är 130.')


def u_3_643(g):
    har(g, 'Kvittona visar vad en familjs veckohandling kostade år 2019 och år 2025.')
    lika(Fr(1088, 850) * 100, 128)
    return enkel([li('Läs av summorna på kvittona', p('År 2019: 850 kr. År 2025: 1 088 kr.')),
                  li('År 2019 är basår och får index 100', mt(r'\frac{1\,088}{850}\cdot100=1{,}28\cdot100=128'))],
                 'Index för veckohandlingen år 2025 är 128.', 'Hur många procent av beloppet 2019 är beloppet 2025?')


# ================================================================== pris när priset följer index (nivå 2)
def u_3_76(g):
    har(g, 'En vara kostade 240 kr när index var 100.')
    lika(240 * Fr(128, 100), Fr(30720, 100))
    return enkel([li('Index 128 ger förändringsfaktorn 1,28',
                     p('Priset ska bli 128 % av priset vid index 100.')),
                  li('Multiplicera det gamla priset med faktorn', mt(r'240\cdot1{,}28=307{,}20'))], '307,20 kr',
                 'Hur många procent av det gamla priset ska det nya priset vara?',
                 'En hockeyklubba kostade 240 kr när ett prisindex för sportartiklar var 100. Vad kostar klubban när '
                 'indexet är 128, om priset har följt indexet?', svarEnhet='kr', rättSvar=307.2)


def u_3_227(g):
    har(g, 'Basårets värde är 80. Ett senare år är index 125.')
    return enkel([li('Index 125 betyder 125 % av priset basåret', mt(r'80\cdot1{,}25=100'))], '100 kr',
                 'Vilken förändringsfaktor motsvarar index 125?',
                 'En pizza kostade 80 kr basåret. Ett senare år är prisindex för restaurangmat 125. Vad kostar pizzan '
                 'då, om priset har följt indexet?', svarEnhet='kr')


def u_3_231(g):
    har(g, 'Basårets värde är 60. Ett senare år är index 120.')
    lika(60000 * Fr(120, 100), 72000)
    return enkel([li('Index 120 betyder 20 % fler besökare än basåret', mt(r'60\,000\cdot1{,}20=72\,000'))],
                 '72 000 besökare', 'Vilken förändringsfaktor motsvarar index 120?',
                 'Ett museum hade 60 000 besökare år 2015. Ett index för antalet besökare har 2015 som basår. År 2025 '
                 'är indexet 120. Hur många besökare hade museet år 2025?', rättSvar=72000)


def u_3_536(g):
    har(g, 'En vara i gruppen kostade 45 kr år 2010 och har följt indexet.')
    return enkel([li('Index 138 betyder 138 % av priset 2010', p('Förändringsfaktorn är 1,38.')),
                  li('Multiplicera priset 2010 med faktorn', mt(r'45\cdot1{,}38=62{,}10'))], '62,10 kr',
                 'Hur många gånger högre är priserna när indexet är 138?',
                 'Ett prisindex för glass har basåret 2010, med index 100. År 2024 är indexet 138. En strut kostade '
                 '45 kr år 2010 och har följt indexet. Vad kostar struten år 2024?')


# ================================================================== tillbaka till basåret (nivå 2)
def u_3_110(g):
    har(g, 'Ett pris är 540 kr när index är 120.')
    lika(Fr(540) / Fr(120, 100), 450)
    return enkel([li('Priset i dag är 120 % av priset basåret', mt(r'x\cdot1{,}20=540')),
                  li('Dela med förändringsfaktorn för att gå baklänges', mt(r'x=\frac{540}{1{,}20}=450'),
                     p('Kontroll: 450 · 1,20 = 540.'))], '450 kr',
                 'Vilket pris gånger 1,20 blir 540 kr?',
                 'En hotellnatt kostar 540 kr. Prisindex för hotell är då 120, med index 100 basåret. Vad kostade '
                 'natten basåret, om priset har följt indexet?', svarEnhet='kr')


def u_3_229(g):
    har(g, 'Ett värde är 102 när index är 85.')
    lika(Fr(1020) / Fr(85, 100), 1200)
    return enkel([li('Index 85 betyder att antalet är 85 % av antalet 2015', mt(r'x\cdot0{,}85=1\,020')),
                  li('Dela med 0,85', mt(r'x=\frac{1\,020}{0{,}85}=1\,200'),
                     p('Antalet laxar har minskat med 15 % sedan 2015.'))], '1 200 laxar',
                 'Är antalet år 2024 större eller mindre än antalet 2015? Hur många procent av antalet 2015 är det?',
                 'I en älv räknades 1 020 laxar år 2024. Ett index för antalet laxar har 2015 som basår, och år 2024 '
                 'var indexet 85. Hur många laxar räknades år 2015?', rättSvar=1200)


def u_3_232(g):
    har(g, 'Ett värde är 304 när index är 95.')
    lika(Fr(304) / Fr(95, 100), 320)
    return enkel([li('Index 95 betyder att spelet kostar 95 % av priset basåret', mt(r'x\cdot0{,}95=304')),
                  li('Dela med förändringsfaktorn', mt(r'x=\frac{304}{0{,}95}=320'),
                     p('Spelet var dyrare basåret, vilket stämmer med att indexet är lägre än 100.'))], '320 kr',
                 'Vilket pris gånger 0,95 blir 304 kr?',
                 'Ett datorspel kostar 304 kr när ett prisindex för spel är 95. Vad kostade spelet basåret, då indexet '
                 'var 100, om priset har följt indexet?', svarEnhet='kr')


def u_3_638(g):
    har(g, 'En jacka kostar i dag 455 kr när prisindex är 130.')
    lika(Fr(455) / Fr(130, 100), 350)
    return enkel([li('Priset i dag är 130 % av priset basåret', mt(r'x\cdot1{,}30=455')),
                  li('Räkna baklänges', mt(r'x=\frac{455}{1{,}30}=350'), p('Kontroll: 350 · 1,30 = 455.'))], '350 kr',
                 'Ska priset basåret vara högre eller lägre än 455 kr? Med vilken faktor har priset ändrats?')


# ================================================================== två år som inte är basår (nivå 2–3)
def u_3_228(g):
    har(g, 'Ett index är 110 ett år och 121 fem år senare.')
    lika(Fr(121, 110), Fr(11, 10))
    return enkel([li('Jämför med indexet år 2019, inte med 100', mt(r'\frac{121}{110}=1{,}10')),
                  li('Förändringsfaktorn 1,10 betyder en ökning med 10 %',
                     p('Skillnaden 11 indexenheter är inte 11 %, eftersom 2019 inte har index 100.'))],
                 'Avgiften ökade med 10 %.', 'Vilket år är jämförelsebas i frågan, och vilket index har det året?',
                 'Ett index för vattenavgiften i en kommun var 110 år 2019 och 121 år 2024. Hur många procent ökade '
                 'vattenavgiften mellan 2019 och 2024?')


def u_3_233(g):
    har(g, 'Ett index är 120 år 2018 och 150 år 2024.')
    return enkel([li('Dela indexet 2024 med indexet 2018', mt(r'\frac{150}{120}=1{,}25')),
                  li('Tolka förändringsfaktorn', p('Faktorn 1,25 betyder att biljetterna var 25 % dyrare. '
                                                   'Skillnaden 30 indexenheter är inte 30 %.'))],
                 'Biljetterna var 25 % dyrare år 2024.', 'Vilket år jämför du med? Dividera, subtrahera inte.',
                 'Ett index för priset på konsertbiljetter var 120 år 2018 och 150 år 2024. Hur många procent dyrare '
                 'var biljetterna år 2024 än år 2018?')


def u_3_464(g):
    har(g, 'Ett index ökade från 120 till 132.')
    return enkel([li('Elpriset ökade med 12 indexenheter', mt(r'132-120=12')),
                  li('Jämför ökningen med startindexet 120', mt(r'\frac{12}{120}=0{,}10=10\ \%'))],
                 'Elpriset ökade med 10 %.', 'Vilket index ska ökningen jämföras med?',
                 'Ett index för elpriset ökade från 120 till 132 under ett år. Hur många procent ökade elpriset?')


def u_3_465(g):
    har(g, 'Ett index minskade från 250 till 240.')
    return enkel([li('Indexet minskade med 10 enheter', mt(r'250-240=10')),
                  li('Jämför minskningen med indexet före', mt(r'\frac{10}{250}=0{,}04=4\ \%'))],
                 'Priserna minskade med 4 %.', 'Är 10 indexenheter samma sak som 10 % här?',
                 'Ett index för priset på begagnade bilar minskade från 250 till 240 under ett halvår. Hur många '
                 'procent minskade priserna?')


def u_3_466(g):
    har(g, 'Ett index ökade från 180 till 207.')
    return enkel([li('Förändringsfaktor = nytt index / gammalt index', mt(r'\frac{207}{180}=1{,}15')),
                  li('Faktorn 1,15 betyder en ökning med 15 %',
                     p('Kontroll: ökningen 27 är 15 % av 180, eftersom 0,15 · 180 = 27.'))],
                 'Lönerna ökade med 15 %.', 'Dela det nya indexet med det gamla. Vad betyder faktorn?',
                 'Ett löneindex för undersköterskor ökade från 180 till 207 på sex år. Hur många procent ökade lönerna?')


def u_3_467(g):
    har(g, 'Ett index ökade från 140 till 175.')
    return enkel([li('Hyrorna steg med 35 indexenheter', mt(r'175-140=35')),
                  li('Ökningen i procent av startindexet', mt(r'\frac{35}{140}=0{,}25=25\ \%'))],
                 'Hyrorna steg med 25 %.', 'Hur stor del av 140 är ökningen?',
                 'Ett index för hyror i en kommun steg från 140 till 175 på tio år. Hur många procent steg hyrorna?')


def u_8_11(g):
    har(g, 'Hur många procent steg priset från 2023 till 2025?')
    lika(Fr(178 - 160, 160) * 100, Fr(1125, 100))
    return enkel([li('Priset steg med 18 indexenheter', mt(r'178-160=18')),
                  li('Jämför med indexet år 2023', mt(r'\frac{18}{160}=0{,}1125=11{,}25\ \%'))], 'Priset steg med '
                 '11,25 %.', 'Vilket års index är 100 % i den här jämförelsen?')


def u_3_637(g):
    har(g, 'Diagrammet visar ett prisindex.')
    lika(Fr(140, 125), Fr(112, 100))
    return enkel([li('Läs av index för 2022 och 2024', p('År 2022: 125. År 2024: 140.')),
                  li('Förändringsfaktor = index 2024 / index 2022', mt(r'\frac{140}{125}=1{,}12')),
                  li('Faktorn 1,12 betyder en ökning med 12 %',
                     p('Indexet steg 15 enheter, men 15 är 12 % av 125.'))], 'Priserna steg med 12 %.',
                 'Vilket år är jämförelseåret? Är dess index 100?')


def u_3_634(g):
    har(g, 'En biobiljett kostade 110 kr år 2018.')
    lika(110 * Fr(126, 105), 132)
    return enkel([li('Indexets förändringsfaktor från 2018 till 2025', mt(r'\frac{126}{105}=1{,}2')),
                  li('Priset ska ändras med samma faktor', mt(r'110\cdot1{,}2=132'))], '132 kr',
                 'Med vilken faktor har indexet ändrats? År 2018 har inte index 100.')


def u_3_641(g):
    har(g, 'En hyra följer ett hyresindex.')
    nara(6400 * 128 / 112, 7314.2857, 1e-4)
    return enkel([li('Indexets förändringsfaktor', mt(r'\frac{128}{112}\approx1{,}143')),
                  li('Hyran ska ändras med samma faktor',
                     mt(r'6\,400\cdot\frac{128}{112}\approx7\,314'),
                     p('Räkna med hela kvoten och avrunda först på slutet.'))], 'Hyran är cirka 7 314 kr.',
                 'Indexet har ändrats från 112 till 128. Hur ska hyran ändras?')


# ================================================================== flera delar
def u_3_25(g):
    har(g, 'En biobiljett kostade 75 kr år 2000.')
    lika(75 * Fr(150, 100), Fr(225, 2))
    lika(Fr(135 - Fr(225, 2)) / Fr(225, 2) * 100, 20)
    a = [li('År 2000 har index 100, och år 2025 har index 150', p('Förändringsfaktorn är 1,50.')),
         li('Priset ska ändras med samma faktor', mt(r'75\cdot1{,}50=112{,}50'))]
    b = [li('Jämför med det indexjusterade priset 112,50 kr', mt(r'135-112{,}50=22{,}50')),
         li('Skillnaden i procent av 112,50 kr', mt(r'\frac{22{,}50}{112{,}50}=0{,}20=20\ \%'))]
    return flerdel([('', a, '112,50 kr', 'Vilken förändringsfaktor ger index 150 jämfört med index 100?', ''),
                    ('', b, 'Det verkliga priset är 20 % högre.',
                     'Jämför skillnaden med priset som följer index, inte med 135 kr.', '')],
                   ledtrad='Index 150 betyder 150 % av priset år 2000. I b) är det indexjusterade priset '
                           'jämförelsebas.')


def u_3_26(g):
    har(g, 'Ett prisindex har basåret 2015 med index 100. År 2025 är index 143.')
    lika(250 * Fr(143, 100), Fr(715, 2))
    lika(Fr(480) / Fr(160, 100), 300)
    a = [li('Index 143 betyder 143 % av prisnivån 2015', mt(r'143\ \%-100\ \%=43\ \%'))]
    b = [li('Förändringsfaktorn från 2015 till 2025 är 1,43', mt(r'250\cdot1{,}43=357{,}50'))]
    c = [li('Priset vid index 160 är 160 % av baspriset', mt(r'x\cdot1{,}60=480')),
         li('Dela med 1,60 för att gå tillbaka till basåret', mt(r'x=\frac{480}{1{,}60}=300'))]
    return flerdel([('', a, 'Prisnivån har stigit med 43 %.', 'Jämför index 143 med basårets 100.', ''),
                    ('', b, '357,50 kr', 'Vilken förändringsfaktor motsvarar index 143?', ''),
                    ('', c, '300 kr', 'Vilket pris gånger 1,60 blir 480 kr?', '')],
                   ledtrad='Index 143 betyder 143 % av basårets prisnivå. I c) går du baklänges.')


def C_FRAGA(g):
    # Delkortet c) visas efter b), så det får säga att köpkraften har minskat. Då vet eleven att svaret är positivt.
    t = g['spelDelar'][2]['t']
    assert t.count('Hur många procent har köpkraften förändrats?') == 1
    return t.replace('Hur många procent har köpkraften förändrats?', 'Med hur många procent har köpkraften minskat?')


def u_3_73(g):
    har(g, 'Mellan två år steg konsumentprisindex från 100 till 137')
    lika(24000 * Fr(119, 100), 28560)
    nara(119 / 137, 0.8686, 1e-4)
    a = [li('Löneindex 119 ger förändringsfaktorn 1,19', mt(r'24\,000\cdot1{,}19=28\,560'))]
    b = [li('Lönerna steg med 19 %, men priserna med 37 %',
            p('För att köpa lika mycket som förut skulle lönen ha behövt öka med 37 %.')),
         li('Jämför faktorerna', mt(r'\frac{1{,}19}{1{,}37}\approx0{,}87<1'),
            p('Lönen räcker till mindre än förut.'))]
    c = [li('Köpkraftens förändringsfaktor är löneindex delat med prisindex', mt(r'\frac{119}{137}\approx0{,}8686')),
         li('Det som saknas till 1 är minskningen', mt(r'1-0{,}8686=0{,}1314\approx13{,}1\ \%'),
            p('Svaret är inte 37 − 19 = 18. Det är en skillnad i procentenheter, inte en förändring av köpkraften.'))]
    return flerdel([('', a, '28 560 kr', 'Vilken förändringsfaktor motsvarar ett löneindex på 119?', ''),
                    ('', b, 'Köpkraften har minskat.', 'Vilket index har ökat mest, lönen eller priserna?', ''),
                    ('', c, 'Köpkraften har minskat med cirka 13,1 %.',
                     'Dela lönens förändringsfaktor med prisernas.', '', {'t': C_FRAGA(g)})],
                   ledtrad='Köpkraften jämförs genom att dela löneindex med prisindex. Skillnaden mellan indexen i '
                           'procentenheter är inte förändringen av köpkraften.')


# ================================================================== reallön och köpkraft (nivå 2–5)
def u_3_635(g):
    har(g, 'Diagrammet visar ett löneindex och konsumentprisindex (KPI) med basåret 2020.')
    return enkel([li('Läs av indexen för 2025', p('Löneindex 118 och KPI 123. Lönerna har ökat med 18 % och '
                                                    'priserna med 23 %.')),
                  li('Reallönen: dela lönens faktor med prisernas', mt(r'\frac{1{,}18}{1{,}23}\approx0{,}96<1'),
                     p('Priserna har stigit mer än lönerna. Lönen räcker till ungefär 4 % mindre än 2020.'))],
                 'Reallönen har minskat.', 'Vilket har ökat mest sedan 2020, lönerna eller priserna?')


def u_3_642(g):
    har(g, 'Saras lön ökade från 28 000 kr till 31 500 kr.')
    nara((31500 / 28000) / 1.10, 1.022727, 1e-6)
    return enkel([li('Lönens förändringsfaktor', mt(r'\frac{31\,500}{28\,000}=1{,}125')),
                  li('Reallönens förändringsfaktor: dela med prisernas faktor 1,10',
                     mt(r'\frac{1{,}125}{1{,}10}\approx1{,}0227')),
                  li('Det som ligger över 1 är ökningen', p('Faktorn 1,0227 betyder en ökning med cirka 2,3 %. '
                                                            'Det är inte 12,5 % − 10 % = 2,5 %.'))],
                 'Reallönen ökade med cirka 2,3 %.', 'Med hur många procent ökade lönen? Och priserna?')


def u_3_535(g):
    har(g, 'Konsumentprisindex (KPI) var 106,5 år 2020 och 125,6 år 2023.')
    r = (35500 / 32000) / (125.6 / 106.5)
    nara(r, 0.94067, 1e-5)
    return enkel([li('Lönens förändringsfaktor', mt(r'\frac{35\,500}{32\,000}\approx1{,}1094')),
                  li('Prisernas förändringsfaktor enligt KPI', mt(r'\frac{125{,}6}{106{,}5}\approx1{,}1793')),
                  li('Reallönens förändringsfaktor: dela lönens faktor med prisernas',
                     mt(r'\frac{1{,}1094}{1{,}1793}\approx0{,}941')),
                  li('Det som saknas till 1 är minskningen', mt(r'1-0{,}941=0{,}059\approx5{,}9\ \%'),
                     p('Lönen räcker till cirka 5,9 % mindre. Det är fel att subtrahera 10,9 % − 17,9 % = −7,0 %, '
                       'eftersom förändringsfaktorerna ska delas.'))],
                 r'Reallönen har förändrats med cirka \(-5{,}9\) %, alltså minskat med 5,9 %.')


def u_3_75(g):
    har(g, 'Ett kulturpris var 40 000 kr när ett prisindex var 120.')
    lika(40000 * Fr(330, 120), 110000)
    nara((110000 - 108000) / 110000, 0.0182, 1e-4)
    return enkel([li('Indexets förändringsfaktor', mt(r'\frac{330}{120}=2{,}75')),
                  li('Prissumman om den hade följt index', mt(r'40\,000\cdot2{,}75=110\,000')),
                  li('Jämför med den verkliga prissumman',
                     al(r'110\,000-108\,000=2\,000', r'\frac{2\,000}{110\,000}\approx0{,}018=1{,}8\ \%'))],
                 'Ja, ungefär. Prissumman är cirka 1,8 % lägre än om den hade följt index.')


def u_3_109(g):
    har(g, 'Två indextabeller använder olika basår.')
    nara(42000 / 1.26 / (165 / 132), 26666.67, 0.01)
    return enkel([li('Gå tillbaka från 2025 till 2010 med den andra tabellen',
                     p('År 2010 har index 100 och 2025 index 126.'),
                     mt(r'\frac{42\,000}{1{,}26}\approx33\,333')),
                  li('Gå från 2010 till 2000 med den första tabellen', mt(r'\frac{165}{132}=1{,}25'),
                     p('Lönen år 2000 gånger 1,25 ska bli lönen år 2010.')),
                  li('Dela med 1,25', mt(r'\frac{33\,333}{1{,}25}\approx26\,667'),
                     p('Räkna med hela kvoten 42 000/1,26 och avrunda först på slutet.'))], 'Cirka 26 667 kr')


def u_3_234(g):
    har(g, 'En vara kostar 240 kr ett år och har då index 120.')
    lika(120 * Fr(204, 240), 102)
    return enkel([li('Priset har ändrats med faktorn 204/240', mt(r'\frac{204}{240}=0{,}85')),
                  li('Indexet ändras med samma faktor', mt(r'120\cdot0{,}85=102'),
                     p('Basårets pris behövs inte. Priset sjönk med 15 %, och då sjunker indexet också med 15 %.'))],
                 'Index 102', 'Med vilken faktor har priset ändrats? Indexet ändras lika mycket.',
                 'Ett paket blöjor kostar 240 kr ett år, och ett prisindex för paketet är då 120. Ett senare år kostar '
                 'paketet 204 kr. Vilket index har paketet det året?')


def u_3_27(g):
    har(g, 'Vilka indextal behöver du känna till?')
    return enkel([li('Priset ändras lika mycket som indexet mellan 2008 och 2024',
                     mt(r'\text{pris 2024}=\text{pris 2008}\cdot\frac{\text{index 2024}}{\text{index 2008}}'),
                     p('Basårets index behövs inte, eftersom bara kvoten mellan de två åren används.'))],
                 'Indextalen för 2008 och 2024.')


# ================================================================== byta basår (nivå 3–4)
def u_3_230(g):
    har(g, 'I en indexserie har år A index 100 och år B index 115.')
    return enkel([li('Förhållandet mellan åren ändras inte när basåret byts',
                     p('Alla index delas med 115 och multipliceras med 100, så att 2022 får index 100.')),
                  li('Nytt index för 2015', mt(r'\frac{100}{115}\cdot100\approx87{,}0'))], 'Index cirka 87',
                 'Vilket år har det högsta priset? Ska 2015 få ett index över eller under 100?',
                 'Ett index för bensinpriset har basåret 2015, med index 100. År 2022 var indexet 115. Man byter basår '
                 'till 2022, som då får index 100. Vilket index får år 2015?', rättSvar=10000 / 115)


def u_3_640(g):
    har(g, 'Ett index har basåret 2020 (index 100). År 2024 är indexet 125.')
    return enkel([li('Dela alla index med 125 och multiplicera med 100', p('Då får 2024 index 100.')),
                  li('Nytt index för 2020', mt(r'\frac{100}{125}\cdot100=80'),
                     p('Kontroll: 80 · 1,25 = 100, så förhållandet mellan åren är detsamma som förut.'))], 'Index 80',
                 'Priserna 2020 var lägre än 2024. Ska 2020 få ett index över eller under 100?',
                 'Ett index för hyror har basåret 2020, med index 100. År 2024 är indexet 125. Man vill i stället ha 2024 '
                 'som basår, med index 100. Vilket index får år 2020 med det nya basåret?')


def u_3_545(g):
    har(g, 'Statistikmyndigheten byter basår till 2020')
    return enkel([li('Förhållandet mellan priserna 2024 och 2020 ska vara kvar', mt(r'\frac{140}{112}=1{,}25')),
                  li('Med 2020 som 100 blir indexet för 2024', mt(r'1{,}25\cdot100=125')),
                  li('Vanligt fel: att flytta alla index lika många enheter',
                     p('Indexet 2020 sjunker 12 enheter, från 112 till 100. Att dra 12 från 140 ger 128, vilket är fel. '
                       'Indexen ska delas med 1,12, inte minskas med 12.'))], 'Index 125')


# ================================================================== begrepp och diagram (nivå 1)
def u_3_468(g):
    har(g, 'Vad betyder det att ett prisindex är 100 ett visst år?')
    return enkel([li('Basåret är jämförelseåret',
                     p('Priserna andra år anges i procent av priserna det året. Index 110 ett annat år betyder '
                       'till exempel att priserna är 10 % högre än basåret.'))],
                 'Året är basår, som andra år jämförs med.',
                 'Vad skulle index 110 ett annat år betyda jämfört med det året?')


def u_3_469(g):
    har(g, 'KPI steg från 300 till 330. Vad betyder det?')
    return enkel([li('KPI mäter hur priserna i genomsnitt förändras', p('KPI står för konsumentprisindex.')),
                  li('Ökningen i procent av startvärdet 300', mt(r'\frac{330-300}{300}=\frac{30}{300}=0{,}10=10\ \%'),
                     p('Ökningen är inte 30 %. 300 är inte basårets index 100.'))],
                 'Priserna har i genomsnitt ökat med 10 %.', 'Jämför ökningen med 300, inte med 100.')


def u_3_470(g):
    har(g, 'Ett index för bostadspriser är 250 år 2024 med basåret 2000.')
    return enkel([li('Index 250 betyder 250 % av bostadspriserna år 2000',
                     mt(r'\frac{250}{100}=2{,}5'),
                     p('Priserna är 2,5 gånger så höga. Det är en ökning med 150 %, inte 250 %.'))],
                 'Bostadspriserna är 2,5 gånger så höga som år 2000.', 'Hur många gånger större än 100 är 250?')


def u_3_639(g):
    har(g, 'Diagrammet visar ett prisindex för el.')
    return enkel([li('Högst index betyder högst pris', p('Indexen är 100 (2021), 162 (2022), 138 (2023) och 121 '
                                                         '(2024). År 2022 har högst index.'))], 'År 2022',
                 'Vilket år har det högsta indexet?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
