"""Fas 4 och 5, Ma3. Endast kort som granskats för hand. Kör med --skriv för att spara."""
import json
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parents[1] / 'uppgiftermato1.js'

# Rätt val visas också när eleven markerar ett felval. Läs texterna tillsammans.
RÄTT = {
    '3.816': 'Från vänster går värdet mot 3 och från höger mot 5. Ett gränsvärde måste vara samma tal från båda håll.',
    '3.1158': 'Den öppna punkten ligger på höjden 2 och den fyllda på höjden 4. Vid ett sådant hopp saknas derivata.',
    '3.1160': 'I origo möts två linjer med olika lutning. Där finns ingen gemensam tangent.',
    '3.1161': 'Parabelns lutning är 2x. Vid x = 2 blir den 4, så den räta linjen är tangent till parabeln i skarven.',
    '3.1164': 'Ju närmare origo punkterna ligger, desto brantare blir linjen från origo till punkten. Lutningen växer utan gräns.',
    '3.1209': 'En derivata kan bara finnas där funktionen är kontinuerlig. Här vet vi att derivatan finns eftersom värdet −4 är givet.',
    '3.1211': r'Vid origo blir differenskvoten \(\frac{h|h|}{h}=|h|\). Den närmar sig 0 från båda håll.',
    '3.1212': 'För att linjerna ska mötas krävs a = 4. För att de ska ha samma lutning krävs a = 2. Båda villkoren måste gälla samtidigt.',
    '3.1214': 'Linjen mellan de två punkterna är horisontell. Från själva origo är lutningen däremot −1 åt vänster och 1 åt höger.',
    '3.1384': 'I ett hörn lutar grafen olika från de två hållen. Därför går det inte att bestämma en enda lutning i punkten.',
    '3.1385': 'Följ grafen fram till B och sedan vidare från B. Där byter grafen lutning tvärt.',
    '3.1388': 'Båda linjerna går genom origo. Den ena har lutningen 1 och den andra 2, så de bildar ett hörn.',
    '3.1390': 'Delarna möts i (2, 7). Linjens lutning är 3, medan parabelns lutning där är 4. Det ger ett hörn.',
    '3.1393': 'Grafen visar lutningen hos f. När den går från 2 till −1 växlar f tvärt från att stiga till att sjunka.',
    '3.1395': r'Parabelns lutning i P är \(-2\cdot3+4=-2\). Linjen genom P är därför tangent till parabeln.',
    '3.1398': 'Delarna möts på höjden 1 m. I skarven ändras lutningen från −0,5 till −1, så rutschkanan blir plötsligt brantare.',
    '3.1400': r'Båda delarna går genom origo. Där ger både \(3x^2\) och \(2x\) lutningen 0.',
    '3.1404': 'Om derivatan finns måste funktionsvärdena närma sig värdet i punkten. Det är precis vad kontinuitet betyder.',
    '1.1442': 'Från vänster kommer grafen nära höjden 1 och från höger nära höjden 4. Det finns ingen gemensam höjd.',
    '3.1536': 'Läs in mot noll från båda sidor. Kvoten närmar sig 1 för negativa h och 3 för positiva h. En derivata kräver samma värde.',
    '3.1537': 'I hörnet vid x = 4 har grafen olika lutningar från de två hållen. Ingen av dem kan ensam ge derivatan.',
    '3.1539': 'Linjerna möts i (1, 3). Lutningen ändras från 2 till 1, så grafen fortsätter uppåt men mindre brant.',
    '3.1543': 'När x närmar sig 1 från vänster går värdet mot 1. Vid x = 1 är värdet 2. Hoppet räcker för att utesluta en derivata.',
    '3.1547': 'Parabeln och linjen möts i (3, −3). Båda har lutningen 2 där, så de har en gemensam tangent.',
    '3.1550': r'Parabeln går genom (2, 5) och har lutningen 4 där. Linjen \(y=4x-3\) går genom samma punkt med just den lutningen.',
    '3.1553': 'Tåget har då färdats 200 m. Farten ökar till 20 m/s under de första 20 sekunderna och är sedan konstant.',
    '3.1555': r'Kvoten blir \(\frac{1}{h}+2\). När ett positivt h kommer allt närmare 0 blir den första termen hur stor som helst.',
    '1.1516': r'När x går mot 2 närmar sig \(x+1\) talet 3 från vänster och \(x^2\) talet 4 från höger. De två resultaten måste stämma överens.',
    '1.1666': 'Minustecknet och plustecknet vid 1 visar från vilket håll x närmar sig 1. De två gränsvärdena 3 och 5 är olika.',
}

