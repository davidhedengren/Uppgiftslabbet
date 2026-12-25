r"""Kvalitetslyftet omgång 298: när rutorna på ett delkort gäller olika storheter står namnet vid rutan.

Ma4 1.133 frågar efter amplitud, period och medellinje och 1.35 efter största och minsta värde, men delkorten visade
onumrerade rutor där svaren godtogs i vilken ordning som helst. Ma3c 4.153 och 4.267 visade a), b), c) för två delfrågor.

    python -X utf8 tools/svarsrutor-med-namn-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

DELAR = {'mato2': {'1.35': ['Största värde', 'Minsta värde'], '1.133': ['Amplitud', 'Period', 'Medellinje y =']}}
KORT = {'mato1': {'4.153': ['a) v', 'b) sin v', 'b) cos v'], '4.267': ['a) Bord', 'a) Stolar', 'b) Vinst']}}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('mato1', 'mato2'):
        k = Kortbyte(kurs)
        for id_, namn in DELAR.get(kurs, {}).items():
            q = k.kopia(id_)
            if all(d.get('svarEtiketter') == namn and d.get('svarsstruktur') == 'ordnad' for d in q['spelDelar']):
                continue
            for d, r in zip(q['spelDelar'], q['rättSvar']):
                assert len(r) == len(namn), id_
                d['svarEtiketter'], d['svarsstruktur'] = list(namn), 'ordnad'
            k.byt(q)
        for id_, namn in KORT.get(kurs, {}).items():
            q = k.kopia(id_)
            if q.get('svarEtiketter') == namn:
                continue
            assert len(q['rättSvar']) == len(namn), id_
            q['svarEtiketter'] = list(namn)
            k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
