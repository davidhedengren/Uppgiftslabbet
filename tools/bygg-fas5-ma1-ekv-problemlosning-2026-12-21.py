r"""Kvalitetslyft fas 5, Ma1a kapitel 1, området `ekv_problemlosning` (2026-12-21).

Ändringar:
- Facit som var punktlistor utan rubriker får steglistor: en variabel och vad den betyder, ekvationen som texten ger,
  lösningen med det som görs i båda leden och en kontroll i situationen.
- Mallrubrikerna ”Kalla det okända talet x och ställ upp en ekvation” och ”Gör samma sak i båda leden” byts mot
  rubriker som säger vad som händer i just den uppgiften.
- Rader med `\qquad` delas i separata rader.
- 1.949: ”hon” blir ”Anna”.

Svaren är oförändrade. Logg: agent/KVALITETSLYFT_FAS5_MA1_2026-12-16.md. Test:
tools/kvalitetslyft-fas5-ma1-2026-12-16.test.js.

  python tools/bygg-fas5-ma1-ekv-problemlosning-2026-12-21.py [--skriv]
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li, delad  # noqa: E402
from fas5_hjalp import enkel, ers, rub, lt_delar, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'ekv_problemlosning'
RAD = r'\]</div><div class="facit-matte">\['


def har(g, fras):
    """Skydd mot att skriptet körs på en annan version av uppgiften. Jämför den synliga texten utan taggar."""
    def ren(x):
        return re.sub(r'\s+', ' ', re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', x, flags=re.S).replace('\u00a0', ' '))
    assert ren(fras) in ren(g['t']), (g['id'], fras)


def _rader(s):
    for m in re.finditer(r'\\qquad', s):
        fore = s[:m.start()]
        assert fore.rfind(r'\[') > fore.rfind(r'\]'), 'qquad utanför display-matematik'
    return re.sub(r',?\\qquad\s*', lambda _: RAD, s)


def _form(g):
    if not g.get('spelDelar'):
        ny = _rader(g['s'])
        assert ny != g['s'], g['id']
        return dict(s=ny)
    nya = [_rader(d['s']) for d in g['spelDelar']]
    return dict(s=delad(nya), delar=[dict(s=n) for n in nya])


# 1.05–1.479 och 1.948–1.949: blandade textproblem.

def u_1_45(g):
    har(g, r'Den nya rektangelns omkrets är 46 cm.')
    return enkel([
        li(r'Uttryck den ursprungliga längden med bredden',
           p(r'Låt den ursprungliga bredden vara \(x\) cm. Längden är 4 cm längre, \(x+4\) cm.')),
        li(r'Längden kortas med 2 cm och bredden ökas med 3 cm',
           mt(r'\text{ny längd}=x+4-2=x+2'), mt(r'\text{ny bredd}=x+3')),
        li(r'Omkretsen \(O=2l+2b\) för den nya rektangeln är 46 cm',
           mt(r'2(x+2)+2(x+3)=46'), mt(r'4x+10=46'), mt(r'4x=36'), mt(r'x=9')),
        li(r'De ursprungliga sidorna',
           mt(r'\text{bredd}=9\,\mathrm{cm}'), mt(r'\text{längd}=9+4=13\,\mathrm{cm}')),
        li(r'Jämför areorna med \(A=l\cdot b\)',
           p(r'Den nya rektangeln har sidorna \(11\) cm och \(12\) cm.'),
           mt(r'A_{\text{före}}=13\cdot9=117\,\mathrm{cm^2}'), mt(r'A_{\text{efter}}=11\cdot12=132\,\mathrm{cm^2}'),
           mt(r'132-117=15\,\mathrm{cm^2}')),
    ], r'Bredden var 9 cm och längden 13 cm. Den nya arean är 15 cm² större.')


def u_1_47(g):
    har(g, r'En rektangels omkrets är 70 cm och längden är 3 cm större än bredden.')
    return enkel([
        li(r'Uttryck längden med bredden', p(r'Låt bredden vara \(x\) cm. Då är längden \(x+3\) cm.')),
        li(r'Omkretsen \(O=2l+2b\) är 70 cm: varje sida ingår två gånger',
           mt(r'2x+2(x+3)=70'), mt(r'4x+6=70')),
        li(r'Subtrahera 6 och dela med 4', mt(r'4x=64'), mt(r'x=16')),
        li(r'Längden och kontroll av omkretsen', mt(r'16+3=19'), mt(r'2\cdot16+2\cdot19=32+38=70')),
    ], r'Bredden är 16 cm och längden 19 cm.')


def u_1_49(g):
    har(g, r'Vilket x gör uttryckets värde lika med 8?')
    return enkel([
        li(r'Villkoret skrivs som en ekvation', mt(r'4(x+3)-(7+x)=8')),
        li(r'Multiplicera in 4 och ta bort minusparentesen',
           p(r'Minustecknet framför parentesen byter tecken på båda termerna i den.'),
           mt(r'4x+12-7-x=8'), mt(r'3x+5=8')),
        li(r'Subtrahera 5 och dela med 3', mt(r'3x=3'), mt(r'x=1')),
        li(r'Kontroll: sätt in \(x=1\) i uttrycket', mt(r'4(1+3)-(7+1)=16-8=8')),
    ], r'\(x=1\)')


def u_1_108(g):
    har(g, r'Intäkten är 1 510 kr.')
    return enkel([
        li(r'Uttryck båda antalen med en variabel',
           p(r'Låt \(x\) vara antalet vuxenbiljetter. Av de 14 biljetterna är då \(14-x\) ungdomsbiljetter.')),
        li(r'Intäkten är antal gånger pris för varje biljettyp', mt(r'125x+85(14-x)=1\,510')),
        li(r'Multiplicera in 85 och samla \(x\)-termerna',
           mt(r'125x+1\,190-85x=1\,510'), mt(r'40x=320'), mt(r'x=8')),
        li(r'Antalet ungdomsbiljetter och kontroll av intäkten',
           mt(r'14-8=6'), mt(r'8\cdot125+6\cdot85'), mt(r'=1\,000+510=1\,510')),
    ], r'8 vuxenbiljetter och 6 ungdomsbiljetter.')


def u_1_110(g):
    har(g, r'Hur många elever finns i klassen?')
    return enkel([
        li(r'Antalet i klassen', p(r'Låt \(x\) vara antalet pojkar i klassen. Då är flickorna \(x+4\).')),
        li(r'Antalet på plats när tre pojkar och fem flickor är borta',
           mt(r'\text{pojkar: }x-3'), mt(r'\text{flickor: }(x+4)-5=x-1')),
        li(r'Dubbelt så många flickor som pojkar på plats',
           mt(r'x-1=2(x-3)'), mt(r'x-1=2x-6'), mt(r'x=5')),
        li(r'Hela klassen räknas, inte bara de som är på plats',
           mt(r'5+(5+4)=5+9=14'),
           p(r'Kontroll: på plats finns 2 pojkar och 4 flickor, alltså dubbelt så många flickor.')),
    ], r'14 elever.')


def u_1_114(g):
    har(g, r'Vid vilken körsträcka kostar resorna lika mycket?')
    return enkel([
        li(r'Samma pris: sätt uttrycken lika', mt(r'79+12x=39+16x')),
        li(r'Subtrahera \(12x\) och 39 från båda leden', mt(r'40=4x'), mt(r'x=10')),
        li(r'Kontroll: båda priserna vid 10 km', mt(r'79+12\cdot10=199'), mt(r'39+16\cdot10=199')),
    ], r'10 km.')


def u_1_183(g):
    har(g, r'Tre syskon delar 780 kr.')
    return enkel([
        li(r'Uttryck varje syskons del med \(x\)',
           mt(r'\text{yngsta: }x'), mt(r'\text{mellanbarnet: }2x'), mt(r'\text{äldsta: }x+60')),
        li(r'Tillsammans blir delarna 780 kr', mt(r'x+2x+(x+60)=780'), mt(r'4x+60=780')),
        li(r'Subtrahera 60 och dela med 4', mt(r'4x=720'), mt(r'x=180')),
        li(r'Beloppen och kontroll av summan',
           mt(r'2\cdot180=360'), mt(r'180+60=240'), mt(r'180+360+240=780')),
    ], r'Det yngsta får 180 kr, mellanbarnet 360 kr och det äldsta 240 kr.')


def u_1_197(g):
    har(g, r'En kund vill att skillnaden mellan abonnemangen ska vara exakt 30 kr.')
    return enkel([
        li(r'Skillnaden mellan priserna',
           mt(r'A(x)-B(x)'), mt(r'=149+0{,}90x-(239+0{,}30x)'), mt(r'=0{,}60x-90')),
        li(r'Skillnaden 30 kr kan gå åt båda hållen',
           p(r'Antingen är A 30 kr dyrare än B, eller 30 kr billigare.'),
           mt(r'0{,}60x-90=30'), p('eller'), mt(r'0{,}60x-90=-30')),
        li(r'Lös båda ekvationerna',
           mt(r'0{,}60x=120\ \Rightarrow\ x=200'), mt(r'0{,}60x=60\ \Rightarrow\ x=100')),
        li(r'Jämför priserna vid 100 minuter',
           mt(r'A(100)=149+90=239\,\mathrm{kr}'), mt(r'B(100)=239+30=269\,\mathrm{kr}'), p('A är billigast.')),
        li(r'Jämför priserna vid 200 minuter',
           mt(r'A(200)=149+180=329\,\mathrm{kr}'), mt(r'B(200)=239+60=299\,\mathrm{kr}'), p('B är billigast.')),
    ], r'Vid 100 minuter är A billigast, och vid 200 minuter är B billigast.')


def u_1_202(g):
    har(g, r'Hur många av förslagen har rätt omkrets?')
    return enkel([
        li(r'Omkretsen \(O=2a+2b\) för Linns förslag', mt(r'2\cdot9+2\cdot14=18+28=46\,\mathrm{cm}')),
        li(r'Omkretsen för Adams förslag', mt(r'2\cdot8+2\cdot15=16+30=46\,\mathrm{cm}')),
        li(r'Båda förslagen ger 46 cm',
           p(r'En given omkrets bestämmer alltså inte ensam sidlängderna. Alla sidpar med summan 23 cm ger '
             r'omkretsen 46 cm.')),
    ], r'2 förslag.')


def u_1_224(g):
    har(g, r'Vid hur många samtalsminuter kostar de lika mycket?')
    return enkel([
        li(r'Kostnaden är fast avgift plus minutpris gånger antal minuter',
           p(r'Låt \(x\) vara antalet samtalsminuter.'), mt(r'A:\ 99+1{,}50x'), mt(r'B:\ 159+0{,}50x')),
        li(r'Lika kostnader: sätt uttrycken lika', mt(r'99+1{,}50x=159+0{,}50x')),
        li(r'Subtrahera \(0{,}50x\) och 99 från båda leden', mt(r'x+99=159'), mt(r'x=60')),
        li(r'Kontrollera båda abonnemangen',
           mt(r'99+1{,}50\cdot60=189\,\mathrm{kr}'), mt(r'159+0{,}50\cdot60=189\,\mathrm{kr}')),
    ], r'60 samtalsminuter.')


def u_1_273(g):
    har(g, r'Vad kostar en anteckningsbok?')
    return enkel([
        li(r'Priset för böckerna plus pennan', p(r'Låt en anteckningsbok kosta \(x\) kr.'), mt(r'3x+18=93')),
        li(r'Dra bort pennans pris', mt(r'3x=75')),
        li(r'Dela med 3, antalet böcker', mt(r'x=25'), p(r'Kontroll: \(3\cdot25+18=75+18=93\) kr.')),
    ], r'25 kr.')


def u_1_275(g):
    har(g, r'Vad kostade en vara före rabatten om rabatten gällde hela köpet?')
    return enkel([
        li(r'Rabatten dras av en gång från hela köpet',
           p(r'Låt en vara kosta \(x\) kr. Fyra varor kostar \(4x\) kr, och sedan dras 15 kr av.'), mt(r'4x-15=145')),
        li(r'Lägg tillbaka rabatten: priset för fyra varor', mt(r'4x=160')),
        li(r'Dela med 4', mt(r'x=40'), p(r'Kontroll: \(4\cdot40-15=145\) kr.')),
    ], r'40 kr.')


def u_1_276(g):
    har(g, r'Efter hur många minuter finns 48 liter kvar?')
    return enkel([
        li(r'Innehållet efter \(x\) minuter', p(r'Varje minut rinner 8 liter ut:'), mt(r'120-8x')),
        li(r'48 liter ska finnas kvar', mt(r'120-8x=48')),
        li(r'Det ska rinna ut \(120-48=72\) liter', mt(r'8x=72'), mt(r'x=9')),
        li(r'Kontroll: innehållet efter 9 minuter', mt(r'120-8\cdot9=120-72=48')),
    ], r'9 minuter.')


def u_1_277(g):
    har(g, r'Bestäm när alternativen är lika dyra')
    return enkel([
        li(r'Priserna för \(x\) enheter', mt(r'A=79+2{,}50x'), mt(r'B=139+x')),
        li(r'Lika dyra: sätt priserna lika', mt(r'79+2{,}50x=139+x'), mt(r'1{,}50x=60'), mt(r'x=40')),
        li(r'Undersök tecknet på skillnaden',
           mt(r'A-B=1{,}50x-60'),
           p(r'Skillnaden är negativ när \(x\lt40\), alltså är A billigast då. Den är positiv när \(x\gt40\), '
             r'och då är B billigast.')),
        li(r'Tolka för heltal \(x\ge0\)',
           p(r'Vid 40 enheter kostar båda \(139+40=179\) kr. För 0–39 enheter är A billigast, och från 41 '
             r'enheter är B billigast.')),
    ], r'Lika dyra vid 40 enheter. A är billigast för 0–39 enheter och B för 41 enheter eller fler.')


def u_1_464(g):
    har(g, r'Multiplicera ett tal med 3 och subtrahera sedan 7.')
    return enkel([
        li(r'Översätt meningen till en ekvation', p(r'Kalla talet \(x\). Först gånger 3, sedan minus 7:'),
           mt(r'3x-7=26')),
        li(r'Gör den sista operationen baklänges: addera 7', mt(r'3x=33')),
        li(r'Dela med 3', mt(r'x=11'), p(r'Kontroll: \(3\cdot11-7=33-7=26\).')),
    ], r'11')


def u_1_465(g):
    har(g, r'Summan av tre på varandra följande heltal är 72.')
    return enkel([
        li(r'Tre heltal i följd', p(r'Kalla det minsta talet \(x\). De två andra är \(x+1\) och \(x+2\).')),
        li(r'Summan är 72', mt(r'x+(x+1)+(x+2)=72'), mt(r'3x+3=72')),
        li(r'Subtrahera 3 och dela med 3', mt(r'3x=69'), mt(r'x=23')),
        li(r'Kontroll och ett snabbare sätt',
           mt(r'23+24+25=72'),
           p(r'Det mittersta talet är medelvärdet \(\frac{72}{3}=24\), så det minsta är 23.')),
    ], r'23')


def u_1_466(g):
    har(g, r'Hur många kilometer för stort blir kundens svar?')
    return enkel([
        li(r'Kundens beräkning', mt(r'\frac{165}{12}=13{,}75\,\mathrm{km}')),
        li(r'Startavgiften ger ingen körsträcka',
           p(r'Bara \(165-45=120\) kr betalas för kilometrarna.'), mt(r'\frac{120}{12}=10\,\mathrm{km}')),
        li(r'Skillnaden mellan svaren', mt(r'13{,}75-10=3{,}75\,\mathrm{km}'),
           p(r'Felet är startavgiften delad med kilometerpriset, \(\frac{45}{12}=3{,}75\).')),
    ], r'3,75 km för stort.')


def u_1_467(g):
    har(g, r'Det går 4 fler flickor än pojkar.')
    return enkel([
        li(r'Uttryck antalet flickor med antalet pojkar',
           p(r'Låt antalet pojkar vara \(x\). Då är flickorna \(x+4\).')),
        li(r'Alla elever tillsammans är 28', mt(r'x+(x+4)=28'), mt(r'2x+4=28')),
        li(r'Subtrahera 4 och dela med 2', mt(r'2x=24'), mt(r'x=12'),
           p(r'Kontroll: 12 pojkar och 16 flickor är 28 elever, och skillnaden är 4.')),
    ], r'12 pojkar.')


def u_1_468(g):
    har(g, r'Tolka även fallet d = 0.')
    return _form(g)


def u_1_469(g):
    har(g, r'Du har 220 kr.')
    return enkel([
        li(r'Samtalstiden med A för 220 kr',
           mt(r'99+0{,}80x=220'), mt(r'0{,}80x=121'), mt(r'x=\frac{121}{0{,}80}=151{,}25')),
        li(r'Samtalstiden med B för 220 kr',
           mt(r'179+0{,}30x=220'), mt(r'0{,}30x=41'), mt(r'x=\frac{41}{0{,}30}\approx136{,}7')),
        li(r'Jämför samtalstiderna', p(r'A ger längst samtalstid, eftersom \(151{,}25\gt136{,}7\).')),
    ], r'A, 151,25 minuter.')


def u_1_470(g):
    har(g, r'Om 6 år kommer Alva att vara dubbelt så gammal som Bea.')
    return enkel([
        li(r'Åldrarna i dag', p(r'Låt Bea vara \(x\) år. Alva är tre gånger så gammal, \(3x\) år.')),
        li(r'Om 6 år har båda blivit 6 år äldre', mt(r'\text{Bea: }x+6'), mt(r'\text{Alva: }3x+6')),
        li(r'Alva är då dubbelt så gammal som Bea',
           mt(r'3x+6=2(x+6)'), mt(r'3x+6=2x+12'), mt(r'x=6')),
        li(r'Alvas ålder och kontroll', mt(r'3\cdot6=18'),
           p(r'Om 6 år är Bea 12 år och Alva 24 år, alltså dubbelt så gammal.')),
    ], r'Bea är 6 år och Alva 18 år.')


def u_1_471(g):
    har(g, r'En låda innehåller 26 mynt, enkronor och femkronor.')
    return enkel([
        li(r'Börja med att alla 26 mynt är enkronor', mt(r'26\cdot1=26\,\mathrm{kr}')),
        li(r'Varje femkrona i stället för en enkrona ger 4 kr mer',
           p(r'Med \(f\) femkronor är värdet \(26+4f\) kr. Skillnaden mot 26 kr måste därför vara delbar med 4.')),
        li(r'Pröva de föreslagna beloppen', mt(r'78-26=52=4\cdot13'),
           p(r'För 79, 80 och 81 kr blir skillnaden 53, 54 och 55, som inte är delbara med 4.')),
        li(r'Kontroll: 13 femkronor och 13 enkronor', mt(r'13\cdot5+13\cdot1=65+13=78')),
    ], r'78 kr.')


def u_1_472(g):
    har(g, r'Ett belopp ökas först med 25 % och minskas därefter med 30 kr.')
    return enkel([
        li(r'Ökning med 25 %: förändringsfaktorn 1,25',
           p(r'Låt beloppet vara \(x\) kr. Efter ökningen är det \(1{,}25x\) kr, och sedan dras 30 kr bort.'),
           mt(r'1{,}25x-30=70')),
        li(r'Lägg tillbaka de 30 kronorna', mt(r'1{,}25x=100')),
        li(r'Dela med förändringsfaktorn', mt(r'x=\frac{100}{1{,}25}=80'),
           p(r'Kontroll: \(80\cdot1{,}25-30=100-30=70\).')),
    ], r'80 kr.')


def u_1_473(g):
    har(g, r'Vad var det ordinarie priset?')
    return enkel([
        li(r'Efter 20 % rabatt betalar kunden 80 % av priset',
           p(r'Låt det ordinarie priset vara \(x\) kr.'), mt(r'0{,}80x=480')),
        li(r'Dela med 0,80', mt(r'x=\frac{480}{0{,}80}=600')),
        li(r'Kontroll: rabatten är 20 % av 600 kr', mt(r'0{,}20\cdot600=120'), mt(r'600-120=480')),
    ], r'600 kr.')


def u_1_474(g):
    har(g, r'Efter hur många timmar möts de?')
    return enkel([
        li(r'Sträcka = fart gånger tid för båda bilarna',
           p(r'Efter \(t\) timmar har bilarna kört \(80t\) km och \(100t\) km.')),
        li(r'De möts när de tillsammans har kört 300 km', mt(r'80t+100t=300'), mt(r'180t=300')),
        li(r'Dela med 180', mt(r't=\frac{300}{180}=\frac53\approx1{,}67'),
           p(r'\(\frac53\) timme är 1 timme och 40 minuter.')),
    ], r'Efter ungefär 1,67 timmar.')


def u_1_477(g):
    har(g, r'Ett tvåsiffrigt tal har siffersumman 12.')
    return _form(g)


def u_1_478(g):
    har(g, r'Hur fort går båten i stilla vatten, och hur fort rör sig strömmen?')
    return _form(g)


def u_1_479(g):
    har(g, r'Hur mycket får Ali?')
    return enkel([
        li(r'Uttryck allas belopp med Alis',
           p(r'Låt Ali få \(x\) kr. Bea får dubbelt så mycket, \(2x\) kr, och Cem \(2x+300\) kr.')),
        li(r'Tillsammans 4 500 kr', mt(r'x+2x+(2x+300)=4\,500'), mt(r'5x+300=4\,500')),
        li(r'Subtrahera 300 och dela med 5', mt(r'5x=4\,200'), mt(r'x=840')),
        li(r'Kontroll: Bea får 1 680 kr och Cem 1 980 kr', mt(r'840+1\,680+1\,980=4\,500')),
    ], r'840 kr.')


def u_1_948(g):
    har(g, r'Tre äpplen med samma styckpris kostar tillsammans 21 kr.')
    return enkel([
        li(r'Styckpriset gånger antalet äpplen är 21 kr', p(r'Låt ett äpple kosta \(x\) kr.'), mt(r'3x=21')),
        li(r'Dela båda leden med 3', mt(r'x=7')),
    ], r'7 kr.')


def u_1_949(g):
    har(g, r'Hur mycket hade hon från början?')
    d = enkel([
        li(r'Startbeloppet plus 20 kr blir 65 kr', p(r'Låt Anna ha \(x\) kr från början.'), mt(r'x+20=65')),
        li(r'Subtrahera 20 från båda leden', mt(r'x=45'), p(r'Kontroll: \(45+20=65\).')),
    ], r'45 kr.')
    d['t'] = g['t'].replace('hade hon från', 'hade Anna från')
    assert d['t'] != g['t']
    for i, dd in enumerate(g.get('spelDelar', [])):
        assert 'hade hon' not in dd.get('t', ''), g['id']
    return d


def _t(g, *byten):
    """Byt fraser i uppgiftstexten (könsneutralt språk). Varje fras ska finnas exakt en gång."""
    t = g['t']
    for o, n in byten:
        assert t.count(o) == 1, (g['id'], o)
        t = t.replace(o, n)
    assert not g.get('spelDelar'), g['id']
    return t


# 1.970–1.1030: textproblem i stigande svårighet.

def u_1_970(g):
    har(g, r'Ett tal multipliceras med 4 och sedan adderas 9.')
    return enkel([
        li(r'Skriv räkneoperationerna i samma ordning som i texten', p(r'Kalla talet \(x\).'), mt(r'4x+9=45')),
        li(r'Gör den sista operationen baklänges: subtrahera 9', mt(r'4x=36')),
        li(r'Gör multiplikationen baklänges: dela med 4', mt(r'x=9'), p(r'Kontroll: \(4\cdot9+9=36+9=45\).')),
    ], r'9')


def u_1_971(g):
    har(g, r'Hur mycket pengar hade Maja från början?')
    return enkel([
        li(r'Vad bullarna kostar tillsammans', mt(r'3\cdot18=54\,\mathrm{kr}')),
        li(r'Startsumman minus bullarna blir 46 kr', p(r'Kalla startsumman \(x\) kr.'), mt(r'x-54=46')),
        li(r'Addera 54 till båda leden', mt(r'x=100'), p(r'Kontroll: \(100-54=46\) kr.')),
    ], r'100 kr.', t=_t(g, ('Maja har en summa pengar. Hon köper', 'Maja köper')))


def u_1_972(g):
    har(g, r'En rektangel har omkretsen 50 cm. Längden är 15 cm.')
    return enkel([
        li(r'Omkretsen är två längder och två bredder', p(r'Kalla bredden \(b\) cm.'), mt(r'2\cdot15+2b=50')),
        li(r'Dra bort de två längderna', mt(r'30+2b=50'), mt(r'2b=20')),
        li(r'Dela med 2', mt(r'b=10'), p(r'Kontroll: \(2\cdot15+2\cdot10=30+20=50\) cm.')),
    ], r'10 cm.')


def u_1_973(g):
    har(g, r'Lina har totalt betalat 580 kr.')
    return enkel([
        li(r'Kostnaden är startavgift plus 30 kr per besök', p(r'Med \(x\) besök är kostnaden \(250+30x\) kr.'),
           mt(r'250+30x=580')),
        li(r'Dra bort startavgiften', mt(r'30x=330')),
        li(r'Dela med priset per besök', mt(r'x=11'), p(r'Kontroll: \(250+30\cdot11=250+330=580\) kr.')),
    ], r'11 besök.', t=_t(g, ('har hon besökt', 'har Lina besökt')))


def u_1_974(g):
    har(g, r'En resa kostade 283 kr.')
    return enkel([
        li(r'Priset är grundavgift plus 14 kr per kilometer', p(r'Kalla sträckan \(x\) km.'), mt(r'45+14x=283')),
        li(r'Det som beror på sträckan: dra bort grundavgiften', mt(r'14x=238')),
        li(r'Dela med kilometerpriset', mt(r'x=17'), p(r'Kontroll: \(45+14\cdot17=45+238=283\) kr.')),
    ], r'17 km.')


def u_1_975(g):
    har(g, r'Summan av ett tal och dess dubbla är 57.')
    return enkel([
        li(r'Talet och dess dubbla', p(r'Kalla talet \(x\). Dess dubbla är \(2x\).'), mt(r'x+2x=57')),
        li(r'Ett tal plus dess dubbla är tre gånger talet', mt(r'3x=57')),
        li(r'Dela med 3', mt(r'x=19'), p(r'Kontroll: \(19+38=57\).')),
    ], r'19')


def u_1_976(g):
    har(g, r'Emil är 4 år äldre än Sara.')
    return enkel([
        li(r'Uttryck Emils ålder med Saras', p(r'Kalla Saras ålder \(x\) år. Emil är \(x+4\) år.')),
        li(r'Tillsammans är de 36 år', mt(r'x+(x+4)=36'), mt(r'2x+4=36')),
        li(r'Subtrahera 4 och dela med 2', mt(r'2x=32'), mt(r'x=16'),
           p(r'Kontroll: Emil är 20 år, och \(16+20=36\).')),
    ], r'16 år.')


def u_1_977(g):
    har(g, r'I en likbent triangel är den tredje vinkeln 40°.')
    return enkel([
        li(r'Vinkelsumman i en triangel är 180°', p(r'Kalla var och en av de lika stora vinklarna \(x\).'),
           mt(r'x+x+40=180')),
        li(r'Dra bort den kända vinkeln', mt(r'2x=140')),
        li(r'Dela med 2', mt(r'x=70'), p(r'Kontroll: 70° + 70° + 40° = 180°.')),
    ], r'70°')


def u_1_978(g):
    har(g, r'Omar betalade 185 kr.')
    return enkel([
        li(r'Kostnaden är fast avgift plus 25 kr per timme', p(r'Kalla antalet timmar \(x\).'),
           mt(r'60+25x=185')),
        li(r'Dra bort den fasta avgiften', mt(r'25x=125')),
        li(r'Dela med timpriset', mt(r'x=5'), p(r'Kontroll: \(60+25\cdot5=60+125=185\) kr.')),
    ], r'5 timmar.', t=_t(g, ('hyrde han cykeln', 'hyrde Omar cykeln')))


def u_1_979(g):
    har(g, r'Hur mycket var notan utan dricks?')
    return enkel([
        li(r'Var och en betalar en tredjedel av notan plus dricks', p(r'Kalla notan \(x\) kr.'),
           mt(r'\frac{x}{3}+20=145')),
        li(r'Dra bort dricksen', mt(r'\frac{x}{3}=125')),
        li(r'Multiplicera med 3 för hela notan', mt(r'x=375'),
           p(r'Kontroll: \(375/3=125\) och \(125+20=145\) kr.')),
    ], r'375 kr.')


def u_1_980(g):
    har(g, r'Hälften av ett tal minskat med 7 är lika med 11.')
    return enkel([
        li(r'Hälften av talet, minskat med 7', p(r'Kalla talet \(x\).'), mt(r'\frac{x}{2}-7=11')),
        li(r'Addera 7 till båda leden', mt(r'\frac{x}{2}=18')),
        li(r'Multiplicera med 2', mt(r'x=36'), p(r'Kontroll: \(36/2-7=18-7=11\).')),
    ], r'36')


def u_1_981(g):
    har(g, r'Hur många minuter tar påfyllningen?')
    return enkel([
        li(r'Vattenmängden efter \(t\) minuter', mt(r'12+1{,}5t')),
        li(r'Behållaren ska innehålla 30 liter', mt(r'12+1{,}5t=30')),
        li(r'Det ska tillföras \(30-12=18\) liter, 1,5 liter per minut', mt(r'1{,}5t=18'), mt(r't=12')),
    ], r'12 minuter.')


def u_1_983(g):
    har(g, r'Hur gammal är sonen nu?')
    return enkel([
        li(r'Åldrarna nu', p(r'Kalla sonens ålder \(x\) år. Anna är tre gånger så gammal, \(3x\) år.')),
        li(r'Om 12 år har båda blivit 12 år äldre', mt(r'\text{sonen: }x+12'), mt(r'\text{Anna: }3x+12')),
        li(r'Anna är då dubbelt så gammal som sonen', mt(r'3x+12=2(x+12)'), mt(r'3x+12=2x+24'), mt(r'x=12')),
        li(r'Kontroll: åldrarna nu och om 12 år', p(r'Nu är de 12 och 36 år. Om 12 år är de 24 och 48 år, och \(48=2\cdot24\).')),
    ], r'12 år.', t=_t(g, ('Om 12 år är hon dubbelt så gammal som han.', 'Om 12 år är Anna dubbelt så gammal som sonen.')))


def u_1_984(g):
    har(g, r'Hur stor är rektangelns area?')
    return enkel([
        li(r'Uttryck längden med bredden', p(r'Kalla bredden \(b\) cm. Längden är \(b+4\) cm.')),
        li(r'Omkretsen \(O=2l+2b\) är 64 cm', mt(r'2b+2(b+4)=64'), mt(r'4b+8=64'), mt(r'b=14')),
        li(r'Sidorna', mt(r'\text{bredd}=14\,\mathrm{cm}'), mt(r'\text{längd}=14+4=18\,\mathrm{cm}')),
        li(r'Frågan gäller arean: \(A=l\cdot b\)', mt(r'A=18\cdot14=252\,\mathrm{cm^2}')),
    ], r'252 cm²')


def u_1_985(g):
    har(g, r'Hur många barnbiljetter köpte de?')
    return enkel([
        li(r'Uttryck båda antalen med en variabel',
           p(r'Kalla antalet barnbiljetter \(x\). Av 9 biljetter är då \(9-x\) vuxenbiljetter.')),
        li(r'Antal gånger pris för båda biljettyperna', mt(r'140(9-x)+90x=1\,060')),
        li(r'Multiplicera in 140 och samla \(x\)-termerna', mt(r'1\,260-50x=1\,060'), mt(r'50x=200'), mt(r'x=4')),
        li(r'Kontroll: 5 vuxenbiljetter och 4 barnbiljetter', mt(r'5\cdot140+4\cdot90'), mt(r'=700+360=1\,060')),
    ], r'4 barnbiljetter.')


def u_1_986(g):
    har(g, r'Hur många tiokronor finns det?')
    return enkel([
        li(r'Uttryck antalet femkronor med antalet tiokronor',
           p(r'Kalla antalet tiokronor \(x\). Av 23 mynt är då \(23-x\) femkronor.')),
        li(r'Myntens sammanlagda värde är 170 kr', mt(r'10x+5(23-x)=170'), mt(r'10x+115-5x=170')),
        li(r'Samla \(x\)-termerna och lös ut \(x\)', mt(r'5x=55'), mt(r'x=11')),
        li(r'Kontroll: 11 tiokronor och 12 femkronor', mt(r'110+60=170')),
    ], r'11 tiokronor.')


def u_1_987(g):
    har(g, r'Vid hur många kWh per månad kostar avtalen lika mycket?')
    return enkel([
        li(r'Månadsavgift plus pris per kWh för båda avtalen', p(r'Kalla förbrukningen \(x\) kWh.'),
           mt(r'A:\ 39+1{,}20x'), mt(r'B:\ 99+0{,}95x')),
        li(r'Lika mycket: sätt uttrycken lika', mt(r'39+1{,}20x=99+0{,}95x')),
        li(r'Subtrahera \(0{,}95x\) och 39 från båda leden', mt(r'0{,}25x=60'), mt(r'x=240')),
        li(r'Kontroll: båda avtalen vid 240 kWh', mt(r'39+1{,}20\cdot240=327\,\mathrm{kr}'),
           mt(r'99+0{,}95\cdot240=327\,\mathrm{kr}')),
    ], r'240 kWh.')


def u_1_988(g):
    har(g, r'Hur lång är sträckan?')
    return enkel([
        li(r'Farterna', p(r'Kalla bussens fart \(v\) km/h. Tåget kör \(v+30\) km/h.')),
        li(r'Sträckan \(s=v\cdot t\) skriven på två sätt', mt(r'\text{bussen: }3v'), mt(r'\text{tåget: }2(v+30)'),
           p('Det är samma sträcka, så uttrycken är lika:'), mt(r'3v=2(v+30)')),
        li(r'Multiplicera in 2 och lös ut \(v\)', mt(r'3v=2v+60'), mt(r'v=60')),
        li(r'Frågan gäller sträckan', mt(r's=3\cdot60=180\,\mathrm{km}'),
           p(r'Kontroll: tåget kör 90 km/h i 2 timmar, alltså också 180 km.')),
    ], r'180 km.')


def u_1_989(g):
    har(g, r'Hur mycket får Cem?')
    return enkel([
        li(r'Uttryck allas andelar med Alis',
           p(r'Kalla Alis del \(x\) kr. Bea får \(2x\) kr och Cem \(2x+200\) kr.')),
        li(r'Tillsammans 2 200 kr', mt(r'x+2x+(2x+200)=2\,200'), mt(r'5x+200=2\,200')),
        li(r'Subtrahera 200 och dela med 5', mt(r'5x=2\,000'), mt(r'x=400')),
        li(r'Frågan gäller Cem', mt(r'2\cdot400+200=1\,000\,\mathrm{kr}'),
           p(r'Kontroll: \(400+800+1\,000=2\,200\) kr.')),
    ], r'1 000 kr.')


def u_1_990(g):
    har(g, r'Leo har fått 14, 17, 12 och 19 poäng på fyra prov.')
    return enkel([
        li(r'Medelvärdet 16 på fem prov kräver summan', mt(r'5\cdot16=80')),
        li(r'Summan av de fyra första proven', mt(r'14+17+12+19=62')),
        li(r'Det femte provet ska ge resten', p(r'Kalla poängen på det femte provet \(x\).'), mt(r'62+x=80'),
           mt(r'x=18')),
    ], r'18 poäng.', t=_t(g, ('behöver han på', 'behöver Leo på')))


def u_1_991(g):
    har(g, r'Efter hur många minuter innehåller poolerna lika mycket vatten?')
    return enkel([
        li(r'Vattenmängden i varje pool efter \(t\) minuter', mt(r'\text{första: }1\,200+150t'),
           mt(r'\text{andra: }3\,000-75t')),
        li(r'Lika mycket: sätt uttrycken lika', mt(r'1\,200+150t=3\,000-75t')),
        li(r'Addera \(75t\) och subtrahera 1 200', mt(r'225t=1\,800'), mt(r't=8')),
        li(r'Kontroll: båda poolerna efter 8 minuter', mt(r'1\,200+150\cdot8=2\,400\,\mathrm{l}'),
           mt(r'3\,000-75\cdot8=2\,400\,\mathrm{l}')),
    ], r'8 minuter.')


def u_1_992(g):
    har(g, r'Hur många kg russin ska användas?')
    return enkel([
        li(r'Blandningens pris och vikt', p(r'Kalla mängden russin \(x\) kg.'),
           mt(r'\text{pris: }2\cdot120+60x=240+60x'), mt(r'\text{vikt: }2+x')),
        li(r'Priset ska vara 80 kr gånger vikten', mt(r'240+60x=80(2+x)'), mt(r'240+60x=160+80x')),
        li(r'Samla \(x\)-termerna i högra ledet', mt(r'80=20x'), mt(r'x=4')),
        li(r'Kontroll: 6 kg för 480 kr', mt(r'240+60\cdot4=480'), mt(r'\frac{480}{6}=80\,\mathrm{kr/kg}')),
    ], r'4 kg.')


def u_1_993(g):
    har(g, r'och suddgummin för 5 kr styck.')
    return enkel([
        li(r'Uttryck antalet pennor med antalet suddgummin',
           p(r'Kalla antalet suddgummin \(x\). Pennorna är dubbelt så många, \(2x\).')),
        li(r'Antal gånger pris för båda varorna', mt(r'8\cdot2x+5x=294'), mt(r'21x=294'), mt(r'x=14')),
        li(r'Frågan gäller pennorna', mt(r'2\cdot14=28'),
           p(r'Kontroll: \(28\cdot8+14\cdot5=224+70=294\) kr.')),
    ], r'28 pennor.',
        t=_t(g, ('Hon köper dubbelt', 'Läraren köper dubbelt'), ('pennor köper hon?', 'pennor köper läraren?')))


def u_1_994(g):
    har(g, r'Hälften av ett tal plus en tredjedel av samma tal är 35.')
    return enkel([
        li(r'Skriv texten som en ekvation', p(r'Kalla talet \(x\).'), mt(r'\frac{x}{2}+\frac{x}{3}=35')),
        li(r'Multiplicera alla termer med 6, så försvinner båda nämnarna', mt(r'3x+2x=210')),
        li(r'Dela med 5', mt(r'5x=210'), mt(r'x=42'), p(r'Kontroll: \(21+14=35\).')),
    ], r'42')


def u_1_995(g):
    har(g, r'Hur lång är den längsta biten?')
    return enkel([
        li(r'Uttryck alla bitar med den första', p(r'Kalla den första biten \(x\) m.'),
           mt(r'x,\quad x+1{,}5,\quad 2x')),
        li(r'Tillsammans är bitarna 12 m', mt(r'x+(x+1{,}5)+2x=12'), mt(r'4x+1{,}5=12'), mt(r'4x=10{,}5'),
           mt(r'x=2{,}625')),
        li(r'Längderna på alla tre bitarna', mt(r'x+1{,}5=4{,}125'), mt(r'2x=5{,}25'),
           p(r'Den tredje biten är längst. Kontroll: \(2{,}625+4{,}125+5{,}25=12\).')),
    ], r'5,25 m.')


def u_1_998(g):
    har(g, r'Hur många böcker för 90 kr köper de?')
    return enkel([
        li(r'Uttryck båda antalen med en variabel',
           p(r'Kalla antalet böcker för 90 kr \(x\). Av 21 böcker kostar då \(21-x\) böcker 135 kr.')),
        li(r'Antal gånger pris för båda sorterna', mt(r'135(21-x)+90x=2\,385')),
        li(r'Multiplicera in 135 och samla \(x\)-termerna', mt(r'2\,835-45x=2\,385'), mt(r'45x=450'),
           mt(r'x=10')),
        li(r'Kontroll: 11 böcker för 135 kr och 10 för 90 kr', mt(r'11\cdot135+10\cdot90'), mt(r'=1\,485+900=2\,385')),
    ], r'10 böcker.')


def u_1_999(g):
    har(g, r'Hur gammal är tränaren?')
    return enkel([
        li(r'Räkna med summan av åldrarna: summa = medelvärde gånger antal', mt(r'11\cdot24=264\,\text{år}')),
        li(r'Med tränaren är de 12 personer med medelåldern 26 år', mt(r'12\cdot26=312\,\text{år}')),
        li(r'Tränarens ålder är skillnaden', p(r'Kalla tränarens ålder \(x\).'), mt(r'264+x=312'), mt(r'x=48')),
    ], r'48 år.')


def u_1_1000(g):
    har(g, r'Hur många av produkt B säljer de?')
    return enkel([
        li(r'Uttryck antalet B med antalet A', p(r'Kalla antalet sålda av A \(x\). Av B säljs \(3x\).')),
        li(r'Vinsten från båda produkterna', mt(r'40x+25\cdot3x=13\,800'), mt(r'115x=13\,800'), mt(r'x=120')),
        li(r'Frågan gäller produkt B', mt(r'3\cdot120=360'),
           p(r'Kontroll: \(40\cdot120+25\cdot360=4\,800+9\,000=13\,800\) kr.')),
    ], r'360 st.')


def u_1_1001(g):
    har(g, r'Hur många mil av resan gick i stadstrafik?')
    return enkel([
        li(r'Uttryck båda sträckorna med en variabel',
           p(r'Kalla sträckan i stadstrafik \(x\) mil. På landsväg körs \(45-x\) mil.')),
        li(r'Förbrukningen på båda delarna är 29 liter', mt(r'0{,}8x+0{,}6(45-x)=29')),
        li(r'Multiplicera in 0,6 och samla \(x\)-termerna', mt(r'0{,}8x+27-0{,}6x=29'), mt(r'0{,}2x=2'),
           mt(r'x=10')),
        li(r'Kontroll: 10 mil i stad och 35 mil på landsväg', mt(r'0{,}8\cdot10+0{,}6\cdot35=8+21=29')),
    ], r'10 mil.')


def u_1_1002(g):
    har(g, r'Vad kostade jackan före rabatten?')
    return enkel([
        li(r'Skillnaden mellan rabatterna är 10 procentenheter av ursprungspriset',
           p(r'Kalla priset före rabatten \(x\) kr. 40 % rabatt ger 10 % av \(x\) mer i rabatt än 30 %.'),
           mt(r'0{,}10x=90')),
        li(r'Dela med 0,10', mt(r'x=900')),
        li(r'Kontroll: priserna efter de två rabatterna', mt(r'0{,}70\cdot900=630\,\mathrm{kr}'),
           mt(r'0{,}60\cdot900=540\,\mathrm{kr}'), mt(r'630-540=90\,\mathrm{kr}')),
    ], r'900 kr.')


def u_1_1003(g):
    har(g, r'Hur många tjugokronor har Kalle?')
    return enkel([
        li(r'Uttryck antalet tiokronor med antalet tjugokronor',
           p(r'Kalla antalet tjugokronor \(x\). Tiokronorna är 5 fler än dubbla antalet, \(2x+5\).')),
        li(r'Myntens sammanlagda värde är 450 kr', mt(r'20x+10(2x+5)=450'), mt(r'40x+50=450')),
        li(r'Subtrahera 50 och dela med 40', mt(r'40x=400'), mt(r'x=10')),
        li(r'Kontroll: 10 tjugokronor och 25 tiokronor', mt(r'200+250=450\,\mathrm{kr}')),
    ], r'10 tjugokronor.')


def u_1_1004(g):
    har(g, r'Efter en prishöjning med 15 % kostar en vara 391 kr.')
    return enkel([
        li(r'Höjning med 15 %: förändringsfaktorn 1,15', p(r'Kalla det gamla priset \(x\) kr.'),
           mt(r'1{,}15x=391')),
        li(r'Dela med förändringsfaktorn', mt(r'x=\frac{391}{1{,}15}=340'),
           p(r'Kontroll: \(340\cdot1{,}15=391\) kr.')),
    ], r'340 kr.')


def u_1_1005(g):
    har(g, r'Efter hur många hela månader har Ella för första gången mer pengar än Noah?')
    return enkel([
        li(r'Pengarna efter \(m\) månader', mt(r'\text{Ella: }800+150m'), mt(r'\text{Noah: }2\,000-90m')),
        li(r'När har de lika mycket?', mt(r'800+150m=2\,000-90m'), mt(r'240m=1\,200'), mt(r'm=5')),
        li(r'Efter 5 månader har de lika mycket, inte mer', mt(r'800+150\cdot5=1\,550'),
           mt(r'2\,000-90\cdot5=1\,550')),
        li(r'Månaden därefter har Ella mer', mt(r'800+150\cdot6=1\,700'), mt(r'2\,000-90\cdot6=1\,460')),
    ], r'Efter 6 månader.')


def u_1_1006(g):
    har(g, r'Talet är 7 gånger så stort som sin siffersumma.')
    return enkel([
        li(r'Ett tvåsiffrigt tal med tiotalssiffran \(a\) och entalssiffran \(b\) är \(10a+b\)',
           p(r'Kalla entalssiffran \(b\). Tiotalssiffran är \(b+3\).'),
           mt(r'10(b+3)+b=11b+30')),
        li(r'Siffersumman', mt(r'(b+3)+b=2b+3')),
        li(r'Talet är 7 gånger siffersumman', mt(r'11b+30=7(2b+3)'), mt(r'11b+30=14b+21'), mt(r'b=3')),
        li(r'Talet och kontroll', p(r'Siffrorna är 6 och 3, så talet är 63.'), mt(r'7\cdot(6+3)=63')),
    ], r'63')


def u_1_1007(g):
    har(g, r'Hur många minuter efter sin start hinner Kim ikapp Alex?')
    return enkel([
        li(r'Tiderna i timmar', p(r'Kalla Kims tid \(t\) timmar. Alex har sprungit 10 minuter längre, '
                                 r'\(t+\frac16\) timmar.')),
        li(r'Samma sträcka \(s=v\cdot t\) när Kim hinner ikapp', mt(r'12t=9\left(t+\frac16\right)'),
           mt(r'12t=9t+1{,}5')),
        li(r'Lös ut \(t\) och omvandla till minuter', mt(r'3t=1{,}5'), mt(r't=0{,}5\,\mathrm{h}=30\,\mathrm{min}'),
           p(r'Kontroll: Kim springer \(12\cdot0{,}5=6\) km och Alex \(9\cdot\frac23=6\) km.')),
    ], r'30 minuter.')


def u_1_1008(g):
    har(g, r'Efter hur många timmar är ljusen lika långa?')
    return enkel([
        li(r'Längden på varje ljus efter \(t\) timmar', mt(r'30-2t'), mt(r'24-1{,}25t')),
        li(r'Lika långa: sätt uttrycken lika', mt(r'30-2t=24-1{,}25t'), mt(r'6=0{,}75t'), mt(r't=8')),
        li(r'Kontroll: ljusen har inte brunnit ut', mt(r'30-2\cdot8=14\,\mathrm{cm}'),
           mt(r'24-1{,}25\cdot8=14\,\mathrm{cm}')),
    ], r'8 timmar.')


def u_1_1009(g):
    har(g, r'Hur gammal är mamman nu?')
    return enkel([
        li(r'För 7 år sedan var mamman 5 gånger så gammal', p(r'Kalla dotterns ålder \(d\) och mammans \(m\).'),
           mt(r'm-7=5(d-7)'), mt(r'm=5d-28')),
        li(r'Om 14 år är mamman dubbelt så gammal', mt(r'm+14=2(d+14)'), mt(r'm=2d+14')),
        li(r'Mammans ålder skriven på två sätt: sätt uttrycken lika', mt(r'5d-28=2d+14'), mt(r'3d=42'),
           mt(r'd=14')),
        li(r'Frågan gäller mamman', mt(r'm=2\cdot14+14=42'),
           p(r'Kontroll: för 7 år sedan 35 och 7 år, om 14 år 56 och 28 år.')),
    ], r'42 år.')


def u_1_1010(g):
    har(g, r'Hur många biljetter såldes i dörren?')
    return enkel([
        li(r'Uttryck båda antalen med en variabel',
           p(r'Kalla antalet biljetter i dörren \(x\). I förköp såldes \(400-x\).')),
        li(r'Intäkten från båda biljettyperna', mt(r'220x+180(400-x)=78\,400')),
        li(r'Multiplicera in 180 och samla \(x\)-termerna', mt(r'40x+72\,000=78\,400'), mt(r'40x=6\,400'),
           mt(r'x=160')),
        li(r'Kontroll: 160 i dörren och 240 i förköp', mt(r'160\cdot220+240\cdot180'), mt(r'=35\,200+43\,200=78\,400')),
    ], r'160 biljetter.')


def u_1_1011(g):
    har(g, r'Bestäm rektangelns bredd.')
    return enkel([
        li(r'Sidorna före och efter ändringen', p(r'Kalla bredden \(b\) cm. Längden är \(b+6\) cm.'),
           p(r'Efter ändringen är längden \(b+9\) cm och bredden \(b-2\) cm.')),
        li(r'Arean \(A=l\cdot b\) är oförändrad', mt(r'(b+9)(b-2)=(b+6)b')),
        li(r'Multiplicera ut båda leden', mt(r'b^2+7b-18=b^2+6b')),
        li(r'\(b^2\) finns i båda leden och tar ut varandra', mt(r'7b-18=6b'), mt(r'b=18')),
        li(r'Kontroll: båda areorna', mt(r'18\cdot24=432\,\mathrm{cm^2}'), mt(r'16\cdot27=432\,\mathrm{cm^2}')),
    ], r'18 cm.')


def u_1_1012(g):
    har(g, r'Om sidan i en kvadrat ökas med 3 cm ökar arean med 51 cm².')
    return enkel([
        li(r'Ökningen är ny area minus gammal area', p(r'Kalla den ursprungliga sidan \(s\) cm.'),
           mt(r'(s+3)^2-s^2=51')),
        li(r'Kvadreringsregeln: \((a+b)^2=a^2+2ab+b^2\)', mt(r's^2+6s+9-s^2=51'), mt(r'6s+9=51')),
        li(r'Subtrahera 9 och dela med 6', mt(r'6s=42'), mt(r's=7')),
        li(r'Kontroll: kvadraten med sidan 10 cm mot sidan 7 cm', mt(r'10^2-7^2=100-49=51')),
    ], r'7 cm.')


def u_1_1013(g):
    har(g, r'Hur mycket måste du sälja för under en månad för att jobben ska ge lika mycket?')
    return enkel([
        li(r'Lönen i jobb B: grundlön plus 6 % av försäljningen', p(r'Kalla försäljningen \(x\) kr.'),
           mt(r'18\,000+0{,}06x')),
        li(r'Lika mycket som i jobb A', mt(r'18\,000+0{,}06x=24\,000'), mt(r'0{,}06x=6\,000')),
        li(r'Dela med 0,06', mt(r'x=\frac{6\,000}{0{,}06}=100\,000')),
    ], r'100 000 kr.')


def u_1_1014(g):
    har(g, r'Hur många minuter efter att pump A startat är tanken full?')
    return enkel([
        li(r'Tiderna för pumparna', p(r'Kalla tiden efter A:s start \(t\) minuter. Pump B har då varit igång '
                                     r'\(t+5\) minuter.')),
        li(r'Tillsammans har pumparna fyllt 900 liter', mt(r'30t+20(t+5)=900'), mt(r'50t+100=900')),
        li(r'Subtrahera 100 och dela med 50', mt(r'50t=800'), mt(r't=16')),
        li(r'Kontroll: A fyller i 16 minuter och B i 21 minuter', mt(r'30\cdot16+20\cdot21'), mt(r'=480+420=900')),
    ], r'16 minuter.')


def u_1_1015(g):
    har(g, r'för att det nya bråket ska bli')
    return enkel([
        li(r'Det nya bråket ska vara \(\frac35\)', p(r'Kalla talet \(x\).'), mt(r'\frac{3+x}{11+x}=\frac35')),
        li(r'Multiplicera båda leden med båda nämnarna', mt(r'5(3+x)=3(11+x)'), mt(r'15+5x=33+3x')),
        li(r'Samla \(x\)-termerna och lös ut \(x\)', mt(r'2x=18'), mt(r'x=9')),
        li(r'Kontroll: addera 9 i täljare och nämnare', mt(r'\frac{3+9}{11+9}=\frac{12}{20}=\frac35')),
    ], r'9')


def u_1_1017(g):
    har(g, r'för att saltlösningen ska få 15 % salt?')
    return enkel([
        li(r'Saltmängden ändras inte när vatten tillsätts', mt(r'0{,}40\cdot12=4{,}8\,\text{liter salt}')),
        li(r'Efter spädningen är 15 % av lösningen salt', p(r'Kalla mängden vatten \(x\) liter.'),
           mt(r'0{,}15(12+x)=4{,}8')),
        li(r'Dela med 0,15 och subtrahera 12', mt(r'12+x=32'), mt(r'x=20')),
    ], r'20 liter.')


def u_1_1018(g):
    har(g, r'Hur långt från sin startpunkt har det långsammare tåget kört när tågen möts?')
    return enkel([
        li(r'Körtiderna', p(r'Kalla det snabbare tågets körtid \(t\) h. Det långsammare har kört '
                           r'\(t+0{,}5\) h.')),
        li(r'Sträckorna \(s=v\cdot t\) är tillsammans 415 km', mt(r'110(t+0{,}5)+130t=415'),
           mt(r'240t+55=415')),
        li(r'Subtrahera 55 och dela med 240', mt(r'240t=360'), mt(r't=1{,}5')),
        li(r'Frågan gäller det långsammare tåget', mt(r'110\cdot(1{,}5+0{,}5)=220\,\mathrm{km}'),
           p(r'Kontroll: det snabbare tåget har kört \(130\cdot1{,}5=195\) km, och \(220+195=415\).')),
    ], r'220 km.')


def u_1_1019(g):
    har(g, r'Bestäm det minsta talet.')
    return enkel([
        li(r'Udda tal i följd skiljer sig med 2', p(r'Kalla det minsta talet \(x\).'),
           mt(r'x,\quad x+2,\quad x+4,\quad x+6')),
        li(r'Summan är 5 mer än tre gånger det största', mt(r'4x+12=3(x+6)+5'), mt(r'4x+12=3x+23'),
           mt(r'x=11')),
        li(r'Kontroll: talen 11, 13, 15 och 17', mt(r'11+13+15+17=56'), mt(r'3\cdot17+5=56')),
    ], r'11')


def u_1_1020(g):
    har(g, r'Vid vilken temperatur visar en Celsius- och en Fahrenheittermometer samma tal?')
    return enkel([
        li(r'Samma tal betyder \(F=C\): ersätt \(F\) med \(C\)', mt(r'C=1{,}8C+32')),
        li(r'Subtrahera \(1{,}8C\) från båda leden', mt(r'-0{,}8C=32')),
        li(r'Dela med \(-0{,}8\)', mt(r'C=-40'), p(r'Kontroll: \(1{,}8\cdot(-40)+32=-72+32=-40\).')),
    ], r'\(-40\) grader.')


def u_1_1021(g):
    har(g, r'Ett tal ökas med 20 % och sedan subtraheras 30.')
    return enkel([
        li(r'Skriv båda beskrivningarna med förändringsfaktorer', p(r'Kalla talet \(x\).'),
           p(r'Ökning med 20 % och sedan minus 30:'), mt(r'1{,}2x-30'),
           p(r'Minskning med 10 %:'), mt(r'0{,}9x')),
        li(r'Resultaten är lika', mt(r'1{,}2x-30=0{,}9x'), mt(r'0{,}3x=30'), mt(r'x=100')),
        li(r'Kontroll: båda beskrivningarna ger 90', mt(r'1{,}2\cdot100-30=90'), mt(r'0{,}9\cdot100=90')),
    ], r'100')


def u_1_1022(g):
    har(g, r'Hur många kulor har Anna från början?')
    return enkel([
        li(r'Antalen från början', p(r'Kalla Annas antal \(a\). Ben har \(84-a\).')),
        li(r'Anna ger Ben 6 kulor', mt(r'\text{Anna: }a-6'), mt(r'\text{Ben: }84-a+6=90-a')),
        li(r'Ben har då dubbelt så många som Anna', mt(r'90-a=2(a-6)'), mt(r'90-a=2a-12'), mt(r'3a=102'),
           mt(r'a=34')),
        li(r'Kontroll: kulorna efter bytet', p(r'Efter bytet har Anna 28 och Ben 56 kulor, och \(56=2\cdot28\).')),
    ], r'34 kulor.')


def u_1_1023(g):
    har(g, r'Hur många elever finns det?')
    return enkel([
        li(r'Antalet böcker skrivet på två sätt', p(r'Kalla antalet elever \(x\).'),
           mt(r'\text{3 böcker var, 8 över: }3x+8'), mt(r'\text{4 böcker var, 12 saknas: }4x-12')),
        li(r'Det är samma antal böcker', mt(r'3x+8=4x-12'), mt(r'x=20')),
        li(r'Kontroll: 68 böcker i båda fallen', mt(r'3\cdot20+8=68'), mt(r'4\cdot20-12=68')),
    ], r'20 elever.')


def u_1_1024(g):
    har(g, r'Hur stor är den största vinkeln?')
    return enkel([
        li(r'Summan av de två andra vinklarna', p(r'Kalla den största vinkeln \(v\). De två andra är '
                                                 r'tillsammans \(v-20\).')),
        li(r'Vinkelsumman i en triangel är 180°', mt(r'v+(v-20)=180'), mt(r'2v=200'), mt(r'v=100')),
        li(r'Kontroll: de två mindre vinklarna', p(r'De två andra vinklarna är tillsammans 80°, och 100° = 80° + 20°.')),
    ], r'100°')


def u_1_1025(g):
    har(g, r'Hur många minuter senare täcker minutvisaren timvisaren för första gången?')
    return enkel([
        li(r'Visarnas fart i grader per minut',
           mt(r'\text{minutvisaren: }\frac{360^\circ}{60}=6^\circ'), mt(r'\text{timvisaren: }\frac{30^\circ}{60}=0{,}5^\circ')),
        li(r'Klockan 3.00 ligger timvisaren 90° före', p(r'Efter \(t\) minuter har minutvisaren vridit \(6t\) '
                                                         r'grader och timvisaren \(90+0{,}5t\) grader från 12.')),
        li(r'Visarna täcker varandra när vinklarna är lika', mt(r'6t=90+0{,}5t'), mt(r'5{,}5t=90'),
           mt(r't=\frac{90}{5{,}5}=\frac{180}{11}\approx16{,}4')),
    ], r'Ungefär 16,4 minuter.')


def u_1_1026(g):
    har(g, r'Hur lång är vägen till skolan?')
    return enkel([
        li(r'Cykeltiden \(t=\frac{s}{v}\) i timmar', p(r'Kalla sträckan \(d\) km.'),
           mt(r'\text{med 15 km/h: }\frac{d}{15}'), mt(r'\text{med 20 km/h: }\frac{d}{20}')),
        li(r'Tiden fram till skolstart skriven på två sätt',
           p(r'10 minuter är \(\frac16\) h och 5 minuter är \(\frac1{12}\) h.'),
           mt(r'\frac{d}{15}-\frac16=\frac{d}{20}+\frac1{12}')),
        li(r'Multiplicera alla termer med 60', mt(r'4d-10=3d+5'), mt(r'd=15')),
        li(r'Kontroll: tiden fram till skolstart i minuter', p(r'Med 15 km/h tar resan 60 minuter, och 60 − 10 = 50. Med 20 km/h tar den '
                          r'45 minuter, och 45 + 5 = 50.')),
    ], r'15 km.', ledtrad=r'Tiden fram till skolstart är densamma i båda fallen. Hur förhåller den sig till '
                          r'cykeltiden med varje fart?',
        t=_t(g, ('Om hon håller 15 km/h kommer hon 10 minuter för sent. Om hon håller 20 km/h kommer hon '
                           '5 minuter för tidigt.',
                           'Med farten 15 km/h kommer Sofia fram 10 minuter för sent, och med farten 20 km/h '
                           'kommer Sofia fram 5 minuter för tidigt.')))


def u_1_1027(g):
    har(g, r'Hur fort rör sig strömmen?')
    return enkel([
        li(r'Farterna relativt land: \(v=\frac{s}{t}\)', mt(r'\text{uppströms: }\frac{24}{3}=8\,\mathrm{km/h}'),
           mt(r'\text{nedströms: }\frac{24}{2}=12\,\mathrm{km/h}')),
        li(r'Båtens egen fart skriven på två sätt', p(r'Kalla strömmens fart \(s\) km/h. Strömmen bromsar '
                                                     r'uppströms och hjälper till nedströms.'),
           mt(r'8+s=12-s')),
        li(r'Lös ut \(s\)', mt(r'2s=4'), mt(r's=2'),
           p(r'Kontroll: båtens fart i stilla vatten är \(8+2=12-2=10\) km/h.')),
    ], r'2 km/h.')


def u_1_1028(g):
    har(g, r'Hur många besök per månad måste Arvid minst göra')
    return enkel([
        li(r'Kostnaden för \(x\) besök med varje alternativ', mt(r'A:\ 400'), mt(r'B:\ 150+35x'),
           mt(r'\text{enstaka: }70x')),
        li(r'A är billigare än B', mt(r'150+35x\gt400'), mt(r'x\gt\frac{250}{35}\approx7{,}1')),
        li(r'A är billigare än enstaka besök', mt(r'70x\gt400'), mt(r'x\gt\frac{400}{70}\approx5{,}7')),
        li(r'Båda villkoren måste gälla, och antalet besök är ett heltal',
           p(r'Det strängaste villkoret är \(x\gt7{,}1\), så minst 8 besök.'),
           p(r'Kontroll: vid 8 besök kostar B 430 kr och enstaka besök 560 kr, mot 400 kr för A.')),
    ], r'8 besök.')


def u_1_1029(g):
    har(g, r'Klockan är exakt 2.00.')
    return enkel([
        li(r'Visarnas fart i grader per minut', mt(r'\text{minutvisaren: }6^\circ'), mt(r'\text{timvisaren: }0{,}5^\circ'),
           p(r'Minutvisaren tar alltså in 5,5° per minut.')),
        li(r'Klockan 2.00 ligger timvisaren 60° före',
           p(r'För den första räta vinkeln ska minutvisaren först komma ikapp och sedan ligga 90° före.')),
        li(r'Minutvisaren ligger 90° före timvisaren', mt(r'6t-(60+0{,}5t)=90'), mt(r'5{,}5t=150'),
           mt(r't=\frac{150}{5{,}5}=\frac{300}{11}\approx27{,}3')),
    ], r'Ungefär 27,3 minuter.')


def u_1_1030(g):
    har(g, r'Hur mycket hade det äldsta syskonet från början?')
    return enkel([
        li(r'Börja från slutet: alla har lika mycket', mt(r'\frac{63}{3}=21\,\mathrm{kr}')),
        li(r'Det äldsta har kvar två tredjedelar', p(r'Kalla det äldstas summa \(x\) kr.'),
           mt(r'\frac{2x}{3}=21'), mt(r'x=31{,}5')),
        li(r'De andra syskonens pengar från början',
           p(r'Det mellersta hade \(21+4=25\) kr. Det yngsta hade \(63-31{,}5-25=6{,}5\) kr.')),
        li(r'Kontroll: det yngsta får en tredjedel av 31,50 kr och 4 kr', mt(r'6{,}5+10{,}5+4=21')),
    ], r'31,50 kr.')


def _kon(g, byten):
    """Könsneutral text: byt hela ord i alla textfält, även delkortens svar och alternativ. Returnerar ändrade fält."""
    def byt(v):
        if isinstance(v, str):
            for o, n in byten:
                v = re.sub(rf'\b{o}\b', n, v)
            return v
        if isinstance(v, list):
            return [byt(x) for x in v]
        if isinstance(v, dict):
            return {k: byt(x) for k, x in v.items()}
        return v
    ut = {k: byt(v) for k, v in g.items() if k != 'spelDelar' and byt(v) != v}
    ut['delar'] = [{k: byt(v) for k, v in d.items() if byt(v) != v} for d in g.get('spelDelar', [])]
    assert ut['delar'] and any(ut['delar']) and 't' in ut, g['id']
    return ut


# 1.1366–1.1385, 1.1773–1.1891 och 8.04: grundläggande textproblem och problemlösning i flera steg.

def u_1_1366(g):
    har(g, r'Vilket tal tänkte hon på?')
    return enkel([
        li(r'Skriv Lisas räkning som en ekvation', p(r'Kalla talet \(x\).'), mt(r'3x+5=26')),
        li(r'Gör additionen baklänges: subtrahera 5', mt(r'3x=21')),
        li(r'Gör multiplikationen baklänges: dela med 3', mt(r'x=7'), p(r'Kontroll: \(3\cdot7+5=21+5=26\).')),
    ], r'7', t=_t(g, ('Lisa tänker på ett tal. Hon multiplicerar det med 3 och adderar 5. Då får hon 26.',
                      'Lisa tänker på ett tal, multiplicerar det med 3 och adderar 5. Då får Lisa 26.'),
                  ('tänkte hon på?', 'tänkte Lisa på?')))


def u_1_1367(g):
    har(g, r'Vad kostar en biljett?')
    return enkel([
        li(r'Fyra biljetter plus serviceavgiften', p(r'Kalla priset för en biljett \(x\) kr.'), mt(r'4x+30=230')),
        li(r'Dra bort serviceavgiften', mt(r'4x=200')),
        li(r'Dela med antalet biljetter', mt(r'x=50'), p(r'Kontroll: \(4\cdot50+30=230\) kr.')),
    ], r'50 kr.')


def u_1_1368(g):
    har(g, r'Vilken ekvation beskriver situationen?')
    return enkel([
        li(r'Startavgiften betalas en gång och månadsavgiften \(x\) gånger', mt(r'200+150x=1\,250')),
        li(r'Varför de andra ekvationerna är fel',
           p(r'\(200x+150\) och \((200+150)x\) räknar startavgiften en gång per månad. I \(150x=1\,250+200\) '
             r'läggs startavgiften till, fast den redan ingår i de 1 250 kronorna.')),
    ], r'\(200+150x=1\,250\)')


def u_1_1369(g):
    har(g, r'En resa kostade 189 kr.')
    return enkel([
        li(r'Startavgift plus 12 kr per kilometer', p(r'Kalla sträckan \(x\) km.'), mt(r'45+12x=189')),
        li(r'Dra bort startavgiften', mt(r'12x=144')),
        li(r'Dela med kilometerpriset', mt(r'x=12'), p(r'Kontroll: \(45+12\cdot12=45+144=189\) kr.')),
    ], r'12 km.')


def u_1_1370(g):
    har(g, r'Mamma är tre gånger så gammal som Leo.')
    return enkel([
        li(r'Uttryck mammas ålder med Leos', p(r'Kalla Leos ålder \(x\) år. Mamma är \(3x\) år.'),
           mt(r'x+3x=48')),
        li(r'Samla termerna och dela med 4', mt(r'4x=48'), mt(r'x=12'),
           p(r'Kontroll: mamma är 36 år, och \(12+36=48\).')),
    ], r'12 år.')


def u_1_1371(g):
    har(g, r'Bestäm x.')
    return ers(g, _=[rub(r'Gör samma sak i båda leden', r'Samla \(x\)-termerna, subtrahera 60 och dela med 3')])


def u_1_1372(g):
    har(g, r'Vid vilken körsträcka kostar firmorna lika mycket?')
    return enkel([
        li(r'Kostnaderna är lika där linjerna skär varandra', mt(r'300+2x=100+4x')),
        li(r'Subtrahera \(2x\) och 100 från båda leden', mt(r'200=2x'), mt(r'x=100')),
        li(r'Kontroll: båda firmorna kostar 500 kr vid 100 km', mt(r'300+2\cdot100=500'),
           mt(r'100+4\cdot100=500')),
    ], r'Vid 100 km.')


def u_1_1373(g):
    har(g, r'Summan av tre heltal som kommer direkt efter varandra är 48.')
    return enkel([
        li(r'Tre heltal i följd: \(x\), \(x+1\) och \(x+2\)', mt(r'x+(x+1)+(x+2)=48')),
        li(r'Samla termerna', mt(r'3x+3=48')),
        li(r'Subtrahera 3 och dela med 3', mt(r'3x=45'), mt(r'x=15'), p(r'Kontroll: \(15+16+17=48\).')),
    ], r'15')


def u_1_1374(g):
    har(g, r'Ella cyklar x km på måndagen')
    return enkel([
        li(r'Tisdagens sträcka är dubbelt så lång, \(2x\) km', mt(r'x+2x=27')),
        li(r'Samla termerna och dela med 3', mt(r'3x=27'), mt(r'x=9'),
           p(r'Kontroll: 9 km och 18 km är tillsammans 27 km.')),
    ], r'9 km.', ledtrad=r'Hur långt cyklar Ella på tisdagen, uttryckt i \(x\)?',
        t=_t(g, ('Totalt cyklar hon 27 km.', 'Totalt cyklar Ella 27 km.'),
             ('Hur långt cyklar hon på måndagen?', 'Hur långt cyklar Ella på måndagen?')))


def u_1_1375(g):
    har(g, r'Hur många bullar finns det i varje påse?')
    return enkel([
        li(r'Fem påsar med \(x\) bullar plus 3 lösa', mt(r'5x+3=43')),
        li(r'Dra bort de lösa bullarna', mt(r'5x=40')),
        li(r'Dela lika på fem påsar', mt(r'x=8'), p(r'Kontroll: \(5\cdot8+3=43\).')),
    ], r'8 bullar.')


def u_1_1376(g):
    har(g, r'Amir har 130 kr i timmen')
    return enkel([
        li(r'Timlön gånger timmar plus bonus', p(r'Kalla antalet timmar \(x\).'), mt(r'130x+200=2\,280')),
        li(r'Dra bort bonusen', mt(r'130x=2\,080')),
        li(r'Dela med timlönen', mt(r'x=16'), p(r'Kontroll: \(130\cdot16+200=2\,080+200=2\,280\) kr.')),
    ], r'16 timmar.', t=_t(g, ('Totalt tjänade han', 'Totalt tjänade Amir'),
                           ('timmar arbetade han?', 'timmar arbetade Amir?')))


def u_1_1377(g):
    har(g, r'När ett tal dubbleras och sedan minskas med 7 blir resultatet 25.')
    return enkel([
        li(r'Dubbla talet minskat med 7', p(r'Kalla talet \(x\).'), mt(r'2x-7=25')),
        li(r'Gör subtraktionen baklänges: addera 7', mt(r'2x=32')),
        li(r'Dela med 2', mt(r'x=16'), p(r'Kontroll: \(2\cdot16-7=25\).')),
    ], r'16')


def u_1_1378(g):
    har(g, r'Triangeln är likbent och har omkretsen 34 cm.')
    return ers(g, _=[rub(r'Gör samma sak i båda leden', r'Subtrahera basen 10 och dela med 2')])


def u_1_1379(g):
    har(g, r'Hittills har Noor betalat 594 kr.')
    return enkel([
        li(r'Månadskostnaden gånger antalet månader', p(r'Kalla antalet månader \(x\).'), mt(r'99x=594')),
        li(r'Dela med månadskostnaden', mt(r'x=\frac{594}{99}=6')),
    ], r'6 månader.', t=_t(g, ('har hon haft', 'har Noor haft')))


def u_1_1380(g):
    har(g, r'Jonna lägger ihop ett tal med dubbla talet och får 36.')
    d = enkel([
        li(r'Talet plus dess dubbla', p(r'Kalla talet \(x\). Det dubbla är \(2x\).'), mt(r'x+2x=36')),
        li(r'Samla termerna och dela med 3', mt(r'3x=36'), mt(r'x=12'), p(r'Kontroll: \(12+24=36\).')),
    ], r'12', t=_t(g, ('började hon med?', 'började Jonna med?')))
    nya = {'18': 'Talet 18 ger 18 + 36 = 54, inte 36. Där är 36 det dubbla talet.',
           '9': 'Talet 9 ger 9 + 18 = 27, inte 36.',
           '24': 'Talet 24 ger 24 + 48 = 72. Det är dubbla talet som är 24, inte talet.'}
    alt = json.loads(json.dumps(g['alternativ']))
    for a in alt:
        if not a['ratt']:
            a['kommentar'] = nya[a['txt']]
    d['alternativ'] = alt
    return d


def u_1_1381(g):
    har(g, r'Vad kostar pennan?')
    return enkel([
        li(r'Uttryck suddets pris med pennans', p(r'Kalla pennans pris \(x\) kr. Suddet kostar \(x-8\) kr.'),
           mt(r'x+(x-8)=30')),
        li(r'Samla termerna och addera 8', mt(r'2x-8=30'), mt(r'2x=38')),
        li(r'Dela med 2', mt(r'x=19'), p(r'Kontroll: suddet kostar 11 kr, och \(19+11=30\).')),
    ], r'19 kr.')


def u_1_1382(g):
    har(g, r'Hur lång är den kortare delen?')
    return enkel([
        li(r'Den längre delen är \(x+4\) m', p(r'Kalla den kortare delen \(x\) m.'), mt(r'x+(x+4)=20')),
        li(r'Samla termerna och subtrahera 4', mt(r'2x+4=20'), mt(r'2x=16')),
        li(r'Dela med 2', mt(r'x=8'), p(r'Kontroll: delarna är 8 m och 12 m, tillsammans 20 m.')),
    ], r'8 m.')


def u_1_1383(g):
    har(g, r'En kvadrat har omkretsen 36 cm.')
    return enkel([
        li(r'Omkretsen är fyra lika långa sidor', p(r'Kalla sidan \(x\) cm.'), mt(r'4x=36')),
        li(r'Dela med 4', mt(r'x=9')),
    ], r'9 cm.')


def u_1_1384(g):
    har(g, r'Tyra har 600 kr och sparar 150 kr i månaden.')
    return enkel([
        li(r'Det Tyra har plus sparandet ska räcka till cykeln', p(r'Kalla antalet månader \(x\).'),
           mt(r'600+150x=2\,400')),
        li(r'Det som saknas', mt(r'150x=1\,800')),
        li(r'Dela med månadssparandet', mt(r'x=12'), p(r'Kontroll: \(600+150\cdot12=2\,400\) kr.')),
    ], r'12 månader.', t=_t(g, ('Hon vill köpa', 'Tyra vill köpa'), ('måste hon spara?', 'måste Tyra spara?')))


def u_1_1773(g):
    har(g, r'Ett rör på 260 cm sågas i tre bitar.')
    d = ers(g, _=[rub(r'Räkna ut de andra bitarna', r'Den andra biten är \(3x\) och den tredje 20 cm kortare')])
    d['s'] = _rader(d['s'])
    return d


def u_1_1774(g):
    har(g, r'Hur många år har var och en arbetat?')
    d = ers(g, _=[rub(r'Förenkla båda leden', r'Samla termerna i vänster led och multiplicera in 3 i höger led'),
                  rub(r'Räkna ut de andras erfarenhet', r'Bea har \(x+4\) år och Calle \(2x\) år')])
    d['s'] = _rader(d['s'])
    return d


def u_1_1775(g):
    har(g, r'Hennes räkning var 806 kr.')
    return _kon(g, [('Hennes', 'Saras'), ('hennes', 'Saras'), ('han', 'Omar')])


def u_1_1777(g):
    har(g, r'Beskriv med vardagligt språk vad hon beräknar.')
    return _kon(g, [('Hon', 'Anna'), ('hon', 'Anna')])


def u_1_1780(g):
    har(g, r'Längden är 20 cm mer än bredden.')
    return ers(g, _=[rub(r'Förenkla och lös', r'Multiplicera in 2, subtrahera 40 och dela med 4'),
                     rub(r'Längden', r'Längden är 20 cm mer än bredden')])


def u_1_1783(g):
    har(g, r'Vinkel C är 20° större än vinkel A.')
    d = ers(g, _=[rub(r'Samla termerna och lös', r'Samla \(x\)-termerna, subtrahera 20 och dela med 4'),
                  rub(r'Räkna ut B och C', r'B är dubbelt så stor som A, och C är 20° större')])
    d['s'] = _rader(d['s'])
    return d


def u_1_1874(g):
    har(g, r'Hur mycket betalade var och en av dem som betalade halvt pris?')
    return ers(g, _=[(r'12x+2{,}4x+1{,}5x=15{,}9x=15\,900', r'12x+2{,}4x+1{,}5x=15\,900' + RAD + r'15{,}9x=15\,900'),
                     rub(r'Lägg ihop', r'Lägg ihop \(x\)-termerna: \(12+2{,}4+1{,}5=15{,}9\)'),
                     rub(r'Halvt pris', r'Frågan gäller halvt pris, \(0{,}5x\)')])


def u_1_1875(g):
    har(g, r'Vinkel B är 40 % mindre än vinkel A')
    return ers(g, _=[rub(r'Räkna ut B och C', r'B och C med förändringsfaktorerna 0,6 och 1,6')])


def u_1_1891(g):
    har(g, r'För 5 år sedan hade hon arbetat tre gånger så länge som Omar.')
    d = ers(g, _=[rub(r'Multiplicera in och lös', r'Multiplicera in 3 och samla \(x\) i högra ledet'),
                  rub(r'Karin', r'Karin har arbetat 10 år längre än Omar')])
    d['t'] = _t(g, ('hade hon arbetat', 'hade Karin arbetat'))
    d['ledtrad'] = p(r'Låt Omars tid nu vara \(x\) år. Hur lång var Omars och Karins tid för 5 år sedan?')
    return d


def u_1_1683(g):
    har(g, r'Efter 30 minuter stannar hon i 10 minuter')
    assert not g.get('spelDelar')
    s = g['s']
    for o, n in [('Före pausen har han inte', 'Före pausen har Sam inte'), ('vid hans start', 'vid Sams start'),
                 ('när han når', 'när Sam når')]:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    return dict(s=s, t=_t(g, ('stannar hon i', 'stannar Nora i')))


def u_8_04(g):
    har(g, r'Vad kostar en låda?')
    return enkel([
        li(r'Två lådor plus frakten', p(r'Kalla priset för en låda \(x\) kr.'), mt(r'2x+35=185')),
        li(r'Dra bort frakten innan kostnaden delas', mt(r'2x=150')),
        li(r'Dela med 2', mt(r'x=75'), p(r'Kontroll: \(2\cdot75+35=185\) kr.')),
    ], r'75 kr.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