# Nyckeln efter id är ett unikt textfragment i felalternativet, oberoende av ordningen.
FEL = {
    '3.816': {'5': 'För x större än 1 används x + 4. Det ger bara värdet från höger.',
              '4': '4 är medelvärdet av 3 och 5. Grafen kommer aldrig nära höjden 4 när x är nära 1.',
              '3': 'Uttrycket 2x + 1 gäller bara till vänster om 1. Kontrollera även den andra raden.'},
    '3.1158': {'lutningen 1': 'De parallella linjerna har samma lutning men ligger på olika höjd vid x = 1.',
               'kontinuerlig men': 'För kontinuitet skulle den öppna och den fyllda punkten behöva ligga på samma höjd.',
               'f′(1)': 'Talet 2 anger höjden på den öppna punkten. Derivatan beskriver i stället lutningen.'},
    '3.1160': {'kontinuerlig i 0': 'Att linjerna möts visar att grafen hänger ihop. De kan ändå bilda ett hörn.',
               'lägsta punkt': 'En minimipunkt har horisontell tangent om derivatan finns. I den här spetsen saknas en sådan tangent.',
               'definierad': r'Punkten (0, 0) hör till grafen eftersom \(|0|=0\).'},
    '3.1161': {'aldrig': 'En funktion kan byta formel mitt på en jämn kurva. Det är övergången i skarven som avgör.',
               'andragradsfunktion': 'En rät linje kan följa parabelns riktning precis där de möts.',
               'ger värdet 4': 'Samma höjd utesluter ett hopp. Det återstår att kontrollera om grafen har ett hörn.'},
    '3.1164': {'origo.': 'Att grafen går genom origo betyder att f(0) = 0. En derivata lika med 0 skulle kräva en horisontell tangent.',
               'hörn och hopp': 'Även en sammanhängande kurva utan hörn kan ha en vertikal tangent.',
               'negativa': r'Även negativa tal har en kubikrot. Exempelvis är \(\sqrt[3]{-8}=-2\).'},
    '3.1209': {'f(3) =': '−4 är tangentens lutning. Grafen kan flyttas uppåt eller nedåt utan att den lutningen ändras.',
               'minimipunkt': 'Lutningen −4 betyder att grafen sjunker vid x = 3. I en inre minimipunkt med derivata skulle lutningen vara 0.',
               'negativt': 'En graf kan sjunka även när den ligger ovanför x-axeln.'},
    '3.1211': {'hörn': 'Följ tangentens lutning in mot origo. På båda sidor blir tangenten allt flackare.',
               'inte kontinuerlig': r'Både \(-x^2\) och \(x^2\) närmar sig 0 i origo, där även f(0) är 0.',
               '= 1': r'För \(h=0{,}01\) blir kvoten 0,01. Den blir ännu mindre när h närmar sig 0.'},
    '3.1212': {'a = 2': 'Med a = 2 är linjerna parallella. Vid x = 2 ligger de på höjderna 5 och 1.',
               'a = 3': 'Med a = 3 börjar den högra delen på höjden 3. Den vänstra når fram till höjden 5.',
               'a = 4': 'Med a = 4 möts linjerna i (2, 5), men de bildar ett hörn.'},
    '3.1214': {'har rätt': 'Samis kvot jämför punkterna på var sin sida om origo. Derivatans definition håller den ena punkten fast i origo.',
               'räknat fel': r'För \(h=1\) blir täljaren \(f(1)-f(-1)=1-1=0\). Samma sak händer för varje positivt h.'},
    '3.1384': {'maximipunkt': r'Parabeln \(y=-x^2\) har en maximipunkt i origo med en horisontell tangent.',
               'Funktionsvärdet': r'För \(f(x)=x^2\) är både värdet och derivatan 0 i origo.'},
    '3.1385': {'Punkten A': 'I A vänder kurvan mjukt. Tangenten där är horisontell.',
               'alla tre': 'I A kan man rita en horisontell tangent och i C följer tangenten den räta linjen.'},
    '3.1390': {'och deriverbar': r'Parabeln har lutningen \(2x\). Vid x = 2 lutar den därför brantare än linjen.',
               'Varken': 'Ett hörn kan finnas även när grafen hänger ihop. Här finns inget hopp i höjd.'},
    '3.1393': {'hopp': 'Det är grafen till derivatan som har ett hopp. I uppgiften står att f är kontinuerlig.',
               'rät linje': 'En enda rät linje skulle ha samma lutning på båda sidor om x = 1.'},
    '3.1398': {'mjuk': 'Till vänster är lutningen konstant. Till höger behöver du derivera andragradsuttrycket för att få lutningen i skarven.',
               'möts inte': 'Den första delen slutar där den andra tar vid. Båda formlerna ger höjden 1 m vid x = 4.'},
    '3.1400': {'byter': 'Ett byte av formel syns inte alltid som ett hörn. Jämför tangenternas riktning i skarven.',
               '=1': r'För \(x^3\) är derivatan \(3x^2\). Den ger 0 när x = 0.'},
    '1.1442': {'mitt emellan': 'Medelvärdet 2,5 ligger mitt i hoppet. Ingen av sidorna närmar sig den höjden.',
               'kontinuerlig': 'Om f(3) sätts till 4 passar värdet från höger. Från vänster finns fortfarande ett hopp.'},
    '3.1536': {'medelvärdet': '2 ligger mellan de två talföljderna. Följ varje sida för sig när h går mot 0.'},
    '3.1537': {'vänster': 'Den vänstra lutningen beskriver bara hur grafen kommer in i hörnet. Hur den fortsätter spelar också roll.',
               'medelvärdet': 'Medelvärdet ger en riktning mellan de två grenarna. Det är ingen gemensam tangent.'},
    '3.1539': {'utan hörn': 'Linjerna har olika k-värden. Den andra linjen stiger bara hälften så brant som den första.',
               'ett hopp och': 'Vid ett hopp skulle linjerna gå mot olika höjder. Här kan man följa grafen genom skarven utan att lyfta pennan.'},
    '3.1543': {'lutningen 2': 'Båda formlerna ger lutningen 2 vid x = 1. Kontrollera också om grafens båda delar möts där.',
               'ett hörn': 'I ett hörn möts två delar med olika lutningar. Här har de samma lutning men möts inte.'},
    '3.1547': {'men inte deriverbar': r'Parabelns lutning är \(2x-4\). Vid x = 3 pekar dess tangent i samma riktning som linjen.'},
    '3.1553': {'formeln byts': 'Den nya formeln beskriver körning med konstant fart. Ett byte av rörelsemodell kan ske utan att farten hoppar.',
               '10 m/s': '10 m/s är medelfarten under de första 20 sekunderna, eftersom tåget färdas 200 m på den tiden.',
               '200 m': 'Det visar att sträckan är kontinuerlig. För att avgöra om den är deriverbar behöver man också jämföra farterna.'},
    '3.1555': {'sig 2': '2 är linjens lutning till höger. Kvoten utgår däremot från punkten (1, 1), som ligger nedanför linjen.',
               'sig 1': 'Täljaren närmar sig 1. I kvoten delas den med ett allt mindre positivt tal.'},
    '1.1516': {'är 3,5': '3,5 ligger mitt i hoppet. Medelvärdet av de två höjderna ger inget gränsvärde.'},
    '1.1666': {'är 4': '4 ligger mitt emellan de två värdena. Det är inget av de värden som funktionen närmar sig.',
               'är 5': '5 beskriver bara vad som händer när x är större än 1.'},
}

