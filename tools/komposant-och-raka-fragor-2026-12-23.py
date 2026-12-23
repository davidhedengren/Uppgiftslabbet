# Omgång 80: krafter, hastigheter och fält delas i komposanter (komponenter är delar i en krets).
# "Hur förhåller sig X till Y?" blir en rak fråga.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

# Kommentaren inleddes med Ja eller Nej, trots att KG redan visar om valet var rätt. I 3.461 stod det emot alternativets text.
JANEJ = {'ma1': ['3.27', '3.72', '3.408', '3.461', '5.50']}
FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'}
KOMPOSANT = {
    'fy1': ['3.131', '3.203', '4.38', '4.47', '4.52', '4.77', '4.119', '4.135', '4.168', '4.176', '4.226', '4.230', '4.260', '4.299',
            '4.303', '4.314', '4.398', '4.803', '4.845', '4.848', '4.911', '5.209', '5.226', '5.621'],
    'fy2': ['1.73', '1.77', '3.418', '3.440', '3.501', '3.508', '3.509', '3.510', '3.511', '3.513', '3.572', '3.581', '3.582'],
}
KOLON = {'fy1': ['3.13', '8.183', '3.851'], 'fy2': ['3.571', '3.572', '3.573', '3.575', '3.576', '3.577', '3.578', '3.579', '3.580', '3.581', '3.584'],
         'ma1': ['1.1857'], 'mato2': ['1.31', '1.554']}
