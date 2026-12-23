# -*- coding: utf-8 -*-
r"""Omgång 156: Ma3c-kort om tangentens m-värde och om en kvadrats största värde frågar inte alla efter samma sak.

Kör:  python -X utf8 tools/tangent-och-kvadrat-andra-fragor-2026-12-23.py [--skriv]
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
    k = Kortbyte('mato1')
    for uid, svar in {'3.870': 2.5, '3.848': 17, '3.920': 29}.items():
        q = k.kopia(uid)
        if q['rättSvar'] != svar:
            q['rättSvar'] = svar
            k.byt(q)
    print('facit mato1', *k.spara('--skriv' in sys.argv), sep=' ')
