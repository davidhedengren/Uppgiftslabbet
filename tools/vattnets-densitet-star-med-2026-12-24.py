r"""Kvalitetslyftet omgång 249: eleven får vattnets densitet när facit räknar med den.

    python -X utf8 tools/vattnets-densitet-star-med-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

RAD = 'Vattnets densitet är 1 000 kg/m³.'

if __name__ == '__main__':
    k = Kortbyte('fy1')
    for id_ in ['6.538', '6.539']:
        q = k.kopia(id_)
        for x in [q, *q['spelDelar']]:
            gammal = x.get('kgInstruktion') or ''
            if RAD not in gammal:
                x['kgInstruktion'] = f'{RAD} {gammal}'.strip()
        k.byt(q)
    k.spara('--skriv' in sys.argv)
