# -*- coding: utf-8 -*-
r"""Omgång 137: frågor inleds med en hel mening i stället för en ensam formel.

Förr stod det "\(\vec v=(3,-2)\). Bestäm \(2\vec v\)." Nu står det "Bestäm \(2\vec v\) då \(\vec v=(3,-2)\)."
Två av tre lika mängdfrågor i Matf1 handlar nu om elever och kafékunder. Tal och svar är oförändrade.
Lista: fragor-hela-meningar-2026-12-23.txt.

Kör:  python -X utf8 tools/fragor-hela-meningar-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
