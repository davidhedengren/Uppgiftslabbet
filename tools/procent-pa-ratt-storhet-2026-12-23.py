# -*- coding: utf-8 -*-
r"""Omgång 180: procentuella ändringar gäller en storhet där de betyder något, inte en temperatur i grader Celsius.

Talen och svaren är oförändrade.

Kör:  python -X utf8 tools/procent-pa-ratt-storhet-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
    # Enheten vid svarsfältet följer den nya storheten.
    sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
    from kortbyte import Kortbyte
    k = Kortbyte('matf1')
    q = k.kopia('2.633')
    q['svarEnhet'] = ['km', 'km']
    for d in q['spelDelar']:
        if 'svarEnhet' in d:
            d['svarEnhet'] = 'km'
    if q != k.Q['2.633']:
        k.byt(q)
    print('enhet', *k.spara('--skriv' in sys.argv))
