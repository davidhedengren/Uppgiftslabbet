r"""Kvalitetslyftet omgång 320: en sak presenteras innan den används i bestämd form.

"Pråmen har massan 1500 ton" och "Halveringstiden är 10 minuter" inledde frågor
utan att det sades vilken pråm eller vilket ämne det gällde. Fem delfrågor använde
dessutom ett annat ord än kortet ("bildpunkter" mot "pixlar").

    python -X utf8 tools/foremalet-presenteras-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '2.12': [
            ('En rektangulär mobilskärm har', 'En mobilskärm har'),
            ('kvadratiska pixlar som ligger', 'kvadratiska bildpunkter som ligger'),
            ('Bestäm antalet pixlar per millimeter', 'Bestäm antalet bildpunkter per millimeter'),
            ('Bestäm en pixels sidlängd i mikrometer.', 'Bestäm en bildpunkts bredd i mikrometer.'),
            ('diagonalen i antal pixlar från antalet pixlar längs sidorna', 'diagonalen i antal bildpunkter från antalet längs sidorna'),
        ],
        '2.273': [('Pendelns period är 1,50 s.', 'En pendel har perioden 1,50 s.')],
        '4.742': [('Himlakroppen har massan', 'En himlakropp har massan')],
        '5.524': [('Fordonet bromsar till stillastående. Hur mycket rörelseenergi tar bromsarna från fordonet?',
                   'Hur mycket rörelseenergi tar bromsarna när fordonet bromsar till stillastående?')],
        '6.100': [('Föraren trycker på bromspedalen', 'En bilförare trycker på bromspedalen')],
        '6.303': [('Trycket är 101 kPa vid vätskans yta och 125 kPa vid botten.',
                   'I en tank med vätska är trycket 101 kPa vid ytan och 125 kPa vid botten.')],
        '6.348': [('Gasmängden är 0,250 mol.', 'En behållare innehåller 0,250 mol gas.')],
        '6.704': [('Lufttrycket vid vattenytan är 101 kPa.', 'Vid ytan av en sjö är lufttrycket 101 kPa.')],
        '8.217': [(r'Polspänningen är \(1{,}2\ \mathrm V\) och det inre spänningsfallet är \(0{,}3\ \mathrm V\).',
                   r'Ett batteri har polspänningen \(1{,}2\ \mathrm V\) och det inre spänningsfallet \(0{,}3\ \mathrm V\).')],
        '9.4': [('Aktiviteten mäts vid olika tider.', 'Aktiviteten hos ett prov mäts vid olika tider.')],
        '9.38': [('Startaktiviteten är 640 Bq och halveringstiden är 15 minuter.',
                  'Ett prov har startaktiviteten 640 Bq och halveringstiden 15 minuter.')],
        '9.82': [('Aktiviteten minskar från 800 Bq till 200 Bq på 15 timmar.',
                  'Aktiviteten hos ett prov minskar från 800 Bq till 200 Bq på 15 timmar.')],
        '9.88': [('Aktiviteten minskar från 800 Bq till 50 Bq.', 'Aktiviteten hos ett prov minskar från 800 Bq till 50 Bq.')],
        '9.254': [('Aktiviteten är från början', 'Aktiviteten hos ett prov är från början')],
        '9.93': [('Strålningen ger 640 µSv per timme utan blyskärm.', 'En strålkälla ger 640 µSv per timme utan blyskärm.')],
        '9.123': [('Aktiviteten är 150 Bq efter två halveringstider.', 'Aktiviteten hos ett prov är 150 Bq efter två halveringstider.')],
        '9.124': [('Aktiviteten minskar från 800 Bq till 100 Bq.', 'Aktiviteten hos ett prov minskar från 800 Bq till 100 Bq.')],
        '9.128': [('Halveringstiden är 10 minuter.', 'Ett radioaktivt ämne har halveringstiden 10 minuter.')],
        '9.140': [('Halveringstiden är 12 timmar.', 'Ett spårämne har halveringstiden 12 timmar.')],
        '9.142': [('Halveringstiden är 6,0 timmar.', 'Ett radioaktivt preparat har halveringstiden 6,0 timmar.')],
        '9.143': [('Halveringstiden är 10 timmar.', 'En nuklid har halveringstiden 10 timmar.')],
        '9.253': [('Halveringstiden är 8 minuter.', 'En nuklid har halveringstiden 8 minuter.')],
        '9.441': [('Kameran registrerar 180 pulser', 'En gammakamera registrerar 180 pulser')],
        '9.546': [('Strålningen passerar först', 'Gammastrålning passerar först')],
    },
    'fy2': {
        '1.69': [('För ett likadant kast på jorden: Bestäm flygtiden, största höjden och kastlängden.',
                  'Bestäm flygtiden, största höjden och kastlängden för ett likadant kast på jorden.')],
        '3.431': [('Spänningen mellan plattorna fördubblas, medan',
                   'En elektron skjuts in mellan två laddade plattor. Spänningen mellan plattorna fördubblas, medan')],
        '5.330': [('<p>Planetens radie är', '<p>En planet kretsar kring en stjärna. Planetens radie är')],
        '5.331': [('<p>Planetens radie är', '<p>En exoplanet kretsar kring en stjärna. Planetens radie är')],
    },
    'ma1': {
        '0.573': [('Densiteten är', 'Vatten har densiteten')],
        '1.286': [('Batteriets laddning är 92 % klockan 9 och 78 % klockan 11.', 'Ett batteri är laddat till 92 % klockan 9 och till 78 % klockan 11.')],
        '5.04': [('Sannolikheten att vinna är 0,27.', 'I ett spel är sannolikheten att vinna 0,27.')],
        '5.614': [('Klassen säljer 60 lotter', 'En klass säljer 60 lotter')],
        '6.01': [('Föreningen vill beräkna den procentuella förändringen från', 'En förening vill beräkna hur antalet medlemmar har ändrats i procent från')],
    },
    'mato1': {
        '2.570': [('Kaffets temperatur modelleras av', 'Temperaturen i en kopp kaffe modelleras av')],
        '2.657': [('momentana förändringshastighet då.', r'momentana förändringshastighet vid \(t=5\).')],
        '3.1079': [(r'Massan \(m(t)\), i gram, följer modellen', r'Massan av ett ämne är \(m(t)\) gram och följer modellen')],
    },
    'mato2': {
        '1.83': [('Bestäm sektorvinkeln i grader.', 'Bestäm medelpunktsvinkeln i grader.')],
        '2.73': [('Bestäm korrekt derivata.', 'Bestäm den korrekta derivatan.')],
        '2.101': [('Bestäm korrekt derivata.', 'Bestäm den korrekta derivatan.'), ('Bestäm korrekt derivata av', 'Bestäm den korrekta derivatan av')],
    },
}
# Delfrågorna presenterade redan saken i sin inledning. Nu gör kortet det också.
INLEDNING = {
    '5.371': ('<p>Pråmen har massan', '<p>En pråm bromsas av en bogserbåt. Pråmen har massan'),
    '5.381': ('<p>Bollen har massan', '<p>En boll studsar mot en vägg. Bollen har massan'),
    '5.384': ('<p>Bollen har massan', '<p>En baseboll slås tillbaka med ett slagträ. Bollen har massan'),
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        for id_, (gammalt, nytt) in (INLEDNING if kurs == 'fy1' else {}).items():
            q = k.kopia(id_)
            if nytt not in q['t']:
                assert q['t'].startswith(gammalt), id_
                q['t'] = nytt + q['t'][len(gammalt):]
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
