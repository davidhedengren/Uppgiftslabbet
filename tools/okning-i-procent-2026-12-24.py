r"""Kvalitetslyftet omgång 233: frågan säger att ökningen ska anges i procent.

"Hur stor var den genomsnittliga årliga ökningen?" kan också besvaras i kronor eller antal invånare. Dessutom enstaka
formuleringar: "i decimalform", "ett företags utsläpp", vad sannolikheten 60 % gäller och hur lång tid tanken tar.

    python -X utf8 tools/okning-i-procent-2026-12-24.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

GENOMSNITT = [('Hur stor var den genomsnittliga årliga ökningen?', 'Hur stor var den genomsnittliga årliga ökningen i procent?')]
BYTEN = {
    'ma1': {
        '3.603': [('Hur stor var ökningen per år?', 'Med hur många procent ökade antalet per år?')],
        '3.605': GENOMSNITT, '3.607': GENOMSNITT, '3.612': GENOMSNITT,
        '3.610': [('Hur stor var den årliga ökningen under de två sista åren?', 'Med hur många procent per år steg aktien under de två sista åren?')],
        '3.622': [('Hur stor var den årliga ökningen?', 'Med hur många procent ökade värdet per år?')],
        '3.221': [('per månad, alltså är lånet slutbetalt efter 12 månader.', 'per månad. Lånet är alltså slutbetalt efter 12 månader.')],
        '6.01': [('som ger förändringen som decimal.', 'som ger förändringen i decimalform.')],
        '6.138': [('om C2 är skriven som decimal.', 'om räntesatsen i C2 är skriven i decimalform.')],
        '6.112': [('En verksamhets utsläpp', 'Ett företags utsläpp'), ('Når verksamheten målet', 'Når företaget målet')],
        '6.124': [('En kund bedömer 60 % sannolikhet att använda tjänsten 12 månader och 40 % att använda den 24 månader.',
                   'En kund tror att sannolikheten är 60 % att tjänsten behövs i 12 månader och 40 % att den behövs i 24 månader.')],
        '7.176': [('Gör ett rimligt överslag av fyllnadstiden i minuter.', 'Gör ett rimligt överslag av hur många minuter det tar att fylla tanken.'),
                  (r'\text{Fyllnadstid}', r'\text{Tid}')],
    },
    'fy1': {'2.47': [('Hur stor blir osäkerheten i volymen?', 'Hur stor blir den relativa osäkerheten i volymen?')]},
}

if __name__ == '__main__':
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara('--skriv' in sys.argv)
