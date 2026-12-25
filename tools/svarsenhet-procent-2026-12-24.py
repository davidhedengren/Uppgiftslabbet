# -*- coding: utf-8 -*-
r"""Omgång 210: procentsvar rättas som procent

"Hur många procent är 36 av 120?" hade svaret 30 i banken men ingen enhet. Då godtog Kunskapsgymmet både 0,3 % och 30 kr. Med
svarsenheten % visas tecknet vid rutan och de svaren underkänns. 30, 30 % och andelen 0,3 utan procenttecken godtas (KG:s
tools/procent-enheter.test.js). Tal och facit är orörda. Sannolikheter är inte med, för där är facit en andel.

Kör:  python -X utf8 tools/svarsenhet-procent-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

# id: en enhet per svar, i samma ordning som rättSvar. "-" betyder ingen enhet.
ENHET = {
    'ma1': {
        '0.758': '%', '0.776': '%', '0.781': '%', '2.09': '%', '2.187': '%', '2.190': '- % -', '2.411': '%', '2.420': '- %', '2.449': '%', '2.450': '%', '2.455': '%',
        '2.520': '%', '2.521': '%', '3.04': '%', '3.60': '- % -', '3.62': '- - %', '3.63': '%', '3.69': '%', '3.73': 'kr - %', '3.74': '%', '3.101': '- %', '3.103': '- %',
        '3.104': '%', '3.130': '%', '3.132': '%', '3.135': '% % %', '3.136': '%', '3.137': '% % -', '3.150': '- % %', '3.153': '%', '3.162': '- kr %', '3.174': '%',
        '3.189': '- % kr/kWh', '3.199': '%', '3.204': '%', '3.216': '% - -', '3.219': '%', '3.228': '%', '3.233': '%', '3.237': '%', '3.239': '%', '3.240': '%', '3.241': '%',
        '3.242': '%', '3.243': '%', '3.247': '%', '3.401': '%', '3.402': '%', '3.409': '%', '3.414': '%', '3.442': '%', '3.443': '%', '3.447': '%', '3.449': '%', '3.450': '%',
        '3.455': '%', '3.456': '%', '3.457': '%', '3.458': '%', '3.464': '%', '3.465': '%', '3.466': '%', '3.467': '%', '3.473': '%', '3.474': '%', '3.481': '%', '3.486': '%',
        '3.487': '%', '3.488': '%', '3.494': '%', '3.495': '%', '3.496': '%', '3.497': '%', '3.499': '%', '3.501': '%', '6.24': '% - -', '6.102': '% % -', '7.26': '- m² %',
        '7.447': '%', '0.807': '%', '0.810': '%', '0.811': '%', '0.812': '%', '0.813': '%', '0.820': '%', '3.601': '%', '3.602': '%', '3.603': '%', '3.611': '%',
        '0.1213': '%', '3.625': '%', '3.632': '%', '3.633': '%', '3.637': '%', '3.642': '%', '7.755': '%', '3.668': '%', '3.672': '%', '3.680': '%',
    },
    'matf1': {
        '4.167': '- %',
    },
    'mato1': {
        '2.04': '- % -',
    },
}

if __name__ == '__main__':
    for kurs, kort in ENHET.items():
        k = Kortbyte(kurs)
        for uid, rad in kort.items():
            q = k.kopia(uid)
            ny = [None if e == '-' else e for e in rad.split()]
            if isinstance(q['rättSvar'], list):
                assert len(ny) == len(q['rättSvar']), uid
            else:
                assert len(ny) == 1, uid
                ny = ny[0]
            if q.get('svarEnhet') != ny:
                q['svarEnhet'] = ny
                k.byt(q)
        k.spara('--skriv' in sys.argv)
