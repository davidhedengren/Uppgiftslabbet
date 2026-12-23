"""Småfel som hittades när delarna i Ma4 fick egna ledtrådar.

3.226 c: integralens övre gräns hade hamnat i bråkets täljare. Integralen var samma som i 3.190 d och har nu integranden 5/x.
1.122: ledtråden frågade efter y = -1, men uppgiften är sin x = 1.
1.311, 2.171: raka citattecken och ett överflödigt "Fråga:".
Koordinater som (0, 1) hade fått decimalkomma och såg ut som talet 0,1 (Ma1, Ma3c, Ma4).
Ma1 5.463: sannolikheterna i alternativen är matematik.

python -X utf8 tools/smafel-2026-12-23.py [--skriv]
"""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprak'))
from kortbyte import Kortbyte

BYT = {
    'mato2': {
        '3.226': [
            (r'\int_\dfrac{1^e1}{x}\,dx', r'\int_1^e\dfrac{1}{x}\,dx'),
            (r'\int_1^e\dfrac{1}{x}\,dx', r'\int_1^e\dfrac{5}{x}\,dx'),
            (r'En primitiv funktion till \(\frac1x\) är \(\ln x\)', r'En primitiv funktion till \(\frac5x\) är \(5\ln x\)'),
            (r'\Big[\ln x\Big]_1^e=1-0=1', r'\Big[5\ln x\Big]_1^e=5-0=5'),
            ('b) 0 c) 1 d) 4', 'b) 0 c) 5 d) 4'),
        ],
        '1.122': [(r'\(y\)-koordinaten −1?', r'\(y\)-koordinaten 1?')],
        '1.311': [('"hur snabbt"', '”hur snabbt”')],
        '2.171': [('Fråga: vilket uttryck', 'Vilket uttryck')],
    },
    'ma1': {
        '4.136': [('(5{,}12)-(3{,}4)', r'(5,\,12)-(3,\,4)'),
                  ('(-5{,}12)-(3{,}4)', r'(-5,\,12)-(3,\,4)')],
        '5.463': [
            ('P(inte A) = 1 − 0,4 = 0,6', r'\(P(\text{inte }A)=1-0{,}4=0{,}6\)'),
            ('P(inte A) = 0,6', r'\(P(\text{inte }A)=0{,}6\)'),
            ('P(inte A) = −0,4', r'\(P(\text{inte }A)=-0{,}4\)'),
            ('och P(inte A) ska', r'och \(P(\text{inte }A)\) ska'),
        ],
    },
}


PUNKT = re.compile(r'\\\((\(-?\d+)\{,\}(-?\d+\))\\\)')


def byt(o, par):
    if isinstance(o, str):
        o = PUNKT.sub(r'\\(\1,\\,\2\\)', o)
        for a, b in par:
            o = o.replace(a, b)
        return o
    if isinstance(o, list):
        return [byt(x, par) for x in o]
    if isinstance(o, dict):
        return {k: byt(v, par) for k, v in o.items()}
    return o


for kurs in ('ma1', 'mato1', 'mato2'):
    k = Kortbyte(kurs)
    n = 0
    for uid in [q['id'] for q in k.bank]:
        par = BYT.get(kurs, {}).get(uid, [])
        q = k.kopia(uid)
        ny = byt(q, par)
        if (kurs, uid) == ('mato2', '3.226'):
            ny['rättSvar'][2] = 5
            c = ny['spelDelar'][2]
            c['s'] = c['s'].replace('</strong> 1</p>', '</strong> 5</p>')
            assert '5-0=5' in c['s'] and '</strong> 5</p>' in c['s'], c['s']
        if ny != q:
            assert ny.get('typ') == q.get('typ') and ny.get('poang') == q.get('poang')
            k.byt(ny)
            n += 1
    print(kurs, n)
    k.spara('--skriv' in sys.argv)
