r"""Ma1: rubriker i de sista faciten som bara hade löptext (kvalitetslyftet fas 5, 2026-12-22).

Texten står i tools/ma1-rubriker-<område>-2026-12-21.txt, med samma format som tools/ma3-rubriker-2026-12-21.py.

  python -X utf8 tools/ma1-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import importlib.util
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3rubriker', os.path.join(HÄR, 'ma3-rubriker-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ma3.KURS, ma3.NYCKEL = 'ma1', 'ma1'

# id: nya frågetexter
TEXT = {
    # Samma tal som i 3.108 (elpriset som höjs och sänks med 12 %)
    '3.06': '<p>En rektangel får 15 % större längd och 20 % mindre bredd. Hur många procent förändras arean? Visa med en generell beräkning.</p>',
    # Samma jacka, pris och rabatter som i 3.113
    '3.190': '<p>En tv kostar 7 500 kr. Först sänks priset med 20 %. Därefter sänks det nya priset med 35 %.</p>'
             '<p>Wilma säger att den totala rabatten är 55 %. Hur stor är den totala rabatten i procent? Har hon rätt? Förklara.</p>',
}
TAL = '"svarstyp": "numeriskt",\n    "svarFormat": "numeriskt",\n    "svarEnhet": "%s",'


def tal(svar, enhet):
    return [('"svarstyp": "numeriskt",', TAL % enhet), (f'"rättSvar": "{svar}"', f'"rättSvar": {svar}')]


# id: (gammalt, nytt) i andra fält än texterna. Fler kort visar vilken enhet svaret ska ha.
VARDEN = {
    '3.06': [('"rättSvar": -1.44', '"rättSvar": -8')],
    '3.190': [('"rättSvar": 55', '"rättSvar": 48')],
    '3.20': tal(140, '%'),
    '3.21': tal(80, '%'),
    '3.57': tal(80, 'liter'),
    '3.218': tal(30, '%'),
    '3.238': [('"svarFormat": "numeriskt"', '"svarFormat": "numeriskt",\n    "svarEnhet": "procentenheter"')],
}
gammal_bygg = ma3.fy.bygg


def bygg(q, k):
    if q['id'] in TEXT:
        q['t'] = TEXT[q['id']]
    return gammal_bygg(q, k)


ma3.fy.bygg = bygg

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    ma3.fy.varden(os.path.join(os.path.dirname(HÄR), 'uppgifterma1.js'), '--skriv' in sys.argv)
