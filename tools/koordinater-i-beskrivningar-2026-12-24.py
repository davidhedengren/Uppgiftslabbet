r"""Kvalitetslyftet omgång 219: koordinater i figurbeskrivningarna skrivs ”(0, 8)” med mellanslag och riktigt minustecken.

En skärmläsare läser annars ”(0,8)” som decimaltalet 0,8. Potenser skrivs på samma sätt som i vanlig text: ”x³” i stället för
”x^3” och ”2 upphöjt till x” i stället för ”2^x”. LaTeX-koden \(v\) i en beskrivning läses inte som en vinkel; där står nu bara v.

    python -X utf8 tools/koordinater-i-beskrivningar-2026-12-24.py [--skriv]
"""
import glob
import importlib.util
import os
import re
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, 'sprak'))
from strangbyte import Strangbyte  # noqa: E402

spec = importlib.util.spec_from_file_location('cirklar', os.path.join(HAR, 'enhetscirklar-med-vinkelbage-2026-12-24.py'))
cirklar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cirklar)

PUNKT = re.compile(r'\(([-−]?\d+),([-−]?\d+)\)')
ETIKETT = re.compile(r'aria-label="([^"]*)"')


UPPHOJT = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
FORMEL = re.compile(r'(?<![\w^])(?:y|f\(x\)) = [^ ]*\^\d[^ ]*')
EXPONENT = re.compile(r'\^(?:\(([^()]*)\)|([a-zA-Z]))')


EGNA = [
    ('streckade linjen y = 1,2 som skär kurvan två gånger', 'streckade linjen y = 1,2'),
    ('fyra gånger större negativ laddning', 'fyra gånger så stor negativ laddning'),
    ('(−1;0,5)', '(−1; 0,5)'), ('ln(x − a)+b', 'ln(x − a) + b'),
]


def potens(text):
    text = text.replace(r'\((x-a)^2\)', '(x − a)²')
    text = re.sub(r'\\\((\w)\\\)', r'\1', text)
    text = FORMEL.sub(lambda m: re.sub(r'(?<=[^ =])([-+])', lambda t: f' {t[1]} ', m[0][4:]).replace('-', '−').join([m[0][:4], '']), text)
    text = re.sub(r'\^(\d+)', lambda m: m[1].translate(UPPHOJT), text)
    return EXPONENT.sub(lambda m: f' upphöjt till {m[1] or m[2]}', text)


def punkt(text):
    text = re.sub(r'(?<=[0-9A-Z])e\^', ' · e^', text)
    text = potens(text)
    text = re.sub(r'(?<=[^\s=<>])=(?=[^\s=])', ' = ', text)
    text = re.sub(r'(?<![\w−–)-])-(?=\d)', '−', text)
    text = re.sub(r'(?<=[\dx²³⁴])([-−+])(?=\d|h\b|x(?![-a-zåäö]))', lambda m: f' {m[1]} '.replace('-', '−'), text)
    text = re.sub(r'(?<=\d)([;,])(?=ln |\d+\)(?<=;\d\)))', r'\1 ', text).replace('pi/2', 'π/2')
    for gammal, ny in EGNA:
        text = text.replace(gammal, ny)
    return PUNKT.sub(lambda m: f'({m[1]}, {m[2]})'.replace('-', '−'), text)


if __name__ == '__main__':
    skriv = '--skriv' in sys.argv
    for kurs in ('ma1', 'mato1', 'mato2', 'matf1', 'fy1', 'fy2'):
        k = Strangbyte(kurs)
        for uid in list(k.Q):
            q = cirklar.ga(k.kopia(uid), lambda svg: ETIKETT.sub(lambda m: f'aria-label="{punkt(m[1])}"', svg))
            if q != k.Q[uid]:
                k.byt(q)
        k.spara(skriv)
    for fil in glob.glob(os.path.join(HAR, 'figurbeskrivningar-*.txt')):
        text = open(fil, encoding='utf-8', newline='').read()
        ny = re.sub(r'(?<= \| )[^\r\n]+', lambda m: punkt(m[0]), text)
        if ny != text:
            print(os.path.basename(fil), 'ändras')
            if skriv:
                open(fil, 'w', encoding='utf-8', newline='').write(ny)
