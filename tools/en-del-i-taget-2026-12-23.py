# -*- coding: utf-8 -*-
"""Omgång 112: Kunskapsgymmet visar en del i taget, så delens fråga ska gå att läsa ensam.

Delen säger "Lös ekvationen" när den visar en ekvation; hela kortet behåller plural. Delar som frågade
"Vad betyder det?" eller "samma avstånd" säger vad de menar. Bokstaven i t-tröja är ingen variabel.

Kör:  python -X utf8 tools/en-del-i-taget-2026-12-23.py [--skriv]
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

SKRIV = '--skriv' in sys.argv
SINGULAR = [
    ('<p>Lös ekvationerna.</p>', '<p>Lös ekvationen.</p>'),
    ('<p>Förenkla uttrycken.</p>', '<p>Förenkla uttrycket.</p>'),
    ('<p>Förenkla uttrycken så långt det går.</p>', '<p>Förenkla uttrycket så långt det går.</p>'),
    ('<p>Förenkla uttrycken så långt som möjligt.</p>', '<p>Förenkla uttrycket så långt som möjligt.</p>'),
    ('<p>Förenkla följande uttryck så långt som möjligt.</p>', '<p>Förenkla uttrycket så långt som möjligt.</p>'),
    ('<p>Utveckla följande uttryck.</p>', '<p>Utveckla uttrycket.</p>'),
]
HELA = {
    'fy1': {'9.43': [('Vad betyder det?', 'Vad betyder aktiviteten 15 Bq?')]},
    'fy2': {'4.441': [('Bestäm samma avstånd nu.', 'Hur långt är det då från centralmaximum till andra ordningens maximum på skärmen?')]},
    'ma1': {'0.1062': [(r'\(t\)-shirt', 't-shirt')]},
    'matf1': {'1.776': [(r'\(t\)-tröj', 't-tröj')]},
}


def byt(o, par):
    if isinstance(o, str):
        for a, b in par:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [byt(x, par) for x in o]
    if isinstance(o, dict):
        return {k: byt(v, par) for k, v in o.items()}
    return o


if __name__ == '__main__':
    k = Kortbyte('ma1')
    for uid, q in k.Q.items():
        if q.get('spelDelar') and any(a in str(d.get(f) or '') for d in q['spelDelar'] for f in ('t', 'fraga') for a, _ in SINGULAR):
            q = json.loads(json.dumps(q))
            for d in q['spelDelar']:
                for f in ('t', 'fraga'):
                    if isinstance(d.get(f), str):
                        d[f] = byt(d[f], SINGULAR)
            k.byt(q)
    k.spara(SKRIV)
    for kurs, kort in HELA.items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            ny = byt(k.kopia(uid), par)
            assert all(b in json.dumps(ny, ensure_ascii=False) for _, b in par), uid
            if ny != k.Q[uid]:
                k.byt(ny)
        k.spara(SKRIV)
