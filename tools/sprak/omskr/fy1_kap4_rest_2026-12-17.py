# Fy1 tyngdkraft, fjadrar, gravitation, moment och blandat_kraft, kvalitetslyftet fas 5 (2026-12-17).
# Kör: python -X utf8 tools/sprak/omskr/fy1_kap4_rest_2026-12-17.py [--visa] [--skriv]
#
# ”väger 70 kg” om massa är särskilt olyckligt i tyngdkraft, där eleven ska skilja massa från tyngd
# (4.215 frågar till och med vilken massa personen har på månen). Alla sådana meningar i de fem områdena
# säger nu ”har massan”/”med massan”, och massor i parentes (”en astronaut (120 kg)”) skrivs ut.
# ”Grafen visar …” och ”Tabellen visar …” i början av en mening blir ”Figuren visar …” och ”I tabellen visas …”.
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kortbyte import Kortbyte
from textbyte import byt_i

OMR = ('tyngdkraft', 'fjadrar', 'gravitation', 'moment', 'blandat_kraft')

ERS = {
    # tyngdkraft
    '4.347': [('på ett föremål som väger 15 kg där?', 'på ett föremål med massan 15 kg där?')],
    '4.23': [('En robot väger 45 kg.', 'En robot har massan 45 kg.')],
    '4.356': [('Ett föremål som väger 18 kg flyttas', 'Ett föremål med massan 18 kg flyttas')],
    '4.37': [('En sten som väger 3,0 kg påverkas', 'En sten med massan 3,0 kg påverkas')],
    '4.187': [('En astronaut väger 65 kg och reser', 'En astronaut med massan 65 kg reser')],
    '4.190': [('En robot som väger 78 kg skickas', 'En robot med massan 78 kg skickas')],
    '4.215': [('En person väger 70 kg.', 'En person har massan 70 kg.')],
    '4.467': [('En hink med vatten väger 5,0 kg.', 'En hink med vatten har massan 5,0 kg.')],
    '4.470': [('Marsbilen Perseverance väger 1025 kg.', 'Marsbilen Perseverance har massan 1025 kg.')],
    '4.474': [('en vikt som väger 4,0 kg stilla', 'en vikt med massan 4,0 kg stilla')],
    '4.884': [('En bil väger 1,5 ton.', 'En bil har massan 1,5 ton.')],
    '4.890': [('En marsbil väger 900 kg.', 'En marsbil har massan 900 kg.')],
    '4.897': [('En astronaut väger 100 kg med utrustning.', 'En astronaut har massan 100 kg, inklusive utrustningen.')],
    '4.899': [('En tom hink väger 0,80 kg.', 'En tom hink har massan 0,80 kg.')],
    '4.900': [('Låda A väger 12 kg och står på månen. Låda B väger 2,0 kg och står på jorden.',
               'Låda A har massan 12 kg och står på månen. Låda B har massan 2,0 kg och står på jorden.')],
    '4.1063': [('En hink rymmer 10 liter och väger 0,80 kg tom.',
                'En hink rymmer 10 liter och har massan 0,80 kg när den är tom.')],
    '4.1068': [('Själva ryggsäcken väger 1,2 kg och varje bok väger 0,45 kg.',
                'Själva ryggsäcken har massan 1,2 kg och varje bok 0,45 kg.')],
    # fjadrar
    '4.271': [('När en person som väger 75 kg sätter sig', 'När en person med massan 75 kg sätter sig'),
              ('med en person som väger 100 kg i stället?', 'om personen i stället har massan 100 kg?')],
    '4.1413': [('Kim väger 70 kg, och linan', 'Kim har massan 70 kg, och linan')],
    # gravitation
    '4.735': [('en astronaut (120 kg) och ett rymdskepp (32 ton)',
               'en astronaut med massan 120 kg och ett rymdskepp med massan 32 ton')],
    '4.737': [('En kula (40,0 g) och ett bowlingklot (5,50 kg) påverkar',
               'En kula med massan 40,0 g och ett bowlingklot med massan 5,50 kg påverkar')],
    '4.739': [('på en forskare (95 kg) vid', 'på en forskare med massan 95 kg vid')],
    '4.740': [('på en astronaut (78 kg) ombord', 'på en astronaut med massan 78 kg ombord')],
    '4.753': [('En sten (50 kg) placeras', 'En sten med massan 50 kg placeras')],
    # moment
    '4.61': [('Ett barn som väger 30 kg sitter 1,5 m till vänster. Ett barn som väger 45 kg sitter till höger.',
              'Ett barn med massan 30 kg sitter 1,5 m till vänster. Ett barn med massan 45 kg sitter till höger.')],
    '4.72': [('En hink med vatten väger 12 kg och hänger', 'En hink med vatten har massan 12 kg och hänger')],
    '4.79': [('En skylt utanför en butik väger 22 kg.', 'En skylt utanför en butik har massan 22 kg.')],
    '4.191': [('Stången väger 20 kg och det sitter 70 kg viktskivor på vardera sidan, alltså 160 kg totalt.',
               'Stången har massan 20 kg, och på vardera sidan sitter viktskivor med massan 70 kg. Det blir 160 kg '
               'totalt.')],
    '4.218': [('0,40 m djup och väger 35 kg.', '0,40 m djup och har massan 35 kg.')],
    '4.219': [('Ett barn som väger 45 kg sitter vid vänstra änden och ett som väger 35 kg vid högra. Ett tredje barn '
               'som väger 25 kg',
               'Ett barn med massan 45 kg sitter vid vänstra änden och ett med massan 35 kg vid högra. Ett tredje barn '
               'med massan 25 kg')],
    '4.242': [('Stången är 1,20 m lång, väger 4,0 kg och är jämntjock.',
               'Stången är 1,20 m lång och jämntjock och har massan 4,0 kg.')],
    '4.243': [('En person som väger 65 kg går', 'En person med massan 65 kg går')],
    '4.253': [('En person som väger 70 kg går', 'En person med massan 70 kg går')],
    '4.254': [('En planka som är 4,0 m lång och väger 18 kg vilar', 'En planka som är 4,0 m lång och har massan 18 kg vilar')],
    '4.288': [('Barnet till vänster väger 35 kg.', 'Barnet till vänster har massan 35 kg.')],
    '4.295': [('En person som väger 60 kg står', 'En person med massan 60 kg står')],
    '4.299': [('En lastbrygga är 3,0 m lång, väger 400 kg och är gångjärnsupphängd i en vägg.',
               'En lastbrygga är 3,0 m lång, har massan 400 kg och är fäst med gångjärn i en vägg.')],
    '4.505': [('Anna väger 18 kg och Britta 24 kg.', 'Anna har massan 18 kg och Britta 24 kg.')],
    '4.512': [('En ryttare och häst som tillsammans väger 600 kg går långsamt ut på bron från leden.',
               'En ryttare till häst går långsamt ut på bron från leden. Ryttaren och hästen har tillsammans massan '
               '600 kg.')],
    # blandat_kraft
    '4.157': [('för en löpare som väger 68 kg.', 'för en löpare med massan 68 kg.')],
    '4.434': [('En person som väger 70 kg står', 'En person med massan 70 kg står')],
    '4.436': [('En person som väger 80 kg står', 'En person med massan 80 kg står')],
    '4.202': [('En person som väger 62 kg står', 'En person med massan 62 kg står')],
    '4.281': [('En motorcykel med förare, som tillsammans väger 220 kg, accelererar konstant från 10 m/s till 25 m/s '
               'på 5,0 s längs en rak väg.',
               'En motorcykel accelererar konstant från 10 m/s till 25 m/s på 5,0 s längs en rak väg. Motorcykeln och '
               'föraren har tillsammans massan 220 kg.')],
    '4.1393': [('En fallskärmshoppare med utrustning väger 80 kg.',
                'En fallskärmshoppare har massan 80 kg, inklusive utrustningen.')],
}

