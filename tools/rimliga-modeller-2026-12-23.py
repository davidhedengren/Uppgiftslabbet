# -*- coding: utf-8 -*-
r"""Omgång 187: rimliga modeller i Matf1 och svarsrader i Fy2

4.552: ugnen är 220 °C (var 463 °C). 4.556: en surdeg växer i stället för att en stugas temperatur gör det exponentiellt.

Kör:  python -X utf8 tools/rimliga-modeller-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte   # noqa: E402

k = Kortbyte('matf1')
q = k.kopia('4.552')
if q['rättSvar'] != 220:
    q['rättSvar'] = 220
    k.byt(q)
k.spara('--skriv' in sys.argv)
