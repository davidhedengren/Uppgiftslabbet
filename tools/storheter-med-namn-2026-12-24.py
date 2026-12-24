# -*- coding: utf-8 -*-
r"""Omgång 200: "en storhet beskrivs av" får ett namn och en enhet

Potensfunktionerna i Ma1 handlar nu om verkliga samband: bromssträcka och fart, vindkraft och vindhastighet, pendel och
längd, horisont och höjd. På nivå 1 frågar korten direkt om funktionen eller talet. "Tidsenheter", "enheter" och
"kostnadsenheter" är timmar, liter och kronor.

Kör:  python -X utf8 tools/storheter-med-namn-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

BYT = {
    'ma1': {
        '2.09': [(r'En storhet beskrivs av \(y=500\cdot1{,}08^x\). Hur många procent ökar storheten när \(x\) ökar med 1?', r'I funktionen \(y=500\cdot1{,}08^x\) ökar \(x\) med 1. Hur många procent ökar \(y\)?')],
        '2.196': [(r'En storhet beskrivs av potensfunktionen \(y=4x^2\).</p><p>Hur många gånger större blir \(y\) om \(x\) tredubblas?', r'I potensfunktionen \(y=4x^2\) tredubblas \(x\).</p><p>Hur många gånger större blir \(y\)?')],
        '2.198': [(r'En storhet beskrivs av \(y=5x^{1{,}5}\). Hur många gånger större blir \(y\) om \(x\) fördubblas?', r'I potensfunktionen \(y=5x^{1{,}5}\) fördubblas \(x\). Hur många gånger större blir \(y\)?')],
        '2.362': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{2}\). \(x\)-värdet multipliceras med 2. Med vilken faktor multipliceras \(y\)-värdet?',
                   r'En bils bromssträcka \(y\) beror på farten \(x\) enligt \(y=Cx^{2}\). Hur många gånger längre blir bromssträckan om farten fördubblas?'),
                  (r'\(y\)-värdet multipliceras med 4.', 'Bromssträckan blir 4 gånger så lång.')],
        '2.363': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{3}\). \(x\)-värdet multipliceras med 2. Med vilken faktor multipliceras \(y\)-värdet?',
                   r'Effekten \(y\) från ett vindkraftverk beror på vindhastigheten \(x\) enligt \(y=Cx^{3}\). Hur många gånger större blir effekten om vindhastigheten fördubblas?'),
                  (r'\(y\)-värdet multipliceras med 8.', 'Effekten blir 8 gånger så stor.')],
        '2.364': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{0{,}5}\). \(x\)-värdet multipliceras med 4. Med vilken faktor multipliceras \(y\)-värdet?',
                   r'Tiden \(y\) för en pendel att svänga fram och tillbaka beror på pendelns längd \(x\) enligt \(y=Cx^{0{,}5}\). Hur många gånger längre blir tiden om pendeln görs 4 gånger så lång?'),
                  (r'\(y\)-värdet multipliceras med 2.', 'Tiden blir 2 gånger så lång.')],
        '2.365': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{2}\). \(x\)-värdet multipliceras med 1,5. Med vilken faktor multipliceras \(y\)-värdet?',
                   r'Mängden deg \(y\) till en pizza beror på diametern \(x\) enligt \(y=Cx^{2}\). Hur många gånger mer deg behövs det om diametern blir 1,5 gånger så stor?'),
                  (r'\(y\)-värdet multipliceras med 2,25.', 'Det behövs 2,25 gånger så mycket deg.')],
        '2.366': [(r'En storhet beskrivs av \(f(x)=850\cdot1{,}04^x\). Hur stor är den procentuella ökningen per steg?', r'För funktionen \(f\) gäller att \(f(x)=850\cdot1{,}04^x\). Med hur många procent ökar \(f(x)\) när \(x\) ökar ett steg?')],
        '2.413': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{2}\). För ett visst \(x\)-värde är \(y=20\). Sedan multipliceras \(x\) med 1,5.</p><p>Bestäm det nya värdet på \(y\).',
                   r'Luftmotståndet på en cyklist är \(y=Cx^{2}\) newton, där \(x\) är farten. Vid en viss fart är luftmotståndet 20 N.</p><p>Hur stort blir det om farten blir 1,5 gånger så hög?'),
                  (r'Multiplicera det gamla \(y\)-värdet', 'Multiplicera det gamla luftmotståndet'), (r'</strong> \(y=45\)', '</strong> Luftmotståndet blir 45 N.')],
        '2.415': [(r'En storhet beskrivs av potensfunktionen \(y=Cx^{0{,}5}\). För ett visst \(x\)-värde är \(y=9\). Vad blir \(y\) om \(x\)-värdet multipliceras med 4?',
                   r'Från höjden \(x\) över havet är det \(y=Cx^{0{,}5}\) km till horisonten. Från ett utkikstorn ser Nour 9 km bort. Hur långt ser man från en plats som ligger 4 gånger så högt?'),
                  (r'Multiplicera sedan det ursprungliga \(y\)-värdet med den faktorn.', 'Vad ska avståndet 9 km multipliceras med?'),
                  (r'Det nya \(y\)-värdet är dubbelt så stort', 'Det nya avståndet är dubbelt så långt'), (r'</strong> \(y=18\)', '</strong> Man ser 18 km bort.')],
        '2.416': [(r'En storhet beskrivs av en potensfunktion \(y=Cx^{-1}\). För ett visst \(x\)-värde är \(y=30\). Sedan multipliceras \(x\) med 3. Bestäm det nya värdet på \(y\).',
                   r'Det tar \(y=Cx^{-1}\) minuter att fylla en badtunna, där \(x\) är vattenflödet. Med ett visst flöde tar det 30 minuter. Hur lång tid tar det om flödet blir 3 gånger så stort?'),
                  (r'Det nya \(y\)-värdet är en tredjedel så stort', 'Den nya tiden är en tredjedel så lång'), (r'</strong> \(y=10\)', '</strong> Det tar 10 minuter.')],
        '1.257': [(r'En mängd minskas först med 12 och därefter multipliceras resultatet med 5.', r'Ett tal minskas först med 12, och sedan multipliceras resultatet med 5.'), (r'Ursprungsvärdet är \(x\).', r'Talet är \(x\) från början.'),
                  ('Först minskas mängden med 12', 'Först minskas talet med 12')],
        '2.371': [('En mängd är 300 från början och ökar med 5 % per år. Vilken funktion beskriver mängden efter', 'Ett sparat belopp är 300 kr från början och ökar med 5 % per år. Vilken funktion beskriver beloppet i kronor efter'),
                  ('Varje år multipliceras mängden med 1,05.', 'Varje år multipliceras beloppet med 1,05.')],
        '2.412': [(r'En mängd beskrivs av \(g(x)=1\,200\cdot0{,}92^x\). Hur stor andel av startvärdet, i procent, återstår efter två steg?',
                   r'När ljus passerar \(x\) likadana glasskivor är ljusstyrkan \(g(x)=1\,200\cdot0{,}92^x\) lux. Hur många procent av ljuset är kvar efter två skivor?'),
                  ('Hur mycket är kvar av 100 efter ett steg? Hur mycket är kvar efter två?', 'Hur mycket är kvar av 100 lux efter en skiva? Hur mycket är kvar efter två?'),
                  ('Två steg betyder att', 'Två skivor betyder att')],
        '6.64': [(r'Mängden av ett ämne är \(M(t)=300\cdot0{,}90^t\) efter \(t\) tidsenheter.', r'Mängden av ett läkemedel i kroppen är \(M(t)=300\cdot0{,}90^t\) mg efter \(t\) timmar.'),
                 ('Efter hur många hela tidsenheter är mängden för första gången mindre än 100?', 'Efter hur många hela timmar är mängden för första gången mindre än 100 mg?'), ('</strong> 11 tidsenheter.', '</strong> Efter 11 timmar.')],
        '1.50': [(r'Trycket \(p\) i en modell ska vara minst 12 bar', r'Trycket \(p\) bar i en tank ska vara minst 12 bar')],
        '2.450': [(r'En modell ges av \(M(t)=1200\cdot0{,}88^t\).</p><p>Beskriv vad basen 0,88 betyder, och ange med hur många procent värdet minskar per tidsenhet.',
                   r'Antalet grodor i en damm efter \(t\) år är \(M(t)=1200\cdot0{,}88^t\).</p><p>Beskriv vad basen 0,88 betyder, och ange med hur många procent antalet minskar per år.'),
                  ('Hur stor del av värdet är kvar efter en tidsenhet?', 'Hur stor del av grodorna är kvar efter ett år?'), ('0,88 är andelen som finns kvar efter varje tidsenhet', '0,88 är andelen som finns kvar efter varje år'),
                  ('så värdet minskar. Efter varje tidsenhet finns 88 % av det förra värdet kvar.', 'så antalet minskar. Efter varje år finns 88 % av grodorna kvar.'), ('En minskning med 12 % per tidsenhet.', 'Antalet minskar med 12 % per år.')],
        '2.367': [(r'En storhet beskrivs av \(g(t)=1200\cdot0{,}92^t\). Hur stor är den procentuella minskningen per tidsenhet?', r'I funktionen \(g(t)=1200\cdot0{,}92^t\) ökar \(t\) med 1. Hur många procent minskar \(g(t)\)?'),
                  ('Hur många procent återstår efter en tidsenhet?', 'Hur många procent återstår efter ett steg?'), ('Minskningen är 0,08 = 8 % per tidsenhet.', 'Minskningen är 0,08 = 8 % per steg.')],
        '2.368': [('Värdet efter 35 tidsenheter', r'Värdet när \(t=35\)'), (r'35 är värdet när \(t=0\), inte efter 35 tidsenheter.', r'35 är värdet när \(t=0\), inte när \(t=35\).')],
        '2.374': [(r'En mängd är 200 vid \(t=0\) och 288 vid \(t=2\). Utvecklingen är exponentiell.', r'En webbutik fick 200 beställningar i januari och 288 i mars. Utvecklingen är exponentiell.'),
                  ('”Mängden har ökat 44 % på två steg, alltså är ökningen 22 % per steg.” Förklara varför Nils har fel och bestäm den rätta procentuella ökningen per steg.',
                   '”Antalet har ökat 44 % på två månader, alltså är ökningen 22 % per månad.” Förklara varför Nils har fel och bestäm den rätta procentuella ökningen per månad.'),
                  ('Procent över flera steg kan inte delas med antalet steg', 'Procent över flera månader kan inte delas med antalet månader'), ('med samma faktor varje steg.', 'med samma faktor varje månad.'),
                  (r'Två steg med faktorn \(a\)', r'Två månader med faktorn \(a\)'), ('Kontroll steg för steg', 'Kontroll månad för månad'), ('Ökningen är 20 % per steg.', 'Ökningen är 20 % per månad.')],
        '2.401': [(r'En mängd beskrivs av \(f(t)=120\cdot1{,}08^t\). Hur mycket ökar mängden från \(t=0\) till \(t=1\)?', r'En buske är \(f(t)=120\cdot1{,}08^t\) cm hög efter \(t\) år. Hur mycket växer den under det första året?'),
                  ('Mängden från början är startvärdet', 'Höjden från början är startvärdet'), ('Efter ett steg multipliceras mängden med 1,08', 'Efter ett år har höjden multiplicerats med 1,08'), ('</strong> 9,6', '</strong> Busken växer 9,6 cm.')],
        '2.402': [('en ökning med 8 % per tidsenhet?', 'en ökning med 8 % per år?')],
        '2.403': [('en minskning med 8 % per tidsenhet?', 'en minskning med 8 % per år?')],
    },
    'mato1': {
        '2.164': [(r'En mängd beskrivs av \(M(t)=1200\cdot3^t\). När ökar mängden med 5000 enheter per tidsenhet?', r'Ett videoklipp har \(M(t)=1200\cdot3^t\) visningar \(t\) timmar efter att det lades ut. När ökar antalet med 5000 visningar per timme?'),
                  ('Hur snabbt mängden ökar är derivatan.', 'Hur snabbt antalet ökar är derivatan.'), ('Efter cirka 1,21 tidsenheter.', 'Efter cirka 1,21 timmar.')],
        '2.511': [(r'En storhet ökar med 3 % per tidsenhet och kan skrivas \(A(t)=A_0e^{kt}\).', r'Antalet invånare i en stad ökar med 3 % per år. Efter \(t\) år kan antalet skrivas \(A(t)=A_0e^{kt}\).'), ('motsvarar en tidsenhet?', 'motsvarar ett år?')],
        '2.512': [(r'En storhet minskar med 4 % per tidsenhet och kan skrivas \(A(t)=A_0e^{kt}\).', r'En glaciärs area minskar med 4 % per år. Efter \(t\) år kan arean skrivas \(A(t)=A_0e^{kt}\).'), ('motsvarar en tidsenhet?', 'motsvarar ett år?')],
        '2.1407': [('En mängd växer exponentiellt och fördubblas på 6 timmar.</p><p>Hur lång tid tar det för mängden att tredubblas?', 'Algerna i ett akvarium täcker en yta som växer exponentiellt och fördubblas på 6 timmar.</p><p>Hur lång tid tar det för ytan att tredubblas?'),
                   ('när mängden fördubblas på 6 timmar?', 'när ytan fördubblas på 6 timmar?'), ('Mängden tredubblas på', 'Ytan tredubblas på')],
        '2.1379': [('Fyra modeller beskriver hur en mängd förändras med tiden. Vilken mängd ökar med flest procent per tidsenhet?', r'Fyra modeller beskriver antalet djur av olika arter efter \(t\) år. I vilken modell ökar antalet med flest procent per år?'),
                   ('hur snabbt mängden ändras i procent', 'hur snabbt antalet ändras i procent'), (r'betyder att mängden minskar.', r'betyder att antalet minskar.')],
        '2.1676': [(r'En storhet växer enligt \(N(t)=800e^{0{,}2t}\). Med hur många procent ökar \(N\) per tidsenhet?', r'Ett konto har \(N(t)=800e^{0{,}2t}\) följare efter \(t\) månader. Med hur många procent ökar antalet följare per månad?'),
                   (r'\(N\) ökar med cirka \(22{,}1\) % per tidsenhet.', r'Antalet följare ökar med cirka \(22{,}1\) % per månad.')],
        '3.414': [(r'Kostnaden per dag för att köra en maskin med hastigheten \(x\) enheter per timme modelleras av \(K(x)=0{,}04x^3-2{,}4x^2+60x+500\) för \(10\le x\le40\). Bestäm minsta kostnad i intervallet.',
                   r'En maskin fyller \(x\) burkar per minut, där \(10\le x\le40\). Det kostar \(K(x)=0{,}04x^3-2{,}4x^2+60x+500\) kr per dag att köra den. Vilken är den lägsta möjliga kostnaden per dag?'),
                  ('</strong> 900 kostnadsenheter', '</strong> Den lägsta kostnaden är 900 kr per dag.')],
        '3.785': [(r'Figuren visar en förändringshastighet \(r(t)\) i enheter per minut.', r'En maskin gör mjukglass. Figuren visar hur snabbt, \(r(t)\) liter per minut efter \(t\) minuter.'), ('Bestäm den totala förändringen under de första 5 minuterna.', 'Hur mycket glass gör maskinen under de första 5 minuterna?'),
                  ('Arean under grafen ger den totala förändringen', 'Arean under grafen är antalet liter glass'), ('</strong> 12 enheter', '</strong> Maskinen gör 12 liter glass.')],
    },
    'mato2': {
        '1.174': [(r'En periodisk storhet beskrivs av \(f(t)=', r'För funktionen \(f\) gäller att \(f(t)=')],
        '1.491': [(r'En periodisk signal har största värdet 90, minsta värdet 10 och perioden 12 tidsenheter. Vid \(t=0\) är signalen i sitt minimum.',
                   r'En gondol i ett pariserhjul är som högst 90 m och som lägst 10 m över marken. Ett varv tar 12 minuter. Efter \(t\) minuter är höjden \(f(t)\) meter, och när \(t=0\) är gondolen längst ner.')],
        '1.175': [('En sinusformad modell har största värdet 18 och minsta värdet 6. Perioden är 10 tidsenheter.', 'En sinusformad funktion har största värdet 18 och minsta värdet 6. Perioden är 10.'), ('Bestäm en möjlig modell på formen', 'Bestäm en möjlig funktion på formen')],
        '3.136': [(r'En mängds förändringshastighet ges av \(r(t)=t^2-4t+3\) enheter per timme under \(0\le t\le5\).', r'Vatten rinner både in i och ut ur en behållare. Mängden vatten ändras med hastigheten \(r(t)=t^2-4t+3\) liter per timme för \(0\le t\le5\).'),
                  ('Om mängden från början är 20 enheter, bestäm mängden efter 5 timmar.', 'Från början innehåller behållaren 20 liter. Hur mycket innehåller den efter 5 timmar?'),
                  (r'Mängden ökar med \(\frac{20}{3}\) enheter.', r'Mängden ökar med \(\frac{20}{3}\) liter.'), (r'</strong> \(\frac{80}{3}\) enheter.', r'</strong> Behållaren innehåller \(\frac{80}{3}\) liter.'),
                  (r'är \(\dfrac{20}{3}\) enheter.', r'är \(\dfrac{20}{3}\) liter.')],
        '2.484': [(r'Den klockformade funktionen \(f(x)=e^{-x^2}\) används i en modell. Bestäm förändringshastigheten vid \(x=1\) exakt.', r'Grafen till \(f(x)=e^{-x^2}\) är klockformad. Bestäm exakt lutningen i punkten där \(x=1\).'),
                  (r"</strong> \(f'(1)=-\frac2e\).", r"</strong> Lutningen är \(f'(1)=-\frac2e\).")],
    },
    'matf1': {
        '2.201': [(r'En mängd beskrivs av \(a_0=100\)', r'En talföljd ges av \(a_0=100\)')],
    },
}
FALT = {
    'ma1': {'2.401': {'svarEnhet': 'cm'}, '2.413': {'svarEnhet': 'N'}, '2.415': {'svarEnhet': 'km'}, '2.416': {'svarEnhet': 'min'}, '2.412': {'svarEnhet': '%'}, '6.64': {'svarEnhet': [None, 'h']}},
    'mato1': {'3.414': {'svarEnhet': 'kr'}, '3.785': {'svarEnhet': 'liter'}},
    'mato2': {'3.136': {'svarEnhet': ['liter', None, 'liter']}},
}

for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    for uid, par in kort.items():
        q = k.kopia(uid)
        andrad = ersatt(q, par)
        for f, v in FALT.get(kurs, {}).get(uid, {}).items():
            if q.get(f) != v:
                q[f] = v
                andrad = True
        if andrad:
            k.byt(q)
    k.spara('--skriv' in sys.argv)
