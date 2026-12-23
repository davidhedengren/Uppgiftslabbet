# Omgång 66: meningar i frågorna börjar inte med en siffra. Små antal skrivs med bokstäver och
# övriga meningar har fått en ny ordföljd. Skalor och omvandlingar ("1 ruta = 1 N") är kvar.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

BYT = {
'fy1': {
 '2.144': [('72 % av blockets volym ligger under vattenytan.', 'Under vattenytan ligger 72 % av blockets volym.')],
 '3.232': [('45 s senare startar cyklist B från samma skylt i samma riktning med 8,0 m/s.', 'Cyklist B startar från samma skylt 45 s senare, i samma riktning med 8,0 m/s.')],
 '7.75': [('84 % av elenergin värmer vattnet och resten går till omgivningen.', 'Vattnet tar upp 84 % av elenergin, och resten går till omgivningen.')],
 '7.77': [('82 % av effekten värmer 1,2 kg vatten från 18 °C till 80 °C.', 'Av effekten går 82 % till att värma 1,2 kg vatten från 18 °C till 80 °C.')],
 '9.151': [('10 % av kolets massa är nytt kol', 'Av kolets massa är 10 % nytt kol')],
 '2.151': [('60 % av träbitens volym ligger under ytan.', 'Under ytan ligger 60 % av träbitens volym.')],
 '7.61': [('68 % av elenergin värmer vatten som då ökar 45 K i temperatur.', 'Av elenergin går 68 % till att värma vatten, vars temperatur då ökar med 45 K.')],
 '7.165': [('30 % av hammarhuvudets rörelseenergi värmer spiken.', 'Av hammarhuvudets rörelseenergi går 30 % till att värma spiken.')],
 '8.457': [('85 % av elenergin värmer vattnet.', 'Vattnet tar upp 85 % av elenergin.')],
 '3.407': [('1,00 s senare skjuts partikel B rakt ner från samma höjd med 19,64 m/s.', 'Partikel B skjuts rakt ner från samma höjd 1,00 s senare med farten 19,64 m/s.')],
 '2.289': [('80 % av träbitens volym ligger under vattenytan.', 'Under vattenytan ligger 80 % av träbitens volym.')],
 '9.378': [('1,00 % av fotonerna riktas mot en tumör och 20,0 % av dessa absorberas.', 'Av fotonerna riktas 1,00 % mot en tumör, och 20,0 % av dessa absorberas.')],
 '6.318': [('40 % av föremålets volym är under vattenytan.', 'Under vattenytan ligger 40 % av föremålets volym.')],
 '6.463': [('100 g vatten hälls i högra sidan.', 'I högra sidan hälls 100 g vatten.')],
 '5.436': [('3,0 s efter krocken är avståndet mellan dem 2,7 m, och B', 'När det har gått 3,0 s är avståndet mellan dem 2,7 m, och B')],
 '7.257': [('60 % av rörelseenergin värmer bromsskivorna, som är', 'Av rörelseenergin går 60 % till att värma bromsskivorna, som är')],
 '3.750': [('2,0 s senare passerar den samma fotocell på väg åt vänster.', 'Den passerar samma fotocell 2,0 s senare på väg åt vänster.')],
 '3.852': [('4,0 s efter att inbromsningen började åker den', 'När det har gått 4,0 s sedan inbromsningen började åker den')],
},
'fy2': {
 '1.119': [('2,0 s senare rör den sig uppåt', 'Efter 2,0 s rör den sig uppåt')],
 '4.426': [('3,00 mm från gittret är avståndet mellan de båda första ordningens maximum 1,2 mm.', 'På avståndet 3,00 mm från gittret är det 1,2 mm mellan de båda första ordningens maximum.')],
 '4.491': [('60 % av ljuset förloras innan det når näthinnan.', 'Av ljuset förloras 60 % innan det når näthinnan.')],
},
'ma1': {
 '0.758': [('12 av 30 elever cyklar till skolan.', 'I en klass cyklar 12 av 30 elever till skolan.')],
 '0.760': [('35 % av 240 personer väljer alternativ A.', 'Av 240 personer väljer 35 % alternativ A.')],
 '0.761': [('18 elever motsvarar 30 % av en grupp. Hur många elever finns i hela gruppen?', 'Om 18 elever är 30 % av en grupp, hur många elever finns då i hela gruppen?')],
 '0.766': [('84 kr ska delas mellan två personer i förhållandet', 'Två personer ska dela 84 kr i förhållandet')],
 '0.770': [('3 kg äpplen kostar', 'Tre kilogram äpplen kostar')],
 '0.780': [('42 personer motsvarar 35 % av alla deltagare.', 'I ett lopp är 35 % av deltagarna nybörjare. Det är 42 personer.')],
 '0.781': [('28 av 80 elever åker buss till skolan.', 'I en årskurs åker 28 av 80 elever buss till skolan.')],
 '0.783': [('60 % av eleverna går i årskurs 1.', 'I årskurs 1 går 60 % av eleverna.')],
 '0.796': [('5 likadana', 'Fem likadana')],
 '0.798': [('4 m av en kabel', 'Fyra meter av en kabel')],
 '3.24': [('18 % av \\(a\\) är lika med \\(b\\).', 'Talet \\(b\\) är 18 % av talet \\(a\\).')],
 '3.80': [('20 000 kr sätts in på ett konto.', 'Du sätter in 20 000 kr på ett konto.'), ('sätts ytterligare 5 000 kr in.', 'sätter du in ytterligare 5 000 kr.')],
 '3.87': [('20 000 kr står på ett konto med 2 % ränta.', 'På ett konto med 2 % ränta står 20 000 kr.')],
 '3.126': [('10 000 kr växer till', 'Ett sparbelopp på 10 000 kr växer till')],
 '3.128': [('35 % var papper.', 'Av materialet var 35 % papper.'), ('18 % var glas.', 'Av materialet var 18 % glas.')],
 '3.142': [('5 000 bakterier läggs på rad utan mellanrum.', 'Anta att 5 000 bakterier läggs på rad utan mellanrum.')],
 '3.203': [('10 000 kr växer med', 'Ett sparbelopp på 10 000 kr växer med')],
 '3.217': [('8 000 kr sätts in på ett konto', 'Du sätter in 8 000 kr på ett konto')],
 '3.223': [('7 500 kr står på ett konto med 1,8 % årlig ränta.', 'På ett konto med 1,8 % årlig ränta står 7 500 kr.')],
 '3.448': [('12 % av ett belopp är 30 kr. Hur stort är hela beloppet?', 'Om 12 % av ett belopp är 30 kr, hur stort är då hela beloppet?')],
 '5.31': [('9 av eleverna åker', 'Nio av eleverna åker')],
 '5.60': [('60 patienter får det nya läkemedlet och 45 av dem blir bättre. 80 patienter får det gamla läkemedlet och 52 av dem blir bättre.', 'Av 60 patienter som får det nya läkemedlet blir 45 bättre. Av 80 patienter som får det gamla läkemedlet blir 52 bättre.')],
 '5.114': [('2 400 personer svarar, och', 'Totalt svarar 2 400 personer, och')],
 '5.171': [('200 personer köper var sin skraplott', 'På en marknad köper 200 personer var sin skraplott')],
 '5.180': [('100 av dem svarar aldrig.', 'Av dem är det 100 som aldrig svarar.')],
 '5.219': [('200 personer väljs från populationen', 'I en undersökning väljs 200 personer från populationen')],
 '5.225': [('300 personer väljs slumpmässigt till en enkät, men', 'Till en enkät väljs 300 personer slumpmässigt, men')],
 '5.435': [('5 är laddade och 2 är urladdade.', 'Fem är laddade och två är urladdade.')],
 '5.441': [('5 ger gula blommor och 2 ger röda.', 'Fem ger gula blommor och två ger röda.')],
 '5.529': [('620 svarar.', 'Bara 620 svarar.')],
 '6.21': [('15 % av budgeten går till fritid och kultur.', 'Till fritid och kultur går 15 % av budgeten.')],
 '6.40': [('92 % svarar ja.', 'Av dem som svarar säger 92 % ja.')],
 '6.114': [('120 personer har i genomsnitt 18 minuters resväg till närmaste vårdcentral. 80 personer har i genomsnitt 32 minuter.', 'I en by har 120 personer i genomsnitt 18 minuters resväg till närmaste vårdcentral. De övriga 80 personerna har i genomsnitt 32 minuters resväg.')],
 '7.16': [('47 delar kostar 198 kr styck.', 'Ett företag köper 47 delar för 198 kr styck.')],
 '7.42': [('200 ml saftkoncentrat späds med vatten till', 'Du späder 200 ml saftkoncentrat med vatten till')],
 '7.43': [('2,0 liter vatten avdunstar, men', 'Sedan avdunstar 2,0 liter vatten, men')],
 '7.58': [('2,0 liter av en 30-procentig lösning späds med vatten till 12 %.', 'En 30-procentig lösning har volymen 2,0 liter. Den späds med vatten till 12 %.')],
 '7.67': [('4 liter väggfärg', 'Fyra liter väggfärg')],
 '7.77': [('5 ml färglösning med koncentrationen 100 mg/ml späds till', 'En laborant späder 5 ml färglösning med koncentrationen 100 mg/ml till')],
 '7.81': [('500 ml lösning innehåller', 'En lösning på 500 ml innehåller')],
 '7.144': [('2,5 liter golvlack räcker', 'En burk med 2,5 liter golvlack räcker')],
 '7.148': [('12 meter kopparrör', 'Tolv meter kopparrör')],
 '7.161': [('3,0 liter 20-procentig lösning blandas med 2,0 liter 5-procentig.', 'Du blandar 3,0 liter 20-procentig lösning med 2,0 liter 5-procentig lösning.')],
 '7.179': [('9,8 % behöver kontrolleras. Gör ett rimligt överslag av antalet artiklar.', 'Av dem behöver 9,8 % kontrolleras. Gör ett rimligt överslag av hur många artiklar det är.')],
 '7.543': [('20 droppar är 1 ml.', 'Tjugo droppar är 1 ml.')],
 '0.822': [('960 kr ska delas mellan A, B och C i förhållandet', 'Personerna A, B och C ska dela 960 kr i förhållandet')],
 '0.841': [('8 % av detaljerna blir felaktiga och kasseras.', 'Av detaljerna blir 8 % felaktiga och kasseras.')],
 '0.915': [('28 elever betalar 195 kr var för en skolresa. Ungefär hur mycket betalar de tillsammans?', 'En skolresa kostar 195 kr per elev. Ungefär hur mycket betalar 28 elever tillsammans?')],
 '0.945': [('4 elever spelar båda', 'Fyra elever spelar båda')],
 '0.961': [('15 % av materialet är elastan.', 'Av materialet är 15 % elastan.')],
 '0.962': [('6 840 av dem röstade.', 'Av dem röstade 6 840.')],
 '0.966': [('5 % av innehållet är salt.', 'Av innehållet är 5 % salt.')],
 '0.967': [('25 % av kvinnorna och 40 % av männen arbetar deltid.', 'Av kvinnorna arbetar 25 % deltid, och av männen 40 %.')],
 '0.981': [('3 pennor kostar', 'Tre pennor kostar')],
 '0.1022': [('300 g av en blandning med 20 % socker blandas med 200 g av en blandning med 45 % socker.', 'Du rör ihop 300 g av en blandning med 20 % socker och 200 g av en blandning med 45 % socker.')],
 '0.1023': [('2 % av befolkningen har sjukdomen.', 'I befolkningen har 2 % sjukdomen.')],
 '5.618': [('25 elever svarar på en frågesport', 'I en klass svarar 25 elever på en frågesport')],
 '0.1221': [('72 kr ska delas mellan Ella och Omar i förhållandet', 'Ella och Omar ska dela 72 kr i förhållandet')],
 '3.674': [('8 000 kr sätts in på ett konto', 'Du sätter in 8 000 kr på ett konto')],
 '3.678': [('25 000 kr sätts in på ett konto', 'Du sätter in 25 000 kr på ett konto')],
 '5.666': [('250 svarar, och', 'Bara 250 svarar, och')],
 '5.670': [('600 svarar, och', 'Bara 600 svarar, och')],
 '1.1874': [('12 betalade fullt pris, 3 fick 20 % rabatt och 3 betalade halvt pris.', 'Tolv betalade fullt pris, tre fick 20 % rabatt och tre betalade halvt pris.')],
},
'matf1': {
 '1.319': [('6 gäster åt båda', 'Sex gäster åt båda')],
 '1.320': [('20 elever spelar ett instrument, och', 'Det är 20 elever som spelar ett instrument, och')],
 '1.322': [('6 tränar både höjdhopp och löpning', 'Av dem tränar 6 både höjdhopp och löpning'), ('1 person tränar alla', 'En person tränar alla')],
 '1.147': [('15 talar engelska och spanska, 11 engelska och tyska, 8 spanska och tyska och 5 alla tre.', 'Av dem talar 15 både engelska och spanska, 11 både engelska och tyska, 8 både spanska och tyska och 5 alla tre.')],
 '1.334': [('28 av dem har katt, 31 har hund och 6 har båda djuren.', 'Av dem har 28 katt, 31 hund och 6 båda djuren.')],
 '1.335': [('5 deltagare gjorde', 'Fem deltagare gjorde')],
 '1.336': [('11 personer tillhör', 'Elva personer tillhör')],
 '1.47': [('9 elever deltar', 'Nio elever deltar')],
 '1.347': [('36 elever åker skidor, 31 åker skridskor och 8 gör båda delarna.', 'Det är 36 elever som åker skidor, 31 som åker skridskor och 8 som gör båda delarna.')],
 '1.348': [('22 av bilarna är varken', 'Av bilarna är 22 varken')],
 '1.350': [('59 köper frukt, 54', 'Av dem köper 59 frukt, 54'), ('18 köper både frukt och bröd, 17 både', 'Det är 18 kunder som köper både frukt och bröd, 17 både'), ('5 kunder köper alla', 'Fem kunder köper alla')],
 '1.351': [('60 personer ser film A, 56 film B och 50 film C. 19 ser både A och B, 14', 'Film A ses av 60 personer, film B av 56 och film C av 50. Av dem ser 19 både A och B, 14')],
 '1.360': [('17 personer dricker', 'Sjutton personer dricker')],
 '1.365': [('5 gäster köpte', 'Fem gäster köpte')],
 '1.177': [('22 följer både fotboll och ishockey, 18 fotboll och basket, 14 ishockey och basket, och 7 följer alla tre.', 'Av dem följer 22 både fotboll och ishockey, 18 både fotboll och basket, 14 både ishockey och basket och 7 alla tre.')],
 '1.368': [('21 tränar både styrka', 'Av dem tränar 21 både styrka'), ('5 medlemmar tränar alla', 'Fem medlemmar tränar alla')],
 '1.369': [('58 är utbildade i första hjälpen, 56 i brandskydd och 44 har truckkort. 22 har både', 'Av dem är 58 utbildade i första hjälpen och 56 i brandskydd, och 44 har truckkort. Det är 22 som har både'), ('15 anställda har ingen', 'Femton anställda har ingen')],
 '1.205': [('44 av dem läser tyska.', 'Av dem läser 44 tyska.')],
 '1.206': [('25 personer använder ingen av tjänsterna.', 'Det är 25 personer som inte använder någon av tjänsterna.')],
 '1.207': [('23 provar båda.', 'Av dem provar 23 båda.')],
 '1.62': [('51 mätvärden avrundas till', 'I en mätserie avrundas 51 mätvärden till')],
 '1.65': [('13 elever väljer', 'Tretton elever väljer')],
 '1.393': [('31 heltal väljs.', 'Man väljer 31 heltal.')],
 '1.396': [('25 heltal väljs.', 'Man väljer 25 heltal.')],
 '1.466': [('20 likadana', 'Tjugo likadana')],
 '1.42': [('12 personer ska', 'Tolv personer ska')],
 '2.35': [('462 enkronor, 105 tvåkronor och 182 femkronor ska fördelas', 'En butik har 462 enkronor, 105 tvåkronor och 182 femkronor. De ska fördelas')],
 '2.92': [('46 lådor med 29 äpplen i varje packas om', 'En fruktodlare har 46 lådor med 29 äpplen i varje. Äpplena packas om')],
 '1.490': [('6 elever spelar båda.', 'Sex elever spelar båda.')],
 '1.491': [('8 tränar styrka och kondition, 4 styrka och yoga, 5 kondition och yoga, och 2 tränar alla tre.', 'Av dem tränar 8 både styrka och kondition, 4 både styrka och yoga, 5 både kondition och yoga och 2 alla tre.')],
 '1.504': [('11 positiva', 'Elva positiva')],
 '1.507': [('26 personer åker i sju bilar.', 'I sju bilar åker 26 personer.')],
 '1.508': [('15 personer jämför', 'Femton personer jämför')],
 '1.560': [('2 personer väljs', 'Två personer väljs')],
 '1.780': [('250 tomater väger var och en ett', 'Var och en av 250 tomater väger ett')],
 '4.529': [('100 fiskar sätts ut i en damm', 'Man sätter ut 100 fiskar i en damm')],
 '4.530': [('20 ormar släpps ut på en ö', 'Man släpper ut 20 ormar på en ö')],
 '4.533': [('61 älgar flyttas till ett nytt område.', 'Till ett nytt område flyttas 61 älgar.')],
 '4.561': [('1,00 g kol i levande materia innehåller', 'I levande materia innehåller 1,00 g kol')],
},
}


def monster(a):
    # Texterna blandar vanligt och hårt mellanslag. Matcha bara i början av en mening.
    return re.compile(r'(?<!\d[ \u00a0])(?<![\w,])' + '[ \u00a0]'.join(re.escape(x) for x in a.split(' ')))


def byt(s, par, traff):
    for i, (a, b) in enumerate(par):
        if b in s.replace('\u00a0', ' '):
            traff.add(i)
            continue
        ny, n = monster(a).subn(lambda m: b, s)
        if n:
            traff.add(i)
            s = ny
    return s


def main(skriv):
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q, traff = k.kopia(uid), set()
            for o in [q] + list(q.get('spelDelar') or []):
                for f in ('t', 'fraga', 'spelIntro'):
                    if isinstance(o.get(f), str):
                        o[f] = byt(o[f], par, traff)
            for i, (a, b) in enumerate(par):
                if i not in traff:
                    print('SAKNAS', kurs, uid, a)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)


if __name__ == '__main__':
    main('--skriv' in sys.argv)
