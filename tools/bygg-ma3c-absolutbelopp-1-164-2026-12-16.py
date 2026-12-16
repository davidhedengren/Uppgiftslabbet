# -*- coding: utf-8 -*-
"""Ma3c 1.164: trasigt absolutbelopp i frågetexten (upptäckt i fas 4, 2026-12-16).

Absolutbeloppstecknen hade blivit styckebrytningar, så eleven såg ”\\(d=”, ”x-20” och ”\\)” på egna rader:
`\\(d=</p><p>x-20</p><p>\\)`. Rättas till `\\(d=|x-20|\\)`. Bara `t` i 1.164 ändras; facit, alternativ, rättning och
id är oförändrade. Logg: agent/KVALITETSLYFT_FAS4_MA3C_2026-12-16.md.

    python tools/bygg-ma3c-absolutbelopp-1-164-2026-12-16.py          # kontrollera
    python tools/bygg-ma3c-absolutbelopp-1-164-2026-12-16.py --skriv  # skriv uppgiftermato1.js
"""
import json
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgiftermato1.js'
GAMMAL = r'På skärmen visas \\(d=</p><p>x-20</p><p>\\), där'
NY = r'På skärmen visas \\(d=|x-20|\\), där'


def main():
    src = FIL.read_text(encoding='utf-8')
    if NY in src and GAMMAL not in src:
        print('redan rättad')
        return
    assert src.count(GAMMAL) == 1, src.count(GAMMAL)
    ny = src.replace(GAMMAL, NY)
    gamla = json.loads(src[src.index('['):src.rindex(']') + 1])
    nya = json.loads(ny[ny.index('['):ny.rindex(']') + 1])
    for q0, q1 in zip(gamla, nya):
        if q0['id'] == '1.164':
            assert {k: v for k, v in q0.items() if k != 't'} == {k: v for k, v in q1.items() if k != 't'}
            assert '</p><p>x-20' not in q1['t'] and r'\(d=|x-20|\)' in q1['t'], q1['t']
        else:
            assert q0 == q1, q0['id']
    print('1.164: t rättad')
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(ny)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main()
