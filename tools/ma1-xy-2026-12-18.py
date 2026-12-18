"""Gemensamma Ma1-uppgifter om linjer och priser. Torrkör först, skriv med --skriv."""
import json
import re
import sys
from pathlib import Path
from a_uppgifter_hjalp import p, li, mt, m, facit, delad

FIL = Path(__file__).resolve().parents[1] / 'uppgifterma1.js'
with FIL.open(encoding='utf-8', newline='') as fh:
    src = fh.read()
start, slut = src.index('['), src.rindex(']')
bank = json.loads(src[start:slut+1])
index = {q['id']: q for q in bank}
valda = set()


def kort(uid):
    q = index[uid]
    assert q['kurs'] == ['1a', '1b', '1c'] and uid not in valda
    valda.add(uid)
    return q


def steg(rubrik, *rader):
    return li(rubrik, *(p(rad[1:]) if rad.startswith('#') else mt(rad) for rad in rader))


def delkort(fr, tips, svar, *lista, extra=''):
    return fr, p(tips), facit(lista, svar), extra


def en(uid, text, tips, svar, *lista, **ändra):
    q = kort(uid)
    assert 'spelDelar' not in q
    q.update(t=text if text.startswith('<') else p(text), ledtrad=p(tips), s=facit(lista,svar), **ändra)
    return q


def flera(uid, intro, delar, **ändra):
    q = kort(uid)
    assert len(delar) == len(q['spelDelar'])
    gemensam = intro if intro.startswith('<') else p(intro)
    q.update(t=gemensam+''.join(p(f'{et}) {d[0]}') for et,d in zip('abc',delar)),
             spelIntro=gemensam, ledtrad=delar[0][1], s=delad([d[2] for d in delar]), **ändra)
    for d,(fr,tips,lösning,extra) in zip(q['spelDelar'],delar):
        fråga = (extra+' ' if extra else '') + fr
        d.update(t=gemensam+p(fråga), ledtrad=tips, s=lösning)
        if 'fraga' in d:
            d['fraga'] = fråga
    return q


def tabell(xs,ys):
    def rad(namn,v):
        return '<tr><th scope="row">'+namn+'</th>'+''.join('<td>'+str(t).replace('-', '−')+'</td>' for t in v)+'</tr>'
    return '<table class="data"><tbody>'+rad('x',xs)+rad('y',ys)+'</tbody></table>'


def formel(uid, text, tips, facittext, svar, *lista):
    en(uid,text,tips,m(facittext)+'.',*lista,rättSvar=svar,svarFormat='uttryck',svarstyp='uttryck')


flera('2.29','En trafikskola tar 1 800 kr i fast avgift och 620 kr per körlektion.',[
    delkort('Skriv en formel för priset y kr för x körlektioner.',
        'Vilket belopp betalar du bara en gång?',m('y=620x+1800')+'.',
        steg('Priset för x körlektioner',r'620\cdot x=620x'),
        steg('Lägg till den fasta avgiften','y=620x+1800')),
    delkort('Sara betalade totalt 9 240 kr. Hur många körlektioner tog hon?',
        'Dra först bort den fasta avgiften.','12 körlektioner.',
        steg('Det som gick till lektionerna',r'9240-1800=7440\ \mathrm{kr}'),
        steg('Antalet lektioner',r'x=7440/620=12')),
    delkort('Vad betyder k och m för priset på trafikskolan?',
        'Jämför priset för två och tre lektioner. Vad ändras?',
        'k är priset per lektion och m är den fasta avgiften.',
        steg('Jämför med '+m('y=kx+m'),'y=620x+1800'),
        steg('Priset för en lektion till','#Priset ökar med 620 kr. Avgiften på 1 800 kr är densamma oavsett antalet lektioner.'),
        extra='Priset för x lektioner är '+m('y=620x+1800')+' kr.')
],rättSvar=['y=620*x+1800',12,None],svarEtiketter=list('abc'),svarEnhet=[None,'lektioner',None])

