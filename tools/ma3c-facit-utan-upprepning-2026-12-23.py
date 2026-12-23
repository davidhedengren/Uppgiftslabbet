# Omgång 62: facit där stycket sade samma sak som rubriken, rubriker med tal i ord ("vid ett"),
# matematik som löptext och arean betecknad K i stället för T. Mest Ma3c nivå 3.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

T = ''  # strykning
# (kurs, kort): [(gammalt, nytt), …]. Texten gäller facit i kortet och i dess delar.
BYT = {
'ma1': {
 '0.521': [('Dividera med 60:', T)], '0.523': [('Dividera med 24:', T)],
 '0.729': [(' De två första värdesiffrorna är 4 och 5.', T)],
 '1.113': [('Fyran multiplicerar både \\(x\\) och −3.', T)],
 '1.1363': [('\\(x\\) är hela vägen i km.', T)], '1.1529': [('\\(x\\) är Livs ålder.', T)],
 '2.259': [('Startvärdet är 72 liter och ökningen 6,5 liter per minut.', T)],
 '2.658': [(' Både 1 och 4 uppkommer två gånger men räknas bara en gång var.', T)],
},
'mato2': {
 '1.539': [('\\(105^\\circ\\) ligger i andra kvadranten, så svaret ska bli negativt.', 'Där är cosinus negativ, så svaret ska bli negativt.')],
},
'mato1': {
 '1.950': [('Indata till \\(f\\) måste ligga mellan 0 och 4. Därför', 'Därför'),
           ('Översätt definitionsmängden till g', '\\(g\\) har samma värdemängd som \\(f\\)'),
           ('g använder samma värden på \\(f\\), men vid förskjutna \\(t\\)-värden. Värdemängden är alltså fortfarande från −1 till 8.', '\\(g\\) antar samma värden som \\(f\\), men för andra \\(t\\). Värdemängden är därför från −1 till 8.')],
 '1.953': [('Multiplikation med −2 vänder storleksordningen. Det', 'Det')],
 '1.954': [('Tabellen kontrollerar bara fyra indata. Utanför dem kan en annan funktion ge andra värden.', 'För andra \\(x\\) kan en annan funktion ge andra värden.')],
 '1.956': [('Kravet på arean ger', T), ('Produkten är noll eller negativ mellan rötterna. Alla dessa sidlängder är positiva och mindre än 20.', 'Nollställena är 8 och 12. Alla sidlängder däremellan är positiva och mindre än 20.')],
 '1.957': [(' De udda potenserna tar ut varandra.', T), ('För att summan alltid ska vara 8 måste \\(a=0\\).', 'Då måste \\(a=0\\).')],
 '1.961': [('Uttrycket under roten måste vara positivt. Noll går inte eftersom', 'Noll går inte, eftersom')],
 '1.963': [('Exakt en gemensam punkt kräver en dubbelrot. Diskriminanten ska därför vara noll.', 'Vid en dubbelrot är diskriminanten noll.')],
 '1.964': [('Kvadrera och lös ekvationen.', T)],
 '2.1201': [('Båda logaritmerna kräver positiva argument. Därför måste \\(x\\) vara större än 1.', '\\(x-1\\gt0\\) och \\(x+1\\gt0\\) ger \\(x\\gt1\\).'), ('Endast 3 uppfyller villkoret \\(x\\gt1\\).', 'Bara \\(x=3\\) uppfyller villkoret.')],
 '2.1202': [('Logaritmskillnaden beskriver kvoten mellan sidlängderna.', T)],
 '2.1203': [('Skriv vänsterledet som \\(\\ln(x^2)\\).', T), ('Välj talet mellan fyra och tjugofem', 'Välj talet mellan 4 och 25'), ('\\(x\\) är positivt och ligger mellan 4 och 25, alltså \\(x=10\\).', '\\(x\\) är positivt, alltså \\(x=10\\).')],
 '2.1206': [(' Termerna med \\(a\\) tar ut varandra.', T)],
 '2.1210': [('från fem till nio', 'från 5 till 9')],
 '2.1211': [('Använd mätningen för att bestämma \\(k\\).', 'Sätt in \\(t=4\\) och \\(T=50\\).'), ('Vid 25 grader återstår', 'Vid 25 °C återstår'), ('Vid 25 °C är temperaturskillnaden mot rummet 5 °C.', 'Skillnaden mot rummet är då 5 °C. Från början var den 60 °C.'), ('Logaritmera och sätt in \\(k\\).', 'Sätt in värdet på \\(k\\).')],
 '2.1212': [('Dividera båda leden med 100e⁰·¹⁰ᵗ.', 'Dividera båda leden med \\(100e^{0{,}10t}\\).'), ('Logaritmen gör tiden till en faktor', 'Logaritmera och lös ut tiden'), ('Logaritmera för att få tiden.', T)],
 '2.1214': [('Båda talen är positiva, så \\(b=2\\) och \\(a=6\\).', 'Det ger \\(b=2\\) och \\(a=6\\).')],
 '2.1215': [('I den första ekvationen räcker det att \\(x^2\\) är positivt. Både', 'Både'), ('I den andra måste \\(x\\) vara positivt redan för att \\(\\ln x\\) ska finnas. Därför', 'Annars finns inte \\(\\ln x\\). Därför')],
 '2.1216': [('Eftersom ln är växande', 'Eftersom \\(\\ln x\\) är växande')],
 '2.1217': [(' Bryt ut \\(\\ln x\\).', T)],
 '2.1220': [('Argumenten är positiva. Lika logaritmer ger lika kvoter.', 'Sätt kvoterna lika och multiplicera med \\(x(x-2)\\).'), ('Kontroll: talen är då 1, 3 och 9, med samma faktor 3 mellan intilliggande tal.', 'Talen är då 1, 3 och 9, och varje tal är 3 gånger det förra.')],
 '2.1221': [('Funktionsvärdet vid ett', 'Funktionsvärdet för \\(x=1\\)'), ('Derivatan vid ett', 'Derivatan för \\(x=1\\)')],
 '2.1222': [(' Jämför de två lutningarna genom att bilda en kvot.', T), ('när basen är fyra', 'när basen är 4')],
 '2.1223': [('Skriv termerna som potenser och derivera.', 'Skriv först termerna som potenser.')],
 '2.1224': [('Sätt in \\(x=2\\) och lös villkoret.', T)],
 '2.1225': [('Skriv \\(x\\sqrt{x}\\) som \\(x^{3/2}\\) och derivera.', 'Här är \\(x\\sqrt{x}=x^{3/2}\\).'), ('Multiplicera nollställesekvationen med den positiva roten', 'Sätt derivatan lika med 0 och multiplicera bort roten'), ('Sätt derivatan till noll. Eftersom', 'Eftersom')],
 '2.1227': [('Punkten är (a, \\(\\sqrt{a}\\)), och', 'Punkten är \\((a,\\,\\sqrt{a})\\), och'), ('Samma lutning fås från tangentens två punkter (−9, 0) och (a, \\(\\sqrt{a}\\)).', 'Tangenten går genom \\((-9,\\,0)\\) och \\((a,\\,\\sqrt{a})\\).')],
 '2.1229': [('andraderivatans värde vid ett', 'andraderivatans värde för \\(x=1\\)')],
 '2.1231': [('Bestäm tiden då vagnen är vid tio meter', 'Bestäm tiden då \\(s=10\\)'), ('Bestäm först när vagnen är vid 10 m.', T), ('Hastigheten är lägets derivata. Skriv', 'Skriv'), ('Beräkna hastigheten vid den funna tiden', 'Beräkna hastigheten för \\(t=8\\)'), ('Beräkna hastigheten vid \\(t=8\\).', T)],
 '2.1232': [('Sätt derivatan lika med sekantens lutning.', T)],
 '2.1235': [('De två lutningarna ger', T)],
 '2.1236': [('Skriv derivatan med en positiv nämnare', 'Derivera och samla till ett bråk med positiv nämnare'), ('Derivera och samla uttrycket över en positiv nämnare.', T), ('från minus till plus vid ett', 'från minus till plus vid \\(x=1\\)')],
 '2.1237': [('Derivatan är positiv eftersom båda termerna är positiva.', T)],
 '2.1238': [('Samla derivatan till ett bråk', 'Derivera och samla till ett bråk'), ('Derivera och samla termerna.', T), ('minimivärdet lika med fyra', 'minimivärdet lika med 4'), ('Använd det givna minimivärdet.', T)],
 '2.1240': [('Punkten är (a, \\(\\dfrac{1}{a}\\)) och', 'Punkten är \\(\\left(a,\\,\\dfrac{1}{a}\\right)\\) och'), ('Parametern försvinner: arean är samma för varje positivt \\(a\\).', '\\(a\\) försvinner, så arean är lika stor var på kurvan punkten än ligger.')],
 '2.1241': [('Anpassa ändringen till tio minuter', 'Anpassa ändringen till 10 minuter')],
 '2.1242': [('lika långt från år fem', 'lika långt från \\(t=5\\)'), ('Använd värdena på var sin sida om \\(t=5\\).', T), ('befolkningen vid år fem', 'befolkningen vid \\(t=5\\)')],
 '2.1243': [(' Sätt den lika med 21.', T)],
 '2.1244': [('Bestäm \\(b\\) som är lutningen vid noll', 'Bestäm \\(b\\), som är lutningen för \\(x=0\\)')],
 '2.1245': [('ökningen under tio minuter', 'ökningen under 10 minuter')],
 '2.1248': [('Den symmetriska kvoten blir noll eftersom grafen har samma höjd lika långt till vänster och höger.', 'Grafen har samma höjd lika långt till vänster och höger om \\(x=2\\).')],
 '2.1249': [('ligger kurvan fortfarande ovanför linjen', 'ligger kurvan ovanför linjen'), ('Kurvan behöver därför mer tid för att nå 25 °C. Tangentens', 'Tangentens')],
 '2.1250': [('Hastigheterna är s′ₐ(t) = 4t och s′ᵦ(t) = 8.', 'Hastigheterna är \\(s_A\'(t)=4t\\) och \\(s_B\'(t)=8\\).'), ('A ökar avståndet till B med skillnaden mellan hastigheterna: 16−8 = 8 m/s.', 'Skillnaden är 16 − 8 = 8 m/s.')],
 '2.1251': [('med lutningen vid femtio', 'med lutningen för \\(x=50\\)'), ('Skillnaden mellan exakt ökning och uppskattning är 520−500 = 20 kr.', 'Skillnaden är 520 − 500 = 20 kr.')],
 '2.1254': [('Lika snabb ökning betyder lika derivator, inte lika antal bakterier.', 'Det är alltså inte antalen som ska vara lika.'), ('Ta naturliga logaritmen och lös ut tiden.', T)],
 '2.1256': [('Beräkna förbrukningen per kilometer', 'Tangentens lutning är förbrukningen per kilometer'), ('Tangentens lutning är förbrukningen per kilometer.', T), ('under tjugo minuter', 'under 20 minuter')],
 '2.1258': [('Funktionen fortsätter alltså att växa genom punkten. Tangenten', 'Tangenten')],
 '3.1206': [('0&lt;x&lt;2', '0\\lt x\\lt2'), ('2x-6&lt;0', '2x-6\\lt0')],
 '3.1215': [('Primitiva funktioner till samma funktion har lika derivator. Derivera efter att ha utvecklat kuben.', 'Utveckla kuben och derivera.'), (' Därför måste \\(x\\)-termerna och konstanttermerna stämma var för sig.', T)],
 '3.1216': [('med värdet vid noll', 'med villkoret \\(F(0)=2\\)'), ('Villkoret \\(F(0)=2\\) ger konstanten 2.', 'Insättning ger konstanten 2.'), ('med värdet vid ett', 'med villkoret \\(G(1)=5\\)'), ('För \\(G\\) använder vi värdet vid \\(x=1\\).', T), ('De \\(x\\)-beroende termerna är samma. Därför är skillnaden överallt 2−6 = −4, även vid \\(x=3\\).', 'Skillnaden är därför 2 − 6 = −4 för alla \\(x\\), även för \\(x=3\\).')],
 '3.1217': [('Utveckla kvadraten och dela varje term med \\(x^2\\).', T), ('Integrera term för term. När', 'När')],
 '3.1218': [('Utveckla täljaren och skriv roten som', 'Skriv roten som'), ('Integrera potenserna med halvheltalsexponenter', 'Integrera term för term'), ('Derivering av de tre termerna ger tillbaka', 'Derivering ger')],
 '3.1219': [('Matcha rottermens och bråktermens koefficienter', 'Jämför koefficienterna med dem i \\(f(x)\\)'), ('Jämför koefficienterna med \\(f(x)\\).', T)],
 '3.1220': [('Utveckla kvadraten av exponentialuttrycket', 'Utveckla kvadraten'), ('Utveckla kvadraten. Produkten', 'Produkten'), ('i \\(F\\); den får inte försvinna.', 'i \\(F\\).')],
 '3.1223': [('Konstanten \\(C\\) försvinner i skillnaden. ', T)],
 '3.1224': [('Derivera \\(G\\) och sätt in \\(x=1\\).', T), ('Derivera den sammansatta funktionen \\(G\\)', 'Derivera \\(G\\) och sätt in \\(x=1\\)')],
 '3.1227': [('Betrakta skillnaden \\(H(x)=F(x)-G(x)\\).', 'Låt \\(H(x)=F(x)-G(x)\\).'), ('Lika värden vid ett bestämmer', 'Lika värden för \\(x=1\\) bestämmer'), ('Beräkna skillnaden vid tre', 'Beräkna skillnaden för \\(x=3\\)'), ('Vid \\(x=3\\) blir skillnaden', T)],
 '3.1229': [('Multiplicera in båda termerna och samla dem med samma exponent.', 'Samla sedan termer med samma exponent.'), ('Kontroll: derivatorna är', 'Derivatorna är')],
 '3.1230': [('Jämför koefficienterna efter att konstanten försvunnit', 'Jämför koefficienterna framför \\(x^3\\)')],
 '3.1231': [('Beräkna värdena vid de två angivna \\(x\\)-koordinaterna.', T), (' längdenheter i höjdled', T)],
 '3.1233': [('Derivatan till g är', 'Derivatan till \\(g\\) är'), ('g har horisontell tangent där', '\\(g\\) har horisontell tangent där'), ('mellan (4, 2) och (5, 0)', 'mellan \\((4,\\,2)\\) och \\((5,\\,0)\\)')],
 '3.1234': [('minimum till h:s maximum', 'minimum till \\(h\\):s maximum')],
 '3.1237': [('ligger blå graf över orange:', 'ligger den blå grafen över den orange:'), ('ligger den blå under den orange:', 'ligger den blå grafen under den orange:')],
 '3.1238': [('planar ut uppåt', 'planar ut')],
 '3.1240': [('Punkterna ger lutningen \\(\\frac{8}{4}=2\\)', 'Bestäm linjens lutning ur de två punkterna')],
 '3.1244': [('genom punkten (2, 4)', 'genom punkten \\((2,\\,4)\\)'), ('Punkten är (2, 4), så tangentens ekvation är', 'Enpunktsformeln ger'), ('Utveckla parentesen: \\(y=3x-2\\).', 'Det ger \\(y=3x-2\\).')],
 '4.533': [(' Sinussatsen ger sidan AC.', T), ('\\[K', '\\[T')],
 '4.534': [('Uttryck \\(b\\) med hjälp av \\(a\\) och vinklarna', 'Uttryck \\(b\\) med \\(a\\) och använd att summan är 20'), (' Använd summan \\(a+b=20\\).', T), ('Använd att de två sidorna tillsammans är 20', 'Dividera med parentesen'), ('Dividera med parentesen för att få \\(a\\). Båda sidlängderna blir positiva.', T)],
 '4.535': [('Den längsta sidan ligger mitt emot 75°. Sidorna', 'Här är den 75°. Sidorna'), ('I beräkningen behålls \\(k\\) utan mellanavrundning.', 'Avrunda inte \\(k\\) i förväg.')],
 '4.537': [(' Detta värde får vara högst 1.', T), (', så triangeln är inte hopfallen.', '.')],
 '4.538': [('K_{\\max}', 'T_{\\max}')],
 '4.539': [('Bestäm \\(x\\) och använd vinkeln mellan de lika sidorna.', 'Använd areasatsen med de två lika sidorna.'), ('\\[K=', '\\[T=')],
 '4.541': [('Först är \\(C=40^\\circ\\).', 'Vinkeln C är 40°.'), ('Använd sinussatsen till bisektrisens längd', 'Sinussatsen i triangeln ACD ger bisektrisens längd'), ('Använd sinussatsen i den mindre triangeln.', T)],
 '4.542': [('Sin B är som störst 1, vid \\(B=90^\\circ\\). Då blir \\(C=60^\\circ\\), vilket är en möjlig triangel. Största \\(b\\) är alltså 20 cm.', 'Då är \\(\\sin B=1\\) och \\(C=60^\\circ\\), så triangeln är möjlig. Största \\(b\\) är 20 cm.')],
 '4.543': [('Räknarens spetsiga vinkel ska ersättas med dess supplementvinkel eftersom B är trubbig.', 'Räknaren ger den spetsiga vinkeln. Den trubbiga är 180° minus den.')],
 '4.544': [('Den återstående vinkeln är \\(C=180^\\circ-50^\\circ-B\\).', T)],
 '4.547': [('Sinussatsen ger ett samband mellan de två uttrycken.', T), ('(\\(x+2\\))\\(\\sin80^\\circ=x\\)', '\\((x+2)\\sin80^\\circ=x\\)'), ('Samla \\(x\\)-termerna och lös ut \\(x\\).', T)],
 '4.548': [('Sinussatsen uttrycker de två övriga sidorna med \\(a\\).', 'Använd sinussatsen två gånger.'), ('Sätt in dem i areasatsen \\(K=bc\\) \\(\\dfrac{\\sin A}{2}\\) och förenkla.', 'Areasatsen är \\(T=\\dfrac{bc\\sin A}{2}\\).'), ('Lös ut \\(a^2\\) och ta den positiva roten eftersom \\(a\\) är en längd.', 'Lös först ut \\(a^2\\).')],
 '4.549': [('Cosinussatsen ger en ekvation för \\(x\\).', T)],
 '4.550': [('Sätt in de två siduttrycken och den trubbiga vinkeln i cosinussatsen.', T)],
 '4.551': [('Bestäm vinkeln A mellan sidorna 5 och 7 cm.', 'Kalla vinkeln A.'), ('\\[K=\\frac{5', '\\[T=\\frac{5'), ('\\[K=\\frac{35}', '\\[T=\\frac{35}'), ('\\[K=10', '\\[T=10'), ('A är cirka 81,79°. Använd sedan areasatsen', 'Använd areasatsen'), ('Beräkna arean utan att avrunda vinkeln i förtid', 'Beräkna arean'), ('Trigonometriska ettan ger \\(\\sin A=\\sqrt{1-\\cos^2A}\\)', 'Beräkna arean'),
           ('2\\cdot5\\cdot7}=\\frac17\\]', '2\\cdot5\\cdot7}=\\frac17\\]\\[A=\\cos^{-1}\\left(\\frac17\\right)\\approx81{,}79^\\circ\\]'),
           ('\\[T=\\frac{35}{2}\\sqrt{1-\\left(\\frac17\\right)^2}\\]\\[T=10\\sqrt3\\approx17{,}32\\]', '\\[T=\\frac{35\\sin81{,}79^\\circ}{2}\\approx17{,}32\\]')],
 '4.552': [('I hela triangeln ger cosinussatsen vinkeln vid A.', 'Använd cosinussatsen i hela triangeln.')],
 '4.554': [('20 minuter är \\(\\frac{1}{3}\\) timme. Båtarna', 'Båtarna'), ('Använd dessa sträckor och vinkeln mellan dem. Låt', 'Låt'), (' Hastigheterna får inte sättas in som om de vore sidlängder.', T)],
 '4.555': [('Därför är \\(h=7{,}2\\sin C\\). Använd oavrundad vinkel.', 'Ekvationen ger \\(h=7{,}2\\sin C\\).'), (', där \\(\\sin C=\\sqrt{1-\\cos^2C}\\).', '.'),
           ('2\\cdot8\\cdot9}=\\frac{45}{144}\\]', '2\\cdot8\\cdot9}=\\frac{45}{144}\\]\\[C=\\cos^{-1}\\left(\\frac{45}{144}\\right)\\approx71{,}79^\\circ\\]'),
           ('\\[h=7{,}2\\sqrt{1-\\left(\\frac{45}{144}\\right)^2}\\approx6{,}84', '\\[h=7{,}2\\sin71{,}79^\\circ\\approx6{,}84'), ('Här är \\(h\\) mastens höjd i meter. Ekvationen', 'Ekvationen'), ('Skriv triangelns area på två sätt</p><div', 'Skriv triangelns area på två sätt</p><p>Låt \\(h\\) vara mastens höjd i meter.</p><div')],
 '4.556': [('Frågan gäller ökningen, så dra bort den ursprungliga längden 6 cm.', 'Frågan gäller hur mycket sidan ska förlängas.')],
 '4.557': [('Samma diagonal ingår i triangeln ADC. Där ger cosinussatsen', 'Cosinussatsen ger')],
 '4.558': [('Areasatsen bestämmer först \\(x^2\\).', 'Använd areasatsen.')],
 '4.559': [('Bestäm \\(\\cos B\\) i hela triangeln.', 'Använd cosinussatsen i hela triangeln.'), ('Ta den positiva roten utan att mellanavrunda BD.', T)],
 '4.560': [('96 °', '96°')],
 '4.561': [('Största vinkeln ligger mitt emot längsta sidan, \\(x+2\\). Cosinussatsen', 'Den är \\(x+2\\). Cosinussatsen')],
 '4.562': [('Diagonalerna halverar varandra, så delarna från O är', 'Delarna från O är'), ('Den längsta sidan ligger mitt emot den trubbiga vinkeln 120°, inte mot 60°.', 'Den trubbiga vinkeln mellan diagonalerna är 180° − 60° = 120°.'), ('\\[s=\\sqrt{109}', '\\[a=\\sqrt{109}')],
 '4.565': [('Beräkna avståndet i varje läge med cosinussatsen.', 'Använd cosinussatsen i varje läge.')],
 '4.566': [('I den räta triangeln ACH', 'I triangeln ACH')],
},
}
TOM = re.compile(r'<p>\s*</p>')


def byt(s, par, traff):
    for i, (a, b) in enumerate(par):
        if a in s and not (b and a in b and b in s):
            # En strykning gäller aldrig rubriken: den ska stå kvar.
            if b == '' and ('<p>' + a) in s:
                s = s.replace('<p>' + a, '<p>')
            else:
                s = s.replace(a, b)
            traff.add(i)
    return re.sub(r'<p>\s+', '<p>', TOM.sub('', s))


def main(skriv, visa):
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q, traff = k.kopia(uid), set()
            fore = q['s']
            q['s'] = byt(fore, par, traff)
            for d in q.get('spelDelar') or []:
                if isinstance(d.get('s'), str):
                    d['s'] = byt(d['s'], par, set())
            if visa:
                for i, (a, b) in enumerate(par):
                    if i not in traff:
                        print('SAKNAS', kurs, uid, a)
            if q['s'] != fore:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv, '--visa' in sys.argv)
