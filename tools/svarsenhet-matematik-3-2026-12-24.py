# -*- coding: utf-8 -*-
r"""Omgång 209: enheten finns i rättningen även när facit är en text eller frågan har flera svar

Omgång 95 och 96 gav matematikkorten svarsenhet, men bara när svaret låg i banken som ett tal. Kvar var kort där svaret
låg som text ("6000") och kort med blandade svarssorter. Där godtogs samma tal med fel enhet. Talen och facit är orörda, och ett
tal utan enhet godtas fortfarande.

Fyra fysiksvar om "hur många g" stod som 35,4 g, vilket läses som gram. De är skrivna i ord.

Kör:  python -X utf8 tools/svarsenhet-matematik-3-2026-12-24.py [--skriv]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / 'sprak'))
from ersatt import ersatt       # noqa: E402
from kortbyte import Kortbyte   # noqa: E402

# id: en enhet per svar, i samma ordning som rättSvar. "-" betyder ingen enhet.
ENHET = {
    'ma1': {
        '1.978': 'h', '1.981': 'min', '1.991': 'min', '1.1007': 'min', '1.1008': 'h', '1.1014': 'min', '1.1025': 'min', '1.1029': 'min', '2.38': 'kr år', '2.41': 'cm² cm -',
        '2.438': 'min', '3.22': 'kr', '3.43': 'kr kr kr', '3.59': 'kr', '3.64': 'kr', '3.68': 'kr', '3.79': 'kr', '3.99': 'kr kr -', '3.107': 'kr %', '3.109': 'kr', '3.113': '- % kr',
        '3.128': 'kg kg %', '3.167': 'kr år', '3.186': '- år -', '3.191': 'kr', '3.192': 'kr kr %', '3.195': 'kr', '3.198': 'kr', '3.537': '% år', '3.546': 'år', '4.50': 'm', '5.68': 'kr',
        '6.09': 'kr - -', '6.19': 'kr kr kr', '6.30': '- kr år', '6.39': '% - år', '6.43': '- kr', '6.45': '- kr', '6.47': '- kr', '6.123': 'kr % %', '8.14': 'h', '2.636': 'h', '2.644': 'år',
        '1.1719': '- kr -', '1.1775': 'kr h -', '1.1776': '- cm', '1.1823': 'kPa m', '1.1824': '°C m', '1.1825': 'liter/s -', '1.1827': 'h km/h', '1.1828': 'kr kWh', '1.1829': '- kr h',
        '1.1830': 'W - A', '1.1831': '- m m²', '1.1869': 'cm - -', '1.1872': '- °C', '1.1882': 'kW m²', '1.1892': 'W - -', '2.778': 'kr km', '2.796': '- km h',
    },
    'matf1': {
        '2.104': 'år', '4.52': '- min', '4.176': '- h', '2.516': 'min', '2.556': 'min', '2.653': 'dagar', '2.654': 'min', '2.659': 's', '4.533': '- år -', '4.535': '- år', '4.538': '- min',
    },
    'mato1': {
        '3.412': '- m²', '3.413': '- cm³', '3.453': '- kr', '3.454': 'h mg/l', '3.796': 'liter', '3.806': 'liter', '3.902': 'liter', '3.904': 'liter', '3.1023': 'liter', '3.1024': 'liter',
        '3.1037': 'liter', '3.1051': 'liter', '2.795': 'g - min', '3.1441': 'liter', '4.940': 'cm²', '2.1791': 'år',
    },
    'mato2': {'1.128': 'm h h', '3.83': 'liter liter', '3.95': 'liter', '3.425': 'kWh', '3.403': 'kWh', '4.536': '- - min', '2.848': 'h'},
}
G = {
    'fy1': {
        '3.6': [(r'</strong> 3,05, alltså \(a\approx3{,}05g\).', r'</strong> Accelerationen är 3,05 gånger så stor som \(g\).')],
        '5.491': [('</strong> 35,4 g.', r'</strong> Accelerationen är 35,4 gånger så stor som \(g\).')],
        '3.893': [('Accelerationen är cirka 3,0 g.', r'Accelerationen är cirka 3,0 gånger så stor som \(g\).')],
    },
    'fy2': {'1.95': [('Accelerationen motsvarar 5,40g.', r'Accelerationen är 5,40 gånger så stor som \(g\).')]},
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in ENHET.items():
        k = Kortbyte(kurs)
        for uid, rad in kort.items():
            q = k.kopia(uid)
            ny = [None if e == '-' else e for e in rad.split()]
            if isinstance(q['rättSvar'], list):
                assert len(ny) == len(q['rättSvar']), uid
            else:
                assert len(ny) == 1, uid
                ny = ny[0]
            if q.get('svarEnhet') != ny:
                q['svarEnhet'] = ny
                k.byt(q)
        k.spara(skriv)
    for kurs, kort in G.items():
        k = Kortbyte(kurs)
        for uid, byten in kort.items():
            q = k.kopia(uid)
            if ersatt(q, byten):
                k.byt(q)
        k.spara(skriv)
