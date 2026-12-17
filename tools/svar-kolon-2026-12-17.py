r"""Svarsraden ”Svar” utan kolon (2026-12-17).

FACITMALL skriver svarsraden som <strong>Svar:</strong>. 100 kort i fem banker (Ma2, Ma3c, Fy1, Matf1, Ma4) saknade
kolonet, oftast i serier tillagda i december. Bytet är rent mekaniskt och sker i hela filen: '<strong>Svar</strong>'
blir '<strong>Svar:</strong>'. Ma1 och Fy2 bearbetas i andra pass och lämnas.

  python -X utf8 tools/svar-kolon-2026-12-17.py [--skriv]
"""
import json
import os
import sys

ROT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
for fil in ('uppgifterma2.js', 'uppgiftermato1.js', 'uppgifter.js', 'uppgiftermatf1.js', 'uppgiftermato2.js'):
    p = os.path.join(ROT, fil)
    src = open(p, encoding='utf8', newline='').read()
    n = src.count('<strong>Svar</strong>')
    ny = src.replace('<strong>Svar</strong>', '<strong>Svar:</strong>')
    assert len(json.loads(ny[ny.index('['):ny.rindex(']') + 1])) == len(json.loads(src[src.index('['):src.rindex(']') + 1]))
    print(fil, n)
    if '--skriv' in sys.argv and n:
        open(p, 'w', encoding='utf8', newline='').write(ny)
