r"""Kvalitetslyftet omgång 218: ett mått skrivs med lika många siffror i figuren som i texten.

I 37 kort stod till exempel ”5,0 Ω” i texten och ”5 Ω” i figuren. Figuren följer nu texten. I sju kort i Fy1 var det
texten som hade för få siffror; där har texten och facit ändrats i stället.

    python -X utf8 tools/samma-siffror-i-figur-och-text-2026-12-24.py [--skriv]
"""
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

# Måtten som de står i texten. Samma mått med färre eller fler nollor i figuren byts.
FIGUR = {
    'mato2': {'1.40': '5,0 cm', '3.42': '2,0 cm|5,0 cm'},
    'fy1': {
        '3.70': '1,0 s|2,0 s', '5.101': '1,20 m', '5.128': '1,60 m', '6.4': '15,0 kg', '6.82': '3,00 liter', '6.85': '12,0 m',
        '6.124': '4,00 liter|6,00 liter', '6.125': '25,0 kg', '6.128': '12,0 m', '7.16': '6,0 °C', '8.11': '5 cm',
        '8.223': '5,0 Ω', '8.227': '4,0 Ω', '8.229': '0,70 Ω|6,0 Ω', '8.230': '9,0 V', '8.231': '0,50 Ω|8,0 Ω',
        '8.232': '9,0 V|0,90 Ω', '8.233': '0,70 Ω|5,0 Ω', '8.253': '5,0 Ω|8,0 Ω', '9.96': '1,0 m|2,0 m|4,0 m', '6.168': '46,0 cm',
        '6.172': '12,0 cm', '6.198': '30,0 N', '6.200': '15,0 m',
    },
    'fy2': {
        '2.162': '4,0 m|3,0 m', '2.163': '3,0 m|4,0 m', '2.165': '3,0 m|2,0 m', '2.166': '6,0 m|5,0 m', '2.167': '5,0 m',
        '2.169': '5,0 m|4,0 m', '2.170': '4,0 m|3,0 m',
    },
}
TEXT = {
    '8.207': [('0,2 Ω', '0,20 Ω'), ('0,5 A', '0,50 A'), (r'0{,}2\cdot0{,}5=', r'0{,}20\cdot0{,}50=')],
    '8.210': [('ems 6 V', 'ems 6,0 V'), ('0,3 Ω', '0,30 Ω')],
    '8.216': [('ems 3 V', 'ems 3,0 V'), ('0,5 Ω', '0,50 Ω'), ('strömmen 1 A', 'strömmen 1,0 A'), (r'0{,}50\cdot1=', r'0{,}50\cdot1{,}0=')],
    '8.220': [('ems 6 V', 'ems 6,0 V'), ('0,2 Ω', '0,20 Ω')],
    '8.30': [(r'\(4\,\mathrm{mm}\)', r'\(4{,}0\,\mathrm{mm}\)'), ('är 4 mm = 0,004 m', 'är 4,0 mm = 0,0040 m'),
             ('{0{,}004}', '{0{,}0040}'), ('meter är 4 mm', 'meter är 4,0 mm')],
    '8.333': [(r'\(3\,\mathrm{cm}\)', r'\(3{,}0\,\mathrm{cm}\)'), ('är 3 cm = 0,03 m', 'är 3,0 cm = 0,030 m'),
              ('{0{,}03}', '{0{,}030}'), ('meter är 3 cm', 'meter är 3,0 cm')],
    '4.255': [('En 50 cm lång', 'En 50,0 cm lång'), ('när 21 cm', 'när 21,0 cm'), (r'25-21=4\ ', r'25{,}0-21{,}0=4{,}0\ '),
              (r'21-1=20\ ', r'21{,}0-1{,}0=20{,}0\ '), (r'm\cdot4=20\cdot20', r'm\cdot4{,}0=20{,}0\cdot20{,}0')],
}
LEDTRADAR = [os.path.join(HAR, f'ledtradar-fy1-{n}2026-12-22.txt') for n in ('formel-', 'fragor-formel-')]
LISTOR = [cirklar.LISTA, os.path.join(HAR, 'figurbeskrivningar-2026-12-22.txt')]


def figur(svg, matt):
    for m in matt.split('|'):
        tal, enhet = m.split(' ')
        hel, _, dec = tal.partition(',')
        rot = dec.rstrip('0')
        monster = rf'(?<![\d,]){hel}' + (rf',{rot}0*' if rot else r'(?:,0+)?') + rf'([ \u00a0]){enhet}(?![\w²³/])'
        svg = re.sub(monster, lambda t: f'{tal}{t[1]}{enhet}', svg)
    return svg


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    listor = {fil: open(fil, encoding='utf-8', newline='').read() for fil in LISTOR}
    nya = dict(listor)
    for kurs, kort in FIGUR.items():
        k = Strangbyte(kurs)
        for uid, matt in kort.items():
            def byt(svg):
                ut = figur(svg, matt)
                for fil in nya:
                    fore, efter = f'{kurs} {uid} {cirklar.nyckel(svg)} |', f'{kurs} {uid} {cirklar.nyckel(ut)} |'
                    nya[fil] = re.sub(rf'^{re.escape(fore)}(.*)$', lambda r: efter + figur(r[1], matt), nya[fil], flags=re.M)
                return ut
            q = cirklar.ga(k.kopia(uid), byt)
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    k = Kortbyte('fy1')
    for uid, par in TEXT.items():
        q = k.kopia(uid)
        ny = ersatt(q, par)
        if (ny if isinstance(ny, dict) else q) != k.Q[uid]:
            k.byt(ny if isinstance(ny, dict) else q)
    k.spara(skriv)
    for fil in LEDTRADAR:
        text = open(fil, encoding='utf-8', newline='').read()
        ny = text
        for uid, par in TEXT.items():
            def rad(m):
                block = m[0]
                for gammal, efter in par:
                    block = block.replace(gammal, efter)
                return block
            ny = re.sub(rf'^## {re.escape(uid)}\r?\n(?:(?!## ).*\r?\n?)*', rad, ny, flags=re.M)
        if ny != text and skriv:
            open(fil, 'w', encoding='utf-8', newline='').write(ny)
    for fil, text in nya.items():
        if skriv and text != listor[fil]:
            open(fil, 'w', encoding='utf-8', newline='').write(text)
