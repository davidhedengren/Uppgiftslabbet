# -*- coding: utf-8 -*-
"""Omgång 101: svarets enhet och storleksordning syns, och facit säger samma ord som frågan.

Tre kort räknade i tusentals eller miljoner kronor utan att säga i vilken enhet svaret skulle stå. Då blev "36 000 kr"
fel fast 36 var rätt. Tolv andra kort saknade enheten. I Ma1 stod "horisontell" i frågan och "vågrät" i facit.

Kör:  python -X utf8 tools/tusental-och-enhet-2026-12-23.py [--skriv]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# id -> (enhet, ny kgInstruktion). None betyder oförändrad och '' att instruktionen tas bort, eftersom enheten visas vid rutan.
ENHET = {
    'mato1': {
        '3.378': ('tkr', None), '3.1509': ('tkr', None), '3.42': ('kWh', None), '3.78': ('J', ''), '3.568': ('m', None),
        '4.293': ('cm²', ''), '2.1397': ('kr/år', 'Avrunda till hela kronor.'), '2.1900': ('kPa/liter', None), '2.1907': ('lux/m', None),
        '2.1395': (None, 'Svara i miljoner celler per timme med en decimal.'),
    },
    'matf1': {'2.698': ('Mkr', None), '2.655': ('cm', '')},
    'ma1': {'0.836': ('s', None), '0.832': ('km', None), '0.822': ('kr', None)},
}
ORD = {
    'ma1': {i: [('vågräta planet', 'horisontella planet'), ('vågräta sträckan', 'horisontella sträckan'), ('meter vågrätt', 'meter horisontellt'), ('m vågrätt', 'm horisontellt')]
            for i in ('4.56', '4.58', '4.67', '4.115', '4.177', '4.449', '4.450', '4.805', '4.809')},
    'matf1': {'3.115': [('vågräta avståndet', 'horisontella avståndet')], '4.20': [('vågrätt streck', 'horisontellt streck')]},
    'fy2': {'3.491': [('fingrarna ut ur bilden', 'fingrarna ut ur pappret')]},
}


def ga(o, par):
    if isinstance(o, str):
        for a, b in par:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [ga(x, par) for x in o]
    return {k: ga(v, par) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs in ('ma1', 'matf1', 'mato1', 'fy2'):
        k = Kortbyte(kurs)
        for uid in dict.fromkeys([*ENHET.get(kurs, {}), *ORD.get(kurs, {})]):
            q = k.kopia(uid)
            enhet, instruktion = ENHET.get(kurs, {}).get(uid, (None, None))
            if enhet:
                q['svarEnhet'] = enhet
            if instruktion:
                q['kgInstruktion'] = instruktion
            elif instruktion == '':
                q.pop('kgInstruktion', None)
            for f in ('t', 's', 'ledtrad', 'spelDelar', 'spelIntro'):
                if f in q:
                    q[f] = ga(q[f], ORD.get(kurs, {}).get(uid, []))
            if q != k.Q[uid]:
                k.byt(q)
        k.spara('--skriv' in sys.argv)
