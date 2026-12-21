r"""Kvalitetslyft fas 5, Ma1: jamfora_modeller, första delen 2.11–2.349 (22 uppgifter, 2026-12-21).

Facit hade ”Steg 1:”, \Rightarrow-kedjor, facit utan rubriker och svar som stod i fetstil utan ”Svar:” mitt i
facit (2.200, 2.202, 2.244). 2.203 och 2.347–2.349 saknade svarsrad. Delkorten i 2.43, 2.44, 2.204 och 2.257 hade
samma ledtråd och facit utan rubriker. 2.200, 2.244, 2.341 och 2.345 hade &gt; och &lt; i formlerna. 2.44 använde
\(\propto\), som inte ingår i Ma1a. 2.200 visar nu prövningen i en tabell. Svaren är oförändrade.

Kör: python3 tools/bygg-fas5-ma1-jamfora-modeller-a-2026-12-21.py [--skriv]
"""
import copy
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from a_uppgifter_hjalp import mt, p, li  # noqa: E402
from fas5_hjalp import enkel, delf, sla_ihop, andringar, kor  # noqa: E402

FIL, OMR = 'uppgifterma1.js', 'jamfora_modeller'
BITAR = re.compile(r'(<svg.*?</svg>|<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', re.S)


def gt(t):
    """&gt; och &lt; inuti formler blir \\gt och \\lt."""
    return re.sub(r'\\\(.*?\\\)', lambda m: m[0].replace('&gt;', r'\gt ').replace('&lt;', r'\lt '), t)


def en(g, steg, svar, ledtrad=None, **ovr):
    d = enkel(steg, svar, ledtrad=ledtrad, **ovr)
    if 't' not in ovr and gt(g['t']) != g['t']:
        d['t'] = gt(g['t'])
    return d


def delar(g, *d):
    return delf(g, *d)


def tabell(rubriker, rader):
    huvud = ''.join(f'<th>{r}</th>' for r in rubriker)
    kropp = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in rad) + '</tr>' for rad in rader)
    return f'<table class="data"><thead><tr>{huvud}</tr></thead><tbody>{kropp}</tbody></table>'


# ---------------------------------------------------------------- känna igen modelltyp

def u_2_53(g):
    return en(g, [
        li('Vattnet ökar med lika många liter varje minut', p('+8 liter varje minut är en konstant skillnad.'),
           p('Det ger en linjär modell.')),
        li('Bakterierna ökar med lika många procent varje minut',
           p('+8 % betyder att antalet multipliceras med 1,08 varje minut. Det ger en exponentiell modell.')),
    ], 'Vattnet i tanken: linjär. Bakterierna: exponentiell.')


def u_2_203(g):
    return en(g, [
        li('A ökar med lika många enheter varje år', p('+120 varje år är en konstant skillnad, så A är linjär.')),
        li('B ökar med lika många procent varje år',
           p('+6 % betyder att värdet multipliceras med 1,06 varje år, så B är exponentiell.')),
    ], 'A är linjär och B är exponentiell.')


def u_2_205(g):
    return en(g, [
        li(r'\(A(x)=50+4x\): \(x\) står bara i första graden', p('A ökar med 4 för varje steg, så A är linjär.')),
        li(r'\(B(x)=50\cdot1{,}04^x\): \(x\) står i exponenten', p('B ökar med 4 % per steg, så B är exponentiell.')),
        li(r'\(C(x)=2x^2\): \(x\) står i basen med exponenten 2', p('C är en potensmodell.')),
    ], 'A linjär, B exponentiell, C potensmodell.')


def u_2_44(g):
    return delar(g, (
        [li('Bromssträckan är hastigheten i kvadrat gånger en konstant', mt(r's=k\cdot v^2'),
            p('Variabeln står i basen med exponenten 2, så det är en potensmodell.'))],
        'Potensmodell', 'Vad betyder ”proportionell mot hastigheten i kvadrat” som formel?'), (
        [li('Samma procentuella ökning varje timme', p('Mängden multipliceras med 1,06 varje timme.'))],
        'Exponentiell', 'Är ökningen lika många enheter eller lika många procent varje timme?'), (
        [li('Samma minskning varje minut', p('Tanken töms med 3 liter varje minut, en konstant skillnad.'))],
        'Linjär', 'Försvinner lika mycket vatten varje minut?'))