NIVÅ2 = '1.483 1.1502 1.1670 3.1383 3.1532 3.1533 3.1534 3.1538 3.1539'.split()


def formel(v, vänster, villkor, höger, övrigt):
    return (r'<p>\[' + v + r'=\begin{cases}' + vänster + ' &amp; ' + villkor +
            r'\\' + höger + ' &amp; ' + övrigt + r'\end{cases}\]</p>')


def tabell(x, par):
    rubrik = (r'<table class="data" style="max-width:290px"><thead><tr><th scope="col">\(h\)</th>'
              r'<th scope="col">\(\dfrac{f(' + x + '+h)-f(' + x + r')}{h}\)</th></tr></thead><tbody>')
    return rubrik + ''.join(f'<tr><td>{h}</td><td>{k}</td></tr>' for h, k in par) + '</tbody></table>'


def ändra(q):
    for uid, text in RÄTT.items():
        val, = [a for a in q[uid]['alternativ'] if a['ratt']]
        val['kommentar'] = text
        for bit, kommentar in FEL.get(uid, {}).items():
            fel, = [a for a in q[uid]['alternativ'] if not a['ratt'] and bit in a['txt']]
            fel['kommentar'] = kommentar

    for uid in NIVÅ2:
        t = q[uid]
        assert t['traningsniva'] == 1 and t['niva'] == 'E'
        t.update(traningsniva=2, arbetsinsats=2)

    fall = {
        '1.483': ('2x+1', r'x\lt 2', '6', r'x\ge 2'),
        '1.1502': ('x^2-4', r'x\lt 3', 'x+1', r'x\ge 3'),
        '1.1670': ('x^3+1', r'x\lt -3', 'x', r'x\ge -3'),
        '3.816': ('2x+1', r'x\lt 1', 'x+4', r'x\ge 1'),
        '1.1516': ('x+1', r'x\lt 2', 'x^2', r'x\ge 2'),
        '3.1161': ('x^2', r'x\le 2', '4x-4', r'x\gt 2'),
        '3.1212': ('2x+1', r'x\lt 2', 'ax-3', r'x\ge 2'),
        '3.1383': ('x^2', r'x\lt 1', '2x-1', r'x\ge 1'),
        '3.1390': ('3x+1', r'x\lt 2', 'x^2+3', r'x\ge 2'),
        '3.1395': ('-x^2+4x+1', r'x\le 3', '-2x+10', r'x\gt 3'),
        '3.1400': ('x^3', r'x\lt 0', 'x^2', r'x\ge 0'),
        '3.1532': ('3x+2', r'x\lt 1', 'x^2+4', r'x\ge 1'),
        '3.1533': ('x^2', r'x\lt 1', '4x-3', r'x\ge 1'),
        '3.1534': ('x^2+1', r'x\le 1', 'x+c', r'x\gt 1'),
        '3.1539': ('2x+1', r'x\lt 1', 'x+2', r'x\ge 1'),
        '3.1543': ('x^2', r'x\lt 1', '2x', r'x\ge 1'),
        '3.1547': ('x^2-4x', r'x\le 3', '2x-9', r'x\gt 3'),
        '3.1555': ('x^2', r'x\le 1', '2x', r'x\gt 1'),
    }
    for uid, rader in fall.items():
        t = q[uid]
        start = formel('f(x)', *rader)
        forts = t['t'].split('</p>', 1)[1]
        if uid == '1.483':
            forts = r'<p>Vad närmar sig \(f(x)\) när \(x\) går mot 2 från vänster?</p>'
            t['ledtrad'] = r'<p>Vilken rad gäller för \(x=1{,}99\)?</p>'
        elif uid == '1.1502':
            t['spelIntro'] = start
            forts = ''
            for d, sida, tal in zip(t['spelDelar'], ['vänster', 'höger'], ['2{,}9', '3{,}1']):
                d['fraga'] = r'Vad närmar sig \(f(x)\) när \(x\) går mot 3 från ' + sida + '?'
                d['ledtrad'] = r'<p>Börja med \(x=' + tal + r'\). Vilken formel gäller på den sidan om 3?</p>'
                d['traningsniva'] = 2
                forts += '<p>' + d['etikett'] + ') ' + d['fraga'] + '</p>'
        elif uid == '1.1670':
            forts = r'<p>Bestäm gränsvärdet när \(x\) går mot \(-3\) från vänster.</p>'
            t['ledtrad'] = r'<p>På tallinjen ligger \(-3{,}1\) till vänster om \(-3\). Vilken rad gäller där?</p>'
            t['s'] = (r'<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">'
                      r'<li><p class="facit-rubrik">Till vänster om \(-3\) är \(x\lt -3\)</p>'
                      r'<p>Där använder vi \(f(x)=x^3+1\).</p></li>'
                      r'<li><p class="facit-rubrik">Låt \(x\) gå mot \(-3\)</p>'
                      r'<div class="facit-matte">\[(-3)^3+1=-27+1=-26\]</div></li></ol>'
                      r'<p class="facit-svar"><strong>Svar:</strong> \(\displaystyle\lim_{x\to-3^-}f(x)=-26\)</p></div>')
        elif uid == '3.816':
            forts = r'<p>Bestäm \(\displaystyle\lim_{x\to1}f(x)\).</p>'
        elif uid == '3.1161':
            forts = r'<p>Är \(f\) deriverbar vid \(x=2\)?</p>' + forts
        elif uid == '3.1212':
            forts = r'<p>Finns det något värde på \(a\) som gör \(f\) deriverbar vid \(x=2\)?</p>'
        elif uid == '3.1395':
            forts = r'<p>Parabeln och linjen möts i \(P\).</p>' + forts
        elif uid == '3.1539':
            t['s'] = t['s'].replace('Lutningen byter tvärt', 'Lutningen ändras tvärt')
        assert '?' in forts or 'Bestäm' in forts, uid
        t['t'] = start + forts

    q['3.1538']['t'] = (r'<p>En mobil laddas. Efter \(t\) minuter är batterinivån \(B(t)\) procent.</p>' +
        formel('B(t)', '20+3t', r'0\le t\le 20', '60+t', r'20\lt t\le 40') +
        r'<p>Bestäm \(B^{\prime}(10)\).</p>')
    t = q['3.1398']
    t['t'] = (r'<p>En rutschkanas höjd är \(h(x)\) meter. Avståndet \(x\) mäts horisontellt i meter.</p>' +
        formel('h(x)', '3-0{,}5x', r'0\le x\le 4', '0{,}25(x-6)^2', r'4\lt x\le 6') +
        r'<p>Är övergången vid \(x=4\) mjuk?</p>')
    t['s'] = t['s'].replace('Profilen har ett knyck där x = 4, och h är inte deriverbar där.', 'Vid x = 4 ändras lutningen tvärt. Där saknar h derivata.')
    t = q['3.1553']
    t['t'] = (r'<p>Ett tåg lämnar en station. Efter \(t\) sekunder har tåget färdats \(s(t)\) meter.</p>' +
        formel('s(t)', '0{,}5t^2', r'0\le t\le 20', '20t-200', r't\gt 20') +
        r'<p>Är \(s\) deriverbar vid \(t=20\)? Vad innebär det för tågets fart?</p>')
    t['s'] = t['s'].replace('Tåget slutar accelerera utan något ryck och kör sedan med 20 m/s.',
                            'Farten ökar fram till 20 s och är sedan konstant. I övergången ändras accelerationen men farten gör inget hopp.')
    for uid, ny in [('3.1398', 'Nej, rutschkanan har en knyck vid x = 4.'),
                    ('3.1553', 'Ja, farten är 20 m/s vid övergången och ändras utan hopp')]:
        t = q[uid]
        val, = [a for a in t['alternativ'] if a['ratt']]
        assert val['txt'] == t['rättSvar'] and val['txt'] in t['s']
        t['s'] = t['s'].replace(val['txt'], ny)
        t['rättSvar'] = val['txt'] = ny
    t = q['3.1164']
    t['alternativ'][0]['txt'] = t['alternativ'][0]['txt'].replace('lodrät', 'vertikal')
    t['t'] = t['t'].replace('Grafen är jämn utan hörn eller hopp.', 'Grafen saknar hörn och hopp.')

    # Korta rader i lösningarna på mobil.
    for uid, före, efter in [
        ('3.1160', r'x\lt0:\ \text{lutning }-1,\qquad x\gt0:\ \text{lutning }1',
         r'\begin{aligned}x\lt0 &: \text{ lutning }-1\\x\gt0 &: \text{ lutning }1\end{aligned}'),
        ('3.1161', r'\text{vänster: }(x^2)^{\prime}=2x\ \Rightarrow\ 4,\qquad\text{höger: }4',
         r'\begin{aligned}\text{Vänster: }&2\cdot2=4\\\text{Höger: }&4\end{aligned}'),
        ('3.1211', r'x\lt0:\ f(x)=-x^2,\qquad x\ge0:\ f(x)=x^2',
         r'f(x)=\begin{cases}-x^2 &amp; x\lt 0\\x^2 &amp; x\ge 0\end{cases}'),
        ('3.1212', r'\text{vänster: }2,\qquad\text{höger: }a\quad\Rightarrow\quad a=2',
         r'\begin{aligned}\text{Vänster: }&2\\\text{Höger: }&a\end{aligned}\quad\Rightarrow a=2'),
    ]:
        assert före in q[uid]['s']
        q[uid]['s'] = q[uid]['s'].replace(före, efter)

    # Dessa frågor kräver att alternativen följer med även på ett utskrivet blad.
    for uid in ['3.1384', '3.1388', '3.1404', '1.1442', '3.1550']:
        q[uid]['visaAlternativ'] = True
    q['3.1384']['t'] = '<p>Vilken av följande egenskaper hos grafen räcker för att avgöra att derivatan saknas i en punkt?</p>'
    for uid, x in [('3.1390', '2'), ('3.1547', '3')]:
        t = q[uid]
        t['t'] = t['t'].split('</p>', 1)[0] + r'</p><p>Är \(f\) kontinuerlig vid \(x=' + x + r'\)? Är den deriverbar där?</p>'
    q['3.1539']['t'] = q['3.1539']['t'].replace('Vad gäller för grafen där', 'Hur ser övergången mellan linjerna ut vid')
    q['3.1393']['t'] = q['3.1393']['t'].replace(r'Vad gäller för grafen till \(f\) där', r'Hur påverkas grafen till \(f\) av att derivatan byter värde vid')
    q['3.1384']['ledtrad'] = '<p>Tänk på hur grafen lutar på var sida om punkten.</p>'
    q['3.1384']['s'] = q['3.1384']['s'].replace('betyder att grafen har en tangent där', 'kräver en tangent med ändlig lutning')
    q['3.1404']['s'] = q['3.1404']['s'].replace('betyder att grafen har en tangent där', 'kräver en tangent med ändlig lutning')
    q['3.1211']['t'] = q['3.1211']['t'].replace(r'För funktionen \(f\) gäller att \(f(x)=x|x|\).', r'\(f(x)=x|x|\).')
    q['3.1214']['t'] = q['3.1214']['t'].replace('Han säger: ”Då måste', 'Han drar slutsatsen att').replace('.” Vilken', '. Vilken')
    q['1.1442']['t'] = (r'<p>När \(x\) går mot 3 från vänster går \(f(x)\) mot 1. När \(x\) går mot 3 från höger går \(f(x)\) mot 4.</p>'
                        '<p>Vilket påstående stämmer?</p>')
    q['1.1442']['ledtrad'] = '<p>Vilka två värden behöver du jämföra för att avgöra om gränsvärdet finns?</p>'

    q['3.1286']['t'] = q['3.1286']['t'].replace('<p>Bestäm', r'<p>Anta att mönstret fortsätter när \(h\) går mot 0. Bestäm')
    q['3.1386']['t'] = (r'<p>Tabellen visar differenskvoten vid \(x=3\).</p>' +
        tabell('3', [('−0,1','5,9'), ('−0,01','5,99'), ('0,01','6,01'), ('0,1','6,1')]) +
        r'<p>Vilket värde får \(f^{\prime}(3)\) om mönstret fortsätter när \(h\) går mot 0?</p>')
    q['3.1536']['t'] = (r'<p>Tabellen visar differenskvoten vid \(x=2\).</p>' +
        tabell('2', [('−0,1','0,9'), ('−0,01','0,99'), ('−0,001','0,999'), ('0,001','3,001'), ('0,01','3,01'), ('0,1','3,1')]) +
        r'<p>Anta att mönstret fortsätter när \(h\) går mot 0. Är \(f\) deriverbar vid \(x=2\)?</p>')


