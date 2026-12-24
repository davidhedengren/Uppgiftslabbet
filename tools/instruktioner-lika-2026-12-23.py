# -*- coding: utf-8 -*-
r"""Omgång 175: samma svarsform beskrivs med samma ord.

Fälten heter "var sitt fält" och "svarsfält", och avrundningen skrivs "till heltal/hundratal".
"Svara med en decimal." och "Svara i bråkform." är kvar: äldre tester låser den första och
Kunskapsgymmets rättning läser den andra. Tal, svar och toleranser är oförändrade.

Kör:  python -X utf8 tools/instruktioner-lika-2026-12-23.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

ALLA = [
    ('i varsitt fält', 'i var sitt fält'),
    ('i varje ruta.', 'i varje svarsfält.'),
    ('i svarsrutan.', 'i svarsfältet.'),
    ('Avrunda till närmaste hundratal.', 'Avrunda till hundratal.'),
    ('Avrunda till närmaste tiotal liter.', 'Avrunda till tiotal liter.'),
    ('Avrunda till närmaste heltal.', 'Avrunda till heltal.'),
    ('till närmaste hundratal km.', 'till hundratal km.'),
    ('Avrunda till ett heltal.', 'Avrunda till heltal.'),
    ('Avrunda till närmaste krona.', 'Avrunda till hela kronor.'),
    ('Avrunda till hela s.', 'Avrunda till hela sekunder.'),
    ('Avrunda till hela m².', 'Avrunda till hela kvadratmeter.'),
    ('Svara med två decimaler i a.', 'Avrunda svaret i a) till två decimaler.'),
    ('Avrunda svaret i a till', 'Avrunda svaret i a) till'),
    ('Avrunda till en decimals noggrannhet.', 'Avrunda till en decimal.'),
]


def ny(text):
    for a, b in ALLA:
        text = (text or '').replace(a, b)
    return text


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        antal = 0
        for uid, kort in list(k.Q.items()):
            delar = kort.get('spelDelar') or []
            if not any(ny(d.get('kgInstruktion')) != (d.get('kgInstruktion') or '') for d in [kort, *delar]):
                continue
            q = k.kopia(uid)
            for d in [q, *(q.get('spelDelar') or [])]:
                if d.get('kgInstruktion'):
                    d['kgInstruktion'] = ny(d['kgInstruktion'])
            k.byt(q)
            antal += 1
        k.spara(skriv)
        print(kurs, antal)
