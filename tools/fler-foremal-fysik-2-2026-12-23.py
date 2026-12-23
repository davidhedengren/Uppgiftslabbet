# -*- coding: utf-8 -*-
r"""Omgång 135: resten av fysikens kort om "ett föremål" får en konkret sak.

Diagrammen visar en cyklist, en löpare eller en spårvagn, och krafterna verkar på en stol, en släde eller en ananas. Tal,
figurer och svar är oförändrade. Lista: fler-foremal-fysik-2-2026-12-23.txt.

Kör:  python -X utf8 tools/fler-foremal-fysik-2-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