flera('2.31','Du hyr en bil i ett dygn för 420 kr. I priset ingår 120 km. Varje kilometer därutöver kostar 2,80 kr.',[
    delkort('Skriv en formel för priset y kr när du kör högst 120 km och en när du kör längre. Låt x vara antalet kilometer du kör.',
        'Hur många kilometer betalar du extra för om du kör 150 km?',
        'Upp till 120 km är '+m('y=420')+'. För längre sträckor är '+m(r'y=420+2{,}80(x-120)')+'.',
        steg('De första 120 km ingår','y=420'),
        steg('Om du kör mer än 120 km','#Du betalar extra för '+m('x-120')+' km.',r'y=420+2{,}80(x-120)')),
    delkort('Du får köra högst 600 km under dygnet. Vilka värden kan x ha?',
        'Tänk på både den kortaste och den längsta tillåtna sträckan.',
        m(r'0\le x\le 600')+'.',
        steg('Gränser för körsträckan','#Du kan låta bilen stå eller köra upp till 600 km. Båda gränserna ingår.'),
        extra='x är antalet kilometer du kör.')
],svarEtiketter=list('ab'))

q70 = flera('2.70','En tank innehåller 600 liter vatten. De första 4 minuterna rinner lika mycket vatten ut varje minut. Sedan rinner det ut hälften så mycket per minut. Efter 10 minuter finns 320 liter kvar.',[
    delkort('Hur många liter rinner ut per minut under de första 4 minuterna?',
        'De sista 6 minuterna rinner lika mycket vatten ut som under 3 minuter i början.',
        '40 liter per minut.',
        steg('Vattnet som har runnit ut',r'600-320=280\ \mathrm{liter}'),
        steg('Räkna om till minuter med den högre takten','4+6/2=7','280/7=40')),
    delkort('Skriv två formler för hur många liter y som finns kvar efter x minuter. En ska gälla de första 4 minuterna och en de följande 6 minuterna.',
        'Hur mycket vatten finns kvar efter 4 minuter? Hur många minuter har sedan gått med den lägre takten?',
        m('y=600-40x')+' under de första 4 minuterna och '+m('y=520-20x')+' under de följande 6 minuterna.',
        steg('De första 4 minuterna','y=600-40x',r'600-40\cdot4=440'),
        steg('Sedan rinner det ut 20 liter per minut','y=440-20(x-4)','y=520-20x'),
        extra='De första 4 minuterna rinner det ut 40 liter per minut.'),
    delkort('Gör en tabell som visar hur många liter y som finns kvar efter 0, 4 och 10 minuter.',
        'Startmängden och slutmängden står i texten. Räkna ut mängden efter 4 minuter.',
        '600 liter, 440 liter och 320 liter.',
        steg('Efter 4 minuter',r'600-40\cdot4=440'),
        li('x i minuter och y i liter',tabell([0,4,10],[600,440,320])),
        extra='De första 4 minuterna rinner det ut 40 liter per minut.')
],rättSvar=[40,['y=600-40*x','y=520-20*x'],[600,440,320]],svarEtiketter=list('abc'))
q70['spelDelar'][1]['svarEtiketter']=['0 ≤ x ≤ 4','4 < x ≤ 10']
q70['spelDelar'][2]['svarEtiketter']=['x = 0','x = 4','x = 10']

flera('2.93','Ett abonnemang kostar y kr i månaden. Om du använder tjänsten x extra gånger blir priset '+m('y=59+12x')+'.',[
    delkort('Hur mycket betalar du om du använder tjänsten 8 extra gånger?',
        'Ersätt x med antalet extra gånger.','155 kr.',
        steg('Priset vid 8 extra tillfällen',r'y=59+12\cdot8','y=59+96=155')),
    delkort('Vad betalar du en månad när du inte använder tjänsten någon extra gång? Förklara varför.',
        'Vad blir x den månaden?','59 kr. Det är den fasta avgiften.',
        steg('Utan extra användning är x noll',r'y=59+12\cdot0=59'),
        steg('Den fasta avgiften','#Du betalar månadsavgiften även utan extra användning.'))
],svarEtiketter=list('ab'),svarEnhet=['kr',None])

