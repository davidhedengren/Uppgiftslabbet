# -*- coding: utf-8 -*-
r"""Omgång 154: några frågor och svar som var otydliga eller nästan likadana.

Ma3c 3.1073 var samma uppgift som 3.949 med ett annat tal. Nu är arean given och eleven söker gränsen b.
Ma3c 4.100 grupperar alla stora tal, och ett moment i Fy1 får sin riktning i svaret.

Kör:  python -X utf8 tools/tydligare-fragor-2026-12-23.py [--skriv]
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
    q = k.kopia('3.1073')
    if q['rättSvar'] != 4:
        q['rättSvar'] = 4
        k.byt(q)
    print('3.1073 facit', *k.spara('--skriv' in sys.argv), sep=' ')
