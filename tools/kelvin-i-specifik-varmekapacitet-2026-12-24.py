r"""Kvalitetslyftet omgång 251: specifik värmekapacitet har samma enhet, J/(kg·K), i hela Fysik 1 och Fysik 2.

    python -X utf8 tools/kelvin-i-specifik-varmekapacitet-2026-12-24.py [--skriv]
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ['fy1', 'fy2']:
        k = Kortbyte(kurs)
        for id_ in [q['id'] for q in k.bank if not q.get('historisk') and 'J/(kg·°C)' in json.dumps(q, ensure_ascii=False)]:
            q = k.kopia(id_)
            for x in [q, *(q.get('spelDelar') or [])]:
                for falt in ['t', 'fraga', 'spelIntro', 's', 'ledtrad', 'kgInstruktion']:
                    if x.get(falt):
                        x[falt] = x[falt].replace('J/(kg·°C)', 'J/(kg·K)')
            k.byt(q)
        if kurs == 'fy2':  # frågan gäller antennens längd, inte våglängden
            q = k.kopia('4.496')
            ersatt(q, [('Våglängden är högst 0,075 m.', 'Antennen är högst 0,075 m lång.')])
            k.byt(q)
        k.spara(skriv)
