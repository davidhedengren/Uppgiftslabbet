"""4.174: b) rättade bara resten, fast frågan gällde hela divisionen. Alla tre delar rättas nu med kvot och rest, som i 4.118.

  python -X utf8 tools/ma4-4174-kvot-rest-2026-12-22.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

k = Kortbyte('mato2')
q = k.kopia('4.174')
q['rättSvar'] = [['x^2+3*x-4', 0], ['2*x^2-4*x+13', -29], ['x^3+x^2-4*x-4', 0]]
q['tolerans'] = [[None, 0]] * 3
q['svarFormat'] = [['uttryck', 'numeriskt']] * 3
nya = []
for d in q['spelDelar']:
    ut = {}
    for nyckel, varde in d.items():
        if nyckel not in ('svarsstruktur', 'svarEtiketter'):
            ut[nyckel] = varde
        if nyckel == 's':
            ut['svarsstruktur'], ut['svarEtiketter'] = 'ordnad', ['kvot', 'rest']
    nya.append(ut)
q['spelDelar'] = nya
k.byt(q)
k.spara('--skriv' in sys.argv)
