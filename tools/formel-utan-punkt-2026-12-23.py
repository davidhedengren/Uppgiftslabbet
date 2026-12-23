# -*- coding: utf-8 -*-
"""Omgång 115: 1) Fristående formler i frågorna slutar utan punkt, precis som i lösningarna. Punkten kan
läsas som ett gångertecken eller höra till formeln. 2) Punkter och sidor som är matematik i frågan
är det också i lösning, ledtråd och kommentar. 3) Fyra språkfel.

Kör:  python -X utf8 tools/formel-utan-punkt-2026-12-23.py [--skriv] [--visa]
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FRAGA = ('t', 'spelIntro', 'fraga')
PUNKT = re.compile(r'(?<!\\right)(?<!\.\.)(?<!\\ldots)\.(\s*\\\])')
SPRAK = {
    ('fy2', '2.616'): [('labbbänk', 'labbänk')],
    ('ma1', '5.284'): [('Det ger bara en sken av noggrannhet.', 'Det ser bara mer noggrant ut.')],
    ('ma1', '5.608'): [('Efter ett hjärter', 'Efter en hjärter')],
    ('mato2', '4.726'): [('efter en kvarts varv', 'efter ett kvarts varv')],
}
DELA = re.compile(r'(<svg[\s\S]*?</svg>|<img[^>]*>|<[^>]+>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])')
NAMN = re.compile(r'(?<![\w\\”"°])(?<!P\()([A-Z]{1,4})(?![\w°()\'′:=”"])')
MATTE = ('ma1', 'matf1', 'mato1', 'mato2')


def namnen(q):
    return set(re.findall(r'\\\(([A-Z]{1,4})\\\)', q.get('t') or '')) - {'CAS', 'VL', 'HL'}


def satt(s, namn, uid, visa):
    delar = DELA.split(s)
    for i in range(0, len(delar), 2):
        def r(m):
            fore = delar[i][:m.start()]
            if not (m[1] in namn or 1 < len(m[1]) < 4 and set(m[1]) <= namn) or re.search(r'\d[\s\u00a0]*$', fore):
                return m[0]
            if fore.count('P(') > fore.count(')'):
                return m[0]
            visa.append((uid, (fore[-25:] + '[' + m[1] + ']' + delar[i][m.end():m.end() + 15]).replace('\n', ' ')))
            return '\\(' + m[1] + '\\)'
        delar[i] = NAMN.sub(r, delar[i])
    return ''.join(delar)


def ga(o, f, nyckel=''):
    if isinstance(o, str):
        return f(o, nyckel)
    if isinstance(o, list):
        return [ga(x, f, nyckel) for x in o]
    if isinstance(o, dict):
        return {k: ga(v, f, k) if k in FALT else v for k, v in o.items()}
    return o


FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion', 'spelDelar', 'alternativ'}

if __name__ == '__main__':
    for kurs in ('fy1', 'fy2', 'ma1', 'matf1', 'mato1', 'mato2'):
        k = Kortbyte(kurs)
        visa, punkter = [], 0
        for uid, q in k.Q.items():
            namn = namnen(q) if kurs in MATTE else set()
            byten = SPRAK.get((kurs, uid), [])

            def f(s, nyckel):
                for a, b in byten:
                    s = s.replace(a, b)
                if nyckel in FRAGA:
                    s = PUNKT.sub(r'\1', s)
                elif namn and nyckel in ('s', 'ledtrad', 'kommentar'):
                    s = satt(s, namn, uid, visa)
                return s
            ny = ga(json.loads(json.dumps(q)), f)
            if ny != q:
                k.byt(ny)
        if '--visa' in sys.argv:
            for uid, r in visa:
                print(kurs, uid, r)
        k.spara('--skriv' in sys.argv)
