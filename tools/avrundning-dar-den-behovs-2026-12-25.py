r"""Kvalitetslyftet omgång 293: avrundningen anges bara för de delfrågor som behöver den.

"Avrunda till en decimal" stod för hela kortet fast ett av svaren är exakt. Ma3c 4.561 har det exakta svaret 1,5 och
behöver ingen avrundning alls. Två svarsfält som saknade enhet har fått den, så att rätt tal med fel enhet inte godkänns.

    python -X utf8 tools/avrundning-dar-den-behovs-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

NYA = {
    'ma1': {},
    'matf1': {'3.286': 'a) Avrunda till tre decimaler.'},
    'mato1': {'2.820': 'b) Avrunda till en decimal.', '3.462': 'a) och c) Avrunda till tre decimaler.', '4.561': None},
    'mato2': {'2.45': 'b) Avrunda till två decimaler.', '4.623': 'b) Avrunda till tre decimaler.', '4.626': 'b) Avrunda till tre decimaler.'},
}
ENHET = {'ma1': {'3.189': [None, '%', 'kr/kWh']}, 'mato1': {'2.246': 'm/s²'}}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in NYA.items():
        k = Kortbyte(kurs)
        for id_, text in kort.items():
            q = k.kopia(id_)
            if q.get('kgInstruktion') != text:
                if text:
                    q['kgInstruktion'] = text
                else:
                    q.pop('kgInstruktion', None)
                k.byt(q)
        for id_, enhet in ENHET.get(kurs, {}).items():
            q = k.kopia(id_)
            if q.get('svarEnhet') != enhet:
                q['svarEnhet'] = enhet
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
