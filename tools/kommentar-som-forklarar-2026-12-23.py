"""Omgång 90: kommentarerna i flervalskort förklarar (2026-12-23).

Några kommentarer till rätt alternativ upprepade svaret. Några till felaktiga alternativ sa bara att det var fel.

    python -X utf8 tools/kommentar-som-forklarar-2026-12-23.py [--skriv]
"""
import copy
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RATT = {
    'fy1': {
        '4.873': 'Momentet är kraften gånger momentarmen. Stenens tyngd har kort momentarm, så en liten kraft långt ut räcker för att väga upp den.',
        '5.364': 'Ingen rörelseenergi omvandlas till värme, ljud eller formförändring. Biljardbollar är hårda, så deras stötar är nästan elastiska.',
        '7.91': 'En vattenpöl torkar långt under kokpunkten, eftersom molekyler lämnar ytan. Vid kokpunkten bildas bubblor med ånga också nere i vätskan.',
        '7.129': 'Det händer till exempel när imma bildas på ett kallt fönster.',
        '7.130': 'Vatten fryser vid 0 °C. Då avger det energi till omgivningen.',
        '9.131': 'Efter ännu en halveringstid återstår en fjärdedel.',
        '9.155': '1 Gy betyder att 1 J strålningsenergi har absorberats per kilogram.',
        '9.164': 'Dosen i sievert är den absorberade dosen i gray multiplicerad med strålningens viktfaktor.',
        '9.167': 'Bq beskriver källan. Gy beskriver hur mycket energi som tas upp per kilogram.',
        '9.213': 'Antalet nukleoner i en kärna är kärnans masstal.',
        '9.244': 'Kärnan är mycket liten men har nästan hela atomens massa.',
        '9.250': 'Ett exempel är uran-235 som klyvs när kärnan fångar in en neutron.',
        '9.251': '1 Bq är ett sönderfall per sekund.',
        '9.256': 'Alfapartiklar har stor massa och laddningen +2e. De förlorar sin energi på en mycket kort sträcka.',
        '9.258': 'På dubbla avståndet från en liten källa blir strålningen ungefär en fjärdedel så stark.',
        '9.445': r'udd ger laddningen \(\tfrac23e-\tfrac13e-\tfrac13e=0\), så partikeln är oladdad.',
        '9.777': 'Neutrinon består inte av kvarkar och påverkas inte av den elektriska kraften.',
        '9.295': 'En liten del av allt väte i havsvattnet är deuterium. Därför räcker tillgången mycket länge.',
        '9.299': 'Med halveringstiden 6 timmar är bara en sextondel av aktiviteten kvar efter ett dygn. Patienten bestrålas då under kortare tid.',
    },
    'ma1': {
        '0.1127': '98 % av 45 är mindre än 45. Talet 0,98 ryms lite fler än 45 gånger i 45, eftersom 1 ryms precis 45 gånger.',
        '0.1128': '102 % av 60 är mer än 60. Talet 1,02 ryms lite färre än 60 gånger i 60, eftersom 1 ryms precis 60 gånger.',
        '0.1129': 'Tre fjärdedelar av 80 är 60. Talet 0,75 ryms fler än 80 gånger i 80, eftersom 1 ryms precis 80 gånger.',
        '3.411': r'Kommun A har \(0{,}93^6\approx0{,}647\) kvar och kommun B \(1-0{,}35=0{,}65\).',
        '5.492': r'Från 1 till 2 av 100 000 är en fördubbling. Ändå är det 99 998 av 100 000 som inte drabbas.',
        '5.677': 'Ett slag för mycket under 15 sekunder blir fyra slag för mycket per minut. Därför kan metoden ensam ge en skillnad på flera slag per minut.',
    },
    'mato2': {
        '4.613': r'Argumentet multipliceras med 3: \(3\cdot40^\circ=120^\circ\).',
        '4.614': r'\((\cos v+i\sin v)^2\) har realdelen \(\cos^2v-\sin^2v\), eftersom \(i^2=-1\).',
    },
}

