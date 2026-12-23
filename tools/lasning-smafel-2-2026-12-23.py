# -*- coding: utf-8 -*-
r"""Omgång 150: steg i Ma1 som upprepade rubriken förklarar varför, och två tal i Ma4 står isär från integralens gräns.

Svaren är oförändrade.

Kör:  python -X utf8 tools/lasning-smafel-2-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