def kör():
    with FIL.open(encoding='utf-8', newline='') as f:
        text = f.read()
    nl = '\r\n' if '\r\n' in text else '\n'
    def läs(s):
        return json.loads(s[s.index('['):s.rindex(']')+1])
    def formatera(t, indrag):
        return json.dumps(t, ensure_ascii=False, indent=2).replace('\n', nl + indrag)
    original = läs(text)
    bank = läs(text)
    q = {t['id']: t for t in bank if t['omr'] == 'deriverbarhet'}
    if all(q[i]['traningsniva'] == 2 for i in NIVÅ2):
        assert all(next(a for a in q[i]['alternativ'] if a['ratt'])['kommentar'] == k for i, k in RÄTT.items())
        return
    ändra(q)
    antal = 0
    for gammal, ny in zip(original, bank):
        if gammal == ny:
            continue
        assert gammal['id'] == ny['id'] and gammal['omr'] == 'deriverbarhet'
        rad = text.index('"id": "' + gammal['id'] + '"')
        start = text.rindex('{', 0, rad)
        indrag = text[text.rindex('\n', 0, start)+1:start]
        obj, slut = json.JSONDecoder().raw_decode(text, start)
        assert obj == gammal and not indrag.strip()
        text = text[:start] + formatera(ny, indrag) + text[slut:]
        antal += 1
    assert antal == 39 and läs(text) == bank
    print(antal, 'uppgifter')
    if '--skriv' in sys.argv:
        with FIL.open('w', encoding='utf-8', newline='') as f:
            f.write(text)


if __name__ == '__main__':
    kör()