en('2.106','Vilken formel ger en rät linje när du ritar grafen?',
   'Vilken formel kan skrivas som y = kx + m?',m('y=5x-2')+'.',
   steg('Jämför med '+m('y=kx+m'),'y=5x-2','#Här är k lika med 5 och m lika med −2.'),
   alternativ=[
     dict(txt=m(r'y=5\cdot2^x'),ratt=False,kommentar='Här är x en exponent. När x ökar med 1 fördubblas y.'),
     dict(txt=m('y=5x-2'),ratt=True),
     dict(txt=m('y=5x^2-2'),ratt=False,kommentar='Här finns x². Grafen blir en böjd kurva.')])

flera('2.107','Vattendjupet i en hamn minskar med lika mycket varje timme under ett dygn. Klockan 06.00 är djupet 3,8 m och klockan 15.00 är det 2,9 m.',[
    delkort('Skriv en formel för djupet y meter när det har gått x timmar sedan midnatt.',
        'Hur mycket minskar djupet på 9 timmar? Räkna sedan bakåt från klockan 06.00.',
        m('y=4{,}4-0{,}1x')+'.',
        steg('Minskningen per timme',r'(3{,}8-2{,}9)/9=0{,}1'),
        steg('Djupet vid midnatt',r'3{,}8+6\cdot0{,}1=4{,}4'),
        steg('Djupet efter x timmar','y=4{,}4-0{,}1x')),
    delkort('Hur många timmar efter midnatt är djupet 2,5 m?',
        'Hur lång tid tar det att gå från 2,9 m till 2,5 m?',
        '19 timmar efter midnatt, alltså klockan 19.00.',
        steg('Sätt y lika med 2,5','4{,}4-0{,}1x=2{,}5'),
        steg('Tiden efter midnatt','x=1{,}9/0{,}1=19'),
        extra='Djupet y meter efter x timmar är '+m('y=4{,}4-0{,}1x')+'.')
],rättSvar=['y=4.4-0.1*x',19],svarEtiketter=list('ab'),svarEnhet=[None,'h'])

en('2.110','Du hyr en maskin i x timmar. Priset y kr ges av '+m('y=275x+650')+'. Hur stor är den fasta avgiften?',
   'Vilken del av priset är densamma oavsett hur länge du hyr maskinen?','650 kr.',
   steg('Den fasta delen av priset','#Timpriset 275 kr multipliceras med x. Beloppet 650 kr läggs till en gång.'),
   rättSvar=650,svarFormat='numeriskt',svarEnhet='kr')

flera('2.113','En klass betalar 2 400 kr för lokal och DJ till ett disco. Biljetterna kostar 60 kr styck.',[
    delkort('Hur stor blir vinsten om klassen säljer 80 biljetter?',
        'Dra bort kostnaden för lokal och DJ från biljettintäkterna.','2 400 kr.',
        steg('Pengar från 80 biljetter',r'80\cdot60=4800'),
        steg('Vinsten i kronor','4800-2400=2400')),
    delkort('Skriv en formel för vinsten y kr om klassen säljer x biljetter.',
        'Hur mycket får klassen in på x biljetter?',m('y=60x-2400')+'.',
        steg('Biljettintäkterna i kronor',r'60\cdot x=60x'),
        steg('Dra bort utgifterna','y=60x-2400')),
    delkort('Hur många biljetter måste klassen minst sälja för att gå med vinst?',
        'Hur många biljetter täcker precis utgifterna?','41 biljetter.',
        steg('Så många biljetter täcker kostnaden','2400/60=40'),
        steg('Första biljetten som ger vinst','#Vid 40 biljetter är vinsten noll. Det behövs en till.'))
],rättSvar=[2400,'y=60*x-2400',41],svarFormat=['numeriskt','uttryck','heltal'],svarEnhet=['kr',None,'biljetter'],svarEtiketter=list('abc'))


