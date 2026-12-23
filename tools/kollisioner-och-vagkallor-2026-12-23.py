# -*- coding: utf-8 -*-
r"""Omgång 155: andra situationer än två vagnar, två högtalare och samma reaktans en gång till.

Fem kollisioner och två interferenskort får nya föremål med samma tal. Fy2 3.142 och 3.143 var samma uträkning som
3.108; nu söks frekvensen och kapacitansen i stället.

Kör:  python -X utf8 tools/kollisioner-och-vagkallor-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
    sys.path.insert(0, str(Path(__file__).with_name('sprak')))
    from kortbyte import Kortbyte
    k = Kortbyte('fy2')
    for uid, falt in {'3.142': {'rättSvar': 198.94367886486916, 'svarEnhet': 'Hz', 'tolerans': 2},
                      '3.143': {'rättSvar': 4.681027737996919, 'svarEnhet': 'µF', 'tolerans': 0.07}}.items():
        q = k.kopia(uid)
        if any(q.get(n) != v for n, v in falt.items()):
            q.update(falt)
            k.byt(q)
    print('facit fy2', *k.spara('--skriv' in sys.argv), sep=' ')
