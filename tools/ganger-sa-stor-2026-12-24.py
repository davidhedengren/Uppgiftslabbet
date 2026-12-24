"""Kvalitetslyftet omgång 214: "2,5 gånger större" går att läsa på två sätt (faktorn 2,5 eller en ökning med 250 %).

I procent- och riskkorten i Ma1 och i kort där faktorn inte är ett heltal står nu "gånger så stor som", eller så
frågar ledtråden efter förändringsfaktorn. Raderna står i ganger-sa-stor-2026-12-24.txt (kurs kort | gammalt | nytt).
Svaren är oförändrade.

    python -X utf8 tools/ganger-sa-stor-2026-12-24.py [--skriv]
"""
import os
import sys

HÄR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HÄR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402


def las():
    ut = {}
    with open(os.path.join(HÄR, 'ganger-sa-stor-2026-12-24.txt'), encoding='utf-8') as f:
        for rad in f.read().splitlines():
            huvud, gammal, ny = rad.split(' | ')
            kurs, uid = huvud.split(' ')
            ut.setdefault(kurs, {}).setdefault(uid, []).append((gammal, ny))
    return ut


if __name__ == '__main__':
    for kurs, kort in las().items():
        k = Kortbyte(kurs)
        for uid, par in kort.items():
            q = k.kopia(uid)
            if ersatt(q, par):
                k.byt(q)
        k.spara('--skriv' in sys.argv)
