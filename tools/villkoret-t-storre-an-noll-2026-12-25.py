# -*- coding: utf-8 -*-
r"""Kvalitetslyftet omgång 331: "villkoret \(t\) positivt" blir en vanlig mening i Matf1 3.210 och 3.224.

    python -X utf8 tools/villkoret-t-storre-an-noll-2026-12-25.py [--skriv]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYTEN = {
    '3.210': [(r'Villkoret \(t\) positivt lämnar bara \(t=\sqrt{2}\).', r'Eftersom \(t\gt0\) gäller bara \(t=\sqrt{2}\).')],
    '3.224': [(r'Den negativa roten uppfyller inte villkoret \(t\) positivt.', r'Den negativa roten uppfyller inte villkoret \(t\gt0\).')],
}

if __name__ == '__main__':
    k = Kortbyte('matf1')
    for i, par in BYTEN.items():
        q = k.kopia(i)
        if ersatt(q, par) is True:
            k.byt(q)
    print(*k.spara('--skriv' in sys.argv), sep='\n')
