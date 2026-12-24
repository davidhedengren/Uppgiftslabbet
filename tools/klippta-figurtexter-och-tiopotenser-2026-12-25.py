r"""Kvalitetslyftet omgång 274: figurtexter som klipptes av kanten och svar med fler nollor än man kan räkna.

Figurer: indexet i Fg och FB (Fy1 4.1320, 4.1344) och två etiketter i Ma3c (1.255, 4.760) stack ut utanför bilden.
Luftmotståndet i 4.1325 svävade framför pulkan, FN i 4.981 låg över lådans kant och 4.1444 skrev F∥ i stället för Fx.

Svar: uträkningen slutade i 1,39·10¹³ m/s², men svaret skrevs 13 900 000 000 000 m/s². Nu står samma tiopotens på
båda ställena. Kort som övar omvandling till decimalform är orörda. 4.676 och 4.677 kallar den resulterande kraften
F_res även i frågan.

    python -X utf8 tools/klippta-figurtexter-och-tiopotenser-2026-12-25.py [--skriv]
"""
import glob
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from ersatt import ersatt  # noqa: E402
from kortbyte import Kortbyte  # noqa: E402

SVAR = {
    'fy1': {
        '4.93': [('5 000 000 s.', r'\(5{,}0\cdot10^{6}\) s.')],
        '4.675': [('0,000123 N.', r'\(1{,}23\cdot10^{-4}\) N.'), ('0,00000200 N.', r'\(2{,}00\cdot10^{-6}\) N.')],
        '4.676': [('13 900 000 000 000 m/s².', r'\(1{,}39\cdot10^{13}\) m/s².'), ('0,0000971 m/s².', r'\(9{,}71\cdot10^{-5}\) m/s².')],
        '4.677': [('0,000134 kg.', r'\(1{,}34\cdot10^{-4}\) kg.'), ('0,0000000000000000261 kg.', r'\(2{,}61\cdot10^{-17}\) kg.')],
        '4.689': [('7 200 000 000 m/s².', r'\(7{,}2\cdot10^{9}\) m/s².'), ('0,00094 s.', r'\(9{,}4\cdot10^{-4}\) s.'),
                  ('6 800 000 m/s.', r'\(6{,}8\cdot10^{6}\) m/s.')],
    },
    'fy2': {
        '3.322': [('0,00017 T.', r'\(1{,}7\cdot10^{-4}\) T.')],
        '3.326': [('0,000217 T.', r'\(2{,}17\cdot10^{-4}\) T.')],
        '3.335': [('0,00033 m.', r'\(3{,}3\cdot10^{-4}\) m.')],
        '3.372': [('0,00012 T.', r'\(1{,}2\cdot10^{-4}\) T.')],
    },
}

OVRIGT = {
    'fy1': {
        '4.676': [('F_R', r'F_{\text{res}}')],
        '4.677': [('F_R', r'F_{\text{res}}')],
        '4.1444': [('>F∥</text>', '>F<tspan baseline-shift="sub" stroke="none" font-size="12">x</tspan></text>')],
        '4.1320': [('<text x="192.0" y="313.0"', '<text x="192.0" y="307.0"')],
        '4.1344': [('<text x="343.0" y="244.0"', '<text x="343.0" y="241.0"')],
        '4.981': [('<text x="123" y="109.5"', '<text x="123" y="98.0"')],
        '4.1325': [
            ('<g data-force-origin="160,161.483"', '<g data-force-origin="249,136"'),
            ('<line x1="160" y1="161.5" x2="166.6" y2="159.1"', '<line x1="249" y1="136" x2="255.6" y2="133.6"'),
            ('<polygon points="176.9,155.3 163.8,154.3 167.5,164.6"', '<polygon points="265.9,129.8 252.8,128.8 256.5,139.1"'),
            ('<circle cx="160" cy="161.5" r="3"', '<circle cx="249" cy="136" r="3"'),
            ('<rect x="98" y="150" width="54" height="22"', '<rect x="270" y="112" width="54" height="22"'),
            ('<text x="102" y="166"', '<text x="272" y="128"'),
            # normalkraften följer med 1 px, så att momentsumman är noll även när luftmotståndet angriper barnet
            ('data-force-origin="238.653,187.696"', 'data-force-origin="237.754,188.023"'),
            ('<line x1="238.7" y1="187.7" x2="200.6" y2="83.2"', '<line x1="237.8" y1="188.0" x2="199.7" y2="83.5"'),
            ('<polygon points="196.9,72.9 195.8,86.1 206.1,82.3"', '<polygon points="196.0,73.2 194.9,86.4 205.2,82.6"'),
            ('<circle cx="238.7" cy="187.7" r="3"', '<circle cx="237.8" cy="188.0" r="3"'),
        ],
    },
    'mato1': {
        '1.255': [('<text x="331.1" y="119.2"', '<text x="325.1" y="119.2"')],
        '4.760': [('<text x="160.0" y="259.0"', '<text x="160.0" y="256.5"')],
    },
}

if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('fy1', 'fy2', 'mato1'):
        k = Kortbyte(kurs)
        alla = {}
        for tabell in (SVAR, OVRIGT):
            for id_, par in tabell.get(kurs, {}).items():
                alla.setdefault(id_, []).extend(par)
        for id_, par in alla.items():
            q = k.kopia(id_)
            ersatt(q, par)
            k.byt(q)
        k.spara(skriv)
    # samma svar i facitlistan för Fy2, där tal skrivs med vanliga kommatecken
    for namn in glob.glob(os.path.join(HAR, 'fy2-rubriker-*-2026-12-21.txt')):
        with open(namn, encoding='utf-8', newline='') as f:
            text = f.read()
        ut = []
        for block in text.split('## '):
            for a, b in SVAR['fy2'].get(block.split('\n')[0].strip(), []):
                block = block.replace(a, b.replace('{,}', ','))
            ut.append(block)
        if '## '.join(ut) != text:
            print('  lista:', os.path.basename(namn))
            if skriv:
                with open(namn, 'w', encoding='utf-8', newline='') as f:
                    f.write('## '.join(ut))
