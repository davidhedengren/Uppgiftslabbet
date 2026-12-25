# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 338: i geometrikorten skrivs hörn, vinklar och trianglar (C, AB, ACD) som formel överallt i kortet.

Tidigare stod samma vinkel ibland som \(C\) och ibland som vanlig text. Tre fysikledtrådar använde dessutom beteckningar som
inte finns i frågan eller figuren: Fy1 4.219 ("hur kan C bidra"), Fy1 7.250 ("Hamnar T") och Fy2 6.38 ("P gånger tiden").

    python -X utf8 tools/vinklar-och-trianglar-som-formel-2026-12-25.py [--skriv]
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

GEOMETRI = {
    'ma1': ['4.84', '4.468', '4.580'],
    'mato1': ['4.03', '4.07', '4.08', '4.57', '4.93', '4.103', '4.106', '4.121', '4.126', '4.421', '4.494', '4.506', '4.508', '4.533', '4.541',
              '4.544', '4.545', '4.546', '4.548', '4.557', '4.559', '4.570', '4.591', '4.592', '4.596', '4.597', '4.600', '4.610',
              '4.629', '4.641', '4.662', '4.663', '4.739', '4.799'],
}
LEDTRAD = {
    'fy1': {'4.219': '<p>Vilken sida saknar moment för balans? Hur kan det tredje barnet bidra?</p>',
            '7.250': '<p>Hur stor energi per grad har kopparn jämfört med vattnet? Hamnar sluttemperaturen närmast 20 °C eller 100 °C?</p>'},
    'fy2': {'6.38': '<p>Hur många sekunder går det på ett år? Hur mycket energi har lampan omvandlat då?</p>'},
}
# Formler, figurer och taggar lämnas orörda.
DEL = re.compile(r'(<svg[\s\S]*?</svg>|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|<[^>]+>)')
NAMN = re.compile(r'(?<![\w⁻–-])([A-DP-S]{1,4})(?![^\W_]|–)')


def formel(s):
    return ''.join(d if i % 2 else NAMN.sub(lambda m: '\\(' + m[1] + '\\)', d) for i, d in enumerate(DEL.split(s)))


def kort(q):
    for falt in ('t', 's', 'ledtrad', 'spelIntro'):
        if q.get(falt):
            q[falt] = formel(q[falt])
    for d in q.get('spelDelar') or []:
        for falt in ('t', 's', 'fraga', 'ledtrad'):
            if d.get(falt):
                d[falt] = formel(d[falt])
    for a in q.get('alternativ') or []:
        for falt in ('txt', 'kommentar'):
            if a.get(falt):
                ny = formel(a[falt])
                if falt == 'txt' and q.get('rättSvar') == a['txt']:
                    q['rättSvar'] = ny
                a[falt] = ny


if __name__ == '__main__':
    for kurs in ('ma1', 'mato1', 'fy1', 'fy2'):
        k = Kortbyte(kurs)
        for i in GEOMETRI.get(kurs, []) + list(LEDTRAD.get(kurs, {})):
            q = k.kopia(i)
            fore = repr(q)
            if kurs in GEOMETRI:
                kort(q)
            else:
                q['ledtrad'] = LEDTRAD[kurs][i]
            if repr(q) != fore:
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv))
