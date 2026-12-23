"""Omgång 90: Ma4-ledtrådar som talar om en vinkel eller ett uttryck i taget (2026-12-23).

I Kunskapsgymmet ser eleven en deluppgift i taget och kortets ledtråd. ”Varje vinkel”, ”varje uttryck” och ”vilka av vinklarna”
pekar då på uppgifter som inte syns. Frågorna i singular passar både en del och hela kortet på papper.

    python -X utf8 tools/ledtrad-for-en-del-2026-12-23.py [--skriv]
"""
import copy
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SPEGEL = 'I vilken kvadrant ligger vinkeln? Vilken vinkel i första kvadranten har samma värde, bortsett från tecknet?'
UV = 'Vad är \\(u\\), \\(u\'\\), \\(v\\) och \\(v\'\\)?'
LED = {
    '1.05': SPEGEL,
    '1.12': SPEGEL,
    '1.313': SPEGEL,
    '1.08': 'Hur stor är vinkeln till närmaste del av \\(x\\)-axeln? Vilket tecken får värdet i den kvadranten?',
    '1.323': 'Hur stor är vinkeln till närmaste del av \\(x\\)-axeln? Vilket tecken får värdet i den kvadranten?',
    '1.62': 'Vilken vinkel i första kvadranten är en spegelbild av vinkeln? Vilket tecken får värdet?',
    '1.112': 'Är det \\(45^\\circ\\) eller \\(60^\\circ\\) till närmaste del av \\(x\\)-axeln? Vilket tecken får värdet?',
    '1.168': 'Ger sinus eller cosinus \\(x\\)-koordinaten? Vilka tecken har koordinaterna i den kvadranten?',
    '1.45': 'Vilken additionsformel hör till uttrycket? Vilket tecken får den andra termen?',
    '1.71': 'I vilka kvadranter har funktionen det tecknet? Vilken vinkel ligger i var och en av dem?',
    '1.91': 'Vilka tal läser du direkt ur villkoren? Hur många svängningar ska rymmas på \\(2\\pi\\)?',
    '1.133': 'Vilket tal i formeln ändrar höjden på svängningen, vilket ändrar längden och vilket flyttar grafen i höjdled?',
    '2.80': UV,
    '2.102': UV,
    '2.108': 'Vad är täljaren och nämnaren? Vilken faktor kan brytas ut och förkortas efter deriveringen?',
    '2.140': 'Vilka är de två faktorerna? Vad är derivatan av var och en?',
    '2.85': 'Vad är exponentens derivata? Var hamnar den?',
    '4.39': 'Vilka värden har cosinus och sinus för vinkeln? Vad ska de multipliceras med?',
    '4.198': 'På vilken axel ligger talet? Åt vilket håll pekar det från origo?',
    '4.199': 'Åt vilket håll pekar vinkeln? Vilka värden har cosinus och sinus där?',
    '4.204': 'Vilket belopp och vilket argument har talet? Var hamnar de i den exponentiella formen?',
    '4.309': 'Åt vilket håll pekar vinkeln? Vilken av delarna blir noll?',
}

# inledningen visas också med en deluppgift i taget
INTRO = {
    'mato1': [(('1.1031', '1.1035'), 'Skriv polynomen i faktorform.', 'Skriv polynomet i faktorform.'),
              # versal mitt i en rubrik
              (('1.1252', '1.1445'), 'använd Konjugatregeln', 'använd konjugatregeln'),
              (('1.1453', '1.1462'), 'med Konjugatregeln', 'med konjugatregeln'),
              (('4.651',), 'bestäms av Cosinussatsen', 'bestäms av cosinussatsen'),
              (('1.1046', '1.1049'), 'är uttrycken inte definierade?', 'är uttrycket inte definierat?')],
    'mato2': [(('1.308',), 'om uttrycken är positiva eller negativa.', 'om uttrycket är positivt eller negativt.')],
    'matf1': [(('2.651',), 'Bestäm SGD och MGM för uttrycken.',
               'Bestäm den minsta gemensamma multipeln (MGM) eller den största gemensamma delaren (SGD).')],
    # ledtråden hoppade över timme 3, som avgör svaret
    'ma1': [(('2.344',), 'Vad ger modellerna för 4, 5, 6 och 7 timmar?', 'Vad ger modellerna för 2, 3, 4 och 5 timmar?'),
            (('1.1855',), 'och Konjugatregeln', 'och konjugatregeln')],
    'fy1': [(('3.227',), 'Tid och fartökning ger två ekvationer, Hastighetsformeln: ', 'Hastighetsformeln för de två delarna: ')],
}


def byt_strangar(x, a, b):
    if isinstance(x, str):
        return x.replace(a, b)
    if isinstance(x, list):
        return [byt_strangar(v, a, b) for v in x]
    if isinstance(x, dict):
        return {n: byt_strangar(v, a, b) for n, v in x.items()}
    return x


if __name__ == '__main__':
    for kurs, byten in INTRO.items():
        k = Kortbyte(kurs)
        for ids, a, b in byten:
            for i in ids:
                fore = k.kopia(i)
                q = byt_strangar(copy.deepcopy(fore), a, b)
                if q == fore and b not in str(q):
                    print('  hittades inte:', kurs, i, a)
                if q != fore:
                    k.byt(q)
        k.spara('--skriv' in sys.argv)
    k = Kortbyte('mato2')
    for i, text in LED.items():
        q = copy.deepcopy(k.kopia(i))
        gammal, ny = q['ledtrad'], '<p>%s</p>' % text
        q['ledtrad'] = ny
        for d in q['spelDelar']:
            if d.get('ledtrad') == gammal:
                d['ledtrad'] = ny
        if q != k.kopia(i):
            k.byt(q)
    k.spara('--skriv' in sys.argv)
