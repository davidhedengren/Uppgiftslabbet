"""Fy1: stryk förbehållen om snörets och trissans massa och friktion i trissan (2026-12-07).

CLAUDE.md, ”Formuleringar och mönster att undvika”: onödig modelljargong krånglar till uppgiften. Behåll bara förenklingar
som verkligen behövs (luftmotstånd, friktion) i vardagligt språk. Fy1-eleverna räknar aldrig med trissans massa eller
tröghet, så svaret ändras inte. Bara de exakta meningarna nedan byts, i uppgiftstext, spelIntro, delkortens text och
fråga. Facit (s) och kgInstruktion lämnas orörda. Användning: python tools/sprak/fy1_trissforbehall_2026-12-07.py [--skriv]
"""
import os
import re
import sys

BYT = {
    'Bortse från snörenas och trissornas massa och från friktionen i trissorna.': '',
    'Bortse från snörets och trissans massa och från friktionen i trissan.': '',
    'Bortse från trissans massa och friktion.': '',
    'Bortse från trissans friktion och massa.': '',
    'Bortse från luftmotstånd, snörets och trissans massa och friktionen i trissan.': 'Bortse från luftmotstånd.',
    'Bortse från friktion och från snörenas och trissornas massa.': 'Bortse från friktion.',
    'Bortse från friktion och från snörets och trissans massa.': 'Bortse från friktion.',
    'Bortse från snörets och trissans massa och från friktionen.': 'Bortse från friktion.',
    'Bortse från trissornas och vajerns massa och från friktion.': 'Bortse från friktion.',
}


def tvatta(h):
    for gammal, ny in BYT.items():
        g = re.escape(gammal)
        if ny:
            h = h.replace(gammal, ny)
        else:
            h = re.sub(r' ' + g, '', h)
            h = re.sub(g + r' ', '', h)
            h = h.replace(gammal, '')
    return h.replace('<p></p>', '')


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from sprakverktyg import Bank
    b = Bank('fy1')
    antal = 0
    for u in b.arr:
        par = [(u.get(k), tvatta(u[k]), k) for k in ('t', 'spelIntro') if u.get(k) and any(x in u[k] for x in BYT)]
        for d in u.get('spelDelar') or []:
            par += [(d[k], tvatta(d[k]), k) for k in ('t', 'fraga') if d.get(k) and any(x in d[k] for x in BYT)]
        if par:
            b.ersatt(u['id'], par)
            antal += len(par)
    print(f'{antal} textfält i {len(b.byte)} uppgifter')
    if '--skriv' in sys.argv:
        print(b.spara(), 'objekt skrivna')


main()
