"""Omgång 88: ledtrådar som inte skriver ut första steget (2026-12-23).

Många ledtrådar i Ma3c och Ma4 ställde upp ekvationen, skrev om vinkeln eller gav formeln. Då var bara räkningen kvar.
Nu frågar de efter steget i stället.

    python -X utf8 tools/ledtradar-utan-forsta-steget-2026-12-23.py [--skriv]
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

NOLL = 'Vad får nämnaren inte vara? Spelar täljaren någon roll?'
LED = {
    'mato1': {
        '1.10': r'Hur ser grafen till vänsterledet ut? Vilken linje beskriver högerledet, och hur många gånger kan de skära varandra?',
        '1.195': r'Vad säger \(f(0)=f(4)\) om symmetrilinjen? Vilken form av funktionen visar vändpunkten direkt?',
        '1.199': r'Hur ser ett polynom av grad högst 2 ut med tre okända koefficienter? Vilken av dem försvinner i summan \(f(-1)+f(1)\)?',
        '1.224': r'Hur ser ett polynom av grad högst 2 ut med tre okända koefficienter? Vilka försvinner i \(f(-2)+f(2)\), och vilka i \(f(1)-f(-1)\)?',
        '1.277': r'Vad är \(f(h)\) och \(f(0)\)? Vad är \(|h|\) när \(h\gt0\) och när \(h\lt0\)?',
        '2.28': r'Hur kan talet 2 skrivas som en potens av \(e\)? Vilken logaritm ger exponenten?',
        '2.32': r'Hur kan talet 5 skrivas som en potens av \(e\)? Vad händer när den potensen upphöjs till \(x\)?',
        '2.36': r'Hur kan talet 1,08 skrivas som en potens av \(e\)? Vilken logaritm ger exponenten?',
        '2.130': r'För vilka \(x\) är derivatan 0? Är den positiv eller negativ mellan nollställena?',
        '2.262': r'Vad vet du om lutningarna hos parallella tangenter? Vad måste då gälla för \(f^{\prime}(1)\) och \(f^{\prime}(3)\)?',
        '2.509': r'Hur kan basen 1,05 skrivas som en potens av \(e\)? Vilken logaritm ger exponenten?',
        '2.510': r'Hur kan basen 0,8 skrivas som en potens av \(e\)? Vilket tecken får exponenten när basen är mindre än 1?',
        '2.536': r'Vilken sorts funktion är derivatan till en tredjegradsfunktion? Vad betyder \(f^{\prime\prime}(4)=0\) för dess graf?',
        '2.574': r'Hur kan du välja en enkel andragradsfunktion med en obestämd koefficient? Vad blir dess derivata när \(x=3\)?',
        '3.79': r'För vilka \(x\) är derivatan 0? Var är den negativ, och vad betyder det för \(f\)?',
        '3.154': r'Hur ser alla primitiva funktioner till \(f\) ut? Vilket villkor bestämmer konstanten?',
        '3.161': r'Vad gäller för derivatan när vinsten är störst? Vad händer med vinsten när \(x\) blir mycket stort?',
        '3.194': r'Vilket värde har \(F^{\prime}\) där tangenten är horisontell? Hur hör \(F^{\prime}\) ihop med \(f\)?',
        '3.206': r'Måste en graf vända där tangenten är horisontell? Kan du komma på en graf som planar ut och sedan fortsätter åt samma håll?',
        '3.313': r'Vad gäller för derivatan i ett lokalt minimum? Hur byter den tecken där?',
        '3.586': r'Vilken kurva är grafen till \(y=\sqrt{9-x^2}\)? Hur kan du se det om du får bort rottecknet?',
        '3.725': r'Var skär graferna varandra? Vilken av dem ligger överst däremellan?',
        '3.772': r'Vilket tecken har derivatan där \(f\) är avtagande? Hur byter den tecken i en minimipunkt?',
        '3.875': r'Vilken funktion har derivatan \(3t^2\)? Vad är \(V(0)\) när klassen börjar med ett underskott?',
        '3.1323': r'För vilka \(x\) är derivatan 0? Vilket tecken har den mellan och utanför nollställena?',
        '3.1358': r'Vad är derivatan? Var är den 0, och vilket tecken har den på varje sida om nollställena?',
        '3.1450': r'Vilken lutning har en linje som är parallell med \(x\)-axeln? Vilken av lösningarna har \(x\gt0\)?',
        '3.1455': r'Vad gäller för derivatan när antalet är störst? Hur många timmar efter kl. 08 är det?',
        '3.1464': r'Hur kan bredden och höjden skrivas med hörnets \(x\)-koordinat? Vad gäller för areans derivata när arean är störst?',
        '3.1515': r'Vad gäller för derivatan när kostnaden är lägst? Frågar uppgiften efter antalet enheter eller kostnaden?',
        '3.1517': r'Vad gäller för derivatan när koncentrationen är som högst? Frågar uppgiften efter tiden eller koncentrationen?',
        '3.1518': r'Vad måste hända med derivatans tecken i en extrempunkt? Händer det när \(x\) passerar 0?',
        '4.150': r'Vilken vinkel i första kvadranten har sin punkt speglad i \(x\)-axeln här? Vilket tecken har \(y\)-koordinaten i fjärde kvadranten?',
        '4.281': r'Vilken vinkel i första kvadranten har sin punkt speglad i \(y\)-axeln här? Vilket tecken har \(y\)-koordinaten i andra kvadranten?',
        '4.429': r'Vilken koordinat är cosinus? Vilken vinkel i första kvadranten har samma \(x\)-koordinat fast med ombytt tecken?',
        '4.430': r'Vad är cosinus för \(90^\circ\)? Vad finns då kvar av cosinussatsen?',
        '4.498': r'Hur långt är det från hörnet \(C\) till den motstående sidan? Är \(a\) längre än den höjden, och är den kortare än \(b\)?',
        '4.499': r'Hur stor är höjden från \(C\)? Når en sida som är 3 lång ned till strålen?',
        '4.500': r'Hur stor är höjden från \(C\)? Vad händer när sidan \(a\) precis når strålen?',
        '4.575': r'Vilket samband gäller mellan \(x\) och \(y\) på enhetscirkeln? Vilket tecken har \(y\) i fjärde kvadranten?',
        '4.578': r'Vilket samband gäller mellan koordinaterna på enhetscirkeln? Vilket tecken har \(x\)-koordinaten i tredje kvadranten?',
        '4.581': r'Vilken vinkel i en halv liksidig triangel har det tangensvärdet? I vilken mer kvadrant är tangens positiv?',
        '4.606': r'Vad blir \(\tan x\) när det står ensamt? I vilka kvadranter har sinus och cosinus olika tecken?',
        '4.826': r'Hur beror höjden från \(C\) på vinkeln \(A\)? Hur lång måste sidan \(a\) vara jämfört med höjden för att ge två trianglar?',
        '4.870': r'Hur hör tangens ihop med punktens koordinater på enhetscirkeln? Vad gäller för koordinaterna när \(v=45^\circ\)?',
        '4.874': r'Vilket samband gäller mellan \(x\) och \(y\) på enhetscirkeln? Vilket tecken har \(y\) i fjärde kvadranten?',
        '4.886': r'Vilken vinkel har samma sinusvärde som \(\cos20^\circ\) i en rätvinklig triangel? Finns det en vinkel till med samma sinus?',
        '1.584': r'När saknar nämnaren nollställen? Vad ska gälla för det som står under rottecknet i pq-formeln?',
        '1.1128': r'Hur ser en andragradsfunktion ut med obestämda koefficienter? Vilken av dem försvinner när du bildar \(f(4)-f(0)\)?',
        '1.1158': r'Vilka nollställen har grafen, och vilka faktorer ger de? Vilken punkt till i figuren bestämmer faktorn framför?',
        '1.1289': NOLL,
        '2.1375': r'Vad blir \((x+h)^3\) när parenteserna multipliceras ihop? Vilka termer har ingen faktor \(h\)?',
        '2.1539': r'Vilken potens är lika med \(\sqrt{x}\)? Vad blir det för en tredjerot?',
        '2.1555': r'Vilken potens är en tredjerot? Vad är tredjeroten ur 8?',
        '2.1916': r'Kan \(x\) vara positivt när lutningen är 16? Vilken ekvation får du om derivatan sätts lika med 16?',
        # deluppgifter
        '2.18a': r'Vad händer med exponenten och med talet framför varje potens? Vad blir derivatan av \(2x\)?',
        '2.18b': r'Vilket tal står framför \(x^4\) i den första termen? Vad händer med det när du deriverar?',
        '2.18c': r'Vad blir derivatan av en konstant? Vad blir kvar av \(-5x\)?',
        '2.22a': r'Vilken exponent har \(x\) i \(\sqrt{x}\)? Vad blir de båda exponenterna minus 1?',
        '2.22b': r'Hur skrivs \(\frac{3}{x}\) som en potens av \(x\)? Vilken exponent får den efter deriveringen?',
        '2.22c': r'Hur skrivs \(\frac{5}{x^2}\) som en potens av \(x\)? Vad händer med tecknet när exponenten är negativ?',
        '2.26a': r'Vad händer med exponenten och med talet framför varje potens? Vad blir derivatan av \(-8\)?',
        '2.26b': r'Vad blir \(-3\) gånger exponenten 4? Vilken exponent får varje term?',
        '2.26c': r'Vilken exponent har \(x\) i \(\sqrt{x}\)? Vad är \(\frac52-1\) och \(\frac12-1\)?',
        '2.207a': r'Vad blir derivatan av \(-x\) och av \(-8\)? Vad händer med exponenten 5?',
        '2.207b': r'Vad blir \(0{,}4\) gånger exponenten? Vad händer med konstanten?',
        '2.207c': r'Vad blir \(-2-1\) och \(-3-1\)? Vilket tecken får varje term när du multiplicerar med en negativ exponent?',
        '2.248': r'Hur kan rötter och bråk skrivas som potenser av \(x\)? Vad händer sedan med exponenten när du deriverar?',
        '2.248a': r'Vad händer med exponenten i varje term? Vad blir derivatan av en konstant?',
        '2.248b': r'Vilken exponent har \(x\) i \(\sqrt{x}\)? Vad blir den när du drar bort 1?',
        '2.248c': r'Hur skrivs \(\frac{3}{x^2}\) utan bråk? Vilket tecken får derivatan när exponenten är negativ?',
        '4.213b': r'Hur många grader längre har punkten gått än ett halvt varv? Vad händer med sinus, cosinus och kvoten mellan dem?',
        '1.1046c': NOLL, '1.1047c': NOLL, '1.1048c': NOLL, '1.1049c': NOLL, '1.1050c': NOLL, '1.1051c': NOLL,
    },
    'mato2': {
        '1.19': r'Vilket samband gäller mellan sinus och cosinus för samma vinkel, och vilket tecken har cosinus här? Vad händer i b) och c) när vinkeln speglas i axlarna?',
        '1.125': r'Vilken vinkel får du om punkten speglas i \(y\)-axeln? Vilken av koordinaterna byter tecken då?',
        '1.561': r'Hur hör tangens ihop med sinus och cosinus? Vad vet du om sinus och cosinus för \(60^\circ\)?',
        '1.566': r'Vilken vinkel i första kvadranten har samma cosinus fast med ombytt tecken? Vilket tecken har cosinus i andra kvadranten?',
        '1.202': r'Hur många värden kan \(\sin x\) ha när kvadraten är \(\frac34\)? I vilka kvadranter finns lösningarna?',
        '1.312': r'Hur kan \(3x\) och \(x\) skrivas med hjälp av \(2x\)? Vad blir kvar när de två additionsformlerna adderas?',
        '2.84': r'Hur långa blir lådans tre sidor när hörnen har klippts bort? Hur stort kan \(x\) vara?',
        '2.121': r'Hur mycket kortare blir varje sida när två hörn klipps bort? Vad blir då lådans tre mått?',
        '2.146': r'Vilken funktion får du om allt flyttas till samma led? Var har den sitt minsta värde, och hur stort är det?',
        '3.519': r'Vilken kurva är grafen till \(y=\sqrt{4-x^2}\)? Hur kan du se det om du får bort rottecknet?',
        '3.511': r'Vilken kropp bildas? Vilken radie har varje tvärsnitt?',
        '4.14': r'Hur beräknas absolutbeloppet ur realdelen och imaginärdelen? Hur många värden kan \(b\) ha?',
        '4.416': r'Vad händer med realdelen och imaginärdelen i \(z-\overline z\)? Vad säger absolutbeloppet sedan om \(a\)?',
        '4.220': r'Vad betyder \(|z-2|\) som ett avstånd i det komplexa talplanet? Vilken figur bildar alla punkter på samma avstånd från en punkt?',
        '4.403': r'Vilken reell rot har ekvationen? Vilken faktor blir kvar när den är utbruten, och har den reella nollställen?',
        '2.696': r'Hur skrivs tangens med sinus och cosinus? När blir nämnaren 0?',
        '3.543': r'Hur kan \(p\) skrivas som en potens av \(V\)? Vilket tecken har volymens förändringshastighet?',
        '1.736': r'Vad är \(\cos2x\) uttryckt i \(\sin x\) och \(\cos x\)? Vad kan \(\cos^2x\) bytas mot?',
        '4.743': r'Vilket känt sinusvärde kan ge den andra skärningspunkten? Vilken graf ligger överst mellan skärningspunkterna?',
    },
    'fy1': {
        '4.201a': r'Vilken kraft får vagnen att accelerera? Hur hör kraft, massa och acceleration ihop?',
        '8.1': r'Hur beror resistansen på trådens längd och tvärsnittsarea? Hur beror arean på diametern?',
        '8.470b': r'Hur stor energi har alla protoner tillsammans? Vad bestämmer hur mycket temperaturen ökar?',
        '4.894': r'Hur stor kraft verkar på lastbilen jämfört med på personbilen? Vad gör att accelerationerna ändå blir olika?',
    },
    'ma1': {
        '2.182': r'Vilka termer innehåller \(a\), och vad kan du bryta ut? För vilket \(x\) spelar värdet på \(a\) ingen roll?',
        '3.61': r'Vilken förändringsfaktor har varje steg? Vad ska produkten av de tre faktorerna vara?',
        '3.63': r'Hur många gånger större blev befolkningen? Vilken årlig förändringsfaktor ger det efter 130 år?',
        '3.186b': r'Vilken förändringsfaktor har kontot? Hur stor ska den totala förändringsfaktorn bli för att beloppet ska fördubblas?',
    },
    'matf1': {
        '2.327': r'Vad blir resten när 42 delas med 26? Varför måste \(d\) dela den resten om \(d\) delar både 42 och 26?',
        '3.41': r'Vilken funktion ska du använda, och vad är dess värde när \(x=2\)? Vilket tecken har derivatan där?',
        '4.469': r'Varför blir \(y\) multiplicerat med \((1+h)\) i varje steg? Hur många steg behövs till \(x=1\) med varje steglängd?',
    },
}

# Texter i facit: "gånger så liten" blir en andel, och 5-x räknas i den ordning som formeln står.
BYT = {
    'mato2': {
        '1.654': [('i respektive alternativ', 'i varje alternativ')],
    },
    'ma1': {
        '2.683': [('y=-0+5=5', 'y=5-0=5'), ('y=-1+5=4', 'y=5-1=4'), ('y=-5+5=0', 'y=5-5=0')],
        '0.894': [('Talet blev tio gånger så litet.', 'Talet blev en tiondel så stort.')],
        '0.103': [('0,052 är hundra gånger så litet som 5,2', '0,052 är en hundradel av 5,2')],
    },
    'fy1': {
        '6.58': [('Då blir sträckan 20,25 gånger så kort.', 'Då blir den lilla kolvens sträcka 20,25 gånger så lång som den stora kolvens.')],
        '8.666': [('ger \\(3^2=9\\) gånger så liten.', 'ger en niondel så stor fältstyrka, eftersom \\(3^2=9\\).')],
        '8.901': [('ger \\(3^2=9\\) gånger så liten kraft.', 'ger en niondel så stor kraft, eftersom \\(3^2=9\\).')],
    },
}


def byt_text(x, par):
    if isinstance(x, str):
        for a, b in par:
            x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [byt_text(y, par) for y in x]
    if isinstance(x, dict):
        return {n: byt_text(y, par) for n, y in x.items()}
    return x


def delning(kurs, nyckel, k):
    """'2.18a' -> ('2.18', 'a'); hela id:n får stå som de är."""
    if nyckel in k.Q:
        return nyckel, None
    return nyckel[:-1], nyckel[-1]


if __name__ == '__main__':
    for kurs, kort in LED.items():
        k = Strangbyte(kurs)
        nya = {}
        for nyckel, text in kort.items():
            i, etikett = delning(kurs, nyckel, k)
            q = nya.setdefault(i, copy.deepcopy(k.kopia(i)))
            html = '<p>%s</p>' % text
            if etikett is None:
                gammal = q['ledtrad']
                q['ledtrad'] = html
                for d in q.get('spelDelar') or []:
                    if d.get('ledtrad') == gammal:
                        d['ledtrad'] = html
            else:
                d = next(d for d in q['spelDelar'] if d['etikett'].rstrip(')') == etikett)
                if q.get('ledtrad') == d['ledtrad']:
                    q['ledtrad'] = html
                d['ledtrad'] = html
        for i, q in nya.items():
            gamla = k.kopia(i)
            for d in q.get('spelDelar') or []:
                for g in gamla.get('spelDelar') or []:
                    f = next(x for x in q['spelDelar'] if x['etikett'] == g['etikett'])
                    if d['ledtrad'] == g['ledtrad'] and f['ledtrad'] != g['ledtrad']:
                        print('delen har kvar en ledtråd som ändrades i en annan del:', kurs, i, d['etikett'])
        for i, par in BYT.get(kurs, {}).items():
            q = nya.get(i) or copy.deepcopy(k.kopia(i))
            for a, b in par:
                if a not in str(q.get('s')) + q['ledtrad'] and b not in str(q.get('s')) + q['ledtrad']:
                    print('hittades inte:', kurs, i, a)
            nya[i] = byt_text(q, par)
        for i, q in nya.items():
            if q != k.kopia(i):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
