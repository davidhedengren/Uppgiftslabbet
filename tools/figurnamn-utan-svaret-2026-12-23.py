#!/usr/bin/env python3
r"""Omgång 140: figurbeskrivningar som nämnde det sökta svaret.

Beskrivningen läses upp för den som inte ser figuren. Den ska säga vad som är ritat, inte vad eleven ska
komma fram till: ”De skär varandra i en punkt.” i stället för ”De skär varandra vid 15 minuter och 650 liter.”
Ma1 7.32 kallade dessutom brottgränsen för maxlast i figuren.

Körs: python -X utf8 tools/figurnamn-utan-svaret-2026-12-23.py [--skriv]
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from kortbyte import Kortbyte

SKRIV = '--skriv' in sys.argv
BYT = {
    'fy1': {'3.932': [('Linjerna skär varandra vid 12 sekunder och 120 meter.', 'Linjerna skär varandra i en punkt.')]},
    'ma1': {
        '1.1307': [('som skär varandra i punkten (2, 5).', 'som skär varandra i en punkt.')],
        '1.1318': [('De skär varandra vid 15 minuter och 650 liter.', 'A börjar på 200 liter och B på 500 liter. Linjerna skär varandra i en punkt.')],
        '1.1372': [('De skär varandra vid 100 km och 500 kr.', 'A börjar på 300 kr och B på 100 kr. Linjerna skär varandra i en punkt.')],
        '4.720': [('Figur av 14 rutor på ett rutnät.', 'Figur av hela rutor på ett rutnät. Raderna har uppifrån 3, 3, 2 och 6 rutor.')],
        '7.704': [('där den stora är indelad i 16 små kvadrater.', 'där den stora är indelad i små kvadrater med sidan 5 cm.')],
        '7.32': [('Mätare där tillåten last 1625 N markeras av maxlasten 2500 N', 'Mätare från 0 till brottgränsen 2 500 N. Den tillåtna gränsen är markerad vid 65 % av brottgränsen.'),
                 ('>max 2500 N<', '>brottgräns 2 500 N<'), ('>65 % av maxlasten<', '>65 % av brottgränsen<')],
        '2.632': [('En streckad vågrät linje vid 15 m skär parabeln vid t = 1 och t = 3.', 'En streckad vågrät linje vid 15 m skär parabeln i två punkter.')],
        '2.633': [('som skär varandra i (−2, 4) och (3, 9).', 'som skär varandra i två punkter.')],
        '2.635': [('De skär varandra nära x = −2,9 och x = 2,4.', 'De skär varandra i två punkter, en på var sida om y-axeln.')],
        '2.636': [('A går om B mellan t = 6 och t = 7.', 'Kurvan och linjen skär varandra i en punkt.')],
        '2.638': [('som skär varandra i (−2, 1) och (4, 13).', 'som skär varandra i två punkter.')],
        '2.642': [('De skär varandra vid t = 1,5.', 'De skär varandra i en punkt.')],
        '2.645': [('De skär varandra nära x = −0,8, i x = 2 och i x = 4.', 'De skär varandra i tre punkter, en till vänster om y-axeln och två till höger.')],
    },
    'mato1': {
        '1.933': [('skär varandra vid x=3.', 'skär varandra i en punkt.')],
        '1.999': [('Graferna skär varandra i två punkter, (−2, 1) och (2, 3).', 'Graferna skär varandra i två punkter.')],
        '1.1469': [('De skär varandra i punkten (3, 3)', 'De skär varandra i en punkt')],
        '1.1482': [('De skär varandra i punkterna (1, 2) och (−3, −2)', 'De skär varandra i två punkter')],
    },
    'mato2': {
        '1.728': [('De skär varandra i två punkter, vid x = 45° och x = 135°.', 'De skär varandra i två punkter.')],
        '4.735': [('Kurvorna skär varandra i punkten (1, 1), och', 'Kurvorna skär varandra i en punkt, och')],
        '4.744': [('De skär varandra där x = 4. Mellan 0 och 4 ligger linjen överst och mellan 4 och 6 ligger parabeln överst.',
                   'De skär varandra i origo och i en punkt till. Mellan punkterna ligger linjen överst och därefter ligger parabeln överst.')],
    },
}


def ersatt(v, par, traff):
    if isinstance(v, str):
        for i, (a, b) in enumerate(par):
            if a in v:
                traff.add(i)
                v = v.replace(a, b)
            elif b in v:
                traff.add(i)
        return v
    if isinstance(v, list):
        return [ersatt(x, par, traff) for x in v]
    if isinstance(v, dict):
        return {k: ersatt(x, par, traff) for k, x in v.items()}
    return v


for kurs, kort in BYT.items():
    k = Kortbyte(kurs)
    andrade = []
    for uid, par in kort.items():
        q = k.kopia(uid)
        traff = set()
        ny = ersatt(q, par, traff)
        assert len(traff) == len(par), (kurs, uid, traff)
        if ny != k.Q[uid]:
            k.byt(ny)
            andrade.append(uid)
    k.spara(SKRIV)
    print(kurs, len(andrade), ' '.join(andrade))
