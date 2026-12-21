r"""Ma4: rubriker i facit som bara hade löptext (kvalitetslyftet fas 5, 2026-12-21).

Texten står i tools/ma4-rubriker-<område>-2026-12-21.txt, med samma format som tools/ma3-rubriker-2026-12-21.py.
[G <id>] hämtar en facitfigur ur FACIT i tools/ma4-figurer-2026-12-21.py.

  python -X utf8 tools/ma4-rubriker-2026-12-21.py [område …] [--skriv] [--visa id …]
"""
import importlib.util
import os
import sys
HÄR = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ma3rubriker', os.path.join(HÄR, 'ma3-rubriker-2026-12-21.py'))
ma3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ma3)
ma3.KURS, ma3.NYCKEL = 'ma4', 'mato2'

# id: (gammalt, nytt) i andra fält än texterna
VARDEN = {
    '2.70': [('"(2x)/(x^2+1)"', '"(3x^2)/(x^3+1)"'), ('"(-2)/(5-2x)"', '"(-3)/(4-3x)"'), ('"2x*e^(x^2)"', '"3x^2*e^(x^3)"')],
    '2.147': [('"x>3"', '"x>-4"'), ('"x<-2 eller x>2"', '"x<-3 eller x>3"')],
    '2.205': [('"rättSvar": 3.9237478148923493', '"rättSvar": 2')],
    '2.260': [('"rättSvar": 16', '"rättSvar": 54')],
    '2.498': [('"rättSvar": 32', '"rättSvar": 108')],
    '2.529': [('"rättSvar": 25', '"rättSvar": 81')],
    '2.262': [('"rättSvar": "y=x/e"', '"rättSvar": "y=x/e^2+1"')],
    '3.222': [('"rättSvar": 4', '"rättSvar": 2')],
    '4.239': [('"rättSvar": "4+i"', '"rättSvar": "4-3i"')],
}

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    ma3.fy.varden(os.path.join(os.path.dirname(HÄR), 'uppgiftermato2.js'), '--skriv' in sys.argv)
