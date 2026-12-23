# -*- coding: utf-8 -*-
"""Omgång 98: samma ord för samma sak inom varje kurs.

Frågan kunde säga "horisontell tangent" och kommentaren "vågrät", eller frågan "linjär asymptot" där resten av området säger "sned".
Varje kurs följer det ord som redan används på de flesta av kursens kort.

Kör:  python -X utf8 tools/samma-term-2026-12-23.py [--visa] [--skriv]
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

HASTIGHET = [(r'(?<![Ff]ör)ändrings(?:takt|hastighet)', 'förändringshastighet'), (r'(?<![Ff]ör)Ändrings(?:takt|hastighet)', 'Förändringshastighet'),
             (r'förändringstakterna', 'förändringshastigheterna'), (r'Förändringstakterna', 'Förändringshastigheterna'),
             (r'förändringstakt', 'förändringshastighet'), (r'Förändringstakt', 'Förändringshastighet')]
BYT = {
    'fy1': [
        (r'en nettokraft(?= mot)', 'en resulterande kraft'), (r'nettokraft', 'kraftresultant'), (r'Nettokraft', 'Kraftresultant'),
        (r'huvudström', 'totalström'), (r'Huvudström', 'Totalström'), (r'begynnelsefart', 'startfart'), (r'Neutral flytkraft', 'Kulan svävar i vattnet'),
    ],
    'fy2': [
        (r'nettokraft', 'kraftresultant'), (r'Nettokraft', 'Kraftresultant'),
        (r'kinetiska? energi', 'rörelseenergi'), (r'Kinetiska? energi', 'Rörelseenergi'),
        (r'utbredningshastighet', 'hastighet'), (r'Utbredningshastigheten', 'Vågens hastighet'),
    ],
    'ma1': HASTIGHET,
    'matf1': HASTIGHET + [(r'startvillkor', 'begynnelsevillkor'), (r'Startvillkor', 'Begynnelsevillkor')],
    'mato1': HASTIGHET + [(r'vågrät', 'horisontell'), (r'Vågrät', 'Horisontell'), (r'lodrät', 'vertikal'), (r'Lodrät', 'Vertikal'), (r'\bminpunkt', 'minimipunkt')],
    'mato2': HASTIGHET + [
        (r'vertikal(a?) asymptot', r'lodrät\1 asymptot'), (r'horisontell(a?) asymptot', r'vågrät\1 asymptot'),
        (r'linjär(a?) asymptot', r'sned\1 asymptot'), (r'realaxeln', 'den reella axeln'), (r'\bmaxpunkt', 'maximipunkt'), (r'\bminpunkt', 'minimipunkt'),
        (r'jämviktslinje', 'medellinje'), (r'Jämviktslinje', 'Medellinje'), (r'generella lösning', 'allmänna lösning')],
}
# "vågrätt" har två t men "horisontellt" bildas på annat sätt; samma sak med lodrätt.
BOJ = [('horisontellt(?=t)', 'horisontell'), ('horisontellt?t\\b', 'horisontellt'), ('vertikalt?t\\b', 'vertikalt')]
HOPPA = {'id', 'omr', 'typ', 'familj', 'svarsstruktur'}


def byt(s, par, kurs):
    delar = re.split(r'(<img[^>]*>)', s)
    for i in range(0, len(delar), 2):
        for a, b in par:
            delar[i] = re.sub(a, b, delar[i])
        if kurs == 'mato1' and delar[i] != s:
            for a, b in BOJ:
                delar[i] = re.sub(a, b, delar[i])
    return ''.join(delar)


def ga(v, par, kurs, nyckel=''):
    if isinstance(v, str):
        return byt(v, par, kurs)
    if isinstance(v, list):
        return [ga(x, par, kurs) for x in v]
    if isinstance(v, dict):
        return {k: (x if k in HOPPA or k.startswith('familj') else ga(x, par, kurs, k)) for k, x in v.items()}
    return v


def skillnad(a, b, ut):
    if isinstance(a, str):
        if a != b:
            ta, tb = a.split(' '), b.split(' ')
            for i, (x, y) in enumerate(zip(ta, tb)):
                if x != y:
                    ut.append(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ' '.join(tb[max(0, i - 5):i + 6])))[:130])
                    break
    elif isinstance(a, list):
        for x, y in zip(a, b):
            skillnad(x, y, ut)
    elif isinstance(a, dict):
        for k in a:
            skillnad(a[k], b[k], ut)


if __name__ == '__main__':
    for kurs, par in BYT.items():
        k = Kortbyte(kurs)
        for uid in list(k.Q):
            fore = k.kopia(uid)
            q = ga(fore, par, kurs)
            if q != fore:
                k.byt(q)
                if '--visa' in sys.argv:
                    ut = []
                    skillnad(fore, q, ut)
                    print(kurs, uid, ' || '.join(dict.fromkeys(ut)))
        k.spara('--skriv' in sys.argv)