# ”Grafen visar” och ”Tabellen visar” i början av en mening, i elevtexterna.
GRAF = [(re.compile(r'(?:(?<=<p>)|(?<=[.?!] ))Grafen visar'), 'Figuren visar'),
        (re.compile(r'(?:(?<=<p>)|(?<=[.?!] ))Tabellen visar'), 'I tabellen visas')]


def graf(s):
    for rx, ny in GRAF:
        s = rx.sub(ny, s)
    return s


def main():
    k = Kortbyte('fy1')
    for uid, par in ERS.items():
        assert k.Q[uid]['omr'] in OMR, uid
        byt_i(k, uid, par)
    grafkort = []
    for uid, q0 in list(k.Q.items()):
        if q0.get('kap') != 4 or q0.get('omr') not in OMR:
            continue
        q = k.kopia(uid)
        for f in ('t', 'spelIntro'):
            if q.get(f):
                q[f] = graf(q[f])
        for d in q.get('spelDelar') or []:
            for f in ('t', 'fraga'):
                if d.get(f):
                    d[f] = graf(d[f])
        if q != k.kopia(uid):
            grafkort.append(uid)
            k.byt(q)
    print('graf/tabell:', ' '.join(grafkort))
    if '--visa' in sys.argv:
        for uid in list(ERS) + grafkort:
            q = k.kopia(uid)
            print(uid, re.sub(r'<svg.*?</svg>', '', q['t'], flags=re.S)[:200])
    k.spara('--skriv' in sys.argv)


main()