def u_2_201(g):
    return delar(g, (
        [li('Skillnaden mellan intilliggande värden är densamma', mt(r'15-5=25-15=35-25=10'),
            p('Konstant skillnad ger en linjär modell.'))],
        'Linjär'), (
        [li('Skillnaderna växer, men kvoterna är desamma', mt(r'\dfrac{15}{5}=\dfrac{45}{15}=\dfrac{135}{45}=3'),
            p('Konstant kvot ger en exponentiell modell.'))],
        'Exponentiell'), (
        [li('Startvärdet 5 multipliceras med 3 för varje steg', mt(r'y=5\cdot3^x'),
            mt(r'5\cdot3^3=5\cdot27=135'))],
        r'\(y=5\cdot3^x\)'))


# ---------------------------------------------------------------- jämföra värden

def u_2_11(g):
    return en(g, [
        li('Samma värde: sätt uttrycken lika', mt(r'x-18=0{,}70x')),
        li(r'Samla \(x\) i vänsterledet', mt(r'x-0{,}70x=18'), mt(r'0{,}30x=18'), mt(r'x=\dfrac{18}{0{,}30}=60')),
        li('Kontroll', mt(r'60-18=42'), mt(r'0{,}70\cdot60=42')),
    ], r'\(x=60\)')


def u_2_340(g):
    return en(g, [
        li(r'Sätt in \(x=4\) i båda modellerna', mt(r'A(4)=50+8\cdot4=82'), mt(r'B(4)=40\cdot1{,}15^4\approx70{,}0')),
        li('Jämför', p('82 cm är mer än 70 cm. B började lägre, och 4 veckor räcker inte för att B ska komma ikapp.')),
    ], 'Modell A')


def u_2_43(g):
    return delar(g, (
        [li('A ökar med lika många kronor varje år: linjär modell', mt(r'y_A=100\,000+11\,000x')),
         li('B ökar med 8,5 % varje år: exponentiell modell', mt(r'y_B=100\,000\cdot1{,}085^x'))],
        r'\(y_A=100\,000+11\,000x\) och \(y_B=100\,000\cdot1{,}085^x\)',
        'Ökar värdet med lika många kronor eller med lika många procent varje år?'), (
        [li(r'Sätt in \(x=4\) i A', mt(r'y_A=100\,000+11\,000\cdot4'), mt(r'y_A=144\,000')),
         li(r'Sätt in \(x=4\) i B', mt(r'y_B=100\,000\cdot1{,}085^4'), mt(r'y_B\approx138\,600'))],
        'A: 144 000 kr, B: cirka 138 600 kr',
        r'Sätt in \(x=4\) i båda modellerna. Räkna ut \(1{,}085^4\) först.'), (
        [li('Jämför värdena efter 4 år', mt(r'144\,000\gt138\,600'),
            p('B:s procentuella ökning har inte hunnit ikapp A:s fasta ökning efter fyra år.'))],
        'Sun-Sational Energy (A)', 'Vilket av de två värdena efter 4 år är störst?'))


def u_2_202(g):
    return en(g, [
        li(r'Sätt in \(x=10\) i A', mt(r'y_A=100\,000+11\,000\cdot10'), mt(r'y_A=210\,000')),
        li(r'Sätt in \(x=10\) i B', mt(r'y_B=100\,000\cdot1{,}085^{10}\approx226\,100')),
        li('Varför ordningen skiftar',
           p('A ökar med 11 000 kr varje år. B ökar med 8,5 % av ett belopp som hela tiden växer, så B:s årliga '
             'ökning blir större och större. Till slut är den större än 11 000 kr, och då hinner B ikapp och går '
             'förbi A.')),
    ], 'Efter 10 år ger modell B mest, cirka 226 100 kr mot 210 000 kr.')


def u_2_200(g):
    rader = [(x, f'{2 ** x:,}'.replace(',', ' '), f'{x ** 3:,}'.replace(',', ' '),
              r'\(2^x\gt x^3\)' if 2 ** x > x ** 3 else '') for x in range(1, 13)]
    return en(g, [
        li(r'Räkna ut \(2^x\) och \(x^3\) för varje heltal', tabell([r'\(x\)', r'\(2^x\)', r'\(x^3\)', ''], rader)),
        li('Graferna byter ordning två gånger',
           p(r'\(2^x\) är störst vid \(x=1\), sedan är \(x^3\) störst för \(x=2\) till \(x=9\). Från \(x=10\) är '
             r'\(2^x\) störst igen och drar ifrån, eftersom \(2^x\) fördubblas för varje steg.')),
        li('Alternativ: lös grafiskt',
           p(r'Rita \(y=2^x\) och \(y=x^3\) i GeoGebra. Graferna skär varandra vid \(x\approx1{,}4\) och '
             r'\(x\approx9{,}9\).')),
    ], r'Olikheten gäller för \(x=1\) och för \(x=10\), \(11\) och \(12\).')


