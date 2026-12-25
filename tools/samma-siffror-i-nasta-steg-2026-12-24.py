r"""Kvalitetslyftet omgång 271: ett mellanresultat har lika många siffror när det räknas fram som när det används.

I 14 facit stod till exempel 942 rad/s i ett steg och 942,5 i nästa. Eleven kunde tro att det var två olika tal. Nu står
siffrorna som används redan där talet räknas fram. Svarsraderna är orörda.

    python -X utf8 tools/samma-siffror-i-nasta-steg-2026-12-24.py [--skriv]
"""
import glob
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

BYT = {
    'fy1': {
        '3.79': [(r'\frac{20}{9{,}82}+0{,}75\approx2{,}79\ ', r'\frac{20}{9{,}82}+0{,}75\approx2{,}787\ ')],
        '5.29': [(r'0{,}18\approx133\ ', r'0{,}18\approx132{,}57\ ')],
        '5.156': [(r'0{,}12}\approx1{,}54\ ', r'0{,}12}\approx1{,}535\ ')],
        '5.639': [(r'\approx13{,}9\ \mathrm{m/s}', r'\approx13{,}89\ \mathrm{m/s}')],
        '8.138': [(r'{550}\approx0{,}0164\ ', r'{550}\approx0{,}01636\ ')],
        '9.32': [(r'{931{,}5}\approx0{,}5282\ ', r'{931{,}5}\approx0{,}52818\ ')],
    },
    'fy2': {
        '1.63': [(r'{9{,}82}\approx2{,}58\ ', r'{9{,}82}\approx2{,}585\ '), (r'2\cdot2{,}58\approx5{,}2', r'2\cdot2{,}585\approx5{,}2')],
        '1.98': [(r'150\approx942\ ', r'150\approx942{,}5\ ')],
        '1.140': [(r'\approx2{,}36\cdot10^6', r'\approx2{,}359\cdot10^6')],
        '2.40': [(r'1{,}0020}\approx1{,}000999', r'1{,}0020}\approx1{,}0009995')],
        '5.20': [(r'{0{,}393}\approx2{,}54\ ', r'{0{,}393}\approx2{,}5445\ '), (r'd=2{,}545\cdot3', r'd=2{,}5445\cdot3')],
        '6.9': [(r'\approx907\ ', r'\approx907{,}1\ '), (r'907{,}115', r'907{,}1')],
    },
    'ma1': {
        '3.436': [(r'200^{1/5}\approx2{,}89', r'200^{1/5}\approx2{,}885')],
        '3.437': [(r'50^{1/3}\approx3{,}68\]', r'50^{1/3}\approx3{,}684\]')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs, kort in BYT.items():
        k = Kortbyte(kurs)
        for id_, par in kort.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara(skriv)
        # rubriklistorna har samma formler med vanliga kommatecken och ~ före enheten
        for namn in glob.glob(os.path.join(HAR, f'{kurs}-rubriker-*-2026-12-21.txt')):
            with open(namn, encoding='utf-8', newline='') as f:
                text = f.read()
            ut = []
            for block in text.split('## '):
                for a, b in kort.get(block.split('\n')[0].strip(), []):
                    a, b = (x.replace('{,}', ',').replace('\\ \\mathrm{m/s}', '~m/s').replace('\\ ', '~').replace('\\]', '') for x in (a, b))
                    if b not in block:
                        block = block.replace(a, b)
                ut.append(block)
            if '## '.join(ut) != text:
                print('  lista:', os.path.basename(namn))
                if skriv:
                    with open(namn, 'w', encoding='utf-8', newline='') as f:
                        f.write('## '.join(ut))
