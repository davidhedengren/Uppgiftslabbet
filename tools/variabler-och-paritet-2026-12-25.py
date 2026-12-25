r"""Kvalitetslyftet omgång 302: de sista variablerna i löpande text skrivs som matematik, och "paritet" förklaras med
jämn och udda i stället (ordet är inte infört i Ma1).

    python -X utf8 tools/variabler-och-paritet-2026-12-25.py [--skriv]
"""
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

RADER = {
    'fy1': {
        '2.225': [('</strong> k har enheten', '</strong> \\(k\\) har enheten')],
        '4.65': [('först bestämma k?', 'först bestämma \\(k\\)?')],
        '5.4': [('passar k i N/m?', 'passar ihop med \\(k\\) i N/m?')],
        '8.270': [('Laddningen q får', 'Laddningen \\(q\\) får')],
        '4.503': [('Hopphöjd med utgångsfarten v (tidlösa formeln)', 'Hopphöjd med utgångsfarten \\(v\\) (tidlösa formeln)')],
        '3.196': [('vagnens hastighet v (m/s)', 'vagnens hastighet \\(v\\) i m/s')],
    },
    'fy2': {'2.15': [('Vilket intervall på k uppfyller båda kraven?', 'I vilket intervall ska \\(k\\) ligga för att båda kraven ska uppfyllas?')]},
    'ma1': {
        '6.124': [('Kostnad efter m månader', 'Kostnad efter \\(m\\) månader')],
        '6.121': [('linjen y = 0,22.', 'linjen \\(y=0{,}22\\).')],
        '5.38': [('alltså när A och B har samma paritet.', 'alltså när A och B båda är udda eller båda är jämna.'),
                 ('A och B båda udda eller båda jämna</p>', 'Addera sannolikheten för två udda tal och för två jämna tal</p>')],
        '5.20': [('Vilken paritet måste A då ha?', 'Måste A då vara jämnt eller udda?')],
    },
    'mato1': {'4.448': [('på samma höjd, y = ½.', 'på samma höjd, \\(y=\\dfrac12\\).')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in RADER.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            if ersatt(q, par):
                k.byt(q)
        print(kurs, end=' ')
        k.spara(skriv)
