r"""Kvalitetslyftet omgång 294: rörelsemodeller får ett sammanhang där accelerationen är rimlig. Talen är desamma.

Ett tåg accelererade med 2,8 m/s², en hiss nådde 9 m/s på tre sekunder och en cyklist rullade i gång med 4 m/s².

    python -X utf8 tools/rimlig-acceleration-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYT = {
    'mato1': {
        '1.1552': [('Ett tåg lämnar en station.', 'En motorcykel lämnar en korsning.'), ('sekunder har det kört', 'sekunder har den kört'),
                   ('Bestäm tågets hastighet', 'Bestäm motorcykelns hastighet'), ('Tågets hastighet är', 'Motorcykelns hastighet är')],
        '2.1777': [('Ett tåg startar från en station.', 'En buss startar från en hållplats.'), ('sekunder har det kört', 'sekunder har den kört'),
                   ('Bestäm tågets medelhastighet', 'Bestäm bussens medelhastighet'), ('Hur långt har tåget kört', 'Hur långt har bussen kört')],
        '3.566': [('Hastigheten för en hiss modelleras', 'Hastigheten för en vagn i en berg- och dalbana modelleras'), ('är hissens acceleration', 'är vagnens acceleration')],
        '2.96': [('En bil har kört', 'En sportbil har kört')],
        '2.385': [('En bils sträcka från start', 'En sportbils sträcka från start')],
        '2.1296': [('En bil startar från stillastående.', 'En tävlingsbil startar från stillastående.')],
        '3.188': [('En bils hastighet är', 'En partikels hastighet är'), ('Bilen byter riktning', 'Partikeln byter riktning')],
        '3.1437': [('En vagn rullar nedför en backe.', 'En vagn i en berg- och dalbana rullar nedför en backe.')],
        '3.941': [('En bob är', 'En dragster är'), ('Bestäm bobens hastighet', 'Bestäm dragsterns hastighet'), ('Hur får du bobens hastighet', 'Hur får du dragsterns hastighet')],
        '2.1646': [('En cyklist rullar nedför en backe.', 'En skidåkare åker nedför en brant backe.'), ('sekunder har hon rullat', 'sekunder har skidåkaren åkt'),
                   ('Bestäm cyklistens fart', 'Bestäm skidåkarens fart'), ('Hur långt rullar cyklisten från', 'Hur långt åker skidåkaren från')],
    },
    'ma1': {'2.634': [('En moped startar med farten', 'En motorcykel startar med farten'), ('tar det för mopeden', 'tar det för motorcykeln')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for id_, rader in kort.items():
            q = k.kopia(id_)
            if ersatt(q, rader):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
