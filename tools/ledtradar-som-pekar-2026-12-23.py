"""Omgång 82: ledtrådar som frågar efter sambandet i stället för att ställa upp uträkningen.

- LED: ledtrådar i Fysik 1 som sade precis vilka tal som skulle multipliceras eller divideras.
- FORE: förutsättningar som stod efter frågan i kort med en enda fråga.
- VISA: det visade värdet slutade på 5 och såg ut att vara felavrundat i svaret.
- BYT: enstaka fel från stickproven. VARME: Q blir E, som i resten av värmekapitlet.
"""
import copy, re, sys
sys.path.insert(0, __file__.rsplit('tools', 1)[0] + 'tools/sprak')
from strangbyte import Strangbyte

LED = {
    '2.17a': 'Hur får man ett rätblocks volym av de tre måtten?',
    '2.54b': 'Hur stor volym har kuben? Vad väger en kubikcentimeter koppar?',
    '2.82a': 'Hur många kubikmeter luft rymmer klassrummet? Vad väger en kubikmeter luft?',
    '2.119': 'Hur stor volym har blocket? Vad väger 1 cm³ aluminium?',
    '2.133': 'Hur stor volym har kuben? Hur många gram går det på varje kubikcentimeter?',
    '2.143a': 'Hur stor volym har hela kuben? Hur mycket av den är aluminium?',
    '2.167a': 'Hur många kubikmeter vatten finns i bassängen? Vad väger en kubikmeter vatten?',
    '2.286': 'Hur stor volym har klossen? Hur många gram går det på varje kubikcentimeter?',
    '3.101a': 'Banans radie räknas från jordens mitt. Hur lång är den?',
    '3.202a': 'Hur mycket ändras farten under starten? Hur mycket blir det på varje sekund?',
    '4.333': 'Hur många meter är 6,0 cm? Hur beror energin på hoptryckningen?',
    '4.837': 'Vilka mätvärden behövs i gravitationslagen? Vilket av dem ska kvadreras?',
    '4.1050': 'Hur hör tyngdkraften ihop med massan?',
    '4.1220': 'Hur beror gravitationskraften på de två massorna? Hur beror den på avståndet?',
    '4.1222': 'Vilken lag gäller mellan två massor? Vad händer med tiopotenserna när massorna multipliceras?',
    '4.1229': 'Hur långt är det från jordens mitt till satelliten?',
    '5.52a': 'Hur beror rörelseenergin på massan och på farten? Vilken av dem ska kvadreras?',
    '5.55b': 'Hur många kilogram är 25 g? Ska massan eller farten kvadreras?',
    '5.81a': 'Vilka två egenskaper hos bollen bestämmer rörelsemängden?',
    '5.125a': 'Hur stor rörelsemängd har kanoten före paddeltaget? Hur mycket ändrar impulsen den?',
    '5.158a': 'Hur hör rörelsemängden ihop med massan och farten?',
    '5.338': 'Vad behöver du veta om bollen för att få rörelseenergin? Vilket värde ska kvadreras?',
    '5.339': 'Rörelseenergin beror på två storheter. Vilken av dem ska kvadreras?',
    '5.340': 'Hur hör energin ihop med fjäderkonstanten och hoptryckningen?',
    '5.352': 'Vilken storhet är okänd i formeln för rörelseenergi? Hur löser du ut den?',
    '5.367': 'Vad är rörelsemängd? Vilka två värden i texten behöver du?',
    '5.703': 'Vilket samband finns mellan rörelseenergi, massa och fart? Vilken av dem söker du?',
    '5.705': 'Vad händer med farten i formeln för rörelseenergi? Hur stor del av massan ska vara med?',
    '5.740': 'Rörelsemängden beror på massan och på en storhet till. Vilken?',
    '5.800': 'Vilken formel gäller för rörelsemängd? Är värdena redan i kilogram och meter per sekund?',
    '5.805': 'Vad är impuls? Vilka två storheter bestämmer den?',
    '6.53a': 'Hur lång är kuben i var och en av de tre riktningarna?',
    '6.122a': 'Vad är konstant när temperaturen inte ändras? Vad händer med volymen när trycket sjunker?',
    '6.224': 'Hur hör trycket ihop med kraften och arean? Hur många pascal är en kilopascal?',
    '6.233': 'Hur mycket kraft går det på varje kvadratmeter? Vilken enhet får svaret?',
    '6.291': 'Vilket värde är \\(\\Delta p\\), och vilket är \\(A\\)?',
    '8.29b': 'Hur hör fältstyrkan ihop med spänningen mellan plattorna? Hur många meter är avståndet?',
    '8.59a': 'Hur många coulomb är 25 nC? Hur beror fältstyrkan på avståndet?',
    '8.67a': 'Hur stor är kulornas totala laddning? Hur fördelas den när kulorna är lika stora?',
    '8.101a': 'Hur stor kraft får varje coulomb i fältet? Hur stor laddning har partikeln?',
    '8.106a': 'Hur många coulomb är kulans laddning? Vad händer med avståndet i formeln för fältet?',
    '8.110a': 'Hur mycket laddning passerar varje sekund? Hur länge lyser lampan?',
    '8.132d': 'Hur stora är delspänningarna tillsammans? Vilken spänning har batteriet i figuren?',
    '8.161a': 'Hur många coulomb har varje kula? Hur många meter är avståndet?',
    '8.170a': 'Hur stor kraft ger fältet på varje coulomb? Hur många coulomb är 4,0 nC?',
    '8.245': 'Kan man addera resistanserna direkt i en parallellkoppling? Vad är det man adderar?',
    '8.247': 'Vilket samband gäller för ersättningsresistansen i en parallellkoppling? Blir den större eller mindre än 10 Ω?',
    '8.266': 'Vad betyder en volt? Hur många joule går det på varje coulomb här?',
    '8.332': 'Hur hör kraften ihop med laddningen och fältstyrkan? Hur många coulomb är 3 nC?',
    '8.337': 'Vilken formel ger fältet från en punktladdning? Vilken enhet ska laddningen ha?',
    '8.342': 'Hur stor kraft ger fältet på varje coulomb? Följer kraften fältet eller går den emot?',
    '8.346': 'Hur hör kraftens storlek ihop med fältstyrkan? Åt vilket håll dras dammpartikeln?',
    '8.347': 'Hur beror fältstyrkan på avståndet till laddningen? Hur många coulomb är 4,5 µC?',
    '8.359': 'Vilken vinkel är det mellan de två fälten? Vilken sats ger då resultantens storlek?',
    '8.479b': 'Vad säger texten om den andra laddningen jämfört med \\(Q\\)?',
    '8.493b': 'Vad säger texten om A:s laddning jämfört med B:s?',
    '8.588': 'Hur många ohm är 5,40 kΩ? Hur får du effekten av spänning och resistans?',
    '8.589': 'Hur många ampere är 86,0 mA? Hur får du effekten av ström och resistans?',
    '8.642': 'Vilket samband gäller i en parallellkoppling? Vilka två av resistanserna är kända?',
    '8.726': 'Vad är det som adderas i en parallellkoppling? Hur löser du ut den okända termen?',
    '8.894': 'Vad menas med fältstyrka? Vilka två storheter behöver du?',
    '8.952': 'Är 16 Ω resistansen hos R₂ eller hos hela kopplingen? Vilket samband gäller då?',
    '9.22c': 'Hur många kilogram är 1 u? Hur många MeV motsvarar det?',
    '9.38c': 'Vad händer med aktiviteten under varje halveringstid? Hur många minuter är tre halveringstider?',
    '9.67a': 'Vilka två antal ska du jämföra?',
    '9.173': 'Vad betyder 1 Gy? Hur många milligray är det?',
    '9.196': 'Hur många nukleoner finns det före reaktionen? Hur många av dem finns i heliumkärnan?',
    '9.218': 'Hur många nukleoner delar på bindningsenergin?',
    '9.254': 'Vad händer med aktiviteten under en halveringstid? Hur många gånger sker det?',
    '9.321': 'Hur stor är summan av atomnumren före reaktionen? Hur mycket av den finns i syret?',
    '9.380a': 'Vad menas med absorberad dos? För vilken av tumörerna är både energin och massan givna?',
    '9.420b': 'Vilken massa ska du jämföra med? Vad händer med tiopotenserna i en kvot?',
    '9.453': 'Hur många nukleoner finns det före klyvningen? Hur många av dem finns i xenon och strontium?',
    '9.463': 'Hur stor är summan av masstalen före reaktionen? Hur mycket av den finns i heliumkärnan?',
    '9.475': 'Hur hör våglängd, frekvens och ljusets hastighet ihop?',
    '9.704': 'Hur många meter är 589 nm? Hur hör fotonens energi ihop med våglängden?',
    '9.741': 'Hur många joule är 5,0 MJ? Hur hör massa och energi ihop?',
    '9.749': 'Hur stor är massan före reaktionen? Hur mycket mindre är kväve-13?',
    '9.757': 'Vilka två räckvidder ska jämföras? Vad händer med exponenterna i en kvot?',
    '9.841': 'Hur stora är summorna av masstalen och atomnumren före reaktionen? Vad finns redan i fluor?',
    '9.845': 'Hur stor är summan av masstalen före klyvningen? Hur mycket tar xenon och de tre neutronerna?',
}
INGEN, FORLORAD = 'Ingen värme går förlorad till omgivningen.', 'Ingen värme går förlorad.'
MAGN = 'Magnituderna gäller all strålning från stjärnan.'
FORE = {  # id: (villkoret, början på frågan som det ska stå före)
    'fy1': {
        '2.88': ('Järn har densiteten 7,87 g/cm³, vatten 0,998 g/cm³ och aluminium 2,70 g/cm³.', 'Bestäm densiteten för båda'),
        '2.101': ('Aluminium har densiteten 2,70 g/cm³, magnesium 1,74 g/cm³ och järn 7,87 g/cm³.', 'Bestäm densiteten för båda'),
        '2.104': ('Vatten har densiteten 1,00 g/cm³, etanol 0,79 g/cm³ och kvicksilver 13,6 g/cm³.', 'Bestäm vätskans densitet'),
        '2.190': ('Flaskan fylls till exakt samma nivå vid båda vägningarna.', 'Bestäm den okända vätskans'),
        '2.379': ('Lasten fördelas så att pontonen ligger horisontellt.', 'Hur tung last'),
        '4.497': ('Vågens kilogramvisning är normalkraften delad med tyngdaccelerationen på jorden.', 'Vilken massa visar vågen'),
        '4.1037': ('Friktionen mot isen är försumbar.', 'Vilken fart får Max?'),
        '5.835': ('Bromskraften är lika stor i båda fallen.', 'Hur lång blir bromssträckan'),
        '7.72': (INGEN, 'Vilken sluttemperatur'), '7.76': (INGEN, 'Vilken temperatur hade'),
        '7.168': (INGEN, 'Hur stor massa måste'), '7.173': (INGEN, 'Vilken temperatur hade'), '7.220': (INGEN, 'Vilken blir sluttemperaturen'),
        '7.254': (FORLORAD, 'Hur mycket vatten med'), '7.276': (FORLORAD, 'Hur stor massa ånga'),
        '9.99': ('Varje klyvning ger 200 MeV.', 'Hur många klyvningar'), '9.102': ('Varje klyvning ger 200 MeV.', 'Hur många klyvningar'),
        '9.199': ('Uran-235:s molmassa är 235 g/mol.', 'Hur mycket energi frigörs'),
        '9.200': ('Molmassan är 235 g/mol.', 'Hur stor massa uran-235 klyvs'),
        '9.337': ('Ett år är 365,25 dygn.', 'Hur stor andel återstår'),
        '9.383': ('Smältvärmen är 334 kJ/kg, vattnets specifika värmekapacitet 4,18 kJ/(kg·K) och ångbildningsvärmet 2 260 kJ/kg.', 'Vilken absorberad dos'),
        '9.574': ('Atommassan är 13,003355 u för kol-13 och 12,000000 u för kol-12.', 'Hur mycket energi behövs'),
    },
    'fy2': {
        '1.99': ('Jordens radie är 6 370 km och ett varv tar 24 h.', 'Beräkna centripetalaccelerationen'),
        '2.396': ('Våghastigheten är densamma.', 'Vilken grundton får den?'),
        '2.382': ('Örat är känsligast vid den frekvensen.', 'Vilken grundton har den?'),
        '3.16': ('Flödet gäller ett varv och ändras jämnt.', 'Bestäm den inducerade spänningens storlek'),
        '3.28': (r'Protonmassan är \(1{,}67\cdot10^{-27}\) kg.', 'Visa att omloppstiden'),
        '3.36': (r'I båda fallen är \(B=0{,}25\) T, \(I=6{,}0\) A och ledarens längd 0,40 m.', 'Bestäm kraften på ledaren'),
        '3.74': (r'Elektronmassan är \(9{,}11\cdot10^{-31}\) kg.', 'Hur stort arbete'),
        '3.132': ('Magnetflödet ändras jämnt mellan samma värden i båda försöken.', 'Hur stor blir spänningen nu?'),
        '3.202': ('Slingans läge och area ska vara oförändrade.', 'Vilken ändring får'),
        '5.31': (MAGN, 'Bestäm stjärnans absoluta'), '5.33': (MAGN, 'Bestäm radien i enheter'), '5.34': (MAGN, 'Bestäm stjärnans yttemperatur'),
        '5.36': ('Magnituderna gäller all strålning från stjärnan.', 'Hur många gånger högre'),
        '5.32': (MAGN, '</p><ol type="a">'), '5.37': (MAGN, '</p><ol type="a">'), '5.39': (MAGN, '</p><ol type="a">'),
    },
}
VISA = {
    'fy1': {'4.363': [(r'\approx0{,}215\ \mathrm{m/s^2}', r'\approx0{,}2147\ \mathrm{m/s^2}')], '4.521': [(r'\approx0{,}705\]', r'\approx0{,}70\]')],
            '7.151': [('170{,}9', '170{,}87'), ('51{,}3', '51{,}26'), (r'\approx0{,}0555\ ', r'\approx0{,}05548\ ')],
            '3.747': [(r'\approx14{,}5^\circ', r'\approx14{,}48^\circ')]},
    'fy2': {'1.34': [(r'\approx6{,}65\ ', r'\approx6{,}648\ ')], '1.72': [(r'\approx23{,}5\ ', r'\approx23{,}48\ ')], '2.472': [(r'\approx18{,}5\ ', r'\approx18{,}48\ ')],
            '2.509': [(r'\approx1{,}05\ ', r'\approx1{,}047\ ')], '2.535': [(r'\approx0{,}00485\ ', r'\approx0{,}004848\ ')], '3.91': [(r'\approx2{,}05\ ', r'\approx2{,}046\ ')],
            '4.24': [(r'\approx9{,}35', r'\approx9{,}348')], '5.42': [(r'\approx51{,}95\ ', r'\approx51{,}948\ ')], '2.404': [('hastighet är 22,4 m/s', 'hastighet är 22,45 m/s')],
            '4.399': [(r'\approx2{,}35\ ', r'\approx2{,}348\ ')], '4.360': [(r'2{,}271', r'2{,}2706'), (r'\approx1{,}895\ ', r'\approx1{,}8946\ ')],
            '6.344': [(r'\approx2{,}05\cdot', r'\approx2{,}047\cdot')], '5.447': [(r'\approx18{,}5\]', r'\approx18{,}46\]')], '5.458': [(r'\approx16{,}5\]', r'\approx16{,}45\]')]},
    'mato1': {'3.588': [(r'\approx3{,}6535\approx', r'\approx3{,}65348\approx')], '2.1265': [(r'\approx116{,}5', r'\approx116{,}46')], '2.1518': [(r'\approx5{,}55\]', r'\approx5{,}545\]')],
              '4.852': [(r'\approx24{,}25\]', r'\approx24{,}249\]')], '2.1680': [(r'\approx794{,}5\]', r'\approx794{,}49\]')]},
}
BYT = {
    'fy1': {'8.47': [(' Bortse från tyngdkraften i a–c.', ' Bortse från tyngdkraften när du räknar.')],
            '4.913': [('Krafterna åt höger är störst tillsammans (30 N mot 20 N).', 'Kraften åt höger är störst (30 N mot 20 N).')],
            '4.922': [('Krafterna åt vänster är störst tillsammans (50 N mot 35 N).', 'Kraften åt vänster är störst (50 N mot 35 N).')],
            '4.914': [('Krafterna åt höger är störst tillsammans (50 N mot 0 N).', 'Båda krafterna pekar åt höger.'),
                      ('Det är bara den största kraften. Resultanten får du genom att addera alla krafter (tänk på tecknen).', 'Det är bara den ena kraften. Båda pekar åt höger, så de ska adderas.')],
            '4.916': [('Det är bara krafterna åt höger. Krafterna åt vänster är lika stora (30 N) och tar ut dem.', 'Det är bara kraften åt höger. Kraften åt vänster är lika stor, så de tar ut varandra.')],
            '4.917': [('Det är bara krafterna åt höger. Krafterna åt vänster är lika stora (40 N) och tar ut dem.', 'Det är bara kraften åt höger. Krafterna åt vänster är tillsammans lika stora (40 N) och tar ut den.')],
            '4.920': [('Det är bara krafterna åt höger. Krafterna åt vänster är lika stora (90 N) och tar ut dem.', 'Det är bara kraften åt höger. Kraften åt vänster är lika stor, så de tar ut varandra.'),
                      ('Det är bara den största kraften. Resultanten får du genom att addera alla krafter (tänk på tecknen).', 'Det är bara kraften åt vänster. Kraften åt höger är lika stor, så de tar ut varandra.')],
            '4.924': [('Krafterna åt vänster är lika stora (80 N) och tar ut dem.', 'Kraften åt vänster är lika stor (80 N) och tar ut dem.'),
                      ('Det är bara den största kraften. Resultanten får du genom att addera alla krafter (tänk på tecknen).', 'Det är bara kraften åt vänster. Krafterna åt höger är tillsammans lika stora (80 N) och tar ut den.')],
            '7.221': [(r'Q_{\text{kyl}}', r'E_{\text{kyl}}'), (r'Q_{\text{av}}', r'E_{\text{av}}'), (r'Q_{\text{up}}', r'E_{\text{up}}')],
            '9.510': [('Rätt.', 'Ämnet räcker under hela undersökningen och är nästan borta efter två dygn.')],
            '9.511': [('Rätt.', 'Alfapartiklar kommer bara någon tiondels millimeter i vävnad.')],
            '9.464': [('Rätt: masstal 1 och atomnummer 1.', 'Masstalet 1 och atomnumret 1 betyder en ensam proton.')],
            '3.741': [('Rätt: den brantaste delen, 6 m/s bakåt.', 'Grafen är brantast där. Lutningen är 6 m/s bakåt.')]},
    'fy2': {'5.444': [('bara den lilla heta kärnan kvar, het men ljussvag', 'bara den lilla kärnan kvar, het men ljussvag')]},
    'ma1': {'2.630': [(r'skär \(y\)-axeln \(i-3\)', r'skär \(y\)-axeln i −3')], '4.227': [('Elevens lösning är korrekt.', 'Alex uträkning är rätt.'), ('De kända sidorna är båda kateter.', 'Motstående katet delat med närliggande katet är tangens för vinkeln.')]},
    'mato1': {'3.1242': [('Rätt: teckenbytet bestämmer läget.', 'Teckenbytet hos derivatan bestämmer läget.')],
              '3.1235': [(r'<p>Rätt: \(f\) fortsätter', r'<p>Funktionen \(f\) fortsätter')],
              '3.1238': [('<p>Rätt: temperaturen minskar', '<p>Temperaturen minskar')],
              '3.1388': [('Grafen är jämn. I origo', 'Grafen böjer mjukt överallt. I origo')],
              '1.224': [('Markera vad som är givet och vad som ska bestämmas. Vilket känt samband eller vilken regel passar direkt?', r'Skriv \(f(x)=ax^2+bx+c\). Vilka termer försvinner i \(f(-2)+f(2)\), och vilka i \(f(1)-f(-1)\)?')],
              '1.199': [('Markera vad som är givet och vad som ska bestämmas. Vilket känt samband eller vilken regel passar direkt?', r'Skriv \(f(x)=ax^2+bx+c\). Vad händer med \(b\)-termen i summan \(f(-1)+f(1)\)?')]},
    'mato2': {'4.620': [(r'enkel rot \(i-2\)', 'enkel rot i −2')], '2.659': [(r'börjar \(i-1\)', 'börjar i −1')],
              '4.647': [('De två faktorerna i ger', r'De två faktorerna \(i\) ger'), ('behålls bara ett i.', r'behålls bara ett \(i\).'), ('en faktor i.', r'en faktor \(i\).')]},
}
VARME = ['7.144', '7.221', '7.231', '8.451', '8.452', '8.455', '8.457', '8.458', '8.459', '8.460']