flera('2.115','Vatten rinner ur en tank i jämn takt. Efter 2 minuter finns 84 liter kvar och efter 7 minuter finns 54 liter kvar.',[
    delkort('Skriv en formel för hur många liter y som finns kvar efter x minuter.',
        'Börja med att räkna ut hur mycket som rinner ut på 5 minuter.',
        m('y=96-6x')+'.',
        steg('Antal liter som rinner ut per minut','(84-54)/(7-2)=6'),
        steg('Från början fanns det fler än 84 liter',r'84+2\cdot6=96'),
        steg('Efter x minuter','y=96-6x')),
    delkort('Efter hur många minuter finns hälften av vattnet kvar?',
        'Hur många liter fanns i tanken när x var noll?','8 minuter.',
        steg('Hälften av 96 liter','96/2=48'),
        steg('Sätt y lika med 48','96-6x=48','x=48/6=8'),
        extra='Efter x minuter finns '+m('y=96-6x')+' liter kvar.')
],rättSvar=['y=96-6*x',8],svarEtiketter=list('ab'),svarEnhet=[None,'min'])

en('2.132','Två företag hyr ut maskiner. Båda tar en fast avgift och ett timpris. Hos företag A kostar 4 timmar 610 kr och 10 timmar 970 kr. Företag B tar 250 kr i fast avgift och 75 kr per timme. För vilka tider x i timmar är A billigare än B?',
   'Jämför vad 4 och 10 timmar kostar hos A. Vad kostar de 6 extra timmarna?',
   'A är billigare när '+m('x&gt;8')+', alltså vid mer än 8 timmar.',
   steg('Timpriset hos A','(970-610)/(10-4)=60'),
   steg('Den fasta avgiften hos A',r'610-4\cdot60=370'),
   steg('När är priset hos A lägre?','370+60x&lt;250+75x','120&lt;15x','x&gt;8'))

en('2.148','Ett bud kör x kilometer. Priset y kr ges av '+m('y=12x+85')+'. Vad betyder 12 och 85?',
   'Vilket tal hör ihop med antalet kilometer?',
   'Det kostar 12 kr per kilometer och den fasta avgiften är 85 kr.',
   steg('En kilometer till','#När x ökar med 1 ökar priset med 12 kr.'),
   steg('Priset när x är noll',r'y=12\cdot0+85=85'))

def mobil(a,b):
    return p('Två mobilabonnemang har olika priser. Formlerna visar månadens pris y kr för x extra samtalsminuter.')+p('A. '+m(a)+'<br>B. '+m(b))


flera('2.153',mobil('y=199+1{,}20x','y=99+2{,}00x'),[
    delkort('Vid hur många extra minuter kostar abonnemangen lika mycket?',
        'Sätt de två priserna lika.','125 extra minuter.',
        steg('Samma pris för A och B','199+1{,}20x=99+2x'),
        steg('Ta bort 99 och 1,20x från båda sidor','100=0{,}80x','x=125')),
    delkort('Vilket abonnemang blir billigast om du ringer mer än så? Förklara varför.',
        'Jämför vad ytterligare en minut kostar.',
        'A är billigast eftersom varje extra minut kostar mindre hos A.',
        steg('Priset efter att abonnemangen kostat lika mycket',
             '#En minut till kostar 1,20 kr hos A och 2 kr hos B. Då ökar priset långsammare hos A.'),
        extra='Priserna är lika vid 125 extra minuter.')
],svarEtiketter=list('ab'),svarEnhet=['min',None])

