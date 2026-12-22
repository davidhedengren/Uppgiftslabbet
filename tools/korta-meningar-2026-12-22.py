"""Omgång 28 (kvalitetslyftet fas 5, 2026-12-22): långa meningar i frågorna delas.

Frågor med 28-37 ord i en mening får två eller tre meningar. Samma byte görs i kortet, i
spelIntro och i delfrågorna. Dessutom: "tillryggalagd" blir vardagligt, åtta Fy1-kort säger
spännkraft hela vägen, två frågor (3.4, 3.10) hade trasiga stycken i d) och fem Ma3c/Ma4-kort
bad om en annan avrundning än den i facit.

    python -X utf8 tools/korta-meningar-2026-12-22.py [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

TVÅ = 'Från {k} går två snören, över var sin trissa vid bordets kanter. I det vänstra snöret hänger en {v} och i det högra en {h}'

BYTEN = {
    'fy1': {
        '3.4': [('<li>Svaret i</p><p>c) är mindre än svaret i a). Förklara varför.</li>',
                 '<li>Svaret i c) är mindre än svaret i a). Förklara varför.</li>')],
        '3.10': [('<li>Jämför svaret i</p><p>c) med', '<li>Jämför svaret i c) med'),
                 ('Hur lång sträcka tillryggalägger motorcykeln under tiden?', 'Hur långt hinner motorcykeln under tiden?')],
        '3.17': [('Under den sista sekunden av fallet tillryggalägger det 40 % av hela fallsträckan.',
                  'Under den sista sekunden faller det 40 % av hela fallsträckan.')],
        '3.32': [('En cyklist startar från stillastående, accelererar med konstant acceleration i 6 s upp till 8,0 m/s, håller sedan farten i 10 s och bromsar därefter med konstant acceleration till stillastående på 4 s.',
                  'En cyklist startar från stillastående och når farten 8,0 m/s på 6 s. Cyklisten håller sedan farten i 10 s och bromsar därefter till stillastående på 4 s. Accelerationen är konstant både när farten ökar och när den minskar.')],
        '3.68': [('En hiss startar från stillastående, accelererar med 0,70 m/s² tills den når 2,6 m/s, håller den farten i 5,0 s och bromsar sedan till stillastående med retardationen 0,70 m/s².',
                  'En hiss startar från stillastående och accelererar med 0,70 m/s² tills farten är 2,6 m/s. Den håller farten i 5,0 s och bromsar sedan till stillastående med retardationen 0,70 m/s².')],
        '3.95': [('Två tåg befinner sig 60 km från varandra på parallella raka spår och kör mot varandra med 90 km/h vardera. I samma ögonblick startar en fluga från det ena tågets front och flyger med 120 km/h fram och tillbaka mellan tågen tills fronterna är i höjd med varandra.',
                  'Två tåg är 60 km från varandra på parallella raka spår och kör mot varandra med 90 km/h vardera. I samma ögonblick startar en fluga från det ena tågets front. Den flyger med 120 km/h fram och tillbaka mellan tågen tills fronterna är i höjd med varandra.')],
        '3.230': [('Ta fram ett generellt uttryck för det försprång \\(h\\) som krävs på en bana med längden \\(L\\), när den snabbare löparen har farten \\(v_A\\) och den långsammare \\(v_B\\).',
                   'Banan har i stället längden \\(L\\). Den snabbare löparen har farten \\(v_A\\) och den långsammare \\(v_B\\). Ta fram ett uttryck för försprånget \\(h\\) som krävs.')],
        '3.243': [('Bestäm tillryggalagda sträckan under 0–7 s.', 'Hur lång sträcka rör sig kroppen totalt under 0–7 s?')],
        '3.389': [('Vid \\(t=0\\) passerar en partikel A med 4,0 m/s och accelerationen 0,75 m/s² mot B, och en annan passerar B med konstant 5,0 m/s mot A.',
                   'Vid \\(t=0\\) passerar en partikel punkten A med farten 4,0 m/s mot B. Den har accelerationen 0,75 m/s² mot B. Samtidigt passerar en annan partikel punkten B med den konstanta farten 5,0 m/s mot A.')],
        '3.402': [('Hur lång sträcka har bollen tillryggalagt efter 2,00 s?', 'Hur lång sträcka har bollen rört sig efter 2,00 s?')],
        '3.738': [('Den har accelerationen 1,5 m/s² uppåt i 2,0 s, rör sig sedan med konstant fart i 5,0 s och bromsar till slut med 1,5 m/s² i 2,0 s.',
                   'Den har accelerationen 1,5 m/s² uppåt i 2,0 s och rör sig sedan med konstant fart i 5,0 s. Till slut bromsar den med 1,5 m/s² i 2,0 s.')],
        '3.743': [('En cyklist åker rakt österut med 6,0 m/s i 20 s, står still i 10 s och cyklar sedan tillbaka västerut med 4,0 m/s i 15 s.',
                   'En cyklist åker rakt österut med 6,0 m/s i 20 s och står sedan still i 10 s. Därefter går färden tillbaka västerut med 4,0 m/s i 15 s.')],
        '4.252': [('En besman är en gammal våg: en balk som hänger i en fast punkt, med lastkroken 5,0 cm åt ena hållet och en motvikt med massan 2,0 kg som kan skjutas längs den andra armen. Den armen är 60 cm lång.',
                   'En besman är en gammal våg. Den består av en balk som hänger i en fast punkt. Lastkroken sitter 5,0 cm från punkten på den ena sidan. På den andra sidan är armen 60 cm lång, och längs den kan man skjuta en motvikt med massan 2,0 kg.')],
        '4.644': [('Hissen har konstant acceleration från stillastående till 10,0 m/s uppåt på 4,0 s, åker med konstant fart och bromsar sedan med konstant acceleration till stillastående på 3,0 s.',
                   'Hissen startar från stillastående och når farten 10,0 m/s uppåt på 4,0 s. Den åker sedan med konstant fart och bromsar till slut till stillastående på 3,0 s. Accelerationen är konstant både under starten och under bromsningen.')],
        '4.657': [('Kula A med massan 0,50 kg glider nedför ett friktionsfritt plan med lutningen 37° och drar via en trissa kula B med massan 0,20 kg längs ett horisontellt, strävt underlag.',
                   'Kula A med massan 0,50 kg glider nedför ett friktionsfritt plan med lutningen 37°. Via ett snöre över en trissa drar den kula B längs ett horisontellt, strävt underlag. Kula B har massan 0,20 kg.')],
        '4.664': [('En kula A med massan 2,0 kg hänger över takkanten och är via en trissa förbunden med en låda B med massan 3,0 kg på det horisontella taket, 4,0 m från trissan. De första 2,5 m är friktionsfria, därefter är glidfriktionstalet 0,75.',
                   'En kula A med massan 2,0 kg hänger över kanten på ett horisontellt tak. Ett snöre går från kulan över en trissa till en låda B, som står på taket 4,0 m från trissan. Lådan har massan 3,0 kg. De första 2,5 m är friktionsfria, därefter är glidfriktionstalet 0,75.')],
        '4.667': [('En vikt A med massan 5,0 kg hänger över takkanten och är via en trissa förbunden med en låda B med massan 7,5 kg på det horisontella taket.',
                   'En vikt A med massan 5,0 kg hänger över kanten på ett horisontellt tak. Ett snöre går från vikten över en trissa till en låda B, som står på taket. Lådan har massan 7,5 kg.')],
        '4.712': [('En låda med massan 3,0 kg på ett friktionsfritt underlag påverkas av \\(F_1=9{,}0\\) N åt höger och en kraft \\(F_2\\) som kan vara riktad åt höger eller vänster.',
                   'En låda med massan 3,0 kg står på ett friktionsfritt underlag. Den påverkas av kraften \\(F_1=9{,}0\\) N åt höger och av en kraft \\(F_2\\), som kan vara riktad åt höger eller vänster.')],
        '4.987': [('Ett snöre går från klossen över en trissa vid bordskanten till en hängande kloss med massan 1,0 kg, och under den hänger ytterligare en kloss med massan 3,0 kg.',
                   'Ett snöre går från klossen över en trissa vid bordskanten till en hängande kloss med massan 1,0 kg. Under den hänger ytterligare en kloss, med massan 3,0 kg.')],
        '4.990': [('Ett snöre går från klossen över en trissa vid bordskanten till en hängande kloss med massan 3,0 kg, och under den hänger ytterligare en kloss med massan 2,0 kg.',
                   'Ett snöre går från klossen över en trissa vid bordskanten till en hängande kloss med massan 3,0 kg. Under den hänger ytterligare en kloss, med massan 2,0 kg.')],
        '4.992': [('Från klossen går ett snöre över en trissa vid vänstra bordskanten till en hängande kloss med massan 1,0 kg och ett annat snöre över en trissa vid högra kanten till en hängande kloss med massan 3,0 kg.',
                   TVÅ.format(k='klossen', v='kloss med massan 1,0 kg', h='kloss med massan 3,0 kg') + '.')],
        '4.993': [('Från klossen går ett snöre över en trissa vid vänstra bordskanten till en hängande kloss med massan 2,0 kg och ett annat snöre över en trissa vid högra kanten till en hängande kloss med massan 3,0 kg.',
                   TVÅ.format(k='klossen', v='kloss med massan 2,0 kg', h='kloss med massan 3,0 kg') + '.')],
        '4.1002': [('Från lådan går ett snöre över en trissa vid vänstra bordskanten till en hängande vikt med massan 2,0 kg och ett annat snöre över en trissa vid högra kanten till en hängande vikt med massan \\(M\\).',
                    TVÅ.format(k='lådan', v='vikt med massan 2,0 kg', h='vikt med massan \\(M\\)') + '.')],
        '4.1357': [('Figuren visar fyra situationer: A en bok på ett bord, B en boll som flyger genom luften, C en lampa som hänger i en sladd och D en ballong som svävar i ett snöre.',
                    'Figuren visar fyra föremål. A är en bok på ett bord och B en boll som flyger genom luften. C är en lampa som hänger i en sladd och D en ballong som svävar i ett snöre.')],
        '5.15': [('En vagn med massan 2,5 kg rullar åt höger med farten 4,0 m/s och kör ikapp en vagn med massan 4,0 kg som rullar åt höger med farten 1,8 m/s.',
                  'En vagn med massan 2,5 kg rullar åt höger med farten 4,0 m/s. Den kör ikapp en vagn med massan 4,0 kg, som rullar åt höger med farten 1,8 m/s.')],
        '5.22': [('där luftens densitet ρ = 1,29 kg/m³, A är den cirkelyta som rotorbladen sveper över och v är vindens fart.',
                  'där \\(v\\) är vindens fart och \\(A\\) är den cirkelyta som rotorbladen sveper över. Luftens densitet är \\(\\rho=1{,}29\\) kg/m³.')],
        '5.34': [('En vagn med massan 1,5 kg rullar åt höger med farten 0,90 m/s mot en vagn med massan 4,0 kg som rullar åt vänster med farten 0,40 m/s.',
                  'En vagn med massan 1,5 kg rullar åt höger med farten 0,90 m/s. Den möter en vagn med massan 4,0 kg, som rullar åt vänster med farten 0,40 m/s.')],
        '5.80': [('En gevärskula med massan 15 g flyger horisontellt med farten 320 m/s och fastnar i ett träblock med massan 1,5 kg som ligger stilla på ett bord.',
                  'En gevärskula med massan 15 g flyger horisontellt med farten 320 m/s. Den fastnar i ett träblock med massan 1,5 kg, som ligger stilla på ett bord.')],
        '5.89': [('Vagn A med massan 2,0 kg rullar åt höger med farten 4,0 m/s mot vagn B med massan 3,0 kg, som rullar åt vänster med farten 1,0 m/s.',
                  'Vagn A har massan 2,0 kg och rullar åt höger med farten 4,0 m/s. Vagn B har massan 3,0 kg och rullar åt vänster med farten 1,0 m/s. Vagnarna stöter ihop.')],
        '5.118': [('En järnvägsvagn med massan 40 000 kg rullar åt höger med farten 1,50 m/s och kopplas ihop med en vagn som har massan 20 000 kg och står stilla.',
                   'En järnvägsvagn med massan 40 000 kg rullar åt höger med farten 1,50 m/s. Den kopplas ihop med en stillastående vagn med massan 20 000 kg.')],
        '5.363': [('Efter en krock rullar vagn A, som har massan 2,0 kg, med farten 1,0 m/s och vagn B, som har massan 1,0 kg, med farten 4,0 m/s.',
                   'Två vagnar har krockat. Vagn A har massan 2,0 kg och rullar med farten 1,0 m/s efter krocken. Vagn B har massan 1,0 kg och rullar med farten 4,0 m/s.')],
        '5.401': [('En tågvagn med massan 92 ton rullar med farten 1,3 m/s och kopplas ihop med en tågvagn som har massan 65 ton och rullar åt samma håll med farten 0,80 m/s.',
                   'En tågvagn med massan 92 ton rullar med farten 1,3 m/s. Den kopplas ihop med en tågvagn med massan 65 ton, som rullar åt samma håll med farten 0,80 m/s.')],
        '5.461': [('En gevärskula med massan 12,0 g flyger horisontellt med farten 380 m/s och fastnar i en träkloss som har massan 6,00 kg och hänger stilla i ett rep.',
                   'En gevärskula med massan 12,0 g flyger horisontellt med farten 380 m/s. Den fastnar i en träkloss med massan 6,00 kg, som hänger stilla i ett rep.')],
        '5.488': [('En person med massan 80,0 kg hoppar ner från en 60,0 cm hög pall och landar med raka ben, så att tyngdpunkten bara sjunker 1,5 cm innan personen står still.',
                   'En person med massan 80,0 kg hoppar ner från en 60,0 cm hög pall och landar med raka ben. Tyngdpunkten sjunker bara 1,5 cm innan personen står still.'),
                  ('En person med massan 80,0 kg hoppar ner från en 60,0 cm hög pall och böjer knäna vid landningen, så att tyngdpunkten sjunker 30,0 cm innan personen står still.',
                   'En person med massan 80,0 kg hoppar ner från en 60,0 cm hög pall och böjer knäna vid landningen. Tyngdpunkten sjunker 30,0 cm innan personen står still.')],
        '8.291': [('På vägen från A till B passerar du ett batteri på 12 V från minus till plus, sedan ett spänningsfall på 3 V och sist ett batteri på 5 V från plus till minus.',
                   'På vägen från A till B passerar du först ett batteri på 12 V, från minus till plus. Sedan kommer ett spänningsfall på 3 V. Sist passerar du ett batteri på 5 V, från plus till minus.')],
        '9.401': [('klyver uran-235 till Ba-141 och Kr-92 samt 3 neutroner.', 'klyver uran-235 till Ba-141, Kr-92 och 3 neutroner.')],
        '9.402': [('klyver uran-235 till Sb-133 och Nb-98 samt x neutroner.', 'klyver uran-235 till Sb-133, Nb-98 och x neutroner.')],
    },
    'fy2': {
        '1.42': [('Den måste passera över ett 4,0 m högt hinder som står 12,0 m bort och sedan landa i en zon som börjar 24,0 m och slutar 28,0 m från kastpunkten.',
                  'Den måste passera över ett 4,0 m högt hinder som står 12,0 m bort. Sedan ska den landa i en zon mellan 24,0 m och 28,0 m från kastpunkten.')],
        '2.161': [('Avstånden från högtalarna är 2,25 m och 3,75 m till P samt 1,25 m och 3,25 m till Q.',
                   'Till P är avstånden från högtalarna 2,25 m och 3,75 m. Till Q är de 1,25 m och 3,25 m.')],
        '4.366': [('En atom sänder ut ljus med våglängden 520 nm vid övergången från nivå 6 till nivå 3, och 410 nm vid övergången från nivå 7 till nivå 3.',
                   'När en atom går från nivå 6 till nivå 3 sänder den ut ljus med våglängden 520 nm. När den går från nivå 7 till nivå 3 är våglängden 410 nm.')],
        '5.54': [('En dubbelstjärna består av en het vit komponent med yttemperaturen 12 000 K och radien 1,8 solradier, och en sval röd komponent med yttemperaturen 3200 K och radien 25 solradier.',
                  'En dubbelstjärna består av en het vit och en sval röd komponent. Den vita har yttemperaturen 12 000 K och radien 1,8 solradier. Den röda har yttemperaturen 3200 K och radien 25 solradier.')],
    },
    'ma1': {
        '5.86': [('En app för läxhjälp rapporterar att elever som använder appen minst fyra gånger per vecka höjer sina provresultat med i genomsnitt 12 poäng, medan övriga elever höjer sig med 4 poäng.',
                  'Ett företag säljer en app för läxhjälp. Elever som använder appen minst fyra gånger per vecka har höjt sina provresultat med i genomsnitt 12 poäng. Övriga elever har höjt sina resultat med 4 poäng.')],
    },
    'matf1': {
        '1.529': [('På hur många sätt kan man välja 2 punkter för en linje bland 12 olika punkter där inga tre ligger på samma linje om ordningen inte spelar någon roll?',
                   'I ett plan är 12 punkter markerade så att inga tre ligger på samma linje. Hur många olika linjer går genom två av punkterna?')],
        '2.66': [('Antalet deltagare ger resten 1 vid indelning i grupper om 4 eller 8, men saknar 1 person för att gå jämnt upp vid indelning i grupper om 3, 6 eller 9.',
                  'Om deltagarna delas in i grupper om 4 eller 8 blir det en person över. Om de delas in i grupper om 3, 6 eller 9 saknas det en person för att det ska gå jämnt upp.')],
        '2.730': [('Om man drar bort 12 från varje tal, vilken är den skarpaste undre gräns för summan av differenserna som följer av att ett tal är 17 och resten minst 12?',
                   'Dra bort 12 från varje tal. Hur stor måste summan av differenserna minst vara enligt antagandet?')],
        '3.306': [('I en rätvinklig triangel är den ena kateten 12 cm och ökar med 3,0 cm/h, medan den andra kateten är 16 cm och minskar med 3,0 cm/h.',
                   'I en rätvinklig triangel ändras kateternas längder. Den ena är 12 cm och ökar med 3,0 cm/h. Den andra är 16 cm och minskar med 3,0 cm/h.')],
    },
    'mato1': {
        '3.266': [('Två löpare startar samtidigt. Deras tillryggalagda sträckor i kilometer modelleras under de första 3 timmarna av',
                   'Två rullskidåkare startar samtidigt från samma plats. Under de första 3 timmarna har de efter \\(t\\) timmar åkt sträckorna \\(F(t)\\) km och \\(G(t)\\) km, där'),
                  ('Bestäm när avståndet mellan löparna är som störst', 'De åker åt samma håll. Bestäm när avståndet mellan åkarna är som störst')],
        '3.272': [('Genom att skära bort en kvadrat med sidan \\(x\\) i ett hörn och använda två befintliga väggar som sidor bildas ett öppet förvaringsfack vars volym kan modelleras med',
                   'Man skär bort en kvadrat med sidan \\(x\\) cm i ett hörn och använder två befintliga väggar som sidor. Då bildas ett öppet förvaringsfack med volymen')],
        '3.278': [('Marginalerna ska vara 2 cm på vänster och höger sida samt 3 cm upptill och nedtill.',
                   'Marginalerna ska vara 2 cm till vänster och höger, och 3 cm upptill och nedtill.')],
        '3.294': [('Två cyklister startar samtidigt från samma plats. Under de första tre timmarna modelleras deras tillryggalagda sträckor (km) av',
                   'Två cyklister startar samtidigt från samma plats och cyklar åt samma håll. Under de första tre timmarna har de efter \\(t\\) timmar cyklat sträckorna \\(F(t)\\) km och \\(G(t)\\) km, där')],
        '4.88': [('En triangel har sidorna 9 cm och 13 cm samt arean 45 cm².', 'En triangel har sidorna 9 cm och 13 cm. Arean är 45 cm².')],
        '4.221': [('Bestäm alla värden på \\(k\\) för vilka uttrycket \\(Z=2x+ky\\) får sitt största värde i både \\((0,6)\\) och \\((4,4)\\) på det tillåtna området med hörnpunkter \\((0,0)\\), \\((0,6)\\), \\((4,4)\\), \\((6,0)\\).',
                   'Ett tillåtet område har hörnpunkterna \\((0,0)\\), \\((0,6)\\), \\((4,4)\\) och \\((6,0)\\). Bestäm alla värden på \\(k\\) för vilka \\(Z=2x+ky\\) får sitt största värde i både \\((0,6)\\) och \\((4,4)\\).')],
        '4.622': [('Ventilen på ett cykelhjul befinner sig \\(h(v)=35-30\\cos v\\) cm över marken, där \\(v\\) är hur många grader hjulet har vridit sig från det läge där ventilen är längst ner.',
                   'Ventilen på ett cykelhjul är \\(h(v)=35-30\\cos v\\) cm över marken när hjulet har vridit sig \\(v\\) grader. Vid \\(v=0^\\circ\\) är ventilen längst ner.')],
    },
    'mato2': {
        '2.787': [('Oskar klipper bort en kvadrat med sidan \\(x\\) cm i varje hörn av en kvadratisk plåt med sidan 12 cm och viker upp kanterna till en öppen låda.',
                   'Oskar har en kvadratisk plåt med sidan 12 cm. I varje hörn klipper han bort en kvadrat med sidan \\(x\\) cm. Sedan viker han upp kanterna till en öppen låda.')],
        '3.05': [('Bestäm medianen \\(m\\), dvs det tal som uppfyller', 'Bestäm medianen \\(m\\), alltså det tal som uppfyller')],
    },
}

SPÄNN = '4.66 4.143 4.149 4.259 4.260 4.657 4.661 4.669'.split()
LUFT = '[ \u00a0\u202f]'


def monster(gammal):
    return re.compile(re.sub(r'(?:\\?[ \u00a0\u202f])', lambda m: LUFT, re.escape(gammal)))


def fast_luft(ny, traff):
    """Hårda blanksteg i originalet ('6,0 m/s') följer med till den nya texten."""
    for a, b in set(re.findall(r'([^\s\u00a0]+)\u00a0(?=([^\s\u00a0<]+))', traff)):
        a, b = a.strip('.,;'), b.strip('.,;')
        ny = re.sub(r'(?<!\S)' + re.escape(a) + ' (?=' + re.escape(b) + r'(?![\w/]))', lambda m: a + '\u00a0', ny)
    return ny


def byt_text(txt, gammal, ny, rakna):
    def f(m):
        rakna[0] += 1
        return fast_luft(ny, m.group(0))
    return monster(gammal).sub(f, txt)


def textfalt(q, f):
    for falt in ('t', 'spelIntro'):
        if q.get(falt):
            q[falt] = f(q[falt])
    for d in q.get('spelDelar') or []:
        for falt in ('t', 'fraga'):
            if d.get(falt):
                d[falt] = f(d[falt])


def utanfor_svg(txt, f):
    return ''.join(x if x.startswith('<svg') else f(x) for x in re.split(r'(<svg[\s\S]*?</svg>)', txt))


def en(txt, a, b):
    if b in txt and a not in txt:
        return txt
    assert txt.count(a) == 1, (a, txt.count(a))
    return txt.replace(a, b)


skriv = '--skriv' in sys.argv
for kurs, kort in BYTEN.items():
    k = Kortbyte(kurs)
    for uid, lista in kort.items():
        q = k.kopia(uid)
        for a, b in lista:
            n = [0]
            textfalt(q, lambda t: byt_text(t, a, b, n))
            plan = re.sub('[\u00a0\u202f]', ' ', q['t'])
            assert n[0] or b in plan, (kurs, uid, a[:60])
        k.byt(q)
    if kurs == 'fy1':
        for uid in SPÄNN:
            q = k.kopia(uid)
            g = lambda t: utanfor_svg(t, lambda x: x.replace('nörkraft', 'pännkraft'))
            textfalt(q, g)
            for o in [q] + (q.get('spelDelar') or []):
                for falt in ('s', 'ledtrad'):
                    if o.get(falt):
                        o[falt] = g(o[falt])
            k.byt(q)
    if kurs == 'mato1':
        q = k.kopia('1.273'); q['kgInstruktion'] = 'Avrunda till en decimal.'; k.byt(q)
        q = k.kopia('4.125'); q['kgInstruktion'] = 'Avrunda till två decimaler.'; k.byt(q)
        q = k.kopia('4.610'); q['kgInstruktion'] = 'a) Avrunda till en decimal. b) Avrunda till två decimaler.'; k.byt(q)
        q = k.kopia('4.986'); q['s'] = en(q['s'], 'cirka \\(282\\) m.', 'cirka \\(282{,}1\\) m.'); k.byt(q)
    if kurs == 'matf1':
        q = k.kopia('1.529')
        q['s'] = en(q['s'], 'Ordningen inom urvalet saknar betydelse. Ett ordnat urval skulle räkna varje grupp 2! gånger; därför dividerar vi med 2!.',
                    'Varje linje bestäms av två punkter. Ordningen saknar betydelse, eftersom linjen genom A och B är samma som linjen genom B och A.')
        q['s'] = en(q['s'], '<p class="facit-rubrik">Resonemang och beräkning</p>',
                    '<p class="facit-rubrik">Kombinationer: \\(\\binom nk=\\frac{n!}{k!\\,(n-k)!}\\)</p>')
        q['s'] = en(q['s'], '66 urval.', '66 linjer.')
        k.byt(q)
    if kurs == 'mato2':
        q = k.kopia('4.542')
        q['kgInstruktion'] = 'a) och b) Avrunda till två decimaler. c) Avrunda till en decimal.'
        for d in q['spelDelar']:
            if d['etikett'] == 'c':
                d['kgInstruktion'] = 'Avrunda till en decimal.'
                d['fraga'] = d['fraga'].replace(' Avrunda till en decimal.', '')
        k.byt(q)
    print(kurs, end=': ')
    k.spara(skriv)