HISS = ('Hur förhåller sig normalkraften på personen till tyngdkraften?', 'Hur stor är normalkraften på personen jämfört med tyngdkraften?')
BYT = {
    'fy1': {
        '3.164': [('Hur förhåller sig kvoten till kvoten mellan retardationerna?', 'Jämför med kvoten mellan retardationerna.')],
        '4.259': [('Hur förhåller sig de två spännkrafterna till varandra? Motivera.', 'Är de två spännkrafterna lika stora? Motivera.')],
        '4.757': [('ger 8 N på vardera vagnen åt motsatta håll', 'trycker på varje vagn med 8 N, åt motsatta håll')],
        '4.805': [HISS], '4.806': [HISS],
        '4.818': [('Hur förhåller sig normalkraften på en person i hissen till tyngdkraften?', 'Hur stor är normalkraften på en person i hissen jämfört med tyngdkraften?')],
        '4.1087': [('Hur förhåller sig accelerationerna till varandra?', 'Hur stor är A:s acceleration jämfört med B:s?')],
        '5.174': [('Kvoten är alltid 2, så sträckorna förhåller sig som 4.', r'Fartkvoten är alltid 2. Bromssträckan beror på farten i kvadrat, så kvoten mellan sträckorna är alltid \(2^2=4\).')],
        '5.707': [('Hur förhåller sig deras rörelseenergier?', 'Hur stor är bil A:s rörelseenergi jämfört med bil B:s?'),
                  ('Vilken av bilarna har störst rörelseenergi, och hur mycket större är den?', 'Hur stor är bil A:s rörelseenergi jämfört med bil B:s?')],
        '6.135': [('och hur förhåller sig deras storlekar?', 'och hur stora är de jämfört med varandra?')],
        '7.93': [('Vattnet värms, men isprovet genomgår en delvis fasövergång vid 0 °C.', 'Vattnet värms. I det andra provet går energin åt till att smälta lite av isen, och då är temperaturen 0 °C.')],
        '8.211': [('Hur förhåller sig polspänningen till batteriets ems?', 'Hur stor är polspänningen jämfört med batteriets ems?')],
    },
    'fy2': {
        '1.20': [('Hur förhåller sig tiden upp till tiden ned?', 'Tar det lika lång tid upp som ned?')],
        '1.59': [('Hur förhåller sig tiden upp till tiden ned?', 'Tar det lika lång tid upp som ned?')],
        '3.572': [('Fältkomponenten vinkelrät mot ledaren, B⊥ = B sin 71°', r'Fältets lodräta komposant: \(B_\perp=B\sin\alpha\)'),
                  (r'<p>\(52\cdot10^{-6}\cdot\sin71^\circ\cdot12\cdot100\approx0{,}059\) N. Ström', r'<div class="facit-matte">\[F=52\cdot10^{-6}\cdot\sin71^\circ\cdot12\cdot100\approx0{,}059\ \mathrm N\]</div><p>Ström')],
        '3.582': [('I A ger vardera magneten ett fält på 10 mT i P. I B och C ger vardera ledaren 10 µT i P.', 'I A ger varje magnet ett fält på 10 mT i P. I B och C ger varje ledare 10 µT i P.')],
        '4.520': [('Hur förhåller sig de Broglie-våglängderna?', 'Hur lång är den tyngre partikelns de Broglie-våglängd jämfört med den lättares?')],
        '5.54': [('En dubbelstjärna består av en het vit och en sval röd komponent.', 'En dubbelstjärna består av en het vit och en sval röd stjärna.'),
                 ('Beräkna varje komponents luminositet', 'Beräkna varje stjärnas luminositet'),
                 ('Bestäm var vardera komponenten har sitt strålningsmaximum.', 'Vid vilken våglängd strålar varje stjärna mest?'),
                 ('vilken komponent syns tydligast', 'vilken stjärna syns tydligast'), ('Den vita, heta komponenten', 'Den vita, heta stjärnan'),
                 ('den röda komponentens', 'den röda stjärnans'), ('en vita komponenten', 'en vita stjärnan'), ('en röda komponenten', 'en röda stjärnan'),
                 ('Komponenterna har', 'Stjärnorna har'), ('varje komponent', 'varje stjärna')],
    },
    'ma1': {
        '4.110': [(r'Hur förhåller sig längden till längden av \(\vec u\)?', r'Hur många gånger så lång som \(\vec u\) är den?')],
        '5.50': [('Kortens fysiska exemplar, inte de olika siffervärdena, är de lika sannolika utfallen.', 'Varje kort har lika stor chans att dras, även om två av korten har samma tal.'),
                 ('eftersom två av de fyra skrivna talen är olika från 1', 'eftersom två av de fyra korten har ett annat tal än 1'),
                 ('eftersom de möjliga siffervärdena är 1, 2 och 3', 'eftersom de möjliga talen är 1, 2 och 3'), ('De tre siffervärdena är', 'De tre talen är'),
                 ('Fråga dig vad som faktiskt väljs slumpmässigt: ett siffervärde eller ett av de fyra fysiska korten?', 'Vad är det Amir drar: ett av tre tal eller ett av fyra kort?')],
        '0.96': [('Hur förhåller sig hans resultat till de två bråken?', 'Var ligger hans resultat jämfört med de två bråken?')],
        '0.205': [('Hur förhåller sig överslaget till den exakta differensen?', 'Är överslaget större eller mindre än den exakta differensen, och med hur mycket?')],
        '0.544': [('Hur förhåller sig deras svar till varandra för alla positiva areor?', 'Hur många gånger större är Hugos svar än Elsas för alla positiva areor?')],
        '0.568': [('Hur förhåller sig Emils svar till det rätta?', 'Hur många gånger så stort som det rätta svaret är Emils?')],
        '3.187': [('Hur förhåller sig deras löner till varandra före höjningen, och vem hade högst lön?', 'Vem hade högst lön före höjningen, och vad var förhållandet mellan lönerna?')],
        '3.650': [('Hur förhåller sig reapriset till priset före höjningen?', 'Är reapriset högre eller lägre än priset före höjningen, eller är det samma?')],
    },
    'mato1': {
        '4.802': [('Sätt in, \\(', 'Sätt in \\('), ('Sätt in: \\(', 'Sätt in \\(')],
        '3.233': [('förklara hur de förhåller sig till varandra', 'förklara vad som skiljer dem åt')],
        '3.421': [(r'Förklara geometriskt hur graferna till \(F_1\) och \(F_2\) förhåller sig till varandra.', r'Hur kan grafen till \(F_1\) flyttas så att den blir grafen till \(F_2\)?')],
        '2.1249': [('Hur förhåller sig den uppskattade tidpunkten till den som den blå kurvan visar?', 'Är den uppskattade tidpunkten för tidig, för sen eller rätt jämfört med den blå kurvan?')],
    },
    'mato2': {
        '1.561': [('Hur förhåller sig sinus och cosinus för', 'Vad vet du om sinus och cosinus för')],
        '2.465': [('Visa tydligt hur grafen förhåller sig till sina asymptoter.', 'Rita också asymptoterna och visa på vilken sida om dem grafen ligger.')],
        '1.634': [(r'Hur förhåller sig grafen till \(y=\sin(x-40^\circ)\) till grafen till \(y=\sin x\)?', r'Hur är grafen till \(y=\sin(x-40^\circ)\) förskjuten jämfört med grafen till \(y=\sin x\)?')],
        '1.653': [(r'Hur förhåller sig grafen till \(y=\sin\left(x-\dfrac\pi3\right)\) till grafen till \(y=\sin x\)?', r'Hur är grafen till \(y=\sin\left(x-\dfrac\pi3\right)\) förskjuten jämfört med grafen till \(y=\sin x\)?')],
        '1.657': [(r'Hur förhåller sig grafen till \(y=\sin(x+20^\circ)\) till grafen till \(y=\sin x\)?', r'Hur är grafen till \(y=\sin(x+20^\circ)\) förskjuten jämfört med grafen till \(y=\sin x\)?')],
    },
}


