"""Fy1: tomma stycken (<p></p>) och <br> sist i stycken tas bort ur frågetexterna (2026-12-04).

Gäller t, spelIntro och delkortens t och fraga. Båda är rester från redigering i webbredigeraren och syns som extra
luft eller ingenting. Samma byte görs i inledning och delkort, så att delkorten fortfarande börjar med inledningen.
python tools/sprak/fy1_tomma_stycken_2026-12-04.py [--skriv]"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from objektredigering import Andringar  # noqa: E402


def stada(h):
    h = re.sub(r'<br\s*/?>\s*</p>', '</p>', h)
    h = re.sub(r'<p>\s*</p>', '', h)
    return h


def main():
    a = Andringar('fy1')
    for u0 in a.bank.arr:
        u = a.obj(u0['id'])
        falt = [(u, 't'), (u, 'spelIntro')] + [(d, k) for d in u.get('spelDelar') or [] for k in ('t', 'fraga')]
        for o, k in falt:
            if isinstance(o.get(k), str):
                ny = stada(o[k])
                if ny != o[k]:
                    o[k] = ny
        a.satt(u)
    skriv = '--skriv' in sys.argv
    print(a.antal, 'uppgifter', a.spara(skriv), 'objekt', 'skrivna' if skriv else '(torrkörning)')


if __name__ == '__main__':
    main()