def u_2_244(g):
    return en(g, [
        li('Pröva heltal där modellerna möts', mt(r'A(3)=350'), mt(r'B(3)=200\cdot1{,}2^3=345{,}6'),
           mt(r'A(4)=400'), mt(r'B(4)=200\cdot1{,}2^4\approx414{,}7')),
        li(r'Vid \(x=3\) är \(B\lt A\), vid \(x=4\) är \(B\gt A\)', p(r'Det minsta heltalet är \(x=4\).')),
        li(r'Varför \(B\gt A\) sedan gäller för alla större \(x\)',
           p(r'A ökar med 50 per steg. B ökar med 20 % av ett värde som redan är över 400, alltså med mer än 80 per '
             r'steg, och ökningen växer. B ligger över A vid \(x=4\) och ökar snabbare, så A kommer aldrig ikapp.')),
    ], r'Det minsta heltalet är \(x=4\).')


def u_2_342(g):
    return en(g, [
        li('Pröva hela dagar där B börjar komma ikapp', mt(r'A(6)=20+12\cdot6=92'), mt(r'B(6)=30\cdot1{,}2^6\approx89{,}6'),
           mt(r'A(7)=20+12\cdot7=104'), mt(r'B(7)=30\cdot1{,}2^7\approx107{,}5')),
        li('Dag 6 är A störst, dag 7 är B störst', p('Den första hela dagen då B åter är större är dag 7.')),
    ], 'Dag 7')


def u_2_344(g):
    return en(g, [
        li('Pröva hela timmar', mt(r'A(3)=10+5\cdot3=25'), mt(r'B(3)=8\cdot1{,}4^3\approx22{,}0'),
           mt(r'A(4)=10+5\cdot4=30'), mt(r'B(4)=8\cdot1{,}4^4\approx30{,}7')),
        li('Timme 3 är A störst, timme 4 är B störst', p('B går om A under den fjärde timmen.')),
    ], '4 timmar')


def u_2_345(g):
    return en(g, [
        li('Pröva hela år', mt(r'A(5)=80+2\cdot5=90'), mt(r'B(5)=60\cdot1{,}08^5\approx88{,}2'),
           mt(r'A(6)=80+2\cdot6=92'), mt(r'B(6)=60\cdot1{,}08^6\approx95{,}2')),
        li(r'År 5 är \(B\lt A\), år 6 är \(B\gt A\)', p('A är större vid alla tidigare år, eftersom B startar lägre.')),
    ], r'\(x=6\)')


def u_2_346(g):
    return en(g, [
        li('A ökar alltid med 9', mt(r'A(5)-A(4)=9')),
        li('B ökar med 25 % av värdet år 4', mt(r'B(4)=20\cdot1{,}25^4\approx48{,}8'),
           mt(r'B(5)-B(4)=0{,}25\cdot B(4)\approx12{,}2')),
        li('Jämför ökningarna', mt(r'12{,}2\gt9')),
    ], 'Modell B ökar mest mellan år 4 och år 5.')


def u_2_257(g):
    return delar(g, (
        [li('Gör om effekten till kilowatt', mt(r'9\text{ W}=0{,}009\text{ kW}'), mt(r'4\text{ W}=0{,}004\text{ kW}')),
         li('Totalkostnad = inköpspris + energi gånger elpris', mt(r'A=20+0{,}009\cdot1\,000\cdot2=38'),
            mt(r'B=90+0{,}004\cdot1\,000\cdot2=98'))],
        'A: 38 kr, B: 98 kr', 'Hur många kWh använder varje lampa på 1 000 timmar?'), (
        [li(r'Kostnaden efter \(t\) timmar', mt(r'A=20+0{,}018t'), mt(r'B=90+0{,}008t')),
         li('Sätt kostnaderna lika', mt(r'20+0{,}018t=90+0{,}008t'), mt(r'0{,}010t=70'), mt(r't=7\,000'))],
        'Vid 7 000 timmar', r'Skriv kostnaden för varje lampa efter \(t\) timmar och sätt uttrycken lika.'))


