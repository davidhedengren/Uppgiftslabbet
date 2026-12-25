#!/usr/bin/env python3
"""AI alfa–beta: facitrubriken ”Löv som aldrig utvärderas: 2 st” blir ”Två löv utvärderas aldrig”.

Gäller huvudfacit och delkortens facit. Stegens text (löven och figuren) är oförändrad.
Idempotent. Kör: python3 tools/sprak/ai_lov_rubrik_2026-12-25.py [--skriv]
"""
import re
import sys

BANK = 'uppgifterai.js'
ORD = {1: 'Ett löv utvärderas', 2: 'Två löv utvärderas', 3: 'Tre löv utvärderas', 4: 'Fyra löv utvärderas',
       5: 'Fem löv utvärderas', 6: 'Sex löv utvärderas', 7: 'Sju löv utvärderas', 8: 'Åtta löv utvärderas',
       9: 'Nio löv utvärderas'}
GAMMAL = re.compile(r'Löv som aldrig utvärderas: (\d+) st')


def ny(m):
    return ORD[int(m.group(1))] + ' aldrig'


def main():
    src = open(BANK, encoding='utf-8', newline='').read()
    ut, n = GAMMAL.subn(ny, src)
    assert not GAMMAL.search(ut)
    if '--skriv' in sys.argv and ut != src:
        open(BANK, 'w', encoding='utf-8', newline='').write(ut)
    print(f'{n} rubriker bytta. Ändrad: {ut != src}')


if __name__ == '__main__':
    main()