def rek(o, f):
    if isinstance(o, list):
        return [rek(x, f) for x in o]
    if isinstance(o, dict):
        ny = {k: f(v) if k in FALT and isinstance(v, str) else rek(v, f) if isinstance(v, (list, dict)) else v for k, v in o.items()}
        ratt = [(a.get('txt'), b.get('txt')) for a, b in zip(o.get('alternativ') or [], ny.get('alternativ') or []) if a.get('ratt')]
        if len(ratt) == 1 and o.get('rättSvar') == ratt[0][0]:
            ny['rättSvar'] = ratt[0][1]
        return ny
    return o


for kurs, byten in BYT.items():
    k = Kortbyte(kurs)
    for i in list(dict.fromkeys(KOMPOSANT.get(kurs, []) + KOLON.get(kurs, []) + JANEJ.get(kurs, []) + list(byten))):
        q = k.kopia(i)

        def f(s):
            for a, b in byten.get(i, []):
                s = s.replace(a, b)
            if i in KOMPOSANT.get(kurs, []):
                s = re.sub(r'omponent(?=er|en|\b)', 'omposant', s)
            if i in KOLON.get(kurs, []):
                s = re.sub(r'(<p class="facit-rubrik">[^<:\\]*), (?=\\\()', r'\1: ', s)
            return s
        ny = rek(q, f)
        # Kortets eget svar är en lista när kortet har delar. Texten i listan ska vara samma som alternativets.
        if isinstance(ny.get('rättSvar'), list):
            ny['rättSvar'] = [f(v) if isinstance(v, str) else v for v in ny['rättSvar']]
        if i in JANEJ.get(kurs, []):
            for a in [*(ny.get('alternativ') or []), *(a for d in ny.get('spelDelar') or [] for a in d.get('alternativ') or [])]:
                a['kommentar'] = re.sub(r'^(<p>)?(Ja|Nej)\. ', lambda m: m[1] or '', a['kommentar'])
        if ny != q:
            k.byt(ny)
        elif '--skriv' not in sys.argv and '--tyst' not in sys.argv:
            print('  orörd:', kurs, i)
    print(kurs, end=' ')
    k.spara('--skriv' in sys.argv)