def u_2_204(g):
    return delar(g, (
        [li('B är böjd, A är rak', p('A är en rät linje med samma lutning hela tiden. B blir brantare och brantare, '
                                     'som en exponentiell tillväxt gör.'))],
        'Graf B', 'Vilken graf är en rät linje?'), (
        [li(r'Båda graferna börjar på \(y\)-axeln vid 10', p(r'Vid \(x=0\) är båda modellernas värde 10.'))],
        r'\(y=10\)', r'Var skär graferna \(y\)-axeln?'), (
        [li('A ligger högst i början', p(r'Grafen för A ligger över B för små \(x\).')),
         li('B:s ökning växer hela tiden',
            p(r'B hinner ikapp och går förbi A strax före \(x=3\). Efter det ligger B högst och drar ifrån.'))],
        r'A är störst i början, men B går om A strax före \(x=3\) och ligger sedan högst.',
        r'Vilken graf ligger högst för små \(x\), och vilken för stora \(x\)?'))


# ---------------------------------------------------------------- resonemang om modellerna

def u_2_341(g):
    alt = copy.deepcopy(g['alternativ'])
    for a in alt:
        a['txt'] = gt(a['txt'])
    return en(g, [
        li(r'Startvärdena visar bara ordningen vid \(x=0\)',
           p('A minskar med 5 mg varje timme, medan B minskar med 4 % av det som finns kvar.')),
        li(r'Pröva till exempel \(x=20\)', mt(r'A(20)=120-5\cdot20=20'), mt(r'B(20)=100\cdot0{,}96^{20}\approx44{,}2'),
           p('Då är B större än A, trots att A började högre.')),
    ], 'Slutsatsen följer inte av startvärdena; modellerna förändras olika och ordningen kan ändras.',
        alternativ=alt)


def u_2_343(g):
    return en(g, [
        li('A minskar med 15 Wh varje timme', mt(r'200-15x=0'), mt(r'x=\dfrac{200}{15}\approx13{,}3'),
           p('Efter drygt 13 timmar ger A negativ energi.')),
        li('B minskar med 10 % av det som finns kvar', p(r'\(180\cdot0{,}9^x\) är alltid positivt, eftersom både 180 '
                                                          r'och \(0{,}9^x\) är positiva.')),
    ], r'Endast B, eftersom \(180\cdot0{,}9^x\) förblir positiv medan A till slut blir negativ.')


def u_2_347(g):
    return en(g, [
        li('A blir tom och sedan negativ', mt(r'150-8x=0'), mt(r'x=\dfrac{150}{8}=18{,}75'),
           p('Efter 18,75 minuter ger A negativa värden, så A får inte användas efter tömningen.')),
        li('B blir aldrig exakt noll', p(r'\(140\cdot0{,}94^x\) minskar men är alltid positivt. Om behållaren blir '
                                         r'helt tom kan B inte gälla hela vägen.')),
    ], 'A får bara användas fram till 18,75 minuter. B når aldrig 0 och kan därför inte beskriva att behållaren '
       'blir helt tom.')


def u_2_348(g):
    return en(g, [
        li('Ett motexempel räcker', p('Det räcker med en enda dag där A är större för att påståendet ska vara fel.')),
        li('Dag 1', mt(r'A(1)=5+7\cdot1=12'), mt(r'B(1)=6\cdot1{,}3=7{,}8'), p('Dag 1 är A större än B.')),
        li('Modellerna byter ordning två gånger',
           p('B är större dag 0, A tar över, och sedan går B förbi igen innan dag 10.')),
    ], r'Påståendet är fel. Dag 1 är \(A(1)=12\) större än \(B(1)=7{,}8\).')


def u_2_349(g):
    return en(g, [
        li('A når 0 efter 15 år', mt(r'300-20x=0'), mt(r'x=15'),
           p('Efter 15 år ger A negativa värden, vilket är orimligt för ett värde.')),
        li('B blir aldrig negativ', p(r'\(260\cdot0{,}92^x\) minskar med 8 % per år och närmar sig 0 utan att bli '
                                      r'negativ.')),
        li('Rimlighet på lång sikt',
           p('B är rimligare på lång sikt. Ingen av modellerna behöver ändå stämma med verkligheten efter många år.')),
    ], 'A ger orimliga, negativa värden efter 15 år. B blir aldrig negativ.')


ANDRINGAR = andringar(globals())

if __name__ == '__main__':
    kor(FIL, OMR, ANDRINGAR, '--skriv' in sys.argv)
