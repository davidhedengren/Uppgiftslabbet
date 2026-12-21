r"""Kvalitetslyft fas 5, Ma1: grafisk_ekvationslosning, andra delen (2.242–2.473, 6.12–6.72, 2.632–2.645; 44 uppgifter,
2026-12-21).

Alla avläsningar är kontrollerade mot figurerna och alla digitala svar är omräknade. Serien 2.458–2.473 hade samma
facittext och samma ledtråd i varje uppgift. Varje uppgift har nu en egen ledtråd och en kontroll i rutnätet som
bygger på just den grafen. 6.12–6.72 har steglistor som visar hur GeoGebra används och hur svaret kontrolleras.
I 2.632–2.645 är dubbla rader (”Kontroll: …” under rubriken ”Kontrollera …”) borta, pilarna är delade på egna rader och
pq-formeln står i rubriken. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-grafisk-ekv-b-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, ers, rub, delf, andringar, kor, sla_ihop  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'grafisk_ekvationslosning'
RAD = r'\]</div><div class="facit-matte">\['
PQ = r'\(x=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'
PQT = r'\(t=-\frac{p}{2}\pm\sqrt{\left(\frac{p}{2}\right)^2-q}\)'


def byt_t(g, *par):
    t = g['t']
    for o, n in par:
        assert t.count(o) == 1, (g.get('id'), o)
        t = t.replace(o, n)
    return t


def kontroll(text):
    return li('Kontroll i rutnätet', p(text))


# ---------------------------------------------------------------- sammanhang och raka linjer

def u_2_242(g):
    return enkel([
        li('Där grafen är vågrät ändras inte sträckan', p(r'Resenären står stilla mellan \(t=2\) och \(t=3\) timmar.')),
        li('Hela den vågräta delen ligger på 120 km', mt(r'2\le t\le3')),
    ], 'Från 2 h till 3 h.',
        t=byt_t(g, ('Grafen visar den körda sträckan s(t) under en resa. Under vilket tidsintervall är s(t) = 120 km?',
                    r'Grafen visar den körda sträckan \(s(t)\) under en resa. Under vilket tidsintervall är '
                    r'\(s(t)=120\) km?')))


def u_2_261(g):
    return enkel([
        li('Den streckade linjen visar 18 °C'),
        li('Linjen möter grafen vid 6 timmar', mt(r't=6')),
        li('Kontroll', p(r'Temperaturen börjar på 6 °C och ökar 2 °C per timme: \(6+2\cdot6=18\).')),
    ], '6 timmar.')


def u_2_458(g):
    return enkel([
        li(r'Den streckade linjen \(y=5\) skär grafen en gång'),
        li('Läs av x-koordinaten i skärningspunkten', mt(r'x=3')),
        kontroll(r'Grafen skär y-axeln vid \(-1\) och stiger 2 för varje steg åt höger: \(-1+2\cdot3=5\).'),
    ], r'\(x=3\)', ledtrad='Följ den streckade linjen tills den möter grafen. Gå sedan lodrätt ned till x-axeln.')


def u_2_459(g):
    return enkel([
        li(r'Den streckade linjen \(y=1\) möter grafen till höger om y-axeln'),
        li('Läs av x-koordinaten', mt(r'x=3')),
        kontroll(r'Grafen skär y-axeln vid 4 och sjunker 1 för varje steg åt höger: \(4-3=1\).'),
    ], r'\(x=3\)', ledtrad='Grafen sjunker åt höger. Var har den kommit ned till höjden 1?')


def u_2_460(g):
    return enkel([
        li(r'Den streckade linjen \(y=3\) möter den flacka grafen långt till höger'),
        li('Läs av x-koordinaten', mt(r'x=4')),
        kontroll(r'Grafen skär y-axeln vid 1 och stiger 1 för vartannat steg åt höger: \(1+0{,}5\cdot4=3\).'),
    ], r'\(x=4\)', ledtrad=r'Grafen stiger långsamt. Gå längs linjen \(y=3\) ända tills den når grafen.')


def u_2_461(g):
    return enkel([
        li(r'Den streckade linjen \(y=-5\) ligger under x-axeln', p('Den möter grafen till vänster om y-axeln.')),
        li('Läs av x-koordinaten', mt(r'x=-1')),
        kontroll(r'Grafen skär y-axeln vid \(-2\) och stiger 3 för varje steg åt höger: \(-2+3\cdot(-1)=-5\).'),
    ], r'\(x=-1\)', ledtrad=r'Linjen \(y=-5\) ligger under x-axeln. På vilken sida om y-axeln möter den grafen?')


def u_2_462(g):
    return enkel([
        li(r'Den streckade linjen \(y=-1\) ligger strax under x-axeln'),
        li('Läs av x-koordinaten där den möter grafen', mt(r'x=2')),
        kontroll(r'Grafen skär y-axeln vid 3 och sjunker 2 för varje steg åt höger: \(3-2\cdot2=-1\).'),
    ], r'\(x=2\)', ledtrad=r'Grafen korsar x-axeln och fortsätter nedåt. Var når den höjden \(-1\)?')


def u_2_463(g):
    return enkel([
        li(r'\(f(x)=0\) betyder att grafen ligger på x-axeln', p(r'Linjen \(y=0\) är själva x-axeln.')),
        li(r'Grafen skär x-axeln där \(x=-2\)', mt(r'x=-2')),
        kontroll(r'Grafen skär y-axeln vid 2 och stiger 1 för varje steg åt höger: \(2+(-2)=0\).'),
    ], r'\(x=-2\)', ledtrad='Höjden 0 är x-axeln. Var korsar grafen den?')


def u_2_464(g):
    return enkel([
        li(r'Graferna skär varandra i \((2,\ 3)\)'),
        li(r'\(f(x)=g(x)\) där graferna är lika höga', p('Ekvationen frågar efter x-koordinaten.'), mt(r'x=2')),
        kontroll(r'\(f\) skär y-axeln vid 1 och stiger 1 per steg, \(g\) skär den vid 5 och sjunker 1 per steg. '
                 r'Vid \(x=2\) ger båda 3.'),
    ], r'\(x=2\)', ledtrad='Leta upp punkten där den blå och den röda linjen korsar varandra.')


def u_2_465(g):
    return enkel([
        li(r'Graferna skär varandra i \((2,\ 1)\)'),
        li('Lösningen är x-koordinaten, inte höjden 1', mt(r'x=2')),
        kontroll(r'\(f\) ger \(-3+2\cdot2=1\) och \(g\) ger \(3-2=1\) vid \(x=2\).'),
    ], r'\(x=2\)', ledtrad='Vilken av skärningspunktens koordinater svarar på frågan, x eller y?')


def u_2_466(g):
    return enkel([
        li(r'Graferna skär varandra till vänster om y-axeln, i \((-2,\ 1)\)'),
        li('Läs av x-koordinaten med tecken', mt(r'x=-2')),
        kontroll(r'\(f\) ger \(2+0{,}5\cdot(-2)=1\) och \(g\) ger \(-1-(-2)=1\) vid \(x=-2\).'),
    ], r'\(x=-2\)', ledtrad='Skärningen ligger till vänster om y-axeln. Glöm inte tecknet.')


def u_2_467(g):
    return enkel([
        li(r'Graferna skär varandra i \((-1,\ 3)\)'),
        li('Läs av x-koordinaten', mt(r'x=-1')),
        kontroll(r'\(f\) ger \(1-2\cdot(-1)=3\) och \(g\) ger \(4+(-1)=3\) vid \(x=-1\).'),
    ], r'\(x=-1\)', ledtrad='Graferna korsar varandra nära y-axeln. På vilken sida om den?')


def u_2_468(g):
    return enkel([
        li(r'Den branta grafen \(f\) går genom origo och möter \(g\) i \((2,\ 6)\)'),
        li('Läs av x-koordinaten', mt(r'x=2')),
        kontroll(r'\(f\) stiger 3 per steg: \(3\cdot2=6\). \(g\) skär y-axeln vid 4 och stiger 1 per steg: \(4+2=6\).'),
    ], r'\(x=2\)', ledtrad='Den ena grafen går genom origo. Var möter den den andra grafen?')


def u_2_469(g):
    return enkel([
        li(r'\(f(x)=0\) där grafen skär x-axeln'),
        li(r'Grafen skär x-axeln där \(x=3\)', mt(r'x=3')),
        kontroll(r'Grafen börjar i \((0,\ -6)\) och stiger 2 för varje steg åt höger: \(-6+2\cdot3=0\).'),
    ], r'\(x=3\)', ledtrad='Grafen börjar långt under x-axeln. Var når den upp till höjden 0?')


def u_2_470(g):
    return enkel([
        li('Höjden 0 är x-axeln', p('Grafen skär x-axeln till vänster om y-axeln.')),
        li('Läs av x-koordinaten', mt(r'x=-2')),
        kontroll(r'Grafen skär y-axeln vid \(-2\) och sjunker 1 för varje steg åt höger: \(-2-(-2)=0\).'),
    ], r'\(x=-2\)', ledtrad='Grafen sjunker åt höger. På vilken sida om y-axeln ligger den på höjden 0?')


def u_2_471(g):
    return enkel([
        li(r'Linjen \(y=3\) skär parabeln på två ställen'),
        li('Läs av x-koordinaterna', mt(r'x=-1'), mt(r'x=3')),
        li('Kontroll med symmetrin',
           p(r'Parabelns lägsta punkt ligger vid \(x=1\). Lösningarna \(-1\) och 3 ligger lika långt från 1, '
             'två steg åt var sitt håll.')),
    ], r'\(x=-1\) och \(x=3\)', ledtrad='Parabeln skär den streckade linjen två gånger. Läs av båda x-värdena.')


def u_2_472(g):
    return enkel([
        li(r'Linjen \(y=3\) skär parabeln strax under toppen'),
        li('Läs av x-koordinaterna', mt(r'x=-1'), mt(r'x=1')),
        li('Kontroll med symmetrin',
           p('Toppen ligger på y-axeln, så lösningarna ligger lika långt från 0 på var sin sida.')),
    ], r'\(x=-1\) och \(x=1\)', ledtrad='Parabeln vänder nedåt med toppen på höjden 4. Var ligger den på höjden 3?')


def u_2_473(g):
    return enkel([
        li(r'Linjen \(y=3\) ligger 4 enheter över parabelns lägsta punkt'),
        li('Läs av x-koordinaterna', mt(r'x=-2'), mt(r'x=2')),
        li('Kontroll med symmetrin',
           p(r'Den lägsta punkten ligger på y-axeln, så \(-2\) och 2 ligger lika långt från 0.')),
    ], r'\(x=-2\) och \(x=2\)',
        ledtrad='Parabeln har sin lägsta punkt på y-axeln. Hur långt åt sidorna måste du gå för att nå höjden 3?')


# ---------------------------------------------------------------- digitala verktyg

def u_6_12(g):
    return enkel([
        li(r'Uppskatta först: \(2^5=32\) och \(2^6=64\)', p('35 ligger strax över 32, så lösningen ligger strax över 5.')),
        li(r'Rita \(y=2^x\) och \(y=35\) och sök skärningen', p('Använd GeoGebras skärningsverktyg.'),
           mt(r'x\approx5{,}13')),
        li('Kontroll', mt(r'2^{5{,}13}\approx35{,}0')),
    ], r'\(x\approx5{,}13\)')


def u_6_32(g):
    return enkel([
        li('Samma värde: sätt modellerna lika', mt(r'80\cdot1{,}05^t=140+2t')),
        li('Rita båda modellerna och läs av skärningen',
           p(r'Rita \(y=80\cdot1{,}05^x\) och \(y=140+2x\) i GeoGebra och använd skärningsverktyget.'),
           mt(r't\approx15{,}6')),
        li('Kontroll', mt(r'A(15{,}6)=80\cdot1{,}05^{15{,}6}\approx171'), mt(r'B(15{,}6)=140+2\cdot15{,}6\approx171')),
    ], r'\(t\approx15{,}6\)')


def u_6_63(g):
    return enkel([
        li('Subtrahera 4,1 från båda leden', mt(r'2{,}7x=15{,}4')),
        li('Dela med 2,7', mt(r'x=\frac{15{,}4}{2{,}7}\approx5{,}70')),
        li('Kontroll', mt(r'2{,}7\cdot5{,}70+4{,}1\approx19{,}5'), p('En digital ekvationslösare ger samma svar.')),
    ], r'\(x\approx5{,}70\)', ledtrad=r'Få bort \(+4{,}1\) först. Vad gör du sedan med 2,7?')


def u_6_64(g):
    return delf(g, (
        [li('Sätt modellen lika med 100', mt(r'300\cdot0{,}90^t=100')),
         li(r'Rita \(y=300\cdot0{,}90^x\) och \(y=100\)', p('Skärningspunkten ger lösningen.'), mt(r't\approx10{,}43'))],
        r'\(t\approx10{,}43\)',
        r'Rita modellen och den vågräta linjen \(y=100\) i samma fönster. Var skär de varandra?'
    ), (
        [li('Pröva heltalen på var sin sida om 10,43',
            mt(r'M(10)=300\cdot0{,}90^{10}\approx104{,}6'), mt(r'M(11)=300\cdot0{,}90^{11}\approx94{,}1')),
         li(r'Mängden är under 100 först när \(t=11\)')],
        '11 tidsenheter.',
        r'Mängden minskar hela tiden. Pröva de två heltal som ligger närmast lösningen till \(M(t)=100\).'
    ))


def u_6_65(g):
    return enkel([
        li(r'Rita \(y=500\cdot0{,}92^x\) och \(y=300\)', p('Kurvan sjunker från 500 och passerar 300 en gång.')),
        li('Läs av skärningens x-koordinat', mt(r't\approx6{,}13')),
        li('Kontroll', mt(r'500\cdot0{,}92^{6{,}13}\approx300')),
    ], r'\(t\approx6{,}13\)')


def u_6_66(g):
    return delf(g, (
        [li(r'Vid \(t=0\) är båda modellerna 500', mt(r'A(0)=B(0)=500')),
         li(r'Rita båda modellerna för \(0\le t\le20\)', p('Skärningsverktyget ger en skärning till.'),
            mt(r't\approx10{,}07'))],
        r'\(t=0\) och \(t\approx10{,}07\)'
    ), (
        [li('Pröva en tid mellan skärningarna', mt(r'A(5)=500+80\cdot5=900'), mt(r'B(5)=500\cdot1{,}10^5\approx805')),
         li('Pröva en tid efter den andra skärningen', mt(r'A(15)=500+80\cdot15=1700'),
            mt(r'B(15)=500\cdot1{,}10^{15}\approx2089'))],
        r'A är störst för \(0\lt t\lt10{,}07\) och B är störst för \(t\gt10{,}07\).'
    ))


def u_6_67(g):
    return enkel([
        li('I skärningspunkten är y-värdena lika', mt(r'2{,}5x+5=23-1{,}1x')),
        li(r'Samla \(x\) i vänstra ledet', mt(r'3{,}6x=18')),
        li('Dela med 3,6', mt(r'x=5')),
    ], r'\(x=5\)', ledtrad='I skärningspunkten har båda linjerna samma y-värde.')


def u_6_68(g):
    return delf(g, (
        [li(r'Den linjära modellens värde vid \(t=8\)', mt(r'L(8)=100+10\cdot8=180')),
         li('Den exponentiella modellen ska också ge 180', mt(r'100(1+p)^8=180'), mt(r'(1+p)^8=1{,}8')),
         li(r'Lös grafiskt: rita \(y=x^8\) och \(y=1{,}8\)', p('Skärningen ger förändringsfaktorn.'),
            mt(r'1+p\approx1{,}0762'), mt(r'p\approx0{,}0762'))],
        r'\(p\approx0{,}0762\), alltså cirka 7,62 %'
    ), (
        [li('Båda modellerna börjar på 100', mt(r'L(0)=E(0)=100')),
         li(r'Villkoret i a) ger en skärning till vid \(t=8\)',
            p('En rät linje och en exponentiell kurva kan skära varandra högst två gånger.'))],
        r'\(t=0\) och \(t=8\)'
    ), (
        [li('Pröva en tid mellan skärningarna', mt(r'L(4)=140'), mt(r'E(4)=100\cdot1{,}0762^4\approx134')),
         li(r'Pröva en tid efter \(t=8\)', mt(r'L(12)=220'), mt(r'E(12)=100\cdot1{,}0762^{12}\approx241'))],
        r'L är störst för \(0\lt t\lt8\) och E är störst för \(t\gt8\).'
    ))


def u_6_69(g):
    return delf(g, (
        [li(r'Rita \(y=4{,}5x-7{,}2\) och \(y=23{,}4\)', p('Skärningspunkten har x-koordinaten 6,8.'), mt(r'x=6{,}8')),
         li('Samma sak med räkning', mt(r'4{,}5x=30{,}6'), mt(r'x=6{,}8'))],
        r'\(x=6{,}8\)',
        r'Rita vänstra och högra ledet som två grafer, eller få bort \(-7{,}2\) först.'
    ), (
        [li('I skärningspunkten är y-värdena lika', mt(r'2{,}4x+1{,}5=9-1{,}1x')),
         li(r'Samla \(x\) i vänstra ledet', mt(r'3{,}5x=7{,}5'), mt(r'x=\frac{7{,}5}{3{,}5}\approx2{,}14')),
         li(r'Sätt in \(x\) i en av linjerna', mt(r'y=2{,}4\cdot2{,}14+1{,}5\approx6{,}64'))],
        r'\((2{,}14;\ 6{,}64)\)',
        r'I skärningspunkten är y-värdena lika. När du har \(x\), sätt in det i en av linjerna.'
    ), (
        [li(r'Sätt in \(x=6{,}8\) i vänstra ledet', mt(r'4{,}5\cdot6{,}8-7{,}2=30{,}6-7{,}2=23{,}4')),
         li('Vänstra ledet blir lika med högra ledet', p(r'Därför är \(x=6{,}8\) en lösning.'))],
        r'Sätt in \(x=6{,}8\) i ekvationen. Vänstra ledet blir 23,4, alltså lika med högra ledet.',
        'Vad händer om du sätter in lösningen i ekvationen?'
    ))


def u_6_70(g):
    return enkel([
        li('Jämför leden i några punkter', mt(r'x=0:\ 100\gt50'), mt(r'x=5:\ 161\lt175'), mt(r'x=20:\ 673\gt550')),
        li('Kurvorna byter ordning två gånger',
           p(r'Graferna skär alltså varandra två gånger. GeoGebra ger ungefär \(x=3{,}68\) och \(x=15{,}46\).')),
    ], 'Två.')


def u_6_71(g):
    return enkel([
        li(r'Rita \(y=120\cdot1{,}06^x\) och \(y=180\)', p('Skärningspunkten ger lösningen.'), mt(r't\approx6{,}96')),
        li('Kontroll', mt(r'120\cdot1{,}06^{6{,}96}\approx180')),
    ], r'\(t\approx6{,}96\)')


def u_6_72(g):
    return enkel([
        li('Addera 3,2 till båda leden', mt(r'4{,}7x=22{,}1')),
        li('Dela med 4,7', mt(r'x=\frac{22{,}1}{4{,}7}\approx4{,}70')),
        li('Kontroll', mt(r'4{,}7\cdot4{,}70-3{,}2\approx18{,}9')),
    ], r'\(x\approx4{,}70\)', ledtrad=r'Få bort \(-3{,}2\) först. Vad gör du sedan med 4,7?')


# ---------------------------------------------------------------- 2.632–2.645: punktvisa ändringar

def u_2_633(g):
    return sla_ihop(ers(g, _=[(r'(-2)^2=4=-2+6,\quad 3^2=9=3+6', r'(-2)^2=4=-2+6' + RAD + r'3^2=9=3+6')]),
                    dict(ledtrad=p(r'Var skär parabeln \(y=x^2\) den räta linjen? Läs av x-koordinaterna.')))


def u_2_634(g):
    return ers(g, _=[
        (r'Skärningen ligger strax efter \(t=3\). Kontroll med pq-formeln:', r'Skärningen ligger strax efter \(t=3\).'),
        rub('Kontrollera med räkning: skriv ekvationen på pq-form', r'Kontroll: skriv ekvationen på formen \(t^2+pt+q=0\)'),
        (r'1{,}5t^2+2t-20=0\Rightarrow t^2+\tfrac43t-\tfrac{40}3=0', r'1{,}5t^2+2t-20=0' + RAD + r't^2+\tfrac43t-\tfrac{40}3=0'),
        rub('pq-formeln; bara den positiva tiden är rimlig', 'pq-formeln: ' + PQT),
        (r'\approx3{,}0\]</div></li>', r'\approx3{,}0\]</div><p>Bara den positiva tiden är rimlig.</p></li>'),
    ])


def u_2_638(g):
    return sla_ihop(ers(g, _=[
        rub('Kontrollera genom att lösa ekvationen algebraiskt', 'Kontroll med pq-formeln: ' + PQ),
        (r'x^2-2x-8=0\Rightarrow(x-4)(x+2)=0', r'x^2-2x-8=0' + RAD + r'x=1\pm\sqrt{1+8}=1\pm3'),
    ]), dict(ledtrad=p(r'Graferna skär varandra två gånger, en gång på var sida om y-axeln. Vilka x har punkterna?')))


def u_2_639(g):
    return ers(g, _=[(r'<p>Kontroll: \(3\cdot1{,}5^{3{,}42}\approx12{,}0\).</p>',
                      r'<div class="facit-matte">\[3\cdot1{,}5^{3{,}42}\approx12{,}0\]</div>')])


def u_2_641(g):
    return ers(g, _=[
        (r'<li><p class="facit-rubrik">Skriv ekvationen på pq-form</p>',
         r'<li><p class="facit-rubrik">Linjen \(s=40\) skär kurvan två gånger</p>'
         r'<p>Avläsningen ger ungefär \(t=2{,}8\) och \(t=7{,}2\).</p></li>'
         r'<li><p class="facit-rubrik">Kontroll: skriv ekvationen på formen \(t^2+pt+q=0\)</p>'),
        (r'2t^2-20t+40=0\Rightarrow t^2-10t+20=0', r'2t^2-20t+40=0' + RAD + r't^2-10t+20=0'),
        rub('pq-formeln ger två lösningar', 'pq-formeln: ' + PQT),
        (r't=5\pm\sqrt5\approx2{,}8\quad\text{eller}\quad7{,}2', r't=5\pm\sqrt5' + RAD + r't\approx2{,}8\ \text{eller}\ t\approx7{,}2'),
    ])


def u_2_642(g):
    return ers(g, _=[(r'<p>\(t^2\)-termerna tar ut varandra:</p>', ''),
                     (r'10t=15\Rightarrow t=1{,}5', r'10t=15' + RAD + r't=1{,}5')])


def u_2_643(g):
    return ers(g, _=[(r'<p>Kontroll: \(h(3{,}0)=1{,}8+42-44{,}2\approx-0{,}4\), nära 0.</p>',
                      r'<div class="facit-matte">\[h(3{,}0)=1{,}8+42-44{,}2\approx-0{,}4\]</div><p>Det är nära 0.</p>')])


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
