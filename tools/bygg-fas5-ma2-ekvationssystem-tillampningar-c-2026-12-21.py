r"""Kvalitetslyft fas 5, Ma2c: tillämpningar av ekvationssystem, tredje delen 1.1657–1.1688 (32 uppgifter, 2026-12-21).

Facit hade redan steglistor med rubriker, men med ⇒-kedjor, par av uträkningar på samma rad (\qquad) och en
återkommande mallrubrik, ”Kontroll: sätt in värdena i båda ekvationerna”, som ofta bara visade en ekvation. Rubriker
som ”Kontroll”, ”Slutsats”, ”Rimlighet” och ”Lös ut \(y\)” stod ensamma. Nu har varje beräkning en egen rad, och
kontrollen säger vad som kontrolleras (”Kontroll av intäkten”, ”Kontroll: 74 − 47 = 27”). Ledtrådarna i 1.1673,
1.1682 och 1.1688 skriver variablerna som matematik. 1.1675 och 1.1678 säger Emma, Saga och Noah i stället för hon och
han där det fanns två personer eller pronomen i följd. Svaren och flervalen är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ekvationssystem-tillampningar-c-2026-12-21.py [--skriv]
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, andringar, kor  # noqa: E402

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


def u_1_1657(g):
    return en(
        [li(r'Antalet personer: \(x+y=12\)', p('Vuxna och ungdomar är tillsammans 12 personer.')),
         li(r'Kostnaden: \(160x+110y=1\,620\)', p(r'\(x\) vuxna kostar \(160x\) kr och \(y\) ungdomar \(110y\) kr.')),
         li(r'Kontroll med lösningen \(x=6\) och \(y=6\)', *rader(r'6+6=12', r'160\cdot6+110\cdot6=960+660', r'=1\,620'))],
        r'\(\begin{cases}x+y=12\\160x+110y=1\,620\end{cases}\)',
        'En ekvation räknar personer och en räknar kronor. Vilket pris hör ihop med de vuxna?')


def u_1_1658(g):
    return en(
        [li(r'Låt priset vara \(k\) kr per timme och den fasta avgiften \(m\) kr', system(r'm+2k=130', r'm+5k=250')),
         li(r'De 3 extra timmarna kostar \(250-130=120\) kr', *rader(r'3k=120', r'k=40')),
         li(r'Sätt in \(k=40\) i \(m+2k=130\)', *rader(r'm+80=130', r'm=50')),
         li('Kontroll av femtimmarshyran', mt(r'50+5\cdot40=250'))],
        'Priset är 40 kr per timme och den fasta avgiften 50 kr.',
        'Skillnaden mellan hyrorna beror bara på de 3 extra timmarna.')


def u_1_1659(g):
    return en(
        [li(r'Låt den längre delen vara \(x\) dm och den kortare \(y\) dm', system(r'x+y=31', r'x-y=7')),
         li(r'Addera ekvationerna, så försvinner \(y\)', *rader(r'2x=38', r'x=19')),
         li(r'Sätt in \(x=19\) i \(x+y=31\)', mt(r'y=31-19=12')),
         li('Kontroll av skillnaden', mt(r'19-12=7'))],
        'Delarna blir 19 dm och 12 dm.',
        'Delarna är tillsammans 31 dm, och skillnaden mellan dem är 7 dm.')


def u_1_1660(g):
    return en(
        [li('Lika kostnad där linjerna skär varandra', p(r'Linjerna skär varandra i \((20,\ 400)\).')),
         li(r'Kontroll med kostnaderna \(200+10x\) och \(100+15x\)', *rader(r'200+10\cdot20=400', r'100+15\cdot20=400'))],
        'Firmorna kostar lika mycket vid 20 mil. Hyran är då 400 kr.',
        'Leta upp punkten där linjerna korsar varandra och läs av båda koordinaterna.')


def u_1_1661(g):
    return en(
        [li(r'Låt det finnas \(x\) sura och \(y\) söta bitar', system(r'x+y=60', r'y=4x')),
         li(r'Byt \(y\) mot \(4x\) i summan', *rader(r'x+4x=60', r'5x=60', r'x=12')),
         li('Fyra gånger så många söta', mt(r'y=4\cdot12=48'), p(r'Kontroll: \(12+48=60\).'))],
        'Det finns 12 sura och 48 söta bitar.',
        'Skriv de söta bitarna med hjälp av de sura och sätt in i summan.')


def u_1_1662(g):
    return en(
        [li(r'\(2x\) är poängen från tvåpoängskorgarna', p(r'Varje tvåpoängskorg ger 2 poäng, så \(x\) korgar ger \(2x\) poäng.')),
         li(r'\(3y\) är poängen från trepoängskorgarna', p(r'På samma sätt ger \(y\) trepoängskorgar \(3y\) poäng.')),
         li(r'\(x+y=9\) räknar korgar och \(2x+3y=22\) räknar poäng',
            p(r'Lösningen \(x=5\), \(y=4\) ger \(2\cdot5+3\cdot4=22\) poäng.'))],
        'Laget fick 22 poäng på dessa korgar.',
        'Vad får laget för varje tvåpoängskorg och varje trepoängskorg?')


def u_1_1663(g):
    return en(
        [li(r'Låt potatisen kosta \(p\) kr/kg och morötterna \(m\) kr/kg', system(r'2p+m=41', r'p+m=29')),
         li(r'Det första köpet har ett kilo potatis mer, så \(m\) försvinner vid subtraktion', mt(r'p=41-29=12')),
         li(r'Sätt in \(p=12\) i \(p+m=29\)', mt(r'm=29-12=17')),
         li('Kontroll av det första köpet', mt(r'2\cdot12+17=41'))],
        'Potatisen kostar 12 kr per kilo och morötterna 17 kr per kilo.',
        'Det första köpet innehåller ett kilo potatis mer än det andra. Vad kostar det kilot?')


def u_1_1664(g):
    return en(
        [li(r'Låt kanotens fart i stilla vatten vara \(v\) och strömmens fart \(u\)',
            p('Med strömmen läggs farterna ihop, mot strömmen dras strömmen bort.'), system(r'v+u=8', r'v-u=4')),
         li(r'Addera ekvationerna, så försvinner \(u\)', *rader(r'2v=12', r'v=6')),
         li(r'Sätt in \(v=6\) i \(v+u=8\)', mt(r'u=8-6=2'))],
        'Kanotens fart i stilla vatten är 6 km/h och strömmens fart 2 km/h.',
        'Med strömmen hjälper strömmen till. Mot strömmen bromsar den.')


def u_1_1665(g):
    return en(
        [li(r'Låt det finnas \(a\) ankor och \(f\) får', p('En anka har 2 ben och ett får 4 ben.'),
            system(r'a+f=18', r'2a+4f=50')),
         li(r'Multiplicera huvudekvationen med 2, så får \(a\) samma koefficient', mt(r'2a+2f=36')),
         li(r'Subtrahera från benekvationen, så försvinner \(a\)', *rader(r'2f=14', r'f=7')),
         li('Antalet ankor', mt(r'a=18-7=11')),
         li('Kontroll av antalet ben', mt(r'2\cdot11+4\cdot7=22+28=50'))],
        'Det finns 11 ankor och 7 får.',
        'Varje djur har ett huvud. Hur många ben har en anka och ett får?')


def u_1_1666(g):
    return en(
        [li(r'Låt en pizza kosta \(p\) kr och en sallad \(s\) kr', system(r'2p+s=260', r'p+2s=235')),
         li(r'Sätt in Hugos priser \(p=95\) och \(s=70\)', *rader(r'2\cdot95+70=260', r'95+2\cdot70=235')),
         li('Båda ekvationerna stämmer', p('Priserna löser ekvationssystemet, så Hugo har rätt.'))],
        'Ja, priserna stämmer i båda villkoren.',
        'Sätt in Hugos priser i båda villkoren. Det räcker inte att ett av dem stämmer.')


def u_1_1667(g):
    return en(
        [li(r'Låt längden vara \(l\) m och bredden \(b\) m', p('Omkretsen är två längder och två bredder.'),
            system(r'2l+2b=42', r'l-b=5')),
         li('Dela omkretsekvationen med 2', mt(r'l+b=21')),
         li(r'Addera \(l+b=21\) och \(l-b=5\), så försvinner \(b\)', *rader(r'2l=26', r'l=13', r'b=21-13=8')),
         li('Kontroll av omkretsen', mt(r'2\cdot13+2\cdot8=26+16=42'))],
        'Längden är 13 m och bredden 8 m.',
        'Omkretsen består av två längder och två bredder.')


def u_1_1668(g):
    return en(
        [li(r'Låt en serie kosta \(x\) kr och skohyran \(s\) kr', system(r's+2x=170', r's+3x=235')),
         li('Bea spelar en serie mer än Ali, så skohyran försvinner vid subtraktion', mt(r'x=235-170=65')),
         li(r'Sätt in \(x=65\) i \(s+2x=170\)', *rader(r's+130=170', r's=40')),
         li('Kontroll av Beas pris', mt(r'40+3\cdot65=235'))],
        'En serie kostar 65 kr och skohyran 40 kr.',
        'Bea betalar för en serie mer än Ali. Vad kostar den serien?')


def u_1_1669(g):
    return en(
        [li(r'Låt klassen beställa \(x\) tröjor utan tryck och \(y\) med tryck',
            system(r'x+y=30', r'120x+180y=4\,560')),
         li(r'Sätt in \(x=30-y\) i kostnadsekvationen',
            *rader(r'120(30-y)+180y=4\,560', r'3600+60y=4\,560', r'60y=960', r'y=16')),
         li('Antalet tröjor utan tryck', mt(r'x=30-16=14')),
         li('Kontroll av kostnaden', mt(r'120\cdot14+180\cdot16=1680+2880'), mt(r'=4\,560'))],
        'Klassen beställer 14 tröjor utan tryck och 16 tröjor med tryck.',
        'Skriv en ekvation för antalet tröjor och en för kostnaden.')


def u_1_1670(g):
    return en(
        [li(r'Låt \(x\) liter mjölk och \(y\) liter grädde blandas',
            p(r'Blandningen ska innehålla \(0{,}05\cdot6=0{,}3\) liter fett.'),
            system(r'x+y=6', r'0{,}03x+0{,}15y=0{,}3')),
         li(r'Sätt in \(x=6-y\) i fettekvationen',
            *rader(r'0{,}03(6-y)+0{,}15y=0{,}3', r'0{,}18+0{,}12y=0{,}3', r'0{,}12y=0{,}12', r'y=1')),
         li('Mängden mjölk', mt(r'x=6-1=5')),
         li('Kontroll av fettet', mt(r'0{,}03\cdot5+0{,}15\cdot1=0{,}15+0{,}15'), mt(r'=0{,}3'))],
        'Det behövs 5 liter mjölk och 1 liter grädde.',
        'En ekvation gäller volymen. Den andra gäller hur mycket fett som finns i blandningen.')


def u_1_1671(g):
    return en(
        [li(r'Farterna med och mot vinden: \(\text{fart}=\dfrac{\text{sträcka}}{\text{tid}}\)',
            *rader(r'\frac{1800}{2}=900\text{ km/h}', r'\frac{1800}{2{,}5}=720\text{ km/h}')),
         li(r'Låt planets fart i stilla luft vara \(v\) och vindens fart \(u\)', system(r'v+u=900', r'v-u=720')),
         li(r'Addera ekvationerna, så försvinner \(u\)', *rader(r'2v=1620', r'v=810')),
         li('Vindens fart', mt(r'u=900-810=90'))],
        'Planets fart i stilla luft är 810 km/h och vindens fart 90 km/h.',
        'Räkna först ut farten med vinden och farten mot vinden.')


def u_1_1672(g):
    return en(
        [li(r'Lika kostnad där \(50x=600+20x\)', *rader(r'30x=600', r'x=20'),
            p(r'Linjerna skär varandra i \((20;\ 1000)\).')),
         li('Efter skärningspunkten ligger årskortets linje lägst',
            p('Årskortet kostar 30 kr mindre per besök. Vid 20 besök kostar båda 1 000 kr, och vid fler besök är '
              'årskortet billigare.')),
         li(r'Kontroll med 21 besök', *rader(r'50\cdot21=1050', r'600+20\cdot21=1020'))],
        'Årskortet blir billigare från 21 besök.',
        'Vid skärningspunkten kostar båda lika mycket. Vad händer efter den?')


def u_1_1673(g):
    return en(
        [li(r'Låt tiotalssiffran vara \(a\) och entalssiffran \(b\)',
            p(r'Talet är \(10a+b\). Med siffrorna i omvänd ordning blir talet \(10b+a\).')),
         li('Siffersumman och skillnaden mellan talen', system(r'a+b=11', r'10b+a=10a+b+27')),
         li('Förenkla den andra ekvationen', *rader(r'9b-9a=27', r'b-a=3')),
         li(r'Addera \(a+b=11\) och \(b-a=3\), så försvinner \(a\)', *rader(r'2b=14', r'b=7', r'a=11-7=4')),
         li('Kontroll: talet är 47', mt(r'74-47=27'), p(r'Siffersumman är \(4+7=11\).'))],
        'Talet är 47.',
        r'Ett tal med tiotalssiffran \(a\) och entalssiffran \(b\) är värt \(10a+b\).')


def u_1_1674(g):
    return en(
        [li(r'Låt kafeterian sälja \(x\) smoothies och \(y\) bars', system(r'x+y=64', r'35x+15y=1640')),
         li(r'Sätt in \(y=64-x\) i intäktsekvationen',
            *rader(r'35x+15(64-x)=1640', r'20x+960=1640', r'20x=680', r'x=34')),
         li('Antalet bars', mt(r'y=64-34=30')),
         li('Kontroll av intäkten', mt(r'35\cdot34+15\cdot30=1190+450'), mt(r'=1640'))],
        'Kafeterian säljer 34 smoothies och 30 bars.',
        'En ekvation räknar varor och en räknar kronor.')


def u_1_1675(g):
    ut = en(
        [li(r'Systemet är \(x+y=30\) och \(40x+15y=910\)', p('Lösningen stämmer i intäktsekvationen:'),
            mt(r'40\cdot18{,}4+15\cdot11{,}6=736+174'), mt(r'=910')),
         li('Ett antal sålda saker är ett heltal',
            p('Emma kan inte ha sålt 18,4 tröjor. Om man avrundar stämmer inte intäkten:'),
            mt(r'40\cdot18+15\cdot12=900')),
         li('Någon av uppgifterna om försäljningen är fel',
            p('Antingen intäkten eller antalet saker måste vara fel.'))],
        'Antalet måste vara ett heltal, så någon av uppgifterna stämmer inte.',
        'Kan man sälja en del av en tröja?')
    ut['t'] = byt(g, 'Hon säljer 30 saker och får in 910 kr. Hon ställer upp ett ekvationssystem och får lösningen',
                  'Totalt säljer Emma 30 saker och får in 910 kr. Ekvationssystemet för försäljningen har lösningen')
    return ut


def u_1_1676(g):
    return en(
        [li(r'Låt priset vara \(k\) kr per kWh och den fasta avgiften \(m\) kr',
            system(r'm+300k=640', r'm+450k=880')),
         li(r'De extra 150 kWh i december kostar \(880-640=240\) kr', *rader(r'150k=240', r'k=1{,}6')),
         li(r'Sätt in \(k=1{,}6\) i \(m+300k=640\)', *rader(r'm+480=640', r'm=160')),
         li('Kontroll av decemberräkningen', mt(r'160+450\cdot1{,}6=160+720=880'))],
        'Priset är 1,60 kr per kWh och den fasta avgiften 160 kr.',
        'Den fasta avgiften är lika stor båda månaderna. Vad kostar de extra 150 kWh?')


def u_1_1677(g):
    return en(
        [li(r'Låt hönseriet använda \(x\) små och \(y\) stora kartonger', system(r'x+y=15', r'6x+12y=150')),
         li('Dela äggekvationen med 6', mt(r'x+2y=25')),
         li(r'Subtrahera \(x+y=15\) från \(x+2y=25\), så försvinner \(x\)', *rader(r'y=10', r'x=15-10=5')),
         li('Kontroll av antalet ägg', mt(r'6\cdot5+12\cdot10=30+120=150'))],
        'Det används 5 små och 10 stora kartonger.',
        'Skriv en ekvation för antalet kartonger och en för antalet ägg.')


def u_1_1678(g):
    ut = en(
        [li(r'Låt Noah vara \(n\) år och Saga \(s\) år nu',
            p(r'För 5 år sedan var de \(n-5\) och \(s-5\) år. Om 7 år är de \(n+7\) och \(s+7\) år.'),
            system(r's-5=4(n-5)', r's+7=2(n+7)')),
         li(r'Lös ut \(s\) ur båda ekvationerna', *rader(r's=4n-15', r's=2n+7')),
         li(r'Sätt uttrycken för \(s\) lika', *rader(r'4n-15=2n+7', r'2n=22', r'n=11', r's=2\cdot11+7=29')),
         li('Kontroll: för 5 år sedan var de 6 och 24 år, om 7 år 18 och 36 år', *rader(r'24=4\cdot6', r'36=2\cdot18'))],
        'Noah är 11 år och Saga 29 år.',
        'Hur gamla var de för 5 år sedan, och hur gamla är de om 7 år?')
    ut['t'] = byt(g, 'Om 7 år är hon dubbelt så gammal som han.', 'Om 7 år är Saga dubbelt så gammal som Noah.')
    return ut


def u_1_1679(g):
    return en(
        [li(r'Låt en t-shirt ha kostat \(t\) kr och en keps \(k\) kr före rean', mt(r'2t+k=470')),
         li(r'På rean är förändringsfaktorerna 0,8 och 0,9', *rader(r'2\cdot0{,}8t+0{,}9k=387', r'1{,}6t+0{,}9k=387')),
         li(r'Sätt in \(k=470-2t\)',
            *rader(r'1{,}6t+0{,}9(470-2t)=387', r'1{,}6t+423-1{,}8t=387', r'-0{,}2t=-36', r't=180')),
         li('Kepsens pris', mt(r'k=470-2\cdot180=110')),
         li('Kontroll med reapriserna', mt(r'1{,}6\cdot180+0{,}9\cdot110=288+99'), mt(r'=387'))],
        'Före rean kostade en t-shirt 180 kr och en keps 110 kr.',
        'En sänkning med 20 % betyder att man betalar 80 % av priset.')


def u_1_1680(g):
    return en(
        [li(r'Låt \(x\) elever gå i årskurs 1 och \(y\) i årskurs 2', system(r'x+y=540', r'0{,}45x+0{,}30y=207')),
         li(r'Sätt in \(y=540-x\) i cyklistekvationen',
            *rader(r'0{,}45x+0{,}30(540-x)=207', r'0{,}15x+162=207', r'0{,}15x=45', r'x=300')),
         li('Antalet elever i årskurs 2', mt(r'y=540-300=240')),
         li('Kontroll av antalet cyklister', mt(r'0{,}45\cdot300+0{,}30\cdot240'), mt(r'=135+72=207'))],
        'Det går 300 elever i årskurs 1 och 240 i årskurs 2.',
        'Antalet cyklister i en årskurs är andelen gånger antalet elever där.')


def u_1_1681(g):
    return en(
        [li(r'Låt Johanna springa i \(x\) h och gå i \(y\) h: \(\text{sträcka}=\text{fart}\cdot\text{tid}\)',
            system(r'x+y=1{,}5', r'10x+5y=12')),
         li(r'Sätt in \(y=1{,}5-x\) i sträckekvationen',
            *rader(r'10x+5(1{,}5-x)=12', r'5x+7{,}5=12', r'5x=4{,}5', r'x=0{,}9')),
         li('Gångtiden och omvandling till minuter',
            *rader(r'y=1{,}5-0{,}9=0{,}6', r'0{,}9\text{ h}=0{,}9\cdot60\text{ min}=54\text{ min}',
                   r'0{,}6\text{ h}=0{,}6\cdot60\text{ min}=36\text{ min}')),
         li('Kontroll av sträckan', mt(r'10\cdot0{,}9+5\cdot0{,}6=9+3=12'))],
        'Johanna springer i 54 minuter och går i 36 minuter.',
        'Ställ upp en ekvation för tiden och en för sträckan. Räkna i timmar.')


def u_1_1682(g):
    return en(
        [li(r'Fryspunkten och kokpunkten ger två ekvationer för \(k\) och \(m\)',
            system(r'k\cdot0+m=32', r'k\cdot100+m=212')),
         li(r'Den första ekvationen ger \(m\) direkt', *rader(r'm=32', r'100k=212-32=180', r'k=1{,}8'),
            p(r'Sambandet är \(F=1{,}8C+32\).')),
         li(r'Samma tal på båda skalorna: sätt \(F=C\)', *rader(r'C=1{,}8C+32', r'-0{,}8C=32', r'C=-40')),
         li(r'Kontroll: \(-40\) °C i Fahrenheit', mt(r'1{,}8\cdot(-40)+32'), mt(r'=-72+32=-40'))],
        'Båda skalorna visar samma tal vid −40 °C, som också är −40 °F.',
        r'Bestäm först sambandet. Vad gäller om \(F\) och \(C\) är lika?')


def u_1_1683(g):
    return en(
        [li(r'Intäkten är \(79x\) kr och kostnaden \(1200+31x\) kr',
            p('Vinst betyder att intäkten är större än kostnaden.')),
         li(r'Intäkt och kostnad är lika vid skärningspunkten', *rader(r'79x=1200+31x', r'48x=1200', r'x=25'),
            p('Vid 25 påsar är vinsten 0 kr.')),
         li('Kontroll med 26 påsar', *rader(r'79\cdot26=2054', r'1200+31\cdot26=2006'),
            p('Intäkten är 48 kr större än kostnaden.'))],
        'Företaget måste sälja 26 påsar för att gå med vinst.',
        'Vid skärningspunkten går företaget jämnt upp. Hur många påsar behövs för vinst?')


def u_1_1684(g):
    return en(
        [li(r'a) Låt en minut kosta \(a\) kr och ett sms \(b\) kr', system(r'120a+80b=196', r'90a+150b=192')),
         li(r'Multiplicera med 3 och med 4 så att \(a\) får samma koefficient',
            system(r'360a+240b=588', r'360a+600b=768')),
         li(r'Subtrahera den övre ekvationen från den undre, så försvinner \(a\)', *rader(r'360b=180', r'b=0{,}5')),
         li(r'Sätt in \(b=0{,}5\) i \(120a+80b=196\)', *rader(r'120a+40=196', r'120a=156', r'a=1{,}3')),
         li(r'b) Kostnaden för 60 minuter och 40 sms', *rader(r'60\cdot1{,}3+40\cdot0{,}5', r'=78+20=98'))],
        'a) 1,30 kr per minut och 0,50 kr per sms. b) 60 minuter och 40 sms kostar 98 kr.',
        'Multiplicera ekvationerna så att antingen minuterna eller sms:en får samma koefficient.')


def u_1_1685(g):
    return en(
        [li('Den starka lösningen tar slut först, så all den används',
            p('Den svaga lösningen fylls på tills halten är 15 %.')),
         li(r'Låt \(x\) liter av 5 %-lösningen användas och blandningen bli \(V\) liter',
            p('Saltet i blandningen är 15 % av hela volymen.'),
            system(r'x+1{,}5=V', r'0{,}05x+0{,}20\cdot1{,}5=0{,}15V')),
         li(r'Sätt in \(V=x+1{,}5\) i saltekvationen',
            *rader(r'0{,}05x+0{,}3=0{,}15(x+1{,}5)', r'0{,}05x+0{,}3=0{,}15x+0{,}225', r'0{,}1x=0{,}075', r'x=0{,}75')),
         li('Hela volymen', mt(r'V=0{,}75+1{,}5=2{,}25')),
         li('Kontroll av saltet', *rader(r'0{,}05\cdot0{,}75+0{,}3=0{,}3375', r'0{,}15\cdot2{,}25=0{,}3375'))],
        'Han kan göra 2,25 liter lösning med 15 % salt.',
        'Hela den starka lösningen ska användas. Hur mycket svag lösning behövs då?')


def u_1_1686(g):
    return en(
        [li(r'Farterna med och mot vinden: \(\text{fart}=\dfrac{\text{sträcka}}{\text{tid}}\)',
            *rader(r'\frac{24}{1}=24\text{ km/h}', r'\frac{24}{1{,}5}=16\text{ km/h}')),
         li(r'Låt Evas egen fart vara \(v\) och vindens fart \(u\)', system(r'v+u=24', r'v-u=16')),
         li(r'Addera ekvationerna, så försvinner \(u\)', *rader(r'2v=40', r'v=20')),
         li(r'Tiden utan vind: \(\text{tid}=\dfrac{\text{sträcka}}{\text{fart}}\)',
            *rader(r'\frac{24}{20}=1{,}2\text{ h}', r'1{,}2\cdot60\text{ min}=72\text{ min}'))],
        'Utan vind hade turen tagit 72 minuter.',
        'Bestäm först Evas egen fart med ett ekvationssystem.')


def u_1_1687(g):
    return en(
        [li(r'Taxi A: låt priset vara \(k\) kr per km och grundavgiften \(m\) kr', system(r'm+6k=186', r'm+15k=375')),
         li(r'De extra 9 km kostar \(375-186=189\) kr', *rader(r'9k=189', r'k=21', r'm=186-6\cdot21=60')),
         li('Taxi B: 60 kr högre grundavgift och 3 kr mindre per km', *rader(r'A(x)=60+21x', r'B(x)=120+18x')),
         li(r'a) Sätt kostnaderna lika', *rader(r'60+21x=120+18x', r'3x=60', r'x=20')),
         li('b) Jämför kostnaderna för 40 km', *rader(r'A(40)=60+840=900', r'B(40)=120+720=840'),
            p('Efter 20 km är taxi B billigast, eftersom den har lägre pris per km.'))],
        'a) Bolagen kostar lika mycket vid 20 km. b) Taxi B är 60 kr billigare för 40 km.',
        'Bestäm taxi A:s pris först. Skriv sedan en formel för varje bolag.')


def u_1_1688(g):
    return en(
        [li(r'Låt trappan vara \(L\) lång, Linas fart \(v\) och trappans fart \(u\)',
            p(r'Farterna räknas i trappans längd per sekund.'),
            system(r'v=\dfrac{L}{40}', r'v+u=\dfrac{L}{24}')),
         li(r'Lös ut trappans fart \(u\)', mt(r'u=\frac{L}{24}-\frac{L}{40}'), mt(r'=\frac{5L-3L}{120}=\frac{L}{60}')),
         li(r'a) Lina står still: trappan ensam tar henne upp', mt(r'\text{tid}=\frac{L}{L/60}=60\text{ s}')),
         li(r'b) Nedför mot trappan blir farten \(v-u\)', mt(r'v-u=\frac{L}{40}-\frac{L}{60}'),
            mt(r'=\frac{3L-2L}{120}=\frac{L}{120}'), mt(r'\text{tid}=\frac{L}{L/120}=120\text{ s}')),
         li('Jämför med trappan stilla',
            p('Mot trappan går det långsammare än de 40 s det tar när trappan står still.'))],
        'a) Det tar 60 sekunder. b) Det tar 120 sekunder.',
        r'Låt trappans längd vara \(L\). Uttryck Linas fart och trappans fart med \(L\).')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
