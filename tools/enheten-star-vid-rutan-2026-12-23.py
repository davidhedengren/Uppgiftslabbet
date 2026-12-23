# -*- coding: utf-8 -*-
"""Omgång 114: Kunskapsgymmet visar enheten vid svarsrutan (svarEnhet). Då behöver instruktionen inte
också säga "Svara i meter." Hur svaret ska avrundas och i vilken ordning det ska skrivas står kvar.

Kör:  python -X utf8 tools/enheten-star-vid-rutan-2026-12-23.py [--skriv] [--visa]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

NAMN = {
    'm': 'meter|m', 'cm': 'centimeter|cm', 'km': 'kilometer|km', 'm²': 'm²', 'g': 'gram|g', 'kg': 'kilogram|kg', 'mg': 'milligram|mg',
    'l': 'liter|l', 'l/h': 'liter per timme', 'h': 'timmar|h', 'min': 'minuter|min', 'år': 'år', '%': 'procent', 'procentenheter': 'procentenheter',
    '°': 'grader', 'rad': 'radianer', '°C': 'grader Celsius|°C', '°F': '°F', 'kr': 'kronor|kr', 'kr/år': 'kr per år|kr/år', 'm/s': 'm/s', 'J': 'joule|J',
    'N/s': 'N/s', 'K/s': 'K/s', 'kWh': 'kWh', 'µC': 'µC', 'nC': 'nC', 'nm': 'nm', 'bakterier/h': 'bakterier per timme', 'bakterier per timme': 'bakterier per timme',
    'individer/år': 'individer per år', 'km/h': 'km/h',
}
# Meningar som också anger ordningen.
ORDNING = [
    ('Svara i km, största avståndet först.', 'Skriv det största avståndet först.'),
    ('Svara i nm, den vita stjärnan först.', 'Skriv den vita stjärnan först.'),
    ('Svara i timmar, i samma ordning som i frågan.', 'Svara i samma ordning som i frågan.'),
    ('Svara i minuter, med den nedre gränsen först.', 'Skriv den nedre gränsen först.'),
    ('Svara i kr per år, avrundat till tiotal kronor.', 'Avrunda till tiotal kronor.'),
    ('Ange båda lösningarna i radianer, i var sitt fält.', 'Skriv en lösning i varje fält.'),
]
POSITIV = re.compile(r'räknas (positiv|negativ)\b')


def platta(e):
    return [x for y in e for x in platta(y)] if isinstance(e, list) else [e]


def rensa(text, enheter):
    """enheter: alla enheter som visas vid objektets rutor. Bara när varje ruta har samma enhet är meningen överflödig."""
    text = POSITIV.sub(r'räknas som \1', text)
    if len(set(enheter)) != 1 or enheter[0] not in NAMN:
        return text
    for a, b in ORDNING:
        text = text.replace(a, b)
    n = '(?:' + NAMN[enheter[0]] + ')'
    text = re.sub(r'Svara i hela tiotal ' + n + r'(?=\.)', 'Avrunda till tiotal ' + NAMN[enheter[0]].split('|')[0], text)
    text = re.sub(r'Svara i hela (' + n + r')(?=\.)', r'Avrunda till hela \1', text)
    text = re.sub(r'Svara i ' + n + r' med (en decimal|två decimaler)\.', r'Avrunda till \1.', text)
    text = re.sub(r'Svara i ' + n + r'\.\s*', '', text)
    return text.strip()


def byt(q):
    q = json.loads(json.dumps(q))
    delar = q.get('spelDelar') or []
    e = q.get('svarEnhet')
    par = [(q, platta(e))]
    for i, d in enumerate(delar):
        de = e[i] if isinstance(e, list) and len(e) == len(delar) else d.get('svarEnhet') if not isinstance(e, str) else e
        par.append((d, platta(de)))
    for o, enheter in par:
        k = o.get('kgInstruktion')
        if isinstance(k, str) and 'räknas' in k or isinstance(k, str) and enheter and all(enheter):
            ny = rensa(k, enheter)
            if ny != k:
                if ny:
                    o['kgInstruktion'] = ny
                else:
                    del o['kgInstruktion']
    return q


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid, q in k.Q.items():
            ny = byt(q)
            if ny != q:
                k.byt(ny)
                if '--visa' in sys.argv:
                    print(kurs, uid, '|', q.get('kgInstruktion'), '→', ny.get('kgInstruktion'), *(f"| {a['etikett']} {a.get('kgInstruktion')} → {b.get('kgInstruktion')}" for a, b in zip(q.get('spelDelar') or [], ny.get('spelDelar') or []) if a != b))
        k.spara('--skriv' in sys.argv)