def strangar(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [strangar(x, f) for x in o]
    if isinstance(o, dict): return {k: strangar(v, f) if k in ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'spelDelar', 'alternativ', 'txt', 'kommentar', 'rättSvar') else v for k, v in o.items()}
    return o


def fore(t, villkor, fraga):
    """Flytta villkoret till platsen precis före frågan."""
    i, j = t.find(villkor), t.find(fraga)
    if i < 0 or j < 0 or i < j: return t
    t = t.replace(f'<p>{villkor}</p>', '', 1) if f'<p>{villkor}</p>' in t else t.replace(' ' + villkor, '', 1)
    return t.replace(fraga, (' ' + villkor + fraga) if fraga.startswith('<') else (villkor + ' ' + fraga), 1)


def varme(s):
    def m(x):
        y = re.sub(r'(?<![A-Za-z\\])Q(?![A-Za-z])', 'E', x.group(0))
        return y.replace(r'mc\Delta T', r'cm\Delta T').replace('E=m_i l_s', 'E=l_s m_i')
    return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', m, s, flags=re.S)


def main():
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'mato1', 'mato2'):
        k = Strangbyte(kurs)
        led = LED if kurs == 'fy1' else {}
        byten = {**{i: list(v) for i, v in VISA.get(kurs, {}).items()}}
        for i, v in BYT.get(kurs, {}).items(): byten.setdefault(i, []).extend(v)
        ids = sorted({re.match(r'[\d.]+', i).group(0) for i in led} | set(byten) | set(FORE.get(kurs, {})) | set(VARME if kurs == 'fy1' else []))
        for i in ids:
            gammal = k.Q[i]; ny = copy.deepcopy(k.kopia(i)); fore_andring = copy.deepcopy(ny)
            for a, b in byten.get(i, []):
                text = repr(ny)
                def f(s, a=a, b=b): return s if b in s and a in b else s.replace(a, b)
                ny2 = strangar(ny, f)
                if ny2 == ny and repr(b)[1:-1] not in text: print('  hittades inte:', kurs, i, a)
                ny = ny2
            if i in FORE.get(kurs, {}):
                v, fr = FORE[kurs][i]; g = ny['t']; ny['t'] = fore(ny['t'], v, fr)
                if ny['t'] == g and not 0 <= ny['t'].find(v) < ny['t'].find(fr.replace('</p>', '')): print('  villkor ej flyttat:', kurs, i)
                for d in ny.get('spelDelar') or []:
                    if v in d.get('t', '') and re.search(re.escape(v) + r'</p>$', d['t']):
                        d['t'] = d['t'].replace(f'<p>{v}</p>', '').replace('</p>', f' {v}</p>', 1)
            if kurs == 'fy1' and i in VARME: ny = strangar(ny, varme)
            if i in led: ny['ledtrad'] = led[i]
            for d in ny.get('spelDelar') or []:
                if i + d['etikett'] in led: d['ledtrad'] = led[i + d['etikett']]
            if ny != fore_andring: k.byt(ny)
        k.spara(skriv)


if __name__ == '__main__': main()
