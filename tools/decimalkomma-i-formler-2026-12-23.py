# Omgång 78: decimaltal i formler skrivs {,} (annars visas "1, 5"), och koordinater utan decimaltal skiljs med komma.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'sprak'))
from kortbyte import Kortbyte

FALT = {'t', 's', 'ledtrad', 'fraga', 'txt', 'kommentar', 'spelIntro', 'kgInstruktion'}
MATTE = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)
DECIMAL = {'mato2': ['1.336', '2.32', '2.283', '2.272', '4.320', '4.321', '4.322', '4.323', '4.324'], 'mato1': ['3.470', '4.39']}
SEMIKOLON = {'fy1': ['3.654', '3.331', '3.332', '3.338', '3.339', '3.59'],
             'ma1': ['0.47', '0.93', '3.144'],
             'mato1': ['2.405', '3.353', '3.354', '4.145', '4.217', '4.218', '4.219', '4.262', '4.263', '4.264', '4.265', '4.266'],
             'mato2': ['1.667', '1.668', '2.14', '2.55', '2.64', '2.68', '2.208', '2.600']}
PAR = re.compile(r'(?<!\\)\(((?:[^();]|\([^()]*\))*);(?:\\[ ,])?\s*((?:[^();]|\([^()]*\))*)(?<!\\)\)')


def matte(s, f):
    return ''.join(f(b) if i % 2 else b for i, b in enumerate(MATTE.split(s)))


def dec(b):
    # Talpar med heltal, till exempel (0,1), lämnas.
    b = re.sub(r'(?<![\d(\[,-])(\d+),(\d+)(?![\d,])', r'\1{,}\2', b)
    b = re.sub(r'(?<=\{-)(\d+),(\d+)(?=[a-z])', r'\1{,}\2', b)
    b = b.replace('(t-1,5)', '(t-1{,}5)').replace(r'(3,6;\,7,2)', r'(3{,}6;\ 7{,}2)')
    b = re.sub(r'\((\d+);\\,(\d+),(\d+)\)', r'(\1;\\ \2{,}\3)', b)
    return b


def semi(b):
    inre = b[2:-2]
    return b[:2] + PAR.sub(lambda m: m[0] if '{,}' in m[0] or '&' in m[0] else f'({m[1]},\\,{m[2]})', inre) + b[-2:]


def rek(o, f):
    if isinstance(o, list):
        return [rek(x, f) for x in o]
    if isinstance(o, dict):
        ny = {k: matte(v, f) if k in FALT and isinstance(v, str) else rek(v, f) if isinstance(v, (list, dict)) else v for k, v in o.items()}
        ratt = [(a.get('txt'), b.get('txt')) for a, b in zip(o.get('alternativ') or [], ny.get('alternativ') or []) if a.get('ratt')]
        if len(ratt) == 1 and o.get('rättSvar') == ratt[0][0]:
            ny['rättSvar'] = ratt[0][1]
        return ny
    return o


for kurs in ('fy1', 'ma1', 'mato1', 'mato2'):
    k = Kortbyte(kurs)
    for ids, f in ((DECIMAL.get(kurs, []), dec), (SEMIKOLON.get(kurs, []), semi)):
        for uid in ids:
            q = k.kopia(uid)
            ny = rek(q, f)
            if ny != q:
                k.byt(ny)
                if '--visa' in sys.argv:
                    print(kurs, uid, sorted(set(re.findall(r'.{0,14}\d\{,\}\d.{0,6}|\([^()]{0,30},\\\\,[^()]{0,30}\)', str(ny))) - set(re.findall(r'.{0,14}\d\{,\}\d.{0,6}|\([^()]{0,30},\\\\,[^()]{0,30}\)', str(q))))[:9])
    if kurs == 'ma1':
        q = k.kopia('0.800')
        q['t'] = q['t'].replace(r'(5,12{,}5)', r'(5;\ 12{,}5)')
        if q != k.kopia('0.800'):
            k.byt(q)
    k.spara('--skriv' in sys.argv)

# Lådprincipen: rubriken "Lägg till ett föremål" stod även när uppgiften handlar om personer eller kort.
ORD = {'matf1': [('<p class="facit-rubrik">Lägg till ett föremål</p>', '<p class="facit-rubrik">Nu är alla lådor fulla, så nästa räcker</p>')],
       'fy1': [(r'\[m=\frac{33{,}68}{11{,}22}\approx3\ \mathrm{kg}\]', r'\[m=\frac{33{,}68}{11{,}22}\approx3{,}0\ \mathrm{kg}\]'), ('<strong>Svar:</strong> 3 kg.', '<strong>Svar:</strong> 3,0 kg.')],
       'mato1': [('<strong>Svar:</strong> 4</p>', r'<strong>Svar:</strong> \(x=4\)</p>')]}
BARA = {'fy1': ['4.663'], 'mato1': ['1.424']}


def byt(o, par):
    if isinstance(o, str):
        for a, b in par:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [byt(x, par) for x in o]
    return {k: byt(v, par) for k, v in o.items()} if isinstance(o, dict) else o


for kurs, par in ORD.items():
    k = Kortbyte(kurs)
    for uid in BARA.get(kurs, list(k.Q)):
        q = k.kopia(uid)
        ny = byt(q, par)
        if ny != q:
            k.byt(ny)
    k.spara('--skriv' in sys.argv)