# felaktiga alternativ: (början av den gamla kommentaren, ny kommentar)
FEL = {
    'fy1': {
        '4.488': [('Den beror på lutningen.', 'Normalkraften är lika stor som tyngdkraftens del vinkelrätt mot planet. Den delen ändras med lutningen.')],
        '4.825': [('Riktning och föremål är fel.', 'Motkraften verkar på handen, inte på mobilen.'),
                  ('Det är en annan kraft.', 'Det är tyngdkraften på handen. Motkraften ska vara en kraft från mobilen på handen.')],
        '5.364': [('Det gäller inte i allmänhet.', 'Farterna kan bli olika. Det är summan av rörelseenergierna som inte ändras.')],
        '8.212': [('Den ger spänningsfallet Ir.', 'När det går ström blir det ett spänningsfall över den inre resistansen. Därför sjunker polspänningen.')],
        '8.221': [('Det följer inte av batterimodellen.', 'Spänningsfallet inne i batteriet ökar, så polspänningen sjunker. Den byter inte tecken för det.')],
        '8.271': [('Detta är inte enheten volt.', 'A·s⁻¹ anger hur snabbt en ström ändras. Spänning är energi per laddning.')],
        '8.303': [('Det är motsatt förändring.', 'Kraften minskar när avståndet ökar. Den delas med 4 i stället för att multipliceras med 4.')],
        '8.374': [('Det förklarar inte laddningen.', 'Laddningen beror på hur många hela elektroner som har flyttats, inte på delade atomer.')],
        '9.163': [('Viktfaktorerna är olika.', 'Den absorberade dosen multipliceras med viktfaktorn, och den är olika för gamma och alfa.')],
        '9.167': [('Ingen av beskrivningarna stämmer.', 'Bq är antalet sönderfall per sekund. Gy är absorberad energi per kilogram.')],
        '9.213': [('Elektroner är inte nukleoner.', 'Nukleonerna är kärnans partiklar. Elektronerna finns utanför kärnan.'),
                  ('En foton är inte en nukleon.', 'En foton är strålning. Kärnan är inte uppbyggd av fotoner.')],
        '9.297': [('Det gör den inte.', 'Kameran registrerar bara strålningen. Bilden blir inte radioaktiv.')],
        '9.299': [('Det säger inget om fördelen.', 'Med några timmars halveringstid är nästan allt borta redan efter ett dygn.')],
        '9.303': [('Den används inte vid vanlig röntgen.', 'En röntgenbild tas med elektromagnetisk strålning från ett röntgenrör, inte med neutroner.')],
        '9.313': [('Det gör den.', 'Mobilen sänder radiovågor, och de är elektromagnetisk strålning.')],
    },
    'ma1': {
        '1.1515': [('Det blir för många.', r'Hörnen har räknats två gånger i \(4n\). Då ska fyra prickar dras bort, inte läggas till.')],
        '2.511': [('Lutningen är något annat.', 'Lutningen visar hur snabbt funktionen ändras, inte vilka värden den kan anta.')],
        '3.525': [('Det handlar inte om någon bonus.', 'Den extra räntan är 5 % av räntan från år 1. Banken lägger inte till något annat.')],
        '4.59': [('Det ger inte vinkeln.', r'Här används 0,75 som en vinkel, men 0,75 är värdet på \(\tan v\).')],
        '4.712': [('Räkna kuberna i figuren.', r'De tre fördubblingarna ska multipliceras, \(2\cdot2\cdot2\), inte adderas.')],
    },
    'matf1': {
        '4.657': [('Obegränsad exponentiell tillväxt.', 'Det ger exponentiell tillväxt utan någon övre gräns.'),
                  ('Ger obegränsad tillväxt.', r'Här växer \(y\) allt snabbare. Ingen term bromsar tillväxten nära \(K\).')],
    },
}

if __name__ == '__main__':
    for kurs, kort in FEL.items():
        k = Kortbyte(kurs)
        for i, byten in kort.items():
            q = copy.deepcopy(k.kopia(i))
            alla = [a for x in [q, *(q.get('spelDelar') or [])] for a in x.get('alternativ') or [] if not a.get('ratt')]
            for gammal, ny in byten:
                traff = [a for a in alla if gammal in a['kommentar'] or ny in a['kommentar']]
                assert traff, (kurs, i, gammal, [a['kommentar'] for a in alla])
                for a in traff:
                    a['kommentar'] = a['kommentar'].replace(gammal, ny)
            if q != k.kopia(i):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
    for kurs, kort in RATT.items():
        k = Kortbyte(kurs)
        for i, text in kort.items():
            q = copy.deepcopy(k.kopia(i))
            ratt = [a for a in q['alternativ'] if a.get('ratt')]
            assert len(ratt) == 1, i
            inre = re.sub(r'^<p>|</p>$', '', ratt[0]['kommentar'])
            ratt[0]['kommentar'] = ratt[0]['kommentar'].replace(inre, text)
            if q != k.kopia(i):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
