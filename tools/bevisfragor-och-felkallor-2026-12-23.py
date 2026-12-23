# -*- coding: utf-8 -*-
"""Omgång 100: bevisfrågorna i Matf1 och felkällorna i Ma1.

Sex kort i Matf1 ställde samma fråga som ett annat kort och har fått en egen fråga. Felalternativ som "Derivera P",
"Månfas" och "Färgen på skorna" är bytta mot vanliga missuppfattningar med en förklaring till varje.

Kör:  python -X utf8 tools/bevisfragor-och-felkallor-2026-12-23.py [--skriv]
"""
import importlib.util, os, sys
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402
_s = importlib.util.spec_from_file_location('rimliga', os.path.join(HAR, 'rimliga-felalternativ-2026-12-23.py'))
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
ga = _m.ga


def facit(steg, svar):
    li = ''.join('<li><p class="facit-rubrik">%s</p>%s</li>' % (r, ''.join('<div class="facit-matte">\\[%s\\]</div>' % x[1:] if x.startswith('=') else '<p>%s</p>' % x for x in rader)) for r, *rader in steg)
    return '<div class="facit-v2 facit-stegvis"><ol class="facit-steglista" role="list">%s</ol><p class="facit-svar"><strong>Svar:</strong> %s</p></div>' % (li, svar)


