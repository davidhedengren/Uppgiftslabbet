"""Kontinuitet i Ma3c: fem kort om vänster- och högergränsvärden flyttas till deriverbarhet på nivå 3 (2026-12-17).

Användaren 2026-12-17, efter flytten av de ensidiga gränsvärdena i gransvarde (tools/mato1-gransvarde-nivaer-2026-12-17.py):
”flytta dem, men lägg dem på nivå 3”. Det gäller de fem korten i kontinuitet vars fråga handlar om vänster- och
högergränsvärden: 1.927, 1.1442, 1.1447, 1.1592 och 1.1611. De får familjen ”Vänster- och högergränsvärden”, kapitel 3,
nivå 3, niva C och poängen 0/1/0, som nivå 3 i området i övrigt. Styckvisa funktioner där en parameter ska göra
funktionen kontinuerlig står kvar i kontinuitet.

  python -X utf8 tools/mato1-kontinuitet-ensidiga-2026-12-17.py [--skriv]
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte  # noqa: E402

FLYTT = ['1.927', '1.1442', '1.1447', '1.1592', '1.1611']


def main():
    k = Kortbyte('mato1')
    for uid in FLYTT:
        q = k.kopia(uid)
        if q['omr'] == 'deriverbarhet':
            continue
        assert q['omr'] == 'kontinuitet' and q['traningsniva'] in (1, 2) and not q.get('spelDelar'), uid
        q['omrTidigare'] = list(dict.fromkeys((q.get('omrTidigare') or []) + ['kontinuitet']))
        q['familjTidigare'] = list(dict.fromkeys((q.get('familjTidigare') or []) + [q['familj']]))
        q.update(omr='deriverbarhet', kap=3, familj='Vänster- och högergränsvärden', traningsniva=3, niva='C',
                 poang='0/1/0', arbetsinsats=2)
        k.byt(q)
    k.spara('--skriv' in sys.argv)


main()
