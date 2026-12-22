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
    '4.102': [('"rättSvar": "e^(-2*x)*(2*cos(3*x)+4*sin(3*x)/3)"', '"rättSvar": "e^(-3*x)*(2*cos(2*x)+3*sin(2*x))"')],
    '4.128': [('"rättSvar": "y=3*sin(2*x)"', '"rättSvar": "y=2*sin(5*x)"')],
    '4.169': [('"rättSvar": "y=4*cos(3*x)-sin(3*x)"', '"rättSvar": "y=4*cos(7*x)-sin(7*x)"')],
    '4.30': [('"rättSvar": "C_1e^x+C_2e^{2x}-xe^x"', '"rättSvar": "C_1e^x+C_2e^{3x}-2xe^x"')],
    '4.171': [('"rättSvar": "-2\\\\cos x+\\\\sin x+2"', '"rättSvar": "-2*cos(2*x)+sin(2*x)+2"')],
    '4.155': [('"rättSvar": "C_1\\\\cos2x+C_2\\\\sin2x+\\\\frac13\\\\cos x"', '"rättSvar": "C_1*cos(4*x)+C_2*sin(4*x)+2*sin(x)"')],
    '4.39': [('"rättSvar": 0.625', '"rättSvar": 1')],
    '4.173': [('"rättSvar": 1.48', '"rättSvar": 1.52')],
    '4.111': [('"rättSvar": 1.728', '"rättSvar": 675'), ('"tolerans": 0.001', '"tolerans": 0.5'), ('"typ": "tre Eulersteg"', '"typ": "tre Eulersteg för en bakterieodling"')],
    '4.386': [('"svarFormat": "uttryck"', '"svarFormat": "diffekv_losning"')],
    '4.119': [('"rättSvar": null', '"rättSvar": "(C_1+C_2*x)*e^x+5"'), ('"självrättning": false', '"självrättning": true,\n    "svarFormat": "diffekv_losning"')],
    '4.153': [('"rättSvar": null', '"rättSvar": "C_1*e^(2*x)+C_2*e^(3*x)-x*e^(2*x)"'), ('"självrättning": false', '"självrättning": true,\n    "svarFormat": "diffekv_losning"')],
    '4.05': [('"typ": "ange en partikulär lösning till homogen differentialekvation"', '"typ": "välja en lösning till en homogen differentialekvation"'), ('"svarstyp": "text"', '"svarstyp": "alternativ",\n    "visaAlternativ": true,\n    "alternativ": [\n      {\n        "txt": "\\\\(y=e^{-x}\\\\)",\n        "ratt": false,\n        "kommentar": "Insättning ger 1 − 8 − 9 = −16, inte 0."\n      },\n      {\n        "txt": "\\\\(y=e^{9x}\\\\)",\n        "ratt": false,\n        "kommentar": "Roten är −9, inte 9."\n      },\n      {\n        "txt": "\\\\(y=e^{-9x}\\\\)",\n        "ratt": true,\n        "kommentar": "Talet −9 är en rot till den karakteristiska ekvationen."\n      },\n      {\n        "txt": "\\\\(y=e^{8x}\\\\)",\n        "ratt": false,\n        "kommentar": "Talet 8 är koefficienten framför y′, inte en rot."\n      }\n    ]'), ('"självrättning": false', '"självrättning": true')],
    '3.270': [('"rättSvar": 1,', '"rättSvar": 2,')],
    '3.271': [('"rättSvar": "1/2",', '"rättSvar": "1/8",')],
    '3.274': [('"rättSvar": 2,', '"rättSvar": 6,')],
    '4.359': [('"rättSvar": 80,', '"rättSvar": 1300,')],
    '4.499': [('"rättSvar": 0.05625,', '"rättSvar": 0.08,')],
    '3.272': [('"id": "3.272"', '"kgInstruktion": "Svara med ett ord: konvergent eller divergent.",\n    "id": "3.272"')],
    '3.246': [('"rättSvar": 11309.733552923255,', '"rättSvar": 37.69911184307752,')],
    '3.249': [('"rättSvar": -6.0,', '"rättSvar": -32,')],
    '3.252': [('"svarEnhet": "cm³/s"', '"svarEnhet": "cm³/min"'), ('"rättSvar": 108,', '"rättSvar": 5.4,')],
    '3.265': [('"svarEnhet": "cm/s"', '"svarEnhet": "cm/min"'), ('"rättSvar": 3.819718634205488,', '"rättSvar": 3.183098861837907,')],
    '3.307': [('"svarEnhet": "cm/s"', '"svarEnhet": "kPa/s"'), ('"rättSvar": 0.39,', '"rättSvar": 7.5,')],
    '3.248': [('"svarEnhet": "cm²/s"', '"svarEnhet": "m²/dygn"')],
    '2.586': [('"rättSvar": 9,', '"rättSvar": 8,')],
    '2.93': [('"rättSvar": 3,', '"rättSvar": 2,')],
    '2.558': [('"rättSvar": 0,', '"rättSvar": 16,')],
    '2.335': [('"rättSvar": 5,', '"rättSvar": 2,')],
    '2.522': [('"rättSvar": 5,', '"rättSvar": 9,')],
    '2.549': [('"rättSvar": 9,', '"rättSvar": 6,')],
    '2.551': [('"rättSvar": 3,', '"rättSvar": 15,')],
    '2.584': [('"rättSvar": 24,', '"rättSvar": 48,')],
    '2.555': [('"rättSvar": 42,', '"rättSvar": 1,')],
    '1.619': [('"rättSvar": 0.0011804560028076353,', '"rättSvar": 0.0012097517741043228,')],
    '1.330': [('"rättSvar": 25,', '"rättSvar": 8,')],
    '1.333': [('"rättSvar": 47,', '"rättSvar": 4,')],
    '1.365': [('"rättSvar": 56,', '"rättSvar": 51,')],
    '1.348': [('"rättSvar": 0,', '"rättSvar": 8,')],
    '1.360': [('"rättSvar": 17,', '"rättSvar": 21,')],
    '1.350': [('"rättSvar": 111,', '"rättSvar": 29,')],
    '1.368': [('"rättSvar": 112,', '"rättSvar": 67,')],
    '1.351': [('"rättSvar": 6,', '"rättSvar": 8,')],
    '1.369': [('"rättSvar": 6,', '"rättSvar": 5,')],
    '1.205': [('"rättSvar": 78,', '"rättSvar": 34,')],
    '1.563': [('"rättSvar": 5,', '"rättSvar": 3,')],
    '1.547': [('"rättSvar": "8*x^3 - 12*x^2 + 6*x - 1"', '"rättSvar": "8*x^3 - 60*x^2 + 150*x - 125"')],
    '1.566': [('"rättSvar": 16,', '"rättSvar": 15,')],
    '1.567': [('"rättSvar": 32,', '"rättSvar": 6,')],
    '1.569': [('"rättSvar": "{1,2,3,4,5}"', '"rättSvar": "{1,2,3,4,6}"')],
    '1.571': [('"rättSvar": "{1,3,5}"', '"rättSvar": "{1,4,6}"')],
    '1.574': [('"rättSvar": "ja"', '"rättSvar": "nej"')],
    '1.790': [('"id": "1.790"', '"kgInstruktion": "Svara med mängdernas bokstäver.",\n    "id": "1.790"')],
    '1.74': [('"rättSvar": 2903040', '"rättSvar": 282240')],
    '1.196': [('"rättSvar": 14400,', '"rättSvar": 1440,')],
    '1.590': [('"rättSvar": 24', '"rättSvar": 60')],
    '1.467': [('"rättSvar": 2903040', '"rättSvar": 30240')],
    '1.740': [('      60,\n      45360\n', '      10080,\n      7560\n')],
    '1.154': [('"rättSvar": 2598960', '"rättSvar": 22100')],
    '1.642': [('"rättSvar": 2598960', '"rättSvar": 91390')],
    '1.216': [('"rättSvar": 945', '"rättSvar": 840')],
    '1.469': [('"rättSvar": 2041', '"rättSvar": 285'), ('"traningsniva": 4', '"traningsniva": 3')],
    '1.596': [('"rättSvar": 6724520', '"rättSvar": 12271512')],
    '1.597': [('"rättSvar": 60', '"rättSvar": 192')],
    '1.599': [('"rättSvar": 70', '"rättSvar": 60')],
    '1.600': [('"rättSvar": 61425', '"rättSvar": 4704')],
    '1.601': [('"rättSvar": 2025', '"rättSvar": 420')],
    '1.629': [('"rättSvar": 182', '"rättSvar": 105')],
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
