r"""Nästan lika Fy1-kort har fått egna sammanhang (kvalitetslyftet fas 5, 2026-12-22). Idempotent.

Paren skilde sig bara i talen. Tal och svar är oförändrade, utom i 9.98 a som var identisk med 9.94 b
och nu frågar efter dosen på en vecka.

  python -X utf8 tools/fy1-sammanhang-2026-12-22.py [--skriv]
"""
import os
import re
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# id: [(gammalt, nytt), …] byts i alla textfält på kortet
BYT = {
    '5.343': [('En kloss har rörelseenergin 20 J. Krafterna på klossen uträttar tillsammans arbetet −6,0 J. Hur stor blir klossens rörelseenergi?',
               'En radiostyrd bil har rörelseenergin 20 J när den kör in på en matta. Krafterna på bilen uträttar tillsammans arbetet −6,0 J. Hur stor blir bilens rörelseenergi?')],
    '5.332': [('En motor ger 900 W nyttig effekt och har verkningsgraden 75 %. Hur stor effekt tar motorn emot?',
               'En vattenpump ger 900 W nyttig effekt och har verkningsgraden 75 %. Hur stor eleffekt tar pumpen emot?')],
    '4.13': [('En låda med massan 50 kg dras horisontellt med 160 N och konstant hastighet över ett horisontellt golv.',
              'En soffa med massan 50 kg dras med konstant hastighet över ett plant golv. Dragkraften är vågrät och 160 N.'),
             ('Bestäm friktionstalet.', 'Bestäm friktionstalet mellan soffan och golvet.')],
    '5.527': [('En väska med massan 6,2 kg lyfts från ett bord 82 cm över golvet till en hylla 1,90 m över golvet.',
               'En flyttlåda med massan 6,2 kg lyfts från en bänk 82 cm över golvet till ett skåp 1,90 m över golvet.'),
              ('Hur många meter högre är hyllan än bordet?', 'Hur många meter högre är skåpet än bänken?')],
    '6.141': [('En instängd gas har volymen 2,40 liter och det absoluta trycket 100 kPa. Den pressas ihop till 1,50 liter utan att temperaturen ändras.',
               'En ballong innehåller 2,40 liter luft med det absoluta trycket 100 kPa. Den dras ner under vatten tills volymen är 1,50 liter. Temperaturen ändras inte.'),
              ('Vilket blir det absoluta trycket?', 'Vilket absolut tryck har luften i ballongen då?')],
    '7.137': [('Man värmer 34,0 kg vatten från 15 °C till 95 °C.', 'En liten varmvattenberedare värmer 34,0 kg vatten från 15 °C till 95 °C.')],
    '8.400': [('Ett batteri har ems 12 V. Polspänningen är 8,8 V när strömmen är 45 A.',
               'Ett bilbatteri har ems 12 V. När startmotorn drar strömmen 45 A är polspänningen 8,8 V.')],
    '8.156': [('Ett batteri har kapaciteten 2,0 Ah och spänningen 3,7 V.', 'Batteriet i en mobil har kapaciteten 2,0 Ah och spänningen 3,7 V.'),
              ('Hur länge räcker batteriet vid strömmen 450 mA?', 'Mobilen drar strömmen 450 mA. Hur länge räcker batteriet?'),
              ('Batteriet driver strömmen 450 mA. Hur länge räcker det?', 'Mobilen drar strömmen 450 mA. Hur länge räcker batteriet?')],
    '8.205': [('En lampa har effekten 70 W och lyser i 4,0 timmar.', 'En tv har effekten 70 W och är på i 4,0 timmar.'),
              ('Hur länge lyser lampan?', 'Hur länge är tv:n på?')],
    '8.840': [('En ballong gnids mot håret och får laddningen −24 nC. Hur många extra elektroner har ballongen fått?',
               'En plastlinjal gnids mot en ylletröja och får laddningen −24 nC. Hur många extra elektroner har linjalen fått?')],
    '9.173': [('En person med massan 60 kg absorberar 0,012 J strålningsenergi. Bestäm den absorberade dosen i mGy.',
               'Vid en röntgenundersökning absorberar en patient med massan 60 kg strålningsenergin 0,012 J. Bestäm den absorberade dosen i mGy, räknat på hela kroppen.')],
    '9.168': [('En vävnad har massan 4,2 kg och får den absorberade dosen 1,5 mGy. Hur mycket strålningsenergi tar den upp?',
               'Vid en skiktröntgen träffar strålningen en del av kroppen som har massan 4,2 kg. Den får den absorberade dosen 1,5 mGy. Hur mycket strålningsenergi tar den delen av kroppen upp?')],
    '9.170': [('En vävnad får den absorberade dosen 3,5 mGy från gammastrålning.',
               'Vid en undersökning med ett radioaktivt ämne får patientens njurar den absorberade dosen 3,5 mGy från gammastrålning.')],
    '9.191': [('Utan skyddsskärm är dosen per timme 110 µSv. Skärmen släpper igenom 25 % av strålningen. Vilken dos får en person bakom skärmen på 1,25 timmar?',
               'En tekniker arbetar bakom en skyddsskärm i 1,25 timmar. Utan skärmen skulle dosen vara 110 µSv per timme. Skärmen släpper igenom 25 % av strålningen. Vilken dos får teknikern?')],
    '9.189': [('Samma vävnad får 0,45 mGy alfastrålning och 2,6 mGy gammastrålning. Hur stor är den totala ekvivalenta dosen?',
               'Lungorna hos en gruvarbetare får 0,45 mGy alfastrålning från radon och 2,6 mGy gammastrålning från berget. Hur stor är den totala ekvivalenta dosen till lungorna?')],
    '7.99': [('En isbit med massan 0,230 kg och temperaturen −14 °C ska smälta. Vattnet värms sedan till 30 °C.',
              'På en vintertur smälter du 0,230 kg is med temperaturen −14 °C i en kastrull. Sedan värmer du vattnet till 30 °C.')],
    '5.789': [('En fjäder med fjäderkonstanten 800 N/m trycks ihop 5,0 cm.', 'Fjädern i ett flipperspel har fjäderkonstanten 800 N/m och trycks ihop 5,0 cm.')],
    '5.475': [('En sten med', 'En vattenmelon med'), ('stenens', 'melonens'), ('stenen', 'melonen'), ('Stenen', 'Melonen')],
    '4.43': [('En vikt med massan 1,4 kg hänger stilla i en fjäder med k = 95 N/m.', 'En krukväxt med massan 1,4 kg hänger stilla i en fjäder med k = 95 N/m.'),
             ('Bestäm förlängningen från obelastad längd.', 'Hur mycket längre är fjädern än när den är obelastad?'),
             ('när vikten hänger', 'när krukan hänger'), ('Jämvikt för vikten', 'Jämvikt för krukväxten')],
    '6.278': [('Ett föremål hänger', 'En sten hänger'), ('Föremålet rör', 'Stenen rör'), ('Bestäm föremålets densitet', 'Bestäm stenens densitet'),
              ('föremålets volym', 'stenens volym')],
    '9.98': [('<li>Vilken dos blir det per dygn?</li>', '<li>Vilken dos blir det på en vecka?</li>'),
             ('<p>Vilken dos blir det per dygn?</p>', '<p>Vilken dos blir det på en vecka?</p>'),
             ('Skriv årsdosen i mikrosievert. Hur många dygn ska den fördelas på?', 'Skriv årsdosen i mikrosievert. Hur stor del av året är en vecka?'),
             (r'Dosen per dygn: \(\frac{\text{årsdosen}}{365}\)', r'Dosen på en vecka: \(7\cdot\frac{\text{årsdosen}}{365}\)'),
             (r'\[\frac{2\,400}{365}\approx6{,}58\ \mathrm{μSv}\]', r'\[7\cdot\frac{2\,400}{365}\approx46{,}0\ \mathrm{μSv}\]')],
}


def byt(x, par, traff):
    if isinstance(x, dict):
        return {n: byt(v, par, traff) if n in ('t', 's', 'ledtrad', 'spelIntro', 'spelDelar', 'fraga') else v for n, v in x.items()}
    if isinstance(x, list):
        return [byt(v, par, traff) for v in x]
    if isinstance(x, str):
        for i, (a, b) in enumerate(par):
            assert a not in b
            if a in x:
                x = x.replace(a, b)
                traff.add(i)
            elif b in x:
                traff.add(i)
    return x


def main():
    k = Kortbyte('fy1')
    for uid, par in BYT.items():
        traff = set()
        q = byt(k.kopia(uid), par, traff)
        assert len(traff) == len(par), (uid, [par[i] for i in range(len(par)) if i not in traff])
        if uid == '9.98':
            d = q['spelDelar'][0]
            d['fraga'] = 'Vilken dos blir det på en vecka?'
            q['rättSvar'][0] = 7 * 2400 / 365
            q['s'] = re.sub(r'(<strong>Svar:</strong>\s)6,58(?=\s)', r'\g<1>46,0', q['s'])
            assert '46,0' in q['s']
        k.byt(q)
    k.spara('--skriv' in sys.argv)
    return k


if __name__ == '__main__':
    main()
