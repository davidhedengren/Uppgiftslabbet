r"""Matf1: rubriker i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/matf1-rubriker-<område>-2026-12-21.txt, med samma format som tools/ma3-rubriker-2026-12-21.py.
[G <id>] hämtar en facitfigur ur FACIT i tools/matf1-figurer-2026-12-21.py.

  python -X utf8 tools/matf1-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import importlib.util
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3rubriker', os.path.join(HÄR, 'ma3-rubriker-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ma3.KURS, ma3.NYCKEL = 'matf1', 'matf1'

# id: (gammalt, nytt) i andra fält än texterna
VARDEN = {
    '1.575': [('"rättSvar": 120', '"rättSvar": 24')],
    '1.577': [('"rättSvar": 6,', '"rättSvar": 12,')],
    '1.581': [('"rättSvar": "nej"', '"rättSvar": "ja"')],
    '1.506': [('"rättSvar": 13', '"rättSvar": 25')],
    '1.610': [('"rättSvar": 9,', '"rättSvar": 17,')],
    '1.611': [('"rättSvar": 27', '"rättSvar": 40')],
    '1.613': [('"rättSvar": 244', '"rättSvar": 73')],
    '2.421': [('"rättSvar": 285', '"rättSvar": 271')],
    '2.430': [('"rättSvar": 155', '"rättSvar": 189'), ('"typ": "beräkna aritmetisk summa skriven med sigma"', '"typ": "beräkna geometrisk summa skriven med sigma"')],
    '2.438': [('"rättSvar": 54', '"rättSvar": 17')],
    '2.699': [('"id": "2.699"', '"kgInstruktion": "a) Avrunda till fyra decimaler. b) Svara i procent. Avrunda till två värdesiffror.",\n    "id": "2.699"')],
    '2.181': [('"rättSvar": 83', '"rättSvar": -26')],
    '2.183': [('"rättSvar": 384', '"rättSvar": 6250')],
    '2.185': [('"1/2"', '"1/3"')],
    '2.03': [('"kgInstruktion": "En minskning skrivs som ett negativt tal."', '"kgInstruktion": "Svara med numren i stigande ordning med komma emellan."')],
    '2.186': [('"typ": "sittplatser i växande rader"', '"typ": "sparande med växande belopp"')],
    '2.617': [('"typ": "lön som geometrisk talföljd"', '"typ": "försäljning som geometrisk talföljd"')],
}

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    ma3.fy.varden(os.path.join(os.path.dirname(HÄR), 'uppgiftermatf1.js'), '--skriv' in sys.argv)
