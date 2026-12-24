# -*- coding: utf-8 -*-
r"""Omgång 177: rimlig höjd på en fyr, ett berg i stället för ett 618 m högt torn och skilda bokstäver i vektorkortet.

Talen och svaren är oförändrade.

Kör:  python -X utf8 tools/fyr-berg-och-vektor-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
    # Figurens sträcka och det numeriska svaret i fyrkortet följer den nya frågan.
    from math import radians, tan
    sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
    from kortbyte import Kortbyte
    k = Kortbyte('ma1')
    q = k.kopia('4.573')
    q['t'] = q['t'].replace('och AB är 200 m"', 'och AB är 90 m"').replace('font-size="14">200 m</text>', 'font-size="14">90 m</text>')
    a, b = tan(radians(12)), tan(radians(20))
    q['rättSvar'] = 90 * a * b / (b - a)
    if q != k.Q['4.573']:
        k.byt(q)
    print('figur och svar', *k.spara('--skriv' in sys.argv))
