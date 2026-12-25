# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 335: två pariserhjul som gick runt på 10 och 12 sekunder är nu karuseller i en lodrät cirkel.

Fy2 1.110 (radie 10 m, 6,1 m/s) och Ma4 1.692 (ett varv på 12 s). Ma3c 4.688 sa "ett annat pariserhjul", fast kortet visas
ensamt. Alla tal och svar är oförändrade.

    python -X utf8 tools/karusell-i-stallet-for-pariserhjul-2026-12-25.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    'fy2': {'1.110': [
        ('Kalle, 80 kg, åker i ett pariserhjul med radien 10 m och den konstanta farten 6,1 m/s.',
         'Kalle, 80 kg, sitter upprätt i en karusell som går runt i en lodrät cirkel med radien 10 m. Farten är konstant, 6,1 m/s.'),
        ('i hjulets högsta punkt', 'i den högsta punkten'), ('i hjulets lägsta punkt', 'i den lägsta punkten'),
        ('hjulets mitt', 'cirkelns mitt')]},
    'mato2': {'1.692': [
        ('Höjden över marken för en gondol i ett pariserhjul är', 'En karusell på ett tivoli går runt i en lodrät cirkel. Höjden över marken för en av stolarna är'),
        ('är gondolen högre än 14 m', 'är stolen högre än 14 m'), ('När passerar gondolen höjden', 'När passerar stolen höjden')]},
    'mato1': {'4.688': [('En gondol i ett annat pariserhjul', 'En gondol i ett pariserhjul')]},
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
    for kurs, kort in BYTEN.items():
        k = Kortbyte(kurs)
        for i, par in kort.items():
            q = k.kopia(i)
            fore = repr(q)
            for falt in ('t', 's', 'ledtrad', 'spelIntro', 'spelDelar'):
                if falt in q:
                    q[falt] = byt(q[falt], par)
            if repr(q) != fore:
                k.byt(q)
        print(kurs, *k.spara('--skriv' in sys.argv))
