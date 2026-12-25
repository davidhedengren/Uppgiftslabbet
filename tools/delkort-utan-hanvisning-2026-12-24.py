r"""Kvalitetslyftet omgång 241: delkort hänvisar inte till en annan deluppgift.

Kunskapsgymmet visar en del i taget. Ma1 2.278 b och Ma4 1.288 b skrev "Från a) …", som eleven kanske inte har sett.
I Fy2 3.39 låg "punkten på var sin sida om ledarna"; det är ledarna som ligger på var sin sida om punkten.

    python -X utf8 tools/delkort-utan-hanvisning-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

KORT = {
    'ma1': {'2.278': [('Från a) vet du var grafen har höjden 3. Vad måste då', 'På vilka två ställen har grafen höjden 3? Vad måste då')]},
    'mato2': {'1.288': [(r'Från a) är \(x=-\tfrac45\), och \(y=-\tfrac35\) är givet.', r'Punkten har koordinaterna \(x=-\tfrac45\) och \(y=-\tfrac35\).')]},
    'fy2': {'3.39': [('punkten ligger på var sin sida om ledarna', 'ledarna ligger på var sin sida om punkten')]},
}

if __name__ == '__main__':
    for kurs, kort in KORT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
