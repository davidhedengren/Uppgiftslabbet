r"""Kvalitetslyftet omgång 234: stegar glider med rimliga hastigheter.

Foten på en stege gled bort från väggen med 10 m/s (36 km/h). Hastigheterna i tre kort i Matf1 är nu en tiondel så stora.

    python -X utf8 tools/stegens-fart-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

KORT = {
    '3.309': (-0.75, 0.001, [('väggen med 10 m/s', 'väggen med 1,0 m/s'), ('>10 m/s<', '>1,0 m/s<'),
                             (r'3{,}0\cdot10+', r'3{,}0\cdot1{,}0+'), (r'\frac{60}{8{,}0}', r'\frac{6{,}0}{8{,}0}'),
                             ('-7{,}5', '-0{,}75')]),
    '3.310': (None, None, [('bort med 8,2 m/s', 'bort med 0,82 m/s'), ('nedåt med 7,6 m/s', 'nedåt med 0,76 m/s'),
                           ('-7{,}6', '-0{,}76'), (r'1{,}8\cdot8{,}2', r'1{,}8\cdot0{,}82'),
                           (r'\frac{29{,}52}{15{,}2}', r'\frac{2{,}952}{1{,}52}')]),
    '3.244': (-0.1, None, [('väggen med 5,0 m/s', 'väggen med 0,50 m/s'), (r'\frac{5{,}0}{13}', r'\frac{0{,}50}{13}'),
                           ('-1{,}0', '-0{,}10')]),
}

if __name__ == '__main__':
    k = Kortbyte('matf1')
    for id_, (svar, tol, par) in KORT.items():
        q = k.kopia(id_)
        ersatt(q, par)
        if svar is not None:
            q['rättSvar'] = svar
        if tol is not None:
            q['tolerans'] = tol
        k.byt(q)
    k.spara('--skriv' in sys.argv)
