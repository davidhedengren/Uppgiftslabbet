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
    '2.15': [('"3x^2\\\\ln x+x^2=x^2(3\\\\ln x+1)"', '"4x^3\\\\ln x+x^3=x^3(4\\\\ln x+1)"')],
    '2.46': [('"y=(4)/(e^2)"', '"y=-e"')],
    '2.73': [('"e^x*(x^2+2*x)"', '"e^x*(x^3+3*x^2)"')],
    '2.94': [('"xe^{-x}(2-x)"', '"x^2e^{-x}(3-x)"')],
    '2.140': [('"e^x(1+x)"', '"e^x(5x^4+x^5)"')],
    '2.246': [('"y=x"', '"y=3x+1"')],
    '2.412': [('"pi"', '"-2*pi"')],
    '2.570': [('1,\n      0.36787944117144233,\n      2\n', '2,\n      0.7357588823428847,\n      4\n')],
    # Var en funktion växer eller avtar: ändpunkterna får vara med eller inte
    '2.02': [('"intervall",\n      "intervall"', '"intervall_monotoni",\n      "intervall_monotoni"')],
    '2.90': [('"intervall",\n      "intervall"', '"intervall_monotoni",\n      "intervall_monotoni"')],
    '2.651': [('"rättSvar": 3,', '"rättSvar": 9,')],
    '2.538': [('"rättSvar": -1,', '"rättSvar": -3,')],
    '2.650': [('"rättSvar": 2,', '"rättSvar": 5,')],
    '2.203': [('"y=x+1"', '"y=x-1"')],
    '4.44': [('-2,\n        -1,\n        1,\n        2', '-3,\n        -1,\n        1,\n        3')],
    '4.604': [('-2,\n    -1,\n    1,\n    2', '-3,\n    -2,\n    2,\n    3')],
    '4.317': [('null,\n      4\n', 'null,\n      10\n')],
    '4.404': [('"rättSvar": 4,', '"rättSvar": 2,')],
    '4.447': [('"x^4-2*x^3+6*x^2-8*x+8"', '"x^4-2*x^3+11*x^2-18*x+18"')],
    '4.200': [('"6(\\\\cos\\\\frac{5\\\\pi}{12}+i\\\\sin\\\\frac{5\\\\pi}{12})"', '"6(\\\\cos\\\\frac{\\\\pi}{3}+i\\\\sin\\\\frac{\\\\pi}{3})"')],
    '4.296': [('"4(\\\\cos\\\\frac\\\\pi2+i\\\\sin\\\\frac\\\\pi2)"', '"3(\\\\cos\\\\frac{3\\\\pi}{4}+i\\\\sin\\\\frac{3\\\\pi}{4})"')],
    '4.84': [('"2x^2-x-6"', '"3x^2-10x+3"')],
    '4.95': [('"2x^2-x-6"', '"4x^2+5x-3"')],
    '4.142': [('"x+3"', '"x+4"'), ('"x^2+2x+4"', '"x^2+6x+5"')],
    '4.165': [('"x+3"', '"x-2"')],
    '4.265': [('"2x^2-3x-2"', '"2x^2+x-1"')],
    '4.48': [('"sqrt(2)*(cos(pi/4)+i*sin(pi/4))"', '"3*sqrt(2)*(cos(pi/4)+i*sin(pi/4))"'), ('"sqrt(2)*(cos(3*pi/4)+i*sin(3*pi/4))"', '"4*sqrt(2)*(cos(3*pi/4)+i*sin(3*pi/4))"'), ('"2*(cos(7*pi/6)+i*sin(7*pi/6))"', '"4*(cos(7*pi/6)+i*sin(7*pi/6))"'), ('"2*(cos(pi/2)+i*sin(pi/2))"', '"5*(cos(pi/2)+i*sin(pi/2))"')],
    '4.87': [('"\\\\sqrt2\\\\left(\\\\cos(\\\\pi/4)+i\\\\sin(\\\\pi/4)\\\\right)"', '"sqrt(2)*(cos(7*pi/4)+i*sin(7*pi/4))"'), ('"\\\\sqrt2\\\\left(\\\\cos(3\\\\pi/4)+i\\\\sin(3\\\\pi/4)\\\\right)"', '"4*(cos(2*pi/3)+i*sin(2*pi/3))"'), ('"2\\\\left(\\\\cos(7\\\\pi/6)+i\\\\sin(7\\\\pi/6)\\\\right)"', '"6*(cos(11*pi/6)+i*sin(11*pi/6))"'), ('"2\\\\left(\\\\cos(\\\\pi/2)+i\\\\sin(\\\\pi/2)\\\\right)"', '"6*(cos(pi)+i*sin(pi))"')],
    '4.114': [('"\\\\sqrt2(\\\\cos\\\\frac\\\\pi4+i\\\\sin\\\\frac\\\\pi4)"', '"5*sqrt(2)*(cos(pi/4)+i*sin(pi/4))"'), ('"2(\\\\cos\\\\frac{5\\\\pi}{6}+i\\\\sin\\\\frac{5\\\\pi}{6})"', '"6*(cos(5*pi/6)+i*sin(5*pi/6))"'), ('"2(\\\\cos\\\\frac{3\\\\pi}{2}+i\\\\sin\\\\frac{3\\\\pi}{2})"', '"7*(cos(3*pi/2)+i*sin(3*pi/2))"')],
    '4.197': [('"sqrt(2)*(cos(pi/4)+i*sin(pi/4))"', '"4*sqrt(2)*(cos(pi/4)+i*sin(pi/4))"'), ('"sqrt(2)*(cos(3*pi/4)+i*sin(3*pi/4))"', '"5*sqrt(2)*(cos(3*pi/4)+i*sin(3*pi/4))"')],
    '4.288': [('"sqrt(2)*(cos(pi/4)+i*sin(pi/4))"', '"3*sqrt(2)*(cos(7*pi/4)+i*sin(7*pi/4))"'), ('"2*(cos(5*pi/6)+i*sin(5*pi/6))"', '"8*(cos(5*pi/6)+i*sin(5*pi/6))"'), ('"3*(cos(pi/2)+i*sin(pi/2))"', '"5*(cos(pi)+i*sin(pi))"')],
    '4.301': [('"2\\\\sqrt2e^{i\\\\pi/4}"', '"\\\\sqrt2e^{i7\\\\pi/4}"'), ('"3e^{i3\\\\pi/2}"', '"6e^{i\\\\pi/2}"'), ('"2e^{i4\\\\pi/3}"', '"6e^{i4\\\\pi/3}"'), ('"4e^{i0}"', '"7e^{i\\\\pi}"')],
    '4.199': [('"2+2\\\\sqrt3 i"', '"4\\\\sqrt3+4i"'), ('"-3i"', '"5i"')],
    '4.452': [('"6"', '"10"'), ('"2*pi/3"', '"11*pi/6"')],
    '3.30': [('"11/16"', '"5/32"')],
    '3.93': [('"3/4"', '"2/9"'), ('"11/16"', '"13/27"')],
    '3.102': [('"3/4"', '"4/27"'), ('"5/32"', '"11/27"')],
    '3.99': [('"1/2"', '"2/25"'), ('0.75', '0.64')],
    '3.158': [('"(1)/(2)"', '"(1)/(18)"'), ('"3/4"', '"2/9"')],
    '3.131': [('0.25,\n      0.36,\n      0.32', '0.125,\n      0.488,\n      0.208')],
    '3.129': [('3,\n      "37/64"', '2,\n      "7/16"')],
    '3.406': [('"rättSvar": 0.5', '"rättSvar": 0.125')],
    '3.454': [('68.27', '95.4'), ('"tolerans": 0.01', '"tolerans": 0.5')],
    '3.223': [('"tolerans": null', '"tolerans": 0.5')],
    '3.160': [('"tolerans": 1', '"tolerans": 5')],
    '3.130': [('"tolerans": 0.1', '"tolerans": 0.5')],
    '3.74': [('"9\\\\pi"', '"36\\\\pi"')],
    '3.116': [('"8*pi"', '"(25*pi)/(2)"')],
    '3.156': [('"(8*pi)/(3)"', '"(19*pi)/(3)"'), ('"(4*pi)/(3)"', '"(9*pi)/(5)"'), ('"8*pi"', '"(15*pi)/(2)"')],
    '3.180': [('"rättSvar": "8*pi"', '"rättSvar": "18*pi"')],
    '3.219': [('"8*pi/3"', '"32*pi/3"')],
    '3.228': [('"rättSvar": "3*pi"', '"rättSvar": "(14*pi)/(3)"')],
    '3.431': [('8.37758041', '3.14159265')],
    '3.434': [('16.75516082', '48.17108736')],
    '3.435': [('25.13274123', '12.56637061')],
    '3.436': [('0.62831853', '5.86430629')],
    '3.440': [('0.41887902', '13.40412866')],
    '2.70': [('"(2x)/(x^2+1)"', '"(3x^2)/(x^3+1)"'), ('"(-2)/(5-2x)"', '"(-3)/(4-3x)"'), ('"2x*e^(x^2)"', '"3x^2*e^(x^3)"')],
    '2.147': [('"x>3"', '"x>-4"'), ('"x<-2 eller x>2"', '"x<-3 eller x>3"')],
    '2.205': [('"rättSvar": 3.9237478148923493', '"rättSvar": 2')],
    '2.260': [('"rättSvar": 16', '"rättSvar": 54')],
    '2.498': [('"rättSvar": 32', '"rättSvar": 108')],
    '2.529': [('"rättSvar": 25', '"rättSvar": 81')],
    '2.262': [('"rättSvar": "y=x/e"', '"rättSvar": "y=x/e^2+1"')],
    '3.84': [('"rättSvar": 4.583662361046586', '"rättSvar": 5.729577951308232')],
    '3.426': [('"rättSvar": 1.3333333333333333', '"rättSvar": 8')],
    '3.123': [('"rättSvar": [\n      4,\n      12\n', '"rättSvar": [\n      9,\n      11\n')],
    '3.222': [('"rättSvar": 4', '"rättSvar": 2')],
    '4.239': [('"rättSvar": "4+i"', '"rättSvar": "4-3i"')],
}

if __name__ == '__main__':
    ma3.main()
    ma3.fy.VARDEN = VARDEN
    ma3.fy.varden(os.path.join(os.path.dirname(HÄR), 'uppgiftermato2.js'), '--skriv' in sys.argv)
