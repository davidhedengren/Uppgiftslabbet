r"""Kvalitetslyftet omgång 300: enhet vid svarsrutan på 25 svar i matematiken där den bara stod i facit.

Utan enhet godtog Kunskapsgymmet rätt tal med vilken enhet som helst, till exempel "64 kWh" för 64 kJ. Ett tal utan
enhet godtas fortfarande. "Svara i procent." tas bort där % nu står vid rutan.

    python -X utf8 tools/svarsenhet-matematik-2-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

ENHET = {
    'ma1': {'1.1005': 'månader', '2.70a': 'liter/min', '1.1082': 'veckor'},
    'matf1': {'2.609b': 'månader', '2.612b': 'månader', '2.616b': 'veckor', '4.529a': 'fiskar/vecka', '4.529b': 'veckor',
              '4.531b': 'dygn', '4.536c': 'dygn', '4.537b': 'smittade/dygn', '4.537c': 'dygn'},
    'mato1': {'3.543': 'kJ', '3.1428': 'månader', '4.945': 'veckor', '2.1638': 'liter/min', '2.1658': 'cm³/cm',
              '2.588': 'bakterier/h', '2.640': 'invånare/år', '3.956': 'invånare/år'},
    'mato2': {'1.11b': 's', '1.88': '%', '1.499': '%', '3.454': '%', '4.535c': 'dygn'},
}
TEXT = {'mato1': {'2.640': ('80 personer per år', '80 invånare per år')}}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, enheter in ENHET.items():
        k = Kortbyte(kurs)
        kort = {}
        for nyckel, enhet in enheter.items():
            uid, del_ = (nyckel[:-1], nyckel[-1]) if nyckel[-1].isalpha() else (nyckel, None)
            q = kort.setdefault(uid, k.kopia(uid))
            if del_ is None:
                assert not q.get('spelDelar') and q.get('svarEnhet') in (None, '', enhet), uid
                q['svarEnhet'] = enhet
            else:
                i = 'abcdef'.index(del_)
                lista = list(q.get('svarEnhet') or [None] * len(q['spelDelar']))
                assert lista[i] in (None, '', enhet), nyckel
                lista[i] = enhet
                q['svarEnhet'] = lista
            if enhet == '%' and q.get('kgInstruktion') == 'Svara i procent.':
                del q['kgInstruktion']
        for uid, (a, b) in TEXT.get(kurs, {}).items():
            kort[uid]['s'] = kort[uid]['s'].replace(a, b)
        for uid, q in kort.items():
            if q != k.kopia(uid):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
