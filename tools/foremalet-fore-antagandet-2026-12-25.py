# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 337: tre Fy1-kort nämnde bilen, bubblan och laddningen i bestämd form innan de var införda.

3.387 (Bilen … En bil), 6.539 (bubblan … En bubbla) och 8.152 (Laddningen … en laddning). Tal och svar är oförändrade.

    python -X utf8 tools/foremalet-fore-antagandet-2026-12-25.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    '3.387': [('<p>Bilen kör längs en rak väg.', '<p>En bil kör längs en rak väg.'), ('BC = 855 m. En bil passerar A', 'BC = 855 m. Bilen passerar A')],
    '6.539': [('Gas stannar kvar i bubblan och trycket i bubblan är lika med vattnets tryck.',
               'Räkna med att ingen gas lämnar en bubbla på väg upp och att trycket i den är lika med vattnets tryck.')],
    '8.152': [('Laddningen flyttas långsamt, så att', 'En laddning på +5,0 nC flyttas långsamt mellan plattorna, så att'),
              ('för att flytta en laddning på 5,0 nC från', 'för att flytta laddningen från'),
              ('för att flytta en laddning på +5,0 nC från', 'för att flytta laddningen från'),
              ('En laddning på +5,0 nC flyttas från den negativa till den positiva plattan. Spelar', 'Laddningen flyttas från den negativa till den positiva plattan. Spelar')],
}


def byt(x, par):
    if isinstance(x, str):
        for a, b in par:
            x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [byt(y, par) for y in x]
    if isinstance(x, dict):
        return {n: byt(y, par) for n, y in x.items()}
    return x


if __name__ == '__main__':
    k = Kortbyte('fy1')
    for i, par in BYTEN.items():
        q = k.kopia(i)
        fore = repr(q)
        for falt in ('t', 'spelIntro', 'spelDelar'):
            q[falt] = byt(q[falt], par)
        if repr(q) != fore:
            k.byt(q)
    print('fy1', *k.spara('--skriv' in sys.argv))
