# -*- coding: utf-8 -*-
"""Omgång 109: samma ord skrivs på samma sätt i alla kort (däremellan, vänsterledet, dubbelrot, venndiagram, antiuppkvark, beta-minus).

Kör:  python -X utf8 tools/ihop-och-isar-2026-12-23.py [--skriv]
"""
import json, os, re, sys
ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROT, 'tools', 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FALT = ('t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ', 'rättSvar')
ORD = [(re.compile(a), b) for a, b in [
    (r'\bdär emellan\b', 'däremellan'),
    (r'\b(vänster|höger) led\b', r'\1ledet'),
    (r'\bdubbel rot\b', 'dubbelrot'),
    (r'\bPIN-kod', 'pinkod'),
    (r'\barea-formel', 'areaformel'),
    (r'\b([Aa])nti-(uppkvark|nedkvark)', r'\1nti\2'),
    (r'\bbetaminussönderfall', 'beta-minus-sönderfall'),
    (r'\bbetaminus\b', 'beta-minus'),
    (r'\bVenn-diagram', 'venndiagram'),
    (r'(?<=[a-zåäö] )Venndiagram', 'venndiagram'),
]]


def ga(o):
    if isinstance(o, str):
        if '<svg' in o or 'data:image' in o:
            delar = re.split(r'(<svg[\s\S]*?</svg>|<img[^>]*>)', o)
            return ''.join(x if i % 2 else ga(x) for i, x in enumerate(delar))
        for m, b in ORD:
            o = m.sub(b, o)
        return o
    if isinstance(o, list):
        return [ga(x) for x in o]
    return {k: (ga(v) if k in FALT else v) for k, v in o.items()} if isinstance(o, dict) else o


if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            if not any(m.search(json.dumps(k.Q[uid], ensure_ascii=False)) for m, _ in ORD):
                continue
            q = ga(k.kopia(uid))
            if q != k.Q[uid]:
                print(kurs, uid)
                k.byt(q)
        k.spara('--skriv' in sys.argv)