formel('2.243','Ett fulladdat batteri innehåller 900 Wh. Varje timme går det åt 55 Wh. Skriv en formel för hur mycket energi y Wh som finns kvar efter x timmar.',
       'Ska mängden energi öka eller minska med tiden?',
       'y=900-55x','y=900-55*x',
       steg('Energin som gått åt på x timmar',r'55\cdot x=55x'),
       steg('Dra bort den från 900 Wh','y=900-55x'))

q254 = flera('2.254','En taxi tar 55 kr i startavgift och 16 kr per kilometer.',[
    delkort('Skriv en formel för priset y kr om du åker x kilometer.',
        'Börja med priset för själva sträckan och lägg till startavgiften.',
        m('y=16x+55')+'.',
        steg('Priset för x kilometer',r'16\cdot x=16x'),
        steg('Lägg till 55 kr för resan','y=16x+55')),
    delkort('Vad betyder k och m i formeln för priset?',
        'Vilket tal står framför x? Vad står kvar när x är noll?',
        'k är priset per kilometer och m är startavgiften.',
        steg('Priset för en kilometer till','#Priset ökar med 16 kr per kilometer. Det ger k = 16.'),
        steg('Priset vid start',r'y=16\cdot0+55=55','#Startavgiften ger m = 55.'),
        extra='Priset för x kilometer är '+m('y=16x+55')+' kr.')
])
alt = q254['spelDelar'][1]['alternativ']
alt[0]['kommentar']='I formeln står 16 framför x. Det är alltså 16 som multipliceras med antalet kilometer.'
alt[2]['kommentar']='Sträckan är x kilometer och priset är y kr. Priset ändras med sträckan.'
alt[3]['kommentar']='För att få priset för en viss sträcka behöver du sätta in antalet kilometer i stället för x.'
q254['rättSvar'][0]='y=16*x+55'

en('2.384',p('Tabellen visar tre punkter på en rät linje.')+tabell([0,4,10],['−3',5,17])+p('Vad är y när x = 7?'),
   '7 ligger mitt emellan 4 och 10. Var ligger då y?',m('y=11')+'.',
   steg('Mitt emellan 4 och 10','#På en rät linje ligger också y mitt emellan 5 och 17.'),
   steg('Medelvärdet av 5 och 17','y=(5+17)/2=11'))
en('2.386','Linjen '+m('y=kx+4')+' går genom punkten '+m('(3,10)')+'. Vad är k?',
   'Sätt in 3 i stället för x och 10 i stället för y.',m('k=2')+'.',
   steg('Sätt in punkten i '+m('y=kx+4'),'10=3k+4'),
   steg('Dra bort 4 och dela med 3','3k=6','k=2'))
en('2.387','Punkten '+m('(2,1)')+' ligger på linjen '+m('y=-3x+m')+'. Bestäm m.',
   'Punkten ger dig både x och y.',m('m=7')+'.',
   steg('Sätt in x = 2 och y = 1',r'1=-3\cdot2+m'),
   steg('Lägg till 6 på båda sidor','m=1+6=7'))
en('2.388','På linjen '+m('y=kx-2')+' är y = 18 när x = 5. Vilket är k-värdet?',
   'Börja med att lägga till 2 på båda sidor.',m('k=4')+'.',
   steg('Använd x = 5 och y = 18','18=5k-2'),
   steg('Lägg till 2 och dela med 5','5k=20','k=4'))
en('2.390','Linjerna '+m('y=2x+m')+' och '+m('y=-x+17')+' har samma y-värde när x = 4. Vad är m?',
   'Börja med linjen där du känner till båda talen.',m('m=5')+'.',
   steg('Läs ut y ur den andra formeln','y=-4+17=13'),
   steg('Använd samma y i den första formeln',r'13=2\cdot4+m','m=13-8=5'))

