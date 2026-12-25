"""Omgång 89: ledtråden ska handla om den del som eleven löser (2026-12-23).

I Kunskapsgymmet visas en del i taget med delens egen ledtråd. I ett femtiotal fysikkort hade flera delar fått samma ledtråd,
fast den bara hörde till en av dem. Två ledtrådar nämnde dessutom ett tal som inte finns i frågan.

    python -X utf8 tools/ledtrad-for-varje-del-2026-12-23.py [--skriv]
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# kort -> {del: ledtråd}. '' är kortets egen ledtråd.
LED = {
    'fy1': {
        '2.1': {
            'a': 'Hur många gram är ett kilogram, och hur många kubikcentimeter är en kubikdecimeter?',
            'b': 'Hur många gram är 1000 kg? Hur många liter är en kubikmeter?',
            'c': 'Hur många milliliter går det på en kubikmeter? Hur många gram går det på ett kilogram?',
            'd': 'Hur mycket väger en kubikcentimeter om en miljon av dem väger 850 kg?',
            'e': 'Hur många liter är en kubikmeter?',
        },
        '2.2': {'a': 'Hur stor volym har den mindre kuben? Vad ska massan delas med?'},
        '2.9': {'b': 'Hur många minuter är filmen? Hur många sekunder är en minut?'},
        '2.45': {
            'a': 'Hur får du radien ur omkretsen? Vilken formel ger cylinderns volym?',
            'b': 'Vilken omkrets och vilken längd ger den minsta cylindern?',
            'c': 'Vilken omkrets och vilken längd ger den största cylindern?',
        },
        '2.69': {
            'a': 'Vilka tre mått bestämmer volymen?',
            'b': 'Hur stor är volymen i kubikmeter? Hur många liter ryms i en kubikmeter?',
        },
        '2.117': {'': 'Hur stor volym har 88,0 g titan? Vad finns i resten av den yttre volymen?'},
        '2.162': {'a': 'Vilken volym har plåten när alla mått är i meter? Vilken densitet har stål?'},
        '2.173': {
            'a': 'Hur mycket ökar massan när volymen ökar med 1 cm³? Var ser du det i diagrammet?',
            'b': 'Vad visar vågen när det inte finns någon sirap i flaskan?',
        },
        '2.291': {'d': 'Hur många kilometer är 2,5 mil? Hur många sekunder tar det med 0,69 km varje sekund?'},
        '3.2': {'b': 'Hur många sekunder är en timme? Hur långt hinner delfinen på den tiden?'},
        '3.20': {
            'a': 'Vilket eko kommer från den närmaste väggen? Hur stor del av tiden är ljudet på väg mot väggen?',
            'b': 'Vilket eko kommer från den bortre väggen? Hur lång väg går ljudet fram och tillbaka?',
            'c': 'Personen står mellan väggarna. Vad vet du om avståndet till var och en av dem?',
        },
        '3.35': {
            'a': 'Hur mycket ökar farten under de första 10 sekunderna?',
            'b': 'Hur ser grafen ut när farten är konstant? Var börjar och slutar den delen?',
            'c': 'Vad betyder arean under grafen? Vilka figurer kan du dela upp den i?',
        },
        '3.39': {
            'a': 'Vilken fart har bilen när försprånget slutar att växa? Hur långt har fordonen kommit då?',
            'b': 'Vad är lika för fordonen när bilen är ikapp? Hur beror sträckorna på tiden?',
        },
        '3.44': {'b': 'Vilken fart har det snabbare tåget? Hur länge kör det?'},
        '3.48': {
            'a': 'Tiden är inte given. Vilket samband innehåller fart, sträcka och acceleration?',
            'b': 'Vilken medelfart har motorcykeln under accelerationen? Hur lång tid tar då 55 m?',
        },
        '3.50': {
            'a': 'Hjälper strömmen kanotisten eller bromsar den?',
            'b': 'Åt vilket håll för strömmen kanoten när man paddlar motströms?',
            'c': 'Vilken fart har kanoten relativt stranden medströms? Hur många sekunder räcker 500 m till?',
            'd': 'Vilken fart har kanoten relativt stranden motströms? Blir tiden längre eller kortare än medströms?',
        },
        '3.53': {
            'a': 'Hur långt hinner cyklisten på en sekund? Hur långt blir det på 32 sekunder?',
            'b': 'Hur många meter kör tåget varje sekund?',
            'c': 'Hur många gånger ryms 15 meter i 820 meter?',
        },
        '3.236': {'b': 'Hur lång tid tar den sista delsträckan i 120 km/h? Hur lång tid tar då hela resan med stoppet?'},
        '3.239': {
            'a': 'Hur långt hinner A innan B startar? Hur snabbt minskar resten av avståndet?',
            'b': 'Hur länge har A cyklat när de möts? Glöm inte tiden innan B startade.',
        },
        '3.206': {
            'b': 'Hur mycket minskar farten på 6,0 s om den minskar med 0,60 m/s varje sekund?',
            'c': 'Hur många sekunder tar det att förlora hela farten om den minskar med 0,60 m/s varje sekund?',
        },
        '3.392': {
            'b': 'Hur beror fallsträckan på tiden? Hur löser du ut tiden?',
            'd': 'Hur beror fallsträckan på tiden? Hur löser du ut \\(g\\)?',
        },
        '3.151': {
            'a': 'Hur mycket ändras farten på 4,5 s om den ändras med 3,5 m/s varje sekund?',
            'b': 'Hur mycket ökade farten? Hur många sekunder tog det?',
            'c': 'Hur mycket ändrades farten? Hur många sekunder tar det med 1,5 m/s varje sekund?',
            'd': 'Hur mycket ökade farten på 7 s? Var startfarten större eller mindre än 16 m/s?',
        },
        '4.206': {
            'a': 'Hur beror tyngdkraften på massan?',
            'b': 'Hur stor är kraften från räcket totalt när personen hänger stilla? Hur många händer delar på den?',
            'c': 'Personen är fortfarande i jämvikt. Hur många händer bär nu hela tyngden?',
            'd': 'Vilken kraft måste vara störst när accelerationen är riktad uppåt? Vad säger Newtons andra lag om skillnaden?',
        },
        '4.230': {
            'a': 'Vilken sida i krafttriangeln ligger intill vinkeln 30°?',
            'b': 'Åt vilka håll pekar de två sidokomposanterna? Hur stora är de jämfört med varandra?',
            'c': 'Vilka komposanter blir kvar när de i sidled har tagit ut varandra?',
            'd': 'Hur stor är den resulterande kraften framåt? Vilken massa ska den accelerera?',
        },
        '4.303': {'b': 'Hur stor är resultanten? Vilken lag ger accelerationen ur kraft och massa?'},
        '4.705': {
            'c': 'Vad gör den dubbla massan med kraften? Vad gör sedan den dubbla accelerationen?',
            'd': 'Vad gör den halverade massan med kraften? Vad gör sedan den fördubblade accelerationen?',
        },
        '5.20': {
            'a': 'Pekar kraften åt samma håll som rörelsen? Hur många joule är en kilojoule?',
        },
        '5.67': {'a': 'Pekar kraften åt samma håll som rörelsen? Hur många joule är en kilojoule?'},
        '5.480': {
            'a': 'Hur långt har hon fallit när hon är 5,00 m över vattnet?',
            'b': 'Hur långt har hon fallit när hon når vattnet? Vad har lägesenergin blivit?',
        },
        '5.588': {
            'a': 'Vilken effekt är nyttig? Är den tillförda effekten större eller mindre?',
            'c': 'Är pumpens nyttiga effekt den som den tar emot eller den som den ger? Vad är verkningsgraden?',
        },
        '6.464': {
            'a': 'Vilken sida trycker mest när kvicksilvret står lägst på gassidan?',
            'b': 'Vad säger det om gasens tryck att kvicksilvret står högst på gassidan?',
        },
        '7.31': {
            'a': 'Vilken temperatur i kelvin har 0 °C? Hur långt över den ligger 210 °C?',
            'b': 'Vilken temperatur i kelvin har 0 °C? Hur långt över den ligger 450 K?',
        },
        '9.105': {
            'b': 'Vilket masstal och atomnummer får dotterkärnan? Vilket grundämne är det?',
            'c': 'Vad blir 211 och 89 när alfapartikeln har lämnat kärnan?',
        },
        '9.341': {'a': 'Hur många becquerel är 8,0 PBq? Hur många kärnor behövs för den aktiviteten, och vad väger var och en?'},
        '9.329': {
            'a': 'Vilken laddning har en u-kvark, och vilken har en d-kvark? Vad gör en d-kvark med summan?',
            'b': 'Vilket tecken har d-kvarkens laddning? Kan baryonen innehålla en u-kvark och ändå få laddningen −1 e?',
        },
    },
    'fy2': {
        '6.51': {'b': 'Hur lång är färdtiden i markens system? Hur lång är halveringstiden där?'},
        '6.57': {
            'a': 'Hur långt är det fram och tillbaka? Hur lång tid tar resan enligt den som stannar på jorden?',
            'b': 'Hur lång tid tar resan enligt jorden? Går den resande tvillingens klocka snabbare eller långsammare?',
        },
        '1.89': {
            'c': 'Hur långt från mitten ligger ytterkanten? Hur hör farten ihop med vinkelhastigheten?',
            'd': 'Hur långt från mitten ligger innerkanten? Blir farten större eller mindre där?',
        },
        '2.370': {
            'a': 'Vilken grundton har röret? Vilka multipler av den är möjliga, och vilken är den första över 500 Hz?',
            'b': 'Vilka multipler av grundtonen är möjliga i ett halvöppet rör? Vilken är den sista under 1 500 Hz?',
        },
        '4.367': {
            'a': 'Hur stor är skillnaden mellan \\(\\dfrac{1}{1^2}\\) och \\(\\dfrac{1}{2^2}\\)? Vad ska den multipliceras med?',
            'c': 'Hur stor är skillnaden mellan \\(\\dfrac{1}{2^2}\\) och \\(\\dfrac{1}{3^2}\\)? Är linjens våglängd längre än i Lymanserien?',
            'd': 'Hur stor är skillnaden mellan \\(\\dfrac{1}{3^2}\\) och \\(\\dfrac{1}{4^2}\\)? Är fotonens energi större eller mindre än i Balmerserien?',
        },
        '4.398': {
            'b': 'Vilken sida av brytningslagen känner du? Blir vinkeln i sirapen större eller mindre än 42,0°?',
            'c': 'Vilken vinkel ligger i luften? Är den större eller mindre än 9,80°?',
        },
        '4.430': {
            'a': 'Hur stor är produkten \\(n\\lambda\\) vid 30,0°? Ger den lägre eller den högre ordningen den längre våglängden?',
            'b': 'Hur stor är produkten \\(n\\lambda\\) vid 30,0°? Vilken ordning ger den kortaste våglängden som finns i ljuset?',
        },
        '4.442': {
            'a': 'Hur stor är gitterkonstanten? Vilken våglängd har violett ljus?',
            'b': 'Hur stor är gitterkonstanten? Vilken våglängd har rött ljus, och böjs det av mer eller mindre än violett?',
        },
        '4.468': {
            'a': 'Hur många kelvin är temperaturerna? Vilken potens av temperaturen beror effekten på?',
            'b': 'Hur många gånger så hög är 34,0 °C som 20,0 °C, räknat i kelvin? Vad blir det upphöjt till fyra?',
        },
        '4.483': {
            'a': 'Hur hör en fotons energi ihop med våglängden? Hur många joule är en elektronvolt?',
            'b': 'Hur många gånger kortare är UV-ljusets våglängd? Vad gör det med fotonens energi?',
        },
    },
}


def byt_led(q, par):
    """Sätter ledtrådarna i `par` på kortet och delarna."""
    kvar = dict(par)
    if '' in kvar:
        gammal, ny = q['ledtrad'], '<p>%s</p>' % kvar.pop('')
        q['ledtrad'] = ny
        for d in q.get('spelDelar') or []:
            if d.get('ledtrad') == gammal:
                d['ledtrad'] = ny
    for d in q.get('spelDelar') or []:
        e = d['etikett'].rstrip(')')
        if e in kvar:
            d['ledtrad'] = '<p>%s</p>' % kvar.pop(e)
    if kvar:
        print('delen finns inte:', q['id'], sorted(kvar))


if __name__ == '__main__':
    for kurs, kort in LED.items():
        k = Kortbyte(kurs)
        for i, par in kort.items():
            q = copy.deepcopy(k.kopia(i))
            byt_led(q, par)
            if q != k.kopia(i):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
