# -*- coding: utf-8 -*-
r"""Omgång 144: ”siffervärdet” och ”tillryggalagd sträcka” byts mot vanligare ord.

Tal och svar är oförändrade. Lista: vanligare-ord-2026-12-23.txt.

Kör:  python -X utf8 tools/vanligare-ord-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