en('2.409','Du hyr en cykel i x timmar. Priset y kr är '+m('y=75+12x')+'. Vad betyder talet 75?',
   'Vilket belopp betalar du bara en gång?','75 kr är startavgiften.',
   steg('Dela upp priset','#12 kr tillkommer för varje timme. De 75 kronorna är samma belopp oavsett hur länge du hyr cykeln.'))

en('2.433',p('Punkterna i tabellen ligger på en rät linje.')+tabell([1,3,5,7],[9,2,'−5','?'])+p('Vilket y-värde saknas?'),
   'Jämför de tre första kolumnerna. Hur mycket ändras y varje gång x ökar med 2?',
   m('y=-12')+'.',
   steg('Två steg i x-led','2-9=-7','-5-2=-7'),
   steg('Från x = 5 till x = 7','y=-5-7=-12'))

en('2.437','Det kostar y kr att hyra en släpvagn i x timmar. Priset är '+m('y=250+90x')+'. Vad kostar varje extra timme?',
   'Vilket tal multipliceras med antalet timmar?','90 kr per timme.',
   steg('En timme till','#När x ökar med 1 ökar priset med 90 kr. Avgiften på 250 kr är densamma.'),svarEnhet='kr')

en('2.440','En bassäng fylls med vatten. Efter x minuter finns y liter i bassängen enligt '+m('y=300+250x')+'. Hur mycket vatten fanns där från början?',
   'Hur många minuter har gått vid starten?','300 liter.',
   steg('Vid starten är x = 0',r'y=300+250\cdot0=300'),svarEnhet='liter')

flera('2.441','En hantverkare tar 600 kr för att köra ut och 480 kr per arbetstimme.',[
    delkort('Skriv en formel för priset y kr för x timmars arbete.',
        'Vilket av beloppen betalar du för varje timme?',m('y=480x+600')+'.',
        steg('Arbetet kostar 480 kr per timme',r'480\cdot x=480x'),
        steg('Lägg till resan','y=480x+600')),
    delkort('Hur många hela timmars arbete räcker 4 000 kr till som mest?',
        'Dra bort priset för resan innan du räknar ut hur många timmar pengarna räcker till.',
        '7 hela timmar.',
        steg('Pengar kvar till arbete','4000-600=3400'),
        steg('Bara hela timmar räknas',r'3400/480\approx7{,}08','#Pengarna räcker till 7 timmar men inte till 8.'))
],rättSvar=['y=480*x+600',7],svarEnhet=[None,'h'],svarEtiketter=list('ab'))

flera('2.442','Ett företag vill spara el. Efter x månader räknar företaget med att använda y kWh per månad. Formeln är '+m('y=4200-85x')+'.',[
    delkort('Efter hur många månader blir y noll enligt formeln?',
        'Sätt in 0 i stället för y.','Efter ungefär 49,4 månader.',
        steg('När y är noll','0=4200-85x'),steg('Antalet månader',r'x=4200/85\approx49{,}4')),
    delkort('För vilka värden på x är både tiden och elanvändningen minst noll?',
        'Vid starten är x = 0. När börjar formeln ge negativa tal?',
        m(r'0\le x\le 4200/85')+', alltså från starten till ungefär 49,4 månader.',
        steg('Tiden börjar vid noll',r'x\ge0'),
        steg('Elanvändningen får inte bli negativ',r'4200-85x\ge0',r'x\le4200/85')),
    delkort('Kan företaget lita på formeln hela den tiden bara för att y inte är negativt? Förklara.',
        'Måste företaget kunna spara lika mycket el varje månad?',
        'Nej. Minskningen kan avta långt innan y når noll.',
        steg('Formeln räknar med samma minskning varje månad',
             '#Maskiner som måste vara i gång kan göra att företaget snart inte kan minska elanvändningen med ytterligare 85 kWh.'),
        extra='Formeln ger minst noll fram till ungefär 49,4 månader.')
],svarEtiketter=list('abc'))