# id -> (fråga, facit, ledtråd, alternativ med det rätta först)
NYA = {
    '2.541': (r'För heltal gäller att om \(3n+2\) är udda så är \(n\) udda. Vilket av alternativen ger ett bevis som fungerar för alla heltal?',
              facit([('Bevisa kontrapositionen', r'Påståendet är: om \(3n+2\) är udda, så är \(n\) udda. Kontrapositionen är: om \(n\) är jämnt, så är \(3n+2\) jämnt.'),
                     (r'Skriv \(n=2k\)', r'=3n+2=6k+2=2(3k+1)', r'Talet är jämnt. Kontrapositionen gäller, och då gäller även påståendet.')],
                    r'Anta att \(n\) är jämnt och visa att \(3n+2\) är jämnt.'),
              r'Vad är motsatsen till att \(n\) är udda? Vad kan du då säga om \(3n+2\)?',
              [(r'Indirekt bevis: anta att \(n\) är jämnt och visa att \(3n+2\) är jämnt.', 'Kontrapositionen är likvärdig med påståendet och gäller alla heltal, inte bara några exempel.'),
               (r'Direkt bevis: anta att \(n\) är udda och visa att \(3n+2\) är udda.', 'Det är omvändningen. Den säger inget om påståendet är sant.'),
               (r'Indirekt bevis: anta att \(3n+2\) är jämnt och visa att \(n\) är jämnt.', 'Båda delarna har fått sin motsats, men de har inte bytt plats. Det är likvärdigt med omvändningen.'),
               (r'Exempel: visa att det stämmer för \(n=1\), \(n=3\) och \(n=5\).', 'Tre exempel bevisar inget för alla heltal.')]),
    '2.569': ('Du ska visa att summan av två heltal som båda är delbara med 3 också är delbar med 3. Vilket är bäst första steg?',
              facit([('Skriv antagandet med variabler', r'Ett heltal som är delbart med 3 är 3 gånger ett heltal. Talen kan därför skrivas \(3a\) och \(3b\).'),
                     ('Kontrollera att det leder fram', r'=3a+3b=3(a+b)')], r'Skriv talen som \(3a\) och \(3b\).'),
              'Hur skrivs ett heltal som är delbart med 3 med hjälp av en variabel? Behöver de två talen vara lika?',
              [(r'Skriv talen som \(3a\) och \(3b\).', 'Faktorn 3 kan sedan brytas ut ur summan.'),
               (r'Skriv båda talen som \(3a\).', 'Då är talen lika. Beviset ska gälla även när de är olika.'),
               (r'Skriv talen som \(a+3\) och \(b+3\).', r'\(a+3\) är delbart med 3 bara när \(a\) är det.'),
               (r'Skriv talen som \(a\) och \(b\).', 'Då syns det inte att talen är delbara med 3.')]),
    '2.573': ('Du ska göra ett motsägelsebevis av påståendet ”det finns inget största heltal”. Vad antar du först?',
              facit([('Motsägelsebevis: anta motsatsen till det som ska visas', r'Motsatsen till ”det finns inget största heltal” är ”det finns ett största heltal”. Kalla det \(N\).'),
                     (r'Jämför \(N\) med \(N+1\)', r'\(N+1\) är också ett heltal, och det är större än \(N\). Det är en motsägelse.')], r'Att det finns ett största heltal \(N\).'),
              'Vad är motsatsen till att det inte finns något största heltal?',
              [(r'Att det finns ett största heltal \(N\).', r'Då är \(N+1\) ett ännu större heltal, och det är en motsägelse.'),
               ('Att det inte finns något största heltal.', 'Det är påståendet som ska bevisas. Man får inte utgå från det.'),
               ('Att det finns ett minsta heltal.', 'Det är ett annat påstående. Antagandet ska vara motsatsen till det som ska bevisas.'),
               (r'Att \(N+1\) är större än \(N\).', 'Det är sant och används senare i beviset, men det är inte antagandet.')]),
    '2.574': (r'I ett direkt bevis vet du att heltalet \(n\) ger resten 2 när det divideras med 5. Vilken skrivning kan du använda? I alternativen är \(k\) ett heltal.',
              facit([(r'Division med rest: \(n=5k+r\)', r'\(k\) är kvoten och \(r\) är resten. Här är \(r=2\).')], r'\(n=5k+2\)'),
              'Hur skrivs ett heltal som är delbart med 5? Vad ändras när det blir en rest?',
              [(r'\(n=5k+2\)', r'Talet \(5k\) är delbart med 5, och sedan är det 2 kvar.'),
               (r'\(n=5k\)', 'Då går divisionen jämnt upp och resten är 0.'),
               (r'\(n=2k+5\)', r'Talen 2 och 5 har bytt plats. Med \(k=0\) blir \(n=5\), som ger resten 0.'),
               (r'\(n=5(k+2)\)', 'Talet är 5 gånger ett heltal, så resten är 0.')]),
    '2.575': (r'Vilken observation visar att produkten \(n(n+1)(n+2)\) är delbar med 3 för varje heltal \(n\)?',
              facit([('Undersök faktorerna', r'När \(n\) divideras med 3 blir resten 0, 1 eller 2.', r'Om resten är 0 är \(n\) delbart med 3. Om resten är 1 är \(n+2\) delbart med 3. Om resten är 2 är \(n+1\) delbart med 3.')],
                    'Av tre heltal i följd är ett alltid delbart med 3.'),
              'Hur långt är det mellan två heltal som är delbara med 3?',
              [(r'Ett av talen \(n\), \(n+1\) och \(n+2\) är alltid delbart med 3.', 'Vart tredje heltal är delbart med 3. En sådan faktor räcker för hela produkten.'),
               ('Summan av de tre talen är alltid delbar med 3.', r'Det är sant, eftersom summan är \(3n+3\). Men det säger inget om produkten.'),
               (r'Talet \(n\) är alltid delbart med 3.', r'Det stämmer inte för till exempel \(n=4\).'),
               ('Minst ett av de tre talen är alltid jämnt.', 'Det är sant, men det visar att produkten är delbar med 2, inte med 3.')]),
    '2.576': (r'Viggo påstår att \(n^2+n+11\) är ett primtal för alla positiva heltal \(n\). Vilket värde på \(n\) är ett motexempel?',
              facit([(r'Ett motexempel är ett \(n\) där värdet inte är ett primtal', r'=10^2+10+11=121=11\cdot11', r'För \(n=1\), \(n=4\) och \(n=9\) blir värdet 13, 31 och 101. De är primtal.')], r'\(n=10\)'),
              'Hur kan du se om ett tal inte är ett primtal?',
              [(r'\(n=10\)', r'\(10^2+10+11=121=11\cdot11\), och det är inte ett primtal.'),
               (r'\(n=1\)', r'\(1^2+1+11=13\) är ett primtal, så påståendet stämmer här.'),
               (r'\(n=4\)', r'\(4^2+4+11=31\) är ett primtal, så påståendet stämmer här.'),
               (r'\(n=9\)', r'\(9^2+9+11=101\) är ett primtal, så påståendet stämmer här.')]),
}
DETSAMMA = 'Det är påståendet som ska bevisas. Antagandet ska vara motsatsen.'
BYT = {
    'matf1': {
        '2.301': {
            'Anta att 3 är jämnt.': (r'Anta att \(\sqrt3\) är ett heltal.', 'Motsatsen till irrationellt är rationellt. Talet behöver inte vara ett heltal.'),
            r'Anta att \(\sqrt3=3\).': (r'Anta att \(\sqrt3=1{,}73\).', 'Det är ett närmevärde. Antagandet ska gälla alla rationella tal.'),
            'Anta att alla rationella tal är heltal.': (r'Anta att \(\sqrt3\) är ett irrationellt tal.', DETSAMMA),
        },
        '2.302': {
            'Att alla heltal är primtal.': ('Att det finns oändligt många primtal.', DETSAMMA),
            'Att 1 är ett primtal.': ('Att det inte finns några primtal.', 'Motsatsen till oändligt många är ändligt många, inte noll.'),
            'Att varje primtal är jämnt.': ('Att alla primtal är udda.', 'Det stämmer inte för 2, och det är inte motsatsen till påståendet.'),
        },
        '2.304': {
            'Anta att alla heltal är positiva.': ('Anta att varje heltal är antingen jämnt eller udda.', 'Det är sant, men antagandet ska vara motsatsen till påståendet.'),
            'Anta att jämna tal inte finns.': ('Anta att inget heltal är både jämnt och udda.', DETSAMMA),
        },
        '2.305': {
            r'Induktion över reella tal: visa steget från \(n\) till \(n+1\).': (r'Induktion: visa steget från \(n\) till \(n+1\).', r'Att påståendet gäller för \(n\) hjälper inte när man ska visa det för \(n+1\).'),
            r'Numerisk approximation: testa många värden på \(n\).': (r'Exempel: testa många värden på \(n\).', 'Exempel bevisar inget för alla heltal.'),
            r'Rita en graf: läs av var \(n^2\) är jämnt.': (r'Direkt bevis: börja med \(n^2=2k\) och dra roten ur.', r'Då är \(n=\sqrt{2k}\), och det är svårt att se om det är jämnt.'),
        },
        '2.539': {
            'Anta att de är primtal.': (r'Skriv båda som \(2a\).', 'Då är talen lika. Två jämna tal kan också vara olika.'),
            'Rita en graf.': (r'Pröva med \(2+4\) och \(6+10\).', 'Exempel bevisar inget för alla jämna tal.'),
        },
        '2.543': {
            'Anta att alla reella tal är heltal.': (r'Anta att inga heltal \(a,b\) har egenskap P.', DETSAMMA),
            'Testa bara ett exempel.': (r'Anta att alla heltal \(a,b\) har egenskap P.', 'Det är för starkt. Motsatsen kräver bara ett par.'),
            'Derivera P.': (r'Pröva om \(a=b=0\) har egenskap P.', 'Ett enda par räcker inte för att bevisa något om alla heltal.'),
        },
        '2.544': {
            'Motsägelsen.': (r'Slutsatsen för alla \(n\).', 'Den kommer sist, när både basfallet och induktionssteget är klara.'),
            'Lådprincipen.': ('Induktionsantagandet.', 'Det hör till induktionssteget, som kommer efter basfallet.'),
        },
        '2.545': {
            'Att det gäller för alla reella tal direkt.': (r'Att det gäller för \(n=1\).', 'Det är ofta basfallet, och det visas för sig.'),
            r'Att \(k\) är primtal.': (r'Att det gäller för \(n=2k\).', 'Då hoppar man över heltalen mellan \\(k\\) och \\(2k\\).'),
        },
        '2.547': {
            'ett nytt bevis.': ('Ett nytt bevis.', None),
            'ett motexempel.': ('Ett motexempel.', None),
            'en derivata.': ('Ett exempel där det stämmer.', 'Ett sådant exempel visar inte att påståendet är falskt.'),
            'en restklass.': ('Ett bevis av omvändningen.', 'Omvändningen är ett annat påstående.'),
        },
        '2.548': {
            'Motsägelsebevis med kvadratrötter.': ('Motexempel.', 'Ett motexempel visar att ett påstående är falskt. Det här påståendet är sant.'),
            'Partiell integration.': ('Multiplikationsprincipen.', 'Den räknar antalet möjligheter men visar inte att två tal måste ha samma entalssiffra.'),
        },
        '2.578': {'Påståendet är bara ungefär sant.': ('Påståendet som skulle bevisas är falskt.', 'Det är antagandet som är falskt. Antagandet var motsatsen, så påståendet är sant.')},
    },
    'ma1': {
        '5.80': {
            'Antalet bokstäver i barnets namn': ('Hur ofta barnet får nya skor', 'Det påverkar inte läsförmågan.'),
            'Färgen på skorna': ('Hur många böcker som finns hemma', 'Böcker hemma kan påverka läsningen men inte fötternas storlek.'),
            'Veckodagen då lästestet görs': ('Barnets längd', 'Längden hänger ihop med skostorleken men gör inte att barnet läser bättre.'),
        },
        '5.84': {
            'Antalet bussar': ('Blåst', 'Blåst gör inte gatorna blöta.'),
            'Paraplyernas färg': ('Kyla', 'Kyla gör inte att fler använder paraply.'),
            'Gatans längd': ('Mycket trafik', 'Trafiken gör varken att gatorna blir blöta eller att fler använder paraply.'),
        },
        '5.87': {'Sambandet visar att färre brandmän alltid minskar skadorna.': ('Sambandet visar att färre brandmän skulle ge mindre skador.', None)},
        '5.95': {
            'Skillnader mellan små grupper är alltid statistiskt signifikanta.': ('Skillnaden är statistiskt signifikant, eftersom grupperna är lika stora.', 'Lika stora grupper gör inte en skillnad signifikant. I små grupper är det svårt att visa det.'),
            'Små grupper gör att medelvärden aldrig kan beräknas.': ('Medelvärdet går bara att beräkna för grupper med minst tio elever.', None),
            'Stickprovsstorleken påverkar bara enheter och avrundning.': ('Medelvärdena 14 och 11 ligger för nära varandra för att jämföras.', 'De går att jämföra. Frågan är om skillnaden kan bero på slumpen.'),
        },
        '5.110': {
            'Frågan har ett kalibreringsfel i en mätapparat.': ('Frågan är för kort för att ge säkra svar.', 'En kort fråga är ofta tydligare. Felet är att ordet ”utmärkta” styr svaren.'),
            'Frågan skapar bortfall eftersom ingen får svara.': ('Frågan ger bortfall, eftersom bara nöjda kunder får svara.', None),
            'Frågan använder fel fysisk enhet.': ('Frågan ger ett urvalsfel, eftersom den handlar om kundservice.', 'Urvalsfel handlar om vilka som får frågan, inte om vad den handlar om.'),
        },
        '5.111': {'Enhetsfel': ('Bortfallsfel', 'Bortfall betyder att personer inte svarar. Här är det frågans formulering som styr svaren.')},
        '5.174': {'Enhetsfel': ('Minnesfel', 'Ingen behöver minnas något här. Problemet är att de som är emot bygget svarar mest.')},
        '5.178': {'Enhetsfel': ('Urvalsfel', 'Urvalsfel handlar om vilka som får svara. Här är problemet att det är svårt att minnas.')},
        '5.179': {'Kausalitet': ('Bortfall', 'Bortfall betyder att personer inte svarar. Här läser alla av skalan, men lite olika.')},
        '5.180': {
            'Skalfel': ('Självurval', 'Självurval betyder att personer själva anmäler sig. Här var medlemmarna slumpvis valda.'),
            'Räknefel': ('Stickprov', 'Stickprovet är alla 250 som blev utvalda.'),
        },
        '5.181': {
            'Korrelation': ('Systematiskt mätfel', 'Ett systematiskt fel går åt samma håll varje gång. Här är problemet att svaret har för många decimaler.'),
            'Slumpmässigt urval': ('Avrundningsfel', 'Avrundningsfel uppstår när man tar bort decimaler. Här har man angett fler än mätstickan kan visa.'),
        },
        '5.182': {'Potensfel': ('Minnesfel', 'Ingen behöver minnas något här. Problemet är vilka som får frågan.')},
        '5.186': {
            'Färgen på personalens förkläden': ('Personalens löner', 'Lönerna förklarar inte varför både personalen och klagomålen blir fler.'),
            'Veckodag': ('Hur god maten är', 'Dålig mat kan ge fler klagomål men inte fler anställda.'),
        },
        '5.191': {
            'Månfas': ('Polisernas utbildning', 'Utbildningen förklarar inte varför det finns både fler poliser och fler brott.'),
            'Stadens postnummer': ('Stadens ålder', 'En gammal stad behöver inte ha många invånare.'),
        },
        '5.506': {'Förarnas ålder': ('Priset på liftkort', 'Ett högt pris ger inte fler olyckor.')},
        '5.509': {
            'Fönstrens färg': ('Hur mycket solen skiner in', 'Solen kan påverka elräkningen men inte antalet fönster.'),
            'Gatans namn': ('Priset på el', 'Priset påverkar elräkningen men inte antalet fönster.'),
            'Antalet grannar': ('Fönstrens skick', 'Otäta fönster kan ge högre elräkning, men de förklarar inte varför huset har många fönster.'),
        },
        '5.510': {
            'Om kaffet var varmt': ('Om sambandet är starkt', 'Ett starkt samband kan ändå ha en bakomliggande förklaring.'),
            'Om resultatet publicerats i en tidning': ('Om kaffedrickarna själva tror att kaffe är nyttigt', 'Vad deltagarna tror visar inte vad som är orsaken.'),
        },
        '5.527': {'Att alla svarade ja': ('Att alla som valdes ut har svarat', 'Ett stickprov utan bortfall kan ändå vara snedvridet om fel personer valdes.')},
        '5.533': {
            'Korrelation': ('Självurval', 'Självurval betyder att personer själva anmäler sig. Här valdes kunderna slumpvis.'),
            'Kausalitet': ('Urvalsfel', 'Kunderna valdes slumpvis, så själva urvalet är rätt gjort. Problemet är att många inte svarar.'),
        },
        '5.546': {'Hur gammal undersökningen är': ('Hur många som har räknat fel', 'Räknefel ingår inte i felmarginalen. Den beskriver slumpen i urvalet.')},
        '7.33': {'minuter/liter': ('minuter/liter', 'Det är enheten för \\(\\dfrac1q\\). När man multiplicerar med volymen i liter blir det minuter.')},
        '7.194': {'Litermått': ('Tumstock', 'En tumstock mäter bara på millimetern när.')},
        '7.195': {'Termometer': ('Linjal på 30 cm', 'Linjalen måste flyttas många gånger, och då blir felet stort.')},
        '7.197': {'Stoppur': ('Måttband', 'Ett måttband är svårt att läsa av noggrant på en så liten del.')},
        '5.564': {'Telefonsamtal är dyra.': ('Lyssnarna kan inte svara slumpmässigt.', 'Det är valet av personer som ska vara slumpmässigt, inte svaren.')},
    },
    'fy1': {
        '9.216': {
            'elementarladdningens storlek.': ('kemiska egenskaper.', 'Isotoperna har lika många elektroner och därför nästan samma kemiska egenskaper.'),
            'ljusets hastighet.': ('antal elektroner.', 'Neutrala atomer av samma grundämne har lika många elektroner.'),
        },
        '9.288': {'Elektronerna måste smälta.': ('Värmen tar bort kärnornas laddning.', 'Kärnorna är fortfarande positiva och stöter bort varandra. Därför behövs den höga farten.')},
    },
}
FRAGA = {'2.547': ('För att visa att ett påstående är falskt räcker det ofta att hitta …', 'Vad räcker för att visa att ett påstående om alla heltal är falskt?')}

if __name__ == '__main__':
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, (t, s, led, alt) in (NYA.items() if kurs == 'matf1' else ()):
            q = k.kopia(uid)
            if q['t'] == '<p>%s</p>' % t:
                continue
            i = next(i for i, a in enumerate(q['alternativ']) if a['ratt'])
            alt = alt[1:i + 1] + alt[:1] + alt[i + 1:]  # det rätta alternativet behåller sin plats
            q.update(t='<p>%s</p>' % t, s=s, ledtrad='<p>%s</p>' % led, alternativ=[{'txt': a, 'ratt': j == i, 'kommentar': c} for j, (a, c) in enumerate(alt)])
            k.byt(q)
        for uid, par in kort.items():
            q = k.kopia(uid)
            traffar = set()
            ga(q, par, traffar)
            if not traffar:
                continue  # redan inkört
            assert traffar == set(par), (uid, set(par) - traffar)
            if q == k.Q[uid]:
                continue
            if kurs == 'matf1' and uid in FRAGA:
                assert FRAGA[uid][0] in q['t'], uid
                q['t'] = q['t'].replace(*FRAGA[uid])
            k.byt(q)
        k.spara('--skriv' in sys.argv)
