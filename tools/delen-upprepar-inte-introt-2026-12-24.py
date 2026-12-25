r"""Kvalitetslyftet omgång 264: en deluppgift presenterar inte samma sak en gång till.

I Kunskapsgymmet visas en del i taget efter kortets gemensamma text. Där kunde det stå "En solpanel har arean 1,7 m². …
En solpanel tar emot 1 360 W …", som om det vore två paneler. Delen säger nu "Panelen tar emot …". Raderna finns i listan med samma
namn. Delar som visas utan den gemensamma texten (deras t börjar inte med spelIntro) säger allt själva och är inte med.

    python -X utf8 tools/delen-upprepar-inte-introt-2026-12-24.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

if __name__ == '__main__':
    rader = {}
    with open(__file__[:-3] + '.txt', encoding='utf-8') as f:
        for rad in f:
            if rad.strip() and not rad.startswith('#'):
                var, gammalt, nytt = rad.rstrip('\n').split(' | ')
                kurs, id_ = var.split()
                rader.setdefault(kurs, {}).setdefault(id_, []).append((gammalt, nytt))
    for kurs, kort in rader.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
