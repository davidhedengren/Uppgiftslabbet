r"""Kvalitetslyft fas 5, Ma2c: tillämpningar av ekvationssystem, andra delen 1.951–1.968, 6.04 och 1.1200–1.1207
(27 uppgifter, 2026-12-21).

Facit var rader utan rubriker eller hade mallrubriker (”Ställ upp ett ekvationssystem med en obekant för varje okänd
storhet”, ”Sätt in värdet i en av ekvationerna”, ”Substitutionsmetoden: …”), ⇒-kedjor och \(\begin{gathered}\). Nu
börjar facit med vad variablerna står för, rubrikerna säger vad som jämförs eller elimineras, varje beräkning står på
en egen rad och textuppgifterna slutar med en kontroll mot uppgiftens data. Flervalen 1.951, 1.958, 1.966 och 1.1202
förklarar varför varje ekvation i det rätta systemet stämmer. Ledtrådarna skriver variablerna som matematik.
1.961 och 1.968 säger Malte och Sara i stället för han och hon. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma2-ekvationssystem-tillampningar-b-2026-12-21.py [--skriv]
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


def u_1_951(g):
    return en(
        [li('Antalet biljetter är 10', mt(r'x+y=10')),
         li(r'\(x\) vuxenbiljetter kostar \(100x\) kr och \(y\) barnbiljetter \(50y\) kr', mt(r'100x+50y=700'))],
        r'\(x+y=10\) och \(100x+50y=700\)',
        'Skriv en ekvation för antalet biljetter och en för priset. Vilket pris hör till \\(x\\)?')


def u_1_952(g):
    return en(
        [li(r'Låt kaffet kosta \(k\) kr och bullen \(b\) kr', system(r'k+b=50', r'k+2b=70')),
         li('Det andra köpet har en bulle mer', mt(r'b=70-50=20')),
         li(r'Sätt in \(b=20\) i \(k+b=50\)', mt(r'k=50-20=30'))],
        'Kaffet kostar 30 kr och bullen 20 kr.',
        'Vad skiljer de två köpen åt?')


def u_1_953(g):
    return en(
        [li(r'Låt en penna kosta \(p\) kr och ett sudd \(s\) kr', system(r'3p+s=35', r'2p+s=25')),
         li(r'Det första köpet har en penna mer, så \(s\) försvinner vid subtraktion', mt(r'p=35-25=10')),
         li(r'Sätt in \(p=10\) i \(2p+s=25\)', *rader(r'20+s=25', r's=5'))],
        'Pennan kostar 10 kr och suddet 5 kr.',
        'Subtrahera det andra köpet från det första.')


def u_1_954(g):
    return en(
        [li(r'Låt struten kosta \(s\) kr och en kula \(k\) kr', system(r's+2k=34', r's+3k=46')),
         li('Den tredje kulan står för prisskillnaden', mt(r'k=46-34=12')),
         li(r'Sätt in \(k=12\) i \(s+2k=34\)', *rader(r's+24=34', r's=10'))],
        'En kula kostar 12 kr och struten 10 kr.',
        'Den tredje kulan förklarar prisskillnaden.')


def u_1_955(g):
    return en(
        [li(r'Låt grundavgiften vara \(a\) kr och priset per km \(k\) kr', system(r'a+5k=150', r'a+10k=250')),
         li(r'De extra 5 km kostar \(250-150=100\) kr', *rader(r'5k=100', r'k=20')),
         li(r'Sätt in \(k=20\) i \(a+5k=150\)', *rader(r'a+100=150', r'a=50'))],
        'Priset är 20 kr per km och grundavgiften 50 kr.',
        'Vad kostar de extra 5 kilometrarna?')


def u_1_956(g):
    return en(
        [li(r'Låt det större talet vara \(x\) och det mindre \(y\)', system(r'x+y=50', r'x-y=10')),
         li(r'Addera ekvationerna, så försvinner \(y\)', *rader(r'2x=60', r'x=30')),
         li(r'Sätt in \(x=30\) i \(x+y=50\)', mt(r'y=50-30=20'), p(r'Kontroll: \(30-20=10\).'))],
        '30 och 20',
        'Skriv en ekvation för summan och en för skillnaden. Vad händer om du adderar dem?')


def u_1_957(g):
    return en(
        [li(r'Låt Lisa vara \(l\) år och Max \(m\) år', system(r'l=m+3', r'l+m=21')),
         li(r'Byt \(l\) mot \(m+3\) i summan', *rader(r'(m+3)+m=21', r'2m+3=21', r'2m=18', r'm=9')),
         li('Lisa är 3 år äldre', mt(r'l=9+3=12'), p(r'Kontroll: \(12+9=21\).'))],
        'Lisa är 12 år och Max 9 år.',
        r'Ersätt \(l\) med \(m+3\) i summan.')


def u_1_958(g):
    return en(
        [li(r'”5 större än” betyder att man lägger till 5', p(r'Om \(x\) är det större talet gäller'), mt(r'x=y+5')),
         li('Summan av talen är 23', mt(r'x+y=23'))],
        r'\(x=y+5\) och \(x+y=23\)',
        'Skriv en ekvation för hur talen skiljer sig åt och en för summan.')


def u_1_959(g):
    return en(
        [li(r'Låt ett äpple kosta \(a\) kr och ett päron \(p\) kr', system(r'2a+p=13', r'a+p=9')),
         li(r'Det första köpet har ett äpple mer, så \(p\) försvinner vid subtraktion', mt(r'a=13-9=4')),
         li(r'Sätt in \(a=4\) i \(a+p=9\)', mt(r'p=9-4=5'))],
        'Ett äpple kostar 4 kr och ett päron 5 kr.',
        'Det första köpet innehåller ett äpple mer.')


def u_1_960(g):
    return en(
        [li(r'Båda uttrycken är lika med \(y\), så de är lika med varandra',
            *rader(r'100x=300+50x', r'50x=300', r'x=6')),
         li(r'Sätt in \(x=6\) i \(y=100x\)', mt(r'y=100\cdot6=600'),
            p(r'Kontroll i gym B: \(300+50\cdot6=600\).'))],
        'Vid 6 besök. Då kostar båda 600 kr.',
        r'Sätt uttrycken för \(y\) lika med varandra.')


def u_1_961(g):
    ut = en(
        [li(r'Låt Malte använda \(k\) liter koncentrat och \(v\) liter vatten', system(r'k+v=10', r'v=4k')),
         li(r'Byt \(v\) mot \(4k\) i \(k+v=10\)', *rader(r'k+4k=10', r'5k=10', r'k=2')),
         li('Fyra gånger så mycket vatten', mt(r'v=4\cdot2=8'))],
        '2 liter koncentrat och 8 liter vatten.',
        r'Kalla mängden koncentrat \(k\) och mängden vatten \(v\). Hur skriver du att vattnet är fyra gånger så '
        r'mycket?')
    ut['t'] = byt(g, 'Han använder', 'Malte använder')
    return ut


def u_1_962(g):
    return en(
        [li(r'Låt en stor låda väga \(s\) kg och en liten \(l\) kg', system(r'4s+2l=26', r'2s+2l=16')),
         li(r'Subtrahera den undre ekvationen från den övre, så försvinner \(l\)', *rader(r'2s=10', r's=5')),
         li(r'Sätt in \(s=5\) i \(2s+2l=16\)', *rader(r'10+2l=16', r'2l=6', r'l=3'))],
        'En stor låda väger 5 kg och en liten 3 kg.',
        'Båda vägningarna har två små lådor. Vad händer om du subtraherar dem?')


def u_1_963(g):
    return en(
        [li('Linjerna skär varandra i punkten \\((10,\\ 70)\\)',
            p(r'Där har båda abonnemangen samma \(x\) och samma \(y\).')),
         li(r'Kontroll med linjernas ekvationer',
            p(r'Linje A börjar på 50 kr och stiger 2 kr per GB. Linje B börjar på 10 kr och stiger 6 kr per GB.'),
            *rader(r'50+2\cdot10=70', r'10+6\cdot10=70'))],
        'Vid 10 GB. Då kostar båda 70 kr.',
        'Var korsar linjerna varandra?')


def u_1_964(g):
    return en(
        [li(r'Låt ett dubbelrum kosta \(d\) kr och ett enkelrum \(e\) kr', system(r'd+e=1500', r'2d+e=2400')),
         li(r'Det andra köpet har ett dubbelrum mer, så \(e\) försvinner vid subtraktion', mt(r'd=2400-1500=900')),
         li(r'Sätt in \(d=900\) i \(d+e=1500\)', mt(r'e=1500-900=600'))],
        'Dubbelrummet kostar 900 kr och enkelrummet 600 kr.',
        'Det andra köpet har ett dubbelrum mer.')


def u_1_965(g):
    return en(
        [li(r'Låt det längre repet vara \(a\) m och det kortare \(b\) m', system(r'a+b=14', r'a=b+2')),
         li(r'Byt \(a\) mot \(b+2\) i summan', *rader(r'(b+2)+b=14', r'2b=12', r'b=6')),
         li('Det längre repet', mt(r'a=6+2=8'), p(r'Kontroll: \(8+6=14\).'))],
        '8 m och 6 m',
        r'Kalla det längre repet \(a\) och det kortare \(b\).')


def u_1_966(g):
    return en(
        [li(r'I den andra ekvationen multipliceras \(x\) med 120',
            p(r'120 kr är priset för en vuxenbiljett, så \(120x\) är vad vuxenbiljetterna kostar. Då är \(x\) '
              r'antalet vuxenbiljetter.')),
         li('Den första ekvationen räknar biljetterna',
            p(r'\(x+y=8\): vuxenbiljetterna och barnbiljetterna är 8 tillsammans.'))],
        'Antalet vuxenbiljetter.',
        r'Vilket pris multipliceras \(x\) med?')


def u_1_967(g):
    return en(
        [li(r'Låt den större burken ha \(a\) kulor och den mindre \(b\)', system(r'a+b=40', r'a=3b')),
         li(r'Byt \(a\) mot \(3b\) i summan', *rader(r'3b+b=40', r'4b=40', r'b=10')),
         li('Tre gånger så många i den större burken', mt(r'a=3\cdot10=30'))],
        '30 kulor i den ena burken och 10 i den andra.',
        r'Kalla antalen \(a\) och \(b\), där \(a\) är den större burken.')


def u_1_968(g):
    ut = en(
        [li(r'Låt Sara arbeta \(l\) timmar på lördagen och \(s\) timmar på söndagen', system(r'l+s=10', r'l=s+2')),
         li(r'Byt \(l\) mot \(s+2\) i summan', *rader(r'(s+2)+s=10', r'2s=8', r's=4')),
         li('Två timmar mer på lördagen', mt(r'l=4+2=6'))],
        '6 timmar på lördagen och 4 på söndagen.',
        'Skriv en ekvation för summan och en för skillnaden.')
    ut['t'] = byt(g, 'Sara arbetade sammanlagt 10 timmar på helgen, vissa timmar på lördagen och vissa på söndagen. '
                     'På lördagen arbetade hon 2 timmar mer än på söndagen. Hur många timmar arbetade hon varje dag?',
                  'Sara arbetade sammanlagt 10 timmar under helgen, 2 timmar mer på lördagen än på söndagen. Hur många '
                  'timmar arbetade Sara varje dag?')
    return ut


def u_6_04(g):
    return en(
        [li(r'Låt det finnas \(x\) tvåhjuliga och \(y\) trehjuliga cyklar', system(r'x+y=17', r'2x+3y=42')),
         li(r'Om alla 17 vore tvåhjuliga skulle de ha \(2\cdot17=34\) hjul',
            p(r'Varje trehjuling har ett hjul extra. Det är \(42-34=8\) hjul för många, alltså 8 trehjulingar.'),
            p(r'Med ekvationerna: dubbla \(x+y=17\) och subtrahera från \(2x+3y=42\).'), mt(r'y=42-34=8')),
         li('Antalet tvåhjuliga cyklar', mt(r'x=17-8=9')),
         li('Kontroll av antalet hjul', mt(r'2\cdot9+3\cdot8=18+24=42'))],
        '9 tvåhjuliga och 8 trehjuliga cyklar.',
        'Två uppgifter om samma förråd ger två ekvationer. Hur många hjul hade det varit om alla var tvåhjuliga?')


def u_1_1200(g):
    return en(
        [li(r'Låt körsträckan vara \(x\) km', p(r'A kostar \(400+2x\) kr och B kostar \(250+3x\) kr.')),
         li('Sätt kostnaderna lika', *rader(r'400+2x=250+3x', r'150=x')),
         li('Kontroll: båda bilarna kostar 700 kr vid 150 km', *rader(r'400+2\cdot150=700', r'250+3\cdot150=700'))],
        '150 km',
        r'Teckna kostnaden för \(x\) km för båda bilarna.')


def u_1_1201(g):
    return en(
        [li(r'Låt \(x\) liter av A och \(y\) liter av B blandas',
            p(r'Blandningen ska innehålla \(0{,}20\cdot6=1{,}2\) liter koncentrat.'),
            system(r'x+y=6', r'0{,}40x+0{,}10y=1{,}2')),
         li(r'Sätt in \(y=6-x\) i koncentratekvationen',
            *rader(r'0{,}40x+0{,}10(6-x)=1{,}2', r'0{,}30x+0{,}6=1{,}2', r'0{,}30x=0{,}6', r'x=2')),
         li(r'Beräkna \(y\)', mt(r'y=6-2=4'),
            p(r'Kontroll: \(0{,}40\cdot2+0{,}10\cdot4=0{,}8+0{,}4=1{,}2\).'))],
        '2 liter A och 4 liter B',
        'Skriv en ekvation för volymen och en för mängden koncentrat.')


def u_1_1202(g):
    return en(
        [li(r'Med vinden hjälper vinden till: farterna adderas', mt(r'v+u=600')),
         li(r'Mot vinden bromsar vinden: vindens fart subtraheras', mt(r'v-u=480'))],
        r'\(v+u=600\) och \(v-u=480\)',
        'Hjälper eller bromsar vinden när planet flyger med den?')


def u_1_1203(g):
    return en(
        [li(r'Låt en smörgås kosta \(s\) kr och en juice \(j\) kr', system(r'3s+2j=165', r'2s+3j=145')),
         li('Addera köpen: fem av varje', *rader(r'5s+5j=310', r's+j=62')),
         li('Subtrahera det andra köpet från det första', mt(r's-j=20')),
         li(r'Addera \(s+j=62\) och \(s-j=20\)', *rader(r'2s=82', r's=41', r'j=62-41=21')),
         li('Kontroll av det första köpet', mt(r'3\cdot41+2\cdot21=123+42=165'))],
        'En smörgås kostar 41 kr och en juice 21 kr.',
        'Pröva att både addera och subtrahera ekvationerna.')


def u_1_1204(g):
    return en(
        [li('Farten med och mot strömmen', *rader(r'\frac{30}{1{,}5}=20\text{ km/h}', r'\frac{30}{2{,}5}=12\text{ km/h}')),
         li(r'Låt båtens fart i stilla vatten vara \(v\) och strömmens \(u\)', system(r'v+u=20', r'v-u=12')),
         li(r'Addera ekvationerna, så försvinner \(u\)', *rader(r'2v=32', r'v=16')),
         li('Strömmens fart', mt(r'u=20-16=4'))],
        'Båtens fart i stilla vatten är 16 km/h och strömmens fart 4 km/h.',
        'Beräkna först farten med och mot strömmen.')


def u_1_1205(g):
    return en(
        [li(r'Låt \(x\) kr stå på 2 %-kontot och \(y\) kr på 3 %-kontot',
            system(r'x+y=50\,000', r'0{,}02x+0{,}03y=1300')),
         li(r'Sätt in \(y=50\,000-x\) i ränteekvationen',
            *rader(r'0{,}02x+0{,}03(50\,000-x)=1300', r'1500-0{,}01x=1300', r'0{,}01x=200', r'x=20\,000')),
         li(r'Beräkna \(y\)', mt(r'y=50\,000-20\,000=30\,000')),
         li('Kontroll av räntan', mt(r'0{,}02\cdot20\,000+0{,}03\cdot30\,000'), mt(r'=400+900=1300'))],
        '20 000 kr på 2 %-kontot och 30 000 kr på 3 %-kontot',
        'Skriv en ekvation för beloppet och en för räntan.')


def u_1_1206(g):
    return en(
        [li(r'Låt vuxenbiljetten ha kostat \(v\) kr och barnbiljetten \(b\) kr', mt(r'2v+3b=700')),
         li('Efter höjningen är priserna \\(1{,}1v\\) och \\(1{,}2b\\)', *rader(r'2\cdot1{,}1v+3\cdot1{,}2b=800',
                                                                         r'2{,}2v+3{,}6b=800')),
         li(r'Multiplicera \(2v+3b=700\) med 1,1, så får \(v\) samma koefficient', mt(r'2{,}2v+3{,}3b=770')),
         li(r'Subtrahera från \(2{,}2v+3{,}6b=800\), så försvinner \(v\)', *rader(r'0{,}3b=30', r'b=100')),
         li(r'Sätt in \(b=100\) i \(2v+3b=700\)', *rader(r'2v+300=700', r'v=200')),
         li('Kontroll med de nya priserna 220 kr och 120 kr', mt(r'2\cdot220+3\cdot120=440+360'), mt(r'=800'))],
        'Vuxenbiljetten kostade 200 kr och barnbiljetten 100 kr.',
        'Ett nytt pris är det gamla priset gånger förändringsfaktorn.')


def u_1_1207(g):
    return en(
        [li(r'Låt det snabbare tåget köra \(v_1\) km/h och det långsammare \(v_2\) km/h',
            p('Tillsammans kör tågen hela sträckan på 2 h.'), *rader(r'2v_1+2v_2=360', r'v_1+v_2=180')),
         li('Det ena tåget kör 20 km/h fortare', mt(r'v_1-v_2=20')),
         li(r'Addera ekvationerna, så försvinner \(v_2\)', *rader(r'2v_1=200', r'v_1=100', r'v_2=180-100=80')),
         li('Kontroll av sträckan', mt(r'2\cdot100+2\cdot80=360'))],
        '100 km/h och 80 km/h',
        'Tillsammans kör tågen hela sträckan på 2 h.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
