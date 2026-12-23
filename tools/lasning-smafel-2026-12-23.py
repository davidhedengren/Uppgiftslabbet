# -*- coding: utf-8 -*-
r"""Omgång 141: småfel som hittades när korten lästes i ordning.

Rubriker som gav resultatet före uträkningen, kvoten som bytte bokstav mellan fråga och facit, en ledtråd som hörde
till en annan metod, ett vinkelsvar utan gradtecken och kommentarer som bara var två tal.
Lista: lasning-smafel-2026-12-23.txt.

Kör:  python -X utf8 tools/lasning-smafel-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