en('6.56','En taxiresa på x kilometer kostar y kr enligt '+m('y=65+18x')+'. Varför kan x inte vara negativt här?',
   'Vad mäter x under resan?','x är en körsträcka och kan inte vara negativ.',
   steg('Sträckan i kilometer','#När resan börjar har taxin kört 0 km. Varje kilometer gör sträckan längre.'))

formel('6.87','En taxi tar 75 kr i startavgift och 14 kr per kilometer. Skriv en formel för priset y kr om du åker x kilometer.',
       'Vad kostar x kilometer innan du lägger till startavgiften?',
       'y=14x+75','y=14*x+75',
       steg('Priset för sträckan',r'14\cdot x=14x'),
       steg('Lägg till 75 kr vid start','y=14x+75'))

formel('6.91','Ett mobilabonnemang kostar 129 kr i månaden. Varje extra minut kostar 0,60 kr. Skriv en formel för priset y kr en månad med x extra minuter.',
       'Vilket belopp betalar du även när du inte använder några extra minuter?',
       'y=129+0{,}60x','y=129+0.60*x',
       steg('Priset för x extra minuter',r'0{,}60\cdot x=0{,}60x'),
       steg('Lägg till månadsavgiften','y=129+0{,}60x'))

q140 = flera('6.140',mobil('y=129+0{,}80x','y=189+0{,}30x'),[
    delkort('Vid hur många extra minuter är priset lika för A och B?',
        'Hur mycket skiljer de fasta avgifterna? Hur mycket skiljer minutpriserna?',
        '120 extra minuter.',
        steg('Samma pris','129+0{,}80x=189+0{,}30x'),
        steg('Skillnaden per minut ska täcka 60 kr','0{,}50x=60','x=120')),
    delkort('Vilket abonnemang är billigast om du ringer färre extra minuter än så?',
        'Jämför priserna utan några extra minuter.','A.',
        steg('Jämför de fasta avgifterna','#A kostar 129 kr från början och B kostar 189 kr. A är billigare fram till 120 extra minuter.'),
        extra='Priserna är lika vid 120 extra minuter.'),
    delkort('Vilket abonnemang är billigast om du ringer fler extra minuter än så?',
        'Vilket pris ökar minst för varje ny minut?','B.',
        steg('Jämför priset för nästa minut','#A ökar med 80 öre per minut och B med 30 öre. B är därför billigare efter 120 extra minuter.'),
        extra='Priserna är lika vid 120 extra minuter.')
],svarEtiketter=list('abc'),svarEnhet=['min',None,None])
q140.pop('kgInstruktion',None)
q140['spelDelar'][0].pop('kgInstruktion',None)


def bygg():
    assert len(valda) == 29
    original = json.loads(src[start:slut+1])
    nl = '\r\n' if '\r\n' in src else '\n'
    ut = src
    for gammal in original:
        uid = gammal['id']
        if uid not in valda or index[uid] == gammal:
            continue
        assert '2026-12-18-xy' != gammal.get('ändrad'), uid
        mönster = r'^  \{\r?\n    "id": "'+re.escape(uid)+'",'
        träff = re.search(mönster,ut,re.M)
        assert träff, uid
        a = träff.start()+2
        obj,b = json.JSONDecoder().raw_decode(ut,a)
        assert obj == gammal
        index[uid]['ändrad'] = '2026-12-18-xy'
        text = json.dumps(index[uid],ensure_ascii=False,indent=2).replace('\n',nl+'  ')
        ut = ut[:a]+text+ut[b:]
    assert json.loads(ut[start:ut.rindex(']')+1]) == bank
    print(len(valda),'granskade,',sum(g != n for g,n in zip(original,bank)),'ändrade')
    if '--skriv' in sys.argv and ut != src:
        with FIL.open('w',encoding='utf-8',newline='') as fh:
            fh.write(ut)


if __name__ == '__main__':
    bygg()
