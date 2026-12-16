# -*- coding: utf-8 -*-
"""Ma1 2.716: texten passar elevvyn (användarens finslipning 2026-12-16, punkt 2).

Uppgiften sa ”Rita av tabellen och fyll i de tal som saknas.” I Kunskapsgymmet skriver eleven sedan fas 2 direkt i
tabellens rutor, och på övningsbladet kan eleven skriva i den tryckta tabellen. ”Rita av” är dessutom en instruktion
om svarets form, som inte hör hemma i `t` (användarbeslut 2026-11-23). Bara den meningen ändras; tabell, graf,
facit och rättning är oförändrade. Det var den enda förekomsten av ”Rita av tabellen” i matematikbankerna.

    python tools/bygg-ma1-2-716-tabelltext-2026-12-16.py          # kontrollera
    python tools/bygg-ma1-2-716-tabelltext-2026-12-16.py --skriv  # skriv uppgifterma1.js
"""
import json
import sys
from pathlib import Path

FIL = Path(__file__).resolve().parent.parent / 'uppgifterma1.js'
GAMMAL = '<p>Grafen och värdetabellen hör till samma funktion. Rita av tabellen och fyll i de tal som saknas.</p>'
NY = '<p>Grafen och värdetabellen hör till samma funktion. Fyll i de tal som saknas i tabellen.</p>'


def main():
    src = FIL.read_text(encoding='utf-8')
    bank = json.loads(src[src.index('['):src.rindex(']') + 1])
    gammal_json = json.dumps(GAMMAL, ensure_ascii=False)[1:-1]
    ny_json = json.dumps(NY, ensure_ascii=False)[1:-1]
    if src.count(ny_json) == 1 and gammal_json not in src:
        print('redan ändrad')
        return
    assert src.count(gammal_json) == 1
    ut = src.replace(gammal_json, ny_json)
    ny_bank = json.loads(ut[ut.index('['):ut.rindex(']') + 1])
    for q0, q1 in zip(bank, ny_bank):
        if q0['id'] == '2.716':
            assert q1['t'] == q0['t'].replace(GAMMAL, NY) and q1['t'].startswith(NY)
            assert {k: v for k, v in q0.items() if k != 't'} == {k: v for k, v in q1.items() if k != 't'}
        else:
            assert q0 == q1, q0['id']
    print('2.716: 1 ändring')
    if '--skriv' in sys.argv:
        with open(FIL, 'w', encoding='utf-8', newline='') as fh:
            fh.write(ut)
        print('skrivet', FIL.name)


if __name__ == '__main__':
    main()
