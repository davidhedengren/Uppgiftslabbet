# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 327: en punkt, mängd eller händelse skrivs på samma sätt i hela kortet.

I korten nedan stod samma bokstav både som vanlig text och som matematik, till exempel "från A till \(M\)".
Nu står den som matematik överallt utom i figurer och tabeller.

    python -X utf8 tools/punkter-och-mangder-i-matematik-2026-12-25.py [--skriv] [--visa]
"""
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

# id: bokstäverna som ska stå som matematik
KORT = {
    'ma1': {'0.794': 'ABC', '0.826': 'ABC', '1.450': 'IJ', '2.204': 'AB', '4.05': 'PQ', '4.19': 'PAB', '4.81': 'PQ',
            '4.83': 'ABCD', '4.97': 'ABM', '4.578': 'ABP', '4.819': 'ABM', '5.129': 'AB', '5.267': 'AB', '5.641': 'AB',
            '2.636': 'AB'},
    'matf1': {'1.337': 'AB', '1.349': 'AB', '1.480': 'AB', '1.822': 'AB'},
    'mato1': {'2.13': 'ABC', '3.287': 'F', '3.352': 'ABC', '4.52': 'ABC', '4.481': 'ABC', '4.498': 'ABC', '4.499': 'ABC',
              '4.500': 'ABC', '4.501': 'ABC', '4.503': 'ABC', '1.826': 'AB', '2.1131': 'PQ', '1.862': 'AB',
              '2.1144': 'PQ', '2.1145': 'PQ', '2.1213': 'P', '4.533': 'ABC', '4.538': 'ABC', '4.553': 'ABC',
              '4.593': 'ABC', '4.594': 'ABC', '4.632': 'ABC', '4.634': 'ABC', '3.1385': 'ABC', '3.1410': 'P',
              '4.745': 'ABC', '4.757': 'ABF', '4.801': 'ABC', '4.809': 'ABC', '4.814': 'ABC', '4.825': 'ABC',
              '3.1439': 'ABC', '1.1533': 'ABCD', '2.1804': 'ABC'},
    'mato2': {i: 'P' for i in '1.161 1.162 1.163 1.164 1.165 2.148'.split()},
}
# Hoppa över figurer, tabeller, kod, formler och taggar.
SKYDD = re.compile(r'(<svg[\s\S]*?</svg>|<table[\s\S]*?</table>|<code[\s\S]*?</code>|\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]|<[^>]+>)')
FALT = ('t', 's', 'ledtrad', 'fraga', 'spelIntro', 'kgInstruktion', 'kommentar', 'miss', 'txt')


def text(x, bok):
    ut = []
    for i, bit in enumerate(SKYDD.split(x)):
        if i % 2 == 0:
            bit = re.sub(r'P\(([%s]) och ([%s])\)' % (bok, bok), r'\\(P(\1\\text{ och }\2)\\)', bit)
            bit = re.sub(r'(?<!\w)([%s]):([%s])(?!\w)' % (bok, bok), r'\\(\1:\2\\)', bit)
            bit = re.sub(r'(?<!\w)F\((\d)\)', r'\\(F(\1)\\)', bit) if 'F' in bok else bit
            delar = re.split(r'(\\\([\s\S]*?\\\))', bit)
            for j in range(0, len(delar), 2):
                delar[j] = re.sub(r'(?<![\w°(])(?<!\d[  ])([%s])(?![\w(])' % bok, r'\\(\1\\)', delar[j])
            bit = ''.join(delar)
        ut.append(bit)
    return ''.join(ut)


def ga(x, bok):
    if isinstance(x, dict):
        # Rätt svar på ett flervalskort är samma text som alternativet.
        byt = {a['txt']: text(a['txt'], bok) for a in x.get('alternativ') or [] if isinstance(a.get('txt'), str)}
        r = x.get('rättSvar')
        if isinstance(r, str):
            x['rättSvar'] = byt.get(r, r)
        elif isinstance(r, list):
            x['rättSvar'] = [byt.get(v, v) if isinstance(v, str) else v for v in r]
        for f, v in x.items():
            if isinstance(v, str) and f in FALT:
                x[f] = text(v, bok)
            elif isinstance(v, (dict, list)):
                ga(v, bok)
    elif isinstance(x, list):
        for v in x:
            ga(v, bok)


# En fråga börjar inte med en lös symbol.
INTERVALL = [(r'<p>\(I\) består av talen', r'<p>Intervallet \(I\) består av talen'), (r' och \(J\) av talen', r' och intervallet \(J\) av talen')]


if __name__ == '__main__':
    import json
    for kurs, kort in KORT.items():
        k = Kortbyte(kurs)
        for i, bok in kort.items():
            q = k.kopia(i)
            fore = json.dumps(q, ensure_ascii=False)
            ga(q, bok)
            if (kurs, i) == ('ma1', '1.450'):
                for a, b in INTERVALL:
                    q['t'] = q['t'].replace(a, b)
            efter = json.dumps(q, ensure_ascii=False)
            if fore == efter:
                continue
            k.byt(q)
            if '--visa' in sys.argv:
                rent = lambda s: re.sub(r'<svg[\s\S]*?</svg>', '', s)
                a, b = rent(fore), rent(efter)
                vis = [b[max(0, m.start() - 22):m.end() + 22] for m in re.finditer(r'(?<!\\)\\\\\([A-Z:]{1,3}\\\\\)', b)
                       if a.count(b[max(0, m.start() - 12):m.end() + 6]) == 0]
                print(i, ' | '.join(re.sub(r'<[^>]*>?', '', v) for v in vis)[:330])
        print(kurs, *k.spara('--skriv' in sys.argv), sep='\n')
