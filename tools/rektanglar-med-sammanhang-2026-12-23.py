# -*- coding: utf-8 -*-
r"""Omgång 133: Ma3c-kort med samma skelett får var sitt sammanhang.

Åtta optimeringskort om "En rektangel har omkretsen …" handlar om ståltråd, tejp, lister och sömmar, tre kort om
"Ett flöde" om en kran, en pump och ett stuprör, och två av tre leksaksbilar blir en cyklist och en drönare. Tal, figurer
och svar är oförändrade. Lista: rektanglar-med-sammanhang-2026-12-23.txt.

Kör:  python -X utf8 tools/rektanglar-med-sammanhang-2026-12-23.py [--skriv]
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('fler', Path(__file__).with_name('fler-foremal-fysik-2026-12-23.py'))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

if __name__ == '__main__':
    F.kor(Path(__file__).with_suffix('.txt'), '--skriv' in sys.argv)
