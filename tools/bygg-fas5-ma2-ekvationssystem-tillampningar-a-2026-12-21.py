r"""Kvalitetslyft fas 5, Ma2c: tillämpningar av ekvationssystem, första delen 1.37–1.326 (29 uppgifter, 2026-12-21).

Facit var löpande text, rader utan rubriker eller ⇒-kedjor (”\(770+20t=910\Rightarrow t=7\)”). Ibland stod
variablerna i facit och ledtråd olika (1.88: \(x\), \(y\) i ledtråden men \(s\), \(t\) i facit). Nu är facit steglistor:
först vad variablerna står för, sedan ekvationssystemet, elimineringen eller insättningen med en rad per beräkning och
sist en kontroll mot uppgiftens data. Biljett- och prisuppgifterna löses omväxlande med substitution och addition så
att facit inte blir likadana. 1.313 a visar inte längre b-delens svar \((1;\,0{,}5)\) som exempel. 1.314 a förklarar
att cyklisten står still vid 15 minuter. I 1.313, 1.314 och 1.315 är svarsordningen flyttad ur uppgiftstexten
(delkorten har svarsetiketter). Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ekvationssystem-tillampningar-a-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma2.js', 'ekvationssystem_tillampningar'


def en(steg, svar, ledtrad=None, **ovr):
    return enkel(steg, svar, ledtrad=ledtrad, **ovr)


def rader(*r):
    return [mt(x) for x in r]


def system(*e):
    return mt(r'\begin{cases}' + r'\\'.join(e) + r'\end{cases}')


def byt(g, gammalt, nytt):
    assert g['t'].count(gammalt) == 1, g['id']
    return g['t'].replace(gammalt, nytt)


def u_1_37(g):
    return en(
        [li(r'Låt \(x\) kg av 20-procentsblandningen och \(y\) kg av 50-procentsblandningen användas',
            p(r'Den färdiga blandningen ska innehålla \(0{,}30\cdot12=3{,}6\) kg salt.'),
            system(r'x+y=12', r'0{,}20x+0{,}50y=3{,}6')),
         li(r'Sätt in \(x=12-y\) i saltekvationen',
            *rader(r'0{,}20(12-y)+0{,}50y=3{,}6', r'2{,}4+0{,}30y=3{,}6', r'0{,}30y=1{,}2', r'y=4')),
         li(r'Beräkna \(x\)', mt(r'x=12-4=8')),
         li('Kontroll av saltmängden', mt(r'0{,}20\cdot8+0{,}50\cdot4=1{,}6+2'), mt(r'=3{,}6'))],
        '8 kg av 20 %-blandningen och 4 kg av 50 %-blandningen.',
        'Skriv en ekvation för blandningens totala massa och en för saltets massa.')


def u_1_38(g):
    ut = delf(
        g,
        ([li(r'Låt \(x\) liter av A och \(y\) liter av B användas',
             p(r'Blandningen ska innehålla \(0{,}22\cdot18=3{,}96\) liter koncentrat.'),
             system(r'x+y=18', r'0{,}12x+0{,}30y=3{,}96')),
          li(r'Sätt in \(x=18-y\) i koncentratekvationen',
             *rader(r'0{,}12(18-y)+0{,}30y=3{,}96', r'2{,}16+0{,}18y=3{,}96', r'0{,}18y=1{,}80', r'y=10')),
          li(r'Beräkna \(x\)', mt(r'x=18-10=8'))],
         '8 liter A och 10 liter B.'),
        ([li('Sort B har högst halt, så använd så mycket B som möjligt',
             p(r'Med alla 8 liter B behövs \(18-8=10\) liter A.')),
          li('Koncentratet i den blandningen', *rader(r'0{,}12\cdot10+0{,}30\cdot8=1{,}2+2{,}4', r'=3{,}6')),
          li('Halten i blandningen', mt(r'\frac{3{,}6}{18}=0{,}20=20\,\%'),
             p('Ingen annan blandning med högst 8 liter B kan få högre halt än 20 %.'))],
         'Nej. Blandningen kan som mest innehålla 20 % koncentrat.'))
    ut['ledtrad'] = p(r'a) Skriv en ekvation för den totala volymen och en för mängden koncentrat. '
                      r'b) Vilken halt får blandningen om alla 8 liter B används?')
    return ut


def u_1_39(g):
    return en(
        [li(r'Låt kaffe kosta \(k\) kr och te \(t\) kr till ordinarie pris',
            p(r'Under kampanjen kostar kaffe \(k-4\) kr och te \(t-2\) kr.'),
            system(r'3k+2t=132', r'2(k-4)+5(t-2)=158')),
         li('Förenkla kampanjekvationen', *rader(r'2k-8+5t-10=158', r'2k+5t=176')),
         li(r'Multiplicera med 2 och 3 så att \(k\) får samma koefficient',
            system(r'6k+4t=264', r'6k+15t=528')),
         li(r'Subtrahera den övre ekvationen från den undre, så försvinner \(k\)', *rader(r'11t=264', r't=24')),
         li(r'Sätt in \(t=24\) i \(3k+2t=132\)', *rader(r'3k+48=132', r'3k=84', r'k=28')),
         li('Kontroll med kampanjpriserna 24 kr och 22 kr', mt(r'2\cdot24+5\cdot22=48+110'), mt(r'=158'))],
        'Kaffe kostar 28 kr och te 24 kr.',
        r'Kaffe kostar \(k-4\) och te \(t-2\) under kampanjen. Skriv en ekvation för varje köp.')


def u_1_64(g):
    return en(
        [li(r'Låt A:s fasta avgift vara \(a\) kr och B:s \(b\) kr',
            p(r'Vid \(x\) km kostar A \(a+18x\) och B \(b+12x\) kronor.')),
         li('Vid 40 km är A 80 kr billigare',
            *rader(r'a+18\cdot40=b+12\cdot40-80', r'a+720=b+400', r'a-b=-320')),
         li('Vid 90 km är A 220 kr dyrare',
            *rader(r'a+18\cdot90=b+12\cdot90+220', r'a+1620=b+1300', r'a-b=-320')),
         li('Båda uppgifterna ger samma villkor',
            p(r'Det finns bara ett villkor, \(a-b=-320\), för två obekanta. Till exempel passar både '
              r'\(a=80\), \(b=400\) och \(a=180\), \(b=500\).'))],
        'Nej. Man kan bara säga att A:s fasta avgift är 320 kr lägre än B:s.',
        'Skriv kostnaden för varje företag med en fast avgift och ett kilometerpris. Ger de två uppgifterna '
        'olika villkor?')


def u_1_80(g):
    return en(
        [li(r'Låt \(x\) vara antalet vuxenbiljetter och \(y\) antalet ungdomsbiljetter',
            system(r'x+y=86', r'140x+90y=9390')),
         li(r'Multiplicera antalsekvationen med 90, så får \(y\) samma koefficient', mt(r'90x+90y=7740')),
         li(r'Subtrahera från intäktsekvationen, så försvinner \(y\)', *rader(r'50x=1650', r'x=33')),
         li('Antalet ungdomsbiljetter', mt(r'y=86-33=53')),
         li('Kontroll av intäkten', mt(r'140\cdot33+90\cdot53=4620+4770'), mt(r'=9390'))],
        '33 vuxenbiljetter och 53 ungdomsbiljetter.',
        r'Låt \(x\) vara antal vuxenbiljetter och \(y\) antal ungdomsbiljetter. Använd totalantalet och '
        r'totalintäkten.')


def u_1_88(g):
    return en(
        [li(r'Låt \(x\) vara antalet smörgåsar och \(y\) antalet sallader', system(r'x+y=14', r'55x+75y=910')),
         li(r'Sätt in \(x=14-y\) i prisekvationen',
            *rader(r'55(14-y)+75y=910', r'770+20y=910', r'20y=140', r'y=7')),
         li('Antalet smörgåsar', mt(r'x=14-7=7')),
         li('Kontroll av priset', mt(r'55\cdot7+75\cdot7=385+525'), mt(r'=910'))],
        '7 smörgåsar och 7 sallader.',
        r'Låt \(x\) och \(y\) vara antalen. Skriv en ekvation för antalet varor och en för den totala kostnaden.')


def u_1_94(g):
    return en(
        [li(r'Låt \(k\) vara antalet kaffe och \(t\) antalet te', system(r'k+t=52', r'28k+22t=1300')),
         li(r'Multiplicera antalsekvationen med 22, så får \(t\) samma koefficient', mt(r'22k+22t=1144')),
         li(r'Subtrahera från intäktsekvationen, så försvinner \(t\)', *rader(r'6k=156', r'k=26')),
         li('Antalet te', mt(r't=52-26=26')),
         li('Kontroll av intäkten', mt(r'28\cdot26+22\cdot26=50\cdot26'), mt(r'=1300'))],
        '26 kaffe och 26 te.',
        r'Låt \(k\) och \(t\) vara antalen kaffe och te. Använd \(k+t=52\) tillsammans med intäktsekvationen.')


def u_1_117(g):
    return en(
        [li(r'Låt \(v\), \(u\) och \(f\) vara antalet vuxen-, ungdoms- och fribiljetter',
            p('Fribiljetterna ger ingen intäkt.'),
            system(r'v+u+f=300', r'180v+120u=43\,200', r'f=\frac{u}{2}')),
         li(r'Sätt in \(f=\frac{u}{2}\) i antalsekvationen', mt(r'v+1{,}5u=300')),
         li('Dela intäktsekvationen med 60', mt(r'3v+2u=720')),
         li(r'Multiplicera \(v+1{,}5u=300\) med 3 och subtrahera \(3v+2u=720\)',
            *rader(r'3v+4{,}5u=900', r'2{,}5u=180', r'u=72')),
         li(r'Beräkna \(f\) och \(v\)', *rader(r'f=\frac{72}{2}=36', r'v=300-72-36=192')),
         li('Kontroll av intäkten', *rader(r'180\cdot192=34\,560', r'120\cdot72=8640', r'34\,560+8640=43\,200'))],
        '192 vuxenbiljetter, 72 ungdomsbiljetter och 36 fribiljetter.',
        'Inför tre variabler. Du behöver en ekvation för antalet personer, en för intäkten och en för sambandet '
        'mellan fribiljetter och ungdomsbiljetter.')


def u_1_128(g):
    return en(
        [li(r'Låt \(x\) vara antalet hyrda filmer', p(r'A kostar \(59+12x\) kr och B kostar \(119+7x\) kr.')),
         li('Sätt kostnaderna lika', *rader(r'59+12x=119+7x', r'5x=60', r'x=12')),
         li('Vilken tjänst är billigast efter 12 filmer?',
            p('B kostar 5 kr mindre per film än A. Vid 12 filmer kostar båda 203 kr, och för varje film därefter '
              'ökar B:s kostnad långsammare.'))],
        'Kostnaden är lika vid 12 filmer. Därefter är B billigast.',
        'Sätt de två kostnadsuttrycken lika. Vilken tjänst har den lägsta kostnaden per film?')


def u_1_200(g):
    return en(
        [li(r'Låt \(v\) vara antalet vuxenbiljetter och \(b\) antalet barnbiljetter',
            system(r'v+b=23', r'130v+80b=2440')),
         li(r'Sätt in \(b=23-v\) i intäktsekvationen',
            *rader(r'130v+80(23-v)=2440', r'130v+1840-80v=2440', r'50v=600', r'v=12')),
         li('Antalet barnbiljetter', mt(r'b=23-12=11')),
         li('Kontroll av intäkten', mt(r'130\cdot12+80\cdot11=1560+880'), mt(r'=2440'))],
        '12 vuxenbiljetter och 11 barnbiljetter.',
        r'Låt \(v\) och \(b\) vara antalet biljetter. Du behöver en ekvation för antal och en för intäkt.')


def u_1_208(g):
    return en(
        [li(r'Låt \(v\) vara antalet vuxenbiljetter och \(u\) antalet ungdomsbiljetter',
            system(r'v+u=160', r'150v+90u=19\,800')),
         li(r'Sätt in \(u=160-v\) i intäktsekvationen',
            *rader(r'150v+90(160-v)=19\,800', r'60v+14\,400=19\,800', r'60v=5400', r'v=90')),
         li('Antalet ungdomsbiljetter', mt(r'u=160-90=70')),
         li('Kontroll av intäkten', mt(r'150\cdot90+90\cdot70=13\,500+6300'), mt(r'=19\,800'))],
        '90 vuxenbiljetter och 70 ungdomsbiljetter.',
        'Skriv en ekvation för det totala antalet biljetter och en för den totala intäkten.')


def u_1_223(g):
    return en(
        [li(r'Låt \(k\), \(t\) och \(j\) vara antalet kaffe, te och juice',
            system(r'k+t+j=45', r'34k+28t+24j=1320', r'k=j+5')),
         li(r'Multiplicera antalsekvationen med 28 och subtrahera den från intäktsekvationen, så försvinner \(t\)',
            *rader(r'28k+28t+28j=1260', r'6k-4j=60')),
         li(r'Sätt in \(k=j+5\)', *rader(r'6(j+5)-4j=60', r'2j+30=60', r'j=15')),
         li(r'Beräkna \(k\) och \(t\)', *rader(r'k=15+5=20', r't=45-20-15=10')),
         li('Kontroll av intäkten', mt(r'34\cdot20+28\cdot10+24\cdot15'), mt(r'=680+280+360=1320'))],
        '20 kaffe, 10 te och 15 juice.',
        'Inför tre variabler. Skriv en ekvation för antalet drycker, en för intäkten och en för sambandet mellan '
        'kaffe och juice.')


def u_1_239(g):
    return en(
        [li(r'Låt \(v\) vara antalet vuxenbiljetter och \(u\) antalet ungdomsbiljetter',
            system(r'v+u=40', r'150v+90u=5100')),
         li(r'Multiplicera antalsekvationen med 90, så får \(u\) samma koefficient', mt(r'90v+90u=3600')),
         li(r'Subtrahera från intäktsekvationen, så försvinner \(u\)', *rader(r'60v=1500', r'v=25')),
         li('Antalet ungdomsbiljetter', mt(r'u=40-25=15')),
         li('Kontroll av intäkten', mt(r'150\cdot25+90\cdot15=3750+1350'), mt(r'=5100'))],
        '25 vuxenbiljetter och 15 ungdomsbiljetter.',
        'Skriv en ekvation för antalet biljetter och en för intäkten. Eliminera sedan en av variablerna.')


def u_1_240(g):
    return en(
        [li(r'Låt \(m\) vara antalet muggar och \(s\) antalet skålar', system(r'm+s=18', r'70m+110s=1500')),
         li(r'Sätt in \(m=18-s\) i prisekvationen',
            *rader(r'70(18-s)+110s=1500', r'1260+40s=1500', r'40s=240', r's=6')),
         li('Antalet muggar', mt(r'm=18-6=12')),
         li('Kontroll av priset', mt(r'70\cdot12+110\cdot6=840+660'), mt(r'=1500'))],
        '12 muggar och 6 skålar.',
        'Låt två variabler beteckna antalet muggar och skålar. En ekvation beskriver antalet och en beskriver '
        'priset.')


def u_1_270(g):
    return en(
        [li(r'Låt \(v\) vara antalet vuxenbiljetter och \(u\) antalet ungdomsbiljetter',
            system(r'v+u=180', r'130v+90u=19\,800')),
         li(r'Sätt in \(u=180-v\) i intäktsekvationen',
            *rader(r'130v+90(180-v)=19\,800', r'40v+16\,200=19\,800', r'40v=3600', r'v=90')),
         li('Antalet ungdomsbiljetter', mt(r'u=180-90=90')),
         li('Kontroll av intäkten', mt(r'130\cdot90+90\cdot90=11\,700+8100'), mt(r'=19\,800'))],
        '90 vuxenbiljetter och 90 ungdomsbiljetter.',
        'En ekvation beskriver det totala antalet biljetter och en beskriver den totala intäkten.')


def u_1_271(g):
    return delf(
        g,
        ([li(r'Skriv en ekvation för varje resa med \(C(x)=a+kx\)', system(r'a+8k=224', r'a+15k=315')),
          li(r'Subtrahera den övre ekvationen från den undre, så försvinner startavgiften \(a\)',
             *rader(r'7k=91', r'k=13'))],
         '13 kr/km.',
         'Startavgiften är lika stor för båda resorna. Vad kostar de 7 extra kilometrarna?'),
        ([li('Kilometerkostnaden för 8 km', mt(r'8\cdot13=104')),
          li('Startavgiften är resten av priset', mt(r'a=224-104=120'))],
         '120 kr.',
         'Dra bort kostnaden för kilometrarna från totalpriset.'),
        ([li(r'Sätt in \(x=22\) i \(C(x)=120+13x\)', *rader(r'C(22)=120+13\cdot22', r'=120+286=406'))],
         '406 kr.',
         'Lägg ihop startavgiften och kostnaden för 22 kilometer.'))


def u_1_296(g):
    return en(
        [li(r'Låt \(x\) vara antalet vuxenbiljetter och \(y\) antalet barnbiljetter',
            system(r'x+y=18', r'120x+70y=1510')),
         li(r'Multiplicera antalsekvationen med 70, så får \(y\) samma koefficient', mt(r'70x+70y=1260')),
         li(r'Subtrahera från prisekvationen, så försvinner \(y\)', *rader(r'50x=250', r'x=5')),
         li('Antalet barnbiljetter', mt(r'y=18-5=13')),
         li('Kontroll av priset', mt(r'120\cdot5+70\cdot13=600+910'), mt(r'=1510'))],
        '5 vuxenbiljetter och 13 barnbiljetter.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för det totala antalet och en för det sammanlagda '
        'priset.')


def u_1_297(g):
    return en(
        [li(r'Låt \(x\) vara antalet svarta pennor och \(y\) antalet blå pennor', system(r'x+y=24', r'18x+12y=360')),
         li('Dela prisekvationen med 6 så att talen blir mindre', mt(r'3x+2y=60')),
         li(r'Sätt in \(y=24-x\)', *rader(r'3x+2(24-x)=60', r'x+48=60', r'x=12')),
         li('Antalet blå pennor', mt(r'y=24-12=12')),
         li('Kontroll av priset', mt(r'18\cdot12+12\cdot12=216+144'), mt(r'=360'))],
        '12 svarta pennor och 12 blå pennor.',
        'Skriv en ekvation för antalet pennor och en för priset. Kan prisekvationen förenklas först?')


def u_1_298(g):
    return en(
        [li(r'Låt \(x\) vara antalet äpplen och \(y\) antalet päron', system(r'x+y=30', r'8x+12y=300')),
         li(r'Multiplicera antalsekvationen med 8, så får \(x\) samma koefficient', mt(r'8x+8y=240')),
         li(r'Subtrahera från prisekvationen, så försvinner \(x\)', *rader(r'4y=60', r'y=15')),
         li('Antalet äpplen', mt(r'x=30-15=15')),
         li('Kontroll av priset', mt(r'8\cdot15+12\cdot15=120+180'), mt(r'=300'))],
        '15 äpplen och 15 päron.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för det totala antalet och en för det sammanlagda '
        'priset.')


def u_1_299(g):
    return en(
        [li(r'Låt \(x\) vara antalet T-shirts och \(y\) antalet hoodies', system(r'x+y=16', r'150x+350y=3600')),
         li(r'Multiplicera antalsekvationen med 150, så får \(x\) samma koefficient', mt(r'150x+150y=2400')),
         li(r'Subtrahera från prisekvationen, så försvinner \(x\)', *rader(r'200y=1200', r'y=6')),
         li('Antalet T-shirts', mt(r'x=16-6=10')),
         li('Kontroll av priset', mt(r'150\cdot10+350\cdot6=1500+2100'), mt(r'=3600'))],
        '10 T-shirts och 6 hoodies.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för antalet plagg och en för det sammanlagda priset.')


def u_1_300(g):
    return en(
        [li(r'Låt \(x\) vara antalet vuxenbiljetter och \(y\) antalet ungdomsbiljetter',
            system(r'x+y=25', r'100x+60y=2100')),
         li(r'Sätt in \(y=25-x\) i prisekvationen',
            *rader(r'100x+60(25-x)=2100', r'40x+1500=2100', r'40x=600', r'x=15')),
         li('Antalet ungdomsbiljetter', mt(r'y=25-15=10')),
         li('Kontroll av priset', mt(r'100\cdot15+60\cdot10=1500+600'), mt(r'=2100'))],
        '15 vuxenbiljetter och 10 ungdomsbiljetter.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för det totala antalet och en för det sammanlagda '
        'priset.')


def u_1_301(g):
    return en(
        [li(r'Låt \(x\) vara antalet smörgåsar och \(y\) antalet glas juice', system(r'x+y=20', r'65x+35y=1060')),
         li('Om alla 20 hade varit juice',
            p(r'Då hade det kostat \(20\cdot35=700\) kr. Varje smörgås i stället för en juice ger 30 kr mer.'),
            *rader(r'700+30x=1060', r'30x=360', r'x=12')),
         li('Antalet glas juice', mt(r'y=20-12=8')),
         li('Kontroll av priset', mt(r'65\cdot12+35\cdot8=780+280'), mt(r'=1060'))],
        '12 smörgåsar och 8 glas juice.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för det totala antalet och en för det sammanlagda '
        'priset.')


def u_1_302(g):
    return en(
        [li(r'Låt \(x\) vara antalet bilar och \(y\) antalet motorcyklar',
            p('En bil har 4 hjul och en motorcykel 2.'), system(r'x+y=22', r'4x+2y=74')),
         li(r'Multiplicera antalsekvationen med 2, så får \(y\) samma koefficient', mt(r'2x+2y=44')),
         li(r'Subtrahera från hjulekvationen, så försvinner \(y\)', *rader(r'2x=30', r'x=15')),
         li('Antalet motorcyklar', mt(r'y=22-15=7')),
         li('Kontroll av antalet hjul', mt(r'4\cdot15+2\cdot7=60+14'), mt(r'=74'))],
        '15 bilar och 7 motorcyklar.',
        'Låt två variabler beteckna antalen. Skriv en ekvation för antalet fordon och en för antalet hjul.')


def u_1_312(g):
    return en(
        [li(r'Låt \(v\) vara antalet vuxenbiljetter och \(b\) antalet barnbiljetter',
            system(r'v+b=150', r'120v+80b=15\,200')),
         li(r'Sätt in \(v=150-b\) i intäktsekvationen',
            *rader(r'120(150-b)+80b=15\,200', r'18\,000-40b=15\,200', r'-40b=-2800', r'b=70')),
         li('Antalet vuxenbiljetter', mt(r'v=150-70=80')),
         li('Kontroll av intäkten', mt(r'120\cdot80+80\cdot70=9600+5600'), mt(r'=15\,200'))],
        '80 vuxenbiljetter och 70 barnbiljetter.',
        r'Låt \(v\) och \(b\) vara antalen biljetter. Skriv en ekvation för antalet biljetter och en för intäkten.')


def u_1_313(g):
    ut = delf(
        g,
        ([li(r'Låt en tom låda väga \(l\) kg och en bok \(b\) kg', system(r'3l+24b=15', r'5l+40b=25')),
          li('Dela den första ekvationen med 3 och den andra med 5', *rader(r'l+8b=5', r'l+8b=5'),
             p('Båda vägningarna ger samma villkor, så de räcker inte för att bestämma vikterna.')),
          li(r'Två olika par som uppfyller \(l+8b=5\)',
             p(r'\(l=1{,}8\) och \(b=0{,}4\):'), mt(r'1{,}8+8\cdot0{,}4=5'),
             p(r'\(l=2{,}6\) och \(b=0{,}3\):'), mt(r'2{,}6+8\cdot0{,}3=5'))],
         r'Nej. Till exempel kan lådan väga 1,8 kg och boken 0,4 kg, eller lådan 2,6 kg och boken 0,3 kg.',
         'Skriv en ekvation för varje vägning och förenkla dem. Ger den andra vägningen ett nytt samband?'),
        ([li('Den tredje vägningen ger ett nytt villkor', system(r'l+8b=5', r'2l+10b=7')),
          li(r'Multiplicera \(l+8b=5\) med 2 och subtrahera \(2l+10b=7\), så försvinner \(l\)',
             *rader(r'2l+16b=10', r'6b=3', r'b=0{,}5')),
          li(r'Sätt in \(b=0{,}5\) i \(l+8b=5\)', *rader(r'l+4=5', r'l=1')),
          li('Kontroll i alla tre vägningarna', *rader(r'3\cdot1+24\cdot0{,}5=15', r'5\cdot1+40\cdot0{,}5=25',
                                                     r'2\cdot1+10\cdot0{,}5=7'))],
         'En tom låda väger 1 kg och en bok 0,5 kg.',
         r'Kombinera den tredje vägningen med \(l+8b=5\) så att lådvikten försvinner.'))
    ut['t'] = byt(g, ' Ange först den tomma lådans vikt och sedan bokens vikt i kg.', '')
    return ut


def u_1_314(g):
    ut = delf(
        g,
        ([li(r'Utan paus: positionerna efter \(t\) timmar, räknat från cyklistens start',
             p(r'Cyklisten är vid \(18t\) km och vandraren vid \(3+6t\) km.')),
          li('Sätt positionerna lika', *rader(r'18t=3+6t', r'12t=3', r't=0{,}25'),
             p(r'\(0{,}25\) h är 15 minuter.')),
          li('Varför stämmer det inte med pausen?',
             p(r'Uttrycket \(18t\) gäller bara de första 10 minuterna. Mellan 10 och 20 minuter står cyklisten '
               r'stilla vid 3 km, och vid 15 minuter är vandraren vid \(3+6\cdot0{,}25=4{,}5\) km.'))],
         'Utan paus möts de efter 15 minuter. Men då står cyklisten stilla vid 3 km medan vandraren är vid 4,5 km.',
         r'Skriv bådas positioner som uttryck i \(t\) utan paus. Var är cyklisten efter 15 minuter?'),
        ([li('Läget när pausen slutar efter 20 minuter',
             p(r'Cyklisten har kört i 10 minuter: \(18\cdot\frac{1}{6}=3\) km.'),
             p(r'Vandraren har gått i 20 minuter: \(3+6\cdot\frac{1}{3}=5\) km.')),
          li('Cyklisten tar in 12 km/h på vandraren',
             p(r'Avståndet är \(5-3=2\) km, och farterna skiljer \(18-6=12\) km/h.'),
             mt(r'\frac{2}{12}\text{ h}=10\text{ min}')),
          li('Mötet', p(r'De möts \(20+10=30\) minuter efter starten.'),
             mt(r'3+18\cdot\frac{1}{6}=6\text{ km}'),
             p(r'Vandraren är också där: \(3+6\cdot0{,}5=6\) km.'))],
         'Efter 30 minuter, 6 km från cyklistens startplats.',
         'Var är de båda när pausen slutar? Hur fort minskar avståndet sedan?'))
    ut['t'] = byt(g, 'När hinner cyklisten ifatt vandraren? Ange först tiden i minuter efter starten och sedan '
                     'avståndet i km från cyklistens startplats till platsen där de möts.',
                  'Hur många minuter efter starten hinner cyklisten ifatt vandraren, och hur långt från cyklistens '
                  'startplats sker det?')
    return ut


def u_1_315(g):
    ut = delf(
        g,
        ([li(r'Låt \(x\) vara antalet 35-kronorskuponger och \(y\) antalet 50-kronorskuponger',
             *rader(r'35x+50y=610', r'7x+10y=122')),
          li(r'\(10y\) slutar på 0, så \(7x\) måste sluta på 2',
             p(r'Det gäller för \(x=6\) (42) och \(x=16\) (112). Nästa möjlighet, \(x=26\), ger mer än 610 kr, '
               r'eftersom \(35\cdot26=910\).')),
          li(r'Beräkna \(y\) för de två värdena',
             p(r'\(x=6\):'), *rader(r'10y=122-42=80', r'y=8'),
             p(r'\(x=16\):'), *rader(r'10y=122-112=10', r'y=1')),
          li('Kontroll av beloppen', *rader(r'35\cdot6+50\cdot8=210+400=610', r'35\cdot16+50\cdot1=560+50=610'))],
         'Två sätt: 6 kuponger à 35 kr och 8 à 50 kr, eller 16 à 35 kr och 1 à 50 kr.',
         r'Skriv en ekvation för de två antalen. Vilken siffra måste \(7x\) sluta på?'),
        ([li('Räkna kupongerna i de två sätten', *rader(r'6+8=14', r'16+1=17'),
             p('Båda sätten kräver fler än 12 kuponger.')),
          li('Ett snabbare argument',
             p(r'12 kuponger är som mest värda \(12\cdot50=600\) kr, och det räcker inte till 610 kr.'))],
         'Nej. Båda sätten kräver fler än 12 kuponger.',
         'Hur mycket är 12 kuponger som mest värda?'))
    ut['t'] = byt(g, 'Bestäm alla sätt att betala exakt 610 kr. Skriv först kombinationen med minst antal '
                     '35-kronorskuponger. Ange i varje kombination först antalet 35-kronorskuponger och sedan antalet '
                     '50-kronorskuponger. Visa att du har hittat alla sätt.',
                  'Bestäm alla sätt att betala exakt 610 kr. Visa att det inte finns fler sätt.')
    return ut


def u_1_325(g):
    return en(
        [li(r'Låt \(x\) kg av det billigare och \(y\) kg av det dyrare kaffet användas',
            p(r'Blandningen ska kosta \(10\cdot150=1500\) kr.'), system(r'x+y=10', r'120x+170y=1500')),
         li(r'Sätt in \(y=10-x\) i kostnadsekvationen',
            *rader(r'120x+170(10-x)=1500', r'1700-50x=1500', r'50x=200', r'x=4')),
         li('Kontroll med 6 kg av det dyrare kaffet', mt(r'120\cdot4+170\cdot6=480+1020'), mt(r'=1500'))],
        '4 kg',
        'Ställ upp en ekvation för massan och en för kostnaden.')


def u_1_326(g):
    return en(
        [li('Farten medströms och motströms', *rader(r'\frac{12}{1{,}5}=8\text{ km/h}', r'\frac{12}{2{,}0}=6\text{ km/h}')),
         li(r'Låt \(v\) vara kanotistens fart i vattnet och \(s\) strömmens fart',
            p('Medströms hjälper strömmen och motströms bromsar den.'), system(r'v+s=8', r'v-s=6')),
         li(r'Subtrahera den undre ekvationen från den övre, så försvinner \(v\)', *rader(r'2s=2', r's=1')),
         li(r'Kontroll med \(v=7\) km/h', p(r'Då är \(7+1=8\) och \(7-1=6\).'))],
        'Strömmens fart är 1 km/h.',
        'Bestäm farten medströms och motströms först. Hur påverkar strömmen farten åt de två hållen?')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
